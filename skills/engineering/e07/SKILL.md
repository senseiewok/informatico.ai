---
name: bridge-flutter-pinn-twin
description: Explanatory structural and wind companion on Scanlan bridge flutter derivatives, reduced velocity U/(f_alpha B), and proposed PINN sensing (not a design method).
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Long-Span Suspension Bridge Aeroelastic Flutter, Scanlan Derivatives & Physics-Informed Neural Network (PINN) Digital Twins (Folio E.07)

A plain-text companion to the essay at https://informatico.ai/engineering/e07/ (`E.07 · Bridge Aeroelastic Flutter & Proposed PINN Monitoring · CSI 05 12 00`, `REV 1.1`, redated `2026-11-14`).

## The governing relation
`ζ_net = ζ_s − (ρ B⁴ / [2 I_α]) A_2*(K) · L_total = L_data + λ_pde ‖R_pde‖² · CSI 05 12 00`

## Rules the essay derives
1. Explanation, not a bridge, structural, or wind design method: none of these assumed model numbers (B = 36.0 m, f_alpha = 0.235 Hz, U_crit = 76.4 m/s, +2.84%, 1.42%) may be used on a real bridge or structure.
2. Compute U_red = U / (f_alpha * B) and K = 2 * pi / U_red (about 6.15 and 1.02 at U = 52.0 m/s, B = 36.0 m, f_alpha = 0.235 Hz).
3. Keep 1971 2B^2 moment scaling separate from 1994-1996 B^2 scaling: zeta_net = zeta_s - (rho * B^4 / (2 * I_alpha)) * A_2*^(1971)(K) with A_2*^(1996) = 2 * A_2*^(1971).
4. Separate computed U_red and the 76.4 m/s switch from untested fixed-text readouts (+2.84% damping, 1.42% PINN error); unmeasured wind makes sparse stress estimation ill-posed.

## How it works, in four stages
- Stage 1 (Modal Kinematics): Assumed deck B = 36.0 m with heave f_h = 0.095 Hz and torsion f_α = 0.235 Hz; illustrative estimates, not a surveyed bridge.
- Stage 2 (Scanlan Scaling): Under 1971 2B² moment scaling with per-span I_α, A_2*(K) < 0 may resist twist; U is compared against assumed U_crit = 76.4 m/s.
- Stage 3 (Proposed PINN Loss): Penalizing beam and torsion residuals R_pde in L_total = L_data + λ_pde ‖R_pde‖² could aid untested 8-sensor stress estimation; no network trained.
- Stage 4 (Weld Fatigue Scope): Rib-to-deck weld stress estimates (Ya et al. 2011) might be compared with Load and Resistance Factor Design (LRFD) provisions; no check runs here.

## Reference values stated in the essay
- **Reduced Wind Velocity U/(f_α B)**: `6.15 · K = 1.02 (U = 52.0 m/s, model)`
- **Net Torsional Damping (ζ_net)**: `+2.84% ref (fixed text; U_crit = 76.4 m/s, not computed)`
- **PINN Virtual Stress Error**: `1.42% ref (fixed text; untested, no network trained)`
- **Bridge Aeroelastic Verdict**: `STABLE IN MODEL (U < 76.4 m/s threshold)`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.1061/JMCEA3.0001526 (Scite report: https://scite.ai/reports/10.1061/JMCEA3.0001526)
- What the essay compares against: Model estimates: U/(f_α B) = 6.15, K = 1.02 · untested fixed refs 76.4 m/s, +2.84%, 1.42%

## Recent research context
- **Could Physics-Informed Neural Networks Aid Sparse Bridge Stress Estimation?**: Pairs Scanlan's flutter derivatives (DOI 10.1061/JMCEA3.0001526; Jain et al. 1996, DOI 10.1061/(ASCE)0733-9445(1996)122:7(716)) and twin-box slot mechanics (Yang et al. 2015, DOI 10.1061/(ASCE)BE.1943-5592.0000645) with plate PINNs (Raissi et al. 2019, DOI 10.1016/j.jcp.2018.10.045; Al-Adly & Kripakaran 2024, DOI 10.1017/dce.2024.4); untested proposal.
