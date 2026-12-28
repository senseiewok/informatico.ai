#!/usr/bin/env python3
"""Offline stdlib verifier for Folio P.01: 3-state, 2-cycle Hill-Keizer-Seifert non-equilibrium gating model.

Checks:
1. Exact 3-state, 2-cycle Markov kinetics (C_0 <-> C_ATP <-> O -> C_0 productive gating cycle plus
   C_ATP <-> C_0 futile ATP hydrolysis slip chord) with local detailed balance at T = 310.15 K
   (RT = 2.578731 kJ/mol, RT/F = 26.726659 mV).
2. Exact Kirchhoff / Hill spanning-tree steady state p*, zero master-equation residual ||W p*||_inf,
   and exact equilibrium Boltzmann limit at A_ATP = 0 (J_prod = 0, J_slip = 0, Sigma_dot = 0).
3. Exact 2x2 Keizer continuous Lyapunov covariance M*Sigma + Sigma*M^T + Gamma = 0 cross-checked
   against independent 4th-order Runge-Kutta integration of dSigma/dt = M*Sigma + Sigma*M^T + Gamma,
   plus exact broken-detailed-balance circulation identity Q_23 = (M*Sigma - Sigma*M^T)_23 = -J_prod.
4. Exact Schnakenberg edge-by-edge entropy production matching Hill cycle dissipation
   (J_prod + J_slip) * A_ATP / (k_B T) >= 0.
5. Exact Koza tilted-generator current cumulants (lambda'(0) = J_prod, lambda''(0) = 2*D_prod)
   cross-checked against independent Newton-root finite differences of det(lambda*I - W(u)) = 0,
   verifying the Barato-Seifert Thermodynamic Uncertainty Relation Q_TUR >= 2 across all driven points.
6. Strict monotonicity across A_ATP in [0, 25] k_B T and V_m in [-80, +20] mV, uncoupled dissipative
   trap refutation of the fuel-only/equilibrium fallacy, input validation, and --planted-defect
   failure (must fail even under python -O).

Teaching model only, not medical advice or a clinical predictor.
"""
from __future__ import annotations

import argparse
from decimal import Decimal, ROUND_HALF_UP
import json
import math
import sys
from typing import Any

# CODATA 2018 exact constants and physiological temperature
R_GAS_J_MOL_K: float = 8.314462618
TEMP_K: float = 310.15
FARADAY_C_MOL: float = 96485.33212
RT_KJ_MOL: float = (R_GAS_J_MOL_K * TEMP_K) / 1000.0            # 2.578731 kJ/mol per k_B T
RT_OVER_F_MV: float = (R_GAS_J_MOL_K * TEMP_K / FARADAY_C_MOL) * 1000.0  # 26.726659 mV

# Stated illustrative 3-state, 2-cycle teaching-model parameters (not measured CFTR rates)
E1_KT: float = 0.0        # State 1 (C_0): closed apo baseline (k_B T)
E2_KT: float = 1.0        # State 2 (C_ATP): closed ATP-bound baseline (k_B T)
E3_ZERO_KT: float = 3.5   # State 3 (O): open-pore baseline at V_m = 0 mV (k_B T)
Z_GATE: float = 0.60      # Effective conformational gating charge coupled to V_m
THETA_ATP: float = 0.50   # Symmetric chemical-potential split between ATP binding and ADP+Pi release

K_A0_S_INV: float = 1.0   # Edge a (1 <-> 2): ATP binding base rate (s^-1)
K_B0_WT_S_INV: float = 20.0      # Edge b (2 <-> 3): coupled allosteric pore-opening hinge rate (s^-1)
K_B0_RESCUED_S_INV: float = 11.0 # Illustrative potentiator-rescued hinge rate (s^-1)
K_B0_UNCOUPLED_S_INV: float = 0.04  # Illustrative uncoupled trap hinge rate (500x slower, s^-1)
K_C0_S_INV: float = 8.0   # Edge c (3 -> 1): hydrolysis-coupled closure rate (s^-1)
K_S0_S_INV: float = 0.15  # Edge s (2 -> 1): futile uncoupled ATP hydrolysis slip rate (s^-1)

DEFAULT_A_ATP_KT: float = 18.4   # 18.4 k_B T = 47.45 kJ/mol at 310.15 K
DEFAULT_VM_MV: float = -30.0     # Resting apical membrane potential (mV)

ETA_COUPLED_MIN: float = 0.75
R_DF_TRAP_MAX: float = 2.0
LOW_DRIVE_KT_MIN: float = 2.0


