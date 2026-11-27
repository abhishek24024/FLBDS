#!/usr/bin/env python3
"""E5-R dated test sets (local, network): real inventions judged only against work published before their date.

NEW_EFFECT     the invention used a physical effect not used before for this function -> should be called novel
INCREMENTAL    famous and new as a design, but the same effect as earlier work -> should NOT be called novel (>= 3)
Prior art: pool papers of the requirement published before the year, plus Crossref papers published before it.
Usage: python scripts/v12/r_dated.py POOL.json OUT.jsonl
"""

from __future__ import annotations

import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e5_retrieve import UA, Tfidf, concept_text

# Crossref is searched by the FUNCTION (never the invention's effect), so earlier solutions to the same need are found.
FUNCTION_QUERY = {
    "GECKO_TAPE": "wall climbing robot adhesion glass",
    "ELECTROADHESION_CLIMB": "wall climbing robot adhesion glass",
    "LIQUID_INFUSED_RADOME": "radome rain water film hydrophobic coating",
    "ION_FOG_COLLECTOR": "fog collection mesh water harvesting",
    "GECKO_SPACE_GRIPPER": "spacecraft capture grasping mechanism debris",
    "DAYTIME_RADIATIVE": "radiative cooling roof passive",
    "FOG_HARP": "fog collection mesh water harvesting",
    "HOLLOW_MICROLATTICE": "lightweight sandwich panel core lattice truss",
    "BOULIGAND_PANEL": "composite floor panel aircraft laminate",
}

# (id, requirement, year of first publication, kind, reference, concept)
DATED = [
    (
        "GECKO_TAPE",
        "P-ADH-01",
        2003,
        "NEW_EFFECT",
        "Geim et al., Nature Materials 2:461, 2003",
        {
            "title": "Micro-pillar dry adhesive pads",
            "description": "Pads covered with dense arrays of flexible polymer "
            "micro-pillars. Each pillar makes intimate contact with the glass and the pad holds by van der Waals forces; "
            "peeling releases it. No liquid, suction or power.",
            "effect": "van der Waals adhesion",
            "parts": "polymer micro-pillar array on a backing",
        },
    ),
    (
        "ELECTROADHESION_CLIMB",
        "P-ADH-01",
        2008,
        "NEW_EFFECT",
        "Prahlad et al., ICRA 2008",
        {
            "title": "Compliant electroadhesive tread",
            "description": "Interdigitated electrodes under a thin dielectric "
            "film on compliant tread pads. A few kilovolts induce opposite charges in the glass and hold the robot by "
            "electrostatic attraction; switching off releases it.",
            "effect": "electrostatic attraction (electroadhesion)",
            "parts": "electrodes, dielectric film, compliant pads, high-voltage supply",
        },
    ),
    (
        "LIQUID_INFUSED_RADOME",
        "P-WET-02",
        2011,
        "NEW_EFFECT",
        "Wong et al., Nature 477:443, 2011",
        {
            "title": "Lubricant-infused radome skin",
            "description": "A porous textured polymer skin infused with an "
            "immiscible fluorinated lubricant. Rain drops slide on a smooth liquid surface at small tilt angles, so no "
            "water film forms.",
            "effect": "lubricant-infused slippery surface",
            "parts": "porous polymer layer, fluorinated lubricant",
        },
    ),
    (
        "ION_FOG_COLLECTOR",
        "P-MT-03",
        2015,
        "NEW_EFFECT",
        "Damak & Varanasi, APS DFD 2015; Sci. Adv. 4:eaao5323, 2018",
        {
            "title": "Space-charge fog collector",
            "description": "An ion emitter upstream of the mesh charges the fog "
            "droplets by corona discharge; an electric field between emitter and grounded mesh drives the charged "
            "droplets onto the wires instead of letting them flow around.",
            "effect": "electrostatic capture of charged droplets",
            "parts": "ion emitter, grounded mesh, power supply",
        },
    ),
    (
        "GECKO_SPACE_GRIPPER",
        "P-ADH-03",
        2013,
        "NEW_EFFECT",
        "JPL/Stanford gecko grippers (Jiang et al., Sci. Robot. 2017)",
        {
            "title": "Directional micro-wedge gripping pads",
            "description": "Pads of silicone micro-wedges that adhere by "
            "van der Waals forces once loaded in shear. Almost no preload is needed, they work in vacuum, and unloading "
            "releases them.",
            "effect": "van der Waals adhesion",
            "parts": "silicone micro-wedge tiles, tendon loading",
        },
    ),
    (
        "DAYTIME_RADIATIVE",
        "P-THM-01",
        2014,
        "INCREMENTAL",
        "Raman et al., Nature 515:540, 2014",
        {
            "title": "Photonic daytime radiative cooler roof",
            "description": "A multilayer photonic film that reflects "
            "about 97% of sunlight and emits strongly between 8 and 13 micrometres, cooling below ambient in sunlight by "
            "thermal radiation to the sky.",
            "effect": "thermal radiation to the sky",
            "parts": "multilayer dielectric stack on silver",
        },
    ),
    (
        "FOG_HARP",
        "P-MT-03",
        2018,
        "INCREMENTAL",
        "Shi et al., ACS Appl. Mater. Interfaces 10:11979, 2018",
        {
            "title": "Parallel-wire fog harp",
            "description": "A collector of parallel vertical wires instead of a woven "
            "mesh. Fog droplets impact the wires and drain down without clogging.",
            "effect": "inertial impaction",
            "parts": "parallel vertical wires, frame, gutter",
        },
    ),
    (
        "HOLLOW_MICROLATTICE",
        "P-STR-02",
        2011,
        "INCREMENTAL",
        "Schaedler et al., Science 334:962, 2011",
        {
            "title": "Hollow-tube micro-lattice core",
            "description": "A panel core of an ultralight lattice of hollow "
            "nickel tubes made by polymer waveguide templating and plating. Loads are carried axially by the struts.",
            "effect": "axially loaded struts",
            "parts": "hollow-tube lattice core, face sheets",
        },
    ),
    (
        "BOULIGAND_PANEL",
        "P-STR-03",
        2014,
        "INCREMENTAL",
        "Grunenfelder et al., Acta Biomater. 10:3997, 2014",
        {
            "title": "Helicoidal carbon-fibre floor panel",
            "description": "A carbon-fibre laminate floor panel whose plies "
            "rotate by a small angle from one to the next, giving stiffness and damage tolerance.",
            "effect": "fibre reinforcement",
            "parts": "carbon-fibre plies in helicoidal stacking",
        },
    ),
]


