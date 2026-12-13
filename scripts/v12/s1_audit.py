#!/usr/bin/env python3
"""S1 design-model audit (CPU).

For design models that have an independent, more detailed calculation, compare pass/fail on many designs:
  * heat (radiative cooling, phase-change storage, counter-current exchanger): the V11 design model vs the V10
    detailed numerical evaluator (FAMILIES[...].hidden_eval) on the same requirement card;
  * optics (multilayer reflector): the closed-form design model vs an exact transfer-matrix calculation of the
    reflectance spectrum.
Designs: uniform random within the allowed ranges, plus near-optimal designs (the optimiser's best design with
small random changes). Reports false pass (design model passes, detailed calculation fails) and false fail.

Usage: python scripts/v12/s1_audit.py [out_dir] [n_per_kind]
"""

from __future__ import annotations

import json
import math
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from flbds.v10.families import FAMILIES
from flbds.v11.cards import CARDS
from flbds.v11.certify import from_unit
from flbds.v11.design import optimise
from flbds.v11.problems import PROBLEMS

PROB = {p.id: p for p in PROBLEMS}
THERMAL = {
    "THM_RADIATIVE_COOLING": "F_RAD",
    "THM_PCM_STORAGE": "F_PCM",
    "THM_COUNTERCURRENT_HX": "F_HX",
}
BRAGG = "OPT_BRAGG_STRUCTURAL_COLOR"


# ---------------------------------------------------------------- exact optics (transfer matrix, normal incidence)
def tmm_reflectance(
    lams: np.ndarray, layers: list[tuple[float, float]], n0: float, ns: float
) -> np.ndarray:
    """Reflectance of a lossless thin-film stack (n, d) between media n0 (incident) and ns (substrate)."""
    out = np.empty_like(lams)
    for i, lam in enumerate(lams):
        m = np.eye(2, dtype=complex)
        for n, d in layers:
            delta = 2 * math.pi * n * d / lam
            c, s = math.cos(delta), math.sin(delta)
            m = m @ np.array([[c, 1j * s / n], [1j * n * s, c]])
        b, cc = m @ np.array([1.0, ns])
        r = (n0 * b - cc) / (n0 * b + cc)
        out[i] = abs(r) ** 2
    return out


def bragg_exact(
    design: dict[str, float], env: dict[str, float]
) -> dict[str, float | bool]:
    n1, d1, n2, d2 = (
        design["n_layer1"],
        design["thickness_layer1_m"],
        design["n_layer2"],
        design["thickness_layer2_m"],
    )
    npairs = math.floor(design["n_pairs"])
    lam0 = 2 * (n1 * d1 + n2 * d2)
    lams = np.linspace(0.6 * lam0, 1.6 * lam0, 1201)
    rr = tmm_reflectance(
        lams,
        [(n1, d1), (n2, d2)] * npairs,
        env["incident_index"],
        env["substrate_index"],
    )
    k = int(np.argmax(rr))
    peak, rmax = float(lams[k]), float(rr[k])
    half = rr >= 0.5 * rmax
    lo, hi = k, k
    while lo > 0 and half[lo - 1]:
        lo -= 1
    while hi < len(lams) - 1 and half[hi + 1]:
        hi += 1
    bw = float(lams[hi] - lams[lo])
    ok = (
        abs(peak - env["target_wavelength_m"]) <= env["wavelength_tolerance_m"]
        and rmax >= env["min_peak_reflectance"]
        and npairs * (d1 + d2) <= env["max_total_thickness_m"]
        and bw <= env["max_bandwidth_m"]
        and min(d1, d2) >= env["min_layer_thickness_m"]
    )
    return {"pass": bool(ok), "peak_m": peak, "peak_R": rmax, "bandwidth_m": bw}


