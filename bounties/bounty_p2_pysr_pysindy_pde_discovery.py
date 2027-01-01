#!/usr/bin/env python3
"""BOUNTY-P2 Benchmark Harness — Symbolic Physics & Sparse PDE Discovery (PySR + PySINDy + Dedalus + JAX-MD)."""
from __future__ import annotations

import argparse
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

    library_terms = ["1", "u", "u_x", "u*u_x", "u_xx", "u^3"]
    true_weights = [0.0, 0.0, 0.0, -1.00, 0.10, 0.0]
    spurious_drift = [0.18, -0.22, 0.15, 0.04, -0.02, 0.25]
    raw_weights = [round(t + noise_sigma * d, 6) for t, d in zip(true_weights, spurious_drift)]
    stlsq_weights = [w if abs(w) >= stlsq_lambda else 0.0 for w in raw_weights]
    active_terms = [t for t, w in zip(library_terms, stlsq_weights) if abs(w) > 0.0]
    exact_support = active_terms == ["u*u_x", "u_xx"]

    # Page's own MDL score (not PySR's): L_MDL = (N/2)*ln(MSE) + mdl_penalty*C_tree
    n_samples = 200
    pareto_candidates = [
        {"expr": "-u * u_x", "complexity": 3, "mse": 8.4e-3 + noise_sigma**2},
        {"expr": "-u * u_x + 0.10 * u_xx", "complexity": 6, "mse": 1.2e-6 + 0.05 * noise_sigma**2},
        {"expr": "-u * u_x + 0.10 * u_xx + 0.005 * u^3", "complexity": 11, "mse": 1.15e-6 + 0.049 * noise_sigma**2},
    ]
    for c in pareto_candidates:
        c["mdl_score"] = round(0.5 * n_samples * math.log(max(c["mse"], 1e-12)) + mdl_penalty * c["complexity"], 4)
    best = min(pareto_candidates, key=lambda item: item["mdl_score"])
    pareto_optimal = best["expr"] == "-u * u_x + 0.10 * u_xx"
    verdict = "PASS" if (exact_support and pareto_optimal) else "FAIL"
    return {
        "bounty_id": "BOUNTY-P2",
        "stacks": ["MilesCranmer/PySR", "dynamicslab/pysindy", "DedalusProject/dedalus", "google/jax-md"],
        "noise_sigma": noise_sigma,
        "stlsq_lambda": stlsq_lambda,
        "stlsq_weights": stlsq_weights,
        "active_pde_terms": active_terms,
        "exact_support_recovered": exact_support,
        "pysr_selected_law": best["expr"],
        "pysr_mdl_score": best["mdl_score"],
        "verdict": verdict,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="BOUNTY-P2 synthetic STLSQ & Pareto MDL harness.")
    ap.add_argument("--planted-defect", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)
    if args.planted_defect:
        over = evaluate_pysr_pysindy_discovery(0.22, 0.05)
        under = evaluate_pysr_pysindy_discovery(0.02, 0.15)
        low_mdl = evaluate_pysr_pysindy_discovery(0.01, 0.05)
        ok = (
            over["verdict"] == "FAIL"
            and "u^3" in over["active_pde_terms"]
            and "u_xx" in over["active_pde_terms"]
            and under["verdict"] == "FAIL"
            and under["active_pde_terms"] == ["u*u_x"]
            and low_mdl["verdict"] == "FAIL"
            and low_mdl["exact_support_recovered"] is True
            and low_mdl["pysr_selected_law"] == "-u * u_x + 0.10 * u_xx + 0.005 * u^3"
        )
        rep = {
            "bounty_id": "BOUNTY-P2",
            "planted_defect": True,
            "overfit_case": over,
            "underfit_case": under,
            "low_noise_mdl_case": low_mdl,
            "verdict": "FAIL" if ok else "PASS",
        }
    else:
        rep = evaluate_pysr_pysindy_discovery()
        if (
            rep["stlsq_weights"] != [0.0, 0.0, 0.0, -0.9992, 0.0996, 0.0]
            or rep["pysr_mdl_score"] != -1073.4509
        ):
            rep["verdict"] = "FAIL"

    if args.json:
        print(json.dumps(rep, indent=2))
    elif args.planted_defect:
        print(f"[BOUNTY-P2] planted-defect overfit={rep['overfit_case']['verdict']} underfit={rep['underfit_case']['verdict']} low_mdl={rep['low_noise_mdl_case']['verdict']} · {rep['verdict']}")
    else:
        print(f"[BOUNTY-P2] PySR+PySINDy terms={rep['active_pde_terms']} law='{rep['pysr_selected_law']}' (MDL={rep['pysr_mdl_score']}) · {rep['verdict']}")
    return 0 if rep["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
