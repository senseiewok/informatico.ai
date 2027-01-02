---
name: de-gennes-polymer-reptation
description: AI-agnostic polymer physics skill for de Gennes reptation (tau_d ~ N^3, D_rep ~ N^-2), Doi-Edwards tube viscoelasticity, and kilobase nucleic-acid gel transport.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# de Gennes Polymer Reptation (D_rep ~ N⁻²), Doi–Edwards Tube Relaxation, and Kilobase Genetic Cargo Transport (Folio P.06)

A plain-text companion to the essay at https://informatico.ai/physics/p06/ (`P.06 · Polymer & Statistical Physics`, `REV 1.2`, redated `2026-12-30`).

## The governing relation
`τ_d = L_tube² / (π² D_curv) ~ N³ · D_rep ~ N⁻²`

## Rules the essay derives
1. Distinguish unentangled Rouse dynamics (N < N_e, D ~ N^-1, tau_R ~ N^2) from entangled de Gennes reptation (N > N_e, D_rep ~ N^-2, tau_d ~ N^3).
2. Compute the Doi-Edwards tube survival probability psi(t) = sum_{p odd} (8 / (p^2 pi^2)) exp(-p^2 t / tau_d).
3. Include biased-reptation stretching when external electric or pressure fields satisfy Pe_tube > 1.

## How it works, in four stages
- Stage 1 (Topological Tube Confinement a_tube): Entangled polymer obstacles restrict transverse chain fluctuations to a virtual tube of assumed diameter a_tube = 85 nm.
- Stage 2 (Curvilinear Rouse Diffusion D_curv ~ N⁻¹): The chain diffuses back and forth along its own primitive path of contour length L_tube = N b² / a_tube.
- Stage 3 (Tube Disengagement τ_d ~ N³): Complete memory relaxation occurs when the chain slithers out of its original tube in time τ_d = L_tube² / (π² D_curv).
- Stage 4 (Biased-Reptation Concept): In biased-reptation models, weak electro-osmotic alignment tilts the leading chain end; this page shows fixed reference readouts rather than simulating 4.5 kb CFTR mRNA transit in airway mucus.

## Reference values stated in the essay
- **Reptation Coupling Efficiency**: `0.88 (assumed reference, not computed)`
- **Tube Disengagement Ratio**: `1.12 (assumed reference, not computed)`
- **Confining Tube Diameter**: `85.0 nm (assumed model tube, N > N_e)`
- **Transport Regime**: `ASSUMED MODEL REGIME (NOT COMPUTED)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1039/F29787401818 (Scite report: https://scite.ai/reports/10.1039/F29787401818)
- What the essay compares against: de Gennes 1971 · Doi-Edwards 1978 · DOI 10.1039/F29787401818

## Recent research context
- **Tube Reptation Scaling Explains How 4.5 kb CFTR mRNA & Phage Genomes Thread Nanopores**: Extending Doi & Edwards's 1978 tube reptation theory (DOI 10.1039/F29787401789), Milner & McLeish (1998, DOI 10.1103/PhysRevLett.81.725) combined reptation with contour-length fluctuations to recover the experimental N^3.4 viscosity scaling in linear polymer melts, while general differentiable molecular dynamics tools such as JAX, M.D. (Schoenholz & Cubuk 2021, DOI 10.1088/1742-5468/ac3ae9) offer a candidate framework for coarse-grained simulations.
