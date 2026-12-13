#!/usr/bin/env python3
"""Re-run the E3c pilot comparison with the V12 optimiser (log scale for wide ranges, Sobol start).

For each E3 pilot run (requirement card held fixed): the language model's own design model, the fixed rule (first
compatible design model), a random compatible design model, and the best compatible design model (upper bound),
each followed by flbds.v11.design.optimise. Usage: python scripts/v12/e3c_logscale.py [results_dir]
"""

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from flbds.v11.design import compatible_models, optimise
from flbds.v11.problems import PROBLEMS

PROB = {p.id: p for p in PROBLEMS}
d = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "docs/v11/results")
rows = [json.loads(x) for x in open(d / "e3_modeb.jsonl")]
cache: dict = {}


def opt(cid, pid):
    if (cid, pid) not in cache:
        cache[(cid, pid)] = optimise(cid, PROB[pid].env).as_dict()
    return cache[(cid, pid)]


rng = np.random.default_rng(0)
out = []
for r in rows:
    pid = r["problem_id"]
    comp = compatible_models(PROB[pid].env)
    rec = {k: r[k] for k in ("case", "arm", "seed", "problem_id", "final_card")}
    rec["LLM_CHOICE"] = opt(r["final_card"], pid)["feasible"]
    rec["FIXED_RULE"] = opt(comp[0], pid)["feasible"]
    rec["RANDOM_COMPATIBLE"] = float(
        np.mean([opt(c, pid)["feasible"] for c in rng.choice(comp, 3)])
    )
    rec["BEST_COMPATIBLE"] = max(opt(c, pid)["feasible"] for c in comp)
    out.append(rec)
(d / "e3c_logscale.jsonl").write_text("\n".join(json.dumps(x) for x in out) + "\n")
summ = {}
for arm in ("IMG", "NAME", "NOBIO"):
    rs = [x for x in out if x["arm"] == arm]
    summ[arm] = {
        m: round(float(np.mean([x[m] for x in rs])), 3)
        for m in ("LLM_CHOICE", "FIXED_RULE", "RANDOM_COMPATIBLE", "BEST_COMPATIBLE")
    }
(d / "e3c_logscale_summary.json").write_text(json.dumps(summ, indent=1))
print(json.dumps(summ, indent=1))
