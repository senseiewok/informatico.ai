#!/usr/bin/env python3
"""Offline stdlib verifier for Folio M.11: 3D Kakeya tube scaling, 2D Kakeya/Perron domains, and Guth-Maynard 30/13 zero-density bounds.

Checks:
1. Exact rational (fractions.Fraction) Riemann zeta zero-density exponent algebra (o(1) omitted)
   across sigma in [1/2, 1]:
   - Guth-Maynard (2026): E_GM(sigma) = (30/13)*(1 - sigma), slope 30/13 ~= 2.3077;
   - Huxley (1971): E_Hux(sigma) = (12/5)*(1 - sigma), slope 12/5 = 2.4000;
   - Ingham (1940): E_Ing(sigma) = 3*(1 - sigma)/(2 - sigma), strictly concave on [1/2, 1]
     with E_Ing''(sigma) = -6 / (2 - sigma)^3 < 0;
   - Exact crossovers: E_Ing(7/10) = E_GM(7/10) = 9/13 ~= 0.6923 < E_Hux(7/10) = 18/25 = 0.7200,
     and E_Ing(3/4) = E_Hux(3/4) = 3/5 = 0.6000 > E_GM(3/4) = 15/26 ~= 0.5769;
   - Combined envelope E_min(sigma) = min(E_Ing(sigma), E_GM(sigma)) satisfies
     max_{sigma in [1/2, 1)} E_min(sigma)/(1 - sigma) = 30/13, matching the short-interval
     prime exponent 1 - 13/30 = 17/30 ~= 0.5667.
2. 2D Kakeya unit-needle rotation domains and constructive Perron-tree overlap contraction:
   - Disk (area pi/4 ~= 0.7854), Pal equilateral triangle of height 1 (area 1/sqrt(3) ~= 0.5774)
     via smooth Chebyshev-center rotation M(theta) = G - (1/3) sum_k |u . v_k| v_k with zero
     boundary protrusion, and 3-cusp Steiner deltoid of parameter a = 1/4 (area 2*pi*a^2 = pi/8
     ~= 0.3927) whose tangent chords P_+(theta) = D(-theta), P_-(theta) = D(pi - theta) have
     constant unit length 4*a = 1;
   - Constructive m-stage Perron binary-sprouting upper area bound shrinking below 0.45 of the
     initial triangle area, contrasted with 3D Euclidean delta-tube direction count floor(1/delta^2),
     unit-cylinder volume (pi/4)*delta^2, and planar unit-slab collapse pi*delta.
3. Bit-exact IEEE-754 half-up bilingual readout parity with src/modules/solvers.mjs ("m11") across
   the full slider grid (including halfway tie sigma = 0.72 where E_Ing = 21/32 = 0.65625 -> 0.6563
   and float-sensitive delta = 0.100 -> 100 directions), plus -O-safe --planted-defect falsification.

Explanatory mathematical teaching script; checks algebraic and geometric scaling relations in the
essay and does not formalize or re-verify the Wang-Zahl / Guth-Wang-Zahl or Guth-Maynard proofs.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
import json
import math
import sys
from typing import Any

DEFAULT_DELTA = 0.020
DEFAULT_SIGMA = 0.75
DELTA_MILLI_MIN = 5
DELTA_MILLI_MAX = 100
SIGMA_CENT_MIN = 52
SIGMA_CENT_MAX = 98

GM_SLOPE = Fraction(30, 13)
HUXLEY_SLOPE = Fraction(12, 5)
SHORT_INTERVAL_EXPONENT = Fraction(1, 1) - Fraction(1, 1) / GM_SLOPE


def _require_finite_real(val: Any, name: str) -> float:
    if isinstance(val, bool) or not isinstance(val, (int, float)):
        raise ValueError(f"{name} must be a finite real number, got {val!r}")
    fval = float(val)
    if not math.isfinite(fval):
        raise ValueError(f"{name} must be finite, got {val!r}")
    return fval


def _js_round(val: float) -> int:
    """Match JavaScript Math.round(val) across all finite IEEE-754 binary64 numbers (Sterbenz-exact)."""
    f = float(val)
    n = math.floor(f)
    return int(n if (f - n) < 0.5 else n + 1)


def _js_fixed(val: float, digits: int) -> str:
    """Half-up fixed-decimal formatting on IEEE-754 binary64 matching JS Number.prototype.toFixed."""
    q = Decimal(10) ** (-digits)
    d = Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP)
    if d == 0:
        d = Decimal(0).quantize(q)
    return format(d, "f")


def validate_sigma_fraction(sigma: Fraction) -> Fraction:
    if not isinstance(sigma, Fraction):
        raise ValueError(f"sigma must be a Fraction, got {sigma!r}")
    if sigma < Fraction(1, 2) or sigma > Fraction(1, 1):
        raise ValueError(f"sigma must lie in [1/2, 1], got {sigma}")
    return sigma


def evaluate_zero_density_exact(
    sigma: Fraction,
    *,
    planted_defect: bool = False,
) -> dict[str, Fraction]:
    """Exact rational zero-density exponents E(sigma) on [1/2, 1] (omitting o(1))."""
    s = validate_sigma_fraction(sigma)
    one_minus_s = Fraction(1, 1) - s
    two_minus_s = Fraction(2, 1) - s
    # Planted defect: substitutes Huxley's 12/5 slope for Guth-Maynard's 30/13 slope
    gm_slope = HUXLEY_SLOPE if planted_defect else GM_SLOPE
    e_gm = gm_slope * one_minus_s
    e_hux = HUXLEY_SLOPE * one_minus_s
    e_ing = Fraction(3, 1) * one_minus_s / two_minus_s
    d2_ing = Fraction(-6, 1) / (two_minus_s ** 3)
    e_min = e_ing if e_ing <= e_gm else e_gm
    eff_slope = (e_min / one_minus_s) if one_minus_s > 0 else gm_slope
    return {
        "sigma": s,
        "e_gm": e_gm,
        "e_huxley": e_hux,
        "e_ingham": e_ing,
        "e_min": e_min,
        "ingham_d2": d2_ing,
        "effective_slope": eff_slope,
    }


def evaluate_3d_tube_scaling(delta_milli: int) -> dict[str, Any]:
    """Exact directional cap scale and Euclidean volume ratios for unit-length 3D delta-tubes."""
    if isinstance(delta_milli, bool) or not isinstance(delta_milli, int):
        raise ValueError(f"delta_milli must be an integer, got {delta_milli!r}")
    if delta_milli < DELTA_MILLI_MIN or delta_milli > DELTA_MILLI_MAX:
        raise ValueError(
            f"delta_milli must lie in [{DELTA_MILLI_MIN}, {DELTA_MILLI_MAX}], got {delta_milli}"
        )
    delta_frac = Fraction(delta_milli, 1000)
    delta = delta_milli / 1000.0
    dir_scale = 1_000_000 // (delta_milli * delta_milli)
    cyl_vol = 0.25 * math.pi * delta * delta
    nominal_sum_vol = dir_scale * cyl_vol
    slab_vol = math.pi * delta
    slab_to_bush_ratio = 4.0 * float(delta_frac)
    return {
        "delta_milli": delta_milli,
        "delta": delta,
        "dir_scale": dir_scale,
        "single_tube_vol": cyl_vol,
        "nominal_bush_vol_sum": nominal_sum_vol,
        "planar_slab_vol": slab_vol,
        "slab_to_bush_ratio": slab_to_bush_ratio,
    }


def evaluate_2d_needle_domains(
    *,
    n_angles: int = 360,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Verify unit-needle rotation inside disk, Pal height-1 equilateral triangle, and 3-cusp Steiner deltoid."""
    if isinstance(n_angles, bool) or not isinstance(n_angles, int) or n_angles < 12:
        raise ValueError(f"n_angles must be an integer >= 12, got {n_angles!r}")

    half = 0.5
    a_deltoid = 0.25
    normals = (
        (0.0, 1.0),
        (-0.5 * math.sqrt(3.0), -0.5),
        (0.5 * math.sqrt(3.0), -0.5),
    )
    tri_inradius = 1.0 / 3.0

    max_len_err = 0.0
    max_tri_excess = -1.0
    max_deltoid_err = 0.0

    for k in range(n_angles):
        th = (2.0 * math.pi * k) / n_angles
        ux = math.cos(th)
        uy = math.sin(th)

        if planted_defect:
            # Planted defect: non-Chebyshev circular drift (protrudes outside height-1 equilateral triangle)
            mx_tri = (28.0 / 190.0) * math.cos(2.0 * th)
            my_tri = (28.0 / 190.0) * math.sin(2.0 * th)
        else:
            mx_tri = 0.0
            my_tri = 0.0
            for vx, vy in normals:
                proj = abs(ux * vx + uy * vy)
                mx_tri -= (2.0 / 3.0) * half * proj * vx
                my_tri -= (2.0 / 3.0) * half * proj * vy

        p_plus_tri = (mx_tri + half * ux, my_tri + half * uy)
        p_minus_tri = (mx_tri - half * ux, my_tri - half * uy)
        seg_len_tri = math.hypot(p_plus_tri[0] - p_minus_tri[0], p_plus_tri[1] - p_minus_tri[1])
        max_len_err = max(max_len_err, abs(seg_len_tri - 1.0))

        for vx, vy in normals:
            for px, py in (p_plus_tri, p_minus_tri):
                excess = (px * vx + py * vy) - tri_inradius
                if excess > max_tri_excess:
                    max_tri_excess = excess

        # Steiner 3-cusp deltoid D(phi) = (a*(2*cos(phi) + cos(2*phi)), -a*(2*sin(phi) - sin(2*phi)))
        mx_del = a_deltoid * math.cos(2.0 * th)
        my_del = -a_deltoid * math.sin(2.0 * th)
        p_plus_del = (mx_del + half * ux, my_del + half * uy)
        p_minus_del = (mx_del - half * ux, my_del - half * uy)
        seg_len_del = math.hypot(p_plus_del[0] - p_minus_del[0], p_plus_del[1] - p_minus_del[1])
        max_len_err = max(max_len_err, abs(seg_len_del - 1.0))

        phi_plus = -th
        d_plus = (
            a_deltoid * (2.0 * math.cos(phi_plus) + math.cos(2.0 * phi_plus)),
            -a_deltoid * (2.0 * math.sin(phi_plus) - math.sin(2.0 * phi_plus)),
        )
        phi_minus = math.pi - th
        d_minus = (
            a_deltoid * (2.0 * math.cos(phi_minus) + math.cos(2.0 * phi_minus)),
            -a_deltoid * (2.0 * math.sin(phi_minus) - math.sin(2.0 * phi_minus)),
        )
        err_plus = math.hypot(p_plus_del[0] - d_plus[0], p_plus_del[1] - d_plus[1])
        err_minus = math.hypot(p_minus_del[0] - d_minus[0], p_minus_del[1] - d_minus[1])
        max_deltoid_err = max(max_deltoid_err, err_plus, err_minus)

    return {
        "disk_area": 0.25 * math.pi,
        "equilateral_triangle_area": 1.0 / math.sqrt(3.0),
        "deltoid_area": 0.125 * math.pi,
        "deltoid_to_disk_ratio": 0.5,
        "max_unit_length_error": max_len_err,
        "max_triangle_halfplane_excess": max_tri_excess,
        "max_deltoid_boundary_error": max_deltoid_err,
    }


