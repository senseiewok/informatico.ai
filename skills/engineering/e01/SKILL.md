---
name: porous-brinkman-percolation
description: AI-agnostic continuum and porous-media engineering guide for Darcy-Brinkman momentum screening, discrete projection, and lattice percolation (phi_c = 0.5927). Explanation, not a design method; none of its numbers may be used on a real structure.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Stokes–Brinkman Porous Continuum, Helmholtz–Hodge Decomposition, and Percolation (Folio E.01)

A plain-text companion to the essay at https://informatico.ai/engineering/e01/ (`E.01 · Brinkman & Percolation · CSI 03 30 00 / 07 16 00`, `REV 1.4`, redated `2026-11-14`).

## The governing relation
`μ ∇²u − (μ/κ)u = ∇p · φ_c = 0.5927 · u = −∇Φ + ∇×Ψ`

## Rules the essay derives
1. Explanation, not a design method: none of this folio's assumed numbers (phi_c = 0.5927, c_K = 1, mu_eff = mu, sqrt(kappa) = 13.09 nm, D_eff/D_0 = 0.220, or phi = 0.68) may be used on a real structure.
2. Brinkman Screening Length (assumed c_K = 1, mu_eff = mu, d_f = 2 a_f): pairs Brinkman's screening scale (1949, DOI 10.1007/BF02120313) with Carman-Kozeny permeability to give sqrt(kappa) = a_f * phi^(3/2) / (2 * (1 - phi)); real permeability depends on packing (DOI 10.1002/cjce.5450640302).
3. Lattice Percolation & Fixed Projection Card: compare phi with 2D square-lattice phi_c = 0.5927 (DOI 10.1103/PhysRevLett.85.4104; 3D cubic is 0.3116, DOI 10.1103/PhysRevE.87.052107) via ((phi - phi_c) / (1 - phi_c))^1.30; the Helmholtz-Hodge card is fixed text, not computed.

## How it works, in four stages
- Stage 1 (Supercritical Open Matrix, φ = 0.720): Open sites span the 2D grid; with c_K = 1, μ_eff = μ, and a_f = 12.0 nm, √κ = a_f φ^(3/2) / (2(1 − φ)) = 13.09 nm.
- Stage 2 (Critical Backbone, φ → 0.5927): Near the 2D square-lattice site threshold 0.59274621(13) (DOI 10.1103/PhysRevLett.85.4104), paths narrow to a spanning cluster.
- Stage 3 (Subcritical Arrest, φ ≤ 0.5927): Open sites disconnect on the 2D grid (0.000 D_0); 3D simple-cubic site percolation connects down to 0.3116 (DOI 10.1103/PhysRevE.87.052107).
- Stage 4 (Helmholtz-Hodge Split): Splits incompressible velocity into −∇Φ and ∇×Ψ (cf. Chorin 1968, DOI 10.1090/S0025-5718-1968-0242392-2); stated by definition, not computed here.

## Reference values stated in the essay
- **Brinkman Screening (√κ)**: `13.09 nm`
- **Effective Conductivity**: `0.220 D_0`
- **Percolation Phase Regime**: `SUPERCRITICAL (φ > 0.5927, model)`
- **Helmholtz-Hodge Split**: `ORTHOGONAL BY DEFINITION · not computed here`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1007/BF02120313 (Scite report: https://scite.ai/reports/10.1007/BF02120313)
- What the essay compares against: Model values: φ_c = 0.5927 (square-lattice site threshold) · √κ = 13.09 nm at defaults

## Recent research context
- **Two Questions for Any Porous Material: How Much Drag, and Do the Pores Connect?**: This folio joins Darcy (1856), Brinkman (1949, DOI 10.1007/BF02120313), Broadbent & Hammersley (1957, DOI 10.1017/S0305004100032680), and Newman & Ziff's square-lattice threshold 0.5927 (DOI 10.1103/PhysRevLett.85.4104), contrasted with 3D micro-CT rock scans (DOI 10.1002/2015WR017937) and lime mortars (DOI 10.3989/mc.2025.379124).
