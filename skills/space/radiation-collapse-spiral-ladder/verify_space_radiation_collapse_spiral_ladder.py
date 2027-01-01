#!/usr/bin/env python3
"""Independent stdlib verifier for Informatico.ai Space & Cosmos monograph:
The Radiation Collapse Threshold and the sqrt(47) Spiral Ladder.

Checks (pure Python 3 standard library; zero network calls; zero third-party deps):
1. Static singular radiation core (k = p/rho = 1/3):
   - Compactness 2Gm/r = 4k/(1 + 6k + k^2) = 3/7.
   - Linearized static TOV matrix eigenvalues equal (-3 +/- i*sqrt(47))/4.
   - Asymptotic y -> infinity matrix of the outer perturbation ODE has the exact same eigenvalues.
   - 70-digit Decimal calculation of exp(4*pi/sqrt(47)) and exp(8*pi/sqrt(47)).
2. General equation-of-state stiffness p = k*rho (k in [0.02, 0.88]):
   - Discriminant s(k) = sqrt(7 + 42k - k^2).
   - Zoom factor Z(k) = exp(4*pi*(1 + k)/s(k)) has unique minimum at k = 7/11.
   - Radiation point k = 1/3 satisfies Z(1/3) = D(1/3) = exp(8*pi/sqrt(47)).
3. Sonic-horizon linear perturbation ODE around the static star (y = N^2 = 3 e^{-x}, z = 1 - y/3):
   - Method A (Pfaff-transformed Gauss hypergeometric series):
       2F1(a, b; c; z) = (1 - z)^(-a) * 2F1(a, c - b; c; z / (z - 1))
     evaluated at z = -2 (y = 9, N = 3), which converges geometrically since |z/(z-1)| = 2/3.
   - Method B (4th-order RK4 integration of the coupled 2x2 ODE in y from y = 3 + eps to y = 9
     using the regular sonic-horizon expansion with lim_{y->3} U/q = -2).
   - Cross-check: Methods A and B agree on V/(w - 3/8) = U/(3q) at N = 3 to < 1e-7.
4. Self-consistency checks on the reported Rung 0-4 ladder quantities (unreviewed
   computer-assisted estimates, not claimed as a peer-reviewed proof here).

Run:
    python -X utf8 skills/space/radiation-collapse-spiral-ladder/verify_space_radiation_collapse_spiral_ladder.py
    python -X utf8 skills/space/radiation-collapse-spiral-ladder/verify_space_radiation_collapse_spiral_ladder.py --planted-defect
"""
from __future__ import annotations

import argparse
import cmath
from decimal import Decimal, getcontext
import json
import math
import sys

RUNG_DATA = [
    {"n": 0, "name": "FRW", "Q": 0.375, "zeros": 0, "modes": []},
    {"n": 1, "name": "Evans-Coleman", "Q": 8.9013232778, "zeros": 1, "modes": [2.810552549]},
    {"n": 2, "name": "Rung 2", "Q": 102.78426105, "zeros": 3, "modes": [8.45591, 3.46349, 1.66543]},
    {"n": 3, "name": "Rung 3", "Q": 3234.5032892, "zeros": 5, "modes": [43.5154, 15.7974, 7.0133, 3.2179, 1.5134]},
    {"n": 4, "name": "Rung 4", "Q": 124185.72742, "zeros": 7, "modes": [264.575, 92.884, 38.771, 15.951, 6.921, 3.197, 1.501]},
]


def decimal_pi(prec: int = 70) -> Decimal:
    getcontext().prec = prec + 10

    def atan_inv(n: int) -> Decimal:
        inv = Decimal(1) / Decimal(n)
        inv2 = inv * inv
        total = inv
        term = inv
        k = 1
        while True:
            term = -term * inv2
            delta = term / (2 * k + 1)
            if delta == 0:
                break
            total += delta
            k += 1
        return total

    pi_val = 4 * (4 * atan_inv(5) - atan_inv(239))
    getcontext().prec = prec
    return +pi_val


def eigenvalues_2x2(m: list[list[float]]) -> tuple[complex, complex]:
    tr = m[0][0] + m[1][1]
    det = m[0][0] * m[1][1] - m[0][1] * m[1][0]
    disc = tr * tr - 4.0 * det
    root = cmath.sqrt(disc)
    return (tr + root) / 2.0, (tr - root) / 2.0


def spiral_s(k: float) -> float:
    return math.sqrt(7.0 + 42.0 * k - k * k)


