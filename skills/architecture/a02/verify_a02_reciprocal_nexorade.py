#!/usr/bin/env python3
"""Offline stdlib verifier for Folio A.02: Reciprocal timber nexorade lap-moment & cyclic pinwheel statics.

Checks:
1. Exact rational (fractions.Fraction) and IEEE-754 float static equilibrium of a simply supported
   pin-contact reciprocal beam of assumed member length L = 1.493 m carrying downward lap contact
   force V_lap at interior station a = lambda * L from the outer pin support (x = 0):
     R_outer = V_lap * (1 - lambda),  R_inner = V_lap * lambda,
     M_lap = R_outer * a = V_lap * (lambda * L) * (1 - lambda),
     vertical residual (R_outer + R_inner) - V_lap == 0,
     outer-support moment residual R_inner * L - V_lap * a == 0.
   Verifies reference inputs (L = 1.493 m, lambda = 0.25, V_lap = 18.4 kN -> a = 0.37325 m [0.373 m],
   M_lap = 5.15085 kN*m [5.15 kN*m]), parabolic symmetry M_lap(lambda) == M_lap(1 - lambda), and
   interior maximum at lambda = 1/2.
2. Exact rational N-beam cyclic reciprocal pinwheel matrix equilibrium [I - lambda * S] * v = p
   (N in {3, 4, 8, 16}) solved via pure-stdlib rational Gaussian elimination with partial pivoting
   and cross-checked against closed-form det(I - lambda * S) = 1 - lambda^N and the cyclic Neumann
   Green's function v_i = (1 - lambda^N)^(-1) * sum_{k=0}^{N-1} lambda^k * P_{(i - k) mod N}:
   - Exact per-beam vertical equilibrium R_ext,i + v_i - P_i - v_{(i - 1) mod N} == 0 and per-beam
     outer-support moment equilibrium (v_i - P_i) * L - v_{(i - 1) mod N} * (lambda * L) == 0,
     with R_ext,i = (1 - lambda) * v_{(i - 1) mod N} and global sum(R_ext,i) == sum(P_i);
   - Symmetric nodal tip load P_i = 13.8 kN at lambda = 0.25 yielding V_lap,i = 18.4 kN and
     M_lap,i = 5.15085 kN*m across N in {3, 4, 8, 16};
   - Asymmetric single-tip load P_0 = 13.8 kN, P_{1..N-1} = 0 proving exact geometric attenuation
     v_k / v_0 == lambda^k around the closed reciprocal loop.
3. Bilingual (EN / ES-MX) browser Deep Lab slider grid parity (31 x 61 = 1,891 points across
   lambda in [0.15, 0.45], V_lap in [8.0, 32.0] kN, plus clamping/zero-load cases), exact rational
   surrogate crossover V_lap = 28.75 kN at lambda = 0.25, display-predicate non-contradiction across
   all 1,891 grid points, Layer 1 16-beam playground load redistribution & effective moment arm in
   meters, and an -O-safe --planted-defect mode.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
import json
import math
from typing import Any

LENGTH_REF_M = 1.493
LAM_REF = 0.25
VLAP_REF_KN = 18.4
NODAL_TIP_REF_KN = 13.8
LAM_MIN = 0.15
LAM_MAX = 0.45
VLAP_MIN_KN = 8.0
VLAP_MAX_KN = 32.0
UTIL_REF = 0.64
SF_REF = 3.74
PLAYGROUND_DEFAULT_OVERLAP = 0.30


def _require_finite_real(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {value!r}")
    out = float(value)
    if not math.isfinite(out):
        raise ValueError(f"{name} must be finite, got {value!r}")
    return out


def _require_positive(value: Any, name: str) -> float:
    out = _require_finite_real(value, name)
    if out <= 0.0:
        raise ValueError(f"{name} must be strictly positive (> 0), got {out}")
    return out


def _require_nonnegative(value: Any, name: str) -> float:
    out = _require_finite_real(value, name)
    if out < 0.0:
        raise ValueError(f"{name} must be non-negative (>= 0), got {out}")
    return out


def _require_open_unit_interval(value: Any, name: str) -> float:
    out = _require_finite_real(value, name)
    if not (0.0 < out < 1.0):
        raise ValueError(f"{name} must lie strictly inside (0, 1), got {out}")
    return out


def _require_int_at_least(value: Any, name: str, minimum: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{name} must be an integer, got {value!r}")
    if value < minimum:
        raise ValueError(f"{name} must be >= {minimum}, got {value}")
    return value


def _to_exact_fraction(value: float | int | str | Fraction, name: str) -> Fraction:
    if isinstance(value, Fraction):
        return value
    if isinstance(value, bool):
        raise ValueError(f"{name} must be numeric, got {value!r}")
    if isinstance(value, int):
        return Fraction(value, 1)
    if isinstance(value, str):
        return Fraction(value)
    fval = _require_finite_real(value, name)
    return Fraction(str(fval))


def _js_to_fixed(val: float, digits: int) -> str:
    """Match V8 Number.prototype.toFixed(digits) half-away-from-zero formatting."""
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def evaluate_pin_contact_lap_beam(
    lam: float = LAM_REF,
    v_lap_kn: float = VLAP_REF_KN,
    length_m: float = LENGTH_REF_M,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Compute exact rational and float equilibrium of a single pin-contact reciprocal beam."""
    lam_val = _require_open_unit_interval(lam, "lam")
    v_kn = _require_positive(v_lap_kn, "v_lap_kn")
    len_m = _require_positive(length_m, "length_m")

    lam_q = _to_exact_fraction(lam_val, "lam")
    v_q = _to_exact_fraction(v_kn, "v_lap_kn")
    len_q = _to_exact_fraction(len_m, "length_m")

    arm_a_q = lam_q * len_q
    r_outer_q = v_q * (Fraction(1, 1) - lam_q)
    r_inner_q = v_q * lam_q
    # Planted defect: treating the notched lap as a cantilever arm V_lap * a without the (1 - lambda) reaction factor.
    m_lap_q = (v_q * arm_a_q) if planted_defect else (r_outer_q * arm_a_q)

    vert_res_q = (r_outer_q + r_inner_q) - v_q
    mom_outer_res_q = r_inner_q * len_q - v_q * arm_a_q
    mom_consistency_q = m_lap_q - r_inner_q * (len_q - arm_a_q)

    arm_a_f = lam_val * len_m
    r_outer_f = v_kn * (1.0 - lam_val)
    r_inner_f = v_kn * lam_val
    m_lap_f = (v_kn * arm_a_f) if planted_defect else (v_kn * arm_a_f * (1.0 - lam_val))

    return {
        "arm_a_q": arm_a_q,
        "m_lap_q": m_lap_q,
        "vertical_residual_q": vert_res_q,
        "moment_outer_residual_q": mom_outer_res_q,
        "moment_consistency_q": mom_consistency_q,
        "arm_a_unrounded_m": arm_a_f,
        "arm_a_m": float(_js_to_fixed(arm_a_f, 3)),
        "r_outer_kn": r_outer_f,
        "r_inner_kn": r_inner_f,
        "m_lap_unrounded_kn_m": m_lap_f,
        "m_lap_kn_m": float(_js_to_fixed(m_lap_f, 2)),
        "vertical_residual_kn": (r_outer_f + r_inner_f) - v_kn,
        "moment_outer_residual_kn_m": r_inner_f * len_m - v_kn * arm_a_f,
    }


