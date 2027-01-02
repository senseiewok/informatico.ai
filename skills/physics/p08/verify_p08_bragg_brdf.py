#!/usr/bin/env python3
"""Offline stdlib verifier for Folio P.08: Bragg-Snell thin-film interference,
gonioapparent blue-shift color flop, soap-film half-wave phase contrast, and
Cook-Torrance / Trowbridge-Reitz (GGX) microfacet BRDF identities.

Checks:
1. Second-order simplified Bragg-Snell thin-film model (n_f = 2.45, m = 2) for planar
   parallel air (n_0 = 1.00) -> clearcoat (n_c = 1.50) -> TiO2 (n_f = 2.45) layers:
   - Delta_OPD(theta_i, d) = 2 * d * sqrt(n_f^2 - sin^2(theta_i)) matches Snell's law
     2 * n_f * d * cos(asin(sin(theta_i) / n_f)) across 0..75 deg (invariant to the
     planar intermediate clearcoat layer by n_0 * sin(theta_i) = n_c * sin(theta_c)).
   - Reference values at d = 240 nm, theta_i = 28 deg: lambda_peak(0 deg) = 588.0 nm,
     lambda_peak(28 deg) = 577.1038 nm, Delta_lambda(28 deg) = -10.8962 nm (-> -10.9 nm),
     Delta_lambda(65 deg) = -41.7110 nm (-> -41.7 nm, "about -42 nm"), +15 nm thickness
     drift +36.75 nm (-> ~37 nm), and Experiment 2 endpoints 392.0 nm (d = 160 nm) and
     759.5 nm (-> 760 nm, d = 310 nm).
   - Strict blue-shift monotonicity d(lambda_peak)/d(theta_i) < 0 on (0, 75] deg and
     tilted visible-band [380, 780] nm crossings where lam_theta differs from lam_0.
2. Half-wave reflection phase-shift comparison:
   - On a low-index dielectric mica backing (n_m < n_f, single pi shift at the top
     clearcoat/TiO2 interface; metallic aluminum backing adds a complex phase shift),
     (m - 1/2) * lambda = Delta_OPD gives 784.0 nm at d = 240 nm, m = 2, confirming why
     the page labels the unshifted slider wavelengths as simplified model values.
   - Layer 1 soap-film playground (n_soap = 1.38 in air, d = 290 nm, theta_i = 18 deg):
     Delta_OPD = 780.0749 nm (-> 780 nm) and sin^2(pi * OPD / lambda) peaks in green
     (520.05 nm at m - 1/2 = 1.5; I_530 = 0.9922 > I_450 > I_650).
3. Fresnel normal-incidence reflectance and GGX microfacet BRDF identities:
   - Air-to-TiO2 F_0(1.00, 2.45) = ((2.45 - 1) / (2.45 + 1))^2 = 0.176644 (~0.18 fixed
     illustrative readout) vs clearcoat-to-TiO2 F_0(1.50, 2.45) = 0.057843.
   - Trowbridge-Reitz / GGX normal distribution D_GGX(theta_h; alpha_r) integrates to 1
     over the projected hemisphere (int D_GGX(n.h) * (n.h) d_omega_h = 1) for both
     automotive specular (alpha_r = 0.04) and matte plaster (alpha_r = 0.88), and the
     isotropic Cook-Torrance BRDF satisfies Helmholtz reciprocity f_r(l, v) = f_r(v, l)
     with Schlick Fresnel evaluated on v.h = l.h and separable Smith G_1(n.l) * G_1(n.v).
4. Negative-input validation and python -O-safe --planted-defect failure (flips the
   Snell sign inside bragg_opd_nm to sqrt(n_f^2 + sin^2(theta_i)) and omits alpha_r^2 in
   D_GGX, failing blue-shift monotonicity, reference shifts, and GGX normalization).
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
import math
import sys
from typing import Any

N_AIR = 1.00
N_CLEARCOAT = 1.50
N_TIO2 = 2.45
N_SOAP = 1.38
DEFAULT_ORDER = 2.0
DEFAULT_THETA_DEG = 28.0
DEFAULT_D_NM = 240.0
THETA_MIN_DEG = 0.0
THETA_MAX_DEG = 75.0
D_MIN_NM = 140.0
D_MAX_NM = 360.0
VISIBLE_MIN_NM = 380.0
VISIBLE_MAX_NM = 780.0
ALPHA_SPECULAR = 0.04
ALPHA_MATTE = 0.88


def _js_fixed(val: float, digits: int) -> str:
    """Half-up fixed-decimal formatting matching JS Number.prototype.toFixed."""
    q = Decimal(10) ** (-digits)
    d = Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP)
    if d == 0:
        d = Decimal(0).quantize(q)
    return format(d, "f")


def bragg_opd_nm(
    d_nm: float,
    theta_deg: float,
    n_f: float = N_TIO2,
    *,
    planted_defect: bool = False,
) -> float:
    """Optical path difference Delta_OPD = 2 * d * sqrt(n_f^2 - sin^2(theta_i)) in nm."""
    if not math.isfinite(d_nm) or d_nm <= 0.0 or d_nm > 10000.0:
        raise ValueError(f"d_nm must be finite and in (0, 10000]: {d_nm!r}")
    if not math.isfinite(theta_deg) or theta_deg < 0.0 or theta_deg >= 90.0:
        raise ValueError(f"theta_deg must be finite and in [0, 90): {theta_deg!r}")
    if not math.isfinite(n_f) or n_f < 1.0:
        raise ValueError(f"n_f must be finite and >= 1.0: {n_f!r}")
    sin_t = math.sin(math.radians(theta_deg))
    radicand = (n_f * n_f + sin_t * sin_t) if planted_defect else (n_f * n_f - sin_t * sin_t)
    if radicand <= 0.0:
        raise ValueError(f"non-positive Snell radicand for n_f={n_f!r}, theta={theta_deg!r}")
    return 2.0 * d_nm * math.sqrt(radicand)


def snell_refracted_opd_nm(
    d_nm: float,
    theta_air_deg: float,
    n_clearcoat: float = N_CLEARCOAT,
    n_f: float = N_TIO2,
) -> float:
    """Compute 2 * n_f * d * cos(theta_t) by tracing air -> clearcoat -> TiO2 via Snell's law."""
    if not math.isfinite(d_nm) or d_nm <= 0.0 or d_nm > 10000.0:
        raise ValueError(f"d_nm must be finite and in (0, 10000]: {d_nm!r}")
    if not math.isfinite(theta_air_deg) or theta_air_deg < 0.0 or theta_air_deg >= 90.0:
        raise ValueError(f"theta_air_deg must be finite and in [0, 90): {theta_air_deg!r}")
    if not math.isfinite(n_clearcoat) or n_clearcoat < 1.0:
        raise ValueError(f"n_clearcoat must be finite and >= 1.0: {n_clearcoat!r}")
    if not math.isfinite(n_f) or n_f < 1.0:
        raise ValueError(f"n_f must be finite and >= 1.0: {n_f!r}")
    sin_air = N_AIR * math.sin(math.radians(theta_air_deg))
    sin_clear = sin_air / n_clearcoat
    if abs(sin_clear) > 1.0:
        raise ValueError("total internal reflection at air-clearcoat boundary")
    theta_clear = math.asin(sin_clear)
    sin_film = (n_clearcoat * math.sin(theta_clear)) / n_f
    if abs(sin_film) > 1.0:
        raise ValueError("total internal reflection at clearcoat-film boundary")
    theta_film = math.asin(sin_film)
    return 2.0 * n_f * d_nm * math.cos(theta_film)


