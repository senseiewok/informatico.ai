#!/usr/bin/env python3
"""Offline stdlib verifier for Folio P.02: Sakaguchi-Kuramoto ciliary metachronal wave model.

Checks:
1. Exact Ott-Antonsen / Sakaguchi-Kuramoto (1986) all-to-all Lorentzian stationary order
   parameter r = sqrt(1 - K_c / K) and collective angular velocity
   Omega = 2*pi*f_drive - 0.5 * K * sin(alpha) * (1 + r^2) with K_c = 2 * gamma / cos(alpha).
2. Independent RK4 time integration of N = 240 phase oscillators with Lorentzian-quantile
   natural frequencies, checking both synchronized convergence at (h_PCL = 7.0 um, w = 2.0 %)
   and incoherence below threshold at (h_PCL = 5.0 um, w = 2.0 %).
3. Monotonicity, positivity of Omega across the locked domain, boundary regimes, and
   --planted-defect failure (dropping cos(alpha) in K_c and the frustration frequency shift).
"""
from __future__ import annotations

import argparse
import cmath
import json
import math
from typing import Any

CILIUM_LENGTH_UM = 7.0
COLLAPSE_HEIGHT_UM = 3.5
BASELINE_F0_HZ = 14.0
GAMMA_RAD_S = math.pi
ALPHA_RAD = math.pi / 6.0
BASELINE_K0_RAD_S = 32.0
ASSUMED_LAMBDA_UM = 24.0
COHERENCE_THRESHOLD_R = 0.70

DEFAULT_H_PCL_UM = 7.0
DEFAULT_MUCUS_SOLIDS_PCT = 2.0


def clearance_fraction(h_pcl_um: float) -> float:
    if not math.isfinite(h_pcl_um) or h_pcl_um <= 0.0:
        raise ValueError(f"h_pcl_um must be positive: {h_pcl_um!r}")
    return min(1.0, max(0.0, (h_pcl_um - COLLAPSE_HEIGHT_UM) / (CILIUM_LENGTH_UM - COLLAPSE_HEIGHT_UM)))


def relative_viscous_drag(mucus_solids_pct: float) -> float:
    if not math.isfinite(mucus_solids_pct) or mucus_solids_pct <= 0.0:
        raise ValueError(f"mucus_solids_pct must be positive: {mucus_solids_pct!r}")
    return (1.0 + 0.20 * ((mucus_solids_pct / 2.0) ** 2)) / 1.20


def critical_coupling_rad_s(*, planted_defect: bool = False) -> float:
    if planted_defect:
        return 2.0 * GAMMA_RAD_S
    return (2.0 * GAMMA_RAD_S) / math.cos(ALPHA_RAD)


