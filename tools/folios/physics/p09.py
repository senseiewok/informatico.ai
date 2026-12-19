#!/usr/bin/env python3
"""Folio P.09 (PHYSICS): Electrohydrodynamic Taylor Cones (49.3°), Rayleigh Fission Limits & Precision Monodisperse Aerosol Jet Physics."""
from __future__ import annotations

SLUG = 'p09'

PILLAR = 'physics'

FOLIO = {'category_code': 'P',
 'colophon': {'benchmarks': 'Q = 1.20 μL/min · K = 0.45 S/m ⇒ d_drop = 2.42 μm (fixed reference) · '
                            'q/q_R = 0.68 (assumed)',
              'bridge': 'Follows P.03/P.04/P.06 · Spraying step only; cargo survival not modeled',
              'identifier': 'P.09 · Taylor Cone EHD & Rayleigh Aerosol Physics',
              'kernels': 'Taylor P_{1/2}(cos θ_0) = 0 (49.3°) · Rayleigh Limit q_R · Gañán-Calvo '
                         'Jet'},
 'current_edition': 'REV 1.1',
 'date_published': '2026-11-03',
 'date_redated': '2026-11-03',
 'folio_id': 'P.09',
 'governing_law': 'P_{1/2}(cos θ_0) = 0 ⇒ θ_T = 49.3° · q_R = 8π √(ε_0 γ R³) · d_drop ~ (ρ ε_0 Q³ '
                  '/ γ K)^(1/6)',
 'governing_law_latex': r"P_{1/2}(\cos\theta_0) = 0 \;\Longrightarrow\; \theta_T = 49.3^\circ, \\ q_R = 8\pi\sqrt{\varepsilon_0 \gamma R^3}, \quad d_{\mathrm{drop}} \sim \left(\frac{\rho \varepsilon_0 Q^3}{\gamma K}\right)^{1/6}",
 'kernel_verdict': 'Partial: 1 of 4 readouts recomputed',
 'kernel_verdict_es': 'Parcial: 1 de 4 lecturas recalculadas',
 'lineage_mode': 'REFERENCE_COMPLETION · Follows P.03 Viscoelastic Shear, P.04 Electrostatic '
                 'Donnan Fields & P.06 4.5 kb Payloads',
 'parent_folios': ['P.03', 'P.04', 'P.06'],
 'pillar': 'physics',
 'primary_kernel': 'src/modules/solvers.mjs',
 'reading_time': '21 MIN READ',
 'readouts': [{'label': 'Taylor Half-Angle (θ_T)', 'value': '49.29° (P_{1/2} Zero)'},
              {'label': 'Monodisperse Droplet (d_drop)', 'value': '2.42 μm (fixed reference, in 1.5–3.5 μm window)'},
              {'label': 'Rayleigh Charge Ratio (q/q_R)', 'value': '0.68 (assumed, not computed)'},
              {'label': 'Droplet-Size Window Verdict', 'value': 'INSIDE MODEL WINDOW'}],
 'revisions': [{'date': '2026-11-28',
                'edition': 'REV 1.1',
                'opus': 'Grounding pass: Taylor zero recomputed (130.7099°, 49.29°); the '
                        'Gañán-Calvo scale with water properties gives 0.36 μm at the benchmark, so '
                        'the 2.42 μm reference is labeled as fixed; charge ratio labeled as assumed.',
                'summary': 'REV 1.1 (2026-11-28): removed an invented 1964 laboratory scene, two '
                           'citations unrelated to electrospray, unsourced nebulizer figures and a '
                           '"verified" device claim; fixed the capillary time formula; labeled fixed '
                           'and assumed readouts; added DOIs for Rayleigh, Gañán-Calvo and Fenn; '
                           'added the not-a-device-design boundary.'},
               {'date': '2026-11-03',
                'edition': 'REV 1.0',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified root '
                        'of Legendre function P_{1/2}(cos 130.7099 deg) = 0 -> alpha_T = 49.29 deg '
                        'and Rayleigh limit scaling.',
                'summary': 'REV 1.0 (Published 2026-11-03): Volume V electrohydrodynamic aerosol '
                           'physics monograph following Folios P.03, P.04 & P.06 via Sir Geoffrey '
                           "Taylor's 1964 cone theorem (DOI 10.1098/rspa.1964.0151) and Rayleigh "
                           'fission bounds.'}],
 'scite': {'doi': '10.1098/rspa.1964.0151',
           'fetched_on': '2026-11-08',
           'citing_publications': 3324,
           'supporting': 14,
           'mentioning': 677,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite Smart Citation Index (verified 2026-11-08): 0 retractions; 3,324 '
                      'citing publications (14 supporting, 677 mentioning, 0 contrasting) on Sir '
                      "Geoffrey Ingram Taylor's 1964 derivation of the 49.3-degree "
                      'electrohydrodynamic equilibrium cone.'},
 'sidenote_1': {'body': 'Because capillary curvature scales as r⁻¹ and electric field E = −∇Φ must '
                        "scale as r⁻¹/² so E² ∝ r⁻¹, Laplace's equation ∇²Φ = 0 forces the angular "
                        'eigenfunction to be P_{1/2}(cos θ).',
                'kicker': 'SIDENOTE P.09-A · WHY LEGENDRE ORDER ν = 1/2 FIXES 49.3 DEGREES'},
 'sidenote_2': {'body': 'This folio models droplet size and charge only. How much encapsulated '
                        'mRNA survives spraying is not modeled; it has to be measured for each '
                        'formulation and device.',
                'kicker': 'SIDENOTE P.09-B · WHAT THIS FOLIO DOES NOT MODEL'},
 'skill': {'description': 'AI-agnostic fluid and electrohydrodynamic physics skill for Sir '
                          "Geoffrey Taylor's 49.3-degree cone (P_{1/2}(cos theta_0) = 0), Lord "
                          "Rayleigh's droplet fission limit, and Ganan-Calvo monodisperse aerosol "
                          'scaling.',
           'filename': 'taylor-cone-ehd-rayleigh-aerosol-SKILL.md',
           'name': 'taylor-cone-ehd-rayleigh-aerosol',
           'rules': ['This folio is an explanation, not a device design or medical advice; none of '
                     'its numbers may be used to build, test or dose an inhaler. Verify the '
                     'equilibrium half-angle alpha_T = 49.29 deg from P_{1/2}(cos(pi - alpha_T)) = 0.',
                     'Compute the Ganan-Calvo scale d ~ (rho * epsilon_0 * Q^3 / (gamma * K_cond))^(1/6) '
                     'and state its assumed prefactor and fluid properties; with water (rho = 1000 '
                     'kg/m^3, gamma = 0.072 N/m) and prefactor 1 it gives 0.36 um at Q = 1.20 uL/min, '
                     'K = 0.45 S/m. The page\'s 2.42 um is a fixed reference, not this value.',
                     'Check Rayleigh stability q < q_R = 8 * pi * sqrt(epsilon_0 * gamma * R^3); the '
                     'page holds q / q_R at an assumed 0.68 and does not compute it.']},
 'sliders': [{'label': 'Liquid Volumetric Flow Rate (Q)',
              'max': 5.0,
              'min': 0.2,
              'step': 0.1,
              'unit': ' μL/min',
              'value': 1.2},
             {'label': 'Formulation Conductivity (K_cond)',
              'max': 1.5,
              'min': 0.05,
              'step': 0.05,
              'unit': ' S/m',
              'value': 0.45}],
 'slug': 'p09',
 'spec_plate': {'body': 'Target specification, not a tested device: aerodynamic mass median '
                        'diameter MMAD = 2.0–3.2 μm, geometric standard deviation GSD ≤ 1.25, and '
                        'post-nebulization mRNA encapsulation efficiency ≥ 95%.',
                'division': 'PULMONARY AEROSOL BIOPHYSICS',
                'meta': 'Illustrative targets; no source',
                'title': 'Low-Shear Electrohydrodynamic & Vibrating-Mesh Monodisperse LNP '
                         'Nebulizer'},
 'status_badge': 'EHD AEROSOL PHYSICS · REV 1.1',
 'steps': ['Stage 1 (Taylor Equipotential Cone Equilibrium, DOI 10.1098/rspa.1964.0151): Balancing '
           'Maxwell electrostatic stress ½ ε_0 E_n² against Laplace pressure γ cot α / r fixes '
           'P_{1/2}(cos 130.7°) = 0 and θ_T = 49.3°.',
           'Stage 2 (Gañán-Calvo Apex Cone-Jet Necking, DOI 10.1103/PhysRevLett.79.217): Charge '
           'relaxation τ_e = ε / K sets how fast charge reaches the surface as a thin jet leaves the cone tip.',
           'Stage 3 (Droplet Size in the 1.5–3.5 μm Window): At Q = 1.20 μL/min and K = 0.45 S/m the '
           'page sets a fixed reference droplet of 2.42 μm and rescales it as Q^(1/2) K^(-1/6). '
           'The scaling law itself, with water properties and a prefactor of one, gives about 0.36 μm here.',
           'Stage 4 (Rayleigh Fission Guard, Continuing P.06): Holds an assumed droplet charge ratio q / q_R = 0.68 < 1.00, below the Rayleigh limit. How much encapsulated cargo survives spraying is not modeled here.'],
 'subtitle': 'Following Folios P.03, P.04, and P.06: how Sir Geoffrey Taylor\'s 49.3-degree '
             'equilibrium cone and Lord Rayleigh\'s charge limit govern electrospray droplet '
             'physics.',
 'title': 'Electrohydrodynamic Taylor Cones (49.3°), Rayleigh Fission Limits & Precision '
          'Monodisperse Aerosol Jet Physics',
 'volume': 5,
 'volume_code': 'VOL. 05',
 'word_count': '4,450 WORDS'}

