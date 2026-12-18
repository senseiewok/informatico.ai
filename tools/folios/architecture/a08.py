#!/usr/bin/env python3
"""Folio A.08 (ARCHITECTURE): AI-Designed Daytime Radiative Sky-Cooling Photonic Roofs (8–13 μm Window) & Stefan Phase-Change Envelopes."""
from __future__ import annotations

SLUG = 'a08'

PILLAR = 'architecture'

_SCITE_RECORD = {
    'doi': '10.1038/nature13883',
    'fetched_on': '2026-12-01',
    'citing_publications': 3848,
    'supporting': 16,
    'mentioning': 2657,
    'contrasting': 1,
    'retracted': False,
    'summary': (
        'Scite index [observed: Scite ML classification, 2026-12-01; Nicholson et al. 2021, '
        'DOI 10.1162/qss_a_00146] for Raman et al. (DOI 10.1038/nature13883): 3,848 citing '
        'publications (statement tallies: 16 supporting, 2,657 mentioning, 1 contrasting), no '
        'retraction; describes that 2014 paper, not this untested model.'
    ),
}

_DROPCAP = (
    'In 2014, Aaswath Raman, Marc Abou Anoma, Linxiao Zhu, Eli Rephaeli, and Shanhui Fan placed '
    'a thin multilayer mirror panel on a Stanford rooftop under direct California sunlight. '
    'Without any wire or compressor, the sunlit panel cooled below air. Centuries earlier, '
    'builders across Iran had used clear desert nights to freeze shallow ponds beside thick mud '
    'domes by letting dark water radiate heat skyward before dawn. Doing something comparable at '
    'noon seemed blocked because fierce daytime sunlight warms exposed roofs faster than gentle '
    'thermal radiation leaves them. Pairing strong solar reflection with selective infrared '
    'emission reopened passive sky cooling for modern building envelopes, alongside phase-change '
    'ceiling panels that could absorb indoor warmth. This folio is an explanation, not a roof, '
    'envelope, or cooling design method, and none of its assumed model numbers may be used on a '
    'real building or structure.'
)

_PLAIN_BRIDGE = (
    'Touch a dark asphalt roof at noon and it feels hot. Ordinary white roof paint stays cooler '
    'in summer, yet it still absorbs enough invisible solar heat to warm above the breeze. Every '
    'warm surface also sheds invisible thermal infrared waves upward, and humid air traps most of '
    'those outgoing waves near the ground. Across one narrow infrared band, however, clear air is '
    'partly transparent, creating a sky window toward cold outer space. If a roof coating '
    'reflects nearly all incoming sunlight while radiating strongly through that window, outgoing '
    'heat may exceed solar gain at noon. Builders have also studied pairing cool roofs with '
    'phase-change ceiling panels whose wax-like cores melt slowly to soak up indoor afternoon '
    'warmth. Clouds, humidity, wind, and soot might shrink that cooling effect outdoors. Every '
    'figure on this page comes from a simplified teaching balance, and none may size a real '
    'building.'
)

