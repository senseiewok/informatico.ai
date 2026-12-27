#!/usr/bin/env python3
"""Folio A.03 (ARCHITECTURE): Double-Skin Facade Buoyancy Stack Ventilation, Cavity Plumes, and 1:5 Acoustic Damper Louvers."""
from __future__ import annotations

SLUG = 'a03'

PILLAR = 'architecture'

FOLIO = {
    'folio_id': 'A.03',
    'reference_only_verifier': True,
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
            'Stage 1 (Solar Shortwave Absorption): Assumed solar irradiance I_sol = 650 W/m² warms the blind '
            'set in the outer third of a 600 mm cavity.'
        ),
        (
            'Stage 2 (Hydrostatic Buoyancy Pressure Drive): Under stated assumptions, Δp_stack = ρ_0 g H (ΔT / T_ext) '
            'estimates 3.92 Pa for H = 9.0 m, ΔT = 11.2 K, ρ_0 = 1.2 kg/m³, and T_ext = 303 K (about 30 °C).'
        ),
        (
            'Stage 3 (Bernoulli Discharge & Damper Loss Balance): Setting Δp = ζ_tot ρ v² / 2 with ζ_tot = 9.3 '
            'estimates v = 0.84 m/s (0.8378 m/s unrounded), or 142 m³/h per meter across about 0.047 m²/m opening.'
        ),
        (
            'Stage 4 (1:5 Acoustic Baffle Sill Node A-12): A proposed mineral-wool labyrinth damper with untested '
            'targets of R_w = 46 dB and C_d = 0.62.'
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
            'Explanatory, untested model only, not a facade design method: none of these numbers may be used to design or size a real building or curtain wall.',
            'Under stated assumptions, estimate hydrostatic stack draft delta_p_stack = rho_0 * g * H * (T_cav - T_ext) / T_ext (baseline assumes rho_0 = 1.2 kg/m^3, T_ext about 303 K, zeta_tot about 9.3, opening area A about 0.047 m^2/m). Cavity speed v = sqrt(2 * delta_p_stack / (zeta_tot * rho_0)) and mass flow m_dot = rho_0 * A * v = A * sqrt(2 * rho_0 * delta_p_stack / zeta_tot) drop to zero when Delta T = 0.',
            'Estimate total solar energy transmittance g_tot with the EN ISO 52022-3 method (illustrative target g_tot <= 0.15 above 500 W/m^2, not a code rule). In the browser lab, g_tot = 0.11 and 285 EML stay fixed text while 24.21 ACH rescales with v / v_ref.',
            'This folio assumes a cavity depth D >= 500 mm for maintenance access (an assumed, untested parameter, not a code requirement), or sealed dry-air Closed Cavity Facade (CCF) modules.',
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.3',
            'date': '2026-11-14',
            'summary': (
                'REV 1.3 (Redated 2026-11-14): Grounding revision. No design was certified and no pathogen clearance '
                'measured; earlier claims of protected sleep and immunity are withdrawn. Circadian light sentences cite '
                'Berson et al. (2002; DOI 10.1126/science.1067262) and Brown et al. (2022; DOI 10.1371/journal.pbio.3001571). '
                'Stack draft assumptions (T_ext = 303 K, ζ_tot = 9.3), browser readout rescaling versus fixed text, '
                'the offline stdlib verifier, and the non-design-method boundary are stated explicitly.'
            ),
            'opus': (
                'Review: Crossref metadata checked for all six DOIs; Scite index checked for Nabil & Mardaljevic '
                '(2006; DOI 10.1016/j.enbuild.2006.03.013). Brown et al. (2022) recommends at least 250 lux melanopic '
                'EDI indoors during daytime for healthy adults.'
            ),
        },
        {
            'edition': 'REV 1.2',
            'date': '2026-11-02',
            'summary': (
                'REV 1.2 (Redated 2026-11-02): Added a double-skin facade cavity buoyancy model with illustrative '
                'air-change and solar factor values.'
            ),
            'opus': (
                "Cross-model check of the model text (Gemini 4 Argon + Qwen 3.8 27B). Its earlier 'verified' wording "
                '(and its Δp = 4.2 Pa, which the formula does not give) is withdrawn in REV 1.3.'
            ),
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-11-01',
            'summary': (
                'REV 1.1 (Redated 2026-11-01): Added CSI 08 44 13 acoustic labyrinth sill detail and EnergyPlus BSDF '
                'optical matrix parameters.'
            ),
            'opus': (
                "Cross-model check of the model text (Gemini 4 Argon + Qwen 3.8 27B). Its earlier 'verified' ζ_tot = 6.85 "
                'is withdrawn in REV 1.3; v = 0.84 m/s needs ζ_tot = 9.3.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-10-30',
            'summary': 'REV 1.0 (Published 2026-10-30): Initial thermosiphon double-skin facade stack ventilation monograph.',
            'opus': "Cross-model check of the model text (Gemini 4 Argon + Qwen 3.8 27B). Its earlier 'verified' wording is withdrawn in REV 1.3.",
        },
    ],
    'reading_time': '10 MIN READ',
    'word_count': '2,420 WORDS',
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
    'In some Yazd houses, windcatchers worked alongside underground water channels called qanats. '
    'How old the earliest windcatchers are remains uncertain, and this folio does not date them. '
    'Centuries later, Norman Foster adapted passive stack ventilation to tall glazed offices at the '
    'Commerzbank headquarters in Frankfurt (1997). Two layers of glass enclose an aired cavity holding '
    'adjustable blinds that may intercept sunlight. When shading sits inside that gap, rising air could carry '
    'part of the absorbed solar heat away before it crosses the inner pane.'
    '\n\n'
    'Saelens, Roels, and Hens compare multiple-skin facade strategies (Building and Environment, '
    'DOI 10.1016/j.buildenv.2006.06.024). Nabil and Mardaljevic proposed Useful Daylight Illuminance '
    'to measure how often indoor light stays in a useful band (Energy and Buildings, '
    'DOI 10.1016/j.enbuild.2006.03.013). Separately, Berson, Dunn, and Takao showed that retinal '
    'ganglion cells set the circadian clock (Science, DOI 10.1126/science.1067262). Brown et al. '
    '(2022; PLOS Biology, DOI 10.1371/journal.pbio.3001571) recommended at least 250 lux melanopic '
    'EDI at eye level indoors during daytime for healthy adults. A reader could simulate cavity '
    'convection with DedalusProject/dedalus (https://github.com/DedalusProject/dedalus, '
    'DOI 10.1103/PhysRevResearch.2.023068); this folio did not.'
)

