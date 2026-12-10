#!/usr/bin/env python3
"""E5 analysis. Rules fixed in docs/v12/experiments.md (E5) before scoring.
Usage: python scripts/v12/e5_analyse.py CONCEPTS.jsonl SCORES_DIR OUT.json"""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from analyse_v12 import boot, holm, signflip
from e5_retrieve import Tfidf, concept_text

JUDGES = ("phi-4", "Qwen3-VL-32B-Instruct-FP8")
SOURCES = ("NONE", "NATURE", "ORG_KNOWN", "ORG_FAR", "PRINCIPLE_FAR")
NONE_WORDS = ("", "none", "null", "n/a", "unknown", "none known", "no")


BIO = re.compile(
    r"bio-?mim|bio-?inspir|biological|inspired by|nature|organism|animal|plant|insect|beetle|shark|lotus|gecko|leaf|"
    r"moth|cactus|spider|bird", re.I)  # words that can reveal the source to a judge (added before scores were seen)


def shows_biology(c: dict) -> bool:
    return bool(BIO.search(" ".join(str(c.get(k, "")) for k in (
        "title", "description", "action", "effect", "phenomenon", "organs", "parts"))))


def says_known(x) -> bool:
    return str(x or "").strip().lower().rstrip(".") not in NONE_WORDS


def load(d: Path, s: str) -> dict[str, dict[str, dict]]:
    out: dict[str, dict[str, dict]] = defaultdict(dict)
    for j in JUDGES:
        for line in (d / f"e5_scores_{s}_{j}.jsonl").open():
            r = json.loads(line)
            out[r["id"]][j] = r
    return out


def new(r: dict) -> bool:
    return r["novelty"] is not None and r["novelty"] >= 3


def feasible_and_novel(js: dict) -> bool:
    return len(js) == 2 and all(
        new(r) and r["feasibility"] == 2 and (r["fit"] or 0) >= 1 and not says_known(r["known"])
        for r in js.values()
    )


def kappa(a, b) -> float:
    a, b = np.array(a, bool), np.array(b, bool)
    po = (a == b).mean()
    pe = a.mean() * b.mean() + (1 - a.mean()) * (1 - b.mean())
    return float((po - pe) / (1 - pe)) if pe < 1 else float("nan")


def summary(sc: dict, ids: list[str]) -> dict:
    o = {"n": len(ids), "feasible_and_novel": round(float(np.mean([feasible_and_novel(sc[i]) for i in ids])), 4)}
    for j in JUDGES:
        rs = [sc[i][j] for i in ids]
        nv = [r["novelty"] for r in rs if r["novelty"] is not None]
        o[j] = {
            "parsed": round(float(np.mean([r["parsed"] for r in rs])), 3),
            "novelty_unknown": round(1 - len(nv) / len(rs), 3),
            "novelty_mean": round(float(np.mean(nv)), 2) if nv else None,
            "novelty_hist_0_6": [int(sum(v == k for v in nv)) for k in range(7)],
            "novel_ge3": round(float(np.mean([new(r) for r in rs])), 3),
            "known_to_judge": round(float(np.mean([says_known(r["known"]) for r in rs])), 3),
            "feasible_2": round(float(np.mean([r["feasibility"] == 2 for r in rs])), 3),
            "fit_ge1": round(float(np.mean([(r["fit"] or 0) >= 1 for r in rs])), 3),
        }
    a, b = [new(sc[i][JUDGES[0]]) for i in ids], [new(sc[i][JUDGES[1]]) for i in ids]
    o["judges_agree_novel"] = round(float(np.mean(np.array(a) == np.array(b))), 3)
    o["kappa_novel"] = round(kappa(a, b), 3)
    return o


