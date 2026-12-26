#!/usr/bin/env python3
"""Folio A.06 (ARCHITECTURE): Net-Zero Water & Greywater Constructed Wetlands: Subsurface Darcy Filtration, UV-C Photolysis and Hot-Water Recirculation."""
from __future__ import annotations

SLUG = 'a06'

PILLAR = 'architecture'

_SCITE_RECORD = {
    'doi': '10.1201/9781420012514',
    'fetched_on': '2026-11-30',
    'citing_publications': 1444,
    'supporting': 69,
    'mentioning': 1245,
    'contrasting': 3,
    'retracted': False,
    'summary': (
        'Scite index entry [observed: Scite ML citation classification, accessed 2026-11-30; '
        'Nicholson et al. 2021, DOI 10.1162/qss_a_00146] for Kadlec & Wallace, Treatment Wetlands '
        '(DOI 10.1201/9781420012514): 1,444 citing publications (distinct from statement tallies: '
        '69 supporting, 1,245 mentioning, 3 contrasting) and no retraction notice. That book covers '
        'treatment wetlands, not indoor plumbing or clinical disinfection.'
    ),
}

_DROPCAP = (
    'In the nineteen-fifties, German botanist Käthe Seidel planted common marsh reeds in gravel '
    'troughs to test whether wetland roots and their surrounding microbes could clean wastewater. '
    'Later civil engineers routed washwater horizontally beneath a dry stone surface planted with '
    'Phragmites australis so gray water flowed through living root zones out of sight. Reusing '
    'water around a building, however, sets up two opposite biological tasks at once. Outdoors, a '
    'buried gravel bed welcomes dense microbial life so roots and bacteria digest soaps and organic '
    'matter for toilet flushing and garden irrigation. Indoors, drinking-water pipes stay separate '
    'and discourage slimy bacterial films before water reaches a tap or shower. This folio is an '
    'explanation, not a plumbing, wetland, or infection-control design method. None of its model '
    'numbers may be used on a real building or water system.'
)

_ACT1_BODY = (
    "Vymazal (2005, DOI 10.1016/j.ecoleng.2005.07.010) traces Seidel's 1950s reed-bed experiments "
    'to horizontal subsurface-flow wetlands. First-edition Kadlec and Knight (1996) popularized '
    'the first-order k-C* plug-flow equation, whereas second-edition Kadlec and Wallace (2008, '
    'DOI 10.1201/9781420012514; indexed by Scite ML classification, Nicholson et al. 2021, '
    'DOI 10.1162/qss_a_00146) adopts the tanks-in-series P-k-C* model; this teaching page uses the '
    'simpler k-C* form with assumed constants, giving 95.1% BOD_5 removal at 3.2 days. Building '
    'pipes can also harbor biofilms. ASHRAE Standard 188 addresses Legionella risk management in '
    'building water systems and sets none of the numbers here. Exterior greywater and interior '
    'potable pipes stay isolated, and no number on this page sizes a real installation.'
)

_INTUITION_LEAD = (
    'This decoupled teaching model pairs an outdoor wetland decay curve with a separate indoor '
    'ultraviolet calculation. Outdoors, the first-order k-C* plug-flow approximation writes '
    'C_out = C* + (C_in − C*) · e^(−k · τ_HRT) (after Kadlec & Knight 1996; cf. P-k-C* in Kadlec & '
    'Wallace 2008, DOI 10.1201/9781420012514). Under assumed inlet C_in = 140 mg/L, background '
    'C* = 3.0 mg/L, and rate constant k = 1.12 d⁻¹, τ_HRT = 3.2 d gives C_out = 6.804 mg/L '
    '(displayed as 6.8 mg/L, or 95.1% removal). Indoors, Readout 3 displays fixed illustrative text '
    '(60.0 °C · v = 0.65 m/s, above an illustrative 0.6 m/s floor) unchanged by either slider. '
    'Slider 2 evaluates logRed = 5.4 · (H_UV / 45) = 0.12 · H_UV, giving 5.40-Log at 45 mJ/cm² '
    'under an assumed single-slope constant. Hijnen, Beerendonk, and Medema (2006, '
    'DOI 10.1016/j.watres.2005.10.030) review UV inactivation across viruses, bacteria, and '
    'protozoa; our inference is that one constant does not represent every organism.'
)

_HUMAN_AI = (
    'Open numerical frameworks such as Dedalus (Burns et al. 2020, '
    'DOI 10.1103/PhysRevResearch.2.023068; https://github.com/DedalusProject/dedalus) for '
    'transport equations and sparse system identification with SINDy (Brunton, Proctor, & Kutz '
    '2016, DOI 10.1073/pnas.1517384113) could simulate coupled hydraulic and kinetic estimates '
    'under stated assumptions. This untested folio ran neither tool and is not verified on hardware.'
)

