import math

import numpy as np

from flbds.v10.families import FAMILIES
from flbds.v11.cards import CARDS
from flbds.v11.cards.opt_bragg_structural_color import exact_peak, stack_reflectance
from flbds.v11.design import optimise
from flbds.v11.problems import PROBLEMS

PROB = {p.id: p for p in PROBLEMS}


def _loop_tmm(lam, layers, n0, ns):
    m = np.eye(2, dtype=complex)
    for n, d in layers:
        de = 2 * math.pi * n * d / lam
        m = m @ np.array(
            [
                [math.cos(de), 1j * math.sin(de) / n],
                [1j * n * math.sin(de), math.cos(de)],
            ]
        )
    b, c = m @ np.array([1.0, ns])
    return abs((n0 * b - c) / (n0 * b + c)) ** 2


def test_stack_reflectance_matches_layer_by_layer_calculation():
    lams = np.linspace(400e-9, 800e-9, 17)
    fast = stack_reflectance(lams, 2.3, 55e-9, 1.46, 85e-9, 9, 1.0, 1.5)
    slow = [_loop_tmm(x, [(2.3, 55e-9), (1.46, 85e-9)] * 9, 1.0, 1.5) for x in lams]
    assert np.allclose(fast, slow, atol=1e-12)


def test_quarter_wave_stack_peaks_at_design_wavelength():
    lam0 = 550e-9
    n1, n2 = 2.3, 1.46
    peak, r, _ = exact_peak(n1, lam0 / (4 * n1), n2, lam0 / (4 * n2), 8, 1.0, 1.5)
    assert abs(peak - lam0) < 1e-9 and r > 0.9


def test_pcm_material_cap_is_enforced():
    d = {
        "thickness_m": 0.03,
        "k_eff_W_mK": 1.0,
        "matrix_volume_fraction": 0.0,
        "matrix_density_kg_m3": 2000.0,
        "matrix_specific_heat_J_kgK": 800.0,
        "pcm_density_kg_m3": 1600.0,
        "pcm_latent_heat_J_kg": 250000.0,
        "pcm_specific_heat_J_kgK": 2000.0,
    }
    r = CARDS["THM_PCM_STORAGE"].screen(d, PROB["P-THM-01"].env)
    cap = [c for c in r.constraints if c.name == "volumetric_latent_heat_J_m3"][0]
    assert cap.status != "PASS"


def test_pcm_optimum_passes_detailed_solver():
    env = PROB["P-THM-01"].env
    r = optimise("THM_PCM_STORAGE", env)
    ok, _, _ = FAMILIES["F_PCM"].hidden_eval(r.design, env)
    assert r.feasible and ok
