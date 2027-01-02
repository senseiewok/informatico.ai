---
name: satellite-that-never-set
description: "Check a satellite elevation-angle formula against GPS receivers and NASA JPL Horizons (Informatico.ai essay ES.21): the saved data, the corrected formula, a Lean 4 proof, and a test that catches a lost sign."
license: CC0-1.0
---

# The Satellite That Never Set (ES.21)

Companion to `/essays/satellite-that-never-set/` and `/es-mx/essays/satellite-that-never-set/`.

## Run the checks

Python standard library only, no network:

```bash
python -X utf8 skills/essays/satellite-that-never-set/verify_essay_satellite.py
python -X utf8 skills/essays/satellite-that-never-set/verify_essay_satellite.py --planted-defect
```

The second command uses the formula from `itur` 0.5.1 and must fail.

## The formula

`g` is the angle at the Earth's center between the observer and the point under the satellite, and `k = R / d` is the
Earth's radius over the satellite's distance from the center.

```text
true elevation        E = atan2(cos g - k, sin g)
as coded in itur      arccos(sin g / sqrt(1 + k^2 - 2 k cos g))  =  |E|
```

`corrected_eq` starts from a definition: the elevation is the angle whose sine is height over distance.

The arccos of a number that is never negative is never above 90 degrees and never below 0, so the sign is lost. The
satellite has set when `cos g < k`.

## What is proved

`SatelliteElevation.lean` needs Mathlib. It was compiled with Lean `v4.29.1` and Mathlib commit
`5e932f97dd25535344f80f9dd8da3aab83df0fe6`; `satellite-elevation-lean-output.txt` holds the output (the three axioms every
classical Mathlib proof may use, no `sorryAx`). The Python script does not run Lean.

| Theorem | Says, for `0 < k < 1` and `0 <= g <= pi` |
| --- | --- |
| `range_sq` | The distance used really is the length of the line of sight. |
| `coded_eq_abs` | The package's formula is the size of the true elevation. |
| `coded_wrong` | Below the horizon it gives the mirror image above it. |
| `opposite_side` | From the far side of the Earth the satellite is straight down. |
| `corrected_eq` | The correction is the true elevation everywhere. |

The model is a round Earth without air. The data below tie it to the real sky.

## The data

- `gps-heard-by-two-stations.csv`: 32 GPS satellites every 30 minutes on 2026-12-10 (GPS time) from stations GODE (Greenbelt,
  Maryland; NASA Goddard) and MDO1 (McDonald Observatory, Texas). `received` is 1 when the station's RINEX file holds a C1 range for that
  satellite at that moment. Positions are computed from the broadcast orbits (`brdc3440.26n`), with a signal travel time of 0.075 s; `elevation_deg`
  is measured from the local vertical on the WGS 84 ellipsoid. Both files come from the
  [NOAA CORS Network](https://geodesy.noaa.gov/CORS/), a United States government service, retrieved 2026-12-24.
- `space-station-from-madrid.csv` and `hubble-moon-webb-from-mexico-city.csv`: elevations without refraction from
  [NASA JPL Horizons](https://ssd.jpl.nasa.gov/horizons/), every minute of 2026-12-10 UT, targets -125544, -48, 301 and -170, sites 40.4168 N 3.7038 W 0.66 km
  and 19.4326 N 99.1332 W 2.24 km. Distance and gap come from its position vectors, with the site's geocentric latitude. These are calculated
  positions, not sightings.
- `space-station-vector-check.csv`: the same elevations worked out from the position vectors, on the ellipsoid, as the angle from the
  local vertical. They match Horizons to 0.002 degrees. The round-Earth formula matches to 0.6 degrees at worst (Hubble).

The license above covers our text and code. Credit the data to the NOAA CORS Network and to NASA JPL Horizons.

A receiver that hears a satellite shows it is up. A receiver that does not may have an obstacle or a setting that hides it, so silence is weak evidence.

## Use it on another tool

Put the target where it cannot be seen and ask for its elevation. Three inputs are enough: overhead (90), the far side of the Earth
(-90), and just past the horizon (slightly negative). A minimum-elevation filter does not protect you: at GODE, 926 of the 1405 readings that the
package's formula puts above 5 degrees were below the horizon.

## What this does not cover

Refraction, terrain, antenna patterns and signal loss. One day and two receivers. The rest of `itur` was not judged here. The correction was
offered to the project on 2026-12-25 as a [draft pull request](https://github.com/inigodelportillo/ITU-Rpy/pull/229), not answered yet.