FOLIO = {
    'folio_id': 'A.06',
    'slug': 'a06',
    'pillar': 'architecture',
    'category_code': 'A',
    'title': (
        'Net-Zero Water & Greywater Constructed Wetlands: Subsurface Darcy Filtration, '
        'UV-C Photolysis and Hot-Water Recirculation'
    ),
    'subtitle': (
        'An architectural and hydro-biological explanation, not a plumbing, wetland, or '
        'infection-control design method: how a modeled subsurface reed bed reduces greywater '
        'BOD_5 outdoors while a separate indoor loop pairs fixed 60 °C recirculation text with a '
        '254 nm UV-C model.'
    ),
    'date_published': '2026-11-01',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.2',
    'status_badge': 'REDATED REV 1.2',
    'primary_kernel': 'tools/folios/architecture/a06.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'governing_law': (
        'C_out = C* + (C_in − C*)e^(−kτ) (C* = 3.0 mg/L, k = 1.12 d⁻¹ assumed) · 0.12 H_UV Log UV-C'
    ),
    'governing_law_latex': r"C_{\mathrm{out}} = C^* + (C_{\mathrm{in}} - C^*)e^{-k\tau}, \\ (C^* = 3.0\;\mathrm{mg/L},\; k = 1.12\;\mathrm{d}^{-1}\;\text{assumed}), \\ 0.12\,H_{\mathrm{UV}}\;\text{Log UV-C}",
    'colophon': {
        'identifier': 'A.06 · Hydro-Tectonics · Teaching Model',
        'kernels': 'Kadlec–Knight k-C* Model · Single-Slope 0.12 H_UV Log UV-C',
        'benchmarks': 'Model values: 95.1% BOD_5 removal (τ = 3.2 d) · 5.40-Log UV-C (45 mJ/cm²)',
        'bridge': 'Separate Outdoor Wetland & Indoor Recirculation Models',
    },
    'sliders': [
        {
            'label': 'Wetland Hydraulic Retention Time (τ_HRT)',
            'min': 0.8,
            'max': 6.0,
            'step': 0.2,
            'value': 3.2,
            'unit': ' d',
        },
        {
            'label': '254 nm UV-C Reactor Fluence (H_UV)',
            'min': 10,
            'max': 80,
            'step': 1,
            'value': 45,
            'unit': ' mJ/cm²',
        },
    ],
    'steps': [
        (
            'Stage 1 (Subsurface Gravel Bed Context): Greywater flows horizontally beneath a '
            '150 mm dry gravel cap over 0.65 m saturated depth (0.80 m total bed, assumed '
            'porosity φ = 0.38 and K_s = 120 m/d; Darcy seepage is not solved by the sliders).'
        ),
        (
            'Stage 2 (Kadlec–Knight k-C* Decay): Under assumed C_in = 140 mg/L, C* = 3.0 mg/L, '
            'and k = 1.12 d⁻¹, τ = 3.2 d gives C_out = 6.804 mg/L (6.8 mg/L, 95.1% removal; '
            '≥ 85.0% from τ = 2.0 d upward).'
        ),
        (
            'Stage 3 (Separate Indoor Recirculation Note): Readout 3 shows fixed illustrative text '
            'of 60.0 °C and v = 0.65 m/s (above an illustrative 0.6 m/s floor) on an isolated '
            'potable loop; neither slider recomputes it.'
        ),
        (
            'Stage 4 (Single-Slope 254 nm UV-C Model): Assuming 0.12 log per mJ/cm², H_UV = 45 mJ/cm² '
            'gives 5.40-Log (3.96-Log at 33 mJ/cm² below target; ≥ 4.00-Log from 34 mJ/cm² upward).'
        ),
    ],
    'readouts': [
        {'label': 'Wetland BOD_5 Reduction (Model)', 'value': '95.1% (140 → 6.8 mg/L)'},
        {'label': 'UV-C Log Reduction (Model)', 'value': '5.40-Log (45 mJ/cm²)'},
        {'label': 'Potable Loop Target (Fixed Text)', 'value': '60.0 °C · v = 0.65 m/s (fixed text)'},
        {
            'label': 'Illustrative Model Check',
            'value': 'AT OR ABOVE ILLUSTRATIVE TARGETS (85% BOD, 4.00-LOG)',
        },
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE A.06-A · SUBSURFACE WATER LEVEL',
        'body': (
            'Keeping the water table 150 mm below dry gravel (0.65 m saturated in a 0.80 m bed) '
            'avoids open standing greywater.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.06-B · CSI 22 13 00 / 22 42 00 CONCEPT NOTE (NOT A SPEC)',
        'body': (
            'Kotay et al. (2017, DOI 10.1128/AEM.03327-16) modeled sink-trap dispersal with '
            'GFP-expressing Escherichia coli. Any offset-drain fixture here is an untested '
            'concept sketch, not a spec or real design.'
        ),
    },
    'skill': {
        'filename': 'netzero-water-pathogen-plumbing-SKILL.md',
        'name': 'netzero-water-pathogen-plumbing',
        'description': (
            'AI-agnostic teaching companion for Kadlec-Knight subsurface wetland kinetics and '
            'illustrative indoor UV-C and hot-water recirculation targets. Explanation only, not a '
            'plumbing, wetland, or infection-control design method.'
        ),
        'rules': [
            (
                'Scope caveat (untested, not verified on hardware) — explanatory teaching model '
                'only, not a plumbing, wetland, or infection-control design method, and none of '
                'its numbers may be used on a real building or water system.'
            ),
            (
                'Outdoor wetland estimate — under stated assumptions (C_in = 140 mg/L, C* = 3.0 mg/L, '
                'k = 1.12 d^-1; Kadlec & Knight 1996 k-C* form vs P-k-C* in Kadlec & Wallace '
                '2008, DOI 10.1201/9781420012514), C_out = 3.0 + 137 * exp(-1.12 * tau) estimates '
                'about 6.8 mg/L (95.1% removal) at tau = 3.2 d and meets 85.0% from tau = 2.0 d '
                'upward (87.4% vs 84.8% at 1.8 d); Darcy seepage Q = K_s * A_c * S is unmodeled.'
            ),
            (
                'Separate indoor potable caveat — Readout 3 (60.0 C, v = 0.65 m/s above an '
                'illustrative 0.6 m/s floor) is fixed text unchanged by either slider, and ASHRAE '
                'Standard 188 sets none of these untested estimates.'
            ),
            (
                'Single-slope UV-C arithmetic — under stated assumptions, logRed = 5.4 * (H_UV / 45) '
                '= 0.12 * H_UV gives 5.40-Log at 45 mJ/cm^2, 3.96-Log at 33 mJ/cm^2 (below 4.00-Log), '
                'and 4.08-Log at 34 mJ/cm^2; report log reductions as model estimates rather than '
                'measured outcomes.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.2',
            'date': '2026-11-14',
            'summary': (
                'REV 1.2 (Redated 2026-11-14): Grounding revision. Earlier editions said the '
                'concept eradicates pathogens and showed a zero-biofilm verdict; nothing here was '
                'measured, so those statements are withdrawn and every figure is labeled as a model '
                'or fixed illustrative value. An unsourced scene about Käthe Seidel is replaced by '
                'a plain account, assumed wetland and UV-C constants are stated beside the '
                'formulas, and explicit non-design boundaries are added.'
            ),
            'opus': 'Review: references checked by DOI in Crossref and the Scite index; model arithmetic recomputed.',
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-11-02',
            'summary': (
                'REV 1.1 (Redated 2026-11-02): Modeled 95.1% Kadlec–Knight BOD_5 greywater '
                'reduction and a 5.40-log single-slope UV-C calculation alongside fixed 60 °C text.'
            ),
            'opus': (
                "Cross-model check of the model arithmetic only (Gemini 4 Argon + Qwen 3.8 27B). "
                "Earlier 'verified' wording is withdrawn in REV 1.2 because nothing was measured."
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-01',
            'summary': (
                'REV 1.0 (Published 2026-11-01): Initial 5-Act monograph contrasting outdoor '
                'subsurface greywater wetlands with indoor hot-water and UV-C concepts.'
            ),
            'opus': (
                "Cross-model check of the model arithmetic only (Gemini 4 Argon + Qwen 3.8 27B). "
                "Earlier 'verified inactivation' wording is withdrawn in REV 1.2."
            ),
        },
    ],
    'volume': 3,
    'volume_code': 'VOL. 03',
    'reading_time': '10 MIN READ',
    'word_count': '2,480 WORDS',
    'scite': dict(_SCITE_RECORD),
}

LONGFORM_DATA = {
    'reading_time': '10 MIN READ',
    'word_count': '2,480 WORDS',
    'scite': dict(_SCITE_RECORD),
    'act1_title': "Act I — Käthe Seidel's reeds in gravel troughs",
    'act1_dropcap': _DROPCAP,
    'act1_plain_bridge': (
        'Most buildings use municipal water only once. Tap and shower water runs straight to the '
        'sewer, while lukewarm water sitting still inside indoor pipes can grow slimy bacterial '
        'coatings like a garden hose left in summer sun. Clean buildings therefore separate two '
        'opposite water tasks across two disconnected pipe networks that stay isolated from one '
        'another. Outside, buried gravel beds planted with sturdy reeds filter sink and shower '
        'water through their root zones. That non-potable water supplies toilets and gardens '
        'without touching drinking taps. Inside the separate drinking-water loop, hot water '
        'circulates continuously through an ultraviolet light chamber that damages bacterial '
        'genetic material before drinking water reaches a tap or shower. Every number below is an '
        'untested teaching estimate rather than a plumbing code or design check. Nothing here '
        'sizes real pipes or tanks.'
    ),
    'act1_body': _ACT1_BODY,
    'act1_stakes': (
        'Buildings have historically used municipal water once before sending it to sewers. '
        'Low-flow fixtures cut water demand, yet lower flow in oversized pipes can leave stagnant '
        'dead-legs where lukewarm water sits still. Opportunistic waterborne bacteria can colonize '
        'those pipe walls as biofilms, and droplets from drains or fixtures can disperse microbes '
        '(Kotay et al. 2017, DOI 10.1128/AEM.03327-16). Examining water reuse alongside indoor '
        'plumbing hygiene therefore keeps the outdoor greywater reed bed strictly isolated from '
        'the indoor potable recirculation model.'
    ),
    'pullquote': (
        '"Two separate water networks, two opposite biological regimes: cultivating a root-zone '
        'biofilm outdoors in buried gravel while limiting biofilm growth inside drinking-water pipes."'
    ),
    'chronology': [
        (
            '1950s–1960s',
            'Käthe Seidel tests marsh and wetland plants for wastewater treatment in Germany '
            '(reviewed in Vymazal 2005, DOI 10.1016/j.ecoleng.2005.07.010).',
        ),
        (
            '1996 / 2008',
            'Kadlec & Knight (1996) introduce k-C* wetland sizing; Kadlec & Wallace (2008, '
            'DOI 10.1201/9781420012514) expand Treatment Wetlands with the P-k-C* model.',
        ),
        (
            '2015',
            'ASHRAE publishes Standard 188, Legionellosis: Risk Management for Building Water '
            'Systems (risk-management framework; does not prescribe this folio model).',
        ),
        (
            '2017',
            'Kotay et al. model bacterial dispersion from hand-washing sink-trap reservoirs using '
            'GFP-expressing Escherichia coli (DOI 10.1128/AEM.03327-16).',
        ),
    ],
    'act2_title': (
        'Act II — How the Teaching Model Works: Kadlec–Knight k-C* Decay & Single-Slope UV-C Dose'
    ),
    'act2_analogy': (
        'Compare a stagnant garden hose in summer sun with a shallow mountain brook over gravel. '
        'Warm water left still in a hose grows slimy film, whereas water moving through clean '
        'gravel and bright sunlight stays clearer. Where the analogy stops: a mountain brook has '
        'no buried reed rhizosphere or heated return pipe, turbid water scatters ultraviolet '
        'light, and one UV rate constant cannot represent every microbe.'
    ),
    'act2_plain_primer': (
        'Two sliders drive the teaching script below. Wetland Hydraulic Retention Time sweeps '
        'outdoor gravel residence from 0.8 to 6.0 days against an illustrative 85.0 percent '
        'removal threshold. Next, 254 nm UV-C Reactor Fluence sweeps indoor ultraviolet dose from '
        '10 to 80 millijoules per square centimeter against an illustrative 4.00-log threshold. '
        'Readout 3 stays fixed at 60.0 degrees Celsius and 0.65 meters per second as illustrative '
        'text, and none of these model outputs is a safety check or infection-control advice.'
    ),
    'distill_diagram': {
        'analogy_title': 'Mountain Brook vs Stagnant Hose',
        'analogy_sub': 'Moving water and ultraviolet light limit slimy microbial film',
        'force_a_title': 'Wetland Retention Time (τ_HRT)',
        'force_a_sub': 'Sweeps 0.8 to 6.0 d; ≥ 85.0% model BOD removal from 2.0 d upward',
        'force_b_title': '254 nm UV-C Fluence (H_UV)',
        'force_b_sub': 'Sweeps 10 to 80 mJ/cm²; ≥ 4.00-Log model dose from 34 mJ/cm² upward',
        'threshold_title': 'Illustrative Model Thresholds (Not for Design)',
        'threshold_pass': 'Model: ≥ 85.0% BOD_5 removal and ≥ 4.00-Log UV-C (60.0 °C fixed text)',
        'threshold_fail': 'Model: below 85.0% (τ ≤ 1.8 d) or below 4.00-Log (H_UV ≤ 33 mJ/cm²)',
    },
    'act2_intuition': _INTUITION_LEAD,
    'act2_deepening': (
        'The outdoor reed bed and the indoor potable loop do not share water. In a physical gravel '
        "bed, Darcy's law Q = K_s · A_c · S governs horizontal seepage, though the browser script "
        'varies retention time τ_HRT directly without solving hydraulic head. If reclaimed '
        'greywater were treated with UV for non-potable reuse, suspended solids would scatter '
        'photons. Here the potable UV-C calculation receives no greywater, and any offset-drain '
        'basin sketch remains untested.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Outdoor Wetland Retention τ_HRT): Check that an assumed 48 m² bed '
            '(porosity φ = 0.38, 0.65 m saturated depth below a 150 mm dry cap) at 3.7 m³/d gives '
            '48 × 0.65 × 0.38 / 3.7 = 3.204 d (3.2 d) and 95.1% BOD_5 removal (140 → 6.8 mg/L); '
            'stepping τ_HRT from 1.8 d (84.8%) to 2.0 d (87.4%) crosses the 85.0% threshold.'
        ),
        (
            'Experiment 2 (Single-Slope UV-C Fluence & 33 vs 34 mJ/cm² Step): At H_UV = 45 mJ/cm², '
            'logRed = 0.12 × 45 = 5.40-Log. Step Slider 2 to 33 mJ/cm² to read 3.96-Log (below '
            '4.00-Log, alert active), then to 34 mJ/cm² to read 4.08-Log (at or above target).'
        ),
        (
            'Experiment 3 (Fixed Thermal Readout & Concept Boundary): Move both sliders across '
            'their full ranges and observe that Readout 3 (60.0 °C · v = 0.65 m/s (fixed text)) '
            'stays constant; the page models arithmetic only and sizes no real plumbing.'
        ),
    ],
    'act4_title': 'Act IV — Open Transport Solvers & the Non-Clinical Water Boundary',
    'act4_human_ai': _HUMAN_AI,
    'act4_deepening': (
        'Future research prototypes—not built or tested here—could pair pipe-temperature and '
        'flow-velocity sensors with manual water sampling to flag low-flow stagnation on lightly '
        'occupied floors. Whether inline optical sensors can track plumbing biofilm changes '
        'reliably remains an open engineering question, and this folio draws no clinical or '
        'operational conclusion.'
    ),
    'cf_bridge': (
        'Kotay et al. (2017, DOI 10.1128/AEM.03327-16) used a fluorescent marker organism to '
        'model how bacteria disperse from hand-washing sink-trap reservoirs. This page is an '
        'untested teaching explanation, not a plumbing or clinical design method. No health '
        'outcome is reported.'
    ),
    'sources': [
        'ASHRAE Standard 188 (2021 edition; first published 2015). Legionellosis: Risk Management for Building Water Systems.',
        'Kadlec, R. H., & Knight, R. L. (1996). Treatment Wetlands (1st ed.). Lewis Publishers / CRC Press.',
        'Kadlec, R. H., & Wallace, S. (2008). Treatment Wetlands (2nd ed.). CRC Press. DOI: 10.1201/9781420012514.',
        'Kotay, S., Chai, W., Guilford, W., Barry, K., & Mathers, A. J. (2017). Spread from the Sink to the Patient: In Situ Study Using Green Fluorescent Protein (GFP)-Expressing Escherichia coli To Model Bacterial Dispersion from Hand-Washing Sink-Trap Reservoirs. Applied and Environmental Microbiology, 83(8), e03327-16. DOI: 10.1128/AEM.03327-16.',
        'Hijnen, W. A. M., Beerendonk, E. F., & Medema, G. J. (2006). Inactivation credit of UV radiation for viruses, bacteria and protozoan (oo)cysts in water: A review. Water Research, 40(1), 3–22. DOI: 10.1016/j.watres.2005.10.030.',
        'Vymazal, J. (2005). Horizontal sub-surface flow and hybrid constructed wetlands systems for wastewater treatment. Ecological Engineering, 25(5), 478–490. DOI: 10.1016/j.ecoleng.2005.07.010.',
        'Burns, K. J., Vasil, G. M., Oishi, J. S., Lecoanet, D., & Brown, B. P. (2020). Dedalus: A flexible framework for numerical simulations with spectral methods (DedalusProject/dedalus, https://github.com/DedalusProject/dedalus). Physical Review Research, 2(2), 023068. DOI: 10.1103/PhysRevResearch.2.023068.',
        'Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016). Discovering governing equations from data by sparse identification of nonlinear dynamical systems. Proceedings of the National Academy of Sciences, 113(15), 3932–3937. DOI: 10.1073/pnas.1517384113.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-labelledby="tp-a06-svg-title">\n'
        '            <title id="tp-a06-svg-title">Separate outdoor Kadlec-Knight wetland BOD_5 decay model and indoor 5.40-Log UV-C calculation</title>\n'
        '            <rect x="45" y="45" width="265" height="135" fill="var(--tp-verdigris)" fill-opacity="0.10" stroke="var(--tp-verdigris)" stroke-width="2"/>\n'
        '            <path data-custom-curve="1" d="M 60 65 Q 160 155 295 162" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.5"/>\n'
        '            <text x="55" y="34" font-size="11" fill="var(--tp-verdigris)">Outdoor Wetland (τ = 3.2 d · 95.1% BOD Model)</text>\n'
        '            <text x="68" y="95" font-size="11" fill="currentColor">Assumed: 140 → 6.8 mg/L (non-potable)</text>\n'
        '            <rect x="355" y="45" width="280" height="135" fill="var(--tp-prussian)" fill-opacity="0.10" stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '            <line x1="375" y1="62" x2="615" y2="165" stroke="var(--tp-minium)" stroke-width="2.8"/>\n'
        '            <text x="358" y="34" font-size="11" fill="var(--tp-prussian)">Isolated Potable Loop: 60 °C Fixed + UV-C Model</text>\n'
        '            <text x="380" y="92" font-size="11" fill="var(--tp-minium)">0.12 H_UV at 45 mJ/cm² → 5.40-Log (model)</text>\n'
        '            <text x="380" y="148" font-size="11" fill="currentColor">Explanatory model only (not measured)</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Indoor glass trough of layered gravel and green reeds piped to a blue-lit steel '
        'ultraviolet cylinder in a white room.'
    ),
    'caption': (
        'Conceptual Vision Plate A.06-V (Imagining What It Would Look Like) · AI-generated '
        'illustration of a gravel reed bed piped to a blue-lit steel ultraviolet chamber in a '
        "white room: an artistic picture only; in this folio's explanatory model the outdoor "
        'greywater reed bed and indoor potable UV-C loop do not connect, and nothing here is a '
        'measurement or design.'
    ),
}

DISPATCH = {
    'kicker': 'HYDRO-TECTONIC TEACHING DISPATCH · SEPARATE WETLAND & POTABLE LOOP MODELS',
    'headline': 'Sink-Trap Dispersal Studies Motivate Separating Greywater Reuse from Potable Loops',
    'body': (
        'Kotay et al. (2017, DOI 10.1128/AEM.03327-16) modeled bacterial dispersion from '
        'hand-washing sink traps with a GFP marker organism. This folio contrasts an exterior '
        'k-C* greywater wetland calculation with an isolated indoor 45 mJ/cm² UV-C (5.40-Log '
        'model) and fixed 60 °C note; none of its numbers sizes a real system.'
    ),
}

META_3D = (
    'Schematic 3D Surface: Separate Wetland Terraces & UV-C Cone (Illustrative)',
    'X / Z: Schematic Spatial Grid · Y: Uncalibrated Illustrative Heightfield (Not Solved from k-C*)',
)

ES_TRANSLATION = {
    'title_es': (
        'Agua Neta Cero y Humedales Construidos para Aguas Grises: Filtración Subsuperficial '
        'de Darcy, Fotólisis UV-C y Recirculación de Agua Caliente'
    ),
    'subtitle_es': (
        'Explicación arquitectónica e hidrobiológica, no un método de diseño hidráulico, '
        'sanitario ni de control de infecciones: cómo un lecho subsuperficial de carrizos '
        'modela una reducción de DBO_5 afuera mientras una red interior separada combina '
        'texto fijo de 60 °C con un modelo UV-C de 254 nm.'
    ),
    'act1_title_es': 'Acto I — Los carrizos de Käthe Seidel en canales de grava',
    'why_es': (
        'Una manguera tibia estancada al sol forma una película viscosa en pocos días, mientras '
        'un arroyo somero sobre grava limpia se mantiene más claro. Donde termina la '
        'comparación: el arroyo no tiene rizosfera enterrada ni retorno caliente, la turbidez '
        'dispersa la luz ultravioleta y una sola constante UV no representa a cada microbio.'
    ),
    'plain_es': (
        'Casi todos los edificios usan el agua en un solo sentido: sale por lavabos y regaderas '
        'y termina en el drenaje. Al mismo tiempo, el agua tibia estancada en tuberías '
        'interiores puede formar capas viscosas de bacterias, como una manguera olvidada al sol. '
        'Por eso un edificio enfrenta dos tareas opuestas en dos redes de agua totalmente '
        'separadas. Afuera, lechos enterrados de grava con carrizos filtran el agua gris '
        'mediante sus raíces para reutilizarla en inodoros y riego. Adentro, la red de agua '
        'potable separada circula caliente sin detenerse y pasa por una cámara de luz '
        'ultravioleta. Esa luz daña el material genético de las bacterias para limitar su '
        'multiplicación antes de la llave. Este folio es una explicación didáctica, no un '
        'método de diseño hidráulico, sanitario ni clínico. Ninguna de sus cifras puede usarse '
        'en un edificio ni en una red de agua real.'
    ),
    'deep_es': (
        'Este modelo explicativo aísla el carrizal exterior de la red potable interior. En el '
        'humedal (48 × 0.65 × 0.38 / 3.7 = 3.204 d, mostrado 3.2 d), con C_in = 140 mg/L, '
        'C* = 3.0 mg/L y k = 1.12 d⁻¹ supuestos, C_out = 3.0 + 137 · e^(−1.12 · τ) da 6.8 mg/L '
        '(95.1%; umbral ≥ 85.0% desde τ = 2.0 d con 87.4%, frente a 84.8% en 1.8 d). La tarjeta '
        '3 (60.0 °C · v = 0.65 m/s (fixed text)) es texto fijo y ASHRAE 188 no fija estas '
        'cifras. El control UV-C calcula 0.12 · H_UV: 5.40-Log a 45 mJ/cm², 3.96-Log a 33 mJ/cm² '
        '(bajo 4.00-Log) y ≥ 4.00-Log desde 34 mJ/cm² (4.08-Log). Ninguna cifra puede usarse en '
        'una obra real.'
    ),
 'act1_dropcap_es': 'En los cincuenta, la botánica Käthe Seidel usó carrizos en canales de grava para probar si las raíces y microbios limpiaban aguas residuales. Luego, ingenieros civiles diseñaron flujos horizontales bajo piedra seca con Phragmites australis para ocultar el proceso. Reutilizar agua en edificios implica dos retos opuestos: afuera, el lecho de grava fomenta microbios que digieren jabones y materia orgánica; adentro, las tuberías de agua potable deben evitar biofilms antes de llegar a la llave o regadera. Esto es una explicación, no un método de diseño. No uses sus valores en sistemas reales.',
 'act1_body_es': 'Vymazal (2005, DOI 10.1016/j.ecoleng.2005.07.010) vincula los experimentos de Seidel con los humedales de flujo subsuperficial horizontal. Kadlec y Knight (1996) popularizaron la ecuación k-C* de primer orden; Kadlec y Wallace (2008, DOI 10.1201/9781420012514; indexada por Scite ML, Nicholson et al. 2021, DOI 10.1162/qss_a_00146) usan el modelo P-k-C* de tanques en serie. Esta página usa k-C* con constantes asumidas (eliminación de DBO_5 del 95.1% en 3.2 días). La norma ASHRAE Standard 188 gestiona riesgos de Legionella, pero no define estos valores. Las redes de aguas grises y potables están aisladas; no uses estos datos para dimensionar instalaciones.',
 'act1_stakes_es': 'Tradicionalmente, el agua municipal se usa una vez y se desecha. Los accesorios de bajo flujo reducen la demanda, pero crean tramos muertos donde el agua tibia se estanca. Bacterias oportunistas forman biofilms y se dispersan vía gotas (Kotay et al. 2017, DOI 10.1128/AEM.03327-16). Por eso, para mantener la higiene, el lecho de carrizos exterior debe estar estrictamente aislado del sistema de agua potable interior.',
 'pullquote_es': '"Dos redes, dos regímenes opuestos: cultivar biofilm en la zona radicular exterior y limitarlo en las tuberías de agua potable."',
 'act2_analogy_es': 'Compara una manguera estancada al sol con un arroyo sobre grava. El agua inmóvil en la manguera crea una película viscosa; el agua en movimiento sobre grava y luz solar es más clara. Pero el arroyo no tiene rizosfera de carrizos ni tubería de retorno, y la turbidez dispersa la luz UV, por lo que una sola constante no basta.',
 'act2_plain_primer_es': 'Usa dos deslizadores: el Tiempo de Retención Hidráulica ajusta la permanencia en grava (0.8 a 6.0 días) frente a un umbral ilustrativo del 85.0%. La Fluencia del Reactor UV-C de 254 nm ajusta la dosis interior (10 a 80 mJ/cm²) frente a un umbral de 4.00 log. La Lectura 3 es texto ilustrativo fijo (60.0 °C y 0.65 m/s). No es una verificación de seguridad ni asesoría médica.',
 'act2_intuition_es': 'Este modelo combina la degradación de un humedal exterior con un cálculo UV interior. Afuera, el flujo pistón k-C* dicta que C_out = C* + (C_in − C*) · e^(−k · τ_HRT) (Kadlec & Knight 1996; cf. P-k-C* en Kadlec & Wallace 2008, DOI 10.1201/9781420012514). Con C_in = 140 mg/L, C* = 3.0 mg/L y k = 1.12 d⁻¹, un τ_HRT = 3.2 d da C_out = 6.8 mg/L (95.1% de eliminación). Adentro, la Lectura 3 es fija (60.0 °C · v = 0.65 m/s). El Deslizador 2 calcula logRed = 5.4 · (H_UV / 45) = 0.12 · H_UV (5.40-Log a 45 mJ/cm²). Hijnen et al. (2006, DOI 10.1016/j.watres.2005.10.030) indican que una sola constante no representa a todos los organismos.',
 'act2_deepening_es': 'El lecho exterior y el circuito potable no comparten agua. En la grava, la ley de Darcy Q = K_s · A_c · S rige la filtración, aunque el script varía τ_HRT directamente. Si las aguas grises se trataran con UV, los sólidos dispersarían los fotones. Aquí, el cálculo UV-C es solo para agua potable; el diseño de la cuenca no está probado.',
 'act4_human_ai_es': 'Marcos como Dedalus (Burns et al. 2020, DOI 10.1103/PhysRevResearch.2.023068; https://github.com/DedalusProject/dedalus) y SINDy (Brunton, Proctor, & Kutz 2016, DOI 10.1073/pnas.1517384113) podrían simular estas estimaciones hidráulicas y cinéticas. Este folio no usó estas herramientas ni fue verificado en hardware.',
 'act4_deepening_es': 'Futuros prototipos podrían usar sensores de temperatura y flujo para detectar estancamientos en pisos poco ocupados. Si los sensores ópticos pueden rastrear la biopelícula confiablemente es una pregunta abierta de ingeniería; este folio no llega a conclusiones clínicas u operativas.',
 'disc_body_es': 'Kotay et al. (2017, DOI 10.1128/AEM.03327-16) modelaron la dispersión bacteriana en trampas de lavabo con un marcador GFP. Este folio contrasta un cálculo de humedal de aguas grises exterior k-C* con un sistema UV-C interior de 45 mJ/cm² (modelo 5.40-Log) y una nota de 60 °C; los datos no dimensionan sistemas reales.',
 'steps_es': [
     'Etapa 1 (Lecho de grava): El agua gris fluye horizontalmente bajo 150 mm de grava seca y 0.65 m de profundidad saturada (lecho total 0.80 m, φ = 0.38 y K_s = 120 m/d; los deslizadores no resuelven la filtración de Darcy).',
     'Etapa 2 (Degradación k-C* de Kadlec–Knight): Con C_in = 140 mg/L, C* = 3.0 mg/L y k = 1.12 d⁻¹, τ = 3.2 d resulta en C_out = 6.804 mg/L (6.8 mg/L, eliminación del 95.1%; ≥ 85.0% desde τ = 2.0 d).',
     'Etapa 3 (Recirculación interior): La Lectura 3 muestra texto fijo de 60.0 °C y v = 0.65 m/s (sobre un piso ilustrativo de 0.6 m/s) en un circuito potable aislado; no se recalcula con deslizadores.',
     'Etapa 4 (Modelo UV-C 254 nm): Con 0.12 log por mJ/cm², H_UV = 45 mJ/cm² da 5.40-Log (3.96-Log a 33 mJ/cm², bajo el objetivo; ≥ 4.00-Log desde 34 mJ/cm²).',
 ],
 'rules_es': [
     'Advertencia (no probado en hardware): es un modelo educativo, no un método de diseño de plomería, humedales o control de infecciones; no uses estos datos en sistemas de agua reales.',
     'Humedal exterior: con C_in = 140 mg/L, C* = 3.0 mg/L, k = 1.12 d^-1 (k-C* de Kadlec & Knight 1996 vs P-k-C* de Kadlec & Wallace 2008, DOI 10.1201/9781420012514), C_out = 3.0 + 137 * exp(-1.12 * tau) estima 6.8 mg/L (95.1% eliminación) en tau = 3.2 d y ≥ 85.0% desde tau = 2.0 d (87.4% vs 84.8% en 1.8 d); no modela la filtración de Darcy Q = K_s * A_c * S.',
     'Circuito potable interior: la Lectura 3 (60.0 C, v = 0.65 m/s sobre piso ilustrativo de 0.6 m/s) es texto fijo; el Estándar 188 de ASHRAE no avala estas estimaciones no probadas.',
     'Aritmética UV-C: logRed = 5.4 * (H_UV / 45) = 0.12 * H_UV da 5.40-Log a 45 mJ/cm^2, 3.96-Log a 33 mJ/cm^2 (< 4.00-Log) y 4.08-Log a 34 mJ/cm^2; considera estas reducciones como estimaciones, no como mediciones.',
 ],
 'walkthrough_es': [
     'Experimento 1 (τ_HRT): Revisa que un lecho de 48 m² (φ = 0.38, 0.65 m saturados bajo 150 mm secos) a 3.7 m³/d dé 48 × 0.65 × 0.38 / 3.7 = 3.204 d (3.2 d) y eliminación de BOD_5 del 95.1% (140 → 6.8 mg/L); al ajustar τ_HRT de 1.8 d (84.8%) a 2.0 d (87.4%), cruzas el umbral del 85.0%.',
     'Experimento 2 (Fluencia UV-C): A H_UV = 45 mJ/cm², logRed = 0.12 × 45 = 5.40-Log. Mueve el Deslizador 2 a 33 mJ/cm² para ver 3.96-Log (bajo 4.00-Log, alerta activa) y luego a 34 mJ/cm² para ver 4.08-Log (en el objetivo).',
     'Experimento 3 (Límite conceptual): Mueve los deslizadores y nota que la Lectura 3 (60.0 °C · v = 0.65 m/s) es texto fijo; la página solo modela aritmética, no dimensiona plomería real.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Arroyo de montaña vs manguera estancada',
     'analogy_sub': 'El flujo de agua y la luz UV limitan la película microbiana',
     'force_a_title': 'Tiempo de retención (τ_HRT)',
     'force_a_sub': 'Rango 0.8-6.0 d; eliminación de BOD ≥ 85.0% desde 2.0 d',
     'force_b_title': 'Fluencia UV-C 254 nm (H_UV)',
     'force_b_sub': 'Rango 10-80 mJ/cm²; dosis ≥ 4.00-Log desde 34 mJ/cm²',
     'threshold_title': 'Umbrales del modelo (No para diseño)',
     'threshold_pass': 'Modelo: BOD_5 ≥ 85.0% y UV-C ≥ 4.00-Log (60.0 °C fijo)',
     'threshold_fail': 'Modelo: < 85.0% (τ ≤ 1.8 d) o < 4.00-Log (H_UV ≤ 33 mJ/cm²)',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA A.06-A · NIVEL FREÁTICO',
     'body': 'Mantén el nivel freático 150 mm bajo la grava seca (0.65 m saturados en lecho de 0.80 m) para evitar aguas grises estancadas.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA A.06-B · CONCEPTUAL CSI 22 13 00 / 22 42 00 (NO ES ESPECIFICACIÓN)',
     'body': 'Kotay et al. (2017, DOI 10.1128/AEM.03327-16) modelaron la dispersión en trampas de lavabo con E. coli GFP. Cualquier accesorio aquí es un bosquejo conceptual, no una especificación ni diseño real.',
 },
}