def bragg_peak_wavelength_nm(
    d_nm: float,
    theta_deg: float = 0.0,
    order_m: float = DEFAULT_ORDER,
    n_f: float = N_TIO2,
    *,
    planted_defect: bool = False,
) -> float:
    """Simplified constructive peak lambda_peak = Delta_OPD / m (no boundary phase jump)."""
    if not math.isfinite(order_m) or order_m <= 0.0:
        raise ValueError(f"order_m must be finite and positive: {order_m!r}")
    return bragg_opd_nm(d_nm, theta_deg, n_f=n_f, planted_defect=planted_defect) / order_m


def half_wave_peak_wavelength_nm(
    d_nm: float,
    theta_deg: float = 0.0,
    order_m: float = DEFAULT_ORDER,
    n_f: float = N_TIO2,
) -> float:
    """Dielectric-backed thin-film peak with one external pi phase shift: Delta_OPD / (m - 1/2)."""
    if not math.isfinite(order_m) or order_m <= 0.5:
        raise ValueError(f"order_m must be finite and > 0.5: {order_m!r}")
    return bragg_opd_nm(d_nm, theta_deg, n_f=n_f) / (order_m - 0.5)


def soap_film_playground_optics(
    d_nm: float = 290.0,
    eye_deg: float = 18.0,
    n_film: float = N_SOAP,
) -> dict[str, float]:
    """Recompute Layer 1 soap-bubble playground OPD and two-beam sin^2(pi * OPD / lambda) bands."""
    opd = bragg_opd_nm(d_nm, eye_deg, n_f=n_film)
    red_i = math.sin((math.pi * opd) / 650.0) ** 2
    green_i = math.sin((math.pi * opd) / 530.0) ** 2
    blue_i = math.sin((math.pi * opd) / 450.0) ** 2
    return {
        "opd_nm": opd,
        "half_wave_m2_peak_nm": opd / 1.5,
        "red_650_intensity": red_i,
        "green_530_intensity": green_i,
        "blue_450_intensity": blue_i,
    }


