#!/usr/bin/env python3
"""Folio E.09 (ENGINEERING): Autogenous Bacterial & Crystalline Self-Healing Concrete: Lucas–Washburn Capillary Imbibition, Fickian–Michaelis–Menten Calcite Precipitation & Ultrasonic Coda-Wave Digital Twins."""
from __future__ import annotations

SLUG = 'e09'

PILLAR = 'engineering'

_SCITE_RECORD = {
    'doi': '10.1016/j.ecoleng.2008.12.036',
    'fetched_on': '2026-11-08',
    'citing_publications': 1593,
    'total_smart_citations': 870,
    'supporting': 17,
    'mentioning': 817,
    'contrasting': 4,
    'unclassified': 32,
    'retracted': False,
    'summary': (
        'In the Scite index on 2026-11-08 (ML citation classification; Nicholson et al. 2021, '
        'DOI 10.1162/qss_a_00146), Jonkers et al. 2010 (DOI 10.1016/j.ecoleng.2008.12.036) had '
        '1,593 citing publications (870 indexed statements: 17 supporting, 817 mentioning, '
        '4 contrasting, 32 unclassified) and no retraction notice; those counts describe that '
        'paper, not this untested teaching model.'
    ),
}

_DROPCAP = (
    'Two thousand years ago, the Roman architect Vitruvius described harbor piers cast with '
    'volcanic-ash mortar from the Bay of Naples that hardened under seawater instead of washing '
    'away. Modern reinforced concrete carries heavy compression loads across bridges, tunnels, '
    'and marine walls, yet tension opens fine cracks that may let water and road salts reach '
    'steel bars. In 2010 at Delft University of Technology, the microbiologist Hendrik Jonkers '
    'and colleagues mixed dormant, alkali-tolerant bacterial spores and calcium lactate into '
    'fresh concrete paste. Water seeping into a narrow crack could wake those spores to deposit '
    'calcium carbonate crystals along the fractured stone. A year later, Virginie Wiktor and '
    'Hendrik Jonkers sheltered the spores and nutrients inside porous expanded-clay pellets as '
    'surrounding cement paste hardened. Everything on this page is an explanatory teaching model, '
    'not a structural or materials design method, and none of its numbers may be used on a real '
    'structure.'
)

_PLAIN_BRIDGE = (
    'Concrete holds up heavy bridges, yet bending opens thin cracks. Rain and winter road salt '
    'may creep through those cracks toward the steel bars inside. Sending crews to inject resin '
    'by hand costs money and could close busy lanes or wet tunnels. Self-healing concrete adds '
    'dormant mineral-forming bacteria and a calcium lactate nutrient to the mix. Ordinary '
    'bacteria die in fresh alkaline cement, so researchers tuck hardy spores inside tiny porous '
    'clay pellets. Those pellets wait dry and quiet while the structure stands intact. When a '
    'crack admits water, spores may germinate and deposit calcium carbonate that could help seal '
    'narrow gaps. Laboratory immersion tests closed cracks about half a millimeter wide, though '
    'long-term field durability is not yet verified. This page offers an untested classroom '
    'explanation, not a structural design method, so none of its numbers belong on real concrete.'
)

