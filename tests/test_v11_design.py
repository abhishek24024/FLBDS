from flbds.v11.design import check, compatible_models, optimise
from flbds.v11.problems import PROBLEMS

PROB = {p.id: p for p in PROBLEMS}


def test_compatible_models_match_listed_models():
    for p in PROBLEMS:
        assert set(compatible_models(p.env)) == set(p.plausible_cards), p.id


def test_unknown_design_model_is_infeasible():
    r = check("NOT_A_MODEL", {}, PROB["P-OPT-02"].env)
    assert not r.feasible and r.min_margin == -1.0


def test_incompatible_design_model_is_infeasible():
    r = optimise("ADH_FIBRILLAR", PROB["P-OPT-02"].env, maxiter=5)
    assert not r.feasible and r.binding == "not compatible"


def test_optimiser_finds_feasible_bragg_design():
    r = optimise("OPT_BRAGG_STRUCTURAL_COLOR", PROB["P-OPT-02"].env, maxiter=60)
    assert r.feasible and r.frac_met == 1.0 and r.min_margin >= 0


def test_optimiser_finds_feasible_adhesion_design():
    # the pilot's linear-scale search failed here; the log-scale search must not
    r = optimise("ADH_FIBRILLAR", PROB["P-ADH-01"].env, maxiter=120)
    assert r.feasible


def test_check_ignores_extra_non_numeric_variables():
    """A language model may add invented variables; they must neither crash the check nor change its result."""
    import json
    from pathlib import Path

    from flbds.v11.design import check

    root = Path(__file__).resolve().parents[1]
    v = json.loads(
        (root / "flbds/v11/data/requirement_variants.json").read_text()
    )["variants"][0]
    m = v["feasible_models"][0]
    d = v["certificate"][m]["design"]
    clean = check(m, d, v["env"])
    extra = check(m, {**d, "surface_finish": "Highly reflective"}, v["env"])
    assert clean.feasible
    assert extra == clean


def test_check_counts_non_numeric_design_variable_as_invalid():
    import json
    from pathlib import Path

    from flbds.v11.design import check

    root = Path(__file__).resolve().parents[1]
    v = json.loads(
        (root / "flbds/v11/data/requirement_variants.json").read_text()
    )["variants"][0]
    m = v["feasible_models"][0]
    d = v["certificate"][m]["design"]
    for k in d:
        r = check(m, {**d, k: "Highly reflective"}, v["env"])
        assert not r.feasible and r.min_margin == -1.0