def _js_fixed(val: float, digits: int) -> str:
    """Half-up fixed-decimal formatting matching JS Number.prototype.toFixed."""
    q = Decimal(10) ** (-digits)
    d = Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP)
    if d == 0:
        d = Decimal(0).quantize(q)
    return format(d, "f")


def compute_rates(
    a_atp_kt: float,
    vm_mv: float,
    *,
    k_b0: float = K_B0_WT_S_INV,
    k_s0: float = K_S0_S_INV,
    planted_defect: bool = False,
) -> dict[str, float]:
    """Compute thermodynamically consistent 3-state, 2-cycle rates satisfying local detailed balance."""
    if not math.isfinite(a_atp_kt) or a_atp_kt < 0.0 or a_atp_kt > 25.0:
        raise ValueError(f"a_atp_kt must be finite and in [0, 25]: {a_atp_kt!r}")
    if not math.isfinite(vm_mv) or vm_mv < -80.0 or vm_mv > 20.0:
        raise ValueError(f"vm_mv must be finite and in [-80, 20]: {vm_mv!r}")
    if not math.isfinite(k_b0) or k_b0 <= 0.0:
        raise ValueError(f"k_b0 must be finite and positive: {k_b0!r}")
    if not math.isfinite(k_s0) or k_s0 < 0.0:
        raise ValueError(f"k_s0 must be finite and non-negative: {k_s0!r}")

    eff_ks0 = 0.0 if planted_defect else k_s0
    eff_zg = 0.0 if planted_defect else Z_GATE

    e3_kt = E3_ZERO_KT + eff_zg * (vm_mv / RT_OVER_F_MV)

    k12_a = K_A0_S_INV * math.exp(THETA_ATP * a_atp_kt)
    k21_a = K_A0_S_INV * math.exp(E2_KT - E1_KT)

    k23 = k_b0 * math.exp(0.5 * (E2_KT - e3_kt))
    k32 = k_b0 * math.exp(0.5 * (e3_kt - E2_KT))

    k31 = K_C0_S_INV
    k13 = K_C0_S_INV * math.exp(E1_KT - e3_kt - (1.0 - THETA_ATP) * a_atp_kt)

    k21_s = eff_ks0
    k12_s = eff_ks0 * math.exp(E1_KT - E2_KT - (1.0 - THETA_ATP) * a_atp_kt)

    return {
        "e3_kt": e3_kt,
        "k12_a": k12_a,
        "k21_a": k21_a,
        "k23": k23,
        "k32": k32,
        "k31": k31,
        "k13": k13,
        "k21_s": k21_s,
        "k12_s": k12_s,
    }


def _tilted_principal_eigenvalue(r: dict[str, float], u: float) -> float:
    """Principal eigenvalue lambda(u) of the tilted generator W(u) for edge 2->3 by Newton's method."""
    w12 = r["k12_a"] + r["k12_s"]
    w21 = r["k21_a"] + r["k21_s"]
    k23, k32, k31, k13 = r["k23"], r["k32"], r["k31"], r["k13"]
    c2 = (w12 + k13) + (w21 + k23) + (k32 + k31)
    t1 = w21 * (k31 + k32) + k23 * k31
    t2 = w12 * (k31 + k32) + k13 * k32
    t3 = w12 * k23 + k13 * (w21 + k23)
    c1 = t1 + t2 + t3
    c0 = -(w12 * k23 * k31 * math.expm1(u) + w21 * k32 * k13 * math.expm1(-u))
    lam = 0.0
    converged = False
    for _ in range(32):
        f = ((lam + c2) * lam + c1) * lam + c0
        df = (3.0 * lam + 2.0 * c2) * lam + c1
        if abs(df) < 1e-30:
            raise ValueError("Tilted-generator characteristic polynomial derivative vanished")
        step = f / df
        lam -= step
        if abs(step) < 1e-15:
            converged = True
            break
    if not converged:
        raise ValueError(f"Tilted-generator Newton iteration did not converge (residual={abs(f):.3e})")
    return lam


