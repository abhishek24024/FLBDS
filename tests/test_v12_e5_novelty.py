"""E5 novelty score (SAPPhIRE): smallest 'highest differing element' over prior art with the same function."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/v12"))
import e5_generate as gen
from e5_score import LEVELS, novelty, prompt

from flbds.v11.problems import PROBLEMS


def doc(same="yes", **diff):
    return {"same_function": same, **{k: diff.get(k, "same") for k in LEVELS}}


def test_recreated_solution_scores_zero():
    assert novelty([doc()]) == 0


def test_level_is_the_highest_differing_element():
    assert novelty([doc(parts="different")]) == 1
    assert novelty([doc(parts="different", effect="different")]) == 3
    assert novelty([doc(state_change="different")]) == 6


def test_closest_prior_art_decides():
    assert novelty([doc(state_change="different"), doc(organs="different")]) == 2


def test_unclear_does_not_create_novelty():
    assert novelty([doc(effect="unclear", phenomenon="unclear")]) == 0


def test_no_comparable_prior_art_is_unknown_not_novel():
    assert novelty([doc(same="no", effect="different")]) is None
    assert novelty([]) is None


def test_judge_is_blind_to_the_source():
    c = {"title": "t", "source_use": "SECRET-ORGANISM"}
    r = {"concept": c, "prior_art": [], "source": "ORG_FAR", "organism": "B09"}
    text = prompt(r, "req")
    assert "SECRET" not in text and "ORG_FAR" not in text and "B09" not in text


def test_far_organism_and_plain_principle_share_the_same_mechanism():
    for p in PROBLEMS:
        for s in range(3):
            assert (
                gen.prompt(p, "ORG_FAR", s)[1] == gen.prompt(p, "PRINCIPLE_FAR", s)[1]
            )


def test_rank_fusion_rewards_agreement_and_returns_k_items():
    from e5_hybrid import fuse

    assert fuse([0, 1, 2, 3], [0, 1, 2, 3], 2) == [0, 1]
    assert fuse([0, 1, 2, 3], [1, 3, 2, 0], 1) == [1]
