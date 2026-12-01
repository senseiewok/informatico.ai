---
name: netzero-water-pathogen-plumbing
description: AI-agnostic teaching companion for Kadlec-Knight subsurface wetland kinetics and illustrative indoor UV-C and hot-water recirculation targets. Explanation only, not a plumbing, wetland, or infection-control design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Net-Zero Water & Greywater Constructed Wetlands: Subsurface Darcy Filtration, UV-C Photolysis and Hot-Water Recirculation (Folio A.06)

A plain-text companion to the essay at https://informatico.ai/architecture/a06/ (`A.06 · Hydro-Tectonics · Teaching Model`, `REV 1.2`, redated `2026-11-14`).

## The governing relation
`C_out = C* + (C_in − C*)e^(−kτ) (C* = 3.0 mg/L, k = 1.12 d⁻¹ assumed) · 0.12 H_UV Log UV-C`

## Rules the essay derives
1. Scope caveat (untested, not verified on hardware) — explanatory teaching model only, not a plumbing, wetland, or infection-control design method, and none of its numbers may be used on a real building or water system.
2. Outdoor wetland estimate — under stated assumptions (C_in = 140 mg/L, C* = 3.0 mg/L, k = 1.12 d^-1; Kadlec & Knight 1996 k-C* form vs P-k-C* in Kadlec & Wallace 2008, DOI 10.1201/9781420012514), C_out = 3.0 + 137 * exp(-1.12 * tau) estimates about 6.8 mg/L (95.1% removal) at tau = 3.2 d and meets 85.0% from tau = 2.0 d upward (87.4% vs 84.8% at 1.8 d); Darcy seepage Q = K_s * A_c * S is unmodeled.
3. Separate indoor potable caveat — Readout 3 (60.0 C, v = 0.65 m/s above an illustrative 0.6 m/s floor) is fixed text unchanged by either slider, and ASHRAE Standard 188 sets none of these untested estimates.
4. Single-slope UV-C arithmetic — under stated assumptions, logRed = 5.4 * (H_UV / 45) = 0.12 * H_UV gives 5.40-Log at 45 mJ/cm^2, 3.96-Log at 33 mJ/cm^2 (below 4.00-Log), and 4.08-Log at 34 mJ/cm^2; report log reductions as model estimates rather than measured outcomes.

## How it works, in four stages
- Stage 1 (Subsurface Gravel Bed Context): Greywater flows horizontally beneath a 150 mm dry gravel cap over 0.65 m saturated depth (0.80 m total bed, assumed porosity φ = 0.38 and K_s = 120 m/d; Darcy seepage is not solved by the sliders).
- Stage 2 (Kadlec–Knight k-C* Decay): Under assumed C_in = 140 mg/L, C* = 3.0 mg/L, and k = 1.12 d⁻¹, τ = 3.2 d gives C_out = 6.804 mg/L (6.8 mg/L, 95.1% removal; ≥ 85.0% from τ = 2.0 d upward).
- Stage 3 (Separate Indoor Recirculation Note): Readout 3 shows fixed illustrative text of 60.0 °C and v = 0.65 m/s (above an illustrative 0.6 m/s floor) on an isolated potable loop; neither slider recomputes it.
- Stage 4 (Single-Slope 254 nm UV-C Model): Assuming 0.12 log per mJ/cm², H_UV = 45 mJ/cm² gives 5.40-Log (3.96-Log at 33 mJ/cm² below target; ≥ 4.00-Log from 34 mJ/cm² upward).

## Reference values stated in the essay
- **Wetland BOD_5 Reduction (Model)**: `95.1% (140 → 6.8 mg/L)`
- **UV-C Log Reduction (Model)**: `5.40-Log (45 mJ/cm²)`
- **Potable Loop Target (Fixed Text)**: `60.0 °C · v = 0.65 m/s (fixed text)`
- **Illustrative Model Check**: `AT OR ABOVE ILLUSTRATIVE TARGETS (85% BOD, 4.00-LOG)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1201/9781420012514 (Scite report: https://scite.ai/reports/10.1201/9781420012514)
- What the essay compares against: Model values: 95.1% BOD_5 removal (τ = 3.2 d) · 5.40-Log UV-C (45 mJ/cm²)

## Recent research context
- **Sink-Trap Dispersal Studies Motivate Separating Greywater Reuse from Potable Loops**: Kotay et al. (2017, DOI 10.1128/AEM.03327-16) modeled bacterial dispersion from hand-washing sink traps with a GFP marker organism. This folio contrasts an exterior k-C* greywater wetland calculation with an isolated indoor 45 mJ/cm² UV-C (5.40-Log model) and fixed 60 °C note; none of its numbers sizes a real system.
