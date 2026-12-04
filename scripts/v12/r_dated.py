#!/usr/bin/env python3
"""E5-R dated test sets (local, network): real inventions judged only against work published before their date.

NEW_EFFECT     the invention used a physical effect not used before for this function -> should be called novel
INCREMENTAL    famous and new as a design, but the same effect as earlier work -> should NOT be called novel (>= 3)
Prior art: pool papers of the requirement published before the year, plus Crossref papers published before it.
Usage: python scripts/v12/r_dated.py POOL.json OUT.jsonl [--heldout]   (--heldout: the E5-R3 held-out set)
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


# E5-R3 held-out set (docs/v12/experiments.md, E5-R3): never used to design any fix. Crossref is searched with the
# requirement's function query from r_function_search.py (names no effect).
HELDOUT = [
    ("RIBLETS", "P-FLD-01", 1978, "NEW_EFFECT", "Walsh & Weinstein, AIAA paper 78-1161, 1978",
     {"title": "Streamwise micro-groove skin",
      "description": "A surface covered with fine V-shaped grooves aligned with the flow, spaced a few tens of "
      "micrometres apart. The grooves restrain the sideways motion of near-wall turbulent eddies and lower turbulent "
      "skin friction by a few percent.",
      "effect": "streamwise grooves damping near-wall turbulence", "parts": "longitudinal V-groove surface"}),
    ("ELECTROSTATIC_CHUCK", "P-ADH-02", 1973, "NEW_EFFECT", "Wardly, Rev. Sci. Instrum. 44:1506, 1973",
     {"title": "Electrostatic wafer clamp",
      "description": "A flat electrode covered by a thin dielectric layer. A voltage between the electrode and the "
      "wafer induces opposite charges that clamp the wafer flat by electrostatic attraction; removing the voltage "
      "releases it. No vacuum and no adhesive.",
      "effect": "electrostatic attraction", "parts": "electrode, thin dielectric layer, voltage supply"}),
    ("ACOUSTIC_WAFER", "P-ADH-02", 1996, "NEW_EFFECT",
     "Hashimoto, Koike & Ueha, J. Acoust. Soc. Am. 100:2057, 1996",
     {"title": "Ultrasonic squeeze-film levitation stage",
      "description": "A plate vibrating in a flexural mode at ultrasonic frequency. The thin air film between plate "
      "and wafer is compressed every cycle and its time-averaged pressure holds the wafer a few tens of micrometres "
      "above the plate without contact.",
      "effect": "acoustic radiation pressure of a squeeze film", "parts": "vibrating plate, ultrasonic transducer"}),
    ("LOTUS_GLASS", "P-WET-01", 1997, "NEW_EFFECT", "Barthlott & Neinhuis, Planta 202:1, 1997",
     {"title": "Hierarchically rough water-repellent cover",
      "description": "A hydrophobic coating with combined micro- and nano-scale roughness. Water rests on the tips of "
      "the roughness with air beneath, contact angles exceed 150 degrees, and drops roll off at small tilt, picking "
      "up dust as they go.",
      "effect": "superhydrophobicity", "parts": "hydrophobic coating with micro- and nano-roughness"}),
    ("SUPERHYDROPHOBIC_HULL", "P-FLD-02", 1999, "NEW_EFFECT",
     "Watanabe, Udagawa & Udagawa, J. Fluid Mech. 381:225, 1999",
     {"title": "Air-retaining water-repellent hull coating",
      "description": "A highly water-repellent rough coating that keeps a thin layer of air in its texture under "
      "water. Water slips over the trapped air at the wall, which lowers frictional resistance.",
      "effect": "slip over a trapped air layer", "parts": "rough highly water-repellent coating"}),
    ("STICKYBOT", "P-ADH-01", 2008, "INCREMENTAL", "Kim et al., IEEE Trans. Robot. 24:65, 2008",
     {"title": "Directional micro-wedge climbing feet",
      "description": "Feet covered with angled polymer micro-wedges that make close contact when loaded in shear and "
      "hold by van der Waals forces; unloading releases them. The toes peel off in sequence while climbing.",
      "effect": "van der Waals adhesion", "parts": "angled polymer micro-wedges, compliant toes, tendons"}),
    ("SOFT_ELECTROADHESIVE_GRIPPER", "P-ADH-02", 2016, "INCREMENTAL", "Shintake et al., Adv. Mater. 28:231, 2016",
     {"title": "Electroadhesive soft fingers",
      "description": "Soft fingers with interdigitated electrodes inside an elastomer skin. A high voltage bends the "
      "fingers onto the object and induces charges in it, holding it by electrostatic attraction; switching off "
      "releases it.",
      "effect": "electrostatic attraction", "parts": "interdigitated electrodes, elastomer membranes, voltage supply"}),
    ("SOOT_TEMPLATE_COATING", "P-WET-01", 2012, "INCREMENTAL", "Deng et al., Science 335:67, 2012",
     {"title": "Transparent porous repellent shell coating",
      "description": "A transparent coating made by templating a fine nanoparticle network into a porous silica "
      "shell and making it hydrophobic. Water and oil drops sit on trapped air and roll off at small tilt.",
      "effect": "superhydrophobicity", "parts": "porous silica nanoparticle network, hydrophobic layer"}),
    ("GLASS_BEAD_COOLER", "P-THM-01", 2017, "INCREMENTAL", "Zhai et al., Science 355:1062, 2017",
     {"title": "Glass-microsphere polymer cooling film",
      "description": "A polymer film with randomly dispersed glass microspheres on a silver backing. It reflects most "
      "sunlight and emits strongly between 8 and 13 micrometres, cooling below ambient by thermal radiation to the "
      "sky.",
      "effect": "thermal radiation to the sky", "parts": "polymer film, glass microspheres, silver backing"}),
    ("WHITE_PAINT_COOLER", "P-THM-01", 2021, "INCREMENTAL", "Li et al., ACS Appl. Mater. Interfaces 13:21733, 2021",
     {"title": "Ultra-white particle roof paint",
      "description": "A paint of densely packed barium sulphate particles of broad size spread and no absorbing "
      "pigment. It scatters about 98% of sunlight and emits in the infrared, cooling the roof below ambient by "
      "radiation to the sky.",
      "effect": "solar scattering and thermal radiation to the sky", "parts": "barium sulphate particles, binder"}),
    ("RIBLET_FILM_2022", "P-FLD-01", 2022, "INCREMENTAL",
     "Lufthansa Technik and BASF, AeroSHARK riblet film, EASA approval 2022",
     {"title": "Adhesive micro-groove fuselage film",
      "description": "A thin adhesive film applied to large areas of the fuselage. Its surface carries micro-grooves "
      "about 50 micrometres apart, aligned with the flow, which lower turbulent skin friction.",
      "effect": "streamwise grooves damping near-wall turbulence", "parts": "adhesive polymer film with micro-grooves"}),
    ("AIR_LUBRICATED_HULL", "P-FLD-02", 2010, "INCREMENTAL",
     "Mizokami et al., Mitsubishi Heavy Industries Technical Review 47(3), 2010",
     {"title": "Hull-bottom air injection",
      "description": "Blowers inject air through openings in the flat bottom of the hull. A layer of bubbles forms "
      "along the bottom and lowers the frictional resistance.",
      "effect": "air lubrication", "parts": "blowers, air outlets in the hull bottom"}),
    ("POLYMER_MULTILAYER_MIRROR", "P-OPT-03", 2000, "INCREMENTAL", "Weber et al., Science 287:2451, 2000",
     {"title": "Coextruded birefringent multilayer film",
      "description": "Hundreds of alternating layers of two polymers, one of them birefringent, made by coextrusion. "
      "Interference between the layers reflects a chosen near-infrared band while the film stays clear to visible "
      "light.",
      "effect": "multilayer interference", "parts": "alternating polymer layers"}),
    ("FOG_MESH_DESIGN", "P-MT-03", 2013, "INCREMENTAL", "Park et al., Langmuir 29:13269, 2013",
     {"title": "Fine coated-fibre fog mesh",
      "description": "A mesh of fine fibres with spacing chosen for capture efficiency and a coating with low "
      "contact-angle hysteresis, so droplets that impact the fibres drain off before they clog the openings.",
      "effect": "inertial impaction of droplets", "parts": "fine-fibre mesh, low-hysteresis coating, gutter"}),
    ("OCTET_MICROLATTICE", "P-STR-02", 2014, "INCREMENTAL", "Zheng et al., Science 344:1373, 2014",
     {"title": "Octet-truss micro-lattice core",
      "description": "A panel core made of a micro-scale octet-truss lattice built by projection "
      "micro-stereolithography. Its struts carry load axially, so stiffness falls only in proportion to density.",
      "effect": "axially loaded struts", "parts": "octet-truss micro-lattice, face sheets"}),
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
    """python r_dated.py POOL.json OUT.jsonl [--heldout]"""
    heldout = "--heldout" in sys.argv
    args = [a for a in sys.argv[1:] if a != "--heldout"]
    pool = json.loads(Path(args[0]).read_text())["pool"]
    from r_function_search import QUERY

    out = []
    for cid, req, year, kind, ref, c in HELDOUT if heldout else DATED:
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
        q = QUERY[req] if heldout else FUNCTION_QUERY[cid]
        found = crossref_before(q, year, 20)
        time.sleep(1.0)
        docs += found[: 14 - len(docs)]
        out.append(
            {
                "id": f"{req}/{kind}/{cid}",
                "requirement": req,
                "source": kind,
                "split": "heldout" if heldout else "dev",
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
    Path(args[1]).write_text("\n".join(json.dumps(r) for r in out) + "\n")


if __name__ == "__main__":
    main()
