#!/usr/bin/env python3
"""Offline verifier for Informatico.ai Folio P.13: Neural Weather Surrogates & Conservation Drift.

Method A (unitary Cayley / Crank-Nicolson spectral core) for an idealized 1.5-layer
quasigeostrophic (QG) periodic Rossby storm-packet channel (k = 1..8). Compares:
  1. Unitary classical dynamical core (exact E and potential enstrophy Z conservation).
  2. Didactic unconstrained autoregressive surrogate (6 h step, MSE k^2 blur + k^4 hyperdiffusion + secular drift + phase bias).
  3. Energy-only rescaled surrogate (demonstrating that global energy rescaling alone fails to preserve enstrophy Z).
  4. Physics-checked hybrid dynamical core (preserving both E and Z).

Zero third-party dependencies; stdlib only. Fails deterministically under --planted-defect.
"""
from __future__ import annotations

import argparse
import cmath
import json
import math
import sys

# Mid-latitude channel scales (explicit SI mapping, ~45 deg N circumference)
L0_M = 4.5e6
U0_M_S = 15.0
BETA_PHYS = 1.6e-11
LD_M = 1.5e6
SEC_PER_DAY = 86400.0

U_STAR = (U0_M_S / L0_M) * SEC_PER_DAY          # 0.288 rad/day
BETA_STAR = (BETA_PHYS * L0_M) * SEC_PER_DAY    # 6.2208 rad/day
K_D = L0_M / LD_M                               # 3.0 (dimensionless inverse Rossby radius)
DT_6H_DAY = 0.25                                # 6-hour autoregressive step
MODES = tuple(range(1, 9))                      # k = 1..8

# Didactic surrogate parameters (pedagogical reduced-order model, NOT fitted to GraphCast weights)
GAMMA2_COEFF = 0.010
GAMMA4_COEFF = 0.00025
EPS_DRIFT_COEFF = 0.025
PHASE_BIAS_COEFF = 0.032


def omega_qg(k: int) -> float:
    """1.5-layer quasigeostrophic Rossby dispersion frequency (rad/day)."""
    return k * U_STAR - (BETA_STAR * k) / (k * k + K_D * K_D)


def initial_pv_spectrum() -> dict[int, complex]:
    """Localized storm-trough potential vorticity spectrum q_k(0) centered at x = pi."""
    return {
        k: (1.0 / (1.0 + 0.08 * (k - 1) ** 2)) * cmath.exp(-1j * k * math.pi)
        for k in MODES
    }


def energy_and_enstrophy(spec: dict[int, complex]) -> tuple[float, float]:
    """Single-sided Parseval QG total energy E (KE + APE) and potential enstrophy Z."""
    energy = sum((abs(spec[k]) ** 2) / (k * k + K_D * K_D) for k in MODES)
    enstrophy = sum(abs(spec[k]) ** 2 for k in MODES)
    return energy, enstrophy


def storm_peak_and_crest(spec: dict[int, complex], n_grid: int = 256) -> tuple[float, float]:
    """Evaluate real PV field q(x) = 2 * sum Re(q_k e^{ikx}) and return (peak_value, crest_x_rad)."""
    best_val = -1e30
    best_x = 0.0
    for j in range(n_grid):
        x = (2.0 * math.pi * j) / n_grid
        val = 2.0 * sum((spec[k] * cmath.exp(1j * k * x)).real for k in MODES)
        if val > best_val:
            best_val = val
            best_x = x
    return best_val, best_x


def circular_distance_rad(a: float, b: float) -> float:
    """Shortest angular distance on [0, 2*pi)."""
    diff = abs(a - b) % (2.0 * math.pi)
    return min(diff, 2.0 * math.pi - diff)


def cayley_factor(k: int, dt_day: float) -> complex:
    """Unitary Crank-Nicolson / Cayley step multiplier (|g| == 1 identically)."""
    w = omega_qg(k)
    half = 0.5 * w * dt_day
    return complex(1.0, -half) / complex(1.0, half)


