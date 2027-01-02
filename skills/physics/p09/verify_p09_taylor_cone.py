#!/usr/bin/env python3
"""Offline stdlib verifier for Folio P.09: Taylor cone (49.29 deg), Ganan-Calvo scaling, and Rayleigh limit."""
from __future__ import annotations

import argparse
import json
import math
from typing import Any

EPS0_F_M = 8.8541878128e-12
ELEM_CHARGE_C = 1.602176634e-19
RHO_WATER_KG_M3 = 1000.0
GAMMA_WATER_N_M = 0.072
EPS_R_WATER = 80.0
D_REF_UM = 2.42
Q_REF_UL_MIN = 1.20
K_REF_S_M = 0.45
ASSUMED_Q_OVER_QR = 0.68
WINDOW_MIN_UM = 1.5
WINDOW_MAX_UM = 3.5


def legendre_half_series(x: float) -> float:
    """Evaluate P_{1/2}(x) via 2F1(-1/2, 3/2; 1; (1 - x) / 2) for x in (-1, 1]."""
    z = 0.5 * (1.0 - x)
    if not (0.0 <= z < 1.0):
        raise ValueError(f"argument outside series range: {x}")
    term = 1.0
    total = 1.0
    n = 0
    while abs(term) > 1e-16 and n < 20000:
        term *= (-0.5 + n) * (1.5 + n) / ((1.0 + n) ** 2) * z
        total += term
        n += 1
    return total


def legendre_half_elliptic(theta_rad: float, panels: int = 1600) -> float:
    """Independent Mehler-Dirichlet integral with smooth elliptic substitution.

    Substituting sin(phi/2) = sin(theta/2) * cos(u) cancels the 1/sqrt(cos phi - cos theta)
    endpoint factor analytically:
        P_{1/2}(cos theta) = (2 / pi) * integral_0^{pi/2} (1 - 2 k^2 cos^2 u) / sqrt(1 - k^2 cos^2 u) du,
    where k = sin(theta / 2).
    """
    if not (0.0 <= theta_rad < math.pi):
        raise ValueError(f"theta_rad outside [0, pi): {theta_rad}")
    k2 = math.sin(0.5 * theta_rad) ** 2
    h = (0.5 * math.pi) / panels
    acc = 0.0
    for i in range(panels):
        u = (i + 0.5) * h
        c2 = math.cos(u) ** 2
        val = k2 * c2
        acc += (1.0 - 2.0 * val) / math.sqrt(1.0 - val)
    return (2.0 / math.pi) * acc * h


def solve_taylor_theta0_deg(eval_fn) -> float:
    """Bisect P_{1/2}(cos theta_0) = 0 on [120 deg, 140 deg]."""
    lo, hi = 120.0, 140.0
    f_lo = eval_fn(lo)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        f_mid = eval_fn(mid)
        if f_lo * f_mid <= 0.0:
            hi = mid
        else:
            lo = mid
            f_lo = f_mid
    return 0.5 * (lo + hi)


def ganan_calvo_bare_um(
    q_ul_min: float,
    k_s_m: float,
    rho_kg_m3: float = RHO_WATER_KG_M3,
    gamma_n_m: float = GAMMA_WATER_N_M,
    *,
    omit_unit_conversion: bool = False,
) -> float:
    """Bare Ganan-Calvo length scale (rho * eps0 * Q^3 / (gamma * K))^(1/6) in micrometers."""
    if not (q_ul_min > 0.0 and k_s_m > 0.0 and rho_kg_m3 > 0.0 and gamma_n_m > 0.0):
        raise ValueError("flow rate, conductivity, density, and surface tension must be positive")
    q_val = q_ul_min if omit_unit_conversion else (q_ul_min * 1.0e-9 / 60.0)
    return ((rho_kg_m3 * EPS0_F_M * (q_val ** 3)) / (gamma_n_m * k_s_m)) ** (1.0 / 6.0) * 1.0e6


