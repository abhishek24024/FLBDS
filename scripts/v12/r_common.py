"""E5-R shared parts: the fixed effect list, prompts, parsing and the two novelty rules (J: judge, G: graph).

Rules are in docs/v12/experiments.md (E5-R), written before any E5-R score.
"""

from __future__ import annotations

import json
import re

# One fixed list of physical effects (the working principle a design relies on). Both the concept and every prior-art
# paper are tagged from this list, so "same effect" is a lookup, not a judgement.
EFFECTS: tuple[str, ...] = (
    # heat
    "heat conduction",
    "forced convection",
    "natural convection",
    "thermal radiation emission to the sky (radiative cooling)",
    "solar reflection",
    "latent heat of phase change",
    "sensible heat storage (thermal mass)",
    "evaporative cooling",
    "thermoelectric (Peltier/Seebeck) effect",
    "two-phase heat pipe (evaporation-condensation with capillary return)",
    "low thermal conductivity insulation (gas or vacuum)",
    "turbulence or mixing enhancement of heat transfer",
    "counter-current heat exchange",
    # structure
    "bending stiffness from separated face sheets (sandwich)",
    "axially loaded struts (lattice or truss)",
    "geometric stiffening (corrugation, ribs, folds)",
    "fibre reinforcement (composite)",
    "material density or thickness grading",
    "shape-memory effect (martensitic transformation)",
    "shape-memory polymer transition",
    "thermal expansion actuation",
    "piezoelectric effect",
    "electroactive polymer deformation",
    # flow and drag
    "riblets (streamwise grooves damping near-wall turbulence)",
    "air layer or plastron slip on a superhydrophobic surface",
    "air lubrication (injected bubbles or air cavity)",
    "lubricant-infused slippery surface",
    "compliant wall",
    "drag-reducing polymer or surfactant additives",
    "streamlining or shape optimisation (pressure and wave drag)",
    "boundary-layer suction or blowing",
    "laminar flow control",
    "surface smoothing (roughness reduction)",
    "active flow control by moving surfaces or actuators",
    "vortex generators",
    "inertial impaction of droplets",
    "centrifugal or cyclonic separation",
    # adhesion and gripping
    "van der Waals adhesion of fibrils or soft contact (dry adhesion)",
    "suction (pressure difference)",
    "Bernoulli or air-flow gripping",
    "capillary (liquid bridge) adhesion",
    "electroadhesion (electrostatic attraction)",
    "magnetic attraction",
    "mechanical interlocking or friction",
    "pressure-sensitive or chemical adhesive",
    "granular jamming",
    "magnetorheological or electrorheological fluid",
    "acoustic (ultrasonic) levitation or squeeze film",
    # wetting and cleaning
    "superhydrophobicity (Cassie-Baxter state)",
    "hydrophilic sheeting (superhydrophilicity)",
    "photocatalytic self-cleaning",
    "electrowetting",
    "vibration-induced droplet removal",
    "electrostatic or electrodynamic dust removal",
    "heating to evaporate or melt water",
    "wettability gradient or patterned wettability transport",
    "capillary wicking",
    "gravity drainage",
    # optics
    "thin-film or multilayer interference (Bragg reflection)",
    "photonic crystal band gap",
    "cholesteric (chiral) selective reflection",
    "plasmonic resonance",
    "diffraction grating",
    "light scattering (Mie, structural white)",
    "pigment or dye absorption",
    "metallic reflection",
    "free-electron reflection of transparent conductive oxides (low-e)",
    "guided-mode resonance",
    "birefringence",
    # mass transfer
    "gas diffusion through gas-filled pores of a hydrophobic membrane",
    "solution-diffusion through a dense membrane",
    "pressure-driven gas transfer",
    "condensation on a surface cooled below the dew point",
    "hygroscopic sorption and desorption",
    "electrostatic capture of charged droplets",
    "osmosis or electro-osmosis",
)
OTHER = "other"

