"""The V12 design step: which design models are compatible with a requirement card, and the optimiser that sets
all design numbers (the language model never sets numbers).

Terms follow docs/v12/proposal.html: a *design model* is a physics card in flbds/v11/cards; a *requirement card* is
a problem in flbds/v11/problems.py (its `env` holds operating conditions and numeric targets).
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

from .cards import CARDS
from .cards.base import validate
from .certify import certify_pair


def compatible_models(env: dict[str, float]) -> list[str]:
    """Design models whose every operating condition is supplied by the requirement card's env."""
    out = []
    for cid, card in sorted(CARDS.items()):
        try:
            validate(env, card.env_space, "env", check_bounds=False)
        except Exception:
            continue
        out.append(cid)
    return out


@dataclass
class DesignResult:
    design_model: str
    feasible: bool
    min_margin: float
    frac_met: float
    regime_ok: bool
    design: dict[str, float]
    binding: str

    def as_dict(self) -> dict[str, Any]:
        return self.__dict__.copy()


def check(
    design_model: str, design: dict[str, Any], env: dict[str, float]
) -> DesignResult:
    """Check a given design; invalid designs or design models count as infeasible with margin -1."""
    card = CARDS.get(design_model)
    if card is None:
        return DesignResult(
            design_model, False, -1.0, 0.0, False, {}, "unknown design model"
        )
    try:
        r = card.screen(design, env)
    except (
        Exception
    ) as e:  # missing / out-of-range variables, or incompatible requirement card
        return DesignResult(
            design_model, False, -1.0, 0.0, False, {}, f"invalid: {str(e)[:120]}"
        )
    cons = r.constraints
    frac = sum(c.status == "PASS" for c in cons) / len(cons) if cons else 0.0
    mm = r.min_margin if math.isfinite(r.min_margin) else -1.0
    binding = min(cons, key=lambda c: c.margin).name if cons else ""
    return DesignResult(
        design_model,
        bool(r.passed),
        max(-1.0, min(1.0, mm)),
        frac,
        bool(r.regime_ok),
        {p.name: float(design[p.name]) for p in card.design_space if p.name in design},
        binding,
    )


def optimise(
    design_model: str, env: dict[str, float], seed: int = 0, maxiter: int = 120
) -> DesignResult:
    """Set every design variable with differential evolution (log scale for wide ranges, Sobol start).

    Maximises the smallest margin, penalising designs outside the design model's valid range.
    """
    card = CARDS.get(design_model)
    if card is None or design_model not in compatible_models(env):
        return DesignResult(design_model, False, -1.0, 0.0, False, {}, "not compatible")
    c = certify_pair(card, env, seed=seed, maxiter=maxiter)
    return check(design_model, c.best_design, env)
