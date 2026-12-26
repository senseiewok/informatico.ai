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
- **Proof harness (computes the reference results; supports --planted-defect)**: `python bounties/bounty_p1_surface_code_femoco.py`
- **Primary Scite Anchor DOI**: https://doi.org/10.1103/PhysRevA.86.032324 (Scite Report: https://scite.ai/reports/10.1103/PhysRevA.86.032324)

## 2. Falsification Rules
1. Sub-Threshold Suppression Invariant: In this scaling model, exponential suppression with increasing odd distance d requires p_phys < p_th = 0.01; at p_phys ≥ p_th, widening the lattice fails the sub-threshold condition.
2. Per-Round Error Ceiling: This folio's worked example requires per-round logical error P_L < 10⁻¹²; at p_phys = 0.001 and d = 27, P_L = 3.00 × 10⁻¹⁶ clears the ceiling by more than three orders of magnitude.
3. Physical Qubit Footprint Conservation: With n_data_tiles ≥ 1 and n_factory_tiles ≥ 1, total physical qubits scale as Q_phys = 2 × (n_data_tiles + n_factory_tiles) × d² = 2 × 294 × 27² = 428,652 at the reference layout.

## 3. 4-Stage Formal Proof & Benchmark Mechanism
- Stage 1: Active-Space Problem Framing (External PySCF Context) — In electronic-structure workflows, packages such as PySCF extract the 54-electron, 54-orbital FeMoCo active-space integrals for qubitized walk operators (not executed by this folio's Python script).
- Stage 2: Threshold Scaling Context (External Stim / Fowler Model) — Stabilizer simulators such as Stim sample syndrome circuits; this harness evaluates the ratio (p_phys / p_th) from the formula in Fowler et al. (2012), which is 0.10 at p_phys = 10⁻³ with this page’s rounded p_th = 10⁻² (the paper reports 0.57%).
- Stage 3: Code Distance Selection for Deep Toffoli Circuits — Choose odd code distance d = 27 so the exponent (d+1)/2 = 14 drives P_L = 0.03 × 10⁻¹⁴ = 3.00 × 10⁻¹⁶ below this folio's 10⁻¹² per-round logical error ceiling.
- Stage 4: Illustrative Tile & Magic-State Footprint — Sum this folio's illustrative 114 logical data/routing tiles and 180 magic-state distillation tiles (294 tiles × 2d² = 428,652 physical qubits).

## 4. Reference Results Computed by the Harness (T0/T1)
- **Logical Error / Round P_L**: `3.00 × 10⁻¹⁶ (at d = 27, p = 0.001)`
- **Active-Volume Logical Tiles**: `294 tiles (114 data + 180 factory)`
- **Total Physical Qubit Footprint**: `428,652 physical qubits`
- **Verifier Verdict (Worked Example)**: `PASS · FAULT-TOLERANT REGIME`

## 5. Exact T0–T3 Truth Boundary
### Verified in Repository Today (T0/T1)
- Zero-dependency surface-code scaling and illustrative tile-footprint model in bounties/bounty_p1_surface_code_femoco.py (< 0.05s runtime), with strict input validation and --planted-defect negative controls.
- Evaluates Fowler et al. (2012)'s phenomenological formula P_L = 0.03 (p_phys / p_th)^((d+1)/2) and Q_phys = 2 (N_data + N_factory) d²; the 114 + 180 tile layout is this folio's illustrative choice, not a figure taken from Reiher et al. (2017). The script does not run Stim, PySCF, PyMatching, or Lean 4.
- Suitable as an open educational resource-estimation example, for instance for Unitary Foundation's Metriq.info registry.

### Open Global Prize Horizon (T2/T3)
- XPRIZE Quantum Applications ($5M purse; Wildcard registration closed in March 2026): Only the 12 Phase I and Wildcard finalists remain eligible to compete in the competition itself; this page stands as a reference resource study.
- Active open participation routes: Submit rolling Unitary Foundation microgrant proposals (up to $4,000 via unitary.foundation/grants/), log reproducible benchmarks directly at metriq.info, or contribute open issues/PRs to quantumlib/Stim and pyscf/pyscf (annual unitaryHACK 2026 ran 3–17 June 2026).
