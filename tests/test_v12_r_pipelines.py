"""E5-R: the two novelty pipelines (J judge, G graph) and their shared parsing."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts/v12"))
import r_common as rc


def test_parse_takes_the_answer_after_reasoning_braces():
    text = 'analysis: maybe {"x": 1} ... final {"physics_valid": "no", "docs": []}'
    assert rc.parse_json(text, "physics_valid") == {"physics_valid": "no", "docs": []}
    assert rc.parse_json("no json here", "effect") is None


def test_effect_names_map_onto_the_list_or_other():
    e = "lubricant-infused slippery surface"
    assert rc.canon("Lubricant-infused slippery surface.") == e
    assert rc.canon("magic levitation").startswith(rc.OTHER)
    assert len(set(rc.EFFECTS)) == len(rc.EFFECTS)


def test_graph_novel_only_if_no_serving_paper_uses_the_effect():
    e = "electroadhesion (electrostatic attraction)"
    ps = [
        {"serves": True, "effects": ["suction (pressure difference)"]},
        {"serves": False, "effects": [e]},
    ]  # a paper not serving the function does not count
    assert rc.novel_g(e, ps) is True
    assert rc.novel_g(e, ps + [{"serves": True, "effects": [e]}]) is False


def test_graph_cannot_decide_without_serving_papers_or_off_list_effect():
    assert rc.novel_g("magnetic attraction", [{"serves": False, "effects": []}]) is None
    assert rc.novel_g("other: x", [{"serves": True, "effects": ["other: x"]}]) is None


def test_judge_rule_matches_e5():
    d = {"same_function": "yes", **{k: "same" for k in rc.LEVELS}}
    assert rc.novelty_j([d]) == 0
    assert rc.novelty_j([{**d, "effect": "different"}]) == 3
    assert rc.novelty_j([{**d, "same_function": "no"}]) is None


def test_prompts_never_show_the_source():
    c = {"title": "t", "description": "d", "source_use": "SECRET"}
    n = {
        "title": "t",
        "function": "f",
        "how_it_works": "h",
        "physical_effect": "p",
        "key_parts": "k",
    }
    texts = [
        rc.rewrite_prompt(c, "req"),
        rc.judge_prompt(n, "req", []),
        rc.tag_concept_prompt(n, "req"),
    ]
    assert all("SECRET" not in t and "ORG_FAR" not in t for t in texts)


def test_dated_controls_search_by_function_not_by_effect():
    import r_dated

    for cid, _req, _y, _kind, _ref, c in r_dated.DATED:
        q = r_dated.FUNCTION_QUERY[cid].lower()
        assert c["effect"].split()[0].lower() not in q
