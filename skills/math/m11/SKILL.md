---
name: kakeya-3d-guth-maynard-zero-density
description: AI-agnostic harmonic analysis and analytic number theory skill for the Wang-Zahl 3D Kakeya preprint (dim_H(K) = 3 as stated there), the Guth-Maynard 30/13 Riemann zero-density estimate vs Ingham (1940) and Huxley (1971), and reading Lean 4 repository READMEs.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# The 3D Kakeya Preprint of Wang and Zahl and the Guth–Maynard Zero-Density Estimate (Folio M.11)

A plain-text companion to the essay at https://informatico.ai/math/m11/ (`M.11 · 3D Kakeya (arXiv:2502.17655) & Guth–Maynard 30/13 (arXiv:2405.20552)`, `REV 1.1`, redated `2026-11-14`).

## The governing relation
`dim_H(K) = dim_M(K) = 3 for Kakeya K ⊂ ℝ³ (Wang–Zahl preprint) · N(σ, T) ≤ T^(30(1−σ)/13+o(1)) (Guth–Maynard)`

## Rules the essay derives
1. Distinguish Kakeya delta-tube volume estimates in R^3 (arXiv:2502.17655, which states dim_H(K) = dim_M(K) = 3) from cylinder scaling |T| = (pi/4) delta^2 under the stated assumptions.
2. Evaluate zero-density estimates E(sigma) (omitting o(1)): Guth-Maynard (30/13)(1 - sigma) with 30/13 ≈ 2.3077, Huxley (12/5)(1 - sigma) with 12/5 = 2.400, and Ingham 3(1 - sigma)/(2 - sigma), crossing at sigma = 7/10.
3. Before citing a Lean repository, read its README with caveats and date read (anthropics/formal-math read 2026-11-14 lists zeta23 as Alpöge–Furman and not yet Guth–Maynard or Wang–Zahl).

## How it works, in four stages
- Stage 1 (Besicovitch's Needle Set & 3D Kakeya Question): A unit segment may turn inside a planar set of arbitrarily small area, and a set holding every direction can have measure zero, yet the 3D Kakeya conjecture asks whether Hausdorff dimension in ℝ³ must remain 3.
- Stage 2 (Wang–Zahl 2025, arXiv:2502.17655): In a preprint (not yet verified here), Hong Wang and Joshua Zahl give volume estimates for δ-tubes in ℝ³ that avoid convex clustering, deducing Minkowski and Hausdorff dimension 3.
- Stage 3 (Guth–Maynard 2026, arXiv:2405.20552): Large-value estimates for Dirichlet polynomials give the zero-density estimate N(σ, T) ≤ T^(30(1−σ)/13+o(1)), below Huxley's 12/5 = 2.40 and Ingham's 1940 estimate 3(1−σ)/(2−σ) for σ > 7/10.
- Stage 4 (Short-Interval Primes & Repository Caveat): Guth and Maynard deduce prime estimates in short intervals of length x^(17/30+o(1)). Neither work appears in the anthropics/formal-math README read on 2026-11-14.

## Reference values stated in the essay
- **3D Kakeya Tube Scaling & Preprint Statement**: `δ = 0.020: ⌊1/δ²⌋ = 2,500 dirs · 2D slab πδ = 0.0628 · dim_H = 3 (preprint)`
- **Zero-Density Exponents c(σ)(1−σ) (o(1) omitted)**: `σ = 0.75: GM 0.5769 · Ingham 0.6000 · Huxley 0.6000 (GM < Ingham)`
- **Short-Interval Prime Asymptotics (Fixed Text)**: `Fixed Text · length x^(17/30+o(1)), 17/30 ≈ 0.5667 (Guth–Maynard abstract)`
- **Lean 4 Repository Status (Fixed Text)**: `Fixed Text · Not listed in anthropics/formal-math README (read 2026-11-14)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/math/m11/verify_m11_kakeya_zero_density.py
python skills/math/m11/verify_m11_kakeya_zero_density.py --planted-defect
```

## Primary source
- https://doi.org/10.4007/annals.2015.182.1.9 (Scite report: https://scite.ai/reports/10.4007/annals.2015.182.1.9)
- What the essay compares against: dim_H(K) = 3 (preprint; refereed proof 2026; not verified here) · zero-density estimate 30/13 ≈ 2.3077 < 12/5 = 2.400 · short intervals x^(17/30+o(1))

## Recent research context
- **Wang–Zahl on the 3D Kakeya Conjecture & Guth–Maynard on Zero Density**: A preprint by Hong Wang and Joshua Zahl (arXiv:2502.17655) gives volume estimates for Kakeya sets in ℝ³, and Larry Guth and James Maynard (Annals of Mathematics, DOI 10.4007/annals.2026.203.2.6) lower the uniform zero-density exponent from Huxley's 12/5 (DOI 10.1007/BF01418933) to 30/13, which falls below Ingham's 1940 bound (DOI 10.1093/qmath/os-11.1.201) only for σ above 7/10.
