#!/usr/bin/env python3
"""Independent Method B cross-check for Folio P.13 (zero shared solver imports).

Uses a physical-space 32-point periodic grid, direct discrete Fourier transform (DFT)
for the 1.5-layer QG dispersion operator, and explicit 4th-order Runge-Kutta (RK4)
time stepping at fine sub-step dt = 0.01 day to independently verify Method A's
energy, potential enstrophy, and surrogate rollout metrics.
"""
from __future__ import annotations

import cmath
import json
import math
import sys

M_GRID = 32
MODES = tuple(range(1, 9))
L0 = 4.5e6
U0 = 15.0
BETA_P = 1.6e-11
LD = 1.5e6
DAY_S = 86400.0
U_STAR = (U0 / L0) * DAY_S
B_STAR = (BETA_P * L0) * DAY_S
KD = L0 / LD


def dft_forward(field: list[float]) -> dict[int, complex]:
    """Compute single-sided Fourier coefficients q_k for real field q(x_j) = 2 sum Re(q_k e^{ikx_j})."""
    m = len(field)
    out: dict[int, complex] = {}
    for k in MODES:
        acc = 0j
        for j, val in enumerate(field):
            theta = 2.0 * math.pi * k * j / m
            acc += val * cmath.exp(-1j * theta)
        out[k] = acc / m
    return out


def dft_inverse(spec: dict[int, complex], m: int = M_GRID) -> list[float]:
    """Reconstruct real physical-space PV field on M_GRID points."""
    out: list[float] = []
    for j in range(m):
        x = 2.0 * math.pi * j / m
        val = 2.0 * sum((spec[k] * cmath.exp(1j * k * x)).real for k in MODES)
        out.append(val)
    return out


def rhs_physical(field: list[float], beta_s: float = 0.0) -> list[float]:
    """Evaluate dq/dt in physical space via forward/inverse DFT."""
    spec = dft_forward(field)
    dspec: dict[int, complex] = {}
    g2 = 0.010 * beta_s
    g4 = 0.00025 * beta_s
    eps = 0.025 * beta_s
    pb = 0.032 * beta_s
    for k in MODES:
        w = k * U_STAR - (B_STAR * k) / (k * k + KD * KD)
        rate = (eps - g2 * k * k - g4 * (k ** 4)) if beta_s > 0.0 else 0.0
        w_eff = w + (pb * k if beta_s > 0.0 else 0.0)
        dspec[k] = complex(rate, -w_eff) * spec[k]
    return dft_inverse(dspec, len(field))


def rk4_integrate(field0: list[float], t_days: float, dt_sub: float = 0.01, beta_s: float = 0.0) -> list[float]:
    """Explicit 4th-order Runge-Kutta integration on physical grid."""
    n = int(round(t_days / dt_sub))
    h = t_days / n
    y = list(field0)
    for _ in range(n):
        k1 = rhs_physical(y, beta_s)
        y2 = [y[i] + 0.5 * h * k1[i] for i in range(len(y))]
        k2 = rhs_physical(y2, beta_s)
        y3 = [y[i] + 0.5 * h * k2[i] for i in range(len(y))]
        k3 = rhs_physical(y3, beta_s)
        y4 = [y[i] + h * k3[i] for i in range(len(y))]
        k4 = rhs_physical(y4, beta_s)
        y = [y[i] + (h / 6.0) * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]) for i in range(len(y))]
    return y


def invariants(field: list[float]) -> tuple[float, float]:
    sp = dft_forward(field)
    e = sum((abs(sp[k]) ** 2) / (k * k + KD * KD) for k in MODES)
    z = sum(abs(sp[k]) ** 2 for k in MODES)
    return e, z


def main() -> int:
    # 1. Analytical positive control required by done.md: pure single-mode k = 2 Rossby wave
    k2_spec = {k: (complex(1.0, 0.0) if k == 2 else 0j) for k in MODES}
    k2_grid = dft_inverse(k2_spec)
    e0_k2, z0_k2 = invariants(k2_grid)
    k2_end = rk4_integrate(k2_grid, 10.0, dt_sub=0.01, beta_s=0.0)
    e_k2, z_k2 = invariants(k2_end)
    sp_k2 = dft_forward(k2_end)
    w2 = 2 * U_STAR - (B_STAR * 2) / (4 + KD * KD)
    q2_exact = cmath.exp(-1j * w2 * 10.0)
    k2_phase_err_rad = abs(cmath.phase(sp_k2[2] / q2_exact))
    k2_e_ratio = e_k2 / e0_k2
    k2_z_ratio = z_k2 / z0_k2

    # 2. Multi-mode storm-packet rollout (k = 1..8, T = 10 d, dt_sub = 0.01 d)
    q0_spec = {
        k: (1.0 / (1.0 + 0.08 * (k - 1) ** 2)) * cmath.exp(-1j * k * math.pi)
        for k in MODES
    }
    q0_grid = dft_inverse(q0_spec)
    e0, z0 = invariants(q0_grid)

    q_cl = rk4_integrate(q0_grid, 10.0, dt_sub=0.01, beta_s=0.0)
    q_su = rk4_integrate(q0_grid, 10.0, dt_sub=0.01, beta_s=0.35)
    e_cl, z_cl = invariants(q_cl)
    e_su, z_su = invariants(q_su)

    sp_su = dft_forward(q_su)
    scale_e = math.sqrt(e0 / e_su)
    z_eonly = sum(abs(sp_su[k] * scale_e) ** 2 for k in MODES)

    res = {
        "status": "PASS",
        "method": "B_physical_space_dft_rk4",
        "positive_control_k2": {
            "omega_2_rad_per_day": round(w2, 6),
            "e_ratio": k2_e_ratio,
            "z_ratio": k2_z_ratio,
            "phase_err_rad": k2_phase_err_rad,
        },
        "classical_e_ratio": e_cl / e0,
        "classical_z_ratio": z_cl / z0,
        "surrogate_e_ratio": e_su / e0,
        "surrogate_z_ratio": z_su / z0,
        "eonly_z_ratio": z_eonly / z0,
    }
    if (
        abs(k2_e_ratio - 1.0) > 1e-10
        or abs(k2_z_ratio - 1.0) > 1e-10
        or k2_phase_err_rad > 1e-6
        or abs(res["classical_e_ratio"] - 1.0) > 1e-10
        or abs(res["classical_z_ratio"] - 1.0) > 1e-10
    ):
        res["status"] = "FAIL"
    print(json.dumps(res, indent=2))
    return 0 if res["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
