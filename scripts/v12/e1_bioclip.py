#!/usr/bin/env python3
"""E1 stage 1: BioCLIP 2 ranks candidate species for every photo of the iNaturalist set.

Candidates: every study species plus up to 3 species of the same genus per study species (look-alikes).
Prompt: 'a photo of <scientific name>.'. Writes OUT/e1_bioclip.json with the top-5 names and scores per photo.
Usage (server, bioclip_env): python scripts/v12/e1_bioclip.py PHOTO_DIR OUT_DIR [MODEL_DIR]
"""

import json
import sys
from pathlib import Path

import open_clip
import torch
from PIL import Image

photo_dir, out_dir = Path(sys.argv[1]), Path(sys.argv[2])
M = (
    sys.argv[3]
    if len(sys.argv) > 3
    else "/home/abhishek24024/flbds_data/models/bioclip-2"
)
man = json.loads((photo_dir / "manifest.json").read_text())
names = sorted(
    {s["name"] for s in man["species"]}
    | {n for s in man["species"] for n in s["lookalikes"]}
)
dev = "cuda" if torch.cuda.is_available() else "cpu"
model, _, pre = open_clip.create_model_and_transforms("local-dir:" + M)
tok = open_clip.get_tokenizer("local-dir:" + M)
model.eval().to(dev)
with torch.no_grad():
    t = model.encode_text(tok([f"a photo of {n}." for n in names]).to(dev))
    t /= t.norm(dim=-1, keepdim=True)
res = []
for s in man["species"]:
    for ph in s["photos"]:
        img = (
            pre(Image.open(photo_dir / "photos" / ph["file"]).convert("RGB"))
            .unsqueeze(0)
            .to(dev)
        )
        with torch.no_grad():
            v = model.encode_image(img)
            v /= v.norm(dim=-1, keepdim=True)
            sc = (100 * v @ t.T).softmax(-1).squeeze(0)
        top = sc.topk(5)
        res.append(
            {
                "species": s["name"],
                "group": s["group"],
                "file": ph["file"],
                "top5": [names[j] for j in top.indices.tolist()],
                "top5_prob": [round(float(x), 4) for x in top.values],
            }
        )
top1 = sum(r["top5"][0] == r["species"] for r in res)
top5 = sum(r["species"] in r["top5"] for r in res)
print(f"photos {len(res)}, candidates {len(names)}, top1 {top1}, top5 {top5}")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "e1_bioclip.json").write_text(
    json.dumps(
        {"n_candidates": len(names), "candidates": names, "results": res}, indent=1
    )
)
