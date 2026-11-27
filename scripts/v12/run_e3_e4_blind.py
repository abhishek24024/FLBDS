#!/usr/bin/env python3
"""E3/E4, fair version. GPU stage: language-model calls via vLLM.

Why: run_e3_e4.py gave the MATCHED source as the organism whose physical effect belongs to the variant's *feasible*
design model, so the prompt contained the answer (and WRONG contained the opposite answer). Here no prompt depends on
which compatible design model is feasible (tests/test_v12_blind_prompts.py).

Sources (shown with the same requirement and the same two compatible design models):
  NONE      no source
  NATURE    the sentence "consider how organisms in nature solve this kind of problem"
  ORG_FIRST / ORG_SECOND   one organism: the one for the first / second compatible design model in a fixed list order.
            Averaged over both, this is an organism picked without knowing the answer.
  ORG_BOTH  both organisms, order alternating with the seed
  ENG_BOTH  both engineered products, order alternating with the seed (same physical effects as ORG_BOTH)
Methods: C_FREE (all 11 design models) and D_SYSTEM (compatible only), choice only; AB_TRAJECTORY (the language model
also sets the numbers; 3 attempts x up to 7 feedback rounds), with NONE and ORG_BOTH.
The order in which the two design models are listed alternates with the seed (4 seeds: balanced).

Usage (server): python scripts/v12/run_e3_e4_blind.py --model PATH --out DIR [--seeds 4] [--limit N]
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from run_e3_e4 import (
    ANALOGUE,
    CARDS,
    NATURE,
    VARIANTS,
    check_table,
    feedback_prompt,
    model_text,
    pj,
    requirement_text,
    solution_card,
)

SOURCES = ("NONE", "NATURE", "ORG_FIRST", "ORG_SECOND", "ORG_BOTH", "ENG_BOTH")
TRAJECTORY_SOURCES = ("NONE", "ORG_BOTH")


def ordered(v: dict, seed: int) -> list[str]:
    """The two compatible design models; display order alternates with the seed, not with the answer."""
    m = sorted(v["compatible_models"])
    return m if seed % 2 == 0 else m[::-1]


def source_block(kind: str, v: dict, seed: int) -> str:
    fixed = sorted(v["compatible_models"])
    # the order of the two sources changes every second seed, so it is not tied to the design-model order
    pair = fixed if (seed // 2) % 2 == 0 else fixed[::-1]
    one = "Source of inspiration (a biological mechanism):\n"
    if kind == "ORG_FIRST":
        return one + solution_card(fixed[0])
    if kind == "ORG_SECOND":
        return one + solution_card(fixed[1])
    if kind == "ORG_BOTH":
        return (
            "Sources of inspiration (two biological mechanisms; either may fit):\n"
            + "\n".join(solution_card(m) for m in pair)
        )
    if kind == "ENG_BOTH":
        return (
            "Sources of inspiration (two engineered products; either may fit):\n"
            + "\n".join(ANALOGUE[m] for m in pair)
        )
    return NATURE if kind == "NATURE" else ""


def prompt(v: dict, kind: str, choices: str, seed: int, numbers: bool) -> str:
    ms = ordered(v, seed) if choices == "compatible" else sorted(CARDS)
    src = source_block(kind, v, seed)
    ask = (
        'Return ONLY one JSON object: {"design_model": "<id>", "mapping": [{"source_feature": "...", '
        '"engineered_feature": "...", "size_change": "..."}], "rationale": "2 sentences"'
        + (
            ', "design": {<every design variable of the chosen design model as a number within its range>}}'
            if numbers
            else "}"
        )
    )
    return (
        "You are a design engineer.\nRequirement:\n"
        + requirement_text(v)
        + "\n\n"
        + (src + "\n\n" if src else "")
        + "Design models you may choose from (choose the ONE most likely to meet every requirement):\n"
        + model_text(ms, numbers)
        + "\n\n"
        + ask
    )


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seeds", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--rounds", type=int, default=7)
    a = ap.parse_args()
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    tag = Path(a.model).name
    from vllm import LLM, SamplingParams

    llm = LLM(
        model=a.model,
        max_model_len=12288,
        gpu_memory_utilization=0.88,
        **({"limit_mm_per_prompt": {"image": 0}} if "VL" in tag else {}),
    )
    variants = VARIANTS[: a.limit] if a.limit else VARIANTS

    def gen(prompts: list[str], seeds: list[int]):
        sps = [
            SamplingParams(temperature=0.7, top_p=0.9, max_tokens=1200, seed=s)
            for s in seeds
        ]
        res = llm.chat([[{"role": "user", "content": p}] for p in prompts], sps)
        return [(pj(o.outputs[0].text), len(o.outputs[0].token_ids)) for o in res]

    rows, t0 = [], time.time()
    jobs = [
        (v, method, src, s)
        for v in variants
        for s in range(a.seeds)
        for method, src in [
            ("C_FREE", "NONE"),
            ("C_FREE", "ORG_BOTH"),
            *[("D_SYSTEM", x) for x in SOURCES],
        ]
    ]
    res = gen(
        [
            prompt(v, src, "compatible" if m == "D_SYSTEM" else "all", s, False)
            for v, m, src, s in jobs
        ],
        [100000 + i for i in range(len(jobs))],
    )
    for (v, m, src, s), (d, ntok) in zip(jobs, res):
        rows.append(
            {
                "variant": v["id"],
                "base": v["base"],
                "method": m,
                "source": src,
                "seed": s,
                "first_listed": ordered(v, s)[0] if m == "D_SYSTEM" else None,
                "choice": (d or {}).get("design_model"),
                "parsed": d is not None,
                "tokens": ntok,
                "mapping": (d or {}).get("mapping"),
                "rationale": (d or {}).get("rationale"),
            }
        )
    print(f"choice runs done: {len(jobs)} in {time.time() - t0:.0f}s", flush=True)

    trajs = [
        {"v": v, "source": src, "seed": s, "attempt": k, "history": []}
        for v in variants
        for src in TRAJECTORY_SOURCES
        for s in range(min(a.seeds, 4))
        for k in range(3)
    ]
    first = gen(
        [prompt(t["v"], t["source"], "compatible", t["seed"], True) for t in trajs],
        [500000 + i for i in range(len(trajs))],
    )
    for t, (d, ntok) in zip(trajs, first):
        r, table = check_table(t["v"], d)
        t.update(design=d, res=r, table=table, tokens=ntok)
        t["history"].append(r)
    for k in range(a.rounds):
        todo = [t for t in trajs if not t["res"]["feasible"]]
        if not todo:
            break
        outs = gen(
            [feedback_prompt(t["v"], t["design"] or {}, t["table"]) for t in todo],
            [900000 + 10000 * k + i for i in range(len(todo))],
        )
        for t, (d, ntok) in zip(todo, outs):
            if d is not None:
                t["design"] = d
            r, table = check_table(t["v"], t["design"])
            t.update(res=r, table=table)
            t["tokens"] += ntok
            t["history"].append(r)
        print(f"feedback round {k + 1}: {len(todo)} open", flush=True)
    for t in trajs:
        rows.append(
            {
                "variant": t["v"]["id"],
                "base": t["v"]["base"],
                "method": "AB_TRAJECTORY",
                "source": t["source"],
                "seed": t["seed"],
                "attempt": t["attempt"],
                "history": t["history"],
                "tokens": t["tokens"],
                "final_design": t["design"],
            }
        )
    (out / f"blind_{tag}.jsonl").write_text(
        "\n".join(json.dumps(r) for r in rows) + "\n"
    )
    print(f"done in {time.time() - t0:.0f}s; wrote {len(rows)} rows", flush=True)


if __name__ == "__main__":
    main()
