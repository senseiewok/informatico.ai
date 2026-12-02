---
name: reading-machine-checked-proof
description: AI-agnostic formal verification skill for inspecting Lean 4 proofs using the six reading moves: lemma knockouts, #print axioms labels, truncating-Nat statement checks, Challenge.lean reading, second kernels, and comparator sealing.
license: MIT
compatibility: Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)
---
# Reading a Machine-Checked Proof (Folio M.12)

A plain-text companion to the essay at https://informatico.ai/math/m12/ (`M.12 · Reading a Machine-Checked Proof & Lean 4 Audit`, `REV 1.2`, redated `2026-12-01`).

## The governing relation
`Γ ⊢ t : P (kernel) · axioms(P) ⊆ {propext, Classical.choice, Quot.sound} · comparator(P_proved, P_sealed)`

## Rules the essay derives
1. Always distinguish what a machine checker accepts (the formal statement typed into Challenge.lean under Lean’s axioms) from human mathematical understanding or journal peer review.
2. Treat propext, Classical.choice, and Quot.sound as Lean’s three standard axioms, flag sorryAx and <decl>._native.<tactic>.ax_* in red, and label any other author-declared axiom in amber.
3. Quote repository metrics (60,475 modules, 29,511 theorems, 1,052,234 declarations) strictly from the pinned commit and state plainly whether the site rebuilt the repository or only inspected its files.

## How it works, in four stages
- Stage 1 (Walkthrough of What the Fermat Proof Did): Starting from a hypothetical integer solution a^n + b^n = c^n (n ≥ 3), Gerhard Frey (1986) attached a special elliptic curve whose symmetries Jean-Pierre Serre (1987) and Kenneth Ribet (1990) linked conditionally to modular forms at level 2, where none exist. Andrew Wiles and Richard Taylor (1995, DOI 10.2307/2118559 & 10.2307/2118560) supplied modularity for semistable curves over the rationals, and Henri Darmon, Fred Diamond, and Richard Taylor wrote the exposition that the Lean 4 project largely follows on top of Mathlib, Imperial College London FLT, and flt-regular.
- Stage 2 (Dependency Knockouts & Axiom Ingredient Labels): Removing an upstream lemma stepA in a toy Lean chain triggers a compile error on stepB while leaving downstream stepC without an error on its own line—yet Lean quietly attaches the red gap axiom sorryAx to stepC. Reading #print axioms reveals whether a theorem rests solely on Lean’s standard axioms (propext, Classical.choice, Quot.sound), an author-declared assumption, native compiled code, or a silent sorryAx gap.
- Stage 3 (Statement Semantics & Natural-Number Traps): A zero-axiom label says nothing about whether the formal statement says what a human intended. On Lean’s natural numbers (0, 1, 2, …), subtraction stops at zero, so x − 5 = 0 holds for every x from 0 through 5—letting Lean accept an existential witness x = 3 for a theorem that looks like x = 5 on paper unless a human reads the statement file.
- Stage 4 (Sealed Statement Comparison & Independent Kernels): To prevent a sprawling 60,475-module proof tree from hiding a tweaked theorem or a checker bug, comparator (now lake comparator) matches the proved theorem binder for binder against an 868-byte sealed Challenge.lean file, while independent kernels such as nanoda, lean4lean, con-leche, and con-ron replay every declaration through separate checker code.

## Reference values stated in the essay
- **Challenge.lean Inspection Target**: `868 bytes (pinned commit 6e837e753555)`
- **Fermat Lean Tree (README)**: `60,475 modules · 29,511 theorems (not rebuilt here)`
- **Second Kernel nanoda (README)**: `1,052,234 declarations replayed`
- **Standard Lean Axioms**: `propext, Classical.choice, Quot.sound`

## What is and is not checked
The reference values above are stated in the essay. No script in this repository recomputes them yet, so treat them as the essay's claims and check them against the primary source before relying on them.

## Primary source
- https://doi.org/10.2307/2118559 (Scite report: https://scite.ai/reports/10.2307/2118559)
- What the essay compares against: Challenge.lean 868 bytes · 60,475 modules · 29,511 theorems · 1,052,234 declarations (repository README; not rebuilt by this site)

## Recent research context
- **From One 868-Byte Statement to Four Independent Lean Kernels**: Between August and November 2026, Lean 4 formalizations across Fermat’s Last Theorem, zeta zeros (arXiv:2608.13637), 3SUM–APSP (arXiv:2610.06783), and the Riemann Hypothesis motivated Lean 4.35.0’s multi-kernel checker (lake check --paranoid) combining nanoda, lean4lean, con-leche, and con-ron alongside sealed Challenge.lean comparisons.