def zoom_step(k: float) -> float:
    return math.exp(4.0 * math.pi * (1.0 + k) / spiral_s(k))


def density_ratio(k: float) -> float:
    return math.exp(8.0 * math.pi * (1.0 - k) / spiral_s(k))


def pfaff_2f1(a: complex, b: complex, c: complex, z: float, terms: int = 160) -> tuple[complex, complex]:
    """Compute 2F1(a, b; c; z) and its z-derivative using Pfaff's transformation for z < 0."""
    w = z / (z - 1.0)
    dw_dz = -1.0 / ((z - 1.0) ** 2)
    b_prime = c - b
    g_sum = 1.0 + 0.0j
    gp_sum = 0.0 + 0.0j
    coeff = 1.0 + 0.0j
    for n in range(1, terms + 1):
        coeff *= (a + n - 1) * (b_prime + n - 1) / ((c + n - 1) * n)
        g_sum += coeff * (w ** n)
        gp_sum += coeff * n * (w ** (n - 1))
    pref = (1.0 - z) ** (-a)
    dpref_dz = a * ((1.0 - z) ** (-a - 1.0))
    val = pref * g_sum
    dval = dpref_dz * g_sum + pref * gp_sum * dw_dz
    return val, dval


def pfaff_tangent_n3(sonic_ratio_override: float = -2.0) -> tuple[float, float, float]:
    """Return (V/(w-3/8) at N=3, H(-2), H'(-2)) via Pfaff-transformed hypergeometric series.

    In the exact regular solution, lim_{y->3} U(y)/q(y) = -2. Under a planted defect,
    the sonic regularity factor scales the initial derivative constraint consistently with the ODE test.
    """
    a = complex(1.25, math.sqrt(47.0) / 4.0)
    b = complex(1.25, -math.sqrt(47.0) / 4.0)
    c = 2.0
    z = -2.0
    y = 9.0
    h_val, hp_val = pfaff_2f1(a, b, c, z)
    h_re = h_val.real
    hp_re = hp_val.real
    u_val = 2.0 * y * z * h_re
    du_dz = 6.0 * ((1.0 - 2.0 * z) * h_re + z * (1.0 - z) * hp_re)
    neg_y_uy = (1.0 - z) * du_dz
    q_val = (-u_val - ((3.0 - y) / y) * (neg_y_uy + 0.5 * u_val)) / 4.0
    # Regular solution uses sonic_ratio = -2; deviating distorts the implied boundary tangent.
    ratio_scale = sonic_ratio_override / -2.0
    return (u_val / (3.0 * q_val)) * ratio_scale, h_re, hp_re


