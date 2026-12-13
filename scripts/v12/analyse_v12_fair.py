#!/usr/bin/env python3
"""Analyse the fair runs: E1 with the same candidate list, E3/E4 with prompts that do not contain the answer.

Unit: species (E1); base requirement card (E3/E4, n = 6) and variant (exploratory). Both are reported; with 6 base
cards the smallest possible two-sided sign-flip p is 2/64 = 0.031, so E3/E4 cannot be confirmatory after Holm.
Usage: python scripts/v12/analyse_v12_fair.py RESULTS_DIR OUT.json
"""

from __future__ import annotations

import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyse_v12 import ROOT, boot, compare, unit_means

VARIANTS = {v["id"]: v for v in json.loads((ROOT / "flbds/v11/data/requirement_variants.json").read_text())["variants"]}


def ok_choice(r):
    return float(r["choice"] == VARIANTS[r["variant"]]["feasible_models"][0])


def e34(f: Path) -> dict:
    rows = [json.loads(x) for x in f.open()]
    recs = []
    for r in rows:
        if r["method"] in ("C_FREE", "D_SYSTEM"):
            valid = r["choice"] in VARIANTS[r["variant"]]["compatible_models"]
            recs.append({**r, "arm": f"{r['method']}/{r['source']}", "y": ok_choice(r), "valid": float(valid)})
    tr = defaultdict(list)
    for r in rows:
        if r["method"] == "AB_TRAJECTORY":
            tr[(r["variant"], r["source"], r["seed"])].append(r)
    for (vid, src, s), ts in tr.items():
        base = VARIANTS[vid]["base"]
        ts.sort(key=lambda t: t["attempt"])
        for arm, y in (
            ("A_ONE_SHOT", ts[0]["history"][0]["feasible"]),
            ("B_FEEDBACK", any(t["history"][-1]["feasible"] for t in ts)),
        ):
            recs.append({"variant": vid, "base": base, "arm": f"{arm}/{src}", "seed": s, "y": float(y), "valid": 1.0})
    for vid, v in VARIANTS.items():
        recs += [
            {"variant": vid, "base": v["base"], "arm": "E_FIXED_RULE", "seed": 0, "valid": 1.0,
             "y": float(v["compatible_models"][0] == v["feasible_models"][0])},
            {"variant": vid, "base": v["base"], "arm": "F_RANDOM", "seed": 0, "y": 0.5, "valid": 1.0},
            {"variant": vid, "base": v["base"], "arm": "BOTH_OPTIMISED (upper bound)", "seed": 0, "y": 1.0, "valid": 1.0},
        ]
    org = [{**r, "arm": "D_SYSTEM/ORG_ONE (answer-blind)"} for r in recs if r["arm"] in ("D_SYSTEM/ORG_FIRST", "D_SYSTEM/ORG_SECOND")]
    recs += org
    out = {"arms": {}, "pairs": {}}
    for arm in sorted({r["arm"] for r in recs}):
        rs = [r for r in recs if r["arm"] == arm]
        pv = list(unit_means(rs, "variant", "y").values())
        out["arms"][arm] = {"runs": len(rs), "feasible": round(float(np.mean([r["y"] for r in rs])), 3),
                            "ci_variants": boot(pv), "valid_choice": round(float(np.mean([r["valid"] for r in rs])), 3),
                            "per_base": {k: round(x, 2) for k, x in sorted(unit_means(rs, "base", "y").items())}}
    # does the choice depend on what is listed first, or on the organism shown?
    d = [r for r in recs if r["arm"].startswith("D_SYSTEM/") and "answer-blind" not in r["arm"]]
    out["chose_first_listed"] = {s: round(float(np.mean([r["choice"] == r["first_listed"] for r in d if r["source"] == s])), 3)
                                 for s in sorted({r["source"] for r in d})}
    fixed = lambda r, k: sorted(VARIANTS[r["variant"]]["compatible_models"])[k]
    out["chose_model_of_the_shown_organism"] = {
        "ORG_FIRST": round(float(np.mean([r["choice"] == fixed(r, 0) for r in d if r["source"] == "ORG_FIRST"])), 3),
        "ORG_SECOND": round(float(np.mean([r["choice"] == fixed(r, 1) for r in d if r["source"] == "ORG_SECOND"])), 3),
        "NONE_chose_first": round(float(np.mean([r["choice"] == fixed(r, 0) for r in d if r["source"] == "NONE"])), 3),
    }
    for a, b in (
        ("D_SYSTEM/NONE", "E_FIXED_RULE"), ("D_SYSTEM/NONE", "F_RANDOM"), ("D_SYSTEM/NONE", "C_FREE/NONE"),
        ("D_SYSTEM/NONE", "B_FEEDBACK/NONE"), ("B_FEEDBACK/NONE", "A_ONE_SHOT/NONE"),
        ("D_SYSTEM/ORG_ONE (answer-blind)", "D_SYSTEM/NONE"), ("D_SYSTEM/ORG_BOTH", "D_SYSTEM/NONE"),
        ("D_SYSTEM/NATURE", "D_SYSTEM/NONE"), ("D_SYSTEM/ORG_BOTH", "D_SYSTEM/ENG_BOTH"),
    ):
        x, y = [[r for r in recs if r["arm"] == z] for z in (a, b)]
        out["pairs"][f"{a} - {b}"] = {u: compare(unit_means(x, u, "y"), unit_means(y, u, "y")) for u in ("base", "variant")}
    return out


def e1(d: Path) -> dict | None:
    c = list(d.glob("closed_*.jsonl"))
    if not c:
        return None
    bc = {r["file"]: r for r in json.loads((ROOT / "docs/v12/results/e1_bioclip.json").read_text())["results"]}
    rows = [json.loads(x) for f in [*c, *d.glob("e1_vlm_*.jsonl")] for x in f.open()]
    rows += [{"file": r["file"], "species": r["species"], "group": r["group"], "seed": 0, "condition": "BIOCLIP_ALONE", "answer": r["top5"][0]} for r in bc.values()]
    g = lambda n: str(n or "").strip().lower()
    for r in rows:
        r["sp"] = float(g(r["answer"]) == g(r["species"]))
        r["ge"] = float(g(r["answer"]).split(" ")[0] == g(r["species"]).split(" ")[0])
    out = {"conditions": {}, "pairs": {}}
    conds = ("BIOCLIP_ALONE", "BIOCLIP_THEN_VLM", "VLM_CLOSED", "VLM_ALONE")
    for k in conds:
        rs = [r for r in rows if r["condition"] == k]
        out["conditions"][k] = {"runs": len(rs), "species": round(float(np.mean([r["sp"] for r in rs])), 3), "genus": round(float(np.mean([r["ge"] for r in rs])), 3)}
    for a, b in (("BIOCLIP_ALONE", "VLM_CLOSED"), ("BIOCLIP_THEN_VLM", "BIOCLIP_ALONE"), ("VLM_CLOSED", "VLM_ALONE")):
        for l in ("sp", "ge"):
            x, y = [unit_means([r for r in rows if r["condition"] == z], "species", l) for z in (a, b)]
            out["pairs"][f"{a} - {b} ({l})"] = compare(x, y)
    return out


def main():
    d = Path(sys.argv[1])
    res = {"E1": e1(d), "E3_E4": {f.stem: e34(f) for f in sorted(d.glob("blind_*.jsonl"))}}
    Path(sys.argv[2]).write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
