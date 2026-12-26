#!/usr/bin/env python3
"""Folio P.04 (PHYSICS): Electrokinetics, Donnan Equilibrium, and Osmotic Compression of the Periciliary Brush."""
from __future__ import annotations

SLUG = 'p04'

PILLAR = 'physics'

FOLIO = {'category_code': 'P',
 'colophon': {'benchmarks': 'Defaults (1.0, 1.0): h_PCL = 7.00 μm · Π_muc = 200.0 Pa · Π_brush,0 = 303.1 Pa · J_net = +0.50 μEq/(cm²·h)',
              'bridge': 'Apical Ion Flux ↔ Ideal 1:1 Donnan Brush Equilibrium',
              'identifier': 'P.04 · Electrokinetics & Donnan Brush Osmosis',
              'kernels': 'Exact 1:1 Donnan · de Gennes 9/4 Scaling · Steady-State Balance'},
 'current_edition': 'REV 1.2',
 'date_published': '2026-11-01',
 'date_redated': '2026-11-02',
 'folio_id': 'P.04',
 'governing_law': 'Π_Donnan(h) = R T (√(4 c_s² + c_f(h)²) − 2 c_s) · Π_muc(w) = Π_0 (w / w_0)^(9/4) · c_f(h) = c_f0 (h_0 / h)',
 'governing_law_latex': r"\Pi_{\mathrm{Donnan}}(h) = RT\!\left(\sqrt{4c_s^2 + c_f(h)^2} - 2c_s\right), \\ \Pi_{\mathrm{muc}}(w) = \Pi_0\!\left(\frac{w}{w_0}\right)^{9/4}, \quad c_f(h) = c_{f0}\frac{h_0}{h}",
 'kernel_verdict': 'Checked against stdlib Donnan & bisection script',
 'kernel_verdict_es': 'Comprobado con el script stdlib Donnan y bisección',
 'pillar': 'physics',
 'primary_kernel': 'skills/physics/p04/verify_p04_donnan_brush.py',
 'readouts': [{'label': 'PCL Brush Height (Model)', 'value': '7.00 μm (Π_brush,0 = 303.1 Pa, model)'},
              {'label': 'Mucus Osmotic Pressure (Model)', 'value': '200.0 Pa (w = 2.00%, model)'},
              {'label': 'Net Solute Flux (Model)', 'value': '+0.50 μEq/(cm²·h) (model)'},
              {'label': 'Hydration Regime (Model)', 'value': 'HYDRATED BRUSH (h_PCL ≥ 6.5 μm, MODEL)'}],
 'revisions': [{'date': '2026-11-02',
                'edition': 'REV 1.2',
                'opus': 'Replaced conflicting pressures with ideal 1:1 Donnan + 9/4 model verified by verify_p04_donnan_brush.py; refreshed citations and non-clinical boundaries.',
                'summary': 'REV 1.2 (Redated 2026-11-02): Coupled ideal 1:1 Donnan pressure to 9/4 mucus scaling in a verified steady-state teaching model.'},
               {'date': '2026-11-01',
                'edition': 'REV 1.1',
                'opus': 'Cross-model review of electrophysiology plate.',
                'summary': 'REV 1.1 (Redated 2026-11-01): Added electrophysiology reference plate.'},
               {'date': '2026-11-01',
                'edition': 'REV 1.0',
                'opus': 'Initial edition.',
                'summary': 'REV 1.0 (Inaugural Edition 2026-11-01): Initial P.04 release.'}],
 'sidenote_1': {'body': 'Educational physics teaching model only, not medical advice or a clinical '
                        'predictor; never apply these numbers to a person\'s care or genotype.',
                'kicker': 'SIDENOTE P.04 · NON-CLINICAL BOUNDARY'},
 'sidenote_2': {'body': 'Schoch, Han, and Renaud (2008, DOI 10.1103/RevModPhys.80.839) review '
                        'Nernst–Planck and Donnan nanofluidics; Pincus (1991, DOI 10.1021/ma00010a043) '
                        'models charged polymer brushes. Our algebraic solver omits chain elasticity.',
                'kicker': 'SIDENOTE P.04-B · DONNAN & CHARGED BRUSHES (DOI 10.1103/RevModPhys.80.839)'},
 'skill': {'description': 'AI-agnostic skill for ideal 1:1 Donnan equilibrium and 9/4 semi-dilute brush compression.',
           'filename': 'periciliary-osmotic-SKILL.md',
           'name': 'periciliary-osmotic',
           'rules': ['State plainly that this is a physics teaching model, not medical advice; never apply its numbers to a person.',
                     'Compute ideal 1:1 Donnan pressure at T = 310 K, c_s = 150 mol/m^3, c_f0 = 8.40 mol/m^3, h_0 = 7.00 um (Pi_brush,0 = 303.1 Pa); disclose omitted elasticity.',
                     'Verify h_PCL against skills/physics/p04/verify_p04_donnan_brush.py (7.00 um at (1.0,1.0); 6.15 um at (0.5,1.0); 2.05 um at (0.0,2.5)).']},
 'sliders': [{'label': 'CFTR Conductance Factor',
              'max': 2.0,
              'min': 0.0,
              'step': 0.1,
              'unit': 'x',
              'value': 1.0},
             {'label': 'ENaC Hyperactivity Factor',
              'max': 3.0,
              'min': 0.5,
              'step': 0.1,
              'unit': 'x',
              'value': 1.0}],
 'slug': 'p04',
 'spec_plate': {'body': 'Reference laboratory context for transepithelial ion-transport assays and '
                        'optical brush thickness measurements; our interactive solver below evaluates '
                        'an algebraic steady-state Donnan teaching model rather than a PDE or assay fit.',
                'division': 'CSI MASTERFORMAT 11 53 53 / 13 21 00',
                'meta': 'Button et al. 2012 · Pincus 1991 · Schoch et al. 2008 · verify_p04_donnan_brush.py',
                'title': 'Airway Electrophysiology & Two-Gel Osmometry Reference Context'},
 'status_badge': 'REDATED REV 1.2',
 'steps': ['Stage 1 (Flux Balance): J_net = 2.00 g_Cl − 1.50 g_Na μEq/(cm²·h) (+0.50 at defaults; −3.75 at (0.0, 2.5)).',
           'Stage 2 (Mucus Scaling): w = 2.0 exp(0.30 (0.50 − J_net)) % drives Π_muc = 200.0 (w / 2.0)^(9/4) Pa (200.0 Pa default; 3,523.0 Pa at (0.0, 2.5)).',
           'Stage 3 (Ideal Donnan Pressure): At T = 310 K, c_s = 150 mol/m³, c_f0 = 8.40 mol/m³, Π_Donnan(7.00 μm) = 303.1 Pa.',
           'Stage 4 (Equilibrium Height): h_PCL stays at 7.00 μm for Π_muc ≤ 303.1 Pa, then compresses to 6.15 μm at (0.5, 1.0) and 2.05 μm at (0.0, 2.5).'],
 'subtitle': 'Exact ideal 1:1 Donnan counterion pressure, de Gennes 9/4 semi-dilute mucus scaling, '
             'and an algebraic steady-state teaching model of periciliary brush compression.',
 'title': 'Electrokinetics, Donnan Equilibrium, and Osmotic Compression of the Periciliary Brush',
 'volume': 2,
 'volume_code': 'VOL. 02',
 'reading_time': '18 MIN READ',
 'word_count': '4,290 WORDS',
 'scite': {'doi': '10.1126/science.1223012',
           'fetched_on': '2026-12-26',
           'citing_publications': 1031,
           'supporting': 22,
           'mentioning': 1047,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for Button et al. 2012 (DOI 10.1126/science.1223012), checked '
                      '2026-12-26 [observed: Scite ML citation classification, accessed 2026-12-26]: '
                      '1,031 citing publications; 22 supporting, 1,047 mentioning, and 0 contrasting '
                      'citation statements (multiple statements can come from one publication) and 0 '
                      'retractions. These counts describe that one paper, not this folio.'}}