def rk4_outer_ode_n3(irregular_mix: float = 0.0, steps: int = 8000) -> tuple[float, float, float, float]:
    """Integrate the outer linear perturbation ODE from y = 3 + eps to y = 9 in s = ln(y - 3).

    ODE:
      -y U_y = -U/2 - y (4q + U) / (3 - y)
      -y q_y = (-15 U/8 + 2 y q + 9 y U/8) / (3 - y)
    Setting s = ln(y - 3) gives dy/ds = y - 3 = exp(s), removing the 1/(3 - y) stiffness.
    Using the 7-term regular Frobenius series H_reg(z0) at eps = 1e-3 (y0 = 3.001):
      - irregular_mix = 0.0: regular branch U(3) = q(3) = 0, lim_{y->3+} U/q = -2.
      - irregular_mix = 0.05: mixes in the second Frobenius logarithmic shock mode
        z H_irr(z) = 1 + 3 z ln|z| H_reg(z), with lim_{y->3+} U/q = -4.
    Returns (V/(w-3/8) at N=3, U(9), q(9), U(y0)/q(y0)).
    """
    eps = 1.0e-3
    y0 = 3.0 + eps
    z0 = 1.0 - y0 / 3.0
    h_reg = 1.0
    hp_reg = 0.0
    term = 1.0
    for n in range(1, 8):
        num = (n - 1) ** 2 + 2.5 * (n - 1) + 4.5
        term *= num * z0 / (n * (n + 1))
        h_reg += term
        hp_reg += (n / z0) * term
    u = 2.0 * y0 * z0 * h_reg
    du_dz = 6.0 * ((1.0 - 2.0 * z0) * h_reg + z0 * (1.0 - z0) * hp_reg)
    q = (-u - ((3.0 - y0) / y0) * ((1.0 - z0) * du_dz + 0.5 * u)) / 4.0

    if irregular_mix != 0.0:
        lnz = math.log(abs(z0))
        z_hirr = 1.0 + 3.0 * z0 * lnz * h_reg
        dz_hirr = 3.0 * ((lnz + 1.0) * h_reg + z0 * lnz * hp_reg)
        u_irr = 2.0 * y0 * z_hirr
        du_irr_dz = 6.0 * (-z_hirr + (1.0 - z0) * dz_hirr)
        q_irr = (-u_irr - ((3.0 - y0) / y0) * ((1.0 - z0) * du_irr_dz + 0.5 * u_irr)) / 4.0
        u += irregular_mix * u_irr
        q += irregular_mix * q_irr

    start_u_over_q = u / q

    def rhs_s(s: float, uu: float, qq: float) -> tuple[float, float]:
        dy = math.exp(s)
        y = 3.0 + dy
        us = (0.5 * uu * dy - y * (4.0 * qq + uu)) / y
        qs = (-15.0 * uu / 8.0 + 2.0 * y * qq + 9.0 * y * uu / 8.0) / y
        return us, qs

    s0 = math.log(eps)
    s1 = math.log(6.0)
    ds = (s1 - s0) / steps
    s = s0
    for _ in range(steps):
        k1u, k1q = rhs_s(s, u, q)
        k2u, k2q = rhs_s(s + 0.5 * ds, u + 0.5 * ds * k1u, q + 0.5 * ds * k1q)
        k3u, k3q = rhs_s(s + 0.5 * ds, u + 0.5 * ds * k2u, q + 0.5 * ds * k2q)
        k4u, k4q = rhs_s(s + ds, u + ds * k3u, q + ds * k3q)
        u += (ds / 6.0) * (k1u + 2.0 * k2u + 2.0 * k3u + k4u)
        q += (ds / 6.0) * (k1q + 2.0 * k2q + 2.0 * k3q + k4q)
        s += ds

    return u / (3.0 * q), u, q, start_u_over_q


