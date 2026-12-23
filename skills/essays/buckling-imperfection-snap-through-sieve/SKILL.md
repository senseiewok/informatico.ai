---
name: buckling-imperfection-snap-through-sieve
description: "Verify Cross-Scale Essay ES.19 (Buckling, Imperfection Knockdown, and Snap-Through Bifurcation Sieves) - Euler inverse-square slenderness and 16x boundary span, empirical Rankine-Gordon harmonic bound, Koiter symmetric (2/3-power) and asymmetric (1/2-power) imperfection knockdowns vs supercritical post-buckling, shallow two-bar von Mises truss snap-through (q_snap^2=4/27, DeltaPi=3/4) cross-checked against cancellation-free finite-angle Biot truss and 2D fold Newton, 10 cached DOIs, and 14 pure Lean 4 Prelude theorems."
license: MIT
compatibility: "Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)"
---
# Why Slender Things Snap Before They Break: Buckling, Imperfection Knockdown, and Snap-Through Sieves (`ES.19` · Cross-Scale Essay)

## 1. Safety & Epistemic Boundary Rules
- **Explanation, not a structural design method or code calculation**: This essay and companion skill present an idealized mathematical explanation of elastic stability normal forms, not a structural design method, building-code check, or clinical guidance. None of its dimensionless load ratios, slenderness ratios, Koiter imperfection amplitudes (`xi`), Rankine-Gordon harmonic estimates, or two-bar truss curves may be used to size, check, or approve any real column, arch, dome, shell, frame, bridge, or load-bearing structure.
- **Scope of formal vs. numerical checks**: `BucklingSnapSieve.lean` checks discrete integer algebraic identities, cleared-denominator rational bounds, and non-vacuous ring identities in `Z[sqrt(3)]` (`ZSqrt3`, witness `s = 3, d = sqrt(3)`) in pure Lean 4 Prelude (`0` external imports, `0` axioms, `0` `sorry`). `verify_essay_buckling_snap.py` checks rational `fractions.Fraction` kernels, three independent numerical solvers (exact closed-form / rational parameterization, 2D Newton-Raphson on the fold system `{V'=0, V''=0}` plus 4000-step composite midpoint Riemann quadrature and direct potential evaluation, and the unapproximated cancellation-free finite-angle Biot two-bar truss), offline DOI cache presence and publication years, and bilingual numeric parity. Neither models material plasticity, residual stresses, local plate or flange buckling, bar Euler buckling inside the truss, multi-mode 3D shell imperfections, creep, or empirical structural measurements.

## 2. Essay identity, canonical URLs, and owned artifacts
- **Essay code & slug**: `ES.19` · `buckling-imperfection-snap-through-sieve` (dated `2026-12-23`, plate `essay19`, instrument `buckling_snap_sieve`)
- **Canonical URL**: https://informatico.ai/essays/buckling-imperfection-snap-through-sieve/ (Spanish twin: https://informatico.ai/es-mx/essays/buckling-imperfection-snap-through-sieve/)
- **Interactive observatory module**: `src/modules/cross-scale-essays.mjs` (`data-cs-instrument="buckling_snap_sieve"`)
- **Stability, Koiter & truss kernel module**: `tools/folios/essays/e19_buckling_imperfection_snap_through_sieve.py`
- **Companion formal specification**: `skills/essays/buckling-imperfection-snap-through-sieve/BucklingSnapSieve.lean` (pure core Lean 4 Prelude, zero external imports, `namespace Informatico.Essays.ES19`)
- **Standalone deterministic verifier**: `python -X utf8 skills/essays/buckling-imperfection-snap-through-sieve/verify_essay_buckling_snap.py`
- **Planted-defect knockout check**: `python -X utf8 skills/essays/buckling-imperfection-snap-through-sieve/verify_essay_buckling_snap.py --planted-defect` (must exit `1`, including under `python -O`)

## 3. Three coupled analytical & formal-verification gates
1. **Gate 1 — Slenderness, End-Support Span & Empirical Rankine-Gordon Bound (`BucklingSnapSieve.lean` Theorems 1–4)**:
   - For a prismatic Euler-Bernoulli strut (no shear deformation, eccentricity, or local buckling), normalized elastic buckling load `P_E / P_{E,0} = 1 / (K * r_L)^2`. Doubling length (`r_L = 2`) cuts capacity to `1/4` (not `1/2`), and shifting end supports from clamped-clamped (`K = 1/2`) to free cantilever (`K = 2`) spans an exact factor of `16` on the same bar.
   - Blending material squash load `P_y` and elastic Euler load `P_E` through the empirical Rankine-Gordon harmonic rule `P_RG = P_y * P_E / (P_y + P_E)` keeps capacity strictly below both `P_y` and `P_E`; at the crossover `P_E = P_y`, `P_RG = (1/2) P_y` (half the naive `min(P_y, P_E)` cap). Benchmarks: `(1, 1) -> 1/2`, `(1, 4) -> 4/5`, `(1, 1/4) -> 1/5`.