TEMPLATE_KEYS = ("title", "function", "how_it_works", "physical_effect", "key_parts")


def parse_json(text: str, need: str) -> dict | None:
    """Last JSON object in the text that has key `need` (reasoning models may write braces before the answer)."""
    text = text.replace("```json", "").replace("```", "")
    ends = [m.end() for m in re.finditer(r"\}", text)]
    for end in reversed(ends):
        depth = 0
        for i in range(end - 1, -1, -1):
            depth += {"}": 1, "{": -1}.get(text[i], 0)
            if depth == 0:
                try:
                    d = json.loads(text[i:end])
                except ValueError:
                    break
                if isinstance(d, dict) and need in d:
                    return d
                break
    return None


def concept_view(c: dict) -> dict:
    return {
        k: str(c.get(k, ""))[:600]
        for k in (
            "title",
            "description",
            "action",
            "effect",
            "phenomenon",
            "organs",
            "parts",
        )
    }


def rewrite_prompt(c: dict, requirement: str) -> str:
    return (
        "Rewrite this engineering concept into a fixed neutral template so that every concept reads the same way.\n"
        "Rules: plain technical English; no names of organisms, people, products, brands or papers; no words about "
        "nature, biology or inspiration; no citations, numbers of references, or method names from a paper; keep the "
        "mechanism exactly as given, do not improve or correct it; use generic engineering terms, no material grades, "
        "process names or numbers; keep to the word limits exactly.\n\n"
        f"Requirement: {requirement}\n\nConcept: {json.dumps(concept_view(c))}\n\n"
        'Return ONLY JSON: {"title": "3-5 words", "function": "at most 8 words", "how_it_works": "exactly 2 sentences, '
        '25-30 words in total", "physical_effect": "at most 6 words", "key_parts": "at most 8 words"}'
    )


def show(n: dict) -> str:
    return json.dumps({k: n.get(k, "") for k in TEMPLATE_KEYS})


def judge_prompt(n: dict, requirement: str, docs: list[dict]) -> str:
    papers = "\n".join(
        f"[{i + 1}] {d['title']} ({d['year']}). {d['abstract'][:700]}"
        for i, d in enumerate(docs)
    )
    return (
        "You assess an engineering concept. Be strict and literal.\n\n"
        f"Requirement: {requirement}\n\nConcept: {show(n)}\n\n"
        "STEP 1, physics. Name the physical law the concept relies on; say whether that law acts in the direction the "
        "concept claims (for example, heating a surface does not increase condensation on it; water is not attracted "
        "by a magnet; vibration lowers friction rather than raising it). physics_valid = yes if the law is real and "
        "acts in the claimed direction, even if the effect may be too small for this requirement: size is judged under "
        "fit, not here. magnitude_ok = whether the effect is large enough for the requirement.\n"
        "STEP 2, novelty, against these existing works:\n"
        f"{papers}\n\n"
        "For EVERY work: same_function (yes only if it serves the same function as the concept), and whether the "
        "concept's parts, organs (required properties), effect (physical law), phenomenon, input (what drives it) and "
        "state_change are same, different or unclear compared with that work. Two effects are the same if they are the "
        "same physical law, even if named differently.\n"
        "STEP 3: known = the name of any existing product, patent or publication you know that serves the same "
        'function with the same physical effect, or "none"; feasibility = 0 (violates physics or cannot be built), 1 '
        "(possible but a major unsolved problem), 2 (could be built with existing technology); fit = 0, 1 or 2 for how "
        "fully it meets the requirement, including whether the effect is large enough (fit 0 if it is far too small).\n"
        'Return ONLY JSON: {"law": "...", "direction_ok": "yes|no", "magnitude_ok": "yes|no", "physics_valid": '
        '"yes|no", "docs": [{"n": 1, "same_function": "yes|no", "parts": "same|different|unclear", "organs": "...", '
        '"effect": "...", "phenomenon": "...", "input": "...", "state_change": "..."}], "known": "...", '
        '"feasibility": 0, "fit": 0, "reason": "one sentence"}'
    )


