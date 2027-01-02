#!/usr/bin/env python3
"""Offline stdlib verifier for Folio E.08: Peck-Mair Gaussian surface settlement trough & EPB-TBM teaching model.

Checks:
1. Undrained Gaussian volume conservation V_s = int_{-inf}^{+inf} S_max exp(-y^2 / [2 i^2]) dy
   = sqrt(2 * pi) * i * S_max = V_L * (pi * D^2 / 4) across tunnel diameter D = 9.8 m, axis depth
   z_0 = 24.0 m, and surface clay trough width parameter K = 0.50 (i = K * z_0 = 12.0 m), verified
   against composite Simpson numerical integration over [-8i, +8i] and O(h^4) step-halving convergence
   on the one-inflection-width interval [0, i] where int_{-i}^{+i} S(y) dy = V_s * erf(1 / sqrt(2)).
2. Inflection-point calculus S''(+-i) = 0 and maximum transverse slope beta_max = exp(-1/2) * S_max / i
   at y = +-i, verified against central finite differences (O(h^2) 4x step-halving scaling), centerline
   sagging curvature |S''(0)| = S_max / i^2, and peak hogging curvature at y = +-sqrt(3) * i.
3. Default benchmark (P_face = 210.0 kPa assumed uncoupled, V_L = 0.75%): A_t = 75.4296 m^2,
   V_s = 0.56572 m^3/m (0.566 m^3/m), S_max = 18.8075 mm (18.8 mm), 1 / beta_max = 1051.95 -> 1 / 1,050,
   and 1/500 model slope crossover V_L_crit = 1.57793% (1.55% inside at 1 / 510; 1.60% outside at 1 / 490).
4. Boundary-rounding inequality guard near 1 / 500, Layer 1 playground benchmarks (0.75% vs 2.00%),
   Plate A SVG Gaussian path/dot/text geometry, bilingual EN/ES-MX readouts, strict input validation,
   and -O-safe --planted-defect failure.

Explanatory teaching model only, not a geotechnical, tunneling, or structural design method;
none of its numbers may be used on a real tunnel or structure.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
import math
import sys
from typing import Any

P_FACE_MIN_KPA = 80.0
P_FACE_MAX_KPA = 360.0
DEFAULT_P_FACE_KPA = 210.0

VL_MIN_PCT = 0.20
VL_MAX_PCT = 2.50
DEFAULT_VL_PCT = 0.75
PLAYGROUND_LOW_PRESSURE_VL_PCT = 2.00

TUNNEL_DIAMETER_M = 9.8
TUNNEL_AXIS_DEPTH_M = 24.0
SURFACE_CLAY_K = 0.50
DEFAULT_INFLECTION_I_M = SURFACE_CLAY_K * TUNNEL_AXIS_DEPTH_M  # 12.0 m

ILLUSTRATIVE_SLOPE_LIMIT = 1.0 / 500.0  # 0.002 rad (1 / 500 illustrative model threshold)
ILLUSTRATIVE_INV_BETA_LIMIT = 500.0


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


def _js_round_int(val: float) -> int:
    return int(Decimal.from_float(float(val)).quantize(Decimal(1), rounding=ROUND_HALF_UP))


def tunnel_area_m2(diameter_m: float = TUNNEL_DIAMETER_M) -> float:
    """Circular tunnel excavated cross-sectional area A_t = pi * D^2 / 4 (m^2)."""
    d_val = _require_finite_real(diameter_m, "diameter_m")
    if d_val <= 0.0:
        raise ValueError(f"diameter_m must be strictly positive: {diameter_m!r}")
    return 0.25 * math.pi * d_val * d_val


def surface_inflection_width_m(
    z0_m: float = TUNNEL_AXIS_DEPTH_M,
    k_width: float = SURFACE_CLAY_K,
) -> float:
    """Surface settlement trough inflection half-width i = K * z_0 (m)."""
    z0 = _require_finite_real(z0_m, "z0_m")
    kw = _require_finite_real(k_width, "k_width")
    if z0 <= 0.0 or kw <= 0.0:
        raise ValueError("z0_m and k_width must be strictly positive")
    return kw * z0


def trough_volume_m3_per_m(
    vl_pct: float,
    diameter_m: float = TUNNEL_DIAMETER_M,
) -> float:
    """Undrained surface settlement trough volume per unit advance V_s = (V_L / 100) * A_t (m^3/m)."""
    vl = _require_finite_real(vl_pct, "vl_pct")
    if vl <= 0.0 or vl >= 100.0:
        raise ValueError(f"vl_pct must lie in (0, 100): {vl_pct!r}")
    return (vl / 100.0) * tunnel_area_m2(diameter_m)


def peck_mair_smax_m(
    vl_pct: float,
    diameter_m: float = TUNNEL_DIAMETER_M,
    inflection_i_m: float = DEFAULT_INFLECTION_I_M,
) -> float:
    """Centerline maximum surface settlement S_max = V_s / (sqrt(2 * pi) * i) (m)."""
    i_val = _require_finite_real(inflection_i_m, "inflection_i_m")
    if i_val <= 0.0:
        raise ValueError(f"inflection_i_m must be strictly positive: {inflection_i_m!r}")
    vs = trough_volume_m3_per_m(vl_pct, diameter_m)
    return vs / (math.sqrt(2.0 * math.pi) * i_val)


def peck_mair_settlement_m(
    y_m: float,
    vl_pct: float,
    diameter_m: float = TUNNEL_DIAMETER_M,
    inflection_i_m: float = DEFAULT_INFLECTION_I_M,
) -> float:
    """Transverse Gaussian surface settlement S(y) = S_max * exp(-y^2 / (2 * i^2)) (m)."""
    y_val = _require_finite_real(y_m, "y_m")
    s_max = peck_mair_smax_m(vl_pct, diameter_m, inflection_i_m)
    return s_max * math.exp(-0.5 * (y_val / inflection_i_m) ** 2)


def peck_mair_peak_slope(
    s_max_m: float,
    inflection_i_m: float = DEFAULT_INFLECTION_I_M,
    *,
    planted_defect: bool = False,
) -> float:
    """Maximum transverse Gaussian trough slope beta_max = exp(-1/2) * S_max / i at y = +-i."""
    sm = _require_finite_real(s_max_m, "s_max_m")
    i_val = _require_finite_real(inflection_i_m, "inflection_i_m")
    if sm <= 0.0 or i_val <= 0.0:
        raise ValueError("s_max_m and inflection_i_m must be strictly positive")
    if planted_defect:
        # Planted defect: omits Gaussian inflection attenuation exp(-1/2) ≈ 0.60653066,
        # overpredicting slope by sqrt(e) ≈ 1.6487x and failing default & crossover gates.
        return sm / i_val
    return math.exp(-0.5) * sm / i_val


def critical_volume_loss_pct(
    beta_limit: float = ILLUSTRATIVE_SLOPE_LIMIT,
    diameter_m: float = TUNNEL_DIAMETER_M,
    inflection_i_m: float = DEFAULT_INFLECTION_I_M,
    *,
    planted_defect: bool = False,
) -> float:
    """Volume loss percentage V_L (%) where peak Gaussian slope reaches beta_limit."""
    blim = _require_finite_real(beta_limit, "beta_limit")
    i_val = _require_finite_real(inflection_i_m, "inflection_i_m")
    if blim <= 0.0 or i_val <= 0.0:
        raise ValueError("beta_limit and inflection_i_m must be strictly positive")
    area = tunnel_area_m2(diameter_m)
    inflection_factor = 1.0 if planted_defect else math.exp(-0.5)
    s_max_crit = (blim * i_val) / inflection_factor
    vs_crit = math.sqrt(2.0 * math.pi) * i_val * s_max_crit
    return 100.0 * (vs_crit / area)


def simpson_integrate_settlement_m3_per_m(
    vl_pct: float,
    y_min_m: float,
    y_max_m: float,
    panels: int,
    *,
    diameter_m: float = TUNNEL_DIAMETER_M,
    inflection_i_m: float = DEFAULT_INFLECTION_I_M,
) -> float:
    """Composite Simpson quadrature of S(y) over [y_min_m, y_max_m] with an even panel count."""
    ya = _require_finite_real(y_min_m, "y_min_m")
    yb = _require_finite_real(y_max_m, "y_max_m")
    if isinstance(panels, bool) or not isinstance(panels, int) or panels < 4 or panels % 2 != 0:
        raise ValueError(f"panels must be an even integer >= 4: {panels!r}")
    if yb <= ya:
        raise ValueError("require y_min_m < y_max_m")
    h = (yb - ya) / float(panels)
    acc = peck_mair_settlement_m(ya, vl_pct, diameter_m, inflection_i_m) + peck_mair_settlement_m(
        yb, vl_pct, diameter_m, inflection_i_m
    )
    for k in range(1, panels):
        yk = ya + k * h
        weight = 4.0 if (k % 2 == 1) else 2.0
        acc += weight * peck_mair_settlement_m(yk, vl_pct, diameter_m, inflection_i_m)
    return (h / 3.0) * acc


def format_inv_beta_denom(inv_beta: float, inside: bool) -> str:
    """Format 1 / beta_max denominator with thousands separator and strict non-contradiction near 500."""
    val = _require_finite_real(inv_beta, "inv_beta")
    round_10 = _js_round_int(val / 10.0) * 10
    contradicts_10 = (
        round_10 == 500
        or (inside and round_10 < 500)
        or ((not inside) and round_10 > 500)
    )
    if not contradicts_10:
        return f"{round_10:,}"
    round_1 = _js_round_int(val)
    contradicts_1 = (
        (not inside and round_1 >= 500)
        or (inside and round_1 < 500)
    )
    if not contradicts_1 and round_1 != 500:
        return f"{round_1:,}"
    if inside and abs(val - 500.0) == 0.0:
        return "500"
    for digits in range(1, 7):
        fixed = _js_to_fixed(val, digits)
        fnum = float(fixed)
        if inside and fnum >= 500.0 and (fnum > 500.0 or val == 500.0):
            return fixed
        if (not inside) and fnum < 500.0:
            return fixed
    return _js_to_fixed(val, 6)


def _map_svg_x(y_m: float) -> float:
    clamped = min(36.0, max(-36.0, y_m))
    return 340.0 + 7.5 * clamped


def _map_svg_y(settlement_mm: float) -> float:
    clamped = max(0.0, settlement_mm)
    return 42.0 + min(72.0, clamped * 1.15)


def evaluate_e08_state(
    p_face_kpa: float,
    vl_pct: float,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate Folio E.08 readouts (EN + ES-MX) and Plate A SVG geometry at (p_face_kpa, vl_pct)."""
    pf = _require_finite_real(p_face_kpa, "p_face_kpa")
    vl = _require_finite_real(vl_pct, "vl_pct")
    if not (P_FACE_MIN_KPA - 1e-12 <= pf <= P_FACE_MAX_KPA + 1e-12):
        raise ValueError(f"p_face_kpa must lie in [{P_FACE_MIN_KPA}, {P_FACE_MAX_KPA}]: {p_face_kpa!r}")
    if not (VL_MIN_PCT - 1e-12 <= vl <= VL_MAX_PCT + 1e-12):
        raise ValueError(f"vl_pct must lie in [{VL_MIN_PCT}, {VL_MAX_PCT}]: {vl_pct!r}")

    i_m = DEFAULT_INFLECTION_I_M
    vs_m3_m = trough_volume_m3_per_m(vl, TUNNEL_DIAMETER_M)
    s_max_m = peck_mair_smax_m(vl, TUNNEL_DIAMETER_M, i_m)
    s_max_mm = s_max_m * 1000.0
    beta_max = peck_mair_peak_slope(s_max_m, i_m, planted_defect=planted_defect)
    inv_beta = 1.0 / beta_max
    inside = inv_beta >= ILLUSTRATIVE_INV_BETA_LIMIT

    pf_str = _js_to_fixed(pf, 1)
    vl_str = _js_to_fixed(vl, 2)
    s_max_str = _js_to_fixed(s_max_mm, 1)
    denom_str = format_inv_beta_denom(inv_beta, inside)
    cmp_sym = "≤" if inside else ">"

    r0_en = "12.0 m (K = 0.50, z_0 = 24.0 m, surface clay)"
    r1_en = f"{s_max_str} mm (at V_L = {vl_str}%, illustrative)"
    r2_en = f"1 / {denom_str} ({cmp_sym} 1/500 model limit)"
    r3_en = (
        "WITHIN MODEL WINDOW (ASSUMED FACE BALANCE)"
        if inside
        else "OUTSIDE MODEL WINDOW (β_max > 1/500, ILLUSTRATIVE)"
    )

    r0_es = "12.0 m (K = 0.50, z_0 = 24.0 m, arcilla sup.)"
    r1_es = f"{s_max_str} mm (en V_L = {vl_str}%, ilustrativo)"
    r2_es = f"1 / {denom_str} ({cmp_sym} 1/500 límite del modelo)"
    r3_es = (
        "DENTRO DEL MODELO (FRENTE SUPUESTO)"
        if inside
        else "FUERA DEL MODELO (β_max > 1/500, ILUSTRATIVO)"
    )

    trough_pts: list[str] = []
    for idx in range(25):
        y_sample = -36.0 + 3.0 * idx
        s_sample_mm = s_max_mm * math.exp(-0.5 * (y_sample / i_m) ** 2)
        px = _js_to_fixed(_map_svg_x(y_sample), 1)
        py = _js_to_fixed(_map_svg_y(s_sample_mm), 1)
        cmd = "M" if idx == 0 else "L"
        trough_pts.append(f"{cmd} {px} {py}")

    center_cy = _js_to_fixed(_map_svg_y(s_max_mm), 1)
    inflect_cy = _js_to_fixed(_map_svg_y(s_max_mm * math.exp(-0.5)), 1)

    svg_smax_en = f"Model: S_max = {s_max_str} mm · β_max = 1 / {denom_str} (V_L = {vl_str}%, i = 12.0 m)"
    svg_smax_es = f"Modelo: S_max = {s_max_str} mm · β_max = 1 / {denom_str} (V_L = {vl_str}%, i = 12.0 m)"
    svg_tbm_en = (
        f"Assumed P_face = {pf_str} kPa (uncoupled) · D = 9.8 m, z_0 = 24.0 m · GNN proposal (untested)"
    )
    svg_tbm_es = (
        f"P_face supuesta = {pf_str} kPa (no acoplada) · D = 9.8 m, z_0 = 24.0 m · Propuesta GNN (no probada)"
    )

    return {
        "p_face_kpa": pf,
        "vl_pct": vl,
        "inflection_i_m": i_m,
        "trough_volume_m3_per_m": vs_m3_m,
        "s_max_m": s_max_m,
        "s_max_mm": s_max_mm,
        "beta_max": beta_max,
        "inv_beta": inv_beta,
        "inv_beta_denom": denom_str,
        "inside": inside,
        "readouts": (r0_en, r1_en, r2_en, r3_en),
        "readouts_es": (r0_es, r1_es, r2_es, r3_es),
        "trough_path_d": " ".join(trough_pts),
        "center_dot_cy": center_cy,
        "inflect_dot_cy": inflect_cy,
        "svg_smax_en": svg_smax_en,
        "svg_smax_es": svg_smax_es,
        "svg_tbm_en": svg_tbm_en,
        "svg_tbm_es": svg_tbm_es,
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    checks: list[dict[str, Any]] = []

    def record(name: str, ok: bool, detail: str) -> None:
        checks.append({"check": name, "ok": bool(ok), "detail": detail})

    # 1. Default benchmark (P_face = 210.0 kPa, V_L = 0.75%)
    d0 = evaluate_e08_state(DEFAULT_P_FACE_KPA, DEFAULT_VL_PCT, planted_defect=planted_defect)
    area_t = tunnel_area_m2(TUNNEL_DIAMETER_M)
    exact_vs = 0.0075 * 0.25 * math.pi * 9.8 * 9.8
    exact_smax_mm = 1000.0 * exact_vs / (math.sqrt(2.0 * math.pi) * 12.0)
    exact_inv_beta = 12.0 / (math.exp(-0.5) * (exact_smax_mm / 1000.0))
    record(
        "default_benchmark_peck_mair_trough_and_readouts",
        abs(area_t - (0.25 * math.pi * 9.8 * 9.8)) < 1e-12
        and abs(d0["inflection_i_m"] - 12.0) < 1e-12
        and abs(d0["trough_volume_m3_per_m"] - exact_vs) < 1e-12
        and abs(d0["s_max_mm"] - exact_smax_mm) < 1e-12
        and abs(d0["inv_beta"] - exact_inv_beta) < 1e-9
        and 18.80 < d0["s_max_mm"] < 18.81
        and 1051.9 < d0["inv_beta"] < 1052.0
        and d0["inside"] is True
        and d0["readouts"][0] == "12.0 m (K = 0.50, z_0 = 24.0 m, surface clay)"
        and d0["readouts"][1] == "18.8 mm (at V_L = 0.75%, illustrative)"
        and d0["readouts"][2] == "1 / 1,050 (≤ 1/500 model limit)"
        and d0["readouts"][3] == "WITHIN MODEL WINDOW (ASSUMED FACE BALANCE)",
        f"A_t={area_t:.4f} m^2, V_s={d0['trough_volume_m3_per_m']:.4f} m^3/m, "
        f"S_max={d0['s_max_mm']:.4f} mm, 1/beta_max={d0['inv_beta']:.2f} ({d0['readouts'][2]})",
    )

    # 2. Gaussian volume conservation & Simpson O(h^4) step-halving convergence on [0, i]
    vs_exact = d0["trough_volume_m3_per_m"]
    vs_full_simpson = simpson_integrate_settlement_m3_per_m(
        DEFAULT_VL_PCT, -8.0 * DEFAULT_INFLECTION_I_M, 8.0 * DEFAULT_INFLECTION_I_M, 400
    )
    half_sigma_exact = 0.5 * vs_exact * math.erf(1.0 / math.sqrt(2.0))
    simp_20 = simpson_integrate_settlement_m3_per_m(DEFAULT_VL_PCT, 0.0, DEFAULT_INFLECTION_I_M, 20)
    simp_40 = simpson_integrate_settlement_m3_per_m(DEFAULT_VL_PCT, 0.0, DEFAULT_INFLECTION_I_M, 40)
    err_20 = abs(simp_20 - half_sigma_exact)
    err_40 = abs(simp_40 - half_sigma_exact)
    simpson_order_ratio = (err_20 / err_40) if err_40 > 0.0 else 0.0
    one_sigma_share = (2.0 * half_sigma_exact) / vs_exact
    record(
        "gaussian_volume_conservation_and_simpson_oh4_convergence",
        abs(vs_full_simpson - vs_exact) < 1e-13
        and abs(one_sigma_share - 0.6826894921370859) < 1e-12
        and err_40 < 1e-9
        and 15.8 < simpson_order_ratio < 16.2,
        f"full_err={abs(vs_full_simpson - vs_exact):.3e}, one_sigma_share={one_sigma_share:.6f}, "
        f"Simpson_20/40_ratio={simpson_order_ratio:.3f}",
    )

    # 3. Inflection-point calculus S''(+-i) = 0 and peak slope beta_max = exp(-1/2) * S_max / i
    i_m = DEFAULT_INFLECTION_I_M
    h1 = 1.0e-3 * i_m
    h2 = 0.5 * h1

    def s_fn(y_val: float) -> float:
        return peck_mair_settlement_m(y_val, DEFAULT_VL_PCT, TUNNEL_DIAMETER_M, i_m)

    slope_fd_h1 = abs((s_fn(i_m + h1) - s_fn(i_m - h1)) / (2.0 * h1))
    slope_fd_h2 = abs((s_fn(i_m + h2) - s_fn(i_m - h2)) / (2.0 * h2))
    curv_inflect_h1 = abs((s_fn(i_m + h1) - 2.0 * s_fn(i_m) + s_fn(i_m - h1)) / (h1 * h1))
    curv_inflect_h2 = abs((s_fn(i_m + h2) - 2.0 * s_fn(i_m) + s_fn(i_m - h2)) / (h2 * h2))
    slope_err_1 = abs(slope_fd_h1 - d0["beta_max"])
    slope_err_2 = abs(slope_fd_h2 - d0["beta_max"])
    fd_ratio = (slope_err_1 / slope_err_2) if slope_err_2 > 0.0 else 0.0
    curv_ratio = (curv_inflect_h1 / curv_inflect_h2) if curv_inflect_h2 > 0.0 else 0.0
    # Centerline sagging curvature |S''(0)| = S_max / i^2 and peak hogging curvature at y = +-sqrt(3) * i
    exact_sag_curv = d0["s_max_m"] / (i_m * i_m)
    exact_hog_curv = 2.0 * math.exp(-1.5) * d0["s_max_m"] / (i_m * i_m)
    sag_fd = -(s_fn(h2) - 2.0 * s_fn(0.0) + s_fn(-h2)) / (h2 * h2)
    y_hog = math.sqrt(3.0) * i_m
    hog_fd = (s_fn(y_hog + h2) - 2.0 * s_fn(y_hog) + s_fn(y_hog - h2)) / (h2 * h2)
    hog_neighbors = [
        (s_fn(yc + h2) - 2.0 * s_fn(yc) + s_fn(yc - h2)) / (h2 * h2)
        for yc in (1.4 * i_m, 2.1 * i_m)
    ]
    # Peak slope maximality across transverse offsets
    off_slopes = [
        abs((s_fn(y_chk + h2) - s_fn(y_chk - h2)) / (2.0 * h2))
        for y_chk in (3.0, 6.0, 9.0, 15.0, 18.0, 24.0)
    ]
    record(
        "inflection_calculus_and_peak_transverse_slope",
        slope_err_2 < 1e-9
        and 3.9 < fd_ratio < 4.1
        and curv_inflect_h2 < 1e-10
        and 3.9 < curv_ratio < 4.1
        and abs(sag_fd - exact_sag_curv) < 1e-10
        and abs(hog_fd - exact_hog_curv) < 1e-10
        and all(hog_fd > hn for hn in hog_neighbors)
        and all(d0["beta_max"] > sl for sl in off_slopes),
        f"beta_max={d0['beta_max']:.6e}, fd_err={slope_err_2:.3e} (ratio={fd_ratio:.2f}), "
        f"|S''(i)|_h2={curv_inflect_h2:.3e}, |S''(0)|={sag_fd:.6e}, S''(sqrt(3)i)={hog_fd:.6e}",
    )

    # 4. 1/500 slope crossover (1.55% -> 1.60%, V_L_crit ≈ 1.57793%) & boundary-rounding inequality guard
    vl_crit = critical_volume_loss_pct(
        ILLUSTRATIVE_SLOPE_LIMIT, TUNNEL_DIAMETER_M, DEFAULT_INFLECTION_I_M, planted_defect=planted_defect
    )
    exact_vl_crit = 100.0 * 0.002 * math.sqrt(2.0 * math.pi * math.e) * 144.0 / (0.25 * math.pi * 9.8 * 9.8)
    d_155 = evaluate_e08_state(DEFAULT_P_FACE_KPA, 1.55, planted_defect=planted_defect)
    d_160 = evaluate_e08_state(DEFAULT_P_FACE_KPA, 1.60, planted_defect=planted_defect)
    d_157 = evaluate_e08_state(DEFAULT_P_FACE_KPA, 1.57, planted_defect=planted_defect)
    d_158 = evaluate_e08_state(DEFAULT_P_FACE_KPA, 1.58, planted_defect=planted_defect)
    d_200 = evaluate_e08_state(DEFAULT_P_FACE_KPA, PLAYGROUND_LOW_PRESSURE_VL_PCT, planted_defect=planted_defect)
    record(
        "slope_crossover_playground_parity_and_rounding_guard",
        abs(vl_crit - exact_vl_crit) < 1e-12
        and 1.577 < vl_crit < 1.579
        and d_155["inside"] is True
        and d_155["inv_beta_denom"] == "510"
        and d_160["inside"] is False
        and d_160["inv_beta_denom"] == "490"
        and d_157["inside"] is True
        and d_157["inv_beta_denom"] == "503"
        and d_158["inside"] is False
        and d_158["inv_beta_denom"] == "499"
        and d_200["inside"] is False
        and _js_to_fixed(d_200["s_max_mm"], 1) == "50.2"
        and d_200["inv_beta_denom"] == "390",
        f"V_L_crit={vl_crit:.4f}%, 1.55%->1/{d_155['inv_beta_denom']}, "
        f"1.57%->1/{d_157['inv_beta_denom']}, 1.58%->1/{d_158['inv_beta_denom']}, "
        f"1.60%->1/{d_160['inv_beta_denom']}, 2.00%->{d_200['s_max_mm']:.2f}mm (1/{d_200['inv_beta_denom']})",
    )

    # 5. Uncoupled P_face invariance on Peck-Mair settlement & strict monotonicity in V_L
    p_sweep = [evaluate_e08_state(p, DEFAULT_VL_PCT, planted_defect=planted_defect) for p in (80.0, 210.0, 360.0)]
    vl_sweep = [
        evaluate_e08_state(DEFAULT_P_FACE_KPA, v, planted_defect=planted_defect)
        for v in (0.20, 0.40, 0.75, 1.55, 1.60, 2.00, 2.50)
    ]
    record(
        "p_face_uncoupled_invariance_and_vl_monotonicity",
        len({row["s_max_mm"] for row in p_sweep}) == 1
        and len({row["trough_path_d"] for row in p_sweep}) == 1
        and len({row["svg_tbm_en"] for row in p_sweep}) == 3
        and all(a["s_max_mm"] < b["s_max_mm"] for a, b in zip(vl_sweep, vl_sweep[1:]))
        and all(a["beta_max"] < b["beta_max"] for a, b in zip(vl_sweep, vl_sweep[1:]))
        and all(a["inv_beta"] > b["inv_beta"] for a, b in zip(vl_sweep, vl_sweep[1:])),
        f"S_max(0.20%->2.50%): {vl_sweep[0]['s_max_mm']:.2f}->{vl_sweep[-1]['s_max_mm']:.2f} mm",
    )

    all_ok = all(c["ok"] for c in checks)
    return {
        "folio": "E.08",
        "status": "PASS" if all_ok else "FAIL",
        "planted_defect": planted_defect,
        "default_summary": {
            "tunnel_diameter_m": TUNNEL_DIAMETER_M,
            "axis_depth_z0_m": TUNNEL_AXIS_DEPTH_M,
            "surface_clay_k": SURFACE_CLAY_K,
            "inflection_i_m": round(d0["inflection_i_m"], 4),
            "p_face_assumed_kpa": d0["p_face_kpa"],
            "vl_pct": d0["vl_pct"],
            "trough_volume_m3_per_m": round(d0["trough_volume_m3_per_m"], 6),
            "s_max_mm": round(d0["s_max_mm"], 4),
            "inv_beta": round(d0["inv_beta"], 4),
            "inv_beta_rounded_10": _js_round_int(d0["inv_beta"] / 10.0) * 10,
            "vl_crit_pct": round(vl_crit, 4),
            "one_sigma_volume_share": round(one_sigma_share, 6),
            "playground_low_2pct_s_max_mm": round(d_200["s_max_mm"], 4),
        },
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Folio E.08 Peck-Mair Gaussian surface settlement trough & EPB-TBM teaching model."
    )
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Omit exp(-1/2) Gaussian inflection attenuation in peak transverse slope and verify fail-closed exit.",
    )
    args = parser.parse_args(argv)
    report = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