2. **Gate 2 — Supercritical vs. Subcritical Pitchfork & Koiter Imperfection Knockdown (`BucklingSnapSieve.lean` Theorems 5–9)**:
   - In the dimensionless symmetric subcritical normal form `V_sym(w) = (1/2)(1 - lam)w^2 - (a/4)w^4 - lam*xi*w` (`a > 0`), eliminating `w_c` from the fold conditions `V'(w_c) = 0, V''(w_c) = 0` yields `4(1 - lam_c)^3 = 27*a*(lam_c*xi)^2` (Koiter `2/3`-power law). Exact rational witnesses at `a = 1`: `w_c = 1/6 -> (lam_c = 11/12, xi = 1/99)`, `w_c = 1/4 -> (13/16, 1/26)`, `w_c = 1/3 -> (2/3, 1/9)`, `w_c = 1/2 -> (1/4, 1)`.
   - In the asymmetric quadratic normal form `V_asym(w) = (1/2)(1 - lam)w^2 - (c_3/3)w^3 - lam*xi*w` (`c_3 > 0`, softening direction `xi > 0`), the fold obeys `(1 - lam_c)^2 = 4*c_3*(lam_c*xi)` (Koiter `1/2`-power law): at `c_3 = 1`, `xi = 1/80 = 1.25%` knocks capacity down to `lam_c = 4/5 = 80%` (a 20% loss, 16x steeper than linear `1 - xi`), and `xi = 1/8` knocks capacity to `1/2`. In the 1D cubic potential, `xi < 0` has no fold; real 3D bumpy shells still buckle at finite load through multi-mode instability (Abbasi et al. 2023).
   - By contrast, the supercritical branch `V_sup(w) = (1/2)(1 - lam)w^2 + (b/4)w^4` (`b > 0`, `lam - 1 = b*w^2`) has curvature `2*b*w^2 > 0` and zero fold knockdown.
3. **Gate 3 — Shallow Two-Bar von Mises Truss Snap-Through & Finite-Angle Convergence (`BucklingSnapSieve.lean` Theorems 10–14)**:
   - Shallow Green-Lagrange elastic energy `U(u) = (1/4) u^2 (u - 2)^2` gives cubic equilibrium `q(u) = u(u - 1)(u - 2)`, stiffness `q'(u) = 3(u - 1)^2 - 1`, barrier `U(1) = 1/4`, and stiffness sign flip from `q'(1/3) = +1/3 > 0` to `q'(1/2) = -1/4 < 0`.
   - Exact snap-through limit point `u_* = 1 - 1/sqrt(3) ~ 0.42265`, `q_snap = 2/(3*sqrt(3)) ~ 0.38490` (`q_snap^2 = 4/27`), landing point `u_land = 1 + 2/sqrt(3) ~ 2.15470`, jump span `D = sqrt(3)`, and exact rational kinetic energy release `DeltaPi = q_snap*D + U(u_*) - U(u_land) = 2/3 + 1/12 = 3/4`. Naive linear tangent extrapolation `q_lin(u) = 2*u` predicts `q_lin(1) = 2` (`3*sqrt(3) ~ 5.196x` overestimate).
   - Cross-checked against the unapproximated cancellation-free finite-angle Biot truss `q_exact(u; theta_0) = 2*u*(u-1)*(u-2)/(s_u*s_0*(s_0+s_u))` with exact peak `q_max(theta_0) = (2/theta_0^3)*(1 - s_0^(-2/3))^(3/2)` (`-0.25%, -0.99%, -3.85%, -13.90%` below `2/(3*sqrt(3))` at `theta_0 = 0.05, 0.1, 0.2, 0.4`, assuming bars do not Euler-buckle first).

## 4. Primary Crossref DOIs verified offline (`10 / 10` cached)
| Source ID | Reference | DOI |
| --- | --- | --- |
| `ES19-HEYMAN1966` | Heyman (1966), *International Journal of Solids and Structures* | https://doi.org/10.1016/0020-7683(66)90018-7 |
| `ES19-HUTCHINSON1967` | Hutchinson (1967), *Journal of Applied Mechanics* | https://doi.org/10.1115/1.3607667 |
| `ES19-HELFRICH1973` | Helfrich (1973), *Zeitschrift für Naturforschung C* | https://doi.org/10.1515/znc-1973-11-1209 |
| `ES19-RAMM1991` | Ramm & Mehlhorn (1991), *Engineering Structures* | https://doi.org/10.1016/0141-0296(91)90050-m |
| `ES19-HEYMAN1995` | Heyman (1995), *The Stone Skeleton* (Cambridge University Press) | https://doi.org/10.1017/cbo9781107050310 |
| `ES19-LIENHARD2013` | Lienhard et al. (2013), *International Journal of Space Structures* | https://doi.org/10.1260/0266-3511.28.3-4.187 |
| `ES19-LIDDELL2015` | Liddell (2015), *Case Studies in Structural Engineering* | https://doi.org/10.1016/j.csse.2015.08.001 |
| `ES19-TANG2015` | Tang (2015), *International Journal of Space Structures* | https://doi.org/10.1260/0266-3511.30.1.1 |
| `ES19-GERASIMIDIS2018` | Gerasimidis et al. (2018), *Journal of Applied Mechanics* | https://doi.org/10.1115/1.4040455 |
| `ES19-ABBASI2023` | Abbasi, Derveni & Reis (2023), *Journal of Applied Mechanics* | https://doi.org/10.1115/1.4056801 |
