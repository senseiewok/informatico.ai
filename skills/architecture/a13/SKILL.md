---
name: isler-thin-shell-buckling
description: Explanatory companion for idealized thin spherical-cap membrane stress, Zoelly (1915) classical elastic buckling, and an illustrative imperfection knockdown curve. An explanation, not a design method; no number here may be used on a real structure.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Heinz Isler's Funicular Thin-Shell Domes: Inverted-Hanging Form-Finding, Zoelly Buckling & Imperfection Knockdowns (Folio A.13)

A plain-text companion to the essay at https://informatico.ai/architecture/a13/ (`A.13 · Heinz Isler Funicular Thin-Shell Domes & Imperfection Knockdowns · REV 1.0`, `REV 1.0`, redated `2026-11-20`).

## The governing relation
`R = (L² + 4f²)/(8f) · σ_mem = q R / (2t) · p_cr^cl = 2E / √(3(1−ν²)) · (t/R)² · p_cr^act = γ_kd · p_cr^cl`

## Rules the essay derives
1. This is an explanation of thin-shell buckling mechanics, not a design method; none of its numbers may be used on a real structure.
2. Compute spherical-cap radius R = (L^2 + 4 * f^2) / (8 * f) and uniform-projection crown stress sigma_mem = (q * R) / (2 * t) with g = 9.80665 m/s^2, noting omitted rim slope sec(phi_0).
3. Pair plan-projected stress with Zoelly (1915) closed-sphere classical pressure p_cr^cl = (2 * E / sqrt(3 * (1 - nu^2))) * (t / R)^2 and verify quadratic (t/R)^2 scaling when thickness doubles.
4. Evaluate the assumed illustrative knockdown curve gamma_kd(R/t) = 0.14 + 0.32 * exp(-0.1 * sqrt(R / t)) (not a code rule) and check that a 15 mm negative-control cap drops below assumed lambda_b = 3.0.

## How it works, in four stages
- Stage 1 (Inverted-Hanging Cloth & Pneumatic Form-Finding): In his 1959 Madrid lecture to the International Association for Shell Structures (published 1961; surveyed in Tang 2015, DOI 10.1260/0266-3511.30.1.1), Swiss engineer Heinz Isler grouped physical shell form-finding into molded earth hills, inflated membranes, and hanging cloth stiffened and inverted so gravity tension paths become compression paths.
- Stage 2 (Idealized Spherical-Cap Geometry & Uniform-Projection Membrane Stress): As an analytical explanation—distinct from Deitingen Süd's three-point free-edge wing shells—the model assumes a spherical cap of span L = 31.6 m and assumed rise f = 4.2 m (R = 31.82 m, rim half-angle φ_0 = 29.8°). At t = 90.0 mm, assumed density ρ = 2,400 kg/m³, standard gravity g = 9.80665 m/s², and assumed superimposed load 1.20 kN/m², uniform plan-projected load is q = 3.318 kN/m² (omitting rim slope sec φ_0 = 1.152 and edge bending), giving Laplace–Young crown compression σ_mem = q R / (2 t) = 0.587 MPa.
- Stage 3 (Zoelly Classical Elastic Buckling & Mixed-Model Disclosure): Because σ_mem = 0.587 MPa is under 2% of an assumed 35 MPa reference concrete strength, crushing does not govern this idealized model. Pairing plan-projected cap stress with R. Zoelly's 1915 closed-sphere linear-elastic radial-pressure formula at E_c = 30.0 GPa and assumed ν = 0.20 gives p_cr^cl = 282.9 kN/m²—an upper bound omitting creep, cracking (Ramm & Mehlhorn 1991, DOI 10.1016/0141-0296(91)90050-M), asymmetric snow, and edge bending.
- Stage 4 (Illustrative Knockdown Curve & Tier T2 Hypothesis): Hutchinson (1967, DOI 10.1115/1.3607667), Gerasimidis et al. (2018, DOI 10.1115/1.4040455), and Abbasi, Derveni, and Reis (2023, DOI 10.1115/1.4056801) study why inward dimples reduce spherical shell buckling loads below Zoelly's classical value. Evaluating this folio's own assumed empirical-style function γ_kd = 0.14 + 0.32 exp(−0.1 √(R/t)) (not a code rule) at R/t = 353.5 gives γ_kd = 0.189, p_cr^act = 53.4 kN/m², and ratio λ_b = 16.1 against an assumed illustrative floor λ_b = 3.0. Hypothesis (Tier T2 model): inward-dimple elastic snap-through governs model reserve rather than crushing; falsified on a physical shell if creep, cracking, uneven snow, or deeper dimples push collapse below λ_b = 3.0. None of these numbers may be used on a real structure.

## Reference values stated in the essay
- **Membrane Compressive Stress**: `0.587 MPa (Crown, Model Service Load)`
- **Zoelly Classical Buckling Pressure**: `282.9 kN/m² (Idealized Linear Elastic)`
- **Illustrative Knockdown Pressure**: `γ_kd = 0.189 ⇒ p_cr = 53.4 kN/m² (Model)`
- **Model Buckling Ratio (λ_b)**: `16.1 (Model Value · Not a Structural Check)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/architecture/a13/verify_a13_isler_buckling.py
python skills/architecture/a13/verify_a13_isler_buckling.py --planted-defect
```

## Primary source
- https://doi.org/10.1016/0141-0296(91)90050-M (Scite report: https://scite.ai/reports/10.1016/0141-0296(91)90050-M)
- What the essay compares against: Idealized spherical-cap model: L = 31.6 m · f = 4.2 m · R = 31.82 m · t = 90.0 mm · σ_mem = 0.587 MPa · p_cr^cl = 282.9 kN/m² · γ_kd = 0.189 · p_cr^act = 53.4 kN/m² · λ_b = 16.1

## Recent research context
- **Inward Dimples, Imperfection Knockdowns, and Elastic Buckling in Thin Spherical Caps**: Referencing Ramm and Mehlhorn (1991, DOI 10.1016/0141-0296(91)90050-M), Hutchinson (1967, DOI 10.1115/1.3607667), and Abbasi, Derveni, and Reis (2023, DOI 10.1115/1.4056801), this folio evaluates an idealized 90.0 mm spherical cap (R = 31.82 m) where crown stress is 0.587 MPa and an assumed knockdown curve gives λ_b = 16.1. Explanatory model values only, not a design method.
