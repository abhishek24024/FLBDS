#!/usr/bin/env python3
"""E5-P: score the decision-tree physics check (r_gpu.py physics) against Claude's blinded ratings.

Rules and pass marks: docs/v12/experiments.md, E5-P (written before any score).
Usage: uv run --no-project --with numpy python scripts/v12/r_physics_check.py DATA_DIR OUT.json
DATA_DIR holds r_physics_<judge>.jsonl and, for the old check, r_judge_gpt-oss-120b.jsonl.
"""

from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "docs/v12/results"
sys.path.insert(0, str(Path(__file__).resolve().parent))
import r_common as rc

JUDGES = ("gpt-oss-120b", "Qwen3-VL-32B-Instruct-FP8")


def kappa(a, b) -> float:
    a, b = np.array(a, bool), np.array(b, bool)
    po = (a == b).mean()
    pe = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return round(float((po - pe) / (1 - pe)), 3) if pe < 1 else float("nan")


def boot_ci(a, b, reps: int = 2000) -> list[float]:
    a, b = np.array(a, bool), np.array(b, bool)
    rng = np.random.default_rng(0)
    ks = [
        kappa(a[s], b[s])
        for s in (rng.integers(0, len(a), len(a)) for _ in range(reps))
    ]
    return [round(float(x), 2) for x in np.nanpercentile(ks, [2.5, 97.5])]


def ratings(prefix: str) -> dict[str, bool]:
    """Claude's physics labels (True = physically valid) from one blinded rating set."""
    if prefix == "e5":
        key = json.loads((RES / "e5_rating_key_DO_NOT_OPEN.json").read_text())
        out = {
            key[r["n"]]: r["feasibility_0_2"] != "0"
            for r in csv.DictReader((RES / "e5_ratings_claude.csv").open())
        }
        for r in csv.DictReader((RES / "e5_ratings_claude_qwen_candidates.csv").open()):
            out[r["id"]] = r["verdict"] != "wrong physics"
        return out
    key_f, rat_f = (
        RES / f"{prefix}_rating_key_DO_NOT_OPEN.json",
        RES / f"{prefix}_ratings_claude.csv",
    )
    if not rat_f.exists():
        return {}
    key = json.loads(key_f.read_text())
    return {
        key[r["n"]]: r["feasibility_0_2"] != "0" for r in csv.DictReader(rat_f.open())
    }


def against(labels: dict[str, bool], verdict: dict[str, bool | None]) -> dict:
    """Undecided counts as not valid (it cannot pass the feasibility gate); decided-only kappa is reported too."""
    ids = [i for i in labels if i in verdict]
    if not ids:
        return {"n": 0}
    pred = [verdict[i] is True for i in ids]
    gold = [labels[i] for i in ids]
    dec = [i for i in ids if verdict[i] is not None]
    return {
        "n": len(ids),
        "claude_invalid": int(sum(not g for g in gold)),
        "kappa": kappa(pred, gold),
        "kappa_95ci": boot_ci(pred, gold),
        "agree": round(float(np.mean(np.array(pred) == np.array(gold))), 3),
        "undecided": len(ids) - len(dec),
        "kappa_decided_only": kappa([verdict[i] for i in dec], [labels[i] for i in dec])
        if dec
        else None,
    }


def main():
    d, out = Path(sys.argv[1]), Path(sys.argv[2])
    dev = {**ratings("e5"), **ratings("e5r3")}
    held = ratings("e5p")
    res: dict = {"claude_ratings": {"dev": len(dev), "heldout": len(held)}}
    second = (
        RES / "e5p_ratings_claude_b.csv"
    )  # the independent second Claude rater, same sheet and tree
    held_b = {}
    if second.exists() and held:
        key = json.loads((RES / "e5p_rating_key_DO_NOT_OPEN.json").read_text())
        held_b = {
            key[r["n"]]: r["feasibility_0_2"] != "0"
            for r in csv.DictReader(second.open())
        }
        ids = [i for i in held if i in held_b]
        a, b = [held[i] for i in ids], [held_b[i] for i in ids]
        res["claude_vs_second_rater"] = {
            "n": len(ids),
            "kappa": kappa(a, b),
            "kappa_95ci": boot_ci(a, b),
            "agree": round(float(np.mean(np.array(a) == np.array(b))), 3),
            "invalid_claude": int(sum(not x for x in a)),
            "invalid_second": int(sum(not x for x in b)),
        }
    verdicts = {}
    for j in JUDGES:
        f = d / f"r_physics_{j}.jsonl"
        if not f.exists():
            continue
        rows = [json.loads(x) for x in f.open()]
        v = {r["id"]: r["valid"] for r in rows}
        verdicts[j] = v
        both = [r for r in rows if r["half_a"] is not None and r["half_b"] is not None]
        answers = [a for r in rows for a in r["answers"]]
        no = {k: 0 for k, _ in rc.PHYSICS_QUESTIONS}
        for a in answers:
            if rc.physics_tree(a)[0] is False:
                for k in no:
                    no[k] += str(a.get(k, "")).strip().lower() == "no"
        res[j] = {
            "rows": len(rows),
            "unreadable_answers": round(
                sum(r["unreadable"] for r in rows) / max(len(answers), 1), 4
            ),
            "undecided": round(float(np.mean([r["valid"] is None for r in rows])), 4),
            "called_valid": round(
                float(np.mean([r["valid"] is True for r in rows])), 4
            ),
            "feasibility_2": round(
                float(np.mean([r["feasibility"] == 2 for r in rows])), 4
            ),
            "unanimous": round(
                float(
                    np.mean([r["agree"] == 1.0 for r in rows if r["agree"] is not None])
                ),
                4,
            ),
            "half_split_flip_rate": round(
                float(np.mean([r["half_a"] != r["half_b"] for r in both])), 4
            )
            if both
            else None,
            "no_answers_by_question": no,
            "vs_claude_dev": against(dev, v),
            "vs_claude_heldout": against(held, v),
            "vs_second_rater_heldout": against(held_b, v),
            "by_set": {
                s: round(
                    float(np.mean([r["valid"] is True for r in rows if r["set"] == s])),
                    4,
                )
                for s in sorted({r["set"] for r in rows})
            },
        }
    if len(verdicts) == 2:
        a, b = (verdicts[j] for j in JUDGES)
        ids = [i for i in a if a[i] is not None and b.get(i) is not None]
        res["judge_vs_judge"] = {
            "decided_by_both": len(ids),
            "kappa": kappa([a[i] for i in ids], [b[i] for i in ids]) if ids else None,
        }
        panel = {
            i: (a[i] if a[i] == b.get(i) else None) for i in a
        }  # both judges must agree
        res["panel_both_agree"] = {
            "vs_claude_dev": against(dev, panel),
            "vs_claude_heldout": against(held, panel),
        }
    old = d / "r_judge_gpt-oss-120b.jsonl"
    if old.exists():
        ov = {r["id"]: r["physics_valid"] for r in map(json.loads, old.open())}
        res["old_check_gpt-oss"] = {
            "vs_claude_dev": against(dev, ov),
            "vs_claude_heldout": against(held, ov),
        }
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
