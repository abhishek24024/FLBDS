#!/usr/bin/env python3
"""E5-R: compare novelty pipeline J (judge reads retrieved papers) with G (function-effect graph lookup).

Rules and pass marks: docs/v12/experiments.md, E5-R (written before any score).
Usage: uv run --no-project --with scikit-learn --with numpy python scripts/v12/r_compare.py DATA_DIR OUT.json
DATA_DIR: r_normalised.jsonl, r_judge_*.jsonl, r_graph_*.jsonl, r_dated.jsonl, e5_concepts_with_prior_art.jsonl,
          e5_controls_with_prior_art.jsonl; Claude's ratings are read from docs/v12/results.
"""

from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
import r_common as rc
from e5_analyse import says_known

OSS, QWEN = "gpt-oss-120b", "Qwen3-VL-32B-Instruct-FP8"
SOURCES = ("NONE", "NATURE", "ORG_KNOWN", "ORG_FAR", "PRINCIPLE_FAR")


def jl(p: Path) -> list[dict]:
    return [json.loads(x) for x in p.open()] if p.exists() else []


def kappa(a, b) -> float:
    a, b = np.array(a, bool), np.array(b, bool)
    po = (a == b).mean()
    pe = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return round(float((po - pe) / (1 - pe)), 3) if pe < 1 else float("nan")


def claude_labels(heldout: bool = False) -> tuple[dict[str, bool], dict[str, bool]]:
    """Claude's ratings: physically valid?, and (for valid ones) judged known = same effect as known work.
    heldout=True: the E5-R3 held-out ratings only."""
    res = ROOT / "docs/v12/results"
    valid, known = {}, {}
    if heldout:
        key = json.loads((res / "e5r3_rating_key_DO_NOT_OPEN.json").read_text())
        for r in csv.DictReader((res / "e5r3_ratings_claude.csv").open()):
            i = key[r["n"]]
            valid[i] = r["feasibility_0_2"] != "0"
            if valid[i]:
                known[i] = int(r["novelty_0_6"]) < 3
        return valid, known
    key = json.loads((res / "e5_rating_key_DO_NOT_OPEN.json").read_text())
    for r in csv.DictReader((res / "e5_ratings_claude.csv").open()):
        i = key[r["n"]]
        valid[i] = r["feasibility_0_2"] != "0"
        if valid[i]:
            known[i] = int(r["novelty_0_6"]) < 3
    for r in csv.DictReader((res / "e5_ratings_claude_qwen_candidates.csv").open()):
        valid[r["id"]] = r["verdict"] != "wrong physics"
        if r["verdict"] == "known":
            known[r["id"]] = True
    return valid, known


def style_auc(texts: list[str], is_control: list[bool]) -> float:
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import cross_val_predict

    x = TfidfVectorizer(min_df=2, ngram_range=(1, 2), sublinear_tf=True).fit_transform(
        texts
    )
    y = np.array(is_control, int)
    p = cross_val_predict(
        LogisticRegression(max_iter=2000, class_weight="balanced"),
        x,
        y,
        cv=5,
        method="predict_proba",
    )[:, 1]
    from sklearn.metrics import roc_auc_score

    return round(float(roc_auc_score(y, p)), 3)


