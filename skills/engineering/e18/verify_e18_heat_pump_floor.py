#!/usr/bin/env python3
"""Verifier for Folio E.18: a home heat pump, its Carnot floor, and three ways to split what it wastes.

An explanation of a simplified model, not a design method. Standard library only. It checks that:

1. the electricity drawn above the floor equals the entropy ledger (Gouy-Stodola lost work), which is
   computed by adding up entropy made in each part and never calls the drawn-minus-floor subtraction (it shares the assumed gaps and eta, so it cannot test those);
2. in every one of the six repair orders the three savings add up to that same gap, while the
   three "fix it first" savings do not;
3. the pinned reference numbers printed in the folio still hold; and
4. each planted defect makes the run FAIL.
"""
from __future__ import annotations

import argparse
import json
import math
from itertools import permutations

KELVIN = 273.15
ROOM_C = 20.0
HEAT_UNITS = 10.0
SHARE_OF_IDEAL = 0.5
CONDENSER_GAP_K = 2.0
EVAPORATOR_GAP_K = 6.0
RADIATOR_EXPONENT = 1.3
LOSSES = ("water", "machine", "gaps")
DEFECTS = ("none", "celsius-ratio", "adds-up", "source-side-swap")


def _real(name: str, value: float) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite real number")
    return float(value)


def _domain(water_c: float, outdoor_c: float) -> tuple[float, float]:
    tw, to = _real("water_c", water_c), _real("outdoor_c", outdoor_c)
    if tw < ROOM_C:
        raise ValueError("water_c must be at least the 20 C room temperature")
    if to >= ROOM_C:
        raise ValueError("outdoor_c must be below the 20 C room temperature")
    if to < -60.0 or tw > 95.0:
        raise ValueError("temperatures fall outside the range this explanation covers")
    return tw, to


def electricity(water_c: float, outdoor_c: float, present: tuple[str, ...] = LOSSES, *, defect: str = "none") -> float:
    """Units of electricity for ten units of room heat when only the losses in `present` exist."""
    tw, to = _domain(water_c, outdoor_c)
    if any(p not in LOSSES for p in present):
        raise ValueError(f"losses must be drawn from {LOSSES}")
    supply = tw if "water" in present else ROOM_C
    hot = supply + (CONDENSER_GAP_K if "gaps" in present else 0.0)
    cold = to - (EVAPORATOR_GAP_K if "gaps" in present else 0.0)
    offset = 0.0 if defect == "celsius-ratio" else KELVIN
    denominator = (cold if defect == "source-side-swap" else hot) + offset
    ideal = HEAT_UNITS * (hot - cold) / denominator
    return ideal / (SHARE_OF_IDEAL if "machine" in present else 1.0)


def entropy_ledger(water_c: float, outdoor_c: float) -> dict[str, float]:
    """Lost work booked where the entropy is made: outdoor temperature times entropy production."""
    tw, to = _domain(water_c, outdoor_c)
    room, water, out = ROOM_C + KELVIN, tw + KELVIN, to + KELVIN
    hot, cold = water + CONDENSER_GAP_K, out - EVAPORATOR_GAP_K
    work = HEAT_UNITS * (1.0 - cold / hot) / SHARE_OF_IDEAL
    drawn_from_air = HEAT_UNITS - work
    return {
        "water": out * HEAT_UNITS * (1.0 / room - 1.0 / water),
        "machine": out * (HEAT_UNITS / hot - drawn_from_air / cold),
        "gaps": out * (HEAT_UNITS * (1.0 / water - 1.0 / hot) + drawn_from_air * (1.0 / cold - 1.0 / out)),
    }


def repair_orders(water_c: float, outdoor_c: float, *, defect: str = "none") -> list[tuple[tuple[str, ...], dict[str, float]]]:
    """Savings from removing the three losses one at a time, for all six orders."""
    rows = []
    for order in permutations(LOSSES):
        left = list(LOSSES)
        saved = {}
        for loss in order:
            before = electricity(water_c, outdoor_c, tuple(left), defect=defect)
            left.remove(loss)
            saved[loss] = before - electricity(water_c, outdoor_c, tuple(left), defect=defect)
        rows.append((order, saved))
    return rows


def evaluate(water_c: float = 45.0, outdoor_c: float = 5.0, *, defect: str = "none") -> dict:
    if defect not in DEFECTS:
        raise ValueError(f"defect must be one of {DEFECTS}")
    rows = repair_orders(water_c, outdoor_c, defect=defect)
    drawn = electricity(water_c, outdoor_c, defect=defect)
    floor = electricity(water_c, outdoor_c, (), defect=defect)
    top = [max(LOSSES, key=lambda k, s=saved: s[k]) for _, saved in rows]
    return {
        "drawn": drawn,
        "floor": floor,
        "limit_at_this_water": electricity(water_c, outdoor_c, ("water",), defect=defect),
        "heat_per_unit": HEAT_UNITS / drawn,
        "times_floor": drawn / floor,
        "first_fix": {k: next(s[k] for o, s in rows if o[0] == k) for k in LOSSES},
        "last_fix": {k: next(s[k] for o, s in rows if o[-1] == k) for k in LOSSES},
        "average": {k: sum(s[k] for _, s in rows) / len(rows) for k in LOSSES},
        "ledger": entropy_ledger(water_c, outdoor_c),
        "largest_in_orders": {k: top.count(k) for k in LOSSES},
    }