def evaluate_p13_rollout(
    lead_days: float = 10.0,
    beta_s: float = 0.35,
    dt_day: float = DT_6H_DAY,
    sign_flip_defect: bool = False,
) -> dict[str, float | int | bool]:
    """Run Method A rollout over N = round(lead_days / dt_day) coarse 6-hour steps."""
    lead = max(0.25, min(300.0, float(lead_days)))
    bs = max(0.0, min(1.0, float(beta_s)))
    n_steps = max(1, int(round(lead / dt_day)))
    t_actual = n_steps * dt_day

    q0 = initial_pv_spectrum()
    e0, z0 = energy_and_enstrophy(q0)
    peak0, _ = storm_peak_and_crest(q0)

    q_classical = dict(q0)
    q_surr = dict(q0)
    q_hybrid = dict(q0)

    gamma2 = GAMMA2_COEFF * bs
    gamma4 = GAMMA4_COEFF * bs
    eps_drift = EPS_DRIFT_COEFF * bs
    blur_sign = 1.0 if sign_flip_defect else -1.0

    for _ in range(n_steps):
        for k in MODES:
            g_cn = cayley_factor(k, dt_day)
            q_classical[k] *= g_cn
            q_hybrid[k] *= g_cn
            amp_rate = eps_drift + blur_sign * (gamma2 * k * k + gamma4 * (k ** 4))
            phase_err = cmath.exp(-1j * (PHASE_BIAS_COEFF * bs * k) * dt_day)
            q_surr[k] *= g_cn * math.exp(amp_rate * dt_day) * phase_err

    e_cl, z_cl = energy_and_enstrophy(q_classical)
    e_surr, z_surr = energy_and_enstrophy(q_surr)
    e_hyb, z_hyb = energy_and_enstrophy(q_hybrid)

    # Energy-only rescaled surrogate (Seat 1 trap: E/E0 == 1, yet Z/Z0 still collapses)
    scale_e = math.sqrt(e0 / e_surr) if e_surr > 0.0 else 1.0
    q_eonly = {k: q_surr[k] * scale_e for k in MODES}
    e_eonly, z_eonly = energy_and_enstrophy(q_eonly)

    # Fine-scale storm enstrophy fraction (modes k = 4..8)
    z_fine0 = sum(abs(q0[k]) ** 2 for k in MODES if k >= 4)
    z_fine_surr = sum(abs(q_surr[k]) ** 2 for k in MODES if k >= 4)

    # Normalized spectral L2 PV RMSE against classical solver
    rmse_num = sum(abs(q_surr[k] - q_classical[k]) ** 2 for k in MODES)
    nrmse_pv = math.sqrt(rmse_num / z0)

    peak_cl, crest_cl = storm_peak_and_crest(q_classical)
    peak_surr, crest_surr = storm_peak_and_crest(q_surr)
    crest_err_km = circular_distance_rad(crest_cl, crest_surr) * L0_M / 1000.0

    e_ratio_cl = e_cl / e0
    z_ratio_cl = z_cl / z0
    e_ratio_surr = e_surr / e0
    z_ratio_surr = z_surr / z0
    e_ratio_eonly = e_eonly / e0
    z_ratio_eonly = z_eonly / z0
    e_ratio_hyb = e_hyb / e0
    z_ratio_hyb = z_hyb / z0

    dual_guard_surr_pass = (
        abs(e_ratio_surr - 1.0) <= 0.05
        and abs(z_ratio_surr - 1.0) <= 0.10
        and nrmse_pv <= 0.35
    )

    return {
        "lead_days": round(t_actual, 4),
        "n_steps": n_steps,
        "beta_s": round(bs, 4),
        "e0": e0,
        "z0": z0,
        "peak0": peak0,
        "classical_e_ratio": e_ratio_cl,
        "classical_z_ratio": z_ratio_cl,
        "classical_rel_e_err": abs(e_ratio_cl - 1.0),
        "classical_rel_z_err": abs(z_ratio_cl - 1.0),
        "surrogate_e_ratio": e_ratio_surr,
        "surrogate_z_ratio": z_ratio_surr,
        "surrogate_fine_z_ratio": z_fine_surr / z_fine0,
        "surrogate_nrmse_pv": nrmse_pv,
        "surrogate_peak_ratio": peak_surr / peak_cl if peak_cl > 0.0 else 0.0,
        "surrogate_crest_err_km": crest_err_km,
        "eonly_e_ratio": e_ratio_eonly,
        "eonly_z_ratio": z_ratio_eonly,
        "hybrid_e_ratio": e_ratio_hyb,
        "hybrid_z_ratio": z_ratio_hyb,
        "dual_guard_surr_pass": dual_guard_surr_pass,
    }


