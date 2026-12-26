#!/usr/bin/env python3
"""Offline checks for Informatico.ai essay ES.22 (/essays/air-pressure-rises-as-you-climb/). Standard library only.

The formula must agree with four real barometers, and the numbers in the essay must be reproduced from the saved data.
`--planted-defect` swaps in the line from meteorology-conversion 1.0.3 and must fail.

This script does not run Lean or the satellite model. It checks that their saved results are the ones the essay states.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no article text to compare with
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays.e22_air_pressure_rises_as_you_climb import (  # noqa: E402
    CODE, ESSAY, SLUG, barometers, pressure, pressure_package, scenes,
)

SHA256 = {
    "PressureWithHeight.lean": "9688f49c0206ab268cfc1e5cff23c33df9714d0d08209c190a7b047976d17838",
    "barometers.csv": "3d87354da88de4dbdd28c3b8d43a9d99524bfdf364bf5e5d914f87f605aa5085",
    "scenes.json": "bf0e692ed6a10d4a3da437e359abc3bb0a885bd16a2ecb9c711ff272fcf28a77",
    "towers.json": "076adf68a7673ddf84e99efaddd617af5cf15385967507577850f2c0b7123d01",
}
MAPS_SHA256 = {
    "june-et0.png": "30cc7eef3209e310",
    "june-et1.png": "918fe81891ee8c33",
    "june-pm0.png": "fb9d282442b06ebe",
    "june-pm1.png": "82530e73979f7b21",
    "mexico-et0.png": "ffdc480e21d8b4d9",
    "mexico-et1.png": "f9141159abd8dd24",
    "mexico-pm0.png": "bdd09690a3eb1c84",
    "mexico-pm1.png": "828eff8f528a30e6",
}
NUM = re.compile(r"\d+(?:\.\d+)?")


def _require(ok: bool, msg: str) -> None:
    if not ok:
        raise AssertionError(msg)


def _pairs(node: object):
    """Every (English, Spanish) text pair in the essay."""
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
    _require(any(en in e and es in s for e, s in pairs), f"the essay does not say {en!r} / {es!r}")


def _round(x: float) -> str:
    return str(int(abs(x) + 0.5))


def run_verification(planted_defect: bool = False) -> dict:
    formula = pressure_package if planted_defect else pressure
    for name, want in SHA256.items():
        got = hashlib.sha256((HERE / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        _require(got == want, f"{name} changed: {got}")

    # Real barometers
    rows, table, worst, late = barometers(), [], 0.0, 0.0
    _require(len(rows) == 4, "four stations")
    for r in rows:
        h, c, seen = float(r["height_m"]), float(r["air_temperature_c"]), float(r["pressure_hpa"])
        off = abs(formula(h, c) - seen)
        _require(off < 6, f"{r['station']}: the formula is {off:.0f} hPa from the barometer")
        worst = max(worst, off)
        late = max(late, abs((datetime.fromisoformat(r["read_at_utc"]) - datetime.fromisoformat(r["satellite_at_utc"])).total_seconds()) / 60)
        table.append([_round(v) for v in (seen, pressure(h, c), pressure_package(h, c))])
    if IN_REPO:
        _require([list(r[1:]) for r in _table("sec-barometer")] == table, f"barometer table: {table}")
        _require([re.findall(r"(\d+) m", r[0][0])[0] for r in _table("sec-barometer")] == [_round(float(r["height_m"])) for r in rows], "station heights")
        _said(f"within {late:.0f} minutes", f"no más de {late:.0f} minutos")
    city = next(r for r in rows if r["station"].startswith("Mexico City"))
    over = 100 * (pressure_package(float(city["height_m"]), float(city["air_temperature_c"])) / float(city["pressure_hpa"]) - 1)
    if IN_REPO:
        _said(f"{over:.0f} percent too high", f"{over:.0f} por ciento")

    # Statements about the climb
    sea = pressure(0, 20)
    _require(sea == pressure_package(0, 20), "the two differ at the sea")
    _require(0.22 < 1 - pressure(2303, 20) / sea < 0.28 and 0.30 < pressure_package(2303, 20) / sea - 1 < 0.37, "a quarter down, a third up")
    if IN_REPO:
        _said("It falls by about a quarter.", "Baja cerca de una cuarta parte.")
        _said("it rises by about a third.", "sube cerca de un tercio.")
    _require(0.28 < 1 - pressure(3000, 20) / sea < 0.36 and 0.45 < pressure_package(3000, 20) / sea - 1 < 0.5, "3000 m prediction")
    ups = list(range(0, 4401, 100))
    for lo, hi in zip(ups, ups[1:]):
        _require(pressure(hi, 20) < pressure(lo, 20) and pressure_package(hi, 20) > pressure_package(lo, 20), f"direction between {lo} and {hi} m")
    _require(0.3 < pressure(0, 15) - pressure(3, 15) < 0.4, "one floor is about a third of a hectopascal")

    # Four satellite scenes
    s = scenes()
    _require(list(s) == ["june", "august", "mexico", "coast"], "scenes")
    if IN_REPO:
        _require([list(r[1:]) for r in _table("sec-map")] == [[f"{_round(x['model'])}%", f"{_round(x['main'])}%"] for x in s.values()], "scene table")
    pixels = sum(x["pixels"] for x in s.values())
    _require(max(x["largest_difference"] for x in s.values()) < 0.00001, "the released code does not land on NASA's layer")
    if IN_REPO:
        _said(f"every one of {pixels / 1e6:.1f} million cloud-free readings over land, to within 0.00001 millimeters a day", f"{pixels / 1e6:.1f} millones de lecturas sin nubes sobre tierra, con menos de 0.00001 milímetros al día")
        _said(f"lowers this model's total by {_round(s['june']['model_pressure_only'])} percent. Correcting both lowers it by {_round(s['june']['model'])}.",
              f"{_round(s['june']['model_pressure_only'])} por ciento. Corregir los dos lo baja {_round(s['june']['model'])}.")
        _said("Fix only the pressure and you overshoot.", "Si corriges solo la presión, te pasas.")
        _said("we made two corrections, to this line and to a second spot explained below", "hicimos dos correcciones, en esta línea y en otro punto que explicamos más abajo")
        _said("lands within 5 hectopascals", "a no más de 5 hectopascales")
    _require(planted_defect or worst < 5, f"formula is up to {worst:.1f} hPa from the barometers")
    _require(abs(s["june"]["model_pressure_only"]) > abs(s["june"]["model"]) and all(abs(x["main"]) < abs(x["model"]) for x in s.values()), "order of the changes")

    if IN_REPO:
        # The tap grid on the page is a coarse copy of the same scenes
        grid = json.loads((ROOT / "src" / "images" / "maps" / "grid.json").read_text(encoding="utf-8"))
    for key in ("june", "mexico"):
        if IN_REPO:
            cells = [c for c in grid[key]["cells"] if len(c) == 6]
            _require(len(grid[key]["cells"]) == 1600 and len(cells) > 1200, f"{key} grid")
        for a, b, name in ((1, 2, "model"), (3, 4, "main")):
            if IN_REPO:
                change = 100 * (sum(c[b] for c in cells) / sum(c[a] for c in cells) - 1)
                _require(abs(change - s[key][name]) < 1.5, f"{key} grid {name}: {change:.1f} against {s[key][name]}")

    for name, want in MAPS_SHA256.items():
        if IN_REPO:
            got = hashlib.sha256((ROOT / "src" / "images" / "maps" / name).read_bytes()).hexdigest()[:16]
            _require(got == want, f"map {name} changed: {got}")
    if IN_REPO:
        # The color scale the page prints is the one the maps were drawn with
        js = (ROOT / "src" / "modules" / "cross-scale-essays.mjs").read_text(encoding="utf-8")
        tops = ", ".join(f"{k}: {{ pm: {grid[k]['top']['pm']:g}, et: {grid[k]['top']['et']:g} }}" for k in ("june", "mexico"))
        _require(f"const tops = {{ {tops} }};" in js, "color scale in the page differs from the maps")

    # The project's own towers: one score worse, one better
    tw = json.loads((HERE / "towers.json").read_text(encoding="utf-8"))
    if IN_REPO:
        _said(f"slightly worse with both corrections ({tw['model_before']} to {tw['model_after']},", f"empeora un poco con las dos correcciones (de {tw['model_before']} a {tw['model_after']},")
        _said(f"slightly better ({tw['four_models_before']} to {tw['four_models_after']})", f"mejora un poco (de {tw['four_models_before']} a {tw['four_models_after']})")
    _require(tw["model_after"] > tw["model_before"] and tw["four_models_after"] < tw["four_models_before"], "direction of the scores")

    if IN_REPO:
        # The two languages state the same numbers
        pairs = list(_pairs(ESSAY))
        for en, es in pairs:
            _require(sorted(NUM.findall(en)) == sorted(NUM.findall(es)), f"numbers differ between languages: {en[:70]!r}")
            _require(not re.search(r"\d,\d", es), f"decimal comma in es-MX text: {es[:70]!r}")
        _require(len(pairs) > 60, f"only {len(pairs)} text pairs found")

        cache = json.loads((ROOT / "data" / "folio-citations.cache.json").read_text(encoding="utf-8"))
        for src in ESSAY["sources"]:
            if "doi" not in src:
                _require(src["url"].startswith("https://"), f"{src['id']} has no address")
                continue
            rec = cache.get(f"doi:{src['doi'].lower()}") or {}
            _require(bool(rec.get("found")) and rec["first_author"].lower() in src["citation"].lower(), f"{src['id']} differs from the citation cache")

    body = re.sub(r"/-.*?-/", "", (HERE / "PressureWithHeight.lean").read_text(encoding="utf-8"), flags=re.S)
    _require(not re.search(r"\b(sorry|admit|axiom|native_decide)\b", body), "unfinished step in the proof file")
    out = (HERE / "pressure-lean-output.txt").read_text(encoding="utf-8").strip().splitlines()
    printed = re.findall(r"#print axioms (\S+)", body)
    _require(len(printed) == 5 and out == [f"'{n}' depends on axioms: [propext, Classical.choice, Quot.sound]" for n in printed], "saved Lean output")

    out = {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "barometers": len(rows),
        "measured_formula_code_hpa": table,
        "code_too_high_in_mexico_city_percent": round(over),
        "largest_difference_from_barometer_hpa": round(worst, 1),
        "pixels": pixels,
        "lean_theorems": len(re.findall(r"\btheorem\s+\w+", body)),
        "lean": "recorded output, not rerun",
    }
    if IN_REPO:
        out.update({
            "text_pairs": len(pairs),
        })
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--planted-defect", action="store_true", help="use the line from meteorology-conversion 1.0.3; must fail")
    args = ap.parse_args()
    try:
        report = run_verification(args.planted_defect)
    except AssertionError as exc:
        print(json.dumps({"status": "FAIL", "essay": CODE, "reason": str(exc)}, ensure_ascii=False))
        return 1
    print(json.dumps(report, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
