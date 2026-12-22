#!/usr/bin/env python3
"""Verifier for City Tool C.01 (rooftop-solar-yield).

Recomputes the worked example and every figure printed on the English and Mexican Spanish pages
and in worked-example.csv within half of each printed figure's last digit, tests every corner of
the five input ranges (and out-of-range rejection), and under --planted-defect perturbs one model
coefficient and exits non-zero when the printed page figures no longer match.
"""
from __future__ import annotations

import argparse
import copy
import csv
import importlib.util
import itertools
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
MODEL_PATH = ROOT / "src" / "toolchain" / "c01" / "files" / "model.json"
CSV_PATH = ROOT / "src" / "toolchain" / "c01" / "files" / "worked-example.csv"
EN_PAGE = ROOT / "src" / "toolchain" / "c01" / "index.html"
ES_PAGE = ROOT / "src" / "es-mx" / "toolchain" / "c01" / "index.html"
TWIN_PATH = HERE / "rooftop_solar_yield.py"


def _load_twin():
    spec = importlib.util.spec_from_file_location("c01_twin", TWIN_PATH)
    mod = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(mod)
    return mod


def _load_tool_def() -> dict:
    sys.path.insert(0, str(ROOT / "tools"))
    from folios.city_tools import CITY_TOOLS_BY_SLUG  # noqa: E402

    return CITY_TOOLS_BY_SLUG["c01"]


def _fmt_num(x: float | int) -> str:
    if isinstance(x, int) and not isinstance(x, bool):
        return f"{x:,}"
    ax = abs(x)
    if ax >= 100 or ax == 0:
        return f"{x:,.0f}"
    decimals = 2
    while ax < 10 ** (2 - decimals) and decimals < 12:
        decimals += 1
    if ax >= 10:
        decimals = 1
    return f"{x:,.{decimals}f}"


def _parse_printed_num(num_text: str) -> tuple[float, float]:
    """Return (numeric_value, half_last_printed_digit_tolerance)."""
    clean = num_text.strip().replace(",", "")
    val = float(clean)
    if "." in clean:
        decimals = len(clean.split(".", 1)[1])
        tol = 0.5 * (10 ** (-decimals))
    else:
        tol = 0.5
    return val, tol


def _extract_table_numbers(html_text: str, table_attr: str) -> list[str]:
    m = re.search(rf'<table[^>]*\b{re.escape(table_attr)}\b[^>]*>(.*?)</table>', html_text, re.S)
    if not m:
        raise ValueError(f"missing table [{table_attr}]")
    cells = re.findall(r"<tr><td[^>]*>.*?</td><td>([^<]+)</td></tr>", m.group(1), re.S)
    out = []
    for cell in cells:
        nm = re.match(r"^\s*([0-9][0-9,]*(?:\.[0-9]+)?)\b", cell)
        if not nm:
            raise ValueError(f"could not parse number from table cell: {cell!r}")
        out.append(nm.group(1))
    return out


def _extract_range_numbers(html_text: str, tag_pattern: str) -> tuple[str, str]:
    m = re.search(tag_pattern, html_text, re.S)
    if not m:
        raise ValueError(f"missing range element matching {tag_pattern}")
    rm = re.search(r"([0-9][0-9,]*(?:\.[0-9]+)?)\s*–\s*([0-9][0-9,]*(?:\.[0-9]+)?)", m.group(1))
    if not rm:
        raise ValueError(f"could not parse range from {m.group(1)!r}")
    return rm.group(1), rm.group(2)