FOLIO = {
    'folio_id': 'A.08',
    'slug': 'a08',
    'pillar': 'architecture',
    'category_code': 'A',
    'title': (
        'AI-Designed Daytime Radiative Sky-Cooling Photonic Roofs (8–13 μm Window) & Stefan '
        'Phase-Change Envelopes'
    ),
    'subtitle': (
        'An architectural and building-physics explanation, not a roof or cooling design method, '
        'of how selective sky-radiating roofs and phase-change ceilings could exchange daytime heat.'
    ),
    'date_published': '2026-11-02',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.1',
    'status_badge': 'PHOTONIC ENVELOPES · REV 1.1',
    'primary_kernel': 'tools/folios/architecture/a08.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'governing_law': (
        'P_net = P_rad(T) − P_atm(T_a) − (1 − R_sol)I_sol − h_c(T_a − T) · '
        's(t) = 2λ_s√(α t) · CSI 07 54 00'
    ),
    'governing_law_latex': r"P_{\mathrm{net}} = P_{\mathrm{rad}}(T) - P_{\mathrm{atm}}(T_a) \\ - (1 - R_{\mathrm{sol}})I_{\mathrm{sol}} - h_c(T_a - T), \\ s(t) = 2\lambda_s\sqrt{\alpha t}, \\ \mathrm{CSI\;07\;54\;00}",
    'colophon': {
        'identifier': 'A.08 · Photonic Sky-Cooling & Stefan PCM · Teaching Model',
        'kernels': 'Simplified 8–13 μm Sky Balance · Separate Stefan PCM Sketch',
        'benchmarks': (
            'Model estimate: R_solar = 97.0% · ε_LWIR = 95.0% ⇒ +86.4 W/m² '
            '(about −6.2 °C; assumed I_sol = 1,000 W/m², h_comb = 13.9 W/(m²·K))'
        ),
        'bridge': 'Passive Sub-Ambient Sky Cooling (Untested Caveat, Not Refrigeration)',
    },
    'sliders': [
        {
            'label': 'Solar Waveband Reflectance (R_solar)',
            'min': 0.85,
            'max': 0.99,
            'step': 0.005,
            'value': 0.97,
            'unit': 'R = ',
        },
        {
            'label': '8–13 μm Sky-Window Emissivity (ε_LWIR)',
            'min': 0.65,
            'max': 0.99,
            'step': 0.01,
            'value': 0.95,
            'unit': 'ε = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Solar Reflection, 0.3–2.5 μm): Assuming I_solar = 1,000 W/m², '
            'P_sun = (1 − R_solar) · 1,000 estimates 30.0 W/m² at R_solar = 0.97 (150.0 W/m² at '
            '0.85; Raman et al. 2014, DOI 10.1038/nature13883, about 97%).'
        ),
        (
            'Stage 2 (8–13 μm Sky Window): Across 8–13 μm (Catalanotti et al. 1975, '
            'DOI 10.1016/0038-092X(75)90062-6; Granqvist & Hjortsberg 1981, DOI 10.1063/1.329270), '
            'this untested model scales P_sky = 116.4 · (ε_LWIR / 0.95) W/m².'
        ),
        (
            'Stage 3 (Linearized Noon Balance): P_net = P_sky − P_sun estimates +86.4 W/m² at '
            '0.97, 0.95 (−3.6 W/m² at 0.88), and ΔT_sub = −P_net / 13.9 estimates about −6.2 °C '
            '(Raman et al. 2014 measured 4.9 °C below ambient, 40.1 W/m²).'
        ),
        (
            'Stage 4 (Separate Stefan PCM Sketch): Separate from sliders, an untested 21 °C PCM '
            'sketch uses s(t) = 2λ_s√(α_th t) (Carslaw & Jaeger 1959; Kuznik et al. 2011, '
            'DOI 10.1016/j.rser.2010.08.019) at Ste = 0.085 (λ_s ≈ 0.203, 420 Wh/m²; not simulated).'
        ),
    ],
    'readouts': [
        {'label': 'Absorbed Solar Flux (P_sun)', 'value': '30.0 W/m² (R_sol = 97.0%)'},
        {'label': 'Net Sky Cooling Power (P_net, Model)', 'value': '+86.4 W/m² (Noon Sun, Model)'},
        {'label': 'Sub-Ambient Temp Drop (ΔT_sub, Model)', 'value': '−6.2 °C Below Ambient (Model)'},
        {'label': 'Model Check', 'value': 'NET COOLING IN MODEL (P_net > 0)'},
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE A.08-A · STRUCTURAL COLOR TRADEOFF',
        'body': (
            'White roofs may glare; Chen et al. (2020, DOI 10.1126/sciadv.aaz5413) report '
            'bilayer coatings where visible absorption over a scattering underlayer could trade '
            'cooling for color.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.08-B · CSI 07 54 00 / STEFAN CONCEPT NOTE (NOT A SPEC)',
        'body': (
            'Separate fixed estimate (not slider-driven): 7.2 kg/m² of PCM at L_f = 210 kJ/kg '
            'stores 1,512 kJ/m² (420 Wh/m²) assuming half an 18 mm panel is PCM with '
            'Ste = c_p ΔT / L_f = 0.085 and λ_s ≈ 0.203 (Carslaw & Jaeger 1959; Kuznik et al. '
            '2011, DOI 10.1016/j.rser.2010.08.019); untested, not simulated.'
        ),
    },
    'skill': {
        'filename': 'radiative-sky-cooling-stefan-pcm-SKILL.md',
        'name': 'radiative-sky-cooling-stefan-pcm',
        'description': (
            'Explanatory companion for daytime radiative sky cooling across the 8-13 um '
            'atmospheric window and illustrative Stefan phase-change storage; explanation only, '
            'not a roof or cooling design method.'
        ),
        'rules': [
            (
                'This folio is an explanation, not a roof, envelope, or cooling design method; '
                'none of its assumed model numbers (R_solar = 0.97, epsilon_LWIR = 0.95, '
                '+86.4 W/m^2, about -6.2 C, 420 Wh/m^2) may be used on a real building or structure.'
            ),
            (
                'Under stated assumptions (I_solar = 1,000 W/m^2, P_sky_0 = 116.4 W/m^2 at '
                'epsilon_LWIR = 0.95, h_comb = 13.9 W/(m^2*K)), estimate P_sun = (1 - R_solar) * '
                '1,000, P_sky = 116.4 * (epsilon_LWIR / 0.95), P_net = P_sky - P_sun, and '
                'Delta_T_sub = -P_net / 13.9, flagging net heating when P_net <= 0; untested, '
                'not verified.'
            ),
            (
                'Keep the untested Stefan PCM estimate separate from roof sliders: Ste = 0.085 '
                'could give root lambda_s ≈ 0.203 in lambda_s * exp(lambda_s^2) * erf(lambda_s) = '
                'Ste / sqrt(pi) and about 7.2 kg/m^2 * 210 kJ/kg = 1,512 kJ/m^2 (420 Wh/m^2), '
                'with indoor coupling not simulated.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.1',
            'date': '2026-11-14',
            'summary': (
                'REV 1.1 (Redated 2026-11-14): Replaces unsourced rooftop scene with Raman et al. '
                '(2014, 4.9 °C below ambient, 40.1 W/m²), withdraws unmeasured pass and cold-chain '
                'claims, states assumed h_comb = 13.9 W/(m²·K) beside −6.2 °C, and aligns sliders.'
            ),
            'opus': (
                'Review: references checked in Crossref and Scite; arithmetic recomputed from '
                'stated formula.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-02',
            'summary': (
                'REV 1.0 (Published 2026-11-02): First edition pairing daytime radiative cooling '
                '(Raman et al. 2014, DOI 10.1038/nature13883) with an illustrative PCM sketch.'
            ),
            'opus': (
                "Initial arithmetic check (2026-11-02); earlier 'verified' wording withdrawn in "
                'REV 1.1 because nothing was measured and −6.2 K requires h_comb = 13.9 W/(m²·K).'
            ),
        },
    ],
    'volume': 4,
    'volume_code': 'VOL. 04',
    'reading_time': '20 MIN READ',
    'word_count': '4,525 WORDS',
    'scite': _SCITE_RECORD,
}

LONGFORM_DATA = {
    'reading_time': '20 MIN READ',
    'word_count': '4,525 WORDS',
    'scite': _SCITE_RECORD,
    'act1_title': 'Act I — Nocturnal Ice Domes, Daytime Sky Windows & Passive Envelope Limits',
    'act1_dropcap': _DROPCAP,
    'act1_plain_bridge': _PLAIN_BRIDGE,
    'act1_body': (
        'Selective nocturnal cooling was analyzed with silicon monoxide and polymer films by '
        'Catalanotti et al. (1975, DOI 10.1016/0038-092X(75)90062-6) and Granqvist & Hjortsberg '
        '(1981, DOI 10.1063/1.329270), echoing Iranian yakhchāl ice domes documented by Bahadori '
        '(1978, DOI 10.1038/scientificamerican0278-144). Because midday sun delivers about '
        '1,000 W/m² across 0.3–2.5 μm while a warm roof emits approximately 100–150 W/m² across '
        '8–13 μm, Raman et al. (2014, DOI 10.1038/nature13883; indexed by Scite ML '
        'classification, Nicholson et al. 2021, DOI 10.1162/qss_a_00146, including one '
        'contrasting statement alongside supporting and mentioning citations) used seven '
        'hafnia-silica layers on silver to reflect about 97% of sunlight, measuring about 4.9 °C '
        'below ambient air and 40.1 W/m². Zhai et al. (2017, DOI 10.1126/science.aai7899) embedded '
        'glass microspheres in polymer film, and Mandal et al. (2018, DOI 10.1126/science.aat9513) '
        'reported porous P(VdF-HFP) coatings near about 0.96 solar reflectance and about 6 °C '
        'sub-ambient cooling (about 96 W/m²). Pairing that roof balance with a separate 21 °C '
        'phase-change ceiling calculation (Kuznik et al. 2011, DOI 10.1016/j.rser.2010.08.019) is '
        'an untested explanation that is not verified for real buildings.'
    ),
    'act1_stakes': (
        'Conventional white roof paints still absorb approximately 10–15% of solar irradiance in '
        'the visible and near-infrared, adding about 100–150 W/m² under peak sun and warming '
        'above outdoor air (Raman et al. 2014, DOI 10.1038/nature13883; Mandal et al. 2018, '
        'DOI 10.1126/science.aat9513). Whole-building simulation programs such as EnergyPlus '
        'simulate how envelope heat gains drive chiller loads (Crawley et al. 2001, '
        'DOI 10.1016/S0378-7788(00)00114-6); passive radiative coatings may lower roof surface '
        'temperatures by a few degrees, though they could supplement rather than replace '
        'mechanical cooling.'
    ),
    'pullquote': (
        '"Clear sky could act as a daytime radiative heat sink when an envelope reflects about '
        '97% of sunlight while emitting across the 8–13 micrometer window (Raman et al. 2014)."'
    ),
    'chronology': [
        (
            '1975–1978',
            'Catalanotti et al. (DOI 10.1016/0038-092X(75)90062-6) analyze selective 8–13 μm '
            'surfaces; Bahadori (DOI 10.1038/scientificamerican0278-144) documents Iranian '
            'yakhchāl nocturnal ice domes.',
        ),
        (
            '1981',
            'Granqvist & Hjortsberg formalize radiative cooling limits across the 8–13 μm '
            'atmospheric window (DOI 10.1063/1.329270).',
        ),
        (
            '2014',
            'Raman, Anoma, Zhu, Rephaeli & Fan measure about 4.9 °C below ambient air and '
            '40.1 W/m² under direct sunlight (DOI 10.1038/nature13883).',
        ),
        (
            '2017–2022',
            'Zhai et al. (DOI 10.1126/science.aai7899) and Mandal et al. '
            '(DOI 10.1126/science.aat9513) report polymer/porous coatings; Chen et al. '
            '(DOI 10.1126/sciadv.aaz5413) and Song et al. (DOI 10.1038/s41467-022-32409-7) study '
            'color and outdoor aging.',
        ),
    ],
    'act2_title': (
        'Act II — Simplified Mechanics: Dual-Band Spectral Balance & Separate Stefan Storage'
    ),
    'act2_analogy': (
        'Step beneath a bright reflective sun parasol on a clear afternoon. The bright upper '
        'cloth turns harsh sunlight back upward before that glare reaches your shoulders, while '
        'warm air around you could rise freely toward the open sky. Selective radiative roofs '
        'combine solar reflection with thermal infrared emission through clear air. Where the '
        'analogy stops: a cloth parasol shades a person without cooling below air temperature, '
        'whereas an exposed roof might face wind warming, humidity, soot, and indoor heat loads.'
    ),
    'act2_plain_primer': (
        'Two controls drive the simplified noon balance below. Solar Waveband Reflectance sweeps '
        'the reflected share of midday sunlight from about eighty-five to ninety-nine percent. '
        'Raising that reflectance shifts the modeled roof estimate from net solar heating at low '
        'values to net cooling near about ninety-seven percent. Next, Sky-Window Emissivity '
        'sweeps thermal emission from about sixty-five to ninety-nine percent, updating the four '
        'estimated readout cards and spectrum curve while the untested phase-change ceiling '
        'figure stays separate.'
    ),
    'distill_diagram': {
        'analogy_title': 'Reflective Parasol & Sky Window (Analogy)',
        'analogy_sub': 'Turns back midday sunlight while radiating thermal infrared skyward',
        'force_a_title': 'Solar Waveband Reflectance (R_solar)',
        'force_a_sub': 'Sweeps 0.85 to 0.99 under assumed 1,000 W/m² noon sunlight',
        'force_b_title': '8–13 μm Sky-Window Emissivity (ε_LWIR)',
        'force_b_sub': 'Scales assumed 116.4 W/m² baseline sky exchange from 0.65 to 0.99',
        'threshold_title': 'Explanatory Noon Balance (Not for Design)',
        'threshold_pass': 'Model estimate at 0.97, 0.95: P_net = +86.4 W/m², about −6.2 °C',
        'threshold_fail': 'Below about R_solar = 0.884 at ε = 0.95: P_net ≤ 0 (net heating)',
    },
    'act2_intuition': (
        'Granqvist & Hjortsberg (1981, DOI 10.1063/1.329270) and Raman et al. (2014, '
        'DOI 10.1038/nature13883) write '
        'P_net(T) = P_rad(T) − P_atm(T_a) − P_sun − h_c(T_a − T). Assuming noon '
        'I_solar = 1,000 W/m² and Kirchhoff-scaled sky exchange P_sky = 116.4 · (ε_LWIR / 0.95) '
        'W/m² gives P_sun = 30.0 W/m² and P_net = +86.4 W/m² at R_solar = 0.97, ε_LWIR = 0.95 '
        '(break-even near R_solar = 0.8836). Dividing by assumed h_comb = 13.9 W/(m²·K) estimates '
        'ΔT_sub ≈ −6.2 °C (versus 4.9 °C measured by Raman et al. 2014 and about 6 °C in Mandal '
        'et al. 2018, DOI 10.1126/science.aat9513). Separately from sliders, an untested 21 °C '
        'PCM sketch (L_f = 210 kJ/kg, Ste = 0.085, λ_s ≈ 0.203, 420 Wh/m²) uses '
        's(t) = 2λ_s√(α_th t) (Carslaw & Jaeger 1959; Kuznik et al. 2011, '
        'DOI 10.1016/j.rser.2010.08.019).'
    ),
    'act2_deepening': (
        'Solar irradiance (~1,000 W/m²) far exceeds the 8–13 μm radiative surplus (~100–150 '
        'W/m²). At ε_LWIR = 0.95, dropping R_solar from 0.97 to 0.88 raises P_sun from 30.0 to '
        '120.0 W/m², flipping estimated P_net to −3.6 W/m² (+0.3 °C above ambient) and Readout 4 '
        'to NET SOLAR HEATING IN MODEL (P_net ≤ 0); at 0.85, P_net is −33.6 W/m² (+2.4 °C). '
        'Sweeping ε_LWIR from 0.70 to 0.96 at R_solar = 0.97 shifts P_net from +55.8 (−4.0 °C) to '
        '+87.6 W/m² (−6.3 °C). Wind may warm exposed roofs (Catalanotti et al. 1975, '
        'DOI 10.1016/0038-092X(75)90062-6), and dynamic PCM coupling is not simulated here '
        '(Kuznik et al. 2011, DOI 10.1016/j.rser.2010.08.019).'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Solar Reflectance Flip): At ε_LWIR = 0.95, drag R_solar from 0.88 '
            '(−3.6 W/m², +0.3 °C above ambient) to 0.97 (+86.4 W/m², −6.2 °C below ambient).'
        ),
        (
            'Experiment 2 (Sky-Window Sweep): Hold R_solar = 0.97 and sweep ε_LWIR from 0.70 '
            '(+55.8 W/m², −4.0 °C) to 0.96 (+87.6 W/m², −6.3 °C), watching the 8–13 μm curve and '
            'four readout cards update.'
        ),
        (
            'Experiment 3 (Separate PCM & 3D Caveat): Step through Stages 1–4; Stefan PCM values '
            '(Ste = 0.085, 420 Wh/m²) are untested fixed numbers separate from sliders, Plate B '
            'is an uncalibrated 3D surface, and no figure here sizes a real roof.'
        ),
    ],
    'act4_title': 'Act IV — Colored Coatings, Weathering Limits & Open Questions',
    'act4_human_ai': (
        'Researchers studying colored bilayer coatings (Chen et al. 2020, '
        'DOI 10.1126/sciadv.aaz5413) could couple spectral airflow simulations in '
        'DedalusProject/dedalus (https://github.com/DedalusProject/dedalus, Burns et al. 2020, '
        'DOI 10.1103/PhysRevResearch.2.023068) with dynamic building thermal simulations in '
        'EnergyPlus (Crawley et al. 2001, DOI 10.1016/S0378-7788(00)00114-6). Neither simulation '
        'was run here, and these untested estimates are not verified by hardware.'
    ),
    'act4_deepening': (
        'Practical caveats include visible-absorption heat penalties that may reduce cooling on '
        'colored roofs (Chen et al. 2020, DOI 10.1126/sciadv.aaz5413), ultraviolet aging and '
        'soot fouling of porous polymers (Mandal et al. 2018, DOI 10.1126/science.aat9513; Song '
        'et al. 2022, DOI 10.1038/s41467-022-32409-7), humid-sky window closure, and dynamic '
        'indoor PCM simulations that are not yet modeled here (Kuznik et al. 2011, '
        'DOI 10.1016/j.rser.2010.08.019).'
    ),
    'cf_bridge': (
        'Standalone building-physics explanation (CSI 07 54 00 / ASHRAE 90.1 context only): '
        'a roof about 6 °C below outdoor air is not refrigeration, cannot hold 2–8 °C '
        'medicine cold storage, and offers no clinical or structural guidance.'
    ),
    'sources': [
        'Bahadori, M. N. (1978). Passive Cooling Systems in Iranian Architecture. Scientific '
        'American, 238(2), 144–154. DOI: 10.1038/scientificamerican0278-144.',
        'Catalanotti, S., Cuomo, V., Piro, G., Ruggi, D., Silvestrini, V., & Troise, G. (1975). '
        'The radiative cooling of selective surfaces. Solar Energy, 17(2), 83–89. '
        'DOI: 10.1016/0038-092X(75)90062-6.',
        'Granqvist, C. G., & Hjortsberg, A. (1981). Radiative cooling to low temperatures: '
        'General considerations and application to selectively emitting SiO films. Journal of '
        'Applied Physics, 52(6), 4205–4220. DOI: 10.1063/1.329270.',
        'Raman, A. P., Anoma, M. A., Zhu, L., Rephaeli, E., & Fan, S. (2014). Passive radiative '
        'cooling below ambient air temperature under direct sunlight. Nature, 515(7528), 540–544. '
        'DOI: 10.1038/nature13883.',
        'Zhai, Y., Ma, Y., David, S. N., Zhao, D., Lou, R., Tan, G., Yang, R., & Yin, X. (2017). '
        'Scalable-manufactured randomized glass-polymer hybrid metamaterial for daytime radiative '
        'cooling. Science, 355(6329), 1062–1066. DOI: 10.1126/science.aai7899.',
        'Mandal, J., Fu, Y., Overvig, A. C., Jia, M., Sun, K., Shi, N. N., Zhou, H., Xiao, X., '
        'Yu, N., & Yang, Y. (2018). Hierarchically porous polymer coatings for highly efficient '
        'passive daytime radiative cooling. Science, 362(6412), 315–319. '
        'DOI: 10.1126/science.aat9513.',
        'Chen, Y., Mandal, J., Li, W., Smith-Washington, A., Tsai, C., et al. (2020). Colored '
        'and paintable bilayer coatings with high solar-infrared reflectance for efficient '
        'cooling. Science Advances, 6(17), eaaz5413. DOI: 10.1126/sciadv.aaz5413.',
        'Song, J., Zhang, W., Sun, Z., Pan, M., Tian, F., Li, X., Ye, M., & Deng, X. (2022). '
        'Durable radiative cooling against environmental aging. Nature Communications, 13, 4805. '
        'DOI: 10.1038/s41467-022-32409-7.',
        'Carslaw, H. S., & Jaeger, J. C. (1959). Conduction of Heat in Solids (2nd ed., Ch. XI). '
        'Oxford University Press.',
        'Kuznik, F., David, D., Johannes, K., & Roux, J.-J. (2011). A review on phase change '
        'materials integrated in building walls. Renewable and Sustainable Energy Reviews, 15(1), '
        '379–391. DOI: 10.1016/j.rser.2010.08.019.',
        'Crawley, D. B., Lawrie, L. K., Winkelmann, F. C., Buhl, W. F., Huang, Y. J., et al. '
        '(2001). EnergyPlus: creating a new-generation building energy simulation program. Energy '
        'and Buildings, 33(4), 319–331. DOI: 10.1016/S0378-7788(00)00114-6.',
        'Burns, K. J., Vasil, G. M., Oishi, J. S., Lecoanet, D., & Brown, B. P. (2020). Dedalus: '
        'A flexible framework for numerical simulations with spectral methods '
        '(DedalusProject/dedalus, https://github.com/DedalusProject/dedalus). Physical Review '
        'Research, 2(2), 023068. DOI: 10.1103/PhysRevResearch.2.023068.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context '
        'of citations and classifies their intent using deep learning (https://scite.ai). '
        'Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
        'CSI MasterFormat 07 54 00 Thermoplastic Membrane Roofing & ASHRAE Standard 90.1. Named '
        'for trade context only; sets none of the numbers here.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-labelledby="tp-a08-svg-title">\n'
        '            <title id="tp-a08-svg-title">Daytime radiative sky-cooling spectrum and solar balance model</title>\n'
        '            <line x1="55" y1="180" x2="635" y2="180" stroke="currentColor" stroke-opacity="0.4"/>\n'
        '            <line x1="55" y1="26" x2="55" y2="180" stroke="currentColor" stroke-opacity="0.4"/>\n'
        '            <rect x="75" y="34" width="210" height="146" fill="var(--tp-stone)" stroke="none"/>\n'
        '            <rect x="355" y="34" width="245" height="146" fill="var(--tp-verdigris)" fill-opacity="0.12" stroke="none"/>\n'
        '            <path data-custom-curve="1" d="M 75 178 Q 145 38 225 162 L 285 178" fill="var(--tp-minium-soft)" stroke="var(--tp-minium)" stroke-width="2" stroke-dasharray="4,3"/>\n'
        '            <path id="tp-a08-emissivity-curve" data-custom-curve="1" d="M 75 174 L 295 174 L 355 44.0 L 585 44.0 L 625 168" fill="none" stroke="var(--tp-verdigris)" stroke-width="3"/>\n'
        '            <text x="85" y="52" font-size="10.5" font-weight="600" fill="var(--tp-minium)">Solar Waveband (0.3–2.5 μm)</text>\n'
        '            <text id="tp-a08-rsolar-text" x="85" y="70" font-size="10" fill="currentColor">Reflectance R_solar = 97.0% (Abs = 3.0%)</text>\n'
        '            <text x="368" y="52" font-size="10.5" font-weight="600" fill="var(--tp-verdigris)">Atmospheric Sky Window (8–13 μm)</text>\n'
        '            <text id="tp-a08-pnet-text" x="368" y="70" font-size="10" fill="var(--tp-prussian)">ε_LWIR = 95.0% · Model P_net = +86.4 W/m²</text>\n'
        '            <text x="195" y="202" font-size="10.5" fill="currentColor">Wavelength λ (μm) · Simplified Noon Balance Model</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Pale white paneled roof with fine frost along its seams under a blue-hour sky and dark '
        'desert hills.'
    ),
    'caption': (
        'Conceptual Vision Plate A.08-V (Imagining What It Would Look Like) · AI-generated '
        'illustration of a white paneled roof frosted along its seams under a blue-hour sky: a '
        'loose, futuristic picture of daytime radiative sky cooling. It is not an instrument '
        'reading or a weather measurement.'
    ),
}

