"""The prompts of the fair E3/E4 arms must not depend on which compatible design model is the feasible one."""

from __future__ import annotations

import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/v12"))
import run_e3_e4 as leaky
import run_e3_e4_blind as blind


def swapped(v: dict) -> dict:
    w = copy.deepcopy(v)
    w["feasible_models"], w["infeasible_models"] = (
        v["infeasible_models"],
        v["feasible_models"],
    )
    return w


@pytest.mark.parametrize("source", blind.SOURCES)
@pytest.mark.parametrize("numbers", [False, True])
def test_prompt_does_not_reveal_the_feasible_model(source, numbers):
    for v in leaky.VARIANTS:
        for seed in range(3):
            assert blind.prompt(v, source, "compatible", seed, numbers) == blind.prompt(
                swapped(v), source, "compatible", seed, numbers
            )


def test_old_matched_source_did_reveal_it():
    """Guards the reason this file exists: the first version picked the organism from the correct answer."""
    v = leaky.VARIANTS[0]
    assert leaky.source_block("MATCHED", v) != leaky.source_block("MATCHED", swapped(v))


def test_display_order_is_balanced():
    first = [
        blind.ordered(v, s)[0] == v["feasible_models"][0]
        for v in leaky.VARIANTS
        for s in range(4)
    ]
    assert sum(first) == len(first) / 2
