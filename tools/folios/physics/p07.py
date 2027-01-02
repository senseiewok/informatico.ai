#!/usr/bin/env python3
"""Folio P.07 (PHYSICS): Formula 1 Ground-Effect Venturi Aerodynamics, 2026 Active X/Z-Mode Wings, Outwash Vortex Sealing & Porpoising Limit Cycles."""
from __future__ import annotations

SLUG = 'p07'

PILLAR = 'physics'

FOLIO = {'category_code': 'P',
 'colophon': {'benchmarks': 'Model reference: −C_p,peak = 2.84 (at U/U_∞ = 1.96) · −C_L = 3.38 · −38% Drag (assumed Straight/X-Mode)',
              'bridge': 'F1 Floor-Edge Vortices ↔ M.07 Surrogates & Curved-Duct Vortices (Analogy)',
              'identifier': 'P.07 · Formula 1 Ground-Effect & 2026 Active Aero · FIA Art. 3',
              'kernels': 'Venturi Bernoulli–Euler Suction · Lamb–Oseen Vortex · Hopf Porpoising'},
 'current_edition': 'REV 1.1',
 'date_published': '2026-11-02',
 'date_redated': '2026-12-30',
 'folio_id': 'P.07',
 'governing_law': 'C_p = 1 − (U/U_∞)² · Γ_v = ∮ u·dl · m z̈ + c_a(z) ż + k_s z = −½ρU²A C_L(z, '
                  'δ_wing)',
 'governing_law_latex': r"C_p = 1 - \left(\frac{U}{U_\infty}\right)^2, \quad \Gamma_v = \oint \mathbf{u} \cdot d\mathbf{l}, \\ m\ddot{z} + c_a(z)\dot{z} + k_s z = -\frac{1}{2}\rho U^2 A C_L(z, \delta_{\mathrm{wing}})",
 'kernel_verdict': 'Partial: 1 of 4 readouts recomputed',
 'kernel_verdict_es': 'Parcial: 1 de 4 lecturas recalculadas',
 'pillar': 'physics',
 'primary_kernel': 'tools/folios/physics/p07.py',
 'reading_time': '11 MIN READ',
 'readouts': [{'label': 'Underfloor Suction Peak (−C_p)', 'value': '2.84 (from U/U_∞ = 1.96 at h_ride = 26 mm, model)'},
              {'label': 'Total Downforce Coefficient (−C_L)', 'value': '3.38 (L/D = 3.92, assumed Corner/Z-Mode reference)'},
              {'label': 'Edge Vortex Circulation (Γ_v)', 'value': '4.65 m²/s (assumed model circulation, not computed)'},
              {'label': 'Aero-Elastic Stability Verdict', 'value': 'ATTACHED IN MODEL (h_ride > 19 mm ASSUMED)'}],
 'revisions': [{'date': '2026-12-30',
                'edition': 'REV 1.1',
                'opus': 'Offline citation, voice, claim-strength, and grounding checks ran after edits; two reviewers read the diff.',
                'summary': 'REV 1.1 (Redated 2026-12-30): Grounded clarity and 5-Pace voice pass. '
                           'Fixed the broken primary_kernel path, added vehicle non-design '
                           'boundaries across Act I, the Spanish summary, and skill rules, and '
                           'cleared the Spanish safety overclaim. Removed Act I duplicate prose '
                           'and pre-figure equations, stated fixed-readout slider behavior in '
                           'the primer, added missing inline DOIs to sources, and shortened '
                           'both languages.'},
               {'date': '2026-11-02',
                'edition': 'REV 1.0',
                'opus': 'Revision note: Recomputed -C_p = 2.84 from 1 - 1.96^2; -C_L = 3.38, Gamma_v = 4.65 m^2/s, and h_crit = 19.0 mm are illustrative model assumptions, not computed or measured.',
                'summary': 'REV 1.0 (Published 2026-11-02): Inaugural Volume IV Formula 1 fluid '
                           'physics monograph uniting Zhang-Toet-Zerihan ground-effect aerodynamics (DOI 10.1115/1.2110263) with 2026 '
                           'FIA Active X/Z-mode wings and porpoising Hopf stability.'}],
 'scite': {'doi': '10.1146/annurev.fluid.38.050304.092016',
           'fetched_on': '2026-11-08',
           'citing_publications': 263,
           'supporting': 4,
           'mentioning': 130,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite Smart Citation Index (verified 2026-11-08): 0 retractions; 263 citing '
                      'publications (4 supporting, 130 mentioning, 0 contrasting) on ground-effect '
                      'aerodynamics of race cars, underfloor Venturi suction peaks, vortex-sealing '
                      'shear layers, and ride-height stall.'},
 'sidenote_1': {'body': 'When F1 aerodynamicists brush paraffin oil mixed with fluorescent dye '
                        'onto carbon Venturi strakes, wall shear stress τ_w drives thin-film '
                        'Couette streaks whose thickness is read optically via UV-to-green Stokes '
                        "fluorescence—connecting fluid boundary layers directly to Folio P.08's "
                        'color wave optics.',
                'kicker': 'SIDENOTE P.07-A · STOKES-SHIFTED FLUORESCENT FLO-VIS WAVE TRACES'},
 'sidenote_2': {'body': 'Because ∂C_L/∂h changes sign abruptly when the diffuser boundary layer '
                        'separates below h_crit = 19 mm, effective aerodynamic heave damping '
                        'c_a(z) turns negative, creating a stable limit cycle (porpoising) until '
                        'ride height or X-mode wing unloading restores attachment.',
                'kicker': 'SIDENOTE P.07-B · SPECIFICATION PLATE · HOPF BIFURCATION OF PORPOISING'},
 'skill': {'description': 'AI-agnostic fluid-dynamics and motorsport physics skill for Formula 1 '
                          'ground-effect Venturi aerodynamics, Lamb-Oseen vortex sealing, 2026 '
                          'Active Aero X/Z-modes, and porpoising Hopf bifurcation stability. '
                          'Explanation, not a design method; none of its numbers may be used on a '
                          'real vehicle.',
           'filename': 'f1-ground-effect-active-aero-SKILL.md',
           'name': 'f1-ground-effect-active-aero',
           'rules': ['Explanation, not a design method: none of this folio\'s assumed numbers '
                     '(-C_L = 3.38, Gamma_v = 4.65 m^2/s, h_crit = 19 mm, or -38% drag) may be '
                     'used on a real vehicle.',
                     'Compute underfloor pressure coefficient C_p = 1 - (U_local / U_inf)^2 and '
                     'Lamb-Oseen azimuthal vortex velocity u_theta(r) = (Gamma_v / (2*pi*r)) * (1 '
                     '- exp(-r^2 / r_c^2)).',
                     'Model ground-effect downforce -C_L(h_ride, delta_wing) with peak suction at '
                     'h_opt ~ 22-26 mm and sharp Stratford boundary-layer stall for h_ride < '
                     'h_crit = 19 mm.',
                     'Evaluate aero-elastic heave stability from m * z_ddot + c_a(z) * z_dot + k_s '
                     '* z = -0.5 * rho * U^2 * A * C_L(z, delta_wing); porpoising limit cycles '
                     'occur when c_a(z) < 0.']},
 'sliders': [{'label': 'Underfloor Throat Ride Height (h_ride)',
              'max': 55.0,
              'min': 15.0,
              'step': 1.0,
              'unit': ' mm',
              'value': 26.0},
             {'label': '2026 Active Wing Flap Angle (δ_wing)',
              'max': 32.0,
              'min': 4.0,
              'step': 1.0,
              'unit': '°',
              'value': 18.0}],
 'slug': 'p07',
 'spec_plate': {'body': 'Illustrative concept (not a tested F1 assembly): carbon-fiber sandwich floor and rear diffuser with Ti6Al4V or 17-4PH metallic skids and ECU-commanded Corner/Straight-Mode wing flap actuators (<= 400 ms maximum transition time under FIA 2026 Articles C3.10.10 and C3.11.6).',
                'division': 'FIA 2026 ARTICLE 3 / CARBON AUTOCLAVE AERODYNAMICS',
                'meta': 'Illustrative specification; not wind-tunnel verified or calibrated',
                'title': 'Formula 1 Autoclaved Carbon-Prepreg Venturi Floor & Dual-Element Active '
                         'Wing Actuator'},
 'status_badge': 'F1 FLUID PHYSICS · REV 1.1',
 'steps': ['Stage 1 (Front-Wing Outwash & Tire Squirt Control): Counter-rotating wingtip and '
           'floor-strake vortices deflect turbulent front-tire wake outboard, feeding clean total '
           'pressure into the floor.',
           'Stage 2 (Underfloor Venturi Throat Acceleration, h_ride = 26 mm model): Assumed throat flow of 1.96 U_∞ gives inviscid suction −C_p = 2.84 alongside an illustrative model downforce −C_L = 3.38.',
           'Stage 3 (2026 Active Aero Corner/Z-Mode vs. Straight/X-Mode): In this illustrative model, flattening front and rear flaps to δ_wing = 6° on straights (Straight Mode, formerly X-Mode) sheds 38% drag and unloads the floor.',
           'Stage 4 (Stratford Separation & Porpoising Hopf Bifurcation, h_ride < 19 mm model): In this model, choking the throat below 19 mm disrupts vortex sealing and triggers an illustrative ~6 Hz (5–7 Hz) porpoising oscillation.'],
 'subtitle': 'How underfloor converging–diverging Venturi tunnels, Lamb–Oseen edge vortices, and '
             '2026 FIA Active Aerodynamics (Corner Mode vs. Straight Mode, early names Z-Mode and X-Mode) balance '
             '−C_p suction against Hopf porpoising stall.',
 'title': 'Formula 1 Ground-Effect Venturi Aerodynamics, 2026 Active X/Z-Mode Wings, Outwash '
          'Vortex Sealing & Porpoising Limit Cycles',
 'volume': 4,
 'volume_code': 'VOL. 04',
 'word_count': '2,720 WORDS'}

