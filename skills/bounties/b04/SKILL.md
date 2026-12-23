---
name: bounty-b04-graphic-statics-sky-cooling
description: Governing law, 4-stage proof spine, and T0-T3 truth boundary for B.04 (BOUNTY-A1), $1M Holcim Awards & $3M Global Cooling Prize — A Zero-Rebar 3D Graphic Statics Vault & Sky-Cooling Worked Example. The proof harness is bounties/bounty_a1_graphic_statics_sky_cooling.py.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# $1M Holcim Awards & $3M Global Cooling Prize: A Zero-Rebar 3D Graphic Statics Vault & Sky-Cooling Worked Example (B.04 · BOUNTY-A1)

## 1. Governing Law, Prize Registry & Canonical URL
- **Bounty Folio**: `B.04` (`BOUNTY-A1` · `REV 1.3`, Redated `2026-11-15`)
- **Canonical URL**: https://informatico.ai/bounties/b04/ (Spanish: https://informatico.ai/es-mx/bounties/b04/)
- **Prize / Challenge**: GRAND CHALLENGE B.04 (A-1) · 8TH HOLCIM (CLOSED 2025) + COOLING PRIZE (2021)
- **Official Registry**: [Holcim Foundation Awards (Eighth and Final Cycle, Concluded Nov 2025, Commissioned Projects)](https://www.holcimfoundation.org/)
- **Governing Equation**: `∑ A_f n_f = 0 (3D context; model H = qL²/8f = 100 kN, 0 kg rebar fixed) · q_net = 158.0 ε_IR − q_atm − (1 − R_sol) I_sol = 98.4 W/m² (ΔT = −5.2 °C)`
- **Proof harness (computes the reference results; supports --planted-defect)**: `python bounties/bounty_a1_graphic_statics_sky_cooling.py`
- **Primary Scite Anchor DOI**: https://doi.org/10.1016/j.cad.2015.01.006 (Scite Report: https://scite.ai/reports/10.1016/j.cad.2015.01.006)

## 2. Falsification Rules
1. Scope & Parabolic Thrust Bound (Explanation Only, Not a Design Method): None of the numbers in this folio or harness may be used on a real structure (3D shell buckling, asymmetric loads, abutment settlement, and condensation are omitted). Under assumed L = 16.0 m and q = 8.0 kN/m (0.0 kg rebar fixed), crown rise f ≥ 1.60 m (f/L ≥ 0.100) keeps H = qL²/(8f) ≤ 160.0 kN.
2. Linearized Noon Sky-Cooling Flux Bound: Under assumed 8–13 μm factor 158.0 W/m², q_atm = 23.3 W/m², I_sol = 1,000 W/m², and ε_IR = 0.96, q_net = 158.0 ε_IR − 23.3 − 1000(1 − R_sol) must satisfy q_net ≥ 80.0 W/m² (requiring R_sol ≥ 0.952).
3. Sub-Ambient Stagnation Temperature Bound: Under assumed h_c = 18.9 W/(m²·K), ΔT = −q_net / 18.9 must satisfy ΔT ≤ −4.5 °C (requiring q_net ≥ 85.05 W/m², or R_sol ≥ 0.96 on the 0.01 slider step).

## 3. 4-Stage Formal Proof & Benchmark Mechanism
- Stage 1: 3D Reciprocal Polyhedron Context (Not Solved Live) — Minkowski closure ∑ A_f n_f = 0 motivates compression-only vaulting (Akbarzadeh et al. 2015); the harness holds 0.0 kg rebar and 72.0% concrete mass saving as fixed illustrative constants rather than running COMPAS.
- Stage 2: 2D Parabolic Abutment Thrust — Evaluate H = qL² / (8f) = (8.0 × 16.0²) / (8 × 2.56) = 100.00 kN at rise-to-span ratio f/L = 0.160 under assumed L = 16.0 m and q = 8.0 kN/m.
- Stage 3: Linearized 8–13 μm Window Balance — Under assumed window factor 158.0 W/m², ε_IR = 0.96, q_atm = 23.3 W/m², and I_sol = 1,000 W/m², compute q_rad = 151.68 W/m² and q_net = 151.68 − 23.3 − 30.0 = 98.38 W/m² (displayed as 98.4 W/m²).
- Stage 4: Linearized Stagnation Depression — Divide q_net by assumed non-radiative coefficient h_c = 18.9 W/(m²·K) to estimate ΔT = −98.38 / 18.9 = −5.2 °C below ambient air.

## 4. Reference Results Computed by the Harness (T0/T1)
- **Horizontal Vault Thrust H (0 kg rebar fixed)**: `100.00 kN (f/L = 0.160 · 0 kg rebar)`
- **Net Noon Sky Cooling q_net (Model)**: `98.4 W/m² (≥ 80.0 W/m² folio target)`
- **Sub-Ambient ΔT at Noon (Model)**: `−5.2 °C (≤ −4.5 °C folio target)`
- **Verifier Verdict (Worked Example)**: `PASS · ZERO-REBAR + SUB-AMBIENT`

## 5. Exact T0–T3 Truth Boundary
### Verified in Repository Today (T0/T1)
- Self-contained 2D parabolic thrust and linearized 8–13 μm noon balance script in bounties/bounty_a1_graphic_statics_sky_cooling.py (< 0.05 s runtime, with 3 --planted-defect controls; does not execute COMPAS, FEniCS, or EnergyPlus; none of its numbers may be used on a real structure).
- Citations checked against Crossref and Scite [observed: Scite ML citation classification]: Akbarzadeh et al. (2015, DOI 10.1016/j.cad.2015.01.006, 93 citing publications; statement tallies: 0 supporting, 55 mentioning, 0 contrasting; cache fetched 2026-11-08) and Mandal et al. (2018, DOI 10.1126/science.aat9513, 2,339 citing publications; statement tallies: 24 supporting, 1,653 mentioning, 4 contrasting; cache fetched 2026-11-21).
- Raman et al. (2014, DOI 10.1038/nature13883, 3,848 citing publications; statement tallies: 16 supporting, 2,657 mentioning, 1 contrasting; cache fetched 2026-12-01) and Heyman (1995, DOI 10.1017/cbo9781107050310, 501 citing publications; statement tallies: 7 supporting, 284 mentioning, 0 contrasting; cache fetched 2026-11-30) show zero retraction notices in cache.

### Open Global Prize Horizon (T2/T3)
- Holcim Foundation Awards (eighth and final cycle closed February 2025, winners named Venice November 2025, commissioned buildings only) & Global Cooling Prize ($3M, closed 2021): any real engineering validation would require a commissioned building or instrumented outdoor prototype testing multi-year soiling, wind, buckling, and humidity condensation.