def main():
    cfile, d, ofile = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    concepts = {r["id"]: r for r in map(json.loads, cfile.open())}
    sc, ctl = load(d, "concepts"), load(d, "controls")
    ids = [i for i in concepts if len(sc[i]) == 2]
    neutral = [i for i in ids if not shows_biology(concepts[i]["concept"])]
    res: dict = {"all": summary(sc, ids), "controls_known_solutions": summary(ctl, [i for i in ctl if len(ctl[i]) == 2])}
    res["by_source"] = {s: summary(sc, [i for i in ids if concepts[i]["source"] == s]) for s in SOURCES}
    res["no_biology_words"] = {
        s: {"n": len(x), "feasible_and_novel": round(float(np.mean([feasible_and_novel(sc[i]) for i in x])), 4)}
        for s in SOURCES if (x := [i for i in neutral if concepts[i]["source"] == s])}
    # without the generator-family judge and without the memory check, to see what drives the result
    res["sensitivity"] = {
        s: {
            "phi4_only_novel_feasible": round(float(np.mean([
                new(sc[i]["phi-4"]) and sc[i]["phi-4"]["feasibility"] == 2 for i in ids if concepts[i]["source"] == s])), 3),
            "both_novel_feasible_ignoring_known": round(float(np.mean([
                all(new(r) and r["feasibility"] == 2 for r in sc[i].values()) for i in ids if concepts[i]["source"] == s])), 3),
        }
        for s in SOURCES
    }

    def per_req(s, f):
        g = defaultdict(list)
        for i in ids:
            if concepts[i]["source"] == s:
                g[concepts[i]["requirement"]].append(float(f(sc[i])))
        return {k: float(np.mean(v)) for k, v in g.items()}

    tests = {}
    for name, (x, y) in {"ORG_FAR vs NONE": ("ORG_FAR", "NONE"), "ORG_FAR vs NATURE": ("ORG_FAR", "NATURE"),
                         "ORG_FAR vs PRINCIPLE_FAR": ("ORG_FAR", "PRINCIPLE_FAR")}.items():
        a, b = per_req(x, feasible_and_novel), per_req(y, feasible_and_novel)
        diff = [a[k] - b[k] for k in sorted(a)]
        tests[name] = {"units": len(diff), "a": round(float(np.mean(list(a.values()))), 4), "b": round(float(np.mean(list(b.values()))), 4),
                       "diff": round(float(np.mean(diff)), 4), "ci": boot(diff), "p": round(signflip(diff), 4)}
    hp = holm({k: v["p"] for k, v in tests.items()})
    for k in tests:
        tests[k]["p_holm"] = hp[k]
    res["confirmatory"] = tests
    # distinct concepts: near-duplicates (TF-IDF cosine >= 0.5) within a requirement, across all sources
    dis = {}
    for q in sorted({c["requirement"] for c in concepts.values()}):
        cs = [i for i in ids if concepts[i]["requirement"] == q]
        t = Tfidf([concept_text(concepts[i]["concept"]) for i in cs])
        kept: list[int] = []
        for n in range(len(cs)):
            v = t.vec[n]
            if all(sum(x * t.vec[m].get(w, 0.0) for w, x in v.items()) < 0.5 for m in kept):
                kept.append(n)
        dis[q] = {"concepts": len(cs), "distinct": len(kept),
                  "distinct_feasible_and_novel": sum(feasible_and_novel(sc[cs[n]]) for n in kept)}
    res["distinct"] = {"per_requirement": dis, "concepts": sum(v["concepts"] for v in dis.values()),
                       "distinct": sum(v["distinct"] for v in dis.values()),
                       "distinct_feasible_and_novel": sum(v["distinct_feasible_and_novel"] for v in dis.values())}
    res["feasible_and_novel_list"] = [
        {"id": i, "title": concepts[i]["concept"].get("title"), "effect": concepts[i]["concept"].get("effect")}
        for i in ids if feasible_and_novel(sc[i])]
    ofile.write_text(json.dumps(res, indent=1))
    print(json.dumps({k: v for k, v in res.items() if k != "feasible_and_novel_list"}, indent=1)[:9000])
    print(len(res["feasible_and_novel_list"]), "feasible and novel")


if __name__ == "__main__":
    main()
