# Done file: City Tool C.01 — Rooftop solar annual electricity yield (`rooftop-solar-yield`)

Written and committed alone before `ledger.json` or any tool code exists.

## Success test

City Tool `c01` (`C.01`) is done when every script and review gate below passes without weakening any existing test:

1. `python tools/build_longform_folios.py`, `python tools/build_cross_scale_essays.py`, and `python tools/build_timegravity.py` exit `0` in `../.worktrees/informatico.ai/sentinel-informatico-sync` and write `src/toolchain/c01/index.html`, `src/es-mx/toolchain/c01/index.html`, `src/toolchain/c01/files/worked-example.csv`, `src/toolchain/c01/files/rooftop_solar_yield.py.txt`, and `src/toolchain/c01/files/downloads.json`.
2. `python tools/check_folio_citations.py` and `python tools/check_toolchain_claims.py` exit `0` in the rolling worktree.
3. `python skills/toolchain/c01/check_c01_rooftop_solar_yield.py` exits `0`, recomputing the worked example and every printed page figure within half the last printed digit and testing both ends of every input range.
4. `python -m unittest discover -s tests` exits `0` in the rolling worktree, including `tests/test_city_tools.py`.
5. From `cf-lab`, `python tasks/check_claim_strength.py --publication` reports `0` errors on both `src/toolchain/c01/index.html` and `src/es-mx/toolchain/c01/index.html`, and `python .claude/skills/discovery-practice/scripts/check_claim_ledger.py --git ../ .worktrees/informatico.ai/sentinel-informatico-sync/skills/toolchain/c01/ledger.json` exits `0`.
6. One blind native reader subagent opens the five listed source addresses and reports coefficient by coefficient (`SUPPORTED`, `PARTLY`, `NOT FOUND`, or `CONTRADICTED`), confirms the worked example and range, and answers `NO` to whether a wrong or too-small answer from this grid-connected annual yield estimator could harm or under-serve someone.
7. `pwsh -File .claude/skills/ai-loop-council/scripts/review-diff.ps1 -RepoPath ../.worktrees/informatico.ai/sentinel-informatico-sync -Staged -Model gemma4:31b-it-q4_K_M -Think -ModelTimeoutSec 600` runs on the staged hand-written files and any valid finding is fixed.

## Positive control

Before any output is offered as checked:

1. `python skills/toolchain/c01/check_c01_rooftop_solar_yield.py --planted-defect` perturbs one coefficient in `src/toolchain/c01/files/model.json` in memory (`thermal_irradiance_loss_high`) and must exit non-zero because the recomputed range no longer matches the figures printed on `src/toolchain/c01/index.html`, `src/es-mx/toolchain/c01/index.html`, and `src/toolchain/c01/files/worked-example.csv`.
2. At `400 m²` total roof area, `30%` usable roof share, `19.5%` STC module efficiency, `1,600 kWh/(m²·yr)` annual in-plane irradiation, and `14.0%` balance-of-system loss, `120 m² * 0.195 * 1.0 kW/m² = 23.4 kWp` and `23.4 * 1600 = 37,440 kWh/yr` ideal STC energy, yielding `27,239.8464 kWh/yr` (`15.4%` thermal/low-irradiance loss) to `29,622.528 kWh/yr` (`8.0%` thermal loss). If the verifier passes under `--planted-defect`, the verifier is broken and nothing is published.

## Stopping rule

Five open-access primary sources, read once on `2026-12-22`, and no others:

1. European Commission Joint Research Centre, *PVGIS 5 User Manual* (PVGIS 5.3): `https://joint-research-centre.ec.europa.eu/photovoltaic-geographical-information-system-pvgis/using-pvgis-5/pvgis-5-user-manual_en`
2. Joshi et al. (2021), *Nature Communications* 12: 5738 (`CC BY 4.0`): `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8492708/fullTextXML`
3. Ozden (2022), *Scientific Reports* 12: 760 (`CC BY 4.0`): `https://www.ebi.ac.uk/europepmc/webservices/rest/PMC8760320/fullTextXML`
4. Alyami et al. (2025), *PLOS ONE* 20(3): e0318786 (`CC BY 4.0`): `https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0318786`
5. Saputri, Robert & Akbar (2024), *PLOS ONE* 19(12): e0314922 (`CC BY 4.0`): `https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0314922`

Where sources do not provide a building-specific number (roof area, usable unshaded roof share, local in-plane annual irradiation), the tool requires the user's own value and labels it `"Your value"`. One blind review round on the finished files and sources; any `"could harm"` verdict skips publication immediately with no second round.
