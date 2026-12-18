---
name: bounty-b03-simp-carbon-slab
description: Governing law, 4-stage proof spine, and T0-T3 truth boundary for B.03 (BOUNTY-E1), After the $100M XPRIZE Carbon Removal — A Sub-45 kg CO₂e/m² SIMP Mineralized Slab Worked Example. The proof harness is bounties/bounty_e1_simp_carbon_slab.py.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# After the $100M XPRIZE Carbon Removal: A Sub-45 kg CO₂e/m² SIMP Mineralized Slab Worked Example (B.03 · BOUNTY-E1)

## 1. Governing Law, Prize Registry & Canonical URL
- **Bounty Folio**: `B.03` (`BOUNTY-E1` · `REV 1.3`, Redated `2026-11-15`)
- **Canonical URL**: https://informatico.ai/bounties/b03/ (Spanish: https://informatico.ai/es-mx/bounties/b03/)
- **Prize / Challenge**: GRAND CHALLENGE B.03 (E-1) · XPRIZE CARBON (CLOSED 2025) + ISTRUCTE
- **Official Registry**: [XPRIZE Carbon Removal ($100M, Closed Apr 2025)](https://www.xprize.org/prizes/carbonremoval)
- **Governing Equation**: `e_net = e_0 (V/V_0) − m_CO2 = 39.40 kg CO₂e/m² < 45.0 · c/c_0 = 1 + 0.40(1 − V/V_0)^1.35 = 1.224 < 1.35`
- **Proof harness (computes the reference results; supports --planted-defect)**: `python bounties/bounty_e1_simp_carbon_slab.py`
- **Primary Scite Anchor DOI**: https://doi.org/10.1007/s001580050176 (Scite Report: https://scite.ai/reports/10.1007/s001580050176)

## 2. Falsification Rules
1. Scope & Carbon Bound (Explanation Only, Not a Design Method): None of the numbers in this folio or harness may be used on a real structure; e_net = 148.0(V/V₀) − m_CO₂ < 45.0 kg CO₂e/m².
2. Compliance Surrogate Bound (Model Target): Assumed c/c₀ = 1.0 + 0.40(1 − V/V₀)^1.35 < 1.35 (requires V/V₀ > 1 − (0.35/0.40)^(1/1.35) ≈ 0.0942; not a code deflection check).
3. Workbench Window: At m_CO₂ = 12.4 kg/m², e_net < 45.0 needs V/V₀ < 57.4/148 ≈ 0.3878 (≤ 0.38 on the 0.01 step); --planted-defect checks m_CO₂ = 0.0, V/V₀ = 0.50, and V/V₀ = 0.08.

## 3. 4-Stage Formal Proof & Benchmark Mechanism
- Stage 1 (Context, Not Solved Live): Linear elasticity K(ρ)u = f on Ω motivates SIMP (FEniCS/dolfinx context, DOI 10.1145/3524456); no finite-element mesh runs here.
- Stage 2 (Context, Not Solved Live): Cubic stiffness penalization E(ρ_e) at p = 3 discourages intermediate densities (Bendsøe & Sigmund 1999; Sigmund 2001, DOI 10.1007/s001580050176).
- Stage 3 (Assumed Surrogate): At V/V₀ = 0.35, c/c₀ = 1.0 + 0.40(1 − 0.35)^1.35 = 1.224 < 1.35.
- Stage 4 (Mass Balance): Subtract assumed m_CO₂ = 12.4 kg CO₂e/m² from 148.0 × 0.35 = 51.80 to get e_net = 39.40 kg CO₂e/m² < 45.0.

## 4. Reference Results Computed by the Harness (T0/T1)
- **Net Embodied Carbon e_net (Model)**: `39.40 kg CO₂e/m² (< 45.0 folio target)`
- **Normalized Compliance c / c₀ (Model)**: `1.224 (< 1.35 model bound)`
- **Volume Reduction 1 − V / V₀**: `65.0% modeled volume removed`
- **Verifier Verdict (Worked Example)**: `PASS · SUB-45 KG CO₂E/M²`

## 5. Exact T0–T3 Truth Boundary
### Verified in Repository Today (T0/T1)
- Two-equation compliance-surrogate and carbon script in bounties/bounty_e1_simp_carbon_slab.py (3 --planted-defect controls; does not run FEniCS/dolfinx; none of its numbers may be used on a real structure).
- Crossref & Scite [observed: Scite ML citation classification]: Sigmund (2001, DOI 10.1007/s001580050176, 2,786 citing publications; statement tallies: 18 supporting, 1,184 mentioning, 0 contrasting; fetched 2026-11-24) and Roussel (2018, DOI 10.1016/j.cemconres.2018.04.005, 1,330 citing publications; statement tallies: 6 supporting, 544 mentioning, 0 contrasting; fetched 2026-11-29); 0 retractions.

### Open Global Prize Horizon (T2/T3)
- XPRIZE Carbon Removal ($100M, closed April 2025) & IStructE Structural Awards (commissioned built works): any real slab requires licensed engineering, full-scale destructive load tests, and third-party ISO 14040/14044 review.
