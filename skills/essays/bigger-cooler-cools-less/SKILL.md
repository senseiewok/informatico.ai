---
name: bigger-cooler-cools-less
description: "Check the air-cooler formula in Informatico.ai essay ES.20 (four tube rows, four passes): compare it with a direct row-by-row solution, rerun the Lean 4 proof, and reuse the three questions that expose a wrong formula."
license: CC0-1.0
---

# The Cooler That Got Worse as It Got Bigger (ES.20)

Companion to `/essays/bigger-cooler-cools-less/` and `/es-mx/essays/bigger-cooler-cools-less/`.

## Run the checks

Python standard library only, no network:

```bash
python -X utf8 skills/essays/bigger-cooler-cools-less/verify_essay_bigger_cooler.py
python -X utf8 skills/essays/bigger-cooler-cools-less/verify_essay_bigger_cooler.py --planted-defect
```

The second command uses the formula from `ht` 1.2.0 and must fail.

## Rerun the proof

`FourRowCooler.lean` needs Mathlib. It was compiled with Lean `v4.29.1` and Mathlib commit
`5e932f97dd25535344f80f9dd8da3aab83df0fe6`. In a project with that Mathlib:

```bash
lake env lean FourRowCooler.lean
```

`lean-output.txt` holds the output we got: the three axioms every classical Mathlib proof may use, and no `sorryAx`.
`package-output.json` holds 24 values computed by `ht` 1.2.0 itself, which the script compares with its own copy of the package
formula and with the row-by-row solution. The Python script does not run Lean. It checks that the proof file has not changed since that output was saved.

## What is proved

`Exchanger K R T1 T2 T3 T4` states the heat balance in four rows, with the tube fluid passing from row to row.

| Theorem | Says |
| --- | --- |
| `four_row_four_pass` | For any size and capacity ratio above zero, every exchanger that obeys the heat balance, with the tube fluid leaving at a different temperature from the incoming air, has the corrected effectiveness. |
| `exists_exchanger` | Such temperatures exist, so the theorem is not empty. |
| `package_error` | The exact gap between the package formula and the corrected one. |
| `package_ne` | The two formulas are not the same. |
| `package_counterexample` | An exchanger that obeys the heat balance and does not have the effectiveness the package formula gives. |

## The formula

`K = 1 - exp(-NTU/4)`, `R` = heat capacity rate of the air over that of the tube fluid, effectiveness `= (1 - 1/xi)/R`:

```text
xi = K/2 (1 - K/2 + K^2/4) + K (1 - K/2) [1 - 2 R K (1 - K/2)] exp(2 K R) + exp(4 K R) (1 - K/2)^3
```

## A real cooler