def evaluate_sakaguchi_kuramoto_cilia(
    h_pcl_um: float = DEFAULT_H_PCL_UM,
    mucus_solids_pct: float = DEFAULT_MUCUS_SOLIDS_PCT,
    *,
    planted_defect: bool = False,
) -> dict[str, Any]:
    """Evaluate the stated reduced Sakaguchi-Kuramoto / Stokesian clearance model for Folio P.02."""
    s = clearance_fraction(h_pcl_um)
    drag = relative_viscous_drag(mucus_solids_pct)
    k_eff = BASELINE_K0_RAD_S * (s * s) / drag
    k_c = critical_coupling_rad_s(planted_defect=planted_defect)
    f_drive = BASELINE_F0_HZ * s / drag

    if h_pcl_um <= COLLAPSE_HEIGHT_UM or s <= 0.0:
        r_order = 0.0
        omega_coll = 0.0
        f_coll = 0.0
        v_wave = 0.0
        regime_en = "STERIC COLLAPSE (h_PCL ≤ 3.5 μm, MODEL)"
        regime_es = "COLAPSO ESTÉRICO (h_PCL ≤ 3.5 μm, MODELO)"
    elif k_eff <= k_c:
        r_order = 0.0
        omega_coll = 0.0
        f_coll = 0.0
        v_wave = 0.0
        regime_en = "DESYNCHRONIZED (K ≤ K_c, MODEL)"
        regime_es = "DESINCRONIZADA (K ≤ K_c, MODELO)"
    else:
        r_order = math.sqrt(1.0 - (k_c / k_eff))
        shift = 0.0 if planted_defect else (0.5 * k_eff * math.sin(ALPHA_RAD) * (1.0 + r_order * r_order))
        omega_coll = (2.0 * math.pi * f_drive) - shift
        f_coll = omega_coll / (2.0 * math.pi)
        v_wave = ASSUMED_LAMBDA_UM * f_coll
        if r_order >= COHERENCE_THRESHOLD_R:
            regime_en = "SYNCHRONIZED METACHRONAL WAVE (r ≥ 0.70, MODEL)"
            regime_es = "ONDA METACRÓNICA SINCRONIZADA (r ≥ 0.70, MODELO)"
        else:
            regime_en = "PARTIAL COHERENCE (0 < r < 0.70, MODEL)"
            regime_es = "COHERENCIA PARCIAL (0 < r < 0.70, MODELO)"

    k_ratio = k_eff / k_c
    if r_order > 0.0:
        ro_f = f"{f_coll:.2f} Hz (f_drive = {f_drive:.2f} Hz, model)"
        ro_v = f"{v_wave:.1f} μm/s (λ_0 = 24 μm assumed, model)"
        ro_r = f"{r_order:.3f} (K/K_c = {k_ratio:.2f}, model)"
    else:
        ro_f = f"0.00 Hz (f_drive = {f_drive:.2f} Hz, unlocked, model)"
        ro_v = "0.0 μm/s (no coherent wave, model)"
        ro_r = f"0.000 (K/K_c = {k_ratio:.2f}, model)"

    return {
        "h_pcl_um": h_pcl_um,
        "mucus_solids_pct": mucus_solids_pct,
        "clearance_fraction": s,
        "relative_drag": drag,
        "k_eff_rad_s": k_eff,
        "k_c_rad_s": k_c,
        "k_ratio": k_ratio,
        "f_drive_hz": f_drive,
        "f_coll_hz": f_coll,
        "omega_coll_rad_s": omega_coll,
        "v_wave_um_s": v_wave,
        "kuramoto_r": r_order,
        "regime": regime_en,
        "regime_es": regime_es,
        "readouts": (ro_f, ro_v, ro_r, regime_en),
    }


def simulate_finite_n_sk(
    k_eff: float,
    omega_0: float,
    gamma: float = GAMMA_RAD_S,
    alpha: float = ALPHA_RAD,
    n_osc: int = 240,
    dt: float = 0.01,
    steps: int = 500,
) -> tuple[float, float]:
    """Direct RK4 integration of N Sakaguchi-Kuramoto oscillators using the exact O(N) mean field."""
    # Deterministic Lorentzian quantiles truncated symmetrically at (i + 0.5) / n_osc
    omegas = [omega_0 + gamma * math.tan(math.pi * ((i + 0.5) / n_osc - 0.5)) for i in range(n_osc)]
    # Deterministic staggered initial phases (low initial r ~ 0.1) to test self-synchronization
    thetas = [(2.0 * math.pi * i) / n_osc + 0.15 * math.sin(i) for i in range(n_osc)]

    def deriv(th: list[float]) -> list[float]:
        re = sum(math.cos(x) for x in th) / n_osc
        im = sum(math.sin(x) for x in th) / n_osc
        r_cur = math.hypot(re, im)
        psi_cur = math.atan2(im, re)
        return [omegas[i] + k_eff * r_cur * math.sin(psi_cur - th[i] - alpha) for i in range(n_osc)]

    psi_prev = 0.0
    omega_samples: list[float] = []
    r_samples: list[float] = []
    for step in range(steps):
        k1 = deriv(thetas)
        t2 = [thetas[i] + 0.5 * dt * k1[i] for i in range(n_osc)]
        k2 = deriv(t2)
        t3 = [thetas[i] + 0.5 * dt * k2[i] for i in range(n_osc)]
        k3 = deriv(t3)
        t4 = [thetas[i] + dt * k3[i] for i in range(n_osc)]
        k4 = deriv(t4)
        thetas = [thetas[i] + (dt / 6.0) * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]) for i in range(n_osc)]
        z = sum(cmath.exp(1j * x) for x in thetas) / n_osc
        r_cur = abs(z)
        psi_cur = cmath.phase(z)
        if step >= steps - 100:
            r_samples.append(r_cur)
            if step > steps - 100:
                dpsi = (psi_cur - psi_prev + math.pi) % (2.0 * math.pi) - math.pi
                omega_samples.append(dpsi / dt)
        psi_prev = psi_cur

    return sum(r_samples) / len(r_samples), sum(omega_samples) / len(omega_samples)


