#!/usr/bin/env python3
"""Fetch the E1 photo set from iNaturalist: for each species, 3 research-grade observations (different observers)
whose photos are licensed CC0, CC BY or CC BY-SA, plus up to 3 species of the same genus as look-alike names for
the species-recognition model. Respects the API rate guidance (about 1 request per second).

Usage: python scripts/v12/fetch_inat_photos.py OUT_DIR
Writes OUT_DIR/photos/<slug>_<k>.jpg and OUT_DIR/manifest.json (licence and attribution per photo).
"""

from __future__ import annotations

import json
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

UA = {"User-Agent": "flbds-research-script/0.1 (academic, non-commercial)"}
API = "https://api.inaturalist.org/v1"
LICENSES = "cc-by,cc0,cc-by-sa"

# group "gold": organisms of the canonical gold set (textbook bio-inspired cases); "extra": other organisms
GOLD = [
    "Nelumbo nucifera",
    "Gekko gecko",
    "Isurus oxyrinchus",
    "Apis mellifera",
    "Morpho menelaus",
    "Stenocara gracilipes",
    "Argyroneta aquatica",
    "Cataglyphis bombycina",
    "Loxodonta africana",
    "Ardea cinerea",
    "Phrynosoma cornutum",
    "Alcedo atthis",
    "Arctium lappa",
    "Megaptera novaeangliae",
    "Tetrodontophora bielanensis",
    "Opuntia microdasys",
    "Chrysochroa fulgidissima",
    "Victoria amazonica",
    "Nepenthes alata",
    "Aptenodytes forsteri",
    "Mytilus edulis",
    "Sequoia sempervirens",
]
EXTRA = [
    "Moloch horridus",
    "Ligia exotica",
    "Salvinia molesta",
    "Psaltoda claripennis",
    "Greta oto",
    "Scincus scincus",
    "Odontodactylus scyllarus",
    "Haliotis rufescens",
    "Ramphastos toco",
    "Melanerpes carolinus",
    "Litoria caerulea",
    "Tyto alba",
    "Chrysina gloriosa",
    "Euplectella aspergillum",
    "Myxine glutinosa",
    "Dytiscus marginalis",
    "Echeneis naucrates",
    "Istiophorus platypterus",
    "Ostracion cubicus",
    "Onymacris unguicularis",
    "Camelus dromedarius",
    "Thunnus thynnus",
    "Sepia officinalis",
    "Trichonephila clavipes",
    "Strongylocentrotus purpuratus",
    "Papilio ulysses",
    "Hippocampus kuda",
    "Dionaea muscipula",
    "Mimosa pudica",
    "Oryza sativa",
    "Hippopotamus amphibius",
    "Ursus maritimus",
    "Sarracenia purpurea",
    "Hyla cinerea",
    "Bufo bufo",
    "Physalia physalis",
]


def get(url: str) -> dict:
    time.sleep(1.1)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read())


def slug(name: str) -> str:
    return name.lower().replace(" ", "_")


def main():
    out = Path(sys.argv[1])
    (out / "photos").mkdir(parents=True, exist_ok=True)
    manifest = {
        "source": "iNaturalist research-grade observations",
        "licenses_allowed": LICENSES,
        "species": [],
    }
    for group, names in (("gold", GOLD), ("extra", EXTRA)):
        for name in names:
            q = urllib.parse.urlencode(
                {
                    "taxon_name": name,
                    "quality_grade": "research",
                    "photos": "true",
                    "photo_license": LICENSES,
                    "per_page": 30,
                    "order_by": "votes",
                }
            )
            try:
                obs = get(f"{API}/observations?{q}")["results"]
            except Exception as e:
                print("FAIL obs", name, e, flush=True)
                continue
            picks, users = [], set()
            for o in obs:
                tx = o.get("taxon") or {}
                if tx.get("name") != name or not o.get("photos"):
                    continue
                uid = (o.get("user") or {}).get("id")
                if uid in users:
                    continue
                ph = o["photos"][0]
                if (ph.get("license_code") or "") not in LICENSES.split(","):
                    continue
                users.add(uid)
                picks.append((o, ph))
                if len(picks) == 3:
                    break
            rec = {"name": name, "group": group, "photos": [], "lookalikes": []}
            for k, (o, ph) in enumerate(picks):
                url = ph["url"].replace("square", "medium")
                fn = f"{slug(name)}_{k}.jpg"
                try:
                    time.sleep(0.5)
                    req = urllib.request.Request(url, headers=UA)
                    with urllib.request.urlopen(req, timeout=60) as r:
                        (out / "photos" / fn).write_bytes(r.read())
                except Exception as e:
                    print("FAIL photo", name, e, flush=True)
                    continue
                rec["photos"].append(
                    {
                        "file": fn,
                        "observation": o.get("uri"),
                        "license": ph.get("license_code"),
                        "attribution": ph.get("attribution"),
                    }
                )
            if obs:
                tx = obs[0].get("taxon") or {}
                rec["taxon_id"] = tx.get("id")
                rec["observations_count"] = tx.get("observations_count")
                anc = tx.get("ancestor_ids") or []
                genus_id = anc[-2] if len(anc) >= 2 else None
                if genus_id:
                    try:
                        q2 = urllib.parse.urlencode(
                            {
                                "parent_id": genus_id,
                                "rank": "species",
                                "per_page": 10,
                                "order_by": "observations_count",
                            }
                        )
                        sib = get(f"{API}/taxa?{q2}")["results"]
                        rec["lookalikes"] = [
                            s["name"] for s in sib if s.get("name") != name
                        ][:3]
                    except Exception as e:
                        print("FAIL taxa", name, e, flush=True)
            manifest["species"].append(rec)
            print(
                group, name, len(rec["photos"]), "photos", rec["lookalikes"], flush=True
            )
    (out / "manifest.json").write_text(json.dumps(manifest, indent=1))


if __name__ == "__main__":
    main()
