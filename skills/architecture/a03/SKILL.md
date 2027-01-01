---
name: double-skin-facade-buoyancy
description: Explanatory building-physics reference (not a facade design method) for double-skin curtain-wall buoyancy stack draft, EN ISO 52022-3 g_tot concepts, and acoustic intake dampers.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Double-Skin Facade Buoyancy Stack Ventilation, Cavity Plumes, and 1:5 Acoustic Damper Louvers (Folio A.03)

A plain-text companion to the essay at https://informatico.ai/architecture/a03/ (`A.03 · Facade Thermodynamics`, `REV 1.3`, redated `2026-11-14`).

## The governing relation
`Δp_stack = ρ_0 g H (ΔT / T_ext) · g_tot = 0.11 (assumed)`

## Rules the essay derives
1. Explanatory, untested model only, not a facade design method: none of these numbers may be used on a real building.
2. Under stated assumptions, the solar-chimney playground estimates open-vent rise Delta T_open = 11.2 * (I_sol / 650) K (about 1.65x stagnant if shut), while hydrostatic stack draft delta_p_stack = rho_0 * g * H * (T_cav - T_ext) / T_ext (rho_0 = 1.2 kg/m^3, T_ext about 303 K, zeta_tot about 9.3, A about 0.047 m^2/m) estimates speed v = sqrt(2 * delta_p_stack / (zeta_tot * rho_0)) and m_dot = rho_0 * A * v = A * sqrt(2 * rho_0 * delta_p_stack / zeta_tot), dropping to 0 when Delta T = 0.
3. Estimate g_tot via EN ISO 52022-3 (illustrative target g_tot <= 0.15 above about 500 W/m^2, not a code rule). In the browser lab, g_tot = 0.11 and 285 EML stay fixed text while 24.21 ACH rescales with v / v_ref.
4. Under stated assumptions, cavity depth D >= 500 mm is an untested maintenance estimate (not a code rule), alongside dry-air Closed Cavity Facade (CCF) modules.

## How it works, in four stages
- Stage 1 (Solar Shortwave Absorption): Assumed irradiance I_sol = 650 W/m² warms the blind in a 600 mm cavity under ΔT_open = 11.2 K · (I_sol / 650 W/m²) (11.2 K open; about 1.65× if shut).
- Stage 2 (Hydrostatic Buoyancy Pressure Drive): Under stated assumptions, Δp_stack = ρ_0 g H (ΔT / T_ext) estimates 3.92 Pa for H = 9.0 m, ΔT = 11.2 K, ρ_0 = 1.2 kg/m³, and T_ext = 303 K (about 30 °C).
- Stage 3 (Bernoulli Discharge & Damper Loss Balance): Under stated assumptions, Δp = ζ_tot ρ v² / 2 at ζ_tot = 9.3 estimates v = 0.84 m/s (0.8378 m/s), or 142 m³/h·m across about 0.047 m²/m.
- Stage 4 (1:5 Acoustic Baffle Sill Node A-12): Proposed mineral-wool damper with untested estimates R_w = 46 dB and C_d = 0.62.

## Reference values stated in the essay
- **Buoyancy Stack Draft (Δp, Model)**: `3.92 Pa`
- **Induced Cavity Velocity (Model)**: `0.84 m/s (142 m³/h·m)`
- **Total Solar Factor (g_tot, Fixed Text)**: `0.11 (assumed; EN ISO 52022-3 method)`
- **Rescaled ACH & Fixed Daylight (Illustrative)**: `24.21 ACH · 285 EML (illustrative)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/architecture/a03/verify_a03_stack_buoyancy.py
python skills/architecture/a03/verify_a03_stack_buoyancy.py --planted-defect
```

## Primary source
- https://doi.org/10.1016/j.enbuild.2006.03.013 (Scite report: https://scite.ai/reports/10.1016/j.enbuild.2006.03.013)
- What the essay compares against: Model values: Δp = 3.92 Pa (ρ_0 = 1.2 kg/m³, H = 9.0 m, ΔT = 11.2 K, T_ext = 303 K) · g_tot = 0.11 fixed text

## Recent research context
- **Double-Skin Curtain Wall Buoyancy: An Explanatory Stack-Draft Model Beside Daylight Metrics**: Beside Saelens, Roels, and Hens on multiple-skin facades (DOI 10.1016/j.buildenv.2006.06.024), Nabil and Mardaljevic on Useful Daylight Illuminance (DOI 10.1016/j.enbuild.2006.03.013), and Brown et al. on daytime indoor light (DOI 10.1371/journal.pbio.3001571), this folio models a 9.0 m cavity with 3.92 Pa stack draft under stated assumptions. Its ACH and daylight figures are illustrative, and it makes no health claim.
