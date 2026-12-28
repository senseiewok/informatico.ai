#!/usr/bin/env python3
"""Offline stdlib verifier for Folio A.07: Kubelka-Munk two-flux reflectance & enclosure radiosity.

Checks:
1. Cancellation-free Kubelka-Munk (1948, DOI 10.1364/JOSA.38.000448) infinite-thickness diffuse
   reflectance R_inf = 1 / (1 + x + sqrt(x^2 + 2x)) for x = K/S > 0, satisfying the algebraic
   reciprocity identity (1 - R_inf)^2 / (2 R_inf) == K/S across [0.05, 2.50].
2. Independent optical verification via (a) overflow-free finite-slab hyperbolic coth solution
   R(Sd) = 1 / (a + b coth(b Sd)) over black backing (R_g = 0) at b Sd = 32 -> R_inf, and
   (b) independent two-flux Redheffer adding-doubling composition of 2^24 infinitesimal slabs
   (using only r_0 = S dz, t_0 = 1 - (K + S) dz, without square-root or coth closed forms).
3. Two-surface Lambertian enclosure radiosity (Goral et al. 1984, DOI 10.1145/800031.808601):
   convergence of the 2x2 iterative Neumann bounce series B^(k+1) = E + diag(rho) F B^(k) to the
   folio's collapsed scalar multiplier 1 / (1 - R_inf F_12) at F_12 = 0.61 (+31.1% at K/S = 0.48),
   contrasted against an asymmetric round-trip attenuation rho_1 rho_2 F_12 F_21.
4. Collimated direct wall-to-pool irradiance ratio cot(theta_sun), SVG sun-shaft & 5-station
   spectral K-M curve parity, strict input validation, and --planted-defect failure through solver math.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
import math
from typing import Any

THETA_MIN_DEG = 15.0
THETA_MAX_DEG = 75.0
DEFAULT_THETA_DEG = 42.0

KS_MIN = 0.05
KS_MAX = 2.50
DEFAULT_KS = 0.48

ASSUMED_F12 = 0.61
SPECTRAL_STATIONS_X = (435, 488, 540, 592, 645)
SPECTRAL_KS_MULTIPLIERS = (4.0, 3.2, 1.8, 1.0, 0.75)


def _require_finite_real(value: Any, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(float(value)):
        raise ValueError(f"{name} must be a finite real number: {value!r}")
    return float(value)


def kubelka_munk_r_inf(ks_ratio: float, *, planted_defect: bool = False) -> float:
    """Infinite-thickness Kubelka-Munk diffuse reflectance R_inf(K/S) without catastrophic cancellation."""
    x = _require_finite_real(ks_ratio, "ks_ratio")
    if x <= 0.0:
        raise ValueError(f"ks_ratio must be strictly positive: {ks_ratio!r}")
    # Planted defect: omitting the backward-scattering factor 2 inside sqrt(x^2 + 2x).
    two_fac = 1.0 if planted_defect else 2.0
    b = math.sqrt(x * x + two_fac * x)
    return 1.0 / (1.0 + x + b)


def _js_to_fixed(val: float, digits: int) -> str:
    """Match V8 Number.prototype.toFixed(digits) half-away-from-zero rounding on IEEE-754 binary64."""
    q = Decimal(10) ** (-digits) if digits > 0 else Decimal(1)
    return str(Decimal.from_float(float(val)).quantize(q, rounding=ROUND_HALF_UP))


def kubelka_munk_finite_slab_black_backing(ks_ratio: float, scattering_thickness_sd: float) -> float:
    """Kubelka (1948) finite-thickness reflectance R(Sd) over black backing (R_g = 0), overflow- & zero-safe."""
    x = _require_finite_real(ks_ratio, "ks_ratio")
    sd = _require_finite_real(scattering_thickness_sd, "scattering_thickness_sd")
    if x <= 0.0 or sd <= 0.0:
        raise ValueError("ks_ratio and scattering_thickness_sd must be strictly positive")
    a = 1.0 + x
    b = math.sqrt(x * x + 2.0 * x)
    u = b * sd
    m = -math.expm1(-2.0 * u) if u < 350.0 else 1.0
    return m / (a * m + b * (2.0 - m))


def kubelka_munk_adding_doubling(ks_ratio: float, total_sd: float, doublings: int = 24) -> float:
    """Independent two-flux Redheffer star-product (adding-doubling) without closed-form sqrt/coth."""
    x = _require_finite_real(ks_ratio, "ks_ratio")
    sd = _require_finite_real(total_sd, "total_sd")
    if x <= 0.0 or sd <= 0.0 or doublings < 4:
        raise ValueError("invalid adding-doubling parameters")
    dz_s = sd / float(1 << doublings)
    r = dz_s
    t = 1.0 - (1.0 + x) * dz_s
    if t <= 0.0 or r >= 1.0:
        raise ValueError("sub-layer optical step too coarse for positive single-scattering transmission")
    for _ in range(doublings):
        denom = 1.0 - r * r
        r_next = r + (t * t * r) / denom
        t_next = (t * t) / denom
        r, t = r_next, t_next
    return r


def enclosure_radiosity_multiplier(
    r_inf: float,
    f_12: float = ASSUMED_F12,
    *,
    planted_defect: bool = False,
) -> float:
    """Collapsed 1-parameter enclosure multiplier 1 / (1 - R_inf * F_12)."""
    rho = _require_finite_real(r_inf, "r_inf")
    vf = _require_finite_real(f_12, "f_12")
    if not (0.0 < rho < 1.0):
        raise ValueError(f"r_inf must lie strictly in (0, 1): {r_inf!r}")
    if not (0.0 <= vf < 1.0):
        raise ValueError(f"f_12 must lie in [0, 1): {f_12!r}")
    prod = rho * vf
    if prod >= 1.0:
        raise ValueError("spectral radius R_inf * F_12 must be < 1")
    # Planted defect: truncating multi-bounce geometric series to a single first-order bounce.
    if planted_defect:
        return 1.0 + prod
    return 1.0 / (1.0 - prod)


def simulate_two_surface_neumann_bounces(
    rho_1: float,
    rho_2: float,
    f_12: float,
    f_21: float,
    steps: int = 80,
) -> tuple[float, float]:
    """Iterative 2x2 diffuse radiosity solver B^(k+1) = E + diag(rho) * [[0, F_12], [F_21, 0]] * B^(k)."""
    b1, b2 = 1.0, 1.0
    for _ in range(steps):
        b1, b2 = 1.0 + rho_1 * f_12 * b2, 1.0 + rho_2 * f_21 * b1
    return b1, b2


def evaluate_a07_state(
    theta_sun_deg: float = DEFAULT_THETA_DEG,
    ks_ratio: float = DEFAULT_KS,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate Folio A.07 deterministic readouts and SVG geometry on the validated slider domain."""
    th = _require_finite_real(theta_sun_deg, "theta_sun_deg")
    ks = _require_finite_real(ks_ratio, "ks_ratio")
    if not (THETA_MIN_DEG - 1e-9 <= th <= THETA_MAX_DEG + 1e-9):
        raise ValueError(f"theta_sun_deg must lie in [{THETA_MIN_DEG}, {THETA_MAX_DEG}]: {theta_sun_deg!r}")
    if not (KS_MIN - 1e-9 <= ks <= KS_MAX + 1e-9):
        raise ValueError(f"ks_ratio must lie in [{KS_MIN}, {KS_MAX}]: {ks_ratio!r}")

    th_rad = math.radians(th)
    cot_theta = math.cos(th_rad) / math.sin(th_rad)
    r_inf = kubelka_munk_r_inf(ks, planted_defect=planted_defect)
    mult = enclosure_radiosity_multiplier(r_inf, ASSUMED_F12, planted_defect=planted_defect)
    gain_pct = (mult - 1.0) * 100.0

    # Match JS Math.round(x) (half toward +infinity for positive x) on 63 * cot(theta).
    dx = int(math.floor(63.0 * cot_theta + 0.5))
    x_bot_l = min(342, max(165, 185 + dx))
    x_bot_r = min(392, max(215, 235 + dx))
    sun_points = f"185,24 235,24 {x_bot_r},142 {x_bot_l},142"

    knots = []
    for x_px, mult_k in zip(SPECTRAL_STATIONS_X, SPECTRAL_KS_MULTIPLIERS):
        r_station = kubelka_munk_r_inf(ks * mult_k, planted_defect=planted_defect)
        y_px = 170.0 - 128.0 * r_station
        knots.append(f"{x_px} {_js_to_fixed(y_px, 1)}")
    km_curve_d = "M " + " L ".join(knots)

    th_s = _js_to_fixed(th, 1)
    ks_s = _js_to_fixed(ks, 2)
    r_s = _js_to_fixed(r_inf, 3)
    g_s = _js_to_fixed(gain_pct, 1)
    cot_s = _js_to_fixed(cot_theta, 2)

    ro_en = (
        f"{r_s} (at K/S = {ks_s}, model)",
        f"+{g_s}% (assumed F_12 = 0.61, model)",
        f"cot {th_s}° = {cot_s} (615 · 465 nm fixed)",
        "LAMBERTIAN MODEL · NOT A DESIGN SPEC (FIXED TEXT)",
    )
    ro_es = (
        f"{r_s} (con K/S = {ks_s}, modelo)",
        f"+{g_s}% (F_12 = 0.61 supuesto, modelo)",
        f"cot {th_s}° = {cot_s} (615 · 465 nm fijos)",
        "MODELO LAMBERTIANO · NO ES ESPECIFICACIÓN (TEXTO FIJO)",
    )
    wall_lbl_en = f"θ_sun = {th_s}° · R_∞ = {r_s} · Gain +{g_s}% (model)"
    wall_lbl_es = f"θ_sun = {th_s}° · R_∞ = {r_s} · Rebote +{g_s}% (modelo)"

    return {
        "theta_sun_deg": th,
        "ks_ratio": ks,
        "cot_theta": cot_theta,
        "r_inf": r_inf,
        "radiosity_multiplier": mult,
        "bounce_gain_pct": gain_pct,
        "sun_shaft_points": sun_points,
        "km_curve_d": km_curve_d,
        "wall_label_en": wall_lbl_en,
        "wall_label_es": wall_lbl_es,
        "readouts": ro_en,
        "readouts_es": ro_es,
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    errs: list[str] = []

    d0 = evaluate_a07_state(DEFAULT_THETA_DEG, DEFAULT_KS, planted_defect=planted_defect)
    d_low_ks = evaluate_a07_state(18.0, 0.12, planted_defect=planted_defect)
    d_hi_ks = evaluate_a07_state(68.0, 1.40, planted_defect=planted_defect)

    # 1. Exact benchmark & algebraic reciprocity checks (1 - R_inf)^2 / (2 R_inf) == K/S
    if abs(d0["r_inf"] - 0.388945464241) > 1e-6:
        errs.append(f"default R_inf mismatch at K/S=0.48: got {d0['r_inf']:.6f}")
    if abs(d0["bounce_gain_pct"] - 31.10571338) > 1e-6:
        errs.append(f"default bounce gain mismatch at K/S=0.48: got {d0['bounce_gain_pct']:.6f}%")
    if abs(d0["cot_theta"] - 1.1106125) > 1e-5:
        errs.append(f"default cot(42 deg) mismatch: got {d0['cot_theta']:.6f}")
    if abs(d_low_ks["r_inf"] - 0.6156192) > 1e-5 or abs(d_hi_ks["r_inf"] - 0.2182576) > 1e-5:
        errs.append("walkthrough K/S=0.12 or K/S=1.40 reflectance mismatch")
    if abs(d_low_ks["cot_theta"] - 3.0776835) > 1e-5 or abs(d_hi_ks["cot_theta"] - 0.4040262) > 1e-5:
        errs.append("walkthrough theta=18 deg or theta=68 deg cot(theta_sun) mismatch")
    if abs(d_low_ks["bounce_gain_pct"] - 60.135207) > 1e-4 or abs(d_hi_ks["bounce_gain_pct"] - 15.358498) > 1e-4:
        errs.append("walkthrough K/S=0.12 or K/S=1.40 bounce gain mismatch")
    if not (kubelka_munk_r_inf(0.10, planted_defect=planted_defect) > 0.64):
        errs.append("distill threshold K/S=0.10 did not exceed R_inf > 0.64")
    if not (kubelka_munk_r_inf(2.0, planted_defect=planted_defect) < 0.172):
        errs.append("distill threshold K/S=2.0 did not fall below R_inf < 0.172")

    for step in range(5, 251, 5):
        x = step / 100.0
        r_val = kubelka_munk_r_inf(x, planted_defect=planted_defect)
        ks_back = ((1.0 - r_val) ** 2) / (2.0 * r_val)
        if abs(ks_back - x) > 1e-11:
            errs.append(f"Kubelka-Munk reciprocity (1-R)^2/(2R)=K/S failed at K/S={x:.2f}: got {ks_back:.6f}")
            break

    # 2. Independent thick-slab coth limit (b*Sd >= 32) and Redheffer 2^24 adding-doubling PDE check
    for x in (0.05, 0.12, 0.48, 1.40, 2.50):
        r_exact = kubelka_munk_r_inf(x, planted_defect=planted_defect)
        b = math.sqrt(x * x + 2.0 * x)
        sd_thick = max(40.0, 32.0 / b)
        r_coth = kubelka_munk_finite_slab_black_backing(x, sd_thick)
        r_thin = kubelka_munk_finite_slab_black_backing(x, 0.8 / b)
        r_double = kubelka_munk_adding_doubling(x, max(24.0, 20.0 / b), doublings=24)
        if abs(r_coth - r_exact) > 1e-12:
            errs.append(f"thick-slab coth mismatch at K/S={x}: coth={r_coth:.8f} vs R_inf={r_exact:.8f}")
        if not (r_thin < r_coth - 0.01):
            errs.append(f"thin-slab monotonicity failed at K/S={x}")
        if abs(r_double - r_exact) > 5e-6:
            errs.append(f"Redheffer adding-doubling mismatch at K/S={x}: {r_double:.6f} vs {r_exact:.6f}")

    # 3. Independent 2x2 diffuse radiosity Neumann bounce convergence & residual check
    b1_sym, b2_sym = simulate_two_surface_neumann_bounces(d0["r_inf"], d0["r_inf"], ASSUMED_F12, ASSUMED_F12, steps=80)
    if abs(b1_sym - d0["radiosity_multiplier"]) > 1e-11 or abs(b2_sym - d0["radiosity_multiplier"]) > 1e-11:
        errs.append(
            f"2x2 Neumann radiosity series mismatch: b1={b1_sym:.8f} vs mult={d0['radiosity_multiplier']:.8f}"
        )
    # Fixed-point residual: (1 - R_inf * F_12) * mult == 1
    if abs((1.0 - d0["r_inf"] * ASSUMED_F12) * d0["radiosity_multiplier"] - 1.0) > 1e-12:
        errs.append("radiosity linear fixed-point residual (1 - R_inf*F_12)*M != 1")

    # Asymmetric check: dark cobalt water/wall partner (rho_2 = 0.18) yields strictly lower round-trip bounce
    b1_asym, _ = simulate_two_surface_neumann_bounces(d0["r_inf"], 0.18, 0.45, 0.45, steps=80)
    b1_asym_exact = (1.0 + d0["r_inf"] * 0.45) / (1.0 - d0["r_inf"] * 0.18 * 0.45 * 0.45)
    if abs(b1_asym - b1_asym_exact) > 1e-12 or not (b1_asym < b1_sym):
        errs.append("asymmetric 2-surface radiosity matrix check failed")

    # 4. Monotonicity across both sliders & default readout/SVG geometry checks
    if not (d_low_ks["r_inf"] > d0["r_inf"] > d_hi_ks["r_inf"]):
        errs.append("R_inf monotonicity in K/S failed")
    if not (d_low_ks["cot_theta"] > d0["cot_theta"] > d_hi_ks["cot_theta"]):
        errs.append("cot(theta_sun) monotonicity failed")
    expected_ro = (
        "0.389 (at K/S = 0.48, model)",
        "+31.1% (assumed F_12 = 0.61, model)",
        "cot 42.0° = 1.11 (615 · 465 nm fixed)",
        "LAMBERTIAN MODEL · NOT A DESIGN SPEC (FIXED TEXT)",
    )
    if d0["readouts"] != expected_ro:
        errs.append(f"default readouts mismatch: {d0['readouts']!r}")
    if d0["sun_shaft_points"] != "185,24 235,24 305,142 255,142":
        errs.append(f"default sun_shaft_points mismatch: {d0['sun_shaft_points']!r}")
    if d0["km_curve_d"] != "M 435 147.4 L 488 143.7 L 540 132.8 L 592 120.2 L 645 113.9":
        errs.append(f"default km_curve_d mismatch: {d0['km_curve_d']!r}")

    return {
        "status": "PASS" if not errs else "FAIL",
        "folio_id": "A.07",
        "default_summary": {
            "theta_sun_deg": d0["theta_sun_deg"],
            "cot_theta": round(d0["cot_theta"], 4),
            "ks_ratio": d0["ks_ratio"],
            "r_inf": round(d0["r_inf"], 6),
            "adding_doubling_r_inf": round(kubelka_munk_adding_doubling(DEFAULT_KS, 30.0, doublings=24), 6),
            "radiosity_multiplier": round(d0["radiosity_multiplier"], 6),
            "neumann_80_bounce_b1": round(b1_sym, 6),
            "bounce_gain_pct": round(d0["bounce_gain_pct"], 2),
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