_ACT2_INTUITION = (
    'Under the ideal-gas Boussinesq approximation (beta ≈ 1 / T_ext), warmed cavity air creates '
    'hydrostatic pressure Delta P_stack = rho_0 * g * H * (Delta T / T_ext). Under stated assumptions '
    '(rho_0 = 1.2 kg/m^3, H = 9.0 m, Delta T = 11.2 K, T_ext = 303 K), the formula estimates 3.92 Pa '
    '(3.916 Pa unrounded; the unlinearized ideal-gas column estimates 3.78 Pa, about 3.6% lower). Balancing '
    'that pressure against an assumed loss coefficient zeta_tot = 9.3 estimates cavity speed v = 0.84 m/s '
    '(v_ref = 0.8378 m/s). Across about 0.047 m^2/m opening, that speed carries 142 m^3/h per meter of width '
    'and drops to 0 m/s when Delta T = 0.'
    '\n\n'
    'A separate worked example in verify_a03_stack_buoyancy.py sets H = 4.5 m, Delta T = 8 K, and '
    'T_0 = 293.15 K (20 °C). That setup estimates sqrt(2 g H Delta T / T_0) = 1.55 m/s and Q = 0.363 m^3/s '
    'across C_d A = 0.234 m^2: 24.21 air changes per hour in an assumed 54 m^3 room, or about 6.41 in 204 m^3. '
    'The browser readout rescales 24.21 ACH by v / v_ref, while g_tot = 0.11 (EN ISO 52022-3 method) and 285 EML '
    'stay fixed text. Separately, Raman et al. (2014; DOI 10.1038/nature13883) studied radiative sky '
    'cooling; this folio does not simulate that device or claim pathogen clearance.'
)

