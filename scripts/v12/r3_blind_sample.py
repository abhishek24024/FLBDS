#!/usr/bin/env python3
"""E5-R3 held-out ratings: 12 generated concepts per source, drawn at random (seed 28) from concepts never rated
before. The sheet shows the concept text only; the key is a separate file opened only after the ratings are saved.

Usage: python scripts/v12/r3_blind_sample.py CONCEPTS.jsonl OUT_DIR
"""

from __future__ import annotations

import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from flbds.v11.problems import PROBLEMS

PER, SEED = 12, 28
SHOWN = ("title", "description", "action", "effect", "phenomenon", "organs", "parts")


def rated_before() -> set[str]:
    res = ROOT / "docs/v12/results"
    done = set(
        json.loads((res / "e5_rating_key_DO_NOT_OPEN.json").read_text()).values()
    )
    done |= {
        r["id"]
        for r in csv.DictReader((res / "e5_ratings_claude_qwen_candidates.csv").open())
    }
    return done


def main():
    rows = [json.loads(x) for x in open(sys.argv[1])]
    out = Path(sys.argv[2])
    done = rated_before()
    rnd = random.Random(SEED)
    by: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        if r["id"] not in done:
            by[r["source"]].append(r)
    pick = [r for s in sorted(by) for r in rnd.sample(by[s], PER)]
    rnd.shuffle(pick)
    req = {p.id: f"{p.title}. {p.statement}" for p in PROBLEMS}
    with (out / "e5r3_rating_sheet.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "requirement", *SHOWN])
        for n, r in enumerate(pick, 1):
            w.writerow(
                [n, req[r["requirement"]], *[r["concept"].get(k, "") for k in SHOWN]]
            )
    (out / "e5r3_rating_key_DO_NOT_OPEN.json").write_text(
        json.dumps({n: r["id"] for n, r in enumerate(pick, 1)}, indent=1)
    )
    print(len(pick), "concepts;", len(done), "excluded as rated before")


if __name__ == "__main__":
    main()