def fresnel_normal_reflectance(n_incident: float, n_transmitted: float) -> float:
    """Normal-incidence Fresnel power reflectance F_0 = ((n_2 - n_1) / (n_2 + n_1))^2."""
    if not math.isfinite(n_incident) or n_incident <= 0.0:
        raise ValueError(f"n_incident must be finite and positive: {n_incident!r}")
    if not math.isfinite(n_transmitted) or n_transmitted <= 0.0:
        raise ValueError(f"n_transmitted must be finite and positive: {n_transmitted!r}")
    ratio = (n_transmitted - n_incident) / (n_transmitted + n_incident)
    return ratio * ratio


def ggx_ndf(
    cos_theta_h: float,
    alpha_r: float,
    *,
    planted_defect: bool = False,
) -> float:
    """Trowbridge-Reitz / GGX microfacet normal distribution D_GGX(n.h; alpha_r)."""
    if not math.isfinite(cos_theta_h) or cos_theta_h < 0.0 or cos_theta_h > 1.0:
        raise ValueError(f"cos_theta_h must be in [0, 1]: {cos_theta_h!r}")
    if not math.isfinite(alpha_r) or alpha_r <= 0.0 or alpha_r > 2.0:
        raise ValueError(f"alpha_r must be finite and in (0, 2]: {alpha_r!r}")
    a2 = alpha_r * alpha_r
    denom_term = cos_theta_h * cos_theta_h * (a2 - 1.0) + 1.0
    numerator = 1.0 if planted_defect else a2
    return numerator / (math.pi * denom_term * denom_term)


def ggx_projected_hemisphere_integral(
    alpha_r: float,
    n_steps: int = 400,
    *,
    planted_defect: bool = False,
) -> float:
    """Numerically integrate int_{Omega_+} D_GGX(theta_h) cos(theta_h) d_omega_h via tan(theta_h) = alpha_r * tan(psi).

    Mapping psi in [0, pi/2) to theta_h = atan(alpha_r * tan(psi)) concentrates quadrature nodes across the
    specular lobe width ~ alpha_r with Jacobian d(theta_h)/d(psi) = alpha_r / (cos^2(psi) + alpha_r^2 * sin^2(psi)),
    evaluating ggx_ndf(cos(theta_h), alpha_r) directly to < 1e-13 accuracy even at alpha_r = 0.04.
    """
    if n_steps < 40 or n_steps % 2 != 0:
        raise ValueError(f"n_steps must be an even integer >= 40: {n_steps!r}")
    a = 0.0
    b = 0.5 * math.pi - 1e-12
    h = (b - a) / n_steps

    def f(psi: float) -> float:
        cp = math.cos(psi)
        sp = math.sin(psi)
        if cp <= 1e-15:
            return 0.0
        theta_h = math.atan2(alpha_r * sp, cp)
        dtheta_dpsi = alpha_r / (cp * cp + (alpha_r * sp) * (alpha_r * sp))
        cos_th = math.cos(theta_h)
        sin_th = math.sin(theta_h)
        return 2.0 * math.pi * ggx_ndf(cos_th, alpha_r, planted_defect=planted_defect) * cos_th * sin_th * dtheta_dpsi

    acc = f(a) + f(b)
    for i in range(1, n_steps):
        w = 4.0 if (i % 2 == 1) else 2.0
        acc += w * f(a + i * h)
    return acc * (h / 3.0)


