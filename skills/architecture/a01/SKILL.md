---
name: tectonic-funicular-envelope
description: AI-agnostic teaching skill for parabolic vault thrust statics (middle-third rule |e| <= t/6 as a teaching threshold) and an illustrative 1:5 thermal-break node. Explanation only, not a structural design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Funicular Thrust Surfaces, Maxwell–Cremona Duals, and 1:5 Nodal Tectonics (Folio A.01)

A plain-text companion to the essay at https://informatico.ai/architecture/a01/ (`A.01 · Vaults & Thermal Nodes · Teaching Model`, `REV 1.4`, redated `2026-11-14`).

## The governing relation
`H = qL² / (8f) (q = 24 kN/m, L = 18 m assumed) · |e| ≤ t/6`

## Rules the essay derives
1. Scope: this skill explains a teaching model. It is not a structural design method, and none of its numbers may be used on a real structure.
2. Horizontal thrust: under the stated assumptions q = 24 kN/m and span L = 18.0 m, compute H = q * L^2 / (8 * f), giving 216.0 kN at f = 4.50 m and spanning 388.8 kN (f = 2.50 m) down to 149.5 kN (f = 6.50 m).
3. Middle-third check: in integer millimeters for t = 600 mm (kern limit t/6 = 100 mm), solvers.mjs marks e = 0 mm as centered compression, computes SF = 600 / (2 * |e|_mm) for 0 < |e|_mm <= 100 (9.38 at 32 mm; 3.00 at 100 mm), and flags |e|_mm > 100 as outside the middle third (104 to 160 mm on the slider). Report this as a model estimate, not proof of structural safety.
4. 1:5 springer thermal node: Readout 4 (T_si = 16.4 C > T_dew = 9.3 C at 20 C, 50% RH) is fixed illustrative text, not recomputed by the sliders; ISO 13788 defines f_Rsi = (T_si - T_e) / (T_i - T_e), while the f_Rsi >= 0.70 target is this folio's own convention, not a requirement of the standard.

## How it works, in four stages
- Stage 1 (Dead-Load Catenary): Under uniform line load, a parabolic thrust curve passes along the center line of the vault (e = 0 mm, whole 600 mm joint in compression).
- Stage 2 (Asymmetric Haunch Offset): At assumed thickness t = 600 mm and offset e = 32 mm, the geometric factor is SF = t/(2|e|) = 600/64 = 9.38 (≥ 3.00 inside the 100 mm middle third).
- Stage 3 (Maxwell–Cremona Reciprocal Dual): Under assumed q = 24 kN/m, L = 18.0 m, and f = 4.50 m, horizontal thrust H = qL²/(8f) = 216.0 kN and vertical reaction V = qL/2 = 216.0 kN close the force polygon.
- Stage 4 (1:5 Springer Node Concept): Assumed pad conductivity λ = 0.19 W/(m·K) pairs with a fixed illustrative surface temperature T_si = 16.4 °C above room dew point T_dew = 9.3 °C (20 °C, 50% RH); Readout 4 is fixed text, not solved by the sliders.

## Reference values stated in the essay
- **Horizontal Thrust (H)**: `216.0 kN`
- **Eccentricity vs Middle-Third**: `32 / 100 mm`
- **Middle-Third Check (Model)**: `INSIDE MIDDLE THIRD (SF 9.38)`
- **Thermal Node (Illustrative, Fixed)**: `T_si = 16.4 °C > T_dew = 9.3 °C`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1017/CBO9781107050310 (Scite report: https://scite.ai/reports/10.1017/CBO9781107050310)
- What the essay compares against: Model: middle-third rule |e| ≤ t/6 = 100 mm (geometric factor SF ≥ 3.00)

## Recent research context
- **3D Graphic Statics Extends Maxwell's Reciprocal Force Diagrams Beyond Planar Arches**: Heyman's safe theorem (DOI 10.1017/CBO9781107050310) states that a masonry vault stands when an equilibrium thrust line lies inside the stone, while Akbarzadeh, Van Mele, and Block (2015, DOI 10.1016/j.cad.2015.01.006) extend reciprocal diagrams to funicular polyhedral frames; this folio illustrates the planar formulas only.
