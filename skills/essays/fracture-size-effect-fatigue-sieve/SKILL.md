---
name: essay-es23-fracture-size-effect-fatigue-sieve
description: Standalone deterministic verifier and pure Lean 4 Prelude companion for Informatico.ai Cross-Scale Essay ES.23 (Inglis-Kirsch stress concentration, Griffith-Bazant Type-2 size effect, Stage-II Paris-Erdogan fatigue life, and Feddersen finite-width quadrature).
license: MIT
compatibility: Python 3.10+ stdlib only (zero network calls); optional Lean 4.37+ Prelude (zero external imports).
---

# Cross-Scale Essay ES.23 · Fracture, Size Effect & Fatigue-Life Sieves

## Non-Design Structural & Clinical Boundary (Read First)

This skill is an **educational mathematical explanation and deterministic verification kit**, **not** a structural design method, fatigue inspection code, or clinical reference. None of the dimensionless stress-concentration factors, Bažant Type-2 ratios, or Paris–Erdogan cycle numbers may be used on a real bridge, aircraft, pressure vessel, building, or patient. Real structures require qualified engineering codes, crack-tip plasticity, variable-amplitude load spectra, corrosion/R-curve data, and inspection uncertainty modeling.

## What the Three Gates Check

1. **Gate 1 — Inglis–Kirsch Uniaxial Stress Concentration (`K_t = 1 + 2r`):**
   - Infinite linear-elastic plate under uniaxial remote tension perpendicular to an elliptical hole of aspect ratio `r = a/b = sqrt(a/rho) > 0` (`r = 1 -> K_t = 3`; `r = 4 -> K_t = 9`; equibiaxial circular hole gives `K_t = 2`).
   - Planted defect (`--defect-gate gate1`): sets `K_t = 1`, falsely passing a `4:1` notch under nominal `sigma_nom / sigma_u = 1/5` (`9/5 > 1`).
2. **Gate 2 — Griffith Energy Release & Bažant Type-2 Size Effect (`(sigma_N / f_0)^2 = 1 / (1 + D/D_0)`):**
   - Griffith dimensionless release `G / G_c = (sigma / sigma_0)^2 * (a / a_0)` (`E' = E` plane stress or `E/(1 - nu^2)` plane strain; `G_c = 2*gamma` ideal brittle cost).
   - Bažant Type-2 law for geometrically similar notched/cracked bodies (`a_0 / D = const`), strictly below both asymptotes with crossover `1/sqrt(2) ~ 0.7071` (`-29.29%` knockdown vs naive `min(1, 1/sqrt(beta))`) at `D = D_0`.
   - Planted defect (`--defect-gate gate2`): replaces Bažant with `min(1, 1/sqrt(beta))`, falsely passing `D = D_0` against `0.80`.
3. **Gate 3 — Stage-II Paris–Erdogan Fatigue Life & Feddersen Finite-Width Quadrature:**
   - Constant-amplitude Stage-II regime (`Delta K_th < Delta K < K_c`, `R >= 0`), `m`-specific `N_ref`.
   - Exact rational `m = 4` closed form `N_f / N_ref,4 = (1/s^4) * (1/a_i - 1/a_c)`: `+25%` stress (`s = 5/4`) cuts life to `256/625 = 40.96%` (`-59.04%`), `2x` stress cuts life `16x`, and halving `a_i` adds `20x` more life than doubling `a_c` at `(1/10, 1)`.
   - Independent log-space (`x = ln a`) composite Simpson and midpoint quadrature across `m in {2, 3, 4}` (explicit `m = 2` log branch `ln(a_c/a_i)`) and empirical Feddersen secant correction `Y(u) = sqrt(sec(pi*u/2))` with `u = 2*a/W <= 0.70`.
   - Planted defect (`--defect-gate gate3`): substitutes linear `1/s` stress scaling, falsely passing `s = 5/4` against the `50%` floor.

## Run Locally

```bash
python -X utf8 skills/essays/fracture-size-effect-fatigue-sieve/verify_essay_fracture_fatigue.py --require-lean
python -O -X utf8 skills/essays/fracture-size-effect-fatigue-sieve/verify_essay_fracture_fatigue.py --planted-defect --defect-gate gate1
python -O -X utf8 skills/essays/fracture-size-effect-fatigue-sieve/verify_essay_fracture_fatigue.py --planted-defect --defect-gate gate2
python -O -X utf8 skills/essays/fracture-size-effect-fatigue-sieve/verify_essay_fracture_fatigue.py --planted-defect --defect-gate gate3
```

## Pure Lean 4 Companion

`FractureSizeFatigueSieve.lean` compiles in pure Lean 4 Prelude (`0` external imports, `0` axioms, `0` `sorry`) with `15` public theorems covering SI squared fracture dimensions (`K_I^2 = G * E'`), Inglis–Kirsch monotonicity, Griffith scaling, Bažant strict harmonic bounds, non-vacuous `1/sqrt(2)` in `Z[sqrt(2)]`, Paris `m = 4` cliff and initial-flaw dominance, Feddersen reduction sign, and Litster's (1975) 2D lipid-pore linear tension scaling `r_c = gamma / sigma`.
