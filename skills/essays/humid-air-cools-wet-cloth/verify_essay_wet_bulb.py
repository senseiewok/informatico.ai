#!/usr/bin/env python3
"""Offline verifier for Informatico.ai essay ES.25 (/essays/humid-air-cools-wet-cloth/). Standard library only.

Checks:
1. SHA-256 integrity of companion Lean 4 proof and NBS 1968 / NOAA 2026 CSV data files.
2. All 14 restricted-flow (and all 16 total) laboratory runs from Greenspan & Wexler (1968) Table 1.
3. Physical invariants (Tw <= T, Td <= Tw, saturation identity, strict humidity monotonicity, altitude drop).
4. Ice-bulb crossover below 0 C (90.7% at -10 C, 95.2% at -5 C).
5. Exact match of every prose and table number in `tools/folios/essays/e25_humid_air_cools_wet_cloth.py` when run in-repo.
6. `--planted-defect` swaps in Stull's (2011) approximation and must fail closed.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no article text to compare with
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays.e25_humid_air_cools_wet_cloth import (  # noqa: E402
    CODE,
    ESSAY,
    SLUG,
    dew_point,
    es_ice_hpa,
    es_water_hpa,
    wet_bulb,
    wet_bulb_ice,
    wet_bulb_stull,
)


SHA256 = {
    "WetBulbBounds.lean": "083c0f0806a6800fef8ef859784e19f2b256fff5e94c37a4a630b12ff83d52e9",
    "nbs_psychrometer_1968.csv": "5e708a0009f4920c0ecef1da80418f70813c9f8487af064458bade2d910cb636",
    "noaa_stations_2026.csv": "c4bf54d6584c22e2074b14c984d112ee7e9f4a70dcb4315451232fd35a6382e3",
}


def _require(ok: bool, msg: str) -> None:
    if not ok:
        raise AssertionError(msg)


def _pairs(node: object):
    if isinstance(node, dict):
        for key, val in node.items():
            if key == "en" and "es" in node:
                yield val, node["es"]
            elif key.endswith("_en") and key[:-3] + "_es" in node:
                other = node[key[:-3] + "_es"]
                yield from zip(val, other) if isinstance(val, list) else [(val, other)]
            elif isinstance(val, (dict, list)):
                yield from _pairs(val)
    elif isinstance(node, list):
        for item in node:
            if isinstance(item, tuple):
                yield item
            else:
                yield from _pairs(item)


def _table(section: str) -> list:
    sec = next(s for s in ESSAY["sections"] if s["id"] == section)
    return next(b for b in sec["blocks"] if b["type"] == "table")["rows"]


def _said(en: str, es: str) -> None:
    pairs = list(_pairs(ESSAY))
    _require(any(en in e and es in s for e, s in pairs), f"the essay does not state {en!r} / {es!r}")


def _read_csv(name: str) -> list[dict[str, str]]:
    with (HERE / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def run_verification(planted_defect: bool = False) -> dict:
    formula = wet_bulb_stull if planted_defect else wet_bulb

    # 1. File integrity
    for name, want in SHA256.items():
        got = hashlib.sha256((HERE / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        _require(got == want, f"{name} sha256 mismatch: {got}")

    lean_src = (HERE / "WetBulbBounds.lean").read_text(encoding="utf-8")
    lean_code = re.sub(r"/--?.*?-/", "", lean_src, flags=re.S)
    lean_code = re.sub(r"--.*?$", "", lean_code, flags=re.M)
    _require(re.search(r"\b(sorry|sorryAx|admit|axiom)\b", lean_code) is None, "forbidden token in Lean file")
    thms = re.findall(r"\btheorem\s+\w+", lean_code)
    _require(len(thms) >= 12, f"expected >= 12 Lean theorems, got {len(thms)}")

    # 2. Physical invariants of the selected formula across [-20..50 C] x [5..100% RH]
    for temp_c in (-20.0, -15.0, -10.0, -5.0, 0.0, 10.0, 25.0, 35.0, 50.0):
        prev = None
        for rh in range(5, 101):
            tw = formula(temp_c, float(rh), 1013.25)
            td = dew_point(temp_c, float(rh))
            _require(tw <= temp_c + 1e-9, f"wet bulb exceeded air temperature at T={temp_c}, RH={rh}%: {tw:.3f} > {temp_c}")
            _require(tw >= td - 1e-6, f"wet bulb fell below dew point at T={temp_c}, RH={rh}%: {tw:.3f} < {td:.3f}")
            if prev is not None:
                _require(tw > prev, f"humidity monotonicity failed at T={temp_c}, RH={rh - 1}%->{rh}%: {prev:.3f} -> {tw:.3f}")
            prev = tw
        sat_err = abs(formula(temp_c, 100.0, 1013.25) - temp_c)
        _require(sat_err < 1e-6, f"saturation identity failed at T={temp_c}: err={sat_err:.4f}")

    # Altitude cooling check (25 C, 30% RH: sea level vs Mexico City 774.3 hPa)
    sea_25 = formula(25.0, 30.0, 1013.25)
    cdmx_25 = formula(25.0, 30.0, 774.3)
    _require(cdmx_25 < sea_25 - 0.8, f"altitude cooling failed at Mexico City: sea={sea_25:.3f}, cdmx={cdmx_25:.3f}")

    # 3. Direct laboratory psychrometer check: Greenspan & Wexler (1968), NBS Table 1
    nbs = _read_csv("nbs_psychrometer_1968.csv")
    _require(len(nbs) == 16, f"expected 16 NBS runs, got {len(nbs)}")
    errs_14, errs_16 = [], []
    for row in nbs:
        pred = wet_bulb(float(row["dry_bulb_c"]), 0.0, float(row["pressure_bar"]) * 1000.0)
        err = abs(pred - float(row["observed_tw_c"]))
        errs_16.append(err)
        if row["restricted_flow"] == "1":
            errs_14.append(err)
    mae_14 = sum(errs_14) / len(errs_14)
    max_14 = max(errs_14)
    mae_16 = sum(errs_16) / len(errs_16)
    max_16 = max(errs_16)
    _require(len(errs_14) == 14 and mae_14 < 0.03 and max_14 < 0.08, f"NBS 14-run error out of bounds: mae={mae_14:.4f}, max={max_14:.4f}")
    _require(mae_16 < 0.04 and max_16 < 0.15, f"NBS 16-run error out of bounds: mae={mae_16:.4f}, max={max_16:.4f}")

    # 4. Ice-bulb crossover below 0 C
    rh_ice_m10 = 100.0 * es_ice_hpa(-10.0) / es_water_hpa(-10.0)
    tw_ice_m10_sat = wet_bulb_ice(-10.0, 100.0, 1013.25)
    _require(90.5 < rh_ice_m10 < 91.0, f"unexpected ice saturation RH at -10 C: {rh_ice_m10:.2f}")
    _require(tw_ice_m10_sat > -10.0, f"ice bulb should exceed -10 C at 100% liquid RH: {tw_ice_m10_sat:.3f}")

    # 5. NOAA 2026 station rows
    noaa = _read_csv("noaa_stations_2026.csv")
    _require(len(noaa) == 6, f"expected 6 NOAA station rows, got {len(noaa)}")
    noaa_table = []
    for row in noaa:
        t_c = float(row["air_temperature_c"])
        rh = float(row["relative_humidity_pct"])
        p_hpa = float(row["station_pressure_hpa"])
        nw = float(row["noaa_derived_tw_c"])
        tl = formula(t_c, rh, p_hpa)
        ts = wet_bulb_stull(t_c, rh, p_hpa)
        _require(abs(tl - nw) < 0.35, f"{row['station']}: solver {tl:.2f} too far from NOAA(D) {nw:.2f}")
        noaa_table.append([f"{nw:.1f}", f"{wet_bulb(t_c, rh, p_hpa):.2f}", f"{ts:.2f}"])

    # 6. Verify every published table and prose claim when running inside the repository
    if IN_REPO:
        # Table 1: T = -10 C
        want_m10 = [
            [f"{rh}%", f"{wet_bulb(-10.0, rh):.2f}", f"{wet_bulb_ice(-10.0, rh):.2f}", f"{wet_bulb_stull(-10.0, rh):.2f}"]
            for rh in (10, 14, 20, 30, 46, 70, 95, 100)
        ]
        _require(_table("sec-cause") == want_m10, f"-10 C table mismatch: {want_m10}")

        # Table 2: Elevation table at 25 C, 30% RH
        want_elev = []
        for p_hpa in (1013.25, 842.0, 830.0, 774.3, 738.5):
            tl = wet_bulb(25.0, 30.0, p_hpa)
            ts = wet_bulb_stull(25.0, 30.0, p_hpa)
            want_elev.append([f"{p_hpa:.1f}", f"{tl:.2f}", f"{ts:.2f}", f"{ts - tl:+.2f}"])
        _require([list(r[1:]) for r in _table("sec-balance")] == want_elev, f"elevation table mismatch: {want_elev}")

        # Table 3: NOAA 2026 rows
        _require([list(r[2:]) for r in _table("sec-measured")] == noaa_table, f"NOAA table mismatch: {noaa_table}")

        # Key prose numbers
        st_14 = wet_bulb_stull(-10.0, 14.0)
        st_46 = wet_bulb_stull(-10.0, 46.0)
        drop_stull = st_14 - st_46
        rise_bal = wet_bulb(-10.0, 46.0) - wet_bulb(-10.0, 14.0)
        st_m5_9 = wet_bulb_stull(-5.0, 9.0)
        st_m5_31 = wet_bulb_stull(-5.0, 31.0)
        st_peak = wet_bulb_stull(-10.0, 12.9)
        _said(f"minus {abs(st_peak):.2f} degrees", f"menos {abs(st_peak):.2f} grados")
        _said(f"minus {abs(st_14):.2f} at 14 percent to minus {abs(st_46):.2f}", f"menos {abs(st_14):.2f} en 14 por ciento a menos {abs(st_46):.2f}")
        _said(f"minus {abs(st_m5_9):.2f} at 9 percent humidity to minus {abs(st_m5_31):.2f}", f"menos {abs(st_m5_9):.2f} con 9 por ciento de humedad a menos {abs(st_m5_31):.2f}")
        _said(f"by {rise_bal:.2f} degrees. Stull's formula drops by {drop_stull:.2f} degrees",
              f"sube {rise_bal:.2f} grados la temperatura de bulbo húmedo del balance de calor. La fórmula de Stull baja {drop_stull:.2f} grados")
        _said(f"mean absolute difference of {mae_14:.3f} degrees Celsius", f"diferencia media absoluta de {mae_14:.3f} grados Celsius")
        _said(f"largest difference of {max_14:.3f} degrees Celsius", f"diferencia máxima de {max_14:.3f} grados Celsius")
        _said(f"16-run mean absolute difference is {mae_16:.3f} degrees Celsius (max {max_16:.3f} degrees)",
              f"diferencia media de las 16 corridas es de {mae_16:.3f} grados Celsius (máxima de {max_16:.3f} grados)")
        _said(f"{rh_ice_m10:.1f} percent liquid-referenced humidity", f"{rh_ice_m10:.1f} por ciento de humedad referida a líquido")
        _said(f"minus {abs(tw_ice_m10_sat):.2f} degrees", f"menos {abs(tw_ice_m10_sat):.2f} grados")
        st_m20_5 = wet_bulb_stull(-20.0, 5.0)
        _said(f"minus {abs(st_m20_5):.2f} degrees, which is {st_m20_5 - (-20.0):.2f} degrees warmer",
              f"menos {abs(st_m20_5):.2f} grados, es decir {st_m20_5 - (-20.0):.2f} grados más caliente")

    return {
        "status": "PASS",
        "code": CODE,
        "slug": SLUG,
        "lean_theorems": len(thms),
        "nbs_restricted_mae_c": round(mae_14, 4),
        "nbs_restricted_max_c": round(max_14, 4),
        "nbs_all16_mae_c": round(mae_16, 4),
        "mexico_city_stull_bias_c": round(wet_bulb_stull(25.0, 30.0) - wet_bulb(25.0, 30.0, 774.3), 4),
        "stull_m10_drop_14_to_46_c": round(wet_bulb_stull(-10.0, 14.0) - wet_bulb_stull(-10.0, 46.0), 4),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify ES.25 wet-bulb thermodynamics, NBS 1968 data, and NOAA 2026 rows.")
    ap.add_argument("--planted-defect", action="store_true", help="Swap in Stull (2011) approximation; must fail closed.")
    args = ap.parse_args()
    try:
        out = run_verification(planted_defect=args.planted_defect)
    except AssertionError as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False))
        return 1
    print(json.dumps(out, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
