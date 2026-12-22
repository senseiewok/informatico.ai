---
name: impedance-quarter-wave-bragg-sieve
description: "Verify Cross-Scale Essay ES.17 (Impedance Mismatch, Quarter-Wave Matching, and Bragg Bandgap Sieves) - single-interface reciprocity, quarter-wave geometric-mean matching Z_m=sqrt(Z_1*Z_2) vs arithmetic-mean trap and half-wave invisibility, periodic N-bilayer Bragg stop-band edge cos^2(delta)<R_single and 32.25x coherent-vs-Stokes gap at N=4, Chebyshev/1D-BVP complex parity, 10 cached DOIs, and 13 pure Lean 4 Prelude theorems."
license: MIT
compatibility: "Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)"
---
# Adding a Layer Can Erase Reflection—or Turn Clear Glass Into a Mirror (`ES.17` · Cross-Scale Essay)

## 1. Safety & Epistemic Boundary Rules
- **Explanation, not a design method or clinical guidance**: This essay and companion skill present an idealized one-dimensional, lossless, dispersionless, normal-incidence linear wave explanation, not an optical, acoustic, ultrasonic, RF, seismic, structural, or clinical design method. None of its illustrative dimensionless impedances (`Z_1 = 1`, `Z_2 = 9`, `Z_m in [0.5, 10]`, `Z_A = 1`, `Z_B in {2, 3, 4}`), phase thicknesses (`delta in [0, pi]`), bilayer counts (`N in [1, 8]`), or illustrative thresholds (`T >= 0.90`, `T_N <= 0.05`) may be used to size, qualify, or inspect real coatings, transducers, rooms, foundations, or clinical hardware.
- **Scope of formal vs. numerical checks**: `ImpedanceBraggSieve.lean` checks discrete integer algebraic identities (`Int`, `DecidableEq`) with cleared denominators and scaled Pythagorean phase weights (`c2 + s2 = D`) in pure Lean 4 Prelude; `verify_essay_impedance_bragg.py` checks rational `fractions.Fraction` kernels, three-way complex parity (direct `2x2` transfer matrix, Chebyshev `U_{N-1}(tau)` closed form with `U_{-1} = 0, U_0 = 1`, and an independent `2(K+1)x2(K+1)` complex Gaussian-elimination 1D boundary-value continuity solver on both symmetric and asymmetric ambients), offline DOI cache presence, and bilingual numeric parity. Neither models oblique incidence, polarization or P-SV mode conversion, attenuation, dispersion, or empirical measurements.

## 2. Essay identity, canonical URLs, and owned artifacts
- **Essay code & slug**: `ES.17` · `impedance-quarter-wave-bragg-sieve` (dated `2026-12-22`, plate `essay17`, instrument `impedance_bragg_sieve`)
- **Canonical URL**: https://informatico.ai/essays/impedance-quarter-wave-bragg-sieve/ (Spanish twin: https://informatico.ai/es-mx/essays/impedance-quarter-wave-bragg-sieve/)
- **Interactive observatory module**: `src/modules/cross-scale-essays.mjs` (`data-cs-instrument="impedance_bragg_sieve"`)
- **Rational wave & 1D BVP kernel module**: `tools/folios/essays/e17_impedance_quarter_wave_bragg_sieve.py`
- **Companion formal specification**: `skills/essays/impedance-quarter-wave-bragg-sieve/ImpedanceBraggSieve.lean` (pure core Lean 4 Prelude, zero external imports, `namespace Informatico.Essays.ES17`)
- **Standalone deterministic verifier**: `python -X utf8 skills/essays/impedance-quarter-wave-bragg-sieve/verify_essay_impedance_bragg.py`
- **Planted-defect knockout check**: `python -X utf8 skills/essays/impedance-quarter-wave-bragg-sieve/verify_essay_impedance_bragg.py --planted-defect` (must exit `1`, including under `python -O`)

## 3. Three coupled analytical & formal-verification gates
1. **Gate 1 — Single-Interface Impedance Mismatch & Reciprocity (`ImpedanceBraggSieve.lean` Theorems 1–5)**:
   - Under the effort convention (`Gamma = (Z_2 - Z_1) / (Z_2 + Z_1)`), `R = Gamma^2`, `T = 4*Z_1*Z_2 / (Z_1 + Z_2)^2`, and `R + T = 1`. Swapping `Z_1 <-> Z_2` preserves `R` and `T` while flipping `Gamma` to `-Gamma`, and scaling both impedances leaves `R` and `T` invariant. Benchmarks: `Z_2/Z_1 = 2` (`R_single = 1/9`), `Z_2/Z_1 = 9` (`R_0 = 16/25`, `T_0 = 9/25`), and `Z_2/Z_1 = 100` (`R = 9801/10201 ~ 0.9608`).
