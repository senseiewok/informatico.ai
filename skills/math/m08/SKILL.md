---
name: riemannian-color-schrodinger-geodesic
description: AI-agnostic colorimetry and differential-geometry skill for Grassmann projections, Cohen-Kappauf metamer projectors, MacAdam ellipses, Weber-Fechner geodesics, and non-Riemannian large-difference limits.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Riemannian Differential Geometry of Color Perception: Helmholtz–Schrödinger Geodesics, MacAdam Metric Tensors & Grassmann Spectral Hilbert Projections (Folio M.08)

A plain-text companion to the essay at https://informatico.ai/math/m08/ (`M.08 · Riemannian Color Manifold & Metamer Nullspace · CIE`, `REV 1.1`, redated `2026-11-14`).

## The governing relation
`Π_T: L²([380,780]) → ℝ³ · ds² = ∑ g_ij(x) dx^i dx^j (x ∈ ℝ³₊) · ẍ^k + Γ^k_ij ẋ^i ẋ^j = 0`

## Rules the essay derives
1. Map reflectance rho(lambda) in (0, 1] to x_k = sum_n S_norm(lambda_n, T) rho(lambda_n) c_bar_k(lambda_n) Delta_lambda in R^3_+ on the 81-band 380-780 nm grid, keeping linear codomain R^3 distinct from R^3_+.
2. Use Planck-weighted P_{A_T} = A_T (A_T^T A_T)^{-1} A_T^T (adapting Cohen & Kappauf 1982) to split 81-band reflectances into a rank-3 fundamental and 78D metameric black.
3. Under the stated assumptions (c_k = 0 offsets, equal fraction omega = 0.017 vs. Stiles 1946 unequal weights, simulated Gaussian cones) in ds^2 = sum a_k (dx^k / x^k)^2, note the Bujack et al. (2022) large-interval scale caveat (not yet unified in one metric).

## How it works, in four stages
- Stage 1 (Grassmann Projection Π_T: L² → ℝ³): Positive reflectance ρ(λ) ∈ (0, 1] maps to cone signals x_k = ∫ S(λ, T_illum) ρ(λ) c̄_k(λ) dλ in ℝ³₊ (Grassmann 1853).
- Stage 2 (Reflectance Projector): Planck-weighted P_{A_T} = A_T (A_Tᵀ A_T)⁻¹ A_Tᵀ splits 81-band reflectances into a rank-3 fundamental and 78D metameric black (adapting Cohen & Kappauf 1982).
- Stage 3 (Weber–Fechner Model Metric): Setting self-light offsets c_k = 0 (Helmholtz 1891–1892) with equal model fraction ω = 0.017 (a_k = 1/ω²) gives ds² = ∑ a_k (dx^k / x^k)².
- Stage 4 (Log-Geodesics & Scale Caveat): Under the stated assumptions, x^k(t) = x^k(0)^(1−t) x^k(1)^t (+9.40° at t = 0.50); Bujack et al. (2022) show diminishing returns across large intervals (not yet unified in one metric).

## Reference values stated in the essay
- **Geodesic Arc Length (model)**: `Δs_geo(0.50) = 42.80 (full = 85.60, model)`
- **Chord vs. Geodesic Hue Shift (model)**: `+9.40° at t = 0.50 (flat chord vs. log-arc)`
- **Illuminant Metamer Drift (model)**: `Δs_met(6500 K) = 0.00 (6500 K match, model)`
- **Model Geometry**: `c_k = 0 Weber–Fechner metric (flat log-cone model)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/math/m08/verify_m08_riemannian_color_geodesic.py
python skills/math/m08/verify_m08_riemannian_color_geodesic.py --planted-defect
```

## Primary source
- https://doi.org/10.1002/andp.19203682202 (Scite report: https://scite.ai/reports/10.1002/andp.19203682202)
- What the essay compares against: dim ker(Π_T) = ∞ (78 on 81 bands) · Δs_geo(0.50) = 42.80, +9.40°, Δs_met(3000 K) = 0.83

## Recent research context
- **Schrödinger's 1920 Color Metric, Cohen–Kappauf Metamers & Non-Riemannian Limits**: Links Grassmann's 1853 laws (DOI 10.1002/andp.18531650505) and Cohen & Kappauf's projector (DOI 10.2307/1422186) with Schrödinger–Stiles line elements (DOI 10.1002/andp.19203682202; DOI 10.1088/0959-5309/58/1/305), MacAdam ellipses (DOI 10.1364/JOSA.32.000247), and Bujack et al. (2022, DOI 10.1073/pnas.2119753119). Values shown are model outputs under stated constants.
