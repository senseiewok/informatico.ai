---
name: damping-paradox-resonance-sieve
description: "Verify Cross-Scale Essay ES.16 (More Friction Can Amplify Shake) - Kelvin-Voigt 1-DOF transmissibility crossover at r=sqrt(2) and 17.51x high-frequency damping penalty at r=3, single-port critical coupling A=4*gamma_i*gamma_r/(gamma_i+gamma_r)^2 with reflection phase flip, 2-DOF Den Hartog fixed-point damping invariance H_1^2=1+2/mu with 2x2 complex and RK4 ODE cross-checks, 10 cached Crossref DOIs, and 12 core Lean 4 Prelude theorems."
license: MIT
compatibility: "Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)"
---
# More Friction Can Amplify Shake: High-Frequency Crossover, Critical Coupling, and Tuned-Absorber Fixed Points (`ES.16` · Cross-Scale Essay)

## 1. Safety & Epistemic Boundary Rules
- **Explanation, not a design method or clinical guidance**: This essay and companion skill present an idealized linear mathematical explanation, not a structural, seismic-bearing, tuned-mass-damper, acoustic-panel, or clinical design method. None of its illustrative dimensionless numbers (frequency ratio `r in [0.40, 3.50]`, damping ratio `zeta in [0.10, 1.50]`, decay-rate ratio `gamma_i/gamma_r in [1/9, 9]`, absorber damping `zeta_2 in [0.02, 2.00]`, mass ratio `mu = 0.1`, or illustrative thresholds `T^2 <= 0.25` and `A >= 0.75`) may be used to size, qualify, or inspect a real building, bridge, bearing, room, or medical device.
- **Scope of formal vs. numerical checks**: `DampingResonanceSieve.lean` checks discrete integer algebraic identities (`Int`, `DecidableEq`) with cleared denominators in pure Lean 4 Prelude; `verify_essay_damping_resonance.py` checks rational `fractions.Fraction` kernels, an independent 2x2 complex linear solver, independent 4th-order Runge–Kutta (RK4) transient ODE integration with quadrature demodulation, offline DOI cache presence, and bilingual numeric parity. Neither models nonlinear hysteretic bearings, grazing acoustic flow, multi-mode coupling, or empirical field measurements.

## 2. Essay identity, canonical URLs, and owned artifacts
- **Essay code & slug**: `ES.16` · `damping-paradox-resonance-sieve` (dated `2026-12-19`, plate `essay16`, instrument `damping_resonance_sieve`)
- **Canonical URL**: https://informatico.ai/essays/damping-paradox-resonance-sieve/ (Spanish twin: https://informatico.ai/es-mx/essays/damping-paradox-resonance-sieve/)
- **Interactive observatory module**: `src/modules/cross-scale-essays.mjs` (`data-cs-instrument="damping_resonance_sieve"`)
- **Rational vibration & ODE kernel module**: `tools/folios/essays/e16_damping_paradox_resonance_sieve.py`
- **Companion formal specification**: `skills/essays/damping-paradox-resonance-sieve/DampingResonanceSieve.lean` (pure core Lean 4 Prelude, zero external imports, `namespace Informatico.Essays.ES16`)
- **Standalone deterministic verifier**: `python -X utf8 skills/essays/damping-paradox-resonance-sieve/verify_essay_damping_resonance.py`
- **Planted-defect knockout check**: `python -X utf8 skills/essays/damping-paradox-resonance-sieve/verify_essay_damping_resonance.py --planted-defect` (must exit `1`, including under `python -O`)

## 3. Three coupled analytical & formal-verification gates
1. **Gate 1 — Kelvin–Voigt 1-DOF Transmissibility Crossover at `r = sqrt(2)` (`DampingResonanceSieve.lean` Theorems 1–4)**:
   - With `T^2(r, zeta) = [1 + (2*zeta*r)^2] / [(1 - r^2)^2 + (2*zeta*r)^2]`, `T^2 - 1 = r^2*(2 - r^2)/D` vanishes at `r = sqrt(2)` for every `zeta > 0`, and `dT^2/d(zeta^2) = 4*r^4*(r^2 - 2)/D^2` turns strictly positive above `r = sqrt(2)`. At `r = 3`, raising `zeta` from `1/10` (`T^2 = 34/1609`, `T ~ 0.1454`) to `1` (`T^2 = 37/100`, `T ~ 0.6083`) increases transmitted amplitude `4.18x` and transmitted power `59533/3400 ~ 17.51x`, cross-checked to `< 2e-4` by RK4 transient quadrature.