def page_drop_um(q_ul_min: float, k_s_m: float, *, planted_defect: bool = False) -> float:
    """Rescaled reference droplet diameter matching solvers.mjs for Folio P.09.

    When planted_defect=True (used only by --planted-defect negative-control runs), replaces the
    Q^(1/2) exponent with Q^(1/3) so walkthrough parity and window checks must fail.
    """
    if not (q_ul_min > 0.0 and k_s_m > 0.0):
        raise ValueError("flow rate and conductivity must be positive")
    q_exp = (1.0 / 3.0) if planted_defect else 0.5
    return D_REF_UM * ((q_ul_min / Q_REF_UL_MIN) ** q_exp) * ((K_REF_S_M / max(0.04, k_s_m)) ** (1.0 / 6.0))


def rayleigh_charge_limit_c(
    diameter_um: float,
    gamma_n_m: float = GAMMA_WATER_N_M,
    *,
    planted_defect: bool = False,
) -> float:
    """Rayleigh fission charge limit q_R = 8 * pi * sqrt(eps0 * gamma * R^3) in coulombs.

    When planted_defect=True (negative-control mode), substitutes diameter D = 2*R in place of
    radius R, inflating q_R by 2^(3/2) so super-Rayleigh fission rejection checks must fail.
    """
    if not (diameter_um > 0.0 and gamma_n_m > 0.0):
        raise ValueError("diameter and surface tension must be positive")
    length_m = (diameter_um * 1.0e-6) if planted_defect else (0.5 * diameter_um * 1.0e-6)
    return 8.0 * math.pi * math.sqrt(EPS0_F_M * gamma_n_m * (length_m ** 3))


def charge_relaxation_ns(k_s_m: float, eps_r: float = EPS_R_WATER) -> float:
    """Charge relaxation time tau_e = eps_r * eps0 / K in nanoseconds."""
    if k_s_m <= 0.0:
        raise ValueError("conductivity must be positive")
    return (eps_r * EPS0_F_M / k_s_m) * 1.0e9


