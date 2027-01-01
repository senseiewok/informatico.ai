#!/usr/bin/env python3
"""Folio A.03 (ARCHITECTURE): Double-Skin Facade Buoyancy Stack Ventilation, Cavity Plumes, and 1:5 Acoustic Damper Louvers."""
from __future__ import annotations

SLUG = 'a03'

PILLAR = 'architecture'

FOLIO = {
    'folio_id': 'A.03',
    'slug': 'a03',
    'pillar': 'architecture',
    'category_code': 'A',
    'title': 'Double-Skin Facade Buoyancy Stack Ventilation, Cavity Plumes, and 1:5 Acoustic Damper Louvers',
    'subtitle': (
        'An explanatory model—not a facade design method—of buoyancy stack draft and shading '
        'position inside multi-story ventilated glass cavities.'
    ),
    'date_published': '2026-10-30',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.3',
    'status_badge': 'REDATED REV 1.3',
    'primary_kernel': 'skills/architecture/a03/verify_a03_stack_buoyancy.py',
    'kernel_verdict': 'Checked against stdlib stack-buoyancy script',
    'kernel_verdict_es': 'Comprobado con el script stdlib de tiro por flotabilidad',
    'governing_law': 'Δp_stack = ρ_0 g H (ΔT / T_ext) · g_tot = 0.11 (assumed)',
    'governing_law_latex': r"\Delta p_{\mathrm{stack}} = \rho_0 g H \frac{\Delta T}{T_{\mathrm{ext}}}, \\ g_{\mathrm{tot}} = 0.11\;(\text{assumed})",
    'colophon': {
        'identifier': 'A.03 · Facade Thermodynamics',
        'kernels': '1:50 Multi-Story Shaft + 1:5 Damper Sill',
        'benchmarks': 'Model values: Δp = 3.92 Pa (ρ_0 = 1.2 kg/m³, H = 9.0 m, ΔT = 11.2 K, T_ext = 303 K) · g_tot = 0.11 fixed text',
        'bridge': 'Buoyancy Convective Clearance',
    },
    'steps': [
        (
            'Stage 1 (Solar Shortwave Absorption): Assumed irradiance I_sol = 650 W/m² warms the blind in a 600 mm '
            'cavity under ΔT_open = 11.2 K · (I_sol / 650 W/m²) (11.2 K open; about 1.65× if shut).'
        ),
        (
            'Stage 2 (Hydrostatic Buoyancy Pressure Drive): Under stated assumptions, Δp_stack = ρ_0 g H (ΔT / T_ext) '
            'estimates 3.92 Pa for H = 9.0 m, ΔT = 11.2 K, ρ_0 = 1.2 kg/m³, and T_ext = 303 K (about 30 °C).'
        ),
        (
            'Stage 3 (Bernoulli Discharge & Damper Loss Balance): Under stated assumptions, Δp = ζ_tot ρ v² / 2 at '
            'ζ_tot = 9.3 estimates v = 0.84 m/s (0.8378 m/s), or 142 m³/h·m across about 0.047 m²/m.'
        ),
        (
            'Stage 4 (1:5 Acoustic Baffle Sill Node A-12): Proposed mineral-wool damper with untested '
            'estimates R_w = 46 dB and C_d = 0.62.'
        ),
    ],
    'readouts': [
        {'label': 'Buoyancy Stack Draft (Δp, Model)', 'value': '3.92 Pa'},
        {'label': 'Induced Cavity Velocity (Model)', 'value': '0.84 m/s (142 m³/h·m)'},
        {'label': 'Total Solar Factor (g_tot, Fixed Text)', 'value': '0.11 (assumed; EN ISO 52022-3 method)'},
        {'label': 'Rescaled ACH & Fixed Daylight (Illustrative)', 'value': '24.21 ACH · 285 EML (illustrative)'},
    ],
    'spec_plate': {
        'division': 'EXPLANATORY MODEL · CSI 08 44 13 / 08 91 00 (NOT A DESIGN SPEC)',
        'title': 'Illustrative Box-Window Curtain Wall & Acoustic Sill Concept (Node A-12)',
        'body': (
            'Explanatory proposal only, not a tested product or design specification: ventilated box-window cavity with '
            'motorized aluminum blinds and intake sill (assumed targets: U_cw = 0.68 W/(m²·K), g_tot = 0.11, '
            'R_w = 46 dB). None of these numbers may be used on a real building.'
        ),
        'meta': 'Explanatory proposal, not a product · EN 13830 is the curtain-walling product standard a real system would be tested to',
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE A.03-A · BLIND POSITIONING PARADOX',
        'body': (
            'A blind close to the inner glazing may pass more heat indoors; moving it toward the outer pane '
            'could let more heat leave with rising air. Saelens, Roels, and Hens compare multiple-skin facade strategies '
            '(DOI 10.1016/j.buildenv.2006.06.024). The outer-third position here is assumed.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.03-B · ILLUSTRATIVE ASSEMBLY & SAFETY BOUNDARY',
        'body': (
            'This folio is an explanation, not a facade design method, and remains untested on hardware. Assumed '
            'envelope and acoustic targets here may not be used to design or size a real structure.'
        ),
    },
    'skill': {
        'filename': 'double-skin-facade-buoyancy-SKILL.md',
        'name': 'double-skin-facade-buoyancy',
        'description': (
            'Explanatory building-physics reference (not a facade design method) for double-skin curtain-wall buoyancy '
            'stack draft, EN ISO 52022-3 g_tot concepts, and acoustic intake dampers.'
        ),
        'rules': [
            'Explanatory, untested model only, not a facade design method: none of these numbers may be used on a real building.',
            'Under stated assumptions, the solar-chimney playground estimates open-vent rise Delta T_open = 11.2 * (I_sol / 650) K (about 1.65x stagnant if shut), while hydrostatic stack draft delta_p_stack = rho_0 * g * H * (T_cav - T_ext) / T_ext (rho_0 = 1.2 kg/m^3, T_ext about 303 K, zeta_tot about 9.3, A about 0.047 m^2/m) estimates speed v = sqrt(2 * delta_p_stack / (zeta_tot * rho_0)) and m_dot = rho_0 * A * v = A * sqrt(2 * rho_0 * delta_p_stack / zeta_tot), dropping to 0 when Delta T = 0.',
            'Estimate g_tot via EN ISO 52022-3 (illustrative target g_tot <= 0.15 above about 500 W/m^2, not a code rule). In the browser lab, g_tot = 0.11 and 285 EML stay fixed text while 24.21 ACH rescales with v / v_ref.',
            'Under stated assumptions, cavity depth D >= 500 mm is an untested maintenance estimate (not a code rule), alongside dry-air Closed Cavity Facade (CCF) modules.',
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.3',
            'date': '2026-11-14',
            'summary': (
                'REV 1.3 (Redated 2026-11-14): Grounding revision. No design was certified and no pathogen clearance '
                'measured; earlier sleep and immunity claims are withdrawn. Circadian light cites '
                'Berson et al. (2002; DOI 10.1126/science.1067262) and Brown et al. (2022; DOI 10.1371/journal.pbio.3001571). '
                'Stack draft assumptions (T_ext = 303 K, ζ_tot = 9.3), rescaled versus fixed readouts, '
                'and the non-design-method boundary are stated explicitly.'
            ),
            'opus': (
                'Review (2026-11-14): Crossref checked for all six DOIs; Scite checked for Nabil & Mardaljevic '
                '(2006; DOI 10.1016/j.enbuild.2006.03.013). Addendum (2026-12-27): '
                'verify_a03_stack_buoyancy.py and zero-buoyancy JS solver parity added.'
            ),
        },
        {
            'edition': 'REV 1.2',
            'date': '2026-11-02',
            'summary': (
                'REV 1.2 (Redated 2026-11-02): Added a double-skin facade cavity buoyancy model with illustrative '
                'air-change and solar factor values.'
            ),
            'opus': 'Earlier verified wording (and Δp = 4.2 Pa, not given by the formula) withdrawn in REV 1.3.',
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-11-01',
            'summary': (
                'REV 1.1 (Redated 2026-11-01): Added CSI 08 44 13 acoustic labyrinth sill detail and EnergyPlus BSDF '
                'optical matrix parameters.'
            ),
            'opus': 'Earlier verified ζ_tot = 6.85 withdrawn in REV 1.3; v = 0.84 m/s uses ζ_tot = 9.3.',
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-10-30',
            'summary': 'REV 1.0 (Published 2026-10-30): Initial thermosiphon double-skin facade stack ventilation monograph.',
            'opus': 'Earlier verified wording withdrawn in REV 1.3.',
        },
    ],
    'reading_time': '9 MIN READ',
    'word_count': '2,340 WORDS',
    'scite': {
        'doi': '10.1016/j.enbuild.2006.03.013',
        'fetched_on': '2026-11-08',
        'citing_publications': 864,
        'total_smart_citations': 355,
        'supporting': 2,
        'mentioning': 334,
        'contrasting': 0,
        'unclassified': 19,
        'retracted': False,
        'summary': (
            'Scite index entry [observed: Scite ML citation classification, accessed 2026-11-08] for Nabil & '
            'Mardaljevic, Useful daylight illuminances (DOI 10.1016/j.enbuild.2006.03.013): 864 citing publications '
            '(distinct from 355 smart citations: 2 supporting, 334 mentioning, 0 contrasting, 19 unclassified) and no '
            "retraction notice. The paper covers daylight metrics; it does not check this folio's stack-draft numbers."
        ),
    },
    'volume': 2,
    'volume_code': 'VOL. 02',
    'sliders': [
        {
            'label': 'Double-Skin Cavity Stack Height (H)',
            'min': 3.5,
            'max': 18.0,
            'step': 0.5,
            'value': 9.0,
            'unit': ' m',
        },
        {
            'label': 'Solar Cavity Temperature Rise (ΔT_cav)',
            'min': 2.0,
            'max': 20.0,
            'step': 0.4,
            'value': 11.2,
            'unit': ' K',
        },
    ],
}

_ACT1_DROPCAP = (
    'Sunlight passes the outer pane of a double glass wall and lands on a blind before it can reach '
    'the room. The blind heats, the air around it heats, and because warm air is lighter than the air '
    'outside, it starts to climb the gap between the two panes. How hard does that warm air push '
    'upward, and how fast does it move? A double-skin facade is built on the idea that the rising air '
    'could carry part of the heat out through top vents before it warms the room. Builders in Yazd, '
    'on the hot, dry Iranian plateau, used the same lift centuries before glass towers: they raised '
    'tall masonry windcatchers called badgirs above courtyard houses. When afternoon breezes dropped, '
    'solar warmth stored in the masonry walls could heat air inside the shaft and draw warm air '
    'upward out of the rooms below. This page estimates that push and that speed for a two-story '
    'glass cavity.'
)

_ACT1_BODY = (
    'In some Yazd houses, windcatchers worked alongside underground water channels called qanats; '
    'this folio assigns no date to the earliest shafts. '
    'Centuries later, Norman Foster adapted passive stack ventilation at Frankfurt\'s '
    'Commerzbank headquarters (1997). Two glass panes enclose a vented gap with blinds '
    'that intercept sunlight so rising air may exhaust part of that heat.'
    '\n\n'
    'Saelens, Roels, and Hens compare multiple-skin facades (Building and Environment, '
    'DOI 10.1016/j.buildenv.2006.06.024). Nabil and Mardaljevic proposed Useful Daylight Illuminance '
    '(Energy and Buildings, DOI 10.1016/j.enbuild.2006.03.013). Separately, Berson, Dunn, and Takao '
    'identified circadian retinal ganglion cells (Science, DOI 10.1126/science.1067262), and Brown et al. '
    '(2022; PLOS Biology, DOI 10.1371/journal.pbio.3001571) recommended at least 250 lux daytime melanopic '
    'EDI for healthy adults. Cavity convection could be simulated in DedalusProject/dedalus '
    '(https://github.com/DedalusProject/dedalus, DOI 10.1103/PhysRevResearch.2.023068); this folio did not.'
)

_ACT2_INTUITION = (
    'Under stated assumptions, the solar-chimney playground estimates open-vent cavity warming via '
    'ΔT_open = 11.2 K · (I_sol / 650 W/m²) (not a heat-balance simulation; shutting a vent estimates '
    'stagnant warming of about 1.65 · ΔT_open with zero draft, while Deep Lab varies H and ΔT_cav '
    'independently). Under Boussinesq buoyancy (β ≈ 1 / T_ext) and stated assumptions (ρ_0 = 1.2 kg/m³, '
    'H = 9.0 m, ΔT = 11.2 K, T_ext = 303 K), Δp_stack = ρ_0 g H (ΔT / T_ext) estimates 3.92 Pa '
    '(3.916 Pa; unlinearized ideal-gas column estimates 3.78 Pa, about 3.6% lower). Loss ζ_tot = 9.3 '
    'estimates v = 0.84 m/s (v_ref = 0.8378 m/s), or 142 m³/h·m across about 0.047 m²/m (0 m/s at ΔT = 0).'
    '\n\n'
    'A separate worked example in verify_a03_stack_buoyancy.py sets H = 4.5 m, ΔT = 8 K, and '
    'T_0 = 293.15 K (about 20 °C). That setup estimates √(2 g H ΔT / T_0) = 1.55 m/s and Q = 0.363 m³/s '
    'across C_d A = 0.234 m²: 24.21 ACH in an assumed 54 m³ room, or about 6.41 in 204 m³. '
    'Readout 4 rescales 24.21 ACH by v / v_ref, while g_tot = 0.11 (EN ISO 52022-3) and 285 EML '
    'stay fixed text. Raman et al. (2014; DOI 10.1038/nature13883) studied radiative sky '
    'cooling separately; this untested folio does not simulate it or claim pathogen clearance.'
)

LONGFORM_DATA = {
    'reading_time': '9 MIN READ',
    'act1_title': 'Act I — From Yazd windcatchers to glass cavities',
    'why_it_matters': (
        'Glazed curtain walls admit daylight while trapping solar heat, raising cooling demand in sealed '
        'buildings. If a double-skin cavity is too narrow or its blinds sit too close to the inner pane, '
        'cavity air might overheat and pass warm air back indoors.'
    ),
    'history_lead': _ACT1_DROPCAP,
    'history_body': _ACT1_BODY,
    'pullquote': (
        "In this page's model, a 9.0 m glass cavity warmed 11.2 degrees above outdoor air draws air "
        'upward at 0.84 meters per second.'
    ),
    'pullquote_cite': 'Editorial Synthesis · From Persian Badgirs to an Explanatory Stack-Draft Model',
    'chronology': [
        (
            'Date uncertain',
            'Builders of the Iranian Plateau (e.g. Yazd)',
            'Use badgir windcatchers, in some houses paired with underground qanat channels.',
        ),
        (
            '2002',
            'David Berson et al.',
            'Show that intrinsically photosensitive retinal ganglion cells set the circadian clock (DOI 10.1126/science.1067262).',
        ),
        (
            '2014',
            'Raman & Fan (Stanford)',
            'Report passive radiative cooling below ambient air temperature under direct sunlight (DOI 10.1038/nature13883).',
        ),
        (
            '2026',
            'Informatico.ai Folio A.03',
            'Explanatory stack-draft model (Δp = 3.92 Pa) with rescaled ACH and fixed-text daylight readouts; not a design method.',
        ),
    ],
    'intuition_lead': _ACT2_INTUITION,
    'intuition_body': (
        'The 3.92 Pa, 0.84 m/s, 142 m³/h·m, and 4.5 m ACH model figures are recomputed by '
        'skills/architecture/a03/verify_a03_stack_buoyancy.py; g_tot = 0.11, 285 EML, and R_w = 46 dB stay fixed or unmeasured.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Playground 650 W/m² Baseline): At default 650 W/m² (50 W/m² steps), open vents give '
            '+11.2 K, 3.92 Pa, 0.84 m/s, and 24.2 ACH; shutting a vent traps +18.5 K with zero draft.'
        ),
        (
            'Experiment 2 (Inspect the Solar Chimney Schematic): In Plate A.03-A, Q = 0.363 m³/s comes from '
            'the separate 4.5 m worked example, and the sky-cooler bar is conceptual.'
        ),
        (
            'Experiment 3 (Deep Lab Sliders): Vary H and ΔT_cav independently; 24.21 ACH rescales with v / v_ref, '
            'while g_tot = 0.11 and 285 EML stay fixed text.'
        ),
    ],
    'human_ai_shift': (
        'A reader studying cavity convection with building energy loads could pair '
        'DedalusProject/dedalus (https://github.com/DedalusProject/dedalus, DOI 10.1103/PhysRevResearch.2.023068) '
        'and NREL/EnergyPlus. This folio names both tools as options; it simulated neither.'
    ),
    'sources': [
        'Berson, D. M., Dunn, F. A., & Takao, M. (2002). Phototransduction by retinal ganglion cells that set the circadian clock. Science, 295(5557), 1070–1073. DOI: 10.1126/science.1067262.',
        'Brown, T. M., et al. (2022). Recommendations for daytime, evening, and nighttime indoor light exposure to best support physiology, sleep, and wakefulness in healthy adults. PLOS Biology, 20(3), e3001571. DOI: 10.1371/journal.pbio.3001571.',
        'Raman, A. P., Anoma, M. A., Zhu, L., Rephaeli, E., & Fan, S. (2014). Passive radiative cooling below ambient air temperature under direct sunlight. Nature, 515, 540–544. DOI: 10.1038/nature13883.',
        'Saelens, D., Roels, S., & Hens, H. (2008). Strategies to improve the energy performance of multiple-skin facades. Building and Environment, 43(4), 638–650. DOI: 10.1016/j.buildenv.2006.06.024.',
        'Nabil, A., & Mardaljevic, J. (2006). Useful daylight illuminances: A replacement for daylight factors. Energy and Buildings, 38(7), 905–913. DOI: 10.1016/j.enbuild.2006.03.013.',
        'Burns, K. J., Vasil, G. M., Oishi, J. S., Lecoanet, D., & Brown, B. P. (2020). Dedalus: A flexible framework for numerical simulations with spectral methods (DedalusProject/dedalus, https://github.com/DedalusProject/dedalus). Physical Review Research, 2(2), 023068. DOI: 10.1103/PhysRevResearch.2.023068.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Double-skin solar chimney thermosiphon and 8-13 um radiative sky cooling">\n'
        '            <rect x="110" y="30" width="22" height="160" fill="none" stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '            <rect x="170" y="30" width="420" height="160" fill="none" stroke="currentColor" stroke-opacity="0.35" stroke-width="2"/>\n'
        '            <line x1="150" y1="175" x2="150" y2="42" stroke="var(--tp-minium)" stroke-width="3" stroke-dasharray="5,3"/>\n'
        '            <path d="M 55 75 L 170 110 L 390 65" fill="none" stroke="var(--tp-prussian)" stroke-width="2.5"/>\n'
        '            <line x1="380" y1="30" x2="540" y2="30" stroke="var(--tp-verdigris)" stroke-width="5"/>\n'
        '            <text x="45" y="65" font-size="11" fill="var(--tp-prussian)">Daylight (285 EML, fixed text)</text>\n'
        '            <text x="68" y="205" font-size="11" fill="var(--tp-minium)">Solar Chimney ↑ Q = 0.363 m³/s (4.5 m worked example)</text>\n'
        '            <text x="370" y="20" font-size="11" fill="var(--tp-verdigris)">8–13 μm Radiative Sky Cooler (concept)</text>\n'
        '          </svg>'
    ),
    'scite': FOLIO['scite'],
    'word_count': '2,340 WORDS',
    'act1_dropcap': _ACT1_DROPCAP,
    'act1_plain_bridge': (
        'Summer sun turns a parked car into an oven. Clear glass welcomes daylight indoors, yet it traps solar warmth '
        'like a greenhouse and raises afternoon cooling loads. A double-skin facade adds an outer pane of glass in '
        'front of the main wall, leaving a ventilated corridor holding adjustable blinds. Sunlight warms those blinds '
        'first. The surrounding cavity air heats up, becomes lighter than outdoor air, and could rise out through top '
        'vents before warming the room. This page is an explanation, not a facade design method. None of its numbers '
        'may be used on a real building. Under stated assumptions, the algebraic formula estimates only upward stack '
        'pressure and cavity air speed, and does not simulate comfort, noise, or daylight. Airflow and daylight '
        'figures on the strip are illustrative, and their effects remain untested here.'
    ),
    'act1_body': _ACT1_BODY,
    'act1_stakes': (
        'Opening ordinary windows may admit street noise, wind gusts, and rain. In a poorly vented glass cavity, '
        'trapped solar heat might raise thermal stress on the panes and push warm air indoors.'
    ),
    'act2_analogy': (
        'A wood-burning stove on a cold winter morning pulls smoke up its tall flue without a fan. Warm air inside '
        'the pipe weighs less than cold outdoor air, so it rises. A double-skin facade borrows that lift inside a '
        'glazed shaft. Where the picture stops: a stove flue vents hot gas through an opaque pipe with no wind gusts '
        'or glazing loss, and this page estimates only idealized hydrostatic draft.'
    ),
    'act2_plain_primer': (
        'In Deep Lab, two sliders set Double-Skin Cavity Stack Height and Solar Cavity Temperature Rise '
        'independently (above, the playground ties 650 W/m² to 11.2 K). '
        'Taller stacks raise hydrostatic pressure linearly, while warmer 600-millimeter cavity air lifts pressure and speed. '
        'Air changes per hour rescale with speed; the solar factor and daylight readout stay fixed text.'
    ),
    'distill_diagram': {
        'analogy_title': 'Wood Stove Thermal Chimney Draft',
        'analogy_sub': 'Warm buoyant air column rises up the glazed outer shaft',
        'force_a_title': 'Cavity Stack Height (H)',
        'force_a_sub': 'Taller glazed shaft scales hydrostatic stack pressure linearly',
        'force_b_title': 'Cavity Temp Rise (ΔT_cav)',
        'force_b_sub': 'Warmer cavity air lowers density and drives upward flow',
        'threshold_title': 'Louver Friction & Solar Factor Balance',
        'threshold_pass': 'Thermosiphon draft balances assumed louver losses; steady cavity flow (model)',
        'threshold_fail': 'Higher damper resistance lowers cavity velocity for a given stack pressure',
    },
    'act2_intuition': _ACT2_INTUITION,
    'act2_deepening': (
        'Stack pressure grows linearly with H and ΔT, whereas flow Q = C_d A √(2 Δp / ρ) scales with √Δp. '
        'Faster flow could shorten blind contact time—a feedback omitted here. '
        'At the proposed 1:5 acoustic sill, baffles might damp noise (about 46 dB untested target) while slowing speed.'
    ),
    'act4_deepening': (
        'Proposal, not current practice: forecasts could tilt louvers ahead of solar peaks to balance '
        'daylight and glare. Whether sealed dry-air cavities curb condensation in humid climates remains untested here.'
    ),
    'act4_human_ai': (
        'A reader studying cavity convection with building energy loads could pair '
        'DedalusProject/dedalus (https://github.com/DedalusProject/dedalus, DOI 10.1103/PhysRevResearch.2.023068) '
        'and NREL/EnergyPlus. This folio names both tools as options; it simulated neither.'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining a multi-story double-skin glass facade buoyancy shaft with '
        'solar shading louvers and acoustic intake baffles (artistic impression, not a measured structure)'
    ),
    'caption': (
        'Conceptual Vision Plate A.03-V (Imagining What It Would Look Like) · Artistic architectural cutaway '
        'imagining a ventilated double-skin curtain wall driving buoyancy exhaust (Delta_p = 3.92 Pa) across '
        'shading louvers (g_tot = 0.11, assumed).'
    ),
}

