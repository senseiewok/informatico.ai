#!/usr/bin/env python3
"""Offline pure-stdlib verifier for Folio E.05: Terzaghi 1D consolidation, effective stress,
and illustrative Continuous Flight Auger (CFA) pile teaching model.

Checks:
1. Analytical 200-term Terzaghi Fourier series U_avg(T_v) cross-checked against an independent
   cell-centered finite-volume 1D PDE solver (du/dT_v = d^2u/dZ^2 on Z in [0, 2] with Rannacher
   Backward-Euler startup + Crank-Nicolson time stepping, eliminating t = 0^+ Dirichlet ringing)
   to < 5e-4, and against the browser's Casagrande/Taylor piecewise approximation
   (sqrt(4 T_v / pi) for T_v <= 0.286; 1 - (8/pi^2) exp(-pi^2 T_v / 4) for T_v > 0.286)
   within < 0.004 across the entire [0.5, 8.0] m^2/yr slider range.
2. Double-drainage H_dr = H / 2 factor-of-4 consolidation time law (Sidenote E.05-A):
   for a physical 12.0 m uniform clay layer (du/dt = c_v d^2u/dz^2), double-Dirichlet drainage
   (u(0)=u(12 m)=0 at t = 3.6 yr) and single-drainage impermeable-base Neumann boundary
   (u(0)=0, du/dz(12 m)=0 at t = 14.4 yr) agree to < 1e-12 (Fourier) and < 2e-4 (dimensional
   Rannacher-CN FV), whereas impermeable-base single drainage at 3.6 yr reaches only U_avg = 31.9%.
3. Default benchmark parity (Delta_q = 120 kPa, c_v = 3.2 m^2/yr, H_dr = 6.0 m, t = 3.6 yr,
   sigma'_{v0} = 200 kPa): T_v = 0.320, U_avg = 63.2%, S_c = 42.2 mm, residual Delta_u = 44.2 kPa,
   unrounded r_u = 0.2208 (rounded 0.22, sigma'_v = 156 kPa), illustrative Q_ult = 3,865 kN
   against P_design = 1,550 kN (FS = 2.49, alert = False).
4. Walkthrough Experiment 1 (60 -> 220 kPa at 3.2 m^2/yr), Experiment 2 (120 -> 220 kPa at
   0.8 m^2/yr triggering r_u = 0.75 >= 0.70 and FS = 1.60 < 2.0 at Q_ult = 2,682 kN),
   strict monotonicity in Delta_q and c_v, and strict input domain validation.
5. Layer 1 playground preset parity (stories in {2, 3, 5} -> Delta_q in {80, 120, 200} kPa
   across t in {0.45, 3.6, 10.8} yr) and bilingual EN/ES-MX browser readout formatting.
   Fails closed under --planted-defect (-O-safe, zero assert statements).

Explanatory teaching model only, not a geotechnical or structural design method;
none of its numbers may be used on a real structure.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
import math
from typing import Any

DEFAULT_DELTA_Q_KPA = 120.0
DEFAULT_CV_M2_YR = 3.2
ASSUMED_H_DR_M = 6.0
ASSUMED_T_YR = 3.6
ASSUMED_SIGMA_V0_KPA = 200.0
SETTLEMENT_REF_MM = 66.7

CFA_SHAFT_REF_KN = 2380.0
CFA_TOE_REF_KN = 1980.0
CFA_SHAFT_RU_FACTOR = 0.65
CFA_TOE_RU_FACTOR = 0.35
CFA_MIN_QULT_KN = 650.0

PLAYGROUND_STORIES: tuple[int, ...] = (2, 3, 5)
PLAYGROUND_TIMES_YR: tuple[float, ...] = (0.45, 3.6, 10.8)


def _require_finite_real(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
        raise ValueError(f"{name} must be a finite real number: {value!r}")
    return float(value)


def _require_positive(value: Any, name: str) -> float:
    out = _require_finite_real(value, name)
    if out <= 0.0:
        raise ValueError(f"{name} must be strictly positive (> 0): {out}")
    return out


def _js_to_fixed(val: float, digits: int) -> str:
    """Match V8 Number.prototype.toFixed(digits) half-away-from-zero formatting."""
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    d = Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP)
    if d == 0:
        d = Decimal(0).quantize(q)
    return format(d, "f")


def _js_round_half_up(val: float) -> int:
    """Match JavaScript Math.round(x) = floor(x + 0.5) for positive quantities."""
    return int(math.floor(float(val) + 0.5))


def terzaghi_fourier_u_avg(tv: float, terms: int = 200) -> float:
    """Exact 1D Terzaghi Fourier series U_avg(T_v) for uniform initial excess pore pressure."""
    tv_pos = _require_positive(tv, "tv")
    if isinstance(terms, bool) or not isinstance(terms, int) or terms < 10:
        raise ValueError(f"terms must be an integer >= 10: {terms!r}")
    rem = 0.0
    pi_sq = math.pi * math.pi
    for m in range(terms):
        odd_sq = float((2 * m + 1) ** 2)
        rem += (8.0 / (odd_sq * pi_sq)) * math.exp((-odd_sq * pi_sq * tv_pos) / 4.0)
    return 1.0 - rem


def _solve_tridiagonal(lower: list[float], diag: list[float], upper: list[float], rhs: list[float]) -> list[float]:
    """Pure-stdlib Thomas algorithm for strictly diagonally dominant tridiagonal systems."""
    n = len(diag)
    c_prime = [0.0] * n
    d_prime = [0.0] * n
    c_prime[0] = upper[0] / diag[0]
    d_prime[0] = rhs[0] / diag[0]
    for i in range(1, n):
        denom = diag[i] - lower[i] * c_prime[i - 1]
        if i < n - 1:
            c_prime[i] = upper[i] / denom
        d_prime[i] = (rhs[i] - lower[i] * d_prime[i - 1]) / denom
    x = [0.0] * n
    x[n - 1] = d_prime[n - 1]
    for i in range(n - 2, -1, -1):
        x[i] = d_prime[i] - c_prime[i] * x[i + 1]
    return x


def terzaghi_dimensional_layer_fv_u_avg(
    thickness_m: float,
    cv_m2_yr: float,
    t_yr: float,
    *,
    drainage: str = "double",
    n_cells: int = 160,
    n_steps: int = 160,
) -> float:
    """Dimensional cell-centered FV solver for du/dt = c_v d^2u/dz^2 on z in [0, thickness_m].

    - drainage == 'double': Dirichlet permeable faces u(0, t) = 0 and u(H, t) = 0 (H_dr = H / 2).
    - drainage == 'single': Dirichlet top u(0, t) = 0 and zero-flux Neumann base du/dz(H, t) = 0 (H_dr = H).
    """
    h_m = _require_positive(thickness_m, "thickness_m")
    cv = _require_positive(cv_m2_yr, "cv_m2_yr")
    t_years = _require_positive(t_yr, "t_yr")
    if drainage not in ("double", "single"):
        raise ValueError(f"drainage must be 'double' or 'single': {drainage!r}")
    if isinstance(n_cells, bool) or not isinstance(n_cells, int) or n_cells < 20:
        raise ValueError(f"n_cells must be an integer >= 20: {n_cells!r}")
    if isinstance(n_steps, bool) or not isinstance(n_steps, int) or n_steps < 8:
        raise ValueError(f"n_steps must be an integer >= 8: {n_steps!r}")

    dz = h_m / float(n_cells)
    diff_scale = cv / (dz * dz)
    dt_full = t_years / float(n_steps)
    u = [1.0] * n_cells
    permeable_bottom = drainage == "double"

    schedule: list[tuple[float, float]] = [(0.5 * dt_full, 1.0)] * 4 + [(dt_full, 0.5)] * (n_steps - 2)
    for dt, theta in schedule:
        alpha_imp = theta * dt * diff_scale
        alpha_exp = (1.0 - theta) * dt * diff_scale
        lower = [0.0] * n_cells
        diag = [0.0] * n_cells
        upper = [0.0] * n_cells
        rhs = [0.0] * n_cells
        for i in range(n_cells):
            if i == 0:
                # Top Dirichlet u(0) = 0 -> ghost u_{-1} = -u_0 -> discrete Laplacian u_1 - 3 u_0
                diag_coeff = 3.0
                u_left = -u[0]
                u_right = u[1]
            elif i == n_cells - 1:
                if permeable_bottom:
                    # Bottom Dirichlet u(H) = 0 -> ghost u_N = -u_{N-1} -> u_{N-2} - 3 u_{N-1}
                    diag_coeff = 3.0
                    u_right = -u[n_cells - 1]
                else:
                    # Bottom Neumann du/dz(H) = 0 -> ghost u_N = +u_{N-1} -> u_{N-2} - 1 u_{N-1}
                    diag_coeff = 1.0
                    u_right = u[n_cells - 1]
                u_left = u[n_cells - 2]
            else:
                diag_coeff = 2.0
                u_left = u[i - 1]
                u_right = u[i + 1]

            diag[i] = 1.0 + alpha_imp * diag_coeff
            if i > 0:
                lower[i] = -alpha_imp
            if i < n_cells - 1:
                upper[i] = -alpha_imp
            lap_u = u_left - 2.0 * u[i] + u_right
            rhs[i] = u[i] + alpha_exp * lap_u
        u = _solve_tridiagonal(lower, diag, upper, rhs)

    return 1.0 - (sum(u) / float(n_cells))


def terzaghi_rannacher_fv_u_avg(tv: float, n_cells: int = 160, n_steps: int = 160) -> float:
    """Normalized double-drainage FV wrapper on Z in [0, 2] (H_dr = 1, c_v = 1, t = T_v)."""
    tv_pos = _require_positive(tv, "tv")
    return terzaghi_dimensional_layer_fv_u_avg(
        2.0,
        1.0,
        tv_pos,
        drainage="double",
        n_cells=n_cells,
        n_steps=n_steps,
    )


def piecewise_browser_u_avg(tv: float, *, clamp_browser: bool = True, planted_defect: bool = False) -> float:
    """Casagrande/Taylor piecewise U_avg(T_v) used by solvers.mjs and playgrounds-engineering.mjs.

    Under planted_defect=True, omits the 1/4 double-drainage eigenvalue denominator inside exp(),
    causing large consolidation over-prediction for T_v > 0.286.
    """
    tv_pos = _require_positive(tv, "tv")
    if tv_pos <= 0.286:
        u_raw = math.sqrt((4.0 * tv_pos) / math.pi)
    else:
        exp_div = 1.0 if planted_defect else 4.0
        u_raw = 1.0 - (8.0 / (math.pi * math.pi)) * math.exp((-math.pi * math.pi * tv_pos) / exp_div)
    if clamp_browser:
        return max(0.05, min(0.995, u_raw))
    return u_raw


def evaluate_e05_state(
    delta_q_kpa: float = DEFAULT_DELTA_Q_KPA,
    cv_m2_yr: float = DEFAULT_CV_M2_YR,
    h_dr_m: float = ASSUMED_H_DR_M,
    t_yr: float = ASSUMED_T_YR,
    sigma_v0_kpa: float = ASSUMED_SIGMA_V0_KPA,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Compute Terzaghi consolidation, illustrative CFA capacity, and bilingual EN/ES-MX readouts."""
    dq = _require_positive(delta_q_kpa, "delta_q_kpa")
    cv = _require_positive(cv_m2_yr, "cv_m2_yr")
    h_dr = _require_positive(h_dr_m, "h_dr_m")
    t_years = _require_positive(t_yr, "t_yr")
    sigma_v0 = _require_positive(sigma_v0_kpa, "sigma_v0_kpa")

    tv = (cv * t_years) / (h_dr * h_dr)
    u_clamped = piecewise_browser_u_avg(tv, clamp_browser=True, planted_defect=planted_defect)
    u_fourier = terzaghi_fourier_u_avg(tv, terms=200)

    sc_mm = (dq / DEFAULT_DELTA_Q_KPA) * SETTLEMENT_REF_MM * u_clamped
    delta_u_kpa = dq * (1.0 - u_clamped)
    ru_unrounded = min(0.98, delta_u_kpa / sigma_v0)
    sigma_v_prime_kpa = max(4.0, sigma_v0 * (1.0 - ru_unrounded))

    ru_for_pile = 0.0 if planted_defect else ru_unrounded
    q_skin_kn = CFA_SHAFT_REF_KN * (1.0 - CFA_SHAFT_RU_FACTOR * ru_for_pile)
    q_toe_kn = CFA_TOE_REF_KN * (1.0 - CFA_TOE_RU_FACTOR * ru_for_pile)
    q_ult_unrounded_kn = max(CFA_MIN_QULT_KN, q_skin_kn + q_toe_kn)
    q_ult_kn = _js_round_half_up(q_ult_unrounded_kn)
    p_design_kn = 1400.0 + 1.25 * dq
    fs_unrounded = q_ult_unrounded_kn / p_design_kn
    alert = bool(ru_unrounded >= 0.70 or fs_unrounded < 2.0)

    u_pct_str = _js_to_fixed(u_clamped * 100.0, 1)
    sc_str = _js_to_fixed(sc_mm, 1)
    q_ult_str = f"{q_ult_kn:,}"
    fs_str = _js_to_fixed(fs_unrounded, 2)
    ru_str = _js_to_fixed(ru_unrounded, 2)
    sigma_vp_str = _js_to_fixed(sigma_v_prime_kpa, 0)
    dq_str = _js_to_fixed(dq, 0)
    cv_str = _js_to_fixed(cv, 1)
    bulge_x = _js_round_half_up(360.0 + min(265.0, delta_u_kpa * 2.1))

    readouts_en = (
        f"{u_pct_str}% (S_c = {sc_str} mm, model)",
        f"{q_ult_str} kN (FS = {fs_str}, model)",
        f"{ru_str} (σ'_v = {sigma_vp_str} kPa)",
        "MODEL FS < 2.0 OR r_u ≥ 0.70 · ILLUSTRATIVE, NOT A SITE DESIGN"
        if alert
        else "MODEL FS ≥ 2.0 · ILLUSTRATIVE, NOT A SITE DESIGN",
    )
    readouts_es = (
        f"{u_pct_str}% (S_c = {sc_str} mm, modelo)",
        f"{q_ult_str} kN (FS = {fs_str}, modelo)",
        f"{ru_str} (σ'_v = {sigma_vp_str} kPa)",
        "FS DEL MODELO < 2.0 O r_u ≥ 0.70 · ILUSTRATIVO, NO ES DISEÑO DE SITIO"
        if alert
        else "FS DEL MODELO ≥ 2.0 · ILUSTRATIVO, NO ES DISEÑO DE SITIO",
    )

    return {
        "delta_q_kpa": dq,
        "cv_m2_yr": cv,
        "h_dr_m": h_dr,
        "t_yr": t_years,
        "tv": tv,
        "u_avg_clamped": u_clamped,
        "u_avg_fourier": u_fourier,
        "u_avg_pct": float(u_pct_str),
        "sc_mm_unrounded": sc_mm,
        "sc_mm": float(sc_str),
        "delta_u_kpa_unrounded": delta_u_kpa,
        "delta_u_kpa": float(_js_to_fixed(delta_u_kpa, 1)),
        "ru_unrounded": ru_unrounded,
        "ru": float(ru_str),
        "sigma_v_prime_kpa": float(sigma_vp_str),
        "q_ult_unrounded_kn": q_ult_unrounded_kn,
        "q_ult_kn": q_ult_kn,
        "p_design_kn": p_design_kn,
        "fs_unrounded": fs_unrounded,
        "fs": float(fs_str),
        "alert": alert,
        "dq_label": f"{dq_str} kPa",
        "cv_label_en": f"{cv_str} m²/yr",
        "cv_label_es": f"{cv_str} m²/año",
        "inline_dq": f"Delta_q = {dq_str} kPa",
        "readouts_en": readouts_en,
        "readouts_es": readouts_es,
        "iso_d": f"M 360 30 Q {bulge_x} 112 360 195",
        "svg_label": f"U_avg = {u_pct_str}% · Q_ult = {q_ult_str} kN",
        "telemetry_en": f"U_avg = {u_pct_str}% · Q_ult = {q_ult_str} kN (model)",
        "telemetry_es": f"U_avg = {u_pct_str}% · Q_ult = {q_ult_str} kN (modelo)",
    }


