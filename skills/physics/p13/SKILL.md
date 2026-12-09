---
name: neural-weather-surrogate-drift
description: Offline 1.5-layer quasigeostrophic Rossby storm-packet verifier comparing a unitary Cayley spectral core against an independent physical-space DFT+RK4 integrator and a pedagogical autoregressive surrogate with k^2 blur, k^4 hyperdiffusion, secular drift, and energy-only rescaling traps.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Neural Weather Surrogates and Conservation Drift: Fast Autoregressive Storm Rollouts, Spectral Blurring, and Dual Energy–Enstrophy Guards (Folio P.13)

A plain-text companion to the essay at https://informatico.ai/physics/p13/ (`P.13 · Neural Weather Surrogates & Conservation Drift · DOI 10.1126/science.adi2336 · REV 1.0`, `REV 1.0`, redated `2026-12-08`).

## The governing relation
`ω_k = k U_* − β_* k / (k² + k_d²) · E = Σ |q_k|² / (k² + k_d²) · Z = Σ |q_k|² · g_CN(k, Δt) = (1 − i ω_k Δt / 2) / (1 + i ω_k Δt / 2)`

## Rules the essay derives
1. Check both total QG energy E = sum |q_k|^2/(k^2 + k_d^2) and potential enstrophy Z = sum |q_k|^2; reject any surrogate gate that checks global energy without tracking enstrophy.
2. Cross-check unitary spectral rollouts against an independent physical-space RK4 integrator with zero shared solver code within tolerance 1e-6.
3. Keep published 3D global ML weather benchmarks (DOI 10.1126/science.adi2336, DOI 10.1038/s41586-024-07744-y) explicitly separated from idealized 1D QG model values.

## How it works, in four stages
- Stage 1 (SINGLE RESULT · Published Fast Global Surrogates): Traditional numerical weather prediction marches fluid equations across global grids for hours on supercomputers. Trained on historical ERA5 reanalysis (Hersbach et al. 2020, DOI 10.1002/qj.3803), GraphCast (Lam et al. 2023, DOI 10.1126/science.adi2336) generates a 10-day global forecast at 0.25-degree resolution in 6-hour autoregressive steps in under 1 minute on a single TPU and outperforms ECMWF HRES on 90% of 1,380 ERA5 verification targets. Pangu-Weather (Bi et al. 2023, DOI 10.1038/s41586-023-06185-3) uses hierarchical temporal steps to limit compounding rollout error.
- Stage 2 (DERIVED · 1.5-Layer Quasigeostrophic Potential Vorticity Core): To inspect conservation drift cleanly without a black box, we build a pedagogical 1.5-layer quasigeostrophic channel of length scale L_0 = 4.5 × 10⁶ m, westerly jet U_0 = 15.0 m/s, planetary gradient β_phys = 1.6 × 10⁻¹¹ m⁻¹ s⁻¹, and Rossby deformation scale L_d = 1.5 × 10⁶ m (k_d = 3.0). Each potential vorticity mode q_k = −(k² + k_d²) ψ_k obeys ω_k = k U_* − β_* k / (k² + k_d²): planetary modes k = 1..3 retrograde westward (ω_2 = −0.381 rad/day) while storm modes k = 4..8 march eastward (ω_5 = +0.525 rad/day). The unitary Cayley step |g_CN| = 1 holds both total energy E = Σ |q_k|²/(k² + k_d²) and potential enstrophy Z = Σ |q_k|² within 10⁻¹² over 10 days, cross-checked within 10⁻⁹ by an independent 32-point physical-space DFT + RK4 solver.
- Stage 3 (MODEL VALUE & BOUND · Autoregressive Blur, Drift, and the Energy-Only Rescaling Trap): In our hand-parameterized pedagogical surrogate (not fitted to GraphCast weights), each 6-hour step combines mean-squared-error smoothing (−γ_2 k²), biharmonic scale-selective hyperdiffusion (−γ_4 k⁴), low-mode secular drift (+ε_drift), and a small phase bias. At T = 10.0 days (40 steps, β_s = 0.35), total energy drops to E/E_0 = 0.859, potential enstrophy drops to Z/Z_0 = 0.715, fine-scale storm enstrophy (k = 4..8) falls to 0.131, peak amplitude falls to 55.6%, and the storm crest lags by 773 km. Crucially, applying naive global energy rescaling restores E/E_0 = 1.000 yet still leaves enstrophy depleted at Z/Z_0 = 0.833: global energy conservation is necessary, not sufficient, to keep storm peaks sharp.
- Stage 4 (SINGLE RESULT & CONJECTURE · Differentiable Dynamical-Core Hybrids & Open Limits): NeuralGCM (Kochkov et al. 2024, DOI 10.1038/s41586-024-07744-y) pairs a differentiable spectral dynamical core for resolved flow with neural subgrid physics for clouds and radiation, reporting stable multi-decade climate trajectories under prescribed sea surface temperatures. In our 1D QG benchmark, keeping resolved waves inside the unitary dynamical core holds both E/E_0 = 1.000 and Z/Z_0 = 1.000. CONJECTURE / OPEN BOUNDARY: This linear 1D channel excludes 3D nonlinear triad cascades, baroclinic instability, and moist convection; transferring dual invariants into operational multi-decade climate forecasting remains an active research frontier.

## Reference values stated in the essay
- **Surrogate E/E₀ & Z/Z₀ (10 d)**: `E/E₀ = 0.859 · Z/Z₀ = 0.715 (MODEL VALUE)`
- **Energy-Only Trap & NRMSE**: `E-only Z/Z₀ = 0.833 · NRMSE = 0.428`
- **Classical & Hybrid Core**: `Classical & Hybrid: E/E₀ = 1.000 · Z/Z₀ = 1.000`
- **Dual Conservation Guard**: `SURROGATE CONSERVATION DRIFT (HYBRID GUARD NEEDED)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/physics/p13/verify_p13_neural_weather_surrogate.py
python skills/physics/p13/verify_p13_neural_weather_surrogate.py --planted-defect
```

## Primary source
- https://doi.org/10.1126/science.adi2336 (Scite report: https://scite.ai/reports/10.1126/science.adi2336)
- What the essay compares against: Model values (1D linear QG channel, T = 10.0 d, 40 × 6 h steps, β_s = 0.35): Classical & Hybrid E/E_0 = 1.000, Z/Z_0 = 1.000 (< 1e-12 Cayley, < 1e-9 RK4) · Unconstrained surrogate E/E_0 = 0.859, Z/Z_0 = 0.715, fine Z (k=4..8) = 0.131, NRMSE = 0.428, crest lag = 773 km · Energy-only rescale E/E_0 = 1.000 yet Z/Z_0 = 0.833

## Recent research context
- **From GraphCast to NeuralGCM: Why Fast Weather Rollouts Still Need Physical Conservation Checks**: Lam et al. (2023, DOI 10.1126/science.adi2336) showed that a graph neural network trained on ERA5 (DOI 10.1002/qj.3803) can produce ten-day global forecasts in under one minute, while Kochkov et al. (2024, DOI 10.1038/s41586-024-07744-y) showed that pairing learned subgrid physics with a differentiable spectral dynamical core curbs multi-decade drift. Our 1.5-layer QG verifier isolates why tracking both energy E and potential enstrophy Z catches storm-core smoothing that global energy rescaling hides.