def run_checks(planted_defect: bool = False) -> list[str]:
    errors: list[str] = []
    twin = _load_twin()
    tool = _load_tool_def()
    model = json.loads(MODEL_PATH.read_text(encoding="utf-8"))

    if planted_defect:
        model = copy.deepcopy(model)
        # Perturb hot-climate thermal/low-irradiance loss from 0.154 to 0.11 within [0.08, 0.154]
        model["coefficients"]["thermal_irradiance_loss_high"]["value"] = 0.11

    worked = dict(tool["worked_example"])
    res = twin.estimate(worked, model)

    # 1. Check every corner of the 5-input hypercube (2^5 = 32 extremes) and out-of-range guards
    specs = model["inputs"]
    keys = list(specs.keys())
    for bounds in itertools.product((False, True), repeat=len(keys)):
        case = {k: float(specs[k]["max"] if hi else specs[k]["min"]) for k, hi in zip(keys, bounds)}
        cres = twin.estimate(case, model)
        if not (0.0 < cres["low"] < cres["high"]):
            errors.append(f"invalid range at corner {case}: {cres['low']} .. {cres['high']}")
        if _fmt_num(cres["low"]) == _fmt_num(cres["high"]):
            errors.append(f"range collapses to one printed figure at corner {case}: {_fmt_num(cres['low'])}")

    for k, sp in specs.items():
        for bad in (float(sp["min"]) - 0.5, float(sp["max"]) + 0.5):
            bad_case = dict(worked)
            bad_case[k] = bad
            try:
                twin.estimate(bad_case, model)
                errors.append(f"input guard failed to reject {k}={bad}")
            except ValueError:
                pass

    # 2. Check worked-example.csv against recomputed output
    if not CSV_PATH.is_file():
        errors.append(f"missing {CSV_PATH}")
    else:
        rows = list(csv.DictReader(CSV_PATH.read_text(encoding="utf-8").splitlines()))
        low_rows = [r for r in rows if r["kind"] == "result_low"]
        high_rows = [r for r in rows if r["kind"] == "result_high"]
        if len(low_rows) != 1 or len(high_rows) != 1:
            errors.append("worked-example.csv missing result_low or result_high row")
        else:
            if abs(float(low_rows[0]["value"]) - res["low"]) > 1e-6:
                errors.append(f"worked-example.csv result_low={low_rows[0]['value']} != {res['low']}")
            if abs(float(high_rows[0]["value"]) - res["high"]) > 1e-6:
                errors.append(f"worked-example.csv result_high={high_rows[0]['value']} != {res['high']}")

    # 3. Check every printed figure on both EN and ES-MX built pages within half last printed digit
    expected_inputs = [float(worked[i["id"]]) for i in tool["inputs"]]
    expected_steps = [float(s["value"]) for s in res["steps"]]

    for label, page_path in (("EN", EN_PAGE), ("ES-MX", ES_PAGE)):
        if not page_path.is_file():
            errors.append(f"missing {label} page: {page_path}")
            continue
        html_text = page_path.read_text(encoding="utf-8")

        for kind_name, tag_rx in (
            ("live-output", r"<output[^>]*\bdata-city-result\b[^>]*>(.*?)</output>"),
            ("worked-range", r"<p[^>]*\bdata-city-worked-range\b[^>]*>(.*?)</p>"),
        ):
            lo_txt, hi_txt = _extract_range_numbers(html_text, tag_rx)
            lo_val, lo_tol = _parse_printed_num(lo_txt)
            hi_val, hi_tol = _parse_printed_num(hi_txt)
            if abs(lo_val - res["low"]) > lo_tol + 1e-9:
                errors.append(f"{label} {kind_name} low {lo_txt} differs from twin {res['low']:.4f} (tol {lo_tol})")
            if abs(hi_val - res["high"]) > hi_tol + 1e-9:
                errors.append(f"{label} {kind_name} high {hi_txt} differs from twin {res['high']:.4f} (tol {hi_tol})")

        inp_nums = _extract_table_numbers(html_text, "data-city-worked-inputs")
        if len(inp_nums) != len(expected_inputs):
            errors.append(f"{label} worked-inputs count {len(inp_nums)} != {len(expected_inputs)}")
        else:
            for idx, (ptxt, exp) in enumerate(zip(inp_nums, expected_inputs)):
                pval, ptol = _parse_printed_num(ptxt)
                if abs(pval - exp) > ptol + 1e-9:
                    errors.append(f"{label} worked-input[{idx}] {ptxt} differs from {exp} (tol {ptol})")

        step_nums = _extract_table_numbers(html_text, "data-city-worked-steps")
        if len(step_nums) != len(expected_steps):
            errors.append(f"{label} worked-steps count {len(step_nums)} != {len(expected_steps)}")
        else:
            for idx, (ptxt, exp) in enumerate(zip(step_nums, expected_steps)):
                pval, ptol = _parse_printed_num(ptxt)
                if abs(pval - exp) > ptol + 1e-9:
                    errors.append(f"{label} worked-step[{idx}] {ptxt} differs from {exp:.4f} (tol {ptol})")

    return errors


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--planted-defect", action="store_true", help="Perturb one coefficient and verify failure")
    args = ap.parse_args(argv)

    errors = run_checks(planted_defect=args.planted_defect)
    if errors:
        for err in errors:
            print(f"FAIL: {err}", file=sys.stderr)
        return 1
    print("PASS: c01 rooftop_solar_yield worked example, 32 range corners, input guards, CSV, and EN/ES-MX page figures match.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
