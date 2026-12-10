#!/usr/bin/env python3
"""Analyse the V12 runs: E1 (recognition) and E3/E4 (design method; does biology help?).

Units: species for E1; base requirement card (confirmatory) and variant (exploratory) for E3/E4. Seeds and variants
are averaged within a unit first. Paired sign-flip tests (exact for <= 16 units, else 100,000 flips) and 95%
bootstrap intervals over units (5,000 resamples).
Usage: python scripts/v12/analyse_v12.py RESULTS_DIR
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from itertools import product
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
rng = np.random.default_rng(0)


def signflip(x) -> float:
    x = np.asarray(x, float)
    if len(x) == 0 or np.allclose(x, 0):
        return 1.0
    obs = abs(x.mean())
    if len(x) <= 16:
        sig = np.array(list(product([1, -1], repeat=len(x))))
        return float(np.mean(np.abs((sig * x).mean(1)) >= obs - 1e-12))
    s = np.abs((x * rng.choice([-1, 1], size=(100000, len(x)))).mean(1))
    return float((np.sum(s >= obs - 1e-12) + 1) / (len(s) + 1))


def boot(x) -> list[float]:
    x = np.asarray(x, float)
    if len(x) == 0:
        return [float("nan")] * 2
    b = x[rng.integers(0, len(x), (5000, len(x)))].mean(1)
    return [
        round(float(np.percentile(b, 2.5)), 3),
        round(float(np.percentile(b, 97.5)), 3),
    ]


def unit_means(rows, unit_key, val_key):
    g = defaultdict(list)
    for r in rows:
        g[r[unit_key]].append(r[val_key])
    return {k: float(np.mean(v)) for k, v in g.items()}


def compare(a: dict, b: dict) -> dict:
    ks = sorted(set(a) & set(b))
    diff = [a[k] - b[k] for k in ks]
    return {
        "units": len(ks),
        "a": round(float(np.mean([a[k] for k in ks])), 3),
        "b": round(float(np.mean([b[k] for k in ks])), 3),
        "diff": round(float(np.mean(diff)), 3),
        "ci": boot(diff),
        "p": round(signflip(diff), 4),
    }


def holm(ps: dict) -> dict:
    items = sorted(ps.items(), key=lambda kv: kv[1])
    out, m, run = {}, len(items), 0.0
    for i, (k, p) in enumerate(items):
        run = max(run, min(1.0, (m - i) * p))
        out[k] = round(run, 4)
    return out


# ------------------------------------------------------------------ E1
def genus(n):
    return (n or "").strip().split(" ")[0].lower()


def e1(d: Path) -> dict | None:
    bcf, vfs = d / "e1_bioclip.json", sorted(d.glob("e1_vlm_*.jsonl"))
    if not bcf.exists() or not vfs:
        return None
    bc = json.loads(bcf.read_text())["results"]
    out = {"bioclip_alone": {}}
    for grp in ("gold", "extra", "all"):
        rs = [r for r in bc if grp == "all" or r["group"] == grp]
        out["bioclip_alone"][grp] = {
            "photos": len(rs),
            "top1_species": round(
                np.mean([r["top5"][0] == r["species"] for r in rs]), 3
            ),
            "top5_species": round(np.mean([r["species"] in r["top5"] for r in rs]), 3),
        }
    for vf in vfs:
        rows = [json.loads(x) for x in open(vf)]
        for r in rows:
            r["species_ok"] = float(
                (r["answer"] or "").strip().lower() == r["species"].lower()
            )
            r["genus_ok"] = float(genus(r["answer"]) == genus(r["species"]))
            r["abstain"] = float((r["answer"] or "").strip().lower() in ("none", ""))
        res = {}
        for cond in ("VLM_ALONE", "BIOCLIP_THEN_VLM"):
            for grp in ("gold", "extra", "all"):
                rs = [
                    r
                    for r in rows
                    if r["condition"] == cond and (grp == "all" or r["group"] == grp)
                ]
                res[f"{cond}/{grp}"] = {
                    "runs": len(rs),
                    "species": round(np.mean([r["species_ok"] for r in rs]), 3),
                    "genus": round(np.mean([r["genus_ok"] for r in rs]), 3),
                    "abstain": round(np.mean([r["abstain"] for r in rs]), 3),
                }
        for lvl in ("species_ok", "genus_ok"):
            a = unit_means(
                [r for r in rows if r["condition"] == "BIOCLIP_THEN_VLM"],
                "species",
                lvl,
            )
            b = unit_means(
                [r for r in rows if r["condition"] == "VLM_ALONE"], "species", lvl
            )
            res[f"paired BIOCLIP_THEN_VLM - VLM_ALONE ({lvl}, unit=species)"] = compare(
                a, b
            )
        out[vf.stem] = res
    return out


# ------------------------------------------------------------------ E3 / E4
def e34(d: Path) -> dict:
    variants = {
        v["id"]: v
        for v in json.loads(
            (ROOT / "flbds/v11/data/requirement_variants.json").read_text()
        )["variants"]
    }
    out = {}
    for f in sorted(d.glob("e3_e4_*.jsonl")):
        rows = [json.loads(x) for x in open(f)]
        recs = []  # one record per (variant, method/source, seed) with outcome 'feasible' and 'tokens'
        for r in rows:
            v = variants[r["variant"]]
            feas = v["feasible_models"][0]
            if r["method"] in ("C_FREE", "D_SYSTEM"):
                name = r["method"] if r["method"] == "C_FREE" else f"E4_{r['source']}"
                recs.append(
                    {
                        "variant": r["variant"],
                        "base": r["base"],
                        "arm": name,
                        "seed": r["seed"],
                        "feasible": float(r["choice"] == feas),
                        "valid_choice": float(r["choice"] in v["compatible_models"]),
                        "tokens": r["tokens"],
                    }
                )
        traj = defaultdict(list)
        for r in rows:
            if r["method"] == "AB_TRAJECTORY":
                traj[(r["variant"], r["seed"])].append(r)
        for (vid, s), ts in traj.items():
            v = variants[vid]
            t0 = [t for t in ts if t["attempt"] == 0][0]
            recs.append(
                {
                    "variant": vid,
                    "base": v["base"],
                    "arm": "A_ONE_SHOT",
                    "seed": s,
                    "feasible": float(t0["history"][0]["feasible"]),
                    "valid_choice": 1.0,
                    "tokens": 0,
                }
            )
            recs.append(
                {
                    "variant": vid,
                    "base": v["base"],
                    "arm": "B_FEEDBACK",
                    "seed": s,
                    "feasible": float(any(t["history"][-1]["feasible"] for t in ts)),
                    "valid_choice": 1.0,
                    "tokens": sum(t["tokens"] for t in ts),
                }
            )
            recs.append(
                {
                    "variant": vid,
                    "base": v["base"],
                    "arm": "B_chose_feasible_model_first",
                    "seed": s,
                    "feasible": float(
                        np.mean(
                            [
                                t["history"][0]["design_model"]
                                == v["feasible_models"][0]
                                for t in ts
                            ]
                        )
                    ),
                    "valid_choice": 1.0,
                    "tokens": 0,
                }
            )
        for vid, v in variants.items():
            recs.append(
                {
                    "variant": vid,
                    "base": v["base"],
                    "arm": "E_FIXED_RULE",
                    "seed": 0,
                    "feasible": float(
                        v["compatible_models"][0] == v["feasible_models"][0]
                    ),
                    "valid_choice": 1.0,
                    "tokens": 0,
                }
            )
            recs.append(
                {
                    "variant": vid,
                    "base": v["base"],
                    "arm": "F_RANDOM",
                    "seed": 0,
                    "feasible": 0.5,
                    "valid_choice": 1.0,
                    "tokens": 0,
                }
            )
        arms = sorted({r["arm"] for r in recs})
        res = {"arms": {}}
        for arm in arms:
            rs = [r for r in recs if r["arm"] == arm]
            per_base = unit_means(rs, "base", "feasible")
            res["arms"][arm] = {
                "runs": len(rs),
                "feasible": round(float(np.mean([r["feasible"] for r in rs])), 3),
                "ci_over_bases": boot(list(per_base.values())),
                "valid_choice": round(
                    float(np.mean([r["valid_choice"] for r in rs])), 3
                ),
                "per_base": {k: round(x, 3) for k, x in sorted(per_base.items())},
                "tokens_per_run": round(float(np.mean([r["tokens"] for r in rs])), 1),
            }

        def by(arm, unit):
            return unit_means([r for r in recs if r["arm"] == arm], unit, "feasible")

        conf3 = {
            "D vs B_FEEDBACK": ("E4_MATCHED", "B_FEEDBACK"),
            "D vs E_FIXED_RULE": ("E4_MATCHED", "E_FIXED_RULE"),
            "D vs F_RANDOM": ("E4_MATCHED", "F_RANDOM"),
        }
        conf4 = {
            "MATCHED vs NONE": ("E4_MATCHED", "E4_NONE"),
            "MATCHED vs NATURE": ("E4_MATCHED", "E4_NATURE"),
            "MATCHED vs ENG_ANALOGUE": ("E4_MATCHED", "E4_ENG_ANALOGUE"),
        }
        extra = {
            "MATCHED vs WRONG (negative control)": ("E4_MATCHED", "E4_WRONG"),
            "D vs C_FREE": ("E4_MATCHED", "C_FREE"),
            "B_FEEDBACK vs A_ONE_SHOT": ("B_FEEDBACK", "A_ONE_SHOT"),
        }
        for name, fam in (
            ("E3_confirmatory", conf3),
            ("E4_confirmatory", conf4),
            ("exploratory", extra),
        ):
            block = {}
            for k, (x, y) in fam.items():
                block[k] = {
                    "unit=base": compare(by(x, "base"), by(y, "base")),
                    "unit=variant": compare(by(x, "variant"), by(y, "variant")),
                }
            if name != "exploratory":
                hb = holm({k: b["unit=base"]["p"] for k, b in block.items()})
                for k in block:
                    block[k]["unit=base"]["p_holm"] = hb[k]
            res[name] = block
        out[f.stem] = res
    return out


def main():
    d = Path(sys.argv[1])
    res = {"E1": e1(d), "E3_E4": e34(d)}
    (d / "v12_analysis.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1)[:12000])


if __name__ == "__main__":
    main()
