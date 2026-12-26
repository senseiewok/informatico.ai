# -*- coding: utf-8 -*-
"""Open Bounties — Folio B.04: $1M Holcim Awards & $3M Global Cooling Prize: A Zero-Rebar 3D Graphic Statics Vault & Sky-Cooling Worked Example."""


FOLIO = {'slug': 'b04',
 'folio_id': 'B.04',
 'bounty_id': 'BOUNTY-A1',
 'cat': 'aec',
 'plate_slug': 'b04',
 'pillar_label_en': 'Architecture · Zero-Rebar & Passive Sky-Cooling',
 'pillar_label_es': 'Arquitectura · Bóvedas sin Acero y Enfriamiento Radiativo',
 'badge_en': 'GRAND CHALLENGE B.04 (A-1) · 8TH HOLCIM (CLOSED 2025) + COOLING PRIZE (2021)',
 'badge_es': 'GRAN RETO B.04 (A-1) · HOLCIM 8ª ED. (2025) + COOLING PRIZE (2021)',
 'title': '$1M Holcim Awards & $3M Global Cooling Prize: A Zero-Rebar 3D Graphic Statics Vault & Sky-Cooling Worked Example',
 'title_es': 'Premios Holcim ($1M) y Global Cooling ($3M): Ejemplo Explicado de Bóvedas 3D sin Acero y Enfriamiento Radiativo',
 'subtitle': 'An architectural and thermal explanation, not a design method: a 16 m parabolic arch thrust '
             'calculation and a linearized 8–13 μm noon sky-cooling balance that stays 5.2 °C below midday air '
             'under the stated assumptions; none of these numbers may be used on a real structure.',
 'subtitle_es': 'Una explicación arquitectónica y térmica, no un método de diseño: cálculo de empuje de un arco '
                'parabólico de 16 m y balance linealizado de enfriamiento en 8–13 μm que queda 5.2 °C bajo el aire '
                'del mediodía bajo supuestos declarados; ningún número aquí puede usarse en una estructura real.',
 'why_en': 'In hot climates, air conditioners draw heavy electric power and flat concrete roofs rely on steel bars whose manufacture emits carbon dioxide. This teaching model looks at two ways around them: a curved vault that carries its weight in compression, and a roof surface that sheds heat to the sky.',
 'why_es': 'En climas cálidos, el aire acondicionado exige mucha energía eléctrica y los techos planos de concreto dependen de varillas de acero cuya fabricación emite dióxido de carbono. Este modelo educativo examina dos maneras de evitarlos: una bóveda curva que sostiene su peso en compresión y una cubierta que cede calor al cielo.',
 'why_it_matters': 'In hot climates, air conditioners draw heavy electric power and flat concrete roofs rely on steel bars whose manufacture emits carbon dioxide. This teaching model looks at two ways around them: a curved vault that carries its weight in compression, and a roof surface that sheds heat to the sky.',
 'governing_law': '∑ A_f n_f = 0 (3D context; model H = qL²/8f = 100 kN, 0 kg rebar fixed) · q_net = 158.0 ε_IR − q_atm − '
                  '(1 − R_sol) I_sol = 98.4 W/m² (ΔT = −5.2 °C)',
 'governing_law_latex': r"\sum A_f n_f = 0, \\ \left(H = \frac{q L^2}{8 f} = 100\;\mathrm{kN},\; 0\;\mathrm{kg\;rebar}\right), \\ q_{\mathrm{net}} = 158.0\,\varepsilon_{\mathrm{IR}} - q_{\mathrm{atm}} \\ - (1 - R_{\mathrm{sol}})I_{\mathrm{sol}} = 98.4\;\mathrm{W/m^2}, \\ (\Delta T = -5.2\,^\circ\mathrm{C})",
 'pass_pill_en': 'PASS · H = 100 kN · 98.4 W/m² (−5.2 °C)',
 'pass_pill_es': 'APROBADO · H = 100 kN · 98.4 W/m² (−5.2 °C)',
 'verifier_script': 'bounties/bounty_a1_graphic_statics_sky_cooling.py',
 'skill_dir': 'skills/bounties/b04',
 'skill_name': 'bounty-b04-graphic-statics-sky-cooling',
 'primary_doi': '10.1016/j.cad.2015.01.006',
 'scite_summary': 'Scite index [observed: Scite ML citation classification]: Akbarzadeh et al. (2015) 93 citing '
                  'publications (statement tallies: 0 supporting, 55 mentioning, 0 contrasting; cache fetched 2026-11-08); '
                  'Mandal et al. (2018) 2,339 citing publications (statement tallies: 24 supporting, 1,653 mentioning, 4 contrasting; '
                  'cache fetched 2026-11-21); zero retraction notices.',
 'date_published': '2026-11-04',
 'date_redated': '2026-11-15',
 'current_edition': 'REV 1.3',
 'reading_time': '12 MIN READ',
 'companion_folios': [('architecture',
                       'a11',
                       'Folio A.11',
                       '3D Polyhedral Graphic Statics & Zero-Rebar Stone Vaults'),
                      ('architecture',
                       'a12',
                       'Folio A.12',
                       'Tensegrity Cable Domes & 8–13 μm Sky-Cooling Canopies'),
                      ('architecture',
                       'a01',
                       'Folio A.01',
                       "Funicular Thrust Surfaces & the Middle-Third Rule"),
                      ('architecture',
                       'a08',
                       'Folio A.08',
                       'Daytime Radiative Sky-Cooling Roofs & Phase-Change Walls')],
 'external_links': [('Holcim Foundation Awards (Eighth Cycle, Concluded Nov 2025, Projects in Development)',
                     'https://www.holcimfoundation.org/'),
                    ('Global Cooling Prize ($3M, Closed 2021 Archive)', 'https://globalcoolingprize.org/'),
                    ('compas-dev/compas (ETH Zürich BRG)', 'https://github.com/compas-dev/compas'),
                    ('NREL/EnergyPlus (Building Thermal Engine)',
                     'https://github.com/NREL/EnergyPlus')],
 'act1_dropcap': 'Hang a chain between two posts and gravity pulls each link in tension. Turn that curve upside down and gravity presses the blocks of an arch together instead. In 1864 the Scottish engineer W. J. M. Rankine described such a balance of forces in three dimensions. The forces at a joint balance, he stated, when they are perpendicular to the faces of a closed polyhedron and proportional to their areas. James Clerk Maxwell answered the same year with a way to draw such reciprocal figures. If that force solid does not close, the forces at the joint are not in balance. Long before, Roman and Catalan masons had stacked thin brick and cut stone into curved vaults that carried their own weight in compression without iron bars. Rankine and Maxwell turned that craft intuition into geometry that modern software can draw and check. This page asks two plain questions: how hard does a stone arch push sideways on its supports, and, separately, can a roof stay cooler than the noon air without electricity? Any real vault still requires site-specific structural engineering.',
 'act1_body': 'This folio is an explanation of a simplified two-equation model, not a structural or thermal '
              'design method, and none of its numbers may be used on a real structure. At ETH Zürich, Masoud '
              'Akbarzadeh, Tom Van Mele, and Philippe Block formulated three-dimensional funicular polyhedral '
              'frames and convex polyhedral force diagrams (DOI 10.1016/j.cad.2015.01.006), later implemented in '
              'the open-source COMPAS framework. Neither our Python harness nor the browser sliders below run '
              'COMPAS or solve a 3D force mesh: they evaluate the 2D parabolic-arch thrust H = qL²/(8f) under '
              'assumed L = 16.0 m and q = 8.0 kN/m, while 0.0 kg rebar and 72.0% concrete mass saving are fixed '
              'illustrative constants in the script. On the thermal side, Raman et al. (2014, DOI '
              '10.1038/nature13883) reported 4.9 °C sub-ambient daytime cooling with a HfO₂/SiO₂ multilayer '
              'cooler, and Mandal et al. (2018, DOI 10.1126/science.aat9513) reported porous P(VdF-HFP) polymer '
              'coatings with solar reflectance about 0.96 and atmospheric-window emissivity about 0.97. Our '
              'linearized noon balance assumes R_sol = 0.97, ε_IR = 0.96, an 8–13 μm window blackbody factor of '
              '158.0 W/m², q_atm = 23.3 W/m², I_sol = 1,000 W/m², and h_c = 18.9 W/(m²·K) to compute '
              'q_net = 98.4 W/m² and ΔT = −5.2 °C under the stated assumptions. No vault combining both has been '
              'built or tested.',
 'pullquote': "In this page's noon model, a roof that reflects 97 percent of sunlight stays 5.2 degrees Celsius cooler than the air, using no electricity.",
 'act1_title': 'Act I — A hanging chain, a closed polyhedron, a stone arch',
 'chronology': [('1864', 'W. J. M. Rankine states the equilibrium of polyhedral frames; James Clerk Maxwell publishes his method for reciprocal figures.'),
                ('1966–1995',
                 'Jacques Heyman sets out the safe theorem for masonry in his 1966 paper (DOI '
                 '10.1016/0020-7683(66)90018-7) and returns to the subject in the book The Stone '
                 'Skeleton (1995, DOI 10.1017/cbo9781107050310).'),
                ('2014–2015',
                 'Aaswath Raman et al. report 4.9 °C daytime radiative cooling below ambient air with a '
                 'HfO₂/SiO₂ photonic cooler (DOI 10.1038/nature13883); Akbarzadeh, Van Mele & Block publish '
                 '3D funicular polyhedral graphic statics (DOI 10.1016/j.cad.2015.01.006).'),
                ('2018',
                 'Jyotirmoy Mandal et al. report hierarchically porous P(VdF-HFP) polymer coatings with '
                 'solar reflectance about 0.96 and atmospheric-window emissivity about 0.97 (DOI '
                 '10.1126/science.aat9513).')],
 'act2_intuition': 'Under the stated assumptions of a 16.0 m span parabolic arch carrying q = 8.0 kN/m uniform '
                   'line load with crown rise f = 2.56 m (f/L = 0.160), horizontal abutment thrust is '
                   'H = qL² / (8f) = 100.00 kN (the readout label appends "0 kg rebar" as fixed text). Under '
                   'assumed I_sol = 1,000 W/m² noon sun, R_sol = 0.97 absorbs 30.0 W/m² while the 8–13 μm '
                   'term 158.0 × 0.96 = 151.68 W/m² minus assumed q_atm = 23.3 W/m² yields simulated '
                   'q_net = 98.4 W/m² and ΔT = −98.38 / 18.9 = −5.2 °C.',
 'sliders': [{'id': 'tp-bounty-s0',
              'label': 'Vault Crown Rise f (m, L = 16 m)',
              'min': 1.6,
              'max': 4.0,
              'step': 0.08,
              'value': 2.56,
              'unit': 'f = '},
             {'id': 'tp-bounty-s1',
              'label': 'Solar Reflectance Albedo R_sol',
              'min': 0.85,
              'max': 0.99,
              'step': 0.01,
              'value': 0.97,
              'unit': 'R_sol = '}],
 'readouts': [{'label': 'Horizontal Vault Thrust H (0 kg rebar fixed)',
               'value': '100.00 kN (f/L = 0.160 · 0 kg rebar)'},
              {'label': 'Net Noon Sky Cooling q_net (Model)', 'value': '98.4 W/m² (≥ 80.0 W/m² folio target)'},
              {'label': 'Sub-Ambient ΔT at Noon (Model)', 'value': '−5.2 °C (≤ −4.5 °C folio target)'},
              {'label': 'Verifier Verdict (Worked Example)',
               'value': 'PASS · ZERO-REBAR + SUB-AMBIENT'}],
 'steps': ['Stage 1: 3D Reciprocal Polyhedron Context (Not Solved Live) — Minkowski closure ∑ A_f n_f = 0 '
           'motivates compression-only vaulting (Akbarzadeh et al. 2015); the harness holds 0.0 kg rebar and '
           '72.0% concrete mass saving as fixed illustrative constants rather than running COMPAS.',
           'Stage 2: 2D Parabolic Abutment Thrust — Evaluate H = qL² / (8f) = (8.0 × 16.0²) / (8 × 2.56) = '
           '100.00 kN at rise-to-span ratio f/L = 0.160 under assumed L = 16.0 m and q = 8.0 kN/m.',
           'Stage 3: Linearized 8–13 μm Window Balance — Under assumed window factor 158.0 W/m², ε_IR = 0.96, '
           'q_atm = 23.3 W/m², and I_sol = 1,000 W/m², compute q_rad = 151.68 W/m² and q_net = 151.68 − 23.3 − '
           '30.0 = 98.38 W/m² (displayed as 98.4 W/m²).',
           'Stage 4: Linearized Stagnation Depression — Divide q_net by assumed non-radiative coefficient '
           'h_c = 18.9 W/(m²·K) to estimate ΔT = −98.38 / 18.9 = −5.2 °C below ambient air.'],
 'rules': ['Scope & Parabolic Thrust Bound (Explanation Only, Not a Design Method): None of the numbers in this '
           'folio or harness may be used on a real structure (3D shell buckling, asymmetric loads, abutment '
           'settlement, and condensation are omitted). Under assumed L = 16.0 m and q = 8.0 kN/m (0.0 kg rebar '
           'fixed), crown rise f ≥ 1.60 m (f/L ≥ 0.100) keeps H = qL²/(8f) ≤ 160.0 kN.',
           'Linearized Noon Sky-Cooling Flux Bound: Under assumed 8–13 μm factor 158.0 W/m², q_atm = 23.3 W/m², '
           'I_sol = 1,000 W/m², and ε_IR = 0.96, q_net = 158.0 ε_IR − 23.3 − 1000(1 − R_sol) must satisfy '
           'q_net ≥ 80.0 W/m² (requiring R_sol ≥ 0.952).',
           'Sub-Ambient Stagnation Temperature Bound: Under assumed h_c = 18.9 W/(m²·K), ΔT = −q_net / 18.9 '
           'must satisfy ΔT ≤ −4.5 °C (requiring q_net ≥ 85.05 W/m², or R_sol ≥ 0.96 on the 0.01 slider step).'],
 'sidenote_1': {'kicker': 'SIDENOTE B.04-A · SOLAR REFLECTANCE SENSITIVITY IN THE LINEAR MODEL',
                'body': 'Under assumed 1,000 W/m² noon irradiance, each 0.01 drop in R_sol adds 10.0 W/m² of '
                        'absorbed solar heat; lowering R_sol from 0.97 to 0.88 cuts q_net from 98.4 to 8.4 W/m².'},
 'sidenote_2': {'kicker': 'SIDENOTE B.04-B · FIXED 72% MASS CONSTANT & REAL SHELL LIMITS',
                'body': 'The 72.0% mass reduction in the Python script is an assumed illustrative constant, not '
                        'a solved slab comparison; real unreinforced shells require buckling, joint-slip, and '
                        'seismic checks.'},
 'walkthrough': ['Check the reference point at f = 2.56 m and R_sol = 0.97: H = 100.00 kN, '
                 'q_net = 98.4 W/m², and ΔT = −5.2 °C (PASS).',
                 'Click [⚡ Counterfactual Axiom-Knockout], which sets f = 1.60 m (H = 160.00 kN) and R_sol = '
                 '0.88: absorbed solar heat rises to 120.0 W/m², dropping q_net to 8.4 W/m² (ΔT = −0.4 °C) and '
                 'failing the cooling bounds.',
                 'In the Python harness, run --planted-defect to check both f = 1.20 m (H = 213.33 kN > 160.0 '
                 'kN) and R_sol = 0.88 (q_net = 8.4 W/m² < 80.0 W/m²).'],
 't0_t1_certified': ['Self-contained 2D parabolic thrust and linearized 8–13 μm noon balance script in '
                     'bounties/bounty_a1_graphic_statics_sky_cooling.py (< 0.05 s runtime, with 3 --planted-defect '
                     'controls; does not execute COMPAS, FEniCS, or EnergyPlus; none of its numbers may be used on a real structure).',
                     'Citations checked against Crossref and Scite [observed: Scite ML citation classification]: '
                     'Akbarzadeh et al. (2015, DOI 10.1016/j.cad.2015.01.006, 93 citing publications; statement tallies: '
                     '0 supporting, 55 mentioning, 0 contrasting; cache fetched 2026-11-08) and Mandal et al. (2018, DOI '
                     '10.1126/science.aat9513, 2,339 citing publications; statement tallies: 24 supporting, 1,653 mentioning, '
                     '4 contrasting; cache fetched 2026-11-21).',
                     'Raman et al. (2014, DOI 10.1038/nature13883, 3,848 citing publications; statement tallies: '
                     '16 supporting, 2,657 mentioning, 1 contrasting; cache fetched 2026-12-01) and Heyman (1995, DOI '
                     '10.1017/cbo9781107050310, 501 citing publications; statement tallies: 7 supporting, 284 mentioning, '
                     '0 contrasting; cache fetched 2026-11-30) show zero retraction notices in cache.'],
 't2_t3_open_horizon': ['Holcim Foundation Awards (eighth cycle closed February 2025, winners named Venice '
                        'November 2025, projects in development only) & Global Cooling Prize ($3M, closed 2021): '
                        'any real engineering validation would require a commissioned building or instrumented '
                        'outdoor prototype testing multi-year soiling, wind, buckling, and humidity condensation.'],
 'sources': ['Akbarzadeh, M., Van Mele, T., & Block, P. (2015). On the equilibrium of funicular '
             'polyhedral frames and convex polyhedral force diagrams. Computer-Aided Design, 63, '
             '118–128. DOI 10.1016/j.cad.2015.01.006',
             'Mandal, J., Fu, Y., Overvig, A. C., Jia, M., Sun, K., Shi, N. N., Zhou, H., Xiao, '
             'X., Yu, N., & Yang, Y. (2018). Hierarchically porous polymer coatings for highly '
             'efficient passive daytime radiative cooling. Science, 362(6412), 315–319. DOI '
             '10.1126/science.aat9513',
             'Raman, A. P., Anoma, M. A., Zhu, L., Rephaeli, E., & Fan, S. (2014). Passive '
             'radiative cooling below ambient air temperature under direct sunlight. Nature, '
             '515(7528), 540–544. DOI 10.1038/nature13883',
             'Heyman, J. (1966). The stone skeleton. International Journal of Solids and Structures, '
             '2(2), 249–279. DOI 10.1016/0020-7683(66)90018-7',
             'Heyman, J. (1995). The Stone Skeleton: Structural Engineering of Masonry '
             'Architecture. Cambridge University Press. DOI 10.1017/cbo9781107050310'],
 'act1_plain_bridge': 'On hot summer afternoons, air conditioners hum across city blocks. They draw heavy '
                      'electric power indoors while pushing warm exhaust back onto the street. Flat concrete '
                      'roofs overhead also rely on steel reinforcement bars whose manufacture emits carbon '
                      'dioxide. This essay examines two physical ideas side by side in a simplified teaching '
                      'explanation, not a structural or thermal design method, and none of its numbers may be '
                      'used on a real structure. Curved stone and tile vaults carry weight by pressing blocks '
                      'together in compression rather than bending internal steel. Ten kilometers overhead, a '
                      'clear sky lets a narrow band of heat radiation pass straight out toward cold space. '
                      'In this linearized noon model, a roof surface reflecting ninety-seven percent of '
                      'sunlight while radiating infrared heat to deep space stays five degrees cooler than '
                      'outdoor air using zero electricity.',
 'act1_stakes': 'In hot and arid climates, mechanical cooling and structural concrete represent major '
                'components of a building\'s operational energy and embodied material budget. Flat flexural '
                'floor and roof slabs require internal tensile steel reinforcement to resist bending moments, '
                'whereas curved masonry and thin-tile vaults have spanned halls in compression when buttressed '
                'at their supports (Heyman 1995, DOI 10.1017/cbo9781107050310). Sizing three-dimensional '
                'compression networks once relied on hanging-chain models or hand graphic statics before '
                'polyhedral formulations automated dual force cells (Akbarzadeh et al. 2015, DOI '
                '10.1016/j.cad.2015.01.006). The Holcim Foundation Awards (eighth cycle; entries closed in '
                'February 2025, winners named in November 2025) recognized projects that were in development '
                'and not yet complete, and the '
                'three-million-dollar Global Cooling Prize (2018–2021) evaluated room air-conditioning '
                'prototypes. Neither accepts speculative submissions or sets the thresholds used here: pairing '
                'zero-rebar compression statics with sub-ambient daytime radiative sky cooling is this folio\'s '
                'own worked-example target, presented strictly as an educational explanation whose numbers may '
                'not be used on a real structure.',
 'act2_analogy': 'Bracing your palms outward against two narrow hallway walls while remembering morning frost '
                 'on a parked car\'s windshield offers an everyday picture of these two mechanisms. When you '
                 'lean your hands against opposite walls, your arms carry load in compression toward the '
                 'supports without internal tension cables; arch your arms high and the sideways push stays '
                 'modest, whereas lowering your arms nearly flat makes the outward shove surge. Outdoors on a '
                 'clear night, frost can form on glass even when air stays slightly above freezing because '
                 'glass radiates infrared heat upward through clear sky faster than surrounding air warms it. '
                 'The analogy stops at uneven loads and midday sun: real masonry shells can buckle or hinge '
                 'under asymmetric wind, live loads, or support settlement, and a sunlit roof under 1,000 W/m² '
                 'irradiance heats up unless a specialized coating reflects over ninety-five percent of solar '
                 'light while emitting in the 8–13 μm infrared window.',
 'act2_plain_primer': 'In the Act III interactive workbench, two sliders vary the simplified model parameters. '
                      'The first slider adjusts Vault Crown Rise from 1.60 meters to 4.00 meters across an '
                      'assumed sixteen-meter span under an eight-kilonewton-per-meter line load. At the '
                      'reference height of 2.56 meters, horizontal abutment thrust is 100.00 kilonewtons; '
                      'dragging the slider down to 1.60 meters raises thrust to 160.00 kilonewtons. The second '
                      'slider varies Solar Reflectance Albedo from 0.85 to 0.99. At 0.97, the linearized noon '
                      'balance gives 98.4 watts per square meter of net cooling and an estimated 5.2 °C drop '
                      'below ambient air; below 0.96 on the slider grid, the −4.5 °C depression target is '
                      'missed. Clicking the Counterfactual Axiom-Knockout button sets crown rise to 1.60 meters '
                      'and solar reflectance to 0.88 together: thrust reaches 160.00 kilonewtons while absorbed '
                      'solar heat rises to 120.0 watts per square meter, reducing net cooling to 8.4 watts per '
                      'square meter (ΔT = −0.4 °C).',
 'distill_diagram_es': {
     'analogy_title': 'Arco de piedra arriostrado y radiador al cielo frío',
     'analogy_sub': 'Empuje de arco parabólico unido al balance térmico linealizado de 8–13 μm',
     'force_a_title': 'Flecha de bóveda en clave (f, L = 16 m)',
     'force_a_sub': 'Mayor flecha reduce el empuje parabólico 2D H = qL^2 / (8f)',
     'force_b_title': 'Albedo solar fotónico (R_sol)',
     'force_b_sub': 'Reflejar 97% de 1,000 W/m2 al mediodía deja enfriamiento neto en 8–13 μm',
     'threshold_title': 'Cotas del ejemplo didáctico',
     'threshold_eq': 'H <= 160 kN, q_net >= 80 W/m2, ΔT <= -4.5 °C',
     'threshold_sub': 'Constante supuesta de 0 kg de varilla con balance linealizado al mediodía',
     'threshold_pass': 'APROBADO: H = 100 kN (0 kg fijo), q_net = 98.4 W/m2 (ΔT = -5.2 °C modelo)',
     'threshold_fail': 'FALLA: H > 160 kN (f < 1.60 m) o bajo albedo rompe ΔT <= -4.5 °C',
 },
 'distill_diagram': {'analogy_title': 'Braced Stone Arch & Cold Sky Radiator',
                     'analogy_sub': 'Parabolic arch thrust paired with a linearized 8–13 μm noon heat balance',
                     'force_a_title': 'Vault Crown Rise (f, L = 16 m)',
                     'force_a_sub': 'Higher crown rise lowers 2D parabolic thrust H = qL^2 / (8f)',
                     'force_b_title': 'Photonic Solar Albedo (R_sol)',
                     'force_b_sub': 'Reflecting 97% of 1,000 W/m2 noon sun leaves net 8–13 um cooling',
                     'threshold_title': 'Worked-Example Bounds',
                     'threshold_eq': 'H <= 160 kN, q_net >= 80 W/m2, DT <= -4.5 C',
                     'threshold_sub': 'Assumed 0 kg rebar constant with sub-ambient linearized noon balance',
                     'threshold_pass': 'PASS: H = 100 kN (0 kg fixed), q_net = 98.4 W/m2 (DT = -5.2 °C model)',
                     'threshold_fail': 'FAIL: H > 160 kN (f < 1.60 m) or low albedo breaches DT <= -4.5 C',
                     'caption': 'Conceptual diagram pairing 2D parabolic arch thrust with the linearized '
                                '8–13 μm atmospheric-window energy balance (teaching model only).'},
 'act2_deepening': 'The worked example in Bounty B.04 pairs a two-dimensional parabolic arch thrust formula '
                   'with a linearized steady-state radiative cooling balance. In three-dimensional graphic '
                   'statics (Akbarzadeh et al. 2015), a primal form network and a dual force network of closed '
                   'convex polyhedral cells satisfy Minkowski face-normal closure sum(A_f n_f) = 0 so bar '
                   'forces remain compressive. Our offline script does not build a polyhedral mesh; instead, '
                   'it holds 0.0 kilograms of rebar and 72.0% concrete mass saving as fixed constants and '
                   'evaluates the two-dimensional parabolic arch relation H = qL^2 / (8f) under assumed span '
                   'L = 16.0 meters and uniform line load q = 8.0 kN/m. At crown rise f = 2.56 meters '
                   '(f/L = 0.160), H = (8.0 * 16.0^2) / (8 * 2.56) = 100.00 kN. Thermally, rather than '
                   'integrating Planck spectra across wavelength and zenith angle as in Raman et al. (2014), '
                   'the script uses a linearized noon balance mixing assumed constants: upward window emission '
                   'q_rad = 158.0 * epsilon_IR = 151.68 W/m2 at assumed epsilon_IR = 0.96, minus assumed '
                   'atmospheric counter-radiation q_atm = 23.3 W/m2 and absorbed solar irradiance '
                   '1000.0 * (1 - 0.97) = 30.0 W/m2, giving q_net = 98.38 W/m2. Dividing by an assumed '
                   'non-radiative transfer coefficient h_c = 18.9 W/(m2*K) yields an estimated stagnation '
                   'depression of -5.2 °C under the stated assumptions.',
 'act4_human_ai': 'Moving from a two-equation teaching calculation toward an actual building project would '
                  'require licensed engineers, site testing, and full numerical solvers that are not executed '
                  'in this repository. In such an external workflow, human architects and structural engineers '
                  'would set site geometry, soil restraint, and code load combinations, while ETH Zürich\'s '
                  'open-source COMPAS libraries could generate and check three-dimensional reciprocal force '
                  'polyhedra across asymmetric load cases. A nonlinear finite-element package such as '
                  'FEniCS/dolfinx could then model dry-joint contact, geometric imperfection buckling, and '
                  'seismic drift, while NREL\'s EnergyPlus engine could simulate hourly sky-temperature '
                  'variation, indoor thermal mass, humidity dew-point margins, and roof soiling over an annual '
                  'weather file. Separating what our lightweight Python script computes today from what a '
                  'real design workflow would demand keeps open-source exploration honest and ensures none of '
                  'these illustrative numbers are mistaken for construction calculations.',
 'act4_deepening': 'Simplified algebraic models help build physical intuition only when their failure bounds '
                   'and untested assumptions stay explicit. Coating reflectivity may degrade outdoors under '
                   'dust, ultraviolet exposure, or condensation, and an unreinforced shell that satisfies a '
                   'uniform parabolic thrust line could still fail by snap-through buckling or support slip. '
                   'Within its stated toy-model domain, bounty_a1_graphic_statics_sky_cooling.py checks three '
                   'inequalities alongside the fixed 0.0 kg rebar constant: horizontal thrust H <= 160.0 kN '
                   '(f >= 1.60 m at L = 16.0 m, q = 8.0 kN/m), net noon cooling flux q_net >= 80.0 W/m², and '
                   'linearized temperature drop Delta_T <= -4.5 °C (which requires q_net >= 85.05 W/m² at '
                   'h_c = 18.9 W/(m²·K)). Running the script with --planted-defect exercises three negative '
                   'controls: reducing crown rise to f = 1.20 m raises thrust to 213.33 kN (> 160.0 kN), '
                   'setting solar reflectance to R_sol = 0.88 cuts q_net to 8.4 W/m² (< 80.0 W/m²), and '
                   'setting R_sol = 0.954 yields q_net = 82.4 W/m² (≥ 80.0 W/m²) while Delta_T = -4.4 °C '
                   'still misses the -4.5 °C bound.',
 'plain_es': 'En las tardes más calurosas del verano, los equipos de aire acondicionado exigen mucha energía '
             'eléctrica en las ciudades y expulsan aire caliente hacia las banquetas. Los techos planos '
             'convencionales también emplean toneladas de varilla de acero cuya fabricación genera emisiones '
             'de carbono. Este ensayo presenta una explicación educativa, no un método de diseño estructural '
             'ni térmico, y ninguno de sus números puede usarse en una estructura real. Las bóvedas curvas de '
             'piedra o tabique sostienen su peso apretando las piezas entre sí en compresión, sin acero en '
             'tensión, mientras el cielo despejado deja escapar radiación infrarroja. En este modelo '
             'linealizado al mediodía, una superficie que refleja el noventa y siete por ciento del sol e '
             'irradia calor infrarrojo al espacio queda cinco grados bajo el aire exterior sin gastar '
             'electricidad.',
 'deep_es': 'Aviso de alcance: este folio es una explicación de un modelo simplificado, no un método de '
            'diseño estructural ni térmico, y ninguno de sus números puede utilizarse en una estructura real. '
            'Aunque el contexto teórico proviene de los poliedros de fuerza 3D de Minkowski sum(A_f n_f) = 0 '
            '(Akbarzadeh et al. 2015), el script no ejecuta COMPAS: fija 0.0 kg de varilla y 72.0% de ahorro '
            'de masa como constantes ilustrativas y evalúa el empuje parabólico 2D H = qL² / (8f) = 100.00 kN '
            'bajo L = 16.0 m, f = 2.56 m y q = 8.0 kN/m supuestos. En la cubierta, usa un balance linealizado '
            'con factor de ventana de 158.0 W/m², ε_IR = 0.96, q_atm = 23.3 W/m², I_sol = 1,000 W/m² y '
            'h_c = 18.9 W/(m²·K), obteniendo q_net = 98.4 W/m² y ΔT = −5.2 °C con R_sol = 0.97.',
 'easy_history_title_en': "How Human Pioneers Reached This Question: From Catalan Vaults & Rankine's Polyhedra to Daytime Sky-Cooling",
 'easy_history_title_es': 'Cómo los Pioneros Llegaron a Esta Pregunta: De las Bóvedas Tabicadas y los Poliedros de Rankine al Enfriamiento Radiativo',
 'easy_history_en': "For centuries, masons across Mesopotamia, Rome, and Catalonia built stone and thin-tile vaults that stood without internal steel bars. In 1675, Robert Hooke claimed the secret of the arch and printed it as a scrambled Latin puzzle. The answer came out in 1705, after his death: 'As hangs the flexible chain, so, inverted, stands the rigid arch.' Hang a chain between two posts and gravity pulls each link in tension; invert that catenary curve and gravity presses the blocks together in compression under that same load. In 1864, the Scottish engineer W. J. M. Rankine took the idea into three dimensions: the forces at a joint balance when they are perpendicular to the faces of a closed polyhedron and proportional to their areas. James Clerk Maxwell answered the same year with a way to draw such reciprocal figures.\n\nNighttime sky cooling also has deep roots: builders in arid Persia froze ice in shallow Yakhchāl basins under clear night skies because dry air between 8 and 13 micrometers is largely transparent to thermal infrared radiation. Daytime cooling under direct sun remained elusive until Aaswath Raman et al. (2014) cooled a multilayer HfO₂/SiO₂ photonic mirror 4.9 °C below ambient air, and Jyotirmoy Mandal et al. (2018) reported porous P(VdF-HFP) polymer coatings with solar reflectance about 0.96 and window emissivity about 0.97. These reports are the literature context behind this folio's simplified paper calculation.",
 'easy_history_es': 'Durante siglos, los maestros constructores de Roma, España y México levantaron bóvedas de piedra y tabique (como la bóveda catalana y la bóveda tabicada mexicana) sin varillas de acero. En 1675, Robert Hooke anunció que tenía el secreto del arco y lo imprimió como un anagrama en latín. La respuesta salió a la luz en 1705, después de su muerte: «Como cuelga la cadena flexible, así, invertido, se sostiene el arco rígido». Si cuelgas una cadena entre dos postes, la gravedad tensa cada eslabón; al invertir esa curva bajo la misma carga, la gravedad comprime las dovelas entre sí. En 1864, el ingeniero escocés W. J. M. Rankine llevó la idea a tres dimensiones: las fuerzas en un nudo se equilibran cuando son perpendiculares a las caras de un poliedro cerrado y proporcionales a sus áreas. James Clerk Maxwell respondió ese mismo año con una forma de dibujar esas figuras recíprocas.\n\nEl enfriamiento hacia el cielo nocturno también tiene raíces antiguas en los estanques Yakhchāl de Persia, pues la atmósfera seca entre 8 y 13 micrómetros deja escapar calor infrarrojo hacia el espacio. Bajo el sol del mediodía, Aaswath Raman et al. (2014) reportaron 4.9 °C bajo el aire ambiente con un espejo multicapa de HfO₂/SiO₂, y Jyotirmoy Mandal et al. (2018) reportaron recubrimientos porosos de P(VdF-HFP) con reflectancia solar cercana a 0.96 y emisividad cercana a 0.97, base documental del modelo simplificado en papel de este folio.',
 'history_milestones': [{'year': '1675 & 1864',
                         'who_en': 'Hooke, Rankine & Maxwell',
                         'who_es': 'Hooke, Rankine y Maxwell',
                         'title_en': 'The Inverted Chain & 3D Reciprocal Force Polyhedra',
                         'title_es': 'La Cadena Invertida y los Poliedros Recíprocos de Fuerza 3D',
                         'summary_en': 'Hooke links catenary tension to arch compression; Rankine states the equilibrium of closed 3D polyhedral force cells (∑ A_f n_f = 0) and Maxwell gives a method for reciprocal figures.',
                         'summary_es': 'Hooke une la catenaria con el arco a compresión; Rankine enuncia el equilibrio de celdas poliédricas cerradas de fuerza (∑ A_f n_f = 0) y Maxwell da un método para figuras recíprocas.',
                         'roadblock_en': 'Constructing closed 3D reciprocal polyhedra for complex '
                                         'spatial shells is difficult by hand drafting.',
                         'roadblock_es': 'Construir poliedros recíprocos 3D cerrados para cáscaras '
                                         'espaciales complejas resulta difícil a mano.'},
                        {'year': '1880s–1995',
                         'who_en': 'Rafael Guastavino & Jacques Heyman',
                         'who_es': 'Rafael Guastavino y Jacques Heyman',
                         'title_en': 'Catalan Tile Vaulting & The Safe Plastic Theorem',
                         'title_es': 'Bóvedas Tabicadas y el Teorema Plástico Seguro',
                         'summary_en': 'Guastavino spans halls with thin interlocking terracotta tiles; '
                                       'Heyman frames masonry equilibrium via interior thrust surfaces.',
                         'summary_es': 'Guastavino cubre salones con bóvedas tabicadas; Heyman analiza '
                                       'la mampostería mediante superficies de empuje interiores.',
                         'roadblock_en': ' Asymmetric live loads, support movement, and shell buckling '
                                         'still require full structural analysis.'.strip(),
                         'roadblock_es': 'Las cargas asimétricas, el movimiento de apoyos y el pandeo '
                                         'exigen análisis estructural completo.'},
                        {'year': '2014',
                         'who_en': 'Aaswath Raman & Shanhui Fan',
                         'who_es': 'Aaswath Raman y Shanhui Fan',
                         'title_en': 'Sub-Ambient Daytime Radiative Sky Cooling',
                         'title_es': 'Enfriamiento Radiativo Diurno Bajo el Ambiente',
                         'summary_en': 'Reports a HfO₂/SiO₂ photonic multilayer cooler reaching 4.9 °C '
                                       'below ambient air under direct sunlight via the 8–13 μm window.',
                         'summary_es': 'Reporta un espejo fotónico multicapa HfO₂/SiO₂ que baja 4.9 °C '
                                       'del aire ambiente a pleno sol por la ventana de 8–13 μm.',
                         'roadblock_en': 'Vacuum-deposited hafnium/silica photonic mirrors are costly '
                                         'to scale across wide architectural roofs.',
                         'roadblock_es': 'Los espejos fotónicos depositados al vacío resultan costosos '
                                         'para cubiertas arquitectónicas amplias.'},
                        {'year': '2015',
                         'who_en': 'Masoud Akbarzadeh, Tom Van Mele & Philippe Block',
                         'who_es': 'Masoud Akbarzadeh, Tom Van Mele y Philippe Block',
                         'title_en': '3D Funicular Polyhedral Graphic Statics',
                         'title_es': 'Estática Gráfica Poliédrica Funicular 3D',
                         'summary_en': 'Formulates equilibrium of funicular polyhedral frames and '
                                       'convex polyhedral force diagrams, later used in COMPAS.',
                         'summary_es': 'Formula el equilibrio de marcos poliédricos funiculares y '
                                       'diagramas de fuerza convexos, base de herramientas en COMPAS.',
                         'roadblock_en': 'Shallow arches raise horizontal thrust H = qL²/(8f), '
                                         'demanding stiff buttresses or perimeter ties.',
                         'roadblock_es': 'Los arcos rebajados elevan el empuje horizontal H = qL²/(8f) '
                                         'y exigen contrafuertes o tirantes rígidos.'},
                        {'year': '2018–2026',
                         'who_en': 'Jyotirmoy Mandal et al. & this worked example',
                         'who_es': 'Jyotirmoy Mandal et al. y este ejemplo explicado',
                         'title_en': 'Porous P(VdF-HFP) Coatings & Toy Vault Balance',
                         'title_es': 'Recubrimientos Porosos P(VdF-HFP) y Balance Educativo',
                         'summary_en': 'Mandal et al. report porous polymers (R_sol ≈ 0.96, ε_LWIR ≈ 0.97); '
                                       'this folio pairs 2D arch thrust (H = 100 kN) with a 98.4 W/m² noon model.',
                         'summary_es': 'Mandal et al. reportan polímeros porosos (R_sol ≈ 0.96, ε_LWIR ≈ 0.97); '
                                       'este folio une empuje 2D (H = 100 kN) con un balance de 98.4 W/m².',
                         'roadblock_en': 'No combined vault is built; outdoor soiling, buckling, and '
                                         'humid-climate condensation remain untested here.',
                         'roadblock_es': 'Ninguna bóveda combinada se ha construido; ensuciamiento, '
                                         'pandeo y condensación no se prueban aquí.'}],
 'toy_model_title_en': 'Check the Arithmetic in 20 Seconds: 16 m Parabolic Thrust & Linearized Noon Heat Balance',
 'toy_model_title_es': 'Revisa la Aritmética en 20 Segundos: Empuje Parabólico de 16 m y Balance al Mediodía',
 'toy_model_en': 'Part 1 (2D Parabolic Arch, assumed L = 16 m, q = 8 kN/m, f = 2.56 m): Horizontal support '
                 'thrust is H = q·L² / (8·f) = (8 × 256) / (8 × 2.56) = 100.00 kN (0.0 kg rebar is held fixed '
                 'in this teaching model, not sized for construction). Part 2 (Linearized Noon Balance under '
                 'assumed I_sol = 1,000 W/m², window factor 158.0 W/m², q_atm = 23.3 W/m², h_c = 18.9 W/(m²·K)): '
                 'At R_sol = 0.97 and ε_IR = 0.96, absorbed sunlight is 30.0 W/m² and window emission is '
                 '151.68 W/m², giving q_net = 151.68 − 23.3 − 30.0 = 98.38 W/m² (98.4 W/m²) and '
                 'ΔT = −98.38 / 18.9 = −5.2 °C.',
 'toy_model_es': 'Parte 1 (Arco parabólico 2D, L = 16 m, q = 8 kN/m, f = 2.56 m supuestos): El empuje '
                 'horizontal es H = q·L² / (8·f) = (8 × 256) / (8 × 2.56) = 100.00 kN (0.0 kg de acero es una '
                 'constante fija del modelo educativo, no un cálculo de obra). Parte 2 (Balance linealizado al '
                 'mediodía con I_sol = 1,000 W/m², factor 158.0 W/m², q_atm = 23.3 W/m², h_c = 18.9 W/(m²·K)): '
                 'Con R_sol = 0.97 y ε_IR = 0.96, absorbe 30.0 W/m² y emite 151.68 W/m², dando '
                 'q_net = 151.68 − 23.3 − 30.0 = 98.38 W/m² (98.4 W/m²) y ΔT = −98.38 / 18.9 = −5.2 °C.',
 'act1_dropcap_es': 'Cuelga una cadena entre dos postes y la gravedad tensa cada eslabón. Invierte esa curva y la gravedad comprime las piezas de un arco entre sí. En 1864, el ingeniero escocés W. J. M. Rankine describió ese tipo de equilibrio de fuerzas en tres dimensiones. Las fuerzas en un nudo se equilibran, afirmó, cuando son perpendiculares a las caras de un poliedro cerrado y proporcionales a sus áreas. James Clerk Maxwell respondió ese mismo año con una forma de dibujar esas figuras recíprocas. Si ese sólido de fuerzas no cierra, las fuerzas en el nudo no están en equilibrio. Mucho antes, los alarifes romanos, catalanes y mexicanos habían levantado bóvedas de piedra y tabique que resistían su propio peso en compresión, sin barras de hierro. Rankine y Maxwell convirtieron esa intuición de oficio en geometría que hoy se puede dibujar y revisar en computadora. Esta página hace dos preguntas sencillas: ¿con cuánta fuerza empuja un arco de piedra hacia los lados sobre sus apoyos? Y, por separado, ¿puede un techo quedar más fresco que el aire del mediodía sin electricidad? Toda obra real exige ingeniería estructural específica.',
 'act1_body_es': 'Este folio es una explicación de un modelo simplificado de dos ecuaciones, no un método de '
                 'diseño estructural ni térmico, y ninguno de sus números puede usarse en una estructura real. '
                 'En ETH Zürich, Masoud Akbarzadeh, Tom Van Mele y Philippe Block formularon el equilibrio de '
                 'marcos poliédricos funiculares 3D y diagramas de fuerza convexos (DOI '
                 '10.1016/j.cad.2015.01.006), implementados después en el entorno abierto COMPAS. Ni nuestro '
                 'script en Python ni los deslizadores del navegador ejecutan COMPAS ni resuelven una malla 3D: '
                 'evalúan el empuje de arco parabólico 2D H = qL²/(8f) bajo L = 16.0 m y q = 8.0 kN/m supuestos, '
                 'mientras que 0.0 kg de varilla y 72.0% de ahorro de masa son constantes fijas ilustrativas. '
                 'En la parte térmica, Raman et al. (2014, DOI 10.1038/nature13883) reportaron 4.9 °C bajo el '
                 'aire ambiente con un enfriador multicapa de HfO₂/SiO₂, y Mandal et al. (2018, DOI '
                 '10.1126/science.aat9513) reportaron recubrimientos porosos de P(VdF-HFP) con reflectancia '
                 'solar cercana a 0.96 y emisividad cercana a 0.97. Nuestro balance linealizado asume '
                 'R_sol = 0.97, ε_IR = 0.96, factor de ventana de 158.0 W/m², q_atm = 23.3 W/m², '
                 'I_sol = 1,000 W/m² y h_c = 18.9 W/(m²·K), obteniendo q_net = 98.4 W/m² y ΔT = −5.2 °C. '
                 'Ninguna bóveda que combine ambos sistemas se ha construido ni probado.',
 'act1_stakes_es': 'En climas cálidos y áridos, la climatización mecánica y el concreto estructural '
                   'representan partes importantes del presupuesto energético y material de un edificio. Las '
                   'losas planas a flexión requieren acero en tensión, mientras que las bóvedas curvas de '
                   'piedra y tabique han cubierto salones trabajando a compresión cuando cuentan con estribos '
                   'adecuados (Heyman 1995, DOI 10.1017/cbo9781107050310). Los premios de la Fundación Holcim (octava edición; '
                   'las inscripciones cerraron en febrero de 2025 y los ganadores se anunciaron en noviembre de 2025) '
                   'reconocieron proyectos en desarrollo que aún no estaban terminados, y el Global Cooling Prize '
                   '($3M, 2018–2021) evaluó prototipos de aire acondicionado para habitaciones. Ninguno acepta entregas especulativas ni fija los criterios usados '
                   'aquí: combinar estática sin acero con enfriamiento radiativo diurno es el objetivo '
                   'educativo propio de este folio, cuyos valores no deben usarse en una obra real.',
 'pullquote_es': 'En el modelo de esta página, a mediodía un techo que refleja 97 por ciento de la luz solar queda 5.2 °C más fresco que el aire, sin usar electricidad.',
 'act1_title_es': 'Acto I — Una cadena colgante, un poliedro cerrado, un arco de piedra',
 'act2_intuition_es': 'Bajo los supuestos declarados de un arco parabólico de 16.0 m de claro con carga lineal '
                      'q = 8.0 kN/m y flecha f = 2.56 m (f/L = 0.160), el empuje horizontal es H = qL² / (8f) = '
                      '100.00 kN (la etiqueta añade "0 kg rebar" como texto fijo). Bajo I_sol = 1,000 W/m² '
                      'supuesto, R_sol = 0.97 absorbe 30.0 W/m² mientras 158.0 × 0.96 = 151.68 W/m² menos '
                      'q_atm = 23.3 W/m² arroja q_net = 98.4 W/m² y ΔT = −98.38 / 18.9 = −5.2 °C.',
 'act2_analogy_es': 'Apoyar las palmas de las manos contra dos paredes estrechas de un pasillo y recordar la '
                    'escarcha matutina sobre el parabrisas de un auto ofrecen una imagen cotidiana de ambos '
                    'mecanismos. Al empujar dos paredes opuestas, tus brazos transmiten carga en compresión '
                    'hacia los apoyos sin cables tensores internos; si arqueas los brazos alto el empuje '
                    'lateral es moderado, pero si los bajas casi horizontales el empuje crece con rapidez. En '
                    'una noche despejada, puede formarse escarcha sobre el vidrio aunque el aire siga apenas '
                    'sobre cero grados porque el vidrio irradia calor al cielo despejado. La analogía se '
                    'detiene ante cargas asimétricas y el sol del mediodía: una bóveda real puede pandearse o '
                    'agrietarse por viento, sismo o asentamientos, y un techo bajo 1,000 W/m² de sol se '
                    'calienta salvo que refleje más del 95% de la luz solar mientras emite en 8–13 μm.',
 'act2_plain_primer_es': 'En el banco interactivo del Acto III, dos deslizadores varían los parámetros del '
                         'modelo simplificado. El primer control ajusta la Altura de Clave (f) entre 1.60 m y '
                         '4.00 m sobre un claro supuesto de 16.0 m con carga q = 8.0 kN/m: en f = 2.56 m el '
                         'empuje H es 100.00 kN, y al bajar a 1.60 m sube a 160.00 kN. El segundo control '
                         'ajusta el Albedo Solar (R_sol) de 0.85 a 0.99: en R_sol = 0.97 el balance linealizado '
                         'da 98.4 W/m² y ΔT = −5.2 °C, mientras que bajo 0.96 no alcanza la cota de −4.5 °C. '
                         'Al pulsar [⚡ Counterfactual Axiom-Knockout] se fijan simultáneamente f = 1.60 m '
                         '(H = 160.00 kN) y R_sol = 0.88, elevando el calor solar absorbido a 120.0 W/m² y '
                         'reduciendo q_net a 8.4 W/m² (ΔT = −0.4 °C).',
 'act2_deepening_es': 'El ejemplo explicado del Reto B.04 acopla una fórmula bidimensional de empuje '
                      'parabólico con un balance estacionario linealizado de enfriamiento radiativo. En la '
                      'estática gráfica 3D (Akbarzadeh et al. 2015), las celdas poliédricas cerradas cumplen '
                      '∑ A_f n_f = 0. Nuestro script no construye una malla poliédrica: fija 0.0 kg de acero y '
                      '72.0% de ahorro de masa como constantes ilustrativas y calcula H = qL² / (8f) = 100.00 '
                      'kN con L = 16.0 m, q = 8.0 kN/m y f = 2.56 m supuestos. En la parte térmica, usa '
                      'constantes supuestas (factor 158.0 W/m² en 8–13 μm, ε_IR = 0.96, q_atm = 23.3 W/m², '
                      'I_sol = 1,000 W/m² y h_c = 18.9 W/(m²·K)), dando q_rad = 151.68 W/m², q_net = 98.38 '
                      'W/m² y ΔT = −5.2 °C.',
 'act4_human_ai_es': 'Pasar de este cálculo educativo de dos ecuaciones a un proyecto real exigiría ingeniería '
                     'colegiada, ensayos de sitio y programas numéricos que este repositorio no ejecuta. En un '
                     'flujo real, arquitectos e ingenieros definirían cimentación y combinaciones de carga, '
                     'mientras bibliotecas abiertas como COMPAS de ETH Zürich podrían generar poliedros de '
                     'fuerza 3D, FEniCS/dolfinx podría evaluar contacto entre juntas secas, pandeo y sismo, y '
                     'EnergyPlus podría simular humedad, punto de rocío y ensuciamiento anual. Separar lo que '
                     'calcula nuestro script de lo que requiere una obra real evita confundir valores '
                     'educativos con cálculos de construcción.',
 'act4_deepening_es': 'Un modelo algebraico sencillo solo ayuda cuando sus límites y supuestos no probados son '
                      'explícitos. En exteriores, la reflectancia puede caer por polvo, radiación ultravioleta '
                      'o condensación, y un arco sin refuerzo puede fallar por pandeo o deslizamiento de '
                      'apoyos. Dentro de su dominio educativo, bounties/bounty_a1_graphic_statics_sky_cooling.py '
                      'verifica H ≤ 160.0 kN, q_net ≥ 80.0 W/m² y ΔT ≤ −4.5 °C (que exige q_net ≥ 85.05 W/m² '
                      'con h_c = 18.9 W/(m²·K)). Al ejecutarse con --planted-defect, comprueba tres controles '
                      'negativos: f = 1.20 m dispara el empuje a 213.33 kN (> 160.0 kN), R_sol = 0.88 reduce '
                      'q_net a 8.4 W/m² (< 80.0 W/m²), y R_sol = 0.954 da q_net = 82.4 W/m² pero ΔT = −4.4 °C '
                      '(> −4.5 °C), devolviendo código de error.',
 'sidenote_1_es': {'kicker': 'NOTA AL MARGEN B.04-A · SENSIBILIDAD AL ALBEDO EN EL MODELO LINEAL',
                   'body': 'Bajo 1,000 W/m² supuestos al mediodía, cada caída de 0.01 en R_sol añade 10.0 W/m² '
                           'de calor absorbido; bajar R_sol de 0.97 a 0.88 reduce q_net de 98.4 a 8.4 W/m².'},
 'sidenote_2_es': {'kicker': 'NOTA AL MARGEN B.04-B · CONSTANTE FIJA DE 72% Y LÍMITES REALES',
                   'body': 'El 72.0% de reducción de masa en el script es una constante ilustrativa fija; una '
                           'cáscara real sin acero exige revisar pandeo, deslizamiento de juntas y sismo.'},
 'walkthrough_es': ['Revisa el punto de referencia en f = 2.56 m y R_sol = 0.97: H = 100.00 kN, '
                    'q_net = 98.4 W/m² y ΔT = −5.2 °C (APROBADO).',
                    'Pulsa [⚡ Counterfactual Axiom-Knockout], que fija f = 1.60 m (H = 160.00 kN) y R_sol = '
                    '0.88: el calor solar absorbido sube a 120.0 W/m² y q_net cae a 8.4 W/m² (ΔT = −0.4 °C).',
                    'En Python, ejecuta --planted-defect para verificar f = 1.20 m (H = 213.33 kN > 160.0 kN) '
                    'y R_sol = 0.88 (q_net = 8.4 W/m² < 80.0 W/m²).'],
 'steps_es': ['Etapa 1: Contexto Poliédrico 3D (No Resuelto en Vivo) — El cierre de Minkowski ∑ A_f n_f = 0 '
              'motiva bóvedas a compresión (Akbarzadeh et al. 2015); el script mantiene 0.0 kg de acero y '
              '72.0% de ahorro como constantes fijas sin ejecutar COMPAS.',
              'Etapa 2: Empuje Parabólico 2D en Estribos — Evalúa H = qL² / (8f) = (8.0 × 16.0²) / (8 × 2.56) '
              '= 100.00 kN con f/L = 0.160 bajo L = 16.0 m y q = 8.0 kN/m supuestos.',
              'Etapa 3: Balance Linealizado en la Ventana de 8–13 μm — Con factor supuesto de 158.0 W/m², '
              'ε_IR = 0.96, q_atm = 23.3 W/m² e I_sol = 1,000 W/m², calcula q_rad = 151.68 W/m² y '
              'q_net = 98.38 W/m² (mostrado como 98.4 W/m²).',
              'Etapa 4: Abatimiento Estacionario Linealizado — Divide q_net entre el coeficiente supuesto '
              'h_c = 18.9 W/(m²·K) para estimar ΔT = −98.38 / 18.9 = −5.2 °C bajo el aire ambiente.'],
 'rules_es': ['Alcance y Cota de Empuje Parabólico (Solo Explicación, No un Método de Diseño): Ningún número '
              'de este folio o script puede usarse en una estructura real (omite pandeo 3D, cargas '
              'asimétricas, asentamientos y condensación). Bajo L = 16.0 m y q = 8.0 kN/m supuestos (0.0 kg '
              'de acero fijo), f ≥ 1.60 m (f/L ≥ 0.100) mantiene H = qL²/(8f) ≤ 160.0 kN.',
              'Cota de Flujo Neto al Mediodía: Bajo factor supuesto de 158.0 W/m², q_atm = 23.3 W/m², '
              'I_sol = 1,000 W/m² y ε_IR = 0.96, q_net = 158.0 ε_IR − 23.3 − 1000(1 − R_sol) debe cumplir '
              'q_net ≥ 80.0 W/m² (requiere R_sol ≥ 0.952).',
              'Cota de Depresión Térmica Sub-Ambiente: Bajo h_c = 18.9 W/(m²·K) supuesto, ΔT = −q_net / 18.9 '
              'debe cumplir ΔT ≤ −4.5 °C (requiere q_net ≥ 85.05 W/m², o R_sol ≥ 0.96 en pasos de 0.01).'],
 't0_t1_certified_es': ['Script autocontenido de empuje parabólico 2D y balance linealizado de 8–13 μm en '
                        'bounties/bounty_a1_graphic_statics_sky_cooling.py (< 0.05 s, con 3 controles '
                        '--planted-defect; no ejecuta COMPAS, FEniCS ni EnergyPlus; ninguno de sus números puede usarse en una estructura real).',
                        'Citas verificadas en Crossref y Scite [observado: clasificación ML de Scite]: '
                        'Akbarzadeh et al. (2015, DOI 10.1016/j.cad.2015.01.006, 93 publicaciones citantes; conteo de enunciados: '
                        '0 de apoyo, 55 de mención, 0 de contraste; caché 2026-11-08) y Mandal et al. (2018, DOI '
                        '10.1126/science.aat9513, 2,339 publicaciones citantes; conteo de enunciados: 24 de apoyo, 1,653 de mención, '
                        '4 de contraste; caché 2026-11-21).',
                        'Raman et al. (2014, DOI 10.1038/nature13883, 3,848 publicaciones citantes; conteo de enunciados: '
                        '16 de apoyo, 2,657 de mención, 1 de contraste; caché 2026-12-01) y Heyman (1995, DOI 10.1017/cbo9781107050310, '
                        '501 publicaciones citantes; conteo de enunciados: 7 de apoyo, 284 de mención, 0 de contraste; caché 2026-11-30) sin avisos de retractación.'],
 't2_t3_open_horizon_es': ['Premios Holcim (octava edición, cerrada en febrero de 2025, ganadores en noviembre de '
                           '2025, solo proyectos en desarrollo) y Global Cooling Prize ($3M, cerrado en 2021): '
                           'cualquier validación real exigiría una obra comisionada o prototipo exterior '
                           'instrumentado frente a ensuciamiento, viento, pandeo y condensación higrométrica.']}
