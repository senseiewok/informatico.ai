#!/usr/bin/env python3
"""Offline stdlib verifier for Folio E.09: Capillary imbibition & bacterial calcite crack-closure teaching model.

Checks:
1. Lucas-Washburn capillary imbibition depth z_cyl(t) = sqrt(gamma * w_0 * cos(theta) * t / (4 * mu))
   for an effective cylindrical pore (r_eff = w_0 / 2) versus a planar parallel-plate slit
   z_slit(t) = sqrt(gamma * w_0 * cos(theta) * t / (3 * mu)) = (2 / sqrt(3)) * z_cyl(t),
   including 50 mm cover-wetting times (0.53 s cylindrical vs 0.40 s planar slit at w_0 = 0.30 mm)
   and independent 4th-order Runge-Kutta integration of dz/dt = K_geom / (2 * z) from t_0 > 0 with O(dt^4) convergence.
2. Illustrative 28-day two-wall reactive-coverage calcite closure ODE
   dw/dt = -(Lambda_ref * k_heal / (T_days * w_0)) * w(t) on t in [0, 28 d] with assumed calibration
   Lambda_ref = 0.25 * ln(50 / 3) ≈ 0.703353 mm, yielding w_rem(0.30, 1.20) = 0.018 mm (94.0% closure),
   verified against an independent N-step 4th-order Runge-Kutta ODE march with O(dt^4) convergence.
3. Idealized smooth parallel-plate cubic flow ratio Q_rem / Q_0 = (w_rem / w_0)^3 (Witherspoon et al. 1980),
   giving 2.16e-4 (-99.98% flow change) at default (0.30 mm, 1.20x) and 3.60e-3 (-99.64% flow change,
   84.67% closure) along the illustrative model window boundary w_0 = 0.375 * k_heal mm (0.45 mm at 1.20x).
4. Uncalibrated linear stiffness-recovery teaching surrogate S_model = 0.40 + 0.60 * eta_seal (96.4% at default),
   walkthrough experiment benchmarks, Plate A SVG curve/line/dot geometry, bilingual EN/ES-MX readouts,
   strict input validation, and -O-safe --planted-defect failure.

Explanatory teaching model only, not a structural, concrete, or materials design method.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
import math
import sys
from typing import Any

W0_MIN_MM = 0.10
W0_MAX_MM = 0.80
DEFAULT_W0_MM = 0.30

K_HEAL_MIN = 0.40
K_HEAL_MAX = 2.20
DEFAULT_K_HEAL = 1.20

# Assumed water wetting constants near 20 deg C on cementitious crack walls (teaching values)
GAMMA_WATER_N_M = 0.0728
MU_WATER_PA_S = 1.002e-3
THETA_WET_DEG = 30.0
DEFAULT_COVER_DEPTH_M = 0.050

# Stoichiometric calcite molar volume (100.0869 g/mol / 2.71 g/cm^3 = 36.93 cm^3/mol)
CALCITE_MOLAR_VOL_CM3_MOL = 36.93
HEALING_HORIZON_DAYS = 28.0

# Illustrative 28-day calibration constant chosen so (w_0 = 0.30 mm, k_heal = 1.20) yields w_rem = 0.018 mm (94.0% closure)
LAMBDA_REF_MM = 0.25 * math.log(50.0 / 3.0)  # 0.7033526791900091 mm
W_WINDOW_SLOPE_MM = 0.375  # w_lim = 0.375 * k_heal mm -> 0.45 mm at k_heal = 1.20

# Uncalibrated linear teaching surrogate for stiffness recovery index (not a CWI law)
STIFFNESS_BASE_FRAC = 0.40
STIFFNESS_GAIN_FRAC = 0.60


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


def _washburn_rate_m2_s(
    w0_mm: float,
    *,
    gamma_n_m: float = GAMMA_WATER_N_M,
    mu_pa_s: float = MU_WATER_PA_S,
    theta_deg: float = THETA_WET_DEG,
    geometry: str = "cylindrical",
) -> float:
    """Return K_geom in z^2(t) = K_geom * t (m^2/s) for cylindrical (4*mu) or planar_slit (3*mu)."""
    w_mm = _require_finite_real(w0_mm, "w0_mm")
    gam = _require_finite_real(gamma_n_m, "gamma_n_m")
    mu = _require_finite_real(mu_pa_s, "mu_pa_s")
    ang = _require_finite_real(theta_deg, "theta_deg")
    if w_mm <= 0.0:
        raise ValueError(f"w0_mm must be strictly positive: {w0_mm!r}")
    if gam <= 0.0 or mu <= 0.0:
        raise ValueError("gamma_n_m and mu_pa_s must be strictly positive")
    if not (0.0 <= ang < 90.0):
        raise ValueError(f"theta_deg must lie in [0, 90): {theta_deg!r}")
    if geometry == "cylindrical":
        denom = 4.0 * mu
    elif geometry == "planar_slit":
        denom = 3.0 * mu
    else:
        raise ValueError(f"geometry must be 'cylindrical' or 'planar_slit': {geometry!r}")
    w_m = w_mm * 1.0e-3
    return (gam * w_m * math.cos(math.radians(ang))) / denom


def lucas_washburn_depth_m(
    w0_mm: float,
    t_s: float,
    *,
    gamma_n_m: float = GAMMA_WATER_N_M,
    mu_pa_s: float = MU_WATER_PA_S,
    theta_deg: float = THETA_WET_DEG,
    geometry: str = "cylindrical",
) -> float:
    """Capillary penetration depth z(t) in meters at elapsed time t_s >= 0."""
    t_val = _require_finite_real(t_s, "t_s")
    if t_val < 0.0:
        raise ValueError(f"t_s must be non-negative: {t_s!r}")
    rate = _washburn_rate_m2_s(
        w0_mm, gamma_n_m=gamma_n_m, mu_pa_s=mu_pa_s, theta_deg=theta_deg, geometry=geometry
    )
    return math.sqrt(rate * t_val)


def lucas_washburn_wetting_time_s(
    w0_mm: float,
    depth_m: float = DEFAULT_COVER_DEPTH_M,
    *,
    geometry: str = "cylindrical",
) -> float:
    """Time (s) for Lucas-Washburn capillary imbibition to reach depth_m > 0."""
    z_m = _require_finite_real(depth_m, "depth_m")
    if z_m <= 0.0:
        raise ValueError(f"depth_m must be strictly positive: {depth_m!r}")
    rate = _washburn_rate_m2_s(w0_mm, geometry=geometry)
    return (z_m * z_m) / rate


def integrate_lucas_washburn_rk4(
    w0_mm: float,
    t0_s: float,
    t1_s: float,
    steps: int,
    *,
    geometry: str = "cylindrical",
) -> float:
    """Integrate singular capillary ODE dz/dt = K_geom / (2 * z) from t0_s > 0 to t1_s via RK4."""
    t0 = _require_finite_real(t0_s, "t0_s")
    t1 = _require_finite_real(t1_s, "t1_s")
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 4:
        raise ValueError(f"steps must be an integer >= 4: {steps!r}")
    if t0 <= 0.0 or t1 <= t0:
        raise ValueError("require 0 < t0_s < t1_s to avoid z(0)=0 singularity")
    k_geom = _washburn_rate_m2_s(w0_mm, geometry=geometry)
    z = math.sqrt(k_geom * t0)
    dt = (t1 - t0) / float(steps)

    def rhs(z_cur: float) -> float:
        return k_geom / (2.0 * z_cur)

    for _ in range(steps):
        k1 = rhs(z)
        k2 = rhs(z + 0.5 * dt * k1)
        k3 = rhs(z + 0.5 * dt * k2)
        k4 = rhs(z + dt * k3)
        z += (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
    return z


def integrate_closure_ode_rk4(
    w0_mm: float,
    k_heal: float,
    *,
    days: float = HEALING_HORIZON_DAYS,
    steps: int = 280,
) -> float:
    """Integrate dw/dt = -(Lambda_ref * k_heal / (T_days * w_0)) * w(t) over [0, days] by 4th-order Runge-Kutta."""
    w0 = _require_finite_real(w0_mm, "w0_mm")
    kh = _require_finite_real(k_heal, "k_heal")
    t_end = _require_finite_real(days, "days")
    if w0 <= 0.0 or kh <= 0.0 or t_end <= 0.0:
        raise ValueError("w0_mm, k_heal, and days must be strictly positive")
    if isinstance(steps, bool) or not isinstance(steps, int) or steps < 4:
        raise ValueError(f"steps must be an integer >= 4: {steps!r}")
    decay_rate = (LAMBDA_REF_MM * kh) / (HEALING_HORIZON_DAYS * w0)
    dt = t_end / float(steps)
    w = w0
    for _ in range(steps):
        k1 = -decay_rate * w
        k2 = -decay_rate * (w + 0.5 * dt * k1)
        k3 = -decay_rate * (w + 0.5 * dt * k2)
        k4 = -decay_rate * (w + dt * k3)
        w += (dt / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
    return w


def cubic_parallel_plate_flow_ratio(
    w_rem_mm: float,
    w0_mm: float,
    *,
    planted_defect: bool = False,
) -> float:
    """Idealized smooth parallel-plate discharge ratio Q_rem / Q_0 = (w_rem / w_0)^3 (Witherspoon et al. 1980)."""
    wr = _require_finite_real(w_rem_mm, "w_rem_mm")
    w0 = _require_finite_real(w0_mm, "w0_mm")
    if w0 <= 0.0 or wr < 0.0 or wr > w0 + 1e-12:
        raise ValueError(f"require 0 <= w_rem_mm <= w0_mm with w0_mm > 0: got {w_rem_mm!r}, {w0_mm!r}")
    ratio = min(1.0, max(0.0, wr / w0))
    if planted_defect:
        # Planted defect: replaces cubic parallel-plate Poiseuille law (w^3) with linear aperture scaling (w^1).
        return ratio
    return ratio ** 3


def _map_svg_x(w_mm: float) -> float:
    clamped = min(W0_MAX_MM, max(W0_MIN_MM, w_mm))
    return 60.0 + ((clamped - W0_MIN_MM) / (W0_MAX_MM - W0_MIN_MM)) * 560.0


def _map_svg_y(frac: float) -> float:
    clamped = min(1.0, max(0.0, frac))
    return 180.0 - 148.0 * clamped


def evaluate_e09_state(
    w0_mm: float,
    k_heal: float,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate Folio E.09 readouts (EN + ES-MX) and Plate A SVG curves at (w0_mm, k_heal)."""
    w0 = _require_finite_real(w0_mm, "w0_mm")
    kh = _require_finite_real(k_heal, "k_heal")
    if not (W0_MIN_MM - 1e-12 <= w0 <= W0_MAX_MM + 1e-12):
        raise ValueError(f"w0_mm must lie in [{W0_MIN_MM}, {W0_MAX_MM}]: {w0_mm!r}")
    if not (K_HEAL_MIN - 1e-12 <= kh <= K_HEAL_MAX + 1e-12):
        raise ValueError(f"k_heal must lie in [{K_HEAL_MIN}, {K_HEAL_MAX}]: {k_heal!r}")

    theta = (LAMBDA_REF_MM * kh) / w0
    rem_ratio = math.exp(-theta)
    w_rem = w0 * rem_ratio
    eta_seal = 1.0 - rem_ratio
    flow_ratio = cubic_parallel_plate_flow_ratio(w_rem, w0, planted_defect=planted_defect)
    flow_cut_pct = (1.0 - flow_ratio) * 100.0
    stiff_pct = (STIFFNESS_BASE_FRAC + STIFFNESS_GAIN_FRAC * eta_seal) * 100.0
    w_lim = W_WINDOW_SLOPE_MM * kh
    sealed = w0 <= w_lim + 1e-12

    w0_str = _js_to_fixed(w0, 2)
    kh_str = _js_to_fixed(kh, 2)
    eta_str = _js_to_fixed(eta_seal * 100.0, 1)
    w_rem_str = _js_to_fixed(w_rem, 3)
    flow_cut_str = _js_to_fixed(flow_cut_pct, 2)
    stiff_str = _js_to_fixed(stiff_pct, 1)
    w_lim_2 = _js_to_fixed(w_lim, 2)
    need_3dp = (not sealed and float(w_lim_2) >= float(w0_str)) or (sealed and float(w_lim_2) < float(w0_str))
    w_lim_str = _js_to_fixed(w_lim, 3) if need_3dp else w_lim_2

    r0_en = f"{eta_str}% (w_rem = {w_rem_str} mm, illustrative)"
    r1_en = f"−{flow_cut_str}% (idealized smooth-plate w³)"
    r2_en = f"{stiff_str}% (uncalibrated linear surrogate)"
    r3_en = (
        f"WITHIN MODEL WINDOW (w_0 ≤ {w_lim_str} mm, illustrative)"
        if sealed
        else f"OUTSIDE MODEL WINDOW (w_0 > {w_lim_str} mm, illustrative)"
    )

    r0_es = f"{eta_str}% (w_rem = {w_rem_str} mm, ilustrativo)"
    r1_es = f"−{flow_cut_str}% (placas lisas ideales w³)"
    r2_es = f"{stiff_str}% (sustituto lineal no calibrado)"
    r3_es = (
        f"DENTRO DEL MODELO (w_0 ≤ {w_lim_str} mm, ilustrativo)"
        if sealed
        else f"FUERA DEL MODELO (w_0 > {w_lim_str} mm, ilustrativo)"
    )

    heal_pts: list[str] = []
    leak_pts: list[str] = []
    for idx in range(29):
        w_sample = W0_MIN_MM + 0.025 * idx
        th_s = (LAMBDA_REF_MM * kh) / w_sample
        rem_s = math.exp(-th_s)
        eta_s = 1.0 - rem_s
        leak_s = cubic_parallel_plate_flow_ratio(w_sample * rem_s, w_sample, planted_defect=planted_defect)
        px = _js_to_fixed(_map_svg_x(w_sample), 1)
        py_heal = _js_to_fixed(_map_svg_y(eta_s), 1)
        py_leak = _js_to_fixed(_map_svg_y(leak_s), 1)
        cmd = "M" if idx == 0 else "L"
        heal_pts.append(f"{cmd} {px} {py_heal}")
        leak_pts.append(f"{cmd} {px} {py_leak}")

    dot_cx = _js_to_fixed(_map_svg_x(w0), 1)
    dot_cy = _js_to_fixed(_map_svg_y(eta_seal), 1)
    lim_x = _js_to_fixed(_map_svg_x(w_lim), 1)

    svg_crack_en = f"Model: w_0 = {w0_str} mm → w_rem = {w_rem_str} mm (η_seal = {eta_str}%, k_heal = {kh_str}×)"
    svg_crack_es = f"Modelo: w_0 = {w0_str} mm → w_rem = {w_rem_str} mm (η_seal = {eta_str}%, k_heal = {kh_str}×)"
    svg_cwi_en = f"Cubic w³ flow change: −{flow_cut_str}% · Window w_0 ≤ {w_lim_str} mm (illustrative)"
    svg_cwi_es = f"Cambio de flujo cúbico w³: −{flow_cut_str}% · Ventana w_0 ≤ {w_lim_str} mm (ilustrativo)"

    return {
        "w0_mm": w0,
        "k_heal": kh,
        "theta": theta,
        "w_rem_mm": w_rem,
        "eta_seal": eta_seal,
        "flow_ratio": flow_ratio,
        "flow_cut_pct": flow_cut_pct,
        "stiffness_surrogate_pct": stiff_pct,
        "w_limit_mm": w_lim,
        "sealed": sealed,
        "readouts": (r0_en, r1_en, r2_en, r3_en),
        "readouts_es": (r0_es, r1_es, r2_es, r3_es),
        "heal_curve_d": " ".join(heal_pts),
        "leak_curve_d": " ".join(leak_pts),
        "op_dot_cx": dot_cx,
        "op_dot_cy": dot_cy,
        "limit_line_x": lim_x,
        "svg_crack_en": svg_crack_en,
        "svg_crack_es": svg_crack_es,
        "svg_cwi_en": svg_cwi_en,
        "svg_cwi_es": svg_cwi_es,
    }


