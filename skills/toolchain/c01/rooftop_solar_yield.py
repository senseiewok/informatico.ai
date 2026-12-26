#!/usr/bin/env python3
"""Python twin for City Tool C.01 (rooftop-solar-yield).

Standard library only. Reads all coefficients and input bounds from
src/toolchain/c01/files/model.json, or from a model.json beside this file; holds no coefficient or default of its own.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_REPO_MODEL = Path(*HERE.parts[:-3]) / "src" / "toolchain" / "c01" / "files" / "model.json"
DEFAULT_MODEL_PATH = _REPO_MODEL if _REPO_MODEL.is_file() else HERE / "model.json"  # downloaded: keep both files together

DRIVER_CANDIDATES = (
    "usable_roof_pct",
    "in_plane_irradiation_kwh_m2_yr",
    "module_efficiency_pct",
    "system_loss_pct",
)


def _require_finite_number(raw: object, name: str) -> float:
    if isinstance(raw, bool) or not isinstance(raw, (int, float)):
        raise ValueError(f"{name}: expected a finite number, got {type(raw).__name__}")
    val = float(raw)
    if not math.isfinite(val):
        raise ValueError(f"{name}: value must be finite")
    return val


def _validate_model(model: dict) -> tuple[dict, dict]:
    if not isinstance(model, dict):
        raise ValueError("model.json must contain a JSON object")
    coeffs = model.get("coefficients")
    inputs_spec = model.get("inputs")
    if not isinstance(coeffs, dict) or not isinstance(inputs_spec, dict):
        raise ValueError("model.json must define 'coefficients' and 'inputs' objects")
    for cid in ("stc_irradiance_kw_per_m2", "thermal_irradiance_loss_low", "thermal_irradiance_loss_high"):
        entry = coeffs.get(cid)
        if not isinstance(entry, dict):
            raise ValueError(f"model.json missing coefficient '{cid}'")
        val = _require_finite_number(entry.get("value"), cid)
        lo = _require_finite_number(entry.get("min"), f"{cid}.min")
        hi = _require_finite_number(entry.get("max"), f"{cid}.max")
        if not (lo <= val <= hi):
            raise ValueError(f"coefficient '{cid}'={val} lies outside [{lo}, {hi}]")
    if coeffs["thermal_irradiance_loss_low"]["value"] >= coeffs["thermal_irradiance_loss_high"]["value"]:
        raise ValueError("thermal_irradiance_loss_low must be strictly less than thermal_irradiance_loss_high")
    return coeffs, inputs_spec


def _compute_core(vals: dict[str, float], coeffs: dict) -> tuple[float, float, float, float, float, float, float]:
    stc_kw_m2 = float(coeffs["stc_irradiance_kw_per_m2"]["value"])
    loss_th_low = float(coeffs["thermal_irradiance_loss_low"]["value"])
    loss_th_high = float(coeffs["thermal_irradiance_loss_high"]["value"])

    usable_area_m2 = vals["roof_area_m2"] * (vals["usable_roof_pct"] / 100.0)
    peak_power_kwp = usable_area_m2 * (vals["module_efficiency_pct"] / 100.0) * stc_kw_m2
    ideal_stc_kwh_yr = peak_power_kwp * (vals["in_plane_irradiation_kwh_m2_yr"] / stc_kw_m2)

    bos_keep = 1.0 - (vals["system_loss_pct"] / 100.0)
    pr_low = (1.0 - loss_th_high) * bos_keep
    pr_high = (1.0 - loss_th_low) * bos_keep

    low_kwh_yr = ideal_stc_kwh_yr * pr_low
    high_kwh_yr = ideal_stc_kwh_yr * pr_high
    return usable_area_m2, peak_power_kwp, ideal_stc_kwh_yr, pr_low, pr_high, low_kwh_yr, high_kwh_yr


def estimate(inputs: dict, model: dict) -> dict:
    """Compute annual AC rooftop PV energy range (kWh/yr), steps, and dominant site/system driver."""
    coeffs, inputs_spec = _validate_model(model)
    if not isinstance(inputs, dict):
        raise ValueError("inputs must be a mapping of input ids to numbers")

    unknown = sorted(set(inputs) - set(inputs_spec))
    if unknown:
        raise ValueError(f"unknown input(s): {', '.join(unknown)}")

    vals: dict[str, float] = {}
    for iid, spec in inputs_spec.items():
        raw = inputs.get(iid, spec.get("default"))
        if raw is None:
            raise ValueError(f"{iid}: required input is missing ('Your value')")
        val = _require_finite_number(raw, iid)
        lo = _require_finite_number(spec["min"], f"{iid}.min")
        hi = _require_finite_number(spec["max"], f"{iid}.max")
        if not (lo <= val <= hi):
            reason = spec.get("guard_en") or f"{iid} must be between {lo} and {hi} {spec.get('unit', '')}".strip()
            raise ValueError(f"{iid}={val} outside [{lo}, {hi}] {spec.get('unit', '')}: {reason}")
        vals[iid] = val

    usable_area_m2, peak_power_kwp, ideal_stc_kwh_yr, pr_low, pr_high, low_kwh_yr, high_kwh_yr = _compute_core(
        vals, coeffs
    )

    best_driver = DRIVER_CANDIDATES[0]
    best_swing = -1.0
    for cand in DRIVER_CANDIDATES:
        spec = inputs_spec[cand]
        at_min = dict(vals)
        at_min[cand] = float(spec["min"])
        _, _, _, _, _, lo_min, hi_min = _compute_core(at_min, coeffs)
        mid_min = 0.5 * (lo_min + hi_min)

        at_max = dict(vals)
        at_max[cand] = float(spec["max"])
        _, _, _, _, _, lo_max, hi_max = _compute_core(at_max, coeffs)
        mid_max = 0.5 * (lo_max + hi_max)

        swing = abs(mid_max - mid_min)
        if swing > best_swing:
            best_swing = swing
            best_driver = cand

    unit = str(model.get("output_unit", "kWh/yr"))
    return {
        "low": low_kwh_yr,
        "high": high_kwh_yr,
        "unit": unit,
        "driver": best_driver,
        "steps": [
            {
                "label_en": "Usable unshaded panel area on roof",
                "label_es": "Área útil de paneles sin sombra en el techo",
                "value": usable_area_m2,
                "unit": "m²",
            },
            {
                "label_en": "Installed peak DC capacity at Standard Test Conditions",
                "label_es": "Potencia pico DC instalada en condiciones estándar (STC)",
                "value": peak_power_kwp,
                "unit": "kWp",
            },
            {
                "label_en": "Ideal annual STC energy before thermal and system losses",
                "label_es": "Energía anual ideal en STC antes de pérdidas térmicas y del sistema",
                "value": ideal_stc_kwh_yr,
                "unit": unit,
            },
            {
                "label_en": "Effective performance ratio (hotter roof / higher thermal-irradiance loss end)",
                "label_es": "Rendimiento global efectivo (techo más cálido / extremo de mayor pérdida térmica)",
                "value": pr_low * 100.0,
                "unit": "%",
            },
            {
                "label_en": "Effective performance ratio (temperate roof / lower thermal loss end)",
                "label_es": "Rendimiento global efectivo (techo templado / extremo de menor pérdida térmica)",
                "value": pr_high * 100.0,
                "unit": "%",
            },
        ],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Estimate annual AC electricity from rooftop solar panels (City Tool C.01).")
    ap.add_argument("--model", type=Path, default=DEFAULT_MODEL_PATH, help="Path to model.json")
    ap.add_argument("--roof-area-m2", type=float, required=True)
    ap.add_argument("--usable-roof-pct", type=float, required=True)
    ap.add_argument("--in-plane-irradiation", type=float, required=True)
    ap.add_argument("--module-efficiency-pct", type=float, default=None)
    ap.add_argument("--system-loss-pct", type=float, default=None)
    args = ap.parse_args(argv)

    model = json.loads(args.model.read_text(encoding="utf-8"))
    payload: dict[str, float] = {
        "roof_area_m2": args.roof_area_m2,
        "usable_roof_pct": args.usable_roof_pct,
        "in_plane_irradiation_kwh_m2_yr": args.in_plane_irradiation,
    }
    if args.module_efficiency_pct is not None:
        payload["module_efficiency_pct"] = args.module_efficiency_pct
    if args.system_loss_pct is not None:
        payload["system_loss_pct"] = args.system_loss_pct

    res = estimate(payload, model)
    print(json.dumps(res, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except ValueError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(2)