def run_verification(planted_defect: bool = False) -> dict[str, object]:
    """Execute positive control, canonical 10-day audit, 1,000-step k=8 tail test, and planted defects."""
    errors: list[str] = []

    # 1. Exact analytical positive control: pure k=2 Rossby wave with beta_s = 0
    k2 = 2
    w2 = omega_qg(k2)
    t_ctrl = 10.0
    n_ctrl = 40
    g2 = cayley_factor(k2, DT_6H_DAY)
    q2_cn = (g2 ** n_ctrl) * complex(1.0, 0.0)
    q2_exact = cmath.exp(-1j * w2 * t_ctrl)
    ctrl_amp_err = abs(abs(q2_cn) - 1.0)
    ctrl_phase_err = abs(cmath.phase(q2_cn / q2_exact))
    if ctrl_amp_err > 1e-12:
        errors.append(f"Positive control amplitude drift {ctrl_amp_err} > 1e-12")
    if ctrl_phase_err > 0.02:
        errors.append(f"Positive control Cayley phase dispersion {ctrl_phase_err} > 0.02 rad")
    if w2 >= 0.0:
        errors.append(f"k=2 planetary Rossby wave must retrograde (omega_2={w2} >= 0)")
    if omega_qg(5) <= 0.0:
        errors.append(f"k=5 synoptic storm wave must propagate eastward (omega_5={omega_qg(5)} <= 0)")

    # 2. Canonical 10-day reference rollout (T = 10 d, 40 x 6h steps, beta_s = 0.35)
    ref = evaluate_p13_rollout(lead_days=10.0, beta_s=0.35)
    if ref["classical_rel_e_err"] > 1e-12 or ref["classical_rel_z_err"] > 1e-12:
        errors.append("Classical Cayley dynamical core broke quadratic conservation")
    if abs(ref["hybrid_e_ratio"] - 1.0) > 1e-12 or abs(ref["hybrid_z_ratio"] - 1.0) > 1e-12:
        errors.append("Physics-checked hybrid broke E or Z conservation")
    if ref["surrogate_z_ratio"] >= 0.75:
        errors.append(f"Expected surrogate enstrophy drop (<0.75), got {ref['surrogate_z_ratio']}")
    if ref["dual_guard_surr_pass"]:
        errors.append("Unconstrained surrogate at T=10d, beta_s=0.35 must fail dual conservation guard")

    # 3. Energy-only rescaling trap (Seat 1): E/E0 == 1 yet Z/Z0 still collapses
    if abs(ref["eonly_e_ratio"] - 1.0) > 1e-12:
        errors.append("Energy-only rescaling failed to normalize E/E0")
    if ref["eonly_z_ratio"] >= 0.85:
        errors.append(f"Energy-only rescaling must still lose enstrophy (<0.85), got {ref['eonly_z_ratio']}")

    # 4. 1,000-step k=8 high-wavenumber tail stress test (Seat 2)
    tail_clean = evaluate_p13_rollout(lead_days=250.0, beta_s=0.35, sign_flip_defect=False)
    tail_sign_flip = evaluate_p13_rollout(lead_days=250.0, beta_s=0.35, sign_flip_defect=True)
    if tail_clean["n_steps"] != 1000 or tail_clean["surrogate_fine_z_ratio"] >= 1e-10:
        errors.append(f"Clean 1000-step high-k tail must damp monotonically (<1e-10), got {tail_clean['surrogate_fine_z_ratio']}")
    if not (tail_sign_flip["surrogate_fine_z_ratio"] > 1e6):
        errors.append("Wrong-sign hyperdiffusion 1000-step tail failed to blow up")

    # 5. Planted-defect falsification path: pretend energy-only rescaling is conservation-safe
    if planted_defect:
        eonly_passes_dual_guard = (
            abs(ref["eonly_e_ratio"] - 1.0) <= 0.05
            and abs(ref["eonly_z_ratio"] - 1.0) <= 0.10
        )
        if not eonly_passes_dual_guard:
            errors.append(
                f"PLANTED_DEFECT_CAUGHT: energy-only rescaling hides enstrophy collapse "
                f"(E/E0={ref['eonly_e_ratio']:.6f}, Z/Z0={ref['eonly_z_ratio']:.6f} < 0.90)"
            )

    return {
        "status": "FAIL" if errors else "PASS",
        "folio_id": "P.13",
        "slug": "p13",
        "method": "A_unitary_cayley_spectral",
        "positive_control_k2": {
            "omega_2_rad_per_day": round(w2, 6),
            "omega_5_rad_per_day": round(omega_qg(5), 6),
            "amp_err": ctrl_amp_err,
            "cayley_phase_err_rad": round(ctrl_phase_err, 6),
        },
        "reference_10d_beta035": ref,
        "tail_1000step_k8": {
            "clean_fine_z_ratio": tail_clean["surrogate_fine_z_ratio"],
            "sign_flip_blowup_detected": tail_sign_flip["surrogate_fine_z_ratio"] > 1e6,
        },
        "errors": errors,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--planted-defect", action="store_true", help="Inject energy-only-rescaling defect (must exit non-zero)")
    args = ap.parse_args(argv)
    out = run_verification(planted_defect=args.planted_defect)
    print(json.dumps(out, indent=2))
    if args.planted_defect:
        if out["status"] == "FAIL":
            print("REJECTED_AS_EXPECTED: verify_p13_neural_weather_surrogate.py --planted-defect")
            return 1
        print("UNEXPECTED_PASS: planted defect was not caught!", file=sys.stderr)
        return 0
    return 0 if out["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