2. **Gate 2 — Quarter-Wave Geometric-Mean Matching vs. Arithmetic-Mean Trap (`ImpedanceBraggSieve.lean` Theorems 6–10)**:
   - Through a lossless slab `(Z_1 | Z_m | Z_2)`, `T_slab(delta) = 4*Z_1*Z_2 / [(Z_1 + Z_2)^2 cos^2(delta) + (Z_m + Z_1*Z_2/Z_m)^2 sin^2(delta)]`. At quarter-wave (`delta = pi/2`), `R = 0` if and only if `Z_m^2 = Z_1*Z_2`, and `Z_m^2*(Z_1 + Z_2)^2 - (Z_m^2 + Z_1*Z_2)^2 = (Z_m^2 - Z_1^2)*(Z_2^2 - Z_m^2)` establishes strict improvement over the bare interface iff `Z_1 < Z_m < Z_2`. Between `Z_1 = 1` and `Z_2 = 9`: `Z_m = 3` gives `T = 1`, arithmetic midpoint `Z_m = 5` gives `T = 225/289 ~ 0.7785` (`R = 64/289 ~ 22.15%`), `Z_m = 10` (`R = 8281/11881`) and `Z_m = 0.5` (`R = 1225/1369`) both worsen bare reflection `16/25`, and half-wave `delta = pi` restores `T = 9/25` identically.
3. **Gate 3 — Periodic `N`-Bilayer Bragg Stack & Incoherent Stokes Gap (`ImpedanceBraggSieve.lean` Theorems 11–13)**:
   - For equal-phase bilayers `(Z_A, Z_B)^N` in symmetric ambient `Z_0`, Floquet half-trace `tau(delta) = 1 - [(Z_A + Z_B)^2 / (2*Z_A*Z_B)] sin^2(delta)` enters the stop band (`tau < -1`) iff `cos^2(delta) < [(Z_A - Z_B)/(Z_A + Z_B)]^2 = R_single(Z_A, Z_B)`. At `delta = pi/2`, `Z_0` cancels identically and `T_N(pi/2) = 4*(Z_A*Z_B)^(2N) / (Z_A^(2N) + Z_B^(2N))^2`. For `(Z_A = 1, Z_B = 2, Z_0 = 1)` at `N = 4` (`8` active interfaces), coherent `T_4 = 1024/66049 ~ 0.01550` (`R_4 ~ 98.45%`) vs. incoherent Stokes `T_Stokes = 1/2` (`66049/2048 ~ 32.25x` overestimate), while half-wave `delta = pi` gives coherent `T_4 = 1`.

## 4. Primary Crossref DOIs verified offline (`10 / 10` cached)
| Source ID | Reference | DOI |
| --- | --- | --- |
| `ES17-GRANQVIST1981` | Granqvist & Hjortsberg (1981), *Journal of Applied Physics* | https://doi.org/10.1063/1.329270 |
| `ES17-COOK1982` | Cook & Torrance (1982), *ACM Transactions on Graphics* | https://doi.org/10.1145/357290.357293 |
| `ES17-CHAN2006` | Chan et al. (2006), *Engineering Structures* | https://doi.org/10.1016/j.engstruct.2005.09.018 |
| `ES17-FANG2006` | Fang et al. (2006), *Nature Materials* | https://doi.org/10.1038/nmat1644 |
| `ES17-SNIEDER2006` | Snieder (2006), *Pure and Applied Geophysics* | https://doi.org/10.1007/s00024-005-0026-6 |
| `ES17-HALDANE2008` | Haldane & Raghu (2008), *Physical Review Letters* | https://doi.org/10.1103/physrevlett.100.013904 |
| `ES17-WANG2009` | Wang et al. (2009), *Nature* | https://doi.org/10.1038/nature08293 |
| `ES17-RAMAN2014` | Raman et al. (2014), *Nature* | https://doi.org/10.1038/nature13883 |
| `ES17-SHI2015` | Shi et al. (2015), *Science* | https://doi.org/10.1126/science.aab3564 |
| `ES17-YANG2017` | Yang & Sheng (2017), *Annual Review of Materials Research* | https://doi.org/10.1146/annurev-matsci-070616-124032 |
