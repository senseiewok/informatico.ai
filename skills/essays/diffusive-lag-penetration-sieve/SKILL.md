---
name: diffusive-lag-penetration-sieve
description: "Verify Cross-Scale Essay ES.15 (Steady Resistance Is Not Arrival Time) - parabolic L^2/(6D) time lag, super-additive two-layer laminate lag and 9:1 stored-mass reversal asymmetry, activity-based Crank-Nicolson finite-volume PDE cross-check, reaction-diffusion Thiele 1/cosh(phi) sieve with ghost-point Thomas FD, 10 cached Crossref DOIs, and 11 core Lean 4 Prelude theorems."
license: MIT
compatibility: "Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)"
---
# Steady Resistance Is Not Arrival Time: Square-Length Lag, Two-Layer Storage Asymmetry, and Reaction–Diffusion Sieves (`ES.15` · Cross-Scale Essay)

## 1. Safety & Epistemic Boundary Rules
- **Explanation, not a design method or clinical guidance**: This essay and companion skill present a mathematical and physical explanation, not a concrete-cover durability standard, geotechnical slope-warning procedure, building-envelope hygrothermal code, or clinical dosing method. None of its illustrative dimensionless numbers (lengths `L in [0.5, 4]`, layer resistances and capacities `1` and `9`, Thiele modulus `phi in [0, 5]`, or illustrative thresholds `0.25` and `0.10`) may be used to size, qualify, or inspect a real structure, slope, wall, or treatment.
- **Scope of formal vs. numerical checks**: `DiffusiveLagSieve.lean` checks discrete integer and natural-number algebraic identities (`Int`, `Nat`, `DecidableEq`) with cleared denominators in pure Lean 4 Prelude; `verify_essay_diffusive_lag.py` checks rational `fractions.Fraction` kernels, Fourier cumulative flux series, independent activity-based Crank–Nicolson finite-volume PDE stepping, independent 2nd-order ghost-point Thomas finite differences, offline DOI cache presence, and bilingual numeric parity. Neither models time-varying aging diffusivity `D(t)`, convection, swelling, nonlinear sorption, or empirical durability measurements.

## 2. Essay identity, canonical URLs, and owned artifacts
- **Essay code & slug**: `ES.15` · `diffusive-lag-penetration-sieve` (dated `2026-12-18`, plate `essay15`, instrument `diffusive_lag_sieve`)
- **Canonical URL**: https://informatico.ai/essays/diffusive-lag-penetration-sieve/ (Spanish twin: https://informatico.ai/es-mx/essays/diffusive-lag-penetration-sieve/)
- **Interactive observatory module**: `src/modules/cross-scale-essays.mjs` (`data-cs-instrument="diffusive_lag_sieve"`)
- **Rational transport & PDE kernel module**: `tools/folios/essays/e15_diffusive_lag_sieve.py`
- **Companion formal specification**: `skills/essays/diffusive-lag-penetration-sieve/DiffusiveLagSieve.lean` (pure core Lean 4 Prelude, zero external imports, `namespace Informatico.Essays.ES15`)
- **Standalone deterministic verifier**: `python -X utf8 skills/essays/diffusive-lag-penetration-sieve/verify_essay_diffusive_lag.py`
- **Planted-defect knockout check**: `python -X utf8 skills/essays/diffusive-lag-penetration-sieve/verify_essay_diffusive_lag.py --planted-defect` (must exit `1`, including under `python -O`)

## 3. Four coupled analytical & formal-verification pillars
1. **Parabolic `L^2 / (6 D)` Time Lag vs. Linear-Thickness Fallacy (`DiffusiveLagSieve.lean` Theorems 1–3)**:
   - For a rigid 1D Fickian slab with constant diffusivity `D = 1` and reference `L_0 = 2` (`t_L = 2/3`), halving thickness to `L = 1` cuts `t_L` to `1/6` (`1/4` of reference; linear proxy `1/3` overpredicts by `2x`), quartering to `L = 1/2` cuts `t_L` to `1/24` (`4x` linear overprediction), and doubling to `L = 4` multiplies `t_L` by `4` to `8/3`.