Rated temperatures of one generator cooler with four rows and four passes (Vaddi, Jia & Wang 2026, Table 2,
[10.3390/dynamics6040043](https://doi.org/10.3390/dynamics6040043)): air 61.3 to 28.7 °C, water 25.0 to 31.3 °C. The air closes
89.8% of the gap. The package formula cannot exceed 85.3% at that flow ratio at any size. Equation 32 of the same paper prints the
corrected formula. This is a maker's rating, not a measurement of ours, and one rating does not validate the ideal model.

## What the measurements say

Sensor ranges from the running plant (same paper, Table 9, first window, midpoints): four coolers close 65.9 to 70.1% of the
gap. At the size where the corrected formula matches, the package formula is less than one point lower, and the sensor ranges
are wider than that. So the measurements fit both formulas and decide nothing. A measured share above 91% at those flow ratios
would decide. We searched and found no published one that settles it. A four-row chilled-water coil tested in a laboratory
([10.2172/881342](https://doi.org/10.2172/881342), Appendix H, Coil 8) was not used: the report does not state its water path.

## Coolers elsewhere

- **Morelos, Mexico** ([Zezatti Flores 2019](https://riaa.uaem.mx/xmlui/bitstream/handle/20.500.12055/810/ZEFVLC02T.pdf?sequence=1&isAllowed=y),
  Table 4.2, copper tubes): a laboratory cooler with four rows and **one** water pass, nine tests, 50.9 to 64.5% of the gap. It cannot test the four-pass
  formula. At the size that fits each test, the package formula says four passes against the air would cool less (by 0.5 to 1.5 points). The corrected
  formula and the row-by-row solution say they would not. Nobody ran the four-pass version.
- **Manso and Furnas, Brazil** ([Siniscalchi 2009](https://repositorio.unifei.edu.br/jspui/bitstream/123456789/1732/1/dissertacao_0035449.pdf)): 42.9 and
  64.5%. The water path is not stated, so they show how coolers run and nothing about which formula is right.
- **Korean building coil** (Kim & Byun 2015, Table 2, [10.5762/kais.2015.16.10.6445](https://doi.org/10.5762/kais.2015.16.10.6445)): the printed values give
  about 94%, above the package ceiling, but the table's own error column implies about 83%. The coil may have been partly wet and the number of passes is
  not stated. A lead, not evidence.

## EnergyPlus

`HeatExchanger:FluidToFluid` in [EnergyPlus](https://github.com/NatLabRockies/EnergyPlus) 26.2.0 (`src/EnergyPlus/PlantHeatExchangerFluidToFluid.cc`) has two wrong
branches. `energyplus-output.json` holds what that function returned when compiled on its own. It also holds a run of the full program, 26.1.0 (same lines), on its
example `PlantLoopChainHeating.idf`: 100% reported at all 230 active steps, where 81% to 82% is right. The outlet still met its 75 °C setpoint, so the
supply temperature hid it.

`annual_runs` in the same file compares builds of develop without and with the corrections, over a year of Chicago weather. Of 25 shipped examples with this
exchanger, two stop with an error in both builds and seven of the other 23 change. Facility energy changes by at most 3.3% (purchased heat, `PlantLoopChainHeating.idf`).

| Case | Coded | Correct |
| --- | --- | --- |
| Crossflow, larger stream mixed | `(1/C) (1 - exp(C exp(-NTU) - 1))`, capped at 1 | `(1/C) (1 - exp(C (exp(-NTU) - 1)))`, as in its Engineering Reference and its `HeatRecovery.cc` |
| Counterflow, `C` exactly 1 | `1 - exp(-NTU)` | `NTU / (1 + NTU)` |

Two more branches of that function return exactly 1 past a size guard: both streams mixed (NTU above 20; about 0.513 is right at `C = 1`) and the smaller
stream mixed (`C` NTU above 20; the limit is `1 - exp(-1/C)`). They are recorded under `very_large_sizes`. In the Lean file, `Shortcut.mixed_min_effectiveness` derives the second from the heat balance and `Shortcut.mixed_min_bound`
shows it never reaches that limit. For both streams mixed, `Shortcut.both_mixed_lt_one` and `Shortcut.both_mixed_limit` show that the manual's equation stays below 1
and tends to `1 / (1 + C)`; that equation is taken from the manual, not derived.

`OnePassExchanger.lean` derives both correct values from the heat balance (`OnePass.effectiveness`, `Balanced.effectiveness`), shows that the coded crossflow expression
still passes heat with no surface when `C < 1` (`coded_zero_pos`), and that it is right only for `C = 1` (`coded_eq_iff`). Same Lean and Mathlib versions as above;
its output is in `one-pass-lean-output.txt`.

## Rockets and other programs

`other-programs-output.json` holds the package outputs; the script compares them with its own calculations.

- **RocketPy** 1.14.0, elliptical fins: the lift arm was taken where the chord equals the mean aerodynamic chord (0.529 of the span). With lift in proportion to the
  chord, it is the area's balance point, `4 / (3 pi)` = 0.424. It changes the spin of rockets with canted elliptical fins: 23.8 to 21.6 rad/s at the peak in our example.
  `EllipticalFin.lean` proves the balance point (`balance_point`), that any fin's turning effect is its area at that point (`moment_eq`), and that the coded point is
  always farther out (`coded_too_far`). The free-form fin gives 0.417 because its sum over 40 strips counts the root strip in full.
- **itur** 0.5.1, `utils.elevation_angle`: never negative, so places beyond the horizon seem to see the satellite. `../satellite-that-never-set/SatelliteElevation.lean` proves that the coded value is the
  size of the true elevation (`coded_eq_abs`), so it is right above the horizon and wrong below it (`coded_wrong`). `space-station-from-madrid.csv` in the same folder holds one day of the
  International Space Station from Madrid. The elevations come from [NASA JPL Horizons](https://ssd.jpl.nasa.gov/horizons/): target -125544, site 40.4168 N, 3.7038 W, 0.66 km,
  2026-12-10 00:00 to 24:00 UT every minute, without refraction, retrieved 2026-12-24. Distance and Earth-center angle are computed from its position vectors, with the
  site's geocentric latitude. Above the horizon: 65 of 1441 readings by JPL, 1441 by itur 0.5.1 (also run directly), 65 by the corrected formula, which stays within 0.3 degrees
  of JPL. Use itur's Earth radius, 6371 km; with 6378 km the count is 64. Horizons calls this trajectory "TLE-based": a computed track, not a sighting log.
  Essay ES.21 tests the same formula against GPS receivers.
- **boinor** 0.20.0, `Orbit.frozen` at 1000 km and eccentricity 5e-4: a stray `pi/360` gives 0.247 degrees. The equation in its own docstring gives 29.6.
- **pygasflow** 1.4.1, `shock_angle_from_mach_cone_angle`: the surface Mach number ignores `gamma` (Mach 6, 16.68 degree cone, `gamma` 1.2: 4.24; its inverse function gives 4.78).
- **NASA Glenn, oblique shocks** ([page](https://www.grc.nasa.gov/www/k-12/airplane/oblique.html), read 2026-12-24): the text prints `2 * M^2 * sin^2(s) - 1` where
  `2 * (M^2 * sin^2(s) - 1)` is right. At Mach 2 with a 40 degree shock that gives a turn of 20.6 degrees, not 10.6. The picture on the page was not checked.

## Where the fix goes

As of 2026-12-24 no correction is under review by any of these projects. [`ht`](https://github.com/CalebBell/ht) needs the corrected term; the proof and a formula-free test go with it.
In [TESPy](https://github.com/oemof/tespy) 0.12.4 we compared the crossflow and shell-and-tube formulas with independent solutions and found no error; it does
not include this arrangement. We read the crossflow formulas of [Modelica Buildings](https://github.com/lbl-srg/modelica-buildings) and found no error.

## Use it on another formula

1. What must never happen? Turn it into a test over many inputs.
2. What happens at the extremes, near zero and very large?
3. Can the answer be reached another way that does not use the formula?

A test whose expected value came from the formula itself only catches later changes.

## What this does not cover

Real coolers: uneven air, leaks, changing properties and fan limits are outside the model. Other arrangements in the
package. Where the slip began: the older sources the package cites were not read. This is not design advice.
