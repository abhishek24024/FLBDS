#!/usr/bin/env python3
"""E5 calibration set (GPU): known solutions written in the same format as the generated concepts.

KNOWN       a pool paper restated as a concept; its own paper stays in the prior art, so the novelty score should be
            0-2 (a recreated solution). This measures how often the score calls an old idea new.
Usage: python scripts/v12/e5_controls.py --model PATH --pool POOL.json --out DIR [--per 4]
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from e5_generate import pj

from flbds.v11.problems import PROBLEMS


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--pool", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--per", type=int, default=12)
    a = ap.parse_args()
    from vllm import LLM, SamplingParams

    pool = json.loads(Path(a.pool).read_text())["pool"]
    rnd = random.Random(7)
    jobs = []
    for p in PROBLEMS:
        for d in rnd.sample(pool[p.id], min(a.per, len(pool[p.id]))):
            jobs.append(
                (
                    p,
                    d,
                    f"Requirement: {p.title}. {p.statement}\n\nPaper: {d['title']}\n{d['abstract']}\n\n"
                    'If this paper does not describe one specific technical solution for this kind of requirement, return {"concept": null}. '
                    "Otherwise describe its solution, in your own words and without mentioning the paper, as a design concept. "
                    'Return ONLY one JSON object: {"concept": {"title": "...", "description": "3-4 sentences", "action": "the function '
                    'achieved", "state_change": "...", "input": "...", "phenomenon": "...", "effect": "the physical law used", "organs": '
                    '"...", "parts": "...", "source_use": "none", "search_query": "6-10 keywords"}}',
                )
            )
    llm = LLM(model=a.model, max_model_len=8192, gpu_memory_utilization=0.88)
    outs = llm.chat(
        [[{"role": "user", "content": j[2]}] for j in jobs],
        [
            SamplingParams(temperature=0.3, max_tokens=900, seed=400 + i)
            for i in range(len(jobs))
        ],
    )
    rows = []
    for (p, d, _), o in zip(jobs, outs):
        c = (pj(o.outputs[0].text) or {}).get("concept")
        if isinstance(c, dict):
            rows.append(
                {
                    "id": f"{p.id}/KNOWN/{d['id'].split('/')[-1]}",
                    "requirement": p.id,
                    "source": "KNOWN",
                    "seed": 0,
                    "organism": None,
                    "from_paper": d["id"],
                    "concept": c,
                }
            )
    out = Path(a.out) / "e5_controls.jsonl"
    out.write_text("\n".join(json.dumps(r) for r in rows) + "\n")
    print(
        f"{len(jobs)} papers, {len(rows)} known-solution concepts -> {out}", flush=True
    )


if __name__ == "__main__":
    main()