2. **Gate 2 — Single-Port Critical Coupling & Reflection Phase Flip (`DampingResonanceSieve.lean` Theorems 5–7)**:
   - On resonance (`Delta = 0`), `A(gamma_i, gamma_r) = 4*gamma_i*gamma_r / (gamma_i + gamma_r)^2 = 1 - [(gamma_i - gamma_r)/(gamma_i + gamma_r)]^2 <= 1`, with equality if and only if `gamma_i = gamma_r`. Raising internal friction ninefold (`gamma_i = 9, gamma_r = 1`) drops `A` to `9/25 = 0.36` (`16/25 = 0.64` reflected, `Gamma = -4/5`). Swapping `(9, 1) <-> (1, 9)` leaves `A = 9/25` unchanged while flipping `Gamma` from `-4/5` to `+4/5`.
3. **Gate 3 — 2-DOF Den Hartog Fixed-Point Invariance at `f = 1/(1 + mu)` (`DampingResonanceSieve.lean` Theorems 8–12)**:
   - At optimal tuning `f = 1/(1 + mu)` with `zeta_2 = c_2/(2*m_2*omega_2)`, every damping curve passes through both fixed points `r_{P,Q}^2 = (1/(1 + mu))*(1 -/+ sqrt(mu/(2 + mu)))` at `H_1^2 = 1 + 2/mu` (`21` for `mu = 1/10`), setting `sqrt(1 + 2/mu)` as a strict lower bound on `max_r H_1(r)`. Both `zeta_2 = 0` (split undamped poles `lambda_pm` with `lambda_+*lambda_- = 1/(1 + mu)^2`) and locked `zeta_2 -> inf` (`r_lock^2 = 1/(1 + mu)`) diverge; moderate damping at `zeta_opt = sqrt(3*mu/(8*(1 + mu)))` caps the peak at `4.5902` (`4.6452` at `zeta_2 = 0.20`), cross-checked by independent 2x2 complex inversion and 4-state RK4 transient integration.

## 4. Primary Crossref DOIs verified offline (`10 / 10` cached)
| Source ID | Reference | DOI |
| --- | --- | --- |
| `ES16-ROBINSON1982` | Robinson (1982), *Earthquake Engineering & Structural Dynamics* | https://doi.org/10.1002/eqe.4290100408 |
| `ES16-STINSON1991` | Stinson (1991), *Journal of the Acoustical Society of America* | https://doi.org/10.1121/1.400379 |
| `ES16-MASON1995` | Mason & Weitz (1995), *Physical Review Letters* | https://doi.org/10.1103/physrevlett.74.1250 |
| `ES16-SMITH2002` | Smith (2002), *IEEE Transactions on Automatic Control* | https://doi.org/10.1109/tac.2002.803532 |
| `ES16-FANG2006` | Fang et al. (2006), *Nature Materials* | https://doi.org/10.1038/nmat1644 |
| `ES16-LAZAR2014` | Lazar, Neild & Wagg (2014), *Earthquake Engineering & Structural Dynamics* | https://doi.org/10.1002/eqe.2390 |
| `ES16-ROMERO2016` | Romero-García et al. (2016), *Scientific Reports* | https://doi.org/10.1038/srep19519 |
| `ES16-YANG2017` | Yang & Sheng (2017), *Annual Review of Materials Research* | https://doi.org/10.1146/annurev-matsci-070616-124032 |
| `ES16-DANIA2024` | Dania et al. (2024), *Physical Review Letters* | https://doi.org/10.1103/physrevlett.132.133602 |
| `ES16-AGAFONOVA2026` | Agafonova et al. (2026), *Communications Physics* | https://doi.org/10.1038/s42005-026-02514-w |
