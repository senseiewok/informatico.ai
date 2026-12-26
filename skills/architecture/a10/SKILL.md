---
name: kinetic-origami-miura-facade
description: Explanatory companion for Miura-ori rigid origami kinematics, Kawasaki flat-foldability, Schenk-Guest negative Poisson ratio (nu_xy = -tan^2(phi)), and illustrative solar shading; explanation only, not a facade or structural design method.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Kinetic Origami & Miura-Ori Deployable Biomimetic Facades: Isometric Crease Kinematics, Auxetic Poisson Ratio Inversion & Solar Mashrabiya Envelopes (Folio A.10)

A plain-text companion to the essay at https://informatico.ai/architecture/a10/ (`A.10 · Kinetic Origami & Auxetic Mashrabiya Facades · Teaching Model`, `REV 1.1`, redated `2026-11-14`).

## The governing relation
`tan(γ_2/2) = cos α · tan(γ_1/2) · ν_xy = −tan² φ < 0 · Kawasaki ∑ α_{2i} = π · CSI 10 71 13`

## Rules the essay derives
1. This folio is an explanation, not a facade or structural design method; none of its assumed model numbers (about alpha = 64 deg, theta = 36 deg, nu_xy = -0.26, SHGC = 0.19) may be used on a real building or structure.
2. Check Kawasaki's flat-foldability condition sum(alpha_even) = sum(alpha_odd) = pi and Maekawa's mountain-valley parity |M - V| = 2 at each interior degree-4 vertex in an ideal zero-thickness sheet (Hull 2020, DOI 10.1017/9781108778633).
3. Under stated assumptions, evaluate tan(gamma_2 / 2) = cos(alpha) * tan(theta / 2), cos(phi) = sin(alpha) * cos(gamma_2 / 2), nu_xy = -tan^2(phi), and estimated SHGC = 0.60 * (1 - 0.845 * cos(theta)) (0.19 or -68.4% at 36 deg), noting Schenk & Guest (2013, DOI 10.1073/pnas.1217998110) use a distinct parametrization and this untested caveat leaves daylight and cooling not verified.

## How it works, in four stages
- Stage 1 (Kawasaki & Maekawa Flat-Foldable Vertex, Continuing M.05): Four rigid zero-thickness facets meet at a degree-4 vertex obeying Kawasaki alternating-angle sums (π) and Maekawa parity (|M − V| = 2; Hull 2020, DOI 10.1017/9781108778633), leaving 1 DOF in the ideal sheet (Miura 1985).
- Stage 2 (Spherical Vertex Dihedral Coupling): Under stated assumptions (γ_1 = θ), tan(γ_2/2) = cos α · tan(θ/2) estimates γ_2 about 16.2° at θ = 36.0°, α = 64.0° (4.4° at 10.0°, 40.4° at 80.0°); thick panels require offset hinges (Tachi 2011, DOI 10.1201/b10971-24).
- Stage 3 (Simplified Auxetic Poisson Ratio, cf. Schenk & Guest 2013, DOI 10.1073/pnas.1217998110): Schenk & Guest use a different fold angle, the tilt of each facet, which is half the fold angle on this page's slider. This folio estimates cos φ = sin α · cos(γ_2/2) (φ about 27.2°) and ν_xy = −tan² φ, about −0.26 at default settings. That value is for stretching the sheet along one of its two in-plane directions; stretching it along the other gives the reciprocal, about −3.80.
- Stage 4 (Illustrative Solar Shading Rule, Continuing A.03/A.04): Assuming SHGC_glass = 0.60 and η_shade = 0.845, SHGC = 0.60 · (1 − 0.845 cos θ) estimates 0.19 (−68.4%) at 36.0° (0.10 at 10.0°, 0.51 at 80.0°); published simulations (Meloni et al. 2023, DOI 10.1016/j.scs.2023.104740; Kahramanoğlu & Çakıcı Alp 2023, DOI 10.1016/j.jobe.2023.106241) motivate this untested caveat, and cooling or daylight is not yet computed.

## Reference values stated in the essay
- **In-Plane Poisson Ratio (ν_xy)**: `−0.26 (Model, −tan² φ)`
- **Effective Facade SHGC (Model)**: `0.19 (Model, −68.4% vs Bare Glazing)`
- **Coupled Dihedral Angle (γ_2)**: `16.2° (Model, γ_1 = θ)`
- **Kinematic Model Note (Fixed Text)**: `1 DOF IN IDEAL RIGID SHEET (FIXED TEXT)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1073/pnas.1217998110 (Scite report: https://scite.ai/reports/10.1073/pnas.1217998110)
- What the essay compares against: Model values: α = 64.0° · θ = 36.0° ⇒ ν_xy = −0.26 · γ_2 = 16.2° · SHGC = 0.19 (assumed SHGC_glass = 0.60, η_shade = 0.845)

## Recent research context
- **Miura-Ori Spherical Vertex Kinematics & Negative Poisson Ratios in an Explanatory Solar-Screen Model**: Schenk & Guest (2013, DOI 10.1073/pnas.1217998110) showed that a Miura-folded sheet has a negative in-plane Poisson ratio. Continuing Folios A.04, A.03, and M.05, this untested parameterization estimates about ν_xy = −0.26, γ_2 = 16.2°, and assumed SHGC = 0.19 at θ = 36.0°, α = 64.0°; model values only, not verified for real structures.
