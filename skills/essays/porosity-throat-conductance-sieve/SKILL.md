---
name: porosity-throat-conductance-sieve
description: "Verify Cross-Scale Essay ES.14 (Average Porosity Is Not Flow) - rational series-parallel Wiener bounds, idealized Hagen-Poiseuille r^4 bottleneck throats, 4-node Kirchhoff graph Laplacians, Fiedler connectivity, 1D thermal-bridge duality, 10 cached Crossref DOIs, and 11 core Lean 4 Prelude theorems."
license: MIT
compatibility: "Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)"
---
# Average Porosity Is Not Flow: Bottleneck Throats, Series–Parallel Bounds, and Kirchhoff Resistance Sieves (`ES.14` · Cross-Scale Essay)

## 1. Safety & Epistemic Boundary Rules
- **Explanation, not a design method or clinical guidance**: This essay and companion skill present a mathematical and physical explanation, not a hydraulic, structural, geotechnical, thermal, or clinical design method. None of its illustrative numbers (such as the assumed tube radii `r1 = 2`, `r2 in [0, 2]`, conductance floor `8.0`, or thermal flux budget `1.50`) may be used to size, qualify, or inspect a real pipe, wall, building envelope, soil slope, or treatment.
- **Scope of formal vs. numerical checks**: `PorosityThroatSieve.lean` checks discrete integer identities (`Int`, `Bool`) with cleared denominators in Lean 4 Prelude; `verify_essay_porosity_throat.py` checks rational `fractions.Fraction` Wiener and Kirchhoff nodal row reduction, BFS `s-t` connectivity, Jacobi Fiedler eigenvalues `lambda_2(L)`, and bilingual prose/table parity; neither models entrance/contraction/Sampson hydraulic losses, 2D/3D thermal spreading, or empirical permeability measurements.

## 2. Essay identity, canonical URLs, and owned artifacts
- **Essay code & slug**: `ES.14` · `porosity-throat-conductance-sieve` (dated `2026-12-01`, plate `essay14`, instrument `conductance_sieve`)
- **Canonical URL**: https://informatico.ai/essays/porosity-throat-conductance-sieve/ (Spanish twin: https://informatico.ai/es-mx/essays/porosity-throat-conductance-sieve/)
- **Interactive observatory module**: `src/modules/cross-scale-essays.mjs` (`data-cs-instrument="conductance_sieve"`)
- **Rational transport kernel module**: `tools/folios/essays/e14_porosity_throat_sieve.py`
- **Companion formal specification**: `skills/essays/porosity-throat-conductance-sieve/PorosityThroatSieve.lean` (pure core Lean 4 Prelude, zero external imports, `namespace Informatico.Essays.ES14`)
- **Standalone deterministic verifier**: `python -X utf8 skills/essays/porosity-throat-conductance-sieve/verify_essay_porosity_throat.py`
- **Planted-defect knockout check**: `python -X utf8 skills/essays/porosity-throat-conductance-sieve/verify_essay_porosity_throat.py --planted-defect` (must exit `1`)

## 3. Four coupled analytical & formal-verification pillars
1. **Series–Parallel Wiener Bounds & Cleared-Denominator Gap Identity (`PorosityThroatSieve.lean` Theorems 2–4)**:
   - For positive weights `w1, w2 > 0` and non-negative conductances `g1, g2 >= 0` (`w1*g2 + w2*g1 > 0`), `G_par - G_ser = w1*w2*(g1 - g2)^2 / [(w1 + w2)*(w1*g2 + w2*g1)] >= 0`, vanishing if and only if `g1 = g2`. These values equal layer conductances for 1D stacks and serve as two-sided Wiener bounds (`G_ser <= G_eff <= G_par`) in 2D/3D heterogeneous media.
2. **Idealized Hagen–Poiseuille `r^4` Series Bottleneck (`PorosityThroatSieve.lean` Theorems 5–7)**:
   - Over a 10-unit circular tube (`w1 = 9`, `w2 = 1`, `r1 = 2`, normalized `g1 = 16`): halving the radius on 10% of the length (`r2 = 1`, `g2 = 1`) leaves `37/40` (`92.5%`) void volume and `G_par = 14.5`, yet drops `G_ser` to `32/5 = 6.4` (`60.0%` reduction from uniform `16.0`, `2.266x` overprediction by `G_par`). At `r2 = 1/2`, void stays `145/160` (`90.625%`) while `G_ser = 32/53` (`~0.6038`, `23.86x` overprediction). At `r2 = 0`, void stays `9/10` (`90.0%`) while `G_ser = 0`.
3. **4-Node Kirchhoff Wheatstone Bridge, Rayleigh Monotonicity & Fiedler Connectivity (`PorosityThroatSieve.lean` Theorems 8–10)**:
   - Rational pivoted row reduction matches the closed-form quotient `N(e) / D(e)` identically, with `N(e2)*D(e1) - N(e1)*D(e2) = (e2 - e1)*(a*d - b*c)^2`. Balanced bridges (`a*d = b*c`) keep `G_eff` constant in `e`; the asymmetric bridge `(16, 1, 1, 16)` jumps from `32/17` (`e = 0`) to `304/49` (`e = 16`, ratio `323/98`). On the isolated-sink graph `(16, 16, 0, 0, 16)`, mean edge conductance stays `9.6`, yet `G_eff = 0` and Fiedler eigenvalue `lambda_2(L) = 0`.
4. **1D Parallel Thermal-Bridge Dual & Cross-Scale Porous/Fibrous Literature (`PorosityThroatSieve.lean` Theorem 11)**:
   - In 1D pure conduction (`w1 = 9, g1 = 1; w2 = 1, g2 = 16`), the harmonic proxy `32/29` (`~1.103`) underestimates the 1D parallel flux `5/2 = 2.50` by `145/64` (`2.266x`).

## 4. Primary Crossref DOIs verified offline (`10 / 10` cached)
| Source ID | Reference | DOI |
| --- | --- | --- |
| `ES14-BRINKMAN1949` | Brinkman (1949), *Flow, Turbulence and Combustion* | https://doi.org/10.1007/bf02120313 |
| `ES14-BROADBENT1957` | Broadbent & Hammersley (1957), *Math. Proc. Cambridge Philos. Soc.* | https://doi.org/10.1017/s0305004100032680 |
| `ES14-MUALEM1976` | Mualem (1976), *Water Resources Research* | https://doi.org/10.1029/wr012i003p00513 |
| `ES14-VANGENUCHTEN1980` | van Genuchten (1980), *Soil Sci. Soc. Am. J.* | https://doi.org/10.2136/sssaj1980.03615995004400050002x |
| `ES14-JACKSON1986` | Jackson & James (1986), *Can. J. Chem. Eng.* | https://doi.org/10.1002/cjce.5450640302 |
| `ES14-NEWMAN2000` | Newman & Ziff (2000), *Phys. Rev. Lett.* | https://doi.org/10.1103/physrevlett.85.4104 |
| `ES14-BUTTON2012` | Button et al. (2012), *Science* | https://doi.org/10.1126/science.1223012 |
| `ES14-WANG2013` | Wang et al. (2013), *Phys. Rev. E* | https://doi.org/10.1103/physreve.87.052107 |
| `ES14-ROBINS2016` | Robins et al. (2016), *Water Resources Research* | https://doi.org/10.1002/2015wr017937 |
| `ES14-ISEBAERT2016` | Isebaert, Van Parys & Cnudde (2016), *Materials and Structures* | https://doi.org/10.1617/s11527-016-0829-1 |
