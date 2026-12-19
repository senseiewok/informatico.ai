---
name: sphere-packing-cohn-elkies
description: AI-agnostic harmonic analysis and lattice geometry skill for Cohn-Elkies Fourier linear programming bounds, Laguerre-Gaussian radial eigenfunctions, E8 and Leech lattice kissing counts, and open packing gaps.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Sphere Packing in Dimensions 3, 4, 8 & 24: Cohn–Elkies Bounds, Modular Functions & Open Gaps (Folio M.14)

A plain-text companion to the essay at https://informatico.ai/math/m14/ (`M.14 · Sphere Packing, Cohn–Elkies LP & Open Gaps · REV 1.0`, `REV 1.0`, redated `2026-11-21`).

## The governing relation
`Δ_d ≤ Vol(B_d(r_cut/2)) · f(0)/f̂(0) · f(x) ≤ 0 (|x| ≥ r_cut) · f̂(t) ≥ 0 · Δ_8 = π⁴/384 · Δ_24 = π¹²/12!`

## Rules the essay derives
1. Fix the Fourier normalization f_hat(t) = integral f(x) exp(-2*pi*i x.t) dx so the radial eigenfunctions L_k^(d/2 - 1)(2*pi*|x|^2) exp(-pi*|x|^2) carry eigenvalue (-1)^k.
2. Check primal non-positivity f(x) <= 0 for |x| >= r_cut algebraically in exact rational arithmetic by checking that every coefficient of the shifted polynomial P(u_cut + w) is <= 0.
3. Distinguish settled kissing numbers from open packing densities: Musin (2008) settled tau_4 = 24 in dimension 4, while optimal sphere packing density Delta_4 >= pi^2/16 remains open.
4. Report asymptotic lower-bound preprints (Campos et al. arXiv:2312.10026; Klartag arXiv:2504.05042) as preprints (no journal reference on their arXiv pages when checked), separate from fixed-dimension finite checks.
5. An admissible function bounds every packing, so its bound can never fall below the density of a known packing (pi^2/16 in d = 4); a computed bound below that means a bug, not a discovery.

## How it works, in four stages
- Stage 1 (Lattice Geometry & Kissing Numbers, d = 2..24): Sphere packing asks what volume fraction non-overlapping equal balls can fill. In d = 2, A_2 fills π/√12 ≈ 0.906900 (6 neighbors); in d = 3, Hales et al. (2017, DOI 10.1017/fmp.2017.1) completed the Flyspeck check of Kepler at π/(3√2) ≈ 0.740480 (12 neighbors). In d = 4, D_4 reaches π²/16 ≈ 0.616850 and Musin (2008, DOI 10.4007/annals.2008.168.1) settled τ_4 = 24, yet packing optimality in d = 4 remains open.
- Stage 2 (Cohn–Elkies Fourier Linear Programming Bound): Cohn and Elkies (2003, DOI 10.4007/annals.2003.157.689) showed that a radial Schwartz function f with f̂(0) > 0, f̂(t) ≥ 0 everywhere and f(x) ≤ 0 for |x| ≥ r_cut gives Δ_d ≤ Vol(B_d(r_cut/2)) · f(0)/f̂(0). Because ψ_k(x) = L_k^(d/2−1)(2π|x|²) exp(−π|x|²) has Fourier eigenvalue (−1)^k, our offline verifier builds f from rational polynomials and checks it algebraically.
- Stage 3 (Dimensions 8 and 24): Viazovska (2017, DOI 10.4007/annals.2017.185.3.7) showed no unit-ball packing in ℝ^8 beats E_8 (τ_8 = 240, Δ_8 = π⁴/384 ≈ 0.253670). Cohn, Kumar, Miller, Radchenko and Viazovska (2017, DOI 10.4007/annals.2017.185.3.8) then showed Leech Λ_24 is densest in ℝ^24 (Δ_24 = π¹²/12! ≈ 0.001930, τ_24 = 196,560). In 2022 the same five authors showed E_8 and Λ_24 minimize energy for all completely monotonic potentials of squared distance (DOI 10.4007/annals.2022.196.3.3).
- Stage 4 (Offline Bounds & Open Gaps): Our unoptimized degree-3 and degree-5 test functions yield valid bounds: 0.346486 and 0.303541 in d = 8, 0.087466 and 0.008955 in d = 24, and 0.700415 and 0.672477 in d = 4 (9.02% above D_4’s π²/16 ≈ 0.616850). No admissible bound can drop below π²/16, which D_4 attains; whether any ℝ^4 packing beats D_4 stays open.

## Reference values stated in the essay
- **Lattice Packing Density (Δ_d)**: `0.253670 (E_8, π^4/384, τ = 240)`
- **Laguerre Cohn–Elkies Upper Bound**: `0.303541 (M = 5, r_cut = 1.6683, model)`
- **Polynomial-to-Lattice Ratio**: `1.1966x (E_8 density, shown optimal: 1.0000x)`
- **Dimension Optimality Status**: `E_8 MATCHED BY VIAZOVSKA LP LIMIT (d = 8)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/math/m14/verify_m14_sphere_packing.py
python skills/math/m14/verify_m14_sphere_packing.py --planted-defect
```

## Primary source
- https://doi.org/10.4007/annals.2003.157.689 (Scite report: https://scite.ai/reports/10.4007/annals.2003.157.689)
- What the essay compares against: Offline model values: Δ_8(E_8) = 0.253670 (τ_8 = 240; deg-5 LP 0.303541) · Δ_24(Λ_24) = 0.001930 (τ_24 = 196,560; deg-5 LP 0.008955) · d=4 open gap (0.616850 vs 0.672477)

## Recent research context
- **Cohn–Elkies Fourier Bounds, Viazovska Modular Forms & The Open Dimension-4 Gap**: E_8 and the Leech lattice have been shown to be the densest sphere packings in dimensions 8 and 24 (DOI 10.4007/annals.2017.185.3.7, DOI 10.4007/annals.2017.185.3.8), while dimension 4 remains open. This folio computes Cohn–Elkies bounds (DOI 10.4007/annals.2003.157.689) in exact arithmetic; in dimension 4 its degree-5 bound sits 9.02% above the D_4 lattice.
