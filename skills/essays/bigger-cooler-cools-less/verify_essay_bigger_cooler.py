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
ROOT = HERE.parents[2]
SATELLITE = HERE.parent / "satellite-that-never-set"  # proof and station data are shared with ES.21
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays.e20_bigger_cooler_cools_less import (  # noqa: E402
    CODE, ESSAY, SLUG, effectiveness, solve_rows, xi_corrected, xi_package,
)

LEAN_SHA256 = "b0f9ee76bbbe40586762d7f5654d76bf73c2771089f6799828c288e73cd9eba7"
ONE_PASS_SHA256 = "aa155a7e094eeba82df21afbcee3195a422467e19f49306a2bd164dfdca2581c"
STATION_SHA256 = "f276d8ce6f59531763a8a31d462aacc4a2b2934b862946ece0ee2c3326f05bac"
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


def cone_flow(mach: float, wave: float, gas: float, steps: int = 4000) -> tuple[float, float]:
    """Cone half angle and surface Mach number behind a conical shock, by integrating the Taylor-Maccoll equation."""
    b = math.radians(wave)
    normal = (mach * math.sin(b)) ** 2
    ratio = (gas + 1) * normal / ((gas - 1) * normal + 2)
    turn = b - math.atan(math.tan(b) / ratio)
    behind = math.sqrt((1 + (gas - 1) / 2 * normal) / (gas * normal - (gas - 1) / 2)) / math.sin(b - turn)
    speed = 1 / math.sqrt(2 / ((gas - 1) * behind**2) + 1)
    k = (gas - 1) / 2

    def slope(t: float, r: float, v: float) -> tuple[float, float]:
        room = k * (1 - r * r - v * v)
        return v, (v * v * r - room * (2 * r + v / math.tan(t))) / (room - v * v)

    t, r, v, h = b, speed * math.cos(b - turn), -speed * math.sin(b - turn), -b / steps
    while True:
        a1, b1 = slope(t, r, v)
        a2, b2 = slope(t + h / 2, r + h / 2 * a1, v + h / 2 * b1)
        a3, b3 = slope(t + h / 2, r + h / 2 * a2, v + h / 2 * b2)
        a4, b4 = slope(t + h, r + h * a3, v + h * b3)
        r2, v2 = r + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4), v + h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        if v2 >= 0:
            part = v / (v - v2)
            q = r + part * (r2 - r)
            return math.degrees(t + part * h), math.sqrt(2 / ((gas - 1) * (1 / q**2 - 1)))
        t, r, v = t + h, r2, v2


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

    # Numbers printed in the essay
    table = next(b for s in ESSAY["sections"] for b in s["blocks"] if b["type"] == "table" and b["rows"][0][0] == "2")
    for size, solved, right, package in table["rows"]:
        n = float(size)
        got = [solve_rows(n, 0.2), effectiveness(xi_corrected(n, 0.2), 0.2), effectiveness(xi_package(n, 0.2), 0.2)]
        _require([f"{100 * v:.1f}%" for v in got] == [solved, right, package], f"table row {size}: {got}")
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

    # Each computed number appears in the prose, in both languages
    matters = " ".join(b["en"] + " | " + b["es"] for s in ESSAY["sections"] if s["id"] == "sec-matters" for b in s["blocks"])
    question = " ".join(b.get("en", "") + " | " + b.get("es", "") for s in ESSAY["sections"] if s["id"] == "sec-question" for b in s["blocks"])
    size90 = _size_for(0.9, 0.2, xi_corrected, 20)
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
    real = next(b for s in ESSAY["sections"] if s["id"] == "sec-real" for b in s["blocks"] if b["type"] == "table")
    same_side = max(same_side_share(n / 2, ratio) for n in range(1, 61))
    _require(f"{100 * same_side:.1f}" == "83.8" and same_side < share, f"same-side limit is {same_side:.4f}")
    told = " ".join(b["en"] + " | " + b["es"] for s in ESSAY["sections"] if s["id"] == "sec-real" for b in s["blocks"] if b["type"] == "p")
    _require(told.count(f"{100 * same_side:.1f}%") == 2, "same-side limit is not in the prose in both languages")
    want = [f"{air_in} → {air_out} °C", f"{water_in} → {water_out} °C", f"{100 * share:.1f}%", f"{100 * ceiling:.1f}%",
            f"{air_in - ceiling * (air_in - water_in):.1f} °C", f"{fit:.2f}"]
    _require([row[1] for row in real["rows"]] == want, f"real cooler table: {want}")

    # The same rating with the tube fluid as the formula's stream, as the package's help text says: the formulas nearly agree
    tube_share, tube_ratio = (water_out - water_in) / (air_in - water_in), (air_in - air_out) / (water_out - water_in)
    sizes = [_size_for(tube_share, tube_ratio, x, 20) for x in (xi_corrected, xi_package)]
    _require(None not in sizes and 0 < sizes[0] / sizes[1] - 1 < 0.01, f"tube-side sizes {sizes}")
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
    measured = next(s for s in ESSAY["sections"] if s["id"] == "sec-measured")["blocks"]
    tables = [b["rows"] for b in measured if b["type"] == "table"]
    told = " ".join(b["en"] + " | " + b["es"] for b in measured if b["type"] == "p")
    shown = tables[0]
    _require(shown == rows and told.count("91%") == 2, f"plant table: {rows}")

    # The laboratory cooler in Morelos (Zezatti Flores 2019, Table 4.2, copper): air in, air out, water in, water out
    lab = [(58.571, 39.212, 20.515, 21.349), (59.795, 35.036, 19.134, 20.733), (58.094, 34.416, 19.808, 20.623),
           (56.979, 35.623, 19.731, 20.318), (58.462, 37.476, 19.339, 19.973), (59.229, 35.780, 20.440, 20.930),
           (60.847, 34.285, 19.656, 20.168), (58.954, 34.849, 21.252, 21.361), (58.598, 34.159, 19.465, 19.613)]
    made, seen = [], []
    for a_in, a_out, w_in, w_out in lab:
        got, r = (a_in - a_out) / (a_in - w_in), (w_out - w_in) / (a_in - a_out)
        n = _fit(got, lambda x: one_pass_share(x, r))
        right, pack = effectiveness(formula(n, r), r), effectiveness(xi_package(n, r), r)
        _require(pack < got <= right + 1e-6 < got + 0.003 and got - pack < 0.02, f"laboratory test at {a_in}: {got:.4f} {right:.4f} {pack:.4f}")
        seen.append(got)
        made.append([f"{a_in:.1f} → {a_out:.1f} °C"] + [f"{100 * v:.1f}%" for v in (got, pack)])
    _require(tables[1] == [made[i] for i in (0, 2, 6, 8)], f"laboratory table: {made}")
    for n in range(1, 17):
        for r in (0.02, 0.05, 0.1, 0.2, 0.5, 1.0, 1.5):
            _require(solve_rows(n / 2, r) >= one_pass_share(n / 2, r) - 1e-6, f"four passes close less at size {n / 2}, R={r}")

    # Working coolers: Rocky Reach (above), Morelos, and two generators in Siniscalchi (2009)
    span = lambda v: f"{100 * min(v):.1f}% to {100 * max(v):.1f}%"  # noqa: E731
    brazil = []
    for a_in, a_out, w_in, w_out in ((66.43, 49.92, 27.92, 31.80), (53.52, 35.08, 24.92, 29.75)):
        got, r = (a_in - a_out) / (a_in - w_in), (w_out - w_in) / (a_in - a_out)
        _require(max(effectiveness(xi_package(n / 50, r), r) for n in range(1, 1001)) > got, "package formula cannot reach the Brazilian values")
        brazil.append(f"{100 * got:.1f}%")
    plant_shares = [float(row[1][:-1]) / 100 for row in rows]
    want = [span(plant_shares), span(seen), *brazil]
    _require([c[0] if isinstance(c, tuple) else c for c in (row[1] for row in tables[2])] == want, f"working coolers: {want}")
    _require(max(plant_shares + seen) < 0.71, "a working cooler passes 71%")

    # Korean coil (Kim & Byun 2015, Table 2, first row), with air at 1.2 kg/m3 and 1006 J/(kg K)
    per_degree = 0.5 * 0.6096 * 0.8 * 1.2 * 1006
    printed, implied = (4152 * ratio / per_degree / (27 - 13) for ratio in (0.93, 0.78 / (1 - 0.057)))
    korean = measured[-1]
    for share in (printed, implied):
        _require(all(f"{100 * share:.0f}%" in korean[k] for k in ("en", "es")), f"Korean coil: {share:.4f}")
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
    other = next(s for s in ESSAY["sections"] if s["id"] == "sec-elsewhere")["blocks"]
    want = [[f"{n:g}", f"{100 * larger_mixed_share(n, 0.5):.1f}%", f"{100 * half[n]:.1f}%"] for n in (0.01, 0.5, 1.0, 2.0)]
    _require(next(b["rows"] for b in other if b["type"] == "table") == want, f"EnergyPlus table: {want}")
    said = " ".join(b["en"] + " | " + b["es"] for b in other if b["type"] == "p")
    for needle in ("79.3%", f"{100 * (1 - math.exp(-1)):.1f}%", "50.0%", "26.2.0"):
        _require(said.count(needle) == 2, f"{needle!r} is not in the EnergyPlus text in both languages")

    for v in rec["very_large_sizes"]:
        n, c, got = v["NTU"], v["R"], v["effectiveness"]
        true = (1 / (1 / (1 - math.exp(-n)) + c / (1 - math.exp(-c * n)) - 1 / n) if v["case"] == "both streams mixed"
                else 1 - math.exp(-(1 - math.exp(-c * n)) / c))
        _require(got == 1.0 and true < 0.9 if v["past_guard"] else abs(got - true) < 1e-5, f"very large size {v}")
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
    for part in ("Of the 23 that ran, seven changed", "100% for 77%", "from 93% to 69%", "3.3% more purchased heat", "De los 23 que corrieron, siete cambiaron", "100% en 77%", "de 93% a 69%", "3.3% más de calor comprado"):
        _require(part in said, f"annual text: {part}")

    # The whole program, 26.1.0, on one of its own example models
    full = rec["full_program"]
    ours = [larger_mixed_share(full["UA_W_per_K"] / (demand * 4186), demand / supply, 2000) for supply, demand, _ in full["steps"]]
    _require(all(demand < supply and got == 1.0 for supply, demand, got in full["steps"]), "full program did not report 100%")
    _require(0.81 < min(ours) and max(ours) < 0.82, f"full program: {min(ours):.4f} to {max(ours):.4f}")
    for needle in (f"{len(ours)} ", "81%", "82%", "26.1.0", "75 °C"):
        _require(said.count(needle) == 2, f"{needle!r} is not in the EnergyPlus text in both languages")

    # Rockets, satellites, orbits and shocks: recorded package output against calculations made here
    rec = json.loads((HERE / "other-programs-output.json").read_text(encoding="utf-8"))
    rockets = next(x for x in ESSAY["sections"] if x["id"] == "sec-rockets")["blocks"]
    said = " ".join(b["en"] + " | " + b["es"] for b in rockets if b["type"] == "p")
    steps = 20000
    angles = [(i + 0.5) * math.pi / 2 / steps for i in range(steps)]  # height sin(t), width cos(t), strip cos(t) dt
    balance = sum(math.sin(t) * math.cos(t) ** 2 for t in angles) / sum(math.cos(t) ** 2 for t in angles)
    fin = rec["rocketpy"]
    shortcut = math.sqrt(1 - (8 / (3 * math.pi)) ** 2)
    _require(abs(balance - 4 / (3 * math.pi)) < 1e-7 and abs(fin["Yma"] / fin["span"] - shortcut) < 1e-5, "fin points")
    before, after = fin["flight"]["peak_roll_rate_rad_s"]
    for needle in (f"{100 * balance:.1f}%", f"{100 * shortcut:.1f}%", f"{100 * fin['free_form_Yma_over_span']:.1f}%", f"{before:.1f}", f"{after:.1f}"):
        _require(said.count(needle) >= 2, f"{needle!r} is not in the rocket text in both languages")
    for name in ("rocketpy", "itur"):
        count = f"{rec[name]['downloads_last_month'] / 1000:.0f}"
        _require(f"{count} thousand" in said and f"{count} mil" in said, f"{name} downloads")
    _require(fin["flight"]["apogee_m"][0] == fin["flight"]["apogee_m"][1], "the climb changed")
    radius, far = 6371.0, 6371.0 + rec["itur"]["satellite_height_km"]
    for gap, got in rec["itur"]["elevation_by_longitude_gap"].items():
        g = math.radians(float(gap))
        true = math.degrees(math.atan2(math.cos(g) - radius / far, math.sin(g)))
        _require(abs(abs(true) - got) < 0.02 and (true < 0) == (float(gap) > 81.3), f"satellite height at {gap}: {true}")
    # A day of the space station over Madrid: NASA JPL's elevation against the old and the corrected formula
    raw = (SATELLITE / "space-station-from-madrid.csv").read_bytes().replace(b"\r\n", b"\n")
    _require(hashlib.sha256(raw).hexdigest() == STATION_SHA256, "space station file changed")
    lines = raw.decode("utf-8").split()[1:]
    up, coded_up, fixed_up, off = 0, 0, 0, 0.0
    for line in lines:
        dist, gap, jpl = (float(v) for v in line.split(",")[1:])
        g, k = math.radians(gap), radius / dist
        coded = math.degrees(math.acos(math.sin(g) / math.sqrt(1 + k * k - 2 * k * math.cos(g))))
        fixed = math.degrees(math.atan2(math.cos(g) - k, math.sin(g)))
        _require(abs(coded - abs(fixed)) < 1e-6, "the old formula is not the size of the true angle")
        up, coded_up, fixed_up, off = up + (jpl > 0), coded_up + (coded > 0), fixed_up + (fixed > 0), max(off, abs(fixed - jpl))
    _require((len(lines), up, coded_up, fixed_up) == (1441, 65, 1441, 65) and off < 0.3, f"space station: {len(lines)}, {up}, {coded_up}, {fixed_up}, {off}")
    for needle in ("65 of 1441", "all 1441", "the same 65", "0.3 degrees", "65 de 1441", "las 1441", "las mismas 65", "0.3 grados"):
        _require(needle in said, f"{needle!r} is not in the space station text")
    a, j2, j3 = 1000 + 6378.1366, 1.0826359e-3, -2.5326564853e-6
    tilt = math.degrees(math.asin(-2 * 5e-4 * a * j2 / (6378.1366 * j3)))
    _require(abs(math.degrees(math.asin(math.sin(math.radians(tilt)) * math.pi / 360)) - rec["boinor"]["inclination"]) < 1e-3, "stray factor")
    gas = rec["pygasflow"]
    cone, surface = cone_flow(6.0, 20.0, 1.2)
    _require(abs(cone - 16.68191) < 1e-3 and abs(surface - gas["inverse_function_gives"]) < 1e-3, f"cone flow {cone}, {surface}")
    _require(abs(cone_flow(6.0, 20.0, 1.4)[1] - gas["mach_at_surface"]) < 1e-3, "the package's value is not the one for air")
    _require(rec["nasa_page"]["printed"] == "cot(a) = tan(s) * [{((gam+1) * M^2)/(2 * M^2 * sin^2(s) - 1)} - 1]", "recorded formula")

    def turned(mach: float, wave: float, as_printed: bool) -> float:
        s, m2 = math.radians(wave), mach * mach
        under = 2 * m2 * math.sin(s) ** 2 - 1 if as_printed else 2 * (m2 * math.sin(s) ** 2 - 1)
        return math.degrees(math.atan(1 / (math.tan(s) * (2.4 * m2 / under - 1))))

    _require(f"{turned(2, 40, True):.1f} {turned(2, 40, False):.1f}" == "20.6 10.6", "NASA formula at 40 degrees")
    # Same turn from the shock's own balance: the speed along it is kept and the speed through it falls by the density ratio
    through = (2 * math.sin(math.radians(40))) ** 2
    ratio = 2.4 * through / (0.4 * through + 2)
    _require(abs(40 - math.degrees(math.atan(math.tan(math.radians(40)) / ratio)) - turned(2, 40, False)) < 1e-9, "turn from the balance")
    turn = [turned(2, 30, True), turned(2, 30 + 1e-9, False)]
    want = [("90°", "−90°"), (f"{rec['boinor']['inclination']:.1f}°", f"{tilt:.1f}°"),
            (f"Mach {gas['mach_at_surface']:.2f}", f"Mach {gas['inverse_function_gives']:.2f}"), (f"{turn[0]:.1f}°", f"{turn[1]:.0f}°")]
    shown = [[(c[0] if isinstance(c, tuple) else c).split(",")[0] for c in row[2:]] for row in next(b["rows"] for b in rockets if b["type"] == "table")]
    _require(shown == [list(w) for w in want], f"rocket table: {want}")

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

    return {
        "status": "PASS",
        "essay": CODE,
        "slug": SLUG,
        "largest_gap_to_solution": worst,
        "text_pairs": len(pairs),
        "lean_theorems": len(re.findall(r"\btheorem\s+\w+", code)),
        "lean": "recorded output, not rerun",
    }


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
