#!/usr/bin/env python3
"""Deterministic verifier for Folio E.14: Unsaturated Soil Suction Stress, van Genuchten-Mualem Retention & Infinite-Slope Stability.

Sign convention (compression-positive geomechanics, matching E.05 and E.13):
  - Matric suction (gauge pore-air pressure u_a = 0): psi = u_a - u_w >= 0 (kPa).
  - Effective saturation (van Genuchten 1980, DOI 10.2136/sssaj1980.03615995004400050002x):
        S_e(psi) = [1 + (alpha_vg * psi)^n]^(-m),   m = 1 - 1/n,   n > 1.
  - Relative hydraulic conductivity (Mualem 1976, DOI 10.1029/WR012i003p00513):
        K_r(S_e) = S_e^(1/2) * [1 - (1 - S_e^(1/m))^m]^2.
  - Closed-form suction stress (Lu, Godt & Wu 2010, DOI 10.1029/2009WR008646):
        sigma_s(psi) = -S_e(psi) * psi <= 0 (tensile interparticle capillary/adsorptive attraction).
    Effective normal stress on slip plane: sigma'_n = (sigma_n - u_a) - sigma_s = (sigma_n - u_a) + S_e * psi.
  - Infinite-slope Factor of Safety at slip-plane depth z (Lu & Godt 2008, DOI 10.1029/2008WR006976):
        FS = tan(phi') / tan(beta) + (c' - sigma_s * tan(phi')) / (gamma * z * sin(beta) * cos(beta)).

Model scope & caveats:
  - Explanatory closed-form model, not a geotechnical design method; none of its numbers apply to real slopes.
  - Prescribes steady uniform matric suction psi >= 0 at depth z rather than solving coupled transient
    Richards infiltration psi(z, t) or moisture-dependent unit weight gamma(theta).
  - alpha_vg is in kPa^-1 (1 kPa ~ 10.197 cm H2O).
  - Below the water table (u_w > u_a, psi < 0), this unsaturated domain transitions to saturated Terzaghi
    effective stress (S_e = 1, K_r = 1, sigma_s = -psi = u_w - u_a > 0).

Planted-defect mode (`--planted-defect`):
  Sets Bishop weighting chi = 1.0 (extrapolating saturated Terzaghi linearly as sigma_s = -psi instead of
  -S_e * psi) across unsaturated soil, falsely predicting slope stability (FS > 1) in clean sand at
  psi = 40.0 kPa where actual desaturation leaves S_e = 0.052 and FS = 0.936 (< 1.0 vs. 2.320).
"""
from __future__ import annotations

import argparse
import json
import math
import re
import sys
from typing import Any