2. **Two-Layer Composite Laminate Super-Additivity & 9:1 Stored-Mass Reversal (`DiffusiveLagSieve.lean` Theorems 4–8)**:
   - Under unit boundary activity drop (`Delta p = 1`) with continuous chemical activity `p = c / S` across the interface, `t_L(1,2) = t_L1 + t_L2 + R_1*R_2*(C_1 + C_2) / [3*(R_1 + R_2)]` is strictly super-additive for positive parameters and invariant under layer reversal `1 <-> 2`. By contrast, steady stored mass flips by `M_eq(1->2) - M_eq(2->1) = (C_1*R_2 - C_2*R_1) / (R_1 + R_2)`. For sponge `(1, 9)` and barrier `(9, 1)`, both orientations share `R_tot = 10` and `t_L = 6` (`2x` the naive sum `3`), while `M_eq` shifts from `9` (sponge upstream) to `1` (barrier upstream).
3. **Independent Activity-Based Crank–Nicolson PDE Cross-Check (`solve_laminate_crank_nicolson`)**:
   - Solves `S(x) dp/dt = d/dx(D(x) S(x) dp/dx)` directly in activity `p` with harmonic interface transmissibility and 4 Rannacher Backward-Euler startup quarter-steps, reproducing both `t_L = 6` (invariant under reversal) and `M_eq = 9` vs. `1`.
4. **Reaction–Diffusion Thiele Screening & Ghost-Point Thomas FD (`DiffusiveLagSieve.lean` Theorems 9–11)**:
   - On `[0, L]` with `C(0) = C_0` and `C'(L) = 0`, `f_wall(phi) = 1 / cosh(phi) <= 24 / (24 + 12*phi^2 + phi^4)` and `eta(phi) = tanh(phi) / phi`. At `phi = 4`, `f_wall(4) ~ 0.0366` and the 4th-order Taylor upper bound `24/472 = 3/59 < 1/10`, cross-checked to `< 1e-5` by a 2nd-order ghost-point Thomas tridiagonal finite-difference solver.

## 4. Primary Crossref DOIs verified offline (`10 / 10` cached)
| Source ID | Reference | DOI |
| --- | --- | --- |
| `ES15-LUCAS1918` | Lucas (1918), *Kolloid-Zeitschrift* | https://doi.org/10.1007/bf01461107 |
| `ES15-WASHBURN1921` | Washburn (1921), *Physical Review* | https://doi.org/10.1103/physrev.17.273 |
| `ES15-BIOT1941` | Biot (1941), *Journal of Applied Physics* | https://doi.org/10.1063/1.1712886 |
| `ES15-COLLEPARDI1972` | Collepardi, Marcialis & Turriziani (1972), *J. Am. Ceram. Soc.* | https://doi.org/10.1111/j.1151-2916.1972.tb13424.x |
| `ES15-RICE1976` | Rice & Cleary (1976), *Reviews of Geophysics* | https://doi.org/10.1029/rg014i002p00227 |
| `ES15-AMSDEN1999` | Amsden (1999), *Macromolecules* | https://doi.org/10.1021/ma980922a |
| `ES15-IVERSON2000` | Iverson (2000), *Water Resources Research* | https://doi.org/10.1029/2000wr900090 |
| `ES15-STEWART2003` | Stewart (2003), *Journal of Bacteriology* | https://doi.org/10.1128/jb.185.5.1485-1491.2003 |
| `ES15-LUPING2007` | Tang Luping & Gulikers (2007), *Cement and Concrete Research* | https://doi.org/10.1016/j.cemconres.2007.01.006 |
| `ES15-LAI2009` | Lai, Wang & Hanes (2009), *Advanced Drug Delivery Reviews* | https://doi.org/10.1016/j.addr.2008.11.002 |
