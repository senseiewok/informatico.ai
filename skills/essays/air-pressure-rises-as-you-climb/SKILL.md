---
name: air-pressure-rises-as-you-climb
description: "Check an air-pressure formula against real barometers (Informatico.ai essay ES.22): the readings, the formula, the reversed Celsius-to-kelvin line in meteorology-conversion 1.0.3, a Lean 4 proof, and four satellite scenes rerun."
license: CC0-1.0
---

# The Code Where Air Pressure Rises as You Climb (ES.22)

Companion to `/essays/air-pressure-rises-as-you-climb/` and `/es-mx/essays/air-pressure-rises-as-you-climb/`.

## Run the checks

Python standard library only, no network:

```bash
python -X utf8 skills/essays/air-pressure-rises-as-you-climb/verify_essay_pressure.py
python -X utf8 skills/essays/air-pressure-rises-as-you-climb/verify_essay_pressure.py --planted-defect
```

The second command uses the line as coded in `meteorology-conversion` 1.0.3 and must fail.

## The formula

```text
p = 1013.25 hPa * (1 - 0.0065 h / T) ^ (9.807 / (0.0065 * 287))
T = Celsius + 273.15        as coded: Celsius - 273.15
```

`h` is in meters and `T` is the air temperature at that height. With a negative `T` the bracket grows with height.

## What is proved

`PressureWithHeight.lean` needs Mathlib. It was compiled with Lean `v4.29.1` and Mathlib commit
`5e932f97dd25535344f80f9dd8da3aab83df0fe6`; `pressure-lean-output.txt` holds the output (the three axioms every classical
Mathlib proof may use, no `sorryAx`). The Python script does not run Lean.

| Theorem | Says, for temperatures between -273.15 and 273.15 Celsius |
| --- | --- |
| `same_at_sea` | At height zero both give the sea-level pressure. |
| `pressure_falls` | The formula falls with every step up, as far up as it applies. |
| `coded_rises` | The code rises with every step up. |
| `coded_too_high` | Above the sea the code is always above sea-level pressure, and the formula below it. |
| `agree_only_at_sea` | They agree at height zero and nowhere higher. |

The proof is about two formulas. The barometers tie the first one to real air.

## The data

- `barometers.csv`: station pressure (not reduced to sea level) from NOAA NCEI, retrieved 2026-12-25. `GHCNh 2026` is the
  Global Historical Climatology Network hourly file for the station; `global-hourly FM-12` is the station-pressure half of the `MA1` group
  in the older hourly archive. Each row is the reading nearest the satellite pass that carried a station pressure.
- `scenes.json`: four ECOSTRESS Collection 3 scenes rerun with `rerun_scene.py`. `model` and `main` are the change in the scene
  total, in percent, with both corrections; `bands` holds the same for every 500 m of height with at least 20,000 pixels, as
  `[height, pixels, model, main]`. `largest_difference` is how far the released code lands from NASA's delivered layer, in mm/day.
  Heights are the product's own, above the ellipsoid, so the coast reads slightly below zero.
- `towers.json`: the project's own benchmark before and after. One score gets worse and one gets better.

The license above covers our text and code. The data keep their sources' terms, so credit them:

- NASA ECOSTRESS, from the LP DAAC: [ECO_L3T_JET.003](https://doi.org/10.5067/ECOSTRESS/ECO_L3T_JET.003). Its plant and brightness input,
  [ECO_L2T_STARS.003](https://doi.org/10.5067/ECOSTRESS/ECO_L2T_STARS.003), contains modified Copernicus Sentinel data 2019 and 2026. NASA has not reviewed or endorsed this work.
- NOAA NCEI: [GHCNh version 1](https://doi.org/10.25921/jp3d-3v19) for Savannah and Denver. The two Mexican readings come from the older hourly archive.
  Older NOAA notices restrict commercial redistribution of weather data from outside the United States (WMO Resolution 40). We have not confirmed
  the current wording, so check with NOAA before you redistribute those two rows commercially.

The scenes are `44982_003_13TDE_20260611T203503`, `46068_009_13TDE_20260820T171304`,
`14QMG_20191127T210815` and `17RMQ_20260520T202322`.

## Use it on another tool

Ask for the pressure at three heights whose answers you know: 0 m (1013 hPa), 2240 m (about 775) and 3000 m (about 700). A test at
sea level cannot see this mistake. For a number that a program works out and may not use, change it by a lot and see whether the
answer moves.

## What this does not cover

Which map is nearer the real water loss; the rest of the archive; cold scenes, where a second temperature input matters more. The
model versions are the ones behind each scene, run with current versions of the packages they depend on. The effect of the second slip
(gamma) may be a design choice. Offered to the project on 2026-12-25 as draft pull requests, not answered yet:
[pressure](https://github.com/JPL-Evapotranspiration-Algorithms/meteorology-conversion/pull/4), [gamma](https://github.com/JPL-Evapotranspiration-Algorithms/PM-JPL/pull/28) and [the tower table](https://github.com/JPL-Evapotranspiration-Algorithms/JET3/pull/30). NASA has not reviewed this.