DISPATCH = {
    'kicker': 'FRONTIER FACADE & PHOTOBIOLOGY DISPATCH · BUOYANCY STACKS & CIRCADIAN DAYLIGHTING',
    'headline': 'Double-Skin Curtain Wall Buoyancy: An Explanatory Stack-Draft Model Beside Daylight Metrics',
    'body': (
        'Beside Saelens, Roels, and Hens on multiple-skin facades (DOI 10.1016/j.buildenv.2006.06.024), '
        'Nabil and Mardaljevic on Useful Daylight Illuminance (DOI 10.1016/j.enbuild.2006.03.013), and '
        'Brown et al. on daytime indoor light (DOI 10.1371/journal.pbio.3001571), this folio models a 9.0 m '
        'cavity with 3.92 Pa stack draft under stated assumptions. Its ACH and daylight figures are '
        'illustrative, and it makes no health claim.'
    ),
}

META_3D = (
    'Double-Skin Facade Buoyancy Plume Canyon',
    'X: Glazed Cavity Depth · Z: Stack Elevation H · Y: Solar Thermosiphon Velocity & ACH Plume',
)

ES_TRANSLATION = {
    'title_es': (
        'Ventilación por Tiro de Flotabilidad en Fachadas de Doble Piel, Plumas en la Cavidad y Rejillas Acústicas '
        'Amortiguadoras 1:5'
    ),
    'subtitle_es': (
        'Un modelo explicativo—no un método de diseño de fachadas—del tiro por flotabilidad y la posición de la '
        'protección solar en cavidades acristaladas ventiladas de varios niveles.'
    ),
    'act1_title_es': 'Acto I — De los captadores de viento de Yazd a las cavidades de vidrio',
    'why_es': (
        'Los muros cortina de vidrio dejan entrar la luz natural pero atrapan el calor del sol, y eso '
        'sube la demanda de enfriamiento en edificios sellados. Si la cavidad de doble piel es demasiado '
        'estrecha o sus persianas quedan muy cerca del vidrio interior, el aire de la cavidad podría '
        'sobrecalentarse y dejar que el aire cálido regrese al interior.'
    ),
    'plain_es': (
        'El sol de verano convierte un automóvil estacionado en un horno. El vidrio transparente deja pasar la luz '
        'del día, pero retiene el calor solar como un invernadero y eleva la carga de enfriamiento. Una fachada de '
        'doble piel añade una lámina exterior de vidrio frente al muro principal, dejando un corredor ventilado con '
        'persianas ajustables. El sol calienta primero esas persianas. El aire cercano en la cavidad se calienta, se '
        'vuelve más ligero que el aire exterior y puede subir hacia las rejillas superiores antes de calentar el '
        'cuarto. Este folio es una explicación, no un método de diseño de fachadas. Ninguno de sus números debe '
        'usarse en un edificio real. Bajo supuestos explícitos, la fórmula estima solo la presión ascendente y la '
        'velocidad del aire en la cavidad, sin medir confort, ruido ni luz.'
    ),
    'deep_es': (
        'Explicación, no método de diseño: en el juguete solar ΔT_open = 11.2 K · (I_sol / 650 W/m²) '
        'da 3.92 Pa, 0.84 m/s y 24.2 ren/h a 650 W/m² y H = 9.0 m (cerrar una rejilla atrapa 1.65× sin tiro; '
        'la tira inferior muestra 142 m³/h·m).'
    ),
    'act1_dropcap_es': (
        'La luz del sol atraviesa el vidrio exterior de un muro de doble vidrio y cae sobre una persiana '
        'antes de llegar al cuarto. La persiana se calienta, el aire que la rodea también, y como el aire '
        'caliente pesa menos que el de afuera, empieza a subir por el hueco entre los dos vidrios. ¿Con '
        'cuánta fuerza empuja hacia arriba ese aire, y qué tan rápido se mueve? Una fachada de doble piel '
        'parte de la idea de que el aire que sube podría llevarse parte del calor por las rejillas '
        'superiores antes de que caliente el cuarto. Los constructores de Yazd, en la meseta iraní, '
        'calurosa y seca, usaron ese mismo empuje siglos antes de las torres de vidrio: levantaron sobre '
        'las casas con patio altos captadores de viento de mampostería llamados badgirs. Cuando las '
        'brisas de la tarde disminuían, el calor del sol guardado en los muros de mampostería podía '
        'calentar el aire del conducto y sacar hacia arriba el aire cálido de las habitaciones de abajo. '
        'Esta página estima ese empuje y esa velocidad en una cavidad de vidrio de dos pisos.'
    ),
    'act1_body_es': (
        'En algunas casas de Yazd, los captadores operaban junto a canales subterráneos llamados '
        'qanats; este folio no fecha los primeros conductos. Siglos después, Norman Foster adaptó '
        'el tiro térmico pasivo en el edificio Commerzbank de Frankfurt (1997), donde dos vidrios '
        'encierran persianas para evacuar parte del calor solar.'
        '\n\n'
        'Saelens, Roels y Hens comparan fachadas de piel múltiple (Building and Environment, '
        'DOI 10.1016/j.buildenv.2006.06.024). Nabil y Mardaljevic definieron la Iluminancia de Luz Natural Útil '
        '(Energy and Buildings, DOI 10.1016/j.enbuild.2006.03.013). Aparte, Berson, Dunn y Takao identificaron '
        'las células ganglionares circadianas (Science, DOI 10.1126/science.1067262) y Brown et al. (2022; '
        'PLOS Biology, DOI 10.1371/journal.pbio.3001571) recomendaron al menos 250 lux de EDI melanópico diurno '
        'en adultos sanos. DedalusProject/dedalus (https://github.com/DedalusProject/dedalus, '
        'DOI 10.1103/PhysRevResearch.2.023068) puede simular convección; aquí no corrió.'
    ),
    'act1_stakes_es': (
        'Abrir ventanas comunes puede dejar pasar ruido de la calle, ráfagas de viento y lluvia. En una cavidad '
        'de vidrio mal ventilada, el calor solar atrapado puede elevar el esfuerzo térmico del vidrio y empujar '
        'aire cálido hacia adentro.'
    ),
    'pullquote_es': (
        'En este modelo, una cavidad de vidrio de 9.0 m, 11.2 grados más caliente que el exterior, sube '
        'el aire a 0.84 metros por segundo.'
    ),
    'act2_analogy_es': (
        'En una mañana fría de invierno, una estufa de leña jala el humo por su chimenea alta sin ventilador. '
        'El aire caliente dentro del tubo pesa menos que el aire frío de afuera y sube. Una fachada de doble piel '
        'usa ese mismo empuje dentro de un ducto acristalado. Hasta dónde llega la analogía: una chimenea expulsa '
        'gases calientes por un tubo opaco sin ráfagas ni pérdida en vidrios, y esta página modela solo el tiro '
        'hidrostático idealizado.'
    ),
    'act2_plain_primer_es': (
        'En el Laboratorio Profundo, dos controles ajustan altura del conducto y aumento térmico de '
        'forma independiente (arriba, el juguete acopla 650 W/m² con 11.2 K). '
        'Más altura sube la presión linealmente; más calor en la cavidad de 600 milímetros eleva presión y velocidad. '
        'Las renovaciones por hora escalan con la velocidad, mientras factor solar y luz natural son texto fijo.'
    ),
    'act2_intuition_es': (
        'El juguete solar vincula la irradiancia I_sol con el calentamiento abierto mediante la proporción '
        'supuesta ΔT_open = 11.2 K · (I_sol / 650 W/m²) (no es un balance térmico; cerrar una rejilla asume '
        '1.65 · ΔT_open sin tiro, y el Laboratorio Profundo varía H y ΔT_cav por separado). Con flotabilidad '
        'de Boussinesq (β ≈ 1 / T_ext), Δp_stack = ρ_0 g H (ΔT / T_ext) da 3.92 Pa (3.916 Pa; columna de gas '
        'ideal 3.78 Pa) para ρ_0 = 1.2 kg/m³, H = 9.0 m, ΔT = 11.2 K y T_ext = 303 K. Con ζ_tot = 9.3 resulta '
        'v = 0.84 m/s (v_ref = 0.8378 m/s), o 142 m³/h·m en 0.047 m²/m, y 0 m/s si ΔT = 0.'
        '\n\n'
        'Un ejemplo aparte en verify_a03_stack_buoyancy.py fija H = 4.5 m, ΔT = 8 K y T_0 = 293.15 K '
        '(20 °C), dando √(2 g H ΔT / T_0) = 1.55 m/s y Q = 0.363 m³/s en C_d A = 0.234 m²: 24.21 '
        'renovaciones por hora en 54 m³, o 6.41 en 204 m³. La tira reescala 24.21 ACH con v / v_ref; '
        'g_tot = 0.11 (EN ISO 52022-3) y 285 EML son texto fijo. Raman et al. (2014; DOI 10.1038/nature13883) '
        'estudiaron enfriamiento radiativo aparte; aquí no se simula ni se afirma limpieza de patógenos.'
    ),
    'act2_deepening_es': (
        'La presión crece linealmente con H y ΔT, pero el caudal Q = C_d A √(2 Δp / ρ) escala con √Δp. '
        'Un flujo mayor acortaría el contacto con las persianas (lazo omitido). En el zócalo acústico 1:5 '
        'propuesto, 46 dB es meta no medida y su fricción reduce la velocidad.'
    ),
    'act4_human_ai_es': (
        'Para estudiar convección y cargas del edificio se puede combinar '
        'DedalusProject/dedalus (https://github.com/DedalusProject/dedalus, DOI 10.1103/PhysRevResearch.2.023068) '
        'y NREL/EnergyPlus; este folio no simuló ninguno.'
    ),
    'act4_deepening_es': (
        'Propuesta, no práctica actual: el pronóstico del clima podría ajustar celosías '
        'antes de picos solares y sensores equilibrar luz y deslumbramiento. Falta '
        'probar si las cavidades cerradas con aire seco limitan condensación y polvo en climas húmedos.'
    ),
    'disc_body_es': (
        'Junto a Saelens, Roels y Hens sobre fachadas de piel múltiple (DOI 10.1016/j.buildenv.2006.06.024), '
        'Nabil y Mardaljevic sobre Iluminancia de Luz Natural Útil (DOI 10.1016/j.enbuild.2006.03.013) y Brown '
        'et al. sobre luz diurna interior (DOI 10.1371/journal.pbio.3001571), este folio modela una cavidad de '
        '9.0 m con 3.92 Pa de tiro bajo supuestos explícitos. Sus cifras de ACH y luz son ilustrativas y no '
        'hacen afirmaciones de salud.'
    ),
    'steps_es': [
        'Etapa 1 (Absorción de onda corta solar): I_sol = 650 W/m² calienta la persiana en la cavidad de 600 mm según ΔT_open = 11.2 K · (I_sol / 650 W/m²) (11.2 K abierta; 1.65× cerrada).',
        'Etapa 2 (Impulso de presión de flotabilidad hidrostática): Δp_stack = ρ_0 g H (ΔT / T_ext) da 3.92 Pa con H = 9.0 m, ΔT = 11.2 K, ρ_0 = 1.2 kg/m³ y T_ext = 303 K.',
        'Etapa 3 (Equilibrio de descarga de Bernoulli y pérdida del amortiguador): Con Δp = ζ_tot ρ v² / 2 y ζ_tot = 9.3 resulta v = 0.84 m/s (0.8378 m/s), o 142 m³/h·m en 0.047 m²/m.',
        'Etapa 4 (Nodo de zócalo de deflector acústico 1:5 A-12): Amortiguador de lana mineral con metas no medidas R_w = 46 dB y C_d = 0.62.',
    ],
    'rules_es': [
        'Modelo explicativo no probado, no método de diseño de fachadas: ningún número debe usarse en un edificio real.',
        'El juguete asume ΔT_open = 11.2 · (I_sol / 650) K (1.65× cerrada). El tiro delta_p_stack = rho_0 * g * H * (T_cav - T_ext) / T_ext (rho_0 = 1.2 kg/m^3, T_ext = 303 K, zeta_tot = 9.3, A = 0.047 m^2/m) da v = sqrt(2 * delta_p_stack / (zeta_tot * rho_0)) y m_dot = rho_0 * A * v = A * sqrt(2 * rho_0 * delta_p_stack / zeta_tot) (0 si Delta T = 0).',
        'g_tot sigue EN ISO 52022-3 (meta ilustrativa <= 0.15 sobre 500 W/m^2, no norma). En el navegador, g_tot = 0.11 y 285 EML son texto fijo y 24.21 ACH escala con v / v_ref.',
        'Asume cavidad D >= 500 mm para mantenimiento (supuesto no normativo) o módulos CCF sellados con aire seco.',
    ],
    'walkthrough_es': [
        'Experimento 1 (Base 650 W/m² en el juguete): En 650 W/m² (pasos de 50 W/m²), rejillas abiertas dan +11.2 K, 3.92 Pa, 0.84 m/s y 24.2 ren/h; cerrar una atrapa +18.5 K sin tiro.',
        'Experimento 2 (Esquema de chimenea solar): En la Lámina A.03-A, Q = 0.363 m³/s proviene del ejemplo aparte de 4.5 m y la barra radiativa es conceptual.',
        'Experimento 3 (Laboratorio Profundo): Varía H y ΔT_cav por separado; 24.21 ACH escala con v / v_ref, mientras g_tot = 0.11 y 285 EML son texto fijo.',
    ],
    'distill_diagram_es': {
        'analogy_title': 'Tiro de la chimenea térmica de una estufa de leña',
        'analogy_sub': 'La columna de aire cálido y boyante sube por el conducto exterior acristalado',
        'force_a_title': 'Altura de la cavidad (H)',
        'force_a_sub': 'Un conducto acristalado más alto escala la presión hidrostática de chimenea linealmente',
        'force_b_title': 'Aumento de temp. de la cavidad (ΔT_cav)',
        'force_b_sub': 'El aire más cálido de la cavidad reduce la densidad e impulsa el flujo ascendente',
        'threshold_title': 'Equilibrio entre la fricción de la celosía y el factor solar',
        'threshold_pass': 'El tiro del termosifón equilibra las pérdidas asumidas de la celosía; flujo de cavidad constante (modelo)',
        'threshold_fail': 'Una mayor resistencia del amortiguador reduce la velocidad de la cavidad para una presión de chimenea dada',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA A.03-A · PARADOJA DEL POSICIONAMIENTO DE LA PERSIANA',
        'body': 'Una persiana cerca del vidrio interior puede pasar más calor hacia adentro; acercarla al vidrio exterior podría dejar salir más calor con el aire ascendente. Saelens, Roels y Hens comparan fachadas de piel múltiple (DOI 10.1016/j.buildenv.2006.06.024). El tercio exterior aquí es un supuesto.',
    },
    'sidenote_2_es': {
        'kicker': 'NOTA A.03-B · ENSAMBLE ILUSTRATIVO Y LÍMITE DE SEGURIDAD',
        'body': 'Este folio es una explicación, no un método de diseño de fachadas, y no ha sido probado en hardware. Los valores supuestos y metas acústicas aquí no deben usarse para diseñar o dimensionar una estructura real.',
    },
}
