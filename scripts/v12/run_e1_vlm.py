#!/usr/bin/env python3
"""E1 stage 2 (GPU): the vision-language model identifies each photo, alone or after the species-recognition model.

Identifier conditions per photo x seed:
  VLM_ALONE        open question: name the organism (scientific name), its visible structures and one mechanism
  BIOCLIP_THEN_VLM the species-recognition model's top-5 names are listed; choose one, or "none of these"
Usage (server, flbds_env): python scripts/v12/run_e1_vlm.py --model PATH --photos DIR --bioclip FILE --out DIR
"""

from __future__ import annotations

import argparse
import base64
import json
import re
import time
from pathlib import Path

OPEN = (
    "Identify the organism in this photo as precisely as you can. Return ONLY one JSON object: "
    '{"scientific_name": "Genus species", "common_name": "...", "confidence": 0-1, '
    '"visible_structures": ["..."], "mechanism": "one way this organism\'s structure works physically", '
    '"physical_effect": "the physical law it relies on"}'
)


def closed(top5: list[str]) -> str:
    return (
        "A species-recognition model suggests these candidates for the organism in this photo, best first: "
        + "; ".join(top5)
        + '. Choose the correct one, or answer "none" if none fits. Return ONLY one JSON '
        'object: {"scientific_name": "<one candidate or none>", "confidence": 0-1}'
    )


def pj(t: str):
    t = re.sub(r"```(json)?", "", t)
    a, b = t.find("{"), t.rfind("}")
    try:
        return json.loads(t[a : b + 1])
    except Exception:
        return None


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
    bc = {r["file"]: r for r in json.loads(Path(a.bioclip).read_text())["results"]}
    llm = LLM(
        model=a.model,
        max_model_len=8192,
        gpu_memory_utilization=0.88,
        limit_mm_per_prompt={"image": 1},
    )
    jobs = []
    for f, r in bc.items():
        url = (
            "data:image/jpeg;base64,"
            + base64.b64encode((pdir / "photos" / f).read_bytes()).decode()
        )
        for s in range(a.seeds):
            for cond, text in (
                ("VLM_ALONE", OPEN),
                ("BIOCLIP_THEN_VLM", closed(r["top5"])),
            ):
                jobs.append(
                    (
                        f,
                        r,
                        s,
                        cond,
                        [
                            {
                                "role": "user",
                                "content": [
                                    {"type": "image_url", "image_url": {"url": url}},
                                    {"type": "text", "text": text},
                                ],
                            }
                        ],
                    )
                )
    t0 = time.time()
    sps = [
        SamplingParams(temperature=0.7, top_p=0.9, max_tokens=700, seed=100 * s + i)
        for i, (_, _, s, _, _) in enumerate(jobs)
    ]
    outs = llm.chat([j[4] for j in jobs], sps)
    rows = []
    for (f, r, s, cond, _), o in zip(jobs, outs):
        d = pj(o.outputs[0].text)
        rows.append(
            {
                "file": f,
                "species": r["species"],
                "group": r["group"],
                "seed": s,
                "condition": cond,
                "answer": (d or {}).get("scientific_name"),
                "parsed": d is not None,
                "output": d,
            }
        )
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / f"e1_vlm_{Path(a.model).name}.jsonl").write_text(
        "\n".join(json.dumps(x) for x in rows) + "\n"
    )
    print(f"{len(rows)} runs in {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()
