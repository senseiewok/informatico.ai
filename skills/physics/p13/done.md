# Done file: Folio P.13 — Neural Weather Surrogates & Conservation Drift

Written and committed before `ledger.json`, the verification scripts, the interactive playground, and the Folio prose. This work examines how autoregressive machine-learning weather models forecast synoptic storm evolution faster than classical numerical grids and where unconstrained rollouts lose energy conservation or blur fine-scale storm vorticity.

## Success test

Folio `P.13` is done when every check below passes from a deterministic script:

1. `python .claude/skills/discovery-practice/scripts/check_claim_ledger.py --git skills/physics/p13/ledger.json` passes on the working branch (`done.md` is strictly an ancestor of `ledger.json`, SHA-256 matches, and every lab headline is backed by two distinct methods agreeing within tolerance).
2. `python skills/physics/p13/verify_p13_neural_weather_surrogate.py` passes and `python skills/physics/p13/verify_p13_neural_weather_surrogate.py --planted-defect` exits non-zero (rejecting both an unguarded energy-drifting surrogate and a falsified conservation threshold).
3. An independent cross-check script `skills/physics/p13/check_p13_independent_rk4.py` (using a distinct physical-space DFT + classical 4th-order Runge-Kutta integrator with zero shared solver imports from `verify_p13_neural_weather_surrogate.py`) reproduces the reference inviscid energy conservation (`|dE/E0| < 1e-10`) and 10-day surrogate spectral-blur energy ratio within `1e-6`.
4. `python tools/build_longform_folios.py` builds `src/physics/p13/index.html`, `src/es-mx/physics/p13/index.html`, `skills/physics/p13/SKILL.md`, `src/data/magazine_catalog.json`, and `src/sitemap.xml` cleanly.
5. `python -m unittest discover -s tests` (including `tests/test_p13_solver_parity.py`, `tests/test_playgrounds.py`, `tests/test_plate_images.py`, `tests/test_informatico_public.py`, `tests/test_informatico_seo.py`, `tests/test_headlines.py`) passes with zero failures.
6. `python tools/check_folio_citations.py --offline` reports `fail=0 warn=0 unchecked=0`.
7. `python tasks/check_claim_strength.py --publication ../informatico.ai/src/physics/p13/index.html ../informatico.ai/src/es-mx/physics/p13/index.html` reports 0 errors, and `check-voice.py --check-distillation` reports 0 errors on English and `es-MX` pages.

## Positive control

Before accepting any new rollout metric, both solvers must pass an exact analytical positive control: a pure single-mode barotropic Rossby wave (`k = 2`) with zero surrogate blur (`beta_s = 0`) and zero drift (`eps_drift = 0`) must propagate at exact phase speed `c_p = U_0 - beta / (k^2 + k_d^2)` with energy ratio `E(T)/E(0) = 1.000000` within `1e-12` (Cayley/Crank-Nicolson) and `1e-9` (physical-space RK4). In addition, `verify_p13_neural_weather_surrogate.py --planted-defect` must fail deterministically when an unconstrained drifting surrogate is marked energy-conserving.

## Stopping rule

Primary literature is fixed to four Crossref- and Scite-verified records retrieved on 2026-12-08: Lam et al. (2023, `10.1126/science.adi2336`, GraphCast), Kochkov et al. (2024, `10.1038/s41586-024-07744-y`, NeuralGCM), Bi et al. (2023, `10.1038/s41586-023-06185-3`, Pangu-Weather), and Hersbach et al. (2020, `10.1002/qj.3803`, ERA5). Where a published paper's full PDF was not read line by line, claims are restricted strictly to verified bibliographic and summary facts and labeled `SINGLE RESULT` or `MEASURED` with explicit scope; all numerical wave/drift numbers produced by our 1D barotropic storm-packet simulator are labeled `DERIVED` or `MODEL VALUE` (never claimed as global GCM measurements). One bounded pre-build review check and one post-build review pass; if any hard verifier fails after two targeted repair attempts, stop and log the failure in `failures.jsonl`.
