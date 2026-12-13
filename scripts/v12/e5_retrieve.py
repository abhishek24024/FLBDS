#!/usr/bin/env python3
"""E5 step 3: closest prior art for every concept, from two places:
  fixed pool  the 6 most similar papers (TF-IDF cosine) in the pool collected before generation (e5_prior_art.py)
  Crossref    4 papers found with the concept's own keywords (papers with an abstract)
Resumable: Crossref answers are cached. Usage: python scripts/v12/e5_retrieve.py CONCEPTS.jsonl POOL.json OUT.jsonl
"""

from __future__ import annotations

import json
import math
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

UA = "academic-research-script/0.1"


def words(t: str) -> list[str]:
    return [w for w in re.findall(r"[a-z]{3,}", t.lower())]


class Tfidf:
    def __init__(self, docs: list[str]):
        toks = [Counter(words(d)) for d in docs]
        df = Counter(w for t in toks for w in t)
        n = len(docs)
        self.idf = {w: math.log(n / c) for w, c in df.items()}
        self.vec = [self._v(t) for t in toks]

    def _v(self, t: Counter) -> dict[str, float]:
        v = {w: (1 + math.log(c)) * self.idf[w] for w, c in t.items() if w in self.idf}
        norm = math.sqrt(sum(x * x for x in v.values())) or 1.0
        return {w: x / norm for w, x in v.items()}

    def top(self, q: str, k: int) -> list[int]:
        v = self._v(Counter(words(q)))
        s = [sum(x * d.get(w, 0.0) for w, x in v.items()) for d in self.vec]
        return sorted(range(len(s)), key=lambda i: -s[i])[:k]


def concept_text(c: dict) -> str:
    keys = (
        "title",
        "description",
        "phenomenon",
        "effect",
        "organs",
        "parts",
        "search_query",
    )
    return " ".join(str(c.get(k, "")) for k in keys)


def crossref(q: str, cache: dict, path: Path) -> list[dict]:
    if q in cache:
        return cache[q]
    url = "https://api.crossref.org/works?" + urllib.parse.urlencode(
        {
            "query.bibliographic": q,
            "rows": 4,
            "filter": "has-abstract:true",
            "select": "DOI,title,abstract,issued",
        }
    )
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            items = json.loads(urllib.request.urlopen(req, timeout=60).read())[
                "message"
            ]["items"]
            break
        except Exception:
            time.sleep(5 * (attempt + 1))
    else:
        return []  # not cached: counted as missing, retried on the next run
    out = [
        {
            "doi": i.get("DOI"),
            "title": (i.get("title") or [""])[0],
            "year": ((i.get("issued") or {}).get("date-parts") or [[None]])[0][0],
            "abstract": re.sub(r"<[^>]+>", " ", i.get("abstract", ""))[:1200],
        }
        for i in items
    ]
    cache[q] = out
    with path.open("a") as f:
        f.write(json.dumps({"q": q, "r": out}) + "\n")
    time.sleep(1.0)
    return out


def main():
    cfile, pfile, ofile = map(Path, sys.argv[1:4])
    pool = json.loads(pfile.read_text())["pool"]
    index = {
        k: Tfidf([d["title"] + " " + d["abstract"] for d in v]) for k, v in pool.items()
    }
    cpath = ofile.with_suffix(".crossref_cache.jsonl")
    cache = {}
    if cpath.exists():
        for line in cpath.open():
            d = json.loads(line)
            cache[d["q"]] = d["r"]
    rows = [json.loads(x) for x in cfile.open()]
    missing = 0
    with ofile.open("w") as f:
        for n, r in enumerate(rows):
            c = r["concept"]
            skip = set(r.get("exclude", []))
            docs = [
                {
                    "from": "pool",
                    **{
                        k: pool[r["requirement"]][i][k]
                        for k in ("id", "title", "year", "abstract")
                    },
                }
                for i in index[r["requirement"]].top(concept_text(c), 6)
                if pool[r["requirement"]][i]["id"] not in skip
            ]
            q = str(c.get("search_query") or c.get("title") or "")[:200]
            found = crossref(q, cache, cpath)
            missing += not found
            docs += [
                {
                    "from": "crossref",
                    "id": d["doi"],
                    **{k: d[k] for k in ("title", "year", "abstract")},
                }
                for d in found
            ]
            for d in docs:
                d["abstract"] = d["abstract"][:700]
            f.write(json.dumps({**r, "prior_art": docs}) + "\n")
            if n % 200 == 0:
                print(n, len(rows), "missing", missing, flush=True)
    print(f"done {len(rows)} concepts, {missing} without Crossref results", flush=True)


if __name__ == "__main__":
    main()
