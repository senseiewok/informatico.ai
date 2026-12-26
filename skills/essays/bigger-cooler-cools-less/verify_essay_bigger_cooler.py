#!/usr/bin/env python3
"""Offline checks for Informatico.ai essay ES.20 (/essays/bigger-cooler-cools-less/). Standard library only.

The corrected formula must agree with a direct row-by-row solution, must never fall as the cooler grows over
the range on the page, and every number in the essay must be reproduced. `--planted-defect` swaps in the
formula from ht 1.2.0 and must fail.

This script does not run Lean. It checks that the proof file is the one whose output is saved beside it.
"""
from __future__ import annotations

import argparse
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
SATELLITE = HERE.parent / "satellite-that-never-set"  # proof and station data are shared with ES.21
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays.e20_bigger_cooler_cools_less import (  # noqa: E402
    CODE, ESSAY, SLUG, effectiveness, solve_rows, xi_corrected, xi_package,
)

LEAN_SHA256 = "b0f9ee76bbbe40586762d7f5654d76bf73c2771089f6799828c288e73cd9eba7"
ONE_PASS_SHA256 = "aa155a7e094eeba82df21afbcee3195a422467e19f49306a2bd164dfdca2581c"
SATELLITE_SHA256 = "e9c02e6b1ea3eaf66f4f0e79f159e776ad4f9182d87faf52dd9a73c95ef5ba30"
FIN_SHA256 = "be9e6ce3a2894c31a309f5167a14d12464066254b0199e29a919b64c29a3d8f2"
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


def same_side_share(ntu: float, r: float, steps: int = 400) -> float:
    """Air-side share if the tube fluid entered at the row the air meets first (four rows, four passes)."""
    k = 1 - math.exp(-ntu / 4)
    a = r * k / steps
    air, tube = [0.0] * steps, 1.0
    for row in range(4):
        for i in range(steps) if row % 2 == 0 else range(steps - 1, -1, -1):
            middle = (tube + a / 2 * air[i]) / (1 + a / 2)
            tube -= a * (middle - air[i])
            air[i] += k * (middle - air[i])
    return sum(air) / steps


def larger_mixed_share(ntu: float, c: float, steps: int = 20000) -> float:
    """Share the smaller, unmixed stream closes while it crosses a larger stream that mixes. No formula is used."""
    k = 1 - math.exp(-ntu)
    a = c * k / steps
    mixed, total = 1.0, 0.0
    for _ in range(steps):
        middle = mixed / (1 + a / 2)
        total += k * middle
        mixed -= a * middle
    return total / steps


def one_pass_share(ntu: float, r: float, steps: int = 400) -> float:
    """Air-side share when the tube fluid crosses once, split evenly among the four rows. No formula is used."""
    k = 1 - math.exp(-ntu / 4)
    a = 4 * r * k / steps
    tube, total = [1.0] * 4, 0.0
    for _ in range(steps):
        air = 0.0
        for j in range(4):
            middle = (tube[j] + a / 2 * air) / (1 + a / 2)
            tube[j] -= a * (middle - air)
            air += k * (middle - air)
        total += air
    return total / steps


def _fit(share: float, model) -> float:
    """Size below 3 at which a rising model reaches the share."""
    lo, hi = 0.01, 3.0
    for _ in range(45):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if model(mid) < share else (lo, mid)
    return hi


def _size_for(target: float, r: float, formula, top: float) -> float | None:
    """Smallest size that reaches the target share, or None if no size up to `top` does."""
    n = 0.01
    while n < top and effectiveness(formula(n, r), r) < target:
        n += 0.01
    if n >= top:
        return None
    lo, hi = n - 0.01, n
    for _ in range(50):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if effectiveness(formula(mid, r), r) < target else (lo, mid)
    return hi