def main():
    d, out = Path(sys.argv[1]), Path(sys.argv[2])
    rows = {
        r["id"]: {**r, "set": s}
        for s, f in (
            ("concepts", "e5_concepts_with_prior_art.jsonl"),
            ("controls", "e5_controls_with_prior_art.jsonl"),
            ("dated", "r_dated.jsonl"),
            ("dated", "r_dated_heldout.jsonl"),
        )
        for r in jl(d / f)
    }
    norm = {x["id"]: x["norm"] for x in jl(d / "r_normalised.jsonl")}
    J = {t: {x["id"]: x for x in jl(d / f"r_judge_{t}.jsonl")} for t in (OSS, QWEN)}
    papers = defaultdict(list)
    for p in jl(d / f"r_graph_papers_{OSS}.jsonl"):
        papers[p["requirement"]].append(p)
    ceff = {  # round 3 tags a list of effects, rounds 1-2 one effect
        x["id"]: x.get("effects", x.get("effect"))
        for x in jl(d / f"r_graph_concepts_{OSS}.jsonl")
    }
    ids = [i for i in rows if i in norm and norm[i] and i in J[OSS] and i in ceff]

    def shared_ok(
        i,
    ):  # physics check, feasibility and fit: the same for both pipelines (gpt-oss)
        j = J[OSS][i]
        return j["physics_valid"] and j["feasibility"] == 2 and (j["fit"] or 0) >= 1

    def g_novel(i):
        r = rows[i]
        ps = papers[r["requirement"]]
        if r["set"] == "dated":
            ps = [p for p in ps if p.get("year") and p["year"] < r["before_year"]]
        return rc.novel_g(ceff[i], ps)

    def j_novel(t):
        return lambda i: (
            None
            if i not in J[t] or J[t][i]["novelty"] is None
            else J[t][i]["novelty"] >= 3
        )

    variants = {
        "J_gpt-oss": j_novel(OSS),
        "J_qwen": j_novel(QWEN),
        "J_both": lambda i: (
            None
            if j_novel(OSS)(i) is None or j_novel(QWEN)(i) is None
            else j_novel(OSS)(i) and j_novel(QWEN)(i)
        ),
        "G_graph": g_novel,
    }
    valid_c, known_c = claude_labels()
    valid_h, known_h = claude_labels(heldout=True)
    res: dict = {
        "n_rows": len(ids),
        "unreadable_rewrite": sum(1 for i in rows if not norm.get(i)),
    }
    res["shared_physics_vs_claude"] = {
        "n": len([i for i in valid_c if i in J[OSS]]),
        "kappa": kappa(
            [J[OSS][i]["physics_valid"] for i in valid_c if i in J[OSS]],
            [valid_c[i] for i in valid_c if i in J[OSS]],
        ),
        "agree": round(
            float(
                np.mean(
                    [
                        J[OSS][i]["physics_valid"] == valid_c[i]
                        for i in valid_c
                        if i in J[OSS]
                    ]
                )
            ),
            3,
        ),
    }
    res["shared_physics_vs_claude_heldout"] = {
        "n": len([i for i in valid_h if i in J[OSS]]),
        "kappa": kappa(
            [J[OSS][i]["physics_valid"] for i in valid_h if i in J[OSS]],
            [valid_h[i] for i in valid_h if i in J[OSS]],
        ),
        "agree": round(
            float(np.mean([J[OSS][i]["physics_valid"] == valid_h[i] for i in valid_h if i in J[OSS]])), 3
        ),
    }
    sets = {
        s: [i for i in ids if rows[i]["set"] == s]
        for s in ("concepts", "controls", "dated")
    }
    def split(i):
        return rows[i].get("split", "dev")

    pos = [i for i in sets["dated"] if rows[i]["source"] == "NEW_EFFECT" and split(i) == "dev"]
    neg = [i for i in sets["dated"] if rows[i]["source"] == "INCREMENTAL" and split(i) == "dev"]
    pos_h = [i for i in sets["dated"] if rows[i]["source"] == "NEW_EFFECT" and split(i) == "heldout"]
    neg_h = [i for i in sets["dated"] if rows[i]["source"] == "INCREMENTAL" and split(i) == "heldout"]
    comp = {}
    for name, f in variants.items():
        v = {i: f(i) for i in ids}
        fn = {i: bool(v[i]) and shared_ok(i) for i in ids}
        ck = [i for i in known_c if i in v]
        ckh = [i for i in known_h if known_h[i] and i in v]
        comp[name] = {
            "heldout": {
                "new_effect_called_novel": f"{sum(bool(v[i]) for i in pos_h)} of {len(pos_h)}",
                "new_effect_undecided": sum(v[i] is None for i in pos_h),
                "incremental_called_novel": f"{sum(bool(v[i]) for i in neg_h)} of {len(neg_h)}",
                "incremental_undecided": sum(v[i] is None for i in neg_h),
                "claude_known_called_novel": f"{sum(bool(v[i]) for i in ckh)} of {len(ckh)}",
                "claude_known_called_novel_rate": round(float(np.mean([bool(v[i]) for i in ckh])), 3)
                if ckh
                else None,
                "claude_known_undecided": sum(v[i] is None for i in ckh),
                "dated_detail": {i.split("/")[-1]: v[i] for i in pos_h + neg_h},
            },
            "controls_feasible_and_novel": round(
                float(np.mean([fn[i] for i in sets["controls"]])), 4
            ),
            "controls_feasible_and_novel_no_memory": None,
            "incremental_called_novel": f"{sum(bool(v[i]) for i in neg)} of {len(neg)}",
            "new_effect_called_novel": f"{sum(bool(v[i]) for i in pos)} of {len(pos)}",
            "new_effect_undecided": sum(v[i] is None for i in pos),
            "claude_known_called_novel": f"{sum(bool(v[i]) for i in ck)} of {len(ck)}",
            "claude_known_called_novel_rate": round(
                float(np.mean([bool(v[i]) for i in ck])), 3
            )
            if ck
            else None,
            "concepts_undecided": round(
                float(np.mean([v[i] is None for i in sets["concepts"]])), 3
            ),
            "concepts_novel": round(
                float(np.mean([bool(v[i]) for i in sets["concepts"]])), 3
            ),
            "concepts_feasible_and_novel": round(
                float(np.mean([fn[i] for i in sets["concepts"]])), 4
            ),
            "by_source_feasible_and_novel": {
                s: round(
                    float(
                        np.mean(
                            [fn[i] for i in sets["concepts"] if rows[i]["source"] == s]
                        )
                    ),
                    4,
                )
                for s in SOURCES
            },
            "feasible_and_novel_ids": [i for i in sets["concepts"] if fn[i]],
            "dated_detail": {i.split("/")[-1]: v[i] for i in pos + neg},
        }
        if name.startswith(
            "J"
        ):  # with the memory check (E5's rule), for comparison with E5
            tj = (
                [OSS]
                if name == "J_gpt-oss"
                else [QWEN]
                if name == "J_qwen"
                else [OSS, QWEN]
            )
            comp[name]["controls_feasible_and_novel_no_memory"] = comp[name][
                "controls_feasible_and_novel"
            ]
            comp[name]["controls_feasible_and_novel"] = round(
                float(
                    np.mean(
                        [
                            fn[i]
                            and not any(
                                says_known(J[t][i]["known"]) for t in tj if i in J[t]
                            )
                            for i in sets["controls"]
                        ]
                    )
                ),
                4,
            )
    res["pipelines"] = comp
    a = [variants["J_both"](i) for i in sets["concepts"]]
    b = [variants["G_graph"](i) for i in sets["concepts"]]
    both = [(x, y) for x, y in zip(a, b) if x is not None and y is not None]
    res["J_vs_G_on_concepts"] = {
        "decided_by_both": len(both),
        "agree": round(float(np.mean([x == y for x, y in both])), 3) if both else None,
        "kappa": kappa([x for x, _ in both], [y for _, y in both]) if both else None,
    }
    res["graph"] = {
        "papers": sum(len(v) for v in papers.values()),
        "serving_function": sum(p["serves"] for v in papers.values() for p in v),
        "papers_with_off_list_effect": sum(
            any(e.startswith(rc.OTHER) for e in p["effects"])
            for v in papers.values()
            for p in v
        ),
        "concepts_off_list": round(
            float(
                np.mean(
                    [
                        all(e.startswith(rc.OTHER) for e in ([ceff[i]] if isinstance(ceff[i], str) else ceff[i]))
                        for i in ids
                    ]
                )
            ),
            3,
        ),
        "concepts_with_two_effects": round(
            float(np.mean([not isinstance(ceff[i], str) and len(ceff[i]) == 2 for i in ids])), 3
        ),
    }
    ctl = sets["controls"] + sets["concepts"]
    raw = [
        " ".join(str(v) for v in rc.concept_view(rows[i]["concept"]).values())
        for i in ctl
    ]
    new = [rc.show(norm[i]) for i in ctl]
    lab = [rows[i]["set"] == "controls" for i in ctl]
    res["style_auc"] = {
        "before_rewrite": style_auc(raw, lab),
        "after_rewrite": style_auc(new, lab),
    }
    # diagnostic (E5-R2): generated concepts resampled to the controls' requirement mix, so topic does not leak
    import random

    rnd = random.Random(5)
    by_req = defaultdict(list)
    for i in sets["concepts"]:
        by_req[rows[i]["requirement"]].append(i)
    matched = [rnd.choice(by_req[rows[i]["requirement"]]) for i in sets["controls"] for _ in range(3)]
    mix = sets["controls"] + matched
    res["style_auc"]["after_rewrite_requirement_matched"] = style_auc(
        [rc.show(norm[i]) for i in mix], [rows[i]["set"] == "controls" for i in mix])
    out.write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "pipelines"}, indent=1))
    for k, v in comp.items():
        print(
            k,
            json.dumps(
                {x: y for x, y in v.items() if x not in ("feasible_and_novel_ids",)}
            ),
        )


if __name__ == "__main__":
    main()
