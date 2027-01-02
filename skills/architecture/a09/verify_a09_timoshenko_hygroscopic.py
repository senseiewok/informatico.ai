#!/usr/bin/env python3
"""Offline stdlib verifier for Folio A.09: Timoshenko hygroscopic wood bilayer curvature.

Checks:
1. Exact rational (fractions.Fraction) Timoshenko (1925, DOI 10.1364/JOSA.11.000233)
   strip-curvature algebra at the folio's assumed beech parameters (alpha_T = 0.0032/%MC,
   alpha_L = 0.00012/%MC, Delta_MC = 6.0%, h = 6.0 mm, m = h_1/h_2 = 2, n = E_1/E_2 = 10.6):
   differential misfit strain Delta_epsilon = 231/12500 = 0.01848, geometry factor
   f(2, 53/5) = 3180/6881 = 0.462142..., unrounded curvature kappa = 6996/4915 =
   1.423398 m^-1 (1.42 m^-1 rounded), and equal-ply limit f(1, 1) = 3/2 -> kappa =
   231/50 = 4.62 m^-1 exact.
2. Exact Sum-of-Squares rational identity proving Sidenote A.09-A (peak curvature per
   unit thickness at fixed modulus ratio n occurs iff E_1 * h_1^2 == E_2 * h_2^2):
   (1 + m*n)*(m^2 + 1/(m*n)) - (1 + m)^2 == (m^2 * n - 1)^2 / (m*n) >= 0, so
   f(m, n) <= 3/2 for all m, n > 0 with strict equality iff m^2 * n == 1.
3. Independent 2x2 Euler-Bernoulli ABD composite laminate force-and-moment equilibrium
   solve over active ply z in [-h_2, 0] and passive restraint ply z in [0, h_1] with
   zero shared Timoshenko formula, confirming exact rational equality with kappa(m, n),
   plus inverse-thickness curvature (1/h) vs cubic bending-stiffness (h^3) scaling and
   parabolic (128.6 mm unrounded / 128.2 mm slider) vs circular-arc (124.7 mm / 124.4 mm)
   tip kinematics at L = 425 mm.
4. Browser Deep Lab (solvers.mjs) bilingual EN/ES-MX readout & SVG parity, Layer 1
   playground (playgrounds-architecture.mjs) Timoshenko desorption curvature parity,
   and -O-safe --planted-defect falsification traveling through the core geometry factor.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
import json
import math
from typing import Any

ALPHA_T_EXACT = Fraction(32, 10000)       # 0.0032 per %MC (assumed tangential beech swelling)
ALPHA_L_EXACT = Fraction(12, 100000)      # 0.00012 per %MC (assumed longitudinal beech swelling)
DELTA_MC_REF_EXACT = Fraction(6, 1)       # +6.0 %MC
H_REF_M_EXACT = Fraction(6, 1000)         # 6.0 mm = 0.006 m
M_REF_EXACT = Fraction(2, 1)              # h_1 / h_2 = 2
N_REF_EXACT = Fraction(53, 5)             # E_1 / E_2 = 10.6
L_CANTILEVER_M = 0.425                    # 425 mm

SLIDER_KAPPA_REF = 1.42
SLIDER_VENT_REF_PCT = 64.5
SLIDER_TIP_CAP_MM = 240.0
SLIDER_LOW_STROKE_THRESHOLD = 0.45
DMC_MIN_PCT = 1.0
DMC_MAX_PCT = 12.0
H_MIN_MM = 3.0
H_MAX_MM = 14.0
FSP_MAX_MC_PCT = 28.0

PG_RH_MIN = 25.0
PG_RH_MAX = 95.0
PG_MC_DRY_PCT = 6.0
PG_MC_CLOSE_PCT = 13.0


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


def _require_positive_fraction(value: Fraction, name: str) -> Fraction:
    if not isinstance(value, Fraction):
        raise ValueError(f"{name} must be a Fraction, got {value!r}")
    if value <= 0:
        raise ValueError(f"{name} must be strictly positive (> 0), got {value}")
    return value


def _js_to_fixed(val: float, digits: int) -> str:
    """Match V8 Number.prototype.toFixed(digits) half-away-from-zero rounding for non-negative finite floats."""
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def _js_round(val: float) -> int:
    """Match JavaScript Math.round(x) (ties toward +infinity, Sterbenz-safe near 0.5)."""
    x = _require_finite_real(val, "val")
    if x >= 0.0:
        f = math.floor(x)
        return int(f + 1.0) if (x - f) >= 0.5 else int(f)
    c = math.ceil(x)
    return int(c) if (c - x) <= 0.5 else int(c - 1.0)


def timoshenko_geometry_factor_exact(
    m_ratio: Fraction = M_REF_EXACT,
    n_ratio: Fraction = N_REF_EXACT,
    *,
    planted_defect: bool = False,
) -> Fraction:
    """Exact rational Timoshenko (1925) strip factor f(m, n)."""
    m = _require_positive_fraction(m_ratio, "m_ratio")
    n = _require_positive_fraction(n_ratio, "n_ratio")
    one_plus_m_sq = (Fraction(1, 1) + m) ** 2
    numerator = Fraction(6, 1) * one_plus_m_sq
    # Planted defect: omitting the cross-ply stiffness coupling term (1 + m*n)*(m^2 + 1/(m*n)).
    coupling = Fraction(0, 1) if planted_defect else (Fraction(1, 1) + m * n) * (m * m + Fraction(1, 1) / (m * n))
    denominator = Fraction(3, 1) * one_plus_m_sq + coupling
    return numerator / denominator


def timoshenko_sos_excess_exact(m_ratio: Fraction, n_ratio: Fraction) -> dict[str, Fraction]:
    """Check (1 + mn)(m^2 + 1/(mn)) - (1 + m)^2 == (m^2 n - 1)^2 / (mn) >= 0."""
    m = _require_positive_fraction(m_ratio, "m_ratio")
    n = _require_positive_fraction(n_ratio, "n_ratio")
    lhs = (Fraction(1, 1) + m * n) * (m * m + Fraction(1, 1) / (m * n)) - (Fraction(1, 1) + m) ** 2
    rhs = ((m * m * n - Fraction(1, 1)) ** 2) / (m * n)
    return {"lhs": lhs, "rhs": rhs, "diff": lhs - rhs}


def solve_abd_bilayer_equilibrium_exact(
    delta_mc_pct: Fraction = DELTA_MC_REF_EXACT,
    total_h_m: Fraction = H_REF_M_EXACT,
    m_ratio: Fraction = M_REF_EXACT,
    n_ratio: Fraction = N_REF_EXACT,
    alpha_t: Fraction = ALPHA_T_EXACT,
    alpha_l: Fraction = ALPHA_L_EXACT,
    e2_pa: Fraction = Fraction(1_000_000_000, 1),
) -> dict[str, Fraction]:
    """Independent 2x2 Euler-Bernoulli composite laminate solve over z in [-h_2, 0] and [0, h_1].

    Plane-sections total strain is eps(z) = eps_0 - kappa * z (positive kappa bends toward
    passive restraint ply z > 0 when active ply z < 0 swells more, eps_free_2 > eps_free_1).
    """
    dmc = _require_positive_fraction(delta_mc_pct, "delta_mc_pct")
    fsp_frac = Fraction(int(FSP_MAX_MC_PCT), 1)
    if dmc > fsp_frac:
        raise ValueError(f"delta_mc_pct must not exceed fiber saturation ({int(FSP_MAX_MC_PCT)}%), got {dmc}")
    h_tot = _require_positive_fraction(total_h_m, "total_h_m")
    m = _require_positive_fraction(m_ratio, "m_ratio")
    n = _require_positive_fraction(n_ratio, "n_ratio")
    e2 = _require_positive_fraction(e2_pa, "e2_pa")
    if not isinstance(alpha_t, Fraction) or not isinstance(alpha_l, Fraction) or alpha_t <= alpha_l:
        raise ValueError("alpha_t and alpha_l must be Fractions with alpha_t > alpha_l")

    h2 = h_tot / (Fraction(1, 1) + m)
    h1 = m * h2
    e1 = n * e2
    eps1 = alpha_l * dmc
    eps2 = alpha_t * dmc

    # Integrate sigma(z) = E_i * (eps_0 - kappa * z - eps_i) over [-h_2, 0] and [0, h_1]:
    a11 = e1 * h1 + e2 * h2
    b11 = Fraction(1, 2) * (e1 * h1 * h1 - e2 * h2 * h2)
    d11 = Fraction(1, 3) * (e1 * (h1 ** 3) + e2 * (h2 ** 3))
    n_hygro = e1 * h1 * eps1 + e2 * h2 * eps2
    m_hygro = Fraction(1, 2) * (e1 * h1 * h1 * eps1 - e2 * h2 * h2 * eps2)

    # Solve [a11, -b11; b11, -d11] [eps_0; kappa] = [n_hygro; m_hygro] -> [a11, b11; b11, d11] [eps_0; -kappa]
    det = a11 * d11 - b11 * b11
    if det <= 0:
        raise ValueError("ABD stiffness matrix determinant must be positive")
    eps0 = (n_hygro * d11 - m_hygro * b11) / det
    neg_kappa = (a11 * m_hygro - b11 * n_hygro) / det
    kappa = -neg_kappa

    # Interfacial axial stresses at z = 0+ (ply 1) and z = 0- (ply 2)
    sigma_z0_ply1 = e1 * (eps0 - eps1)
    sigma_z0_ply2 = e2 * (eps0 - eps2)
    return {
        "eps0": eps0,
        "kappa_m_inv": kappa,
        "a11": a11,
        "b11": b11,
        "d11": d11,
        "interface_stress_jump_pa": sigma_z0_ply1 - sigma_z0_ply2,
    }


def evaluate_timoshenko_bilayer_physical(
    delta_mc_pct: float = 6.0,
    total_thickness_h_mm: float = 6.0,
    m_ratio: float = 2.0,
    n_ratio: float = 10.6,
    alpha_t_per_mc: float = 0.0032,
    alpha_l_per_mc: float = 0.00012,
    cantilever_length_m: float = L_CANTILEVER_M,
    *,
    planted_defect: bool = False,
) -> dict[str, float]:
    """Floating-point Timoshenko bilayer curvature and parabolic vs circular-arc tip deflection."""
    dmc = _require_positive(delta_mc_pct, "delta_mc_pct")
    if dmc > FSP_MAX_MC_PCT:
        raise ValueError(f"delta_mc_pct must lie in (0, {FSP_MAX_MC_PCT}], got {dmc}")
    h_mm = _require_positive(total_thickness_h_mm, "total_thickness_h_mm")
    m = _require_positive(m_ratio, "m_ratio")
    n = _require_positive(n_ratio, "n_ratio")
    at = _require_positive(alpha_t_per_mc, "alpha_t_per_mc")
    al = _require_finite_real(alpha_l_per_mc, "alpha_l_per_mc")
    if al < 0.0 or at <= al:
        raise ValueError(f"require 0 <= alpha_l < alpha_t, got alpha_l={al}, alpha_t={at}")
    length_m = _require_positive(cantilever_length_m, "cantilever_length_m")

    delta_eps = (at - al) * dmc
    one_plus_m_sq = (1.0 + m) ** 2
    coupling = 0.0 if planted_defect else (1.0 + m * n) * (m * m + 1.0 / (m * n))
    geom_f = (6.0 * one_plus_m_sq) / (3.0 * one_plus_m_sq + coupling)
    h_m = h_mm / 1000.0
    kappa = (geom_f * delta_eps) / h_m
    tip_parabolic_mm = 0.5 * kappa * (length_m ** 2) * 1000.0
    tip_arc_mm = ((1.0 - math.cos(kappa * length_m)) / kappa) * 1000.0
    return {
        "delta_eps": delta_eps,
        "geometry_factor_f": geom_f,
        "kappa_unrounded_m_inv": kappa,
        "kappa_rounded_2dp": float(_js_to_fixed(kappa, 2)),
        "radius_unrounded_m": 1.0 / kappa,
        "tip_parabolic_unrounded_mm": tip_parabolic_mm,
        "tip_parabolic_1dp_mm": float(_js_to_fixed(tip_parabolic_mm, 1)),
        "tip_arc_unrounded_mm": tip_arc_mm,
        "tip_arc_1dp_mm": float(_js_to_fixed(tip_arc_mm, 1)),
    }


def evaluate_a09_browser_slider(
    delta_mc_pct: float = 6.0,
    total_thickness_h_mm: float = 6.0,
    *,
    strict: bool = False,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Mirror src/modules/solvers.mjs a09 Deep Lab bilingual readouts and SVG geometry."""
    if strict:
        dmc = _require_finite_real(delta_mc_pct, "delta_mc_pct")
        h_mm = _require_finite_real(total_thickness_h_mm, "total_thickness_h_mm")
        if not (DMC_MIN_PCT <= dmc <= DMC_MAX_PCT):
            raise ValueError(f"delta_mc_pct must lie in [{DMC_MIN_PCT}, {DMC_MAX_PCT}], got {dmc}")
        if not (H_MIN_MM <= h_mm <= H_MAX_MM):
            raise ValueError(f"total_thickness_h_mm must lie in [{H_MIN_MM}, {H_MAX_MM}], got {h_mm}")
    else:
        raw_dmc = float(delta_mc_pct) if isinstance(delta_mc_pct, (int, float)) and not isinstance(delta_mc_pct, bool) else math.nan
        raw_h = float(total_thickness_h_mm) if isinstance(total_thickness_h_mm, (int, float)) and not isinstance(total_thickness_h_mm, bool) else math.nan
        dmc = min(DMC_MAX_PCT, max(DMC_MIN_PCT, raw_dmc)) if math.isfinite(raw_dmc) else 6.0
        h_mm = min(H_MAX_MM, max(H_MIN_MM, raw_h)) if math.isfinite(raw_h) else 6.0

    base_k = 6.16 if planted_defect else SLIDER_KAPPA_REF
    kappa = base_k * (dmc / 6.0) * (6.0 / h_mm)
    radius_m = 1.0 / max(0.1, kappa)
    tip_mm = min(SLIDER_TIP_CAP_MM, 0.5 * kappa * L_CANTILEVER_M * L_CANTILEVER_M * 1000.0)
    vent_pct = min(92.0, max(12.0, SLIDER_VENT_REF_PCT * (kappa / SLIDER_KAPPA_REF)))
    high_stroke = kappa >= SLIDER_LOW_STROKE_THRESHOLD

    dmc_str = _js_to_fixed(dmc, 1)
    h_str = _js_to_fixed(h_mm, 1)
    kappa_str = _js_to_fixed(kappa, 2)
    rad_str = _js_to_fixed(radius_m, 2)
    tip_str = _js_to_fixed(tip_mm, 1)
    vent_str = _js_to_fixed(vent_pct, 1)

    u_tip = min(1.0, max(0.0, tip_mm / SLIDER_TIP_CAP_MM))
    inner_ctrl_y = int(math.floor(142.0 - 13.0 * u_tip + 0.5))
    inner_tip_x = int(math.floor(295.0 - 28.0 * u_tip + 0.5))
    inner_tip_y = int(math.floor(142.0 - 110.0 * u_tip + 0.5))
    # Under +Delta_MC > 0, active tangential ply 2 swells on the lower convex outer arc while passive ply 1 restrains the upper concave inner arc.
    passive_d = f"M 65 142 Q 185 {inner_ctrl_y} {inner_tip_x} {inner_tip_y}"
    active_d = f"M 65 148 Q 188 {inner_ctrl_y + 6} {inner_tip_x + 4} {inner_tip_y + 5}"

    k_norm = min(1.0, max(0.0, kappa / 2.84))
    dot_cx = _js_to_fixed(380.0 + 245.0 * k_norm, 1)
    dot_cy = _js_to_fixed(172.0 - 116.0 * k_norm, 1)
    dot_fill = "var(--tp-minium)" if high_stroke else "var(--tp-sienna)"

    r0 = f"{kappa_str} m⁻¹ (R = {rad_str} m)"
    readouts_en = (
        r0,
        f"{tip_str} mm (at L = 425 mm)",
        f"{vent_str}% Free Area (Illustrative)",
        "ACTUATION WITHOUT MOTORS (MODEL)" if high_stroke else "LOW HYGROSCOPIC STROKE (MODEL)",
    )
    readouts_es = (
        r0,
        f"{tip_str} mm (con L = 425 mm)",
        f"{vent_str}% área libre (ilustrativo)",
        "ACTUACIÓN SIN MOTORES (MODELO)" if high_stroke else "CARRERA HIGROSCÓPICA BAJA (MODELO)",
    )

    return {
        "dmc_pct": dmc,
        "h_mm": h_mm,
        "kappa_m_inv": kappa,
        "tip_mm": tip_mm,
        "vent_pct": vent_pct,
        "high_stroke": high_stroke,
        "rise_label": f"{dmc_str}%",
        "load_label": f"{h_str} mm",
        "inline_text": f"ΔMC = +{dmc_str}%",
        "aria_valuetext_en": f"Wood moisture content shift equals +{dmc_str} percent",
        "aria_valuetext_es": f"Cambio en el contenido de humedad de la madera igual a +{dmc_str} por ciento",
        "readouts": readouts_en,
        "readouts_es": readouts_es,
        "data_alert": "false" if high_stroke else "true",
        "svg_active_d": active_d,
        "svg_passive_d": passive_d,
        "svg_dot_cx": dot_cx,
        "svg_dot_cy": dot_cy,
        "svg_dot_fill": dot_fill,
        "svg_curv_text_en": f"Model: κ = {kappa_str} m⁻¹ · δ_tip = {tip_str} mm",
        "svg_curv_text_es": f"Modelo: κ = {kappa_str} m⁻¹ · δ_tip = {tip_str} mm",
        "svg_vent_text_en": f"Vent: {vent_str}% (illus.) · Not a Design Method",
        "svg_vent_text_es": f"Vent.: {vent_str}% (ilustr.) · No es método de diseño",
    }


