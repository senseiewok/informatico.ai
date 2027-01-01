#!/usr/bin/env python3
"""Offline stdlib verifier for Folio E.04: Counter-current enthalpy recovery teaching model.

Checks:
1. Balanced (C_r = 1) counter-current effectiveness eps_cc(NTU) = NTU / (1 + NTU) versus balanced
   parallel-flow effectiveness eps_par(NTU) = 0.5 * (1 - exp(-2 * NTU)), plus two-sided continuity
   of Kays & London's general counter-current relation
   eps(NTU, C_r) = (1 - exp(-NTU * (1 - C_r))) / (1 - C_r * exp(-NTU * (1 - C_r))) as C_r -> 1^- and 1^+.
2. Independent N-cell midpoint finite-volume two-point boundary-value solver on xi in [0, 1]
   (via 2x2 cell-balance linear elimination + shooting superposition, with zero closed-form
   NTU/(1+NTU) or exponential shortcut) verified at both balanced C_r = 1.0 and curved imbalanced
   C_r in {0.50, 0.75} (checking O(1/N^2) spatial convergence and cell enthalpy conservation),
   plus N-cell parallel-flow midpoint IVP cross-check.
3. Series vapor-transfer resistance 1 / U_m = 2 / h_m + delta_m / D_w = (2 + Bi_m) / h_m with
   sorption-partitioned (air-equivalent) membrane Biot number Bi_m = h_m * delta_m / D_w = 0.26
   at delta_m = 25 um, and strict decrease of U_m with membrane thickness delta_m.
4. Illustrative linear frost-threshold estimate T_frost(NTU_m) = -3.0 - 9.5 * (eps_l / eps_l_ref)
   with unrounded reference eps_l_ref = 3.85 / 4.85 (77 / 97), default & walkthrough benchmarks,
   SVG Plate A curve/dot parity, strict input validation, and -O-safe --planted-defect failure.

Explanatory teaching model only, not an HVAC, mechanical, or building design method.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
import math
import sys
from typing import Any

NTU_S_MIN = 1.0
NTU_S_MAX = 12.0
DEFAULT_NTU_S = 7.5

NTU_M_MIN = 0.5
NTU_M_MAX = 8.0
DEFAULT_NTU_M = 3.85

EPS_L_REF = DEFAULT_NTU_M / (1.0 + DEFAULT_NTU_M)  # 77/97 = 0.7938144329896907
T_FROST_SENSIBLE_ONLY_C = -3.0
T_FROST_LATENT_SLOPE_C = 9.5

ILLUSTRATIVE_DELTA_M_UM = 25.0
ILLUSTRATIVE_BI_M = 0.26


def _require_finite_real(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
        raise ValueError(f"{name} must be a finite real number: {value!r}")
    return float(value)


def _js_to_fixed(val: float, digits: int) -> str:
    """Match V8 Number.prototype.toFixed(digits) half-away-from-zero formatting."""
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    d = Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP)
    if d == 0:
        d = Decimal(0).quantize(q)
    return format(d, "f")


def format_signed_deg_c(temp_c: float, digits: int = 1) -> str:
    """Format Celsius value using Unicode minus U+2212 for negative values."""
    t = _require_finite_real(temp_c, "temp_c")
    mag = _js_to_fixed(abs(t), digits)
    if float(mag) == 0.0:
        return mag
    return f"−{mag}" if t < 0.0 else mag


def counterflow_effectiveness_balanced(ntu: float, *, planted_defect: bool = False) -> float:
    """Balanced (C_r = 1) counter-current effectiveness NTU / (1 + NTU)."""
    u = _require_finite_real(ntu, "ntu")
    if u < 0.0:
        raise ValueError(f"ntu must be non-negative: {ntu!r}")
    if planted_defect:
        # Planted defect: confuses counter-current flow with balanced parallel-flow ceiling <= 0.50.
        return 0.5 * (-math.expm1(-2.0 * u))
    return u / (1.0 + u)


def parallel_effectiveness_balanced(ntu: float) -> float:
    """Balanced (C_r = 1) parallel-flow effectiveness (1 - exp(-2 * NTU)) / 2."""
    u = _require_finite_real(ntu, "ntu")
    if u < 0.0:
        raise ValueError(f"ntu must be non-negative: {ntu!r}")
    return 0.5 * (-math.expm1(-2.0 * u))


def counterflow_effectiveness_general(ntu: float, c_r: float) -> float:
    """General Kays & London counter-current effectiveness for C_r >= 0 (including analytic continuation past 1)."""
    u = _require_finite_real(ntu, "ntu")
    cr = _require_finite_real(c_r, "c_r")
    if u < 0.0:
        raise ValueError(f"ntu must be non-negative: {ntu!r}")
    if cr < 0.0:
        raise ValueError(f"c_r must be non-negative: {c_r!r}")
    if abs(1.0 - cr) < 1e-12:
        return u / (1.0 + u)
    z = -u * (1.0 - cr)
    num = -math.expm1(z)
    den = 1.0 - cr * math.exp(z)
    return num / den


def _march_counterflow_cells(
    ntu: float,
    c_r: float,
    t_h0: float,
    t_c0: float,
    cells: int,
) -> tuple[float, float]:
    """March 2x2 midpoint finite-volume cell balance from xi=0 to xi=1 without closed-form formulas.

    Hot stream (0 -> 1):  (T_{h,k+1} - T_{h,k}) / dxi = -NTU * ((T_{h,k}+T_{h,k+1})/2 - (T_{c,k}+T_{c,k+1})/2)
    Cold stream (1 -> 0): (T_{c,k+1} - T_{c,k}) / dxi = -C_r * NTU * ((T_{h,k}+T_{h,k+1})/2 - (T_{c,k}+T_{c,k+1})/2)
    """
    dxi = 1.0 / float(cells)
    a = 0.5 * ntu * dxi
    det = 1.0 + a * (1.0 - c_r)
    if abs(det) < 1e-14:
        raise ValueError("singular midpoint cell matrix; increase cell count")
    th = t_h0
    tc = t_c0
    for _ in range(cells):
        rhs_h = (1.0 - a) * th + a * tc
        rhs_c = -c_r * a * th + (1.0 + c_r * a) * tc
        th_next = ((1.0 - c_r * a) * rhs_h + a * rhs_c) / det
        tc_next = (-c_r * a * rhs_h + (1.0 + a) * rhs_c) / det
        th, tc = th_next, tc_next
    return th, tc


def solve_counterflow_bvp_finite_volume(ntu: float, c_r: float = 1.0, cells: int = 400) -> dict[str, float]:
    """Solve counter-current BVP T_h(0)=1, T_c(1)=0 via 2-basis midpoint FV superposition (0 < C_r <= 1)."""
    u = _require_finite_real(ntu, "ntu")
    cr = _require_finite_real(c_r, "c_r")
    if u < 0.0:
        raise ValueError(f"ntu must be non-negative: {ntu!r}")
    if cr <= 0.0 or cr > 1.0:
        raise ValueError(f"c_r = C_min / C_max must lie in (0, 1]: {c_r!r}")
    if isinstance(cells, bool) or not isinstance(cells, int) or cells < 4:
        raise ValueError(f"cells must be an integer >= 4: {cells!r}")

    th_a, tc_a = _march_counterflow_cells(u, cr, 1.0, 0.0, cells)
    th_b, tc_b = _march_counterflow_cells(u, cr, 0.0, 1.0, cells)
    if abs(tc_b) < 1e-14:
        raise ValueError("degenerate cold-outlet shooting sensitivity")
    tc_0 = -tc_a / tc_b
    th_1 = th_a + tc_0 * th_b
    tc_1 = tc_a + tc_0 * tc_b
    eps_fv = 1.0 - th_1
    energy_residual = abs((1.0 - th_1) - (tc_0 - tc_1) / cr)
    return {
        "effectiveness": eps_fv,
        "t_h_out": th_1,
        "t_c_out": tc_0,
        "t_c_in_residual": abs(tc_1),
        "energy_balance_residual": energy_residual,
    }


def solve_parallel_ivp_finite_volume(ntu: float, c_r: float = 1.0, cells: int = 400) -> float:
    """Solve parallel-flow IVP T_h(0)=1, T_c(0)=0 via N-cell midpoint finite-volume march (0 < C_r <= 1)."""
    u = _require_finite_real(ntu, "ntu")
    cr = _require_finite_real(c_r, "c_r")
    if u < 0.0:
        raise ValueError(f"ntu must be non-negative: {ntu!r}")
    if cr <= 0.0 or cr > 1.0:
        raise ValueError(f"c_r = C_min / C_max must lie in (0, 1]: {c_r!r}")
    if isinstance(cells, bool) or not isinstance(cells, int) or cells < 4:
        raise ValueError(f"cells must be an integer >= 4: {cells!r}")
    dxi = 1.0 / float(cells)
    a = 0.5 * u * dxi
    det = 1.0 + a * (1.0 + cr)
    th, tc = 1.0, 0.0
    for _ in range(cells):
        rhs_h = (1.0 - a) * th + a * tc
        rhs_c = cr * a * th + (1.0 - cr * a) * tc
        th_next = ((1.0 + cr * a) * rhs_h + a * rhs_c) / det
        tc_next = (cr * a * rhs_h + (1.0 + a) * rhs_c) / det
        th, tc = th_next, tc_next
    return 1.0 - th


def membrane_series_conductance(h_m: float, delta_m: float, d_w_air_equiv: float) -> dict[str, float]:
    """Evaluate 1/U_m = 2/h_m + delta_m/D_w = (2 + Bi_m)/h_m with air-equivalent D_w."""
    hm = _require_finite_real(h_m, "h_m")
    dm = _require_finite_real(delta_m, "delta_m")
    dw = _require_finite_real(d_w_air_equiv, "d_w_air_equiv")
    if hm <= 0.0 or dm <= 0.0 or dw <= 0.0:
        raise ValueError("h_m, delta_m, and d_w_air_equiv must be strictly positive")
    bi_m = (hm * dm) / dw
    r_conv = 2.0 / hm
    r_mem = dm / dw
    r_tot = r_conv + r_mem
    r_from_bi = (2.0 + bi_m) / hm
    u_m = 1.0 / r_tot
    return {
        "bi_m": bi_m,
        "u_m": u_m,
        "r_total": r_tot,
        "r_from_biot": r_from_bi,
        "identity_residual": abs(r_tot - r_from_bi),
        "membrane_resistance_share": bi_m / (2.0 + bi_m),
    }


def latent_ntu_dimensionless(
    u_m_m_per_s: float,
    area_m2: float,
    m_dot_da_kg_per_s: float,
    rho_da_kg_per_m3: float = 1.20,
) -> float:
    """Dimensionless latent transfer units NTU_m = (rho_da * U_m * A) / m_dot_da = U_m * A / V_dot_da."""
    um = _require_finite_real(u_m_m_per_s, "u_m_m_per_s")
    ar = _require_finite_real(area_m2, "area_m2")
    mdot = _require_finite_real(m_dot_da_kg_per_s, "m_dot_da_kg_per_s")
    rho = _require_finite_real(rho_da_kg_per_m3, "rho_da_kg_per_m3")
    if um <= 0.0 or ar <= 0.0 or mdot <= 0.0 or rho <= 0.0:
        raise ValueError("u_m_m_per_s, area_m2, m_dot_da_kg_per_s, and rho_da_kg_per_m3 must be positive")
    return (rho * um * ar) / mdot


def illustrative_frost_limit_c(eps_l_frac: float) -> float:
    """Illustrative linear frost threshold T_frost = -3.0 - 9.5 * (eps_l / eps_l_ref) in deg C."""
    el = _require_finite_real(eps_l_frac, "eps_l_frac")
    if not (0.0 <= el <= 1.0):
        raise ValueError(f"eps_l_frac must lie in [0, 1]: {eps_l_frac!r}")
    return T_FROST_SENSIBLE_ONLY_C - T_FROST_LATENT_SLOPE_C * (el / EPS_L_REF)


def map_svg_x(ntu: float) -> float:
    clamped = max(0.0, min(12.0, _require_finite_real(ntu, "ntu")))
    return 60.0 + (clamped / 12.0) * 560.0


def map_svg_y(eps_frac: float) -> float:
    clamped = max(0.0, min(1.0, _require_finite_real(eps_frac, "eps_frac")))
    return 185.0 - 152.0 * clamped


def build_effectiveness_curve_d(*, parallel: bool = False, planted_defect: bool = False) -> str:
    """Build 25-knot SVG path d attribute across NTU in [0.0, 12.0] with 0.5 step."""
    pts: list[str] = []
    for idx in range(25):
        u = 0.5 * idx
        eps = (
            parallel_effectiveness_balanced(u)
            if parallel
            else counterflow_effectiveness_balanced(u, planted_defect=planted_defect)
        )
        cmd = "M" if idx == 0 else "L"
        pts.append(f"{cmd} {_js_to_fixed(map_svg_x(u), 1)} {_js_to_fixed(map_svg_y(eps), 1)}")
    return " ".join(pts)


def evaluate_e04_state(
    ntu_s: float = DEFAULT_NTU_S,
    ntu_m: float = DEFAULT_NTU_M,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate Folio E.04 deterministic readouts and SVG Plate A geometry."""
    us = _require_finite_real(ntu_s, "ntu_s")
    um = _require_finite_real(ntu_m, "ntu_m")
    if not (NTU_S_MIN - 1e-9 <= us <= NTU_S_MAX + 1e-9):
        raise ValueError(f"ntu_s must lie in [{NTU_S_MIN}, {NTU_S_MAX}]: {ntu_s!r}")
    if not (NTU_M_MIN - 1e-9 <= um <= NTU_M_MAX + 1e-9):
        raise ValueError(f"ntu_m must lie in [{NTU_M_MIN}, {NTU_M_MAX}]: {ntu_m!r}")

    eps_s = counterflow_effectiveness_balanced(us, planted_defect=planted_defect)
    eps_l = counterflow_effectiveness_balanced(um, planted_defect=planted_defect)
    eps_par_s = parallel_effectiveness_balanced(us)
    t_frost = illustrative_frost_limit_c(eps_l)

    us_s = _js_to_fixed(us, 1)
    um_s = _js_to_fixed(um, 2)
    es_pct_s = _js_to_fixed(eps_s * 100.0, 1)
    el_pct_s = _js_to_fixed(eps_l * 100.0, 1)
    tf_s = format_signed_deg_c(t_frost, 1)

    ro_en = (
        f"{es_pct_s}% (NTU = {us_s}, model)",
        f"{el_pct_s}% (NTU_m = {um_s}, model)",
        f"{tf_s} °C (illustrative linear estimate; −3.0 °C sensible-only)",
        "BALANCED C_r = 1 · TEACHING MODEL (FIXED TEXT)",
    )
    ro_es = (
        f"{es_pct_s}% (NTU = {us_s}, modelo)",
        f"{el_pct_s}% (NTU_m = {um_s}, modelo)",
        f"{tf_s} °C (estimación lineal ilustrativa; −3.0 °C sólo sensible)",
        "FLUJO BALANCEADO C_r = 1 · MODELO EDUCATIVO (TEXTO FIJO)",
    )

    sens_cx = _js_to_fixed(map_svg_x(us), 1)
    sens_cy = _js_to_fixed(map_svg_y(eps_s), 1)
    lat_cx = _js_to_fixed(map_svg_x(um), 1)
    lat_cy = _js_to_fixed(map_svg_y(eps_l), 1)

    svg_sens_en = f"Sensible Counter-Current ε_s = {es_pct_s}% (NTU = {us_s}, model)"
    svg_sens_es = f"Sensible a contracorriente ε_s = {es_pct_s}% (NTU = {us_s}, modelo)"
    svg_lat_en = f"Latent Membrane ε_l = {el_pct_s}% (NTU_m = {um_s}, model)"
    svg_lat_es = f"Latente en membrana ε_l = {el_pct_s}% (NTU_m = {um_s}, modelo)"
    svg_status_en = f"Parallel-Flow Ceiling ε_max = 50.0% · Frost Est. {tf_s} °C (illustrative)"
    svg_status_es = f"Tope flujo paralelo ε_máx = 50.0% · Escarcha est. {tf_s} °C (ilustrativo)"

    return {
        "ntu_s": us,
        "ntu_m": um,
        "eps_s": eps_s,
        "eps_l": eps_l,
        "eps_par_s": eps_par_s,
        "t_frost_c": t_frost,
        "phi_label": f"NTU = {us_s}",
        "rad_label": f"NTU_m = {um_s}",
        "inline_phi": f"NTU = {us_s}",
        "readouts": ro_en,
        "readouts_es": ro_es,
        "alert": False,
        "cc_curve_d": build_effectiveness_curve_d(parallel=False, planted_defect=planted_defect),
        "par_curve_d": build_effectiveness_curve_d(parallel=True),
        "sens_dot_cx": sens_cx,
        "sens_dot_cy": sens_cy,
        "lat_dot_cx": lat_cx,
        "lat_dot_cy": lat_cy,
        "svg_sens_en": svg_sens_en,
        "svg_sens_es": svg_sens_es,
        "svg_lat_en": svg_lat_en,
        "svg_lat_es": svg_lat_es,
        "svg_status_en": svg_status_en,
        "svg_status_es": svg_status_es,
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    """Execute all deterministic thermodynamic, finite-volume BVP, Biot, and frost checks."""
    checks: list[dict[str, Any]] = []

    def record(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    # 1. Default benchmark state (NTU_s = 7.5, NTU_m = 3.85)
    d0 = evaluate_e04_state(DEFAULT_NTU_S, DEFAULT_NTU_M, planted_defect=planted_defect)
    exp_ro_es = (
        "88.2% (NTU = 7.5, modelo)",
        "79.4% (NTU_m = 3.85, modelo)",
        "−12.5 °C (estimación lineal ilustrativa; −3.0 °C sólo sensible)",
        "FLUJO BALANCEADO C_r = 1 · MODELO EDUCATIVO (TEXTO FIJO)",
    )
    record(
        "default_benchmarks_and_exact_frost_reference",
        abs(d0["eps_s"] - (7.5 / 8.5)) < 1e-12
        and abs(d0["eps_l"] - (3.85 / 4.85)) < 1e-12
        and abs(d0["t_frost_c"] - (-12.5)) < 1e-12
        and d0["readouts"][0] == "88.2% (NTU = 7.5, model)"
        and d0["readouts"][1] == "79.4% (NTU_m = 3.85, model)"
        and d0["readouts"][2] == "−12.5 °C (illustrative linear estimate; −3.0 °C sensible-only)"
        and d0["readouts"][3] == "BALANCED C_r = 1 · TEACHING MODEL (FIXED TEXT)"
        and d0["readouts_es"] == exp_ro_es
        and d0["sens_dot_cx"] == "410.0"
        and d0["sens_dot_cy"] == "50.9"
        and d0["lat_dot_cx"] == "239.7"
        and d0["lat_dot_cy"] == "64.3"
        and d0["cc_curve_d"].startswith("M 60.0 185.0 ")
        and d0["cc_curve_d"].endswith(" L 620.0 44.7")
        and d0["cc_curve_d"].count(" L ") == 24
        and d0["par_curve_d"].startswith("M 60.0 185.0 ")
        and d0["par_curve_d"].endswith(" L 620.0 109.0")
        and d0["par_curve_d"].count(" L ") == 24,
        f"eps_s={d0['eps_s']:.6f}, eps_l={d0['eps_l']:.6f}, T_frost={d0['t_frost_c']:.6f} C",
    )

    # 2. Walkthrough benchmarks: Experiment 1 (NTU_s = 4.2) & Experiment 2 (NTU_m = 2.83)
    d_w1 = evaluate_e04_state(4.2, DEFAULT_NTU_M, planted_defect=planted_defect)
    d_w2 = evaluate_e04_state(DEFAULT_NTU_S, 2.83, planted_defect=planted_defect)
    record(
        "walkthrough_counter_vs_parallel_and_latent_points",
        abs(d_w1["eps_s"] - (4.2 / 5.2)) < 1e-12
        and _js_to_fixed(d_w1["eps_s"] * 100.0, 1) == "80.8"
        and _js_to_fixed(d_w1["eps_par_s"] * 100.0, 1) == "50.0"
        and abs(d_w2["eps_l"] - (2.83 / 3.83)) < 1e-12
        and _js_to_fixed(d_w2["eps_l"] * 100.0, 1) == "73.9"
        and format_signed_deg_c(d_w2["t_frost_c"], 1) == "−11.8",
        f"NTU=4.2 -> cc={d_w1['eps_s']*100:.2f}% vs par={d_w1['eps_par_s']*100:.2f}%; "
        f"NTU_m=2.83 -> eps_l={d_w2['eps_l']*100:.2f}%, T_frost={d_w2['t_frost_c']:.3f} C",
    )

    # 3. Two-sided L'Hopital removable-singularity limit C_r -> 1^- and 1^+
    limit_ok = True
    max_lim_err = 0.0
    for u_test in (1.0, 4.2, 7.5, 12.0):
        target = counterflow_effectiveness_balanced(u_test, planted_defect=planted_defect)
        prev_gap = math.inf
        last_mid_err = math.inf
        for h in (1e-2, 1e-4, 1e-6):
            e_minus = counterflow_effectiveness_general(u_test, 1.0 - h)
            e_plus = counterflow_effectiveness_general(u_test, 1.0 + h)
            gap = max(abs(e_minus - target), abs(e_plus - target))
            last_mid_err = abs(0.5 * (e_minus + e_plus) - target)
            if not (gap < prev_gap and e_plus < target < e_minus):
                limit_ok = False
            prev_gap = gap
        max_lim_err = max(max_lim_err, last_mid_err)
        if last_mid_err > 1e-9:
            limit_ok = False
    record(
        "kays_london_cr_to_1_two_sided_limit",
        limit_ok,
        f"max symmetric midpoint error at h=1e-6: {max_lim_err:.2e}",
    )

    # 4. Independent N-cell midpoint finite-volume BVP cross-check (C_r = 1.0 and curved C_r = 0.50, 0.75)
    fv_bal = solve_counterflow_bvp_finite_volume(DEFAULT_NTU_S, 1.0, cells=400)
    fv_par = solve_parallel_ivp_finite_volume(DEFAULT_NTU_S, 1.0, cells=400)
    fv_c05_100 = solve_counterflow_bvp_finite_volume(4.2, 0.50, cells=100)
    fv_c05_200 = solve_counterflow_bvp_finite_volume(4.2, 0.50, cells=200)
    exact_c05 = counterflow_effectiveness_general(4.2, 0.50)
    err_100 = abs(fv_c05_100["effectiveness"] - exact_c05)
    err_200 = abs(fv_c05_200["effectiveness"] - exact_c05)
    fv_c075 = solve_counterflow_bvp_finite_volume(7.5, 0.75, cells=400)
    exact_c075 = counterflow_effectiveness_general(7.5, 0.75)
    order_ratio = (err_100 / err_200) if err_200 > 0.0 else 0.0
    record(
        "independent_finite_volume_bvp_and_second_order_convergence",
        abs(fv_bal["effectiveness"] - d0["eps_s"]) < 1e-11
        and fv_bal["energy_balance_residual"] < 1e-12
        and abs(fv_par - d0["eps_par_s"]) < 5e-5
        and fv_bal["effectiveness"] > fv_par + 0.38
        and err_200 < 5e-5
        and 3.8 < order_ratio < 4.2
        and abs(fv_c075["effectiveness"] - exact_c075) < 5e-5
        and fv_c075["energy_balance_residual"] < 1e-12,
        f"FV(Cr=1)={fv_bal['effectiveness']:.6f}, FV_par={fv_par:.6f}, "
        f"Cr=0.5 order_ratio={order_ratio:.3f} (err200={err_200:.2e})",
    )

    # 5. Series mass-transfer Biot resistance identity 1/U_m = 2/h_m + delta_m/D_w = (2 + Bi_m)/h_m
    # Choose h_m = 0.026 m/s, delta_m = 25e-6 m, air-equivalent D_w = 2.5e-6 m^2/s -> Bi_m = 0.26
    delta_m_ref = ILLUSTRATIVE_DELTA_M_UM * 1.0e-6
    m_base = membrane_series_conductance(0.026, delta_m_ref, 2.5e-6)
    m_thick = membrane_series_conductance(0.026, 2.0 * delta_m_ref, 2.5e-6)
    # Check dimensionless NTU_m = rho_da * U_m * A / m_dot_da matches DEFAULT_NTU_M = 3.85
    m_dot_ref = (1.20 * m_base["u_m"] * 20.0) / DEFAULT_NTU_M
    ntu_m_dimless = latent_ntu_dimensionless(m_base["u_m"], 20.0, m_dot_ref, 1.20)
    record(
        "series_membrane_biot_resistance_and_thickness_monotonicity",
        abs(m_base["bi_m"] - ILLUSTRATIVE_BI_M) < 1e-12
        and m_base["identity_residual"] < 1e-12
        and abs(m_base["membrane_resistance_share"] - (0.26 / 2.26)) < 1e-12
        and m_thick["u_m"] < m_base["u_m"]
        and abs(ntu_m_dimless - DEFAULT_NTU_M) < 1e-12,
        f"Bi_m={m_base['bi_m']:.2f}, mem_share={m_base['membrane_resistance_share']:.4f}, "
        f"U_m(25um)={m_base['u_m']:.5f} > U_m(50um)={m_thick['u_m']:.5f}, NTU_m={ntu_m_dimless:.2f}",
    )

    # 6. Full-domain monotonicity & counter-current > parallel-flow dominance
    s_grid = [1.0, 2.5, 4.2, 7.5, 11.0, 12.0]
    m_grid = [0.5, 1.5, 2.83, 3.85, 6.0, 8.0]
    es_vals = [evaluate_e04_state(s, DEFAULT_NTU_M, planted_defect=planted_defect)["eps_s"] for s in s_grid]
    par_vals = [parallel_effectiveness_balanced(s) for s in s_grid]
    states_m = [evaluate_e04_state(DEFAULT_NTU_S, m, planted_defect=planted_defect) for m in m_grid]
    el_vals = [st["eps_l"] for st in states_m]
    tf_vals = [st["t_frost_c"] for st in states_m]
    mono_ok = (
        all(a < b for a, b in zip(es_vals, es_vals[1:]))
        and all(ec > ep and ep < 0.5 for ec, ep in zip(es_vals, par_vals))
        and all(a < b for a, b in zip(el_vals, el_vals[1:]))
        and all(a > b for a, b in zip(tf_vals, tf_vals[1:]))
    )
    record(
        "full_domain_monotonicity_and_parallel_ceiling_dominance",
        mono_ok,
        f"eps_s: {es_vals[0]:.3f}->{es_vals[-1]:.3f}; T_frost: {tf_vals[0]:.2f}->{tf_vals[-1]:.2f} C",
    )

    all_ok = all(c["ok"] for c in checks)
    return {
        "folio": "E.04",
        "status": "PASS" if all_ok else "FAIL",
        "planted_defect": planted_defect,
        "default_summary": {
            "ntu_s": d0["ntu_s"],
            "ntu_m": d0["ntu_m"],
            "eps_s_pct": round(d0["eps_s"] * 100.0, 3),
            "eps_l_pct": round(d0["eps_l"] * 100.0, 3),
            "eps_parallel_at_7p5_pct": round(d0["eps_par_s"] * 100.0, 4),
            "t_frost_illustrative_c": round(d0["t_frost_c"], 4),
            "fv_400_cell_eps_s_pct": round(fv_bal["effectiveness"] * 100.0, 4),
            "membrane_biot": round(m_base["bi_m"], 4),
        },
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Folio E.04 counter-current enthalpy recovery teaching model."
    )
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Inject parallel-flow ceiling defect into counter-current solver and verify fail-closed exit.",
    )
    args = parser.parse_args(argv)
    report = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