LONGFORM_DATA = {
    'reading_time': '10 MIN READ',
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
            'Demonstrate passive radiative cooling below ambient air temperature under direct sunlight (DOI 10.1038/nature13883).',
        ),
        (
            '2026',
            'Informatico.ai Folio A.03',
            'Explanatory stack-draft model (Δp = 3.92 Pa) with rescaled ACH and fixed-text daylight readouts; not a design method.',
        ),
    ],
    'intuition_lead': _ACT2_INTUITION,
    'intuition_body': (
        'All four baseline numbers and the 4.5 m worked example are recomputed offline by '
        'skills/architecture/a03/verify_a03_stack_buoyancy.py; R_w = 46 dB remains an unmeasured sill target.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Trace the 4 Stages): Click Stages 1 -> 4 below to follow blind heating, hydrostatic stack '
            'pressure, Bernoulli damper losses, and the proposed 1:5 acoustic sill.'
        ),
        (
            'Experiment 2 (Inspect the Solar Chimney Schematic): Review the SVG schematic below. Its Q = 0.363 m³/s '
            'label comes from the separate 4.5 m worked example, and the sky-cooler bar is conceptual.'
        ),
        (
            'Experiment 3 (Read the Readout Strip): Stack draft, cavity speed, and hourly flow follow the two sliders. '
            '24.21 ACH rescales linearly with v / v_ref, while g_tot = 0.11 and 285 EML stay fixed text.'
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
    'word_count': '2,420 WORDS',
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
        'Below, two sliders set Double-Skin Cavity Stack Height and Solar Cavity Temperature Rise. '
        'Raising Stack Height lengthens the warm air column and scales stack pressure in direct proportion. '
        'Raising Temperature Rise lightens air inside the 600-millimeter cavity, lifting both pressure and speed. '
        'Stack draft, speed, and hourly flow update from these two sliders. Air changes per hour rescale with speed '
        'from a separate room example, while the solar factor and daylight readout stay fixed text.'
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
        'Hydrostatic stack pressure grows linearly with H and Delta T, while volumetric flow '
        'Q = C_d * A * sqrt(2 * Delta P / rho) grows only with the square root of pressure. '
        'Faster airflow could also shorten contact time at the blinds—a feedback loop this model does not simulate. '
        'Micro-perforated louvers are conceptual only and are not simulated. At the proposed 1:5 acoustic '
        'sill, lined baffles might attenuate street noise (46 dB is an untested target); their extra resistance slows '
        'cavity speed without changing hydrostatic stack pressure.'
    ),
    'act4_deepening': (
        'A proposal, not a description of current practice: weather forecasts could adjust louver angles '
        'ahead of solar peaks, and light sensors could balance daylight against glare. Whether dry-air '
        'closed cavities limit condensation and dust in humid climates remains untested here.'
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
        'Este folio es una explicación, no un método de diseño de fachadas, y ninguno de sus números debe usarse en '
        'una estructura real. Bajo la aproximación de gas ideal (β ≈ 1 / T_ext), Δp_stack = ρ_0 g H (ΔT / T_ext) '
        'da 3.92 Pa con ρ_0 = 1.2 kg/m³, H = 9.0 m, ΔT = 11.2 K y T_ext = 303 K (3.78 Pa con gas ideal sin linealizar). '
        'Con pérdidas supuestas ζ_tot = 9.3, la velocidad es 0.84 m/s (v_ref = 0.8378 m/s; 142 m³/h por metro con '
        '0.047 m²/m) y baja a 0 m/s si ΔT = 0. En el navegador, 24.21 ACH (del ejemplo aparte con H = 4.5 m, ΔT = 8 K, '
        'T_0 = 293.15 K y 54 m³, o 6.41 en 204 m³) se reescalan con v / v_ref, mientras g_tot = 0.11 y 285 EML quedan '
        'como texto fijo y 46 dB es una meta no medida.'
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
        'En algunas casas de Yazd, los captadores trabajaban junto a canales subterráneos de agua llamados '
        'qanats. No se sabe qué tan antiguos son los primeros captadores, y este folio no les asigna fecha. '
        'Siglos después, Norman Foster adaptó la ventilación pasiva por tiro térmico a torres acristaladas '
        'en la sede del Commerzbank en Frankfurt (1997). Dos capas de vidrio encierran una cavidad ventilada '
        'con persianas ajustables. Al sombrear dentro del hueco, el aire ascendente puede retirar parte del '
        'calor solar antes de que cruce el vidrio interior.'
        '\n\n'
        'Saelens, Roels y Hens comparan estrategias de fachadas de pieles múltiples (Building and Environment, '
        'DOI 10.1016/j.buildenv.2006.06.024). Nabil y Mardaljevic propusieron la Iluminancia de Luz Natural Útil '
        '(Energy and Buildings, DOI 10.1016/j.enbuild.2006.03.013). Por separado, Berson, Dunn y Takao mostraron '
        'que las células ganglionares de la retina regulan el reloj circadiano (Science, '
        'DOI 10.1126/science.1067262). Brown et al. (2022; PLOS Biology, DOI 10.1371/journal.pbio.3001571) '
        'recomendaron al menos 250 lux de EDI melanópico de día en interiores para adultos sanos. Puedes simular '
        'la convección con DedalusProject/dedalus (https://github.com/DedalusProject/dedalus, '
        'DOI 10.1103/PhysRevResearch.2.023068); este folio no lo hizo.'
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
        'Abajo, dos controles ajustan la altura del conducto y el aumento de temperatura en la cavidad. '
        'Subir la altura alarga la columna cálida y eleva la presión de tiro en proporción directa. '
        'Subir la temperatura vuelve más ligero el aire en la cavidad de 600 milímetros y aumenta presión y velocidad. '
        'El tiro, la velocidad y el flujo horario cambian con estos dos controles. Las renovaciones por hora se '
        'reescalan con la velocidad desde un ejemplo de cuarto aparte, mientras el factor solar y la luz natural '
        'quedan como texto fijo.'
    ),
    'act2_intuition_es': (
        'Bajo la aproximación de Boussinesq para gas ideal (beta ≈ 1 / T_ext), el aire cálido genera presión '
        'hidrostática Delta P_stack = rho_0 * g * H * (Delta T / T_ext). Con rho_0 = 1.2 kg/m^3, H = 9.0 m, '
        'Delta T = 11.2 K y T_ext = 303 K, la fórmula da 3.92 Pa (3.916 Pa sin redondear; la columna de gas ideal '
        'sin linealizar da 3.78 Pa, 3.6% menos). Con pérdidas supuestas zeta_tot = 9.3, la velocidad es 0.84 m/s '
        '(v_ref = 0.8378 m/s), o 142 m^3/h por metro en una abertura de 0.047 m^2/m, y cae a 0 m/s si Delta T = 0.'
        '\n\n'
        'Un ejemplo resuelto aparte en verify_a03_stack_buoyancy.py usa H = 4.5 m, Delta T = 8 K y T_0 = 293.15 K '
        '(20 °C). Eso da sqrt(2 g H Delta T / T_0) = 1.55 m/s y Q = 0.363 m^3/s en C_d A = 0.234 m^2: 24.21 '
        'renovaciones por hora en 54 m^3, o 6.41 en 204 m^3. El navegador reescala 24.21 ACH con v / v_ref, '
        'mientras g_tot = 0.11 (método EN ISO 52022-3) y 285 EML quedan como texto fijo. Aparte, Raman et al. '
        '(2014; DOI 10.1038/nature13883) estudiaron el enfriamiento radiativo del cielo; este folio no simula ese '
        'dispositivo ni afirma eliminación de patógenos.'
    ),
    'act2_deepening_es': (
        'La presión hidrostática crece de forma lineal con H y Delta T, pero el flujo volumétrico '
        'Q = C_d * A * sqrt(2 * Delta P / rho) crece solo con la raíz cuadrada de la presión. Un flujo más rápido '
        'también puede acortar el contacto con las persianas, un lazo que este modelo omite. Las celosías '
        'microperforadas son solo conceptuales. En el zócalo acústico 1:5 propuesto, 46 dB es una meta no medida; '
        'su resistencia extra frena la velocidad sin cambiar la presión hidrostática.'
    ),
    'act4_human_ai_es': (
        'Si estudias la convección de la cavidad con cargas energéticas del edificio, puedes combinar '
        'DedalusProject/dedalus (https://github.com/DedalusProject/dedalus, DOI 10.1103/PhysRevResearch.2.023068) '
        'y NREL/EnergyPlus. Este folio nombra ambas herramientas como opciones; no simuló ninguna.'
    ),
    'act4_deepening_es': (
        'Una propuesta, no una descripción de la práctica actual: los pronósticos del clima podrían ajustar las '
        'celosías antes de los picos solares, y los sensores de luz equilibrar claridad y deslumbramiento. Falta '
        'probar si las cavidades cerradas con aire seco limitan la condensación y el polvo en climas húmedos.'
    ),
    'disc_body_es': (
        'Junto a Saelens, Roels y Hens sobre fachadas de piel múltiple (DOI 10.1016/j.buildenv.2006.06.024), '
        'Nabil y Mardaljevic sobre Iluminancia de Luz Natural Útil (DOI 10.1016/j.enbuild.2006.03.013) y Brown '
        'et al. sobre luz diurna interior (DOI 10.1371/journal.pbio.3001571), este folio modela una cavidad de '
        '9.0 m con 3.92 Pa de tiro bajo supuestos explícitos. Sus cifras de ACH y luz son ilustrativas y no '
        'hacen afirmaciones de salud.'
    ),
    'steps_es': [
        'Etapa 1 (Absorción de onda corta solar): Una irradiancia supuesta I_sol = 650 W/m² calienta la persiana en el tercio exterior de una cavidad de 600 mm.',
        'Etapa 2 (Impulso de presión de flotabilidad hidrostática): Δp_stack = ρ_0 g H (ΔT / T_ext) da 3.92 Pa con H = 9.0 m, ΔT = 11.2 K, ρ_0 = 1.2 kg/m³ y T_ext = 303 K (30 °C, supuesto).',
        'Etapa 3 (Equilibrio de descarga de Bernoulli y pérdida del amortiguador): Con Δp = ζ_tot ρ v² / 2 y ζ_tot = 9.3 se obtiene v = 0.84 m/s (0.8378 m/s sin redondear), o 142 m³/h por metro en 0.047 m²/m.',
        'Etapa 4 (Nodo de zócalo de deflector acústico 1:5 A-12): Un amortiguador de laberinto con lana mineral y metas de diseño R_w = 46 dB y C_d = 0.62 (no medidos).',
    ],
    'rules_es': [
        'Es solo un modelo explicativo no probado, no un método de diseño de fachadas: ninguno de estos números debe usarse para diseñar o dimensionar un edificio real.',
        'Estima el tiro hidrostático delta_p_stack = rho_0 * g * H * (T_cav - T_ext) / T_ext (base: rho_0 = 1.2 kg/m^3, T_ext = 303 K, zeta_tot = 9.3, A = 0.047 m^2/m). La velocidad es v = sqrt(2 * delta_p_stack / (zeta_tot * rho_0)) y el flujo másico m_dot = rho_0 * A * v = A * sqrt(2 * rho_0 * delta_p_stack / zeta_tot), con v = 0 si Delta T = 0.',
        'La transmitancia solar g_tot sigue EN ISO 52022-3 (meta ilustrativa g_tot <= 0.15 sobre 500 W/m^2, no requisito normativo). En el navegador, g_tot = 0.11 y 285 EML son texto fijo y 24.21 ACH se reescala con v / v_ref.',
        'Este folio asume una profundidad de cavidad D >= 500 mm para mantenimiento (parámetro supuesto, no requisito normativo), o módulos de Fachada de Cavidad Cerrada (CCF) sellados con aire seco.',
    ],
    'walkthrough_es': [
        'Experimento 1 (Sigue las 4 etapas): Haz clic en las Etapas 1 -> 4 aquí abajo para seguir el calentamiento de la persiana, la presión hidrostática, las pérdidas de Bernoulli y el zócalo acústico 1:5 propuesto.',
        'Experimento 2 (Inspecciona el esquema de la chimenea solar): Revisa el esquema SVG aquí abajo. Su etiqueta Q = 0.363 m³/s viene del ejemplo resuelto aparte de 4.5 m, y la barra del enfriador es conceptual.',
        'Experimento 3 (Lee la tira de lectura): El tiro, la velocidad y el flujo horario siguen los dos controles. Las 24.21 ACH se reescalan con v / v_ref, mientras g_tot = 0.11 y 285 EML quedan como texto fijo.',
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
        'body': 'Una persiana cerca del vidrio interior pasa más calor hacia adentro; acercarla a la piel exterior deja salir más calor con el aire ascendente. Saelens, Roels y Hens comparan fachadas de piel múltiple (DOI 10.1016/j.buildenv.2006.06.024). El tercio exterior aquí es un supuesto.',
    },
    'sidenote_2_es': {
        'kicker': 'NOTA A.03-B · ENSAMBLE ILUSTRATIVO Y LÍMITE DE SEGURIDAD',
        'body': 'Este folio es una explicación, no un método de diseño de fachadas, y no ha sido probado en hardware. Los valores supuestos y metas acústicas aquí no deben usarse para diseñar o dimensionar una estructura real.',
    },
}
