---
name: reciprocal-timber-nexorade
description: AI-agnostic teaching skill for reciprocal timber frame (nexorade) lap-moment statics and moment-scaled surrogate readouts. Explanation only, not a structural design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Reciprocal Timber Gridshells (Nexorades), Eccentric Lap Moments, and 1:5 Shear-Block Joinery (Folio A.02)

A plain-text companion to the essay at https://informatico.ai/architecture/a02/ (`A.02 · Reciprocal Timber Gridshells · Teaching Model`, `REV 1.3`, redated `2026-11-14`).

## The governing relation
`M_lap = V_lap a (1 − λ) (a = λL, L = 1.493 m assumed) · τ_d ≤ k_v f_{v,d}`

## Rules the essay derives
1. Scope: this skill is an explanation of a teaching model, not a structural design method, and none of its numbers may be used on a real structure.
2. Pin-contact lap moment: under assumed beam length L = 1.493 m and engagement ratio lambda_lap = a / L in [0.15, 0.45], compute M_lap = V_lap * (L * lambda_lap) * (1 - lambda_lap) (5.15 kN·m at V_lap = 18.4 kN, lambda_lap = 0.25; 1.52 to 11.82 kN·m across the slider grid).
3. Moment-scaled browser surrogates (not EN 1995-1-1 checks): solvers.mjs computes util = 0.64 * (V_lap / 18.4) * (lambda_lap * (1 - lambda_lap) / 0.1875), compares the displayed 3-decimal value Number(util.toFixed(3)) <= 1.0 (unrounded 1.0 at V_lap = 28.75 kN for lambda_lap = 0.25, so 28.8 kN reads 1.002 > 1.000 and (0.43, 22.0 kN) reads 1.000 <= 1.000), and scales SF = 3.74 * (0.64 / max(0.1, util)).

## How it works, in four stages
- Stage 1 (4-Valence Reciprocal Fan): Four assumed GL28h larch members interlock in a pinwheel loop so only two members meet at any lap.
- Stage 2 (Assumed Lap Step): An assumed vertical offset e_z = 85 mm at each lap tilts every stacked bar to illustrate dome rise (not solved by the sliders).
- Stage 3 (Lap Bending Formula): Under assumed L = 1.493 m, V_lap = 18.4 kN, and λ = 0.25 (a = 0.373 m), M_lap = V_lap a (1 − λ) = 5.15 kN·m; the 0.640 surrogate scales with M_lap, not Eurocode 5 notch shear.
- Stage 4 (1:5 Shear-Block Concept Sketch): Untested node concept with beech dowels and gaskets; no number here may size a real timber joint.

## Reference values stated in the essay
- **Joint Shear Force (V_lap)**: `18.4 kN`
- **Induced Bending Moment (Model)**: `5.15 kN·m`
- **Lap-Moment Surrogate (Illustrative)**: `0.640 ≤ 1.000 (illustrative)`
- **Surrogate Buckling Ratio (Illustrative)**: `SF = 3.74 (illustrative)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1016/j.jobe.2019.100867 (Scite report: https://scite.ai/reports/10.1016/j.jobe.2019.100867)
- What the essay compares against: Model & illustrative values: M_lap = 5.15 kN·m (L = 1.493 m assumed, λ = 0.25) · surrogates 0.640 and SF 3.74 illustrative

## Recent research context
- **Reciprocal Timber Gridshells: Short Members, Mutual Support, and the Bending at Every Notch**: Drawing on Popovic Larsen (2007, DOI 10.4324/9780080556000), Douthe & Baverel (2009, DOI 10.1016/j.compstruc.2009.06.011), and Asefi & Bahremandi-Tolou (2019, DOI 10.1016/j.jobe.2019.100867), this teaching model evaluates M_lap = 5.15 kN·m under stated assumptions; no figure belongs on a real structure.
