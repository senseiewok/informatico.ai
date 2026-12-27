#!/usr/bin/env python3
"""Air pressure that rises as you climb, in one small file. Standard library only.

https://informatico.ai/essays/air-pressure-rises-as-you-climb/

`package` is the line as coded in meteorology-conversion 1.0.3: to turn Celsius into kelvin it subtracts 273.15.
`corrected` adds it. The four stations are the ones in the article, with the air temperature at each reading.
"""


def pressure(height_m, kelvin):
    return 1013.25 * (1 - 0.0065 * height_m / kelvin) ** (9.807 / (0.0065 * 287.0))


def package(height_m, celsius):
    return pressure(height_m, celsius - 273.15)


def corrected(height_m, celsius):
    return pressure(height_m, celsius + 273.15)


# Station, height (m), air temperature (Celsius); then measured, formula, code in hPa as printed in the article
ARTICLE = [
    ("Savannah, Georgia", 8.8, 30.6, 1016, 1012, 1015),
    ("Denver airport", 1647.1, 29.4, 840, 838, 1270),
    ("Mexico City station", 2303.0, 26.0, 774, 774, 1380),
    ("Toluca", 2720.0, 23.7, 739, 734, 1452),
]

if __name__ == "__main__":
    same = True
    for station, height, celsius, measured, right, wrong in ARTICLE:
        got = int(corrected(height, celsius) + 0.5), int(package(height, celsius) + 0.5)
        same &= got == (right, wrong)
        print(f"{station}, {height:g} m: barometer {measured}; right value {got[0]}, expected {right}; wrong value {got[1]}, expected {wrong}")
    print("PASS: these are the article's numbers. The higher the station, the higher the wrong value." if same else "FAIL: these are not the article's numbers.")
    raise SystemExit(not same)
