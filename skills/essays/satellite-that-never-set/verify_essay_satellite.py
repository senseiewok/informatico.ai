#!/usr/bin/env python3
"""Offline checks for Informatico.ai essay ES.21 (/essays/satellite-that-never-set/). Standard library only.

The corrected formula must agree with positions worked out in three dimensions, and every number in the essay must
be reproduced from the saved data. `--planted-defect` swaps in the formula from itur 0.5.1 and must fail.

This script does not run Lean. It checks that the proof file is the one whose output is saved beside it.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
_UP = Path(__file__).resolve().parents
ROOT = _UP[min(3, len(_UP) - 1)]
IN_REPO = (ROOT / "tools" / "folios").is_dir()  # the download has no article text to compare with
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays.e21_satellite_that_never_set import (  # noqa: E402
    CODE, ESSAY, SLUG, elevation, elevation_package, goddard_sky, read_csv,
)

SHA256 = {
    "SatelliteElevation.lean": "e9c02e6b1ea3eaf66f4f0e79f159e776ad4f9182d87faf52dd9a73c95ef5ba30",
    "gps-heard-by-two-stations.csv": "c0ba6efc6e9699ba0b572d025ca77e30794e2e2cbde57a24b3de553c4cda4c87",
    "hubble-moon-webb-from-mexico-city.csv": "b5bfda9e356b00397f04b4830ddfd06422375629f866a06e60fb5089555adfb2",
    "space-station-from-madrid.csv": "f276d8ce6f59531763a8a31d462aacc4a2b2934b862946ece0ee2c3326f05bac",
    "space-station-vector-check.csv": "62653449992cd57c72b91cd76d4e3ebd43dabd49b1b4e5a1544e2b20875a6d10",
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


def _blocks(section: str, kind: str) -> list[dict]:
    return [b for s in ESSAY["sections"] if s["id"] == section for b in s["blocks"] if b["type"] == kind]


def _said(en: str, es: str) -> None:
    """The page must hold this English phrase and, in the paired text, this Spanish one."""
    _require(any(en in a and es in b for a, b in _pairs(ESSAY)), f"the page does not say {en!r} / {es!r}")


def run_verification(planted_defect: bool = False) -> dict:
    formula = elevation_package if planted_defect else elevation

    for name, digest in SHA256.items():
        raw = (HERE / name).read_bytes().replace(b"\r\n", b"\n")
        _require(hashlib.sha256(raw).hexdigest() == digest, f"{name} changed since it was recorded")

    # Known answers: overhead, on the horizon, and the far side of the Earth
    _require(abs(formula(26571, 0) - 90) < 1e-9 and abs(elevation_package(26571, 180) - 90) < 1e-6, "overhead")
    _require(abs(formula(26571, 180) + 90) < 1e-6, "far side of the Earth is not straight down: the sign is lost")

    # Two GPS receivers: positions from the broadcast orbits, and whether the receiver measured the satellite
    rows = {"GODE": [], "MDO1": []}
    worst = 0.0
    for r in read_csv("gps-heard-by-two-stations.csv"):
        d, g, true = float(r["distance_km"]), float(r["gap_deg"]), float(r["elevation_deg"])
        high, old = formula(d, g), elevation_package(d, g)
        _require(abs(old - abs(elevation(d, g))) < 1e-6, "the old formula is not the size of the true angle")
        worst = max(worst, abs(high - true))
        rows[r["station"]].append((high, old, r["received"] == "1"))
    _require(worst < 0.2, f"formula against the receivers' own geometry: {worst:.3f} degrees")
    table = []
    for got in rows.values():
        _require(len(got) == 48 * 32, "48 checks of 32 satellites")
        table.append([f"{sum(x) / 48:.1f}" for x in ([o > 0 for _, o, _ in got], [h > 0 for h, _, _ in got], [s for *_, s in got])])
    if IN_REPO:
        _require([r[1:] for r in _blocks("sec-heard", "table")[0]["rows"]] == table, f"receiver table: {table}")
    receivers = table
    both = rows["GODE"] + rows["MDO1"]
    high_up = [s for h, _, s in both if h > 10]
    hidden = [s for h, _, s in both if h <= 0]
    _require(not any(hidden), "a receiver heard a satellite the formula has below the horizon")
    n, m = sum(high_up), len(high_up)
    if IN_REPO:
        _said(f"more than 10 degrees up, the receivers heard it {n} times out of {m}", f"a más de 10 grados de altura, los receptores lo escucharon {n} veces de {m}")
        _said(f"That happened {len(hidden)} times, without one exception", f"Eso pasó {len(hidden)} veces, sin una sola excepción")
    _require(all(o > 0 for _, o, _ in both), "the package's formula has every satellite up at every check")
    if IN_REPO:
        _said("puts all 32 satellites in the sky at every check", "pone a los 32 satélites en el cielo en cada revisión")
        _said("finds about 11.", "encuentra unos 11.")
    _require(all(round(sum(h > 0 for h, _, _ in got) / 48) == 11 for got in rows.values()), "about 11")
    if IN_REPO:
        _said("We took December 10, 2026, and checked every half hour", "Tomamos el 10 de diciembre de 2026 y revisamos cada media hora")
        _said("Average of 48 checks", "Promedio de 48 revisiones")
    passed = [h for h, o, _ in rows["GODE"] if o > 5]
    n, m = len(passed), sum(h < 0 for h in passed)
    if IN_REPO:
        _said(f"{n} readings passed the 5-degree test, and {m} of them", f"{n} lecturas pasaron la prueba de los 5 grados, y {m} de ellas")

    # The sky instrument shows the same rows
    sky = goddard_sky()
    _require([sum(e > 0 for e in half[1::3]) for half in sky] == [sum(h > 0 for h, _, _ in rows["GODE"][32 * i:32 * i + 32]) for i in range(48)], "sky counts")
    _require(sum(sum(half[2::3]) for half in sky) == sum(s for *_, s in rows["GODE"]), "sky receptions")

    # One day of the space station, Hubble, the Moon and Webb, calculated by NASA JPL
    seen = {"space station": [(float(r["distance_km"]), float(r["gap_deg"]), float(r["jpl_elevation_deg"])) for r in read_csv("space-station-from-madrid.csv")]}
    for r in read_csv("hubble-moon-webb-from-mexico-city.csv"):
        seen.setdefault(r["object"], []).append((float(r["distance_km"]), float(r["gap_deg"]), float(r["jpl_elevation_deg"])))
    table, off, switched = [], 0.0, 0
    for name, got in seen.items():
        _require(len(got) == 1441, f"{name}: {len(got)} readings")
        off = max(off, max(abs(formula(d, g) - e) for d, g, e in got))
        switched = max(switched, sum((formula(d, g) > 0) != (e > 0) for d, g, e in got))
        table.append([str(sum(x)) for x in ([e > 0 for *_, e in got], [formula(d, g) > 0 for d, g, _ in got], [elevation_package(d, g) > 0 for d, g, _ in got])])
    if IN_REPO:
        _require([r[1:] for r in _blocks("sec-sky", "table")[0]["rows"]] == table, f"NASA table: {table}")
    _require(0.5 < off < 0.6 and switched <= 2, f"largest difference from NASA {off:.3f} degrees, {switched} readings on the other side")
    if IN_REPO:
        _said("except for a minute or two at rising and setting, and its angle is never off by more than 0.6 degrees", "salvo por un minuto o dos al salir y al ocultarse, y su ángulo nunca se aparta más de 0.6 grados")
        _said(f"it was up for {table[0][0]} of 1441 readings", f"estuvo arriba en {table[0][0]} de 1441 lecturas")
        _said("out of 1441 in one day", "de 1441 en un día")

    # NASA's way: two points in space on a flattened Earth
    vector = [float(r["vector_elevation_deg"]) for r in read_csv("space-station-vector-check.csv")]
    apart = max(abs(v - e) for v, (*_, e) in zip(vector, seen["space station"], strict=True))
    _require(apart < 0.002, f"vector method differs from NASA by {apart}")
    if IN_REPO:
        _said("got its angles back to within 0.002 degrees", "recuperamos sus ángulos con menos de 0.002 grados")

    # What the package itself printed, as recorded for ES.20
    itur = json.loads((HERE.parent / "bigger-cooler-cools-less" / "other-programs-output.json").read_text(encoding="utf-8"))["itur"]
    d = 6371 + itur["satellite_height_km"]
    _require(all(abs(elevation_package(d, float(g)) - v) < 0.05 for g, v in itur["elevation_by_longitude_gap"].items()), "the package's formula differs from its recorded output")
    if IN_REPO:
        _said(f"It said {itur['elevation_by_longitude_gap']['180']:.0f} degrees.", f"Dijo {itur['elevation_by_longitude_gap']['180']:.0f} grados.")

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

    body = re.sub(r"/-.*?-/", "", (HERE / "SatelliteElevation.lean").read_text(encoding="utf-8"), flags=re.S)
    _require(not re.search(r"\b(sorry|admit|axiom|native_decide)\b", body), "unfinished step in the proof file")
    out = (HERE / "satellite-elevation-lean-output.txt").read_text(encoding="utf-8").strip().splitlines()
    printed = re.findall(r"#print axioms (\S+)", body)
    _require(len(printed) == 5 and out == [f"'{n}' depends on axioms: [propext, Classical.choice, Quot.sound]" for n in printed], "saved Lean output")

    out = {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "receiver_checks": len(both),
        "satellites_up_code_corrected_heard": receivers,
        "readings_up_nasa_corrected_code": table,
        "largest_difference_from_nasa_deg": round(off, 3),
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
    ap.add_argument("--planted-defect", action="store_true", help="use the formula from itur 0.5.1; must fail")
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
