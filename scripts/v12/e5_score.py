#!/usr/bin/env python3
"""E5 step 4 (GPU): a judge model compares each concept with its closest prior art, SAPPhIRE element by element.

Blinded: the judge never sees the source condition, the organism or the generator; the concept's "source_use" field is
hidden. Novelty (computed here, not by the judge): among prior-art papers that serve the same function, the smallest
"highest differing element" (Srinivasan & Chakrabarti; Keshwani 2017). "unclear" counts as the same, so missing
information lowers novelty. No paper with the same function -> novelty unknown (never counted as new).
Also: does the judge know an existing product or publication with the same function and effect?; technical
feasibility on Vandevenne's 3 levels; does the concept address the requirement?
Usage: python scripts/v12/e5_score.py --model PATH --concepts FILE.jsonl --out FILE.jsonl
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

LEVELS = ("parts", "organs", "effect", "phenomenon", "input", "state_change")  # 1..6
VALUES = {"same", "different", "unclear"}


def novelty(docs: list[dict]) -> int | None:
    """Novelty score of one concept from the judge's per-paper comparisons."""
    per_doc = []
    for d in docs:
        if not isinstance(d, dict) or str(d.get("same_function")).lower() != "yes":
            continue
        diff = [
            i + 1 for i, k in enumerate(LEVELS) if str(d.get(k)).lower() == "different"
        ]
        per_doc.append(max(diff, default=0))
    return min(per_doc) if per_doc else None


def prompt(r: dict, requirement: str) -> str:
    c = r["concept"]
    shown = {
        k: str(c.get(k, ""))[:700]
        for k in (
            "title",
            "description",
            "action",
            "state_change",
            "input",
            "phenomenon",
            "effect",
            "organs",
            "parts",
        )
    }
    docs = "\n".join(
        f"[{i + 1}] {d['title']} ({d['year']}). {d['abstract']}"
        for i, d in enumerate(r["prior_art"])
    )
    return (
        "You compare an engineering concept with existing work. Be strict and literal: judge the mechanism, not the "
        "wording.\n\nRequirement: "
        + requirement
        + "\n\nConcept:\n"
        + json.dumps(shown, indent=0)
        + "\n\nExisting work:\n"
        + docs
        + "\n\nFor EVERY existing work give: same_function (yes only if it serves the same function as the concept), and "
        "whether the concept's parts, organs (required properties), effect (physical law), phenomenon, input (what "
        "drives it) and state_change are same, different or unclear compared with that work. Two effects are the same "
        "if they are the same physical law, even if named differently.\n"
        "Then: known = the name of any existing product, patent or publication you know of that serves the same "
        'function with the same physical effect, or "none"; feasibility = 0 (violates physics or cannot be built), 1 '
        "(physically possible but a major unsolved technical problem), 2 (could be built with existing technology); "
        "fit = 0 (does not address the requirement), 1 (partly), 2 (fully); reason = one sentence.\n"
        'Return ONLY JSON: {"docs": [{"n": 1, "same_function": "yes|no", "parts": "same|different|unclear", "organs": '
        '"...", "effect": "...", "phenomenon": "...", "input": "...", "state_change": "..."}], "known": "...", '
        '"feasibility": 0, "fit": 0, "reason": "..."}'
    )


def pj(t: str):
    t = t.replace("```json", "").replace("```", "")
    a, b = t.find("{"), t.rfind("}")
    try:
        return json.loads(t[a : b + 1])
    except Exception:
        return None


def to_int(x):
    try:
        v = int(x)
    except (TypeError, ValueError):
        return None
    return v if v in (0, 1, 2) else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--concepts", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    import sys

    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from vllm import LLM, SamplingParams

    from flbds.v11.problems import PROBLEMS

    req = {p.id: f"{p.title}. {p.statement}" for p in PROBLEMS}
    rows = [json.loads(x) for x in open(a.concepts)]
    tag = Path(a.model).name
    llm = LLM(
        model=a.model,
        max_model_len=12288,
        gpu_memory_utilization=0.88,
        **({"limit_mm_per_prompt": {"image": 0}} if "VL" in tag else {}),
    )
    outs = llm.chat(
        [[{"role": "user", "content": prompt(r, req[r["requirement"]])}] for r in rows],
        SamplingParams(temperature=0.0, max_tokens=2400, seed=1),
    )
    bad = 0
    with open(a.out, "w") as f:
        for r, o in zip(rows, outs):
            d = pj(o.outputs[0].text)
            ok = isinstance(d, dict) and isinstance(d.get("docs"), list)
            bad += not ok
            d = d if ok else {"docs": []}
            f.write(
                json.dumps(
                    {
                        **{
                            k: r.get(k)
                            for k in (
                                "id",
                                "requirement",
                                "source",
                                "seed",
                                "organism",
                                "from_paper",
                            )
                        },
                        "judge": tag,
                        "parsed": ok,
                        "novelty": novelty(d["docs"]),
                        "n_same_function": sum(
                            isinstance(x, dict)
                            and str(x.get("same_function")).lower() == "yes"
                            for x in d["docs"]
                        ),
                        "known": d.get("known"),
                        "feasibility": to_int(d.get("feasibility")),
                        "fit": to_int(d.get("fit")),
                        "reason": d.get("reason"),
                        "docs": d["docs"],
                    }
                )
                + "\n"
            )
    print(f"{len(rows)} scored by {tag}, {bad} unreadable", flush=True)


if __name__ == "__main__":
    main()
