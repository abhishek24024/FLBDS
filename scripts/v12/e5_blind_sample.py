#!/usr/bin/env python3
"""E5 check: a blinded rating sheet (60 concepts) for human coders, stratified before any score is used.

10 concepts from each of the 5 sources and 10 known-solution controls, shuffled; the key is a separate file that the
raters must not open. Usage: python scripts/v12/e5_blind_sample.py CONCEPTS.jsonl CONTROLS.jsonl OUT_DIR
"""

from __future__ import annotations

import csv
import json
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from flbds.v11.problems import PROBLEMS

PER = 10
SHOWN = ("title", "description", "action", "effect", "phenomenon", "organs", "parts")


def sample(rows: list[dict], seed: int) -> list[dict]:
    """PER rows per source, each from a different requirement; order shuffled."""
    rnd = random.Random(seed)
    by: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        by[r["source"]].append(r)
    out = []
    for s in sorted(by):
        rnd.shuffle(by[s])
        seen: set[str] = set()
        for r in by[s]:
            if r["requirement"] not in seen and len(seen) < PER:
                seen.add(r["requirement"])
                out.append(r)
    rnd.shuffle(out)
    return out


def main():
    rows = [json.loads(x) for f in sys.argv[1:3] for x in open(f)]
    out = Path(sys.argv[3])
    req = {p.id: f"{p.title}. {p.statement}" for p in PROBLEMS}
    pick = sample(rows, 11)
    with (out / "e5_rating_sheet.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(
            ["n", "requirement", *SHOWN,
             "known_solution (yes/no + link)", "novelty_0_to_6", "feasibility_0_1_2", "fit_0_1_2", "comment"]
        )
        for n, r in enumerate(pick, 1):
            w.writerow([n, req[r["requirement"]], *[r["concept"].get(k, "") for k in SHOWN], "", "", "", "", ""])
    (out / "e5_rating_key_DO_NOT_OPEN.json").write_text(
        json.dumps({n: r["id"] for n, r in enumerate(pick, 1)}, indent=1)
    )
    print(len(pick), "concepts")


if __name__ == "__main__":
    main()
