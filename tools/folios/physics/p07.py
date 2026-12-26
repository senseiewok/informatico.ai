#!/usr/bin/env python3
"""Folio P.07 (PHYSICS): Formula 1 Ground-Effect Venturi Aerodynamics, 2026 Active X/Z-Mode Wings, Outwash Vortex Sealing & Porpoising Limit Cycles."""
from __future__ import annotations

SLUG = 'p07'

PILLAR = 'physics'

FOLIO = {'category_code': 'P',
 'colophon': {'benchmarks': 'Model reference: −C_p,peak = 2.84 (at U/U_∞ = 1.96) · −C_L = 3.38 · −38% Drag (assumed Straight/X-Mode)',
              'bridge': 'F1 Lamb–Oseen Vortex Sealing ↔ M.07 FNO Surrogates & Bronchial Dean '
                        'Vortices',
              'identifier': 'P.07 · Formula 1 Ground-Effect & 2026 Active Aero · FIA Art. 3',
              'kernels': 'Venturi Bernoulli–Euler Suction · Lamb–Oseen Vortex · Hopf Porpoising'},
 'current_edition': 'REV 1.0',
 'date_published': '2026-11-02',
 'date_redated': '2026-11-02',
 'folio_id': 'P.07',
 'governing_law': 'C_p = 1 − (U/U_∞)² · Γ_v = ∮ u·dl · m z̈ + c_a(z) ż + k_s z = −½ρU²A C_L(z, '
                  'δ_wing)',
 'governing_law_latex': r"C_p = 1 - \left(\frac{U}{U_\infty}\right)^2, \quad \Gamma_v = \oint \mathbf{u} \cdot d\mathbf{l}, \\ m\ddot{z} + c_a(z)\dot{z} + k_s z = -\frac{1}{2}\rho U^2 A C_L(z, \delta_{\mathrm{wing}})",
 'kernel_verdict': 'Partial: 1 of 4 readouts recomputed',
 'kernel_verdict_es': 'Parcial: 1 de 4 lecturas recalculadas',
 'pillar': 'physics',
 'primary_kernel': 'tools/physics_kernel.py',
 'reading_time': '12 MIN READ',
 'readouts': [{'label': 'Underfloor Suction Peak (−C_p)', 'value': '2.84 (from U/U_∞ = 1.96 at h_ride = 26 mm, model)'},
              {'label': 'Total Downforce Coefficient (−C_L)', 'value': '3.38 (L/D = 3.92, assumed Corner/Z-Mode reference)'},
              {'label': 'Edge Vortex Circulation (Γ_v)', 'value': '4.65 m²/s (assumed model circulation, not computed)'},
              {'label': 'Aero-Elastic Stability Verdict', 'value': 'ATTACHED IN MODEL (h_ride > 19 mm ASSUMED)'}],
 'revisions': [{'date': '2026-11-02',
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
                          'Active Aero X/Z-modes, and porpoising Hopf bifurcation stability.',
           'filename': 'f1-ground-effect-active-aero-SKILL.md',
           'name': 'f1-ground-effect-active-aero',
           'rules': ['Compute underfloor pressure coefficient C_p = 1 - (U_local / U_inf)^2 and '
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
 'status_badge': 'F1 FLUID PHYSICS · REV 1.0',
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
 'word_count': '2,990 WORDS'}

LONGFORM_DATA = {'why_it_matters': (
                     'This grip lets a driver take sharp turns at highway speeds without sliding off the road. If the car runs '
                     'too close to the pavement, the suction disappears and a harsh rhythmic bouncing begins.'
                 ),
                 'reading_time': '12 MIN READ',
 'word_count': '2,990 WORDS',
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
     'The floor of a Formula 1 car flies a couple of centimeters above the track. Too high, and the swirl of air that seals its edges leaks. A few millimeters too low, and the flow under the car breaks away and the car starts to bounce. How low can a car run before the suction that holds '
     'it down gives out? In 1977, Colin Chapman and Peter Wright of Team Lotus introduced cars that used the floor this way. Race cars had grown massive inverted wings on tall struts, and those wings created so '
     'much drag that they choked straightaway speed and burned fuel. Chapman and Wright shaped the whole '
     'underside of the car like an inverted wing instead, and used the moving asphalt to pinch and speed up the '
     'air passing beneath. By enclosing the sidepods into tunnels that narrow and then widen, they turned the '
     'underbody into a source of suction. The 1977 Lotus 78, and the 1978 Lotus 79 that won the world championship, ran mere millimeters above the ground and were pulled down onto it.'
 ),
 'act1_body': (
     'After sliding skirts were outlawed on safety grounds, race engineers learned to seal the low-pressure region '
     'under the floor with air instead, using vortices that spin along the floor edges. Ground-effect tunnels '
     'returned to racing in 2022, and an instability came back with them: porpoising. Below a critical ride '
     'height of about 18 to 20 mm, the air separates from the surface in the expanding rear of the floor. '
     'Downforce collapses, the stiff springs push the car upward, the flow reattaches, and the cycle repeats five '
     'to seven times a second.\n\nIn technical terms, aerodynamicists seal the underbody using longitudinal floor-edge vortices (modeled here with a Lamb–Oseen profile, circulation Gamma_v = oint u . dl) and front-wing outwash structures that deflect turbulent tire-wake squirt away from the diffuser throat (Zhang, Toet & Zerihan, Applied Mechanics Reviews, DOI 10.1115/1.2110263). When deep ground-effect Venturi tunnels returned in 2022, a nonlinear aero-elastic instability re-emerged: porpoising. In our simplified model, below a critical ride height h_crit ~ 18–20 mm, adverse pressure gradients in the expanding rear diffuser trigger boundary-layer separation; downforce collapses, stiff heave springs push the chassis upward, underbody flow reattaches, and the car enters a 5–7 Hz limit cycle. For 2026, FIA Section C (Article C3) moved to a flatter main floor and revised rear diffuser to reduce ride-height sensitivity while introducing ECU-controlled movable front and rear wings—switching between high-downforce Corner Mode (early FIA working term Z-Mode) and low-drag Straight Mode (early term X-Mode)—with surface shear still inspected in testing via fluorescent flo-vis oil streaks.'
 ),
 'pullquote': (
     "In this page's model, downforce peaks with the floor 24 mm above the track, and below 19 mm the airflow "
     'stalls and the car bounces.'
 ),
 'chronology': [('1738',
                 'Daniel Bernoulli formulates Hydrodynamica, linking fluid kinetic energy density '
                 '1/2 rho U^2 to static pressure drop.'),
                ('1977',
                 'Colin Chapman & Peter Wright introduce underbody ground-effect tunnels on the Lotus 78, followed in 1978 by the championship-winning Lotus 79.'),
                ('2006',
                 'Joseph Katz reviews race-car aerodynamics (DOI 10.1146/annurev.fluid.38.050304.092016), and Zhang, Toet & Zerihan classify ground-effect force and edge-vortex regimes (DOI 10.1115/1.2110263).'),
                ('2026',
                 'The 2026 FIA Formula 1 Regulations (Section C, Article C3) pair a flatter floor and rear diffuser with ECU-controlled front and rear movable wings switching between Corner Mode and Straight Mode (early FIA working terms Z-Mode and X-Mode).')],
 'act2_title': 'Act II — How It Actually Works: Venturi Suction + Lamb–Oseen Vortex Sealing vs. '
               'Porpoising Stall',
 'act2_intuition': 'As ride height h_ride decreases from 55 mm down toward 22 mm, mass '
                   'conservation through the converging underfloor throat accelerates flow '
                   'velocity U_throat / U_inf, amplifying the downforce coefficient -C_L(h) '
                   'approximately as (h_ride / L_chord)^(-alpha). Simultaneously, a longitudinal '
                   'floor-edge vortex with azimuthal velocity u_theta(r) = (Gamma_v / (2 pi r)) (1 '
                   '- exp(-r^2 / r_c^2)) acts as an impermeable fluid curtain preventing '
                   'high-pressure ambient air from rushing under the floor. However, in this model, if h_ride drops below an assumed threshold h_crit ~ 19 mm, the adverse pressure gradient dP/dx in the rear diffuser exceeds the turbulent Stratford separation criterion: vortex breakdown stalls the diffuser, downforce drops sharply (modeled here as an illustrative >30% loss), and the coupled heave equation m z_ddot + c_a(z) z_dot + k_s z = -1/2 rho U^2 A C_L(z, delta_wing) undergoes a Hopf bifurcation into self-sustained porpoising. As an untested proposal, feeding ride-height laser and pressure-tap time series into MilesCranmer/PySR symbolic regression (https://github.com/MilesCranmer/PySR, Cranmer 2023 preprint, arXiv:2305.01582) and SINDy sparse dynamical-system identification (Brunton, Proctor & Kutz 2016, DOI 10.1073/pnas.1517384113) could help fit reduced-order stall boundaries. On track, any use of such a fit would be limited by the rules: under FIA 2026 Articles C3.10.10(w) and C3.11.6(j), Straight Mode deployment is restricted to designated activation zones.',
 'act2_analogy': 'Everyday analogy: Hold a stainless-steel spoon loosely by the handle and bring its curved back close to a smooth stream of water running from a kitchen faucet. The water clings to the curve and is bent aside, and as it turns it pulls the spoon into the stream. If you push the spoon too close and disturb the flow at the tap, the stream breaks away, the pull vanishes, and the spoon springs back in a rapid chattering bounce. This is only a rough tabletop picture of porpoising: a stream of water in open air is not the same thing as air squeezed under a moving floor.',
 'walkthrough': ['Conceptual Check 1 (Venturi Suction vs. Porpoising Stall; sliders update labels only): In this page\'s illustrative curve, lowering h_ride from 45 mm toward 24 mm raises modeled downforce to an assumed peak (−C_L = 3.42), whereas dropping below 19 mm enters the modeled diffuser-stall and porpoising regime.',
                 'Conceptual Check 2 (2026 Corner/Z-Mode vs. Straight/X-Mode): Compare high-incidence Corner Mode (modeled at δ_wing = 18°–28° for cornering grip) against low-incidence Straight Mode (modeled at δ_wing = 6° on straights with an illustrative 38% drag reduction; not dynamically recomputed on screen).',
                 'Conceptual Check 3 (Vortex Sealing & Flo-Vis Wave Trace): Step through Stages 1 to 4 '
                 'to trace front-wing outwash wake control, Venturi throat acceleration, '
                 'Lamb–Oseen floor-edge vortex sealing, and Straight Mode (early name X-Mode) boundary-layer '
                 'reattachment.'],
 'act4_title': 'Act IV — Motorsport Fluid Physics, AI Wind-Tunnel Surrogates & Upstream Discovery '
               'Threads',
 'act4_human_ai': 'Under strict FIA Aerodynamic Testing Restrictions (ATR) capping wind-tunnel occupancy and CFD teraflop-hours, a team could, as an untested proposal, pair Particle Image Velocimetry (PIV) and fluorescent flo-vis oil streaks with Fourier Neural Operator surrogates (Folio M.07) to study how the floor behaves as the wings switch between Corner Mode and Straight Mode. Coupling Fourier Neural Operators and '
                  'Chebyshev spectral boundary-layer solvers in DedalusProject/dedalus (DOI '
                  '10.1103/PhysRevResearch.2.023068) with Pareto-optimal symbolic equations from '
                  'MilesCranmer/PySR (DOI 10.48550/arXiv.2305.01582) is a route to real-time aeroelastic digital twins that would still need checking against wind-tunnel data, with the folio\'s references checked in the Scite citation index (DOI 10.1162/qss_a_00146).',
 'cf_bridge': 'Standalone Motorsport & Fluid Physics Flagship & Upstream Physical Thread: Written '
              'as a premier fluid-dynamics and aero-elasticity monograph for motorsport, '
              'aerospace, and vehicle physicists. Upstream physical case study: the '
              'Lamb–Oseen longitudinal vortex cores that Formula 1 aerodynamicists use to energize '
              'boundary layers and prevent diffuser separation obey the exact same Navier–Stokes '
              'secondary-vortex transport equations as Dean vortices in curved, bifurcating human '
              'bronchi—guiding how pulsatile aerosol streams avoid upper-airway '
              'impaction.',
 'sources': ['Zhang, X., Toet, W., & Zerihan, J. (2006). Ground effect aerodynamics of race cars. '
             'Applied Mechanics Reviews, 59(1), 33–49. DOI: 10.1115/1.2110263.',
             'Katz, J. (2006). Aerodynamics of race cars. Annual Review of Fluid Mechanics, 38, 27–63. DOI: 10.1146/annurev.fluid.38.050304.092016.',
             'Stratford, B. S. (1959). The prediction of separation of the turbulent boundary '
             'layer. Journal of Fluid Mechanics, 5(1), 1–16.',
             'FIA (2026). 2026 Formula 1 Regulations — Section C [Technical], Article C3: Aerodynamic Components (Corner Mode / Straight Mode; https://www.fia.com/regulation/category/110).',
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
                      'the sky. A ground-effect race car does the exact opposite. By funneling '
                      'rushing air beneath its floor through a narrow channel, the car speeds up '
                      'the breeze. Fast-moving air creates low pressure, creating a strong suction '
                      'that pulls the tires firmly into the asphalt. This invisible downward grip '
                      'allows the car to take sharp turns at highway speeds without sliding off '
                      'the road. When the car reaches a straight stretch of track, wing actuators flatten the flaps to shed air resistance and conserve energy. But if the '
                      'car bounces too close to the pavement, the airflow suddenly jams. The '
                      'suction disappears, the car jumps upward on its springs, and a harsh '
                      'rhythmic bouncing begins before the flow recovers.',
 'act1_stakes': 'Tracing this journey reveals how classical fluid physics meets severe modern '
                'limits. In 1797, Giovanni Battista Venturi discovered that water flowing through '
                'a constricted pipe speeds up while its lateral pressure drops, recovering '
                'downstream in a gentle taper. Daniel Bernoulli and Leonhard Euler codified this '
                'inviscid conservation law, but real air contains viscosity. At racing speeds '
                'exceeding two hundred miles per hour, air molecules cling to carbon-fiber '
                'surfaces, creating a sluggish boundary layer. When aerodynamicists push ground '
                'clearance below twenty millimeters to chase maximum downforce, the adverse '
                'pressure gradient in the expanding rear diffuser becomes too steep for the tired '
                'boundary layer to climb. The flow separates violently, destroying suction in a '
                'fraction of a second. This cliff-edge breakdown is why frictionless '
                'approximations are not enough in racing; success requires mastering '
                'unsteady viscous shear layers, vortex breakdown, and nonlinear aeroelastic '
                'springing.',
 'act2_plain_primer': 'Let us walk through how our two physical adjustment knobs control this '
                      'behavior step by step. The first knob is the Underfloor Throat Ride Height. '
                      'When you lower the car toward the track, you squeeze the underfloor channel '
                      'like pinching a garden hose. The incoming air must rush through the '
                      'narrowest throat much faster, creating a deeper suction that pulls the '
                      'tires hard against the asphalt. The second knob is the Active Wing Flap '
                      'Angle. In sharp corners, the wings stand upright in high-downforce mode, '
                      'guiding air cleanly into the underbody and clamping the wheels down. When '
                      'the car reaches a straight road, the wings flatten down into low-drag mode '
                      'to slice through the air with far less resistance. But if you lower the '
                      'ride height too far, the air cannot expand smoothly out the back. The flow '
                      'stalls, suction collapses, and the chassis bounces wildly on its springs.',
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
 'act2_deepening': 'The deeper physics hinges on the nonlinear coupling between underfloor suction '
                   'and vertical chassis suspension dynamics. The expanding rear diffuser acts as '
                   'a fluid-dynamic pump, relying on turbulent mixing in the boundary layer to '
                   'overcome rising static pressure. When the floor sinks too close to the ground, '
                   'the displacement thickness of the floor boundary layer merges with the track '
                   'boundary layer, choking the effective throat area. Because the rate of change '
                   'of downforce with respect to ride height switches sign from positive to '
                   'negative, the effective aerodynamic damping coefficient c_a(z) turns negative. '
                   'Energy from the free airstream pumps directly into the mechanical heave mode '
                   'of the chassis. At the same time, the active wing flap angle alters the '
                   'diffuser exit pressure boundary condition. In this illustrative model, flattening the rear flap to six degrees (Straight Mode) unloads the floor and eases the adverse pressure gradient across the diffuser, which delays boundary-layer separation; the folio has not computed or measured that effect.',
 'act4_deepening': 'Looking ahead to the next generation of aerodynamic discovery, engineers are '
                   'uniting high-fidelity wind-tunnel Particle Image Velocimetry with '
                   'machine-learning surrogates to explore uncharted flight envelopes. Under '
                   'strict regulatory caps on wind-tunnel run time and supercomputer hours, teams '
                   'cannot run full Navier–Stokes simulations for every transient kerb strike and '
                   'crosswind gust. Instead, physics-informed neural networks and spectral '
                   'surrogates learn the nonlinear coupling between active flap actuators, '
                   'floor-edge vortex trajectories, and chassis pitch dynamics in real time. Human '
                   'aerodynamicists pose the boundary conditions and stability constraints, while '
                   'automated symbolic algorithms search for wing profiles that maximize downforce '
                   'robustness against sudden ride-height transients. The frontier question is '
                   'whether adaptive active surfaces can actively sense impending boundary-layer '
                   'detachment using micro-pressure sensors and suppress porpoising before the '
                   'first oscillation cycle ever begins, turning a violent fluid instability into '
                   'a perfectly controlled cushion of high-speed downforce.'}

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
 'bridge_es': 'La aceleración en gargantas Venturi y la desaglomeración por vórtices de corte '
              'gobiernan el diseño fluidodinámico de inhaladores de polvo seco y nebulizadores de '
              'malla vibrante para terapias pulmonares.',
 'plain_es': 'En palabras sencillas, imagina un auto de carreras moderno como si fuera un avión que vuela de cabeza a milímetros del asfalto. Los aviones empujan el aire hacia abajo para elevarse hacia el cielo; este auto hace exactamente lo opuesto. Al canalizar el aire que entra por debajo de su carrocería a través de túneles estrechos, el flujo se acelera enormemente. Cuando el aire viaja más rápido, su presión cae en picada y crea una poderosa succión que pega las llantas al suelo. Este agarre invisible permite tomar curvas muy cerradas a alta velocidad con total seguridad sin derrapar. En las rectas largas, actuadores en los alerones aplanan los flaps para reducir la resistencia al aire y ahorrar energía. Sin embargo, si el chasis baja demasiado cerca del asfalto (por debajo de diecinueve milímetros en este modelo), el flujo de aire se estrangula. La succión colapsa de golpe, la suspensión empuja el auto hacia arriba y se desata un rebote violento y rítmico antes de que el aire vuelva a fluir.',
 'deep_es': 'La física profunda de este sistema se basa en el duelo constante entre dos fuerzas: '
            'la aceleración del flujo en la garganta Venturi y la fricción viscosa en la capa '
            'límite del difusor trasero. En el modelo ilustrativo de esta página (cuyos controles representan parámetros conceptuales sin recalcular las lecturas fijas), el primer parámetro es la altura de manejo respecto al asfalto: al estrechar la garganta, el aire acelera (hasta un valor asumido de 1.96 U_∞ a 26 mm) y aumenta la succión. El segundo parámetro representa el ángulo de los flaps activos entre Corner Mode (antes modo Z) para curvas y Straight Mode (antes modo X) para rectas. El umbral crítico del modelo se ubica cerca de diecinueve milímetros: por debajo de esa altura, el aumento adverso de presión en el difusor vence el momento de la capa límite, falla el sellado por vórtices y el flujo se separa. La '
            'amortiguación del chasis se vuelve negativa y nace una oscilación de ciclo límite '
            'llamada porpoising. Combinar túneles de viento con modelos de aprendizaje automático para predecir este umbral es, en esta página, una propuesta no probada; el reglamento 2026 solo permite el Straight Mode en zonas de activación designadas.',
 'act1_dropcap_es': (
     'El piso de un auto de Fórmula 1 vuela a un par de centímetros de la pista. Demasiado alto, y se fuga el remolino de aire que sella sus bordes. Unos milímetros de más hacia abajo, y el flujo bajo el auto se desprende y el auto empieza a rebotar. ¿Qué tan bajo puede correr un auto '
     'antes de que falle la succión que lo pega al suelo? En 1977, Colin Chapman y Peter Wright, del Team Lotus, presentaron autos que usaban así el piso. Los autos de carreras habían desarrollado enormes alas invertidas '
     'sobre puntales altos, y esas alas generaban tanta resistencia que limitaban la velocidad en las rectas y '
     'gastaban combustible. Chapman y Wright le dieron a toda la parte inferior del auto la forma de un ala '
     'invertida, y usaron el asfalto en movimiento para estrechar y acelerar el aire que pasa por debajo. Al '
     'encerrar los pontones laterales en túneles que primero se estrechan y luego se abren, convirtieron el fondo '
     'del auto en una fuente de succión. El Lotus 78 de 1977, y el Lotus 79 que ganó el campeonato mundial en 1978, corrían a escasos milímetros del suelo, jalados hacia él.'
 ),
 'act1_body_es': (
     'Después de que se prohibieron los faldones deslizantes por razones de seguridad, los ingenieros de carreras '
     'aprendieron a sellar con aire la zona de baja presión bajo el piso, usando vórtices que giran a lo largo de '
     'sus bordes. Los túneles de efecto suelo regresaron a las carreras en 2022, y con ellos volvió una '
     'inestabilidad: el porpoising. Por debajo de una altura crítica de unos 18 a 20 mm, el aire se desprende de '
     'la superficie en la parte trasera del piso, donde el conducto se ensancha. La carga aerodinámica se '
     'desploma, los resortes rígidos empujan el auto hacia arriba, el flujo se vuelve a adherir y el ciclo se '
     'repite de cinco a siete veces por segundo.\n\nEn términos técnicos, los aerodinamistas sellan el fondo mediante vórtices longitudinales de borde (modelados aquí con un perfil de Lamb–Oseen, circulación Gamma_v = oint u . dl) y estructuras de outwash del ala delantera que desvían la estela turbulenta de las llantas lejos de la garganta del difusor (Zhang, Toet y Zerihan, Applied Mechanics Reviews, DOI 10.1115/1.2110263). Cuando los túneles Venturi profundos regresaron en 2022, reapareció una inestabilidad aeroelástica no lineal: el porpoising. En nuestro modelo simplificado, debajo de una altura crítica h_crit ~ 18–20 mm, los gradientes adversos de presión en el difusor trasero provocan la separación de la capa límite; la carga colapsa, los resortes rígidos de heave empujan el chasis hacia arriba, el flujo vuelve a adherirse y el auto entra en un ciclo límite de 5–7 Hz. Para 2026, la Sección C (Artículo C3) de la FIA adoptó un piso principal más plano con difusor trasero revisado para reducir la sensibilidad a la altura y sumó alerones móviles delantero y trasero controlados por la ECU —alternando entre Corner Mode de alta carga (antes llamado Z-Mode) y Straight Mode de baja resistencia (antes X-Mode)—, mientras el esfuerzo superficial sigue observándose en pruebas con pintura fluorescente flo-vis.'
 ),
 'act1_stakes_es': 'Rastrear este camino revela cómo la física de fluidos clásica se encuentra con límites modernos severos. En 1797, Giovanni Battista Venturi descubrió que el agua que fluye a través de una tubería restringida acelera mientras su presión lateral cae, recuperándose aguas abajo en una conicidad suave. Daniel Bernoulli y Leonhard Euler codificaron esta ley de conservación no viscosa, pero el aire real posee viscosidad. A velocidades de carrera que superan las doscientas millas por hora, las moléculas de aire se adhieren a las superficies de fibra de carbono, creando una capa límite lenta. Cuando los aerodinamistas reducen la altura libre por debajo de los veinte milímetros para buscar la máxima carga aerodinámica, el gradiente de presión adverso en el difusor trasero en expansión se vuelve demasiado pronunciado para que la fatigada capa límite pueda ascender. El flujo se separa violentamente, destruyendo la succión en una fracción de segundo. Este colapso abrupto es la razón por la cual las aproximaciones sin fricción no son suficientes en las carreras; el éxito requiere dominar las capas de cizalladura viscosas inestables, la ruptura del vórtice y el resorte aeroelástico no lineal.',
 'pullquote_es': (
     'En el modelo de esta página, la carga aerodinámica es máxima con el piso a 24 mm de la pista; por debajo de '
     '19 mm el flujo se desprende y el auto rebota.'
 ),
 'act2_analogy_es': 'Analogía cotidiana: Sostén ligeramente por el mango una cuchara de acero inoxidable y acerca su dorso curvo a un chorro suave de agua de la llave. El agua se pega a la curva y se desvía, y al desviarse jala la cuchara hacia el chorro. Si la acercas demasiado y perturbas la salida, el chorro se separa, el jalón desaparece y la cuchara rebota en un golpeteo rápido. Es solo una imagen casera aproximada del porpoising: un chorro de agua al aire libre no es lo mismo que el aire apretado bajo un piso en movimiento.',
 'act2_plain_primer_es': 'Analicemos paso a paso cómo nuestras dos perillas de ajuste físico controlan este comportamiento. La primera perilla es la Altura de la Garganta del Piso. Cuando bajas el auto hacia la pista, comprimes el canal inferior como si apretaras una manguera de jardín. El aire entrante debe pasar por la garganta más estrecha mucho más rápido, creando una succión más profunda que empuja los neumáticos con fuerza contra el asfalto. La segunda perilla es el Ángulo del Flap del Ala Activa. En las curvas cerradas, las alas se mantienen verticales en modo de alta carga aerodinámica, guiando el aire limpiamente hacia la parte inferior del cuerpo y fijando las ruedas al suelo. Cuando el auto alcanza una recta, las alas se aplanan en modo de baja resistencia para atravesar el aire con mucha menos oposición. Pero si bajas demasiado la altura de conducción, el aire no puede expandirse suavemente hacia atrás. El flujo se estanca, la succión colapsa y el chasis rebota violentamente sobre sus resortes.',
 'act2_intuition_es': 'A medida que la altura de conducción h_ride disminuye de 55 mm hacia 22 mm, la conservación de la masa a través de la garganta convergente del fondo plano acelera la velocidad del flujo U_throat / U_inf, amplificando el coeficiente de carga aerodinámica -C_L(h) aproximadamente como (h_ride / L_chord)^(-alpha). Simultáneamente, un vórtice longitudinal en el borde del fondo con velocidad azimutal u_theta(r) = (Gamma_v / (2 pi r)) (1 - exp(-r^2 / r_c^2)) actúa como una cortina de fluido impermeable que evita que el aire ambiente de alta presión penetre bajo el fondo. Sin embargo, en este modelo, si h_ride cae por debajo de un umbral asumido h_crit ~ 19 mm, el gradiente de presión adverso dP/dx en el difusor trasero supera el criterio de separación turbulenta de Stratford: la ruptura del vórtice desprende el flujo del difusor, la carga aerodinámica cae bruscamente (modelada aquí como una pérdida ilustrativa >30%) y la ecuación de heave acoplada m z_ddot + c_a(z) z_dot + k_s z = -1/2 rho U^2 A C_L(z, delta_wing) sufre una bifurcación de Hopf hacia un porpoising autosostenido. Como propuesta no probada, introducir series temporales de sensores láser de altura y tomas de presión en la regresión simbólica de MilesCranmer/PySR (https://github.com/MilesCranmer/PySR, preimpreso de Cranmer 2023, arXiv:2305.01582) y en la identificación dispersa de sistemas dinámicos SINDy (Brunton, Proctor y Kutz 2016, DOI 10.1073/pnas.1517384113) podría ayudar a ajustar fronteras de entrada en pérdida de orden reducido. En pista, cualquier uso de ese ajuste quedaría limitado por el reglamento: bajo los Artículos C3.10.10(w) y C3.11.6(j) de la FIA 2026, el despliegue de Straight Mode se limita a zonas de activación designadas.',
 'act2_deepening_es': 'La física subyacente depende del acoplamiento no lineal entre la succión del fondo plano y la dinámica de la suspensión vertical del chasis. El difusor trasero expansivo actúa como una bomba fluidodinámica, basándose en la mezcla turbulenta en la capa límite para superar el aumento de la presión estática. Cuando el fondo desciende demasiado cerca del suelo, el espesor de desplazamiento de la capa límite del fondo se fusiona con la capa límite de la pista, estrangulando el área efectiva de la garganta. Debido a que la tasa de cambio de la carga aerodinámica con respecto a la altura de conducción cambia de signo de positivo a negativo, el coeficiente de amortiguamiento aerodinámico efectivo c_a(z) se vuelve negativo. La energía de la corriente de aire libre se bombea directamente al modo de heave mecánico del chasis. Al mismo tiempo, el ángulo del flap activo del ala altera la condición de contorno de la presión de salida del difusor. En este modelo ilustrativo, aplanar el flap trasero a seis grados (Straight Mode) descarga el piso y alivia el gradiente de presión adverso en el difusor, lo que retrasa la separación de la capa límite; el folio no ha calculado ni medido ese efecto.',
 'act4_human_ai_es': 'Bajo las estrictas Restricciones de Pruebas Aerodinámicas (ATR) de la FIA, que limitan la ocupación del túnel de viento y las teraflops-hora de CFD, un equipo podría, como propuesta no probada, combinar la Velocimetría de Imágenes de Partículas (PIV) y las estrías de pintura flo-vis fluorescente con sustitutos de Operadores Neuronales de Fourier (Folio M.07) para estudiar cómo se comporta el piso cuando los alerones cambian entre Corner Mode y Straight Mode. El acoplamiento de los Operadores Neuronales de Fourier y los resolvedores espectrales de capa límite de Chebyshev en DedalusProject/dedalus (DOI 10.1103/PhysRevResearch.2.023068) con ecuaciones simbólicas Pareto-óptimas de MilesCranmer/PySR (DOI 10.48550/arXiv.2305.01582) es una vía hacia gemelos digitales aeroelásticos en tiempo real que aún requerirían verificación contra datos de túnel de viento, con las referencias del folio verificadas en el índice de citas Scite (DOI 10.1162/qss_a_00146).',
 'act4_deepening_es': 'Mirando hacia la próxima generación de descubrimientos aerodinámicos, los ingenieros están uniendo la Velocimetría de Imágenes de Partículas de alta fidelidad en túnel de viento con sustitutos de aprendizaje automático para explorar envolventes de vuelo no cartografiadas. Bajo límites regulatorios estrictos en el tiempo de ejecución del túnel de viento y las horas de supercomputadora, los equipos no pueden ejecutar simulaciones completas de Navier–Stokes para cada impacto transitorio con los pianos y cada ráfaga de viento cruzado. En su lugar, las redes neuronales informadas por la física y los sustitutos espectrales aprenden el acoplamiento no lineal entre los actuadores de los flaps activos, las trayectorias de los vórtices del borde del fondo y la dinámica de cabeceo del chasis en tiempo real. Los aerodinamistas humanos plantean las condiciones de contorno y las restricciones de estabilidad, mientras que los algoritmos simbólicos automatizados buscan perfiles de ala que maximicen la robustez de la carga aerodinámica frente a transitorios repentinos de la altura de conducción. La pregunta fundamental es si las superficies activas adaptativas pueden detectar activamente el desprendimiento inminente de la capa límite mediante microsensores de presión y suprimir el porpoising antes de que comience el primer ciclo de oscilación, convirtiendo una inestabilidad fluida violenta en un colchón perfectamente controlado de carga aerodinámica a alta velocidad.',
 'disc_body_es': 'Basado en la revisión de aerodinámica de autos de carrera de Joseph Katz (Annu. Rev. Fluid Mech. 2006, DOI 10.1146/annurev.fluid.38.050304.092016) y en Zhang, Toet y Zerihan (2006, DOI 10.1115/1.2110263), este folio modela el porpoising de túneles Venturi tipo 2022 como una bifurcación de Hopf de la dinámica de la altura de conducción, junto con los alerones móviles delantero y trasero de la Sección C FIA 2026 que alternan entre Corner Mode y Straight Mode (llamados preliminarmente Z-Mode y X-Mode).',
 'steps_es': [
     'Etapa 1 (Control de Outwash del ala delantera y Tire Squirt): Los vórtices de las puntas de las alas y de los deflectores del fondo, que rotan en direcciones opuestas, desvían la estela turbulenta de los neumáticos delanteros hacia el exterior, suministrando presión total limpia al fondo.',
     'Etapa 2 (Aceleración en la garganta Venturi del fondo, modelo a h_ride = 26 mm): Un flujo asumido de 1.96 U_∞ en la garganta da una succión no viscosa −C_p = 2.84 junto con una carga ilustrativa −C_L = 3.38.',
     'Etapa 3 (Transición Aero Activa 2026 Corner/Z-Mode vs. Straight/X-Mode): En este modelo ilustrativo, aplanar los flaps delanteros y traseros a δ_wing = 6° en rectas (Straight Mode, antes X-Mode) reduce la resistencia un 38% y descarga el fondo.',
     'Etapa 4 (Separación de Stratford y Bifurcación de Hopf del Porpoising, modelo h_ride < 19 mm): En este modelo, estrangular la garganta debajo de 19 mm rompe el sellado por vórtices y activa una oscilación ilustrativa de ~6 Hz (5–7 Hz).',
 ],
 'rules_es': [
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
