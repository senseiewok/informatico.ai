#!/usr/bin/env python3
"""A cooler that gets worse as it gets bigger, in one small file. Standard library only.

https://informatico.ai/essays/bigger-cooler-cools-less/

Air crosses four rows of tubes. The tube fluid carries 5 times as much heat per degree as the air. What share of
the starting temperature gap does the air close? `package` is the formula as coded in ht 1.2.0 for four rows and
four passes, `corrected` has the two slips repaired, and `solved` uses no formula: it follows the heat row by row.
"""
import math


def package(size, r):
    k = 1 - math.exp(-size / 4)
    u = 1 - k / 2
    xi = k / 2 * (1 - k / 2 + k * k / 4) + k * u * (1 - r / 8 * k * u * math.exp(2 * k * r)) + math.exp(4 * k * r) * u**3
    return (1 - 1 / xi) / r


def corrected(size, r):
    k = 1 - math.exp(-size / 4)
    u = 1 - k / 2
    xi = k / 2 * (1 - k / 2 + k * k / 4) + k * u * (1 - 2 * r * k * u) * math.exp(2 * k * r) + math.exp(4 * k * r) * u**3
    return (1 - 1 / xi) / r


def solved(size, r, steps=800):
    k = 1 - math.exp(-size / 4)          # share of the gap the air closes in one row
    a = r * k / steps
    air = [0.0] * (steps + 1)            # the air enters at 0
    tube = 1.0                           # tube fluid leaving; march against its flow
    for row in range(4):
        order = range(steps + 1) if row % 2 == 0 else range(steps, -1, -1)
        along, before = [0.0] * (steps + 1), None
        for i in order:
            if before is not None:
                tube = (tube * (1 + a / 2) - a * (air[before] + air[i]) / 2) / (1 - a / 2)
            along[i], before = tube, i
        air = [(1 - k) * g + k * w for g, w in zip(air, along)]
    return (sum(air) - (air[0] + air[-1]) / 2) / steps / tube


# Size (NTU): solved, corrected, package, as printed in the article
ARTICLE = {2: ("82.9%", "82.9%", "79.4%"), 4: ("96.3%", "96.3%", "84.9%"), 6: ("99.1%", "99.1%", "79.6%"), 8: ("99.7%", "99.7%", "74.1%")}

if __name__ == "__main__":
    same = True
    for size, expected in ARTICLE.items():
        got = tuple(f"{100 * f(size, 0.2):.1f}%" for f in (solved, corrected, package))
        same &= got == expected
        print(f"size {size}: right value {got[0]} solved, {got[1]} corrected formula; wrong value {got[2]} package formula; expected {', '.join(expected)}")
    print("PASS: these are the article's numbers. From size 4 to 8 the package formula goes down." if same else "FAIL: these are not the article's numbers.")
    raise SystemExit(not same)