def water_for_radiator(size: float, base_water_c: float = 45.0) -> float:
    """Water temperature that gives the same heat after the radiator surface grows `size` times."""
    s = _real("size", size)
    if s <= 0.0:
        raise ValueError("size must be positive")
    return ROOM_C + (base_water_c - ROOM_C) * s ** (-1.0 / RADIATOR_EXPONENT)


def order_sweep() -> dict[str, int]:
    """Every whole-degree slider setting (water 25-60 C, outdoors -15 to 15 C), grouped by which loss ranks first."""
    counts = {"settings": 0, "water_3_machine_3": 0, "machine_all_6": 0, "other": 0}
    for tw in range(25, 61):
        for to in range(-15, 16):
            n = evaluate(tw, to)["largest_in_orders"]
            key = "water_3_machine_3" if (n["water"], n["machine"]) == (3, 3) else "machine_all_6" if n["machine"] == 6 else "other"
            counts["settings"] += 1
            counts[key] += 1
    return counts


def staged_desalination(stages: int, recovery: float = 0.5, feed_bar: float = 27.0) -> float:
    """Least energy (kWh per cubic metre of fresh water) for ideal pumping in equal-ratio stages; 0 means endless stages."""
    if isinstance(stages, bool) or not isinstance(stages, int) or stages < 0:
        raise ValueError("stages must be a whole number, zero or more")
    if not 0.0 < _real("recovery", recovery) < 1.0 or _real("feed_bar", feed_bar) <= 0.0:
        raise ValueError("recovery must lie between 0 and 1 and feed_bar must be positive")
    ratio = 1.0 / (1.0 - recovery)
    work = math.log(ratio) if stages == 0 else stages * (ratio ** (1.0 / stages) - 1.0)
    return feed_bar / 36.0 * work / recovery


PINS = (
    ("drawn 45/5", lambda: evaluate()["drawn"], 2.999, 1e-3),
    ("floor 5", lambda: evaluate()["floor"], 0.5117, 1e-4),
    ("limit at 45", lambda: evaluate()["limit_at_this_water"], 1.2573, 1e-4),
    ("ideal machine cools radiator 45 to 35", lambda: evaluate(35, 5)["drawn"], 2.451, 1e-3),
    ("room-temperature water", lambda: evaluate(20, 5)["drawn"], 1.5585, 1e-4),
    ("cold day", lambda: evaluate(45, -7)["drawn"], 3.748, 1e-3),
    ("desalination, one push", lambda: staged_desalination(1), 1.500, 1e-3),
    ("desalination, two pushes", lambda: staged_desalination(2), 1.243, 1e-3),
    ("desalination, four pushes", lambda: staged_desalination(4), 1.135, 1e-3),
    ("desalination, limit", lambda: staged_desalination(0), 1.040, 1e-3),
    ("double radiator water", lambda: water_for_radiator(2.0), 34.67, 1e-2),
)


def run_checks(defect: str = "none") -> dict:
    if defect not in DEFECTS:
        raise ValueError(f"defect must be one of {DEFECTS}")
    model_defect = "none" if defect == "adds-up" else defect
    failures: list[str] = []
    for tw in range(25, 66, 5):
        for to in range(-15, 16, 5):
            r = evaluate(tw, to, defect=model_defect)
            gap = r["drawn"] - r["floor"]
            if abs(sum(r["ledger"].values()) - gap) > 1e-9:
                failures.append(f"entropy ledger does not close at water {tw}, outdoors {to}")
            for order, saved in repair_orders(tw, to, defect=model_defect):
                if abs(sum(saved.values()) - gap) > 1e-9:
                    failures.append(f"order {order} does not close at water {tw}, outdoors {to}")
            if min(r["ledger"].values()) < -1e-12:
                failures.append(f"negative entropy production at water {tw}, outdoors {to}")
            adds_up = abs(sum(r["first_fix"].values()) - gap) < 1e-6
            if adds_up != (defect == "adds-up"):
                failures.append(f"'fix it first' savings should not add up at water {tw}, outdoors {to}")
    if model_defect == "none":
        for label, get, want, tol in PINS:
            if abs(get() - want) > tol:
                failures.append(f"pinned value moved: {label} = {get():.5f}, expected {want}")
        # Laemmle et al. 2023 print 4.4 and 3.0 for half of ideal, a 0 C source and 35 or 55 degrees of lift.
        for lift, printed in ((35.0, 4.4), (55.0, 3.0)):
            if round(SHARE_OF_IDEAL * (lift + KELVIN) / lift, 1) != printed:
                failures.append(f"published half-of-ideal example not reproduced at lift {lift}")
    for label, args in (
        ("water colder than the room", (15, 5)),
        ("outdoors as warm as the room", (45, 20)),
        ("boolean", (True, 5)),
        ("NaN", (float("nan"), 5)),
    ):
        try:
            evaluate(*args)
            failures.append(f"accepted a bad input: {label}")
        except ValueError:
            pass
    return {
        "status": "FAIL" if failures else "PASS",
        "folio": "E.18",
        "planted_defect": defect != "none",
        "defect": defect,
        "reference": evaluate(),
        "cold_day": evaluate(45, -7),
        "order_sweep": order_sweep(),
        "failure_count": len(failures),
        "failures": failures[:8],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify Folio E.18: heat pump floor, entropy ledger and repair orders.")
    parser.add_argument("--planted-defect", nargs="?", const="celsius-ratio", default="none", choices=DEFECTS,
                        help="Plant a known mistake; the run must then FAIL.")
    args = parser.parse_args(argv)
    result = run_checks(args.planted_defect)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