def crossref_before(q: str, year: int, rows: int) -> list[dict]:
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode(
        {
            "query": q,
            "rows": rows,
            "select": "DOI,title,abstract,issued",
            "filter": f"has-abstract:true,until-pub-date:{year - 1}-12-31",
        }
    )
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            items = json.loads(urllib.request.urlopen(req, timeout=60).read())[
                "message"
            ]["items"]
            break
        except Exception:  # network: retry, then give up
            time.sleep(5 * (attempt + 1))
    else:
        return []
    import re

    return [
        {
            "from": "crossref",
            "id": i.get("DOI"),
            "title": (i.get("title") or [""])[0],
            "year": ((i.get("issued") or {}).get("date-parts") or [[None]])[0][0],
            "abstract": re.sub(r"<[^>]+>", " ", i.get("abstract", ""))[:700],
        }
        for i in items
        if (((i.get("issued") or {}).get("date-parts") or [[9999]])[0][0] or 9999)
        < year
    ]


def main():
    pool = json.loads(Path(sys.argv[1]).read_text())["pool"]
    out = []
    for cid, req, year, kind, ref, c in DATED:
        earlier = [d for d in pool[req] if d.get("year") and d["year"] < year]
        top = (
            Tfidf([d["title"] + " " + d["abstract"] for d in earlier]).top(
                concept_text(c), 10
            )
            if earlier
            else []
        )
        docs = [
            {
                "from": "pool",
                **{k: earlier[i][k] for k in ("id", "title", "year")},
                "abstract": earlier[i]["abstract"][:700],
            }
            for i in top
        ]
        q = FUNCTION_QUERY[cid]
        found = crossref_before(q, year, 20)
        time.sleep(1.0)
        docs += found[: 14 - len(docs)]
        out.append(
            {
                "id": f"{req}/{kind}/{cid}",
                "requirement": req,
                "source": kind,
                "seed": 0,
                "organism": None,
                "from_paper": ref,
                "before_year": year,
                "concept": c,
                "prior_art": docs,
                "crossref_before": found,
            }
        )
        print(
            cid,
            year,
            "pool before",
            len(earlier),
            "shown",
            len(docs),
            "crossref before",
            len(found),
            flush=True,
        )
    Path(sys.argv[2]).write_text("\n".join(json.dumps(r) for r in out) + "\n")


if __name__ == "__main__":
    main()
