#!/usr/bin/env python3
"""E5-R2 (local, network): widen pipeline G's prior art. For each requirement, 200 Crossref papers found with a
hand-written query that names the FUNCTION, never a physical effect, so no effect is favoured.
Usage: python scripts/v12/r_function_search.py OUT.json
"""

from __future__ import annotations

import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from e5_retrieve import UA

QUERY = {
    "P-THM-01": "passive roof cooling solar heat gain enclosure",
    "P-THM-02": "passive cooling roof panel off-grid cold storage",
    "P-THM-03": "lightweight shelter roof heat gain hot humid climate",
    "P-THM-04": "liquid to liquid heat recovery exchanger compact",
    "P-THM-05": "compact liquid heat exchanger low pressure drop aircraft",
    "P-STR-01": "lightweight floor panel point load stiffness",
    "P-STR-02": "spacecraft equipment panel lightweight stiffness",
    "P-STR-03": "aircraft cabin floor panel lightweight",
    "P-FLD-01": "aircraft skin friction drag reduction surface",
    "P-FLD-02": "ship hull frictional resistance reduction",
    "P-FLD-03": "wind turbine blade drag reduction surface",
    "P-ADH-01": "wall climbing robot adhesion glass",
    "P-ADH-02": "wafer handling gripper residue free",
    "P-ADH-03": "spacecraft capture grasping mechanism",
    "P-WET-01": "solar panel cover glass self-cleaning water",
    "P-WET-02": "radome rain water film",
    "P-OPT-01": "anti-counterfeiting colour film security",
    "P-OPT-02": "non-fading blue colour coating",
    "P-OPT-03": "window film near infrared solar control",
    "P-MT-01": "underwater gas exchange membrane sensor housing",
    "P-MT-02": "bubbleless aeration membrane oxygen water",
    "P-MT-03": "fog water collection",
    "P-MT-04": "fog collection irrigation",
}


def page(q: str, offset: int) -> list[dict]:
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode(
        {"query": q, "rows": 100, "offset": offset, "filter": "has-abstract:true",
         "select": "DOI,title,abstract,issued"})
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            return json.loads(urllib.request.urlopen(req, timeout=90).read())["message"]["items"]
        except Exception:  # network: retry, then give up on this page
            time.sleep(5 * (attempt + 1))
    return []


def main():
    out = {}
    for rid, q in QUERY.items():
        items = page(q, 0) + page(q, 100)
        out[rid] = [{"from": "function_search", "id": i.get("DOI"), "title": (i.get("title") or [""])[0],
                     "year": ((i.get("issued") or {}).get("date-parts") or [[None]])[0][0],
                     "abstract": re.sub(r"<[^>]+>", " ", i.get("abstract", ""))[:900]} for i in items if i.get("DOI")]
        print(rid, len(out[rid]), flush=True)
        time.sleep(1.0)
    Path(sys.argv[1]).write_text(json.dumps(out))


if __name__ == "__main__":
    main()
