#!/usr/bin/env python3
"""Folio E.04 (ENGINEERING): Counter-Current Enthalpy Recovery Exchangers: Effectiveness–NTU, Membrane Sorption, and Frost Limits."""
from __future__ import annotations

SLUG = 'e04'

PILLAR = 'engineering'

_SCITE_RECORD = {
    'doi': '10.1115/1.3644004',
    'fetched_on': '2026-12-26',
    'citing_publications': 2274,
    'total_smart_citations': 1267,
    'supporting': 21,
    'mentioning': 1207,
    'contrasting': 0,
    'unclassified': 39,
    'retracted': False,
    'summary': (
        'Scite index entry [observed: Scite ML citation classification, accessed 2026-12-26; '
        'Nicholson et al. 2021, DOI 10.1162/qss_a_00146] for the Journal of Applied Mechanics '
        'record of Compact Heat Exchangers by Kays (DOI 10.1115/1.3644004): 2,274 citing '
        'publications (distinct from 1,267 indexed citation statements: 21 supporting, 1,207 '
        'mentioning, 0 contrasting, 39 unclassified) and no retraction notice. Counts describe '
        "that 1960 record, not this folio's teaching model."
    ),
}

FOLIO = {
    'folio_id': 'E.04',
    'slug': 'e04',
    'pillar': 'engineering',
    'category_code': 'E',
    'title': 'Counter-Current Enthalpy Recovery Exchangers: Effectiveness–NTU, Membrane Sorption, and Frost Limits',
    'subtitle': (
        'An explanatory heat- and moisture-transfer model, not an HVAC or building design method: '
        'balanced counter-current effectiveness (88.2% sensible and 79.4% latent at defaults) and '
        'an illustrative linear frost estimate; no number here belongs on real equipment.'
    ),
    'date_published': '2026-11-01',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.2',
    'status_badge': 'CIVIL & HVAC · REV 1.2',
    'primary_kernel': 'skills/engineering/e04/verify_e04_enthalpy_ntu.py',
    'kernel_verdict': 'Checked against stdlib ε-NTU & finite-volume BVP script',
    'kernel_verdict_es': 'Comprobado con el script stdlib ε-NTU y BVP de volumen finito',
    'governing_law': 'ε = NTU / (1 + NTU) · Bi_m = h_m δ_m / D_w · CSI 23 72 23',
    'governing_law_latex': r"\varepsilon = \frac{\mathrm{NTU}}{1 + \mathrm{NTU}}, \\ \mathrm{Bi}_m = \frac{h_m \delta_m}{D_w}, \quad \mathrm{CSI\;23\;72\;23}",
    'colophon': {
        'identifier': 'E.04 · Coupled Heat & Mass Transfer · Teaching Model',
        'kernels': 'ε = NTU / (1 + NTU) (Balanced Counter-Current) · Series Biot Resistance',
        'benchmarks': 'Model values: ε_s = 7.5/8.5 = 88.2% · ε_l = 3.85/4.85 = 79.4% · T_frost = −12.5 °C',
        'bridge': 'Counter-Current Exchange ↔ How the Nose Warms and Humidifies Air (an analogy)',
    },
    'sliders': [
        {
            'label': 'Sensible Transfer Units (NTU_s)',
            'min': 1.0,
            'max': 12.0,
            'step': 0.1,
            'value': 7.5,
            'unit': 'NTU = ',
        },
        {
            'label': 'Membrane Moisture NTU (NTU_m)',
            'min': 0.5,
            'max': 8.0,
            'step': 0.05,
            'value': 3.85,
            'unit': 'NTU_m = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Balanced Counter-Current Flow, C_r = 1.0): At NTU = 7.5, sensible '
            'effectiveness reaches ε_s = NTU / (1 + NTU) = 7.5 / 8.5 = 88.2%, whereas balanced '
            'parallel flow caps below 50.0%.'
        ),
        (
            'Stage 2 (Membrane Vapor Permeation): Water vapor sorbs into and diffuses across a '
            'dense hydrophilic membrane. With air-equivalent diffusivity D_w across δ_m = 25 μm '
            'and assumed Bi_m = h_m δ_m / D_w = 0.26, 1/U_m = (2 + Bi_m)/h_m; cross-leakage of '
            'other gases depends on the product and is not modeled.'
        ),
        (
            'Stage 3 (Illustrative Frost Threshold): Transferring moisture lowers the exhaust dew '
            'point. Using unrounded ε_l,ref = 3.85 / 4.85 ≈ 79.4%, the assumed linear formula '
            'T_frost = −3.0 − 9.5 (ε_l / ε_l,ref) °C gives −12.5 °C at defaults (an illustration, '
            'not a psychrometric calculation).'
        ),
        (
            'Stage 4 (Laminar Channel Asymptote): Fully developed laminar flow between wide '
            'parallel plates at uniform wall temperature gives Nu ≈ 7.54 (Kays & London 1984); '
            'the 118 Pa pressure drop at 2.1 m/s is a fixed illustrative figure.'
        ),
    ],
    'readouts': [
        {
            'label': 'Sensible Effectiveness (ε_s, Model)',
            'label_es': 'Efectividad sensible (ε_s, modelo)',
            'value': '88.2% (NTU = 7.5, model)',
        },
        {
            'label': 'Latent Moisture Recovery (ε_l, Model)',
            'label_es': 'Recuperación latente de humedad (ε_l, modelo)',
            'value': '79.4% (NTU_m = 3.85, model)',
        },
        {
            'label': 'Frost-Free Outdoor Limit (Illustrative)',
            'label_es': 'Límite exterior sin escarcha (ilustrativo)',
            'value': '−12.5 °C (illustrative linear estimate; −3.0 °C sensible-only)',
        },
        {
            'label': 'Model & Scope Boundary (Fixed Text)',
            'label_es': 'Alcance del modelo (texto fijo)',
            'value': 'BALANCED C_r = 1 · TEACHING MODEL (FIXED TEXT)',
        },
    ],
    'spec_plate': {
        'division': 'CONCEPT NOTE · CSI 23 72 23 / 23 41 33 FILING LABELS (NOT A SPEC)',
        'title': 'Counter-Current Polymer-Membrane Enthalpy Core Concept Note',
        'body': (
            'Explanatory concept note, not a certified product or HVAC design method: a '
            'counter-current enthalpy recovery core with a vapor-selective polymer membrane and a '
            'separate filtration stage. Exhaust air transfer ratio (EATR) and leakage require '
            'laboratory testing; no value was measured here, and no number belongs on real work.'
        ),
        'meta': (
            'Explanatory note · CSI 23 72 23 is a filing label only; no Passive House, Eurovent, '
            'ASHRAE, or EN 308 test stands behind this folio'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE E.04-A · AN ANALOGY: THE NOSE AS A HEAT AND MOISTURE EXCHANGER',
        'body': (
            'The nose warms and humidifies inhaled air and recovers part of that heat and water on '
            'exhalation, but by alternating flow over one moist lining rather than two steady '
            'streams across a membrane. It is an analogy only.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE E.04-B · CONCEPT NOTE · CSI 23 72 23 FILING LABEL (NOT A SPEC)',
        'body': (
            'Untested concept note for a counter-current polymer-membrane enthalpy core with '
            'separate filtration. Leakage, frost, and pressure drop must be measured on real '
            'hardware; none are claimed here.'
        ),
    },
    'skill': {
        'filename': 'counter-current-enthalpy-exchanger-SKILL.md',
        'name': 'counter-current-enthalpy-exchanger',
        'description': (
            'Explanatory heat- and moisture-transfer reference (not an HVAC, mechanical, or '
            'building design method) for balanced counter-current effectiveness-NTU exchangers, '
            'membrane Biot series resistance, and an illustrative frost estimate; no number here '
            'may be used on real equipment.'
        ),
        'rules': [
            (
                'Explanatory teaching model only, not an HVAC, mechanical, or building design '
                'method (none of its numbers may be used on real equipment): for balanced '
                'counter-current flow (C_r = C_min / C_max = 1), compute effectiveness '
                'epsilon_cc = NTU / (1 + NTU) and contrast against parallel flow '
                'epsilon_par = (1 - exp(-2 * NTU)) / 2.'
            ),
            (
                'With sorption-partitioned (air-equivalent) membrane diffusivity D_w and two '
                'gas-side boundary layers 2 / h_m, evaluate series resistance '
                '1 / U_m = 2 / h_m + delta_m / D_w = (2 + Bi_m) / h_m where '
                'Bi_m = h_m * delta_m / D_w.'
            ),
            (
                'Label T_frost = -3.0 - 9.5 * (epsilon_l / epsilon_l_ref) with '
                'epsilon_l_ref = 3.85 / 4.85 as an uncalibrated linear teaching illustration, '
                'not a psychrometric frost calculation or code check.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.2',
            'date': '2026-11-14',
            'summary': (
                'REV 1.2 (Redated 2026-11-14): Grounding revision. Unverified compliance claims '
                'on the specification plate (Passive House, Eurovent, EN 308), plus '
                'zero-pathogen-crossover and >99.6% aerosol claims, were withdrawn as unsourced; '
                'the 1960 Journal of Applied Mechanics record date was corrected; the invented '
                '1915 and 1955 scenes were replaced with plain dates; and the −12.5 °C frost '
                'figure was labeled an illustrative linear estimate.'
            ),
            'opus': (
                'Review: DOIs checked in Crossref and Scite on 2026-11-14 (tallies refreshed '
                '2026-12-26); subsequent improve pass added verify_e04_enthalpy_ntu.py checking '
                'the balanced ε-NTU limit, finite-volume BVP, Biot series resistance, and linear '
                'frost illustration (no hardware test claimed).'
            ),
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-11-02',
            'summary': (
                'REV 1.1 (Redated 2026-11-02): Added counter-current enthalpy recovery '
                '(epsilon = NTU / (1 + NTU)) and membrane vapor permeation discussion.'
            ),
            'opus': (
                'Arithmetic check that epsilon_s = 88.2% (NTU = 7.5) and epsilon_l = 79.4% '
                '(NTU_m = 3.85) follow from NTU / (1 + NTU); earlier "Verified" wording '
                'withdrawn in REV 1.2.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-01',
            'summary': (
                'REV 1.0 (Published 2026-11-01): Initial 5-Act monograph on counter-current '
                'membrane enthalpy recovery and frost thresholds.'
            ),
            'opus': 'Initial edition; earlier "Verified" wording withdrawn in REV 1.2.',
        },
    ],
    'volume': 2,
    'volume_code': 'VOL. 02',
    'reading_time': '11 MIN READ',
    'word_count': '2,680 WORDS',
    'scite': _SCITE_RECORD,
}

LONGFORM_DATA = {
    'reading_time': '11 MIN READ',
    'word_count': '2,680 WORDS',
    'scite': _SCITE_RECORD,
    'act1_title': 'Act I — Two air streams flowing in opposite directions',
    'act1_dropcap': (
        'In 1915 the German engineer Wilhelm Nusselt applied dimensionless similarity analysis to '
        'convective heat transfer, naming the scaling approach used across exchangers today. '
        'Researchers later carried that same dimensionless framework from dry heat transfer into '
        'vapor mass transfer. In 1955 at Stanford University, William Kays and Alexander London '
        'published Compact Heat Exchangers, organizing exchanger performance around transfer units '
        'rather than trial and error. Their tables highlighted a sharp directional contrast. With '
        'two streams of equal heat capacity running in the same direction, heat recovery stalls at '
        'one half, whereas opposing streams climb steadily. Turn one stream around into '
        'counter-current flow, and outgoing warmth can preheat incoming cold air along each '
        'channel. Everything on this page is an explanatory teaching model, not a mechanical, '
        'ventilation, or building design method, and none of its numbers belong on real equipment.'
    ),
    'act1_plain_bridge': (
        'Fresh winter air costs indoor heat. Crack a window in January, and furnace warmth plus '
        'room humidity escape outdoors fast. An enthalpy recovery core instead routes outgoing '
        'room air and incoming outdoor air through alternating slots. Stale, warm indoor air '
        'leaving the building warms and humidifies fresh, chilly outdoor air entering the rooms '
        'through thin membrane sheets. The two air streams stay in separate channels. Heat '
        'conducts across the solid polymer film while water vapor dissolves into its hydrophilic '
        'matrix and diffuses to the dry side. Moving part of that moisture upstream lowers '
        'condensation risk in cold exhaust passages, though real cores still need laboratory '
        'frost testing. This page offers a simplified classroom explanation, not a mechanical or '
        'ventilation design method, so none of its numbers belong on real equipment.'
    ),
    'act1_body': (
        'Human nasal passages warm and humidify inhaled air and reclaim part of both on '
        'exhalation, though by alternating flow over one wet lining rather than two separated '
        'channels. Building energy recovery ventilators instead separate outgoing and incoming '
        'streams across dense, vapor-permeable polymer membranes (ASHRAE 2021; Zhang 2012). '
        "Building on Kays and London's effectiveness–NTU method (Kays 1960, DOI "
        '10.1115/1.3644004; Kays & London 1984) and laminar duct asymptotes, counter-current '
        'cores transfer sensible heat by conduction while water vapor sorbs into hydrophilic '
        'polymer domains and diffuses down the vapor-pressure gradient. How much air or '
        'contaminant crosses a real core is a product property that must be measured, and '
        'nothing here substitutes for mechanical design.'
    ),
    'act1_stakes': (
        'Sizing a cold-climate ventilator from sensible heat by itself omits phase change. In '
        'sub-freezing weather, warm humid exhaust air can cool below both its dew point and '
        '0 °C inside the core so condensate freezes and blocks channels (ASHRAE 2021). '
        'Moisture-permeable membranes transfer part of that vapor to the supply stream before '
        'saturation, which laboratory studies report can delay condensation and frost relative '
        'to impermeable plates (Van Vu & Dvořák 2017, DOI 10.1051/epjconf/201714302080). In '
        'warm humid climates, latent transfer similarly reduces incoming moisture loads. '
        'Practicing engineers pair psychrometric balances with measured membrane data; this '
        'folio presents an uncalibrated teaching simplification.'
    ),
    'pullquote': (
        '"With two equal streams, parallel flow can recover at most half the heat; counter flow '
        'approaches all of it as the exchanger grows."'
    ),
    'chronology': [
        (
            '1915',
            'Wilhelm Nusselt applies dimensionless similarity analysis to convective heat transfer.',
        ),
        (
            '1955',
            'William Kays & Alexander London publish the first edition of Compact Heat Exchangers, '
            'systematizing the effectiveness–NTU method.',
        ),
        (
            '1960',
            'A Journal of Applied Mechanics notice (Kays 1960, DOI 10.1115/1.3644004) indexes '
            'Compact Heat Exchangers in the archival literature.',
        ),
        (
            '1984–2017',
            'Kays & London (1984, 3rd ed.), Zhang (2012), and Van Vu & Dvořák (2017, DOI '
            '10.1051/epjconf/201714302080) analyze conjugate heat and membrane moisture exchange.',
        ),
    ],
    'act2_title': (
        'Act II — How It Works: Balanced Counter-Current NTU & Series Membrane Vapor Resistance'
    ),
    'act2_analogy': (
        'Think of two commuter trains passing each other in opposite directions on a snowy '
        'afternoon. Passengers on the heated departing train hand warm mugs of tea across the '
        'windows to passengers on the incoming chilly train along the entire track. Arriving '
        'riders step off nearly as warm as the ones leaving, without anyone switching cars. '
        'Where the analogy stops: train passengers pass sealed mugs directly, whereas heat '
        'conducts across a solid polymer film while water vapor must sorb into the dense '
        'membrane and diffuse across air boundary layers, and liquid condensate can still freeze '
        'inside cold exhaust channels.'
    ),
    'act2_plain_primer': ('To see how this energy recovery core functions in practice, our model '
                      'features two primary adjustments that govern the transfer process. The '
                      'first adjustment is the Sensible Transfer Units dial, which represents the '
                      'effective surface area and thermal conductivity available for swapping dry '
                      'heat. Turning this dial up is like lengthening the train platforms and '
                      'adding more passenger windows, allowing thermal energy to glide '
                      'effortlessly across the thin membrane dividers until the two streams nearly '
                      'match temperatures. The second adjustment is the Membrane Moisture NTU '
                      'dial, which represents the chemical capacity of the specialized membrane to '
                      'absorb and transport water vapor. Raising this moisture control lets more '
                      'water vapor dissolve into the membrane and diffuse across '
                      'to the dry supply stream. Balancing both dials ensures that fresh '
                      'incoming air receives both the warmth and the gentle humidity needed for '
                      'healthy indoor spaces, without letting liquid water freeze into damaging '
                      'ice.'),
    'distill_diagram': {
        'analogy_title': 'Two Passing Trains & Thermos Exchange',
        'analogy_sub': 'Opposing streams transfer warmth and moisture without mixing.',
        'force_a_title': 'Sensible Heat NTU (NTU_s)',
        'force_a_sub': 'Dimensionless thermal conductance across thin polymer divider sheets.',
        'force_b_title': 'Moisture Latent NTU (NTU_m)',
        'force_b_sub': 'Dimensionless water-vapor sorption and series boundary-layer conductance.',
        'threshold_title': 'Illustrative Frost Estimate (Not Psychrometric)',
        'threshold_pass': 'Higher modeled latent transfer lowers exhaust humidity in the toy model.',
        'threshold_fail': 'Sub-freezing exhaust condensate can ice channels; real cores need testing.',
    },
    'act2_intuition': (
        'In a balanced counter-current enthalpy core (C_r = C_min / C_max = 1), outgoing indoor '
        'air flows opposite to incoming outdoor air across dense, non-porous hydrophilic '
        'membranes (Zhang 2012; ASHRAE 2021). Sensible heat conducts across the film under '
        'NTU_s = U_s A / C_min, while water vapor sorbs and diffuses under dimensionless '
        'NTU_m = ρ_da U_m A / m_dot_da (with dry-air density ρ_da). Taking the C_r -> 1 limit of '
        "Kays and London's counter-current relation "
        '(1 − exp[−NTU(1 − C_r)]) / (1 − C_r exp[−NTU(1 − C_r)]) yields ε = NTU / (1 + NTU) '
        '(Kays & London 1984; Kays 1960, DOI 10.1115/1.3644004). Parallel flow instead obeys '
        'ε_par = (1 − exp[−2 NTU]) / 2 < 50%. At defaults NTU_s = 7.5 and NTU_m = 3.85, the '
        'model gives ε_s = 88.2% and ε_l = 79.4%, while the uncalibrated linear estimate '
        'T_frost = −3.0 − 9.5 (ε_l / ε_l,ref) with ε_l,ref = 3.85 / 4.85 prints −12.5 °C.'
    ),
    'act2_deepening': (
        'Coupled heat and vapor exchange depends on boundary-layer resistances on both sides of '
        'the membrane (Zhang 2012). Writing D_w for the sorption-partitioned (air-equivalent) '
        'vapor diffusivity across thickness δ_m and h_m for each gas-side convective mass-transfer '
        'coefficient gives 1 / U_m = 2 / h_m + δ_m / D_w = (2 + Bi_m) / h_m, where '
        'Bi_m = h_m δ_m / D_w. At the illustrative Bi_m = 0.26 (δ_m = 25 μm), membrane diffusion '
        'contributes 0.26 / 2.26 ≈ 11.5% of total vapor resistance while the two air films '
        'contribute 88.5%. In real ducts, sorption heat release shifts local wall saturation '
        'vapor pressure and developing laminar flow departs from the uniform-wall-temperature '
        'parallel-plate asymptote Nu ≈ 7.54 (Kays & London 1984), effects omitted from this '
        'algebraic model (Van Vu & Dvořák 2017, DOI 10.1051/epjconf/201714302080).'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Counter-Current vs. Parallel Ceiling): In the Deep Lab, set NTU_s to '
            '4.2. With C_r = 1.0, counter-current sensible effectiveness is 4.2 / 5.2 = 80.8%, '
            'whereas balanced parallel flow reaches (1 − e^−8.4) / 2 = 50.0%.'
        ),
        (
            'Experiment 2 (Latent Conductance & Linear Frost Estimate): Set NTU_m to 2.83 so '
            'modeled latent recovery reads 2.83 / 3.83 = 73.9% and the illustrative linear frost '
            'estimate shifts from −12.5 °C to −11.8 °C.'
        ),
        (
            'Experiment 3 (Four-Stage Spine & Offline Verifier): Step Stages 1–4 and run '
            'skills/engineering/e04/verify_e04_enthalpy_ntu.py to check the C_r -> 1 limit and '
            '400-cell finite-volume counter-current balance.'
        ),
    ],
    'act4_title': 'Act IV — Conjugate Modeling Proposals & Engineering Scope Boundaries',
    'act4_human_ai': (
        'Offered as an untested modeling proposal rather than installed practice, building '
        'controls might pair temperature and humidity sensors with conjugate effectiveness–NTU '
        'and sorption balances to schedule defrost bypass dampers (ASHRAE 2021; Zhang 2012). '
        'Readers interested in resolving two-dimensional conjugate channel partial differential '
        'equations can inspect the open-source Dedalus spectral solver (Burns et al. 2020, '
        'https://github.com/DedalusProject/dedalus, DOI 10.1103/PhysRevResearch.2.023068). '
        'Dedalus was not run here, ventilation codes such as ASHRAE 62.1 are outside this page, '
        'and citation tallies come from Scite (Nicholson et al. 2021, DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening': (
        'Open engineering questions in membrane enthalpy recovery center on measurable transport '
        'trade-offs rather than algebraic asymptotes (Zhang 2012; Van Vu & Dvořák 2017, DOI '
        '10.1051/epjconf/201714302080): nonlinear sorption isotherms at high relative humidity, '
        'frost nucleation and defrost pressure penalties in sub-zero exhaust channels, membrane '
        'aging under cyclic wetting, and verified exhaust-air crossover testing under standards '
        'such as ASHRAE Handbook — Fundamentals (ASHRAE 2021). Any real building installation '
        'requires laboratory-tested product ratings and licensed mechanical engineering; this '
        'folio makes no claim about indoor air quality or health outcomes.'
    ),
    'sources': [
        'Kays, W. M., & London, A. L. (1984). Compact Heat Exchangers (3rd ed.). McGraw-Hill.',
        'Zhang, L. Z. (2012). Conjugate Heat and Mass Transfer in Heat Mass Exchanger Ducts. '
        'Academic Press.',
        'Kays, W. M. (1960). Compact Heat Exchangers [record of the Kays & London book]. '
        'Journal of Applied Mechanics, 27(2), 377. DOI: 10.1115/1.3644004.',
        'Van Vu, N., & Dvořák, V. (2017). Evaluating the moisture transfer of membranes for '
        'total heat exchanger. EPJ Web of Conferences, 143, 02080. DOI: '
        '10.1051/epjconf/201714302080.',
        'ASHRAE (2021). ASHRAE Handbook — Fundamentals: Psychrometrics and Air-to-Air Energy '
        'Recovery.',
        'Burns, K. J., Vasil, G. M., Oishi, J. S., Lecoanet, D., & Brown, B. P. (2020). '
        'Dedalus: A flexible framework for numerical simulations with spectral methods '
        '(DedalusProject/dedalus, https://github.com/DedalusProject/dedalus). Physical Review '
        'Research, 2(2), 023068. DOI: 10.1103/PhysRevResearch.2.023068.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
        'context of citations and classifies their intent using deep learning '
        '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
        '10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" '
        'aria-labelledby="tp-e04-svg-title">\n'
        '            <title id="tp-e04-svg-title">Balanced counter-current effectiveness '
        'NTU / (1 + NTU) versus 50% parallel-flow ceiling across NTU 0 to 12</title>\n'
        '            <line x1="60" y1="185" x2="620" y2="185" stroke="currentColor" '
        'stroke-opacity="0.4"/>\n'
        '            <line x1="60" y1="25" x2="60" y2="185" stroke="currentColor" '
        'stroke-opacity="0.4"/>\n'
        '            <line x1="60" y1="109.0" x2="620" y2="109.0" stroke="var(--tp-minium)" '
        'stroke-opacity="0.35" stroke-width="1.2" stroke-dasharray="3,3"/>\n'
        '            <g id="tp-svg-stage-1">\n'
        '              <path id="tp-e04-cc-curve" data-custom-curve="1" '
        'd="M 60.0 185.0 L 83.3 134.3 L 106.7 109.0 L 130.0 93.8 L 153.3 83.7 L 176.7 76.4 '
        'L 200.0 71.0 L 223.3 66.8 L 246.7 63.4 L 270.0 60.6 L 293.3 58.3 L 316.7 56.4 '
        'L 340.0 54.7 L 363.3 53.3 L 386.7 52.0 L 410.0 50.9 L 433.3 49.9 L 456.7 49.0 '
        'L 480.0 48.2 L 503.3 47.5 L 526.7 46.8 L 550.0 46.2 L 573.3 45.7 L 596.7 45.2 '
        'L 620.0 44.7" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.8" '
        'vector-effect="non-scaling-stroke"/>\n'
        '            </g>\n'
        '            <path id="tp-e04-par-curve" data-custom-curve="1" '
        'd="M 60.0 185.0 L 83.3 137.0 L 106.7 119.3 L 130.0 112.8 L 153.3 110.4 L 176.7 109.5 '
        'L 200.0 109.2 L 223.3 109.1 L 246.7 109.0 L 270.0 109.0 L 293.3 109.0 L 316.7 109.0 '
        'L 340.0 109.0 L 363.3 109.0 L 386.7 109.0 L 410.0 109.0 L 433.3 109.0 L 456.7 109.0 '
        'L 480.0 109.0 L 503.3 109.0 L 526.7 109.0 L 550.0 109.0 L 573.3 109.0 L 596.7 109.0 '
        'L 620.0 109.0" fill="none" stroke="var(--tp-minium)" stroke-width="2" '
        'stroke-dasharray="5,4" vector-effect="non-scaling-stroke"/>\n'
        '            <circle id="tp-e04-sens-dot" cx="410.0" cy="50.9" r="6" '
        'fill="var(--tp-verdigris)" stroke="var(--tp-vellum)" stroke-width="1.5"/>\n'
        '            <circle id="tp-e04-lat-dot" cx="239.7" cy="64.3" r="6" '
        'fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.5"/>\n'
        '            <text id="tp-e04-sens-text" x="275" y="34" font-size="10.5" '
        'font-weight="600" fill="var(--tp-verdigris)">Sensible Counter-Current ε_s = 88.2% '
        '(NTU = 7.5, model)</text>\n'
        '            <text id="tp-e04-lat-text" x="275" y="84" font-size="10.5" '
        'font-weight="600" fill="var(--tp-prussian)">Latent Membrane ε_l = 79.4% '
        '(NTU_m = 3.85, model)</text>\n'
        '            <text id="tp-e04-status-text" x="240" y="125" font-size="10" '
        'fill="var(--tp-minium)">Parallel-Flow Ceiling ε_max = 50.0% · Frost Est. −12.5 °C '
        '(illustrative)</text>\n'
        '            <text x="310" y="206" font-size="10" fill="currentColor" '
        'data-en="Transfer Units NTU (0 to 12 · balanced C_r = 1)" '
        'data-es="Unidades de transferencia NTU (0 a 12 · C_r = 1 balanceado)">Transfer Units '
        'NTU (0 to 12 · balanced C_r = 1)</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Stacked white membrane plates in a brushed titanium frame glowing teal above and amber '
        'below, with frost on one corner.'
    ),
    'alt_es': (
        'Placas blancas de membrana apiladas en un marco de titanio con brillo turquesa y ámbar y '
        'escarcha en una esquina.'
    ),
    'caption': (
        'Conceptual Vision Plate E.04-V (Imagining What It Would Look Like) · AI-generated '
        'illustration of stacked white membrane plates in a brushed titanium frame with cool and '
        'warm channels and corner frost: a loose, futuristic picture of an enthalpy exchanger '
        'core. It is not a hardware test or an effectiveness measurement.'
    ),
    'caption_es': (
        'Lámina conceptual E.04-V (imaginando cómo se vería) · Ilustración generada con IA de '
        'placas blancas de membrana apiladas en un marco de titanio con canales fríos y cálidos y '
        'escarcha en una esquina: imagen libre de un núcleo de entalpía. No es un ensayo de '
        'hardware ni una medición de efectividad.'
    ),
}

DISPATCH = {
    'kicker': 'THERMODYNAMICS TEACHING DISPATCH · COUNTER-CURRENT MEMBRANE ENTHALPY CORES',
    'headline': 'Membrane Enthalpy Cores Transfer Water Vapor Alongside Sensible Heat',
    'body': (
        "Extending Kays & London's ε-NTU compact exchanger relation (Kays 1960, DOI "
        '10.1115/1.3644004), vapor-permeable membrane cores transfer moisture as well as heat, '
        'which experiments report can delay exhaust condensation and frost (Van Vu & Dvořák '
        '2017, DOI 10.1051/epjconf/201714302080). Default model values: ε_s = 88.2%, ε_l = 79.4%, '
        'and illustrative frost estimate −12.5 °C (not a design method).'
    ),
}

META_3D = (
    'Uncalibrated Chevron Enthalpy Surface (Illustrative)',
    'X: Supply Channel · Z: Counter-Current Exhaust · Y: Uncalibrated Model Enthalpy Surface',
)

ES_TRANSLATION = {'act1_title_es': 'Acto I — Dos corrientes de aire que fluyen en sentidos opuestos',
    'title_es': (
        'Intercambiadores de Recuperación de Entalpía a Contracorriente: Efectividad–NTU, '
        'Sorción en Membrana y Límites de Escarcha'
    ),
    'subtitle_es': (
        'Modelo explicativo de calor y humedad, no un método de diseño mecánico ni de '
        'ventilación: efectividad a contracorriente balanceada (88.2% sensible y 79.4% latente '
        'por defecto) y estimación lineal ilustrativa de escarcha; ninguna cifra debe usarse en '
        'equipos reales.'
    ),
    'why_es': (
        'Como dos trenes que se cruzan en sentido opuesto entregando tazas calientes ventana por '
        'ventana, el flujo a contracorriente transfiere gran parte del calor sin mezclar '
        'corrientes. Dónde termina la analogía: en el núcleo el vapor debe disolverse y '
        'difundirse en una membrana densa donde el condensado frío aún puede congelarse.'
    ),
    'plain_es': (
        'Ventilar una casa o escuela en invierno plantea un dilema cotidiano cuando entra aire '
        'frío de la calle. Abrir una ventana renueva el ambiente, pero deja escapar de inmediato '
        'la calefacción y la humedad interior. Un núcleo recuperador de entalpía conduce el aire '
        'interior saliente y el aire exterior entrante por canales alternados en sentido opuesto. '
        'El aire viciado que sale transfiere su calor y humedad al aire fresco que entra del '
        'exterior, sin que las corrientes se mezclen en ningún momento. El calor atraviesa por '
        'conducción la lámina polimérica densa mientras el vapor de agua se disuelve y difunde '
        'hacia el lado seco. Retirar parte de esa humedad reduce el riesgo de condensación en el '
        'escape frío, aunque todo equipo real requiere pruebas contra escarcha. Esta página '
        'presenta un modelo educativo simplificado, no un método de diseño mecánico ni de '
        'ventilación, y ninguna cifra puede usarse en una instalación real.'
    ),
    'deep_es': (
        'Bajo flujo balanceado (C_r = 1), el método efectividad–NTU (Kays 1960, DOI '
        '10.1115/1.3644004; Kays y London 1984) da ε = NTU / (1 + NTU), superando el tope del '
        '50% del flujo paralelo. En NTU_s = 7.5 y NTU_m = 3.85 resultan ε_s = 88.2% y '
        'ε_l = 79.4%, con resistencia en serie 1/U_m = (2 + Bi_m)/h_m (Zhang 2012). En climas '
        'gélidos el condensado puede congelarse (Van Vu y Dvořák 2017, DOI '
        '10.1051/epjconf/201714302080); el valor −12.5 °C aquí es una estimación lineal '
        'ilustrativa verificada por verify_e04_enthalpy_ntu.py, no un cálculo psicrométrico.'
    ),
    'act1_dropcap_es': (
        'En 1915, el ingeniero alemán Wilhelm Nusselt aplicó el análisis adimensional de '
        'semejanza a la transferencia de calor por convección, dando nombre al enfoque de '
        'escalamiento usado hoy en intercambiadores. Ese mismo marco adimensional pasó después '
        'del calor seco a la transferencia de masa de vapor. En 1955, en la Universidad de '
        'Stanford, William Kays y Alexander London publicaron Compact Heat Exchangers y ordenaron '
        'el análisis mediante unidades de transferencia en vez de tanteo. Sus tablas mostraron un '
        'contraste directo. Con dos corrientes de igual capacidad térmica avanzando en el mismo '
        'sentido, la recuperación se estanca en la mitad, mientras que en sentidos opuestos crece '
        'con la superficie. Todo en esta página es un modelo educativo explicativo, no un método '
        'de diseño mecánico ni de ventilación, y ninguna cifra debe usarse en equipos reales.'
    ),
    'act1_body_es': (
        'Las fosas nasales calientan y humidifican el aire inhalado y recuperan parte al exhalar, '
        'pero mediante flujo alternante sobre una sola mucosa húmeda y no con dos canales '
        'separados. Los recuperadores de entalpía en edificios separan ambas corrientes con '
        'membranas poliméricas densas permeables al vapor (ASHRAE 2021; Zhang 2012). A partir '
        'del formalismo efectividad–NTU de Kays y London (Kays 1960, DOI 10.1115/1.3644004; Kays '
        'y London 1984), el calor sensible cruza por conducción mientras el vapor se disuelve en '
        'dominios hidrofílicos y difunde por gradiente de presión de vapor. El cruce residual de '
        'aire u olores depende de cada producto y debe medirse; nada aquí sustituye el diseño '
        'mecánico.'
    ),
    'act1_stakes_es': (
        'Evaluar un ventilador en clima frío sólo con calor sensible omite el cambio de fase. '
        'Bajo cero, el aire húmedo de extracción puede enfriarse debajo de su punto de rocío y '
        'de 0 °C dentro del núcleo, congelando el condensado y tapando canales (ASHRAE 2021). '
        'Las membranas permeables al vapor trasladan parte de esa humedad al suministro antes de '
        'saturarse, lo que en estudios experimentales puede retrasar la condensación y la '
        'escarcha frente a placas impermeables (Van Vu y Dvořák 2017, DOI '
        '10.1051/epjconf/201714302080). En clima cálido y húmedo también modera la carga latente '
        'entrante. Esta página muestra una simplificación docente no calibrada.'
    ),
    'pullquote_es': (
        '"Con dos flujos iguales, el flujo paralelo recupera como máximo la mitad del calor; el '
        'contraflujo se acerca al total conforme crece la superficie."'
    ),
    'act2_analogy_es': (
        'Piensa en dos trenes suburbanos que se cruzan en sentidos opuestos durante una tarde '
        'helada. Quienes viajan en el tren cálido que sale entregan tazas de té caliente por la '
        'ventanilla a quienes llegan en el tren frío a lo largo de toda la vía. El tren entrante '
        'recibe gran parte del calor sin que nadie cambie de vagón. Dónde termina la analogía: '
        'en el tren se entregan tazas cerradas de mano en mano, mientras que en el núcleo el '
        'calor cruza una película sólida y el vapor debe disolverse y difundirse a través de '
        'capas límite donde el condensado aún puede congelarse.'
    ),
    'act2_plain_primer_es': 'Para ver cómo funciona este núcleo de recuperación de energía en la práctica, nuestro modelo incluye dos ajustes principales que controlan el proceso de transferencia. El primer ajuste es la perilla de Unidades de Transferencia Sensible, que representa el área superficial efectiva y la conductividad térmica disponible para el intercambio de calor seco. Subir esta perilla es como alargar los andenes del tren y añadir más ventanas para los pasajeros, permitiendo que la energía térmica se desplace sin esfuerzo a través de los delgados divisores de la membrana hasta que los dos flujos casi igualen sus temperaturas. El segundo ajuste es la perilla de NTU de Humedad de la Membrana, que representa la capacidad química de la membrana especializada para absorber y transportar vapor de agua. Al subir este control, más vapor de agua se disuelve en la membrana y se difunde hacia el aire seco que entra. Equilibrar ambas perillas asegura que el aire fresco entrante reciba tanto el calor como la humedad suave necesaria para espacios interiores saludables, sin permitir que el agua líquida se congele y forme hielo que dañe el sistema.',
    'act2_intuition_es': (
        'En un núcleo de entalpía a contracorriente balanceado (C_r = C_min / C_max = 1), el aire '
        'interior saliente fluye opuesto al exterior entrante a través de membranas hidrofílicas '
        'densas y no porosas (Zhang 2012; ASHRAE 2021). El calor sensible cruza bajo '
        'NTU_s = U_s A / C_min y el vapor de agua bajo el número adimensional '
        'NTU_m = ρ_da U_m A / m_dot_da (con densidad de aire seco ρ_da). El límite '
        'C_r -> 1 de la ecuación de Kays y London (1 − exp[−NTU(1 − C_r)]) / (1 − C_r exp[−NTU(1 '
        '− C_r)]) da ε = NTU / (1 + NTU) (Kays y London 1984; Kays 1960, DOI 10.1115/1.3644004), '
        'mientras el flujo paralelo sigue ε_par = (1 − exp[−2 NTU]) / 2 < 50%. En NTU_s = 7.5 y '
        'NTU_m = 3.85 resultan ε_s = 88.2%, ε_l = 79.4% y T_frost = −3.0 − 9.5 (ε_l / ε_l,ref) = '
        '−12.5 °C con ε_l,ref = 3.85 / 4.85.'
    ),
    'act2_deepening_es': (
        'El intercambio acoplado depende de las capas límite convectivas a ambos lados de la '
        'membrana (Zhang 2012). Con difusividad efectiva equivalente en aire D_w sobre el espesor '
        'δ_m y coeficiente convectivo h_m en cada cara, la resistencia en serie cumple '
        '1 / U_m = 2 / h_m + δ_m / D_w = (2 + Bi_m) / h_m con Bi_m = h_m δ_m / D_w. En el valor '
        'ilustrativo Bi_m = 0.26 (δ_m = 25 μm), la membrana aporta 0.26 / 2.26 ≈ 11.5% de la '
        'resistencia al vapor y las dos películas de aire el 88.5%. En ductos reales el calor de '
        'sorción altera la presión de saturación local y la entrada laminar difiere de Nu ≈ 7.54 '
        'a temperatura de pared uniforme (Kays y London 1984; Van Vu y Dvořák 2017, DOI '
        '10.1051/epjconf/201714302080).'
    ),
    'act4_human_ai_es': (
        'Como propuesta de modelado no probada y no como descripción de equipos instalados, un '
        'control podría combinar sensores de temperatura y humedad con balances conjugados '
        'efectividad–NTU para programar compuertas de deshielo (ASHRAE 2021; Zhang 2012). Quienes '
        'deseen resolver ecuaciones diferenciales parciales conjugadas en canales pueden revisar '
        'el resolvedor espectral abierto Dedalus (Burns et al. 2020, '
        'https://github.com/DedalusProject/dedalus, DOI 10.1103/PhysRevResearch.2.023068). '
        'Dedalus no se ejecutó aquí, normas como ASHRAE 62.1 quedan fuera de alcance y los '
        'conteos de citas provienen de Scite (Nicholson et al. 2021, DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening_es': (
        'Los problemas abiertos en recuperación de entalpía con membranas se concentran en '
        'fenómenos medibles (Zhang 2012; Van Vu y Dvořák 2017, DOI '
        '10.1051/epjconf/201714302080): isotermas de sorción no lineales en alta humedad '
        'relativa, nucleación de escarcha y pérdida de presión por deshielo bajo cero, '
        'envejecimiento bajo ciclos húmedos y medición en laboratorio de transferencia de aire de '
        'extracción según ASHRAE Handbook — Fundamentals (ASHRAE 2021). Toda instalación real '
        'requiere equipos ensayados en laboratorio e ingeniería mecánica con licencia; este folio '
        'no afirma efectos sobre la salud.'
    ),
    'disc_body_es': (
        'Extendiendo la relación ε-NTU de Kays y London (Kays 1960, DOI 10.1115/1.3644004), las '
        'membranas permeables al vapor transfieren humedad además de calor, lo que puede retrasar '
        'la condensación y la escarcha en frío (Van Vu y Dvořák 2017, DOI '
        '10.1051/epjconf/201714302080). Valores del modelo por defecto: ε_s = 88.2%, ε_l = 79.4% '
        'y escarcha ilustrativa −12.5 °C (no es método de diseño).'
    ),
    'steps_es': [
        (
            'Etapa 1 (Flujo a contracorriente balanceado, C_r = 1.0): En NTU = 7.5, la '
            'efectividad sensible alcanza ε_s = 7.5 / 8.5 = 88.2%, frente al tope de 50.0% en '
            'flujo paralelo.'
        ),
        (
            'Etapa 2 (Permeación de vapor en membrana): El vapor se disuelve y difunde en una '
            'membrana hidrofílica densa. Con D_w equivalente en aire sobre δ_m = 25 μm y '
            'Bi_m = 0.26 supuesto, 1/U_m = (2 + Bi_m)/h_m; la retención de otros gases depende '
            'del producto y no se modela.'
        ),
        (
            'Etapa 3 (Umbral ilustrativo de escarcha): Con ε_l,ref = 3.85 / 4.85 ≈ 79.4%, la '
            'recta ilustrativa T_frost = −3.0 − 9.5 (ε_l / ε_l,ref) °C da −12.5 °C por defecto '
            '(ilustración, no cálculo psicrométrico).'
        ),
        (
            'Etapa 4 (Asíntota laminar en canal): Entre placas paralelas anchas a temperatura de '
            'pared constante resulta Nu ≈ 7.54 (Kays y London 1984); la caída de 118 Pa a 2.1 m/s '
            'es una cifra ilustrativa fija.'
        ),
    ],
    'rules_es': [
        (
            'Modelo educativo explicativo, no un método de diseño mecánico, de ventilación ni de '
            'edificación (ninguna cifra puede usarse en equipos reales): para contraflujo '
            'balanceado (C_r = 1), calcula epsilon_cc = NTU / (1 + NTU) frente al flujo paralelo '
            'epsilon_par = (1 - exp(-2 * NTU)) / 2.'
        ),
        (
            'Con difusividad equivalente en aire D_w y dos capas límite 2 / h_m, evalúa la '
            'resistencia en serie 1 / U_m = 2 / h_m + delta_m / D_w = (2 + Bi_m) / h_m con '
            'Bi_m = h_m * delta_m / D_w.'
        ),
        (
            'Etiqueta T_frost = -3.0 - 9.5 * (epsilon_l / epsilon_l_ref) con '
            'epsilon_l_ref = 3.85 / 4.85 como ilustración lineal no calibrada, no como '
            'cálculo psicrométrico ni verificación de código.'
        ),
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Contracorriente vs. tope paralelo): En el Laboratorio Profundo ajusta '
            'NTU_s a 4.2. Con C_r = 1.0, la efectividad a contracorriente es 4.2 / 5.2 = 80.8%, '
            'mientras el flujo paralelo llega a (1 − e^−8.4) / 2 = 50.0%.'
        ),
        (
            'Experimento 2 (Conductancia latente y recta de escarcha): Ajusta NTU_m a 2.83 para '
            'leer ε_l = 2.83 / 3.83 = 73.9% y ver la estimación lineal moverse de −12.5 °C a '
            '−11.8 °C.'
        ),
        (
            'Experimento 3 (Cuatro etapas y verificador): Recorre las Etapas 1–4 y ejecuta '
            'skills/engineering/e04/verify_e04_enthalpy_ntu.py para comprobar el límite C_r -> 1 '
            'y el balance de volumen finito de 400 celdas.'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Dos trenes cruzándose e intercambio de tazas',
        'analogy_sub': 'Corrientes opuestas transfieren calor y humedad sin mezclarse.',
        'force_a_title': 'NTU de calor sensible (NTU_s)',
        'force_a_sub': 'Conductancia térmica adimensional a través de láminas poliméricas.',
        'force_b_title': 'NTU latente de humedad (NTU_m)',
        'force_b_sub': 'Sorción de vapor y conductancia en serie de ambas capas límite.',
        'threshold_title': 'Estimación ilustrativa de escarcha (no psicrométrica)',
        'threshold_pass': 'Mayor transferencia latente modelada reduce la humedad del escape.',
        'threshold_fail': 'El condensado bajo cero puede congelar canales; requiere prueba real.',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA LATERAL E.04-A · ANALOGÍA: LA NARIZ COMO INTERCAMBIADOR DE CALOR Y HUMEDAD',
        'body': (
            'La nariz calienta y humidifica el aire inhalado y recupera parte al exhalar, pero '
            'por flujo alternante sobre una misma mucosa húmeda y no con dos corrientes separadas '
            'por una membrana. Es sólo una analogía.'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA LATERAL E.04-B · NOTA CONCEPTUAL · ETIQUETA CSI 23 72 23 (NO ES ESPECIFICACIÓN)',
        'body': (
            'Nota conceptual no probada de un núcleo de entalpía a contracorriente con filtración '
            'separada. Fugas, escarcha y caída de presión deben medirse en equipos reales; no se '
            'afirma ninguna cifra de producto.'
        ),
    },
}