# ---- E5-P: decision-tree physics check -----------------------------------------------------------------------
# After Linsey (2007) as used by Vandevenne et al. (2016, kappa 0.86): fixed yes/no questions instead of one holistic
# judgement. The first five questions are "is it technically feasible?"; the last is "is it technically difficult for
# the context?". Examples are generic textbook cases, none taken from a rated concept.
PHYSICS_QUESTIONS = (
    (
        "mechanism",
        (
            "Is there a real physical effect that by itself produces the claimed function? Answer no for a name or "
            "buzzword with no way it could act (e.g. 'a nano-texture absorbs the impact' with no stated mechanism)."
        ),
    ),
    (
        "applies",
        (
            "Does that effect act on the materials and media actually involved? (e.g. a magnet does not hold aluminium or "
            "copper; a capillary bridge needs a liquid; a mechanism that needs a gas does not work in a liquid.)"
        ),
    ),
    (
        "direction",
        (
            "Does the effect change the relevant quantity in the direction the concept claims? (e.g. dissolving salt "
            "raises, not lowers, the boiling point; a rougher pipe wall raises, not lowers, turbulent friction.)"
        ),
    ),
    (
        "conservation",
        (
            "In steady operation, is the concept consistent with conservation of energy and mass and the second law? "
            "(e.g. nothing passive stays colder than every heat sink around it; a battery or flywheel cannot raise "
            "lasting power above its input; a closed loop gives no net force or flow from nothing.)"
        ),
    ),
    (
        "size",
        (
            "Is the effect within about a hundredfold of what the requirement needs, i.e. not negligible at this scale? "
            "(e.g. gravity between two small parts, or the radiation pressure of room light, is far too weak to hold "
            "an object.)"
        ),
    ),
)
DIFFICULT = (
    "difficult",
    (
        "If every answer above is yes: would building it be technically difficult for this context, needing a major "
        "unsolved development rather than existing technology?"
    ),
)


def physics_prompt(n: dict, requirement: str) -> str:
    qs = "\n".join(
        f"{i + 1}. {k}: {q}"
        for i, (k, q) in enumerate(PHYSICS_QUESTIONS + (DIFFICULT,))
    )
    keys = ", ".join(f'"{k}": "yes|no"' for k, _ in PHYSICS_QUESTIONS + (DIFFICULT,))
    return (
        "You check whether an engineering concept can work physically. Judge only the physics of the mechanism as "
        "described, not whether it is new, elegant or the best option. Answer each question yes or no.\n\n"
        f"Requirement: {requirement}\n\nConcept: {show(n)}\n\n"
        "First name the physical effect the concept relies on to deliver its function. Then answer:\n"
        f"{qs}\n\n"
        f'Return ONLY JSON: {{"effect": "...", {keys}, "reason": "one sentence on the first no, or why it works"}}'
    )


def physics_tree(j: dict | None) -> tuple[bool | None, int | None]:
    """One answer -> (physically valid, feasibility 0/1/2). A missing or non-yes/no answer to any of the five physics
    questions makes the answer unreadable (None, None): it is never counted as invalid."""
    if not isinstance(j, dict):
        return None, None
    a = [str(j.get(k, "")).strip().lower() for k, _ in PHYSICS_QUESTIONS]
    if any(x not in ("yes", "no") for x in a):
        return None, None
    if "no" in a:
        return False, 0
    return True, 1 if yes(j.get(DIFFICULT[0])) else 2


