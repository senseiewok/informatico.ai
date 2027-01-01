---
name: f1-ground-effect-active-aero
description: AI-agnostic fluid-dynamics and motorsport physics skill for Formula 1 ground-effect Venturi aerodynamics, Lamb-Oseen vortex sealing, 2026 Active Aero X/Z-modes, and porpoising Hopf bifurcation stability. Explanation, not a design method; none of its numbers may be used on a real vehicle.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Formula 1 Ground-Effect Venturi Aerodynamics, 2026 Active X/Z-Mode Wings, Outwash Vortex Sealing & Porpoising Limit Cycles (Folio P.07)

A plain-text companion to the essay at https://informatico.ai/physics/p07/ (`P.07 · Formula 1 Ground-Effect & 2026 Active Aero · FIA Art. 3`, `REV 1.1`, redated `2026-12-30`).

## The governing relation
`C_p = 1 − (U/U_∞)² · Γ_v = ∮ u·dl · m z̈ + c_a(z) ż + k_s z = −½ρU²A C_L(z, δ_wing)`

## Rules the essay derives
1. Explanation, not a design method: none of this folio's assumed numbers (-C_L = 3.38, Gamma_v = 4.65 m^2/s, h_crit = 19 mm, or -38% drag) may be used on a real vehicle.
2. Compute underfloor pressure coefficient C_p = 1 - (U_local / U_inf)^2 and Lamb-Oseen azimuthal vortex velocity u_theta(r) = (Gamma_v / (2*pi*r)) * (1 - exp(-r^2 / r_c^2)).
3. Model ground-effect downforce -C_L(h_ride, delta_wing) with peak suction at h_opt ~ 22-26 mm and sharp Stratford boundary-layer stall for h_ride < h_crit = 19 mm.
4. Evaluate aero-elastic heave stability from m * z_ddot + c_a(z) * z_dot + k_s * z = -0.5 * rho * U^2 * A * C_L(z, delta_wing); porpoising limit cycles occur when c_a(z) < 0.

## How it works, in four stages
- Stage 1 (Front-Wing Outwash & Tire Squirt Control): Counter-rotating wingtip and floor-strake vortices deflect turbulent front-tire wake outboard, feeding clean total pressure into the floor.
- Stage 2 (Underfloor Venturi Throat Acceleration, h_ride = 26 mm model): Assumed throat flow of 1.96 U_∞ gives inviscid suction −C_p = 2.84 alongside an illustrative model downforce −C_L = 3.38.
- Stage 3 (2026 Active Aero Corner/Z-Mode vs. Straight/X-Mode): In this illustrative model, flattening front and rear flaps to δ_wing = 6° on straights (Straight Mode, formerly X-Mode) sheds 38% drag and unloads the floor.
- Stage 4 (Stratford Separation & Porpoising Hopf Bifurcation, h_ride < 19 mm model): In this model, choking the throat below 19 mm disrupts vortex sealing and triggers an illustrative ~6 Hz (5–7 Hz) porpoising oscillation.

## Reference values stated in the essay
- **Underfloor Suction Peak (−C_p)**: `2.84 (from U/U_∞ = 1.96 at h_ride = 26 mm, model)`
- **Total Downforce Coefficient (−C_L)**: `3.38 (L/D = 3.92, assumed Corner/Z-Mode reference)`
- **Edge Vortex Circulation (Γ_v)**: `4.65 m²/s (assumed model circulation, not computed)`
- **Aero-Elastic Stability Verdict**: `ATTACHED IN MODEL (h_ride > 19 mm ASSUMED)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1146/annurev.fluid.38.050304.092016 (Scite report: https://scite.ai/reports/10.1146/annurev.fluid.38.050304.092016)
- What the essay compares against: Model reference: −C_p,peak = 2.84 (at U/U_∞ = 1.96) · −C_L = 3.38 · −38% Drag (assumed Straight/X-Mode)

## Recent research context
- **2026 FIA Corner/Straight-Mode Wings, Lamb–Oseen Vortex Sealing & a Model of Ground-Effect Porpoising**: Grounded in Joseph Katz's review of race-car aerodynamics (Annu. Rev. Fluid Mech. 2006, DOI 10.1146/annurev.fluid.38.050304.092016) and Zhang, Toet & Zerihan (2006, DOI 10.1115/1.2110263), this folio models 2022-style underfloor Venturi porpoising as a Hopf bifurcation of ride-height dynamics alongside 2026 FIA Section C movable front and rear wings switching between Corner Mode and Straight Mode (early FIA working terms Z-Mode and X-Mode).