def _check_input_rejections() -> bool:
    cases: tuple[tuple[Any, tuple[Any, ...], dict[str, Any], str], ...] = (
        (evaluate_e09_state, (True, 1.20), {}, "w0_mm must be a finite real number"),
        (evaluate_e09_state, (math.nan, 1.20), {}, "w0_mm must be a finite real number"),
        (evaluate_e09_state, (0.30, math.inf), {}, "k_heal must be a finite real number"),
        (evaluate_e09_state, (0.05, 1.20), {}, "w0_mm must lie in [0.1, 0.8]"),
        (evaluate_e09_state, (0.30, 0.30), {}, "k_heal must lie in [0.4, 2.2]"),
        (lucas_washburn_depth_m, (0.30, 1.0), {"theta_deg": 90.0}, "theta_deg must lie in [0, 90)"),
        (lucas_washburn_depth_m, (0.30, 1.0), {"geometry": "bad"}, "geometry must be 'cylindrical' or 'planar_slit'"),
        (lucas_washburn_depth_m, (0.30, -0.1), {}, "t_s must be non-negative"),
        (integrate_lucas_washburn_rk4, (0.30, 0.0, 1.0, 40), {}, "require 0 < t0_s < t1_s"),
        (integrate_closure_ode_rk4, (0.30, 1.20), {"steps": 2}, "steps must be an integer >= 4"),
        (cubic_parallel_plate_flow_ratio, (0.50, 0.30), {}, "require 0 <= w_rem_mm <= w0_mm"),
    )
    for fn, pos, kw, expected in cases:
        try:
            fn(*pos, **kw)
            return False
        except ValueError as exc:
            if expected not in str(exc):
                return False
    return True


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    checks: list[dict[str, Any]] = []

    def record(name: str, ok: bool, detail: str) -> None:
        checks.append({"check": name, "ok": bool(ok), "detail": detail})

    # 1. Default benchmark (w_0 = 0.30 mm, k_heal = 1.20x), bilingual readouts, and Plate A SVG geometry
    d0 = evaluate_e09_state(DEFAULT_W0_MM, DEFAULT_K_HEAL, planted_defect=planted_defect)
    record(
        "default_benchmark_closure_cubic_flow_and_surrogate",
        abs(100.0869 / 2.71 - CALCITE_MOLAR_VOL_CM3_MOL) < 0.005
        and abs(d0["w_rem_mm"] - 0.018) < 1e-12
        and abs(d0["eta_seal"] - 0.94) < 1e-12
        and abs(d0["flow_ratio"] - 2.16e-4) < 1e-15
        and abs(d0["flow_cut_pct"] - 99.9784) < 1e-10
        and abs(d0["stiffness_surrogate_pct"] - 96.4) < 1e-12
        and abs(d0["w_limit_mm"] - 0.45) < 1e-12
        and d0["sealed"] is True
        and d0["readouts"]
        == (
            "94.0% (w_rem = 0.018 mm, illustrative)",
            "−99.98% (idealized smooth-plate w³)",
            "96.4% (uncalibrated linear surrogate)",
            "WITHIN MODEL WINDOW (w_0 ≤ 0.45 mm, illustrative)",
        )
        and d0["readouts_es"]
        == (
            "94.0% (w_rem = 0.018 mm, ilustrativo)",
            "−99.98% (placas lisas ideales w³)",
            "96.4% (sustituto lineal no calibrado)",
            "DENTRO DEL MODELO (w_0 ≤ 0.45 mm, ilustrativo)",
        )
        and d0["op_dot_cx"] == "220.0"
        and d0["op_dot_cy"] == "40.9"
        and d0["limit_line_x"] == "340.0"
        and d0["heal_curve_d"].startswith("M 60.0 32.0 ")
        and d0["leak_curve_d"].startswith("M 60.0 180.0 "),
        f"w_rem={d0['w_rem_mm']:.4f} mm, eta={d0['eta_seal']*100:.2f}%, "
        f"flow_ratio={d0['flow_ratio']:.6e} (-{d0['flow_cut_pct']:.4f}%), S_model={d0['stiffness_surrogate_pct']:.2f}%",
    )

    # 2. Lucas-Washburn cylindrical vs planar-slit geometry ratio & RK4 ODE convergence
    z_cyl_1s = lucas_washburn_depth_m(DEFAULT_W0_MM, 1.0, geometry="cylindrical")
    z_slit_1s = lucas_washburn_depth_m(DEFAULT_W0_MM, 1.0, geometry="planar_slit")
    ratio_slit_cyl = z_slit_1s / z_cyl_1s
    t_cov_cyl = lucas_washburn_wetting_time_s(DEFAULT_W0_MM, DEFAULT_COVER_DEPTH_M, geometry="cylindrical")
    t_cov_slit = lucas_washburn_wetting_time_s(DEFAULT_W0_MM, DEFAULT_COVER_DEPTH_M, geometry="planar_slit")
    rk_cyl_100 = integrate_lucas_washburn_rk4(DEFAULT_W0_MM, 0.05, 1.0, 100, geometry="cylindrical")
    rk_cyl_200 = integrate_lucas_washburn_rk4(DEFAULT_W0_MM, 0.05, 1.0, 200, geometry="cylindrical")
    rk_slit_200 = integrate_lucas_washburn_rk4(DEFAULT_W0_MM, 0.05, 1.0, 200, geometry="planar_slit")
    err_lw_100 = abs(rk_cyl_100 - z_cyl_1s)
    err_lw_200 = abs(rk_cyl_200 - z_cyl_1s)
    lw_order = (err_lw_100 / err_lw_200) if err_lw_200 > 0.0 else 0.0
    record(
        "lucas_washburn_slit_vs_cylindrical_and_rk4_convergence",
        abs(ratio_slit_cyl - (2.0 / math.sqrt(3.0))) < 1e-12
        and abs(t_cov_cyl / t_cov_slit - (4.0 / 3.0)) < 1e-12
        and _js_to_fixed(t_cov_cyl, 2) == "0.53"
        and _js_to_fixed(t_cov_slit, 2) == "0.40"
        and err_lw_200 < 1e-7
        and abs(rk_slit_200 - z_slit_1s) < 1e-7
        and 14.0 < lw_order < 18.0,
        f"z_slit/z_cyl={ratio_slit_cyl:.6f} (2/sqrt(3)={2/math.sqrt(3):.6f}), "
        f"t_50mm_cyl={t_cov_cyl:.4f}s, t_50mm_slit={t_cov_slit:.4f}s, RK4_ratio={lw_order:.2f}",
    )

    # 3. Independent RK4 integration of 28-day reactive-coverage closure ODE
    w_rk_70 = integrate_closure_ode_rk4(DEFAULT_W0_MM, DEFAULT_K_HEAL, days=28.0, steps=70)
    w_rk_140 = integrate_closure_ode_rk4(DEFAULT_W0_MM, DEFAULT_K_HEAL, days=28.0, steps=140)
    w_rk_560 = integrate_closure_ode_rk4(DEFAULT_W0_MM, DEFAULT_K_HEAL, days=28.0, steps=560)
    err_cl_70 = abs(w_rk_70 - d0["w_rem_mm"])
    err_cl_140 = abs(w_rk_140 - d0["w_rem_mm"])
    cl_order = (err_cl_70 / err_cl_140) if err_cl_140 > 0.0 else 0.0
    record(
        "closure_ode_rk4_fourth_order_convergence",
        abs(w_rk_560 - d0["w_rem_mm"]) < 1e-11
        and 15.0 < cl_order < 17.0,
        f"RK4(560)={w_rk_560:.9f} mm vs exact={d0['w_rem_mm']:.9f} mm, order_ratio={cl_order:.2f}",
    )

    # 3b. Boundary-rounding inequality check at (w_0 = 0.38 mm, k_heal = 1.00x -> w_lim = 0.375 mm)
    d_round = evaluate_e09_state(0.38, 1.00, planted_defect=planted_defect)
    record(
        "boundary_rounding_strict_inequality",
        d_round["sealed"] is False
        and d_round["readouts"][3] == "OUTSIDE MODEL WINDOW (w_0 > 0.375 mm, illustrative)"
        and d_round["readouts_es"][3] == "FUERA DEL MODELO (w_0 > 0.375 mm, ilustrativo)",
        f"r3_en={d_round['readouts'][3]}",
    )

    # 4. Window boundary (w_0 = 0.45 mm, k_heal = 1.20x) & walkthrough points
    d_lim = evaluate_e09_state(0.45, 1.20, planted_defect=planted_defect)
    d_wide = evaluate_e09_state(0.60, 1.20, planted_defect=planted_defect)
    d_low_k = evaluate_e09_state(0.30, 0.50, planted_defect=planted_defect)
    d_high_k = evaluate_e09_state(0.30, 2.00, planted_defect=planted_defect)
    record(
        "window_boundary_and_walkthrough_benchmarks",
        d_lim["sealed"] is True
        and abs(d_lim["eta_seal"] - (1.0 - 0.06 ** (2.0 / 3.0))) < 1e-12
        and _js_to_fixed(d_lim["eta_seal"] * 100.0, 1) == "84.7"
        and abs(d_lim["flow_ratio"] - 0.0036) < 1e-12
        and _js_to_fixed(d_lim["flow_cut_pct"], 2) == "99.64"
        and d_wide["sealed"] is False
        and _js_to_fixed(d_wide["eta_seal"] * 100.0, 1) == "75.5"
        and _js_to_fixed(d_wide["flow_cut_pct"], 2) == "98.53"
        and d_low_k["sealed"] is False
        and _js_to_fixed(d_low_k["eta_seal"] * 100.0, 1) == "69.0"
        and _js_to_fixed(d_low_k["flow_cut_pct"], 2) == "97.03"
        and _js_to_fixed(d_low_k["stiffness_surrogate_pct"], 1) == "81.4"
        and _js_to_fixed(d_low_k["w_limit_mm"], 2) == "0.19"
        and d_high_k["sealed"] is True
        and _js_to_fixed(d_high_k["eta_seal"] * 100.0, 1) == "99.1"
        and _js_to_fixed(d_high_k["flow_cut_pct"], 2) == "100.00"
        and _js_to_fixed(d_high_k["stiffness_surrogate_pct"], 1) == "99.4",
        f"at 0.45mm: eta={d_lim['eta_seal']*100:.2f}%, flow_cut={d_lim['flow_cut_pct']:.2f}%; "
        f"at 0.60mm: eta={d_wide['eta_seal']*100:.2f}%, flow_cut={d_wide['flow_cut_pct']:.2f}%",
    )

    # 5. Full-domain monotonicity and cubic < linear leakage dominance
    w_grid = [0.10, 0.20, 0.30, 0.45, 0.60, 0.80]
    k_grid = [0.40, 0.80, 1.20, 1.60, 2.20]
    st_w = [evaluate_e09_state(w, DEFAULT_K_HEAL, planted_defect=planted_defect) for w in w_grid]
    st_k = [evaluate_e09_state(DEFAULT_W0_MM, k, planted_defect=planted_defect) for k in k_grid]
    mono_ok = (
        all(a["eta_seal"] > b["eta_seal"] for a, b in zip(st_w, st_w[1:]))
        and all(a["w_rem_mm"] < b["w_rem_mm"] for a, b in zip(st_w, st_w[1:]))
        and all(a["flow_ratio"] < b["flow_ratio"] for a, b in zip(st_w, st_w[1:]))
        and all(a["eta_seal"] < b["eta_seal"] for a, b in zip(st_k, st_k[1:]))
        and all(a["stiffness_surrogate_pct"] < b["stiffness_surrogate_pct"] for a, b in zip(st_k, st_k[1:]))
        and all(s["flow_ratio"] < (s["w_rem_mm"] / s["w0_mm"]) * 0.5 for s in st_w)
    )
    record(
        "full_domain_monotonicity_and_cubic_flow_dominance",
        mono_ok,
        f"eta(w_0): {st_w[0]['eta_seal']*100:.1f}%->{st_w[-1]['eta_seal']*100:.1f}%; "
        f"eta(k_heal): {st_k[0]['eta_seal']*100:.1f}%->{st_k[-1]['eta_seal']*100:.1f}%",
    )
    record(
        "strict_input_domain_validation",
        _check_input_rejections(),
        "boolean, NaN/Inf, and out-of-range aperture/activity/angle/step inputs rejected",
    )

    all_ok = all(c["ok"] for c in checks)
    return {
        "folio": "E.09",
        "status": "PASS" if all_ok else "FAIL",
        "planted_defect": planted_defect,
        "default_summary": {
            "w0_mm": d0["w0_mm"],
            "k_heal": d0["k_heal"],
            "eta_seal_pct": round(d0["eta_seal"] * 100.0, 3),
            "w_rem_mm": round(d0["w_rem_mm"], 6),
            "flow_cut_pct": round(d0["flow_cut_pct"], 4),
            "stiffness_surrogate_pct": round(d0["stiffness_surrogate_pct"], 3),
            "window_limit_mm": round(d0["w_limit_mm"], 4),
            "slit_to_cyl_ratio": round(ratio_slit_cyl, 6),
            "cover_50mm_cyl_s": round(t_cov_cyl, 4),
            "boundary_0p45_eta_pct": round(d_lim["eta_seal"] * 100.0, 3),
            "boundary_0p45_flow_cut_pct": round(d_lim["flow_cut_pct"], 4),
        },
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Folio E.09 capillary imbibition & bacterial calcite crack-closure teaching model."
    )
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Inject linear (w^1) aperture leakage defect in place of cubic (w^3) parallel-plate flow and verify fail-closed exit.",
    )
    args = parser.parse_args(argv)
    report = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
