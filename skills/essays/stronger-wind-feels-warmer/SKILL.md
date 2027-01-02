---
name: essay-es26-stronger-wind-feels-warmer
description: Steady-state two-resistance cylindrical cheek wind-chill balance, Siple & Passel (1945) parabolic reversal past 25 m/s and calm inversion, 2001 NWS regression boundary traps, 2026 NOAA GHCNh station checks, and Lean 4 bounds for Informatico.ai ES.26.
license: MIT
---

# Informatico.ai ES.26 — The Formula Where Stronger Wind Feels Warmer

Companion skill for `/essays/stronger-wind-feels-warmer/` (`ES.26`).

## Governing Equation (Two-Resistance Cheek Cylinder Balance)

For dry air at temperature $T_a$ (°C) and 10-meter wind speed $v_{10}$ (m/s), walking into the wind at $v_{\text{walk}} = 1.34\ \text{m/s}$ produces face-level airspeed $v_{\text{face}} = 1.34 + \frac{2}{3} v_{10}$. With cheek cylinder diameter $D = 0.18\ \text{m}$, cheek angle $\theta = 50^\circ$, internal tissue resistance $R_t = 0.091\ \text{m}^2\cdot\text{K/W}$, and core temperature $T_{\text{core}} = 38\ ^\circ\text{C}$ (Osczevski & Bluestein 2005, `DOI 10.1175/BAMS-86-10-1453`):

$$h_c = 1.14 \frac{k_{\text{air}}}{D}\,\operatorname{Re}^{0.5}\Pr^{0.4}\left[1 - \left(\frac{50}{90}\right)^3\right], \qquad R_{\text{ext}}(v) = \frac{1}{h_c + h_r}$$

$$T_{\text{core}} - T_{\text{eq}} = \frac{R_t + R_0(T_{\text{eq}})}{R_t + R_{\text{ext}}(v)}\,(T_{\text{core}} - T_a)$$

where $R_0(T_{\text{eq}})$ is the walking-speed ($v_{10} = 0$) external film resistance evaluated at the candidate equivalent temperature $T_{\text{eq}}$ (the fixed point solved by bisection). In the $R_{\text{ext}} \to 0$ limit, skin temperature cannot fall below $T_a$ and the equivalent temperature at $-20\ ^\circ\text{C}$ stays bounded above a finite floor of $-55.58\ ^\circ\text{C}$. Our closed-form solver uses ambient-air linearized radiation $h_r$ ($\varepsilon = 0.98$) rather than Osczevski & Bluestein's colder clear-night sky; over $T \in [-30, 0]\ ^\circ\text{C}$ and $V \in [10, 60]\ \text{km/h}$ the two agree to $1.10\ ^\circ\text{C}$ mean absolute difference (max $2.12\ ^\circ\text{C}$).

## What Fails in Siple & Passel (1945)

Completing the square in $u = \sqrt{v}$ shows:

$$K_{\text{SP}}(v) = 10\sqrt{v} + 10.45 - v = 35.45 - (\sqrt{v} - 5)^2$$

1. **Parabolic turnaround past $25\ \text{m/s}$ ($90\ \text{km/h}$):** At $-20\ ^\circ\text{C}$, the legacy equivalent temperature bottoms out at $-52.27\ ^\circ\text{C}$ at $25\ \text{m/s}$, rises to $-49.86\ ^\circ\text{C}$ at $36\ \text{m/s}$, matches the $9\ \text{m/s}$ reading ($-42.65\ ^\circ\text{C}$) at $49\ \text{m/s}$, and returns to $+7.86\ ^\circ\text{C}$ at $100\ \text{m/s}$.
2. **Calm-air inversion:** Below the $4\ \text{mph}$ ($1.79\ \text{m/s}$) reference, $K_{\text{SP}}(v) < 22.03$, yielding $+7.86\ ^\circ\text{C}$ in $-20\ ^\circ\text{C}$ still air and $-3.99\ ^\circ\text{C}$ in $-45.0\ ^\circ\text{C}$ calm air at Fairbanks.
3. **NWS 2001 regression edge traps:** Without clamping below $4.8\ \text{km/h}$, `13.12 + 0.6215*T - 11.37*V^0.16 + 0.3965*T*V^0.16` crosses above $T$ below $1.22\text{–}2.45\ \text{km/h}$; clamping introduces a temperature-dependent step cliff at $4.8\ \text{km/h}$ ($4.12\ ^\circ\text{C}$ at $-20\ ^\circ\text{C}$); its wind slope flips above $28.68\ ^\circ\text{C}$.

## Files and Offline Verification

- `verify_essay_wind_chill.py` — Offline stdlib checker; run `python verify_essay_wind_chill.py` (exits 0 with `"status": "PASS"`) and `python verify_essay_wind_chill.py --planted-defect` (exits 1 when swapping in Siple & Passel).
- `WindChillBounds.lean` — Zero-import Lean 4.37.1 file with 13 theorems (completed square, peak at 25 m/s, reversal above 25 m/s, symmetry, SI velocity dimension mismatch, and two-resistance calm identity, ceiling, monotonicity, and finite tissue floor), zero `sorry`, no custom axioms.
- `noaa_wind_2026.csv` — Nine quality-code-1 2026 winter hourly readings from NOAA GHCNh (`DOI 10.25921/jp3d-3v19`) across Mount Washington, Fairbanks, Utqiagvik, and Fargo.

## Boundary

Research and physics education only; not for medical cold-exposure guidance, frostbite prediction, or workplace safety limits.