LONGFORM_DATA = {'why_it_matters': (
                     'This grip lets a driver take sharp turns at highway speeds without sliding off the road. If the car runs '
                     'too close to the pavement, the suction disappears and a harsh rhythmic bouncing begins.'
                 ),
                 'reading_time': '11 MIN READ',
 'word_count': '2,720 WORDS',
 'scite': {'doi': '10.1146/annurev.fluid.38.050304.092016',
           'fetched_on': '2026-11-08',
           'citing_publications': 263,
           'supporting': 4,
           'mentioning': 130,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite Smart Citation Index (verified 2026-11-08): 0 retractions; 263 citing '
                      'publications (4 supporting, 130 mentioning, 0 contrasting) on ground-effect '
                      'aerodynamics of race cars, underfloor Venturi suction peaks, vortex-sealing '
                      'shear layers, and ride-height stall.'},
 'act1_title': "Act I — From Colin Chapman's Lotus 78 Venturi Tunnels to 2026 Formula 1 Active "
               'X/Z-Mode Aerodynamics',
 'act1_dropcap': (
     'The floor of a Formula 1 car runs a couple of centimeters above the track. Too high, and the edge swirl that seals it leaks. A few millimeters too low, and the airflow detaches and the car starts to bounce. How low can a car run before suction gives out? In 1977, Colin Chapman and Peter Wright of Team Lotus turned the entire underside of the car into an inverted wing. Earlier race cars relied on tall external wings that added heavy drag on straightaways. Chapman and Wright enclosed the sidepods into tunnels that narrow and then widen, using the moving asphalt to pinch and speed up the air underneath. The 1977 Lotus 78, and the 1978 Lotus 79 that won the world championship, ran millimeters above the pavement and were pulled down onto it.'
 ),
 'act1_body': (
     'After sliding skirts were banned on safety grounds, aerodynamicists learned to seal the low-pressure floor with longitudinal edge vortices and front-wing outwash that deflects tire wake away from the diffuser throat (Zhang, Toet & Zerihan, Applied Mechanics Reviews, DOI 10.1115/1.2110263). When deep Venturi tunnels returned to racing in 2022, an aero-elastic instability returned with them: porpoising. In this simplified model, below a critical ride height of about 18 to 20 mm, adverse pressure gradients in the expanding rear diffuser separate the boundary layer. Downforce collapses, stiff heave springs push the chassis upward, the flow reattaches, and the car enters a 5 to 7 Hz limit cycle. For 2026, FIA Section C (Article C3) pairs a flatter floor and revised rear diffuser with ECU-controlled movable front and rear wings switching between Corner Mode (early working term Z-Mode) and Straight Mode (early term X-Mode), while teams inspect surface shear with fluorescent flo-vis oil streaks. This folio is an explanation, not a design method; none of its numbers may be used on a real vehicle.'
 ),
 'pullquote': (
     "In this page's model, downforce peaks with the floor 24 mm above the track, and below 19 mm the airflow "
     'stalls and the car bounces.'
 ),
 'chronology': [('1738',
                 'Daniel Bernoulli publishes Hydrodynamica, linking faster fluid speed and '
                 'kinetic energy density to static pressure drop.'),
                ('1977',
                 'Colin Chapman & Peter Wright introduce underbody ground-effect tunnels on the Lotus 78, followed in 1978 by the championship-winning Lotus 79.'),
                ('2006',
                 'Joseph Katz reviews race-car aerodynamics (DOI 10.1146/annurev.fluid.38.050304.092016), and Zhang, Toet & Zerihan classify ground-effect force and edge-vortex regimes (DOI 10.1115/1.2110263).'),
                ('2026',
                 'The 2026 FIA Formula 1 Regulations (Section C, Article C3) pair a flatter floor and rear diffuser with ECU-controlled front and rear movable wings switching between Corner Mode and Straight Mode (early FIA working terms Z-Mode and X-Mode).')],
 'act2_title': 'Act II — How It Actually Works: Venturi Suction + Lamb–Oseen Vortex Sealing vs. '
               'Porpoising Stall',
 'act2_intuition': 'As ride height h_ride drops from 55 mm toward 22 mm, mass conservation accelerates flow velocity U_throat / U_inf through the converging underfloor throat, scaling modeled downforce -C_L(h) approximately as (h_ride / L_chord)^(-alpha). At the same time, a longitudinal floor-edge vortex with Lamb–Oseen azimuthal velocity u_theta(r) = (Gamma_v / (2 pi r)) (1 - exp(-r^2 / r_c^2)) acts as a fluid curtain that limits high-pressure ambient air from rushing under the floor. In this model, dropping h_ride below an assumed threshold h_crit ~ 19 mm pushes the rear-diffuser adverse pressure gradient dP/dx past the turbulent Stratford separation criterion. Vortex breakdown then stalls the diffuser, downforce drops sharply (modeled here as an illustrative >30% loss), and the coupled heave equation m z_ddot + c_a(z) z_dot + k_s z = -1/2 rho U^2 A C_L(z, delta_wing) undergoes a Hopf bifurcation into self-sustained porpoising. As an untested proposal, feeding ride-height laser and pressure-tap time series into MilesCranmer/PySR symbolic regression (https://github.com/MilesCranmer/PySR, Cranmer 2023 preprint, arXiv:2305.01582) and SINDy sparse identification (Brunton, Proctor & Kutz 2016, DOI 10.1073/pnas.1517384113) could help fit reduced-order stall boundaries. On track, FIA 2026 Articles C3.10.10(w) and C3.11.6(j) restrict Straight Mode deployment to designated activation zones.',
 'act2_analogy': 'Everyday analogy: Hold a stainless-steel spoon loosely by the handle and bring its curved back close to a smooth stream of water from a kitchen faucet. The water clings to the curve, bends aside, and pulls the spoon into the stream. Push the spoon too close and the stream breaks away, the pull vanishes, and the spoon chatters back in a rapid bounce. Where the picture stops: a water stream in open air is not the same thing as air squeezed beneath a moving race-car floor.',
 'walkthrough': ['Conceptual Check 1 (Venturi Suction vs. Porpoising Stall; sliders update labels only): In this page\'s illustrative curve, lowering h_ride from 45 mm toward 24 mm raises modeled downforce to an assumed peak (−C_L = 3.42), whereas dropping below 19 mm enters the modeled diffuser-stall and porpoising regime.',
                 'Conceptual Check 2 (2026 Corner/Z-Mode vs. Straight/X-Mode): Compare high-incidence Corner Mode (modeled at δ_wing = 18°–28° for cornering grip) against low-incidence Straight Mode (modeled at δ_wing = 6° on straights with an illustrative 38% drag reduction; not dynamically recomputed on screen).',
                 'Conceptual Check 3 (Vortex Sealing & Flo-Vis Wave Trace): Step through Stages 1 to 4 '
                 'to trace front-wing outwash wake control, Venturi throat acceleration, '
                 'Lamb–Oseen floor-edge vortex sealing, and Straight Mode (early name X-Mode) boundary-layer '
                 'reattachment.'],
 'act4_title': 'Act IV — Motorsport Fluid Physics, AI Wind-Tunnel Surrogates & Upstream Discovery '
               'Threads',
 'act4_human_ai': 'Under FIA Aerodynamic Testing Restrictions (ATR) capping wind-tunnel occupancy and CFD hours, teams face tight budgets for unsteady runs. As an untested proposal, researchers could pair wind-tunnel Particle Image Velocimetry (PIV) and flo-vis traces with Fourier Neural Operator surrogates (Folio M.07), spectral solvers in DedalusProject/dedalus (DOI 10.1103/PhysRevResearch.2.023068), and symbolic equations from MilesCranmer/PySR (DOI 10.48550/arXiv.2305.01582) to study transitions between Corner Mode and Straight Mode. Any surrogate would still require checking against wind-tunnel data. Cited DOIs with Scite entries were checked in the Scite citation index (DOI 10.1162/qss_a_00146).',
 'cf_bridge': 'Conceptual fluid-physics parallel: the longitudinal edge vortices that energize a race-car diffuser boundary layer and Dean vortices in curved human airways are both modeled with viscous Navier–Stokes flows, though their geometries and Reynolds numbers differ by orders of magnitude. No airway measurement is made or cited here.',
 'sources': ['Zhang, X., Toet, W., & Zerihan, J. (2006). Ground effect aerodynamics of race cars. '
             'Applied Mechanics Reviews, 59(1), 33–49. DOI: 10.1115/1.2110263.',
             'Katz, J. (2006). Aerodynamics of race cars. Annual Review of Fluid Mechanics, 38, 27–63. DOI: 10.1146/annurev.fluid.38.050304.092016.',
             'Stratford, B. S. (1959). The prediction of separation of the turbulent boundary '
             'layer. Journal of Fluid Mechanics, 5(1), 1–16.',
             'FIA (2026). 2026 Formula 1 Regulations — Section C [Technical], Article C3: Aerodynamic Components (Corner Mode / Straight Mode; https://www.fia.com/regulation/category/110).',
             'Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016). Discovering governing equations '
             'from data by sparse identification of nonlinear dynamical systems. Proceedings of the '
             'National Academy of Sciences, 113(15), 3932–3937. DOI: 10.1073/pnas.1517384113.',
             'Burns, K. J., Vasil, G. M., Oishi, J. S., Lecoanet, D., & Brown, B. P. (2020). '
             'Dedalus: A flexible framework for numerical simulations with spectral methods '
             '(DedalusProject/dedalus, https://github.com/DedalusProject/dedalus). Physical Review '
             'Research, 2(2), 023068. DOI: 10.1103/PhysRevResearch.2.023068.',
             'Cranmer, M. (2023). Interpretable machine learning for science with PySR and '
             'SymbolicRegression.jl (MilesCranmer/PySR, https://github.com/MilesCranmer/PySR). '
             'DOI: 10.48550/arXiv.2305.01582.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Formula 1 '
        'ground-effect Venturi floor profile, 2026 Active X/Z-Mode wing, and -C_p suction vs '
        'porpoising stall curve">\n'
        '            <line x1="40" y1="125" x2="365" y2="125" stroke="currentColor" '
        'stroke-width="2.5"/>\n'
        '            <path id="tp-p07-f1-floor" d="M 55 104 L 125 108 Q 195 117 245 106 L 345 78 L '
        '345 64 L 220 68 L 125 78 Z" fill="var(--tp-stone)" stroke="var(--tp-prussian)" '
        'stroke-width="2.2"/>\n'
        '            <line id="tp-p07-active-wing" x1="315" y1="54" x2="355" y2="38" '
        'stroke="var(--tp-minium)" stroke-width="3.5" stroke-linecap="round"/>\n'
        '            <path id="tp-p07-venturi-stream" d="M 42 114 Q 195 121 358 92" fill="none" '
        'stroke="var(--tp-verdigris)" stroke-width="2.4" stroke-dasharray="6,3"/>\n'
        '            <circle cx="195" cy="115" r="5" fill="var(--tp-minium)"/>\n'
        '            <text x="52" y="26" font-size="11" font-weight="600" fill="currentColor">F1 '
        'Underfloor Venturi Tunnel &amp; 2026 Active Wing</text>\n'
        '            <text id="tp-p07-mode-text" x="52" y="46" font-size="10" '
        'fill="var(--tp-verdigris)">Corner Mode (δ = 18°) · Throat h_ride = 26 mm</text>\n'
        '            <text id="tp-p07-cp-text" x="52" y="152" font-size="10.5" font-weight="600" '
        'fill="var(--tp-prussian)">Peak Suction −C_p = 2.84 · Downforce −C_L = 3.38</text>\n'
        '            <text x="52" y="172" font-size="9.5" fill="var(--tp-minium)">Porpoising Hopf '
        'Stall Threshold: h_crit = 19.0 mm</text>\n'
        '            <line x1="385" y1="22" x2="385" y2="195" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="402" y="26" font-size="11" font-weight="600" '
        'fill="currentColor">Downforce −C_L(h_ride) &amp; Diffuser Stall Cliff</text>\n'
        '            <path d="M 405 155 L 445 172 L 478 48 Q 545 82 640 138" fill="none" '
        'stroke="var(--tp-prussian)" stroke-width="2.6"/>\n'
        '            <line x1="462" y1="34" x2="462" y2="185" stroke="var(--tp-minium)" '
        'stroke-width="1.6" stroke-dasharray="4,3"/>\n'
        '            <circle id="tp-p07-ride-dot" cx="502" cy="64" r="6" '
        'fill="var(--tp-verdigris)"/>\n'
        '            <text x="392" y="196" font-size="9" fill="var(--tp-minium)">Stall &amp; '
        'Porpoising (&lt;19 mm)</text>\n'
        '            <text x="668" y="196" text-anchor="end" font-size="9" '
        'fill="var(--tp-verdigris)">Stable Vortex Window (20–50 mm)</text>\n'
        '          </svg>',
 'act1_plain_bridge': 'In plain words, think of a modern race car as an upside-down airplane that '
                      'hugs the highway. A passenger jet pushes air down to lift its wings into '
                      'the sky. A ground-effect race car works in reverse. By funneling rushing '
                      'air beneath its floor through a narrow channel, the car speeds up the '
                      'breeze. Fast-moving air creates low pressure, pulling the tires firmly '
                      'into the asphalt. This downward grip helps the driver take sharp turns at '
                      'highway speeds without sliding off the road. On a straight stretch of '
                      'track, wing actuators flatten the flaps to shed air resistance and '
                      'conserve energy. But if the car bounces too close to the pavement, the '
                      'airflow jams underneath the floor. Suction drops suddenly, the car '
                      'springs upward on its suspension, and a harsh rhythmic bounce begins '
                      'before the flow recovers.',
 'act1_stakes': 'In 1797, Giovanni Battista Venturi noted that water speeding through a '
                'constricted pipe drops in lateral pressure before recovering downstream. '
                'Daniel Bernoulli and Leonhard Euler wrote this inviscid relation, yet real '
                'air has viscosity. At racing speed, air clings to carbon surfaces and forms '
                'a slow boundary layer. In this model, pushing ground clearance below twenty '
                'millimeters makes the rising pressure in the rear diffuser too steep for '
                'that boundary layer to climb. The flow separates abruptly and suction '
                'collapses. Frictionless theory misses this cliff edge, where viscous shear, '
                'vortex breakdown, and suspension springing meet.',
 'act2_plain_primer': 'Two sliders in the Deep Lab name the main controls. Underfloor Throat Ride '
                      'Height tracks how close the floor sits to the asphalt: lowering the car '
                      'pinches the channel like a garden hose, speeding up air until the diffuser '
                      'stalls and bounces. Active Wing Flap Angle tracks the switch between '
                      'upright cornering flaps and flattened straightaway flaps. Both Deep Lab '
                      'sliders update their labels only, while the four readout cards remain '
                      'fixed reference text from the essay; the interactive wind-tunnel '
                      'playground below animates the ride-height sweep live.',
 'distill_diagram': {'analogy_title': 'Spoon Held Under Running Tap Water',
                     'analogy_sub': 'The curving stream pulls the spoon in until the spoon disturbs the flow',
                     'force_a_title': 'Throat Ride Height h_ride',
                     'force_a_sub': 'Accelerates underfloor air and amplifies road suction',
                     'force_b_title': 'Active Flap Angle δ_wing',
                     'force_b_sub': 'Trades cornering downforce grip against straightaway drag',
                     'threshold_title': 'Diffuser Boundary-Layer Stall Cliff at 19 mm',
                     'threshold_pass': 'Smooth attached Venturi flow with stable sealing vortices',
                     'threshold_fail': 'Diffuser flow detachment triggering violent 6 Hz '
                                       'porpoising'},
 'act2_deepening': 'The coupled behavior links underfloor suction to vertical suspension '
                   'dynamics. The expanding rear diffuser relies on turbulent boundary-layer '
                   'mixing to climb rising static pressure. When the floor drops too low, floor '
                   'and track boundary layers merge and choke the effective throat area. Once '
                   'downforce begins falling as ride height drops, effective aerodynamic damping '
                   'c_a(z) turns negative, pumping airstream energy into chassis heave. In this '
                   'illustrative model, flattening the rear flap to six degrees (Straight Mode) '
                   'unloads the floor and eases the diffuser pressure gradient; this folio has '
                   'not computed or measured that effect.',
 'act4_deepening': 'An open research question is how reduced-order models can stay reliable across '
                   'kerb strikes and crosswind gusts when full unsteady Navier–Stokes runs exceed '
                   'testing limits. Human aerodynamicists still set the boundary conditions and '
                   'safety margins, while symbolic or neural surrogates remain untested proposals '
                   'until checked against wind-tunnel and track measurements. Whether pressure '
                   'sensing and active surfaces can damp incipient diffuser separation within '
                   'regulation rules remains an open engineering question.'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what a 2026 Formula 1 car in a wind tunnel with '
        'glowing underfloor Venturi suction streamlines, Lamb-Oseen edge vortices, and active '
        'X/Z-mode wings traced in green flo-vis dye would look like (artistic impression, not a '
        'measured structure)',
 'caption': 'Conceptual Vision Plate P.07-V (Imagining What It Would Look Like) · Artistic '
            'fluid-physics visualization imagining a 2026 Formula 1 car inside an aero-optical '
            'wind tunnel with UV-excited green flo-vis streaks and Lamb–Oseen floor-edge vortex '
            'tubes sealing the underbody Venturi diffuser.'}

DISPATCH = {'kicker': 'FRONTIER MOTORSPORT PHYSICS DISPATCH · 2026 FORMULA 1 ACTIVE AERODYNAMICS & VENTURI '
           'VORTICES',
 'headline': '2026 FIA Corner/Straight-Mode Wings, Lamb–Oseen Vortex Sealing & a Model of Ground-Effect Porpoising',
 'body': "Grounded in Joseph Katz\'s review of race-car aerodynamics (Annu. Rev. Fluid Mech. 2006, DOI 10.1146/annurev.fluid.38.050304.092016) and Zhang, Toet & Zerihan (2006, DOI 10.1115/1.2110263), this folio models 2022-style underfloor Venturi porpoising as a Hopf bifurcation of ride-height dynamics alongside 2026 FIA Section C movable front and rear wings switching between Corner Mode and Straight Mode (early FIA working terms Z-Mode and X-Mode)."
               ''}

META_3D = ('Formula 1 Venturi Ground-Effect & Active X/Z-Mode Suction',
 'X: Underfloor Ride Height h (mm) · Z: Streamwise Throat · Y: Venturi Suction −C_p & Vortex Seal')

ES_TRANSLATION = {'title_es': 'Aerodinámica Venturi de Efecto Suelo en Fórmula 1, Alerones Activos Modo X/Z 2026, '
             'Sellado por Vórtices y Ciclos Límite de Porpoising',
 'subtitle_es': 'Cómo los túneles Venturi convergentes-divergentes bajo el piso, los vórtices de '
                'borde de Lamb–Oseen y la aerodinámica activa FIA 2026 equilibran la succión −C_p '
                'frente a la oscilación de porpoising.',
 'why_es': (
     'Ese agarre deja que el piloto tome curvas muy cerradas a alta velocidad sin derrapar. Si el auto baja '
     'demasiado, la succión se pierde de golpe y empieza un rebote violento y rítmico.'
 ),
 'bridge_es': 'Paralelo conceptual de física de fluidos: los vórtices longitudinales de borde '
              'que energizan la capa límite bajo un auto y los vórtices de Dean en vías aéreas '
              'curvas se modelan con flujos viscosos de Navier–Stokes, aunque sus geometrías y '
              'números de Reynolds difieren en órdenes de magnitud. Aquí no se realiza ni cita '
              'ninguna medición de vías aéreas.',
 'plain_es': 'En palabras sencillas, imagina un auto de carreras moderno como un avión que vuela de cabeza sobre el asfalto. Un avión empuja aire hacia abajo para elevarse; un auto con efecto suelo trabaja al revés. Al canalizar el aire bajo su piso por un conducto estrecho, el flujo se acelera. El aire rápido baja su presión y crea succión que pega las llantas al pavimento. Ese agarre ayuda a tomar curvas cerradas a alta velocidad sin derrapar. En las rectas, los actuadores aplanan los flaps del alerón para reducir resistencia y ahorrar energía. Si el auto baja demasiado (debajo de diecinueve milímetros en este modelo), el aire se estrangula, la succión cae y empieza un rebote rítmico. Este folio es una explicación, no un método de diseño; ninguno de sus números puede usarse en un vehículo real.',
 'deep_es': 'En el modelo ilustrativo de esta página, los controles del laboratorio profundo solo actualizan sus etiquetas y las cuatro tarjetas de lectura permanecen como texto fijo de referencia. El primer parámetro es la altura al piso: al acercar la garganta al asfalto, el aire acelera (hasta 1.96 U_∞ asumido a 26 mm) y crece la succión. El segundo representa el ángulo de los flaps entre Corner Mode (antes Z-Mode) y Straight Mode (antes X-Mode). Debajo de un umbral asumido de diecinueve milímetros, el gradiente adverso de presión en el difusor separa la capa límite, el amortiguamiento c_a(z) se vuelve negativo y aparece el porpoising. Usar modelos de aprendizaje automático para ajustar este umbral es aquí una propuesta no probada; el reglamento FIA 2026 restringe Straight Mode a zonas designadas.',
 'act1_dropcap_es': (
     'El piso de un auto de Fórmula 1 corre a un par de centímetros de la pista. Demasiado alto, y se fuga el remolino que sella sus bordes. Unos milímetros demasiado bajo, y el flujo se desprende y el auto empieza a rebotar. ¿Qué tan bajo puede correr antes de perder la succión? En 1977, Colin Chapman y Peter Wright, de Team Lotus, convirtieron toda la parte inferior del auto en un ala invertida. Antes, los autos usaban alerones externos altos que añadían mucha resistencia en las rectas. Chapman y Wright encerraron los pontones en túneles que primero se estrechan y luego se abren, usando el asfalto en movimiento para acelerar el aire por debajo. El Lotus 78 de 1977, y el Lotus 79 campeón de 1978, rodaban a milímetros del pavimento jalados hacia él.'
 ),
 'act1_body_es': (
     'Tras prohibirse los faldones deslizantes por seguridad, los aerodinamistas aprendieron a sellar el piso de baja presión con vórtices longitudinales de borde y flujo saliente del ala delantera que desvía la estela de las llantas lejos del difusor (Zhang, Toet y Zerihan, Applied Mechanics Reviews, DOI 10.1115/1.2110263). Cuando los túneles Venturi profundos regresaron en 2022, volvió una inestabilidad aeroelástica no lineal: el porpoising. En este modelo simplificado, debajo de una altura crítica de unos 18 a 20 mm, los gradientes adversos de presión en el difusor trasero separan la capa límite. La carga cae, los resortes rígidos empujan el chasis hacia arriba, el flujo se vuelve a adherir y el ciclo se repite de 5 a 7 Hz. Para 2026, la Sección C (Artículo C3) de la FIA combina un piso más plano y un difusor revisado con alerones móviles delantero y trasero controlados por la ECU entre Corner Mode (antes Z-Mode) y Straight Mode (antes X-Mode), mientras el esfuerzo superficial sigue inspeccionándose con pintura flo-vis. Este folio es una explicación, no un método de diseño; ninguno de sus números puede usarse en un vehículo real.'
 ),
 'act1_stakes_es': 'En 1797, Giovanni Battista Venturi observó que el agua al acelerarse en un conducto estrecho pierde presión lateral antes de recuperarla aguas abajo. Daniel Bernoulli y Leonhard Euler escribieron esa relación sin fricción, pero el aire real tiene viscosidad. A velocidad de carrera, el aire se adhiere a la fibra de carbono y forma una capa límite lenta. En este modelo, bajar la altura libre debajo de veinte milímetros hace que el aumento de presión en el difusor trasero resulte demasiado empinado para esa capa límite. El flujo se desprende bruscamente y la succión colapsa. La teoría sin fricción omite este borde crítico donde coinciden la cizalladura viscosa, la ruptura de vórtices y el rebote de la suspensión.',
 'pullquote_es': (
     'En el modelo de esta página, la carga aerodinámica es máxima con el piso a 24 mm de la pista; por debajo de '
     '19 mm el flujo se desprende y el auto rebota.'
 ),
 'act2_analogy_es': 'Analogía cotidiana: Sostén por el mango una cuchara de acero inoxidable y acerca su dorso curvo a un chorro suave de agua de la llave. El agua se pega a la curva, se desvía y jala la cuchara hacia el chorro. Acércala demasiado y el chorro se desprende, el jalón desaparece y la cuchara golpetea al rebotar. Donde se detiene la imagen: un chorro de agua al aire libre no es lo mismo que el aire apretado bajo un piso de carreras en movimiento.',
 'act2_plain_primer_es': 'Dos controles en el laboratorio profundo nombran las variables principales. La Altura de la Garganta del Piso indica qué tan cerca corre el piso del asfalto: bajar el auto estrecha el canal como una manguera y acelera el aire hasta que el difusor entra en pérdida y rebota. El Ángulo del Flap del Ala Activa indica el cambio entre flaps verticales para curvas y planos para rectas. Ambos deslizadores del laboratorio profundo solo actualizan sus etiquetas, mientras que las cuatro tarjetas de lectura permanecen como texto fijo de referencia; el túnel interactivo debajo anima el barrido de altura en vivo.',
 'act2_intuition_es': 'Al bajar la altura h_ride de 55 mm hacia 22 mm, la conservación de masa acelera U_throat / U_inf en la garganta convergente y eleva la carga modelada -C_L(h) aproximadamente como (h_ride / L_chord)^(-alpha). A la vez, un vórtice de borde de Lamb–Oseen con velocidad azimutal u_theta(r) = (Gamma_v / (2 pi r)) (1 - exp(-r^2 / r_c^2)) actúa como cortina fluida que limita el ingreso de aire ambiente bajo el piso. En este modelo, caer debajo de un umbral asumido h_crit ~ 19 mm lleva el gradiente adverso dP/dx del difusor más allá del criterio turbulento de Stratford. La ruptura de vórtices desprende el flujo, la carga cae bruscamente (pérdida ilustrativa >30%) y la ecuación acoplada m z_ddot + c_a(z) z_dot + k_s z = -1/2 rho U^2 A C_L(z, delta_wing) entra en bifurcación de Hopf hacia porpoising autosostenido. Como propuesta no probada, combinar series temporales de sensores láser y presión con regresión simbólica MilesCranmer/PySR (https://github.com/MilesCranmer/PySR, preimpreso Cranmer 2023, arXiv:2305.01582) y SINDy (Brunton, Proctor y Kutz 2016, DOI 10.1073/pnas.1517384113) podría ayudar a ajustar fronteras reducidas de pérdida. En pista, los Artículos C3.10.10(w) y C3.11.6(j) de la FIA 2026 limitan Straight Mode a zonas de activación designadas.',
 'act2_deepening_es': 'El comportamiento acoplado une la succión del piso con la dinámica vertical de la suspensión. El difusor trasero depende de la mezcla turbulenta en la capa límite para remontar la presión estática creciente. Cuando el piso baja demasiado, las capas límite del piso y la pista se fusionan y estrangulan el área efectiva de la garganta. Al invertirse la pendiente de la carga respecto a la altura, el amortiguamiento aerodinámico efectivo c_a(z) se vuelve negativo y bombea energía de la corriente al modo vertical del chasis. En este modelo ilustrativo, aplanar el flap trasero a seis grados (Straight Mode) descarga el piso y alivia el gradiente en el difusor; este folio no ha calculado ni medido ese efecto.',
 'act4_human_ai_es': 'Bajo las Restricciones de Pruebas Aerodinámicas (ATR) de la FIA que limitan horas de túnel de viento y CFD, los equipos enfrentan presupuestos estrictos para simulaciones inestacionarias. Como propuesta no probada, se podrían combinar datos de Velocimetría de Imágenes de Partículas (PIV) y flo-vis con sustitutos de Operadores Neuronales de Fourier (Folio M.07), resolvedores espectrales en DedalusProject/dedalus (DOI 10.1103/PhysRevResearch.2.023068) y ecuaciones simbólicas de MilesCranmer/PySR (DOI 10.48550/arXiv.2305.01582) para estudiar transiciones entre Corner Mode y Straight Mode. Cualquier sustituto requeriría validación en túnel de viento. Los DOI citados con registro en Scite se verificaron en el índice Scite (DOI 10.1162/qss_a_00146).',
 'act4_deepening_es': 'Una pregunta abierta de investigación es cómo mantener confiables los modelos de orden reducido ante golpes con pianos y ráfagas cruzadas cuando las simulaciones Navier–Stokes completas superan los límites de prueba. Los aerodinamistas siguen fijando las condiciones de contorno y márgenes de seguridad, mientras los sustitutos simbólicos o neuronales siguen siendo propuestas no probadas hasta contrastarse con datos de túnel y pista. Si sensores de presión y superficies activas pueden amortiguar el inicio de la separación dentro del reglamento sigue siendo una pregunta abierta de ingeniería.',
 'disc_body_es': 'Basado en la revisión de aerodinámica de autos de carrera de Joseph Katz (Annu. Rev. Fluid Mech. 2006, DOI 10.1146/annurev.fluid.38.050304.092016) y en Zhang, Toet y Zerihan (2006, DOI 10.1115/1.2110263), este folio modela el porpoising de túneles Venturi tipo 2022 como una bifurcación de Hopf de la dinámica de la altura de conducción, junto con los alerones móviles delantero y trasero de la Sección C FIA 2026 que alternan entre Corner Mode y Straight Mode (llamados preliminarmente Z-Mode y X-Mode).',
 'steps_es': [
     'Etapa 1 (Control de Outwash del ala delantera y Tire Squirt): Los vórtices de las puntas de las alas y de los deflectores del fondo, que rotan en direcciones opuestas, desvían la estela turbulenta de los neumáticos delanteros hacia el exterior, suministrando presión total limpia al fondo.',
     'Etapa 2 (Aceleración en la garganta Venturi del fondo, modelo a h_ride = 26 mm): Un flujo asumido de 1.96 U_∞ en la garganta da una succión no viscosa −C_p = 2.84 junto con una carga ilustrativa −C_L = 3.38.',
     'Etapa 3 (Transición Aero Activa 2026 Corner/Z-Mode vs. Straight/X-Mode): En este modelo ilustrativo, aplanar los flaps delanteros y traseros a δ_wing = 6° en rectas (Straight Mode, antes X-Mode) reduce la resistencia un 38% y descarga el fondo.',
     'Etapa 4 (Separación de Stratford y Bifurcación de Hopf del Porpoising, modelo h_ride < 19 mm): En este modelo, estrangular la garganta debajo de 19 mm rompe el sellado por vórtices y activa una oscilación ilustrativa de ~6 Hz (5–7 Hz).',
 ],
 'rules_es': [
     'Explicación, no un método de diseño: ninguno de los números asumidos en este folio (-C_L = 3.38, Gamma_v = 4.65 m^2/s, h_crit = 19 mm ni -38% de resistencia) puede usarse en un vehículo real.',
     'Calcula el coeficiente de presión del fondo plano C_p = 1 - (U_local / U_inf)^2 y la velocidad azimutal del vórtice de Lamb-Oseen u_theta(r) = (Gamma_v / (2*pi*r)) * (1 - exp(-r^2 / r_c^2)).',
     'Modela la carga aerodinámica por efecto suelo -C_L(h_ride, delta_wing) con succión máxima en h_opt ~ 22-26 mm y una entrada en pérdida abrupta de la capa límite de Stratford para h_ride < h_crit = 19 mm.',
     'Evalúa la estabilidad del heave aeroelástico a partir de m * z_ddot + c_a(z) * z_dot + k_s * z = -0.5 * rho * U^2 * A * C_L(z, delta_wing); los ciclos límite de porpoising ocurren cuando c_a(z) < 0.',
 ],
 'walkthrough_es': [
     'Revisión Conceptual 1 (Succión Venturi vs. Pérdida por Porpoising; los controles solo actualizan etiquetas): En la curva ilustrativa de esta página, bajar h_ride de 45 mm hacia 24 mm eleva la carga modelada a un máximo asumido (−C_L = 3.42), mientras que bajar de 19 mm entra al régimen modelado de separación del difusor y porpoising.',
     'Revisión Conceptual 2 (Corner/Z-Mode vs. Straight/X-Mode 2026): Compara el Corner Mode de alta incidencia (modelado en δ_wing = 18°–28° para agarre en curva) frente al Straight Mode de baja incidencia (modelado en δ_wing = 6° en rectas con una reducción ilustrativa de 38% en resistencia; no recalculado en vivo en pantalla).',
     'Revisión Conceptual 3 (Sellado de Vórtices y Trazo de Onda Flo-Vis): Recorre las Etapas 1 a 4 para rastrear el control de la estela de outwash del ala delantera, la aceleración de la garganta Venturi, el sellado del vórtice de Lamb–Oseen en el borde del fondo y el reenganche de la capa límite en Straight Mode (antes X-Mode).',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Cuchara bajo una llave de agua abierta',
     'analogy_sub': 'El chorro que se curva jala la cuchara hasta que esta perturba el flujo',
     'force_a_title': 'Altura de la garganta h_ride',
     'force_a_sub': 'Acelera el aire bajo el fondo y amplifica la succión al suelo',
     'force_b_title': 'Ángulo del flap activo δ_wing',
     'force_b_sub': 'Intercambia el agarre por carga aerodinámica en curvas frente a la resistencia en recta',
     'threshold_title': 'Umbral crítico de desprendimiento de la capa límite del difusor a 19 mm',
     'threshold_pass': 'Flujo Venturi suave y adherido con vórtices de sellado estables',
     'threshold_fail': 'Desprendimiento del flujo del difusor que desencadena un porpoising violento de 6 Hz',
 },
 'sidenote_1_es': {
     'body': 'Cuando los aerodinamistas de F1 aplican aceite de parafina mezclado con colorante fluorescente en los deflectores Venturi de carbono, el esfuerzo cortante de la pared τ_w impulsa estrías de Couette de película delgada cuyo espesor se lee ópticamente mediante fluorescencia de Stokes de UV a verde, conectando las capas límite del fluido directamente con la óptica de ondas de color del Folio P.08.',
     'kicker': 'NOTA P.07-A · Trazos de onda flo-vis fluorescentes con desplazamiento de Stokes',
 },
 'sidenote_2_es': {
     'body': 'Debido a que ∂C_L/∂h cambia de signo abruptamente cuando la capa límite del difusor se separa por debajo de h_crit = 19 mm, el amortiguamiento aerodinámico efectivo del heave c_a(z) se vuelve negativo, creando un ciclo límite estable (porpoising) hasta que la altura de conducción o la descarga del ala en X-mode restauren la adherencia.',
     'kicker': 'NOTA P.07-B · PLACA DE ESPECIFICACIONES · BIFURCACIÓN DE HOPF DEL PORPOISING',
 },
}
