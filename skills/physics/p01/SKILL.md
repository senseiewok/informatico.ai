---
name: keizer-fluctuation-dissipation
description: AI-agnostic physics skill for the 3-state, 2-cycle Hill–Keizer–Seifert non-equilibrium gating model, Lyapunov covariance, and Barato–Seifert TUR bound.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Non-Equilibrium Fluctuation-Dissipation Theorems and Allosteric Gating Energetics (Folio P.01)

A plain-text companion to the essay at https://informatico.ai/physics/p01/ (`P.01 · Non-Equilibrium Gating`, `REV 1.2`, redated `2026-11-02`).

## The governing relation
`σ_ij = −k_B (∂²S / ∂α_i ∂α_j)⁻¹ · A_r = k_B T ln(v_r⁺ / v_r⁻)`

## Rules the essay derives
1. Enforce local detailed balance on every edge so productive and slip cycles share cycle affinity A_ATP / (k_B T) and vanish identically at A_ATP = 0.
2. Solve M*Sigma + Sigma*M^T + Gamma = 0 for the 2x2 Keizer covariance and check Q_23 = (M*Sigma - Sigma*M^T)_23 = -J_prod as the broken-detailed-balance witness.
3. Track coupling efficiency eta_c = J_prod / (J_prod + J_slip), dissipation ratio R_df = 1 / eta_c, and Q_TUR >= 2; label all outputs as illustrative teaching-model values, not medical advice.

## How it works, in four stages
- Stage 1 (Equilibrium vs. Driven Cycle): At A_ATP = 0, detailed balance forces zero net current (J_prod = 0) and zero dissipation (Σ̇ = 0), with equilibrium open fraction P_O^eq = 0.041 at V_m = −30 mV.
- Stage 2 (Keizer Covariance & Circulation): Solving M Σ + Σ M^T + Γ = 0 gives a positive-definite covariance Σ, while antisymmetric circulation Q_23 = −J_prod measures broken detailed balance.
- Stage 3 (Uncoupled Trap vs. Rescued Hinge): Lowering the pore-opening hinge rate k_b^0 from 20 to 0.04 s⁻¹ collapses modeled coupling η_c to 0.096 (R_df = 10.463); restoring k_b^0 to 11 s⁻¹ lifts η_c back to 0.869.
- Stage 4 (Stationary Cycle & TUR Floor): At 18.4 k_B T (47.45 kJ/mol) and −30 mV, the coupled model runs at η_c = 0.881, R_df = 1.135, P_O = 0.122, and Q_TUR = 20.27 ≥ 2.

## Reference values stated in the essay
- **Coupling Efficiency (η_c)**: `0.881 (J_prod = 0.974 s⁻¹, model)`
- **Dissipation Ratio (R_df = 1/η_c)**: `1.135 (Σ̇ = 20.35 k_B/s, model)`
- **Open Probability & TUR (P_O, Q_TUR)**: `P_O = 0.122 · Q_TUR = 20.27 ≥ 2 (model)`
- **Gating Regime**: `STABLE COUPLED CYCLE (η_c ≥ 0.75, MODEL)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/physics/p01/verify_p01_keizer_fdt.py
python skills/physics/p01/verify_p01_keizer_fdt.py --planted-defect
```

## Primary source
- https://doi.org/10.1088/0034-4885/75/12/126001 (Scite report: https://scite.ai/reports/10.1088/0034-4885/75/12/126001)
- What the essay compares against: Onsager 1931 · Keizer 1987 · Harada & Sasa 2005 · Csanády et al. 2006 · Seifert 2012 · Barato & Seifert 2015

## Recent research context
- **Stochastic Thermodynamics Separates Coupled Gating From Futile Fuel Burn**: Combining Keizer’s covariance matrix with Csanády’s irreversible gating cycle (DOI 10.1085/jgp.200609558) and the Barato–Seifert uncertainty bound (DOI 10.1103/PhysRevLett.114.158101) shows why fuel supply alone cannot rescue an uncoupled hinge. Triple modulators such as Alyftrek (DOI 10.58347/tml.2025.1724a) provide clinical context; this folio models neither binding sites nor patient outcomes.