LONGFORM_DATA = {'reading_time': '18 MIN READ',
 'word_count': '4,290 WORDS',
 'scite': {'doi': '10.1126/science.1223012',
           'fetched_on': '2026-12-26',
           'citing_publications': 1031,
           'supporting': 22,
           'mentioning': 1047,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for Button et al. 2012 (DOI 10.1126/science.1223012), checked '
                      '2026-12-26 [observed: Scite ML citation classification, accessed 2026-12-26]: '
                      '1,031 citing publications; 22 supporting, 1,047 mentioning, and 0 contrasting '
                      'citation statements (multiple statements can come from one publication) and 0 '
                      'retractions. These counts describe that one paper, not this folio.'},
 'act1_title': "Act I — Van 't Hoff, Donnan, Tethered Polymer Brushes, and the Gel-on-Brush Turn",
 'act1_dropcap': "Jacobus Henricus van 't Hoff showed in 1887 that dissolved solutes push across a "
                 'semipermeable wall with a measurable osmotic pressure. Two decades later, Frederick '
                 'Donnan analyzed what happens when charged macromolecules stay trapped on one side of '
                 'a boundary: mobile salt ions redistribute unevenly to keep electrical neutrality, '
                 'creating an extra swelling pressure inside the charged layer. In 1977 and 1980, '
                 'Shlomo Alexander and Pierre-Gilles de Gennes described how long polymer chains '
                 'anchored densely to a flat surface stretch outward into a protective brush instead '
                 'of curling flat. For decades, airway textbooks treated the liquid film around beating '
                 'cilia as an ordinary puddle of watery salt. In 2012, Brian Button, Michael '
                 'Rubinstein, Richard Boucher, and colleagues proposed a gel-on-brush model in which '
                 'tethered surface mucins form a dense brush that keeps overlying mucus separate.',
 'act1_plain_bridge': 'In plain words: your airways clear dust and microbes by riding a slippery mucus '
                      'layer atop microscopic beating hairs called cilia. Earlier models pictured those '
                      'hairs standing inside plain watery salt. Button and colleagues proposed in 2012 '
                      'that the lower layer is instead a densely anchored brush of large sugar-coated '
                      'proteins. Both layers attract water through osmosis, which is the pull dissolved '
                      'particles exert on surrounding fluid. Healthy airway cells keep salt and water in '
                      'steady balance through chloride channels (CFTR, cystic fibrosis transmembrane '
                      'conductance regulator) and sodium channels (ENaC, epithelial sodium channel). '
                      'Water stays inside the tethered brush as long as its own osmotic swelling resists '
                      'the overlying mucus gel. When salt loss concentrates the upper mucus layer, its '
                      'osmotic pull rises past the brush threshold and squeezes water out of the lower '
                      'space. That compression flattens the brush and leaves less room for cilia to move.',
 'act1_body': 'Button, Cai, Ehre, Kesimer, Hill, Sheehan, Boucher, and Rubinstein (2012, Science, '
              'DOI 10.1126/science.1223012) note in their abstract that the older gel-on-liquid '
              'picture fails to explain a distinct mucus layer in health or clearance failure in '
              'disease. They propose a gel-on-brush model where densely tethered surface mucins and '
              'mucopolysaccharides exclude mucus from the periciliary space, and relative osmotic '
              'moduli govern stability versus failure. Scaling laws from Alexander (1977, DOI '
              '10.1051/jphys:01977003808098300), de Gennes (1980, DOI 10.1021/ma60077a009), Pincus '
              '(1991, DOI 10.1021/ma00010a043), and Schoch, Han, and Renaud (2008, DOI '
              '10.1103/RevModPhys.80.839) ground our reduced teaching model.',
 'act1_stakes': 'Inside a charged brush, fixed polyanions trap extra counterions and build Donnan '
                'osmotic pressure against compression. Concentrating a semi-dilute mucus gel raises '
                'external osmotic pressure nonlinearly; once it beats the brush modulus, equilibrium '
                'height shrinks. Scope boundary: this folio is an educational physics teaching '
                'model, not medical advice or a clinical predictor, and none of its numbers may be '
                'used on a real person or treatment decision.',
 'pullquote': '"In the gel-on-brush picture, clearance depends on relative osmotic moduli: once a '
              'concentrated mucus gel pulls harder on water than the tethered brush pushes back, the '
              'brush compresses."',
 'chronology': [('1887–1911',
                 "Jacobus Henricus van 't Hoff formulates dilute osmotic pressure Π = c R T, and "
                 'Frederick Donnan derives ionic partition across membranes with trapped charges.'),
                ('1977–1980',
                 'Shlomo Alexander (DOI 10.1051/jphys:01977003808098300) and Pierre-Gilles de Gennes '
                 '(DOI 10.1021/ma60077a009) establish scaling laws for end-tethered polymer brushes.'),
                ('1991–2008',
                 'Philip Pincus (DOI 10.1021/ma00010a043) models counterion osmotic stabilization in '
                 'grafted polyelectrolytes; Schoch, Han, and Renaud (DOI 10.1103/RevModPhys.80.839) '
                 'review Nernst–Planck and Donnan electrokinetics.'),
                ('2012',
                 'Button, Rubinstein, Boucher, and colleagues (Science, DOI 10.1126/science.1223012) '
                 'propose the gel-on-brush model of airway surface liquid stability and failure.')],
 'act2_title': 'Act II — Everyday Intuition & Exact Algebraic Two-Gel Donnan Balance',
 'act2_analogy': 'Rest a light wet sponge across a damp, springy bristle brush on a counter: the '
                 'bristles stay upright with open space below. Now wring the sponge dry and set it '
                 'back on top; it pulls water out until its suction flattens the bristles. Where the '
                 'analogy stops: a sponge pulls by macroscopic capillary pores, whereas our model '
                 'balances ideal Donnan counterion pressure against semi-dilute polymer osmotic scaling.',
 'act2_plain_primer': 'Open the Deep Lab drawer below the top generic brush-load toy to move two '
                      'sliders: CFTR Conductance Factor (0.0 to 2.0, default 1.0) and ENaC '
                      'Hyperactivity Factor (0.5 to 3.0, default 1.0). Lowering chloride efflux or '
                      'raising sodium uptake shifts net solute flux negative, concentrates model '
                      'mucus solids, and drives pressure along a 9/4 curve past the 303.1 Pa Donnan '
                      'threshold, compressing brush height below 7.00 micrometers.',
 'distill_diagram': {'analogy_title': 'Wet Bristle Brush & Thirsty Sponge',
                     'analogy_sub': 'Ideal Donnan swelling vs. semi-dilute mucus osmotic pull',
                     'force_a_title': 'CFTR Conductance Factor (g_Cl)',
                     'force_a_sub': 'Secretory drive diluting model mucus solids w',
                     'force_b_title': 'ENaC Hyperactivity Factor (g_Na)',
                     'force_b_sub': 'Reabsorptive drive raising Π_muc ∝ w^(9/4)',
                     'threshold_title': 'Ideal Donnan Threshold (Π_brush,0 = 303.1 Pa)',
                     'threshold_pass': 'Hydrated plateau: h_PCL = 7.00 μm while Π_muc ≤ 303.1 Pa',
                     'threshold_fail': 'Compressed brush: h_PCL falls to 2.05 μm at (0.0, 2.5)'},
 'act2_intuition': 'Rather than integrating spatial Nernst–Planck and Starling PDEs, '
                   'verify_p04_donnan_brush.py evaluates a transparent steady-state algebraic '
                   'balance using stated illustrative constants: body temperature T = 310 K (with '
                   'CODATA exact gas constant R = 8.314462618 J/(mol·K), giving R T = 2,577.48 '
                   'J/mol), univalent 1:1 salt bath c_s = 150 mol/m³, uncollapsed brush height '
                   'h_0 = 7.00 μm, and illustrative fixed negative charge density c_f0 = 8.40 '
                   'mol/m³ (a model parameter, not a Button et al. measurement). Enforcing exact '
                   'electroneutrality c_+ − c_- = c_f and the Donnan product c_+ c_- = c_s² yields '
                   'c_± = √(c_s² + c_f²/4) ± c_f/2. At h_0, c_+ = 154.26 mol/m³ and c_- = 145.86 '
                   'mol/m³, so excess van ’t Hoff pressure R T (c_+ + c_- − 2 c_s) equals '
                   'Π_brush,0 = 303.05 Pa (rounded to 303.1 Pa). Because this reduced closure omits '
                   'grafted-chain entropic elasticity and steric excluded volume, h_PCL caps at the '
                   '7.00 μm tether ceiling whenever Π_muc ≤ 303.1 Pa.',
 'act2_deepening': 'Across the full slider domain g_Cl ∈ [0.0, 2.0] and g_Na ∈ [0.5, 3.0], the '
                   'reduced flux balance J_net = 2.00 g_Cl − 1.50 g_Na μEq/(cm²·h) maps smoothly '
                   'with zero dead zone to illustrative mucus solids '
                   'w = w_0 exp(α_w (0.50 − J_net)) % (with assumed model constants w_0 = 2.0% and '
                   'α_w = 0.30). Pairing assumed reference pressure Π_0 = 200.0 Pa with neutral '
                   'good-solvent semi-dilute polymer scaling (Flory exponent ν = 3/5, yielding '
                   '9/4 = 2.25) sets Π_muc = Π_0 (w / w_0)^(9/4) Pa. At defaults (1.0, 1.0), J_net = +0.50 '
                   'μEq/(cm²·h), w = 2.00%, Π_muc = 200.0 Pa, and h_PCL = 7.00 μm. Pushing to '
                   '(2.0, 0.5) lowers w smoothly to 0.88% and Π_muc to 31.3 Pa. Whenever Π_muc '
                   'exceeds 303.1 Pa, conservation of tethered charge c_f(h) = c_f0 (h_0 / h) '
                   'inverts Π_Donnan(h) = Π_muc analytically: define u = Π_muc / (R T), compute '
                   'c_f = √(u² + 4 c_s u), and set h_PCL = h_0 (c_f0 / c_f). That yields 6.15 μm '
                   'at (0.5, 1.0), 2.05 μm at (0.0, 2.5) (where c_f rises to 28.67 mol/m³, '
                   'c_+ = 165.02 mol/m³, c_- = 136.35 mol/m³), and 1.59 μm at (0.0, 3.0).',
 'walkthrough': ['Experiment 1 (Hydrated vs. Hyper-Secretory): Default (1.0, 1.0) gives 7.00 μm, '
                 '200.0 Pa, +0.50 μEq/(cm²·h); (2.0, 0.5) lowers w to 0.88% and Π_muc to 31.3 Pa.',
                 'Experiment 2 (Crossing 303.1 Pa): At (0.5, 1.0), J_net = −0.50, w = 2.70%, '
                 'Π_muc = 392.8 Pa, and h_PCL enters PARTIAL COMPRESSION at 6.15 μm.',
                 'Experiment 3 (Severe Imbalance): At (0.0, 2.5), J_net = −3.75, w = 7.16%, '
                 'Π_muc = 3,523.0 Pa, and h_PCL collapses to 2.05 μm (matching bisection to < 10⁻⁹ μm).'],
 'act4_title': 'Act IV — Differentiable Molecular Models, ENaC Research, and Scope Limits',
 'act4_human_ai': 'Particle simulations test what ideal Donnan balances omit: differentiable molecular '
                  'dynamics in jax-md/jax-md (Schoenholz & Cubuk 2021, DOI 10.1088/1742-5468/ac3ae9) '
                  'computes gradients through coarse-grained potentials. Every number on this page '
                  'is checked offline by verify_p04_donnan_brush.py, which cross-checks closed-form '
                  'heights against 90-step bisection and fails under --planted-defect if the factor '
                  'of 4 in √(4 c_s² + c_f²) or the 9/4 scaling exponent is dropped. References were '
                  'checked in Crossref and Scite (Nicholson et al. 2021, DOI 10.1162/qss_a_00146). '
                  'The top playground uses a separate generic load scale (0–100 kPa, nm), while Deep '
                  'Lab runs this 303.1 Pa airway model.',
 'act4_deepening': 'Three limits stand well beyond this algebraic closure. First, real mucins are '
                   'branched polyelectrolytes whose steric excluded volume, entropic chain '
                   'elasticity, and divalent calcium bridging alter compression compared with an '
                   'ideal 1:1 salt bath. Second, real epithelia couple transient Nernst–Planck ion '
                   'gradients to water flux rather than jumping instantaneously between equilibria. '
                   'Third, bridging physical models to pharmacology requires independent clinical '
                   'trials: Danahay et al. (2025, DOI 10.1016/j.jcf.2024.06.002) note in their '
                   'abstract that prior inhaled ENaC blockers (VX-371, BI 1265162, AZD5634, QBW276) '
                   'failed to show benefit in people with cystic fibrosis despite enhancing clearance '
                   'in sheep.',
 'cf_bridge': 'Our algebraic numbers are illustrative model values, not clinical targets. '
              'ClinicalTrials.gov lists Phase 2 trial NCT06478706 of ETD001 (57 participants, '
              'completed 2025-11-14, no results posted as of 2026-12-26). ClinicalTrials.gov does '
              'not evaluate safety or efficacy; listing on the registry does not denote government '
              'endorsement.',
 'sources': ['Button, B., Cai, L.-H., Ehre, C., Kesimer, M., Hill, D. B., Sheehan, J. K., Boucher, '
             'R. C., & Rubinstein, M. (2012). A Periciliary Brush Promotes the Lung Health by '
             'Separating the Mucus Layer from Airway Epithelia. Science, 337(6097), 937–941. '
             'DOI: 10.1126/science.1223012.',
             'Alexander, S. (1977). Adsorption of chain molecules with a polar head a scaling '
             'description. Journal de Physique, 38(8), 983–987. DOI: 10.1051/jphys:01977003808098300.',
             'de Gennes, P.-G. (1980). Conformations of Polymers Attached to an Interface. '
             'Macromolecules, 13(5), 1069–1075. DOI: 10.1021/ma60077a009.',
             'Pincus, P. (1991). Colloid stabilization with grafted polyelectrolytes. '
             'Macromolecules, 24(10), 2912–2919. DOI: 10.1021/ma00010a043.',
             'Schoch, R. B., Han, J., & Renaud, P. (2008). Transport phenomena in nanofluidics. '
             'Reviews of Modern Physics, 80(3), 839–883. DOI: 10.1103/RevModPhys.80.839.',
             'Danahay, H., McCarthy, C., Schofield, T., et al. (2025). ETD001: A novel inhaled '
             'ENaC blocker with an extended duration of action in vivo. Journal of Cystic '
             'Fibrosis, 24(1). DOI: 10.1016/j.jcf.2024.06.002 (ClinicalTrials.gov: NCT06478706).',
             'Schoenholz, S. S., & Cubuk, E. D. (2021). JAX, M.D.: A framework for differentiable '
             'physics (jax-md/jax-md, https://github.com/jax-md/jax-md). Journal of Statistical '
             'Mechanics: Theory and Experiment, 2021(12), 124006. DOI: 10.1088/1742-5468/ac3ae9.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. '
             'DOI: 10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" '
        'aria-label="Ideal 1:1 Donnan brush threshold (303.1 Pa) versus de Gennes 9/4 mucus osmotic curve (teaching model)">\n'
        '            <line x1="70" y1="180" x2="610" y2="180" stroke="currentColor" stroke-opacity="0.38"/>\n'
        '            <line x1="70" y1="32" x2="70" y2="180" stroke="currentColor" stroke-opacity="0.38"/>\n'
        '            <line x1="70" y1="115.3" x2="610" y2="115.3" stroke="var(--tp-prussian)" '
        'stroke-width="2" stroke-dasharray="5,4"/>\n'
        '            <path id="tp-p04-curve" data-custom-curve="1" d="M 85.0 177.7 L 100.0 162.3 L 115.0 150.3 L 130.0 140.6 L 145.0 132.3 L 160.0 125.2 L 175.0 118.9 L 190.0 113.2 L 205.0 108.1 L 220.0 103.4 L 235.0 99.1 L 250.0 95.2 L 265.0 91.5 L 280.0 88.0 L 295.0 84.8 L 310.0 81.7 L 325.0 78.8 L 340.0 76.1 L 355.0 73.5 L 370.0 71.0 L 385.0 68.6 L 400.0 66.3 L 415.0 64.1 L 430.0 62.0 L 445.0 60.0 L 460.0 58.0 L 475.0 56.2 L 490.0 54.3 L 505.0 52.6 L 520.0 50.9 L 535.0 49.2 L 550.0 47.6 L 565.0 46.1 L 580.0 44.6 L 595.0 43.1" fill="none" '
        'stroke="var(--tp-minium)" stroke-width="2.6"/>\n'
        '            <circle cx="160.0" cy="125.2" r="4.5" fill="var(--tp-verdigris)" fill-opacity="0.65"/>\n'
        '            <circle cx="469.4" cy="56.8" r="4.5" fill="var(--tp-minium)" fill-opacity="0.65"/>\n'
        '            <circle id="tp-p04-op-dot" cx="160.0" cy="125.2" r="6.5" fill="var(--tp-verdigris)" '
        'stroke="var(--tp-ink)" stroke-width="1.6"/>\n'
        '            <text id="tp-p04-banner-text" x="78" y="22" font-size="10.5" font-weight="600" '
        'fill="var(--tp-ink)">Donnan Brush (model) · h_PCL = 7.00 μm · Π_muc = 200.0 Pa · J_net = +0.50</text>\n'
        '            <text x="78" y="108" font-size="10" fill="var(--tp-prussian)">Ideal Donnan Threshold '
        'Π_brush,0 = 303.1 Pa (h_0 = 7.00 μm, model)</text>\n'
        '            <text x="172" y="138" font-size="9.5" fill="var(--tp-verdigris)">Default (1.0, 1.0): '
        '200.0 Pa</text>\n'
        '            <text x="392" y="48" font-size="9.5" fill="var(--tp-minium)">CF-like (0.0, 2.5): '
        '3,523.0 Pa · 2.05 μm</text>\n'
        '            <text id="tp-p04-sub-text" x="78" y="200" font-size="9.5" fill="currentColor">'
        'Model mucus solids w = 2.00% · log Π_muc (20–10,000 Pa) · c_s = 150 mM, c_f0 = 8.40 mM</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what the airway surface two-gel osmotic '
        'brush system (mucus gel over tethered periciliary mucin brush) would look '
        'like (artistic impression, not a measured structure)',
 'caption': 'Conceptual Vision Plate P.04-V (Imagining What It Would Look Like) · Artistic '
            'cross-sectional visualization imagining the gel-on-brush concept: a tethered '
            'periciliary brush beneath an overlying mucus gel layer (not a laboratory measurement).'}

DISPATCH = {'kicker': 'FRONTIER PULMONARY PHYSICS DISPATCH · GEL-ON-BRUSH & ENaC PHARMACOLOGY',
 'headline': 'From the Gel-on-Brush Hypothesis to Investigational Inhaled ENaC Blockers',
 'body': 'Button et al. (2012, Science, DOI 10.1126/science.1223012) proposed a gel-on-brush '
         'model in which relative osmotic moduli of mucus and a tethered periciliary brush govern '
         'clearance stability versus failure. Danahay et al. (2025, Journal of Cystic Fibrosis, '
         'DOI 10.1016/j.jcf.2024.06.002) note in their abstract that earlier inhaled ENaC blockers '
         'failed to show clinical benefit in people with cystic fibrosis, while investigational '
         'ETD001 showed a duration of action of at least 16 hours in a sheep mucociliary clearance '
         'model at a dose reported as well tolerated in Phase 1 studies. Phase 2 study NCT06478706 '
         '(57 participants, completed 2025-11-14) has no results posted on ClinicalTrials.gov as of '
         '2026-12-26; ClinicalTrials.gov does not evaluate safety or efficacy; listing on the '
         'registry does not denote government endorsement.'}

META_3D = ('Donnan–Two-Gel Periciliary Brush Terrace (Illustrative)',
 'X: Epithelial-to-Lumen Distance · Z: Brush Graft Axis · Y: Donnan Osmotic Compression Step')

ES_TRANSLATION = {'title_es': 'Electrocinética, Equilibrio de Donnan y Compresión Osmótica del Cepillo Periciliar',
 'subtitle_es': 'Presión ideal de contraiones de Donnan 1:1, escalamiento semidiluido 9/4 de de Gennes '
                'y un modelo algebraico didáctico en estado estacionario de la compresión del cepillo periciliar.',
 'why_es': 'En el modelo de gel sobre cepillo, el agua permanece dentro del cepillo anclado mientras su '
           'presión osmótica interna supere la succión del moco; si el moco se concentra, el cepillo se comprime.',
 'plain_es': 'En palabras sencillas: tus vías respiratorias limpian polvo y microbios deslizando una '
             'capa de moco sobre vellos microscópicos llamados cilios. Los modelos antiguos suponían '
             'que esos cilios se movían dentro de un simple charco de agua salada. En 2012, Button y '
             'sus colegas propusieron que la capa inferior es un cepillo denso de proteínas '
             'ancladas a la superficie celular. Ambas capas atraen agua por ósmosis, que es la fuerza '
             'con la que las partículas disueltas jalan el líquido vecino. Las células respiratorias '
             'sanas equilibran sal y agua mediante canales de cloruro (CFTR, regulador de '
             'conductancia transmembrana de la fibrosis quística) y canales de sodio (ENaC, canal '
             'epitelial de sodio). El agua se queda dentro del cepillo anclado mientras su propia '
             'presión osmótica resiste el empuje del gel de moco superior. Cuando la pérdida de agua '
             'concentra el moco, su tracción osmótica rebasa el umbral del cepillo y lo comprime.',
 'deep_es': 'Modelo didáctico de física, no asesoría médica ni predictor clínico; ninguno de sus '
            'números debe usarse en una persona. A T = 310 K y c_s = 150 mol/m³ (h_0 = 7.00 μm, '
            'c_f0 = 8.40 mol/m³), verify_p04_donnan_brush.py fija Π_cepillo,0 = 303.1 Pa (sin '
            'elasticidad de cadena). Con J_net = 2.00 g_Cl − 1.50 g_Na, w = 2.0 exp(0.30 (0.50 − J_net)) % '
            'y Π_muc = 200.0 (w / 2.0)^(9/4) Pa, (1.0, 1.0) da 7.00 μm y 200.0 Pa; (0.5, 1.0) da '
            '6.15 μm y 392.8 Pa; y (0.0, 2.5) da 2.05 μm y 3,523.0 Pa.',
 'bridge_es': 'Gel sobre cepillo (Button et al. 2012) con equilibrio ideal de Donnan 1:1 y escala 9/4; modelo didáctico, sin afirmaciones clínicas.',
 'act1_dropcap_es': "Jacobus Henricus van 't Hoff mostró en 1887 que los solutos disueltos ejercen "
                    'una presión osmótica medible contra una membrana semipermeable. Dos décadas '
                    'después, Frederick Donnan analizó qué pasa cuando macromoléculas cargadas '
                    'quedan retenidas de un lado: los iones móviles de sal se reparten de forma '
                    'desigual para mantener neutralidad eléctrica y crean presión de hinchamiento. '
                    'En 1977 y 1980, Shlomo Alexander y Pierre-Gilles de Gennes describieron cómo '
                    'cadenas poliméricas ancladas densamente a una superficie se estiran en cepillo. '
                    'Durante décadas, los libros trataron el líquido periciliar como un charco '
                    'salino; en 2012, Brian Button, Michael Rubinstein, Richard Boucher y colegas '
                    'propusieron el modelo de gel sobre cepillo donde mucinas ancladas separan el '
                    'moco del epitelio.',
 'act1_body_es': 'Button, Cai, Ehre, Kesimer, Hill, Sheehan, Boucher y Rubinstein (2012, Science, '
                 'DOI 10.1126/science.1223012) señalan en su resumen que el esquema de gel sobre '
                 'líquido no explica la capa separada de moco ni su falla en enfermedad. Proponen '
                 'un modelo de gel sobre cepillo donde mucinas y mucopolisacáridos anclados '
                 'excluyen el moco del espacio periciliar y los módulos osmóticos relativos rigen '
                 'la estabilidad. Alexander (1977, DOI 10.1051/jphys:01977003808098300), de Gennes '
                 '(1980, DOI 10.1021/ma60077a009), Pincus (1991, DOI 10.1021/ma00010a043) y Schoch, '
                 'Han y Renaud (2008, DOI 10.1103/RevModPhys.80.839) sustentan este modelo reducido.',
 'act1_stakes_es': 'Dentro de un cepillo cargado, los polianiones fijos atrapan contraiones extra y '
                   'generan presión de Donnan contra la compresión. Al concentrarse el gel de moco, '
                   'su presión osmótica sube de forma no lineal y comprime el cepillo cuando supera '
                   'su módulo. Límite de alcance: este folio es un modelo didáctico de física, no '
                   'asesoría médica ni predictor clínico, y ninguno de sus números debe usarse en '
                   'una persona ni en decisiones de tratamiento.',
 'pullquote_es': '"En el modelo de gel sobre cepillo, cuando el moco concentrado jala agua con más '
                 'fuerza que el empuje del cepillo anclado, el cepillo se comprime."',
 'act2_analogy_es': 'Apoya una esponja ligera mojada sobre un cepillo húmedo de cerdas firmes: las '
                    'cerdas quedan erguidas con espacio libre. Ahora exprime la esponja hasta '
                    'secarla y vuélvela a apoyar; extrae agua hasta aplanar las cerdas. Dónde '
                    'termina la analogía: la esponja jala por poros capilares macroscópicos, '
                    'mientras nuestro modelo equilibra presión ideal de Donnan contra escalamiento '
                    'osmótico semidiluido.',
 'act2_plain_primer_es': 'Abre el cajón del Deep Lab debajo del juguete superior para mover dos '
                         'deslizadores: CFTR Conductance Factor (0.0 a 2.0, predeterminado 1.0) y '
                         'ENaC Hyperactivity Factor (0.5 a 3.0, predeterminado 1.0). Reducir '
                         'cloruro o subir sodio vuelve negativo el flujo neto, concentra los '
                         'sólidos del modelo y eleva la presión en curva 9/4 arriba de 303.1 Pa, '
                         'comprimiendo la altura por debajo de 7.00 micras.',
 'act2_intuition_es': 'En vez de integrar EDP espaciales de Nernst–Planck y Starling, '
                      'verify_p04_donnan_brush.py evalúa un balance algebraico transparente con '
                      'constantes ilustrativas declaradas: temperatura corporal T = 310 K (con la '
                      'constante exacta CODATA R = 8.314462618 J/(mol·K), dando R T = 2,577.48 '
                      'J/mol), baño salino 1:1 c_s = 150 mol/m³, altura h_0 = 7.00 μm y carga fija '
                      'ilustrativa c_f0 = 8.40 mol/m³ (parámetro del modelo, no medición de Button '
                      'et al.). Imponer electroneutralidad exacta c_+ − c_- = c_f y el producto de '
                      'Donnan c_+ c_- = c_s² da c_± = √(c_s² + c_f²/4) ± c_f/2. En h_0, '
                      'c_+ = 154.26 mol/m³ y c_- = 145.86 mol/m³, fijando la presión de van ’t Hoff '
                      'R T (c_+ + c_- − 2 c_s) en Π_cepillo,0 = 303.05 Pa (redondeado a 303.1 Pa). Sin '
                      'elasticidad entrópica de cadena ni volumen excluido, h_PCL se mantiene en el '
                      'tope de 7.00 μm mientras Π_muc ≤ 303.1 Pa.',
 'act2_deepening_es': 'En todo el dominio g_Cl ∈ [0.0, 2.0] y g_Na ∈ [0.5, 3.0], el balance '
                      'reducido J_net = 2.00 g_Cl − 1.50 g_Na μEq/(cm²·h) pasa sin zona muerta a '
                      'los sólidos ilustrativos w = w_0 exp(α_w (0.50 − J_net)) % (con constantes '
                      'asumidas del modelo w_0 = 2.0% y α_w = 0.30). Combinar la presión de '
                      'referencia asumida Π_0 = 200.0 Pa con el escalamiento semidiluido en buen '
                      'solvente (exponente de Flory ν = 3/5, dando 9/4 = 2.25) fija '
                      'Π_muc = Π_0 (w / w_0)^(9/4) Pa. En (1.0, 1.0) da +0.50 '
                      'μEq/(cm²·h), 2.00%, 200.0 Pa y 7.00 μm; en (2.0, 0.5) baja suavemente a '
                      '0.88% y 31.3 Pa. Cuando Π_muc supera 303.1 Pa, conservar la carga anclada '
                      'c_f(h) = c_f0 (h_0 / h) invierte Π_Donnan(h) = Π_muc en forma cerrada: '
                      'u = Π_muc / (R T), c_f = √(u² + 4 c_s u) y h_PCL = h_0 (c_f0 / c_f), lo que '
                      'da 6.15 μm en (0.5, 1.0), 2.05 μm en (0.0, 2.5) (con c_f = 28.67 mol/m³, '
                      'c_+ = 165.02 mol/m³, c_- = 136.35 mol/m³) y 1.59 μm en (0.0, 3.0).',
 'act4_human_ai_es': 'Las simulaciones de partículas prueban lo que el balance ideal omite: '
                     'jax-md/jax-md (Schoenholz y Cubuk 2021, DOI 10.1088/1742-5468/ac3ae9) calcula '
                     'gradientes sobre potenciales de grano grueso. Cada número de esta página se '
                     'verifica fuera de línea con verify_p04_donnan_brush.py, que contrasta la '
                     'fórmula cerrada contra bisección de 90 pasos y falla con --planted-defect si '
                     'se omite el factor 4 en √(4 c_s² + c_f²) o el exponente 9/4. Las citas se '
                     'revisaron en Crossref y Scite (Nicholson et al. 2021, DOI '
                     '10.1162/qss_a_00146). El juguete superior usa otra escala genérica '
                     '(0–100 kPa, nm), mientras el Deep Lab corre este modelo de 303.1 Pa.',
 'act4_deepening_es': 'Tres límites quedan fuera de este cierre algebraico. Primero, las mucinas '
                      'reales son polielectrolitos ramificados cuyo volumen excluido estérico, '
                      'elasticidad entrópica y puentes con calcio divalente modifican la compresión '
                      'frente a una sal 1:1 ideal. Segundo, el epitelio real acopla gradientes '
                      'transitorios de Nernst–Planck con flujo de agua en vez de saltar entre '
                      'equilibrios. Tercero, llevar modelos físicos a farmacología exige ensayos '
                      'clínicos independientes: Danahay et al. (2025, DOI '
                      '10.1016/j.jcf.2024.06.002) señalan en su resumen que bloqueadores inhalados '
                      'de ENaC previos (VX-371, BI 1265162, AZD5634, QBW276) no mostraron beneficio '
                      'clínico en personas con fibrosis quística pese a actuar en ovejas.',
 'disc_body_es': 'Button et al. (2012, Science, DOI 10.1126/science.1223012) propusieron el modelo '
                 'de gel sobre cepillo. Danahay et al. (2025, J. Cyst. Fibros., DOI '
                 '10.1016/j.jcf.2024.06.002) reportan que bloqueadores inhalados de ENaC previos '
                 'fallaron en clínica, mientras ETD001 mostró ≥ 16 h de acción en un modelo en '
                 'ovejas con tolerabilidad en fase 1. El ensayo de fase 2 NCT06478706 (57 '
                 'participantes, completado el 2025-11-14) no tiene resultados publicados al '
                 '2026-12-26; ClinicalTrials.gov no evalúa seguridad ni eficacia; figurar en el '
                 'registro no implica respaldo gubernamental.',
 'steps_es': [
     'Etapa 1 (Balance de flujo): J_net = 2.00 g_Cl − 1.50 g_Na μEq/(cm²·h) (+0.50 en predeterminados; −3.75 en (0.0, 2.5)).',
     'Etapa 2 (Escala del moco): w = 2.0 exp(0.30 (0.50 − J_net)) % impulsa Π_muc = 200.0 (w / 2.0)^(9/4) Pa (200.0 Pa; 3,523.0 Pa en (0.0, 2.5)).',
     'Etapa 3 (Donnan ideal): A T = 310 K, c_s = 150 mol/m³, c_f0 = 8.40 mol/m³, Π_Donnan(7.00 μm) = 303.1 Pa.',
     'Etapa 4 (Altura de equilibrio): h_PCL queda en 7.00 μm para Π_muc ≤ 303.1 Pa y baja a 6.15 μm en (0.5, 1.0) y 2.05 μm en (0.0, 2.5).',
 ],
 'rules_es': [
     'Declara que es un modelo didáctico de física, no asesoría médica; nunca apliques sus números a una persona.',
     'Calcula la presión ideal de Donnan 1:1 a T = 310 K, c_s = 150 mol/m³, c_f0 = 8.40 mol/m³, h_0 = 7.00 μm (303.1 Pa); declara la elasticidad omitida.',
     'Verifica h_PCL con skills/physics/p04/verify_p04_donnan_brush.py (7.00 μm en (1.0,1.0); 6.15 μm en (0.5,1.0); 2.05 μm en (0.0,2.5)).',
 ],
 'walkthrough_es': [
     'Experimento 1 (Hidratado vs. hipersecretor): (1.0, 1.0) da 7.00 μm, 200.0 Pa, +0.50 μEq/(cm²·h); (2.0, 0.5) baja w a 0.88% y Π_muc a 31.3 Pa.',
     'Experimento 2 (Cruce de 303.1 Pa): En (0.5, 1.0), J_net = −0.50, w = 2.70%, Π_muc = 392.8 Pa y h_PCL entra en COMPRESIÓN PARCIAL a 6.15 μm.',
     'Experimento 3 (Desequilibrio severo): En (0.0, 2.5), J_net = −3.75, w = 7.16%, Π_muc = 3,523.0 Pa y h_PCL colapsa a 2.05 μm (bisección < 10⁻⁹ μm).',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Cepillo húmedo y esponja sedienta',
     'analogy_sub': 'Hinchamiento ideal de Donnan frente a tracción osmótica semidiluida',
     'force_a_title': 'CFTR Conductance Factor (g_Cl)',
     'force_a_sub': 'Impulso secretor que diluye los sólidos w del modelo',
     'force_b_title': 'ENaC Hyperactivity Factor (g_Na)',
     'force_b_sub': 'Impulso reabsortivo que eleva Π_muc ∝ w^(9/4)',
     'threshold_title': 'Umbral ideal de Donnan (Π_cepillo,0 = 303.1 Pa)',
     'threshold_pass': 'Meseta hidratada: h_PCL = 7.00 μm mientras Π_muc ≤ 303.1 Pa',
     'threshold_fail': 'Cepillo comprimido: h_PCL baja a 2.05 μm en (0.0, 2.5)',
 },
 'sidenote_1_es': {
     'body': 'Modelo didáctico de física, no asesoría médica ni predictor clínico; nunca apliques estos números al cuidado o genotipo de una persona.',
     'kicker': 'NOTA LATERAL P.04 · FRONTERA NO CLÍNICA',
 },
 'sidenote_2_es': {
     'body': 'Schoch, Han y Renaud (2008, DOI 10.1103/RevModPhys.80.839) revisan electrocinética de Nernst–Planck y Donnan; Pincus (1991, DOI 10.1021/ma00010a043) modela cepillos cargados. El solucionador algebraico omite elasticidad de cadena.',
     'kicker': 'NOTA LATERAL P.04-B · DONNAN Y CEPILLOS CARGADOS (DOI 10.1103/RevModPhys.80.839)',
 },
}