def evaluate_e05_playground_preset(
    stories: int,
    t_yr: float,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate Layer 1 playground state (Delta_q = stories * 40 kPa, c_v = 3.2 m^2/yr, H_dr = 6 m)."""
    if isinstance(stories, bool) or not isinstance(stories, int) or stories not in PLAYGROUND_STORIES:
        raise ValueError(f"stories must be one of {PLAYGROUND_STORIES}: {stories!r}")
    t_val = _require_positive(t_yr, "t_yr")
    if not any(abs(t_val - preset_t) < 1.0e-9 for preset_t in PLAYGROUND_TIMES_YR):
        raise ValueError(f"t_yr must be one of {PLAYGROUND_TIMES_YR}: {t_yr!r}")
    return evaluate_e05_state(
        delta_q_kpa=float(stories) * 40.0,
        cv_m2_yr=DEFAULT_CV_M2_YR,
        h_dr_m=ASSUMED_H_DR_M,
        t_yr=t_val,
        sigma_v0_kpa=ASSUMED_SIGMA_V0_KPA,
        planted_defect=planted_defect,
    )


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    checks: list[dict[str, Any]] = []

    def record(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    # 1. Analytical 200-term Fourier vs Rannacher-CN FV PDE vs browser Casagrande/Taylor piecewise
    cv_grid = (0.5, 0.8, 1.5, 2.8, 2.9, 3.2, 5.5, 8.0)
    max_fv_err = 0.0
    max_pw_err = 0.0
    for cv_val in cv_grid:
        tv_val = (cv_val * ASSUMED_T_YR) / (ASSUMED_H_DR_M * ASSUMED_H_DR_M)
        u_f = terzaghi_fourier_u_avg(tv_val, terms=200)
        u_fv = terzaghi_rannacher_fv_u_avg(tv_val, n_cells=160, n_steps=160)
        u_pw = piecewise_browser_u_avg(tv_val, clamp_browser=True, planted_defect=planted_defect)
        max_fv_err = max(max_fv_err, abs(u_fv - u_f))
        max_pw_err = max(max_pw_err, abs(u_pw - u_f))

    rejected_invalid = True
    for bad_fn, bad_arg in (
        (terzaghi_fourier_u_avg, 0.0),
        (terzaghi_fourier_u_avg, -0.2),
        (terzaghi_fourier_u_avg, float("nan")),
        (terzaghi_fourier_u_avg, True),
        (evaluate_e05_state, -10.0),
        (evaluate_e05_state, float("inf")),
    ):
        try:
            bad_fn(bad_arg)  # type: ignore[arg-type]
            rejected_invalid = False
        except ValueError:
            pass

    record(
        "fourier_vs_rannacher_fv_and_piecewise_browser",
        max_fv_err < 5.0e-4 and max_pw_err < 4.0e-3 and rejected_invalid,
        f"max|U_FV - U_Fourier|={max_fv_err:.6f} (<5e-4), max|U_piecewise - U_Fourier|={max_pw_err:.6f} (<4e-3)",
    )

    # 2. Double-drainage H_dr = H / 2 factor-of-4 consolidation time law on physical 12.0 m clay layer
    u_double_fourier = terzaghi_fourier_u_avg((DEFAULT_CV_M2_YR * 3.6) / (6.0 * 6.0))
    u_single_4x_fourier = terzaghi_fourier_u_avg((DEFAULT_CV_M2_YR * 14.4) / (12.0 * 12.0))
    u_single_1x_fourier = terzaghi_fourier_u_avg((DEFAULT_CV_M2_YR * 3.6) / (12.0 * 12.0))
    u_double_fv = terzaghi_dimensional_layer_fv_u_avg(12.0, DEFAULT_CV_M2_YR, 3.6, drainage="double", n_cells=160, n_steps=160)
    u_single_4x_fv = terzaghi_dimensional_layer_fv_u_avg(12.0, DEFAULT_CV_M2_YR, 14.4, drainage="single", n_cells=160, n_steps=160)
    u_single_1x_fv = terzaghi_dimensional_layer_fv_u_avg(12.0, DEFAULT_CV_M2_YR, 3.6, drainage="single", n_cells=160, n_steps=160)
    fv_bc_gap = abs(u_double_fv - u_single_4x_fv)
    record(
        "double_drainage_quarter_time_scaling",
        abs(u_double_fourier - u_single_4x_fourier) < 1.0e-12
        and fv_bc_gap < 2.0e-4
        and abs(u_single_1x_fv - u_single_1x_fourier) < 5.0e-4
        and u_double_fv - u_single_1x_fv > 0.30,
        f"12m FV: U_double_Dirichlet(3.6yr)={u_double_fv:.6f} vs U_single_Neumann(14.4yr)={u_single_4x_fv:.6f} "
        f"(|diff|={fv_bc_gap:.6f} < 2e-4), U_single_Neumann(3.6yr)={u_single_1x_fv:.6f}",
    )

    # 3. Default benchmark parity (120 kPa, 3.2 m^2/yr)
    d0 = evaluate_e05_state(DEFAULT_DELTA_Q_KPA, DEFAULT_CV_M2_YR, planted_defect=planted_defect)
    # Note: rounding r_u to 0.22 before Q_ult would yield 3,867 kN; unrounded r_u = 0.220819 gives 3,865 kN
    q_from_rounded_ru = _js_round_half_up(2380.0 * (1.0 - 0.65 * 0.22) + 1980.0 * (1.0 - 0.35 * 0.22))
    record(
        "default_benchmark_consolidation_and_cfa_pile",
        abs(d0["tv"] - 0.320) < 1.0e-12
        and d0["u_avg_pct"] == 63.2
        and d0["sc_mm"] == 42.2
        and d0["delta_u_kpa"] == 44.2
        and abs(d0["ru_unrounded"] - 0.220819) < 5.0e-6
        and d0["ru"] == 0.22
        and d0["sigma_v_prime_kpa"] == 156.0
        and d0["q_ult_kn"] == 3865
        and q_from_rounded_ru == 3867
        and d0["p_design_kn"] == 1550.0
        and d0["fs"] == 2.49
        and d0["alert"] is False,
        f"T_v={d0['tv']:.3f}, U_avg={d0['u_avg_pct']:.1f}%, S_c={d0['sc_mm']:.1f} mm, "
        f"Delta_u={d0['delta_u_kpa']:.1f} kPa, r_u={d0['ru_unrounded']:.4f}, "
        f"Q_ult={d0['q_ult_kn']} kN, FS={d0['fs']:.2f}",
    )

    # 4. Walkthrough Experiments 1 & 2, alert threshold, and slider monotonicity
    exp1_lo = evaluate_e05_state(60.0, 3.2, planted_defect=planted_defect)
    exp1_hi = evaluate_e05_state(220.0, 3.2, planted_defect=planted_defect)
    exp2_nom = evaluate_e05_state(120.0, 0.8, planted_defect=planted_defect)
    exp2_alert = evaluate_e05_state(220.0, 0.8, planted_defect=planted_defect)
    dq_sweep = [evaluate_e05_state(q, 3.2, planted_defect=planted_defect) for q in (40.0, 60.0, 120.0, 180.0, 220.0, 260.0)]
    cv_sweep = [evaluate_e05_state(120.0, c, planted_defect=planted_defect) for c in (0.5, 0.8, 1.6, 3.2, 5.5, 8.0)]
    record(
        "walkthrough_experiments_alert_and_monotonicity",
        (exp1_lo["sc_mm"], exp1_lo["ru"], exp1_lo["q_ult_kn"], exp1_lo["fs"]) == (21.1, 0.11, 4113, 2.79)
        and (exp1_hi["sc_mm"], exp1_hi["ru"], exp1_hi["q_ult_kn"], exp1_hi["fs"]) == (77.3, 0.40, 3453, 2.06)
        and abs(exp2_nom["tv"] - 0.080) < 1.0e-12
        and (exp2_nom["u_avg_pct"], exp2_nom["ru"], exp2_nom["fs"], exp2_nom["alert"]) == (31.9, 0.41, 2.22, False)
        and (exp2_alert["u_avg_pct"], exp2_alert["ru"], exp2_alert["q_ult_kn"], exp2_alert["fs"], exp2_alert["alert"])
        == (31.9, 0.75, 2682, 1.60, True)
        and all(a["sc_mm_unrounded"] < b["sc_mm_unrounded"] for a, b in zip(dq_sweep, dq_sweep[1:]))
        and all(a["q_ult_unrounded_kn"] > b["q_ult_unrounded_kn"] for a, b in zip(dq_sweep, dq_sweep[1:]))
        and all(a["u_avg_clamped"] < b["u_avg_clamped"] for a, b in zip(cv_sweep, cv_sweep[1:]))
        and all(a["q_ult_unrounded_kn"] < b["q_ult_unrounded_kn"] for a, b in zip(cv_sweep, cv_sweep[1:])),
        f"Exp1: 60kPa->({exp1_lo['sc_mm']}mm,{exp1_lo['q_ult_kn']}kN) / 220kPa->({exp1_hi['sc_mm']}mm,{exp1_hi['q_ult_kn']}kN); "
        f"Exp2 alert: 220kPa@0.8->(r_u={exp2_alert['ru']},Q_ult={exp2_alert['q_ult_kn']}kN,FS={exp2_alert['fs']})",
    )

    # 5. Layer 1 playground full 3x3 preset grid & bilingual EN/ES-MX readout formatting
    pg_grid = {
        (st_n, t_val): evaluate_e05_playground_preset(st_n, t_val, planted_defect=planted_defect)
        for st_n in PLAYGROUND_STORIES
        for t_val in PLAYGROUND_TIMES_YR
    }
    pg_2_36 = pg_grid[(2, 3.6)]
    pg_3_045 = pg_grid[(3, 0.45)]
    pg_3_36 = pg_grid[(3, 3.6)]
    pg_3_108 = pg_grid[(3, 10.8)]
    pg_5_045 = pg_grid[(5, 0.45)]
    pg_bad_time_rejected = False
    try:
        evaluate_e05_playground_preset(3, 99.0)
    except ValueError:
        pg_bad_time_rejected = True
    bilingual_ok = (
        d0["readouts_en"] == (
            "63.2% (S_c = 42.2 mm, model)",
            "3,865 kN (FS = 2.49, model)",
            "0.22 (σ'_v = 156 kPa)",
            "MODEL FS ≥ 2.0 · ILLUSTRATIVE, NOT A SITE DESIGN",
        )
        and d0["readouts_es"] == (
            "63.2% (S_c = 42.2 mm, modelo)",
            "3,865 kN (FS = 2.49, modelo)",
            "0.22 (σ'_v = 156 kPa)",
            "FS DEL MODELO ≥ 2.0 · ILUSTRATIVO, NO ES DISEÑO DE SITIO",
        )
        and exp2_alert["readouts_es"][3] == "FS DEL MODELO < 2.0 O r_u ≥ 0.70 · ILUSTRATIVO, NO ES DISEÑO DE SITIO"
    )
    record(
        "playground_preset_terzaghi_and_cfa_parity",
        pg_bad_time_rejected
        and bilingual_ok
        and (pg_2_36["sc_mm"], pg_2_36["q_ult_kn"], pg_2_36["fs"], pg_2_36["alert"]) == (28.1, 4030, 2.69, False)
        and (pg_3_045["u_avg_pct"], pg_3_045["sc_mm"], pg_3_045["q_ult_kn"], pg_3_045["fs"]) == (22.6, 15.1, 3319, 2.14)
        and (pg_3_36["u_avg_pct"], pg_3_36["sc_mm"], pg_3_36["q_ult_kn"], pg_3_36["fs"]) == (63.2, 42.2, 3865, 2.49)
        and (pg_3_108["u_avg_pct"], pg_3_108["sc_mm"], pg_3_108["q_ult_kn"], pg_3_108["fs"]) == (92.4, 61.6, 4258, 2.75)
        and (pg_5_045["ru"], pg_5_045["q_ult_kn"], pg_5_045["fs"], pg_5_045["alert"]) == (0.77, 2626, 1.59, True),
        f"2st@3.6yr->Q={pg_2_36['q_ult_kn']}kN, 3st@(0.45,3.6,10.8)yr->Q=({pg_3_045['q_ult_kn']},{pg_3_36['q_ult_kn']},{pg_3_108['q_ult_kn']})kN, "
        f"5st@0.45yr->r_u={pg_5_045['ru']}/Q={pg_5_045['q_ult_kn']}kN/FS={pg_5_045['fs']}(alert={pg_5_045['alert']})",
    )

    all_ok = all(c["ok"] for c in checks)
    return {
        "folio": "E.05",
        "status": "PASS" if all_ok else "FAIL",
        "planted_defect": planted_defect,
        "default_summary": {
            "delta_q_kpa": DEFAULT_DELTA_Q_KPA,
            "cv_m2_yr": DEFAULT_CV_M2_YR,
            "h_dr_m": ASSUMED_H_DR_M,
            "t_yr": ASSUMED_T_YR,
            "tv": round(d0["tv"], 6),
            "u_avg_pct": d0["u_avg_pct"],
            "u_avg_fourier_pct": round(d0["u_avg_fourier"] * 100.0, 4),
            "max_fv_vs_fourier_err": round(max_fv_err, 6),
            "max_piecewise_vs_fourier_err": round(max_pw_err, 6),
            "sc_mm": d0["sc_mm"],
            "delta_u_kpa": d0["delta_u_kpa"],
            "ru_unrounded": round(d0["ru_unrounded"], 6),
            "ru": d0["ru"],
            "sigma_v_prime_kpa": d0["sigma_v_prime_kpa"],
            "q_ult_kn": d0["q_ult_kn"],
            "p_design_kn": d0["p_design_kn"],
            "fs": d0["fs"],
            "exp2_alert_q_ult_kn": exp2_alert["q_ult_kn"],
            "exp2_alert_fs": exp2_alert["fs"],
        },
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Folio E.05 Terzaghi 1D consolidation and illustrative CFA pile teaching model."
    )
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Corrupt the Terzaghi double-drainage exponent and r_u pile coupling and verify fail-closed exit.",
    )
    args = parser.parse_args(argv)
    report = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
