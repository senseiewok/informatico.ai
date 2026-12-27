---
name: topological-photonics-haldane-chern
description: AI-agnostic wave-physics skill for Haldane-Raghu photonic Chern insulators, two-valley Berry curvature quadrature, discrete FHS lattice Chern checks, and the folio illustrative slider model.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Topological Photonics, Haldane–Raghu Photonic Chern Insulators, Berry Curvature & Backscatter-Free Chiral Edge Waveguides (Folio P.10)

A plain-text companion to the essay at https://informatico.ai/physics/p10/ (`P.10 · Haldane–Raghu Topological Photonics & Berry Curvature`, `REV 1.0`, redated `2026-11-03`).

## The governing relation
`C_n = (1/2π) ∮_{BZ} Ω_n(k) d²k ∈ ℤ · Ω_n = i⟨∇_k u_n | × | ∇_k u_n⟩ · |m_T| > |m_P| ⇒ |C| = 1`

## Rules the essay derives
1. Evaluate valley Dirac masses M_K = m_P + m_T and M_K' = m_P - m_T (with fixed m_P = 0.25) and compute First Chern Number C = (sgn(M_K) - sgn(M_K')) / 2; flag gap closing (C undefined) when |m_T| == |m_P|.
2. Cross-check continuum Berry curvature quadrature against the discrete Fukui-Hatsugai-Suzuki (FHS) plaquette sum in skills/physics/p10/verify_p10_haldane_chern.py (C = +1 at m_T = 0.55, C = 0 at m_T = 0.15, C = -1 at m_T = -0.55).
3. Disclose that the page slider bandgap (47.3 * |m_T - m_P|) and forward transmission curves (max(96.5, 99.9 - 0.4*sigma_def) for C=+1; max(18.0, 92.0 - 85.0*sigma_def) for C=0 and at the gap-closing boundary m_T = m_P) are illustrative teaching formulas, not FDTD simulations or lab data.

## How it works, in four stages
- Stage 1 (Honeycomb Dirac Degeneracy, Continuing P.08 Bragg Optics): A honeycomb photonic crystal with both time-reversal and inversion symmetry hosts gapless Dirac cones at the K and K' Brillouin-zone corners.
- Stage 2 (Haldane–Raghu Faraday Gap Opening, DOI 10.1103/PhysRevLett.100.013904): With fixed m_P = 0.25, setting m_T = 0.55 inverts M_K' = m_P − m_T = −0.30; the folio linear scaling 47.3|m_T − m_P| prints a 14.2% illustrative model gap (0.0% at m_T = 0.25).
- Stage 3 (Quantized Berry Flux & Chern Number C = +1): Both continuum valley quadrature and discrete FHS lattice plaquettes on the 2D Haldane Hamiltonian give C = +1 for m_T = 0.55, C = 0 for m_T = 0.15, and C = −1 for m_T = −0.55.
- Stage 4 (Illustrative Defect-Routing Readout): At σ_def = 0.30, the slider piecewise model prints 99.8% forward transmission for C = +1 (99.9 − 0.4 σ_def) versus 66.5% for C = 0 (92.0 − 85.0 σ_def); these are illustrative formulas, not measured data.

## Reference values stated in the essay
- **Topological Chern Invariant**: `C = +1 (Topological Phase)`
- **Relative Bandgap (Δω / ω_0)**: `14.2% (|m_T − m_P| model gap)`
- **Forward Defect Transmission**: `99.8% (illustrative model)`
- **Bulk-Boundary Verdict**: `EDGE MODE EXPECTED (C ≠ 0, MODEL)`

## Check it yourself
This skill ships a verifier that recomputes its values. Its planted-defect mode must fail:

```
python skills/physics/p10/verify_p10_haldane_chern.py
python skills/physics/p10/verify_p10_haldane_chern.py --planted-defect
```

## Primary source
- https://doi.org/10.1103/PhysRevLett.100.013904 (Scite report: https://scite.ai/reports/10.1103/PhysRevLett.100.013904)
- What the essay compares against: m_T = 0.55 > m_P = 0.25 ⇒ C = +1 · Δω/ω_0 = 14.2% (47.3|m_T−m_P| model) · T_forward = 99.8% (illustrative model)

## Recent research context
- **Haldane–Raghu Photonic Chern Insulators & Berry Curvature Suppress Backscattering Around Sharp Defects**: Synthesizing the acoustic and optical wave monographs of Folios E.03, A.05, A.08, and P.08, F. Duncan M. Haldane & Srinivas Raghu (Phys. Rev. Lett. DOI 10.1103/PhysRevLett.100.013904) proposed that non-zero Berry curvature in photonic crystals with a Faraday effect creates C = +1 chiral edge channels that suppress elastic backscattering around defects.