def _smith_g1_ggx(n_dot_w: float, alpha_r: float) -> float:
    """Separable Smith GGX mono-directional shadowing-masking factor G_1(n.w; alpha_r)."""
    a2 = alpha_r * alpha_r
    c2 = n_dot_w * n_dot_w
    return (2.0 * n_dot_w) / (n_dot_w + math.sqrt(a2 + (1.0 - a2) * c2))


def cook_torrance_isotropic_brdf(
    theta_l_deg: float,
    theta_v_deg: float,
    phi_diff_deg: float,
    *,
    alpha_r: float,
    f0: float = 0.176644,
    k_d: float = 0.15,
    rho: float = 0.50,
    k_s: float = 0.85,
) -> float:
    """Evaluate isotropic Cook-Torrance + Lambertian BRDF f_r(l, v) for co-hemispherical rays."""
    if (
        not math.isfinite(theta_l_deg)
        or not math.isfinite(theta_v_deg)
        or not (0.0 <= theta_l_deg < 89.5 and 0.0 <= theta_v_deg < 89.5)
    ):
        raise ValueError("polar angles must be finite and lie in [0, 89.5) degrees")
    if not math.isfinite(phi_diff_deg):
        raise ValueError(f"phi_diff_deg must be finite: {phi_diff_deg!r}")
    if not math.isfinite(f0) or f0 < 0.0 or f0 > 1.0:
        raise ValueError(f"f0 must be finite and in [0, 1]: {f0!r}")
    if not math.isfinite(rho) or rho < 0.0 or rho > 1.0:
        raise ValueError(f"rho must be finite and in [0, 1]: {rho!r}")
    if not math.isfinite(k_d) or k_d < 0.0 or not math.isfinite(k_s) or k_s < 0.0:
        raise ValueError("k_d and k_s must be finite and non-negative")
    tl = math.radians(theta_l_deg)
    tv = math.radians(theta_v_deg)
    dphi = math.radians(phi_diff_deg)
    lx, ly, lz = math.sin(tl), 0.0, math.cos(tl)
    vx, vy, vz = math.sin(tv) * math.cos(dphi), math.sin(tv) * math.sin(dphi), math.cos(tv)
    hx, hy, hz = lx + vx, ly + vy, lz + vz
    h_norm = math.sqrt(hx * hx + hy * hy + hz * hz)
    hx, hy, hz = hx / h_norm, hy / h_norm, hz / h_norm
    n_dot_l = lz
    n_dot_v = vz
    n_dot_h = max(0.0, min(1.0, hz))
    v_dot_h = max(0.0, min(1.0, vx * hx + vy * hy + vz * hz))
    d_term = ggx_ndf(n_dot_h, alpha_r)
    f_schlick = f0 + (1.0 - f0) * ((1.0 - v_dot_h) ** 5)
    g_term = _smith_g1_ggx(n_dot_l, alpha_r) * _smith_g1_ggx(n_dot_v, alpha_r)
    spec = (d_term * f_schlick * g_term) / (4.0 * n_dot_l * n_dot_v)
    return k_d * (rho / math.pi) + k_s * spec