def run_verification(*, planted_defect: bool = False) -> dict[str, Any]:
    errs: list[str] = []

    d0 = evaluate_sakaguchi_kuramoto_cilia(7.0, 2.0, planted_defect=planted_defect)
    d_low_h = evaluate_sakaguchi_kuramoto_cilia(5.0, 2.0, planted_defect=planted_defect)
    d_part = evaluate_sakaguchi_kuramoto_cilia(5.6, 2.0, planted_defect=planted_defect)
    d_col = evaluate_sakaguchi_kuramoto_cilia(3.0, 2.0, planted_defect=planted_defect)
    d_hi_w = evaluate_sakaguchi_kuramoto_cilia(7.0, 10.0, planted_defect=planted_defect)
    d_lo_w = evaluate_sakaguchi_kuramoto_cilia(10.0, 1.0, planted_defect=planted_defect)

    # 1. Exact analytical checks at default (h=7.0 um, w=2.0 %)
    expected_kc = 4.0 * math.pi / math.sqrt(3.0)
    if abs(d0["k_c_rad_s"] - expected_kc) > 1e-6:
        errs.append("critical coupling K_c mismatch")
    if abs(d0["kuramoto_r"] - 0.8793606) > 5e-4:
        errs.append("default order parameter r mismatch")
    if abs(d0["f_coll_hz"] - 11.742196) > 1e-5:
        errs.append("default collective frequency f_coll mismatch")
    if abs(d0["v_wave_um_s"] - 281.81271) > 1e-4:
        errs.append("default metachronal wave phase speed mismatch")

    # 2. Independent RK4 numerical verification of Sakaguchi-Kuramoto ODE
    r_sim_sync, omega_sim_sync = simulate_finite_n_sk(
        d0["k_eff_rad_s"], 2.0 * math.pi * d0["f_drive_hz"], n_osc=240, dt=0.01, steps=500
    )
    if abs(r_sim_sync - d0["kuramoto_r"]) > 0.02:
        errs.append(f"RK4 synchronized r mismatch: sim={r_sim_sync:.4f} vs exact={d0['kuramoto_r']:.4f}")
    if abs(omega_sim_sync - d0["omega_coll_rad_s"]) > 0.6:
        errs.append(f"RK4 synchronized Omega mismatch: sim={omega_sim_sync:.3f} vs exact={d0['omega_coll_rad_s']:.3f}")

    # Sub-threshold RK4 check at (h=5.0 um, w=2.0 %): K = 5.878 < K_c = 7.255
    r_sim_sub, _ = simulate_finite_n_sk(
        d_low_h["k_eff_rad_s"], 2.0 * math.pi * d_low_h["f_drive_hz"], n_osc=240, dt=0.01, steps=400
    )
    if r_sim_sub > 0.15 or d_low_h["kuramoto_r"] != 0.0 or d_low_h["v_wave_um_s"] != 0.0:
        errs.append(f"sub-threshold incoherence check failed: sim_r={r_sim_sub:.4f}")

    # 3. Regime boundaries, worked prose numbers, thresholds & positivity over [2, 10] x [1, 10]
    if abs(d_part["kuramoto_r"] - 0.608448) > 5e-4:
        errs.append("partial coherence r(5.6, 2.0) mismatch")
    if abs(d_low_h["k_eff_rad_s"] - 5.877551) > 5e-4:
        errs.append("sub-threshold K(5.0, 2.0) mismatch")
    if d_col["kuramoto_r"] != 0.0 or d_col["f_drive_hz"] != 0.0:
        errs.append("steric collapse check failed at (3.0, 2.0)")
    if abs(d_hi_w["relative_drag"] - 5.0) > 1e-9 or abs(d_hi_w["k_eff_rad_s"] - 6.40) > 1e-9:
        errs.append("high-solids drag/coupling mismatch at (7.0, 10.0)")
    if d_hi_w["kuramoto_r"] != 0.0 or d_hi_w["v_wave_um_s"] != 0.0:
        errs.append("high-solids desynchronization failed at (7.0, 10.0)")
    if abs(d_lo_w["relative_drag"] - 0.875) > 1e-9 or abs(d_lo_w["f_coll_hz"] - 13.378413) > 1e-4:
        errs.append("low-solids drag/frequency mismatch at (10.0, 1.0)")
    if not (d_lo_w["kuramoto_r"] > d0["kuramoto_r"] and d_lo_w["v_wave_um_s"] > d0["v_wave_um_s"]):
        errs.append("low-solids monotonicity failed at (10.0, 1.0)")
    h_c_um = COLLAPSE_HEIGHT_UM + (CILIUM_LENGTH_UM - COLLAPSE_HEIGHT_UM) * math.sqrt(expected_kc / BASELINE_K0_RAD_S)
    k_r70 = expected_kc / (1.0 - COHERENCE_THRESHOLD_R * COHERENCE_THRESHOLD_R)
    h_r70_um = COLLAPSE_HEIGHT_UM + (CILIUM_LENGTH_UM - COLLAPSE_HEIGHT_UM) * math.sqrt(k_r70 / BASELINE_K0_RAD_S)
    w_c_pct = 2.0 * math.sqrt((1.20 * (BASELINE_K0_RAD_S / expected_kc) - 1.0) / 0.20)
    if abs(h_c_um - 5.166547) > 1e-4 or abs(h_r70_um - 5.833633) > 1e-4 or abs(w_c_pct - 9.265805) > 1e-4:
        errs.append("stated clearance/solids threshold mismatch")

    for h_step in range(20, 101, 2):
        h_val = h_step / 10.0
        for w_step in range(10, 101, 5):
            w_val = w_step / 10.0
            pt = evaluate_sakaguchi_kuramoto_cilia(h_val, w_val, planted_defect=planted_defect)
            if pt["kuramoto_r"] > 0.0 and pt["omega_coll_rad_s"] <= 0.0:
                errs.append(f"non-positive Omega at ({h_val}, {w_val})")

    return {
        "status": "PASS" if not errs else "FAIL",
        "folio_id": "P.02",
        "default_summary": {
            "k_c_rad_s": round(d0["k_c_rad_s"], 4),
            "k_eff_rad_s": round(d0["k_eff_rad_s"], 4),
            "kuramoto_r": round(d0["kuramoto_r"], 4),
            "rk4_sim_r": round(r_sim_sync, 4),
            "f_coll_hz": round(d0["f_coll_hz"], 4),
            "rk4_sim_f_coll_hz": round(omega_sim_sync / (2.0 * math.pi), 4),
            "v_wave_um_s": round(d0["v_wave_um_s"], 2),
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
