---
name: embedding-winding-steric-sieve
description: "Verify Cross-Scale Essay ES.13 (Watertight Is Not Embedded) - rational closed and adjacent triangle intersections, generalized winding chambers, complete inward-ray wall clearance, obstruction-scaling steric hydrogel sieves, 8 cached Crossref DOIs, and 10 core Lean 4 Prelude theorems."
license: MIT
compatibility: "Claude Code, GitHub Copilot, Cursor, Google Antigravity, OpenAI Codex, Ollama (Qwen 3.8 / Gemma 4)"
---
# Watertight Is Not Embedded: Generalized Winding Chambers, Thin Necks, and Steric Clearance Sieves (`ES.13` · Cross-Scale Essay)

## 1. Safety & Epistemic Boundary Rules
- **Explanation, not a design method or clinical guidance**: This essay and companion skill present a mathematical and geometric explanation, not a structural, mechanical, or additive-manufacturing design method and not clinical guidance. None of its numbers (such as the assumed illustrative `4.0 mm` wall-thickness floor or `65.0 nm` / `3.5 nm` polymer-mesh inputs) may be used to size, qualify, or inspect a real structure, part, or treatment.
- **Scope of formal vs. numerical checks**: `EmbeddingWindingSieve.lean` checks discrete integer identities (`Int`, `Bool`) in Lean 4 Prelude; `verify_essay_embedding_steric.py` checks rational 3D/2D predicates (`fractions.Fraction`), dual solid-angle vs. skewed-ray winding numbers, and bilingual prose/table parity; neither measures real materials or hydrogels.

## 2. Essay identity, canonical URLs, and owned artifacts
- **Essay code & slug**: `ES.13` · `embedding-winding-steric-sieve` (dated `2026-11-30`, plate `essay13`, instrument `embedding_sieve`)
- **Canonical URL**: https://informatico.ai/essays/embedding-winding-steric-sieve/ (Spanish twin: https://informatico.ai/es-mx/essays/embedding-winding-steric-sieve/)
- **Interactive observatory module**: `src/modules/cross-scale-essays.mjs` (`data-cs-instrument="embedding_sieve"`)
- **Geometry & steric kernel module**: `tools/folios/essays/e13_embedding_steric_sieve.py`
- **Companion formal specification**: `skills/essays/embedding-winding-steric-sieve/EmbeddingWindingSieve.lean` (pure core Lean 4 Prelude, zero external imports, `namespace Informatico.Essays.ES13`)
- **Standalone deterministic verifier**: `python -X utf8 skills/essays/embedding-winding-steric-sieve/verify_essay_embedding_steric.py`
- **Planted-defect knockout check**: `python -X utf8 skills/essays/embedding-winding-steric-sieve/verify_essay_embedding_steric.py --planted-defect` (must exit `1`)

## 3. Four coupled analytical & formal-verification pillars
1. **Positive-Volume Self-Intersection & Winding-Chamber Decomposition (`Jacobson, Kavan & Sorkine-Hornung 2013`)**:
   - On the 24-vertex, 66-edge, 44-face conforming 5-cell open-top U-trough (`40 × 30 × 36 mm`, `t_floor = 10 mm`, contractible 3-ball with sphere boundary `24 − 66 + 44 = 2`, `3F = 2E`), widening the slot to `w_in = 46 mm` (`t_wall = −3.0 mm`) keeps signed divergence volume positive (`+7,320.0 mm³ > 0`) because `(+1)(12,000.0) + 0(1,800.0) + (−1)(4,680.0) = +7,320.0 mm³`. Dual solid-angle (`atan2`) and prime-skewed rational ray (`(13, 17, 19)`) winding numbers agree within `1.5e-15`.
2. **Rational Disjoint & Shared-Simplex Triangle Intersection Predicates (`Möller 1997`; `Zhou et al. 2016`)**:
   - Rational `fractions.Fraction` `orient3d` and 2D `orient2d` predicates test both vertex-disjoint closed triangle pairs (`52` intersections at `w_in = 46 mm`: `44` transverse and `8` coplanar; `58` plus `24` zero-area faces at `w_in = 40 mm`) and shared-vertex/shared-edge pairs outside their shared simplex (`0` at `w_in = 24 mm` and `34 mm`, catching non-disjoint self-intersections such as a 5-vertex pinched bipyramid).
3. **Embedded Thin-Neck Clearance & Complete Inward-Ray Gate (`Amenta, Bern & Kamvysselis 1998`; `Stava et al. 2012`; `Prévost et al. 2013`)**:
   - Against an assumed illustrative threshold `t_req = 4.0 mm`, `w_in = 34 mm` passes embedding (`0` intersections, `V_signed = +16,680.0 mm³`) yet fails clearance (`t_min = 3.0 mm < 4.0 mm`). At `w_in = 46 mm`, positive-hit-only ray filtering false-passes (`10.0 mm >= 4.0 mm`), whereas requiring `unmatched_inward_rays == 0` (`28` unmatched rays rejected) fails closed.
4. **Cross-Scale Steric Hydrogel Sieve & Ten Core Lean 4 Theorems (`Amsden 1999`; `Button et al. 2012`; `EmbeddingWindingSieve.lean`)**:
   - For an assumed illustrative spherical probe (`d_p = 65.0 nm`, `r_f = 3.5 nm`; `ES.01` evaluated `d_p = 100 nm` with the same obstruction-scaling exponent), shifting mesh spacing from `ξ = 200.0 nm` (`c_pore = +135.0 nm`, `D_eff / D_0 = 0.9094`) to `ξ = 55.0 nm` flips geometric slack negative (`c_pore = −10.0 nm`) while the smooth exponential stays positive (`0.3467`).

## 4. Primary Crossref DOIs verified offline (`8 / 8` cached)
| Source ID | Reference | DOI |
| --- | --- | --- |
| `ES13-MOLLER1997` | Möller (1997), *J. Graphics Tools* | https://doi.org/10.1080/10867651.1997.10487472 |
| `ES13-AMENTA1998` | Amenta, Bern & Kamvysselis (1998), *SIGGRAPH '98* | https://doi.org/10.1145/280814.280947 |
| `ES13-AMSDEN1999` | Amsden (1999), *Macromolecules* | https://doi.org/10.1021/ma980922a |
| `ES13-BUTTON2012` | Button et al. (2012), *Science* | https://doi.org/10.1126/science.1223012 |
| `ES13-STAVA2012` | Stava et al. (2012), *ACM Trans. Graph.* | https://doi.org/10.1145/2185520.2185544 |
| `ES13-JACOBSON2013` | Jacobson, Kavan & Sorkine-Hornung (2013), *ACM Trans. Graph.* | https://doi.org/10.1145/2461912.2461916 |
| `ES13-PREVOST2013` | Prévost et al. (2013), *ACM Trans. Graph.* | https://doi.org/10.1145/2461912.2461957 |
| `ES13-ZHOU2016` | Zhou, Grinspun, Zorin & Jacobson (2016), *ACM Trans. Graph.* | https://doi.org/10.1145/2897824.2925901 |
