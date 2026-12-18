---
name: bounty-b02-surface-code-femoco
description: Governing law, 4-stage proof spine, and T0-T3 truth boundary for B.02 (BOUNTY-P1), $5M XPRIZE Quantum Applications & Unitary Foundation — Surface-Code Thresholds & FeMoCo Catalysis. The proof harness is bounties/bounty_p1_surface_code_femoco.py.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# $5M XPRIZE Quantum Applications & Unitary Foundation: Surface-Code Thresholds & FeMoCo Catalysis (B.02 · BOUNTY-P1)

## 1. Governing Law, Prize Registry & Canonical URL
- **Bounty Folio**: `B.02` (`BOUNTY-P1` · `REV 1.3`, Redated `2026-11-15`)
- **Canonical URL**: https://informatico.ai/bounties/b02/ (Spanish: https://informatico.ai/es-mx/bounties/b02/)
- **Prize / Challenge**: GRAND CHALLENGE B.02 (P-1) · XPRIZE FINALISTS-ONLY + UNITARY MICROGRANTS
- **Official Registry**: [Metriq.info Quantum Benchmark Registry (Self-Service)](https://metriq.info/)
- **Governing Equation**: `P_L = 0.03 (p_phys / p_th)^((d+1)/2) · Q_phys = 2 · N_tiles · d² (d = 27 ⇒ P_L = 3.00 × 10⁻¹⁶)`
- **Proof harness (computes the reference results; no planted-defect mode yet)**: `python bounties/bounty_p1_surface_code_femoco.py`
- **Primary Scite Anchor DOI**: https://doi.org/10.1103/PhysRevA.86.032324 (Scite Report: https://scite.ai/reports/10.1103/PhysRevA.86.032324)

## 2. Falsification Rules
1. Sub-Threshold Suppression Invariant: Fault-tolerant exponential suppression holds if and only if p_phys < p_th = 0.01; at p_phys ≥ p_th, increasing code distance d degrades rather than improves logical fidelity.
2. Deep-Circuit Survival Ceiling: Simulating FeMoCo's 10¹⁰ Toffoli/T gates requires per-round logical error P_L < 10⁻¹²; at p_phys = 0.001 and d = 27, P_L = 3.00 × 10⁻¹⁶ passes with >3 orders of magnitude margin.
3. Physical Qubit Footprint Conservation: Total physical qubits scale strictly as Q_phys = 2 × (N_data + N_factory) × d² = 2 × 294 × 27² = 428,652.

## 3. 4-Stage Formal Proof & Benchmark Mechanism
- Stage 1: PySCF Active-Space Hamiltonian & Qubitization — Extract the 54-electron, 54-orbital FeMoCo active-space integrals in PySCF and compress the Coulomb tensor via tensor hypercontraction (THC) for qubitized walk operators.
- Stage 2: Syndrome Extraction & Threshold Scaling in Stim — Sample stabilizer circuits at physical gate error p_phys = 10⁻³ against threshold p_th = 10⁻², achieving per-round suppression factor (p_phys / p_th) = 0.10.
- Stage 3: Code Distance Selection for Deep Toffoli Circuits — Choose odd code distance d = 27 so the exponent (d+1)/2 = 14 drives P_L = 0.03 × 10⁻¹⁴ = 3.00 × 10⁻¹⁶ below the 10⁻¹² deep-circuit survival ceiling.
- Stage 4: Active-Volume Tile & Magic-State Footprint — Sum 114 logical data/routing tiles and 180 magic-state distillation tiles (294 tiles × 2d² = 428,652 physical qubits).

## 4. Reference Results Computed by the Harness (T0/T1)
- **Logical Error / Round P_L**: `3.00 × 10⁻¹⁶ (at d = 27, p = 0.001)`
- **Active-Volume Logical Tiles**: `294 tiles (114 data + 180 factory)`
- **Total Physical Qubit Footprint**: `428,652 physical qubits`
- **Verifier Verdict (Worked Example)**: `PASS · FAULT-TOLERANT REGIME`

## 5. Exact T0–T3 Truth Boundary
### Verified in Repository Today (T0/T1)
- Zero-dependency surface-code threshold and FeMoCo active-volume resource estimator in bounties/bounty_p1_surface_code_femoco.py (< 0.05s runtime).
- Re-evaluates the Fowler et al. (2012) logical error scaling formula; the 114 + 180 tile layout is this folio's illustrative choice, not a figure taken from Reiher et al. (2017).
- Suitable as an open educational resource-estimation example, for instance for Unitary Foundation's Metriq.info registry.

### Open Global Prize Horizon (T2/T3)
- XPRIZE Quantum Applications ($5M purse, closed to new entrants May 2026): Only the 12 Phase I and Wildcard finalists remain eligible to compete in the competition itself; this page stands as a reference resource study.
- Active open participation routes: Submit rolling Unitary Foundation microgrant proposals (up to $4,000 via unitary.foundation/grants/), log reproducible benchmarks directly at metriq.info, or contribute open issues/PRs to quantumlib/Stim and pyscf/pyscf (annual unitaryHACK 2026 ran 3–17 June 2026).
