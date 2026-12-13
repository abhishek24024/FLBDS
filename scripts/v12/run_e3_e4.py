#!/usr/bin/env python3
"""DO NOT USE for results: MATCHED sources leak the answer (see run_e3_e4_blind.py).
E3 (design method) and E4 (does biology help?) on choice-sensitive requirement cards. GPU stage: language-model
calls via vLLM. Every requirement card variant has exactly two compatible design models, one feasible and one not.

E3 methods (source = matched organism in all):
  A_ONE_SHOT   language model chooses a compatible design model and sets the numbers, one attempt
  B_FEEDBACK   as A, with physics feedback: 3 attempts x up to 7 feedback rounds (margins shown back)
  C_FREE       language model chooses freely among all 11 design models; the optimiser sets the numbers
  D_SYSTEM     language model chooses among the compatible design models only; the optimiser sets the numbers
E4 sources (all with method D): MATCHED (= D_SYSTEM), WRONG, NONE, NATURE, ENG_ANALOGUE.

Method E (fixed rule), F (random compatible) and the upper bound need no language model; they are computed in
analysis. The optimiser outcome for a compatible choice is read from the variant's certificate (two optimiser seeds).

Usage (server): python scripts/v12/run_e3_e4.py --model PATH --out DIR [--seeds 3] [--limit N]
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from flbds.v11.cards import CARDS
from flbds.v11.design import check

VARIANTS = json.loads((ROOT / "flbds/v11/data/requirement_variants.json").read_text())[
    "variants"
]
ORG = {
    c["id"]: c
    for c in json.loads((ROOT / "flbds/v11/data/organisms.json").read_text())["cases"]
}

# solution card per design model: gold-set organism whose mechanism uses that design model's physical effect
SOLUTION = {
    "THM_RADIATIVE_COOLING": (
        "B09",
        "thermal radiation: strong reflection of sunlight and strong infrared emission",
    ),
    "THM_PCM_STORAGE": (
        "B13",
        "heat storage in thermal mass that buffers daily temperature swings",
    ),
    "STR_SANDWICH_HONEYCOMB": (
        "B04",
        "bending stiffness from thin walls arranged as hexagonal cells",
    ),
    "STR_LATTICE_TRUSS": (
        "B05",
        "stiffness from a lattice of struts aligned with the load paths",
    ),
}
# engineering analogue: the same physical effect, described from an engineered product (similar length)
ANALOGUE = {
    "THM_RADIATIVE_COOLING": (
        "Engineered product: radiative-cooling roof films. Structure: a white polymer coating. Mechanism: it "
        "reflects sunlight and emits infrared, so the roof sheds heat to the cold sky. Physical effect: thermal "
        "radiation: strong reflection of sunlight and strong infrared emission."
    ),
    "THM_PCM_STORAGE": (
        "Engineered product: phase-change wallboards for buildings. Structure: panels filled with a paraffin or "
        "salt-hydrate layer. Mechanism: the layer absorbs heat during the day and releases it at night, flattening "
        "temperature swings without power. Physical effect: heat storage in thermal mass that buffers daily "
        "temperature swings."
    ),
    "STR_SANDWICH_HONEYCOMB": (
        "Engineered product: aluminium honeycomb aircraft floor panels. Structure: thin face sheets on a core of "
        "hexagonal cells. Mechanism: the faces carry bending and the cells keep them apart. Physical effect: bending "
        "stiffness from thin walls arranged as hexagonal cells."
    ),
    "STR_LATTICE_TRUSS": (
        "Engineered product: 3D-printed octet-truss lattice panels. Structure: a network of thin struts between two "
        "face sheets. Mechanism: the struts carry load mostly by stretching along the load paths, giving high "
        "stiffness at low density. Physical effect: stiffness from a lattice of struts aligned with the load paths."
    ),
}
NATURE = "Before choosing, consider how organisms in nature solve this kind of problem, and let that guide your choice."


def solution_card(model_id: str) -> str:
    oid, effect = SOLUTION[model_id]
    o = ORG[oid]
    return (
        f"Organism: {o['common']} ({o['scientific']}). Structure: {o['structure']}. Mechanism: {o['mechanism']}. "
        f"Physical effect: {effect}."
    )


def requirement_text(v: dict) -> str:
    units = {p.name: p.unit for m in v["compatible_models"] for p in CARDS[m].env_space}
    cond = "; ".join(
        f"{k} = {val:.4g} {units.get(k, '')}".strip() for k, val in v["env"].items()
    )
    return (
        f"{v['title']}. {v['statement']}\nOperating conditions and requirements: {cond}"
    )


def model_text(ids: list[str], with_variables: bool) -> str:
    out = []
    for i in ids:
        c = CARDS[i]
        line = f"- {c.id}: {c.title}. Principle: {c.principle}"
        if with_variables:
            line += "\n  Design variables: " + ", ".join(
                f"{p.name} [{p.lo:.3g}..{p.hi:.3g} {p.unit}]" for p in c.design_space
            )
        out.append(line)
    return "\n".join(out)


def source_block(kind: str, v: dict) -> str:
    feas, infeas = v["feasible_models"][0], v["infeasible_models"][0]
    if kind == "MATCHED":
        return "Source of inspiration (a biological mechanism):\n" + solution_card(feas)
    if kind == "WRONG":
        return "Source of inspiration (a biological mechanism):\n" + solution_card(
            infeas
        )
    if kind == "ENG_ANALOGUE":
        return "Source of inspiration (an engineered product):\n" + ANALOGUE[feas]
    if kind == "NATURE":
        return NATURE
    return ""


def choose_prompt(v: dict, kind: str, models: list[str], numbers: bool) -> str:
    src = source_block(kind, v)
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
        + model_text(models, numbers)
        + "\n\n"
        + ask
    )


def feedback_prompt(v: dict, prev: dict, table: str) -> str:
    return (
        "Your previous design for this requirement:\n"
        + requirement_text(v)
        + "\n\nwas: "
        + json.dumps(prev)[:2500]
        + "\nPhysics check of each requirement (margin < 0 means not met):\n"
        + table
        + "\nRevise the design so every requirement is met. You may keep or change the design model (from the same "
        "list). Return the same JSON format, with every design variable."
    )


def pj(t: str):
    t = re.sub(r"```(json)?", "", t)
    a, b = t.find("{"), t.rfind("}")
    try:
        return json.loads(t[a : b + 1])
    except Exception:
        return None


def check_table(v: dict, d: dict | None) -> tuple[dict, str]:
    if not d:
        return {
            "feasible": False,
            "min_margin": -1.0,
            "frac_met": 0.0,
            "design_model": None,
        }, "Unreadable answer."
    m = d.get("design_model")
    if m not in v["compatible_models"]:
        return (
            {"feasible": False, "min_margin": -1.0, "frac_met": 0.0, "design_model": m},
            f"{m} is not one of the allowed design models {v['compatible_models']}.",
        )
    r = check(m, d.get("design") or {}, v["env"])
    card = CARDS[m]
    try:
        s = card.screen(d.get("design") or {}, v["env"])
        table = "\n".join(
            f"| {c.name} | {c.achieved:.4g} {c.unit} | {c.sense} {c.limit:.4g} | margin {c.margin:+.3f} |"
            for c in s.constraints
        )
        if s.regime_notes:
            table += "\nValidity: " + "; ".join(s.regime_notes)
    except Exception as e:
        table = f"Design invalid: {str(e)[:300]}"
    return {
        "feasible": r.feasible,
        "min_margin": r.min_margin,
        "frac_met": r.frac_met,
        "design_model": m,
    }, table


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seeds", type=int, default=3)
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

    rows = []
    t0 = time.time()
    all_ids = sorted(CARDS)
    # --- choice-only runs: C_FREE and the five E4 sources (D_SYSTEM == E4 MATCHED)
    jobs = []
    for v in variants:
        for s in range(a.seeds):
            jobs.append((v, "C_FREE", "MATCHED", all_ids, s))
            for src in ("MATCHED", "WRONG", "NONE", "NATURE", "ENG_ANALOGUE"):
                jobs.append((v, "D_SYSTEM", src, v["compatible_models"], s))
    res = gen(
        [choose_prompt(v, src, ms, False) for v, _, src, ms, _ in jobs],
        [1000 * (s + 1) + i for i, (_, _, _, _, s) in enumerate(jobs)],
    )
    for (v, method, src, ms, s), (d, ntok) in zip(jobs, res):
        rows.append(
            {
                "variant": v["id"],
                "base": v["base"],
                "method": method,
                "source": src,
                "seed": s,
                "choice": (d or {}).get("design_model"),
                "parsed": d is not None,
                "tokens": ntok,
                "mapping": (d or {}).get("mapping"),
                "rationale": (d or {}).get("rationale"),
            }
        )
    print(f"choice runs done: {len(jobs)} in {time.time() - t0:.0f}s", flush=True)
    # --- A_ONE_SHOT and B_FEEDBACK (language model sets the numbers)
    trajs = []
    for v in variants:
        for s in range(a.seeds):
            for att in range(3):
                trajs.append({"v": v, "seed": s, "attempt": att, "history": []})
    first = gen(
        [
            choose_prompt(t["v"], "MATCHED", t["v"]["compatible_models"], True)
            for t in trajs
        ],
        [5000 + 7 * i for i in range(len(trajs))],
    )
    for t, (d, ntok) in zip(trajs, first):
        res_, table = check_table(t["v"], d)
        t.update(design=d, res=res_, table=table, tokens=ntok)
        t["history"].append(res_)
    for k in range(a.rounds):
        todo = [t for t in trajs if not t["res"]["feasible"]]
        if not todo:
            break
        outs = gen(
            [feedback_prompt(t["v"], t["design"] or {}, t["table"]) for t in todo],
            [9000 + 100 * k + i for i in range(len(todo))],
        )
        for t, (d, ntok) in zip(todo, outs):
            if d is not None:
                t["design"] = d
            res_, table = check_table(t["v"], t["design"])
            t.update(res=res_, table=table)
            t["tokens"] += ntok
            t["history"].append(res_)
        print(f"feedback round {k + 1}: {len(todo)} open", flush=True)
    for t in trajs:
        rows.append(
            {
                "variant": t["v"]["id"],
                "base": t["v"]["base"],
                "method": "AB_TRAJECTORY",
                "source": "MATCHED",
                "seed": t["seed"],
                "attempt": t["attempt"],
                "history": t["history"],
                "tokens": t["tokens"],
                "final_design": t["design"],
            }
        )
    (out / f"e3_e4_{tag}.jsonl").write_text(
        "\n".join(json.dumps(r) for r in rows) + "\n"
    )
    print(f"done in {time.time() - t0:.0f}s; wrote {len(rows)} rows", flush=True)


if __name__ == "__main__":
    main()