def evaluate_p08_model(
    theta_deg: float = DEFAULT_THETA_DEG,
    d_nm: float = DEFAULT_D_NM,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate browser Deep Lab P.08 readouts (EN and es-MX) and Plate A SVG geometry."""
    if not math.isfinite(theta_deg) or theta_deg < THETA_MIN_DEG or theta_deg > THETA_MAX_DEG:
        raise ValueError(f"theta_deg must be finite and within [{THETA_MIN_DEG}, {THETA_MAX_DEG}]: {theta_deg!r}")
    if not math.isfinite(d_nm) or d_nm < D_MIN_NM or d_nm > D_MAX_NM:
        raise ValueError(f"d_nm must be finite and within [{D_MIN_NM}, {D_MAX_NM}]: {d_nm!r}")

    lam0 = bragg_peak_wavelength_nm(d_nm, 0.0, planted_defect=planted_defect)
    lam_theta = bragg_peak_wavelength_nm(d_nm, theta_deg, planted_defect=planted_defect)
    d_lam = lam_theta - lam0

    theta_str = _js_fixed(theta_deg, 0)
    d_str = _js_fixed(d_nm, 0)
    lam0_str = _js_fixed(lam0, 0)
    lam_theta_str = _js_fixed(lam_theta, 1)
    if abs(d_lam) < 0.05:
        d_lam_str = "0.0"
    else:
        d_lam_str = _js_fixed(d_lam, 1).replace("-", "\u2212")

    visible = VISIBLE_MIN_NM <= lam_theta <= VISIBLE_MAX_NM
    alert = not visible

    r0_en = f"\u03bb_peak = {lam0_str} nm at 0\u00b0 (m = 2)"
    r1_en = f"\u0394\u03bb = {d_lam_str} nm (at \u03b8_i = {theta_str}\u00b0)"
    r2_en = "F \u2248 0.18 (fixed illustrative value) \u00b7 GGX \u03b1_r = 0.04"
    r3_en = "PEAK IN VISIBLE BAND (MODEL)" if visible else "PEAK OUTSIDE VISIBLE BAND (MODEL)"

    r0_es = f"\u03bb_peak = {lam0_str} nm a 0\u00b0 (m = 2)"
    r1_es = f"\u0394\u03bb = {d_lam_str} nm (a \u03b8_i = {theta_str}\u00b0)"
    r2_es = "F \u2248 0.18 (valor ilustrativo fijo) \u00b7 GGX \u03b1_r = 0.04"
    r3_es = "PICO EN BANDA VISIBLE (MODELO)" if visible else "PICO FUERA DE BANDA VISIBLE (MODELO)"

    svg_en = (
        f"Peak \u03bb(0\u00b0) = {lam0_str} nm \u2192 \u03bb({theta_str}\u00b0) = {lam_theta_str} nm "
        f"(m = 2 \u00b7 \u0394\u03bb = {d_lam_str} nm)"
    )
    svg_es = (
        f"Pico \u03bb(0\u00b0) = {lam0_str} nm \u2192 \u03bb({theta_str}\u00b0) = {lam_theta_str} nm "
        f"(m = 2 \u00b7 \u0394\u03bb = {d_lam_str} nm)"
    )
    layer_en = f"TiO\u2082 Dielectric Layer (n_f = 2.45 \u00b7 d_film = {d_str} nm)"
    layer_es = f"Capa diel\u00e9ctrica TiO\u2082 (n_f = 2.45 \u00b7 d_film = {d_str} nm)"

    sin_t = math.sin(math.radians(theta_deg))
    dx = 18.0 + 78.0 * sin_t
    return {
        "theta_deg": theta_deg,
        "d_nm": d_nm,
        "lam0_nm": lam0,
        "lam_theta_nm": lam_theta,
        "lam_theta_str": lam_theta_str,
        "delta_lambda_nm": d_lam,
        "visible": visible,
        "alert": alert,
        "slider_labels": (f"\u03b8_i = {theta_str}\u00b0", f"d_film = {d_str} nm"),
        "readouts": (r0_en, r1_en, r2_en, r3_en),
        "readouts_es": (r0_es, r1_es, r2_es, r3_es),
        "svg_layer_en": layer_en,
        "svg_layer_es": layer_es,
        "svg_text_en": svg_en,
        "svg_text_es": svg_es,
        "ray_in_x1": _js_fixed(155.0 - dx, 1),
        "ray_ref1_x2": _js_fixed(155.0 + dx, 1),
        "ray_ref2_x2": _js_fixed(221.0 + dx, 1),
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    """Run all Folio P.08 optical and BRDF checks and return a structured JSON dict."""
    checks: list[dict[str, Any]] = []

    def record(name: str, ok: bool, detail: str) -> None:
        checks.append({"name": name, "ok": bool(ok), "detail": detail})

    # 1. Default reference readouts & Snell clearcoat-invariance
    d_def = evaluate_p08_model(DEFAULT_THETA_DEG, DEFAULT_D_NM, planted_defect=planted_defect)
    lam_65 = bragg_peak_wavelength_nm(240.0, 65.0, planted_defect=planted_defect)
    d_lam_65 = lam_65 - d_def["lam0_nm"]
    lam_160 = bragg_peak_wavelength_nm(160.0, 0.0, planted_defect=planted_defect)
    lam_310 = bragg_peak_wavelength_nm(310.0, 0.0, planted_defect=planted_defect)
    drift_15 = bragg_peak_wavelength_nm(255.0, 0.0, planted_defect=planted_defect) - d_def["lam0_nm"]

    max_snell_diff = max(
        abs(
            bragg_opd_nm(240.0, float(deg), planted_defect=planted_defect)
            - snell_refracted_opd_nm(240.0, float(deg))
        )
        for deg in range(0, 76, 5)
    )
    record(
        "default_reference_and_snell_invariance",
        abs(d_def["lam0_nm"] - 588.0) < 1e-12
        and abs(d_def["lam_theta_nm"] - 577.103765) < 1e-5
        and abs(d_def["delta_lambda_nm"] - (-10.896235)) < 1e-5
        and abs(d_lam_65 - (-41.71096)) < 1e-4
        and abs(lam_160 - 392.0) < 1e-12
        and abs(lam_310 - 759.5) < 1e-12
        and abs(drift_15 - 36.75) < 1e-12
        and max_snell_diff < 1e-11
        and d_def["readouts"][0] == "\u03bb_peak = 588 nm at 0\u00b0 (m = 2)"
        and d_def["readouts"][1] == "\u0394\u03bb = \u221210.9 nm (at \u03b8_i = 28\u00b0)",
        f"lam0={d_def['lam0_nm']:.1f} nm, dLam28={d_def['delta_lambda_nm']:.4f} nm, "
        f"dLam65={d_lam_65:.4f} nm, max_snell_diff={max_snell_diff:.2e}",
    )

    # 2. Strict angular blue-shift monotonicity & tilted visible-band crossings
    grid_angles = [float(a) for a in range(0, 76, 5)]
    grid_lams = [bragg_peak_wavelength_nm(240.0, a, planted_defect=planted_defect) for a in grid_angles]
    strictly_decreasing = all(grid_lams[i + 1] < grid_lams[i] for i in range(len(grid_lams) - 1))
    uv_shift = evaluate_p08_model(68.0, 160.0, planted_defect=planted_defect)
    ir_into_vis = evaluate_p08_model(65.0, 325.0, planted_defect=planted_defect)
    record(
        "blue_shift_monotonicity_and_tilted_band_edges",
        strictly_decreasing
        and uv_shift["lam0_nm"] >= VISIBLE_MIN_NM
        and not uv_shift["visible"]
        and uv_shift["alert"]
        and ir_into_vis["lam0_nm"] > VISIBLE_MAX_NM
        and ir_into_vis["visible"]
        and not ir_into_vis["alert"],
        f"strictly_decreasing={strictly_decreasing}, uv_shift_lam={uv_shift['lam_theta_nm']:.2f} nm, "
        f"ir_into_vis_lam={ir_into_vis['lam_theta_nm']:.2f} nm",
    )

    # 3. Dielectric half-wave phase contrast & Layer 1 soap-film playground parity
    lam_half_tio2 = half_wave_peak_wavelength_nm(240.0, 0.0)
    soap = soap_film_playground_optics(290.0, 18.0, N_SOAP)
    record(
        "half_wave_phase_contrast_and_soap_playground",
        abs(lam_half_tio2 - 784.0) < 1e-12
        and abs(soap["opd_nm"] - 780.07488) < 1e-4
        and soap["green_530_intensity"] > 0.99
        and soap["green_530_intensity"] > soap["blue_450_intensity"] > soap["red_650_intensity"],
        f"tio2_half_wave={lam_half_tio2:.1f} nm, soap_opd={soap['opd_nm']:.2f} nm, "
        f"I_green={soap['green_530_intensity']:.4f}",
    )

    # 4. Fresnel F_0 & GGX projected-hemisphere normalization + BRDF reciprocity
    f0_air_tio2 = fresnel_normal_reflectance(N_AIR, N_TIO2)
    f0_clear_tio2 = fresnel_normal_reflectance(N_CLEARCOAT, N_TIO2)
    norm_spec = ggx_projected_hemisphere_integral(ALPHA_SPECULAR, planted_defect=planted_defect)
    norm_matte = ggx_projected_hemisphere_integral(ALPHA_MATTE, planted_defect=planted_defect)
    peak_ratio = ggx_ndf(1.0, ALPHA_SPECULAR, planted_defect=planted_defect) / ggx_ndf(
        1.0, ALPHA_MATTE, planted_defect=planted_defect
    )
    fr_lv = cook_torrance_isotropic_brdf(24.0, 41.0, 37.0, alpha_r=ALPHA_SPECULAR, f0=f0_air_tio2)
    fr_vl = cook_torrance_isotropic_brdf(41.0, 24.0, 37.0, alpha_r=ALPHA_SPECULAR, f0=f0_air_tio2)
    record(
        "fresnel_ggx_normalization_and_reciprocity",
        abs(f0_air_tio2 - ((1.45 / 3.45) ** 2)) < 1e-15
        and abs(round(f0_air_tio2, 2) - 0.18) < 1e-12
        and f0_clear_tio2 < f0_air_tio2
        and abs(norm_spec - 1.0) < 1e-6
        and abs(norm_matte - 1.0) < 1e-9
        and peak_ratio > 400.0
        and abs(fr_lv - fr_vl) < 1e-13,
        f"F0_air={f0_air_tio2:.4f}, norm_spec={norm_spec:.8f}, norm_matte={norm_matte:.8f}, "
        f"peak_ratio={peak_ratio:.1f}, |fr_lv-fr_vl|={abs(fr_lv - fr_vl):.2e}",
    )

    # 5. Negative-input validation guards
    bad_calls = (
        (evaluate_p08_model, (-1.0, 240.0), "theta_deg must be finite and within"),
        (evaluate_p08_model, (28.0, 100.0), "d_nm must be finite and within"),
        (evaluate_p08_model, (float("nan"), 240.0), "theta_deg must be finite and within"),
        (bragg_opd_nm, (0.0, 28.0), "d_nm must be finite and in"),
        (snell_refracted_opd_nm, (-240.0, 28.0), "d_nm must be finite and in"),
        (snell_refracted_opd_nm, (240.0, float("nan")), "theta_air_deg must be finite and in"),
        (ggx_ndf, (1.2, 0.04), "cos_theta_h must be in"),
        (ggx_ndf, (0.5, 0.0), "alpha_r must be finite and in"),
        (cook_torrance_isotropic_brdf, (24.0, 41.0, float("nan")), "phi_diff_deg must be finite"),
        (cook_torrance_isotropic_brdf, (24.0, 41.0, 37.0), "alpha_r"),
    )
    rejected = 0
    for fn, args, msg in bad_calls:
        try:
            if fn is cook_torrance_isotropic_brdf and len(args) == 3 and msg == "phi_diff_deg must be finite":
                fn(*args, alpha_r=0.04)
            elif fn is cook_torrance_isotropic_brdf and msg == "alpha_r":
                fn(*args, alpha_r=0.04, f0=-0.2)
            else:
                fn(*args)
        except ValueError as exc:
            if msg in str(exc) or (msg == "alpha_r" and "f0 must be finite" in str(exc)):
                rejected += 1
    record(
        "negative_input_guards",
        rejected == len(bad_calls),
        f"rejected={rejected}/{len(bad_calls)}",
    )

    failures = [f"{c['name']}: {c['detail']}" for c in checks if not c["ok"]]
    all_ok = len(failures) == 0
    return {
        "folio": "P.08",
        "status": "PASS" if all_ok else "FAIL",
        "planted_defect": planted_defect,
        "default_summary": {
            "lam0_nm": d_def["lam0_nm"],
            "lam_theta_28_nm": round(d_def["lam_theta_nm"], 4),
            "delta_lambda_28_nm": round(d_def["delta_lambda_nm"], 4),
            "delta_lambda_65_nm": round(d_lam_65, 4),
            "lam_160_0deg_nm": lam_160,
            "lam_310_0deg_rounded_nm": int(Decimal(str(lam_310)).quantize(Decimal("1"), rounding=ROUND_HALF_UP)),
            "plus_15nm_shift_nm": drift_15,
            "fresnel_air_tio2_f0": round(f0_air_tio2, 6),
            "fresnel_clearcoat_tio2_f0": round(f0_clear_tio2, 6),
            "ggx_alpha_specular": ALPHA_SPECULAR,
            "ggx_alpha_matte": ALPHA_MATTE,
            "ggx_integral_specular": round(norm_spec, 8),
            "ggx_integral_matte": round(norm_matte, 10),
        },
        "default_state": d_def,
        "soap_playground": soap,
        "failures": failures,
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify Folio P.08 Bragg-Snell thin-film interference and GGX microfacet BRDF model."
    )
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Plant inverted Snell refraction sign and unnormalized GGX numerator.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit JSON output (always enabled; accepted for standalone checker CLI parity).",
    )
    args = parser.parse_args(argv)
    result = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