def evaluate_perron_tree_area_bound(
    stages_m: int = 8,
    alpha: float = 0.85,
    *,
    planted_defect: bool = False,
) -> dict[str, float]:
    """Upper bound on planar Perron binary-sprouting union area relative to initial triangle."""
    if isinstance(stages_m, bool) or not isinstance(stages_m, int) or stages_m < 1:
        raise ValueError(f"stages_m must be a positive integer, got {stages_m!r}")
    alpha_f = _require_finite_real(alpha, "alpha")
    if not (0.5 < alpha_f < 1.0):
        raise ValueError(f"alpha must lie in (0.5, 1.0), got {alpha_f}")
    eff_alpha = 1.0 if planted_defect else alpha_f
    a2m = eff_alpha ** (2 * stages_m)
    ratio = a2m + (2.0 * (1.0 - eff_alpha) / (1.0 + eff_alpha)) * (1.0 - a2m)
    return {
        "stages_m": float(stages_m),
        "alpha": eff_alpha,
        "area_ratio_upper_bound": ratio,
    }


def evaluate_m11_state(
    delta_raw: float = DEFAULT_DELTA,
    sigma_raw: float = DEFAULT_SIGMA,
    *,
    strict: bool = False,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Replicate src/modules/solvers.mjs ('m11') clamping, rounding, and bilingual readouts."""
    if strict:
        d_val = _require_finite_real(delta_raw, "delta_raw")
        s_val = _require_finite_real(sigma_raw, "sigma_raw")
        if not (0.005 - 1e-12 <= d_val <= 0.100 + 1e-12):
            raise ValueError(f"delta_raw must lie in [0.005, 0.100], got {d_val}")
        if not (0.52 - 1e-12 <= s_val <= 0.98 + 1e-12):
            raise ValueError(f"sigma_raw must lie in [0.52, 0.98], got {s_val}")

    if isinstance(delta_raw, (int, float)) and not isinstance(delta_raw, bool) and math.isfinite(float(delta_raw)):
        d_round = _js_round(float(delta_raw) * 1000.0)
        d_milli = max(DELTA_MILLI_MIN, min(DELTA_MILLI_MAX, d_round))
    else:
        d_milli = 20

    if isinstance(sigma_raw, (int, float)) and not isinstance(sigma_raw, bool) and math.isfinite(float(sigma_raw)):
        s_round = _js_round(float(sigma_raw) * 100.0)
        s_cent = max(SIGMA_CENT_MIN, min(SIGMA_CENT_MAX, s_round))
    else:
        s_cent = 75

    delta = d_milli / 1000.0
    sigma = s_cent / 100.0
    d_str = _js_fixed(delta, 3)
    s_str = _js_fixed(sigma, 2)

    dir_scale = 1_000_000 // (d_milli * d_milli)
    slab_vol = math.pi * delta

    one_minus_s = (100 - s_cent) / 100.0
    two_minus_s = (200 - s_cent) / 100.0
    gm_slope = (12.0 / 5.0) if planted_defect else (30.0 / 13.0)
    e_gm = gm_slope * one_minus_s
    e_ing = (3.0 * one_minus_s) / two_minus_s
    e_hux = (12.0 * one_minus_s) / 5.0
    e_best = min(e_ing, e_gm)

    if s_cent < 70:
        regime = "Ingham < GM"
    elif s_cent == 70:
        regime = "Ingham = GM"
    else:
        regime = "GM < Ingham"

    slab_str = _js_fixed(slab_vol, 4)
    gm_str = _js_fixed(e_gm, 4)
    ing_str = _js_fixed(e_ing, 4)
    hux_str = _js_fixed(e_hux, 4)
    best_str = _js_fixed(e_best, 4)

    r0_en = f"δ = {d_str}: ⌊1/δ²⌋ = {dir_scale:,} dirs · 2D slab πδ = {slab_str} · dim_H = 3 (preprint)"
    r1_en = f"σ = {s_str}: GM {gm_str} · Ingham {ing_str} · Huxley {hux_str} ({regime})"
    r2_en = "Fixed Text · length x^(17/30+o(1)), 17/30 ≈ 0.5667 (Guth–Maynard abstract)"
    r3_en = "Fixed Text · Not listed in anthropics/formal-math README (read 2026-11-14)"

    r0_es = f"δ = {d_str}: ⌊1/δ²⌋ = {dir_scale:,} dirs · placa 2D πδ = {slab_str} · dim_H = 3 (preprint)"
    r1_es = f"σ = {s_str}: GM {gm_str} · Ingham {ing_str} · Huxley {hux_str} ({regime})"
    r2_es = "Texto fijo · longitud x^(17/30+o(1)), 17/30 ≈ 0.5667 (resumen de Guth–Maynard)"
    r3_es = "Texto fijo · No listado en el README de anthropics/formal-math (leído 2026-11-14)"

    svg_tube_en = f"δ = {d_str} · ⌊1/δ²⌋ = {dir_scale:,} dirs · dim_H = 3 (preprint)"
    svg_tube_es = f"δ = {d_str} · ⌊1/δ²⌋ = {dir_scale:,} dirs · dim_H = 3 (preprint)"
    svg_exp_en = f"σ = {s_str} · Envelope min(Ingham, GM) = {best_str} ({regime}) · Illustration, not data"
    svg_exp_es = f"σ = {s_str} · Envolvente min(Ingham, GM) = {best_str} ({regime}) · Ilustración, no datos"

    svg_x_str = _js_fixed(366.0 + 560.0 * (sigma - 0.5), 1)
    svg_y_str = _js_fixed(166.0 - 100.0 * e_best, 1)
    svg_x = float(svg_x_str)
    svg_y = float(svg_y_str)
    svg_tube_w = _js_fixed(1.1 + 28.0 * delta, 2)
    svg_ring_r = _js_fixed(8.0 + 120.0 * delta, 1)
    svg_sigma_fill = "var(--tp-prussian)" if s_cent < 70 else "var(--tp-verdigris)"

    return {
        "d_milli": d_milli,
        "s_cent": s_cent,
        "delta": delta,
        "sigma": sigma,
        "dir_scale": dir_scale,
        "slab_vol": slab_vol,
        "e_gm": e_gm,
        "e_ingham": e_ing,
        "e_huxley": e_hux,
        "e_best": e_best,
        "regime": regime,
        "p_label": f"δ = {d_str}",
        "c_label": f"σ = {s_str}",
        "readouts": (r0_en, r1_en, r2_en, r3_en),
        "readouts_es": (r0_es, r1_es, r2_es, r3_es),
        "svg_tube_text": svg_tube_en,
        "svg_tube_text_es": svg_tube_es,
        "svg_exp_text": svg_exp_en,
        "svg_exp_text_es": svg_exp_es,
        "svg_sigma_x_str": svg_x_str,
        "svg_sigma_y_str": svg_y_str,
        "svg_sigma_x": svg_x,
        "svg_sigma_y": svg_y,
        "svg_sigma_fill": svg_sigma_fill,
        "svg_tube_w": svg_tube_w,
        "svg_ring_r": svg_ring_r,
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    """Run all algebraic, geometric, and solver-parity checks for Folio M.11."""
    failures: list[str] = []

    c70 = evaluate_zero_density_exact(Fraction(7, 10), planted_defect=planted_defect)
    if c70["e_ingham"] != Fraction(9, 13) or c70["e_gm"] != Fraction(9, 13):
        failures.append(
            f"sigma=7/10 crossover failed: Ingham={c70['e_ingham']}, GM={c70['e_gm']} (expected 9/13)"
        )
    if not (c70["e_gm"] < c70["e_huxley"] and c70["e_huxley"] == Fraction(18, 25)):
        failures.append(f"sigma=7/10 Huxley separation failed: GM={c70['e_gm']} vs Huxley={c70['e_huxley']}")

    c75 = evaluate_zero_density_exact(Fraction(3, 4), planted_defect=planted_defect)
    if c75["e_ingham"] != Fraction(3, 5) or c75["e_huxley"] != Fraction(3, 5):
        failures.append(f"sigma=3/4 Ingham-Huxley pinch failed: {c75['e_ingham']} vs {c75['e_huxley']}")
    if c75["e_gm"] != Fraction(15, 26) or not (c75["e_gm"] < c75["e_ingham"]):
        failures.append(f"sigma=3/4 Guth-Maynard improvement failed: GM={c75['e_gm']} vs {c75['e_ingham']}")

    max_eff_slope = Fraction(0, 1)
    for sc in range(50, 100):
        row = evaluate_zero_density_exact(Fraction(sc, 100), planted_defect=planted_defect)
        if row["ingham_d2"] >= 0:
            failures.append(f"Ingham concavity violated at sigma={sc}/100: d2={row['ingham_d2']}")
        if row["effective_slope"] > max_eff_slope:
            max_eff_slope = row["effective_slope"]
        if sc < 70 and not (row["e_ingham"] < row["e_gm"]):
            failures.append(f"Expected Ingham < GM below 7/10 at sigma={sc}/100")
        if sc > 70 and not (row["e_gm"] < row["e_ingham"]):
            failures.append(f"Expected GM < Ingham above 7/10 at sigma={sc}/100")

    if max_eff_slope != GM_SLOPE:
        failures.append(f"Global envelope slope {max_eff_slope} != 30/13")
    short_exp = Fraction(1, 1) - Fraction(1, 1) / max_eff_slope
    if short_exp != Fraction(17, 30):
        failures.append(f"Short-interval prime exponent {short_exp} != 17/30")

    domains = evaluate_2d_needle_domains(n_angles=360, planted_defect=planted_defect)
    if domains["max_unit_length_error"] > 1e-12:
        failures.append(f"2D needle unit-length drift {domains['max_unit_length_error']:.3e}")
    if domains["max_triangle_halfplane_excess"] > 1e-12:
        failures.append(
            f"Equilateral triangle needle protrusion {domains['max_triangle_halfplane_excess']:.6f} > 0"
        )
    if domains["max_deltoid_boundary_error"] > 1e-12:
        failures.append(f"Steiner deltoid boundary drift {domains['max_deltoid_boundary_error']:.3e}")
    if not (
        math.isclose(domains["disk_area"], 0.25 * math.pi, rel_tol=0.0, abs_tol=1e-12)
        and math.isclose(domains["equilateral_triangle_area"], 1.0 / math.sqrt(3.0), rel_tol=0.0, abs_tol=1e-12)
        and math.isclose(domains["deltoid_area"], 0.125 * math.pi, rel_tol=0.0, abs_tol=1e-12)
        and (domains["deltoid_area"] < domains["equilateral_triangle_area"] < domains["disk_area"])
    ):
        failures.append("2D Kakeya domain area values or hierarchy violated")

    perron = evaluate_perron_tree_area_bound(stages_m=8, alpha=0.85, planted_defect=planted_defect)
    if perron["area_ratio_upper_bound"] >= 0.45:
        failures.append(
            f"Perron 8-stage sprouting area ratio {perron['area_ratio_upper_bound']:.4f} did not contract below 0.45"
        )

    t020 = evaluate_3d_tube_scaling(20)
    t100 = evaluate_3d_tube_scaling(100)
    t005 = evaluate_3d_tube_scaling(5)
    if (t100["dir_scale"], t020["dir_scale"], t005["dir_scale"]) != (100, 2500, 40000):
        failures.append(
            f"Direction scale mismatch: {(t100['dir_scale'], t020['dir_scale'], t005['dir_scale'])}"
        )

    def_state = evaluate_m11_state(DEFAULT_DELTA, DEFAULT_SIGMA, strict=True, planted_defect=planted_defect)
    cross_state = evaluate_m11_state(DEFAULT_DELTA, 0.70, strict=True, planted_defect=planted_defect)
    sub70_state = evaluate_m11_state(DEFAULT_DELTA, 0.65, strict=True, planted_defect=planted_defect)
    tie_072 = evaluate_m11_state(0.100, 0.72, strict=True, planted_defect=planted_defect)
    w_hi = evaluate_m11_state(0.100, 0.52, strict=True, planted_defect=planted_defect)
    w_lo = evaluate_m11_state(0.005, 0.98, strict=True, planted_defect=planted_defect)
    if "Ingham 0.6563" not in tie_072["readouts"][1]:
        failures.append(f"Half-up tie at sigma=0.72 failed: {tie_072['readouts'][1]}")
    exp_def_en = (
        "δ = 0.020: ⌊1/δ²⌋ = 2,500 dirs · 2D slab πδ = 0.0628 · dim_H = 3 (preprint)",
        "σ = 0.75: GM 0.5769 · Ingham 0.6000 · Huxley 0.6000 (GM < Ingham)",
        "Fixed Text · length x^(17/30+o(1)), 17/30 ≈ 0.5667 (Guth–Maynard abstract)",
        "Fixed Text · Not listed in anthropics/formal-math README (read 2026-11-14)",
    )
    exp_def_es = (
        "δ = 0.020: ⌊1/δ²⌋ = 2,500 dirs · placa 2D πδ = 0.0628 · dim_H = 3 (preprint)",
        "σ = 0.75: GM 0.5769 · Ingham 0.6000 · Huxley 0.6000 (GM < Ingham)",
        "Texto fijo · longitud x^(17/30+o(1)), 17/30 ≈ 0.5667 (resumen de Guth–Maynard)",
        "Texto fijo · No listado en el README de anthropics/formal-math (leído 2026-11-14)",
    )
    if def_state["readouts"] != exp_def_en or def_state["readouts_es"] != exp_def_es:
        failures.append(f"Default M.11 readouts mismatch: {def_state['readouts']}")
    if _js_fixed(def_state["slab_vol"], 4) != "0.0628":
        failures.append(f"Default slab_vol mismatch: {def_state['slab_vol']}")
    if cross_state["readouts"][1] != "σ = 0.70: GM 0.6923 · Ingham 0.6923 · Huxley 0.7200 (Ingham = GM)":
        failures.append(f"Crossover sigma=0.70 readout mismatch: {cross_state['readouts'][1]}")
    if (
        "100 dirs · 2D slab πδ = 0.3142" not in w_hi["readouts"][0]
        or w_hi["readouts"][1] != "σ = 0.52: GM 1.1077 · Ingham 0.9730 · Huxley 1.1520 (Ingham < GM)"
        or "40,000 dirs · 2D slab πδ = 0.0157" not in w_lo["readouts"][0]
        or w_lo["readouts"][1] != "σ = 0.98: GM 0.0462 · Ingham 0.0588 · Huxley 0.0480 (GM < Ingham)"
    ):
        failures.append("Walkthrough endpoint readouts mismatch")
    if (
        def_state["svg_tube_w"] != "1.66"
        or def_state["svg_ring_r"] != "10.4"
        or def_state["svg_sigma_x_str"] != "506.0"
        or def_state["svg_sigma_y_str"] != "108.3"
        or def_state["svg_sigma_fill"] != "var(--tp-verdigris)"
        or sub70_state["svg_sigma_fill"] != "var(--tp-prussian)"
    ):
        failures.append("Default SVG attribute state mismatch in evaluate_m11_state")

    status = "FAIL" if failures else "PASS"
    return {
        "status": status,
        "folio_id": "M.11",
        "slug": "m11",
        "planted_defect": planted_defect,
        "default_state": {
            "delta": def_state["delta"],
            "sigma": def_state["sigma"],
            "dir_scale": def_state["dir_scale"],
            "slab_vol": round(def_state["slab_vol"], 6),
            "e_gm": round(def_state["e_gm"], 6),
            "e_ingham": round(def_state["e_ingham"], 6),
            "e_huxley": round(def_state["e_huxley"], 6),
            "short_interval_exponent": round(float(SHORT_INTERVAL_EXPONENT), 6),
            "readouts": list(def_state["readouts"]),
        },
        "crossover_070": {
            "sigma": 0.70,
            "e_gm": round(cross_state["e_gm"], 6),
            "e_ingham": round(cross_state["e_ingham"], 6),
            "e_huxley": round(cross_state["e_huxley"], 6),
            "exact_fraction": f"{c70['e_gm'].numerator}/{c70['e_gm'].denominator}",
        },
        "kakeya_2d_domains": {
            "disk_area": round(domains["disk_area"], 6),
            "equilateral_triangle_area": round(domains["equilateral_triangle_area"], 6),
            "deltoid_area": round(domains["deltoid_area"], 6),
            "max_triangle_halfplane_excess": round(domains["max_triangle_halfplane_excess"], 12),
            "max_deltoid_boundary_error": round(domains["max_deltoid_boundary_error"], 12),
            "perron_8stage_area_ratio": round(perron["area_ratio_upper_bound"], 6),
        },
        "failures": failures,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Folio M.11 Kakeya scaling and zero-density bounds.")
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Plant slope and Chebyshev-trajectory defects and verify deterministic FAIL.",
    )
    args = parser.parse_args(argv)
    report = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