def physics_vote(answers: list[tuple[bool | None, int | None]]) -> dict:
    """Majority over k sampled answers. Valid or invalid needs more than half of ALL k answers (unreadable ones count
    against both), otherwise undecided, as inconsistent judge verdicts count as ties in MT-Bench. Feasibility of a
    valid concept: 2 only if more than half of its valid answers say 2."""
    k = len(answers)
    n_valid = sum(v is True for v, _ in answers)
    n_invalid = sum(v is False for v, _ in answers)
    valid = True if n_valid > k / 2 else False if n_invalid > k / 2 else None
    feas = None
    if valid is False:
        feas = 0
    elif valid is True:
        feas = 2 if sum(f == 2 for v, f in answers if v) > n_valid / 2 else 1
    read = n_valid + n_invalid
    return {
        "valid": valid,
        "feasibility": feas,
        "n_valid": n_valid,
        "n_invalid": n_invalid,
        "unreadable": k - read,
        "agree": round(max(n_valid, n_invalid) / read, 3) if read else None,
    }


EFFECT_MENU = "\n".join(f"- {e}" for e in EFFECTS)


def tag_paper_prompt(d: dict, requirement: str) -> str:
    return (
        f"Requirement: {requirement}\n\nPaper: {d['title']} ({d['year']}). {d['abstract'][:900]}\n\n"
        "1. serves_function: yes ONLY if the paper describes or tests a specific device, material or method built to "
        "perform the same function as the requirement (it may be in a different product). Answer no for studies of a "
        "physical effect or of biology, measurements, surveys of conditions, or devices for a different function.\n"
        "2. effects: the physical effects its solution relies on to deliver that function, chosen ONLY from this list "
        f'(at most 3; use "{OTHER}: <name>" if none fits):\n{EFFECT_MENU}\n'
        'Return ONLY JSON: {"serves_function": "yes|no", "effects": ["..."]}'
    )


def tag_concept_prompt(n: dict, requirement: str) -> str:
    """E5-R3: 1-2 effects that deliver the function, not the ones that drive or switch it."""
    return (
        f"Requirement: {requirement}\n\nConcept: {show(n)}\n\n"
        "Which physical effects deliver the function itself (what holds, reflects, insulates, lowers drag, captures "
        "water, and so on)? Give 1 effect, or 2 if both are needed. Do NOT list an effect that only drives, switches "
        "or powers the device (for example a shape-memory wire that closes a gripper is not what makes it hold). "
        f'Choose ONLY from this list (use "{OTHER}: <name>" if none fits):\n{EFFECT_MENU}\n'
        'Return ONLY JSON: {"effects": ["..."]}'
    )


def canon(e) -> str:
    """Map a tagged effect onto the list; anything else becomes 'other: <text>'."""
    t = str(e or "").strip().strip(".").lower()
    for x in EFFECTS:
        if t == x.lower():
            return x
    for x in EFFECTS:  # tolerate a shortened copy of the list entry
        if len(t) >= 8 and (x.lower().startswith(t) or t.startswith(x.lower())):
            return x
    return f"{OTHER}: {t}"


def yes(x) -> bool:
    return str(x).strip().lower() == "yes"


# ---- novelty rules -------------------------------------------------------------------------------------------
LEVELS = ("parts", "organs", "effect", "phenomenon", "input", "state_change")


def novelty_j(docs: list[dict]) -> int | None:
    """J: smallest 'highest differing element' over works with the same function; unclear = same; none -> None."""
    per = []
    for d in docs:
        if isinstance(d, dict) and yes(d.get("same_function")):
            per.append(
                max(
                    (
                        i + 1
                        for i, k in enumerate(LEVELS)
                        if str(d.get(k)).lower() == "different"
                    ),
                    default=0,
                )
            )
    return min(per) if per else None


def novel_g(effects, papers: list[dict]) -> bool | None:
    """G: True if no paper serving the function uses any of the concept's listed effects; None if none of its effects
    is on the list or no paper serves the function (cannot be decided). Off-list effects are ignored when a listed one
    exists. `effects` may be one effect (rounds 1-2) or a list (round 3)."""
    listed = [
        e
        for e in ([effects] if isinstance(effects, str) else effects)
        if not e.startswith(OTHER)
    ]
    if not listed:
        return None
    serving = [p for p in papers if p.get("serves")]
    if not serving:
        return None
    return all(e not in p.get("effects", ()) for p in serving for e in listed)
