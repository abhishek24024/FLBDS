#!/usr/bin/env python3
"""Blinded rating sets: PER generated concepts per source, drawn at random from concepts never rated before. The sheet
shows the concept text only; the key is a separate file opened only after the ratings are saved.

  E5-R3: python scripts/v12/r3_blind_sample.py CONCEPTS.jsonl OUT_DIR            (12 per source, seed 28, e5r3)
  E5-P:  python scripts/v12/r3_blind_sample.py CONCEPTS.jsonl OUT_DIR 20 29 e5p  (also excludes the e5r3 set)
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


def rated_before(prefix: str = "e5r3") -> set[str]:
    res = ROOT / "docs/v12/results"
    done = set(
        json.loads((res / "e5_rating_key_DO_NOT_OPEN.json").read_text()).values()
    )
    done |= {
        r["id"]
        for r in csv.DictReader((res / "e5_ratings_claude_qwen_candidates.csv").open())
    }
    for k in res.glob("e5*_rating_key_DO_NOT_OPEN.json"):  # later sets also skip every earlier one
        if k.name not in ("e5_rating_key_DO_NOT_OPEN.json", f"{prefix}_rating_key_DO_NOT_OPEN.json"):
            done |= set(json.loads(k.read_text()).values())
    return done


def main():
    rows = [json.loads(x) for x in open(sys.argv[1])]
    out = Path(sys.argv[2])
    per = int(sys.argv[3]) if len(sys.argv) > 3 else PER
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else SEED
    prefix = sys.argv[5] if len(sys.argv) > 5 else "e5r3"
    done = rated_before(prefix)
    rnd = random.Random(seed)
    by: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        if r["id"] not in done:
            by[r["source"]].append(r)
    pick = [r for s in sorted(by) for r in rnd.sample(by[s], per)]
    rnd.shuffle(pick)
    req = {p.id: f"{p.title}. {p.statement}" for p in PROBLEMS}
    with (out / f"{prefix}_rating_sheet.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["n", "requirement", *SHOWN])
        for n, r in enumerate(pick, 1):
            w.writerow(
                [n, req[r["requirement"]], *[r["concept"].get(k, "") for k in SHOWN]]
            )
    (out / f"{prefix}_rating_key_DO_NOT_OPEN.json").write_text(
        json.dumps({n: r["id"] for n, r in enumerate(pick, 1)}, indent=1)
    )
    print(len(pick), "concepts;", len(done), "excluded as rated before")


if __name__ == "__main__":
    main()