def evaluate_a09_playground(
    rh_pct: float = 30.0,
    *,
    planted_defect: bool = False,
) -> dict[str, float]:
    """Mirror src/modules/playgrounds-architecture.mjs a09 computeBilayer(rh)."""
    rh_val = _require_finite_real(rh_pct, "rh_pct")
    rh = min(PG_RH_MAX, max(PG_RH_MIN, rh_val))
    wet_frac = (rh - PG_RH_MIN) / (PG_RH_MAX - PG_RH_MIN)
    mc_pct = PG_MC_DRY_PCT + (PG_MC_CLOSE_PCT - PG_MC_DRY_PCT) * wet_frac
    dmc_desorp = max(0.0, PG_MC_CLOSE_PCT - mc_pct)
    geom_f = 2.0 if planted_defect else (3180.0 / 6881.0)
    kappa = (geom_f * (0.0032 - 0.00012) * dmc_desorp) / 0.006
    open_deg = 5.0 + 57.0 * (1.0 - wet_frac)
    return {
        "rh_pct": rh,
        "wet_frac": wet_frac,
        "mc_pct": mc_pct,
        "dmc_desorp_pct": dmc_desorp,
        "kappa_m_inv": kappa,
        "kappa_2dp": float(_js_to_fixed(kappa, 2)),
        "open_deg": open_deg,
        "open_deg_int": float(_js_round(open_deg)),
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    errs: list[str] = []

    # 1. Exact rational Timoshenko geometry factor and curvature
    f_ref = timoshenko_geometry_factor_exact(M_REF_EXACT, N_REF_EXACT, planted_defect=planted_defect)
    if f_ref != Fraction(3180, 6881):
        errs.append(f"exact geometry factor f(2, 10.6) mismatch: got {f_ref}, expected 3180/6881")

    f_eq = timoshenko_geometry_factor_exact(Fraction(1, 1), Fraction(1, 1), planted_defect=planted_defect)
    if f_eq != Fraction(3, 2):
        errs.append(f"equal-ply geometry factor f(1, 1) mismatch: got {f_eq}, expected 3/2")

    delta_eps_exact = (ALPHA_T_EXACT - ALPHA_L_EXACT) * DELTA_MC_REF_EXACT
    if delta_eps_exact != Fraction(231, 12500):
        errs.append(f"exact misfit strain mismatch: got {delta_eps_exact}, expected 231/12500")

    kappa_exact = (f_ref * delta_eps_exact) / H_REF_M_EXACT
    if kappa_exact != Fraction(6996, 4915):
        errs.append(f"exact baseline curvature mismatch: got {kappa_exact}, expected 6996/4915")

    kappa_eq_exact = (f_eq * delta_eps_exact) / H_REF_M_EXACT
    if kappa_eq_exact != Fraction(231, 50):
        errs.append(f"equal-ply curvature mismatch: got {kappa_eq_exact}, expected 231/50 (4.62 m^-1)")

    # 2. Sum-of-Squares stationary-point theorem (Sidenote A.09-A: E_1 h_1^2 == E_2 h_2^2)
    for m_q in (Fraction(1, 3), Fraction(1, 2), Fraction(1, 1), Fraction(2, 1), Fraction(7, 3)):
        for n_q in (Fraction(1, 4), Fraction(1, 1), Fraction(9, 4), Fraction(53, 5), Fraction(16, 1)):
            sos = timoshenko_sos_excess_exact(m_q, n_q)
            if sos["diff"] != 0 or sos["lhs"] < 0:
                errs.append(f"SOS identity failed at m={m_q}, n={n_q}: {sos}")
            fq = timoshenko_geometry_factor_exact(m_q, n_q, planted_defect=planted_defect)
            if fq > Fraction(3, 2):
                errs.append(f"geometry factor exceeded universal 3/2 ceiling at m={m_q}, n={n_q}: {fq}")
            if (m_q * m_q * n_q == 1) != (fq == Fraction(3, 2)):
                errs.append(f"stationary equality condition m^2*n==1 violated at m={m_q}, n={n_q}: f={fq}")

    # 3. Independent 2x2 Euler-Bernoulli ABD composite laminate solve
    abd_ref = solve_abd_bilayer_equilibrium_exact()
    if abd_ref["kappa_m_inv"] != kappa_exact:
        errs.append(
            f"ABD composite equilibrium diverged from Timoshenko curvature: "
            f"ABD={abd_ref['kappa_m_inv']} vs Timoshenko={kappa_exact}"
        )
    if abd_ref["interface_stress_jump_pa"] <= 0:
        errs.append("interfacial axial stress jump at z=0 failed positivity under active swelling")

    abd_2h = solve_abd_bilayer_equilibrium_exact(total_h_m=Fraction(12, 1000))
    if abd_ref["kappa_m_inv"] != 2 * abd_2h["kappa_m_inv"]:
        errs.append("curvature failed exact 1/h inverse thickness scaling")
    if abd_2h["d11"] != 8 * abd_ref["d11"]:
        errs.append("composite bending stiffness D_11 failed exact h^3 cubic thickness scaling")

    # 4. Physical float kinematics, browser Deep Lab slider, and Layer 1 playground parity
    phys = evaluate_timoshenko_bilayer_physical(planted_defect=planted_defect)
    if _js_to_fixed(phys["geometry_factor_f"], 4) != "0.4621":
        errs.append(f"4-dp geometry factor mismatch: {_js_to_fixed(phys['geometry_factor_f'], 4)}")
    if _js_to_fixed(phys["kappa_unrounded_m_inv"], 4) != "1.4234" or phys["kappa_rounded_2dp"] != 1.42:
        errs.append(f"unrounded/2-dp curvature mismatch: {phys['kappa_unrounded_m_inv']:.6f}")
    if phys["tip_parabolic_1dp_mm"] != 128.6 or phys["tip_arc_1dp_mm"] != 124.7:
        errs.append(f"unrounded tip deflection mismatch: {phys}")

    slider_arc_mm = ((1.0 - math.cos(SLIDER_KAPPA_REF * L_CANTILEVER_M)) / SLIDER_KAPPA_REF) * 1000.0
    if _js_to_fixed(slider_arc_mm, 1) != "124.4":
        errs.append(f"slider circular-arc tip mismatch: {_js_to_fixed(slider_arc_mm, 1)} mm")

    b_def = evaluate_a09_browser_slider(6.0, 6.0, strict=True, planted_defect=planted_defect)
    if b_def["readouts"] != (
        "1.42 m⁻¹ (R = 0.70 m)",
        "128.2 mm (at L = 425 mm)",
        "64.5% Free Area (Illustrative)",
        "ACTUATION WITHOUT MOTORS (MODEL)",
    ):
        errs.append(f"browser Deep Lab EN baseline readout mismatch: {b_def['readouts']}")
    if b_def["readouts_es"] != (
        "1.42 m⁻¹ (R = 0.70 m)",
        "128.2 mm (con L = 425 mm)",
        "64.5% área libre (ilustrativo)",
        "ACTUACIÓN SIN MOTORES (MODELO)",
    ):
        errs.append(f"browser Deep Lab ES-MX baseline readout mismatch: {b_def['readouts_es']}")

    b_cap = evaluate_a09_browser_slider(12.0, 6.0, strict=True, planted_defect=planted_defect)
    b_min = evaluate_a09_browser_slider(1.0, 14.0, strict=True, planted_defect=planted_defect)
    b_low = evaluate_a09_browser_slider(3.0, 9.5, strict=True, planted_defect=planted_defect)
    if b_cap["tip_mm"] != 240.0 or b_cap["vent_pct"] != 92.0:
        errs.append(f"upper 240 mm / 92% clamp failed: {b_cap}")
    if b_min["vent_pct"] != 12.0:
        errs.append(f"lower 12.0% vent clamp failed: {b_min}")
    if b_low["high_stroke"] or b_low["data_alert"] != "true":
        errs.append(f"low-stroke 0.45 m^-1 threshold failed at (3.0%, 9.5 mm): {b_low}")

    pg_dry = evaluate_a09_playground(30.0, planted_defect=planted_defect)
    pg_ref35 = evaluate_a09_playground(35.0, planted_defect=planted_defect)
    pg_rain = evaluate_a09_playground(92.0, planted_defect=planted_defect)
    if pg_dry["kappa_2dp"] != 1.54 or pg_dry["open_deg_int"] != 58.0:
        errs.append(f"playground 30% RH preset mismatch: {pg_dry}")
    if pg_ref35["kappa_2dp"] != 1.42:
        errs.append(f"playground 35% RH reference curvature mismatch: {pg_ref35}")
    if pg_rain["kappa_2dp"] != 0.07 or pg_rain["open_deg_int"] != 7.0:
        errs.append(f"playground 92% RH preset mismatch: {pg_rain}")
    if not (pg_dry["kappa_m_inv"] > pg_ref35["kappa_m_inv"] > pg_rain["kappa_m_inv"] > 0.0):
        errs.append(f"playground desorption curvature monotonicity failed: dry={pg_dry}, rain={pg_rain}")

    return {
        "status": "PASS" if not errs else "FAIL",
        "folio_id": "A.09",
        "model_scope": "explanatory_timoshenko_wood_bilayer_model_not_for_design",
        "default_summary": {
            "delta_mc_pct": 6.0,
            "total_thickness_h_mm": 6.0,
            "m_ratio": 2.0,
            "n_ratio": 10.6,
            "cantilever_length_mm": 425.0,
            "delta_eps": round(float(delta_eps_exact), 5),
            "geometry_factor_exact_fraction": f"{f_ref.numerator}/{f_ref.denominator}",
            "geometry_factor_f": round(phys["geometry_factor_f"], 6),
            "kappa_exact_fraction": f"{kappa_exact.numerator}/{kappa_exact.denominator}",
            "kappa_unrounded_m_inv": round(phys["kappa_unrounded_m_inv"], 6),
            "kappa_slider_m_inv": round(b_def["kappa_m_inv"], 4),
            "equal_ply_kappa_m_inv": round(float(kappa_eq_exact), 2),
            "tip_unrounded_parabolic_mm": round(phys["tip_parabolic_unrounded_mm"], 4),
            "tip_unrounded_arc_mm": round(phys["tip_arc_unrounded_mm"], 4),
            "tip_slider_mm": round(b_def["tip_mm"], 4),
            "vent_free_area_pct": round(b_def["vent_pct"], 1),
            "playground_dry_30rh_kappa_m_inv": round(pg_dry["kappa_m_inv"], 4),
            "playground_rain_92rh_kappa_m_inv": round(pg_rain["kappa_m_inv"], 4),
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