def evaluate_unsaturated_slope(
    matric_suction_psi_kpa: float = 24.0,
    slope_beta_deg: float = 34.0,
    alpha_vg_inv_kpa: float = 0.02,
    van_genuchten_n: float = 1.60,
    unit_weight_gamma_kn_m3: float = 19.0,
    cohesion_c_eff_kpa: float = 2.0,
    friction_phi_eff_deg: float = 28.0,
    slip_depth_z_m: float = 2.0,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Compute van Genuchten S_e, Mualem K_r, Lu-Godt-Wu suction stress sigma_s, and infinite-slope FS."""
    numeric_inputs = (
        matric_suction_psi_kpa,
        slope_beta_deg,
        alpha_vg_inv_kpa,
        van_genuchten_n,
        unit_weight_gamma_kn_m3,
        cohesion_c_eff_kpa,
        friction_phi_eff_deg,
        slip_depth_z_m,
    )
    if any(isinstance(v, bool) or not math.isfinite(v) for v in numeric_inputs):
        raise ValueError("All unsaturated soil and slope parameters must be finite non-boolean numbers")
    if matric_suction_psi_kpa < 0.0:
        raise ValueError("Matric suction psi = u_a - u_w must be >= 0 kPa in the unsaturated zone")
    if alpha_vg_inv_kpa <= 0.0:
        raise ValueError("van Genuchten alpha_vg (kPa^-1) must be strictly positive")
    if van_genuchten_n <= 1.0:
        raise ValueError("van Genuchten exponent n must be > 1.0 so m = 1 - 1/n lies in (0, 1)")
    if not (0.0 < slope_beta_deg < 90.0):
        raise ValueError("Slope inclination beta (deg) must lie in (0, 90)")
    if not (0.0 < friction_phi_eff_deg < 90.0):
        raise ValueError("Drained friction angle phi' (deg) must lie in (0, 90)")
    if unit_weight_gamma_kn_m3 <= 0.0 or slip_depth_z_m <= 0.0:
        raise ValueError("Unit weight gamma and slip-plane depth z must be strictly positive")
    if cohesion_c_eff_kpa < 0.0:
        raise ValueError("Effective cohesion c' must be non-negative")

    m = 1.0 - (1.0 / van_genuchten_n)
    if matric_suction_psi_kpa == 0.0:
        effective_sat = 1.0
        rel_perm_kr = 1.0
        suction_stress_kpa = 0.0
    else:
        log_alpha = math.log(alpha_vg_inv_kpa)
        log_psi = math.log(matric_suction_psi_kpa)
        log_scaled = log_alpha + log_psi
        n_log_s = van_genuchten_n * log_scaled
        if n_log_s <= -50.0:
            effective_sat = 1.0
            suction_stress_kpa = -matric_suction_psi_kpa
        elif n_log_s <= 50.0:
            effective_sat = (1.0 + math.exp(n_log_s)) ** (-m)
            chi_eff = 1.0 if planted_defect else effective_sat
            suction_stress_kpa = -chi_eff * matric_suction_psi_kpa
        else:
            tail = 0.0 if not math.isfinite(n_log_s) else math.log1p(math.exp(-n_log_s))
            log_se = -(van_genuchten_n - 1.0) * log_scaled - m * tail
            effective_sat = math.exp(log_se)
            if planted_defect:
                suction_stress_kpa = -matric_suction_psi_kpa
            else:
                log_mag = log_se + log_psi
                if log_mag > 709.0:
                    raise ValueError("Suction stress magnitude exceeds finite float64 range")
                suction_stress_kpa = -math.exp(log_mag)
        u = min(1.0, max(0.0, effective_sat ** (1.0 / m)))
        if u >= 1.0:
            inner = 1.0
        elif u <= 0.0:
            inner = 0.0
        else:
            inner = -math.expm1(m * math.log1p(-u))
        rel_perm_kr = math.sqrt(effective_sat) * (inner * inner)

    beta_rad = math.radians(slope_beta_deg)
    phi_rad = math.radians(friction_phi_eff_deg)
    tan_beta = math.tan(beta_rad)
    tan_phi = math.tan(phi_rad)
    denom_shear = unit_weight_gamma_kn_m3 * slip_depth_z_m * math.sin(beta_rad) * math.cos(beta_rad)
    sigma_n_net_kpa = unit_weight_gamma_kn_m3 * slip_depth_z_m * (math.cos(beta_rad) ** 2)
    sigma_n_eff_kpa = sigma_n_net_kpa - suction_stress_kpa
    shear_tau_kpa = denom_shear

    factor_of_safety = (tan_phi / tan_beta) + (
        (cohesion_c_eff_kpa - suction_stress_kpa * tan_phi) / denom_shear
    )
    if not math.isfinite(factor_of_safety):
        raise ValueError("Factor of safety exceeds finite float64 range")

    if factor_of_safety < 1.0:
        regime = "BELOW LIMIT EQUILIBRIUM (FS < 1.0, model)"
    elif factor_of_safety < 1.2:
        regime = "MARGINAL EQUILIBRIUM (1.0 <= FS < 1.2, model)"
    else:
        regime = "ABOVE LIMIT EQUILIBRIUM (FS >= 1.2, model)"

    return {
        "folio": "E.14",
        "van_genuchten_m": round(m, 6),
        "effective_saturation_se": round(effective_sat, 3),
        "relative_conductivity_kr": round(rel_perm_kr, 4),
        "suction_stress_kpa": round(suction_stress_kpa, 2),
        "effective_normal_stress_kpa": round(sigma_n_eff_kpa, 2),
        "shear_demand_kpa": round(shear_tau_kpa, 2),
        "factor_of_safety": round(factor_of_safety, 3),
        "slope_pass": factor_of_safety >= 1.0,
        "regime": regime,
        "exact_effective_saturation_se": effective_sat,
        "exact_relative_conductivity_kr": rel_perm_kr,
        "exact_suction_stress_kpa": suction_stress_kpa,
        "exact_effective_normal_stress_kpa": sigma_n_eff_kpa,
        "exact_shear_demand_kpa": shear_tau_kpa,
        "exact_factor_of_safety": factor_of_safety,
    }


def compute_sand_peak_suction_kpa(alpha_vg_inv_kpa: float, van_genuchten_n: float) -> float:
    """Closed-form suction peak psi_peak = [alpha_vG * (n - 2)^(1/n)]^(-1) for coarse soils with n > 2."""
    if isinstance(alpha_vg_inv_kpa, bool) or isinstance(van_genuchten_n, bool):
        raise ValueError("Suction-peak parameters must be finite non-boolean numbers")
    if not (math.isfinite(alpha_vg_inv_kpa) and math.isfinite(van_genuchten_n)):
        raise ValueError("Suction-peak parameters must be finite non-boolean numbers")
    if alpha_vg_inv_kpa <= 0.0:
        raise ValueError("van Genuchten alpha_vg (kPa^-1) must be strictly positive")
    if van_genuchten_n <= 2.0:
        raise ValueError("Suction-stress interior peak exists only for van Genuchten n > 2.0")
    return (alpha_vg_inv_kpa * ((van_genuchten_n - 2.0) ** (1.0 / van_genuchten_n))) ** (-1.0)


def compute_critical_suction_kpa(
    slope_beta_deg: float = 34.0,
    alpha_vg_inv_kpa: float = 0.02,
    van_genuchten_n: float = 1.60,
    unit_weight_gamma_kn_m3: float = 19.0,
    cohesion_c_eff_kpa: float = 2.0,
    friction_phi_eff_deg: float = 28.0,
    slip_depth_z_m: float = 2.0,
    upper_psi_kpa: float = 120.0,
) -> float:
    """Solve FS(psi_crit) = 1.0 by bisection on a monotonic (1 < n <= 2) unsaturated slope."""
    if isinstance(van_genuchten_n, bool) or not math.isfinite(van_genuchten_n):
        raise ValueError("All unsaturated soil and slope parameters must be finite non-boolean numbers")
    if isinstance(upper_psi_kpa, bool) or not math.isfinite(upper_psi_kpa) or upper_psi_kpa <= 0.0:
        raise ValueError("upper_psi_kpa must be a finite positive non-boolean number")
    if not (1.0 < van_genuchten_n <= 2.0):
        raise ValueError("Monotonic critical-suction bisection requires 1.0 < van_genuchten_n <= 2.0")
    low = evaluate_unsaturated_slope(
        matric_suction_psi_kpa=0.0,
        slope_beta_deg=slope_beta_deg,
        alpha_vg_inv_kpa=alpha_vg_inv_kpa,
        van_genuchten_n=van_genuchten_n,
        unit_weight_gamma_kn_m3=unit_weight_gamma_kn_m3,
        cohesion_c_eff_kpa=cohesion_c_eff_kpa,
        friction_phi_eff_deg=friction_phi_eff_deg,
        slip_depth_z_m=slip_depth_z_m,
    )["exact_factor_of_safety"]
    high = evaluate_unsaturated_slope(
        matric_suction_psi_kpa=upper_psi_kpa,
        slope_beta_deg=slope_beta_deg,
        alpha_vg_inv_kpa=alpha_vg_inv_kpa,
        van_genuchten_n=van_genuchten_n,
        unit_weight_gamma_kn_m3=unit_weight_gamma_kn_m3,
        cohesion_c_eff_kpa=cohesion_c_eff_kpa,
        friction_phi_eff_deg=friction_phi_eff_deg,
        slip_depth_z_m=slip_depth_z_m,
    )["exact_factor_of_safety"]
    if not (low < 1.0 <= high):
        raise ValueError("FS = 1.0 threshold is not bracketed on [0, upper_psi_kpa]")
    lo, hi = 0.0, upper_psi_kpa
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        fs_mid = evaluate_unsaturated_slope(
            matric_suction_psi_kpa=mid,
            slope_beta_deg=slope_beta_deg,
            alpha_vg_inv_kpa=alpha_vg_inv_kpa,
            van_genuchten_n=van_genuchten_n,
            unit_weight_gamma_kn_m3=unit_weight_gamma_kn_m3,
            cohesion_c_eff_kpa=cohesion_c_eff_kpa,
            friction_phi_eff_deg=friction_phi_eff_deg,
            slip_depth_z_m=slip_depth_z_m,
        )["exact_factor_of_safety"]
        if fs_mid < 1.0:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


BOUND_REJECTION_CASES: tuple[tuple[str, dict[str, Any], str], ...] = (
    ("negative suction", dict(matric_suction_psi_kpa=-1.0), r"Matric suction psi = u_a - u_w must be >= 0 kPa"),
    ("n == 1", dict(van_genuchten_n=1.0), r"van Genuchten exponent n must be > 1\.0"),
    ("n < 1", dict(van_genuchten_n=0.8), r"van Genuchten exponent n must be > 1\.0"),
    ("zero alpha_vg", dict(alpha_vg_inv_kpa=0.0), r"van Genuchten alpha_vg \(kPa\^-1\) must be strictly positive"),
    ("negative alpha_vg", dict(alpha_vg_inv_kpa=-0.05), r"van Genuchten alpha_vg \(kPa\^-1\) must be strictly positive"),
    ("zero beta", dict(slope_beta_deg=0.0), r"Slope inclination beta \(deg\) must lie in \(0, 90\)"),
    ("vertical beta", dict(slope_beta_deg=90.0), r"Slope inclination beta \(deg\) must lie in \(0, 90\)"),
    ("zero phi'", dict(friction_phi_eff_deg=0.0), r"Drained friction angle phi' \(deg\) must lie in \(0, 90\)"),
    ("vertical phi'", dict(friction_phi_eff_deg=90.0), r"Drained friction angle phi' \(deg\) must lie in \(0, 90\)"),
    ("zero gamma", dict(unit_weight_gamma_kn_m3=0.0), r"Unit weight gamma and slip-plane depth z must be strictly positive"),
    ("negative depth", dict(slip_depth_z_m=-0.5), r"Unit weight gamma and slip-plane depth z must be strictly positive"),
    ("negative cohesion", dict(cohesion_c_eff_kpa=-1.0), r"Effective cohesion c' must be non-negative"),
    ("NaN suction", dict(matric_suction_psi_kpa=float("nan")), r"finite non-boolean numbers"),
    ("Inf suction", dict(matric_suction_psi_kpa=float("inf")), r"finite non-boolean numbers"),
    ("boolean suction", dict(matric_suction_psi_kpa=bool(1)), r"finite non-boolean numbers"),
)


PEAK_REJECTION_CASES: tuple[tuple[str, tuple[Any, Any], str], ...] = (
    ("n < 2 peak", (0.02, 1.60), r"exists only for van Genuchten n > 2\.0"),
    ("n == 2 peak", (0.02, 2.0), r"exists only for van Genuchten n > 2\.0"),
    ("zero alpha_vg peak", (0.0, 2.68), r"alpha_vg \(kPa\^-1\) must be strictly positive"),
    ("negative alpha_vg peak", (-0.1, 2.68), r"alpha_vg \(kPa\^-1\) must be strictly positive"),
    ("bool alpha_vg peak", (bool(1), 2.68), r"finite non-boolean numbers"),
    ("NaN n peak", (0.145, float("nan")), r"finite non-boolean numbers"),
)

CRIT_REJECTION_CASES: tuple[tuple[str, dict[str, Any], str], ...] = (
    ("n > 2 bisection", dict(van_genuchten_n=2.68), r"requires 1\.0 < van_genuchten_n <= 2\.0"),
    ("n == 1 bisection", dict(van_genuchten_n=1.0), r"requires 1\.0 < van_genuchten_n <= 2\.0"),
    ("bool n bisection", dict(van_genuchten_n=bool(1)), r"finite non-boolean numbers"),
    ("zero upper_psi bisection", dict(upper_psi_kpa=0.0), r"upper_psi_kpa must be a finite positive"),
    ("unbracketed gentle slope FS(0) > 1", dict(slope_beta_deg=24.0), r"not bracketed on \[0, upper_psi_kpa\]"),
    ("unbracketed low upper_psi FS(hi) < 1", dict(upper_psi_kpa=1.0), r"not bracketed on \[0, upper_psi_kpa\]"),
)


def _check_bounds_rejections() -> bool:
    for _label, kw, expected_pattern in BOUND_REJECTION_CASES:
        try:
            evaluate_unsaturated_slope(**kw)
            return False
        except ValueError as exc:
            if not re.search(expected_pattern, str(exc)):
                return False
    for _label, args, expected_pattern in PEAK_REJECTION_CASES:
        try:
            compute_sand_peak_suction_kpa(*args)
            return False
        except ValueError as exc:
            if not re.search(expected_pattern, str(exc)):
                return False
    for _label, kw, expected_pattern in CRIT_REJECTION_CASES:
        try:
            compute_critical_suction_kpa(**kw)
            return False
        except ValueError as exc:
            if not re.search(expected_pattern, str(exc)):
                return False
    return bool(1)


def run_verification(planted_defect: bool = False) -> dict[str, Any]:
    nominal = evaluate_unsaturated_slope(planted_defect=planted_defect)
    saturated = evaluate_unsaturated_slope(matric_suction_psi_kpa=0.0, planted_defect=planted_defect)
    saturated_gentle = evaluate_unsaturated_slope(
        matric_suction_psi_kpa=0.0, slope_beta_deg=24.0, planted_defect=planted_defect
    )
    near_onset = evaluate_unsaturated_slope(matric_suction_psi_kpa=2.0, planted_defect=planted_defect)
    dry_loam = evaluate_unsaturated_slope(matric_suction_psi_kpa=120.0, planted_defect=planted_defect)
    psi_peak_sand = compute_sand_peak_suction_kpa(0.145, 2.68)
    clean_sand_peak = evaluate_unsaturated_slope(
        matric_suction_psi_kpa=psi_peak_sand,
        slope_beta_deg=36.0,
        alpha_vg_inv_kpa=0.145,
        van_genuchten_n=2.68,
        unit_weight_gamma_kn_m3=18.0,
        cohesion_c_eff_kpa=0.0,
        friction_phi_eff_deg=32.0,
        slip_depth_z_m=2.0,
        planted_defect=planted_defect,
    )
    clean_sand_dry = evaluate_unsaturated_slope(
        matric_suction_psi_kpa=40.0,
        slope_beta_deg=36.0,
        alpha_vg_inv_kpa=0.145,
        van_genuchten_n=2.68,
        unit_weight_gamma_kn_m3=18.0,
        cohesion_c_eff_kpa=0.0,
        friction_phi_eff_deg=32.0,
        slip_depth_z_m=2.0,
        planted_defect=planted_defect,
    )
    clean_sand_dry_chi1_ref = evaluate_unsaturated_slope(
        matric_suction_psi_kpa=40.0,
        slope_beta_deg=36.0,
        alpha_vg_inv_kpa=0.145,
        van_genuchten_n=2.68,
        unit_weight_gamma_kn_m3=18.0,
        cohesion_c_eff_kpa=0.0,
        friction_phi_eff_deg=32.0,
        slip_depth_z_m=2.0,
        planted_defect=bool(1),
    )
    psi_crit_loam = compute_critical_suction_kpa()

    pinned_failures: list[str] = []
    if not planted_defect:
        for label, got, want, tol in (
            ("loam m = 1 - 1/1.60", nominal["van_genuchten_m"], 0.375, 1e-9),
            ("nominal S_e", nominal["exact_effective_saturation_se"], 0.904, 5e-4),
            ("nominal K_r", nominal["exact_relative_conductivity_kr"], 0.1662, 5e-5),
            ("nominal sigma_s", nominal["exact_suction_stress_kpa"], -21.69, 5e-3),
            ("nominal sigma'_n", nominal["exact_effective_normal_stress_kpa"], 47.81, 5e-3),
            ("nominal tau", nominal["exact_shear_demand_kpa"], 17.62, 5e-3),
            ("nominal FS", nominal["exact_factor_of_safety"], 1.557, 5e-4),
            ("wetting psi=2 K_r", near_onset["exact_relative_conductivity_kr"], 0.7308, 5e-5),
            ("wetting psi=2 sigma_s", near_onset["exact_suction_stress_kpa"], -2.00, 5e-3),
            ("wetting psi=2 FS", near_onset["exact_factor_of_safety"], 0.962, 5e-4),
            ("loam critical suction FS=1.0", psi_crit_loam, 3.27, 5e-3),
            ("saturated psi=0 FS at 34 deg", saturated["exact_factor_of_safety"], 0.902, 5e-4),
            ("saturated psi=0 FS at 24 deg", saturated_gentle["exact_factor_of_safety"], 1.336, 5e-4),
            ("dry loam psi=120 sigma_s", dry_loam["exact_suction_stress_kpa"], -65.34, 5e-3),
            ("clean sand psi_peak", psi_peak_sand, 7.964, 5e-4),
            ("clean sand peak sigma_s", clean_sand_peak["exact_suction_stress_kpa"], -4.52, 5e-3),
            ("clean sand peak FS", clean_sand_peak["exact_factor_of_safety"], 1.025, 5e-4),
            ("clean sand dry S_e", clean_sand_dry["exact_effective_saturation_se"], 0.052, 5e-4),
            ("clean sand dry sigma_s", clean_sand_dry["exact_suction_stress_kpa"], -2.08, 5e-3),
            ("clean sand dry FS", clean_sand_dry["exact_factor_of_safety"], 0.936, 5e-4),
            ("chi=1 defect sigma_s at 40 kPa", clean_sand_dry_chi1_ref["exact_suction_stress_kpa"], -40.00, 5e-3),
            ("chi=1 defect FS at 40 kPa", clean_sand_dry_chi1_ref["exact_factor_of_safety"], 2.320, 5e-4),
            ("cm H2O per kPa (1000 / 98.0665)", 1000.0 / 98.0665, 10.197, 5e-4),
        ):
            if abs(got - want) > tol:
                pinned_failures.append(f"{label}: got {got:.6f}, expected {want} (tol {tol})")

    checks = {
        "nominal_se_0_904": abs(nominal["exact_effective_saturation_se"] - 0.904) <= 5e-4,
        "nominal_kr_0_1662": abs(nominal["exact_relative_conductivity_kr"] - 0.1662) <= 5e-5,
        "nominal_suction_stress_neg_21_69": abs(nominal["exact_suction_stress_kpa"] - (-21.69)) <= 5e-3,
        "nominal_fs_1_557": (
            abs(nominal["exact_factor_of_safety"] - 1.557) <= 5e-4
            and nominal["slope_pass"]
            and nominal["regime"] == "ABOVE LIMIT EQUILIBRIUM (FS >= 1.2, model)"
        ),
        "saturated_psi_0_kr_1_and_unstable": (
            abs(saturated["exact_effective_saturation_se"] - 1.0) <= 1e-9
            and abs(saturated["exact_relative_conductivity_kr"] - 1.0) <= 1e-9
            and abs(saturated["exact_suction_stress_kpa"]) <= 1e-9
            and abs(saturated["exact_factor_of_safety"] - 0.902) <= 5e-4
            and (not saturated["slope_pass"])
        ),
        "saturated_gentle_beta_24_above_1_2": (
            saturated_gentle["exact_factor_of_safety"] > 1.2
            and abs(saturated_gentle["exact_factor_of_safety"] - 1.336) <= 5e-4
        ),
        "unsaturated_wetting_collapse_at_psi_2": (
            abs(near_onset["exact_relative_conductivity_kr"] - 0.7308) <= 5e-5
            and abs(near_onset["exact_suction_stress_kpa"] - (-2.00)) <= 5e-3
            and abs(near_onset["exact_factor_of_safety"] - 0.962) <= 5e-4
            and (not near_onset["slope_pass"])
        ),
        "silty_loam_monotonic_suction_n_1_60": (
            abs(dry_loam["exact_suction_stress_kpa"] - (-65.34)) <= 5e-3
            and abs(dry_loam["exact_suction_stress_kpa"]) > abs(nominal["exact_suction_stress_kpa"])
        ),
        "clean_sand_non_monotonic_peak_7_96kpa": (
            abs(psi_peak_sand - 7.964) <= 5e-4
            and abs(clean_sand_peak["exact_suction_stress_kpa"] - (-4.52)) <= 5e-3
            and abs(clean_sand_peak["exact_factor_of_safety"] - 1.025) <= 5e-4
            and abs(clean_sand_peak["exact_suction_stress_kpa"]) > abs(clean_sand_dry["exact_suction_stress_kpa"])
        ),
        "clean_sand_dry_40kpa_desaturated_unstable": (
            abs(clean_sand_dry["exact_effective_saturation_se"] - 0.052) <= 5e-4
            and abs(clean_sand_dry["exact_suction_stress_kpa"] - (-2.08)) <= 5e-3
            and abs(clean_sand_dry["exact_factor_of_safety"] - 0.936) <= 5e-4
            and (not clean_sand_dry["slope_pass"])
        ),
        "all_printed_page_values_within_tolerance": len(pinned_failures) == 0,
        "invalid_bounds_raise_value_error": _check_bounds_rejections(),
    }
    ok = all(checks.values())
    return {
        "status": "PASS" if ok else "FAIL",
        "folio_id": "E.14",
        "planted_defect": planted_defect,
        "nominal": nominal,
        "saturated": saturated,
        "saturated_gentle_beta_24": saturated_gentle,
        "near_onset_psi_2": near_onset,
        "dry_loam_psi_120": dry_loam,
        "loam_critical_suction_kpa": round(psi_crit_loam, 4),
        "clean_sand_psi_peak_kpa": round(psi_peak_sand, 4),
        "clean_sand_peak": clean_sand_peak,
        "clean_sand_dry_40kpa": clean_sand_dry,
        "clean_sand_dry_40kpa_chi1_defect": clean_sand_dry_chi1_ref,
        "pinned_failures": pinned_failures,
        "checks": checks,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Folio E.14 Unsaturated Soil Suction Stress & Slope Stability.")
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Force Bishop chi = 1.0 (linear Terzaghi suction extrapolation) instead of chi = S_e (must fail)",
    )
    parser.add_argument("--json", action="store_true", help="Pretty-print JSON output")
    args = parser.parse_args(sys.argv[1:] if argv is None else argv)

    report = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(report, indent=2 if args.json else None))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
