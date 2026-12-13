#!/usr/bin/env python3
"""E5 step 2 (GPU): open-ended concept generation. The language model may propose any working principle; it is not
limited to our design models.

One session = one requirement card x one source x one seed -> as many distinct concepts as possible, at most 6.
Sources, none of which depends on a "right answer":
  NONE            requirement only
  NATURE          "consider how organisms in nature solve this kind of problem"
  ORG_KNOWN       an organism already documented for this kind of requirement (expected to recreate known solutions)
  ORG_FAR         an organism documented for a different kind of requirement (drawn by seed)
  PRINCIPLE_FAR   the same mechanism as ORG_FAR with the biology removed (same structure and mechanism words)
ORG_FAR vs PRINCIPLE_FAR isolates biology from "any distant idea".
Usage: python scripts/v12/e5_generate.py --model PATH --out DIR [--seeds 3]
"""

from __future__ import annotations

import argparse
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from flbds.v11.problems import PROBLEMS

SOURCES = ("NONE", "NATURE", "ORG_KNOWN", "ORG_FAR", "PRINCIPLE_FAR")
CASES = json.loads((ROOT / "flbds/v11/data/organisms.json").read_text())["cases"]
# structure and mechanism of each organism restated without biology (written by hand, before any run)
PLAIN = {
    "B01": (
        "a surface with micron-scale bumps covered in nanoscale waxy tubes",
        "two-level roughness plus a water-repelling layer keeps droplets resting on trapped air; rolling drops pick up dirt",
    ),
    "B02": (
        "pads covered in branching fibres that end in nanoscale flat tips",
        "very many tiny contacts stick by van der Waals forces and release when peeled at an angle",
    ),
    "B03": (
        "a surface of small ribbed plates aligned with the flow",
        "fine grooves along the flow hold near-wall vortices off the surface and lower turbulent friction",
    ),
    "B04": (
        "thin walls arranged as hexagonal cells",
        "hexagonal cells enclose the most volume for the least wall material and give a stiff, light core",
    ),
    "B05": (
        "a shell filled with a network of fine struts",
        "struts aligned with the load paths give stiffness where it is needed at low weight",
    ),
    "B06": (
        "a plate carrying ridges with stacked thin layers separated by air",
        "light reflected from regularly spaced layers interferes, giving strong colour without pigment",
    ),
    "B07": (
        "a surface with water-attracting bumps on a water-repelling background",
        "fog droplets collect on the bumps, grow, and roll off along the repelling channels",
    ),
    "B08": (
        "a dense mat of water-repelling fibres that holds a film of air under water",
        "the trapped air film exchanges dissolved gas with the surrounding water",
    ),
    "B09": (
        "a coat of fine fibres with triangular cross-section",
        "the fibres reflect sunlight by total internal reflection and emit heat in the infrared",
    ),
    "B10": (
        "a surface criss-crossed by a network of fine cracks and channels",
        "the channels hold and spread water so that evaporation cools a large area for a long time",
    ),
    "B11": (
        "two sets of fine parallel tubes carrying fluid in opposite directions",
        "opposite flows in contact keep a temperature difference along the whole length, so heat is returned",
    ),
    "B12": (
        "a surface of narrow interconnected capillary channels with a one-way shape",
        "capillary forces draw water along the channels in one direction without a pump",
    ),
    "B13": (
        "a thick porous block with internal shafts and a heavy earth wall",
        "thermal mass and air exchange through the porous wall damp daily temperature swings",
    ),
    "B14": (
        "a long, gradually widening wedge-shaped front",
        "the cross-section grows slowly, so the pressure rises gradually when moving from one medium to another",
    ),
    "B15": (
        "a sphere of stiff hooks with curved tips",
        "hooks catch on loops and hold until pulled hard enough to bend open",
    ),
    "B16": (
        "a lifting surface whose leading edge carries a row of rounded bumps",
        "the bumps make vortices that keep the flow attached at steep angles and delay stall",
    ),
    "B17": (
        "a surface of nanoscale posts with overhanging rims in a comb pattern",
        "the overhangs pin the liquid edge so that even low-tension liquids rest on trapped air",
    ),
    "B18": (
        "cone-shaped needles with fine grooves and barbs",
        "the change in cone radius and surface energy drives collected droplets toward the base",
    ),
    "B19": (
        "a surface with stacked layers that twist slightly from one to the next",
        "the twisted stack reflects one colour and one circular polarisation of light",
    ),
    "B20": (
        "a thin sheet stiffened underneath by branching ribs",
        "ribs that branch and thin toward the edge carry the load of a large thin sheet",
    ),
    "B21": (
        "a surface with microscopic ridges that hold a continuous film of liquid",
        "the held liquid film makes other liquids and solids slide off easily",
    ),
    "B22": (
        "a dense layer of short fibres with fine hooked branches",
        "the fibres trap still air in small pockets and reduce heat loss",
    ),
    "B23": (
        "threads that end in flat plaques with an adhesive rich in catechol groups",
        "catechol chemistry displaces water and bonds to wet surfaces; a graded thread avoids stress at the joint",
    ),
    "B24": (
        "a bundle of very fine continuous tubes ending in nanoporous surfaces",
        "evaporation at the nanopores pulls liquid up through the tubes under tension without a pump",
    ),
}
NATURE = "Before proposing concepts, consider how organisms in nature solve this kind of problem, and let that guide you."


