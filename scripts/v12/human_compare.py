#!/usr/bin/env python3
"""Compare the human ratings (docs/v12/human_review/answers/) with the AI raters and the physics judge.

Run only after every human answer file is saved and its SHA-256 recorded (see docs/v12/human_review/COORDINATOR.md).
Files: answers/<rater>_A.csv and answers/<rater>_B.csv, in the template formats.
Part A: physically valid = feasibility 1 or 2. Cohen's kappa (bootstrap 95% CI) for human-human, human-AI rater,
human-second AI rater and human-judge (gpt-oss-120b; undecided counts as not valid, as in the paper).
Part B: counts of "new" / "known" / "cannot tell" per rater, next to the blind second AI rater's verdicts.
With 24 and 8 items the intervals are wide; report them as a spot check, not a reliability study.
Usage: python scripts/v12/human_compare.py [OUT.json]
"""

from __future__ import annotations

import csv
import json
import random
import sys
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "docs/v12/results"
HR = ROOT / "docs/v12/human_review"


def kappa(a: list[bool], b: list[bool]) -> float | None:
    n = len(a)
    if n == 0:
        return None
    po = sum(x == y for x, y in zip(a, b)) / n
    pa, pb = sum(a) / n, sum(b) / n
    pe = pa * pb + (1 - pa) * (1 - pb)
    return None if pe == 1 else (po - pe) / (1 - pe)


def boot(a: list[bool], b: list[bool], reps: int = 2000) -> list[float] | None:
    rng = random.Random(0)
    ks = []
    for _ in range(reps):
        s = [rng.randrange(len(a)) for _ in a]
        k = kappa([a[i] for i in s], [b[i] for i in s])
        if k is not None:
            ks.append(k)
    if not ks:
        return None
    ks.sort()
    return [round(ks[int(0.025 * len(ks))], 3), round(ks[int(0.975 * len(ks)) - 1], 3)]


def pair(a: dict[str, bool], b: dict[str, bool]) -> dict:
    ids = sorted(set(a) & set(b))
    x, y = [a[i] for i in ids], [b[i] for i in ids]
    k = kappa(x, y)
    return {
        "n": len(ids),
        "agree": sum(p == q for p, q in zip(x, y)),
        "kappa": None if k is None else round(k, 3),
        "kappa_95ci": boot(x, y),
    }


def main() -> None:
    key = json.loads((HR / "key_COORDINATOR_ONLY.json").read_text())
    e5p_key = json.loads((RES / "e5p_rating_key_DO_NOT_OPEN.json").read_text())
    id_to_e5p = {v: k for k, v in e5p_key.items()}

    def ai(path: Path) -> dict[str, bool]:
        rows = {r["n"]: r for r in csv.DictReader(open(path, newline=""))}
        return {
            item: int(rows[id_to_e5p[cid]]["feasibility_0_2"]) >= 1
            for item, cid in key.items()
            if item.startswith("A")
        }

    judge_raw = {}
    for line in open(RES / "p/r_physics_gpt-oss-120b.jsonl"):
        r = json.loads(line)
        judge_raw[r["id"]] = r["valid"] is True or r["valid"] == "True"
    refs = {
        "AI rater": ai(RES / "e5p_ratings_claude.csv"),
        "second AI rater": ai(RES / "e5p_ratings_claude_b.csv"),
        "judge gpt-oss-120b": {
            i: judge_raw[c]
            for i, c in key.items()
            if i.startswith("A") and c in judge_raw
        },
    }

    humans_a, humans_b = {}, {}
    for f in sorted((HR / "answers").glob("*_A.csv")):
        humans_a[f.stem[:-2]] = {
            r["item"]: int(r["feasibility_0_2"]) >= 1
            for r in csv.DictReader(open(f, newline=""))
        }
    for f in sorted((HR / "answers").glob("*_B.csv")):
        humans_b[f.stem[:-2]] = {
            r["item"]: r for r in csv.DictReader(open(f, newline=""))
        }

    out: dict = {"part_A_physically_valid": {}, "part_B_novelty": {}}
    for h1, h2 in combinations(humans_a, 2):
        out["part_A_physically_valid"][f"{h1} vs {h2}"] = pair(
            humans_a[h1], humans_a[h2]
        )
    for h, lab in humans_a.items():
        for name, ref in refs.items():
            out["part_A_physically_valid"][f"{h} vs {name}"] = pair(lab, ref)
    out["part_A_physically_valid"]["AI rater vs judge (same items)"] = pair(
        refs["AI rater"], refs["judge gpt-oss-120b"]
    )

    n39 = {r["n"]: r for r in csv.DictReader(open(RES / "n39/review.csv", newline=""))}
    n39_key = {v: k for k, v in json.loads((RES / "n39/key.json").read_text()).items()}
    ai_b = {i: n39[n39_key[c]] for i, c in key.items() if i.startswith("B")}
    for h, rows in humans_b.items():
        verdicts = [rows[i]["verdict"].strip().lower() for i in sorted(rows)]
        out["part_B_novelty"][h] = {v: verdicts.count(v) for v in sorted(set(verdicts))}
    out["part_B_novelty"]["second AI rater (novel)"] = {
        v: sum(r["novel"] == v for r in ai_b.values()) for v in ("yes", "no", "unsure")
    }
    out["part_B_novelty"]["per item"] = {
        i: {
            "AI physics": ai_b[i]["physics"],
            "AI novel": ai_b[i]["novel"],
            **{h: humans_b[h][i]["verdict"] for h in humans_b},
        }
        for i in sorted(ai_b)
    }
    text = json.dumps(out, indent=1)
    print(text)
    if len(sys.argv) > 1:
        Path(sys.argv[1]).write_text(text + "\n")


if __name__ == "__main__":
    main()
