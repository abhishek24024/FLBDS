#!/usr/bin/env python3
"""Build choice-sensitive requirement cards: variants of the base requirement cards that have two compatible design
models, with operating conditions and targets resampled until exactly one of the two can meet the requirement.

A variant is kept only if the optimiser finds a design with smallest margin >= +0.02 for one compatible design model
and <= -0.02 for the other (checked twice, with two optimiser seeds). Variants are balanced: about half favour each
design model. Output: flbds/v11/data/requirement_variants.json.

Usage: python scripts/v12/build_variants.py [per_side] [max_candidates_per_base]
"""

from __future__ import annotations

import json
import math
import os
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from flbds.v11.cards import CARDS
from flbds.v11.design import compatible_models, optimise
from flbds.v11.problems import PROBLEMS

BASES = [p for p in PROBLEMS if len(compatible_models(p.env)) == 2]
OUT = ROOT / "flbds/v11/data/requirement_variants.json"
GAP = 0.02
# top-up mode (environment variables): TOPUP_MODEL=<design model to stress>, TOPUP_BASES=<comma-separated base ids>
TOPUP_MODEL = os.environ.get("TOPUP_MODEL")
TOPUP_BASES = set(filter(None, os.environ.get("TOPUP_BASES", "").split(",")))
KEEP_SHARED = TOPUP_MODEL is not None
if TOPUP_MODEL:
    OUT = ROOT / f"flbds/v11/data/requirement_variants_topup_{TOPUP_MODEL}.json"


def ranges(models: list[str]) -> dict[str, tuple[float, float]]:
    """Intersection of the allowed ranges of each operating condition across the compatible design models."""
    out: dict[str, tuple[float, float]] = {}
    for m in models:
        for p in CARDS[m].env_space:
            lo, hi = out.get(p.name, (-math.inf, math.inf))
            out[p.name] = (max(lo, p.lo), min(hi, p.hi))
    return out


def specific_keys(models: list[str]) -> dict[str, set[str]]:
    """Operating conditions used by only one of the compatible design models."""
    keys = {m: {p.name for p in CARDS[m].env_space} for m in models}
    return {
        m: keys[m] - set().union(*(keys[o] for o in models if o != m)) for m in models
    }


def sample(
    base: dict[str, float],
    rg: dict[str, tuple[float, float]],
    rng: np.random.Generator,
    stressed: set[str] | None = None,
) -> dict[str, float]:
    """Shared conditions vary by up to x1.6 (or +-8 degC) around the base; the conditions specific to one randomly
    'stressed' design model are drawn over their full allowed range (log-uniform for wide ranges)."""
    env = {}
    for k, v in base.items():
        lo, hi = rg.get(k, (-math.inf, math.inf))
        if stressed and k in stressed and math.isfinite(lo) and math.isfinite(hi):
            if lo > 0 and hi / lo >= 10:
                x = math.exp(rng.uniform(math.log(lo), math.log(hi)))
            else:
                x = rng.uniform(lo, hi)
        elif stressed is not None and KEEP_SHARED and k not in stressed:
            env[k] = float(
                v
            )  # top-up mode: everything not specific to the stressed model stays at the base value
            continue
        elif k.endswith("_degC"):
            x = v + rng.uniform(-8.0, 8.0)
        elif v > 0:
            x = v * math.exp(rng.uniform(math.log(1 / 1.6), math.log(1.6)))
        else:
            x = v
        lo, hi = rg.get(k, (-math.inf, math.inf))
        env[k] = float(min(hi, max(lo, x)))
    if (
        "required_energy_J_m2" in env
    ):  # keep the energy requirement consistent with flux x duration (as in V10)
        env["required_energy_J_m2"] = (
            env["heat_flux_W_m2"] * env["charge_hours"] * 3600.0 * rng.uniform(0.9, 1.0)
        )
    if "T_sky_degC" in env and env["T_sky_degC"] >= env["T_ambient_degC"] - 5:
        env["T_sky_degC"] = env["T_ambient_degC"] - 5 - rng.uniform(0, 20)
    return env


def evaluate(args):
    base_id, models, env = args
    # quick screen with one optimiser run; confirm only promising candidates with two longer runs
    quick = {m: optimise(m, env, seed=0, maxiter=40).min_margin for m in models}
    if not (max(quick.values()) >= 0 and min(quick.values()) <= 0):
        return {"base": base_id, "env": env, "results": {}, "feasible_model": None}
    res = {}
    for m in models:
        a = optimise(m, env, seed=0, maxiter=80)
        b = optimise(m, env, seed=1, maxiter=80)
        best = a if a.min_margin >= b.min_margin else b
        res[m] = {
            "min_margin": best.min_margin,
            "feasible": best.feasible,
            "design": best.design,
        }
    margins = {m: res[m]["min_margin"] for m in models}
    good = [m for m in models if margins[m] >= GAP]
    bad = [m for m in models if margins[m] <= -GAP]
    keep = len(good) == 1 and len(bad) == 1
    return {
        "base": base_id,
        "env": env,
        "results": res,
        "feasible_model": good[0] if keep else None,
    }


def main():
    per_side = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    max_cand = int(sys.argv[2]) if len(sys.argv) > 2 else 240
    rng = np.random.default_rng(12 if not TOPUP_MODEL else 34)
    variants = []
    bases = [b for b in BASES if not TOPUP_BASES or b.id in TOPUP_BASES]
    for base in bases:
        models = compatible_models(base.env)
        rg = ranges(models)
        spec = specific_keys(models)
        if TOPUP_MODEL:  # stress only this design model's own conditions; keep everything else at the base
            jobs = [
                (base.id, models, sample(base.env, rg, rng, spec[TOPUP_MODEL]))
                for _ in range(max_cand)
            ]
        else:
            jobs = [
                (
                    base.id,
                    models,
                    sample(base.env, rg, rng, spec[models[i % len(models)]]),
                )
                for i in range(max_cand)
            ]
        with Pool(8) as pool:
            outs = pool.map(evaluate, jobs, chunksize=4)
        counts = {m: 0 for m in models}
        for o in outs:
            m = o["feasible_model"]
            if m and counts[m] < per_side:
                counts[m] += 1
                variants.append(
                    {
                        "id": f"{base.id}-V{sum(counts.values()):02d}",
                        "base": base.id,
                        "domain": base.domain,
                        "title": base.title,
                        "statement": base.statement,
                        "source": base.source,
                        "env": o["env"],
                        "compatible_models": models,
                        "feasible_models": [m],
                        "infeasible_models": [x for x in models if x != m],
                        "certificate": {
                            k: {"min_margin": v["min_margin"], "design": v["design"]}
                            for k, v in o["results"].items()
                        },
                    }
                )
        n_disc = sum(o["feasible_model"] is not None for o in outs)
        print(
            f"{base.id}: {max_cand} candidates, {n_disc} discriminating, kept {counts}",
            flush=True,
        )
    OUT.write_text(
        json.dumps({"about": __doc__.split("\n\n")[0], "variants": variants}, indent=1)
    )
    print(f"wrote {len(variants)} variants to {OUT}")


if __name__ == "__main__":
    main()