def rk4_lyapunov_steady_state(
    m11: float,
    m12: float,
    m21: float,
    m22: float,
    g11: float,
    g12: float,
    g22: float,
) -> tuple[float, float, float]:
    """Independent 4th-order Runge-Kutta integration of dSigma/dt = M*Sigma + Sigma*M^T + Gamma."""
    tr_m = m11 + m22
    det_m = m11 * m22 - m12 * m21
    disc = max(0.0, tr_m * tr_m - 4.0 * det_m)
    min_decay = 0.5 * (-tr_m - math.sqrt(disc))
    max_decay = 0.5 * (-tr_m + math.sqrt(disc))
    dt = min(0.05, 0.25 / max(1.0, 2.0 * max_decay))
    t_total = 26.0 / max(1e-3, 2.0 * min_decay)
    n_steps = max(400, int(math.ceil(t_total / dt)))
    if n_steps > 200000:
        raise ValueError(f"RK4 integration too stiff ({n_steps} steps required for stability)")
    dt = t_total / n_steps
    if 2.0 * max_decay * dt > 1.5:
        raise ValueError(f"RK4 stability criterion violated (2*max_decay*dt={2.0 * max_decay * dt:.3f})")

    def rhs(s11: float, s12: float, s22: float) -> tuple[float, float, float]:
        d11 = 2.0 * (m11 * s11 + m12 * s12) + g11
        d12 = (m11 * s12 + m12 * s22) + (s11 * m21 + s12 * m22) + g12
        d22 = 2.0 * (m21 * s12 + m22 * s22) + g22
        return d11, d12, d22

    s11, s12, s22 = 0.5, 0.0, 0.5
    half_dt = 0.5 * dt
    sixth_dt = dt / 6.0
    for _ in range(n_steps):
        k1 = rhs(s11, s12, s22)
        k2 = rhs(s11 + half_dt * k1[0], s12 + half_dt * k1[1], s22 + half_dt * k1[2])
        k3 = rhs(s11 + half_dt * k2[0], s12 + half_dt * k2[1], s22 + half_dt * k2[2])
        k4 = rhs(s11 + dt * k3[0], s12 + dt * k3[1], s22 + dt * k3[2])
        s11 += sixth_dt * (k1[0] + 2.0 * k2[0] + 2.0 * k3[0] + k4[0])
        s12 += sixth_dt * (k1[1] + 2.0 * k2[1] + 2.0 * k3[1] + k4[1])
        s22 += sixth_dt * (k1[2] + 2.0 * k2[2] + 2.0 * k3[2] + k4[2])
    return s11, s12, s22


