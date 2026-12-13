#!/usr/bin/env python3
"""E3c (CPU): what does the language model's *choice* add once an optimiser sets the numbers?

For every E3 run whose chosen requirement card (problem id) exists, keep that requirement card and compare ways of
choosing the design model (physics card), each followed by the same differential-evolution optimiser as E3b:

  LLM_SEEDED     the model's chosen design model, optimiser started from the model's own numbers (= E3b)
  LLM_UNSEEDED   the model's chosen design model, optimiser started without the model's numbers
  LISTED_FIRST   the first design model listed on the requirement card (a fixed lookup, no model)
  LISTED_RANDOM  a random design model among those listed on the requirement card (3 draws)
  ANY_RANDOM     a random design model among all 11 (3 draws)
  MOST_COMMON    the design model listed on the most requirement cards, always

Also reports partial credit: share of requirements met and worst margin, for the model's own design (before the
optimiser) and after it. Usage: python scripts/v11/e3c_choice_baselines.py [results_dir]
"""

import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from scipy.optimize import differential_evolution

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from flbds.v11.cards import CARDS
from flbds.v11.problems import PROBLEMS

PROB = {p.id: p for p in PROBLEMS}
CARD_IDS = sorted(CARDS)
MOST_COMMON = Counter(c for p in PROBLEMS for c in p.plausible_cards).most_common(1)[0][
    0
]
d = Path(sys.argv[1] if len(sys.argv) > 1 else ROOT / "docs/v11/results")
rows = [json.loads(line) for line in open(d / "e3_modeb.jsonl")]


def screen(card, design, env):
    try:
        return card.screen(design, env)
    except Exception:  # env or design does not fit this design model
        return None


def credit(res):
    if res is None:
        return {"passed": False, "frac_met": 0.0, "worst_margin": -1.0}
    cons = res.constraints
    met = sum(c.status == "PASS" for c in cons) / len(cons) if cons else 0.0
    return {
        "passed": bool(res.passed),
        "frac_met": float(met),
        "worst_margin": float(max(-1.0, min(1.0, res.min_margin))),
    }


def optimise(card_id, env, seed_design=None):
    card = CARDS[card_id]
    sp = card.design_space
    names = [p.name for p in sp]
    lo = np.array([p.lo for p in sp])
    hi = np.array([p.hi for p in sp])
    if screen(card, dict(zip(names, (lo + hi) / 2)), env) is None:
        return credit(None)

    def f(x):
        res = screen(card, dict(zip(names, map(float, x))), env)
        if res is None:
            return 10.0
        return -(res.min_margin if res.regime_ok else min(res.min_margin, -0.01))

    x0 = None
    if seed_design:

        def _v(n, a, b):
            try:
                v = float(seed_design.get(n))
            except (TypeError, ValueError):
                return (a + b) / 2
            e = 1e-6 * (b - a)
            return float(np.clip(v, a + e, b - e)) if np.isfinite(v) else (a + b) / 2

        x0 = np.array([_v(n, a, b) for n, a, b in zip(names, lo, hi)])
    r = differential_evolution(
        f,
        list(zip(lo, hi)),
        x0=x0,
        maxiter=40,
        popsize=12,
        seed=1,
        polish=True,
        tol=1e-6,
    )
    return credit(screen(card, dict(zip(names, map(float, r.x))), env))


out = []
rng = np.random.default_rng(0)
for r in rows:
    pid, cid = r["problem_id"], r["final_card"]
    rec = {k: r[k] for k in ("case", "arm", "seed", "problem_id", "final_card")}
    if pid not in PROB:
        rec["valid_problem"] = False
        out.append(rec)
        continue
    rec["valid_problem"] = True
    p = PROB[pid]
    seed_design = (r.get("final_design") or {}).get("design") or {}
    if cid in CARDS:
        rec["LLM_ONLY"] = (
            credit(screen(CARDS[cid], seed_design, p.env))
            if seed_design
            else credit(None)
        )
        rec["LLM_SEEDED"] = optimise(cid, p.env, seed_design)
        rec["LLM_UNSEEDED"] = optimise(cid, p.env)
    else:
        rec["LLM_ONLY"] = rec["LLM_SEEDED"] = rec["LLM_UNSEEDED"] = credit(None)
    rec["LISTED_FIRST"] = optimise(p.plausible_cards[0], p.env)
    rec["LISTED_RANDOM"] = [
        optimise(c, p.env) for c in rng.choice(p.plausible_cards, 3)
    ]
    rec["ANY_RANDOM"] = [optimise(c, p.env) for c in rng.choice(CARD_IDS, 3)]
    rec["MOST_COMMON"] = optimise(MOST_COMMON, p.env)
    out.append(rec)

(d / "e3c_choice_baselines.jsonl").write_text(
    "\n".join(json.dumps(x) for x in out) + "\n"
)

METHODS = [
    "LLM_ONLY",
    "LLM_SEEDED",
    "LLM_UNSEEDED",
    "LISTED_FIRST",
    "LISTED_RANDOM",
    "ANY_RANDOM",
    "MOST_COMMON",
]


def mean_of(x, key):
    return float(np.mean([v[key] for v in x])) if isinstance(x, list) else float(x[key])


summary = {"most_common_design_model": MOST_COMMON, "arms": {}}
for arm in ("IMG", "NAME", "NOBIO"):
    rs = [x for x in out if x["arm"] == arm]
    valid = [x for x in rs if x["valid_problem"]]
    s = {"runs": len(rs), "runs_with_valid_requirement_card": len(valid)}
    for m in METHODS:
        s[m] = {
            "pass_rate_valid": round(
                float(np.mean([mean_of(x[m], "passed") for x in valid])), 3
            ),
            "mean_frac_requirements_met": round(
                float(np.mean([mean_of(x[m], "frac_met") for x in valid])), 3
            ),
            "median_worst_margin": round(
                float(np.median([mean_of(x[m], "worst_margin") for x in valid])), 3
            ),
        }
    by_dom = defaultdict(lambda: defaultdict(list))
    for x in valid:
        for m in ("LLM_SEEDED", "LISTED_FIRST"):
            by_dom[x["problem_id"][2:5]][m].append(mean_of(x[m], "passed"))
    s["pass_by_domain"] = {
        k: {m: f"{sum(v)}/{len(v)}" for m, v in dd.items()}
        for k, dd in sorted(by_dom.items())
    }
    summary["arms"][arm] = s
(d / "e3c_summary.json").write_text(json.dumps(summary, indent=1))
print(json.dumps(summary, indent=1))
