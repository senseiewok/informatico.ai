---
name: counter-current-enthalpy-exchanger
description: Explanatory heat- and moisture-transfer reference (not an HVAC, mechanical, or building design method) for balanced counter-current effectiveness-NTU exchangers, membrane Biot series resistance, and an illustrative frost estimate; no number here may be used on real equipment.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Counter-Current Enthalpy Recovery Exchangers: Effectiveness–NTU, Membrane Sorption, and Frost Limits (Folio E.04)

A plain-text companion to the essay at https://informatico.ai/engineering/e04/ (`E.04 · Coupled Heat & Mass Transfer · Teaching Model`, `REV 1.2`, redated `2026-11-14`).

## The governing relation
`ε = NTU / (1 + NTU) · Bi_m = h_m δ_m / D_w · CSI 23 72 23`

## Rules the essay derives
1. Explanatory teaching model only, not an HVAC, mechanical, or building design method (none of its numbers may be used on real equipment): for balanced counter-current flow (C_r = C_min / C_max = 1), compute effectiveness epsilon_cc = NTU / (1 + NTU) and contrast against parallel flow epsilon_par = (1 - exp(-2 * NTU)) / 2.
2. With sorption-partitioned (air-equivalent) membrane diffusivity D_w and two gas-side boundary layers 2 / h_m, evaluate series resistance 1 / U_m = 2 / h_m + delta_m / D_w = (2 + Bi_m) / h_m where Bi_m = h_m * delta_m / D_w.
3. Label T_frost = -3.0 - 9.5 * (epsilon_l / epsilon_l_ref) with epsilon_l_ref = 3.85 / 4.85 as an uncalibrated linear teaching illustration, not a psychrometric frost calculation or code check.

## How it works, in four stages
- Stage 1 (Balanced Counter-Current Flow, C_r = 1.0): At NTU = 7.5, sensible effectiveness reaches ε_s = NTU / (1 + NTU) = 7.5 / 8.5 = 88.2%, whereas balanced parallel flow caps below 50.0%.
- Stage 2 (Membrane Vapor Permeation): Water vapor sorbs into and diffuses across a dense hydrophilic membrane. With air-equivalent diffusivity D_w across δ_m = 25 μm and assumed Bi_m = h_m δ_m / D_w = 0.26, 1/U_m = (2 + Bi_m)/h_m; cross-leakage of other gases depends on the product and is not modeled.
- Stage 3 (Illustrative Frost Threshold): Transferring moisture lowers the exhaust dew point. Using unrounded ε_l,ref = 3.85 / 4.85 ≈ 79.4%, the assumed linear formula T_frost = −3.0 − 9.5 (ε_l / ε_l,ref) °C gives −12.5 °C at defaults (an illustration, not a psychrometric calculation).
- Stage 4 (Laminar Channel Asymptote): Fully developed laminar flow between wide parallel plates at uniform wall temperature gives Nu ≈ 7.54 (Kays & London 1984); the 118 Pa pressure drop at 2.1 m/s is a fixed illustrative figure.

## Reference values stated in the essay
- **Sensible Effectiveness (ε_s, Model)**: `88.2% (NTU = 7.5, model)`
- **Latent Moisture Recovery (ε_l, Model)**: `79.4% (NTU_m = 3.85, model)`
- **Frost-Free Outdoor Limit (Illustrative)**: `−12.5 °C (illustrative linear estimate; −3.0 °C sensible-only)`
- **Model & Scope Boundary (Fixed Text)**: `BALANCED C_r = 1 · TEACHING MODEL (FIXED TEXT)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/engineering/e04/verify_e04_enthalpy_ntu.py
python skills/engineering/e04/verify_e04_enthalpy_ntu.py --planted-defect
```

## Primary source
- https://doi.org/10.1115/1.3644004 (Scite report: https://scite.ai/reports/10.1115/1.3644004)
- What the essay compares against: Model values: ε_s = 7.5/8.5 = 88.2% · ε_l = 3.85/4.85 = 79.4% · T_frost = −12.5 °C

## Recent research context
- **Membrane Enthalpy Cores Transfer Water Vapor Alongside Sensible Heat**: Extending Kays & London's ε-NTU compact exchanger relation (Kays 1960, DOI 10.1115/1.3644004), vapor-permeable membrane cores transfer moisture as well as heat, which experiments report can delay exhaust condensation and frost (Van Vu & Dvořák 2017, DOI 10.1051/epjconf/201714302080). Default model values: ε_s = 88.2%, ε_l = 79.4%, and illustrative frost estimate −12.5 °C (not a design method).
