---
name: essay-es25-humid-air-cools-wet-cloth
description: Adiabatic-saturation wet-bulb enthalpy balance (liquid and ice branches), Stull (2011) non-monotonicity and altitude errors, NBS 1968 psychrometer verification, and Lean 4 bounds for Informatico.ai ES.25.
license: MIT
---

# Informatico.ai ES.25 — The Formula Where Humid Air Cools a Wet Cloth

Companion skill for `/essays/humid-air-cools-wet-cloth/` (`ES.25`).

## Governing Equation (Adiabatic-Saturation Enthalpy Balance)

For air at dry-bulb temperature $T$ (°C), relative humidity $RH \in [0, 100]\%$, and station pressure $P$ (hPa):

$$w = 0.621945 \frac{e}{P - e}, \qquad e = \frac{RH}{100}\,e_s(T)$$

$$(1.006 + 1.86\,w)(T - T_w) = \bigl[2501.0 + (1.86 - 4.186)\,T_w\bigr]\bigl(w_s(T_w, P) - w\bigr)$$

using Hyland–Wexler / ASHRAE saturation vapor pressure $e_s(T)$ over liquid water (supercooled liquid below $0\ ^\circ\text{C}$). For a frozen ice-coated wick below $0\ ^\circ\text{C}$, replace $e_{s,w}$ with $e_{s,i}$ and latent heat with sublimation enthalpy $2834.0 + (1.86 - 2.11)\,T_w\ \text{kJ/kg}$.

## What Fails in Stull (2011)

Stull's gene-expression formula (`DOI 10.1175/JAMC-D-11-0143.1`) includes $\arctan(T + RH)$, adding degrees Celsius to dimensionless percent humidity:

1. **Non-monotonic in humidity ($\partial T_w / \partial RH < 0$):** At $T = -10\ ^\circ\text{C}$, raising $RH$ from $14\%$ to $46\%$ drops Stull's $T_w$ from $-11.01\ ^\circ\text{C}$ to $-12.11\ ^\circ\text{C}$ while the enthalpy balance rises from $-12.90\ ^\circ\text{C}$ to $-11.80\ ^\circ\text{C}$.
2. **Exceeds air temperature ($T_w > T$):** Exceeds $T$ at $T = -20\ ^\circ\text{C}, RH = 5\%$ ($+2.41\ ^\circ\text{C}$, inside Stull's cold-dry caveat zone), at $T = 44\text{–}50\ ^\circ\text{C}, RH = 99\%$, and at $RH = 100\%$ for $T \ge 19\ ^\circ\text{C}$.
3. **Omits station pressure:** Fixed to $1013.25\ \text{hPa}$, overpredicting dry high-elevation $T_w$ (e.g., $+1.25\ ^\circ\text{C}$ at Mexico City $774.3\ \text{hPa}$ and $+1.44\ ^\circ\text{C}$ at Toluca $738.5\ \text{hPa}$ at $25\ ^\circ\text{C}, 30\%\ RH$).

## Files and Offline Verification

- `verify_essay_wet_bulb.py` — Offline stdlib checker; run `python verify_essay_wet_bulb.py` (must exit 0 with `"status": "PASS"`) and `python verify_essay_wet_bulb.py --planted-defect` (must exit 1 when swapping in Stull's formula).
- `WetBulbBounds.lean` — Zero-import Lean 4.37.1 proof of 12 theorems (cooling ceiling, dew-point floor, saturation uniqueness, humidity monotonicity, pressure cooling, SI dimension mismatch of `T + RH`), zero `sorry`, no custom axioms.
- `nbs_psychrometer_1968.csv` — All 16 Water–Air laboratory runs from Greenspan & Wexler (1968, `DOI 10.6028/jres.072c.004`, Table 1).
- `noaa_stations_2026.csv` — Six 2026 hourly observations from NOAA GHCNh (`DOI 10.25921/jp3d-3v19`), noting `Measurement_Code = D` for NOAA's derived wet-bulb column.

## Boundary

Research and physics education only; not for clinical heat-stress guidance, occupational exposure limits, or HVAC design.
