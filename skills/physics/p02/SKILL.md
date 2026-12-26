---
name: ciliary-active-matter
description: AI-agnostic physics skill for the Sakaguchi–Kuramoto ciliary phase-locking model, critical coupling K_c = 2*gamma/cos(alpha), and periciliary clearance thresholds.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Active Matter Hydrodynamics and Ciliary Metachronal Wave Synchronization (Folio P.02)

A plain-text companion to the essay at https://informatico.ai/physics/p02/ (`P.02 · Active Matter & Cilia`, `REV 1.2`, redated `2026-11-02`).

## The governing relation
`∂_t θ_i = ω_i + (K/N) ∑_j sin(θ_j − θ_i − α) · r = √(1 − K_c/K) · v_wave = λ_0 f_coll`

## Rules the essay derives
1. Compute critical coupling K_c = 2*gamma/cos(alpha) = 4*pi/sqrt(3) = 7.2552 rad/s for Lorentzian half-width gamma = pi rad/s and phase lag alpha = pi/6.
2. For K > K_c, compute exact all-to-all order parameter r = sqrt(1 - K_c/K) and collective angular frequency Omega = 2*pi*f_drive - 0.5*K*sin(alpha)*(1 + r^2); report v_wave = lambda_0*f_coll as phase speed on the locked branch only.
3. Flag steric collapse when h_PCL <= 3.5 um, desynchronization when K <= K_c (h_PCL <= 5.17 um at w = 2.0% or w >= 9.27% at h_PCL = 7.0 um), and keep all-to-all model outputs distinct from 3D tissue measurements.

## How it works, in four stages
- Stage 1 (Baseline Drive, f_0 = 14.0 Hz): Individual airway cilia beat with intrinsic frequency spread γ = π rad/s (0.50 Hz) in low-Reynolds-number Stokes flow (Re ~ 10⁻⁴).
- Stage 2 (Phase-Lag Coupling, α = π/6): Viscous coupling K(h, w) = K_0 s(h)² / D(w) must exceed K_c = 2γ / cos(α) = 7.255 rad/s for collective locking to emerge.
- Stage 3 (Locked Branch, r = 0.879): At default h_PCL = 7.0 μm and w = 2.0%, K = 32.0 rad/s locks the mode at f_coll = 11.74 Hz and phase speed v_wave = λ_0 f_coll = 281.8 μm/s (assumed λ_0 = 24 μm).
- Stage 4 (Desynchronization & Collapse): Compressing h_PCL to 5.0 μm (K = 5.88 < K_c) or raising mucus solids to 10.0% (K = 6.40 < K_c) drops r to 0; steric collapse occurs at h_PCL ≤ 3.5 μm.

## Reference values stated in the essay
- **Collective Beat Frequency (f_coll)**: `11.74 Hz (f_drive = 14.00 Hz, model)`
- **Metachronal Phase Speed (v_wave)**: `281.8 μm/s (λ_0 = 24 μm assumed, model)`
- **Kuramoto Order Parameter (r)**: `0.879 (K/K_c = 4.41, model)`
- **Synchronization Regime**: `SYNCHRONIZED METACHRONAL WAVE (r ≥ 0.70, MODEL)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/physics/p02/verify_p02_kuramoto_cilia.py
python skills/physics/p02/verify_p02_kuramoto_cilia.py --planted-defect
```

## Primary source
- https://doi.org/10.1016/s0022-5193(86)80098-4 (Scite report: https://scite.ai/reports/10.1016/s0022-5193(86)80098-4)
- What the essay compares against: Fulford & Blake 1986 · Button et al. 2012 · Kuramoto 1975

## Recent research context
- **Sakaguchi–Kuramoto Phase Locking and Periciliary Clearance Thresholds**: Active-matter modeling (Fulford & Blake 1986, DOI 10.1016/s0022-5193(86)80098-4; Kuramoto 1975; Button et al. 2012, DOI 10.1126/science.1223012) frames how periciliary layer height and mucus solids load govern whether coupled airway cilia stay above the synchronization threshold.
