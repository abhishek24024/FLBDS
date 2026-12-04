#!/usr/bin/env python3
"""E5-R3 (local, network): known-solution search for pipeline G. For each requirement and each of the fixed effects,
Crossref papers for "function query + effect name", so effects already used for the function are found directly.

Rules: docs/v12/experiments.md, E5-R3. Usage: python scripts/v12/r_known_search.py OUT.json [ROWS]
Resumable: requirements already in OUT.json are skipped.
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
from r_common import EFFECTS
from r_function_search import QUERY


def short(effect: str) -> str:
    """Effect name without its bracketed gloss, e.g. 'superhydrophobicity (Cassie-Baxter state)' -> 'superhydrophobicity'."""
    return re.sub(r"\s*\(.*?\)", "", effect).strip()


def search(q: str, rows: int) -> list[dict]:
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode(
        {
            "query": q,
            "rows": rows,
            "filter": "has-abstract:true",
            "select": "DOI,title,abstract,issued",
        }
    )
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            return json.loads(urllib.request.urlopen(req, timeout=90).read())[
                "message"
            ]["items"]
        except Exception:  # network: retry, then give up on this query
            time.sleep(5 * (attempt + 1))
    return []


def main():
    out_path = Path(sys.argv[1])
    rows = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    out = json.loads(out_path.read_text()) if out_path.exists() else {}
    for rid, fq in QUERY.items():
        if rid in out:
            continue
        seen, papers = set(), []
        for e in EFFECTS:
            for i in search(f"{fq} {short(e)}", rows):
                if i.get("DOI") and i["DOI"] not in seen:
                    seen.add(i["DOI"])
                    papers.append(
                        {
                            "from": "known_search",
                            "query_effect": e,
                            "id": i["DOI"],
                            "title": (i.get("title") or [""])[0],
                            "year": (
                                (i.get("issued") or {}).get("date-parts") or [[None]]
                            )[0][0],
                            "abstract": re.sub(r"<[^>]+>", " ", i.get("abstract", ""))[
                                :900
                            ],
                        }
                    )
            time.sleep(0.5)
        out[rid] = papers
        out_path.write_text(json.dumps(out))
        print(rid, len(papers), flush=True)


if __name__ == "__main__":
    main()
