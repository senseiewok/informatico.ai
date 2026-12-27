#!/usr/bin/env python3
"""A satellite that never sets, in one small file. Standard library only.

https://informatico.ai/essays/satellite-that-never-set/

How high is a satellite in your sky? `package` is the formula as coded in itur 0.5.1. `corrected` keeps the sign:
below zero means the Earth is in the way. The satellite here is 20,200 km up, and the gap is the angle at the
Earth's center between you and the point under the satellite.
"""
import math

EARTH_KM = 6371.0


def package(distance_km, gap_deg):
    k, g = EARTH_KM / distance_km, math.radians(gap_deg)
    return math.degrees(math.acos(min(1.0, math.sin(g) / math.sqrt(1 + k * k - 2 * k * math.cos(g)))))


def corrected(distance_km, gap_deg):
    k, g = EARTH_KM / distance_km, math.radians(gap_deg)
    return math.degrees(math.atan2(math.cos(g) - k, math.sin(g)))


if __name__ == "__main__":
    distance = EARTH_KM + 20200
    for gap in (0, 45, 90, 135, 180):
        print(f"gap {gap:3} degrees: right value {corrected(distance, gap):6.1f}, wrong value {package(distance, gap):6.1f}")
    got = round(package(distance, 180)), round(corrected(distance, 180))
    print(f"exactly on the other side of the Earth: expected 90 from the package and -90 (straight down) from the corrected formula, got {got[0]} and {got[1]}")
    print("PASS: the package puts a satellite under your feet directly overhead." if got == (90, -90) else "FAIL: these are not the article's numbers.")
    raise SystemExit(got != (90, -90))