# ---------------------------------------------------------------- one audited design
def audit_one(args):
    cid, pid, design, kind = args
    env = PROB[pid].env
    card = CARDS[cid]
    try:
        r = card.screen(design, env)
        model_pass, model_margin = bool(r.passed), float(r.min_margin)
    except Exception:
        return None
    rec = {
        "design_model": cid,
        "requirement_card": pid,
        "kind": kind,
        "model_pass": model_pass,
        "model_min_margin": model_margin,
    }
    try:
        if cid in THERMAL:
            ok, margins, _ = FAMILIES[THERMAL[cid]].hidden_eval(design, env)
            # the V11 model may add requirements the V10 evaluator lacks; compare on the full requirement set
            extra_ok = all(
                c.status == "PASS" for c in r.constraints if c.name not in margins
            )
            rec.update(detailed_pass=bool(ok) and extra_ok)
        else:
            ex = bragg_exact(design, env)
            rec.update(
                detailed_pass=ex["pass"],
                exact_peak_m=ex["peak_m"],
                exact_peak_R=ex["peak_R"],
                model_peak_m=r.derived.get("peak_wavelength_m"),
                model_peak_R=r.derived.get("peak_reflectance"),
            )
    except Exception as e:  # detailed solver failure: record, count as detailed fail
        rec.update(detailed_pass=False, detailed_error=str(e)[:120])
    return rec


def designs_for(cid: str, pid: str, n: int, rng: np.random.Generator):
    space = CARDS[cid].design_space
    out = [(from_unit(space, rng.random(len(space))), "random") for _ in range(n)]
    best = optimise(cid, PROB[pid].env).design
    if best:
        u0 = np.array(
            [
                (np.log(best[p.name] / p.lo) / np.log(p.hi / p.lo))
                if (p.lo > 0 and p.hi / p.lo >= 50)
                else (best[p.name] - p.lo) / (p.hi - p.lo)
                for p in space
            ]
        )
        for _ in range(n):
            # small steps around the optimum; optics tolerances are a few nanometres, so its steps are smaller
            sigma = 0.002 if cid == BRAGG else 0.02
            u = np.clip(u0 + rng.normal(0, sigma, len(space)), 0, 1)
            out.append((from_unit(space, u), "near_optimal"))
    return out


def main():
    out_dir = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "docs/v12/results")
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    out_dir.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(0)
    jobs = []
    for p in PROBLEMS:
        for cid in p.plausible_cards:
            if cid in THERMAL or cid == BRAGG:
                jobs += [(cid, p.id, d, k) for d, k in designs_for(cid, p.id, n, rng)]
    with Pool(8) as pool:
        recs = [r for r in pool.map(audit_one, jobs, chunksize=8) if r is not None]
    (out_dir / "s1_audit.jsonl").write_text(
        "\n".join(json.dumps(r) for r in recs) + "\n"
    )
    summ = {}
    for cid in sorted({r["design_model"] for r in recs}):
        for kind in ("random", "near_optimal", "all"):
            rs = [
                r
                for r in recs
                if r["design_model"] == cid and (kind == "all" or r["kind"] == kind)
            ]
            fp = sum(r["model_pass"] and not r["detailed_pass"] for r in rs)
            ff = sum(not r["model_pass"] and r["detailed_pass"] for r in rs)
            npass = sum(r["model_pass"] for r in rs)
            ndet = sum(r["detailed_pass"] for r in rs)
            summ.setdefault(cid, {})[kind] = {
                "designs": len(rs),
                "model_pass": npass,
                "detailed_pass": ndet,
                "both_pass": sum(r["model_pass"] and r["detailed_pass"] for r in rs),
                "false_pass": fp,
                "false_fail": ff,
                "false_pass_rate_among_model_passes": round(fp / npass, 3)
                if npass
                else None,
                "false_fail_rate_among_detailed_passes": round(ff / ndet, 3)
                if ndet
                else None,
            }
    (out_dir / "s1_audit_summary.json").write_text(json.dumps(summ, indent=1))
    print(json.dumps(summ, indent=1))


if __name__ == "__main__":
    main()