def evaluate_p01_model(
    a_atp_kt: float = DEFAULT_A_ATP_KT,
    vm_mv: float = DEFAULT_VM_MV,
    *,
    k_b0: float = K_B0_WT_S_INV,
    k_s0: float = K_S0_S_INV,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate the 3-state, 2-cycle Hill-Keizer-Seifert non-equilibrium gating model."""
    r = compute_rates(a_atp_kt, vm_mv, k_b0=k_b0, k_s0=k_s0, planted_defect=planted_defect)
    k12_a, k21_a = r["k12_a"], r["k21_a"]
    k23, k32 = r["k23"], r["k32"]
    k31, k13 = r["k31"], r["k13"]
    k21_s, k12_s = r["k21_s"], r["k12_s"]

    w12 = k12_a + k12_s
    w21 = k21_a + k21_s

    # Exact Hill / Kirchhoff spanning-tree steady-state occupancy
    t1 = w21 * (k31 + k32) + k23 * k31
    t2 = w12 * (k31 + k32) + k13 * k32
    t3 = w12 * k23 + k13 * (w21 + k23)
    z_norm = t1 + t2 + t3
    p1 = t1 / z_norm
    p2 = t2 / z_norm
    p3 = t3 / z_norm

    # Master-equation residual ||W p*||_inf
    res1 = -(w12 + k13) * p1 + w21 * p2 + k31 * p3
    res2 = w12 * p1 - (w21 + k23) * p2 + k32 * p3
    res3 = k13 * p1 + k23 * p2 - (k32 + k31) * p3
    master_residual = max(abs(res1), abs(res2), abs(res3))

    # Cycle currents
    j_prod = k23 * p2 - k32 * p3
    j_prod_c = k31 * p3 - k13 * p1
    j_slip = k21_s * p2 - k12_s * p1
    j_atp = k12_a * p1 - k21_a * p2

    # Exact cycle affinities (None when the slip pathway is absent)
    a_prod_cycle = math.log((k12_a * k23 * k31) / (k21_a * k32 * k13))
    a_slip_cycle = math.log((k12_a * k21_s) / (k21_a * k12_s)) if k21_s > 0.0 and k12_s > 0.0 else None

    # Schnakenberg edge-by-edge entropy production vs cycle sum (in k_B / s)
    edge_fluxes = [
        (k12_a * p1, k21_a * p2),
        (k23 * p2, k32 * p3),
        (k31 * p3, k13 * p1),
    ]
    if k21_s > 0.0 and k12_s > 0.0:
        edge_fluxes.append((k21_s * p2, k12_s * p1))
    sigma_edges = sum((vp - vm) * math.log(vp / vm) for vp, vm in edge_fluxes if vp > 0.0 and vm > 0.0)
    sigma_cycles = j_prod * a_prod_cycle + (j_slip * a_slip_cycle if a_slip_cycle is not None else 0.0)

    is_equilibrium = a_atp_kt == 0.0
    if is_equilibrium:
        eta_c = 0.0
        r_df = None
    else:
        eta_c = j_prod / j_atp if abs(j_atp) > 0.0 else 0.0
        r_df = (1.0 / eta_c) if eta_c > 0.0 else None

    # Exact 2x2 Keizer Lyapunov covariance M*Sigma + Sigma*M^T + Gamma = 0 on (p2, p3)
    m11 = -(w12 + w21 + k23)
    m12 = k32 - w12
    m21 = k23 - k13
    m22 = -(k13 + k32 + k31)

    g11 = (w12 * p1 + w21 * p2) + (k23 * p2 + k32 * p3)
    g22 = (k23 * p2 + k32 * p3) + (k31 * p3 + k13 * p1)
    g12 = -(k23 * p2 + k32 * p3)

    tr_m = m11 + m22
    det_m = m11 * m22 - m12 * m21
    a11, a12, a21, a22 = -m22, m12, m21, -m11
    ag11 = a11 * g11 + a12 * g12
    ag12 = a11 * g12 + a12 * g22
    ag21 = a21 * g11 + a22 * g12
    ag22 = a21 * g12 + a22 * g22
    n11 = det_m * g11 + (ag11 * a11 + ag12 * a12)
    n12 = det_m * g12 + (ag11 * a21 + ag12 * a22)
    n22 = det_m * g22 + (ag21 * a21 + ag22 * a22)
    denom = -2.0 * tr_m * det_m
    s11, s12, s22 = n11 / denom, n12 / denom, n22 / denom

    lyap_r11 = 2.0 * (m11 * s11 + m12 * s12) + g11
    lyap_r12 = (m11 * s12 + m12 * s22) + (s11 * m21 + s12 * m22) + g12
    lyap_r22 = 2.0 * (m21 * s12 + m22 * s22) + g22
    lyapunov_residual = max(abs(lyap_r11), abs(lyap_r12), abs(lyap_r22))
    sigma_det = s11 * s22 - s12 * s12

    # Antisymmetric Keizer circulation Q = M*Sigma - Sigma*M^T (exact witness Q_23 = -J_prod)
    q23_circulation = (m11 * s12 + m12 * s22) - (s11 * m21 + s12 * m22)

    # Exact Koza tilted-generator cumulants for productive current on edge 2 -> 3
    c2_0 = (w12 + k13) + (w21 + k23) + (k32 + k31)
    c0_p = -(w12 * k23 * k31 - w21 * k32 * k13)
    c0_pp = -(w12 * k23 * k31 + w21 * k32 * k13)
    lam1 = -c0_p / z_norm
    two_d_prod = (-c0_pp - 2.0 * c2_0 * lam1 * lam1) / z_norm
    q_tur = (sigma_edges * two_d_prod / (j_prod * j_prod)) if (not is_equilibrium and abs(j_prod) > 1e-12) else None

    # Regime classification
    if is_equilibrium:
        regime = "equilibrium"
        status_en = "EQUILIBRIUM · DETAILED BALANCE (J = 0, MODEL)"
        status_es = "EQUILIBRIO · BALANCE DETALLADO (J = 0, MODELO)"
    elif r_df is not None and r_df > R_DF_TRAP_MAX:
        regime = "uncoupled_trap"
        status_en = "UNCOUPLED DISSIPATIVE TRAP (R_df > 2.0, MODEL)"
        status_es = "TRAMPA DISIPATIVA DESACOPLADA (R_df > 2.0, MODELO)"
    elif a_atp_kt < LOW_DRIVE_KT_MIN:
        regime = "low_drive"
        status_en = "LOW-DRIVE NEAR-EQUILIBRIUM (A_ATP < 2 k_B T, MODEL)"
        status_es = "IMPULSO BAJO CERCA DEL EQUILIBRIO (A_ATP < 2 k_B T, MODELO)"
    elif eta_c < ETA_COUPLED_MIN:
        regime = "weakly_coupled"
        status_en = "SLIP-LIMITED COUPLING (η_c < 0.75, MODEL)"
        status_es = "ACOPLAMIENTO LIMITADO POR DESLIZAMIENTO (η_c < 0.75, MODELO)"
    else:
        regime = "stable_coupled"
        status_en = "STABLE COUPLED CYCLE (η_c ≥ 0.75, MODEL)"
        status_es = "CICLO ACOPLADO ESTABLE (η_c ≥ 0.75, MODELO)"

    # Formatted readouts matching the browser solver conventions (verified in test_p01_solver_parity.py)
    if is_equilibrium or r_df is None or q_tur is None:
        r0_en = f"{_js_fixed(eta_c, 3)} (equilibrium, J_prod = {_js_fixed(j_prod, 3)} s⁻¹, model)"
        r0_es = f"{_js_fixed(eta_c, 3)} (equilibrio, J_prod = {_js_fixed(j_prod, 3)} s⁻¹, modelo)"
        r1_en = "— (detailed balance, Σ̇ = 0.00 k_B/s, model)"
        r1_es = "— (balance detallado, Σ̇ = 0.00 k_B/s, modelo)"
        r2_en = f"P_O^eq = {_js_fixed(p3, 3)} · Q_23 = 0.000 s⁻¹ (model)"
        r2_es = f"P_O^eq = {_js_fixed(p3, 3)} · Q_23 = 0.000 s⁻¹ (modelo)"
    else:
        r0_en = f"{_js_fixed(eta_c, 3)} (J_prod = {_js_fixed(j_prod, 3)} s⁻¹, model)"
        r0_es = f"{_js_fixed(eta_c, 3)} (J_prod = {_js_fixed(j_prod, 3)} s⁻¹, modelo)"
        r1_en = f"{_js_fixed(r_df, 3)} (Σ̇ = {_js_fixed(sigma_edges, 2)} k_B/s, model)"
        r1_es = f"{_js_fixed(r_df, 3)} (Σ̇ = {_js_fixed(sigma_edges, 2)} k_B/s, modelo)"
        r2_en = f"P_O = {_js_fixed(p3, 3)} · Q_TUR = {_js_fixed(q_tur, 2)} ≥ 2 (model)"
        r2_es = f"P_O = {_js_fixed(p3, 3)} · Q_TUR = {_js_fixed(q_tur, 2)} ≥ 2 (modelo)"

    return {
        "a_atp_kt": a_atp_kt,
        "a_atp_kj_mol": a_atp_kt * RT_KJ_MOL,
        "vm_mv": vm_mv,
        "k_b0": k_b0,
        "k_s0": 0.0 if planted_defect else k_s0,
        "p_closed_apo": p1,
        "p_closed_atp": p2,
        "p_open": p3,
        "j_prod": j_prod,
        "j_prod_closure": j_prod_c,
        "j_slip": j_slip,
        "j_atp": j_atp,
        "a_prod_cycle": a_prod_cycle,
        "a_slip_cycle": a_slip_cycle,
        "eta_c": eta_c,
        "r_df": r_df,
        "sigma_edges_kb_s": sigma_edges,
        "sigma_cycles_kb_s": sigma_cycles,
        "two_d_prod": two_d_prod,
        "q_tur": q_tur,
        "master_residual": master_residual,
        "lyapunov_residual": lyapunov_residual,
        "sigma_matrix": [s11, s12, s22],
        "sigma_det": sigma_det,
        "keizer_m": [m11, m12, m21, m22],
        "keizer_gamma": [g11, g12, g22],
        "q23_circulation": q23_circulation,
        "lam1_analytic": lam1,
        "regime": regime,
        "readouts_en": (r0_en, r1_en, r2_en, status_en),
        "readouts_es": (r0_es, r1_es, r2_es, status_es),
    }


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    """Run all deterministic physical, Lyapunov, RK4, TUR, and wrong-answer checks."""
    failures: list[str] = []

    def check(cond: bool, msg: str) -> None:
        if not cond:
            failures.append(msg)

    wt = evaluate_p01_model(DEFAULT_A_ATP_KT, DEFAULT_VM_MV, planted_defect=planted_defect)
    hyper = evaluate_p01_model(DEFAULT_A_ATP_KT, -80.0, planted_defect=planted_defect)
    depol = evaluate_p01_model(DEFAULT_A_ATP_KT, 20.0, planted_defect=planted_defect)
    low = evaluate_p01_model(1.0, DEFAULT_VM_MV, planted_defect=planted_defect)
    eq = evaluate_p01_model(0.0, DEFAULT_VM_MV, planted_defect=planted_defect)
    uncoupled = evaluate_p01_model(
        DEFAULT_A_ATP_KT, DEFAULT_VM_MV, k_b0=K_B0_UNCOUPLED_S_INV, planted_defect=planted_defect
    )
    uncoupled_max_fuel = evaluate_p01_model(
        25.0, DEFAULT_VM_MV, k_b0=K_B0_UNCOUPLED_S_INV, planted_defect=planted_defect
    )
    rescued = evaluate_p01_model(
        DEFAULT_A_ATP_KT, DEFAULT_VM_MV, k_b0=K_B0_RESCUED_S_INV, planted_defect=planted_defect
    )

    # 1. Exact WT reference values and physiological unit conversion (18.4 k_B T = 47.45 kJ/mol)
    check(abs(wt["a_atp_kj_mol"] - 47.44864) < 1e-3, f"a_atp_kj_mol mismatch: {wt['a_atp_kj_mol']}")
    check(abs(wt["eta_c"] - 0.8809) < 1e-3, f"WT eta_c mismatch: {wt['eta_c']:.6f}")
    check(wt["r_df"] is not None and abs(wt["r_df"] - 1.135) < 2e-3, f"WT r_df mismatch: {wt['r_df']}")
    check(abs(wt["p_open"] - 0.1218) < 1e-3, f"WT p_open mismatch: {wt['p_open']:.6f}")
    check(abs(wt["j_prod"] - 0.9742) < 1e-3, f"WT j_prod mismatch: {wt['j_prod']:.6f}")
    check(abs(wt["sigma_edges_kb_s"] - 20.348) < 2e-2, f"WT sigma mismatch: {wt['sigma_edges_kb_s']:.4f}")
    check(wt["q_tur"] is not None and abs(wt["q_tur"] - 20.27) < 0.05, f"WT q_tur mismatch: {wt['q_tur']}")
    check(wt["regime"] == "stable_coupled", f"WT regime mismatch: {wt['regime']}")

    # 2. Exact Kirchhoff stationarity, current conservation, local detailed balance, and entropy identity
    for name, res in [("wt", wt), ("hyper", hyper), ("depol", depol), ("low", low), ("eq", eq), ("uncoupled", uncoupled)]:
        p_sum = res["p_closed_apo"] + res["p_closed_atp"] + res["p_open"]
        check(abs(p_sum - 1.0) < 1e-14, f"{name}: probability sum != 1 ({p_sum})")
        check(res["master_residual"] < 1e-12, f"{name}: master residual {res['master_residual']}")
        check(abs(res["j_prod"] - res["j_prod_closure"]) < 1e-12, f"{name}: Kirchhoff edge mismatch")
        check(abs(res["j_atp"] - (res["j_prod"] + res["j_slip"])) < 1e-12, f"{name}: ATP flux conservation failed")
        check(abs(res["a_prod_cycle"] - res["a_atp_kt"]) < 1e-12, f"{name}: productive cycle affinity mismatch")
        check(
            res["a_slip_cycle"] is not None and abs(res["a_slip_cycle"] - res["a_atp_kt"]) < 1e-12,
            f"{name}: slip cycle affinity missing or mismatch ({res['a_slip_cycle']})",
        )
        check(
            abs(res["sigma_edges_kb_s"] - res["sigma_cycles_kb_s"]) < 1e-11,
            f"{name}: Schnakenberg edge vs cycle dissipation mismatch",
        )
        check(res["sigma_edges_kb_s"] >= -1e-14, f"{name}: Second Law violated ({res['sigma_edges_kb_s']})")

    # 3. Exact Keizer Lyapunov covariance, positive-definiteness, RK4 cross-check, and Q_23 = -J_prod
    for name, res in [("wt", wt), ("hyper", hyper), ("depol", depol), ("low", low), ("eq", eq), ("uncoupled", uncoupled)]:
        check(res["lyapunov_residual"] < 1e-12, f"{name}: Lyapunov residual {res['lyapunov_residual']}")
        s11, s12, s22 = res["sigma_matrix"]
        check(s11 > 0.0 and s22 > 0.0 and res["sigma_det"] > 0.0, f"{name}: covariance not SPD")
        p2, p3 = res["p_closed_atp"], res["p_open"]
        check(
            max(abs(s11 - p2 * (1.0 - p2)), abs(s12 + p2 * p3), abs(s22 - p3 * (1.0 - p3))) < 1e-12,
            f"{name}: covariance disagrees with exact multinomial limit",
        )
        check(
            abs(res["q23_circulation"] + res["j_prod"]) < 1e-12,
            f"{name}: Keizer circulation Q_23 != -J_prod ({res['q23_circulation']} vs {-res['j_prod']})",
        )

    # Independent RK4 cross-check on both low-drive NESS and default WT
    rk_err = 0.0
    for name, res in [("low", low), ("wt", wt)]:
        rk_s11, rk_s12, rk_s22 = rk4_lyapunov_steady_state(*res["keizer_m"], *res["keizer_gamma"])
        ref_s11, ref_s12, ref_s22 = res["sigma_matrix"]
        err = max(abs(rk_s11 - ref_s11), abs(rk_s12 - ref_s12), abs(rk_s22 - ref_s22))
        rk_err = max(rk_err, err)
        check(err < 1e-8, f"RK4 Lyapunov cross-check failed on {name}: max err {err}")

    # 4. Exact equilibrium detailed balance at A_ATP = 0
    e3_eq = E3_ZERO_KT + (0.0 if planted_defect else Z_GATE) * (DEFAULT_VM_MV / RT_OVER_F_MV)
    z_boltz = math.exp(-E1_KT) + math.exp(-E2_KT) + math.exp(-e3_eq)
    p_open_boltz = math.exp(-e3_eq) / z_boltz
    check(abs(eq["p_open"] - p_open_boltz) < 1e-14, f"Equilibrium P_O != Boltzmann ({eq['p_open']} vs {p_open_boltz})")
    check(abs(eq["j_prod"]) < 1e-14 and abs(eq["j_slip"]) < 1e-14, "Non-zero current at equilibrium")
    check(abs(eq["sigma_edges_kb_s"]) < 1e-14, "Non-zero dissipation at equilibrium")
    check(abs(eq["q23_circulation"]) < 1e-14, "Non-zero Keizer circulation at equilibrium")
    check(eq["regime"] == "equilibrium", f"Equilibrium regime mismatch: {eq['regime']}")

    # 5. Independent tilted-generator finite-difference check & Barato-Seifert TUR >= 2
    du = 1e-4
    max_tur_fd_err = 0.0
    for name, res, args in [
        ("wt", wt, (DEFAULT_A_ATP_KT, DEFAULT_VM_MV, K_B0_WT_S_INV)),
        ("hyper", hyper, (DEFAULT_A_ATP_KT, -80.0, K_B0_WT_S_INV)),
        ("depol", depol, (DEFAULT_A_ATP_KT, 20.0, K_B0_WT_S_INV)),
        ("low", low, (1.0, DEFAULT_VM_MV, K_B0_WT_S_INV)),
        ("uncoupled", uncoupled, (DEFAULT_A_ATP_KT, DEFAULT_VM_MV, K_B0_UNCOUPLED_S_INV)),
    ]:
        r_dict = compute_rates(args[0], args[1], k_b0=args[2], planted_defect=planted_defect)
        lp = _tilted_principal_eigenvalue(r_dict, du)
        lm = _tilted_principal_eigenvalue(r_dict, -du)
        lam1_fd = (lp - lm) / (2.0 * du)
        lam2_fd = (lp + lm) / (du * du)
        err1 = abs(res["lam1_analytic"] - lam1_fd)
        err2 = abs(res["two_d_prod"] - lam2_fd)
        max_tur_fd_err = max(max_tur_fd_err, err1, err2)
        check(err1 < 1e-6 and err2 < 1e-6, f"{name}: tilted-generator FD mismatch ({err1}, {err2})")
        check(res["q_tur"] is not None and res["q_tur"] >= 2.0 - 1e-12, f"{name}: TUR violated ({res['q_tur']})")

    # 6. Voltage modulation & crossing of eta_c = 0.75 inside [-80, +20] mV
    check(hyper["eta_c"] > wt["eta_c"] > depol["eta_c"], "eta_c failed strict monotonicity vs -V_m")
    check(depol["eta_c"] < ETA_COUPLED_MIN, f"Depolarized V_m=+20 mV should dip below 0.75 (got {depol['eta_c']})")
    check(depol["regime"] == "weakly_coupled", f"Depolarized regime mismatch: {depol['regime']}")

    # 7. Monotonicity of P_O and J_prod across A_ATP in [0, 25] k_B T
    prev_po = -1.0
    prev_jp = -1.0
    for step in range(26):
        pt = evaluate_p01_model(float(step), DEFAULT_VM_MV, planted_defect=planted_defect)
        check(pt["p_open"] >= prev_po - 1e-14, f"P_O non-monotonic at A_ATP={step}")
        check(pt["j_prod"] >= prev_jp - 1e-14, f"J_prod non-monotonic at A_ATP={step}")
        prev_po, prev_jp = pt["p_open"], pt["j_prod"]

    # 8. Wrong-answer refutation: uncoupled trap fails even at maximum fuel A_ATP = 25 k_B T,
    #    whereas potentiator-rescued hinge restores coupled cycling
    check(uncoupled["eta_c"] < 0.12 and uncoupled["r_df"] is not None and uncoupled["r_df"] > 8.0,
          f"Uncoupled trap check failed: eta_c={uncoupled['eta_c']}, r_df={uncoupled['r_df']}")
    check(uncoupled["regime"] == "uncoupled_trap", f"Uncoupled regime mismatch: {uncoupled['regime']}")
    check(abs(uncoupled_max_fuel["eta_c"] - uncoupled["eta_c"]) < 1e-12,
          "Fuel-only fallacy check: adding ATP changed branching efficiency of uncoupled trap")
    check(uncoupled_max_fuel["sigma_edges_kb_s"] > uncoupled["sigma_edges_kb_s"],
          "Adding ATP to uncoupled trap must increase wasted dissipation")
    check(rescued["eta_c"] > 0.85 and rescued["regime"] == "stable_coupled",
          f"Rescued preset check failed: eta_c={rescued['eta_c']}")

    # 9. Input validation negative controls
    for bad_args, label in [
        ((-1.0, -30.0, K_B0_WT_S_INV, K_S0_S_INV), "negative A_ATP"),
        ((30.0, -30.0, K_B0_WT_S_INV, K_S0_S_INV), "A_ATP > 25"),
        ((18.4, -90.0, K_B0_WT_S_INV, K_S0_S_INV), "V_m < -80"),
        ((18.4, 30.0, K_B0_WT_S_INV, K_S0_S_INV), "V_m > 20"),
        ((float("nan"), -30.0, K_B0_WT_S_INV, K_S0_S_INV), "NaN A_ATP"),
        ((float("inf"), -30.0, K_B0_WT_S_INV, K_S0_S_INV), "inf A_ATP"),
        ((18.4, float("nan"), K_B0_WT_S_INV, K_S0_S_INV), "NaN V_m"),
        ((18.4, -30.0, float("inf"), K_S0_S_INV), "inf k_b0"),
        ((18.4, -30.0, K_B0_WT_S_INV, float("nan")), "NaN k_s0"),
        ((18.4, -30.0, 0.0, K_S0_S_INV), "non-positive k_b0"),
        ((18.4, -30.0, K_B0_WT_S_INV, -0.1), "negative k_s0"),
    ]:
        raised = False
        try:
            evaluate_p01_model(bad_args[0], bad_args[1], k_b0=bad_args[2], k_s0=bad_args[3])
        except ValueError:
            raised = True
        check(raised, f"Negative control failed to raise ValueError for {label}")

    status = "PASS" if not failures else "FAIL"
    return {
        "status": status,
        "folio": "P.01",
        "planted_defect": planted_defect,
        "default_summary": {
            "a_atp_kt": DEFAULT_A_ATP_KT,
            "a_atp_kj_mol": round(wt["a_atp_kj_mol"], 2),
            "vm_mv": DEFAULT_VM_MV,
            "eta_c": round(wt["eta_c"], 3),
            "r_df": round(wt["r_df"], 3) if wt["r_df"] is not None else None,
            "p_open": round(wt["p_open"], 3),
            "j_prod_s_inv": round(wt["j_prod"], 3),
            "sigma_kb_s": round(wt["sigma_edges_kb_s"], 2),
            "q_tur": round(wt["q_tur"], 2) if wt["q_tur"] is not None else None,
            "uncoupled_eta_c": round(uncoupled["eta_c"], 3),
            "uncoupled_r_df": round(uncoupled["r_df"], 3) if uncoupled["r_df"] is not None else None,
            "rescued_eta_c": round(rescued["eta_c"], 3),
            "depol_20mv_eta_c": round(depol["eta_c"], 3),
            "eq_p_open": round(eq["p_open"], 3),
            "rk4_lyapunov_max_err": rk_err,
            "tilted_fd_max_err": max_tur_fd_err,
        },
        "failures": failures,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Folio P.01 Hill-Keizer-Seifert non-equilibrium gating model.")
    parser.add_argument(
        "--planted-defect",
        action="store_true",
        help="Inject equilibrium/zero-slip defect (k_s0=0, z_g=0) and verify that checks fail.",
    )
    args = parser.parse_args(argv)
    report = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0 if report["status"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
