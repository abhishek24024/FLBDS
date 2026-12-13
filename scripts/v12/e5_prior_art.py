#!/usr/bin/env python3
"""E5 step 1: a fixed pool of existing solutions per requirement card, collected BEFORE any concept is generated.

Two function-level queries per requirement card (the need, not a solution) to OpenAlex; up to 50 works with abstracts
each. Papers only: patents and products are not covered, so novelty is measured against published research.
Usage: python scripts/v12/e5_prior_art.py OUT.json
"""

from __future__ import annotations

import json
import sys
import time
import urllib.parse
import urllib.request

UA = "academic-research-script/0.1"
QUERIES = {
    "P-THM-01": [
        "passive cooling of outdoor telecom cabinet",
        "passive roof cooling hot desert climate",
    ],
    "P-THM-02": [
        "passive temperature control vaccine storage off-grid",
        "passive cooling roof panel cold store",
    ],
    "P-THM-03": [
        "passive cooling lightweight emergency shelter hot humid",
        "thermal comfort relief shelter roof liner",
    ],
    "P-THM-04": [
        "data centre waste heat recovery liquid heat exchanger",
        "compact low pressure drop liquid heat recuperator",
    ],
    "P-THM-05": [
        "avionics coolant heat recovery compact heat exchanger",
        "lightweight aircraft heat exchanger core",
    ],
    "P-STR-01": [
        "lightweight stiff floor panel unmanned aerial vehicle",
        "drone payload structure lightweight panel",
    ],
    "P-STR-02": [
        "satellite equipment panel lightweight stiff structure",
        "spacecraft panel stiffness mass optimisation",
    ],
    "P-STR-03": [
        "aircraft cabin floor panel lightweight",
        "aircraft floor panel bending stiffness core",
    ],
    "P-FLD-01": [
        "aircraft fuselage turbulent skin friction drag reduction",
        "surface film drag reduction airliner",
    ],
    "P-FLD-02": [
        "ship hull drag reduction surface",
        "container ship frictional resistance reduction",
    ],
    "P-FLD-03": [
        "wind turbine blade surface drag reduction",
        "wind turbine blade aerodynamic surface treatment",
    ],
    "P-ADH-01": [
        "climbing robot adhesion glass facade",
        "reversible adhesion wall climbing inspection robot",
    ],
    "P-ADH-02": [
        "residue-free gripper wafer handling",
        "gripping display glass without contamination",
    ],
    "P-ADH-03": [
        "spacecraft servicing grasping adhesion vacuum",
        "space debris capture adhesive gripper",
    ],
    "P-WET-01": [
        "self-cleaning solar panel cover glass dust",
        "photovoltaic soiling mitigation coating",
    ],
    "P-WET-02": [
        "radome rain water film shedding",
        "antenna radome hydrophobic surface rain attenuation",
    ],
    "P-OPT-01": [
        "pigment-free colour security film anti-counterfeiting",
        "structural colour green film",
    ],
    "P-OPT-02": [
        "fade-proof blue coating structural colour",
        "non-fading pigment-free blue colour",
    ],
    "P-OPT-03": [
        "near infrared reflecting window film transparent",
        "spectrally selective heat mirror glazing",
    ],
    "P-MT-01": [
        "underwater sensor passive oxygen supply",
        "gas exchange membrane underwater passive",
    ],
    "P-MT-02": [
        "bubble-free aeration membrane aquaculture",
        "oxygen transfer aquaculture energy efficient",
    ],
    "P-MT-03": ["fog water collection village", "fog harvesting mesh efficiency"],
    "P-MT-04": [
        "fog irrigation coastal desert agriculture",
        "atmospheric water collection irrigation arid",
    ],
}


def abstract(inv: dict | None) -> str:
    if not inv:
        return ""
    words = sorted((i, w) for w, pos in inv.items() for i in pos)
    return " ".join(w for _, w in words)


def fetch(q: str) -> list[dict]:
    url = "https://api.openalex.org/works?" + urllib.parse.urlencode(
        {
            "search": q,
            "per-page": 50,
            "filter": "has_abstract:true",
            "select": "id,doi,title,publication_year,abstract_inverted_index",
        }
    )
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    data = json.loads(urllib.request.urlopen(req, timeout=60).read())
    return [
        {
            "id": w["id"],
            "doi": w.get("doi"),
            "title": w.get("title") or "",
            "year": w.get("publication_year"),
            "abstract": abstract(w.get("abstract_inverted_index"))[:1500],
            "query": q,
        }
        for w in data["results"]
    ]


def main():
    pool: dict[str, list[dict]] = {}
    for pid, qs in QUERIES.items():
        seen: dict[str, dict] = {}
        for q in qs:
            for w in fetch(q):
                if len(w["abstract"]) > 200:
                    seen.setdefault(w["id"], w)
            time.sleep(1.2)
        pool[pid] = list(seen.values())
        print(pid, len(pool[pid]), flush=True)
    with open(sys.argv[1], "w") as f:
        json.dump(
            {"source": "OpenAlex", "date": time.strftime("%Y-%m-%d"), "pool": pool},
            f,
            indent=0,
        )


if __name__ == "__main__":
    main()