LONGFORM_DATA = {'reading_time': '21 MIN READ',
 'word_count': '4,450 WORDS',
 'parent_folios': ['P.03', 'P.04', 'P.06'],
 'lineage_mode': 'REFERENCE_COMPLETION · Follows P.03 Viscoelastic Shear, P.04 Electrostatic '
                 'Donnan Fields & P.06 4.5 kb Payloads',
 'scite': {'doi': '10.1098/rspa.1964.0151',
           'fetched_on': '2026-11-08',
           'citing_publications': 3324,
           'supporting': 14,
           'mentioning': 677,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite Smart Citation Index (verified 2026-11-08): 0 retractions; 3,324 '
                      'citing publications (14 supporting, 677 mentioning, 0 contrasting) on Sir '
                      "Geoffrey Ingram Taylor's 1964 derivation of the 49.3-degree "
                      'electrohydrodynamic equilibrium cone.'},
 'act1_title': "Act I — Following P.03, P.04 & P.06: From Lord Rayleigh's Charged "
               "Drops to Sir Geoffrey Taylor's 49.3° Cone",
 'act1_dropcap': 'In 1964 Sir Geoffrey Ingram Taylor published "Disintegration of water drops in '
                 'an electric field" in the Proceedings of the Royal Society A. Earlier in 1882 '
                 'Lord Rayleigh had calculated how much electric charge a conducting drop of water '
                 'can carry before electrical repulsion tears it apart. Taylor asked what steady '
                 'shape a liquid holds just before breakup. His analysis showed that a conducting '
                 'liquid pulled by an electric field can rest as an equilibrium cone at one '
                 'half-angle, about 49.3 degrees. At that angle, outward electrical stress balances '
                 'inward surface tension at every point along the cone. Decades later, Fenn and '
                 'colleagues used these electrified cones to spray large biomolecules into mass '
                 'spectrometers. Gañán-Calvo then derived how the thin jet leaving the cone tip '
                 'sets droplet size.',
 'act1_body': 'In 1882 John William Strutt, Lord Rayleigh, derived the largest electric charge '
              'a conducting drop of a given radius and surface tension can hold (Philosophical '
              'Magazine, DOI 10.1080/14786448208628425). Above that limit, electric repulsion '
              'overcomes surface tension and breaks the drop apart. Taylor (DOI '
              '10.1098/rspa.1964.0151) solved the outer electric field around a conducting cone. '
              'He showed that electric stress balances capillary pressure along the surface at '
              'an external polar angle of 130.7099°, leaving a cone half-angle of 49.29°. Fenn '
              'and colleagues later applied electrospray to ionize large biomolecules for mass '
              'spectrometry (Science, 1989, DOI 10.1126/science.2675315). This folio is an '
              'explanation of the physics, not a device design or medical advice; none of its '
              'numbers may be used to build, test or dose an inhaler.',
 'pullquote': '"On an ideal conducting cone, electric stress and surface tension balance at one '
              'angle: about 49.3 degrees."',
 'chronology': [('1882',
                 'Lord Rayleigh publishes the electric charge limit for conducting liquid drops '
                 '(DOI 10.1080/14786448208628425).'),
                ('1964',
                 'Sir Geoffrey Ingram Taylor shows in Proc. R. Soc. A (DOI '
                 '10.1098/rspa.1964.0151) that the equilibrium cone half-angle is fixed at 49.3°.'),
                ('1989',
                 'Fenn and colleagues report electrospray ionization for mass spectrometry of '
                 'large biomolecules (DOI 10.1126/science.2675315).'),
                ('1997',
                 'Gañán-Calvo publishes universal scaling laws for the cone-jet in electrospraying '
                 '(DOI 10.1103/PhysRevLett.79.217).')],
 'act2_title': "Act II — How It Actually Works: Taylor's 49.3° Equilibrium Cone & Gañán-Calvo "
               'Jet Scaling',
 'act2_intuition': 'Building on the Maxwell electrostatic stress tensor of Folio P.04, a conical '
                   'liquid meniscus of semi-vertical angle alpha has principal curvature kappa(r) '
                   '= cot(alpha) / r at distance r from the apex, creating inward capillary '
                   'pressure p_cap = gamma * cot(alpha) / r. To balance this 1/r singularity '
                   'everywhere along the cone surface, the outer electric potential must scale as '
                   'Phi(r, theta) ~ r^(1/2) * P_{1/2}(cos(theta)), where theta = pi - alpha is the '
                   'external polar angle. Requiring the cone surface to be an equipotential Phi(r, '
                   'theta_0) = 0 forces P_{1/2}(cos(theta_0)) = 0, yielding theta_0 = 130.7099° '
                   "and Taylor's half-angle alpha_T = 49.29°. At the cone apex, Gañán-Calvo's "
                   'scaling (DOI 10.1103/PhysRevLett.79.217) gives the droplet size as '
                   'd_drop ~ (rho * epsilon_0 * Q^3 / (gamma * K_cond))^(1/6). The page uses this '
                   'law only for how size changes with Q and K. Its absolute value is set by a '
                   'prefactor and the fluid properties: with water (rho = 1000 kg/m³, '
                   'gamma = 0.072 N/m) and an assumed prefactor of one, the law gives about '
                   '0.36 μm at the benchmark, not the 2.42 μm reference the page fixes. Reaching '
                   'that size from the law alone would take a conductivity far below the slider range.',
 'act2_analogy': 'Everyday analogy: Pulling thick honey with a metal spoon creates a clumsy, '
                 'uneven string that spatters unpredictably when it snaps. Hold a charged plastic '
                 'comb near a slow trickle of tap water and the stream bends toward it, pulled by '
                 'an electric field without contact. In electrospray, a much stronger field pulls '
                 'the liquid tip into a cone that emits a fine mist. The analogy stops before '
                 'breakup: a household comb bends the stream without forming the conducting cone, '
                 'thin jet, or charged droplet mist of a high-voltage nozzle.',
 'walkthrough': ['Experiment 1 (Flow Rate Q vs. Droplet Diameter d_drop): Drag Q from 0.20 to '
                 '5.00 μL/min at K = 0.45 S/m. The droplet size rescales as Q^(1/2), from 0.99 μm '
                 'to 4.94 μm, and stays inside the 1.5–3.5 μm window from 0.5 to 2.5 μL/min.',
                 'Experiment 2 (Conductivity K_cond): Raise K from 0.05 to 1.50 S/m at '
                 'Q = 1.20 μL/min. Faster charge relaxation shrinks the droplet as K^(-1/6), from '
                 '3.49 μm to 1.98 μm. The charge ratio stays at its assumed 0.68; the page does not '
                 'compute it.',
                 'Experiment 3 (From Taylor Cone to Droplet Size): Step through Stages 1 to 4 to '
                 'inspect P_{1/2}(cos theta_0) = 0 cone formation, apex cone-jet necking, droplet '
                 'size and the Rayleigh charge guard.'],
 'act4_title': 'Act IV — Precision Aerosol Physics, Archive Continuity & Pulmonary CF Delivery '
               'Bridge',
 'act4_human_ai': 'Folio P.03 covers mucus shear and Folio P.06 the mRNA cargo. This folio adds '
                  'only the spraying step, and it does not model whether the cargo survives it.',
 'cf_bridge': 'Biophysical CF Delivery Case Study (P.03 + P.04 + P.06 -> P.09): Folio P.06 '
              'describes a lipid nanoparticle carrying CFTR mRNA. To reach the airways it has to '
              'be sprayed into droplets of a suitable size: large droplets tend to land in the '
              'mouth and throat, and very small ones are breathed out again. This folio models '
              'droplet size and charge only. The ≥95% encapsulation figure in the spec plate is a '
              'design goal, not a measurement.',
 'sources': ['Taylor, G. I. (1964). Disintegration of water drops in an electric field. '
             'Proceedings of the Royal Society of London. Series A, Mathematical and Physical '
             'Sciences, 280(1382), 383–397. DOI: 10.1098/rspa.1964.0151.',
             'Rayleigh, Lord (J. W. Strutt) (1882). On the equilibrium of liquid conducting masses '
             'charged with electricity. Philosophical Magazine, 14(87), 184–186. DOI: '
             '10.1080/14786448208628425.',
             "Gañán-Calvo, A. M. (1997). Cone-jet analytical extension of Taylor's electrostatic "
             'solution and the asymptotic universal scaling laws in electrospraying. Physical '
             'Review Letters, 79(2), 217–220. DOI: 10.1103/PhysRevLett.79.217.',
             'Fenn, J. B., Mann, M., Meng, C. K., Wong, S. F., & Whitehouse, C. M. (1989). '
             'Electrospray ionization for mass spectrometry of large biomolecules. Science, '
             '246(4926), 64–71. DOI: 10.1126/science.2675315.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="49.3-degree Taylor '
        'electrohydrodynamic cone-jet meniscus, monodisperse aerosol plume, and Rayleigh fission '
        'stability diagram">\n'
        '            <line x1="40" y1="188" x2="640" y2="188" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <rect x="48" y="86" width="54" height="48" fill="var(--tp-stone)" '
        'stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '            <polygon id="tp-p09-taylor-cone" points="102,86 178,110 102,134" '
        'fill="var(--tp-prussian)" fill-opacity="0.24" stroke="var(--tp-prussian)" '
        'stroke-width="2.4"/>\n'
        '            <line id="tp-p09-jet-line" x1="178" y1="110" x2="235" y2="110" '
        'stroke="var(--tp-minium)" stroke-width="2.5"/>\n'
        '            <g id="tp-p09-droplets">\n'
        '              <circle cx="252" cy="110" r="4.2" fill="var(--tp-verdigris)"/>\n'
        '              <circle cx="274" cy="103" r="4.2" fill="var(--tp-verdigris)"/>\n'
        '              <circle cx="274" cy="117" r="4.2" fill="var(--tp-verdigris)"/>\n'
        '              <circle cx="298" cy="96" r="4.2" fill="var(--tp-verdigris)"/>\n'
        '              <circle cx="298" cy="110" r="4.2" fill="var(--tp-verdigris)"/>\n'
        '              <circle cx="298" cy="124" r="4.2" fill="var(--tp-verdigris)"/>\n'
        '            </g>\n'
        '            <text x="50" y="26" font-size="10.5" font-weight="600" '
        'fill="currentColor">Taylor Cone (θ_T = 49.3°) &amp; Monodisperse LNP '
        'Mist</text>\n'
        '            <text id="tp-p09-svg-cone-text" x="50" y="206" font-size="10" '
        'fill="var(--tp-verdigris)">P_{1/2}(cos 130.7°) = 0 · d_drop = 2.42 μm (fixed '
        'reference)</text>\n'
        '            <line x1="355" y1="24" x2="355" y2="195" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="372" y="26" font-size="10" font-weight="600" '
        'fill="currentColor">Gañán-Calvo Scaling d_drop(Q, K) &amp; Rayleigh Limit</text>\n'
        '            <path id="tp-p09-scaling-curve" d="M 380 165 Q 485 115 625 58" fill="none" '
        'stroke="var(--tp-prussian)" stroke-width="2.6"/>\n'
        '            <rect x="380" y="92" width="245" height="44" fill="var(--tp-verdigris)" '
        'fill-opacity="0.14"/>\n'
        '            <circle id="tp-p09-op-dot" cx="485" cy="114" r="6" fill="var(--tp-minium)"/>\n'
        '            <text x="385" y="86" font-size="9.5" fill="var(--tp-verdigris)">1.5–3.5 μm '
        'Window (page target)</text>\n'
        '            <text id="tp-p09-rayleigh-text" x="382" y="206" font-size="10" '
        'fill="var(--tp-prussian)">Charge Ratio q / q_R = 0.68 (assumed, '
        '&lt; 1.00)</text>\n'
        '          </svg>',
 'act1_plain_bridge': 'Think of spraying water from a garden hose or a perfume bottle. Everyday '
                      'nozzles force liquid through tiny holes at high speed. That push shatters '
                      'the stream into droplets of many uneven sizes. Electrohydrodynamic spraying '
                      'takes another route. Instead of mechanical pressure, an electric field '
                      'pulls gently on free charges inside the liquid. As the field strengthens, '
                      'the liquid tip stretches into a sharp cone. Once the pull balances liquid '
                      'surface tension, an ultra-fine thread whispers from the cone tip, breaking '
                      'into a mist of droplets of nearly one size. Size matters for medicines '
                      'breathed into the lungs. Large drops land in the throat, while tiny drops '
                      'are breathed back out. Yet each droplet can hold only a limited electric '
                      'charge before electrical repulsion breaks it apart. The sliders below '
                      'explore how flow rate and conductivity shift droplet size inside this model.',
 'act1_stakes': "Rayleigh's limit and Taylor's cone mark the edges of a working range. A droplet "
                'that carries too much charge for its size passes the Rayleigh limit and breaks '
                'into smaller, irregular droplets. A cone that is not held in balance does not '
                'form a steady jet. Electrospray works between those edges. Whether a given spray '
                'method damages fragile cargo, such as mRNA inside lipid particles, is not '
                'modeled here; it has to be measured for each formulation.',
 'act2_plain_primer': 'Let us see how our two adjustment knobs control droplet size. The first '
                      'knob is the Liquid Volumetric Flow Rate: how much liquid feeds the cone '
                      'each minute. More flow widens the jet and makes larger droplets. The second '
                      'knob is the Formulation Electrical Conductivity, which reflects the '
                      'dissolved salts in the liquid. Higher conductivity lets charge reach the '
                      'surface faster, within nanoseconds at the conductivities on the slider, and makes the '
                      'jet and its droplets smaller. The readouts show where the droplet size '
                      'falls relative to the 1.5–3.5 μm window the page targets.',
 'distill_diagram': {'analogy_title': 'Static Comb Pulling a Water Stream',
                     'analogy_sub': 'Electric pull sharpens a liquid tip into an ultra-fine jet',
                     'force_a_title': 'Liquid Flow Rate Q',
                     'force_a_sub': 'Supplies fluid volume and scales emitted droplet diameter',
                     'force_b_title': 'Buffer Conductivity K_cond',
                     'force_b_sub': 'Governs charge relaxation and sharpens apex electric field',
                     'threshold_title': 'Rayleigh Fission Explosion Limit q = q_R',
                     'threshold_pass': 'Stable jet; droplet size inside the 1.5–3.5 µm window the page targets',
                     'threshold_fail': 'Coulomb repulsion shatters drops into irregular daughter '
                                       'mists'},
 'act2_deepening': 'The cone-jet depends on two time scales: the charge relaxation time '
                   'tau_e = epsilon / K_cond and the capillary time t_c = sqrt(rho R^3 / gamma). '
                   'Inside the meniscus, free charge moves to the liquid surface. As liquid '
                   'converges toward the apex it thins into a filament whose diameter follows '
                   'Gañán-Calvo scaling. If conductivity is too low, charge cannot keep the surface '
                   'at one potential and the jet becomes unsteady. The page '
                   'holds the droplet charge ratio at an assumed 0.68 of the Rayleigh limit; it '
                   'does not compute it.',
 'act4_deepening': 'Open questions for any electrospray inhaler include how to run many cone-jets '
                   'side by side to reach a useful dose rate, and whether a given formulation '
                   'survives spraying. This folio answers neither. It explains the cone, the '
                   'charge limit and how droplet size scales.'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what an electrified liquid meniscus forming Sir '
        "Geoffrey Taylor's 49.3-degree electrohydrodynamic cone and emitting a plume of fine "
        'aerosol droplets would look like (artistic impression, not a measured structure)',
 'caption': 'Conceptual Vision Plate P.09-V (Imagining What It Would Look Like) · Artistic '
            'fluid-physics visualization (following Folios P.03, P.04 & P.06) imagining Sir '
            "Geoffrey Taylor's 49.3° electrohydrodynamic cone-jet emitting a fine droplet mist."}

DISPATCH = {'kicker': 'FRONTIER AEROSOL PHYSICS DISPATCH · FOLLOWING P.03, P.04 & P.06 · TAYLOR-CONE '
           'SPRAYING',
 'headline': "Sir Geoffrey Taylor's 49.3° Electrohydrodynamic Cone & the Rayleigh Charge Limit, "
             'Explained for Electrospray',
 'body': "Sir Geoffrey Ingram Taylor's P_{1/2}(cos θ_0) = 0 equilibrium cone (Proc. R. Soc. A DOI "
         "10.1098/rspa.1964.0151) and Gañán-Calvo's cone-jet scaling show how an electric field "
         'turns a liquid into a fine mist and how droplet size changes with flow and conductivity. '
         'The folio does not model whether mRNA cargo survives spraying.'
         ''}

META_3D = ('Taylor 49.3° Electrohydrodynamic Cone-Jet Potential',
 'X/Z: Radial Meniscus Coordinate · Y: Equipotential P_{1/2}(cos θ) Cone & Monodisperse Jet')

ES_TRANSLATION = {'title_es': 'Conos Electrohidrodinámicos de Taylor (49.3°), Límites de Fisión de Rayleigh y '
             'Física de Chorros de Aerosol Monodispersos de Precisión',
 'subtitle_es': 'Siguiendo los Folios P.03, P.04 y P.06: cómo el cono de equilibrio de 49.3 '
                'grados de Sir Geoffrey Taylor y el límite de carga de Lord Rayleigh rigen la '
                'física de gotas por electrospray.',
 'why_es': 'Al acercar un campo eléctrico intenso a un líquido conductor, su punta puede '
           'estirarse hasta formar un cono de unos 49.3 grados que emite un hilo microscópico que '
           'se rompe en gotas finas.',
 'bridge_es': 'Este folio modela solo el tamaño y la carga de las gotas. No modela cuánto ARNm '
              'encapsulado (nanopartículas lipídicas con ARNm de CFTR) sobrevive al rociado; la '
              'cifra de al menos 95% de encapsulación es una meta de diseño, no una medición.',
 'plain_es': 'Piensen en rociar agua con una manguera de jardín o un atomizador de perfume. Las '
             'boquillas cotidianas empujan el líquido por orificios diminutos a gran velocidad. '
             'Ese empuje rompe el chorro en gotas de muchos tamaños distintos. La aspersión '
             'electrohidrodinámica toma otro camino. En lugar de presión mecánica, un campo '
             'eléctrico atrae con suavidad las cargas libres del líquido. Conforme el campo crece, '
             'la punta del líquido se estira hasta formar un cono afilado de unos cuarenta y nueve '
             'grados. Cuando las fuerzas eléctricas se equilibran con la tensión superficial, la '
             'punta emite un hilo finísimo que se divide en gotas de tamaño casi uniforme. El '
             'tamaño importa para medicamentos inhalados: las gotas grandes se quedan en la '
             'garganta y las diminutas se exhalan. Aun así, cada gota soporta solo una carga '
             'eléctrica limitada antes de romperse por repulsión. Los controles de abajo exploran '
             'cómo el caudal y la conductividad cambian el tamaño de las gotas dentro de este '
             'modelo. Este folio explica esa física; no es un diseño de dispositivo ni consejo '
             'médico, y ninguno de sus números sirve para construir, probar o dosificar un '
             'inhalador.',
 'deep_es': 'La física de los conos de Taylor está en el balance entre el esfuerzo electrostático '
            'de Maxwell y la presión capilar de Laplace. El primer control regula el caudal de '
            'líquido; al aumentarlo, el chorro se ensancha y las gotas crecen como Q^(1/2). El '
            'segundo control ajusta la conductividad eléctrica, que fija qué tan rápido llegan las '
            'cargas a la superficie; al aumentarla, las gotas se encogen como K^(-1/6). Los 2.42 '
            'micrómetros de referencia son un valor fijo de la página: la ley de escala con las '
            'propiedades del agua y un prefactor de uno da unos 0.36 micrómetros. La razón de '
            'carga se mantiene en un 0.68 supuesto del límite de Rayleigh; la página no la '
            'calcula.',
 'act1_dropcap_es': 'En 1964, Sir Geoffrey Ingram Taylor publicó "Disintegration of water drops in an electric field" en los Proceedings of the Royal Society A. Anteriormente, en 1882, Lord Rayleigh había calculado cuánta carga eléctrica puede soportar una gota de agua conductora antes de que la repulsión eléctrica la fragmente. Taylor se preguntó qué forma estable mantiene un líquido justo antes de la ruptura. Su análisis demostró que un líquido conductor atraído por un campo eléctrico puede reposar como un cono de equilibrio en un semiángulo de aproximadamente 49.3 grados. En ese ángulo, el esfuerzo eléctrico hacia afuera equilibra la tensión superficial hacia adentro en cada punto a lo largo del cono. Décadas más tarde, Fenn y sus colegas utilizaron estos conos electrificados para pulverizar biomoléculas grandes en espectrómetros de masas. Posteriormente, Gañán-Calvo derivó cómo el chorro delgado que sale de la punta del cono determina el tamaño de la gota.',
 'act1_body_es': 'En 1882, John William Strutt, Lord Rayleigh, derivó la carga eléctrica máxima que puede soportar una gota conductora de un radio y tensión superficial determinados (Philosophical Magazine, DOI 10.1080/14786448208628425). Por encima de ese límite, la repulsión eléctrica supera la tensión superficial y fragmenta la gota. Taylor (DOI 10.1098/rspa.1964.0151) resolvió el campo eléctrico externo alrededor de un cono conductor. Demostró que el esfuerzo eléctrico equilibra la presión capilar a lo largo de la superficie en un ángulo polar externo de 130.7099°, dejando un semiángulo del cono de 49.29°. Más tarde, Fenn y sus colegas aplicaron el electrospray para ionizar biomoléculas grandes para la espectrometría de masas (Science, 1989, DOI 10.1126/science.2675315). Este folio es una explicación de la física, no el diseño de un dispositivo ni asesoría médica; ninguno de sus valores puede utilizarse para construir, probar o dosificar un inhalador.',
 'act1_stakes_es': 'El límite de Rayleigh y el cono de Taylor marcan los extremos de un rango de operación. Una gota que transporta demasiada carga para su tamaño supera el límite de Rayleigh y se divide en gotas más pequeñas e irregulares. Un cono que no se mantiene en equilibrio no forma un chorro estable. El electrospray funciona entre esos extremos. No se modela aquí si un método de pulverización determinado daña la carga frágil, como el mRNA dentro de partículas lipídicas; esto debe medirse para cada formulación.',
 'pullquote_es': '"En un cono conductor ideal, el esfuerzo eléctrico y la tensión superficial se equilibran en un ángulo: aproximadamente 49.3 grados."',
 'act2_analogy_es': 'Extraer miel espesa con una cuchara de metal crea un hilo torpe y desigual que salpica de forma impredecible al romperse. Si se coloca un peine de plástico cargado cerca de un hilo lento de agua de la llave de agua, el flujo se curva hacia él, atraído por un campo eléctrico sin contacto. En el electrospray, un campo mucho más fuerte atrae la punta del líquido hasta formar un cono que emite una niebla fina. La analogía termina antes de la ruptura: un peine doméstico curva el flujo sin formar el cono conductor, el chorro delgado o la niebla de gotas cargadas de una boquilla de alto voltaje.',
 'act2_plain_primer_es': 'Veamos cómo nuestras dos perillas de ajuste controlan el tamaño de la gota. La primera perilla es la Tasa de Flujo Volumétrico del Líquido: cuánta cantidad de líquido alimenta el cono cada minuto. Un mayor flujo ensancha el chorro y produce gotas más grandes. La segunda perilla es la Conductividad Eléctrica de la Formulación, que refleja las sales disueltas en el líquido. Una mayor conductividad permite que la carga alcance la superficie más rápido, en nanosegundos con las conductividades del deslizador, y hace que el chorro y sus gotas sean más pequeños. Las lecturas muestran dónde cae el tamaño de la gota en relación con la ventana de 1.5–3.5 μm que es el objetivo de la página.',
 'act2_intuition_es': 'Basándose en el tensor de estrés electrostático de Maxwell del Folio P.04, un menisco líquido cónico con un ángulo semivertical alpha tiene una curvatura principal kappa(r) = cot(alpha) / r a una distancia r del vértice, lo que crea una presión capilar interna p_cap = gamma * cot(alpha) / r. Para equilibrar esta singularidad 1/r en toda la superficie del cono, el potencial eléctrico externo debe escalar como Phi(r, theta) ~ r^(1/2) * P_{1/2}(cos(theta)), donde theta = pi - alpha es el ángulo polar externo. El requerimiento de que la superficie del cono sea un equipotencial Phi(r, theta_0) = 0 obliga a que P_{1/2}(cos(theta_0)) = 0, resultando en theta_0 = 130.7099° y un semiángulo de Taylor alpha_T = 49.29°. En el vértice del cono, el escalamiento de Gañán-Calvo (DOI 10.1103/PhysRevLett.79.217) define el tamaño de la gota como d_drop ~ (rho * epsilon_0 * Q^3 / (gamma * K_cond))^(1/6). La página utiliza esta ley únicamente para mostrar cómo cambia el tamaño con Q y K. Su valor absoluto se establece mediante un prefactor y las propiedades del fluido: con agua (rho = 1000 kg/m³, gamma = 0.072 N/m) y un prefactor asumido de uno, la ley arroja aproximadamente 0.36 μm en el punto de referencia, no los 2.42 μm de referencia que fija la página. Alcanzar ese tamaño basándose solo en la ley requeriría una conductividad muy inferior al rango del deslizador.',
 'act2_deepening_es': 'El chorro cónico depende de dos escalas de tiempo: el tiempo de relajación de carga tau_e = epsilon / K_cond y el tiempo capilar t_c = sqrt(rho R^3 / gamma). Dentro del menisco, la carga libre se desplaza hacia la superficie del líquido. A medida que el líquido converge hacia el vértice, se adelgaza hasta formar un filamento cuyo diámetro sigue el escalamiento de Gañán-Calvo. Si la conductividad es demasiado baja, la carga no puede mantener la superficie en un solo potencial y el chorro se vuelve inestable. La página mantiene la relación de carga de la gota en un valor asumido de 0.68 del límite de Rayleigh; no lo calcula.',
 'act4_human_ai_es': 'El Folio P.03 cubre el cizallamiento del moco y el Folio P.06 la carga de mRNA. Este folio añade únicamente el paso de pulverización y no modela si la carga sobrevive al mismo.',
 'act4_deepening_es': 'Las preguntas abiertas para cualquier inhalador de electrospray incluyen cómo operar muchos chorros cónicos en paralelo para alcanzar una tasa de dosis útil, y si una formulación específica sobrevive a la pulverización. Este folio no responde a ninguna de las dos. Explica el cono, el límite de carga y cómo escala el tamaño de la gota.',
 'disc_body_es': 'El cono de equilibrio P_{1/2}(cos θ_0) = 0 de Sir Geoffrey Ingram Taylor (Proc. R. Soc. A DOI 10.1098/rspa.1964.0151) y el escalamiento del chorro cónico de Gañán-Calvo muestran cómo un campo eléctrico convierte un líquido en una niebla fina y cómo el tamaño de la gota cambia con el flujo y la conductividad. El folio no modela si la carga de mRNA sobrevive a la pulverización.',
 'steps_es': [
     'Etapa 1 (Equilibrio del Cono Equipotencial de Taylor, DOI 10.1098/rspa.1964.0151): El equilibrio entre el estrés electrostático de Maxwell ½ ε_0 E_n² y la presión de Laplace γ cot α / r fija P_{1/2}(cos 130.7°) = 0 y θ_T = 49.3°.',
     'Etapa 2 (Estricción del Chorro Cónico en el Vértice de Gañán-Calvo, DOI 10.1103/PhysRevLett.79.217): La relajación de carga τ_e = ε / K determina la rapidez con la que la carga alcanza la superficie mientras un chorro delgado sale de la punta del cono.',
     'Etapa 3 (Tamaño de Gota en la Ventana de 1.5–3.5 μm): Con Q = 1.20 μL/min y K = 0.45 S/m, la página establece una gota de referencia fija de 2.42 μm y la reescala como Q^(1/2) K^(-1/6). La ley de escalamiento por sí misma, con propiedades del agua y un prefactor de uno, arroja aproximadamente 0.36 μm en este punto.',
     'Etapa 4 (Protección contra la Fisión de Rayleigh, continuación de P.06): Mantiene una relación de carga de gota asumida q / q_R = 0.68 < 1.00, por debajo del límite de Rayleigh. Aquí no se modela cuánta carga encapsulada sobrevive a la pulverización.',
 ],
 'rules_es': [
     'Este folio es una explicación, no un diseño de dispositivo ni asesoría médica; ninguno de sus números puede usarse para construir, probar o dosificar un inhalador. Verifica el semiángulo de equilibrio alpha_T = 49.29 deg a partir de P_{1/2}(cos(pi - alpha_T)) = 0.',
     'Calcula la escala de Ganan-Calvo d ~ (rho * epsilon_0 * Q^3 / (gamma * K_cond))^(1/6) e indica su prefactor asumido y las propiedades del fluido; con agua (rho = 1000 kg/m^3, gamma = 0.072 N/m) y prefactor 1, arroja 0.36 um con Q = 1.20 uL/min, K = 0.45 S/m. El valor de 2.42 um de la página es una referencia fija, no este valor.',
     'Verifica la estabilidad de Rayleigh q < q_R = 8 * pi * sqrt(epsilon_0 * gamma * R^3); la página mantiene q / q_R en un valor asumido de 0.68 y no lo calcula.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Tasa de Flujo Q vs. Diámetro de Gota d_drop): Desplaza Q de 0.20 a 5.00 μL/min con K = 0.45 S/m. El tamaño de la gota se reescala como Q^(1/2), de 0.99 μm a 4.94 μm, y permanece dentro de la ventana de 1.5–3.5 μm entre 0.5 y 2.5 μL/min.',
     'Experimento 2 (Conductividad K_cond): Aumenta K de 0.05 a 1.50 S/m con Q = 1.20 μL/min. Una relajación de carga más rápida reduce la gota como K^(-1/6), de 3.49 μm a 1.98 μm. La relación de carga permanece en su valor asumido de 0.68; la página no la calcula.',
     'Experimento 3 (Del Cono de Taylor al Tamaño de Gota): Sigue las Etapas 1 a 4 para inspeccionar la formación del cono P_{1/2}(cos theta_0) = 0, la estricción del chorro cónico en el vértice, el tamaño de la gota y la protección de carga de Rayleigh.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Peine Estático Atrayendo un Flujo de Agua',
     'analogy_sub': 'La atracción eléctrica afila la punta de un líquido hasta convertirla en un chorro ultrafino',
     'force_a_title': 'Tasa de Flujo de Líquido Q',
     'force_a_sub': 'Suministra el volumen de fluido y escala el diámetro de la gota emitida',
     'force_b_title': 'Conductividad del Buffer K_cond',
     'force_b_sub': 'Rige la relajación de la carga y afila el campo eléctrico del vértice',
     'threshold_title': 'Límite de Explosión por Fisión de Rayleigh q = q_R',
     'threshold_pass': 'Chorro estable; tamaño de gota dentro de la ventana de 1.5–3.5 µm que busca la página',
     'threshold_fail': 'La repulsión de Coulomb fragmenta las gotas en nieblas hijas irregulares',
 },
 'sidenote_1_es': {
     'body': 'Debido a que la curvatura capilar escala como r⁻¹ y el campo eléctrico E = −∇Φ debe escalar como r⁻¹/² para que E² ∝ r⁻¹, la ecuación de Laplace ∇²Φ = 0 obliga a que la función propia angular sea P_{1/2}(cos θ).',
     'kicker': 'NOTA P.09-A · POR QUÉ EL ORDEN DE LEGENDRE ν = 1/2 FIJA LOS 49.3 GRADOS',
 },
 'sidenote_2_es': {
     'body': 'Este folio modela únicamente el tamaño y la carga de la gota. No se modela cuánta carga de mRNA encapsulada sobrevive a la pulverización; esto debe medirse para cada formulación y dispositivo.',
     'kicker': 'NOTA P.09-B · QUÉ NO MODELA ESTE FOLIO',
 },
}
