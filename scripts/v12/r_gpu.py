#!/usr/bin/env python3
"""E5-R GPU stages. One model per call.

  rewrite  Qwen2.5-72B rewrites every concept (generated, known-solution controls, dated controls) into one template
  judge    pipeline J: physics check + SAPPhIRE comparison with the retrieved papers (any judge model)
  tag      pipeline G: tag every prior-art paper (serves the function? which effects?) and every concept (which effect?)
  physics  E5-P: decision-tree physics check, --votes sampled answers per concept (any judge model)

Usage: python scripts/v12/r_gpu.py STAGE --model PATH --data DIR
DIR holds e5_concepts_with_prior_art.jsonl, e5_controls_with_prior_art.jsonl, r_dated.jsonl, e5_prior_art_pool.json.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1]))
import r_common as rc

SETS = ("concepts", "controls", "dated")


def load_rows(d: Path) -> list[dict]:
    files = {
        "concepts": "e5_concepts_with_prior_art.jsonl",
        "controls": "e5_controls_with_prior_art.jsonl",
        "dated": "r_dated.jsonl",
    }
    rows = []
    for s in SETS:
        paths = [d / files[s]] + ([d / "r_dated_heldout.jsonl"] if s == "dated" else [])
        for line in (x for q in paths if q.exists() for x in open(q)):
            r = json.loads(line)
            r["set"] = s
            rows.append(r)
    return rows


def graph_papers(d: Path, rows: list[dict]) -> dict[str, dict[str, dict]]:
    """Per requirement: its whole pool, every Crossref paper found for its concepts or controls, and (E5-R2) the
    function-search papers."""
    pool = json.loads((d / "e5_prior_art_pool.json").read_text())["pool"]
    g: dict[str, dict[str, dict]] = {
        k: {p["id"]: p for p in v} for k, v in pool.items()
    }
    for r in rows:
        for p in r["prior_art"] + r.get("crossref_before", []):
            if p.get("id"):
                g[r["requirement"]].setdefault(p["id"], p)
    # E5-R2: function search; E5-R3: known-solution search (function + each effect)
    for extra in (d / "r_function_papers.json", d / "r_known_papers.json"):
        if extra.exists():
            for k, ps in json.loads(extra.read_text()).items():
                for p in ps:
                    g[k].setdefault(p["id"], p)
    return g


def run(llm, prompts: list[str], max_tokens: int, reasoning: bool, n: int = 1, temperature: float = 0.0):
    """One text per prompt (n=1), or a list of n sampled texts per prompt."""
    from vllm import SamplingParams

    sysmsg = [{"role": "system", "content": "Reasoning: low"}] if reasoning else []
    outs = llm.chat(
        [sysmsg + [{"role": "user", "content": p}] for p in prompts],
        SamplingParams(temperature=temperature, max_tokens=max_tokens, seed=1, n=n),
    )
    if n == 1:
        return [o.outputs[0].text for o in outs]
    return [[x.text for x in o.outputs] for o in outs]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("stage", choices=("rewrite", "judge", "tag", "physics"))
    ap.add_argument("--model", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--votes", type=int, default=10, help="physics: sampled answers per concept")
    ap.add_argument("--temperature", type=float, default=0.7, help="physics: sampling temperature")
    a = ap.parse_args()
    from vllm import LLM

    from flbds.v11.problems import PROBLEMS

    d = Path(a.data)
    req = {p.id: f"{p.title}. {p.statement}" for p in PROBLEMS}
    rows = load_rows(d)
    tag = Path(a.model).name
    reasoning = "gpt-oss" in tag
    llm = LLM(
        model=a.model,
        max_model_len=16384,
        gpu_memory_utilization=0.88,
        **({"limit_mm_per_prompt": {"image": 0}} if "VL" in tag else {}),
    )

    if a.stage == "rewrite":
        texts = run(
            llm,
            [rc.rewrite_prompt(r["concept"], req[r["requirement"]]) for r in rows],
            600,
            reasoning,
        )
        bad = 0
        with open(d / "r_normalised.jsonl", "w") as f:
            for r, t in zip(rows, texts):
                n = rc.parse_json(t, "how_it_works")
                bad += n is None
                f.write(json.dumps({"id": r["id"], "set": r["set"], "norm": n}) + "\n")
        print(f"rewrite: {len(rows)} rows, {bad} unreadable", flush=True)
        return

    norm = {x["id"]: x["norm"] for x in map(json.loads, open(d / "r_normalised.jsonl"))}
    rows = [r for r in rows if norm.get(r["id"])]

    if a.stage == "physics":
        texts = run(
            llm,
            [rc.physics_prompt(norm[r["id"]], req[r["requirement"]]) for r in rows],
            1500,
            reasoning,
            n=a.votes,
            temperature=a.temperature,
        )
        bad = 0
        with open(d / f"r_physics_{tag}.jsonl", "w") as f:
            for r, ts in zip(rows, texts):
                ans = [rc.parse_json(t, "mechanism") for t in ts]
                trees = [rc.physics_tree(j) for j in ans]
                bad += sum(v is None for v, _ in trees)
                f.write(
                    json.dumps(
                        {
                            "id": r["id"],
                            "set": r["set"],
                            "judge": tag,
                            **rc.physics_vote(trees),
                            "half_a": rc.physics_vote(trees[: a.votes // 2])["valid"],
                            "half_b": rc.physics_vote(trees[a.votes // 2 :])["valid"],
                            "answers": ans,
                        }
                    )
                    + "\n"
                )
        print(f"physics {tag}: {len(rows)} rows x {a.votes} votes, {bad} unreadable answers", flush=True)
        return

    if a.stage == "judge":
        texts = run(
            llm,
            [
                rc.judge_prompt(norm[r["id"]], req[r["requirement"]], r["prior_art"])
                for r in rows
            ],
            4000,
            reasoning,
        )
        bad = 0
        with open(d / f"r_judge_{tag}.jsonl", "w") as f:
            for r, t in zip(rows, texts):
                j = rc.parse_json(t, "physics_valid") or {}
                bad += not j
                docs = j.get("docs") if isinstance(j.get("docs"), list) else []
                f.write(
                    json.dumps(
                        {
                            "id": r["id"],
                            "set": r["set"],
                            "judge": tag,
                            "parsed": bool(j),
                            "physics_valid": rc.yes(j.get("physics_valid")),
                            "novelty": rc.novelty_j(docs),
                            "known": j.get("known"),
                            "feasibility": j.get("feasibility"),
                            "fit": j.get("fit"),
                            "law": j.get("law"),
                            "reason": j.get("reason"),
                            "docs": docs,
                        }
                    )
                    + "\n"
                )
        print(f"judge {tag}: {len(rows)} rows, {bad} unreadable", flush=True)
        return

    # tag (pipeline G)
    g = graph_papers(d, rows)
    items = [(q, p) for q, ps in g.items() for p in ps.values()]
    texts = run(
        llm, [rc.tag_paper_prompt(p, req[q]) for q, p in items], 1500, reasoning
    )
    bad = 0
    with open(d / f"r_graph_papers_{tag}.jsonl", "w") as f:
        for (q, p), t in zip(items, texts):
            j = rc.parse_json(t, "effects") or {}
            bad += not j
            eff = j.get("effects") if isinstance(j.get("effects"), list) else []
            f.write(
                json.dumps(
                    {
                        "requirement": q,
                        "id": p["id"],
                        "year": p.get("year"),
                        "serves": rc.yes(j.get("serves_function")),
                        "effects": sorted({rc.canon(e) for e in eff}),
                    }
                )
                + "\n"
            )
    print(f"tag papers: {len(items)}, {bad} unreadable", flush=True)
    texts = run(
        llm,
        [rc.tag_concept_prompt(norm[r["id"]], req[r["requirement"]]) for r in rows],
        1000,
        reasoning,
    )
    bad = 0
    with open(d / f"r_graph_concepts_{tag}.jsonl", "w") as f:
        for r, t in zip(rows, texts):
            j = rc.parse_json(t, "effects") or {}
            bad += not j
            eff = j.get("effects") if isinstance(j.get("effects"), list) else []
            f.write(
                json.dumps(
                    {
                        "id": r["id"],
                        "set": r["set"],
                        "effects": sorted({rc.canon(e) for e in eff[:2]}),
                    }
                )
                + "\n"
            )
    print(f"tag concepts: {len(rows)}, {bad} unreadable", flush=True)


if __name__ == "__main__":
    main()
