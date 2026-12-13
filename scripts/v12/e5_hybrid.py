#!/usr/bin/env python3
"""E5 step 3b (GPU): replace the 6 TF-IDF pool papers by the 10 best of a hybrid search (TF-IDF + dense embedding).

Reason (found before any concept was scored): TF-IDF found a known solution's own paper for only 70% of the control
set, and a judge cannot recognise a recreation it is not shown. The two rankings are combined by reciprocal rank
fusion (constant 60, the usual value, not tuned). The 4 Crossref papers are kept.
Usage: python scripts/v12/e5_hybrid.py --model EMBEDDER --pool POOL.json --in FILE.jsonl --out FILE.jsonl
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e5_retrieve import Tfidf, concept_text

N_POOL, RRF_K = 10, 60


def fuse(rank_a: list[int], rank_b: list[int], k: int) -> list[int]:
    """Reciprocal rank fusion of two full rankings; ties keep the first ranking's order."""
    score = {i: 0.0 for i in rank_a}
    for ranking in (rank_a, rank_b):
        for r, i in enumerate(ranking):
            score[i] += 1.0 / (RRF_K + r + 1)
    return sorted(rank_a, key=lambda i: -score[i])[:k]


def main():
    ap = argparse.ArgumentParser()
    for x in ("model", "pool", "in", "out"):
        ap.add_argument("--" + x, required=True)
    a = vars(ap.parse_args())
    from vllm import LLM

    pool = json.loads(Path(a["pool"]).read_text())["pool"]
    rows = [json.loads(x) for x in open(a["in"])]
    llm = LLM(model=a["model"], runner="pooling", gpu_memory_utilization=0.3)
    tok = llm.get_tokenizer()

    def emb(texts: list[str]) -> np.ndarray:  # (n, d), unit length
        ids = [
            {"prompt_token_ids": tok(t, truncation=True, max_length=510)["input_ids"]}
            for t in texts
        ]
        v = np.array([o.outputs.embedding for o in llm.embed(ids)])
        return v / np.linalg.norm(v, axis=1, keepdims=True)

    docs = {k: [d["title"] + " " + d["abstract"] for d in v] for k, v in pool.items()}
    tf = {k: Tfidf(v) for k, v in docs.items()}
    dv = {k: emb(v) for k, v in docs.items()}
    qt = [concept_text(r["concept"]) for r in rows]
    qv = emb(qt)
    hit = {"tfidf6": 0, "dense10": 0, "hybrid10": 0}
    ctl = 0
    with open(a["out"], "w") as f:
        for r, t, v in zip(rows, qt, qv):
            p = r["requirement"]
            lex = tf[p].top(t, len(docs[p]))
            den = [int(i) for i in np.argsort(-(dv[p] @ v), kind="stable")]
            best = fuse(lex, den, N_POOL)
            if r.get("from_paper"):
                ctl += 1
                for n, idx in (
                    ("tfidf6", lex[:6]),
                    ("dense10", den[:N_POOL]),
                    ("hybrid10", best),
                ):
                    hit[n] += r["from_paper"] in [pool[p][i]["id"] for i in idx]
            new = [
                {
                    "from": "pool",
                    **{k: pool[p][i][k] for k in ("id", "title", "year")},
                    "abstract": pool[p][i]["abstract"][:700],
                }
                for i in best
            ]
            old = [d for d in r["prior_art"] if d["from"] == "crossref"]
            f.write(json.dumps({**r, "prior_art": new + old}) + "\n")
    if ctl:
        print(
            "own paper found",
            {k: round(v / ctl, 3) for k, v in hit.items()},
            flush=True,
        )
    print(f"{len(rows)} rows -> {a['out']}", flush=True)


if __name__ == "__main__":
    main()
