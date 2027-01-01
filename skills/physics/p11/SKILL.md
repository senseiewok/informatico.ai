---
name: quantum-surface-code-femoco
description: AI-agnostic quantum physics skill for rotated planar surface-code stabilizer simulations, threshold scaling estimates, and FeMoCo resource-estimate caveats.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Fault-Tolerant Quantum Computing & Clean Nitrogen Fixation: Surface-Code Stabilizers, Non-Abelian Anyon Braiding & FeMoCo Catalysis (Folio P.11)

A plain-text companion to the essay at https://informatico.ai/physics/p11/ (`P.11 · Surface-Code Quantum Error Correction & FeMoCo Catalysis · Stim / PySCF`, `REV 1.0`, redated `2026-11-07`).

## The governing relation
`p_L ≈ 0.03 (p / p_th)^((d+1)/2) · [A_s, B_p] = 0 · H_FeMoCo |Ψ_0⟩ = E_0 |Ψ_0⟩`

## Rules the essay derives
1. Check on the d x d rotated planar grid (odd d) that all (d^2 - 1)/2 X-star and (d^2 - 1)/2 Z-plaquette stabilizers commute pairwise ([A_s, B_p] = 0) with GF(2) rank d^2 - 1, encoding k = 1 logical qubit of distance d.
2. Evaluate illustrative per-round scaling estimates p_L = min(0.5, 0.03 * (p_phys / p_th)^((d + 1) // 2)) with classroom p_th = 0.01 (noting Fowler et al. 2012 circuit-level simulations estimate p_th about 0.57%) and require p_L < 1e-12 for deep QPE circuits that might one day be attempted.
3. Disclose the caveat that 2*d^2 (1,458 at d = 27) estimates the rounded unit-cell tile footprint beside the bare 2*d^2 - 1 (1,457) rotated patch, and that <= 1.0 kcal/mol is a fixed target readout that could inform future work, not yet run as a fault-tolerant simulation.

## How it works, in four stages
- Stage 1 (The Classical Memory Wall in FeMoCo): Nitrogenase's iron-molybdenum cofactor FeMoCo ([Fe7MoS9C]) couples correlated d-orbital electrons whose full active-space state vector may outgrow classical supercomputer RAM in direct wave-function simulations.
- Stage 2 (Rotated Stabilizers & GF(2) Rank, Continuing P.10): A distance-27 rotated surface-code patch places 729 data qubits and 728 commuting X/Z checks ([A_s, B_p] = 0, bare patch 2d² − 1 = 1,457; rounded tile estimate 2d² = 1,458) around 1 logical qubit.
- Stage 3 (Exponential Suppression Below Model p_th = 1%): Under the illustrative p_L = 0.03 (p / p_th)^((d+1)/2) simulation model (Fowler et al. 2012 estimate p_th about 0.57%), p = 0.001 at d = 27 gives p_L = 3.0 × 10⁻¹⁶; above 0.01 larger d may amplify error.
- Stage 4 (Proposed FeMoCo QPE Resource Target): Resource estimates ask how logical data tiles and magic-state factories paired with PySCF Hamiltonians could one day target ≤ 1.0 kcal/mol chemical accuracy (fixed target readout; not yet run as a quantum simulation).

## Reference values stated in the essay
- **Logical Error per Cycle (p_L)**: `3.0 × 10⁻¹⁶ (Fault-Tolerant)`
- **Physical Qubits per Logical (2d²)**: `1,458 Physical / Logical`
- **FeMoCo Active-Space Precision**: `≤ 1.0 kcal/mol (Target, Not Run)`
- **WEF Clean Fertilizer Verdict**: `RESOURCE ESTIMATE ONLY`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/physics/p11/verify_p11_surface_code_femoco.py
python skills/physics/p11/verify_p11_surface_code_femoco.py --planted-defect
```

## Primary source
- https://doi.org/10.1103/PhysRevA.86.032324 (Scite report: https://scite.ai/reports/10.1103/PhysRevA.86.032324)
- What the essay compares against: d = 27 · p_phys = 0.001 ⇒ p_L = 3.0 × 10⁻¹⁶/cycle · 2d² = 1,458 (bare patch 2d² − 1 = 1,457) · ΔE_FeMoCo ≤ 1.0 kcal/mol target

## Recent research context
- **Below-Threshold Surface-Code Stabilizers & Open-Source Quantum Chemistry Frame FeMoCo Resource Estimates**: Synthesizing topological protection (DOI 10.1103/PhysRevLett.100.013904) and quantum tunneling (DOI 10.1103/revmodphys.35.724) with open-source quantumlib/Stim stabilizer circuits and pyscf/pyscf active-space Hamiltonians frames the resource question for simulating FeMoCo to chemical accuracy on a fault-tolerant machine; no such simulation has been run.