DISPATCH = {
    'kicker': 'BUILDING-PHYSICS TEACHING DISPATCH · 8–13 μm SKY WINDOW & STEFAN PHASE-CHANGE STORAGE',
    'headline': (
        'Daytime Radiative Sky Cooling Across the 8–13 μm Window in an Explanatory Envelope Model'
    ),
    'body': (
        'Raman et al. (2014, DOI 10.1038/nature13883) measured about 4.9 °C below ambient air '
        'under direct sunlight, and Mandal et al. (2018, DOI 10.1126/science.aat9513) reported '
        'porous polymer coatings. Under the stated assumptions (about I_solar = 1,000 W/m², '
        'P_sky = 116.4 · (ε_LWIR / 0.95), and h_comb = 13.9 W/(m²·K)), this untested balance '
        'estimates +86.4 W/m² (about −6.2 °C) at about R_solar = 0.97, ε_LWIR = 0.95; model '
        'estimates only, not verified for real buildings.'
    ),
}

META_3D = (
    'Schematic 3D Surface: Selective Radiative Envelope (Illustrative)',
    'X / Z: Schematic Wavelength & Flux Grid · Y: Uncalibrated Illustrative Heightfield (Not Solved from Planck Integrals)',
)

ES_TRANSLATION = {
    'title_es': (
        'Cubiertas Fotónicas de Enfriamiento Radiativo Diurno al Cielo (Ventana de 8–13 μm) y '
        'Envolventes de Cambio de Fase de Stefan'
    ),
    'subtitle_es': (
        'Explicación arquitectónica y de física de edificios, no un método de diseño de cubiertas '
        'ni de climatización, sobre techos selectivos y plafones de cambio de fase.'
    ),
    'why_es': (
        'Bajo una sombrilla clara en una tarde despejada, la tela refleja el sol antes de que '
        'llegue a los hombros mientras el calor sube al aire abierto. Donde termina la '
        'comparación: una sombrilla no enfría por debajo del aire, y un techo real enfrenta '
        'viento, humedad, hollín y cargas interiores.'
    ),
    'plain_es': (
        'Un techo oscuro al mediodía quema al tacto, y la pintura blanca común aún absorbe calor '
        'solar invisible. Todo cuerpo tibio emite ondas infrarrojas que el aire húmedo suele '
        'atrapar cerca del suelo. Entre 8 y 13 micrómetros existe una ventana transparente por '
        'donde ese calor escapa al espacio frío, principio aprovechado de noche en las cúpulas '
        'iraníes yakhchāl. Si un recubrimiento refleja casi toda la luz solar y emite con fuerza '
        'en esa banda, la pérdida térmica supera la ganancia solar a mediodía, mientras plafones '
        'de cambio de fase absorben calor interior. Este folio es una explicación, no un método '
        'de diseño estructural, de cubiertas ni de climatización, y ninguna de sus cifras puede '
        'usarse en una estructura real.'
    ),
    'deep_es': (
        'Con I_solar = 1,000 W/m², P_cielo = 116.4 · (ε_LWIR / 0.95) W/m² (Granqvist y '
        'Hjortsberg 1981, DOI 10.1063/1.329270; Raman et al. 2014, DOI 10.1038/nature13883) y '
        'h_comb = 13.9 W/(m²·K), a 0.97 y 0.95 el modelo estima P_sol = 30.0 W/m², '
        'P_net = +86.4 W/m² y ΔT_sub = −6.2 °C (−3.6 W/m² a 0.88; +55.8 a +87.6 W/m² entre '
        'ε_LWIR = 0.70 y 0.96). Por separado, el cálculo fijo de Stefan (Ste = 0.085, '
        'λ_s ≈ 0.203, 420 Wh/m²; Kuznik et al. 2011, DOI 10.1016/j.rser.2010.08.019) no '
        'dimensiona obras reales (Song et al. 2022, DOI 10.1038/s41467-022-32409-7).'
    ),
}
