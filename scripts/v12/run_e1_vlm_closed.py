#!/usr/bin/env python3
"""E1, fair comparison (GPU): the vision-language model alone, given the same candidate names the species-recognition
model ranks (all of them, in an order shuffled per photo and seed). run_e1_vlm.py compared an open question with a
closed list that contains the right answer, which favours the closed list.

Condition VLM_CLOSED. Usage: python scripts/v12/run_e1_vlm_closed.py --model PATH --photos DIR --bioclip FILE --out DIR
"""

from __future__ import annotations

import argparse
import base64
import json
import random
from pathlib import Path

from run_e1_vlm import pj


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--photos", required=True)
    ap.add_argument("--bioclip", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seeds", type=int, default=3)
    a = ap.parse_args()
    from vllm import LLM, SamplingParams

    pdir = Path(a.photos)
    data = json.loads(Path(a.bioclip).read_text())
    names = sorted(
        set(data["candidates"])
    )  # fail loudly if the candidate list is not stored
    llm = LLM(
        model=a.model,
        max_model_len=8192,
        gpu_memory_utilization=0.88,
        limit_mm_per_prompt={"image": 1},
    )
    jobs = []
    for r in data["results"]:
        raw = (pdir / "photos" / r["file"]).read_bytes()
        url = "data:image/jpeg;base64," + base64.b64encode(raw).decode()
        for s in range(a.seeds):
            order = names[:]
            random.Random(f"{r['file']}-{s}").shuffle(order)
            text = (
                "These are the candidate names for the organism in this photo, in no particular order: "
                + "; ".join(order)
                + '. Choose the correct one, or answer "none" if none fits. Return ONLY one JSON object: '
                '{"scientific_name": "<one candidate or none>", "confidence": 0-1}'
            )
            content = [
                {"type": "image_url", "image_url": {"url": url}},
                {"type": "text", "text": text},
            ]
            jobs.append((r, s, [{"role": "user", "content": content}]))
    outs = llm.chat(
        [j[2] for j in jobs],
        [
            SamplingParams(temperature=0.7, top_p=0.9, max_tokens=200, seed=7000 + i)
            for i in range(len(jobs))
        ],
    )
    rows = []
    for (r, s, _), o in zip(jobs, outs):
        d = pj(o.outputs[0].text)
        rows.append(
            {
                "file": r["file"],
                "species": r["species"],
                "group": r["group"],
                "seed": s,
                "condition": "VLM_CLOSED",
                "answer": (d or {}).get("scientific_name"),
                "parsed": d is not None,
                "output": d,
            }
        )
    (Path(a.out) / f"closed_{Path(a.model).name}.jsonl").write_text(
        "\n".join(json.dumps(x) for x in rows) + "\n"
    )
    print(f"{len(rows)} closed-list runs, {len(names)} names", flush=True)


if __name__ == "__main__":
    main()