def run_verification(planted_defect: bool = False) -> dict[str, object]:
    formula = xi_package if planted_defect else xi_corrected

    worst = 0.0
    for r in (0.05, 0.2, 0.5, 1.0, 1.5):
        for n in (0.5, 1.0, 2.0, 4.0, 8.0):
            worst = max(worst, abs(effectiveness(formula(n, r), r) - solve_rows(n, r)))
    _require(worst < 1e-6, f"formula_disagrees_with_row_by_row_solution: largest gap {worst:.4f}")

    for r in (i / 20 for i in range(1, 31)):
        curve = [effectiveness(formula(n / 10, r), r) for n in range(1, 81)]
        _require(all(b > a for a, b in zip(curve, curve[1:])), f"bigger cooler closes less at R={r}")

    if IN_REPO:
        # Numbers printed in the essay
        table = next(b for s in ESSAY["sections"] for b in s["blocks"] if b["type"] == "table" and b["rows"][0][0] == "2")
        for size, solved, right, package in table["rows"]:
            n = float(size)
            got = [solve_rows(n, 0.2), effectiveness(xi_corrected(n, 0.2), 0.2), effectiveness(xi_package(n, 0.2), 0.2)]
            _require([f"{100 * v:.1f}%" for v in got] == [solved, right, package], f"table row {size}: {got}")
    shares = {str(n): [f"{100 * v:.1f}%" for v in (solve_rows(n, 0.2), effectiveness(xi_corrected(n, 0.2), 0.2), effectiveness(xi_package(n, 0.2), 0.2))]
              for n in (2, 4, 6, 8)}
    peak = max(effectiveness(xi_package(n / 100, 0.2), 0.2) for n in range(1, 2001))
    _require(f"{100 * peak:.0f}%" == "85%", f"package peak {peak}")
    right80, pack80 = _size_for(0.8, 0.2, xi_corrected, 20), _size_for(0.8, 0.2, xi_package, 20)
    _require(right80 is not None and pack80 is not None and round(100 * (pack80 / right80 - 1)) == 14, f"80% design: {right80} vs {pack80}")
    _require(f"{_size_for(0.9, 0.2, xi_corrected, 20):.2f}" == "2.67", "90% design size")
    _require(_size_for(0.9, 0.2, xi_package, 200) is None, "package formula reaches 90%")
    similar = max(abs(effectiveness(xi_package(n / 4, r / 10), r / 10) / effectiveness(xi_corrected(n / 4, r / 10), r / 10) - 1)
                  for r in range(8, 16) for n in range(1, 33))
    _require(similar < 0.01, f"similar flows differ by {similar:.4f}")
    _require(effectiveness(xi_corrected(60, 1e-5), 1e-5) > 0.999, "corrected formula misses the large-size limit")
    _require(effectiveness(xi_package(60, 1e-5), 1e-5) < 0.6, "package formula meets the large-size limit")

    if IN_REPO:
        # Each computed number appears in the prose, in both languages
        matters = " ".join(b["en"] + " | " + b["es"] for s in ESSAY["sections"] if s["id"] == "sec-matters" for b in s["blocks"])
        question = " ".join(b.get("en", "") + " | " + b.get("es", "") for s in ESSAY["sections"] if s["id"] == "sec-question" for b in s["blocks"])
    size90 = _size_for(0.9, 0.2, xi_corrected, 20)
    if IN_REPO:
        for text, needle in ((question, f"{100 * peak:.0f}%"), (question, "5 "), (matters, f"{100 * (pack80 / right80 - 1):.0f}%"),
                             (matters, f"{size90:.2f}"), (matters, "80%"), (matters, "90%"), (matters, "1%"), (matters, "1.2.0")):
            _require(len(re.findall(rf"(?<![\d.]){re.escape(needle)}", text)) >= 2, f"{needle!r} is not in the prose in both languages")

    # The real cooler: rated temperatures from Vaddi, Jia & Wang (2026), Table 2
    air_in, air_out, water_in, water_out = 61.3, 28.7, 25.0, 31.3
    share, ratio = (air_in - air_out) / (air_in - water_in), (water_out - water_in) / (air_in - air_out)
    ceiling = max(effectiveness(xi_package(n / 100, ratio), ratio) for n in range(1, 6001))
    fit = _size_for(share, ratio, xi_corrected, 20)
    _require(ceiling < share - 0.04, "the package formula can reach the rated share")
    _require(fit is not None, "the corrected formula cannot reach the rated share")
    if IN_REPO:
        real = next(b for s in ESSAY["sections"] if s["id"] == "sec-real" for b in s["blocks"] if b["type"] == "table")
    same_side = max(same_side_share(n / 2, ratio) for n in range(1, 61))
    _require(f"{100 * same_side:.1f}" == "83.8" and same_side < share, f"same-side limit is {same_side:.4f}")
    if IN_REPO:
        told = " ".join(b["en"] + " | " + b["es"] for s in ESSAY["sections"] if s["id"] == "sec-real" for b in s["blocks"] if b["type"] == "p")
        notes_said = " ".join(b["en"] + " | " + b["es"] for b in ESSAY["sidenotes"])
        _require(notes_said.count(f"{100 * same_side:.1f}%") == 2, "same-side limit is not in the side notes in both languages")
    want = [f"{air_in} → {air_out} °C", f"{water_in} → {water_out} °C", f"{100 * share:.1f}%", f"{100 * ceiling:.1f}%",
            f"{air_in - ceiling * (air_in - water_in):.1f} °C", f"{fit:.2f}"]
    if IN_REPO:
        _require([row[1] for row in real["rows"]] == want, f"real cooler table: {want}")

    # The same rating with the tube fluid as the formula's stream, as the package's help text says: the formulas nearly agree
    tube_share, tube_ratio = (water_out - water_in) / (air_in - water_in), (air_in - air_out) / (water_out - water_in)
    sizes = [_size_for(tube_share, tube_ratio, x, 20) for x in (xi_corrected, xi_package)]
    _require(None not in sizes and 0 < sizes[0] / sizes[1] - 1 < 0.01, f"tube-side sizes {sizes}")
    if IN_REPO:
        _require(told.count("1%") >= 2, "tube-side comparison is not in both languages")

    # Plant sensor ranges (same paper, Table 9, first window): both formulas fit, so they cannot decide
    north, south = ((9.40, 9.82), (21.88, 22.29)), ((10.24, 10.44), (24.16, 24.37))
    plant = [("HX1", (55.76, 56.80), (24.78, 25.20), north), ("HX4", (54.51, 55.55), (24.99, 25.20), north),
             ("HX7", (56.80, 57.84), (24.16, 24.58), south), ("HX10", (53.06, 54.10), (24.99, 25.20), south)]
    rows = []
    for name, hot, cool, (cold, warm) in plant:
        a_in, a_out, w_in, w_out = (sum(x) / 2 for x in (hot, cool, cold, warm))
        got, r = (a_in - a_out) / (a_in - w_in), (w_out - w_in) / (a_in - a_out)
        lo, hi = 0.01, 3.0
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if effectiveness(xi_corrected(mid, r), r) < got else (lo, mid)
        pkg = effectiveness(xi_package(hi, r), r)
        ends = [(x - y) / (x - z) for x in hot for y in cool for z in cold]
        _require(0 < got - pkg < 0.01 < max(ends) - min(ends), f"{name}: the readings should not separate the formulas")
        _require(max(effectiveness(xi_package(n / 50, r), r) for n in range(1, 1001)) < 0.91, f"{name}: package ceiling")
        rows.append([f"{name}: {a_in:.1f} → {a_out:.1f} °C", f"{100 * got:.1f}%", f"{100 * pkg:.1f}%"])
    if IN_REPO:
        measured = next(s for s in ESSAY["sections"] if s["id"] == "sec-measured")["blocks"]
        told = " ".join(b["en"] + " | " + b["es"] for b in measured if b["type"] == "p")
    reads = [float(row[1][:-1]) for row in rows]
    if IN_REPO:
        for needle in ("91%", f"{min(reads):.1f}%", f"{max(reads):.1f}%"):
            _require(told.count(needle) == 2, f"{needle!r} is not in the plant text in both languages")
        notes = " ".join((HERE / "SKILL.md").read_text(encoding="utf-8").split())  # the coolers the essay only mentions

    # The laboratory cooler in Morelos (Zezatti Flores 2019, Table 4.2, copper): air in, air out, water in, water out
    lab = [(58.571, 39.212, 20.515, 21.349), (59.795, 35.036, 19.134, 20.733), (58.094, 34.416, 19.808, 20.623),
           (56.979, 35.623, 19.731, 20.318), (58.462, 37.476, 19.339, 19.973), (59.229, 35.780, 20.440, 20.930),
           (60.847, 34.285, 19.656, 20.168), (58.954, 34.849, 21.252, 21.361), (58.598, 34.159, 19.465, 19.613)]
    seen, gains = [], []
    for a_in, a_out, w_in, w_out in lab:
        got, r = (a_in - a_out) / (a_in - w_in), (w_out - w_in) / (a_in - a_out)
        n = _fit(got, lambda x: one_pass_share(x, r))
        right, pack = effectiveness(formula(n, r), r), effectiveness(xi_package(n, r), r)
        _require(pack < got <= right + 1e-6 < got + 0.003 and got - pack < 0.02, f"laboratory test at {a_in}: {got:.4f} {right:.4f} {pack:.4f}")
        seen.append(got)
        gains.append((right - got, got - pack))
    _require(all(-1e-6 <= up < 0.003 and 0 < down < 0.02 for up, down in gains), f"laboratory gains: {gains}")
    if IN_REPO:
        for part in ("by less than 0.3 points", "in all nine tests", "by under 2 points", "menos de 0.3 puntos", "en las nueve pruebas", "por menos de 2 puntos"):
            _require(part in told, f"laboratory text: {part}")
    for n in range(1, 17):
        for r in (0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 1.5):
            _require(solve_rows(n / 2, r) >= one_pass_share(n / 2, r) - 1e-6, f"four passes close less at size {n / 2}, R={r}")

    # Working coolers: Rocky Reach (above), Morelos, and two generators in Siniscalchi (2009)
    brazil = []
    for a_in, a_out, w_in, w_out in ((66.43, 49.92, 27.92, 31.80), (53.52, 35.08, 24.92, 29.75)):
        got, r = (a_in - a_out) / (a_in - w_in), (w_out - w_in) / (a_in - a_out)
        _require(max(effectiveness(xi_package(n / 50, r), r) for n in range(1, 1001)) > got, "package formula cannot reach the Brazilian values")
        brazil.append(f"{100 * got:.1f}%")
    if IN_REPO:
        _require(f"{brazil[0][:-1]} and {brazil[1]}" in notes, f"Brazilian coolers: {brazil}")
        _require(f"{100 * min(seen):.1f} to {100 * max(seen):.1f}%" in notes, "laboratory range")

    # Korean coil (Kim & Byun 2015, Table 2, first row), with air at 1.2 kg/m3 and 1006 J/(kg K)
    per_degree = 0.5 * 0.6096 * 0.8 * 1.2 * 1006
    printed, implied = (4152 * ratio / per_degree / (27 - 13) for ratio in (0.93, 0.78 / (1 - 0.057)))
    if IN_REPO:
        for share in (printed, implied):
            _require(f"about {100 * share:.0f}%" in notes, f"Korean coil: {share:.4f}")
    for r in (0.05, 0.10):
        top = max(effectiveness(xi_package(n / 50, r), r) for n in range(1, 1001))
        _require(implied - 0.01 < top < printed, f"Korean coil against the package ceiling {top:.4f}")

    # The package formula and the row solver agree with recorded output of the package itself
    rec = json.loads((HERE / "package-output.json").read_text(encoding="utf-8"))
    _require(rec["version"] == "1.2.0" and len(rec["values"]) == 24, "recorded package output")
    for v in rec["values"]:
        n, r, rows, got = v["NTU"], v["R"], v["rows"], v["effectiveness"]
        want = effectiveness(xi_package(n, r), r) if rows == 4 else solve_rows(n, r, rows=rows)
        _require(abs(want - got) < 1e-6, f"recorded package output differs at rows={rows}, NTU={n}, R={r}")

    # EnergyPlus 26.2.0: recorded output of its own function, the expression it codes, and direct solutions
    rec = json.loads((HERE / "energyplus-output.json").read_text(encoding="utf-8"))
    _require(rec["version"] == "26.2.0" and len(rec["larger_stream_mixed"]) == 25 and len(rec["balanced_counterflow"]) == 5, "EnergyPlus output")
    for v in rec["larger_stream_mixed"]:
        n, c, got = v["NTU"], v["R"], v["effectiveness"]
        _require(abs(min(1.0, (1 - math.exp(c * math.exp(-n) - 1)) / c) - got) < 1e-5, f"EnergyPlus expression at {n}, {c}")
        solved = larger_mixed_share(n, c)
        _require(abs(solved - (1 - math.exp(c * (math.exp(-n) - 1))) / c) < 1e-6, f"manual's equation at {n}, {c}")
        _require(abs(solved - got) < 1e-5 if c == 1 else got > solved + 0.05, f"EnergyPlus against the solution at {n}, {c}")
    for v in rec["balanced_counterflow"]:
        n, got = v["NTU"], v["effectiveness"]
        _require(abs(got - (1 - math.exp(-n))) < 1e-5 and got > n / (1 + n), f"balanced counterflow at {n}")
    half = {v["NTU"]: v["effectiveness"] for v in rec["larger_stream_mixed"] if v["R"] == 0.5}
    if IN_REPO:
        other = next(s for s in ESSAY["sections"] if s["id"] == "sec-elsewhere")["blocks"]
    want = [[f"{n:g}", f"{100 * larger_mixed_share(n, 0.5):.1f}%", f"{100 * half[n]:.1f}%"] for n in (0.01, 0.5, 1.0, 2.0)]
    if IN_REPO:
        _require(next(b["rows"] for b in other if b["type"] == "table") == want, f"EnergyPlus table: {want}")
        said = " ".join(b["en"] + " | " + b["es"] for b in other if b["type"] == "p") + " " + notes_said
        for needle in ("79.3%", f"{100 * (1 - math.exp(-1)):.1f}%", "50.0%", "26.2.0"):
            _require(said.count(needle) == 2, f"{needle!r} is not in the EnergyPlus text in both languages")

    for v in rec["very_large_sizes"]:
        n, c, got = v["NTU"], v["R"], v["effectiveness"]
        true = (1 / (1 / (1 - math.exp(-n)) + c / (1 - math.exp(-c * n)) - 1 / n) if v["case"] == "both streams mixed"
                else 1 - math.exp(-(1 - math.exp(-c * n)) / c))
        _require(got == 1.0 and true < 0.9 if v["past_guard"] else abs(got - true) < 1e-5, f"very large size {v}")
    if IN_REPO:
        _require(said.count("51.3%") == 2, "very large sizes are not in the text in both languages")

    # A year of weather for every shipped example with this exchanger, without and with the corrections
    ran = [r for r in rec["annual_runs"]["examples"] if r["completed"]]
    changed = [r for r in ran if any(x["changed"] for x in r["exchangers"])]
    _require(len(ran) == 23 and len(changed) == 7, f"annual runs {len(ran)}, changed {len(changed)}")
    office = next(r for r in changed if r["example"] == "FourPipeBeamLargeOffice")
    cw = next(x for x in office["exchangers"] if x["name"].endswith("CW HX"))
    _require(round(100 * cw["steps_at_exactly_1"][0] / cw["steps"][0]) == 77 and [round(100 * x) for x in cw["mean_effectiveness"]] == [93, 69], f"office {cw}")
    _require(abs(office["facility_change_percent"]["Electricity:Facility"]) < 0.01, "office electricity")
    top = max((abs(v), v, k) for r in changed for k, v in r["facility_change_percent"].items())
    _require(round(top[1], 1) == 3.3 and top[2].startswith("DistrictHeating"), f"largest change {top}")
    if IN_REPO:
        for part in ("Of the 23 that ran, seven changed", "from 93% to 69%", "3.3% more purchased heat", "De los 23 que corrieron, siete cambiaron", "de 93% a 69%", "3.3% más de calor comprado"):
            _require(part in said, f"annual text: {part}")

    # The whole program, 26.1.0, on one of its own example models
    full = rec["full_program"]
    ours = [larger_mixed_share(full["UA_W_per_K"] / (demand * 4186), demand / supply, 2000) for supply, demand, _ in full["steps"]]
    _require(all(demand < supply and got == 1.0 for supply, demand, got in full["steps"]), "full program did not report 100%")
    _require(0.81 < min(ours) and max(ours) < 0.82, f"full program: {min(ours):.4f} to {max(ours):.4f}")
    if IN_REPO:
        for needle in (f"{len(ours)} ", "81%", "82%", "26.1.0", "75 °C"):
            _require(said.count(needle) == 2, f"{needle!r} is not in the EnergyPlus text in both languages")

    # Rockets and satellites: recorded package output against calculations made here
    rec = json.loads((HERE / "other-programs-output.json").read_text(encoding="utf-8"))
    if IN_REPO:
        rockets = next(x for x in ESSAY["sections"] if x["id"] == "sec-fix")["blocks"]
        said = " ".join(b["en"] + " | " + b["es"] for b in rockets if b["type"] == "p")
    steps = 20000
    angles = [(i + 0.5) * math.pi / 2 / steps for i in range(steps)]  # height sin(t), width cos(t), strip cos(t) dt
    balance = sum(math.sin(t) * math.cos(t) ** 2 for t in angles) / sum(math.cos(t) ** 2 for t in angles)
    fin = rec["rocketpy"]
    shortcut = math.sqrt(1 - (8 / (3 * math.pi)) ** 2)
    _require(abs(balance - 4 / (3 * math.pi)) < 1e-7 and abs(fin["Yma"] / fin["span"] - shortcut) < 1e-5, "fin points")
    before, after = fin["flight"]["peak_roll_rate_rad_s"]
    _require(before > after + 1, "the spin did not change")
    if IN_REPO:
        for needle in (f"{100 * balance:.1f}%", f"{100 * shortcut:.1f}%"):
            _require(said.count(needle) >= 2, f"{needle!r} is not in the rocket text in both languages")
    _require(fin["flight"]["apogee_m"][0] == fin["flight"]["apogee_m"][1], "the climb changed")
    radius, far = 6371.0, 6371.0 + rec["itur"]["satellite_height_km"]
    for gap, got in rec["itur"]["elevation_by_longitude_gap"].items():
        g = math.radians(float(gap))
        true = math.degrees(math.atan2(math.cos(g) - radius / far, math.sin(g)))
        _require(abs(abs(true) - got) < 0.02 and (true < 0) == (float(gap) > 81.3), f"satellite height at {gap}: {true}")
    if IN_REPO:
        sky = " ".join(b["en"] + " | " + b["es"] for s in ESSAY["sections"] if s["id"] == "sec-sky" for b in s["blocks"])
        _require("90 degrees" in sky and "90 grados" in sky, "satellite on the far side")
        from folios.essays.e21_satellite_that_never_set import ESSAY as COMPANION
        moon = next(r for s in COMPANION["sections"] for b in s["blocks"] if b["type"] == "table" for r in b["rows"] if r[0] == ("The Moon", "La Luna"))
        _require(all(sky.count(moon[i]) == 2 for i in (1, 3)), f"the Moon: {moon}")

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
            _require(bool(rec.get("found")), f"{src['id']} is not in the citation cache")
            _require(rec["first_author"].lower() in src["citation"].lower(), f"{src['id']} author differs from the cache")

    lean = (HERE / "FourRowCooler.lean").read_bytes().replace(b"\r\n", b"\n")
    _require(hashlib.sha256(lean).hexdigest() == LEAN_SHA256, "proof file changed since lean-output.txt was recorded")
    code = re.sub(r"--.*?$", "", re.sub(r"/-.*?-/", "", lean.decode("utf-8"), flags=re.S), flags=re.M)
    _require(not re.search(r"\b(sorry|admit|axiom|native_decide)\b", code), "unfinished step in the proof file")
    out = (HERE / "lean-output.txt").read_text(encoding="utf-8").strip().splitlines()
    names = ("four_row_four_pass", "package_ne", "package_counterexample", "exists_exchanger")
    _require(out == [f"'FourRowCooler.{n}' depends on axioms: [propext, Classical.choice, Quot.sound]" for n in names], "saved Lean output")

    for name, digest, saved, count in (("OnePassExchanger", ONE_PASS_SHA256, "one-pass-lean-output.txt", 11),
                                       ("EllipticalFin", FIN_SHA256, "elliptical-fin-lean-output.txt", 4),
                                       ("SatelliteElevation", SATELLITE_SHA256, "satellite-elevation-lean-output.txt", 5)):
        folder = SATELLITE if name == "SatelliteElevation" else HERE
        raw = (folder / f"{name}.lean").read_bytes().replace(b"\r\n", b"\n")
        _require(hashlib.sha256(raw).hexdigest() == digest, f"{name}.lean changed since its output was recorded")
        body = re.sub(r"/-.*?-/", "", raw.decode("utf-8"), flags=re.S)
        _require(not re.search(r"\b(sorry|admit|axiom|native_decide)\b", body), f"unfinished step in {name}.lean")
        out = (folder / saved).read_text(encoding="utf-8").strip().splitlines()
        printed = re.findall(r"#print axioms (\S+)", body)
        _require(len(printed) == count and out == [f"'{n}' depends on axioms: [propext, Classical.choice, Quot.sound]" for n in printed], f"saved output of {name}")

    out = {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "solved_corrected_package_by_size": shares,
        "largest_gap_to_solution": worst,
        "lean_theorems": len(re.findall(r"\btheorem\s+\w+", code)),
        "lean": "recorded output, not rerun",
    }
    if IN_REPO:
        out.update({
            "text_pairs": len(pairs),
        })
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--planted-defect", action="store_true", help="use the formula from ht 1.2.0; must fail")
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