def capillary_time_ns(
    diameter_um: float,
    rho_kg_m3: float = RHO_WATER_KG_M3,
    gamma_n_m: float = GAMMA_WATER_N_M,
) -> float:
    """Capillary breakup time t_c = sqrt(rho * R^3 / gamma) in nanoseconds."""
    radius_m = 0.5 * diameter_um * 1.0e-6
    return math.sqrt(rho_kg_m3 * (radius_m ** 3) / gamma_n_m) * 1.0e9


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    failures: list[str] = []

    theta0_series = solve_taylor_theta0_deg(lambda deg: legendre_half_series(math.cos(math.radians(deg))))
    theta0_elliptic = solve_taylor_theta0_deg(lambda deg: legendre_half_elliptic(math.radians(deg)))
    alpha_t = 180.0 - theta0_series
    if abs(theta0_series - theta0_elliptic) > 1e-8:
        failures.append(f"series vs elliptic root mismatch: {theta0_series:.8f} vs {theta0_elliptic:.8f}")
    if abs(theta0_series - 130.709911) > 1e-4 or abs(alpha_t - 49.290089) > 1e-4:
        failures.append(f"Taylor cone angle mismatch: theta0={theta0_series:.6f}, alpha={alpha_t:.6f}")

    # Negative control 1: evaluating P_{1/2}(cos(alpha_T)) instead of P_{1/2}(cos(pi - alpha_T)) is nonzero.
    wrong_internal_angle_val = legendre_half_series(math.cos(math.radians(alpha_t)))
    if abs(wrong_internal_angle_val - 0.8617) > 0.002:
        failures.append(f"internal-angle negative control unexpected: {wrong_internal_angle_val:.6f}")

    # Bare Ganan-Calvo water scale vs wrong-unit negative control.
    bare_um = ganan_calvo_bare_um(Q_REF_UL_MIN, K_REF_S_M)
    if abs(bare_um - 0.360260) > 1e-4:
        failures.append(f"bare Ganan-Calvo water scale mismatch: {bare_um:.6f} um")
    wrong_unit_um = ganan_calvo_bare_um(Q_REF_UL_MIN, K_REF_S_M, omit_unit_conversion=True)
    if wrong_unit_um / bare_um < 2.0e5:
        failures.append("wrong-unit negative control did not diverge as expected")

    # Walkthrough parity and window bounds (affected by planted_defect Q^(1/3) exponent).
    walkthrough_checks = {
        "q0.2_k0.45": (page_drop_um(0.20, 0.45, planted_defect=planted_defect), 0.99),
        "q5.0_k0.45": (page_drop_um(5.00, 0.45, planted_defect=planted_defect), 4.94),
        "q1.2_k0.05": (page_drop_um(1.20, 0.05, planted_defect=planted_defect), 3.49),
        "q1.2_k1.50": (page_drop_um(1.20, 1.50, planted_defect=planted_defect), 1.98),
    }
    for key, (got, exp) in walkthrough_checks.items():
        if abs(round(got, 2) - exp) > 1e-9:
            failures.append(f"walkthrough {key} mismatch: got {got:.4f} um, expected {exp:.2f} um")

    inside_q = [
        round(0.2 + 0.1 * i, 1)
        for i in range(49)
        if WINDOW_MIN_UM <= page_drop_um(0.2 + 0.1 * i, K_REF_S_M, planted_defect=planted_defect) <= WINDOW_MAX_UM
    ]
    if not inside_q or (inside_q[0], inside_q[-1]) != (0.5, 2.5):
        failures.append(f"1.5-3.5 um window mismatch on 0.1 uL/min grid: {inside_q[:2]}..{inside_q[-2:]}")

    # Rayleigh charge limit and diameter-instead-of-radius defect check.
    q_r_c = rayleigh_charge_limit_c(D_REF_UM, planted_defect=planted_defect)
    q_r_expected_c = 2.670906e-14
    if abs(q_r_c - q_r_expected_c) / q_r_expected_c > 1e-4:
        failures.append(f"Rayleigh limit mismatch: got {q_r_c:.6e} C, expected {q_r_expected_c:.6e} C")
    q_r_wrong_diam_c = rayleigh_charge_limit_c(D_REF_UM, planted_defect=True)
    if abs(q_r_wrong_diam_c / q_r_expected_c - (2.0 ** 1.5)) > 1e-4:
        failures.append("diameter-vs-radius Rayleigh negative control ratio mismatch")
    # A super-Rayleigh droplet (1.50 * q_R_true) must be rejected by the true limit.
    super_rayleigh_q = 1.50 * q_r_expected_c
    if super_rayleigh_q <= q_r_c:
        failures.append("super-Rayleigh droplet falsely classified as stable")

    # Charge relaxation time vs capillary time (conducting cone-jet regime tau_e << t_c).
    tau_e_ref_ns = charge_relaxation_ns(K_REF_S_M)
    tau_e_min_ns = charge_relaxation_ns(1.50)
    tau_e_max_ns = charge_relaxation_ns(0.05)
    t_c_ref_ns = capillary_time_ns(D_REF_UM)
    if not (0.4 < tau_e_min_ns < tau_e_ref_ns < tau_e_max_ns < 20.0 and tau_e_max_ns < 0.2 * t_c_ref_ns):
        failures.append(
            f"time-scale hierarchy failed: tau_e=[{tau_e_min_ns:.2f}, {tau_e_max_ns:.2f}] ns, t_c={t_c_ref_ns:.2f} ns"
        )

    return {
        "status": "PASS" if not failures else "FAIL",
        "folio_id": "P.09",
        "failures": failures,
        "taylor_theta0_deg": round(theta0_series, 6),
        "taylor_theta0_elliptic_deg": round(theta0_elliptic, 6),
        "taylor_half_angle_deg": round(alpha_t, 6),
        "negative_control_p_half_at_internal_angle": round(wrong_internal_angle_val, 6),
        "bare_ganan_calvo_water_um": round(bare_um, 6),
        "reference_drop_um": D_REF_UM,
        "window_q_ul_min_at_k045": [inside_q[0], inside_q[-1]] if inside_q else [],
        "rayleigh_limit_c_at_2p42um": q_r_c,
        "rayleigh_limit_elementary_charges": round(q_r_c / ELEM_CHARGE_C, 1),
        "assumed_charge_ratio": ASSUMED_Q_OVER_QR,
        "tau_e_ns_at_k045": round(tau_e_ref_ns, 3),
        "tau_e_ns_slider_range": [round(tau_e_min_ns, 3), round(tau_e_max_ns, 3)],
        "capillary_time_ns_at_2p42um": round(t_c_ref_ns, 2),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--planted-defect", action="store_true", help="Inject Q^(1/3) and diameter-for-radius defects.")
    args = ap.parse_args(argv)
    report = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(report, ensure_ascii=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
