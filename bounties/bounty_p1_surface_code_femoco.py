#!/usr/bin/env python3
"""BOUNTY-P1: Surface-Code Threshold Scaling & Illustrative FeMoCo Tile Footprint Model.
Worked Python example; not a prize entry and does not run Stim, PySCF, PyMatching, or Lean 4.
"""
from __future__ import annotations

import argparse
import json
import math
import sys

PREFACTOR = 0.03
DEFAULT_P_TH = 0.01
SURVIVAL_CEILING = 1e-12
DEFAULT_DATA_TILES = 114
DEFAULT_FACTORY_TILES = 180


def _validate_prob(value: float, name: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not (0.0 < value < 1.0):
        raise ValueError(f"{name} must be finite and lie in (0, 1), got {value!r}")
    return float(value)


def _validate_odd_distance(value: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 3 or value % 2 == 0:
        raise ValueError(f"distance must be an odd integer >= 3, got {value!r}")
    return value


def _validate_tile_count(value: int, name: str, minimum: int) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}, got {value!r}")
    return value


def estimate_femoco_surface_code(
    p_phys: float = 0.001,
    distance: int = 27,
    p_th: float = DEFAULT_P_TH,
    n_data_tiles: int = DEFAULT_DATA_TILES,
    n_factory_tiles: int = DEFAULT_FACTORY_TILES,
) -> dict:
    p_phys = _validate_prob(p_phys, "p_phys")
    p_th = _validate_prob(p_th, "p_th")
    distance = _validate_odd_distance(distance)
    n_data_tiles = _validate_tile_count(n_data_tiles, "n_data_tiles", 1)
    n_factory_tiles = _validate_tile_count(n_factory_tiles, "n_factory_tiles", 0)

    exponent = (distance + 1) // 2
    p_logical_per_round = PREFACTOR * ((p_phys / p_th) ** exponent)
    total_logical_tiles = n_data_tiles + n_factory_tiles
    total_physical_qubits = total_logical_tiles * 2 * (distance ** 2)

    sub_threshold = p_phys < p_th
    meets_survival_ceiling = p_logical_per_round < SURVIVAL_CEILING
    includes_distillation_factories = n_factory_tiles >= 1
    passes = sub_threshold and meets_survival_ceiling and includes_distillation_factories
    verdict = "PASS" if passes else "FAIL"
    return {
        "bounty_id": "BOUNTY-P1",
        "code_distance_d": distance,
        "p_phys": p_phys,
        "p_th": p_th,
        "n_data_tiles": n_data_tiles,
        "n_factory_tiles": n_factory_tiles,
        "total_logical_tiles": total_logical_tiles,
        "logical_error_per_round": p_logical_per_round,
        "total_physical_qubits": total_physical_qubits,
        "sub_threshold": sub_threshold,
        "meets_survival_ceiling": meets_survival_ceiling,
        "includes_distillation_factories": includes_distillation_factories,
        "passes_surface_code_benchmark": passes,
        "verdict": verdict,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(
        description="BOUNTY-P1 surface-code threshold scaling & illustrative FeMoCo tile estimator."
    )
    ap.add_argument("--planted-defect", action="store_true", help="Run negative-control planted defects.")
    ap.add_argument("--json", action="store_true", help="Emit JSON output.")
    args = ap.parse_args(sys.argv[1:] if argv is None else argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    if args.planted_defect:
        c1 = estimate_femoco_surface_code(p_phys=DEFAULT_P_TH, distance=27)
        c2 = estimate_femoco_surface_code(p_phys=0.001, distance=15)
        c3 = estimate_femoco_surface_code(p_phys=0.001, distance=27, n_factory_tiles=0)
        caught = (
            c1["verdict"] == "FAIL"
            and not c1["sub_threshold"]
            and not c1["meets_survival_ceiling"]
            and c1["includes_distillation_factories"]
            and c2["verdict"] == "FAIL"
            and c2["sub_threshold"]
            and not c2["meets_survival_ceiling"]
            and c2["includes_distillation_factories"]
            and c3["verdict"] == "FAIL"
            and c3["sub_threshold"]
            and c3["meets_survival_ceiling"]
            and not c3["includes_distillation_factories"]
        )
        rep = {
            "bounty_id": "BOUNTY-P1",
            "planted_defect": bool(args.planted_defect),
            "above_threshold_case": c1,
            "shallow_distance_case": c2,
            "omitted_factory_case": c3,
            "verdict": "FAIL" if caught else "PASS",
        }
        print(json.dumps(rep, indent=2) if args.json else f"[BOUNTY-P1 PLANTED-DEFECT] {rep['verdict']}")
        return 1 if rep["verdict"] == "FAIL" else 0

    rep = estimate_femoco_surface_code()
    if args.json:
        print(json.dumps(rep, indent=2))
    else:
        print(
            f"[BOUNTY-P1] d={rep['code_distance_d']}, p_phys={rep['p_phys']} -> "
            f"P_L={rep['logical_error_per_round']:.2e}, Q_phys={rep['total_physical_qubits']:,} · {rep['verdict']}"
        )
    return 0 if rep["passes_surface_code_benchmark"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
