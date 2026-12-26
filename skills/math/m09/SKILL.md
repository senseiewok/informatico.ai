---
name: wasserstein-optimal-transport-benamou-brenier
description: AI-agnostic optimal-transport skill for Monge-Kantorovich couplings, Brenier polar factorization, Benamou-Brenier Wasserstein-2 fluid geodesics, Bures-Wasserstein Gaussian displacement interpolation, and entropic Sinkhorn scaling.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Monge–Kantorovich Optimal Transport, Benamou–Brenier Wasserstein-2 Geodesic Fluid Dynamics, Sinkhorn Entropic Regularization & Flow Matching (Folio M.09)

A plain-text companion to the essay at https://informatico.ai/math/m09/ (`M.09 · Benamou–Brenier Wasserstein-2 Optimal Transport`, `REV 1.1`, redated `2026-11-14`).

## The governing relation
`W_2²(μ_0, μ_1) = inf ∫_0^1 ∫ ρ|v|² dx dt · ∂_t ρ + ∇·(ρ∇ψ) = 0 · ∂_t ψ + ½|∇ψ|² = 0`

## Rules the essay derives
1. Relate W_2^2(mu_0, mu_1) = inf int_0^1 int rho |v|^2 dx dt under d_t rho + nabla.(rho v) = 0 to kinetic action (1/2) W_2^2 = inf int_0^1 int (1/2) rho |v|^2 dx dt, giving v = nabla psi and d_t psi + (1/2)|nabla psi|^2 = 0 (DOI 10.1007/s002110050002).
2. Check that mu_0 vanishes on Lebesgue-null sets before asserting T = nabla Phi (DOI 10.1002/cpa.3160440402), and interpolate both mean m_t = (1-t)m_0 + t m_1 and spread along 1D McCann paths (DOI 10.1006/aima.1997.1634; DOI 10.1016/j.exmath.2018.01.002).
3. Under the stated assumptions, stabilize Sinkhorn updates in the log domain for small epsilon > 0, check L1 marginal error against 1e-12 with its O(epsilon) bias caveat, and keep simulated 4-bin counts distinct from high-D data (arXiv:1306.0895).

## How it works, in four stages
- Stage 1 (Kantorovich Couplings): Relaxes Monge maps T_# μ_0 = μ_1 into a linear program over couplings π ∈ Π(μ_0, μ_1) when discrete mass splits (DOI 10.1561/2200000073).
- Stage 2 (Brenier Polar Factorization, DOI 10.1002/cpa.3160440402): When μ_0, μ_1 ∈ P_2(ℝ^d) and μ_0 vanishes on Lebesgue-null sets, T(x) = ∇Φ(x) = x + ∇ψ_0(x) for convex Φ.
- Stage 3 (Benamou–Brenier Geodesic, DOI 10.1007/s002110050002): Minimizing ½∬ ρ|v|² dx dt = ½W_2² under ∂_t ρ + ∇·(ρv) = 0 gives v = ∇ψ and ∂_t ψ + ½|∇ψ|² = 0 (DOI 10.1006/aima.1997.1634).
- Stage 4 (Log-Sinkhorn Scaling, arXiv:1306.0895): Penalty ε KL(π || μ_0⊗μ_1) on the 4-bin [0, 1] grid (LP cost 1/30) converges in 96 steps at ε = 0.05 with bias +0.0029.

## Reference values stated in the essay
- **Squared Wasserstein Distance (W_2², model)**: `W_2²(0→0.50) = 1.20 (full W_2² = 4.82, model)`
- **McCann Geodesic State (m_t, σ_t, model)**: `m_0.50 = 0.00 · σ_0.50 = 1.15 (mixture σ = 1.59, model)`
- **Log-Sinkhorn Scaling (4-bin grid, model)**: `96 steps at ε = 0.05 (⟨C,π_ε⟩ = 0.0362, bias +0.0029, model)`
- **Transport Regime (model)**: `MODERATE ENTROPIC SMOOTHING (O(ε) bias, 1D Gaussian & 4-bin model)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/math/m09/verify_m09_wasserstein_sinkhorn.py
python skills/math/m09/verify_m09_wasserstein_sinkhorn.py --planted-defect
```

## Primary source
- https://doi.org/10.1007/s002110050002 (Scite report: https://scite.ai/reports/10.1007/s002110050002)
- What the essay compares against: 1D Gaussians N(−1.05, 0.83²)→N(1.05, 1.47²): W_2² = 4.82 · t = 0.50 (σ = 1.15) · 4-bin Sinkhorn ε = 0.05 (96 steps)

## Recent research context
- **Benamou–Brenier Dynamic Optimal Transport, McCann Geodesics & Entropic Scaling**: Links Brenier’s polar factorization (DOI 10.1002/cpa.3160440402) and McCann’s displacement interpolation (DOI 10.1006/aima.1997.1634) with Benamou & Brenier’s fluid formulation (DOI 10.1007/s002110050002), Otto’s calculus (DOI 10.1081/PDE-100002243), and Sinkhorn scaling (arXiv:1306.0895; DOI 10.1561/2200000073). Under the stated assumptions, values shown are simulated model outputs.