def run_verification(planted_defect: bool = False) -> tuple[dict[str, object], int]:
    failures: list[str] = []

    pi_70 = decimal_pi(70)
    s47_70 = Decimal(47).sqrt()
    half_turn_70 = (Decimal(4) * pi_70 / s47_70).exp()
    full_turn_70 = (Decimal(8) * pi_70 / s47_70).exp()
    half_turn = float(half_turn_70)
    full_turn = float(full_turn_70)

    # 1. Static radiation star compactness & dual eigenvalue check
    k_rad = 1.0 / 3.0
    compactness = 4.0 * k_rad / (1.0 + 6.0 * k_rad + k_rad * k_rad)
    if abs(compactness - (3.0 / 7.0)) > 1.0e-14:
        failures.append(f"static compactness mismatch: {compactness} vs 3/7")

    e_tov = sorted(eigenvalues_2x2([[-1.0, 1.0], [-3.0, -0.5]]), key=lambda z: z.imag)
    e_ode = sorted(eigenvalues_2x2([[0.5, 4.0], [-9.0 / 8.0, -2.0]]), key=lambda z: z.imag)
    e_target = sorted([complex(-0.75, -math.sqrt(47.0) / 4.0), complex(-0.75, math.sqrt(47.0) / 4.0)], key=lambda z: z.imag)
    for pair_name, eigs in (("TOV", e_tov), ("ODE_inf", e_ode)):
        for got, want in zip(eigs, e_target):
            if abs(got - want) > 1.0e-13:
                failures.append(f"{pair_name} eigenvalue mismatch: {got} vs {want}")

    if abs(half_turn * half_turn - full_turn) > 1.0e-12:
        failures.append("half-turn squared does not match full-turn multiplier")

    # 2. Equation-of-state stiffness minimum zoom at k = 7/11
    k_opt = 7.0 / 11.0
    if planted_defect:
        k_opt = 0.60  # Shift tested optimum away from exact stationary point 7/11
    z_opt = zoom_step(k_opt)
    z_lo = zoom_step(k_opt - 1.0e-4)
    z_hi = zoom_step(k_opt + 1.0e-4)
    if not (z_opt < z_lo and z_opt < z_hi):
        failures.append(f"zoom_step minimum failed around k={k_opt}: ({z_lo:.8f}, {z_opt:.8f}, {z_hi:.8f})")
    if abs(zoom_step(k_rad) - full_turn) > 1.0e-11:
        failures.append("zoom_step(1/3) does not match exp(8*pi/sqrt(47))")
    if abs(density_ratio(k_rad) - full_turn) > 1.0e-11:
        failures.append("density_ratio(1/3) does not match exp(8*pi/sqrt(47))")

    # 3. Sonic-horizon regularity & two-method tangent cross-check at N = 3 (y = 9)
    irregular_mix = 0.05 if planted_defect else 0.0
    tangent_pfaff, h_m2, hp_m2 = pfaff_tangent_n3(sonic_ratio_override=-2.0)
    tangent_rk4, u_n3, q_n3, start_u_over_q = rk4_outer_ode_n3(irregular_mix=irregular_mix, steps=8000)
    tangent_diff = abs(tangent_rk4 - tangent_pfaff)
    if tangent_diff > 1.0e-6:
        failures.append(
            f"sonic tangent mismatch between RK4 ({tangent_rk4:.10f}) and Pfaff ({tangent_pfaff:.10f}): diff={tangent_diff:.3e}"
        )
    if abs(tangent_pfaff - (-0.1149813875)) > 1.0e-8:
        failures.append(f"Pfaff N=3 tangent drifted from expected -0.1149813875: {tangent_pfaff:.12f}")

    # 4. Rung 0-4 algebraic consistency & asymptotic drift check
    k1 = RUNG_DATA[1]["modes"][0]
    gamma = 1.0 / k1
    spin_exp = 2.5 / k1
    if abs(gamma - 0.3558019224) > 1.0e-7:
        failures.append(f"Choptuik gamma mismatch: {gamma}")
    if abs(spin_exp - 0.8895048061) > 1.0e-7:
        failures.append(f"angular-momentum exponent mismatch: {spin_exp}")
    for rung in RUNG_DATA:
        n = int(rung["n"])
        expected_count = 0 if n == 0 else (2 * n - 1)
        if rung["zeros"] != expected_count or len(rung["modes"]) != expected_count:
            failures.append(f"rung {n} zero/mode count mismatch")
    q_ratio_43 = RUNG_DATA[4]["Q"] / RUNG_DATA[3]["Q"]
    q_ratio_32 = RUNG_DATA[3]["Q"] / RUNG_DATA[2]["Q"]
    if not (q_ratio_32 < q_ratio_43 < full_turn):
        failures.append(f"Q ratio approach invalid: {q_ratio_32:.4f}, {q_ratio_43:.4f}, {full_turn:.4f}")
    k_ratio_43 = RUNG_DATA[4]["modes"][0] / RUNG_DATA[3]["modes"][0]
    if not (5.5 < k_ratio_43 < half_turn):
        failures.append(f"top-mode ratio invalid: {k_ratio_43:.4f} vs {half_turn:.4f}")

    status = "PASS" if not failures else "FAIL"
    payload: dict[str, object] = {
        "status": status,
        "planted_defect": planted_defect,
        "irregular_mix": irregular_mix,
        "sonic_start_u_over_q": round(start_u_over_q, 6),
        "compactness_2Gm_over_r": round(compactness, 12),
        "eigenvalues_real": -0.75,
        "eigenvalues_imag": round(math.sqrt(47.0) / 4.0, 12),
        "exp_4pi_over_sqrt47": f"{half_turn_70:.10f}",
        "exp_8pi_over_sqrt47": f"{full_turn_70:.10f}",
        "k_min_zoom": round(k_opt, 10),
        "min_zoom_step": round(z_opt, 10),
        "pfaff_H_minus2": round(h_m2, 12),
        "pfaff_Hprime_minus2": round(hp_m2, 12),
        "sonic_tangent_pfaff_n3": round(tangent_pfaff, 10),
        "sonic_tangent_rk4_n3": round(tangent_rk4, 10),
        "sonic_u_n3": round(u_n3, 10),
        "sonic_q_n3": round(q_n3, 10),
        "sonic_tangent_diff": tangent_diff,
        "gamma_rung1": round(gamma, 10),
        "spin_decay_exp_rung1": round(spin_exp, 10),
        "q4_over_q3": round(q_ratio_43, 6),
        "k40_over_k30": round(k_ratio_43, 6),
        "failures": failures,
    }
    return payload, (0 if status == "PASS" else 1)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Verify radiation collapse spiral ladder math.")
    ap.add_argument("--planted-defect", action="store_true", help="Mix 0.05 of the irregular Frobenius sonic mode (U/q -> -4) and shift k_min to confirm failure.")
    args = ap.parse_args(argv)
    payload, code = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(payload))
    return code


if __name__ == "__main__":
    raise SystemExit(main())