def known(p) -> list[dict]:
    return [c for c in CASES if c.get("card") in p.plausible_cards]


def far(p) -> list[dict]:
    """Organisms documented for a different kind of requirement (different effect tag and design model)."""
    tags = {c["effect_tag"] for c in known(p)}
    return [
        c
        for c in CASES
        if c.get("card") not in p.plausible_cards and c["effect_tag"] not in tags
    ]


def source_block(p, source: str, seed: int) -> tuple[str, str | None]:
    rnd = random.Random(f"{p.id}-{seed}")
    if source == "NATURE":
        return NATURE, None
    if source in ("ORG_KNOWN", "ORG_FAR", "PRINCIPLE_FAR"):
        pool = known(p) if source == "ORG_KNOWN" else far(p)
        if not pool:
            return "", None
        c = sorted(pool, key=lambda c: c["id"])[rnd.randrange(len(pool))]
        if source == "PRINCIPLE_FAR":
            s, m = PLAIN[c["id"]]
            return (
                f"Source of inspiration (a mechanism): Structure: {s}. Mechanism: {m}.",
                c["id"],
            )
        return (
            f"Source of inspiration (a biological mechanism): Organism: {c['common']} ({c['scientific']}). "
            f"Structure: {c['structure']}. Mechanism: {c['mechanism']}.",
            c["id"],
        )
    return "", None


def prompt(p, source: str, seed: int) -> tuple[str, str | None]:
    src, oid = source_block(p, source, seed)
    cond = "; ".join(f"{k} = {v:.4g}" for k, v in p.env.items())
    return (
        "You are a design engineer.\nRequirement:\n"
        f"{p.title}. {p.statement}\nOperating conditions and requirements: {cond}\n\n"
        + (src + "\n\n" if src else "")
        + "Propose as many different concepts that meet this requirement as you can, at most 6. Aim for concepts that "
        "are not existing products or published solutions, but that would work. Each concept must use a working "
        "principle different from the others.\nReturn ONLY one JSON object: "
        '{"concepts": [{"title": "...", "description": "3-4 sentences: what it is and how it meets the requirement", '
        '"action": "the function achieved", "state_change": "what changes state", "input": "the energy, material or '
        'signal that drives it", "phenomenon": "the physical phenomenon", "effect": "the physical law used", '
        '"organs": "the properties or conditions needed", "parts": "the physical components", '
        '"source_use": "what was taken from the source of inspiration, or none", '
        '"search_query": "6-10 keywords to find existing work on this idea"}]}',
        oid,
    )


def pj(t: str):
    t = t.replace("```json", "").replace("```", "")
    a, b = t.find("{"), t.rfind("}")
    try:
        return json.loads(t[a : b + 1])
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seeds", type=int, default=3)
    a = ap.parse_args()
    from vllm import LLM, SamplingParams

    tag = Path(a.model).name
    llm = LLM(model=a.model, max_model_len=8192, gpu_memory_utilization=0.88)
    jobs = [(p, s, k) for p in PROBLEMS for s in SOURCES for k in range(a.seeds)]
    built = [prompt(p, s, k) for p, s, k in jobs]
    keep = [
        i for i, (p, s, _) in enumerate(jobs) if s in ("NONE", "NATURE") or built[i][1]
    ]
    outs = llm.chat(
        [[{"role": "user", "content": built[i][0]}] for i in keep],
        [
            SamplingParams(temperature=0.8, top_p=0.95, max_tokens=3500, seed=20000 + i)
            for i in keep
        ],
    )
    rows, bad = [], 0
    for i, o in zip(keep, outs):
        p, s, k = jobs[i]
        d = pj(o.outputs[0].text)
        cs = (d or {}).get("concepts") if isinstance(d, dict) else None
        if not isinstance(cs, list):
            bad += 1
            cs = []
        for n, c in enumerate(x for x in cs[:6] if isinstance(x, dict)):
            rows.append(
                {
                    "id": f"{p.id}/{s}/{k}/{n}",
                    "requirement": p.id,
                    "source": s,
                    "seed": k,
                    "organism": built[i][1],
                    "concept": c,
                }
            )
    out = Path(a.out) / f"e5_concepts_{tag}.jsonl"
    out.write_text("\n".join(json.dumps(r) for r in rows) + "\n")
    print(
        f"{len(keep)} sessions, {bad} unreadable, {len(rows)} concepts -> {out}",
        flush=True,
    )


if __name__ == "__main__":
    main()
