# -*- coding: utf-8 -*-
"""Open Bounties — Folio B.03: After the $100M XPRIZE Carbon Removal: A Sub-45 kg CO₂e/m² SIMP Mineralized Slab Worked Example."""


FOLIO = {'slug': 'b03',
 'folio_id': 'B.03',
 'bounty_id': 'BOUNTY-E1',
 'cat': 'aec',
 'plate_slug': 'b03',
 'pillar_label_en': 'Civil Engineering & Net-Zero Structures',
 'pillar_label_es': 'Ingeniería Civil y Estructuras Cero Neto',
 'badge_en': 'GRAND CHALLENGE B.03 (E-1) · XPRIZE CARBON (CLOSED 2025) + ISTRUCTE',
 'badge_es': 'GRAN RETO B.03 (E-1) · XPRIZE CARBON (CERRADO 2025) + ISTRUCTE',
 'title': 'After the $100M XPRIZE Carbon Removal: A Sub-45 kg CO₂e/m² SIMP Mineralized Slab Worked Example',
 'title_es': 'Tras el XPRIZE Carbon Removal ($100M): Ejemplo Explicado de Losas SIMP Bajo 45 kg CO₂e/m²',
 'subtitle': 'A structural explanation, not a design method: under the stated assumptions, an assumed SIMP '
             'compliance curve and curing balance give 39.40 kg CO₂e/m²; none of these numbers may be used on a real structure.',
 'subtitle_es': 'Una explicación estructural, no un método de diseño: una curva sustituta SIMP y un balance '
                'de mineralización dan 39.40 kg CO₂e/m²; ningún número aplica a estructuras reales.',
 'why_en': 'Conventional and novel concrete floor systems involve multi-criteria trade-offs (Küpfer et al., '
           '2025, DOI 10.1088/1755-1315/1554/1/012083). Because concrete near a slab\'s neutral plane '
           'carries little bending stress, this teaching model pairs 65% volume removal with assumed CO₂ '
           'mineralization below 45 kg CO₂e/m².',
 'why_es': 'Los sistemas de piso de concreto convencionales y nuevos implican criterios múltiples (Küpfer '
           'et al., 2025, DOI 10.1088/1755-1315/1554/1/012083). Como el plano neutro soporta poco esfuerzo '
           'a flexión, este modelo educativo une 65% menos volumen y mineralización supuesta bajo 45 kg CO₂e/m².',
 'governing_law': 'e_net = e_0 (V/V_0) − m_CO2 = 39.40 kg CO₂e/m² < 45.0 · c/c_0 = 1 + 0.40(1 − '
                  'V/V_0)^1.35 = 1.224 < 1.35',
 'governing_law_latex': r"e_{\mathrm{net}} = e_0\frac{V}{V_0} - m_{\mathrm{CO}_2}, \\ = 39.40\;\mathrm{kg\;CO_2e/m^2} < 45.0, \\ \frac{c}{c_0} = 1 + 0.40\left(1 - \frac{V}{V_0}\right)^{1.35}, \\ = 1.224 < 1.35",
 'pass_pill_en': 'PASS · 39.4 kg CO₂e/m² · c/c₀ = 1.224',
 'pass_pill_es': 'APROBADO · 39.4 kg CO₂e/m² · c/c₀ = 1.224',
 'verifier_script': 'bounties/bounty_e1_simp_carbon_slab.py',
 'skill_dir': 'skills/bounties/b03',
 'skill_name': 'bounty-b03-simp-carbon-slab',
 'primary_doi': '10.1007/s001580050176',
 'scite_summary': 'Scite index [observed: Scite ML citation classification]: Sigmund (2001) 2,786 citing '
                  'publications (statement tallies: 18 supporting, 1,184 mentioning, 0 contrasting; fetched '
                  '2026-11-24); Roussel (2018) 1,330 citing publications (statement tallies: 6 supporting, '
                  '544 mentioning, 0 contrasting; fetched 2026-11-29); Scroggs et al. (2022) 285 citing '
                  'publications (statement tallies: 0 supporting, 107 mentioning, 0 contrasting; fetched '
                  '2026-11-08); zero retractions.',
 'date_published': '2026-11-04',
 'date_redated': '2026-11-15',
 'current_edition': 'REV 1.3',
 'reading_time': '11 MIN READ',
 'companion_folios': [('engineering',
                       'e11',
                       'Folio E.11',
                       'SIMP Topology Optimization & Formula 1 Inerter Damping'),
                      ('engineering',
                       'e12',
                       'Folio E.12',
                       'Control Barrier Functions, Firefly Renewable Grids & RISC-V Silicon'),
                      ('engineering',
                       'e09',
                       'Folio E.09',
                       'Bacterial & Crystalline Self-Healing Concrete'),
                      ('engineering',
                       'e10',
                       'Folio E.10',
                       '3D Concrete Printing Thixotropy & Suiker Buckling')],
 'external_links': [('XPRIZE Carbon Removal ($100M, Closed Apr 2025)',
                     'https://www.xprize.org/prizes/carbonremoval'),
                    ('IStructE Structural Awards (Commissioned Built Structures Only)',
                     'https://www.istructe.org/'),
                    ('FEniCS/dolfinx (Finite Element PDE)', 'https://github.com/FEniCS/dolfinx')],
 'act1_dropcap': 'In 1904, Australian mechanical engineer Anthony George Maldon Michell studied how slender '
                 'frames carry a given weight between supports with minimal material. Rather than pouring '
                 'solid rectangular beams, he traced curving tensile and compressive ribs along principal '
                 'load paths, much like the porous lattice inside human bone. A flat concrete floor slab '
                 'carries bending stress mainly near its top and bottom faces, while concrete near its '
                 'neutral middle plane adds dead weight without adding proportional bending stiffness. Extra '
                 'floor weight increases gravity loads on columns, walls, and foundations. Flat timber '
                 'formwork made solid slabs convenient to cast on site, leaving that low-stress interior '
                 'concrete in place across multi-story frames. Removing low-stress middle material in a '
                 'structural model reduces concrete volume while keeping modeled deflection bounded, though '
                 'real floor slabs require licensed structural engineering and physical testing.',
 'act1_body': 'This folio is an explanation of a simplified two-equation model, not a structural design '
              'method, and none of its numbers may be used on a real structure. Bendsøe (1989, DOI '
              '10.1007/bf01650949), Bendsøe and Sigmund (1999, DOI 10.1007/s004190050248), and Sigmund '
              '(2001, DOI 10.1007/s001580050176) formulated Solid Isotropic Material with Penalization '
              '(SIMP) for topology optimization; Scroggs et al. (2022, DOI 10.1145/3524456) describe '
              'finite-element maps in FEniCS/dolfinx, and Roussel (2018, DOI '
              '10.1016/j.cemconres.2018.04.005) analyzes printable concrete rheology. Neither our Python '
              'script nor the browser sliders run FEniCS/dolfinx: they evaluate an assumed compliance '
              'surrogate c/c₀ = 1.0 + 0.40(1 − V/V₀)^1.35 and linear balance e_net = e₀(V/V₀) − m_CO₂ '
              'under assumed e₀ = 148.0 kg CO₂e/m² and m_CO₂ = 12.4 kg CO₂e/m² (Ca(OH)₂ + CO₂ → CaCO₃ + '
              'H₂O context). At V/V₀ = 0.35, c/c₀ = 1.224 (< 1.35) and e_net = 39.40 kg CO₂e/m² (< 45.0 '
              'folio target, not an XPRIZE or IStructE rule); no slab has been built or tested.',
 'pullquote': 'Bone concentrates material along load paths; this teaching model pairs an algebraic SIMP '
              'compliance curve with a carbon mass balance to examine ribbed floor slabs.',
 'chronology': [('1904',
                 'A. G. M. Michell studies minimum-weight frames aligned with principal strain trajectories '
                 '(DOI 10.1080/14786440409463229).'),
                ('1989–2001',
                 'Bendsøe (1989, DOI 10.1007/bf01650949), Bendsøe & Sigmund (1999, DOI '
                 '10.1007/s004190050248), and Sigmund (2001, DOI 10.1007/s001580050176) formulate SIMP '
                 'interpolation and the 99-line code.'),
                ('2018–2022',
                 'Roussel analyzes printable concrete rheology (DOI 10.1016/j.cemconres.2018.04.005) and '
                 'Scroggs et al. publish FEniCS/dolfinx degree-of-freedom maps (DOI 10.1145/3524456).'),
                ('2025–2026',
                 'Küpfer et al. compare concrete floor solutions (DOI 10.1088/1755-1315/1554/1/012083); '
                 '45 kg CO₂e/m² is this folio\'s own illustrative target.')],
 'act2_intuition': 'Under assumed baseline e₀ = 148.0 kg CO₂e/m², keeping fraction V/V₀ gives '
                   'e_net = 148.0(V/V₀) − m_CO₂ while the assumed compliance surrogate '
                   'c/c₀ = 1.0 + 0.40(1 − V/V₀)^1.35 rises gently. At V/V₀ = 0.35 (65.0% modeled volume '
                   'removed) and assumed m_CO₂ = 12.4 kg/m², simulated c/c₀ = 1.224 (< 1.35) and '
                   'e_net = 39.40 kg CO₂e/m² (< 45.0).',
 'sliders': [{'id': 'tp-bounty-s0',
              'label': 'SIMP Volume Fraction V / V₀',
              'min': 0.2,
              'max': 0.7,
              'step': 0.01,
              'value': 0.35,
              'unit': 'V/V₀ = '},
             {'id': 'tp-bounty-s1',
              'label': 'Mineralized CO₂ Uptake (kg/m²)',
              'min': 0.0,
              'max': 20.0,
              'step': 0.4,
              'value': 12.4,
              'unit': 'm_CO₂ = '}],
 'readouts': [{'label': 'Net Embodied Carbon e_net (Model)', 'value': '39.40 kg CO₂e/m² (< 45.0 folio target)'},
              {'label': 'Normalized Compliance c / c₀ (Model)',
               'value': '1.224 (< 1.35 model bound)'},
              {'label': 'Volume Reduction 1 − V / V₀', 'value': '65.0% modeled volume removed'},
              {'label': 'Verifier Verdict (Worked Example)', 'value': 'PASS · SUB-45 KG CO₂E/M²'}],
 'steps': ['Stage 1 (Context, Not Solved Live): Linear elasticity K(ρ)u = f on Ω motivates SIMP '
           '(FEniCS/dolfinx context, DOI 10.1145/3524456); no finite-element mesh runs here.',
           'Stage 2 (Context, Not Solved Live): Cubic stiffness penalization E(ρ_e) at p = 3 discourages '
           'intermediate densities (Bendsøe & Sigmund 1999; Sigmund 2001, DOI 10.1007/s001580050176).',
           'Stage 3 (Assumed Surrogate): At V/V₀ = 0.35, c/c₀ = 1.0 + 0.40(1 − 0.35)^1.35 = 1.224 < 1.35.',
           'Stage 4 (Mass Balance): Subtract assumed m_CO₂ = 12.4 kg CO₂e/m² from 148.0 × 0.35 = 51.80 to '
           'get e_net = 39.40 kg CO₂e/m² < 45.0.'],
 'rules': ['Scope & Carbon Bound (Explanation Only, Not a Design Method): None of the numbers in this '
           'folio or harness may be used on a real structure; e_net = 148.0(V/V₀) − m_CO₂ < 45.0 kg CO₂e/m².',
           'Compliance Surrogate Bound (Model Target): Assumed c/c₀ = 1.0 + 0.40(1 − V/V₀)^1.35 < 1.35 '
           '(requires V/V₀ > 1 − (0.35/0.40)^(1/1.35) ≈ 0.0942; not a code deflection check).',
           'Workbench Window: At m_CO₂ = 12.4 kg/m², e_net < 45.0 needs V/V₀ < 57.4/148 ≈ 0.3878 (≤ 0.38 '
           'on the 0.01 step); --planted-defect checks m_CO₂ = 0.0, V/V₀ = 0.50, and V/V₀ = 0.08.'],
 'sidenote_1': {'kicker': 'SIDENOTE B.03-A · CUBIC PENALIZATION (p = 3)',
                'body': 'At p = 3, density ρ = 0.5 gives 12.5% stiffness for 50% volume, favoring 0/1 '
                        'ribs in SIMP interpolation (Bendsøe & Sigmund, 1999, DOI 10.1007/s004190050248).'},
 'sidenote_2': {'kicker': 'SIDENOTE B.03-B · ASSUMED UPTAKE PARAMETER',
                'body': 'Here m_CO₂ = 12.4 kg CO₂e/m² is an assumed carbonation curing parameter '
                        '(Ca(OH)₂ + CO₂ → CaCO₃ + H₂O), not a measured mix test.'},
 'walkthrough': ['Check V/V₀ = 0.35 and m_CO₂ = 12.4 kg/m²: modeled e_net = 39.40 kg CO₂e/m² (< 45.0) and '
                 'c/c₀ = 1.224 (< 1.35) (PASS).',
                 'Drag V/V₀ to 0.50: c/c₀ drops to 1.157 while e_net rises to 61.60 kg CO₂e/m², missing '
                 'the 45.0 kg CO₂e/m² target.',
                 'Click [⚡ Counterfactual Axiom-Knockout] (m_CO₂ = 0.0): e_net rises to 51.80 kg CO₂e/m²; '
                 '--planted-defect also checks V/V₀ = 0.08 (c/c₀ = 1.357).'],
 't0_t1_certified': ['Two-equation compliance-surrogate and carbon script in '
                     'bounties/bounty_e1_simp_carbon_slab.py (3 --planted-defect controls; does not run '
                     'FEniCS/dolfinx; none of its numbers may be used on a real structure).',
                     'Crossref & Scite [observed: Scite ML citation classification]: Sigmund (2001, DOI '
                     '10.1007/s001580050176, 2,786 citing publications; statement tallies: 18 supporting, '
                     '1,184 mentioning, 0 contrasting; fetched 2026-11-24) and Roussel (2018, DOI '
                     '10.1016/j.cemconres.2018.04.005, 1,330 citing publications; statement tallies: 6 '
                     'supporting, 544 mentioning, 0 contrasting; fetched 2026-11-29); 0 retractions.'],
 't2_t3_open_horizon': ['XPRIZE Carbon Removal ($100M, closed April 2025) & IStructE Structural Awards '
                        '(commissioned built works): any real slab requires licensed engineering, full-scale '
                        'destructive load tests, and third-party ISO 14040/14044 review.'],
 'sources': ['Michell, A. G. M. (1904). The limits of economy of material in frame-structures. '
             'Philosophical Magazine, 8(47), 589–597. DOI 10.1080/14786440409463229',
             'Bendsøe, M. P. (1989). Optimal shape design as a material distribution problem. '
             'Structural Optimization, 1(4), 193–202. DOI 10.1007/bf01650949',
             'Bendsøe, M. P., & Sigmund, O. (1999). Material interpolation schemes in topology '
             'optimization. Archive of Applied Mechanics, 69(9–10), 635–654. DOI '
             '10.1007/s004190050248',
             'Sigmund, O. (2001). A 99 line topology optimization code written in Matlab. '
             'Structural and Multidisciplinary Optimization, 21(2), 120–127. DOI '
             '10.1007/s001580050176',
             'Scroggs, M. W., Dokken, J. S., Richardson, C. N., & Wells, G. N. (2022). '
             'Construction of arbitrary order finite element degree-of-freedom maps on polygonal '
             'and polyhedral cell meshes. ACM Transactions on Mathematical Software, 48(2), 1–23. '
             'DOI 10.1145/3524456',
             'Roussel, N. (2018). Rheological requirements for printable concretes. Cement and '
             'Concrete Research, 112, 76–85. DOI 10.1016/j.cemconres.2018.04.005',
             'Küpfer, C., et al. (2025). Concrete floors: multi-criteria analysis of conventional '
             'and novel solutions. IOP Conference Series: Earth and Environmental Science, '
             '1554(1), 012083. DOI 10.1088/1755-1315/1554/1/012083'],
 'act1_plain_bridge': 'Stand inside a multi-story school, library, or apartment building and look at the '
                      'ceiling overhead. That horizontal concrete plate supports people, furniture, and '
                      'partition walls, yet manufacturing cement releases carbon dioxide. Inside a bending '
                      'floor plate, concrete near the middle layer carries far less stress than concrete '
                      'near the top and bottom surfaces. This essay is a teaching explanation, not a '
                      'structural design method. None of its numbers may be used on a real structure. '
                      'Topology optimization models carving away low-stress interior concrete so curved '
                      'ribs carry forces toward the supports. In this simplified model, removing sixty-five '
                      'percent of slab volume lowers concrete mass while keeping modeled flexibility within '
                      'its bound. Adding modeled carbonation curing binds captured carbon dioxide as solid '
                      'calcium carbonate, bringing net modeled emissions below forty kilograms per square '
                      'meter.',
 'act1_stakes': 'Concrete floor systems compare across structural mass, constructability, and environmental '
                'impact (Küpfer et al., 2025, DOI 10.1088/1755-1315/1554/1/012083). Flat shuttering makes '
                'solid slabs convenient to cast, yet low-stress core concrete adds gravity load to columns '
                'and foundations. XPRIZE Carbon Removal ($100M, closed April 2025) evaluated carbon-removal '
                'projects, and IStructE awards recognize commissioned built works. Neither sets the bounds '
                'used here: pairing V/V₀ = 0.35 with assumed m_CO₂ = 12.4 kg CO₂e/m² below 45.0 kg CO₂e/m² '
                'is an educational worked example whose numbers apply to no real structure.',
 'act2_analogy': 'Compare a solid wooden log spanning a creek with the tubular frame of a road bicycle. '
                 'Wood fibers near the log\'s center line feel little bending stress compared with top and '
                 'bottom fibers, whereas the bicycle places hollow tubes along main load paths. The '
                 'analogy stops at punching shear, brittle cracking, and fire: real concrete slabs face '
                 'column shear, crack control, vibration, and fire exposure.',
 'act2_plain_primer': 'Two sliders in Act III vary the algebraic model. The first adjusts SIMP Volume '
                      'Fraction from 0.20 to 0.70 on the assumed 148.0 kg CO₂e/m² baseline: at 0.35, 65.0% '
                      'of modeled volume is removed with compliance ratio 1.224 (< 1.35), while values '
                      'above 0.38 exceed 45.0 kg CO₂e/m² at 12.4 kg/m² uptake. The second adjusts '
                      'Mineralized CO₂ Uptake from 0.0 to 20.0 kg/m²; Counterfactual Axiom-Knockout sets '
                      'uptake to 0.0, raising modeled carbon to 51.80 kg CO₂e/m².',
 'distill_diagram_es': {
     'analogy_title': 'Hueso poroso y cuadro tubular de bicicleta',
     'analogy_sub': 'Reducción supuesta de volumen unida a captura modelada por carbonatación',
     'force_a_title': 'Fracción de volumen SIMP (V/V0)',
     'force_a_sub': 'Escala la base supuesta de 148.0 kg CO2e/m2 frente a la flexibilidad',
     'force_b_title': 'Captura mineralizada de CO2 (m_CO2)',
     'force_b_sub': 'Resta el parámetro supuesto de curado por carbonatación al carbono',
     'threshold_title': 'Cotas del ejemplo didáctico',
     'threshold_eq': 'e_net < 45.0 kg CO2e/m2 y c/c0 < 1.35',
     'threshold_sub': 'Cotas del modelo didáctico de dos ecuaciones (no revisión normativa)',
     'threshold_pass': 'APROBADO: e_net = 39.40 kg CO2e/m2, c/c0 = 1.224 (< 1.35 del modelo)',
     'threshold_fail': 'FALLA: e_net >= 45.0 kg CO2e/m2 o c/c0 >= 1.35 (V/V0 <= 0.0941)',
 },
 'distill_diagram': {'analogy_title': 'Porous Bone & Tubular Bicycle Frame',
                     'analogy_sub': 'Assumed volume-fraction reduction paired with modeled carbonation uptake',
                     'force_a_title': 'SIMP Volume Fraction (V/V0)',
                     'force_a_sub': 'Scales assumed 148.0 kg CO2e/m2 baseline against compliance curve',
                     'force_b_title': 'Mineralized CO2 Uptake (m_CO2)',
                     'force_b_sub': 'Subtracts assumed carbonation curing parameter from scaled carbon',
                     'threshold_title': 'Worked-Example Bounds',
                     'threshold_eq': 'e_net < 45.0 kg CO2e/m2 and c/c0 < 1.35',
                     'threshold_sub': 'Two-equation teaching model bounds (not a code design check)',
                     'threshold_pass': 'PASS: e_net = 39.40 kg CO2e/m2, c/c0 = 1.224 (< 1.35 model bound)',
                     'threshold_fail': 'FAIL: e_net >= 45.0 kg CO2e/m2 or c/c0 >= 1.35 (V/V0 <= 0.0941)',
                     'caption': 'Conceptual diagram linking assumed volume scaling and carbonation uptake '
                                'in the two-equation teaching model.'},
 'act2_deepening': 'Bendsøe (1989), Bendsøe and Sigmund (1999), and Sigmund (2001) assign elements a '
                   'density rho_e in [0, 1] with stiffness E(rho_e) = E_min + rho_e^p(E_0 - E_min). At '
                   'p = 3, rho_e = 0.5 gives 12.5% stiffness at 50% volume, and sensitivity filtering '
                   'favors rib layouts akin to Michell (1904) frames. Rather than running FEniCS/dolfinx '
                   '(Scroggs et al., 2022), our script evaluates an assumed compliance curve '
                   'c/c_0 = 1.0 + 0.40(1 - V/V_0)^1.35 and linear balance e_net = e_0(V/V_0) - m_CO2 under '
                   'assumed e_0 = 148.0 and m_CO2 = 12.4 kg CO₂e/m², giving 51.80 - 12.40 = 39.40 kg '
                   'CO₂e/m² and c/c_0 = 1.224 at V/V_0 = 0.35.',
 'act4_human_ai': 'Real low-carbon floor engineering requires licensed engineers, mix testing, and full '
                  'numerical solvers not run here. Engineers define spans, supports, openings, and code '
                  'loads, while FEniCS/dolfinx (Scroggs et al., 2022) can assemble 3D elasticity and '
                  'printable-concrete rheology models (Roussel, 2018) inform extrusion stability. Keeping '
                  'this algebraic surrogate separate from structural qualification prevents mistaking '
                  'teaching numbers for construction values.',
 'act4_deepening': 'Offline, bounties/bounty_e1_simp_carbon_slab.py checks input bounds and two model '
                   'inequalities: e_net = 148.0(V/V₀) − m_CO₂ < 45.0 kg CO₂e/m² and '
                   'c/c₀ = 1.0 + 0.40(1 − V/V₀)^1.35 < 1.35. Under --planted-defect, three negative '
                   'controls fail as expected: m_CO₂ = 0.0 at V/V₀ = 0.35 gives 51.80 kg CO₂e/m²; '
                   'V/V₀ = 0.50 gives 61.60 kg CO₂e/m²; and V/V₀ = 0.08 gives c/c₀ = 1.357 (≥ 1.35).',
 'plain_es': 'Mira el techo de concreto de una escuela, biblioteca o edificio de departamentos. Esa placa '
             'sostiene personas y muros, aunque fabricar cemento libera dióxido de carbono. En una losa a '
             'flexión, la capa central soporta mucho menos esfuerzo que las caras superior e inferior. '
             'Este folio es una explicación educativa, no un método de diseño estructural, y ninguno de '
             'sus números puede usarse en una estructura real. La optimización topológica modela retirar '
             'material interior de bajo esfuerzo dejando nervaduras hacia los apoyos. Reducir sesenta y '
             'cinco por ciento el volumen en este modelo mantiene acotada la flexibilidad y, con un '
             'parámetro supuesto de carbonatación, deja el carbono neto bajo cuarenta kilogramos por metro cuadrado.',
 'deep_es': 'Aviso de alcance: este folio es una explicación educativa, no un método de diseño estructural, '
            'y ninguno de sus números puede usarse en una estructura real. Sin ejecutar FEniCS/dolfinx, '
            'evalúa c/c₀ = 1 + 0.40(1 − V/V₀)^1.35 (1.224 < 1.35 en V/V₀ = 0.35) y e_net = e₀(V/V₀) − m_CO₂ '
            'bajo e₀ = 148.0 y m_CO₂ = 12.4 kg CO₂e/m² supuestos, dando 39.40 kg CO₂e/m² (< 45.0).',
 'easy_history_title_en': 'How Researchers Framed This Question: From Michell Frames to SIMP Codes',
 'easy_history_title_es': 'Cómo se Planteó Esta Pregunta: De Michell al Código Topológico SIMP',
 'easy_history_en': 'In 1904, Australian engineer Anthony George Maldon Michell derived minimum-weight '
                    'conditions for frame structures (DOI 10.1080/14786440409463229). He showed that '
                    'orthogonal members aligned with principal strains use less material than solid blocks, '
                    'whereas building floors balance mass, fabrication, and environmental criteria (Küpfer '
                    'et al., 2025, DOI 10.1088/1755-1315/1554/1/012083).\n'
                    '\n'
                    'Between 1989 and 2001, Martin Bendsøe and Ole Sigmund formulated SIMP topology '
                    'optimization and the 99-line code (DOI 10.1007/bf01650949; DOI 10.1007/s001580050176). '
                    'Printable concrete rheology (Roussel, 2018, DOI 10.1016/j.cemconres.2018.04.005) and '
                    'FEniCS/dolfinx finite-element tools (Scroggs et al., 2022, DOI 10.1145/3524456) form '
                    'the literature context behind this folio\'s simplified two-equation model.',
 'easy_history_es': 'En 1904, Anthony George Maldon Michell derivó criterios de peso mínimo para armaduras '
                    '(DOI 10.1080/14786440409463229), alineando barras con las deformaciones principales, '
                    'mientras que los pisos de edificios equilibran masa, construcción e impacto ambiental '
                    '(Küpfer et al., 2025, DOI 10.1088/1755-1315/1554/1/012083).\n'
                    '\n'
                    'Entre 1989 y 2001, Martin Bendsøe y Ole Sigmund formularon el método SIMP y su código '
                    'de 99 líneas (DOI 10.1007/bf01650949; DOI 10.1007/s001580050176). La reología de '
                    'concreto imprimible (Roussel, 2018, DOI 10.1016/j.cemconres.2018.04.005) y '
                    'FEniCS/dolfinx (Scroggs et al., 2022, DOI 10.1145/3524456) dan contexto al modelo '
                    'algebraico de este folio.',
 'history_milestones': [{'year': '1904',
                         'who_en': 'A. G. M. Michell',
                         'who_es': 'A. G. M. Michell',
                         'title_en': 'Minimum-Weight Principal-Strain Frames',
                         'title_es': 'Armaduras de Peso Mínimo',
                         'summary_en': 'Derives minimum-weight frame conditions along principal strain directions.',
                         'summary_es': 'Deriva condiciones de peso mínimo sobre deformaciones principales.',
                         'roadblock_en': 'Closed-form layouts cover idealized loads and supports.',
                         'roadblock_es': 'Las soluciones analíticas cubren solo cargas idealizadas.'},
                        {'year': '1989–1999',
                         'who_en': 'Martin Bendsøe & Ole Sigmund',
                         'who_es': 'Martin Bendsøe y Ole Sigmund',
                         'title_en': 'Material Distribution & Power-Law Interpolation',
                         'title_es': 'Distribución de Material e Interpolación',
                         'summary_en': 'Frames layout design via continuum density and cubic stiffness penalization.',
                         'summary_es': 'Plantea densidad continua y penalización cúbica de rigidez.',
                         'roadblock_en': 'Unfiltered meshes develop numerical checkerboard patterns.',
                         'roadblock_es': 'Las mallas sin filtro forman patrones de damero.'},
                        {'year': '2001',
                         'who_en': 'Ole Sigmund',
                         'who_es': 'Ole Sigmund',
                         'title_en': 'Sensitivity-Filtered SIMP Code',
                         'title_es': 'Código SIMP con Filtro',
                         'summary_en': 'Publishes compact educational topology code with sensitivity filtering.',
                         'summary_es': 'Publica código educativo compacto con filtro de sensibilidad.',
                         'roadblock_en': 'Curved concrete ribs face formwork and rheological limits.',
                         'roadblock_es': 'Las nervaduras curvas enfrentan límites de cimbra y reología.'},
                        {'year': '2018–2022',
                         'who_en': 'Nicolas Roussel & Scroggs et al.',
                         'who_es': 'Nicolas Roussel y Scroggs et al.',
                         'title_en': 'Printable Rheology & Open Finite Elements',
                         'title_es': 'Reología Imprimible y Elementos Finitos',
                         'summary_en': 'Studies printable concrete rheology and polyhedral maps in FEniCS/dolfinx.',
                         'summary_es': 'Estudia reología imprimible y mapas poliédricos en FEniCS/dolfinx.',
                         'roadblock_en': 'At 35% of assumed 148.0 kg CO₂e/m², 51.80 kg CO₂e/m² remains.',
                         'roadblock_es': 'Al 35% de 148.0 kg CO₂e/m² supuestos quedan 51.80 kg CO₂e/m².'},
                        {'year': '2025–2026',
                         'who_en': 'Küpfer et al. & this worked example',
                         'who_es': 'Küpfer et al. y este ejemplo explicado',
                         'title_en': 'Multi-Criteria Floors & Toy Balance',
                         'title_es': 'Pisos Multicriterio y Balance Educativo',
                         'summary_en': 'Compares floor systems; pairs 35% modeled volume with assumed 12.4 kg/m² uptake.',
                         'summary_es': 'Compara pisos; combina 35% de volumen con 12.4 kg/m² de absorción supuesta.',
                         'roadblock_en': 'No slab is built or meshed here; shear, fire, and LCA remain untested.',
                         'roadblock_es': 'Ninguna losa se construye aquí; cortante, fuego y ACV no se prueban.'}],
 'toy_model_title_en': 'Check the Arithmetic in 20 Seconds: Assumed 148 kg Baseline Minus Volume & Uptake',
 'toy_model_title_es': 'Revisa la Aritmética en 20 Segundos: Base Supuesta de 148 kg Menos Volumen y Absorción',
 'toy_model_en': 'Assumed solid-slab baseline: 148.0 kg CO₂e/m²; folio target: below 45.0 kg CO₂e/m² '
                 '(teaching numbers, not for real structures). Step 1: Keeping 35% volume (V/V₀ = 0.35) '
                 'gives 148.0 × 0.35 = 51.80 kg CO₂e/m² and c/c₀ = 1 + 0.40(0.65)^1.35 = 1.224 (< 1.35). '
                 'Step 2: Subtracting assumed uptake 12.40 kg CO₂e/m² gives 39.40 kg CO₂e/m² (< 45.0 PASS).',
 'toy_model_es': 'Base supuesta: 148.0 kg CO₂e/m²; meta del folio: bajo 45.0 kg CO₂e/m² (valores '
                 'educativos, no para estructuras reales). Paso 1: Con 35% de volumen (V/V₀ = 0.35), '
                 '148.0 × 0.35 = 51.80 kg CO₂e/m² y c/c₀ = 1.224 (< 1.35). Paso 2: Restar 12.40 kg '
                 'CO₂e/m² supuestos da 39.40 kg CO₂e/m² (< 45.0 APROBADO).',
 'act1_dropcap_es': 'En 1904, el ingeniero australiano Anthony George Maldon Michell estudió cómo una '
                    'armadura esbelta sostiene un peso entre apoyos con poco material. En vez de vigas '
                    'macizas, trazó nervaduras curvas sobre las trayectorias principales de carga, '
                    'semejantes al hueso poroso. Una losa plana resiste flexión cerca de sus caras '
                    'superior e inferior, mientras el plano neutro central añade peso con poca rigidez '
                    'a flexión, cargando columnas y cimentaciones. Las cimbras planas hicieron práctico '
                    'colar losas macizas; retirar material central en un modelo reduce el volumen '
                    'manteniendo acotada la deformación modelada, aunque toda obra real exige ingeniería '
                    'colegiada y ensayos físicos.',
 'act1_body_es': 'Este folio es una explicación de un modelo simplificado de dos ecuaciones, no un método '
                 'de diseño estructural, y ninguno de sus números puede usarse en una estructura real. '
                 'Bendsøe (1989, DOI 10.1007/bf01650949), Bendsøe y Sigmund (1999, DOI '
                 '10.1007/s004190050248) y Sigmund (2001, DOI 10.1007/s001580050176) formularon SIMP; '
                 'Scroggs et al. (2022, DOI 10.1145/3524456) describen mapas en FEniCS/dolfinx y Roussel '
                 '(2018, DOI 10.1016/j.cemconres.2018.04.005) analiza concreto imprimible. Nuestro script '
                 'no ejecuta FEniCS/dolfinx: evalúa la curva supuesta c/c₀ = 1.0 + 0.40(1 − V/V₀)^1.35 y '
                 'e_net = e₀(V/V₀) − m_CO₂ bajo e₀ = 148.0 y m_CO₂ = 12.4 kg CO₂e/m² supuestos. En '
                 'V/V₀ = 0.35 da c/c₀ = 1.224 (< 1.35) y e_net = 39.40 kg CO₂e/m² (< 45.0, meta propia '
                 'del folio); ninguna losa se ha construido ni ensayado.',
 'act1_stakes_es': 'Los sistemas de piso se comparan por masa, construcción e impacto ambiental (Küpfer et '
                   'al., 2025, DOI 10.1088/1755-1315/1554/1/012083). El núcleo de bajo esfuerzo en losas '
                   'planas suma carga gravitacional. XPRIZE Carbon Removal ($100M, cerrado en abril de '
                   '2025) evaluó proyectos de remoción y los premios IStructE reconocen obras construidas; '
                   'ninguno fija la meta educativa de 45.0 kg CO₂e/m² usada aquí, cuyos números no deben '
                   'aplicarse a estructuras reales.',
 'pullquote_es': 'El hueso concentra material sobre las trayectorias de carga; este modelo educativo une '
                 'una curva sustituta SIMP con un balance de carbono para estudiar losas nervadas.',
 'act2_intuition_es': 'Bajo e₀ = 148.0 kg CO₂e/m² supuesto, V/V₀ da e_net = 148.0(V/V₀) − m_CO₂ mientras '
                      'c/c₀ = 1.0 + 0.40(1 − V/V₀)^1.35 sube suavemente. En V/V₀ = 0.35 (65.0% menos '
                      'volumen modelado) y m_CO₂ = 12.4 kg/m² supuesto, c/c₀ = 1.224 (< 1.35) y '
                      'e_net = 39.40 kg CO₂e/m² (< 45.0).',
 'act2_analogy_es': 'Compara un tronco macizo sobre un arroyo con el cuadro tubular de una bicicleta. Las '
                    'fibras centrales del tronco sienten poca flexión frente a los bordes, mientras la '
                    'bicicleta alinea tubos con las fuerzas. La analogía se detiene ante punzonamiento, '
                    'fisuración frágil, vibración y fuego en concreto armado.',
 'act2_plain_primer_es': 'Dos deslizadores en el Acto III varían el modelo algebraico. El primero ajusta '
                         'la Fracción Volumétrica SIMP (V/V₀) de 0.20 a 0.70: en 0.35 retira 65.0% del '
                         'volumen con c/c₀ = 1.224 (< 1.35), y arriba de 0.38 rebasa 45.0 kg CO₂e/m² con '
                         '12.4 kg/m². El segundo ajusta la Absorción de CO₂ (m_CO₂) de 0.0 a 20.0 kg/m²; '
                         '[⚡ Counterfactual Axiom-Knockout] fija m_CO₂ = 0.0 (51.80 kg CO₂e/m²).',
 'act2_deepening_es': 'Bendsøe (1989), Bendsøe y Sigmund (1999) y Sigmund (2001) interpolan rigidez con '
                      'E(ρ_e) = E_min + ρ_e^p(E₀ − E_min): con p = 3, ρ_e = 0.5 da 12.5% de rigidez por '
                      '50% de volumen, guiando nervaduras tipo Michell (1904). Sin ejecutar FEniCS/dolfinx '
                      '(Scroggs et al., 2022), nuestro script evalúa c/c₀ = 1.0 + 0.40(1 − V/V₀)^1.35 y '
                      'e_net = e₀(V/V₀) − m_CO₂ bajo e₀ = 148.0 y m_CO₂ = 12.4 kg CO₂e/m² supuestos, '
                      'obteniendo 39.40 kg CO₂e/m² y c/c₀ = 1.224 en V/V₀ = 0.35.',
 'act4_human_ai_es': 'Un entrepiso real exige ingeniería colegiada, ensayos de mezcla y modelos numéricos '
                     'completos no ejecutados aquí. Los ingenieros definen claros, apoyos y cargas, '
                     'FEniCS/dolfinx (Scroggs et al., 2022) ensambla elasticidad 3D y la reología '
                     '(Roussel, 2018) orienta la impresión. Separar este modelo educativo evita confundir '
                     'sus cifras con valores de construcción.',
 'act4_deepening_es': 'Fuera de línea, bounties/bounty_e1_simp_carbon_slab.py valida entradas y dos '
                      'desigualdades: e_net = 148.0(V/V₀) − m_CO₂ < 45.0 y c/c₀ = 1.0 + 0.40(1 − V/V₀)^1.35 '
                      '< 1.35. Con --planted-defect fallan tres controles: m_CO₂ = 0.0 (51.80 kg CO₂e/m²), '
                      'V/V₀ = 0.50 (61.60 kg CO₂e/m²) y V/V₀ = 0.08 (c/c₀ = 1.357 ≥ 1.35).',
 'sidenote_1_es': {'kicker': 'NOTA AL MARGEN B.03-A · PENALIZACIÓN CÚBICA (p = 3)',
                   'body': 'Con p = 3, ρ = 0.5 da 12.5% de rigidez por 50% de volumen, favoreciendo '
                           'nervaduras 0/1 en SIMP (Bendsøe & Sigmund, 1999, DOI 10.1007/s004190050248).'},
 'sidenote_2_es': {'kicker': 'NOTA AL MARGEN B.03-B · PARÁMETRO SUPUESTO DE ABSORCIÓN',
                   'body': 'Aquí m_CO₂ = 12.4 kg CO₂e/m² es un parámetro supuesto de carbonatación '
                           '(Ca(OH)₂ + CO₂ → CaCO₃ + H₂O), no una medición de mezcla.'},
 'walkthrough_es': ['Revisa V/V₀ = 0.35 y m_CO₂ = 12.4 kg/m²: e_net = 39.40 kg CO₂e/m² (< 45.0) y '
                    'c/c₀ = 1.224 (< 1.35) (APROBADO).',
                    'Arrastra V/V₀ a 0.50: c/c₀ baja a 1.157 pero e_net sube a 61.60 kg CO₂e/m² (> 45.0).',
                    'Pulsa [⚡ Counterfactual Axiom-Knockout] (m_CO₂ = 0.0): e_net sube a 51.80 kg CO₂e/m²; '
                    '--planted-defect prueba además V/V₀ = 0.08 (c/c₀ = 1.357).'],
 'steps_es': ['Etapa 1 (Contexto, No Resuelto en Vivo): K(ρ)u = f en Ω motiva SIMP (FEniCS/dolfinx, DOI '
              '10.1145/3524456); aquí no corre malla de elementos finitos.',
              'Etapa 2 (Contexto, No Resuelto en Vivo): Penalización cúbica E(ρ_e) con p = 3 (Bendsøe & '
              'Sigmund 1999; Sigmund 2001, DOI 10.1007/s001580050176).',
              'Etapa 3 (Curva Sustituta Supuesta): En V/V₀ = 0.35, c/c₀ = 1.0 + 0.40(1 − 0.35)^1.35 = 1.224 < 1.35.',
              'Etapa 4 (Balance de Masa): Resta m_CO₂ = 12.4 supuesto de 148.0 × 0.35 = 51.80 para obtener '
              'e_net = 39.40 kg CO₂e/m² < 45.0.'],
 'rules_es': ['Alcance y Cota de Carbono (Solo Explicación, No un Método de Diseño): Ningún número de '
              'este folio o script puede usarse en una estructura real; e_net = 148.0(V/V₀) − m_CO₂ < 45.0 kg CO₂e/m².',
              'Cota Sustituta de Flexibilidad (Meta del Modelo): Curva supuesta c/c₀ = 1.0 + 0.40(1 − '
              'V/V₀)^1.35 < 1.35 (requiere V/V₀ > 1 − (0.35/0.40)^(1/1.35) ≈ 0.0942; no es revisión reglamentaria).',
              'Ventana del Banco: Con m_CO₂ = 12.4 kg/m², e_net < 45.0 exige V/V₀ < 57.4/148 ≈ 0.3878 '
              '(≤ 0.38 en pasos de 0.01); --planted-defect prueba m_CO₂ = 0.0, V/V₀ = 0.50 y V/V₀ = 0.08.'],
 't0_t1_certified_es': ['Script de dos ecuaciones en bounties/bounty_e1_simp_carbon_slab.py (3 controles '
                        '--planted-defect; no ejecuta FEniCS/dolfinx; ninguno de sus números puede usarse '
                        'en una estructura real).',
                        'Crossref y Scite [observado: clasificación ML de Scite]: Sigmund (2001, DOI '
                        '10.1007/s001580050176, 2,786 publicaciones citantes; conteo de enunciados: 18 de '
                        'apoyo, 1,184 de mención, 0 de contraste; caché 2026-11-24) y Roussel (2018, DOI '
                        '10.1016/j.cemconres.2018.04.005, 1,330 publicaciones citantes; conteo de enunciados: '
                        '6 de apoyo, 544 de mención, 0 de contraste; caché 2026-11-29); 0 retractaciones.'],
 't2_t3_open_horizon_es': ['XPRIZE Carbon Removal ($100M, cerrado en abril de 2025) e IStructE Structural '
                           'Awards (obras construidas): una losa real exige diseño colegiado, ensayos '
                           'destructivos a escala real y revisión ISO 14040/14044 por terceros.']}
