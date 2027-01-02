#!/usr/bin/env python3
"""Offline verifier for Informatico.ai essay ES.26 (/essays/stronger-wind-feels-warmer/). Standard library only.

Checks:
1. SHA-256 integrity of WindChillBounds.lean and noaa_wind_2026.csv, plus zero-sorry/escape-hatch check
   and >= 13 public Lean theorems.
2. Physical invariants across T in [-60..35 C] and v in [0..150 m/s]: calm identity, ceiling Teq <= T,
   strict wind monotonicity, and exact R_ext -> 0 finite tissue-resistance limit.
3. Exact algebraic properties of Siple & Passel (1945) and NWS 2001 boundary traps.
4. All nine quality-code-1 2026 NOAA GHCNh winter station readings (including T / Wind labels).
5. Exact match of every published table (including labels) and prose number in
   `tools/folios/essays/e26_stronger_wind_feels_warmer.py` when run in-repo.
6. `--planted-defect` swaps in Siple & Passel's formula and must fail closed.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays.e26_stronger_wind_feels_warmer import (  # noqa: E402
    CODE,
    ESSAY,
    SLUG,
    siple_cooling_factor,
    skin_temp_cylinder,
    wcet_cylinder,
    wcet_cylinder_limit,
    wcet_nws_clamped,
    wcet_nws_raw,
    wcet_siple,
)


SHA256 = {
    "WindChillBounds.lean": "b4cc0908743c0973b598b78f2bb525e0baeb78e60eba3d056c85fee82528c5ce",
    "noaa_wind_2026.csv": "1346252080f0294443ab590167bd63cdc814d13f4b6bafc3aa22823ac15beed4",
}


def _require(ok: bool, msg: str) -> None:
    if not ok:
        raise AssertionError(msg)


def _strip_lean_comments(src: str) -> str:
    """Strip nested Lean block comments /- ... -/ and line comments -- ... safely."""
    out: list[str] = []
    i, n, depth = 0, len(src), 0
    while i < n:
        if depth == 0 and src[i : i + 2] == "--":
            nl = src.find("\n", i)
            if nl == -1:
                break
            out.append("\n")
            i = nl + 1
        elif src[i : i + 2] == "/-":
            depth += 1
            i += 2
        elif depth > 0 and src[i : i + 2] == "-/":
            depth -= 1
            i += 2
        elif depth == 0:
            out.append(src[i])
            i += 1
        else:
            if src[i] == "\n":
                out.append("\n")
            i += 1
    _require(depth == 0, "unclosed block comment in Lean file")
    return "".join(out)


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


def _fmt_signed(val: float) -> str:
    return f"{val:+.2f}" if val > 0.0 else f"{val:.2f}"


def run_verification(planted_defect: bool = False) -> dict:
    formula = wcet_siple if planted_defect else wcet_cylinder

    # 1. File integrity and Lean 4 companion check (public theorems only, zero escape hatches)
    for name, want in SHA256.items():
        got = hashlib.sha256((HERE / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        _require(got == want, f"{name} sha256 mismatch: {got}")

    lean_src = (HERE / "WindChillBounds.lean").read_text(encoding="utf-8")
    lean_code = _strip_lean_comments(lean_src)
    _require(
        re.search(r"\b(sorry|sorryAx|admit|axiom|native_decide|unsafe|partial|extern|implemented_by)\b", lean_code) is None,
        "forbidden escape-hatch token in Lean file",
    )
    pub_thms = re.findall(r"(?m)^theorem\s+\w+", lean_code)
    _require(len(pub_thms) >= 13, f"expected >= 13 public Lean theorems, got {len(pub_thms)}")

    # 2. Physical invariants of the selected formula across full domain [-60..35 C] x [0..150 m/s]
    wind_grid = list(range(1, 51)) + list(range(55, 151, 5))
    for temp_c in (-60.0, -45.0, -30.0, -20.0, -10.0, 0.0, 35.0):
        calm_val = formula(temp_c, 0.0)
        _require(
            abs(calm_val - temp_c) < 1e-6,
            f"calm identity violated at T={temp_c}: got {calm_val:.2f} instead of {temp_c:.2f}",
        )
        prev = calm_val
        for v_ms in wind_grid:
            cur = formula(temp_c, float(v_ms))
            _require(cur <= temp_c + 1e-9, f"wind chill exceeded air temperature at T={temp_c}, v={v_ms}: {cur:.2f} > {temp_c}")
            _require(cur < prev, f"wind monotonicity failed at T={temp_c}, v->{v_ms} m/s: {prev:.2f} -> {cur:.2f}")
            prev = cur

    # Skin temperature remains strictly above air temperature at -20 C, 150 m/s, and R_ext -> 0 limit matches
    ts_extreme = skin_temp_cylinder(-20.0, 150.0)
    _require(ts_extreme > -20.0, f"skin temperature dropped below air temperature: {ts_extreme:.3f}")
    t_floor_m20 = wcet_cylinder_limit(-20.0)
    _require(abs(t_floor_m20 - (-55.5815)) < 0.01, f"unexpected R_ext->0 tissue limit at -20 C: {t_floor_m20:.4f}")
    _require(wcet_cylinder(-20.0, 150.0) > t_floor_m20, "finite wind reading fell below R_ext->0 limit")

    # 3. Compare two-resistance cylinder against NWS 2001 operational chart (T = -30..0, V = 10..60 km/h)
    diffs_nws = [
        abs(wcet_cylinder(t_c, v_kmh / 3.6) - wcet_nws_clamped(t_c, v_kmh / 3.6))
        for t_c in (0.0, -10.0, -20.0, -30.0)
        for v_kmh in (10.0, 20.0, 40.0, 60.0)
    ]
    mae_nws = sum(diffs_nws) / len(diffs_nws)
    max_nws = max(diffs_nws)
    _require(mae_nws < 1.2 and max_nws < 2.2, f"cylinder vs NWS difference out of bounds: mae={mae_nws:.3f}, max={max_nws:.3f}")

    # 4. Verify all 9 quality-code-1 2026 NOAA GHCNh winter readings (including station/date and T / Wind labels)
    noaa = _read_csv("noaa_wind_2026.csv")
    _require(len(noaa) == 9, f"expected 9 NOAA station rows, got {len(noaa)}")
    station_labels = {
        "USW00014755": ("Mt. Washington", "Mte. Washington"),
        "USW00026411": ("Fairbanks, AK", "Fairbanks, AK"),
        "USW00027502": ("Utqiagvik, AK", "Utqiagvik, AK"),
        "USW00014914": ("Fargo, ND", "Fargo, ND"),
    }
    months_en = {"01": "Jan", "02": "Feb", "03": "Mar"}
    months_es = {"01": "ene", "02": "feb", "03": "mar"}
    noaa_table = []
    for row in noaa:
        _require(row["temp_qc"] == "1" and row["wind_qc"] == "1", f"non-QC1 row in CSV: {row}")
        t_c = float(row["air_temperature_c"])
        w_ms = float(row["wind_speed_ms"])
        vc = wcet_cylinder(t_c, w_ms)
        vn_c = wcet_nws_clamped(t_c, w_ms)
        vn_r = wcet_nws_raw(t_c, w_ms)
        vs = wcet_siple(t_c, w_ms)
        en_st, es_st = station_labels[row["station_id"]]
        _, mm, dd = row["read_at_utc"].split("T")[0].split("-")
        day = str(int(dd))
        lbl = (f"{en_st} · {months_en[mm]} {day}", f"{es_st} · {day} {months_es[mm]}")
        noaa_table.append([lbl, f"{t_c:.1f} °C · {w_ms:.1f} m/s", f"{vc:.2f}", f"{vn_c:.2f}", _fmt_signed(vn_r), _fmt_signed(vs)])

    # Check key deltas on Mount Washington and Fairbanks
    mw_siple_rise_m20 = wcet_siple(-20.0, 36.0) - wcet_siple(-20.0, 25.2)
    mw_cyl_drop_m20 = wcet_cylinder(-20.0, 25.2) - wcet_cylinder(-20.0, 36.0)
    mw_nws_drop_m20 = wcet_nws_clamped(-20.0, 25.2) - wcet_nws_clamped(-20.0, 36.0)
    mw_siple_rise_m28 = wcet_siple(-28.0, 39.6) - wcet_siple(-28.0, 25.0)
    fb_siple_bias = wcet_siple(-45.0, 0.0) - (-45.0)
    fb_nws_raw_bias = wcet_nws_raw(-45.0, 0.0) - (-45.0)
    _require(mw_siple_rise_m20 > 2.3 and mw_cyl_drop_m20 > 1.8, "Mt Washington -20 C divergence check failed")
    _require(fb_siple_bias > 40.0 and fb_nws_raw_bias > 30.0, "Fairbanks calm bias check failed")

    # 5. Verify every published table (with labels) and prose claim when running inside the repository
    if IN_REPO:
        # Table 1: T = -20 C wind sweep (including wind-speed label column)
        t1_specs = [
            (0.0, "0.0 m/s (0 km/h)"),
            (1.0, "1.0 m/s (3.6 km/h)"),
            (1.79, "1.79 m/s (6.4 km/h)"),
            (9.0, "9.0 m/s (32.4 km/h)"),
            (25.0, "25.0 m/s (90.0 km/h)"),
            (36.0, "36.0 m/s (129.6 km/h)"),
            (49.0, "49.0 m/s (176.4 km/h)"),
            (100.0, "100.0 m/s (360.0 km/h)"),
        ]
        want_m20 = [
            [
                lbl,
                f"{siple_cooling_factor(v):.2f}",
                f"{wcet_cylinder(-20.0, v):.2f}",
                f"{wcet_nws_clamped(-20.0, v):.2f}",
                _fmt_signed(wcet_siple(-20.0, v)),
            ]
            for v, lbl in t1_specs
        ]
        _require(_table("sec-cause") == want_m20, f"-20 C table mismatch: {want_m20}")

        # Table 2: NOAA 2026 QC1 rows (station/date + T / Wind + all 4 columns)
        _require([list(r) for r in _table("sec-measured")] == noaa_table, f"NOAA table mismatch: {noaa_table}")

        # Key prose numbers (checked across both EN and es-MX)
        _said(f"minus {abs(wcet_siple(-20.0, 9.0)):.2f} degrees", f"menos {abs(wcet_siple(-20.0, 9.0)):.2f} grados")
        _said(f"plus {wcet_siple(-20.0, 0.0):.2f} degrees", f"más {wcet_siple(-20.0, 0.0):.2f} grados")
        _said(f"minus {abs(wcet_siple(-20.0, 25.0)):.2f} degrees", f"menos {abs(wcet_siple(-20.0, 25.0)):.2f} grados")
        _said(f"minus {abs(wcet_siple(-20.0, 36.0)):.2f} degrees", f"menos {abs(wcet_siple(-20.0, 36.0)):.2f} grados")
        _said(f"minus {abs(t_floor_m20):.2f} degrees Celsius", f"menos {abs(t_floor_m20):.2f} grados Celsius")
        _said(f"by another {mw_cyl_drop_m20:.2f} degrees", f"otros {mw_cyl_drop_m20:.2f} grados")
        _said(f"cools by {mw_nws_drop_m20:.2f} degrees", f"enfría {mw_nws_drop_m20:.2f} grados")
        _said(f"warms by {mw_siple_rise_m20:.2f} degrees", f"calienta {mw_siple_rise_m20:.2f} grados")
        _said(f"{mw_siple_rise_m28:.2f} degrees warmer", f"{mw_siple_rise_m28:.2f} grados más cálido")
        _said(f"{fb_siple_bias:.2f} degrees warmer", f"{fb_siple_bias:.2f} grados arriba")
        _said(f"{fb_nws_raw_bias:.2f} degrees too warm", f"{fb_nws_raw_bias:.2f} grados por encima")
        _said(f"{mae_nws:.2f} °C mean absolute difference (max {max_nws:.2f} °C)",
              f"diferencia media absoluta de {mae_nws:.2f} °C (máxima de {max_nws:.2f} °C)")
        _said("28.68 °C", "28.68 °C")
        _said("1.22 km/h", "1.22 km/h")
        _said("1.54 km/h", "1.54 km/h")
        _said("2.45 km/h", "2.45 km/h")
        _said("4.12 °C", "4.12 °C")
        _said("7.39 °C", "7.39 °C")
        _said("75.04 m/s", "75.04 m/s")
        _said("119.99 m/s", "119.99 m/s")
        _said("327 quality-code-1 hours", "327 horas con código de calidad 1")

    return {
        "status": "PASS",
        "code": CODE,
        "slug": SLUG,
        "lean_theorems": len(pub_thms),
        "siple_m20_calm_c": round(wcet_siple(-20.0, 0.0), 4),
        "siple_m20_rise_25_to_36_c": round(mw_siple_rise_m20, 4),
        "cylinder_m20_drop_25_to_36_c": round(mw_cyl_drop_m20, 4),
        "fairbanks_calm_siple_bias_c": round(fb_siple_bias, 4),
        "cylinder_vs_nws_mae_c": round(mae_nws, 4),
        "cylinder_m20_limit_c": round(t_floor_m20, 4),
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="Verify ES.26 wind-chill physics, Lean 4 companion, and 2026 NOAA readings.")
    ap.add_argument("--planted-defect", action="store_true", help="Swap in Siple & Passel (1945); must fail closed.")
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