def _solve_rational_linear_system(
    matrix: list[list[Fraction]],
    rhs: list[Fraction],
) -> tuple[list[Fraction], Fraction]:
    """Solve A * x = b exactly over Q via Gaussian elimination with partial pivoting."""
    n = len(rhs)
    aug = [list(matrix[r]) + [rhs[r]] for r in range(n)]
    det = Fraction(1, 1)
    for col in range(n):
        piv = col
        for r in range(col + 1, n):
            if abs(aug[r][col]) > abs(aug[piv][col]):
                piv = r
        if aug[piv][col] == 0:
            return [Fraction(0, 1)] * n, Fraction(0, 1)
        if piv != col:
            aug[col], aug[piv] = aug[piv], aug[col]
            det = -det
        pivot_val = aug[col][col]
        det *= pivot_val
        for c in range(col, n + 1):
            aug[col][c] /= pivot_val
        for r in range(n):
            if r != col and aug[r][col] != 0:
                factor = aug[r][col]
                for c in range(col, n + 1):
                    aug[r][c] -= factor * aug[col][c]
    return [aug[r][n] for r in range(n)], det


def solve_cyclic_pinwheel_matrix(
    valence_n: int = 4,
    lam: float = LAM_REF,
    nodal_tip_loads_kn: tuple[float, ...] | list[float] | None = None,
    length_m: float = LENGTH_REF_M,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Solve the N-beam cyclic reciprocal loop [I - lambda * S] * v = p exactly over Q.

    Beam i (0 <= i < N) is pinned to the perimeter at x = 0 (upward reaction R_ext,i),
    carries downward external nodal tip load P_i at x = L, rests its inner tip x = L on
    beam (i + 1) mod N (receiving upward contact force v_i and applying downward lap force
    v_i onto beam (i + 1) mod N at station a = lambda * L), and receives downward lap force
    v_{(i - 1) mod N} at station x = a = lambda * L from beam (i - 1) mod N.
    """
    n_bars = _require_int_at_least(valence_n, "valence_n", 3)
    lam_val = _require_open_unit_interval(lam, "lam")
    len_m = _require_positive(length_m, "length_m")
    loads_raw = (
        tuple(NODAL_TIP_REF_KN for _ in range(n_bars))
        if nodal_tip_loads_kn is None
        else tuple(nodal_tip_loads_kn)
    )
    if len(loads_raw) != n_bars:
        raise ValueError(f"nodal_tip_loads_kn length {len(loads_raw)} != valence_n {n_bars}")

    lam_q = _to_exact_fraction(lam_val, "lam")
    len_q = _to_exact_fraction(len_m, "length_m")
    arm_a_q = lam_q * len_q
    p_vec_q = [_to_exact_fraction(_require_nonnegative(val, f"P_{idx}"), f"P_{idx}") for idx, val in enumerate(loads_raw)]

    mat_q: list[list[Fraction]] = []
    for i in range(n_bars):
        row = [Fraction(0, 1)] * n_bars
        row[i] = Fraction(1, 1)
        # Planted defect: dropping cyclic neighbor coupling -lambda * S_{i, (i - 1) mod N}.
        if not planted_defect:
            row[(i - 1) % n_bars] = -lam_q
        mat_q.append(row)

    v_gauss_q, det_gauss_q = _solve_rational_linear_system(mat_q, p_vec_q)

    det_closed_q = Fraction(1, 1) - (lam_q ** n_bars)
    v_closed_q: list[Fraction] = []
    for i in range(n_bars):
        acc = Fraction(0, 1)
        for k in range(n_bars):
            acc += (lam_q ** k) * p_vec_q[(i - k) % n_bars]
        v_closed_q.append(acc / det_closed_q)

    incoming_lap_q = [v_gauss_q[(i - 1) % n_bars] for i in range(n_bars)]
    r_ext_q = [(Fraction(1, 1) - lam_q) * incoming_lap_q[i] for i in range(n_bars)]
    m_lap_vec_q = [r_ext_q[i] * arm_a_q for i in range(n_bars)]

    per_beam_fy_res_q = [
        r_ext_q[i] + v_gauss_q[i] - p_vec_q[i] - incoming_lap_q[i]
        for i in range(n_bars)
    ]
    per_beam_mom_res_q = [
        (v_gauss_q[i] - p_vec_q[i]) * len_q - incoming_lap_q[i] * arm_a_q
        for i in range(n_bars)
    ]
    global_fy_res_q = sum(r_ext_q, Fraction(0, 1)) - sum(p_vec_q, Fraction(0, 1))

    return {
        "valence_n": n_bars,
        "det_gauss_q": det_gauss_q,
        "det_closed_q": det_closed_q,
        "gauss_matches_closed_form": (det_gauss_q == det_closed_q and v_gauss_q == v_closed_q),
        "v_lap_q": v_gauss_q,
        "r_ext_q": r_ext_q,
        "m_lap_q": m_lap_vec_q,
        "max_beam_fy_residual_q": max((abs(x) for x in per_beam_fy_res_q), default=Fraction(0, 1)),
        "max_beam_moment_residual_q": max((abs(x) for x in per_beam_mom_res_q), default=Fraction(0, 1)),
        "global_vertical_residual_q": global_fy_res_q,
        "v_lap_kn": [float(x) for x in v_gauss_q],
        "m_lap_kn_m": [float(_js_to_fixed(float(x), 2)) for x in m_lap_vec_q],
    }


def evaluate_a02_browser_slider(
    lam: float = LAM_REF,
    v_lap_kn: float = VLAP_REF_KN,
    lang: str = "en",
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Mirror src/modules/solvers.mjs a02 branch across EN and ES-MX."""
    lam_raw = _require_nonnegative(lam, "lam")
    v_raw = _require_nonnegative(v_lap_kn, "v_lap_kn")
    is_es = str(lang).lower().startswith("es")

    lam_eff = min(LAM_MAX, max(LAM_MIN, lam_raw))
    v_eff = min(VLAP_MAX_KN, max(0.0, v_raw))
    lam_str = _js_to_fixed(lam_eff, 2)
    v_str = _js_to_fixed(v_eff, 1)

    mlap = (v_eff * (LENGTH_REF_M * lam_eff)) if planted_defect else (v_eff * (LENGTH_REF_M * lam_eff) * (1.0 - lam_eff))
    util = (v_eff / VLAP_REF_KN) * ((lam_eff * (1.0 - lam_eff)) / 0.1875) * UTIL_REF
    util_rounded_str = _js_to_fixed(util, 3)
    within = float(util_rounded_str) <= 1.0
    sf = SF_REF * (UTIL_REF / max(0.1, util))

    if is_es:
        r2 = f"{util_rounded_str} {'≤ 1.000 (ilustrativo)' if within else '> 1.000 (ilustrativo)'}"
        r3 = f"SF = {_js_to_fixed(sf, 2)} (ilustrativo)" if within else "SUSTITUTO > 1.000 (MODELO ILUSTRATIVO)"
        aria_text = f"Relación de enganche recíproco λ = {lam_str}"
    else:
        r2 = f"{util_rounded_str} {'≤ 1.000 (illustrative)' if within else '> 1.000 (illustrative)'}"
        r3 = f"SF = {_js_to_fixed(sf, 2)} (illustrative)" if within else "SURROGATE > 1.000 (ILLUSTRATIVE MODEL)"
        aria_text = f"Reciprocal engagement ratio λ = {lam_str}"

    return {
        "lam_eff": lam_eff,
        "v_eff": v_eff,
        "lam_label": f"λ = {lam_str}",
        "vlap_label": f"{v_str} kN",
        "inline_lam": f"λ = {lam_str}",
        "aria_valuenow": lam_str,
        "aria_valuetext": aria_text,
        "mlap_unrounded": mlap,
        "util_unrounded": util,
        "sf_unrounded": sf,
        "r0": f"{v_str} kN",
        "r1": f"{_js_to_fixed(mlap, 2)} kN·m",
        "r2": r2,
        "r3": r3,
        "alert": "false" if within else "true",
    }


def evaluate_a02_playground(
    overlap: float = PLAYGROUND_DEFAULT_OVERLAP,
    removed_indices: tuple[int, ...] = (),
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Mirror src/modules/playgrounds-architecture.mjs function a02(pg) 16-beam weave."""
    ov = min(LAM_MAX, max(LAM_MIN, _require_finite_real(overlap, "overlap")))
    removed = [False] * 16
    for idx in removed_indices:
        i_val = _require_int_at_least(idx, "beam_index", 0)
        if i_val >= 16:
            raise ValueError(f"beam_index must be < 16, got {i_val}")
        removed[i_val] = True

    active = [not r for r in removed]
    load = [0.0] * 16
    unsupported = [False] * 16
    for i in range(16):
        if active[i]:
            load[i] = 1.0 if i < 8 else 0.85

    for i in range(16):
        if active[i]:
            continue
        if i < 8:
            prev_i = (i + 7) % 8
            next_i = (i + 1) % 8
            if active[prev_i]:
                load[prev_i] += 0.52
                unsupported[prev_i] = True
            if active[next_i]:
                load[next_i] += 0.52
            if active[8 + i]:
                unsupported[8 + i] = True
        else:
            k = i - 8
            prev_k = 8 + ((k + 7) % 8)
            next_k = 8 + ((k + 1) % 8)
            if active[prev_k]:
                load[prev_k] += 0.48
            if active[next_k]:
                load[next_k] += 0.48

    lever_norm = (ov / 0.21) if planted_defect else ((ov * (1.0 - ov)) / 0.21)
    for _ in range(6):
        for i in range(8):
            if not active[i]:
                continue
            inner_child = 8 + i
            outer_nbr = (i + 1) % 8
            if active[inner_child]:
                load[i] += 0.08 * load[inner_child]
            if not active[outer_nbr]:
                load[i] += 0.14
        for i in range(8, 16):
            if not active[i]:
                continue
            k = i - 8
            next_inner = 8 + ((k + 1) % 8)
            if not active[next_inner]:
                load[i] += 0.12

    util: list[float] = []
    for i, val in enumerate(load):
        if not active[i]:
            util.append(0.0)
        else:
            base = val * (0.26 + 0.22 * lever_norm)
            util.append(max(1.25, base * 1.45) if unsupported[i] else base)

    active_count = sum(1 for a in active if a)
    max_util = max(util) if util else 0.0
    eff_moment_arm_m = (LENGTH_REF_M * ov) if planted_defect else (LENGTH_REF_M * ov * (1.0 - ov))
    return {
        "active_count": active_count,
        "max_util": max_util,
        "equilibrium": active_count > 0 and max_util <= 1.0,
        "util": util,
        "unsupported": unsupported,
        "effective_moment_arm_m": float(_js_to_fixed(eff_moment_arm_m, 3)),
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    errs: list[str] = []

    # 1. Single pin-contact reciprocal beam equilibrium & parabolic symmetry
    ref = evaluate_pin_contact_lap_beam(LAM_REF, VLAP_REF_KN, LENGTH_REF_M, planted_defect=planted_defect)
    if (
        ref["arm_a_q"] != Fraction(1493, 4000)
        or ref["m_lap_q"] != Fraction(103017, 20000)
        or ref["vertical_residual_q"] != 0
        or ref["moment_outer_residual_q"] != 0
        or ref["moment_consistency_q"] != 0
        or ref["arm_a_m"] != 0.373
        or ref["m_lap_kn_m"] != 5.15
    ):
        errs.append(f"reference pin-contact lap-beam equilibrium failed: {ref}")

    sym_a = evaluate_pin_contact_lap_beam(0.20, VLAP_REF_KN, LENGTH_REF_M, planted_defect=planted_defect)
    sym_b = evaluate_pin_contact_lap_beam(0.80, VLAP_REF_KN, LENGTH_REF_M, planted_defect=planted_defect)
    peak = evaluate_pin_contact_lap_beam(0.50, VLAP_REF_KN, LENGTH_REF_M, planted_defect=planted_defect)
    if sym_a["m_lap_q"] != sym_b["m_lap_q"] or not (sym_a["m_lap_q"] < peak["m_lap_q"]):
        errs.append(f"parabolic engagement symmetry / peak at lambda=0.50 violated: a={sym_a}, b={sym_b}, peak={peak}")

    # 2. Exact Q-matrix cyclic pinwheel equilibrium across N in {3, 4, 8, 16} (symmetric & asymmetric)
    loop4_sym = solve_cyclic_pinwheel_matrix(4, LAM_REF, None, LENGTH_REF_M, planted_defect=planted_defect)
    for n_val in (3, 4, 8, 16):
        sym_res = solve_cyclic_pinwheel_matrix(n_val, LAM_REF, None, LENGTH_REF_M, planted_defect=planted_defect)
        if (
            not sym_res["gauss_matches_closed_form"]
            or sym_res["max_beam_fy_residual_q"] != 0
            or sym_res["max_beam_moment_residual_q"] != 0
            or sym_res["global_vertical_residual_q"] != 0
            or any(v_q != Fraction(92, 5) for v_q in sym_res["v_lap_q"])
            or any(m_q != Fraction(103017, 20000) for m_q in sym_res["m_lap_q"])
        ):
            errs.append(f"symmetric {n_val}-beam cyclic matrix equilibrium failed: {sym_res}")

        asym_loads = [NODAL_TIP_REF_KN] + [0.0] * (n_val - 1)
        asym_res = solve_cyclic_pinwheel_matrix(n_val, LAM_REF, asym_loads, LENGTH_REF_M, planted_defect=planted_defect)
        v_vec = asym_res["v_lap_q"]
        lam_q = Fraction(1, 4)
        decay_ok = v_vec[0] > 0 and all(v_vec[k] == v_vec[0] * (lam_q ** k) for k in range(n_val))
        if (
            not asym_res["gauss_matches_closed_form"]
            or not decay_ok
            or asym_res["max_beam_fy_residual_q"] != 0
            or asym_res["max_beam_moment_residual_q"] != 0
            or asym_res["global_vertical_residual_q"] != 0
        ):
            errs.append(f"asymmetric {n_val}-beam cyclic attenuation failed: {asym_res}")

    # 3. Bilingual browser Deep Lab slider envelope & exact 28.75 kN crossover
    b_en = evaluate_a02_browser_slider(LAM_REF, VLAP_REF_KN, "en", planted_defect=planted_defect)
    b_es = evaluate_a02_browser_slider(LAM_REF, VLAP_REF_KN, "es-MX", planted_defect=planted_defect)
    if (
        b_en["r1"] != "5.15 kN·m"
        or b_es["r1"] != "5.15 kN·m"
        or b_en["r2"] != "0.640 ≤ 1.000 (illustrative)"
        or b_es["r2"] != "0.640 ≤ 1.000 (ilustrativo)"
        or b_en["r3"] != "SF = 3.74 (illustrative)"
        or b_es["r3"] != "SF = 3.74 (ilustrativo)"
    ):
        errs.append(f"bilingual Deep Lab reference readout mismatch: en={b_en}, es={b_es}")

    sweep_lo = evaluate_a02_browser_slider(LAM_MIN, VLAP_REF_KN, "en", planted_defect=planted_defect)
    sweep_hi = evaluate_a02_browser_slider(LAM_MAX, VLAP_REF_KN, "en", planted_defect=planted_defect)
    grid_min = evaluate_a02_browser_slider(LAM_MIN, VLAP_MIN_KN, "en", planted_defect=planted_defect)
    grid_max = evaluate_a02_browser_slider(LAM_MAX, VLAP_MAX_KN, "en", planted_defect=planted_defect)
    just_safe = evaluate_a02_browser_slider(LAM_REF, 28.4, "en", planted_defect=planted_defect)
    just_alert = evaluate_a02_browser_slider(LAM_REF, 28.8, "en", planted_defect=planted_defect)
    edge_disp = evaluate_a02_browser_slider(0.43, 22.0, "en", planted_defect=planted_defect)

    crossover_q = Fraction(184, 10) / Fraction(64, 100)
    if crossover_q != Fraction(115, 4):
        errs.append(f"unexpected surrogate crossover rational: {crossover_q}")
    if (
        sweep_lo["r1"] != "3.50 kN·m"
        or sweep_hi["r1"] != "6.80 kN·m"
        or grid_min["r1"] != "1.52 kN·m"
        or grid_max["r1"] != "11.82 kN·m"
        or just_safe["alert"] != "false"
        or just_alert["alert"] != "true"
        or edge_disp["r2"] != "1.000 ≤ 1.000 (illustrative)"
    ):
        errs.append(
            f"slider grid / crossover mismatch: lo={sweep_lo}, hi={sweep_hi}, min={grid_min}, max={grid_max}"
        )

    for i_l in range(31):
        lam_pt = round(LAM_MIN + i_l * 0.01, 2)
        for i_v in range(61):
            v_pt = round(VLAP_MIN_KN + i_v * 0.4, 1)
            for lang_tag in ("en", "es-MX"):
                ev_pt = evaluate_a02_browser_slider(lam_pt, v_pt, lang_tag, planted_defect=planted_defect)
                r2_str = str(ev_pt["r2"])
                num_prefix = float(r2_str.split()[0])
                if ("≤ 1.000" in r2_str and num_prefix > 1.0) or ("> 1.000" in r2_str and num_prefix <= 1.0):
                    errs.append(f"display contradiction at ({lam_pt}, {v_pt}, {lang_tag}): {r2_str}")
                    break

    # 4. Layer 1 16-beam playground checks across all three legend regimes plus empty-ring & broken-outer-loop guards
    pg_intact = evaluate_a02_playground(PLAYGROUND_DEFAULT_OVERLAP, (), planted_defect=planted_defect)
    pg_drop_inner = evaluate_a02_playground(PLAYGROUND_DEFAULT_OVERLAP, (8,), planted_defect=planted_defect)
    pg_drop0 = evaluate_a02_playground(PLAYGROUND_DEFAULT_OVERLAP, (0,), planted_defect=planted_defect)
    pg_empty = evaluate_a02_playground(PLAYGROUND_DEFAULT_OVERLAP, tuple(range(16)), planted_defect=planted_defect)
    pg_broken_outer = evaluate_a02_playground(LAM_MIN, (1, 8, 9, 10, 11, 12, 13, 14, 15), planted_defect=planted_defect)
    if (
        pg_intact["active_count"] != 16
        or pg_intact["effective_moment_arm_m"] != 0.314
        or pg_intact["max_util"] > 0.72
        or not pg_intact["equilibrium"]
        or any(pg_intact["unsupported"])
        or not (0.72 < pg_drop_inner["max_util"] <= 1.0)
        or not pg_drop_inner["equilibrium"]
        or not pg_drop0["unsupported"][8]
        or not pg_drop0["unsupported"][7]
        or pg_drop0["max_util"] <= 1.0
        or pg_drop0["equilibrium"]
        or pg_drop0["util"][7] <= pg_drop0["util"][1]
        or pg_empty["active_count"] != 0
        or pg_empty["equilibrium"]
        or not pg_broken_outer["unsupported"][0]
        or pg_broken_outer["max_util"] <= 1.0
        or pg_broken_outer["equilibrium"]
    ):
        errs.append(
            f"playground 16-beam redistribution check failed: intact={pg_intact}, inner={pg_drop_inner}, drop0={pg_drop0}, empty={pg_empty}, broken_outer={pg_broken_outer}"
        )

    return {
        "status": "PASS" if not errs else "FAIL",
        "folio_id": "A.02",
        "model_scope": "explanatory_reciprocal_pinwheel_lap_moment_and_surrogates_not_for_design",
        "default_summary": {
            "length_m": LENGTH_REF_M,
            "lambda_ref": LAM_REF,
            "v_lap_kn": VLAP_REF_KN,
            "nodal_tip_load_p_kn": NODAL_TIP_REF_KN,
            "arm_a_m": ref["arm_a_m"],
            "m_lap_kn_m": ref["m_lap_kn_m"],
            "util_surrogate": float(_js_to_fixed(b_en["util_unrounded"], 3)),
            "sf_surrogate": float(_js_to_fixed(b_en["sf_unrounded"], 2)),
            "v_lap_crossover_kn": float(crossover_q),
            "m_lap_sweep_min_kn_m": float(_js_to_fixed(sweep_lo["mlap_unrounded"], 2)),
            "m_lap_sweep_max_kn_m": float(_js_to_fixed(sweep_hi["mlap_unrounded"], 2)),
            "m_lap_grid_min_kn_m": float(_js_to_fixed(grid_min["mlap_unrounded"], 2)),
            "m_lap_grid_max_kn_m": float(_js_to_fixed(grid_max["mlap_unrounded"], 2)),
            "pinwheel_4beam_det": str(loop4_sym["det_gauss_q"]),
            "playground_default_effective_arm_m": pg_intact["effective_moment_arm_m"],
        },
        "failures": errs,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--planted-defect", action="count", default=0)
    rep = run_verification(planted_defect=bool(ap.parse_args(argv).planted_defect))
    print(json.dumps(rep, ensure_ascii=False))
    return 0 if rep["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
