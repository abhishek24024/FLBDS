#!/usr/bin/env python3
"""Build the small human-rating packet (docs/v12/human_review/).

Part A (physics): 24 concepts drawn with a fixed seed from the 100 held-out E5-P concepts, which the AI rater, a second
AI rater and the physics judges have already rated. Humans rate them with the same five-question tree.
Part B (novelty): 8 concepts drawn with a fixed seed from the 39 flagged concepts (C1) that the blind second AI rater
rated physically valid (physics >= 1). Humans do a short prior-art search for each.

Items are renumbered and shuffled, so a sheet number says nothing about the source, the judge verdicts or the AI
ratings. The key (sheet number -> concept id) goes to the coordinator only.
Usage: python scripts/v12/human_build_packet.py
"""

from __future__ import annotations

import csv
import json
import random
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RES = ROOT / "docs/v12/results"
OUT = ROOT / "docs/v12/human_review"
SEED = 2026
N_A, N_B = 24, 8


def part_a(rng: random.Random) -> tuple[list[dict], dict[str, str]]:
    rows = list(csv.DictReader(open(RES / "e5p_rating_sheet.csv", newline="")))
    key = json.loads((RES / "e5p_rating_key_DO_NOT_OPEN.json").read_text())
    pick = rng.sample(rows, N_A)
    out, k = [], {}
    for i, r in enumerate(pick, 1):
        k[f"A{i}"] = key[r["n"]]
        out.append({"item": f"A{i}", **{c: r[c] for c in r if c != "n"}})
    return out, k


def part_b(rng: random.Random) -> tuple[str, dict[str, str]]:
    text = (RES / "n39/concepts.md").read_text()
    blocks = {
        int(m.group(1)): m.group(2).strip()
        for m in re.finditer(r"## Concept (\d+)\n(.*?)(?=\n## Concept |\Z)", text, re.DOTALL)
    }
    review = {
        int(r["n"]): r for r in csv.DictReader(open(RES / "n39/review.csv", newline=""))
    }
    key = json.loads((RES / "n39/key.json").read_text())
    valid = sorted(n for n, r in review.items() if int(r["physics"]) >= 1)
    pick = rng.sample(valid, N_B)
    parts, k = (
        [
            "# Part B: is the idea new?\n",
            "Each item gives a requirement and one design idea that answers it. Numbers are in SI units.\n",
        ],
        {},
    )
    for i, n in enumerate(pick, 1):
        k[f"B{i}"] = key[str(n)]
        parts.append(f"## Item B{i}\n{blocks[n]}\n")
    return "\n".join(parts), k


def main() -> None:
    rng = random.Random(SEED)
    OUT.mkdir(parents=True, exist_ok=True)
    a, ka = part_a(rng)
    with open(OUT / "sheet_A_physics.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(a[0]))
        w.writeheader()
        w.writerows(a)
    b, kb = part_b(rng)
    (OUT / "sheet_B_novelty.md").write_text(b)
    with open(OUT / "answers_A_template.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "item",
                "mechanism",
                "applies",
                "direction",
                "conservation",
                "size",
                "difficult",
                "feasibility_0_2",
                "reason",
            ]
        )
        for r in a:
            w.writerow([r["item"], "", "", "", "", "", "", "", ""])
    with open(OUT / "answers_B_template.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(
            [
                "item",
                "works_0_2",
                "verdict",
                "closest_prior_art_link",
                "minutes_spent",
                "note",
            ]
        )
        for i in range(1, N_B + 1):
            w.writerow([f"B{i}", "", "", "", "", ""])
    (OUT / "key_COORDINATOR_ONLY.json").write_text(
        json.dumps({"seed": SEED, **ka, **kb}, indent=1) + "\n"
    )
    print(f"wrote {N_A} part-A and {N_B} part-B items to {OUT}")


if __name__ == "__main__":
    main()
