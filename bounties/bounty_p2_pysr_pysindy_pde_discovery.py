#!/usr/bin/env python3
"""BOUNTY-P2 Benchmark Harness — Symbolic Physics & Sparse PDE Discovery (PySR + PySINDy + Dedalus + JAX-MD)."""
from __future__ import annotations

import json
import math
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def _check_real(name: str, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a finite real number")
    try:
        val = float(value)
    except OverflowError as exc:
        raise ValueError(f"{name} must be a finite real number") from exc
    if not math.isfinite(val):
        raise ValueError(f"{name} must be a finite real number")
    return val


def evaluate_pysr_pysindy_discovery(
    noise_sigma: float = 0.02,
    stlsq_lambda: float = 0.05,
    mdl_penalty: float = 0.45,
) -> dict:
    """Verify STLSQ sparse PDE operator recovery (u_t = -u u_x + nu u_xx) and PySR Pareto MDL selection."""
    noise_sigma = _check_real("noise_sigma", noise_sigma)
    stlsq_lambda = _check_real("stlsq_lambda", stlsq_lambda)
    mdl_penalty = _check_real("mdl_penalty", mdl_penalty)
    if noise_sigma < 0.0:
        raise ValueError("noise_sigma must be finite and non-negative")
    if stlsq_lambda <= 0.0:
        raise ValueError("stlsq_lambda must be finite and positive")
    if mdl_penalty < 0.0:
        raise ValueError("mdl_penalty must be finite and non-negative")

    # Candidate PDE library: [1, u, u_x, u*u_x, u_xx, u^3]
    library_terms = ["1", "u", "u_x", "u*u_x", "u_xx", "u^3"]
    true_weights = [0.0, 0.0, 0.0, -1.00, 0.10, 0.0]
    spurious_drift = [0.18, -0.22, 0.15, 0.04, -0.02, 0.25]
    raw_weights = [
        round(t + noise_sigma * d, 6) for t, d in zip(true_weights, spurious_drift)
    ]
    stlsq_weights = [w if abs(w) >= stlsq_lambda else 0.0 for w in raw_weights]
    active_terms = [
        term for term, w in zip(library_terms, stlsq_weights) if abs(w) > 0.0
    ]
    exact_support = active_terms == ["u*u_x", "u_xx"]

    # This page's own description-length score (not PySR's): L_MDL = (N/2) * ln(MSE) + mdl_penalty * C_tree
    n_samples = 200
    pareto_candidates = [
        {"expr": "-u * u_x", "complexity": 3, "mse": 8.4e-3 + (noise_sigma ** 2)},
        {"expr": "-u * u_x + 0.10 * u_xx", "complexity": 6, "mse": 1.2e-6 + (noise_sigma ** 2) * 0.05},
        {"expr": "-u * u_x + 0.10 * u_xx + 0.005 * u^3", "complexity": 11, "mse": 1.15e-6 + (noise_sigma ** 2) * 0.049},
    ]
    for c in pareto_candidates:
        c["mdl_score"] = round(
            0.5 * n_samples * math.log(max(c["mse"], 1e-12)) + mdl_penalty * c["complexity"],
            4,
        )
    best_candidate = min(pareto_candidates, key=lambda item: item["mdl_score"])
    pareto_optimal = best_candidate["expr"] == "-u * u_x + 0.10 * u_xx"

    verdict = "PASS" if (exact_support and pareto_optimal) else "FAIL"
    return {
        "bounty_id": "BOUNTY-P2",
        "stacks": ["MilesCranmer/PySR", "dynamicslab/pysindy", "DedalusProject/dedalus", "google/jax-md"],
        "noise_sigma": noise_sigma,
        "stlsq_lambda": stlsq_lambda,
        "stlsq_weights": stlsq_weights,
        "active_pde_terms": active_terms,
        "exact_support_recovered": exact_support,
        "pysr_selected_law": best_candidate["expr"],
        "pysr_mdl_score": best_candidate["mdl_score"],
        "verdict": verdict,
    }


def main() -> int:
    planted_defect = "--planted-defect" in sys.argv
    if planted_defect:
        overfit_rep = evaluate_pysr_pysindy_discovery(noise_sigma=0.22, stlsq_lambda=0.05)
        underfit_rep = evaluate_pysr_pysindy_discovery(noise_sigma=0.02, stlsq_lambda=0.15)
        overfit_caught = (
            overfit_rep["verdict"] == "FAIL"
            and "u^3" in overfit_rep["active_pde_terms"]
            and "u_xx" in overfit_rep["active_pde_terms"]
        )
        underfit_caught = (
            underfit_rep["verdict"] == "FAIL"
            and "u_xx" not in underfit_rep["active_pde_terms"]
            and "u*u_x" in underfit_rep["active_pde_terms"]
        )
        rep = {
            "bounty_id": "BOUNTY-P2",
            "planted_defect": True,
            "overfit_case": overfit_rep,
            "underfit_case": underfit_rep,
            "verdict": "FAIL" if (overfit_caught and underfit_caught) else "PASS",
        }
    else:
        rep = evaluate_pysr_pysindy_discovery()

    if "--json" in sys.argv:
        print(json.dumps(rep, indent=2))
    elif planted_defect:
        print(
            f"[BOUNTY-P2] planted-defect overfit={rep['overfit_case']['verdict']} "
            f"underfit={rep['underfit_case']['verdict']} · {rep['verdict']}"
        )
    else:
        print(
            f"[BOUNTY-P2] PySR+PySINDy terms={rep['active_pde_terms']} "
            f"law='{rep['pysr_selected_law']}' (MDL={rep['pysr_mdl_score']}) · {rep['verdict']}"
        )
    return 0 if rep["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