FOLIO = {
    'folio_id': 'E.09',
    'slug': 'e09',
    'pillar': 'engineering',
    'category_code': 'E',
    'parent_folios': ['E.01', 'E.07'],
    'lineage_mode': 'CONTINUATION · Continues E.01 Capillary Percolation & E.07 Bridge Fatigue SHM',
    'title': (
        'Autogenous Bacterial & Crystalline Self-Healing Concrete: Lucas–Washburn Capillary '
        'Imbibition, Fickian–Michaelis–Menten Calcite Precipitation & Ultrasonic Coda-Wave '
        'Digital Twins'
    ),
    'subtitle': (
        'An explanatory materials model continuing Folios E.01 and E.07, not a structural or '
        'concrete design method: how Bacillus spores (via CaCO₃) and crystalline admixtures may '
        'seal narrow cracks; no number here belongs on a real structure.'
    ),
    'date_published': '2026-11-03',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.1',
    'status_badge': 'SELF-HEALING CONCRETE · REV 1.1',
    'primary_kernel': 'skills/engineering/e09/verify_e09_washburn_calcite.py',
    'kernel_verdict': 'Checked against stdlib Washburn-calcite & RK4 ODE script',
    'kernel_verdict_es': 'Comprobado con el script stdlib Washburn-calcita y EDO RK4',
    'governing_law': (
        'z(t) = √(γ r cos θ · t / 2μ) · ∂C/∂t = D_eff ∇²C − V_max C/(K_m + C) · CSI 03 30 00'
    ),
    'governing_law_latex': (
        r"z(t) = \sqrt{\frac{\gamma r \cos\theta \cdot t}{2\mu}}, \\ "
        r"\frac{\partial C}{\partial t} = D_{\mathrm{eff}}\nabla^2 C - \frac{V_{\max} C}{K_m + C}, "
        r"\quad \mathrm{CSI\;03\;30\;00}"
    ),
    'colophon': {
        'identifier': 'E.09 · Self-Healing Concrete · Teaching Model',
        'kernels': 'Lucas–Washburn · Two-Wall Calcite ODE · Smooth-Plate w³',
        'benchmarks': 'w_0 = 0.30 mm → w_rem = 0.018 mm (94.0%) ⇒ −99.98% ideal w³ flow',
        'bridge': 'Continues E.01/E.07 (Explanatory Model)',
    },
    'sliders': [
        {
            'label': 'Initial Flexural Crack Aperture (w_0)',
            'min': 0.1,
            'max': 0.8,
            'step': 0.02,
            'value': 0.3,
            'unit': ' mm',
        },
        {
            'label': 'Spore & Crystalline Catalyst Activity (k_heal)',
            'min': 0.4,
            'max': 2.2,
            'step': 0.05,
            'value': 1.2,
            'unit': '×',
        },
    ],
    'steps': [
        (
            'Stage 1 (Capillary Imbibition): Under stated assumptions at 20 °C, '
            'z_cyl(t) = √(γ w_0 cos θ · t / 4μ) for r_eff = w_0/2 wets 50 mm in 0.53 s '
            '(a planar slit uses 3μ, faster by 2/√3 ≈ 1.1547).'
        ),
        (
            'Stage 2 (Two-Wall Closure ODE): With Λ_ref = 0.25 ln(50/3) ≈ 0.7034 mm over T = 28 d, '
            'dw/dt = −(Λ_ref k_heal / [T w_0]) w(t) gives w_rem = 0.018 mm (94.0%) at 0.30 mm, '
            '1.20× (untested teaching estimate).'
        ),
        (
            'Stage 3 (Cubic Flow, Q ∝ w³): Smooth plates give (0.018/0.30)³ = 2.16 × 10⁻⁴ '
            '(−99.98% flow; −99.64% and 84.7% closure at w_0 = 0.45 mm). Caveat: rough cracks '
            'differ.'
        ),
        (
            'Stage 4 (Proposed CWI & Surrogate): Scattered coda waves might track Δv/v '
            '(Snieder 2006); 96.4% comes from S_model = 0.40 + 0.60 η_seal, an uncalibrated '
            'estimate not verified on concrete.'
        ),
    ],
    'readouts': [
        {
            'label': 'Calcite Crack Closure (Model, η_seal)',
            'label_es': 'Cierre de fisura por calcita (modelo, η_seal)',
            'value': '94.0% (w_rem = 0.018 mm, illustrative)',
        },
        {
            'label': 'Cubic Flow Change (w³ Smooth-Plate Model)',
            'label_es': 'Cambio de flujo cúbico (modelo liso w³)',
            'value': '−99.98% (idealized smooth-plate w³)',
        },
        {
            'label': 'Stiffness Surrogate (Uncalibrated Model)',
            'label_es': 'Sustituto de rigidez (modelo no calibrado)',
            'value': '96.4% (uncalibrated linear surrogate)',
        },
        {
            'label': 'Model Healing Window (Not a Code Check)',
            'label_es': 'Ventana del modelo (no verifica normas)',
            'value': 'WITHIN MODEL WINDOW (w_0 ≤ 0.45 mm, illustrative)',
        },
    ],
    'spec_plate': {
        'division': 'CONCEPT NOTE · CSI 03 30 00 FILING LABEL (NOT A SPEC)',
        'title': 'Bacterial-Crystalline Self-Healing Concrete Concept Note',
        'body': (
            'Untested concept note, not a specification or concrete design method: clay-sheltered '
            'Bacillus spores, calcium lactate, and proposed coda-wave sensors (CSI 03 30 00 is a '
            'filing label). No number here may be used on a real structure.'
        ),
        'meta': (
            'Explanatory note · Jonkers et al. (2010) DOI 10.1016/j.ecoleng.2008.12.036 · '
            'w_0 ≤ 0.375 k_heal mm is an assumed rule, not verified'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE E.09-A · SMOOTH-PLATE CUBIC FLOW (FOLIO E.01)',
        'body': (
            'Smooth parallel-plate discharge scales as Q ∝ w³ (Witherspoon et al. 1980, DOI '
            '10.1029/WR016i006p01016): 94.0% closure leaves 0.06³ = 2.16 × 10⁻⁴ flow under '
            'stated assumptions, though rough cracks differ.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE E.09-B · CODA-WAVE INTERFEROMETRY PROPOSAL',
        'body': (
            'Coda-Wave Interferometry resolves small Δv/v shifts (Snieder 2006, DOI '
            '10.1007/s00024-005-0026-6; Larose & Hall 2009, DOI 10.1121/1.3079771); pairing it '
            'with spores is not yet tested.'
        ),
    },
    'skill': {
        'filename': 'self-healing-concrete-washburn-calcite-SKILL.md',
        'name': 'self-healing-concrete-washburn-calcite',
        'description': (
            'Explanatory civil-materials reference (not a structural or concrete design method) '
            'for Lucas-Washburn imbibition, an untested two-wall calcite ODE, and cubic flow; '
            'no number here may be used on a real structure.'
        ),
        'rules': [
            (
                'Explanatory teaching model, not a structural, concrete, or materials design '
                'method (no number may be used on a real structure): compute '
                'z_cyl(t) = sqrt(gamma * w_0 * cos(theta) * t / (4 * mu)) vs planar-slit 3 * mu '
                '(ratio 2 / sqrt(3) ≈ 1.1547).'
            ),
            (
                'Under stated assumptions with Lambda_ref = 0.25 * ln(50 / 3) mm, evaluate '
                'w_rem = w_0 * exp(-Lambda_ref * k_heal / w_0), eta_seal = 1 - w_rem / w_0, and '
                'cubic flow ratio (w_rem / w_0)^3 (Witherspoon et al. 1980).'
            ),
            (
                'Label w_0 <= 0.375 * k_heal mm (0.45 mm at 1.20x, eta_seal ≈ 84.7%) and '
                'S_model = 0.40 + 0.60 * eta_seal as uncalibrated estimates, not as code limits '
                'or CWI measurements.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.1',
            'date': '2026-11-14',
            'summary': (
                'REV 1.1 (2026-11-14): Withdrew "ACI 224R PASS" and verification wording; labeled '
                'limit, closure, and stiffness as model values; replaced invented opening scene '
                'and Vitruvius/tobermorite claim; fixed "999%" error.'
            ),
            'opus': (
                'Review: DOIs checked in Crossref (2026-11-14) and Scite (2026-11-08), '
                '(0.018/0.30)^3 = 2.16e-4. 2026-12-28: added verify_e09_washburn_calcite.py, '
                'closure ODE, and live solver (durability untested).'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-03',
            'summary': (
                'REV 1.0 (2026-11-03): Volume V monograph continuing E.01 & E.07 on '
                'Lucas-Washburn imbibition, Jonkers bacterial CaCO3 (DOI '
                '10.1016/j.ecoleng.2008.12.036), and Coda-Wave Interferometry.'
            ),
            'opus': (
                '2026-11-03 check: 1 - (0.018/0.30)^3 = 99.978% and molar volume balance; '
                '"Verified" withdrawn in REV 1.1 (model values).'
            ),
        },
    ],
    'volume': 5,
    'volume_code': 'VOL. 05',
    'reading_time': '9 MIN READ',
    'word_count': '2,320 WORDS',
    'scite': _SCITE_RECORD,
}

LONGFORM_DATA = {
    'reading_time': '9 MIN READ',
    'word_count': '2,320 WORDS',
    'parent_folios': ['E.01', 'E.07'],
    'lineage_mode': 'CONTINUATION · Continues E.01 Capillary Percolation & E.07 Bridge Fatigue SHM',
    'scite': _SCITE_RECORD,
    'why_it_matters': (
        'Tension cracks in bridges, tunnels, and piers may let water and salts reach rebar where '
        'dry manual repair is hard.'
    ),
    'act1_title': 'Act I — From Roman volcanic ash to bacteria in concrete',
    'act1_dropcap': _DROPCAP,
    'act1_plain_bridge': _PLAIN_BRIDGE,
    'act1_body': (
        'Capillary suction pulls water into a tensile microcrack (Lucas 1918, DOI '
        '10.1007/BF01461107; Washburn 1921, DOI 10.1103/PhysRev.17.273). Jonkers et al. (2010, '
        'DOI 10.1016/j.ecoleng.2008.12.036) tested alkali-resistant Bacillus spores in concrete. '
        'Wiktor and Jonkers (2011, DOI 10.1016/j.cemconcomp.2011.03.012) packed spores and '
        'calcium lactate in expanded-clay pellets; after 100 days under water, specimens sealed '
        'cracks up to about 0.46 millimeters versus 0.18 millimeters in controls. Under stated '
        'assumptions for smooth plates, laminar flow scales with the cube of aperture '
        '(Witherspoon et al. 1980, DOI 10.1029/WR016i006p01016). Pairing spores with coda-wave '
        'ultrasound (Snieder 2006, DOI 10.1007/s00024-005-0026-6; Larose & Hall 2009, DOI '
        '10.1121/1.3079771) is an untested proposal, not a structural design method.'
    ),
    'act1_stakes': (
        'Replacing damaged concrete carries carbon costs. Global cement calcination emissions, '
        'excluding kiln fuel, were estimated at 1.50 ± 0.12 Gt CO₂ in 2018, about 4 percent of '
        'fossil-fuel emissions (Andrew 2019, DOI 10.5194/essd-11-1675-2019). Cracks may let '
        'chlorides corrode rebar (De Muynck et al. 2010, DOI 10.1016/j.ecoleng.2009.02.006), '
        'while manual injection needs dry access (Van Tittelboom & De Belie 2013, DOI '
        '10.3390/ma6062182). Self-sealing might extend repair intervals, though field service '
        'life is not yet established and no estimate is made here.'
    ),
    'pullquote': (
        '"In bacterial self-healing concrete, seeping water may wake dormant spores to deposit '
        'calcite along a narrow crack."'
    ),
    'chronology': [
        (
            'c. 30–15 BCE',
            'Vitruvius, De Architectura (Book II), describes volcanic ash from the Bay of Naples '
            '(pozzolana) that sets hard even under water.',
        ),
        (
            '1918–1921',
            'Richard Lucas (1918, DOI 10.1007/BF01461107) and Edward W. Washburn (1921, DOI '
            '10.1103/PhysRev.17.273) derive the square-root-of-time capillary imbibition law in '
            'narrow pores.',
        ),
        (
            '2010–2011',
            'Jonkers et al. (2010, DOI 10.1016/j.ecoleng.2008.12.036) test Bacillus spores in '
            'concrete; Wiktor & Jonkers (2011, DOI 10.1016/j.cemconcomp.2011.03.012) report '
            'crack sealing up to 0.46 mm versus 0.18 mm in controls.',
        ),
        (
            '2026',
            'This folio explores an untested research proposal pairing Ultrasonic Coda-Wave '
            'Interferometry (Snieder 2006, DOI 10.1007/s00024-005-0026-6) with bacterial concrete.',
        ),
    ],
    'act2_title': 'Act II — How It Works: Capillary Wetting, Wall Closure & Cubic Flow',
    'act2_analogy': (
        'In a shallow paper cut, platelets and fibrin build a clot from both edges. Bacterial '
        'concrete behaves in a roughly similar way when capillary water wakes spores to grow '
        'calcite on crack walls (Jonkers et al. 2010, DOI 10.1016/j.ecoleng.2008.12.036). Where '
        'the analogy stops: concrete lacks circulation, so once local capsules exhaust lactate or '
        'oxygen, wide gaps might not bridge.'
    ),
    'act2_plain_primer': (
        'Two sliders drive the Deep Lab simulation below. Initial Flexural Crack Aperture sweeps '
        'starting width from one tenth to eight tenths of a millimeter; narrow gaps may close '
        'within twenty-eight days in the model while wide openings outrun the assumed supply. '
        'Spore and Crystalline Catalyst Activity scales the simulated deposition rate from zero '
        'point four to two point two times baseline, showing how narrowing cuts idealized '
        'smooth-plate leakage.'
    ),
    'distill_diagram': {
        'analogy_title': 'Paper-Cut Clotting & Mineral Bridging',
        'analogy_sub': 'Seeping water may wake dormant spores to grow calcite on crack walls.',
        'force_a_title': 'Initial Crack Aperture (w_0)',
        'force_a_sub': 'Sets capillary speed and void width to bridge.',
        'force_b_title': 'Catalyst Activity (k_heal)',
        'force_b_sub': 'Scales simulated 28-day two-wall calcite growth.',
        'threshold_title': 'Model Window (w_0 ≤ 0.375 k_heal mm)',
        'threshold_pass': 'Within model: ≥ 84.7% closure (≥ 99.64% w³ cut; 0.45 mm at 1.20×).',
        'threshold_fail': 'Outside model: wider gap leaves higher residual opening.',
    },
    'act2_intuition': (
        'Treating width w_0 as a cylindrical pore (r_eff = w_0 / 2) gives '
        'z_cyl(t) = √(γ w_0 cos θ · t / [4μ]) (Lucas 1918, DOI 10.1007/BF01461107; Washburn '
        '1921, DOI 10.1103/PhysRev.17.273); a planar slit uses 3μ, faster by 2/√3 ≈ 1.1547. At '
        'assumed 20 °C water values (γ = 0.0728 N/m, μ = 1.002 mPa·s, θ = 30°), w_0 = 0.30 mm '
        'wets 50 mm in 0.53 s. Over T = 28 d, spores form calcite (Jonkers et al. 2010, DOI '
        '10.1016/j.ecoleng.2008.12.036; molar V_m = 36.93 cm³/mol). Under saturating two-wall '
        'rate Λ_ref = 2 V_m J_max T (spatial PDE not solved here) and free fraction w(t)/w_0, '
        'dw/dt = −(Λ_ref k_heal / [T w_0]) w gives w_rem = w_0 exp(−Λ_ref k_heal / w_0) at '
        'assumed Λ_ref = 0.25 ln(50/3) ≈ 0.7034 mm (not fitted to data). At 0.30 mm and 1.20×, '
        'w_rem = 0.018 mm (94.0%), cutting smooth-plate flow (Witherspoon et al. 1980, DOI '
        '10.1029/WR016i006p01016) to (0.06)³ = 2.16 × 10⁻⁴ (−99.98%), while uncalibrated '
        'S_model = 0.40 + 0.60 η_seal estimates 96.4%.'
    ),
    'act2_deepening': (
        'Cement pore fluid reaches about pH 12–13 and hydration narrows pores below '
        'approximately 1 µm, which may harm unprotected spores (Jonkers et al. 2010, DOI '
        '10.1016/j.ecoleng.2008.12.036; Van Tittelboom & De Belie 2013, DOI 10.3390/ma6062182). '
        'Expanded-clay pellets shield spores and lactate until cracking opens them (Wiktor & '
        'Jonkers 2011, DOI 10.1016/j.cemconcomp.2011.03.012). Abiotic crystalline admixtures '
        'react with unhydrated cement (Van Tittelboom & De Belie 2013) and are not modeled '
        'separately. Precipitation needs oxygen and calcium diffusion (De Muynck et al. 2010, '
        'DOI 10.1016/j.ecoleng.2009.02.006), so deep cracks could stall. Diffuse ultrasound '
        'resolves Δv/v ≈ 2 × 10⁻⁵ (Snieder 2006, DOI 10.1007/s00024-005-0026-6; Larose & Hall '
        '2009, DOI 10.1121/1.3079771), whereas S_model is an untested surrogate.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Aperture Sweep): At k_heal = 1.20×, move w_0 from 0.30 mm (94.0%, '
            '−99.98% flow) past 0.45 mm (84.7%, −99.64%) to 0.60 mm (75.5%, −98.53%), tripping '
            'the model alert.'
        ),
        (
            'Experiment 2 (Activity Sweep): At w_0 = 0.30 mm, sweep k_heal from 0.50× (69.0%, '
            '−97.03% flow, surrogate 81.4%, outside 0.19 mm) to 2.00× (99.1%, −100.00%, 99.4%).'
        ),
        (
            'Experiment 3 (Four Stages & Verifier): Step Stages 1–4 and run '
            'skills/engineering/e09/verify_e09_washburn_calcite.py to check the 2/√3 ratio and '
            'RK4 convergence.'
        ),
    ],
    'act4_title': 'Act IV — Research Proposals, Solvers & Scope Boundaries',
    'act4_human_ai': (
        'Continuing Folios E.01 and E.07, an untested proposal might pair coda-wave sensors '
        '(Larose & Hall 2009, DOI 10.1121/1.3079771) with reaction-diffusion simulations in '
        'tunnels (Folio E.08) or piers. Readers could simulate coupled PDEs in Dedalus (Burns '
        'et al. 2020, https://github.com/DedalusProject/dedalus, DOI '
        '10.1103/PhysRevResearch.2.023068; not yet run here). Citation counts come from Scite '
        '(Nicholson et al. 2021, DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening': (
        'Reviews suggest open caveats omitted here (De Muynck et al. 2010, DOI '
        '10.1016/j.ecoleng.2009.02.006; Van Tittelboom & De Belie 2013, DOI 10.3390/ma6062182): '
        'slower cold-water growth, pellet strength loss, repeat cracking after depletion, and '
        'long-term marine durability tests. Real structures require lab testing, codes, and '
        'licensed engineers.'
    ),
    'cf_bridge': (
        'Standalone Civil Materials Monograph (E.01 -> E.09) for engineers studying capillary '
        'transport and crack mineralization.'
    ),
    'sources': [
        'Jonkers, H. M., Thijssen, A., Muyzer, G., Copuroglu, O., & Schlangen, E. (2010). '
        'Application of bacteria as self-healing agent for the development of sustainable '
        'concrete. Ecological Engineering, 36(2), 230–235. DOI: 10.1016/j.ecoleng.2008.12.036.',
        'Wiktor, V., & Jonkers, H. M. (2011). Quantification of crack-healing in novel '
        'bacteria-based self-healing concrete. Cement and Concrete Composites, 33(7), 763–770. '
        'DOI: 10.1016/j.cemconcomp.2011.03.012.',
        'De Muynck, W., De Belie, N., & Verstraete, W. (2010). Microbial carbonate precipitation '
        'in construction materials: A review. Ecological Engineering, 36(2), 118–136. DOI: '
        '10.1016/j.ecoleng.2009.02.006.',
        'Van Tittelboom, K., & De Belie, N. (2013). Self-Healing in Cementitious Materials—A '
        'Review. Materials, 6(6), 2182–2217. DOI: 10.3390/ma6062182.',
        'Witherspoon, P. A., Wang, J. S. Y., Iwai, K., & Gale, J. E. (1980). Validity of Cubic '
        'Law for fluid flow in a deformable rock fracture. Water Resources Research, 16(6), '
        '1016–1024. DOI: 10.1029/WR016i006p01016.',
        'Washburn, E. W. (1921). The dynamics of capillary flow. Physical Review, 17(3), '
        '273–283. DOI: 10.1103/PhysRev.17.273.',
        'Lucas, R. (1918). Ueber das Zeitgesetz des kapillaren Aufstiegs von Flüssigkeiten. '
        'Kolloid-Zeitschrift, 23(1), 15–22. DOI: 10.1007/BF01461107.',
        'Snieder, R. (2006). The theory of coda wave interferometry. Pure and Applied '
        'Geophysics, 163(2–3), 455–473. DOI: 10.1007/s00024-005-0026-6.',
        'Larose, E., & Hall, S. A. (2009). Monitoring stress related velocity variation in '
        'concrete with a 2×10⁻⁵ relative resolution using diffuse ultrasound. The Journal of '
        'the Acoustical Society of America, 125(4), 1853–1856. DOI: 10.1121/1.3079771.',
        'Andrew, R. M. (2019). Global CO₂ emissions from cement production, 1928–2018. Earth '
        'System Science Data, 11(4), 1675–1710. DOI: 10.5194/essd-11-1675-2019.',
        'CSI MasterFormat, Section 03 30 00 Cast-in-Place Concrete (filing label only; no '
        'threshold in this folio comes from a standard).',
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
        'aria-labelledby="tp-e09-svg-title">\n'
        '            <title id="tp-e09-svg-title">Illustrative 28-day bacterial calcite crack '
        'closure η_seal(w_0) and smooth-plate cubic residual flow (w_rem / w_0)³ across '
        'apertures 0.10 to 0.80 mm</title>\n'
        '            <line x1="60" y1="180" x2="620" y2="180" stroke="currentColor" '
        'stroke-opacity="0.4"/>\n'
        '            <line x1="60" y1="28" x2="60" y2="180" stroke="currentColor" '
        'stroke-opacity="0.4"/>\n'
        '            <line id="tp-e09-limit-line" x1="340.0" y1="32" x2="340.0" y2="180" '
        'stroke="var(--tp-prussian)" stroke-opacity="0.45" stroke-width="1.4" '
        'stroke-dasharray="4,3"/>\n'
        '            <g id="tp-svg-stage-1">\n'
        '              <path id="tp-e09-heal-curve" data-custom-curve="1" '
        'd="M 60.0 32.0 L 80.0 32.2 L 100.0 32.5 L 120.0 33.2 L 140.0 34.2 L 160.0 35.5 '
        'L 180.0 37.1 L 200.0 38.9 L 220.0 40.9 L 240.0 43.0 L 260.0 45.3 L 280.0 47.6 '
        'L 300.0 49.9 L 320.0 52.3 L 340.0 54.7 L 360.0 57.0 L 380.0 59.4 L 400.0 61.7 '
        'L 420.0 63.9 L 440.0 66.1 L 460.0 68.3 L 480.0 70.4 L 500.0 72.4 L 520.0 74.4 '
        'L 540.0 76.3 L 560.0 78.2 L 580.0 80.0 L 600.0 81.8 L 620.0 83.5" fill="none" '
        'stroke="var(--tp-verdigris)" stroke-width="2.8" '
        'vector-effect="non-scaling-stroke"/>\n'
        '            </g>\n'
        '            <path id="tp-e09-leak-curve" data-custom-curve="1" '
        'd="M 60.0 180.0 L 80.0 180.0 L 100.0 180.0 L 120.0 180.0 L 140.0 180.0 L 160.0 180.0 '
        'L 180.0 180.0 L 200.0 180.0 L 220.0 180.0 L 240.0 179.9 L 260.0 179.9 L 280.0 179.8 '
        'L 300.0 179.7 L 320.0 179.6 L 340.0 179.5 L 360.0 179.3 L 380.0 179.1 L 400.0 178.8 '
        'L 420.0 178.5 L 440.0 178.2 L 460.0 177.8 L 480.0 177.4 L 500.0 177.0 L 520.0 176.5 '
        'L 540.0 176.0 L 560.0 175.5 L 580.0 174.9 L 600.0 174.4 L 620.0 173.8" fill="none" '
        'stroke="var(--tp-minium)" stroke-width="2" stroke-dasharray="5,4" '
        'vector-effect="non-scaling-stroke"/>\n'
        '            <circle id="tp-e09-op-dot" cx="220.0" cy="40.9" r="6" '
        'fill="var(--tp-verdigris)" stroke="var(--tp-vellum)" stroke-width="1.5"/>\n'
        '            <text id="tp-e09-svg-crack-text" x="68" y="24" font-size="10.5" '
        'font-weight="600" fill="var(--tp-verdigris)">Model: w_0 = 0.30 mm → w_rem = 0.018 mm '
        '(η_seal = 94.0%, k_heal = 1.20×)</text>\n'
        '            <text id="tp-e09-cwi-text" x="68" y="166" font-size="10" '
        'fill="var(--tp-prussian)">Cubic w³ flow change: −99.98% · Window w_0 ≤ 0.45 mm '
        '(illustrative)</text>\n'
        '            <text x="275" y="206" font-size="10" fill="currentColor" '
        'data-en="Initial Crack Aperture w_0 (0.10 to 0.80 mm · 28-day model)" '
        'data-es="Apertura inicial de fisura w_0 (0.10 a 0.80 mm · modelo a 28 días)">Initial '
        'Crack Aperture w_0 (0.10 to 0.80 mm · 28-day model)</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'White concrete cube on a glass plate with a hairline crack, a water drop, and crystals '
        'inside, crossed by a teal line.'
    ),
    'alt_es': (
        'Cubo blanco de concreto sobre placa de vidrio con una fisura fina, una gota de agua, '
        'cristales y una línea turquesa.'
    ),
    'caption': (
        'Conceptual Vision Plate E.09-V (Imagining What It Would Look Like) · AI-generated '
        'illustration of a cracked white concrete block with a water droplet above mineral '
        'crystals: a loose, futuristic picture of autogenous crack sealing. It is not a '
        'durability test or a chemical assay.'
    ),
    'caption_es': (
        'Lámina conceptual E.09-V (imaginando cómo se vería) · Ilustración generada con IA de un '
        'bloque blanco de concreto agrietado con una gota de agua sobre cristales minerales: '
        'imagen libre del sellado autógeno. No es un ensayo de durabilidad ni un análisis químico.'
    ),
}

DISPATCH = {
    'kicker': 'CIVIL MATERIALS TEACHING DISPATCH · CONTINUING E.01 & E.07 · SELF-HEALING CONCRETE',
    'headline': 'Capillary Imbibition & Dormant Bacillus Spores in a Crack-Closure Teaching Model',
    'body': (
        'Continuing Folios E.01 and E.07, this teaching model pairs bacterial calcite '
        'precipitation (Jonkers et al. 2010, DOI 10.1016/j.ecoleng.2008.12.036; Wiktor & Jonkers '
        '2011, DOI 10.1016/j.cemconcomp.2011.03.012) with smooth-plate cubic flow: 94.0% closure '
        'at 0.30 mm and −99.98% ideal flow (not a design method).'
    ),
}

META_3D = (
    'Uncalibrated Capillary & Calcite Crack-Closure Surface (Illustrative)',
    'X: Crack Aperture w_0 · Z: Catalyst Activity k_heal · Y: Uncalibrated Model Closure Surface',
)

ES_TRANSLATION = {
    'act1_title_es': 'Acto I — De la ceniza volcánica romana a las bacterias en el concreto',
    'title_es': (
        'Concreto Autocurativo Bacteriano y Cristalino: Imbibición Capilar de Lucas–Washburn, '
        'Precipitación de Calcita de Fick–Michaelis–Menten y Gemelos Digitales de Ondas Coda'
    ),
    'subtitle_es': (
        'Modelo explicativo que continúa los Folios E.01 y E.07, no un método de diseño '
        'estructural: cómo esporas de Bacillus (Jonkers et al. 2010) y aditivos cristalinos '
        '(Van Tittelboom & De Belie 2013) pueden sellar microfisuras; ninguna cifra debe usarse '
        'en una estructura real.'
    ),
    'why_es': (
        'Las fisuras de tensión en puentes, túneles y pilas marinas pueden dejar pasar agua y '
        'sales al acero donde reparar en seco es difícil.'
    ),
    'bridge_es': (
        'Monografía independiente de materiales civiles (E.01 -> E.09) sobre transporte capilar '
        'y mineralización de fisuras.'
    ),
    'plain_es': (
        'El concreto resiste compresión en puentes y túneles, pero la flexión abre fisuras '
        'delgadas. Por esas aberturas pueden entrar lluvia y sales hacia las varillas de acero. '
        'Inyectar resina a mano es costoso y podría cerrar carriles o exigir zonas húmedas. El '
        'concreto autocurativo incorpora bacterias latentes formadoras de mineral y lactato de '
        'calcio en la mezcla. Como la pasta fresca es muy alcalina, las esporas se resguardan en '
        'cápsulas porosas de arcilla expandida que esperan secas mientras la obra no se fisura. '
        'Cuando entra agua en una grieta fina, las esporas pueden germinar y depositar carbonato '
        'de calcio en las paredes. En inmersión se cerraron fisuras de casi medio milímetro, '
        'aunque su durabilidad en obra no está verificada. Esta página es una explicación '
        'educativa, no un método de diseño estructural, y ninguna cifra debe aplicarse en '
        'concreto real.'
    ),
    'deep_es': (
        'La succión de Lucas–Washburn (Lucas 1918, DOI 10.1007/BF01461107; Washburn 1921, DOI '
        '10.1103/PhysRev.17.273) moja la fisura en < 1 s; la calcita bacteriana en pH 12–13 toma '
        'semanas (Jonkers et al. 2010; Wiktor y Jonkers 2011). En placas lisas, Q ∝ w³ '
        '(Witherspoon et al. 1980, DOI 10.1029/WR016i006p01016): cerrar 94.0% de 0.30 mm baja el '
        'flujo 99.98%. Λ_ref ≈ 0.7034 mm y w_0 ≤ 0.45 mm son supuestos que recalcula '
        'verify_e09_washburn_calcite.py, no un método de diseño.'
    ),
    'act1_dropcap_es': (
        'Hace dos mil años, el arquitecto romano Vitruvio describió muelles construidos con '
        'mortero de ceniza volcánica de la bahía de Nápoles que endurecía bajo el agua marina '
        'sin deslavarse. El concreto reforzado moderno soporta grandes compresiones en puentes, '
        'túneles y muros costeros, pero la tensión abre fisuras finas que pueden dejar pasar '
        'agua y sales hacia el acero. En 2010, en la Universidad Tecnológica de Delft, el '
        'microbiólogo Hendrik Jonkers y su equipo mezclaron esporas bacterianas resistentes a los '
        'álcalis y lactato de calcio en pasta de concreto. El agua infiltrada en una fisura podía '
        'despertar esas esporas para precipitar carbonato de calcio sobre las paredes abiertas. '
        'Un año después, Virginie Wiktor y Hendrik Jonkers protegieron las esporas dentro de '
        'gránulos porosos de arcilla expandida. Todo en esta página es un modelo educativo '
        'explicativo, no un método de diseño estructural ni de materiales, y ninguna cifra puede '
        'usarse en una estructura real.'
    ),
    'act1_body_es': (
        'La succión capilar lleva agua a una microfisura (Lucas 1918, DOI 10.1007/BF01461107; '
        'Washburn 1921, DOI 10.1103/PhysRev.17.273). Jonkers et al. (2010, DOI '
        '10.1016/j.ecoleng.2008.12.036) probaron esporas de Bacillus en concreto, y Wiktor y '
        'Jonkers (2011, DOI 10.1016/j.cemconcomp.2011.03.012) las protegieron en arcilla '
        'expandida, cerrando hasta 0.46 milímetros en 100 días frente a 0.18 milímetros en '
        'controles. En placas lisas, el flujo escala con el cubo del ancho (Witherspoon et al. '
        '1980, DOI 10.1029/WR016i006p01016). Acoplar ondas coda (Snieder 2006, DOI '
        '10.1007/s00024-005-0026-6; Larose y Hall 2009, DOI 10.1121/1.3079771) es una propuesta '
        'no probada, no un método de diseño.'
    ),
    'act1_stakes_es': (
        'Sustituir concreto dañado implica emisiones: la calcinación global de cemento, sin '
        'combustible de horno, se estimó en 1.50 ± 0.12 Gt de CO₂ en 2018, cerca del 4% de las '
        'emisiones de combustibles fósiles (Andrew 2019, DOI 10.5194/essd-11-1675-2019). Las '
        'fisuras pueden dejar pasar cloruros al acero (De Muynck et al. 2010, DOI '
        '10.1016/j.ecoleng.2009.02.006) y reparar a mano exige acceso seco (Van Tittelboom y De '
        'Belie 2013, DOI 10.3390/ma6062182). El autosellado podría espaciar reparaciones, sin '
        'vida útil verificada ni estimada aquí.'
    ),
    'pullquote_es': (
        '"En el concreto bacteriano, el agua infiltrada puede despertar esporas latentes para '
        'depositar calcita en una fisura estrecha."'
    ),
    'act2_analogy_es': (
        'En un corte superficial con papel, plaquetas y fibrina cierran la herida desde ambos '
        'bordes. El concreto bacteriano usa la humedad de modo análogo cuando el agua capilar '
        'despierta esporas que depositan calcita en las paredes (Jonkers et al. 2010, DOI '
        '10.1016/j.ecoleng.2008.12.036). Dónde termina la analogía: el cemento carece de '
        'circulación, así que al agotarse el lactato o el oxígeno las grietas anchas podrían no '
        'cerrar.'
    ),
    'act2_plain_primer_es': (
        'En este simulador ajustas dos controles. La Apertura Inicial de Fisura recorre el ancho '
        'de una a ocho décimas de milímetro; las grietas finas cierran más en veintiocho días en '
        'el modelo y las anchas superan la reserva supuesta. La Actividad de Esporas y '
        'Catalizador escala la tasa entre cero punto cuatro y dos punto dos veces la base, '
        'mostrando la caída cúbica del flujo ideal.'
    ),
    'act2_intuition_es': (
        'Tratar w_0 como poro cilíndrico (r_eff = w_0 / 2) da '
        'z_cyl(t) = √(γ w_0 cos θ · t / [4μ]) (Lucas 1918, DOI 10.1007/BF01461107; Washburn '
        '1921, DOI 10.1103/PhysRev.17.273); una ranura plana usa 3μ, 2/√3 ≈ 1.1547 veces mayor. '
        'A 20 °C (γ = 0.0728 N/m, μ = 1.002 mPa·s, θ = 30°), w_0 = 0.30 mm moja 50 mm en '
        '0.53 s. En T = 28 d, las esporas forman calcita (Jonkers et al. 2010, DOI '
        '10.1016/j.ecoleng.2008.12.036; V_m = 36.93 cm³/mol). Con Λ_ref = 2 V_m J_max T '
        '(EDP espacial no resuelta aquí) y fracción libre w(t)/w_0, '
        'dw/dt = −(Λ_ref k_heal / [T w_0]) w da w_rem = w_0 exp(−Λ_ref k_heal / w_0) con '
        'Λ_ref = 0.25 ln(50/3) ≈ 0.7034 mm (no ajustada a datos). En 0.30 mm y 1.20×, '
        'w_rem = 0.018 mm (94.0%), bajando el flujo cúbico (Witherspoon et al. 1980, DOI '
        '10.1029/WR016i006p01016) a (0.06)³ = 2.16 × 10⁻⁴ (−99.98%), y S_model = 0.40 + '
        '0.60 η_seal marca 96.4%.'
    ),
    'act2_deepening_es': (
        'El poro alcalino (pH 12–13) y el cierre (< 1 µm) pueden dañar esporas sin cápsula '
        '(Jonkers et al. 2010, DOI 10.1016/j.ecoleng.2008.12.036; Van Tittelboom y De Belie '
        '2013, DOI 10.3390/ma6062182); la arcilla expandida las protege (Wiktor y Jonkers 2011, '
        'DOI 10.1016/j.cemconcomp.2011.03.012). Los aditivos cristalinos abióticos reaccionan '
        'con cemento sin hidratar (Van Tittelboom y De Belie 2013) y no se modelan aparte. La '
        'reacción requiere oxígeno y calcio (De Muynck et al. 2010, DOI '
        '10.1016/j.ecoleng.2009.02.006). La CWI resuelve Δv/v ~ 2 × 10⁻⁵ (Snieder 2006, DOI '
        '10.1007/s00024-005-0026-6; Larose y Hall 2009, DOI 10.1121/1.3079771); S_model es '
        'sólo ilustrativo.'
    ),
    'act4_human_ai_es': (
        'Continuando E.01 y E.07, una propuesta no probada uniría ondas coda (Larose y Hall '
        '2009, DOI 10.1121/1.3079771) con reacción-difusión en túneles (E.08) o muelles. '
        'Ecuaciones acopladas pueden explorarse en Dedalus (Burns et al. 2020, '
        'https://github.com/DedalusProject/dedalus, DOI 10.1103/PhysRevResearch.2.023068; no '
        'ejecutado aquí). Citas: Scite (Nicholson et al. 2021, DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening_es': (
        'Persisten límites de campo omitidos aquí (De Muynck et al. 2010, DOI '
        '10.1016/j.ecoleng.2009.02.006; Van Tittelboom y De Belie 2013, DOI 10.3390/ma6062182): '
        'menor tasa en frío, menor resistencia por cápsulas porosas, fisuración repetida y '
        'falta de ensayos marinos largos. Toda obra real exige laboratorio, normas e ingeniería '
        'con licencia.'
    ),
    'disc_body_es': (
        'Continuando E.01 y E.07, este modelo acopla calcita bacteriana (Jonkers et al. 2010, '
        'DOI 10.1016/j.ecoleng.2008.12.036; Wiktor y Jonkers 2011, DOI '
        '10.1016/j.cemconcomp.2011.03.012) con flujo cúbico: cierre 94.0% en 0.30 mm y flujo '
        '−99.98% (no es diseño).'
    ),
    'steps_es': [
        (
            'Etapa 1 (Imbibición capilar): A 20 °C, z_cyl(t) = √(γ w_0 cos θ · t / 4μ) para '
            'r_eff = w_0/2 moja 50 mm en 0.53 s (una ranura plana usa 3μ, razón 2/√3 ≈ 1.1547).'
        ),
        (
            'Etapa 2 (EDO en dos paredes): Con Λ_ref = 0.25 ln(50/3) ≈ 0.7034 mm en T = 28 d, '
            'dw/dt = −(Λ_ref k_heal / [T w_0]) w da w_rem = 0.018 mm (94.0%) en 0.30 mm, 1.20× '
            '(modelo educativo).'
        ),
        (
            'Etapa 3 (Flujo cúbico, Q ∝ w³): En placas lisas, (0.018/0.30)³ = 2.16 × 10⁻⁴ '
            '(−99.98%; −99.64% y cierre 84.7% en 0.45 mm). Las grietas reales son rugosas.'
        ),
        (
            'Etapa 4 (Ondas coda y sustituto): Las ondas coda podrían rastrear Δv/v (Snieder '
            '2006); el 96.4% viene de S_model = 0.40 + 0.60 η_seal, no de una medición.'
        ),
    ],
    'rules_es': [
        (
            'Modelo educativo, no un método de diseño estructural ni de concreto (ninguna cifra '
            'puede usarse en una estructura real): calcula '
            'z_cyl(t) = sqrt(gamma * w_0 * cos(theta) * t / (4 * mu)) frente a 3 * mu en ranura '
            'plana (razón 2 / sqrt(3) ≈ 1.1547).'
        ),
        (
            'Con Lambda_ref = 0.25 * ln(50 / 3) mm, evalúa '
            'w_rem = w_0 * exp(-Lambda_ref * k_heal / w_0), eta_seal = 1 - w_rem / w_0 y '
            '(w_rem / w_0)^3 (Witherspoon et al. 1980).'
        ),
        (
            'Etiqueta w_0 <= 0.375 * k_heal mm (0.45 mm a 1.20x, eta_seal ≈ 84.7%) y '
            'S_model = 0.40 + 0.60 * eta_seal como estimaciones educativas, no como límites '
            'normativos ni mediciones CWI.'
        ),
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Apertura): Con k_heal = 1.20×, mueve w_0 de 0.30 mm (94.0%, flujo '
            '−99.98%) pasando por 0.45 mm (84.7%, −99.64%) a 0.60 mm (75.5%, −98.53%).'
        ),
        (
            'Experimento 2 (Actividad): En w_0 = 0.30 mm, varía k_heal de 0.50× (69.0%, flujo '
            '−97.03%, sustituto 81.4%, fuera de 0.19 mm) a 2.00× (99.1%, −100.00%, 99.4%).'
        ),
        (
            'Experimento 3 (Etapas y verificador): Recorre las Etapas 1–4 y ejecuta '
            'skills/engineering/e09/verify_e09_washburn_calcite.py para comprobar 2/√3 y RK4.'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Coagulación de un corte y puenteo mineral',
        'analogy_sub': 'El agua puede despertar esporas que formen calcita en las paredes.',
        'force_a_title': 'Apertura inicial (w_0)',
        'force_a_sub': 'Fija rapidez capilar y ancho a puentear.',
        'force_b_title': 'Actividad catalítica (k_heal)',
        'force_b_sub': 'Escala el depósito simulado a 28 días.',
        'threshold_title': 'Ventana del modelo (w_0 ≤ 0.375 k_heal mm)',
        'threshold_pass': 'Dentro del modelo: cierre ≥ 84.7% (corte w³ ≥ 99.64%; 0.45 mm a 1.20×).',
        'threshold_fail': 'Fuera del modelo: fisura ancha deja mayor abertura residual.',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA E.09-A · FLUJO CÚBICO EN PLACAS LISAS (FOLIO E.01)',
        'body': (
            'En placas lisas Q ∝ w³ (Witherspoon et al. 1980, DOI 10.1029/WR016i006p01016): '
            'cerrar 94.0% deja 0.06³ = 2.16 × 10⁻⁴ de flujo ideal; las grietas reales son rugosas.'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA E.09-B · PROPUESTA DE ONDAS CODA',
        'body': (
            'La CWI mide cambios pequeños Δv/v (Snieder 2006, DOI 10.1007/s00024-005-0026-6; '
            'Larose y Hall 2009, DOI 10.1121/1.3079771); aquí es una propuesta no probada.'
        ),
    },
}
