#!/usr/bin/env python3
"""BOUNTY-E1: Simplified SIMP Compliance Surrogate & Carbon Mass-Balance Model (not a prize entry or design method)."""
from __future__ import annotations

import argparse
import json
import math
import sys

BASELINE_CO2, MAX_NET_CO2, COMP_GAIN, COMP_EXP, MAX_COMP = 148.0, 45.0, 0.40, 1.35, 1.35


def evaluate_simp_mineralized_slab(vol_frac: float = 0.35, co2_mineralized_kg_m2: float = 12.4) -> dict:
    if isinstance(vol_frac, bool) or not math.isfinite(vol_frac) or not (0.0 < vol_frac <= 1.0):
        raise ValueError(f"vol_frac must be finite and lie in (0, 1], got {vol_frac!r}")
    if isinstance(co2_mineralized_kg_m2, bool) or not math.isfinite(co2_mineralized_kg_m2) or co2_mineralized_kg_m2 < 0.0:
        raise ValueError(f"co2_mineralized_kg_m2 must be finite and non-negative, got {co2_mineralized_kg_m2!r}")
    raw_co2 = BASELINE_CO2 * vol_frac
    net_co2 = raw_co2 - co2_mineralized_kg_m2
    comp = 1.0 + COMP_GAIN * ((1.0 - vol_frac) ** COMP_EXP)
    ok_c, ok_k = net_co2 < MAX_NET_CO2, comp < MAX_COMP
    return {
        "bounty_id": "BOUNTY-E1",
        "volume_fraction": round(vol_frac, 4),
        "mass_reduction_pct": round((1.0 - vol_frac) * 100.0, 1),
        "raw_embodied_co2_kg_m2": round(raw_co2, 2),
        "co2_mineralized_kg_m2": round(co2_mineralized_kg_m2, 2),
        "net_embodied_co2_kg_m2": round(net_co2, 2),
        "compliance_ratio_c_over_c0": round(comp, 3),
        "passes_carbon_ceiling": ok_c,
        "passes_compliance_bound": ok_k,
        "passes_simp_slab_benchmark": ok_c and ok_k,
        "verdict": "PASS" if (ok_c and ok_k) else "FAIL",
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="BOUNTY-E1 SIMP compliance surrogate & carbon model.")
    ap.add_argument("--planted-defect", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(sys.argv[1:] if argv is None else argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if args.planted_defect:
        c1 = evaluate_simp_mineralized_slab(0.35, 0.0)
        c2 = evaluate_simp_mineralized_slab(0.50, 12.4)
        c3 = evaluate_simp_mineralized_slab(0.08, 12.4)
        caught = (
            c1["verdict"] == "FAIL" and not c1["passes_simp_slab_benchmark"]
            and c1["passes_compliance_bound"] and not c1["passes_carbon_ceiling"]
            and c2["verdict"] == "FAIL" and not c2["passes_simp_slab_benchmark"]
            and c2["passes_compliance_bound"] and not c2["passes_carbon_ceiling"]
            and c3["verdict"] == "FAIL" and not c3["passes_simp_slab_benchmark"]
            and c3["passes_carbon_ceiling"] and not c3["passes_compliance_bound"]
        )
        rep = {
            "bounty_id": "BOUNTY-E1",
            "planted_defect": bool(args.planted_defect),
            "unmineralized_case": c1,
            "overdense_case": c2,
            "understiff_case": c3,
            "verdict": "FAIL" if caught else "PASS",
        }
        print(json.dumps(rep, indent=2) if args.json else f"[BOUNTY-E1 PLANTED-DEFECT] {rep['verdict']}")
        return 1 if rep["verdict"] == "FAIL" else 0
    rep = evaluate_simp_mineralized_slab()
    if args.json:
        print(json.dumps(rep, indent=2))
    else:
        print(f"[BOUNTY-E1] V/V0={rep['volume_fraction']} -> Net CO2={rep['net_embodied_co2_kg_m2']} kg/m2 (<45 target), c/c0={rep['compliance_ratio_c_over_c0']} · {rep['verdict']}")
    return 0 if rep["verdict"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
