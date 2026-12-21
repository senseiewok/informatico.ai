#!/usr/bin/env python3
"""Folio A.18 (ARCHITECTURE): Shaded Courtyard Street Canyons vs. Specular Glass Avenues."""
from __future__ import annotations

SLUG = 'a18'

PILLAR = 'architecture'

_SCITE = {
    'doi': '10.1002/joc.3370010304',
    'fetched_on': '2026-12-20',
    'citing_publications': 1347,
    'supporting': 27,
    'mentioning': 685,
    'contrasting': 1,
    'retracted': False,
    'summary': (
        'Scite index entry [observed: Scite ML citation classification, accessed 2026-12-20] for Oke, '
        '"Canyon geometry and the nocturnal urban heat island: Comparison of scale model and field observations" '
        '(Journal of Climatology 1(3), 237–254, 1981, DOI 10.1002/joc.3370010304): 1,347 citing publications, '
        'with 27 supporting, 685 mentioning, and 1 contrasting classified citation statements (830 total smart '
        'citations including 117 unclassified), and zero retraction notices. Counts describe Oke\'s 1981 paper, '
        'not this folio\'s idealized 2D radiative canyon model.'
    ),
}

FOLIO = {
    'folio_id': 'A.18',
    'slug': 'a18',
    'pillar': 'architecture',
    'category_code': 'A',
    'parent_folios': ['A.03', 'A.07', 'A.08', 'A.12'],
    'lineage_mode': (
        'CONTINUATION · Continues A.03 Ventilated Facades, A.07 Courtyard Radiosity, '
        'A.08 Radiative Sky-Cooling & A.12 Canopy Thermal Rejection'
    ),
    'title': (
        'Shaded Courtyard Street Canyons vs. Specular Glass Avenues: Hottel Crossed-String Radiosity, '
        'Curtain-Wall Mirror Down-Bounce & Nocturnal Sky-View Purge'
    ),
    'subtitle': (
        'Continuing A.03 facade solar control, A.07 courtyard wall radiosity, and A.08/A.12 radiative sky cooling '
        'with an explanation of how aspect ratio and matte lime-washed walls balance daytime pedestrian shade '
        'against nighttime infrared escape, checked by two independent solvers while 3D wind and humidity stay open.'
    ),
    'date_published': '2026-12-20',
    'date_redated': '2026-12-20',
    'current_edition': 'REV 1.0',
    'status_badge': 'COURTYARD CANYON · REV 1.0',
    'primary_kernel': 'skills/architecture/a18/verify_a18_courtyard_canyon.py',
    'governing_law': (
        'F_{i→j} = (|p_1−q_1| + |p_2−q_2| − |p_2−q_1| − |p_1−q_2|) / (2 L_i) · '
        'ψ_sky = √(1 + (H/W)²) − H/W · '
        'q_sw,i + ε(G_lw,i − σ T_i⁴) = h_c(T_i − T_air) + u_sub(T_i − T_core) · '
        'T_mrt = (S_rad / [ε_p σ])^(1/4)'
    ),
    'governing_law_latex': (
        r"\begin{array}{l} F_{i\to j} = \frac{1}{2 L_i}\bigl(|\mathbf{p}_1-\mathbf{q}_1|+|\mathbf{p}_2-\mathbf{q}_2| \\ \qquad -|\mathbf{p}_2-\mathbf{q}_1|-|\mathbf{p}_1-\mathbf{q}_2|\bigr), \end{array} \\ "
        r"\psi_{\mathrm{sky}} = \sqrt{1 + \left(\frac{H}{W}\right)^2} - \frac{H}{W}, \\ "
        r"\begin{array}{l} q_{\mathrm{sw},i} + \varepsilon(G_{\mathrm{lw},i} - \sigma T_i^4) \\ = h_c(T_i - T_{\mathrm{air}}) + u_{\mathrm{sub}}(T_i - T_{\mathrm{core}}), \end{array} \\ "
        r"T_{\mathrm{mrt}} = \left(\frac{S_{\mathrm{rad}}}{\varepsilon_p \sigma}\right)^{1/4}"
    ),
    'colophon': {
        'identifier': 'A.18 · Shaded Courtyard Street Canyons vs. Specular Glass Avenues · REV 1.0',
        'kernels': (
            '36-Strip Hottel Crossed-String Enclosure · Multi-Bounce Specular Down-Folding · '
            'Nonlinear Stefan–Boltzmann Pedestrian T_mrt & Nocturnal Sky Purge'
        ),
        'benchmarks': (
            'Assumed model values (not field measurements): H = 12.0 m · W = 8.0 m (H/W = 1.50) · '
            'β_⊥ = 60° · 86.6% floor shade · ψ_sky = 0.3028 · Courtyard T_mrt = 47.51 °C ≤ 50.00 °C '
            '(floor 39.93 °C, α_eff = 0.169) · Same-width specular glass 50.81 °C (+3.30 °C; +6.81 °C at 45°; '
            '20 m avenue 64.82 °C, asphalt 60.26 °C) · Night floor purge 34.78 W/m² ≥ 30.00 (19.02 at W = 4.0 m)'
        ),
        'bridge': (
            'Continues A.03/A.07/A.08/A.12 · An explanation of an idealized 2D radiative canyon model, '
            'not an urban or architectural design method'
        ),
    },
    'sliders': [
        {
            'label': 'Street Canyon Width',
            'min': 4.0,
            'max': 24.0,
            'step': 0.5,
            'value': 8.0,
            'unit': ' m',
        },
        {
            'label': 'Cross-Canyon Solar Altitude',
            'min': 25,
            'max': 80,
            'step': 1,
            'value': 60,
            'unit': '°',
        },
    ],
    'steps': [
        (
            'Stage 1 (Hottel Crossed-String Enclosure & Floor Sky-View Geometry): Subdividing left wall, street '
            'floor, and right wall of an idealized H = 12.0 m 2D street canyon into 12 strips each (36 strips '
            'total) gives exact pairwise view factors F_{i→j} = (|p_1−q_1| + |p_2−q_2| − |p_2−q_1| − |p_1−q_2|) / '
            '(2 L_i) satisfying reciprocity to 10⁻¹⁵ and row closure ∑_j F_{i→j} + F_{i→S} = 1 (topic lineage: '
            'Harman, Best, and Belcher 2004, DOI 10.1023/a:1026029822517; bibliographic record read). At default '
            'width W = 8.0 m (aspect ratio H/W = 1.50) and cross-canyon solar altitude β_⊥ = 60°, the floor-average '
            'sky-view factor equals ψ_sky = √(1 + [H/W]²) − H/W = 0.3028 while the left cornice casts shadow across '
            'x_sh = H cot 60° = 6.928 m, shading 86.6% of the street floor and 100% of the central walkway '
            '[0.35 W, 0.65 W].'
        ),
        (
            'Stage 2 (Specular Curtain-Wall Down-Bounce vs. Diffuse Courtyard Scatter): Enforcing surface optical '
            'closure ρ_spec + ρ_diff + a_ext + τ_win = 1 on every strip closes incoming shortwave power W(I_b sin '
            'β_⊥ + I_d) against exterior absorption, window transmission, and sky escape within 10⁻¹⁰ W/m (topic '
            'lineage: Salvati, Kolokotroni, and Kotopouleas 2022, DOI 10.1016/j.buildenv.2021.108459; bibliographic '
            'record read). Matte lime-washed walls (ρ_diff = 0.50, a_ext = 0.50) scatter upper-wall sunlight '
            'isotropically so canyon effective albedo reaches α_eff = 0.169 at W = 8.0 m, β_⊥ = 60°. Replacing them '
            'with specular curtain walls (ρ_spec = 0.42, ρ_diff = 0.06, a_ext = 0.30, τ_win = 0.22) and dark asphalt '
            '(ρ_diff = 0.08, a_ext = 0.92) folds direct beam radiation downward into geometric shadow, cutting '
            'α_eff to 0.046 and raising walkway T_mrt by +3.30 °C at 60° and +6.81 °C at β_⊥ = 45° (48.73 vs. '
            '41.91 °C under 100% floor shade).'
        ),
        (
            'Stage 3 (Nonlinear Stefan–Boltzmann Balance & Wide-Avenue Overheat): Coupling absorbed shortwave '
            'q_sw,i with ε = 0.92 gray longwave enclosure radiosity, daytime convection (h_c = 10.5 W/[m²·K] at '
            'assumed T_air = 34.0 °C), and substrate conductance to an assumed 27.0 °C thermal-mass core yields '
            'daytime surface temperatures and 8-point walkway standing-cylinder Mean Radiant Temperature T_mrt '
            '(topic lineage: Ali-Toudert and Mayer 2006, DOI 10.1016/j.buildenv.2005.01.013; Zhou, Antonini, and '
            'Gaspari 2025, DOI 10.3390/en18205433; bibliographic records read). At W = 8.0 m, β_⊥ = 60°, courtyard '
            'pavers settle at 39.93 °C and walkway T_mrt stays at 47.51 °C ≤ 50.00 °C (model bound). Widening to a '
            'W = 20.0 m glass avenue (H/W = 0.60, 34.6% shade) heats dark asphalt to 60.26 °C and lifts walkway '
            'T_mrt to 64.82 °C (+17.31 °C above the 8.0 m courtyard), while unshaded bright stone at 20.0 m '
            'reaches 69.20 °C from upward shortwave scatter.'
        ),
        (
            'Stage 4 (Nocturnal Sky-View Purge vs. Narrow-Alley Infrared Trap): After sunset (q_sw = 0, assumed '
            'T_air,night = 23.0 °C, stored thermal-mass core T_core,night = 29.5 °C, clear-sky emissivity '
            'ε_sky,night = 0.72), the street floor cools by radiating infrared energy through its sky-view wedge '
            'ψ_sky (topic lineage: Oke 1981, DOI 10.1002/joc.3370010304; Domínguez-Torres and Domínguez-Delgado '
            '2024, DOI 10.1007/s12273-024-1153-2; bibliographic records read). At W = 8.0 m (ψ_sky = 0.3028), net '
            'nocturnal floor radiative loss is 34.78 W/m² ≥ 30.00 W/m² (cooling stone to 23.62 °C). Narrowing the '
            'canyon to W = 4.0 m (H/W = 3.00, ψ_sky = 0.1623) traps warm wall infrared so floor purge drops to '
            '19.02 W/m² < 30.00 W/m² (floor 24.94 °C); omitting 3D wind advection, evapotranspiration, transient '
            'storage, and humidity restricts this model strictly to mathematical explanation.'
        ),
    ],
    'readouts': [
        {
            'label': 'Canyon Aspect, Shade & Floor SVF',
            'value': 'H/W = 1.50 · 86.6% Floor Shade · ψ_sky = 0.3028',
        },
        {
            'label': 'Daytime Courtyard Walkway T_mrt',
            'value': '47.51 °C ≤ 50.00 °C (Floor 39.93 °C · α_eff = 0.169, model)',
        },
        {
            'label': 'Specular Glass & Asphalt Comparator',
            'value': '50.81 °C (+3.30 °C vs. Courtyard · Asphalt 51.47 °C, model)',
        },
        {
            'label': 'Nocturnal Purge & Two-Sided Window',
            'value': '34.78 W/m² ≥ 30.00 · Within Day Shade & Night Purge Bounds',
        },
    ],
    'spec_plate': {
        'division': 'EXPLANATORY MODEL · URBAN CANYON RADIATIVE GEOMETRY (NOT A DESIGN SPEC)',
        'title': 'Stratified 36-Strip 2D Courtyard Canyon vs. Specular Curtain-Wall Radiosity (12.0 m Wall Model)',
        'body': (
            'An explanation of a simplified steady-state 2D radiative enclosure model (not an architectural, '
            'urban-planning, or HVAC design method; none of its assumed numbers may be used on a real building, '
            'street, or structure, or as clinical heat-safety advice) contrasting matte lime-washed courtyard facades '
            'and pale stone paving against specular solar-control glass curtain walls and dark asphalt across H = '
            '12.0 m street canyons. Figures omit 3D intersection wind channeling, tree transpiration, transient '
            'diurnal thermal-wave phase lag, air-conditioning waste heat rejection, and sweat humidity limits.'
        ),
        'meta': (
            'Topic-lineage bibliography (index records read only): Oke 1981 (DOI 10.1002/joc.3370010304) · '
            'Harman, Best & Belcher 2004 (DOI 10.1023/a:1026029822517) · Ali-Toudert & Mayer 2006 '
            '(DOI 10.1016/j.buildenv.2005.01.013) · Salvati, Kolokotroni & Kotopouleas 2022 '
            '(DOI 10.1016/j.buildenv.2021.108459) · Domínguez-Torres & Domínguez-Delgado 2024 '
            '(DOI 10.1007/s12273-024-1153-2) · Zhou, Antonini & Gaspari 2025 (DOI 10.3390/en18205433) · '
            'Assumed model values, not measurements'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE A.18-A · SPECULAR DOWN-BOUNCE VS. THE UNSHADED HIGH-ALBEDO REVERSAL',
        'body': (
            'Why does the specular glass comparator add +6.81 °C to walkway T_mrt inside a fully shaded W = 8.0 m '
            'canyon at β_⊥ = 45° (48.73 vs. 41.91 °C) yet read −4.38 °C below bright stone on a wide unshaded '
            'W = 20.0 m boulevard at β_⊥ = 60° (64.82 vs. 69.20 °C, even while dark asphalt reaches 60.26 °C vs. '
            '49.85 °C stone)? Inside a shaded canyon, direct sunlight hits only the upper wall; matte plaster '
            'scatters half that flux upward out the sky slot, whereas a mirror-like curtain wall folds collimated '
            'rays downward onto the shaded pedestrian torso. Once a boulevard widens enough to lose wall shade, '
            'bright diffuse paving and walls reflect extra shortwave upward onto an already sun-struck body '
            '(topic context: Salvati et al. 2022, DOI 10.1016/j.buildenv.2021.108459), showing why pale surfaces '
            'work best as partners to geometric shade rather than substitutes for it.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.18-B · POLAR ANGULAR RAY-QUADRATURE CROSS-CHECK (ZERO HOTTEL STRINGS)',
        'body': (
            'To check that 36-strip Hottel crossed-string matrices and atan2 pedestrian view weights introduce no '
            'hidden algebraic slip, skills/architecture/a18/check_a18_independent_ray_radiosity.py solves the same '
            'canyon from scratch with zero Hottel formulas and zero Gaussian elimination. It integrates cosine '
            'Lambertian emission (0.5 cos φ dφ) across 180 polar ray angles per sub-panel, traces 1,600 discrete '
            'solar rays bounce-by-bounce, propagates diffuse radiosity by Neumann iteration, and samples pedestrian '
            'irradiance with 360 polar rays. At W = 8.0 m and β_⊥ = 60°, Method B gives ψ_sky = 0.30301 (vs. '
            '0.30278), courtyard T_mrt = 47.47 °C (vs. 47.51 °C; 288-strip Hottel 47.49 °C), glass T_mrt = '
            '50.80 °C (vs. 50.81 °C), and nocturnal floor purge 34.79 W/m² (vs. 34.78 W/m²).'
        ),
    },
    'skill': {
        'filename': 'courtyard-street-canyon-radiosity-SKILL.md',
        'name': 'courtyard-street-canyon-radiosity',
        'description': (
            'AI-agnostic urban microclimate and radiative architecture skill for 2D street canyons, combining '
            '36-strip Hottel crossed-string view factors, multi-bounce specular curtain-wall downward reflection, '
            'nonlinear Stefan-Boltzmann surface energy balance, standing-cylinder pedestrian mean radiant '
            'temperature, and nocturnal sky-view cooling cross-checked by polar ray quadrature. An explanation '
            'of a simplified model, not an architectural or urban design method.'
        ),
        'rules': [
            (
                'This is an explanation of an idealized 2D mathematical model, not an architectural, urban-design, '
                'or mechanical-cooling method; none of its assumed parameters or numbers may be used on a real '
                'building, street, or structure, or as clinical heat-safety advice.'
            ),
            (
                'Subdivide left wall, floor, and right wall into M >= 12 strips each in counterclockwise perimeter '
                'order; compute pairwise Hottel crossed-string view factors F_{i->j} = (|p_1-q_1| + |p_2-q_2| - '
                '|p_2-q_1| - |p_1-q_2|) / (2 L_i), checking reciprocity L_i F_{i->j} = L_j F_{j->i} and row '
                'closure sum_j F_{i->j} + F_{i->S} = 1 within 1e-12.'
            ),
            (
                'Enforce strict surface optical closure rho_spec + rho_diff + a_ext + tau_win = 1 on walls and '
                'floor; fold collimated wall specular reflections downward across width W by vertical drop '
                'Delta_z = W tan(beta_perp) until termination on the matte floor, solve isotropic diffuse '
                'radiosity with rho_hem = rho_diff + rho_spec, and check total shortwave power closure '
                'W (I_b sin(beta_perp) + I_d) = P_abs + P_trans + P_esc within 1e-9 W/m.'
            ),
            (
                'Solve nonlinear gray-body Stefan-Boltzmann surface balance q_sw,i + eps (G_lw,i - sigma T_i^4) = '
                'h_c (T_i - T_air) + u_sub (T_i - T_core) with J_sky = eps_sky sigma T_air^4, and evaluate '
                'pedestrian T_mrt = (S_rad / [eps_p sigma])^(1/4) using the disclosed mixed 3D capped-cylinder '
                'beam factor f_p(beta_perp) paired with 2D planar subtended-angle view weights w_i = Delta_theta_i '
                '/ (2 pi) across 8 walkway points over [0.35 W, 0.65 W] at z_p = 1.10 m.'
            ),
            (
                'Evaluate both daytime shade T_mrt and nocturnal floor net radiative loss q_floor,night across the '
                'same canyon geometry so narrow-alley nocturnal sky-view trapping (low psi_sky) is tested alongside '
                'wide-avenue daytime solar overheat, stating omitted 3D wind, tree transpiration, transient mass, '
                'and humidity physics explicitly.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-12-20',
            'summary': (
                'REV 1.0 (Published 2026-12-20): Volume VII Architecture folio continuing A.03, A.07, A.08, and '
                'A.12 with 36-strip Hottel crossed-string canyon radiosity, multi-bounce specular curtain-wall '
                'down-folding, nonlinear Stefan–Boltzmann pedestrian T_mrt, and nocturnal sky-view purge verified '
                'against an independent polar angular ray-quadrature solver.'
            ),
            'opus': (
                'Independent verification: all seven cited DOIs resolved on Crossref and Scite on 2026-12-20 with '
                'zero retraction notices; because only bibliographic index records and Scite tallies were read in '
                'this run, each source is cited strictly for its bibliographic subject, while every equation, '
                '36-strip Hottel solve, 288-strip mesh check, and polar ray-quadrature cross-check is recomputed '
                'offline by skills/architecture/a18/verify_a18_courtyard_canyon.py and '
                'skills/architecture/a18/check_a18_independent_ray_radiosity.py (both with --planted-defect).'
            ),
        },
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '22 MIN READ',
    'word_count': '4,950 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '22 MIN READ',
    'word_count': '4,950 WORDS',
    'parent_folios': ['A.03', 'A.07', 'A.08', 'A.12'],
    'lineage_mode': (
        'CONTINUATION · Continues A.03 Ventilated Facades, A.07 Courtyard Radiosity, '
        'A.08 Radiative Sky-Cooling & A.12 Canopy Thermal Rejection'
    ),
    'why_it_matters': (
        'Walk from a wide glass-and-asphalt boulevard into a shaded lime-washed courtyard street at noon and '
        'your skin feels an immediate drop in radiant heat—yet make that alley too narrow and warm walls trap '
        'infrared energy all night long.'
    ),
    'scite': dict(_SCITE),
    'act1_title': 'Act I — Cool Shaded Stone, Mirror-Glass Glare, and the Day-Night Canyon Trade-Off',
    'act1_dropcap': (
        'Step off a wide glass-lined avenue into a narrow lime-washed courtyard street on a clear summer '
        'afternoon and your body registers relief within two paces, even when a thermometer held in the breeze '
        'barely budges. Air temperature tells less than half the thermal story outdoors. Human skin and clothing '
        'exchange hundreds of watts per square meter with every surrounding surface: overhead sun, glowing stone '
        'or asphalt underfoot, opposite walls, and the cold upper sky. Wide glass avenues expose walkers to direct '
        'sunshine while mirror-like curtain walls bounce upper-story rays downward onto dark pavement. Squeeze a '
        'street into a deep slot, however, and opposing walls block the night sky so stored afternoon heat struggles '
        'to escape after sunset. This page is an explanation of a simplified model, not a design method, and none '
        'of its numbers may be used on a real structure or as clinical heat-safety advice.'
    ),
    'act1_plain_bridge': (
        'In plain words, think of a street as an open-topped room whose ceiling is the sky. During a hot afternoon, '
        'a wide ceiling opening lets fierce sunlight flood the floor and strike anyone walking down the middle. '
        'Shiny glass walls act like tilted mirrors: sunlight hitting upper floors bounces downward into spots that '
        'look shaded from the sky above. Tall matte walls block high noon sun and scatter gentle light upward, '
        'while a modest sky opening lets warm paving stones release stored heat after sunset. If builders push the '
        'two walls too close together, each wall stares mostly at its warm neighbor all night instead of the cool '
        'dark sky, holding yesterday\'s heat until morning. Wind, trees, humidity, and traffic exhaust also shape '
        'real streets. Every figure here belongs to an educational model rather than a planning or engineering '
        'procedure, so none may be applied to real buildings, cities, or clinical heat-safety decisions.'
    ),
    'act1_body': (
        'Urban microclimate and building-physics literature approaches street-canyon and courtyard radiation '
        'through six linked threads whose bibliographic records anchor our topic boundary. Timothy R. Oke (1981, '
        'Journal of Climatology, DOI 10.1002/joc.3370010304; Scite index checked 2026-12-20: 1,347 citing '
        'publications, with 27 supporting, 685 mentioning, and 1 contrasting classified citation statements out '
        'of 830 smart citations [observed: Scite ML citation classification, accessed 2026-12-20]) examined canyon '
        'geometry and the nocturnal urban heat island; Ian N. Harman, Martin J. Best, and Stephen E. Belcher '
        '(2004, Boundary-Layer Meteorology, DOI 10.1023/a:1026029822517; 145 citing publications, 1 supporting, '
        '138 mentioning, 0 contrasting) studied radiative exchange in an urban street canyon; Fazia Ali-Toudert '
        'and Helmut Mayer (2006, Building and Environment, DOI 10.1016/j.buildenv.2005.01.013; 1,128 citing '
        'publications, 41 supporting, 474 mentioning, 1 contrasting) analyzed aspect ratio, orientation, and '
        'outdoor thermal comfort in hot and dry climate; Agnese Salvati, Maria Kolokotroni, and Alkis Kotopouleas '
        '(2022, Building and Environment, DOI 10.1016/j.buildenv.2021.108459; 168 citing publications, 8 '
        'supporting, 55 mentioning, 0 contrasting) studied reflective materials, canyon albedo, and urban '
        'microclimate; Carlos-Antonio Domínguez-Torres and Amalio Domínguez-Delgado (2024, Building Simulation, '
        'DOI 10.1007/s12273-024-1153-2; 10 citing publications, 0 supporting, 5 mentioning, 0 contrasting) '
        'studied the impact of radiative cooling on the energy performance of courtyards in Mediterranean climate; '
        'and Kai Zhou, Ernesto Antonini, and Jacopo Gaspari (2025, Energies, DOI 10.3390/en18205433; 13 citing '
        'publications, 0 supporting, 2 mentioning, 0 contrasting) reviewed courtyard microclimate and building '
        'thermal performance under hot weather conditions. Because this run read bibliographic index records and '
        'Scite citation tallies rather than subscription full texts—and noting explicitly that Oke (1981) and '
        'Ali-Toudert and Mayer (2006) each carry one contrasting citation statement in the Scite index—those six '
        'works are cited strictly for their subjects; all derivations, 36-strip solvers, and model thresholds '
        'below are this folio\'s own.'
    ),
    'act1_stakes': (
        'Three silent idealization mistakes distort simplified street-heat sketches whenever shortwave reflection '
        'or nighttime longwave exchange is left out. First, lumping an entire twelve-meter wall into one average '
        'patch hides height stratification: sunlight striking only the top three meters of a matte wall sees almost '
        'half the open sky directly and escapes far more easily than light hitting the wall base. Second, treating '
        'a reflective glass curtain wall as matte white paint misses downward mirror folding, which redirects '
        'collimated solar rays straight onto pedestrians standing inside geometric building shadow. Third, judging '
        'a street solely at solar noon rewards arbitrarily narrow slots while overlooking the nocturnal infrared '
        'trap that prevents warm masonry and paving from cooling down overnight.'
    ),
    'pullquote': (
        '"Shade protects the afternoon walker only when opposite walls do not fold sunlight downward like mirrors, '
        'and only when enough night sky remains overhead to let the stones exhale."'
    ),
    'chronology': [
        (
            '1981',
            'Oke publishes "Canyon geometry and the nocturnal urban heat island: Comparison of scale model and '
            'field observations" in Journal of Climatology (DOI 10.1002/joc.3370010304).'
        ),
        (
            '2004–2006',
            'Harman, Best, and Belcher (2004, DOI 10.1023/a:1026029822517) study radiative exchange in an urban '
            'street canyon, and Ali-Toudert and Mayer (2006, DOI 10.1016/j.buildenv.2005.01.013) study canyon '
            'aspect ratio, orientation, and outdoor thermal comfort in hot-dry climate.'
        ),
        (
            '2022',
            'Salvati, Kolokotroni, and Kotopouleas analyze reflective materials, canyon albedo, and outdoor/indoor '
            'microclimates in Building and Environment (DOI 10.1016/j.buildenv.2021.108459).'
        ),
        (
            '2024–2025',
            'Domínguez-Torres and Domínguez-Delgado (2024, DOI 10.1007/s12273-024-1153-2) study radiative cooling '
            'in Mediterranean courtyards, and Zhou, Antonini, and Gaspari (2025, DOI 10.3390/en18205433) review '
            'hot-weather courtyard microclimates.'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: Tilted Mirrors vs. Chalk Plaster, and the Night Sky Window',
    'act2_analogy': (
        'Point a flashlight downward at a steep afternoon tilt into an open cardboard shoebox lined first '
        'with matte white chalk paper and then with flat pocket mirrors over black felt. On the chalk-paper wall, '
        'the bright band near the upper rim scatters softly in every direction: nearly half of that scattered glow '
        'leaves straight out the open top of the box, leaving the shaded floor cool and evenly lit. Swap the chalk '
        'wall for a vertical mirror and the beam obeys angle-of-incidence reflection, folding downward across the '
        'box onto the black felt floor right inside the shadow cast by the opposite rim. Now turn off the '
        'flashlight and hold an ice pack above the open box to stand in for the cold night sky: a moderately wide '
        'box sees the cold pack clearly and cools off, whereas a razor-thin slot sees almost nothing except its '
        'own warm side walls. Where this tabletop shoebox stops: real street canyons couple thirty-six glowing '
        'infrared boundary strips with fourth-power thermal emission, convective breezes, deep masonry heat '
        'storage, window transmission, and standing human cylinder geometry rather than dry cardboard.'
    ),
    'act2_plain_primer': (
        'Explore both sliders together in the interactive workbench. Street Canyon Width comes first, running from '
        'a four-meter narrow alley up to a twenty-four-meter wide boulevard between fixed twelve-meter facades. '
        'Cross-Canyon Solar Altitude follows, sweeping the projected sun angle from twenty-five degrees in lower '
        'afternoon light up to eighty degrees near overhead noon. Readout one tracks the height-to-width ratio, '
        'geometric floor shade percentage, and the fraction of open sky visible from the paving. Readout two '
        'reports daytime walkway radiant temperature and effective canyon reflectance for the matte lime-washed '
        'courtyard, while Readout three compares the mirror-like glass curtain-wall and dark-asphalt canyon at '
        'the same sun angle and Readout four checks nocturnal floor infrared cooling against narrow-alley sky '
        'trapping.'
    ),
    'distill_diagram': {
        'analogy_title': 'Chalk Wall Scatter vs. Mirror Down-Bounce',
        'analogy_sub': 'Matte upper walls vent scattered sun skyward while mirror glass folds beams into shadow',
        'force_a_title': 'Street Canyon Width W',
        'force_a_sub': 'Narrower streets deepen daytime wall shadow yet shrink the nocturnal sky-view cooling wedge',
        'force_b_title': 'Cross-Canyon Sun Altitude β_⊥',
        'force_b_sub': 'Higher sun penetrates deeper toward the walkway while mid-angles maximize mirror torso glare',
        'threshold_title': 'Two-Sided Day Shade and Night Purge Window',
        'threshold_pass': 'At W = 7.0 to 10.0 m (β_⊥ = 60°), courtyard T_mrt ≤ 50.00 °C and night purge ≥ 30.00 W/m²',
        'threshold_fail': 'W ≤ 6.5 m traps night heat (< 30.00 W/m²), whereas W ≥ 10.5 m breaches 50.00 °C daytime T_mrt',
    },
    'act2_intuition': (
        'Step from the chalk-and-mirror shoebox to exact two-dimensional enclosure geometry on the cross-section '
        '[0, W] × [0, H] with fixed wall height H = 12.0 m. Subdivide the left wall (x = 0), street floor (z = 0), '
        'and right wall (x = W) into M = 12 uniform strips each (N = 36 boundary strips total) ordered '
        'counterclockwise around the rectangle perimeter, closed at z = H by the open sky aperture S of width W. '
        'Because the rectangular canyon cross-section is convex, no boundary strip occludes another, and Hottel\'s '
        'crossed-string theorem gives the exact configuration factor from strip i (endpoints p_1, p_2, length L_i) '
        'to non-coplanar strip j (endpoints q_1, q_2) as F_{i→j} = (|p_1 − q_1| + |p_2 − q_2| − |p_2 − q_1| − '
        '|p_1 − q_2|) / (2 L_i), satisfying reciprocity L_i F_{i→j} = L_j F_{j→i} and row closure ∑_{j=1}^{36} '
        'F_{i→j} + F_{i→S} = 1 to 10⁻¹⁵. Integrating across the full floor [0, W] yields the classic closed-form '
        'floor sky-view factor ψ_sky = √(1 + [H/W]²) − H/W, which equals 0.3028 at default W = 8.0 m (H/W = 1.50), '
        'drops to 0.1623 in a narrow W = 4.0 m slot (H/W = 3.00), and opens to 0.5662 on a W = 20.0 m avenue '
        '(H/W = 0.60). Under clear-sky cross-canyon projected direct beam irradiance I_b = 880.0 W/m² held constant '
        'normal to the projected cross-canyon ray at solar altitude β_⊥ and isotropic sky diffuse horizontal '
        'irradiance I_d = 110.0 W/m² (assumed model boundary constants, not weather station records), the left '
        'cornice (0, H) projects a shadow edge to floor coordinate x_sh = H cot β_⊥ (6.928 m at β_⊥ = 60°, shading '
        '86.6% of the 8.0 m floor) and right-wall height z_sh = max(0, H − W tan β_⊥). Every surface obeys '
        'explicit optical closure ρ_spec + ρ_diff + a_ext + τ_win = 1: our lime-washed courtyard uses matte walls '
        '(ρ_diff = 0.50, a_ext = 0.50) over pale stone pavers (ρ_diff = 0.28, a_ext = 0.72), whereas the specular '
        'glass comparator uses solar-control curtain walls (ρ_spec = 0.42, ρ_diff = 0.06, a_ext = 0.30, τ_win = '
        '0.22) over dark asphalt (ρ_diff = 0.08, a_ext = 0.92). Tracing each collimated specular wall bounce '
        'downward by Δz = W tan β_⊥ per canyon crossing to build collimated arrival E_col and solving the 36 × 36 '
        'isotropic diffuse radiosity matrix (I − ρ_hem F) J_sw = ρ_diff E_col + ρ_hem I_d F_sky—with total '
        'hemispherical reflectance ρ_hem = ρ_diff + ρ_spec treating sky-diffuse and multi-bounce shortwave '
        'isotropically—conserves incoming solar power W(I_b sin β_⊥ + I_d) = P_abs + P_trans + P_esc to better '
        'than 10⁻¹⁰ W/m.'
    ),
    'act2_deepening': (
        'Thermal comfort and nocturnal heat purge follow from coupling absorbed shortwave q_sw,i = a_ext,i '
        '(E_col,i + G_diff,i) to nonlinear gray-body Stefan–Boltzmann longwave exchange (ε = 0.92, σ = '
        '5.670374419 × 10⁻⁸ W/[m²·K⁴], sky longwave radiosity J_sky = ε_sky σ T_air⁴ with T_air in Kelvin, and '
        'strip irradiation G_lw,i = F_{i→S} J_sky + ∑_j F_{i→j} J_lw,j). Rather than linearizing T⁴ around air '
        'temperature—which misstates hot asphalt emission by tens of watts per square meter—our solver iterates '
        'coupled Picard–Newton steps on q_sw,i + ε(G_lw,i − σ T_i⁴) − h_c(T_i − T_air) − u_sub,i(T_i − T_core) = 0 '
        'alongside J_lw,i = ε σ T_i⁴ + (1 − ε) G_lw,i to 10⁻¹² K residual. Under assumed hot-dry daytime '
        'conditions (T_air = 34.0 °C, ε_sky,day = 0.78, h_c = 10.5 W/[m²·K], deep thermal-mass core T_core = '
        '27.0 °C, heavy masonry wall/floor conductance u_sub = 5.5/6.5 W/[m²·K] vs. insulated curtain-wall/asphalt '
        'wall/floor u_sub = 1.8/3.8 W/[m²·K]), we evaluate pedestrian Mean Radiant Temperature T_mrt = (S_rad / '
        '[ε_p σ])^(1/4) from absorbed radiant flux density S_rad = α_p(E_col,p + G_sw,p) + ε_p G_lw,p: an explicit '
        'mixed 3D/2D canyon model pairing the 3D capped vertical-cylinder beam projection factor f_p[β_⊥] = '
        '[2 r_p h_p cos β_⊥ + π r_p² sin β_⊥] / [2π r_p h_p + π r_p²] (height h_p = 1.70 m, radius r_p = 0.14 m, '
        'point-ray visibility at z_p = 1.10 m, clothing shortwave absorptance α_p = 0.62, longwave emissivity '
        'ε_p = 0.97) with 2D cross-section planar subtended-angle view weights w_i = Δθ_i / (2π) for G_sw,p = '
        'w_sky I_d + ∑_i w_i J_sw,i and G_lw,p = w_sky J_sky + ∑_i w_i J_lw,i across 8 walkway stations over '
        '[0.35 W, 0.65 W]. At default W = 8.0 m and β_⊥ = 60°, the shaded courtyard keeps stone pavers at '
        '39.93 °C, canyon albedo at α_eff = 0.169, and walkway T_mrt at 47.51 °C ≤ 50.00 °C. Swapping in specular '
        'glass and dark asphalt at the same 8.0 m width folds upper-wall sunlight onto the shaded walkway and '
        'heats asphalt to 51.47 °C (α_eff = 0.046), pushing T_mrt to 50.81 °C (+3.30 °C)—and at β_⊥ = 45° (100% '
        'geometric floor shade), mirror down-bounce adds +6.81 °C (48.73 vs. 41.91 °C). Widening to a W = 20.0 m '
        'glass avenue (34.6% shade) drives asphalt to 60.26 °C and walkway T_mrt to 64.82 °C (+17.31 °C above the '
        '8.0 m courtyard). At night (q_sw = 0, assumed T_air,night = 23.0 °C, stored core T_core,night = 29.5 °C, '
        'ε_sky,night = 0.72, h_c,night = 5.5 W/[m²·K]), net floor radiative purge q_floor,night = (1/W) '
        '∑_{i ∈ floor} L_i ε(σ T_i⁴ − G_lw,i) reaches 34.78 W/m² ≥ 30.00 W/m² at W = 8.0 m (cooling pavers to '
        '23.62 °C), whereas squeezing to W = 4.0 m (ψ_sky = 0.1623) collapses floor purge to 19.02 W/m² < '
        '30.00 W/m² and traps pavers at 24.94 °C.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Mirror Down-Bounce Inside 100% Geometric Shadow at W = 8.0 m, β_⊥ = 45°): Start at '
            'default W = 8.0 m, β_⊥ = 60° (86.6% floor shade, courtyard T_mrt = 47.51 °C vs. glass 50.81 °C, '
            'night purge 34.78 W/m²). Lower Cross-Canyon Solar Altitude to β_⊥ = 45°: floor shade reaches 100.0% '
            'and courtyard T_mrt drops to 41.91 °C (floor 35.18 °C, α_eff = 0.202), yet the specular glass canyon '
            'reads 48.73 °C (+6.81 °C Mirror Bounce, asphalt 42.76 °C) because 42% specular reflection folds the '
            '45° beam downward onto the shaded walkway.'
        ),
        (
            'Experiment 2 (Crossing the Daytime Shade Ceiling onto a W = 20.0 m Wide Avenue at β_⊥ = 60°): Return '
            'β_⊥ to 60° and widen Street Canyon Width to W = 10.0 m (69.3% shade, courtyard T_mrt = 49.96 °C ≤ '
            '50.00 °C), then nudge one step wider to W = 10.5 m (66.0% shade, 50.28 °C > 50.00 °C, triggering '
            'DAYTIME RADIANT OVERHEAT). Continue out to W = 20.0 m (H/W = 0.60, 34.6% shade, ψ_sky = 0.5662): '
            'the wide glass avenue bakes dark asphalt to 60.26 °C and lifts walkway T_mrt to 64.82 °C (+17.31 °C '
            'above the 8.0 m courtyard), while unshaded bright stone reaches 69.20 °C (−4.38 °C Unshaded Albedo '
            'difference from upward shortwave scatter).'
        ),
        (
            'Experiment 3 (Nocturnal Sky-View Trap in Narrow Model Alleys W ≤ 6.5 m): Keep β_⊥ = 60° and narrow '
            'Street Canyon Width from W = 8.0 m down to W = 7.0 m (H/W = 1.71, ψ_sky = 0.2703, night purge '
            '31.34 W/m² ≥ 30.00), then step to W = 6.5 m (ψ_sky = 0.2534, 29.50 W/m² < 30.00, triggering '
            'NOCTURNAL SKY-TRAP DEFICIT) and W = 4.0 m (H/W = 3.00, ψ_sky = 0.1623): daytime T_mrt cools to '
            '37.27 °C, yet opposing walls trap longwave radiation so night floor purge falls to 19.02 W/m².'
        ),
    ],
    'act4_title': 'Act IV — Dual Ray-Quadrature Verification and Open Urban Microclimate Realities',
    'act4_human_ai': (
        'Every view factor, power balance, and temperature readout on this page is cross-checked offline using '
        'only the Python 3.10+ standard library across two independent codebases. Method A '
        '(skills/architecture/a18/verify_a18_courtyard_canyon.py) solves the 36-strip Hottel crossed-string '
        'enclosure, verifies reciprocity and 2π pedestrian angular closure to 10⁻¹³, closes shortwave power '
        'W(I_b sin β_⊥ + I_d) within 10⁻¹⁰ W/m, checks 36-strip against 288-strip mesh convergence within '
        '0.020 °C, and deterministically rejects three planted defects: omitted specular down-bounce, flat-roof '
        'nocturnal sky view, and unclosed diffuse albedo. Method B '
        '(skills/architecture/a18/check_a18_independent_ray_radiosity.py) discards all Hottel strings, matrix '
        'inversions, and atan2 formulas—integrating cosine emission by 180-angle polar ray quadrature, tracing '
        '1,600 discrete solar rays bounce-by-bounce, iterating Neumann diffuse scatter, and sampling pedestrian '
        'flux with 360 polar rays—matching Method A to 0.00023 on ψ_sky, 0.039 °C on courtyard T_mrt, 0.009 °C on '
        'glass T_mrt, and 0.009 W/m² unrounded (34.79 vs. 34.78 W/m²) on nocturnal floor purge.'
    ),
    'act4_deepening': (
        'This Tier T2 model remains strictly an educational 2D radiative idealization falsified wherever full 3D '
        'urban meteorology and human thermoregulation govern. First, street orientation relative to the full '
        'diurnal solar azimuth arc shifts morning and late-afternoon sun exposure dramatically across north-south '
        'versus east-west canyons (topic context: Ali-Toudert and Mayer 2006, DOI 10.1016/j.buildenv.2005.01.013). '
        'Second, we prescribe fixed convective coefficients h_c and steady core temperatures T_core rather than '
        'solving coupled 3D turbulent canyon vortex recirculation, thermal buoyancy plumes, and multi-day Fourier '
        'heat-conduction phase lag inside thick masonry walls. Third, real courtyards and hot-weather building '
        'envelopes interact with broader microclimate exchanges beyond dry 2D surfaces (review topic context: '
        'Zhou, Antonini, and Gaspari 2025, DOI 10.3390/en18205433); in real streets, tree canopies and water '
        'evaporation add latent cooling and overhead shade without sealing off breezes, while split-system '
        'air-conditioning condensers reject sensible waste heat directly into glass canyons. Finally, human heat '
        'strain depends on wind speed, vapor pressure, metabolic rate, and sweat evaporation alongside T_mrt. '
        'None of this folio\'s assumed values may be used on a real building, street, or structure, or as clinical '
        'heat-safety advice.'
    ),
    'cf_bridge': '',
    'sources': [
        (
            'Oke, T. R. (1981). Canyon geometry and the nocturnal urban heat island: Comparison of scale model '
            'and field observations. Journal of Climatology, 1(3), 237–254. DOI: 10.1002/joc.3370010304.'
        ),
        (
            'Harman, I. N., Best, M. J., & Belcher, S. E. (2004). Radiative Exchange in an Urban Street Canyon. '
            'Boundary-Layer Meteorology, 110(2), 301–316. DOI: 10.1023/a:1026029822517.'
        ),
        (
            'Ali-Toudert, F., & Mayer, H. (2006). Numerical study on the effects of aspect ratio and orientation '
            'of an urban street canyon on outdoor thermal comfort in hot and dry climate. Building and '
            'Environment, 41(2), 94–108. DOI: 10.1016/j.buildenv.2005.01.013.'
        ),
        (
            'Salvati, A., Kolokotroni, M., & Kotopouleas, A. (2022). Impact of reflective materials on urban '
            'canyon albedo, outdoor and indoor microclimates. Building and Environment, 207, 108459. '
            'DOI: 10.1016/j.buildenv.2021.108459.'
        ),
        (
            'Domínguez-Torres, C.-A., & Domínguez-Delgado, A. (2024). Impact of radiative cooling on the energy '
            'performance of courtyards in Mediterranean climate. Building Simulation, 17(12), 2131–2156. '
            'DOI: 10.1007/s12273-024-1153-2.'
        ),
        (
            'Zhou, K., Antonini, E., & Gaspari, J. (2025). Impact of Courtyard Microclimate on Building Thermal '
            'Performance Under Hot Weather Conditions: A Review. Energies, 18(20), 5433. '
            'DOI: 10.3390/en18205433.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of '
            'citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science '
            'Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="2D street canyon radiative '
        'cross-section with cast shadow and specular down-bounce ray beside courtyard T_mrt, glass T_mrt, and '
        'nocturnal sky-purge bars">\n'
        '            <line x1="36" y1="167" x2="356" y2="167" stroke="currentColor" stroke-opacity="0.30"/>\n'
        '            <text x="42" y="21" font-size="10.2" font-weight="600" fill="currentColor">2D Canyon Cross-Section, Shade &amp; Mirror Bounce</text>\n'
        '            <text x="42" y="36" font-size="8.2" fill="currentColor" fill-opacity="0.78">H = 12.0 m fixed walls · 36-strip Hottel enclosure · central walkway z_p = 1.10 m</text>\n'
        '            <polygon id="tp-a18-shadow" points="162.4,66 220.6,166.8 162.4,166.8" fill="var(--tp-prussian)" fill-opacity="0.20"/>\n'
        '            <rect id="tp-a18-wall-l" x="136.4" y="66" width="26" height="100.8" rx="1.5" fill="var(--tp-verdigris)" fill-opacity="0.26" stroke="var(--tp-verdigris)" stroke-width="1.6"/>\n'
        '            <rect id="tp-a18-wall-r" x="229.6" y="66" width="26" height="100.8" rx="1.5" fill="var(--tp-sienna)" fill-opacity="0.28" stroke="var(--tp-sienna)" stroke-width="1.6"/>\n'
        '            <line id="tp-a18-floor" x1="162.4" y1="166.8" x2="229.6" y2="166.8" stroke="currentColor" stroke-width="3.0"/>\n'
        '            <line id="tp-a18-bounce-ray" x1="229.6" y1="116.4" x2="200.5" y2="166.8" stroke="var(--tp-minium)" stroke-width="1.8" stroke-dasharray="4,3"/>\n'
        '            <circle cx="196" cy="157" r="3.6" fill="var(--tp-verdigris)"/>\n'
        '            <text id="tp-a18-canyon-lbl" x="196" y="186" text-anchor="middle" font-size="8.5" fill="currentColor">W = 8.0 m (H/W = 1.50) · β_⊥ = 60° · Shade 86.6%</text>\n'
        '            <line x1="372" y1="24" x2="372" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="386" y="21" font-size="10.2" font-weight="600" fill="currentColor">Daytime T_mrt &amp; Night Purge (Model)</text>\n'
        '            <text x="386" y="36" font-size="8.0" fill="currentColor" fill-opacity="0.76">Bounds: Day T_mrt ≤ 50.00 °C · Night q_floor ≥ 30.00 W/m²</text>\n'
        '            <line x1="392" y1="101" x2="530" y2="101" stroke="var(--tp-minium)" stroke-width="1.2" stroke-dasharray="4,3"/>\n'
        '            <line x1="548" y1="128" x2="608" y2="128" stroke="var(--tp-minium)" stroke-width="1.2" stroke-dasharray="4,3"/>\n'
        '            <rect id="tp-a18-court-bar" x="398" y="105" width="48" height="71" rx="2" fill="var(--tp-verdigris)" fill-opacity="0.30" stroke="var(--tp-verdigris)" stroke-width="1.6"/>\n'
        '            <rect id="tp-a18-glass-bar" x="476" y="100" width="48" height="76" rx="2" fill="var(--tp-sienna)" fill-opacity="0.30" stroke="var(--tp-sienna)" stroke-width="1.6"/>\n'
        '            <rect id="tp-a18-night-bar" x="554" y="121" width="48" height="55" rx="2" fill="var(--tp-prussian)" fill-opacity="0.28" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <text id="tp-a18-court-lbl" x="422" y="98" text-anchor="middle" font-size="8.4" fill="var(--tp-verdigris)">47.51 °C</text>\n'
        '            <text id="tp-a18-glass-lbl" x="500" y="93" text-anchor="middle" font-size="8.4" fill="var(--tp-sienna)">50.81 °C</text>\n'
        '            <text id="tp-a18-night-lbl" x="578" y="114" text-anchor="middle" font-size="8.4" fill="var(--tp-prussian)">34.78 W/m²</text>\n'
        '            <text x="422" y="190" text-anchor="middle" font-size="8.1" fill="currentColor">Courtyard</text>\n'
        '            <text x="500" y="190" text-anchor="middle" font-size="8.1" fill="currentColor">Glass+Asph</text>\n'
        '            <text x="578" y="190" text-anchor="middle" font-size="8.1" fill="currentColor">Night Purge</text>\n'
        '            <text id="tp-a18-status-lbl" x="42" y="208" font-size="9.0" fill="var(--tp-verdigris)">Within Day Shade (≤ 50.00 °C) &amp; Night Purge (≥ 30.00 W/m²) · Model Only (Not a Design Method)</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Lime-washed street canyon with a shaded stone arcade, olive pot, and afternoon sun on the upper right wall.'
    ),
    'caption': (
        'Conceptual Vision Plate A.18-V (Imagining What It Would Look Like) · AI-generated illustration of a '
        'lime-washed masonry street canyon with a shaded limestone arcade, honed travertine pavers, and high '
        'afternoon sun striking only the upper right wall: a loose architectural picture of aspect-ratio shading '
        'and diffuse wall bounce. It is not a real street, microclimate survey, or design specification.'
    ),
}

DISPATCH = {
    'kicker': 'URBAN RADIATIVE CANYON DISPATCH · OKE 1981 · HARMAN ET AL. 2004 · ALI-TOUDERT & MAYER 2006',
    'headline': 'Matte Courtyard Proportions Shade Afternoon Walkers Without Sealing Off the Cool Night Sky',
    'body': (
        'On Folio A.18\'s idealized H = 12.0 m 36-strip street canyon at W = 8.0 m (H/W = 1.50, ψ_sky = 0.3028) '
        'and β_⊥ = 60°, matte lime-washed walls keep walkway T_mrt at 47.51 °C (vs. 50.81 °C for same-width '
        'specular glass + asphalt and 64.82 °C on a 20.0 m glass avenue) while preserving 34.78 W/m² nocturnal '
        'floor purge (vs. 19.02 W/m² in a 4.0 m slot). An explanation of a simplified model, not a design method.'
    ),
}

META_3D = (
    'Street-Canyon Pedestrian T_mrt & Nocturnal Sky-View Purge Surface',
    'X: Street Canyon Width W (m) · Z: Cross-Canyon Solar Altitude β_⊥ (°) · Y: Walkway T_mrt (°C)',
)

ES_TRANSLATION = {
    'title_es': (
        'Calles de patio encaladas frente a avenidas de cristal especular: radiosidad de cuerdas cruzadas de '
        'Hottel, rebote espejo hacia abajo y purga radiativa nocturna'
    ),
    'subtitle_es': (
        'Continuación de A.03, A.07, A.08 y A.12 con una explicación de cómo la proporción H/W y los muros mates '
        'encalados equilibran la sombra diurna del peatón con el escape infrarrojo nocturno, cotejada con dos '
        'solucionadores independientes mientras el viento 3D y la humedad siguen abiertos.'
    ),
    'why_es': (
        'Al pasar al mediodía de una avenida ancha de cristal y asfalto a una calle sombreada con muros de cal '
        'sientes al instante menos calor radiante en la piel, pero si el callejón se vuelve demasiado angosto '
        'los muros tibios atrapan el infrarrojo toda la noche.'
    ),
    'bridge_es': (
        'Continúa A.03, A.07, A.08 y A.12: una explicación de un modelo radiativo 2D idealizado, no es un método '
        'de diseño urbano ni arquitectónico.'
    ),
    'plain_es': (
        'En palabras sencillas, piensa en una calle como un cuarto sin techo cuyo cielo raso es la bóveda celeste. '
        'En una tarde calurosa, una abertura demasiado ancha deja que el sol directo inunde el piso y golpee a '
        'quien camina por el centro. Las fachadas de vidrio reflejante actúan como espejos verticales: el sol que '
        'pega en los pisos altos rebota hacia abajo directo sobre zonas que parecían estar en sombra. Los muros '
        'mates altos bloquean el sol del mediodía y dispersan luz suave hacia arriba, mientras una franja '
        'moderada de cielo deja que el pavimento libere calor al anochecer. Si acercas demasiado ambos muros, '
        'cada pared mira casi por completo a su vecina tibia durante la noche en vez del cielo frío, reteniendo '
        'el calor hasta la mañana siguiente. Esta página explica un modelo educativo simplificado, no es un '
        'método de diseño, y ninguno de sus números debe usarse en una estructura real ni como orientación clínica '
        'o de seguridad ante el calor.'
    ),
    'deep_es': (
        'Los seis referentes bibliográficos—Oke (1981, DOI 10.1002/joc.3370010304), Harman, Best y Belcher '
        '(2004, DOI 10.1023/a:1026029822517), Ali-Toudert y Mayer (2006, DOI 10.1016/j.buildenv.2005.01.013), '
        'Salvati, Kolokotroni y Kotopouleas (2022, DOI 10.1016/j.buildenv.2021.108459), Domínguez-Torres y '
        'Domínguez-Delgado (2024, DOI 10.1007/s12273-024-1153-2) y Zhou, Antonini y Gaspari (2025, DOI '
        '10.3390/en18205433), los cuales se citan aquí estrictamente por su tema bibliográfico tras consultar sus '
        'registros de índice y conteos de Scite sin retracciones el 2026-12-20 (anotando que Oke 1981 y '
        'Ali-Toudert y Mayer 2006 registran cada uno 1 cita contrastante en Scite)—delimitan nuestro alcance. '
        'En el cañón 2D idealizado propio de este folio (H = 12.0 m, 36 franjas de contorno con factores de vista '
        'exactos de Hottel), al ancho base W = 8.0 m (H/W = 1.50, ψ_sky = 0.3028) y altura solar transversal '
        'β_⊥ = 60° (I_b = 880.0 W/m², I_d = 110.0 W/m², T_air = 34.0 °C), la sombra cubre 86.6% del piso y '
        'mantiene la temperatura radiante media del peatón en T_mrt = 47.51 °C ≤ 50.00 °C (piso de piedra a '
        '39.93 °C, albedo efectivo α_eff = 0.169; cotejado a 0.039 °C mediante cuadratura polar de rayos sin '
        'fórmulas de Hottel). Sustituir por cristal especular (ρ_spec = 0.42) y asfalto oscuro (a_ext = 0.92) '
        'pliega el haz hacia abajo hasta T_mrt = 50.81 °C (+3.30 °C a 60°, +6.81 °C a 45° con 100% de sombra '
        'geométrica) y 64.82 °C en una avenida de 20.0 m (asfalto a 60.26 °C). De noche (T_air,night = 23.0 °C, '
        'núcleo térmico a 29.5 °C), el piso de 8.0 m purga 34.78 W/m² ≥ 30.00 W/m², mientras un callejón de '
        '4.0 m (ψ_sky = 0.1623) cae a 19.02 W/m². Esta página es una explicación, no es un método de diseño, y '
        'ninguno de sus números debe usarse en una estructura real ni como orientación clínica o de seguridad ante '
        'el calor.'
    ),
    'act1_dropcap_es': (
        'Sal de una avenida ancha forrada de cristal hacia una calle de patio encalada en una tarde despejada de '
        'verano y tu piel siente alivio en dos pasos, incluso cuando un termómetro a la sombra del viento casi no '
        'cambia. La temperatura del aire cuenta menos de la mitad de la historia térmica al aire libre. Tu piel y '
        'tu ropa intercambian cientos de watts por metro cuadrado con todas las superficies vecinas: el sol '
        'directo, la piedra o el asfalto bajo tus pies, las fachadas opuestas y la bóveda fría del cielo. Las '
        'avenidas anchas de vidrio exponen al peatón al sol directo mientras los muros cortina reflejantes '
        'rebotan rayos de los pisos altos hacia el pavimento oscuro. Sin embargo, si estrechas la calle hasta '
        'volverla una hendidura profunda, los muros opuestos tapan el cielo nocturno e impiden que el calor '
        'acumulado escape tras la puesta del sol. Esta página es la explicación de un modelo simplificado, no es '
        'un método de diseño, y ninguno de sus números debe usarse en una estructura real ni como orientación '
        'clínica o de seguridad ante el calor.'
    ),
    'act1_body_es': (
        'La literatura de microclima urbano y física de edificaciones estudia el intercambio radiativo en cañones '
        'urbanos y patios a través de seis líneas cuyo linaje bibliográfico delimita nuestro alcance. Timothy R. '
        'Oke (1981, Journal of Climatology, DOI 10.1002/joc.3370010304; índice Scite verificado el 2026-12-20: '
        '1,347 publicaciones citantes, con 27 declaraciones de apoyo, 685 menciones y 1 contrastante entre 830 '
        'citas clasificadas [observado: clasificación ML de Scite, accedido el 2026-12-20]) analizó la geometría '
        'del cañón y la isla de calor nocturna; Ian N. Harman, Martin J. Best y Stephen E. Belcher (2004, '
        'Boundary-Layer Meteorology, DOI 10.1023/a:1026029822517; 145 publicaciones citantes, 1 de apoyo, 138 '
        'menciones, 0 contrastantes) estudiaron el intercambio radiativo en un cañón urbano; Fazia Ali-Toudert y '
        'Helmut Mayer (2006, Building and Environment, DOI 10.1016/j.buildenv.2005.01.013; 1,128 publicaciones '
        'citantes, 41 de apoyo, 474 menciones, 1 contrastante) evaluaron la relación de aspecto, la orientación y '
        'el confort térmico exterior en clima cálido y seco; Agnese Salvati, Maria Kolokotroni y Alkis Kotopouleas '
        '(2022, Building and Environment, DOI 10.1016/j.buildenv.2021.108459; 168 publicaciones citantes, 8 de '
        'apoyo, 55 menciones, 0 contrastantes) estudiaron materiales reflejantes, el albedo del cañón y el '
        'microclima urbano; Carlos-Antonio Domínguez-Torres y Amalio Domínguez-Delgado (2024, Building Simulation, '
        'DOI 10.1007/s12273-024-1153-2; 10 publicaciones citantes, 0 de apoyo, 5 menciones, 0 contrastantes) '
        'estudiaron el impacto del enfriamiento radiativo en el desempeño energético de patios en clima '
        'mediterráneo; y Kai Zhou, Ernesto Antonini y Jacopo Gaspari (2025, Energies, DOI 10.3390/en18205433; '
        '13 publicaciones citantes, 0 de apoyo, 2 menciones, 0 contrastantes) revisaron el microclima de patios y '
        'el desempeño térmico de edificios bajo clima cálido. Como esta corrida consultó registros bibliográficos '
        'y conteos de Scite sin leer textos completos bajo suscripción—dejando constancia expresa de la cita '
        'contrastante en Oke (1981) y en Ali-Toudert y Mayer (2006)—estas seis obras se citan solo por su tema; '
        'las ecuaciones, solucionadores de 36 franjas y umbrales del modelo son propios de este folio.'
    ),
    'act1_stakes_es': (
        'Tres simplificaciones silenciosas distorsionan los cálculos rápidos de calor urbano cuando se omite la '
        'reflexión solar dirigida o la purga infrarroja nocturna. Primero, promediar un muro de doce metros en '
        'un solo bloque oculta la estratificación vertical: el sol que ilumina solo los tres metros superiores '
        'de una pared mate ve casi la mitad del cielo abierto y escapa con mucha más facilidad que la luz en la '
        'base. Segundo, tratar un muro cortina de vidrio reflejante como pintura blanca mate ignora el plegado '
        'especular hacia abajo, que desvía haces solares colimados directo hacia peatones situados dentro de la '
        'sombra geométrica. Tercero, evaluar una calle únicamente al mediodía premia callejones arbitrariamente '
        'angostos y pasa por alto la trampa infrarroja nocturna que impide enfriar la mampostería tras el ocaso.'
    ),
    'pullquote_es': (
        '"La sombra protege al caminante de la tarde solo cuando los muros opuestos no doblan el sol hacia abajo '
        'como espejos y cuando queda suficiente cielo nocturno para que la piedra exhale".'
    ),
    'act2_analogy_es': (
        'Apunta una linterna con una inclinación vespertina pronunciada hacia el interior de una caja de zapatos '
        'abierta arriba, forrada primero con cartulina blanca mate de gis y luego con espejos planos sobre fieltro '
        'negro. En la pared mate de gis, la franja iluminada cerca del borde superior dispersa luz suave en todas '
        'direcciones: casi la mitad de ese brillo escapa directo por la boca superior de la caja y deja el fondo '
        'sombreado fresco. Si cambias esa pared por un espejo vertical, el haz obedece la reflexión especular y se '
        'dobla hacia abajo cruzando la caja hasta golpear el fieltro negro justo dentro de la sombra proyectada '
        'por el borde opuesto. Ahora apaga la linterna y coloca una bolsa de hielo sobre la abertura para '
        'representar el cielo nocturno: una caja de ancho moderado ve bien la bolsa fría y pierde calor, mientras '
        'una ranura estrecha casi solo ve sus propias paredes tibias. Donde termina esta analogía: un cañón urbano '
        'acopla treinta y seis franjas radiativas con emisión térmica de cuarta potencia, convección de aire, masa '
        'térmica profunda, transmisión por ventanas y la proyección cilíndrica de una persona de pie.'
    ),
    'act2_plain_primer_es': (
        'Mueve juntos ambos deslizadores en la mesa interactiva. Primero aparece el Ancho de Calle, que recorre '
        'desde un callejón de cuatro metros hasta una avenida de veinticuatro metros entre fachadas fijas de doce '
        'metros. Le sigue la Altura Solar Transversal, que barre el ángulo proyectado del sol desde veinticinco '
        'grados a media tarde hasta ochenta grados cerca del cenit. La primera lectura muestra la proporción entre '
        'altura y ancho, el porcentaje de sombra geométrica en el piso y la fracción de cielo visible desde el '
        'pavimento. La segunda lectura reporta la temperatura radiante sobre la franja peatonal y la reflectancia '
        'efectiva del patio encalado, mientras la tercera compara la fachada de cristal especular con asfalto '
        'oscuro y la cuarta revisa la purga infrarroja nocturna del pavimento frente al encierro de cielo.'
    ),
    'act2_intuition_es': (
        'Pasa de la caja con espejos a la geometría exacta de cavidades bidimensionales sobre la sección '
        '[0, W] × [0, H] con altura fija H = 12.0 m. Dividimos el muro izquierdo (x = 0), el piso (z = 0) y el '
        'muro derecho (x = W) en M = 12 franjas uniformes cada uno (N = 36 franjas en total) ordenadas en sentido '
        'antihorario y cerradas en z = H por la abertura celeste S de ancho W. Como el rectángulo es convexo, '
        'ninguna franja oculta a otra y el teorema de cuerdas cruzadas de Hottel entrega el factor de vista exacto '
        'F_{i→j} = (|p_1 − q_1| + |p_2 − q_2| − |p_2 − q_1| − |p_1 − q_2|) / (2 L_i), cumpliendo reciprocidad '
        'L_i F_{i→j} = L_j F_{j→i} y cierre ∑_{j=1}^{36} F_{i→j} + F_{i→S} = 1 con precisión de 10⁻¹⁵. Al integrar '
        'sobre todo el piso [0, W] se obtiene ψ_sky = √(1 + [H/W]²) − H/W, igual a 0.3028 en W = 8.0 m (H/W = '
        '1.50), 0.1623 en W = 4.0 m (H/W = 3.00) y 0.5662 en W = 20.0 m (H/W = 0.60). Con irradiancia directa '
        'I_b = 880.0 W/m² mantenida constante normal al rayo proyectado transversal a altura β_⊥ e irradiancia '
        'difusa celeste I_d = 110.0 W/m² (constantes asumidas del modelo, no registros meteorológicos), la cornisa '
        'izquierda (0, H) proyecta su borde de sombra hasta x_sh = H cot β_⊥ (6.928 m a β_⊥ = 60°, sombreando '
        '86.6% del piso de 8.0 m) y hasta z_sh = max(0, H − W tan β_⊥) en el muro derecho. Cada superficie cumple '
        'cierre óptico ρ_spec + ρ_diff + a_ext + τ_win = 1: el patio encalado usa muros mates (ρ_diff = 0.50, '
        'a_ext = 0.50) y piedra clara (ρ_diff = 0.28, a_ext = 0.72), mientras el comparador vítreo usa cristal de '
        'control solar (ρ_spec = 0.42, ρ_diff = 0.06, a_ext = 0.30, τ_win = 0.22) y asfalto oscuro (ρ_diff = '
        '0.08, a_ext = 0.92). Trazar cada rebote especular bajando Δz = W tan β_⊥ por cruce para formar E_col y '
        'resolver la matriz difusa de 36 × 36 (I − ρ_hem F) J_sw = ρ_diff E_col + ρ_hem I_d F_sky—con reflectancia '
        'hemisférica ρ_hem = ρ_diff + ρ_spec para la luz difusa—conserva la potencia solar entrante W(I_b sin β_⊥ '
        '+ I_d) = P_abs + P_trans + P_esc con error menor a 10⁻¹⁰ W/m.'
    ),
    'act2_deepening_es': (
        'La carga radiante sobre el peatón y la purga nocturna surgen al acoplar la absorción de onda corta '
        'q_sw,i = a_ext,i (E_col,i + G_diff,i) con el intercambio infrarrojo gris no lineal de Stefan–Boltzmann '
        '(ε = 0.92, σ = 5.670374419 × 10⁻⁸ W/[m²·K⁴], radiosidad celeste J_sky = ε_sky σ T_air⁴ con T_air en '
        'Kelvin, e irradiación G_lw,i = F_{i→S} J_sky + ∑_j F_{i→j} J_lw,j). En lugar de linealizar T⁴ alrededor '
        'del aire, iteramos pasos acoplados de Picard–Newton sobre q_sw,i + ε(G_lw,i − σ T_i⁴) − h_c(T_i − T_air) '
        '− u_sub,i(T_i − T_core) = 0 junto con J_lw,i = ε σ T_i⁴ + (1 − ε) G_lw,i hasta un residuo de 10⁻¹² K. '
        'Bajo condiciones diurnas cálidas y secas asumidas (T_air = 34.0 °C, ε_sky,day = 0.78, h_c = 10.5 '
        'W/[m²·K], núcleo térmico T_core = 27.0 °C, conductancia muro/piso de mampostería u_sub = 5.5/6.5 '
        'W/[m²·K] frente a muro/piso de cristal/asfalto u_sub = 1.8/3.8 W/[m²·K]), evaluamos T_mrt = (S_rad / '
        '[ε_p σ])^(1/4) a partir de S_rad = α_p(E_col,p + G_sw,p) + ε_p G_lw,p: una formulación mixta 3D/2D '
        'explícita que combina el factor de proyección de haz de un cilindro vertical 3D con tapa f_p[β_⊥] = '
        '[2 r_p h_p cos β_⊥ + π r_p² sin β_⊥] / [2π r_p h_p + π r_p²] (altura h_p = 1.70 m, radio r_p = 0.14 m, '
        'visibilidad puntual en z_p = 1.10 m, absortancia de ropa α_p = 0.62, emisividad infrarroja ε_p = 0.97) '
        'con pesos angulares planos 2D w_i = Δθ_i / (2π) para G_sw,p = w_sky I_d + ∑_i w_i J_sw,i y G_lw,p = '
        'w_sky J_sky + ∑_i w_i J_lw,i en 8 puntos del andador [0.35 W, 0.65 W]. En W = 8.0 m y β_⊥ = 60°, el patio '
        'sombreado mantiene la piedra en 39.93 °C, α_eff = 0.169 y T_mrt = 47.51 °C ≤ 50.00 °C. Con cristal '
        'especular y asfalto al mismo ancho de 8.0 m, el rebote hacia abajo calienta el asfalto a 51.47 °C (α_eff '
        '= 0.046) y sube T_mrt a 50.81 °C (+3.30 °C)—y a β_⊥ = 45° (100% de sombra geométrica en piso) añade '
        '+6.81 °C (48.73 frente a 41.91 °C). Al abrir a una avenida de cristal de W = 20.0 m (34.6% de sombra), '
        'el asfalto sube a 60.26 °C y T_mrt alcanza 64.82 °C (+17.31 °C sobre el patio de 8.0 m). De noche '
        '(q_sw = 0, T_air,night = 23.0 °C, T_core,night = 29.5 °C, ε_sky,night = 0.72, h_c,night = 5.5 W/[m²·K]), '
        'la purga radiativa neta del piso q_floor,night = (1/W) ∑_{i ∈ piso} L_i ε(σ T_i⁴ − G_lw,i) alcanza '
        '34.78 W/m² ≥ 30.00 W/m² en 8.0 m (piedra a 23.62 °C), mientras estrechar a W = 4.0 m (ψ_sky = 0.1623) '
        'desploma la purga a 19.02 W/m² < 30.00 W/m² y retiene el piso en 24.94 °C.'
    ),
    'act4_human_ai_es': (
        'Cada factor de vista, balance de potencia y lectura térmica de esta página se verifica fuera de línea '
        'usando únicamente la biblioteca estándar de Python 3.10+ mediante dos códigos independientes. El Método A '
        '(skills/architecture/a18/verify_a18_courtyard_canyon.py) resuelve la cavidad de 36 franjas con cuerdas '
        'cruzadas de Hottel, comprueba reciprocidad y cierre angular 2π del peatón a 10⁻¹³, cierra la potencia '
        'solar W(I_b sin β_⊥ + I_d) a menos de 10⁻¹⁰ W/m, confirma convergencia frente a 288 franjas en 0.020 °C '
        'y rechaza tres defectos implantados: omisión del rebote especular hacia abajo, cielo nocturno plano sin '
        'encierro y albedo difuso sin cierre energético. El Método B '
        '(skills/architecture/a18/check_a18_independent_ray_radiosity.py) prescinde de cuerdas de Hottel, '
        'eliminación gaussiana y fórmulas atan2—integrando emisión cosenoidal con 180 ángulos polares por '
        'subpanel, trazando 1,600 rayos solares rebote por rebote, iterando dispersión de Neumann y muestreando '
        'al peatón con 360 rayos polares—coincidiendo con el Método A en 0.00023 para ψ_sky, 0.039 °C en T_mrt '
        'de patio, 0.009 °C en T_mrt de cristal y 0.009 W/m² sin redondear (34.79 frente a 34.78 W/m²) en purga '
        'nocturna.'
    ),
    'act4_deepening_es': (
        'Este modelo de Nivel T2 es estrictamente una idealización radiativa 2D educativa que queda rebasada '
        'donde gobiernan la meteorología urbana 3D y la termorregulación fisiológica completa. Primero, la '
        'orientación del eje vial respecto al recorrido azimutal diario del sol cambia la exposición matutina y '
        'vespertina entre calles norte-sur y este-oeste (contexto del tema: Ali-Toudert y Mayer 2006, DOI '
        '10.1016/j.buildenv.2005.01.013). Segundo, fijamos coeficientes convectivos h_c y temperaturas de núcleo '
        'T_core estacionarias en lugar de resolver vórtices turbulentos 3D, plumas de flotabilidad y el desfase '
        'transitorio de conducción de Fourier en muros gruesos durante varios días. Tercero, los patios reales y '
        'el desempeño térmico de edificios en clima cálido involucran acoplamientos microclimáticos más amplios '
        'que una sección seca 2D (contexto temático de revisión: Zhou, Antonini y Gaspari 2025, DOI '
        '10.3390/en18205433); en calles reales, las copas de árboles y la evaporación de agua aportan sombra y '
        'calor latente sin bloquear la brisa, mientras los condensadores de aire acondicionado inyectan calor '
        'sensible directo al cañón. Por último, el estrés térmico humano depende también del viento, la humedad, '
        'el metabolismo y el sudor. Ninguno de los valores asumidos en este folio debe usarse en una estructura '
        'real ni como orientación clínica o de seguridad ante el calor.'
    ),
    'disc_body_es': (
        'En el cañón idealizado de 36 franjas y H = 12.0 m del Folio A.18 con W = 8.0 m (H/W = 1.50, ψ_sky = '
        '0.3028) y β_⊥ = 60°, los muros mates encalados mantienen T_mrt peatonal en 47.51 °C (frente a 50.81 °C '
        'con cristal especular + asfalto al mismo ancho y 64.82 °C en una avenida de cristal de 20.0 m) y '
        'conservan 34.78 W/m² de purga nocturna (frente a 19.02 W/m² en un callejón de 4.0 m). Es una explicación '
        'de un modelo simplificado, no es un método de diseño ni orientación clínica ante el calor.'
    ),
    'steps_es': [
        (
            'Etapa 1 (Cavidad de cuerdas cruzadas de Hottel y visión de cielo en piso): Dividir el muro '
            'izquierdo, el piso y el muro derecho de un cañón 2D idealizado de H = 12.0 m en 12 franjas cada uno '
            '(36 franjas en total) entrega factores de vista exactos F_{i→j} = (|p_1−q_1| + |p_2−q_2| − '
            '|p_2−q_1| − |p_1−q_2|) / (2 L_i) con reciprocidad a 10⁻¹⁵ y cierre ∑_j F_{i→j} + F_{i→S} = 1 '
            '(linaje del tema: Harman, Best y Belcher 2004, DOI 10.1023/a:1026029822517; registro bibliográfico '
            'consultado). Con ancho base W = 8.0 m (H/W = 1.50) y altura solar transversal β_⊥ = 60°, el factor '
            'medio de visión de cielo del piso vale ψ_sky = √(1 + [H/W]²) − H/W = 0.3028 y la cornisa izquierda '
            'proyecta sombra hasta x_sh = H cot 60° = 6.928 m, cubriendo 86.6% del piso y 100% del andador '
            'central [0.35 W, 0.65 W].'
        ),
        (
            'Etapa 2 (Rebote espejo hacia abajo en muro cortina frente a dispersión mate en patio): Imponer el '
            'cierre óptico ρ_spec + ρ_diff + a_ext + τ_win = 1 en cada franja cierra la potencia solar entrante '
            'W(I_b sin β_⊥ + I_d) frente a absorción exterior, transmisión interior y escape al cielo con margen '
            'menor a 10⁻¹⁰ W/m (linaje del tema: Salvati, Kolokotroni y Kotopouleas 2022, DOI '
            '10.1016/j.buildenv.2021.108459; registro bibliográfico consultado). Los muros mates encalados '
            '(ρ_diff = 0.50, a_ext = 0.50) dispersan la luz alta de forma isótropa logrando un albedo efectivo '
            'α_eff = 0.169 en W = 8.0 m, β_⊥ = 60°. Al cambiarlos por fachadas especulares (ρ_spec = 0.42, '
            'ρ_diff = 0.06, a_ext = 0.30, τ_win = 0.22) y asfalto oscuro (ρ_diff = 0.08, a_ext = 0.92), el haz '
            'directo se dobla hacia abajo dentro de la sombra geométrica, reduciendo α_eff a 0.046 y elevando '
            'T_mrt peatonal en +3.30 °C a 60° y en +6.81 °C a β_⊥ = 45° (48.73 frente a 41.91 °C con 100% del '
            'piso en sombra).'
        ),
        (
            'Etapa 3 (Balance no lineal de Stefan–Boltzmann y sobrecalor en avenida ancha): Acoplar la onda corta '
            'absorbida q_sw,i con radiosidad infrarroja gris (ε = 0.92), convección diurna (h_c = 10.5 W/[m²·K] '
            'con T_air = 34.0 °C asumida) y conductancia hacia un núcleo térmico asumido de 27.0 °C fija las '
            'temperaturas superficiales y la T_mrt cilíndrica de pie en 8 puntos del andador (linaje del tema: '
            'Ali-Toudert y Mayer 2006, DOI 10.1016/j.buildenv.2005.01.013; Zhou, Antonini y Gaspari 2025, DOI '
            '10.3390/en18205433; registros bibliográficos consultados). En W = 8.0 m y β_⊥ = 60°, la piedra queda '
            'en 39.93 °C y T_mrt peatonal en 47.51 °C ≤ 50.00 °C (tope del modelo). Abrir a una avenida de '
            'cristal de W = 20.0 m (H/W = 0.60, 34.6% de sombra) calienta el asfalto a 60.26 °C y eleva T_mrt a '
            '64.82 °C (+17.31 °C sobre el patio de 8.0 m), mientras la piedra clara sin sombra a 20.0 m llega a '
            '69.20 °C por reflexión solar ascendente.'
        ),
        (
            'Etapa 4 (Purga nocturna al cielo frente a trampa infrarroja en callejón estrecho): Tras la puesta '
            'del sol (q_sw = 0, T_air,night = 23.0 °C asumida, núcleo térmico almacenado T_core,night = 29.5 °C, '
            'ε_sky,night = 0.72), el piso se enfría emitiendo infrarrojo por su cuña de visión celeste ψ_sky '
            '(linaje del tema: Oke 1981, DOI 10.1002/joc.3370010304; Domínguez-Torres y Domínguez-Delgado 2024, '
            'DOI 10.1007/s12273-024-1153-2; registros bibliográficos consultados). En W = 8.0 m (ψ_sky = 0.3028), '
            'la pérdida radiativa neta nocturna del piso es 34.78 W/m² ≥ 30.00 W/m² (piedra a 23.62 °C). '
            'Estrechar el cañón a W = 4.0 m (H/W = 3.00, ψ_sky = 0.1623) atrapa el infrarrojo de los muros y baja '
            'la purga a 19.02 W/m² < 30.00 W/m² (piso a 24.94 °C); omitir viento 3D, evapotranspiración, inercia '
            'transitoria y humedad limita este modelo estrictamente a la explicación matemática.'
        ),
    ],
    'rules_es': [
        (
            'Esta es la explicación de un modelo matemático 2D idealizado, no es un método de diseño '
            'arquitectónico, urbano ni de climatización; ninguno de sus parámetros o números asumidos debe '
            'usarse en un edificio, calle o estructura real ni como orientación clínica o de seguridad ante el '
            'calor.'
        ),
        (
            'Subdivide el muro izquierdo, el piso y el muro derecho en M >= 12 franjas cada uno en orden '
            'perimetral antihorario; calcula los factores de vista de cuerdas cruzadas de Hottel F_{i->j} = '
            '(|p_1-q_1| + |p_2-q_2| - |p_2-q_1| - |p_1-q_2|) / (2 L_i), verificando reciprocidad L_i F_{i->j} = '
            'L_j F_{j->i} y cierre sum_j F_{i->j} + F_{i->S} = 1 dentro de 1e-12.'
        ),
        (
            'Exige cierre óptico superficial estricto rho_spec + rho_diff + a_ext + tau_win = 1 en muros y piso; '
            'pliega las reflexiones especulares colimadas hacia abajo a través del ancho W con caída vertical '
            'Delta_z = W tan(beta_perp) hasta terminar en el piso mate, resuelve la radiosidad difusa con '
            'rho_hem = rho_diff + rho_spec, y verifica el cierre solar W (I_b sin(beta_perp) + I_d) = P_abs + '
            'P_trans + P_esc dentro de 1e-9 W/m.'
        ),
        (
            'Resuelve el balance superficial gris no lineal de Stefan-Boltzmann q_sw,i + eps (G_lw,i - sigma '
            'T_i^4) = h_c (T_i - T_air) + u_sub (T_i - T_core) con J_sky = eps_sky sigma T_air^4, y evalúa '
            'T_mrt = (S_rad / [eps_p sigma])^(1/4) combinando el factor 3D de cilindro vertical f_p(beta_perp) '
            'con pesos angulares planos 2D w_i = Delta_theta_i / (2 pi) en 8 puntos sobre [0.35 W, 0.65 W] a '
            'z_p = 1.10 m.'
        ),
        (
            'Evalúa conjuntamente la T_mrt diurna en sombra y la purga radiativa nocturna del piso q_floor,night '
            'sobre la misma geometría para detectar el encierro nocturno en callejones estrechos (bajo psi_sky) '
            'junto al sobrecalor solar en avenidas anchas, declarando de forma explícita las omisiones de viento '
            '3D, vegetación, masa transitoria y humedad.'
        ),
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Rebote espejo hacia abajo dentro de 100% de sombra geométrica en W = 8.0 m, β_⊥ = '
            '45°): Inicia en el estado base W = 8.0 m, β_⊥ = 60° (86.6% de sombra en piso, T_mrt de patio = '
            '47.51 °C frente a 50.81 °C en cristal, purga nocturna 34.78 W/m²). Baja la Altura Solar Transversal '
            'a β_⊥ = 45°: la sombra geométrica cubre 100.0% del piso y T_mrt del patio baja a 41.91 °C (piso '
            '35.18 °C, α_eff = 0.202), pero el cañón de cristal especular marca 48.73 °C (+6.81 °C de rebote '
            'espejo, asfalto a 42.76 °C) porque la reflexión especular del 42% dobla el haz de 45° hacia el '
            'andador sombreado.'
        ),
        (
            'Experimento 2 (Cruce del tope diurno hacia una avenida ancha de W = 20.0 m con β_⊥ = 60°): Regresa '
            'β_⊥ a 60° y abre el Ancho de Calle hasta W = 10.0 m (69.3% de sombra, T_mrt de patio = 49.96 °C ≤ '
            '50.00 °C); luego avanza medio metro a W = 10.5 m (66.0% de sombra, 50.28 °C > 50.00 °C, activando '
            'DAYTIME RADIANT OVERHEAT). Sigue hasta W = 20.0 m (H/W = 0.60, 34.6% de sombra, ψ_sky = 0.5662): la '
            'avenida ancha de cristal calienta el asfalto a 60.26 °C y lleva T_mrt a 64.82 °C (+17.31 °C sobre el '
            'patio de 8.0 m), mientras la piedra clara sin sombra llega a 69.20 °C (−4.38 °C de diferencia por '
            'reflexión corta ascendente).'
        ),
        (
            'Experimento 3 (Trampa nocturna de visión de cielo en callejones del modelo W ≤ 6.5 m): Mantén '
            'β_⊥ = 60° y reduce el Ancho de Calle desde W = 8.0 m hasta W = 7.0 m (H/W = 1.71, ψ_sky = 0.2703, '
            'purga nocturna 31.34 W/m² ≥ 30.00); baja un paso a W = 6.5 m (ψ_sky = 0.2534, 29.50 W/m² < 30.00, '
            'activando NOCTURNAL SKY-TRAP DEFICIT) y luego a W = 4.0 m (H/W = 3.00, ψ_sky = 0.1623): T_mrt diurna '
            'baja a 37.27 °C, pero los muros opuestos atrapan el infrarrojo y hunden la purga nocturna a '
            '19.02 W/m².'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Dispersión en pared de gis frente a rebote espejo',
        'analogy_sub': 'Los muros mates altos ventilan luz al cielo mientras el cristal dobla rayos hacia la sombra',
        'force_a_title': 'Ancho del cañón urbano W',
        'force_a_sub': 'Calles angostas amplían la sombra diurna pero cierran la cuña nocturna de enfriamiento celeste',
        'force_b_title': 'Altura solar transversal β_⊥',
        'force_b_sub': 'El sol alto penetra hacia la banqueta y los ángulos medios maximizan el reflejo espejo al torso',
        'threshold_title': 'Ventana bilateral de sombra diurna y purga nocturna',
        'threshold_pass': 'Entre W = 7.0 y 10.0 m (β_⊥ = 60°), T_mrt ≤ 50.00 °C de día y purga ≥ 30.00 W/m² de noche',
        'threshold_fail': 'W ≤ 6.5 m atrapa calor nocturno (< 30.00 W/m²) y W ≥ 10.5 m rebasa 50.00 °C de T_mrt diurna',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA A.18-A · REBOTE ESPEJO HACIA ABAJO FRENTE A LA INVERSIÓN DE ALBEDO SIN SOMBRA',
        'body': (
            '¿Por qué el comparador de cristal especular suma +6.81 °C a la T_mrt peatonal dentro de un cañón '
            'totalmente sombreado de W = 8.0 m a β_⊥ = 45° (48.73 frente a 41.91 °C), pero marca −4.38 °C menos '
            'que la piedra clara en un bulevar abierto de W = 20.0 m a β_⊥ = 60° (64.82 frente a 69.20 °C, aun '
            'cuando el asfalto oscuro arde a 60.26 °C frente a 49.85 °C en piedra)? Dentro de un cañón en sombra, '
            'el sol directo toca solo la parte alta del muro: el aplanado mate devuelve la mitad hacia el cielo, '
            'mientras el vidrio espejo dobla los rayos colimados hacia el torso del peatón en sombra. Cuando la '
            'calle pierde sombra por ser muy ancha, los pisos y muros claros reflejan onda corta adicional sobre '
            'un cuerpo ya expuesto al sol (contexto del tema: Salvati et al. 2022, DOI '
            '10.1016/j.buildenv.2021.108459), mostrando que el acabado claro funciona como aliado de la sombra '
            'geométrica y no como su sustituto.'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA A.18-B · COTEJO INDEPENDIENTE POR CUADRATURA POLAR DE RAYOS (SIN CUERDAS DE HOTTEL)',
        'body': (
            'Para comprobar que las matrices de 36 franjas de Hottel y los pesos atan2 del peatón no introduzcan '
            'deslices algebraicos, skills/architecture/a18/check_a18_independent_ray_radiosity.py resuelve el '
            'mismo cañón desde cero sin fórmulas de Hottel ni eliminación gaussiana. Integra la emisión '
            'lambertiana (0.5 cos φ dφ) con 180 direcciones polares por subpanel, traza 1,600 rayos solares '
            'rebote por rebote, propaga la radiosidad difusa mediante iteración de Neumann y muestrea al peatón '
            'con 360 rayos polares. En W = 8.0 m y β_⊥ = 60°, el Método B entrega ψ_sky = 0.30301 (frente a '
            '0.30278), T_mrt de patio = 47.47 °C (frente a 47.51 °C; Hottel de 288 franjas da 47.49 °C), T_mrt de '
            'cristal = 50.80 °C (frente a 50.81 °C) y purga nocturna de 34.79 W/m² (frente a 34.78 W/m²).'
        ),
    },
}
