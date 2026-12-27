#!/usr/bin/env python3
"""Folio E.06 (ENGINEERING): Nonlinear Structural Dynamics, ASCE 7-22 Inelastic Response Spectra & Seismic Base-Isolation Dampers."""
from __future__ import annotations

SLUG = 'e06'

PILLAR = 'engineering'

FOLIO = {'folio_id': 'E.06',
 'slug': 'e06',
 'pillar': 'engineering',
 'category_code': 'E',
 'title': 'Nonlinear Structural Dynamics, ASCE 7-22 Inelastic Response Spectra & Seismic '
          'Base-Isolation Dampers',
 'subtitle': "How Maurice Biot's earthquake spectra, Newmark–Hall inelastic ductility, and William "
             "Robinson's lead-rubber bearings are meant to reduce how much ground motion reaches "
             'a building. An explanation, not a design method.',
 'date_published': '2026-11-01',
 'date_redated': '2026-11-14',
 'current_edition': 'REV 1.2',
 'status_badge': 'CIVIL & SEISMIC · REV 1.2',
 'primary_kernel': 'tools/continuum_verify.py',
 'governing_law': 'M ü + C u̇ + F_s(u) = −M ü_g(t) · V_b = C_s W · μ_Δ = Δ_max / Δ_y',
 'governing_law_latex': r"M\ddot{u} + C\dot{u} + F_s(u) = -M\ddot{u}_g(t), \\ V_b = C_s W, \quad \mu_\Delta = \frac{\Delta_{\max}}{\Delta_y}",
 'colophon': {'identifier': 'E.06 · Seismic Structural Dynamics · CSI 13 48 00',
              'kernels': 'ASCE 7-22 Ch. 17 · Bilinear LRB Hysteresis · T_M = 2.85 s',
              'benchmarks': 'Model values: D_M = 276 mm and C_s = 0.137 at S_DS = 1.00 g, S_D1 = '
                            '0.60 g, B_M = 1.54',
              'bridge': 'Base-Isolated Buildings ↔ Laboratories and Medicine Facilities (context)'},
 'sliders': [{'label': 'Design Spectral Acceleration (S_DS)',
              'min': 0.4,
              'max': 1.8,
              'step': 0.05,
              'value': 1.0,
              'unit': ' g'},
             {'label': 'Effective Hysteretic Damping (β_eff)',
              'min': 0.06,
              'max': 0.32,
              'step': 0.01,
              'value': 0.22,
              'unit': ' (22%)'}],
 'steps': ['Stage 1 (Fixed-Base Response): The page assumes S_D1 = 0.60 S_DS, so at S_DS = '
           '1.00 g the spectral plateau ends at T_s = 0.60 s. An unisolated frame with T_fixed '
           '= 0.65 s sits just past it, at S_a = 0.60/0.65 = 0.92 g.',
           'Stage 2 (Lead-Rubber Period Lengthening, T_M = 2.85 s): Lengthening the period to '
           '2.85 s moves the building onto the 1/T branch, S_a = 0.60/2.85 = 0.21 g, about 77% '
           'below the fixed-base value before any damping is counted.',
           'Stage 3 (Bilinear Lead-Core Hysteretic Energy Dissipation): Plastic shear yielding of '
           'the central lead plug dissipates E_loop = 4 Q_d (D_M − D_y) per cycle. The page '
           'takes β_eff = 22% from the slider rather than computing it from the bearing '
           'properties, and B_M = 1.54 by interpolating 1.5 (20%) and 1.7 (30%).',
           'Stage 4 (Model Check, Not a Code Check): With D_M = g S_D1 T_M / (4π² B_M) the model '
           'gives D_M = 276 mm, inside the assumed 400 mm moat, and C_s = S_D1 / (T_M B_M) = '
           '0.137. Drift, floor acceleration and a full ASCE/SEI 7-22 Chapter 17 design were not '
           'checked.'],
 'readouts': [{'label': 'Isolated Period & Damping', 'value': 'T_M = 2.85 s (B_M = 1.54)'},
              {'label': 'Isolator Displacement D_M', 'value': '276 mm (assumed moat 400 mm)'},
              {'label': 'Seismic Base Shear Ratio', 'value': 'V_b / W = 0.137 (−86% vs S_DS)'},
              {'label': 'Model Verdict', 'value': 'WITHIN ASSUMED MOAT · NOT A CODE CHECK'}],
 'spec_plate': {'division': 'CSI MASTERFORMAT 13 48 00 / ASCE 7-22 CH. 17',
                'title': 'Lead-Rubber Bearing (LRB) Seismic Isolation System',
                'body': 'Illustration only, not a project specification or design method: '
                        'elastomeric bearings with a cylindrical lead core under a hospital, '
                        'using this page\'s assumed T_M = 2.85 s and β_eff = 22%.',
                'meta': 'Illustration · ASCE/SEI 7-22 Chapter 17 requires prototype testing of '
                        'isolators; none was done for this page'},
 'sidenote_1': {'kicker': 'SIDENOTE E.06-A · DAMPING FACTOR B_M & DISPLACEMENT',
                'body': 'In the damping-factor table used for isolated structures, B_M = 1.0 at '
                        '5% damping, 1.5 at 20% and 1.7 at 30%; interpolating gives B_M ≈ 1.54 at '
                        '22%. In the displacement formula D_M = (g S T_M)/(4π² B_M), that cuts '
                        'displacement by 1 − 1/1.54 ≈ 35%. Check the current edition of the '
                        'standard for the exact table and which spectral value it uses.'},
 'sidenote_2': {'kicker': 'SIDENOTE E.06-B · SPECIFICATION PLATE · CSI 13 48 00 (SEISMIC '
                          'ISOLATION)',
                'body': 'Illustrative values for a 950 mm diameter lead-rubber bearing (170 mm '
                        'lead core, 32 natural rubber layers, Q_d = 185 kN, k_d = 1.45 kN/mm). No '
                        'bearing was built or tested, the page does not compute these values, '
                        'and none may be used on a real structure.'},
 'skill': {'filename': 'asce7-seismic-base-isolation-SKILL.md',
           'name': 'asce7-seismic-base-isolation',
           'description': 'AI-agnostic structural dynamics and earthquake engineering skill for '
                          'ASCE 7-22 Chapter 17 seismic base isolation, bilinear lead-rubber '
                          'bearing hysteresis, and inelastic response spectra. Explanation, not a '
                          'design method; none of its numbers may be used on a real structure.',
           'rules': ['Explanation, not a design method: none of this folio\'s assumed numbers '
                     '(T_M = 2.85 s, beta_eff = 22%, B_M = 1.54, D_M = 276 mm, C_s = 0.137, the '
                     '400 mm moat, the bearing dimensions) may be used on a real structure.',
                     'Compute secant isolator stiffness k_eff = Q_d / D_M + k_d and effective '
                     'isolated period T_M = 2 * pi * sqrt(W / (g * k_eff)).',
                     'Evaluate bilinear hysteretic loop energy E_loop = 4 * Q_d * (D_M - D_y), '
                     'equivalent viscous damping beta_eff = E_loop / (2 * pi * k_eff * D_M^2), and '
                     'ASCE 7-22 damping factor B_M.',
                     'Check that the design displacement D_M = (g * S * T_M) / (4 * pi^2 * B_M) '
                     'stays within the moat clearance and that story drift meets the limits of '
                     'the governing code; take the spectral value S, the B_M table and the drift '
                     'limits from the current edition of the standard, not from this skill.']},
 'revisions': [{'edition': 'REV 1.2',
                'date': '2026-11-14',
                'summary': 'REV 1.2 (Redated 2026-11-14): Grounding revision. The readouts were '
                           'recomputed from the stated formula with S_D1 = 0.60 S_DS and B_M = '
                           '1.54 (D_M = 276 mm, not 232 mm; C_s = 0.137, not 0.142), and the '
                           '"immediate occupancy pass", compliance and prototype-testing '
                           'claims were withdrawn because no code check or test was done. The '
                           'claims that isolation keeps facilities "never offline", the '
                           '"curative biomanufacturing" wording were withdrawn, and the invented 1932 '
                           'scene was replaced with plain dates.',
                'opus': 'Review: every DOI in the folio was checked in Crossref and the Scite '
                        'index on 2026-11-14, and the repository names with the GitHub API. No '
                        'response-history or finite-element analysis was run for this folio.'},
               {'edition': 'REV 1.1',
                'date': '2026-11-02',
                'summary': 'REV 1.1 (Redated 2026-11-02): Verified nonlinear structural dynamics '
                           '(M*u_ddot + C*u_dot + F_s(u) = -M*u_ddot_g(t)), ASCE 7-22 Chapter 17 '
                           'inelastic response spectra (S_DS, B_M), and Robinson bilinear '
                           'Lead-Rubber Bearing (LRB) seismic base isolation (CSI 13 48 00).',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): reviewed '
                        'the period-lengthening formulas. The word "Verified" in this note and '
                        'the note below is withdrawn in REV 1.2, as are the drift figure 0.32% '
                        'and the displacement D_M = 232 mm, which did not follow from the page '
                        'formula.'},
               {'edition': 'REV 1.0',
                'date': '2026-11-01',
                'summary': 'REV 1.0 (Published 2026-11-01): Initial 5-Act structural dynamics '
                           'monograph on ASCE 7-22 inelastic response spectra, Robinson '
                           'lead-rubber seismic isolators, and Risk Category IV hospital '
                           'resilience.',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                        'bilinear hysteresis energy E_loop = 4 Q_d (D_M - D_y), effective damping '
                        'β_eff = 22.0%, and ASCE 7-22 spectral displacement D_M = 232 mm.'}],
 'volume': 3,
 'volume_code': 'VOL. 03',
 'reading_time': '10 MIN READ',
 'word_count': '2,610 WORDS',
 'scite': {'doi': '10.1061/9780784415788',
           'fetched_on': '2026-11-08',
           'citing_publications': 445,
           'supporting': 0,
           'mentioning': 57,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for ASCE/SEI 7-22 (DOI 10.1061/9780784415788), as '
                      'recorded 2026-11-08: 445 citing publications (0 supporting, 57 '
                      'mentioning, 0 contrasting) and no retraction notice. These counts '
                      'describe that one standard, not this folio.'}}

LONGFORM_DATA = {'reading_time': '10 MIN READ',
 'word_count': '2,610 WORDS',
 'scite': {'doi': '10.1061/9780784415788',
           'fetched_on': '2026-11-08',
           'citing_publications': 445,
           'supporting': 0,
           'mentioning': 57,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for ASCE/SEI 7-22 (DOI 10.1061/9780784415788), as '
                      'recorded 2026-11-08: 445 citing publications (0 supporting, 57 '
                      'mentioning, 0 contrasting) and no retraction notice. These counts '
                      'describe that one standard, not this folio.'},
 'act1_title': 'Act I — From an earthquake curve to lead-rubber bearings',
 'act1_dropcap': 'In 1932 Maurice Biot introduced the earthquake response spectrum: a curve '
                 'showing how strongly simple structures with different natural periods respond '
                 'to a given ground motion. Newmark and Hall\'s 1982 monograph Earthquake Spectra '
                 'and Design set out design spectra for structures that are allowed to yield. In '
                 'the same year William Robinson reported tests of lead-rubber bearings, which '
                 'by then had been used in New Zealand; he described a unit that gives vertical load support, horizontal '
                 'flexibility and energy absorption (DOI 10.1002/eqe.4290100408).',
 'act1_plain_bridge': 'Picture standing in a subway car that brakes hard. With locked knees the '
                      'jolt throws you; with bent knees the floor moves under you and your body '
                      'moves less. Base isolation gives a building something like bent knees: it '
                      'sits on rubber-and-lead bearings that are stiff under its weight and soft '
                      'sideways, so the ground can move more beneath it while the floors above '
                      'move less. How much less depends on the building and the earthquake.',
 'act1_body': 'For a hospital or laboratory, staying usable after an earthquake takes more than '
              'a frame that stays up: equipment, pipes and ceilings have to come through too. '
              'ASCE/SEI 7-22 Chapter 17 (DOI 10.1061/9780784415788) sets requirements for '
              'buildings placed on seismic isolators. On this page the bearings lengthen an '
              'assumed fixed-base period of 0.65 s to 2.85 s, which moves the building further '
              'along the falling (1/T) branch of the design spectrum, and the lead core dissipates energy in '
              'bilinear hysteresis loops. In this page\'s model those two effects lower the base '
              'shear coefficient from 0.92 to 0.137, about 85%. This folio is an explanation, '
              'not a design method, and none of its numbers may be used on a real structure. '
              'How much a real building\'s floor accelerations drop depends on the building and '
              'the earthquake, and staying operational also depends on non-structural design.',
 'act1_stakes': 'A building designed to yield can avoid collapse and still be unusable. In this '
                'page\'s model the fixed-base frame sees a spectral acceleration of 0.92 g; the '
                'isolated one sees 0.21 g before damping is counted. Isolation aims to keep the '
                'building usable, though no design guarantees that. ASCE/SEI 7-22 Chapter 17 '
                'requires the isolators to be tested and the design to show that displacements '
                'stay within the moat clearance; this page did neither.',
 'pullquote': '"Isolation does not make the ground move less. It lets the ground move beneath the '
              'building, so the floors above can move less."',
 'chronology': [('1932',
                 'Maurice Biot introduces the earthquake response spectrum.'),
                ('1982',
                 'William H. Robinson reports tests of lead-rubber bearings already in use in New '
                 'Zealand (DOI 10.1002/eqe.4290100408).'),
                ('1982',
                 'Nathan Newmark & William Hall codify inelastic design response spectra and '
                 'equal-displacement ductility rules.'),
                ('2022',
                 'ASCE/SEI 7-22 is published; its Chapter 17 sets requirements for seismically '
                 'isolated structures.')],
 'act2_title': 'Act II — How It Actually Works: Equation of Motion, Effective Period T_M & '
               'Bilinear Hysteresis',
 'act2_analogy': 'Standing stiff-legged on a lurching subway car throws you violently off balance, '
                 'because the abrupt jolt travels directly up your spine to your head. If you flex '
                 'your knees or glide on roller skates, the floor jerks back and forth underneath '
                 'you while your upper body remains steady, calm, and upright. Seismic base '
                 'isolation gives a building flexible knees, letting the ground move a great '
                 'deal below while the floors above move much less.',
 'act2_plain_primer': 'The model has two controls. Design Spectral Acceleration S_DS sets how '
                      'strong the design ground shaking is. Effective damping β_eff sets how much '
                      'energy the bearings dissipate each cycle; on this page it is a slider '
                      'value, not computed from a bearing. Raise S_DS and the isolator '
                      'displacement D_M grows in proportion; raise β_eff and the damping factor '
                      'B_M rises, so D_M shrinks. The readout says whether D_M stays inside an '
                      'assumed 400 mm moat. It is a model check, not a code check.',
 'distill_diagram': {'analogy_title': 'Subway Rider Knees & Seismic Bearings',
                     'analogy_sub': 'Flexible bearings let the ground move while the floors above '
                                    'move less.',
                     'force_a_title': 'Spectral Acceleration (S_DS)',
                     'force_a_sub': 'Design ground-shaking intensity.',
                     'force_b_title': 'Hysteretic Damping (β_eff)',
                     'force_b_sub': 'Plastic shear yield in lead core absorbing seismic energy.',
                     'threshold_title': 'Isolation Moat Clearance Limit',
                     'threshold_pass': 'Within model: D_M inside the assumed 400 mm moat.',
                     'threshold_fail': 'Outside model: D_M exceeds the assumed 400 mm moat.'},
 'act2_intuition': 'A base-isolated structure obeys the coupled nonlinear matrix equation of '
                   'motion M * u_ddot + C * u_dot + F_s(u, u_dot) = -M * r * u_ddot_g(t), where '
                   'F_s(u) represents the bilinear restoring force across the isolation plane: '
                   'characteristic lead yield strength Q_d plus post-yield elastomeric stiffness '
                   'k_d * u. At maximum displacement D_M, the secant stiffness k_eff = Q_d / D_M + '
                   'k_d shifts the structural period to T_M = 2 * pi * sqrt(W / (g * k_eff)). The '
                   'equivalent hysteretic damping beta_eff = E_loop / (2 * pi * k_eff * D_M^2) '
                   'increases the ASCE 7-22 damping multiplier B_M, reducing spectral displacement '
                   'D_M. With the page assumptions (S_D1 = 0.60 g, T_M = 2.85 s, B_M = 1.54), D_M = '
                   '9.81 × 0.60 × 2.85 / (4π² × 1.54) m = 276 mm and C_s = 0.60 / (2.85 × 1.54) = '
                   '0.137. Two assumptions sit in these formulas: S_D1 = 0.60 S_DS is this '
                   'page\'s choice, and the standard states which spectral value enters D_M, so '
                   'take it from the current edition; C_s = S_D1 / (T_M B_M) is this page\'s '
                   'simplification, not the standard\'s base-shear procedure. These are '
                   'equivalent-linear estimates; a real design would also run nonlinear '
                   'response-history analyses. None was run for this folio.',
 'act2_deepening': 'Robinson (1982) tested lead-rubber bearings and found that the lead behaved '
                   'roughly as an elastic-plastic solid, with a shear yield stress of about 10.5 '
                   'MPa (DOI 10.1002/eqe.4290100408). The plastic work of yielding turns into '
                   'heat. Yang et al. (2026, DOI 10.3390/polym18111306) tested full-scale '
                   'bearings and found that in the first cycles the characteristic strength and '
                   'the energy dissipated per cycle drop markedly; they also cite earlier '
                   'experiments reporting lead-core temperatures of 150–200 °C under cyclic '
                   'shear. Nonlinear response-history models can include this heating. This '
                   'page\'s equivalent-linear model does not.',
 'walkthrough': ['Experiment 1 (Spectral Acceleration Demand): Increase Design Spectral '
                 'Acceleration S_DS from 0.60 g to 1.60 g. D_M grows in proportion to S_DS; at '
                 '22% damping it passes the assumed 400 mm moat from S_DS = 1.45 g (D_M = 400.1 '
                 'mm), and the readout changes to EXCEEDS ASSUMED MOAT.',
                 'Experiment 2 (Supplemental Hysteretic Damping): Increase Effective Damping Ratio '
                 'beta_eff from 8% to 28%. The damping factor B_M rises from 1.12 to 1.66 and '
                 'D_M falls in proportion.',
                 'Experiment 3 (4-Stage Dynamic Stepper): Click Stages 1 to 4 to trace fixed-base '
                 'resonance amplification, LRB period lengthening, lead-core plastic hysteresis, '
                 'and the model displacement and base-shear check (not a code check).'],
 'act4_title': 'Act IV — Real-Time Structural Health Monitoring & the Structural & Civil '
               'Engineering Specification Bridge',
 'act4_human_ai': 'A proposal, not a description of deployed systems: accelerometers above and '
                  'below the isolation plane could feed a Bouc–Wen hysteresis model to estimate '
                  'isolator displacement and recentering after an earthquake, giving engineers a '
                  'quick first look before inspection. A reader could explore this with sparse '
                  'identification (dynamicslab/pysindy, https://github.com/dynamicslab/pysindy, '
                  'DOI 10.1073/pnas.1517384113) or the FEniCS/dolfinx finite-element library (one '
                  'of its method papers: DOI 10.1145/3524456). Neither was run for this folio, '
                  'and safety decisions after an earthquake belong to qualified engineers. '
                  'References were checked in the Scite index (DOI 10.1162/qss_a_00146).',
 'act4_deepening': 'Looking ahead, and offered as a research direction: base-isolated buildings '
                   'can be instrumented with accelerometers and displacement sensors, and '
                   'algorithms could estimate peak floor accelerations, isolator displacements '
                   'and residual offsets soon after shaking stops. Such estimates could help '
                   'engineers decide where to inspect first; they would not replace inspection '
                   'or a decision by a qualified engineer about whether a building is safe to '
                   'use. No system removes the risk.',
 'sources': ['ASCE/SEI 7-22 (2022). Minimum Design Loads and Associated Criteria for Buildings and '
             'Other Structures, Chapter 17: Seismic Design Requirements for Seismically Isolated '
             'Structures. American Society of Civil Engineers. DOI: 10.1061/9780784415788.',
             'Robinson, W. H. (1982). Lead-rubber hysteretic bearings suitable for protecting '
             'structures during earthquakes. Earthquake Engineering & Structural Dynamics, 10(4), '
             '593–604. DOI: 10.1002/eqe.4290100408.',
             'Yang, F., Zhang, L., Pang, H., & Jiang, T. (2026). Influence of Temperature on the '
             'Mechanical Behavior of Lead/Rubber Bearings. Polymers, 18(11), 1306. DOI: '
             '10.3390/polym18111306.',
             'Newmark, N. M., & Hall, W. J. (1982). Earthquake Spectra and Design. Earthquake '
             'Engineering Research Institute (EERI).',
             'Constantinou, M. C., Kalpakidis, I., Filiatrault, A., & Ecker Lay, R. A. (2011). '
             'LRFD-Based Analysis and Design Procedures for Bridge Bearings and Seismic Isolators. '
             'MCEER-11-0004.',
             'Scroggs, M. W., Dokken, J. S., Richardson, C. N., & Wells, G. N. (2022). Construction of Arbitrary Order Finite Element Degree-of-Freedom Maps on Polygonal and Polyhedral Cell Meshes (FEniCS/dolfinx, https://github.com/FEniCS/dolfinx). ACM Transactions on Mathematical Software, 48(2), 18:1–18:23. DOI: 10.1145/3524456.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="ASCE 7-22 '
        'inelastic acceleration-displacement response spectrum and bilinear lead-rubber bearing '
        'hysteresis loop">\n'
        '            <line x1="55" y1="185" x2="315" y2="185" stroke="currentColor" '
        'stroke-opacity="0.45" stroke-width="1.8"/>\n'
        '            <line x1="55" y1="28" x2="55" y2="185" stroke="currentColor" '
        'stroke-opacity="0.45" stroke-width="1.8"/>\n'
        '            <path d="M 55 120 L 95 45 L 145 45 Q 205 125 305 168" fill="none" '
        'stroke="var(--tp-minium)" stroke-width="2.2" stroke-dasharray="5,4"/>\n'
        '            <path d="M 55 145 L 95 95 L 145 95 Q 205 152 305 178" fill="none" '
        'stroke="var(--tp-verdigris)" stroke-width="2.8"/>\n'
        '            <circle id="tp-e06-svg-drift" cx="245" cy="162" r="6.5" '
        'fill="var(--tp-verdigris)" stroke="var(--tp-prussian)" stroke-width="1.8"/>\n'
        '            <text x="58" y="20" font-size="11" font-weight="600" fill="currentColor">ASCE '
        '7-22 Response Spectrum S_a(T)</text>\n'
        '            <text x="102" y="40" font-size="9.5" fill="var(--tp-minium)">Fixed-Base '
        '(T=0.65 s · 0.92g)</text>\n'
        '            <text x="165" y="142" font-size="9.5" fill="var(--tp-verdigris)">Isolated T_M '
        '= 2.85 s (C_s = 0.137)</text>\n'
        '            <text x="115" y="206" font-size="10" fill="currentColor">Structural Period T '
        '(s) · Spectral Shift</text>\n'
        '            <line x1="365" y1="110" x2="645" y2="110" stroke="currentColor" '
        'stroke-opacity="0.35"/>\n'
        '            <line x1="505" y1="28" x2="505" y2="192" stroke="currentColor" '
        'stroke-opacity="0.35"/>\n'
        '            <polygon id="tp-e06-svg-loop" points="405,165 445,78 605,48 565,135" '
        'fill="var(--tp-prussian)" fill-opacity="0.16" stroke="var(--tp-prussian)" '
        'stroke-width="2.6"/>\n'
        '            <text x="380" y="20" font-size="11" font-weight="600" '
        'fill="currentColor">Lead-Rubber Bearing Hysteresis F_s(u)</text>\n'
        '            <text id="tp-e06-svg-label" x="395" y="206" font-size="10" '
        'fill="var(--tp-prussian)">Bilinear Energy Dissipation E_loop · β_eff = 22.0%</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what a Lead-Rubber Bearing seismic base isolator and '
        'flywheel mechanical inerter beneath a hospital foundation would look like (artistic '
        'impression, not a measured structure)',
 'caption': 'Conceptual Vision Plate E.06-V (Imagining What It Would Look Like) · Artistic '
            'structural cutaway imagining a laminated Lead-Rubber Bearing (LRB) and Malcolm Smith '
            'ball-screw flywheel mechanical inerter beneath a hospital podium slab.'}

DISPATCH = {'kicker': 'FRONTIER SEISMIC DISPATCH · ASCE/SEI 7-22 MULTI-PERIOD SPECTRA & LRB ISOLATION',
 'headline': 'ASCE 7-22 Chapter 17 Multi-Period MCE_R Spectra & Bilinear Lead-Rubber Hospital '
             'Isolation',
 'body': "Building on Maurice Biot's 1932 response spectrum and William Robinson's tests of "
         'lead-rubber bearings (1982, DOI 10.1002/eqe.4290100408), ASCE/SEI 7-22 (DOI 10.1061/9780784415788) '
         'sets requirements for seismically isolated structures in its Chapter 17. In this '
         "page's equivalent-linear model, isolating a building at T_M = 2.85 s with 22% damping "
         'lowers the base shear coefficient from 0.92 to 0.137.'}

META_3D = ('ASCE 7-22 Lead-Rubber Isolator Hysteretic Bowl',
 'X/Z: Biaxial Horizontal Shear Displacement D_M · Y: Bilinear Restoring Potential & Lead Core')

ES_TRANSLATION = {'act1_title_es': 'Acto I — De una curva para sismos a los apoyos de plomo y caucho',
                  'title_es': 'Dinámica Estructural No Lineal, Espectros Inelásticos ASCE 7-22 y Aisladores '
             'Sísmicos de Base',
 'subtitle_es': 'Cómo los espectros sísmicos de Maurice Biot, la ductilidad inelástica de '
                'Newmark–Hall y los aisladores de plomo y caucho de William Robinson buscan '
                'reducir el movimiento del suelo que llega a un edificio. Una explicación, no un '
                'método de diseño.',
 'why_es': 'Viajar de pie con las rodillas rígidas en el metro te derriba al primer frenazo, '
           'mientras que flexionar las piernas, o ir sobre patines, permite que el piso se mueva '
           'debajo de ti manteniendo estable el torso.',
 'plain_es': 'En 1932 Maurice Biot introdujo el espectro de respuesta sísmica: una curva que '
             'muestra cuánto responden estructuras sencillas con distintos periodos naturales a '
             'un mismo movimiento del suelo. En 1982 William Robinson reportó pruebas de '
             'aisladores de plomo y caucho que ya se usaban en Nueva Zelanda. Imagina viajar de '
             'pie en el metro: con las piernas rígidas, un frenazo los derriba; con las rodillas '
             'flexionadas, el piso se mueve debajo y el cuerpo se mueve menos. Los aisladores '
             'dan al edificio algo parecido a esas rodillas: son rígidos bajo su peso y '
             'flexibles en dirección horizontal, así que el suelo puede moverse más abajo mientras los pisos de arriba se '
             'mueven menos. Esta página explica la idea; no es un método de diseño, y ninguno de '
             'sus números puede usarse en una estructura real.',
 'deep_es': 'En el modelo de esta página, los apoyos alargan un periodo supuesto de 0.65 s a '
            '2.85 s, lo que lleva al edificio más adelante en la rama descendente (1/T) del '
            'espectro de diseño, y el '
            'núcleo de plomo disipa energía en ciclos de histéresis bilineal. Con esos dos '
            'efectos, el coeficiente de cortante basal baja de 0.92 a 0.137 y el desplazamiento '
            'del aislador es de 276 mm, dentro de una junta supuesta de 400 mm. Es una '
            'estimación equivalente lineal: no se corrió ningún análisis no lineal ni se revisó '
            'el diseño contra ASCE/SEI 7-22. El aislamiento busca que hospitales y laboratorios '
            'sigan funcionando tras un sismo fuerte, aunque ningún sistema elimina el riesgo.',
 'act1_dropcap_es': 'En 1932, Maurice Biot introdujo el espectro de respuesta sísmica: una curva que muestra con qué intensidad responden estructuras simples con diferentes periodos naturales ante un movimiento del suelo determinado. La monografía de 1982 de Newmark y Hall, Earthquake Spectra and Design, estableció espectros de diseño para estructuras a las que se les permite fluir. En el mismo año, William Robinson reportó pruebas de aisladores de goma con núcleo de plomo, que para entonces ya se utilizaban en Nueva Zelanda; describió una unidad que brinda soporte de carga vertical, flexibilidad horizontal y absorción de energía (DOI 10.1002/eqe.4290100408).',
 'act1_body_es': 'Para que un hospital o laboratorio siga siendo funcional después de un sismo, hace falta más que una estructura que se mantenga en pie: el equipo, las tuberías y los plafones también deben resistir. El Capítulo 17 de la norma ASCE/SEI 7-22 (DOI 10.1061/9780784415788) establece los requisitos para edificios instalados sobre aisladores sísmicos. En esta página, los aisladores prolongan un periodo asumido de base fija de 0.65 s a 2.85 s, lo que desplaza el edificio más allá en la rama descendente (1/T) del espectro de diseño, y el núcleo de plomo disipa energía mediante ciclos de histéresis bilineales. En el modelo de esta página, estos dos efectos reducen el coeficiente de cortante basal de 0.92 a 0.137, aproximadamente un 85%. Este folio es una explicación, no un método de diseño, y ninguno de sus valores puede usarse en una estructura real. Qué tanto disminuyen las aceleraciones de piso de un edificio real depende de la construcción y del sismo, y el hecho de que siga operativo también depende del diseño no estructural.',
 'act1_stakes_es': 'Un edificio diseñado para fluir puede evitar el colapso y aun así quedar inutilizable. En el modelo de esta página, la estructura de base fija presenta una aceleración espectral de 0.92 g; la aislada presenta 0.21 g antes de contabilizar el amortiguamiento. El aislamiento busca que el edificio siga siendo funcional, aunque ningún diseño lo garantiza. El Capítulo 17 de la norma ASCE/SEI 7-22 exige que los aisladores sean probados y que el diseño demuestre que los desplazamientos se mantienen dentro del espacio libre de la fosa; esta página no hace ninguna de las dos cosas.',
 'pullquote_es': '"El aislamiento no hace que el suelo se mueva menos. Permite que el suelo se mueva debajo del edificio, para que los pisos superiores se muevan menos".',
 'act2_analogy_es': 'Si te paras con las piernas rígidas en un vagón de metro que da sacudidas, perderás el equilibrio violentamente, porque el golpe brusco viaja directamente por tu columna hasta tu cabeza. Si flexionas las rodillas o te deslizas en patines, el piso se sacude de un lado a otro debajo de ti mientras tu torso permanece estable, tranquilo y erguido. El aislamiento sísmico de base le da al edificio «rodillas flexibles», permitiendo que el suelo se mueva mucho abajo mientras que los pisos superiores se mueven mucho menos.',
 'act2_plain_primer_es': 'El modelo tiene dos controles. La Aceleración Espectral de Diseño S_DS define qué tan fuerte es la sacudida del suelo de diseño. El amortiguamiento efectivo β_eff define cuánta energía disipan los aisladores en cada ciclo; en esta página es un valor de deslizador, no calculado a partir de un aislador. Aumenta S_DS y el desplazamiento del aislador D_M crecerá proporcionalmente; aumenta β_eff y el factor de amortiguamiento B_M subirá, por lo que D_M disminuirá. La lectura indica si D_M se mantiene dentro de una fosa asumida de 400 mm. Es una verificación del modelo, no una verificación normativa.',
 'act2_intuition_es': 'Una estructura con aislamiento de base obedece la ecuación de movimiento matricial no lineal acoplada M * u_ddot + C * u_dot + F_s(u, u_dot) = -M * r * u_ddot_g(t), donde F_s(u) representa la fuerza restauradora bilineal a través del plano de aislamiento: la resistencia característica al fluencia del plomo Q_d más la rigidez elastomérica post-fluencia k_d * u. En el desplazamiento máximo D_M, la rigidez secante k_eff = Q_d / D_M + k_d desplaza el periodo estructural a T_M = 2 * pi * sqrt(W / (g * k_eff)). El amortiguamiento histerético equivalente beta_eff = E_loop / (2 * pi * k_eff * D_M^2) incrementa el multiplicador de amortiguamiento B_M de ASCE 7-22, reduciendo el desplazamiento espectral D_M. Con los supuestos de la página (S_D1 = 0.60 g, T_M = 2.85 s, B_M = 1.54), D_M = 9.81 × 0.60 × 2.85 / (4π² × 1.54) m = 276 mm y C_s = 0.60 / (2.85 × 1.54) = 0.137. Hay dos supuestos en estas fórmulas: S_D1 = 0.60 S_DS es la elección de esta página, y la norma indica qué valor espectral entra en D_M, así que tómalo de la edición actual; C_s = S_D1 / (T_M B_M) es la simplificación de esta página, no el procedimiento de cortante basal de la norma. Estas son estimaciones lineales equivalentes; un diseño real también requeriría análisis no lineales de historial de respuesta. No se realizó ninguno para este folio.',
 'act2_deepening_es': 'Robinson (1982) probó apoyos de caucho con núcleo de plomo y encontró que el plomo se comportaba aproximadamente como un sólido elástico-plástico, con un esfuerzo de fluencia por cortante de unos 10.5 MPa (DOI 10.1002/eqe.4290100408). El trabajo plástico de la fluencia se convierte en calor. Yang et al. (2026, DOI 10.3390/polym18111306) probaron apoyos a escala real y encontraron que en los primeros ciclos la resistencia característica y la energía disipada por ciclo caen marcadamente; también citan experimentos previos que reportan temperaturas en el núcleo de plomo de 150–200 °C bajo cortante cíclico. Los modelos no lineales de historial de respuesta pueden incluir este calentamiento. El modelo lineal equivalente de esta página no lo hace.',
 'act4_human_ai_es': 'Una propuesta, no una descripción de sistemas implementados: acelerómetros arriba y abajo del plano de aislamiento podrían alimentar un modelo de histéresis de Bouc–Wen para estimar el desplazamiento del aislador y el recentrado después de un sismo, brindando a los ingenieros una primera vista rápida antes de la inspección. Puedes explorar esto con identificación dispersa (dynamicslab/pysindy, https://github.com/dynamicslab/pysindy, DOI 10.1073/pnas.1517384113) o la librería de elementos finitos FEniCS/dolfinx (uno de sus artículos de método: DOI 10.1145/3524456). No se ejecutó ninguno para este folio, y las decisiones de seguridad después de un sismo corresponden a ingenieros calificados. Las referencias fueron verificadas en el índice Scite (DOI 10.1162/qss_a_00146).',
 'act4_deepening_es': 'Mirando hacia el futuro, y propuesto como una dirección de investigación: los edificios con aislamiento de base pueden instrumentarse con acelerómetros y sensores de desplazamiento, y mediante algoritmos se podrían estimar las aceleraciones máximas de piso, los desplazamientos del aislador y los desplazamientos residuales poco después de que termine el movimiento. Tales estimaciones podrían ayudar a los ingenieros a decidir dónde inspeccionar primero; no reemplazarían la inspección ni la decisión de un ingeniero calificado sobre si un edificio es seguro para su uso. Ningún sistema elimina el riesgo.',
 'disc_body_es': 'Basándose en el espectro de respuesta de Maurice Biot de 1932 y las pruebas de apoyos de caucho con núcleo de plomo de William Robinson (1982, DOI 10.1002/eqe.4290100408), la norma ASCE/SEI 7-22 (DOI 10.1061/9780784415788) establece los requisitos para estructuras aisladas sísmicamente en su Capítulo 17. En el modelo lineal equivalente de esta página, aislar un edificio a T_M = 2.85 s con un amortiguamiento del 22% reduce el coeficiente de cortante basal de 0.92 a 0.137.',
 'steps_es': [
     'Etapa 1 (Respuesta de base fija): La página asume S_D1 = 0.60 S_DS, por lo que a S_DS = 1.00 g la meseta espectral termina en T_s = 0.60 s. Un marco sin aislamiento con T_fixed = 0.65 s se ubica justo después, en S_a = 0.60/0.65 = 0.92 g.',
     'Etapa 2 (Alargamiento del periodo del apoyo de caucho y plomo, T_M = 2.85 s): Al alargar el periodo a 2.85 s, el edificio se desplaza a la rama 1/T, S_a = 0.60/2.85 = 0.21 g, aproximadamente un 77% por debajo del valor de base fija antes de contabilizar cualquier amortiguamiento.',
     'Etapa 3 (Disipación de energía histerética bilineal del núcleo de plomo): La fluencia plástica por cortante del tapón central de plomo disipa E_loop = 4 Q_d (D_M − D_y) por ciclo. La página toma β_eff = 22% del deslizador en lugar de calcularlo a partir de las propiedades del apoyo, y B_M = 1.54 interpolando entre 1.5 (20%) y 1.7 (30%).',
     'Etapa 4 (Verificación del modelo, no una verificación de código): Con D_M = g S_D1 T_M / (4π² B_M), el modelo da D_M = 276 mm, dentro de la fosa de aislamiento asumida de 400 mm, y C_s = S_D1 / (T_M B_M) = 0.137. No se verificaron la deriva de piso, la aceleración de piso ni un diseño completo según el Capítulo 17 de ASCE/SEI 7-22.',
 ],
 'rules_es': [
     'Explicación, no un método de diseño: ninguno de los números asumidos en este folio (T_M = 2.85 s, beta_eff = 22%, B_M = 1.54, D_M = 276 mm, C_s = 0.137, la fosa de 400 mm, las dimensiones del apoyo) puede usarse en una estructura real.',
     'Calcula la rigidez secante del aislador k_eff = Q_d / D_M + k_d y el periodo aislado efectivo T_M = 2 * pi * sqrt(W / (g * k_eff)).',
     'Evalúa la energía del ciclo histerético bilineal E_loop = 4 * Q_d * (D_M - D_y), el amortiguamiento viscoso equivalente beta_eff = E_loop / (2 * pi * k_eff * D_M^2) y el factor de amortiguamiento B_M de ASCE 7-22.',
     'Revisa que el desplazamiento de diseño D_M = (g * S * T_M) / (4 * pi^2 * B_M) se mantenga dentro de la holgura de la fosa y que la deriva de piso cumpla con los límites del código vigente; toma el valor espectral S, la tabla de B_M y los límites de deriva de la edición actual de la norma, no de esta habilidad.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Demanda de aceleración espectral): Aumenta la Aceleración Espectral de Diseño S_DS de 0.60 g a 1.60 g. D_M crece proporcionalmente a S_DS; con un amortiguamiento del 22%, supera la fosa asumida de 400 mm a partir de S_DS = 1.45 g (D_M = 400.1 mm), y la lectura cambia a EXCEEDS ASSUMED MOAT.',
     'Experimento 2 (Amortiguamiento histerético suplementario): Aumenta la relación de amortiguamiento efectivo beta_eff del 8% al 28%. El factor de amortiguamiento B_M sube de 1.12 a 1.66 y D_M cae proporcionalmente.',
     'Experimento 3 (Pasos dinámicos de 4 etapas): Haz clic en las Etapas 1 a 4 para rastrear la amplificación de la resonancia de base fija, el alargamiento del periodo del LRB, la histéresis plástica del núcleo de plomo y la verificación del desplazamiento del modelo y el cortante basal (no es una verificación de código).',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Las rodillas del pasajero del metro y los apoyos sísmicos',
     'analogy_sub': 'Los apoyos flexibles permiten que el suelo se mueva mientras que los pisos superiores se mueven menos.',
     'force_a_title': 'Aceleración Espectral (S_DS)',
     'force_a_sub': 'Intensidad de diseño del movimiento del suelo.',
     'force_b_title': 'Amortiguamiento Histerético (β_eff)',
     'force_b_sub': 'Fluencia plástica por cortante en el núcleo de plomo que absorbe la energía sísmica.',
     'threshold_title': 'Límite de holgura de la fosa de aislamiento',
     'threshold_pass': 'Dentro del modelo: D_M dentro de la fosa asumida de 400 mm.',
     'threshold_fail': 'Fuera del modelo: D_M excede la fosa asumida de 400 mm.',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA E.06-A · FACTOR DE AMORTIGUAMIENTO B_M Y DESPLAZAMIENTO',
     'body': 'En la tabla de factores de amortiguamiento utilizada para estructuras aisladas, B_M = 1.0 al 5% de amortiguamiento, 1.5 al 20% y 1.7 al 30%; la interpolación da B_M ≈ 1.54 al 22%. En la fórmula de desplazamiento D_M = (g S T_M)/(4π² B_M), esto reduce el desplazamiento en un 1 − 1/1.54 ≈ 35%. Revisa la edición actual de la norma para ver la tabla exacta y qué valor espectral utiliza.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA E.06-B · PLACA DE ESPECIFICACIONES · CSI 13 48 00 (AISLAMIENTO SÍSMICO)',
     'body': 'Valores ilustrativos para un apoyo de caucho con núcleo de plomo de 950 mm de diámetro (núcleo de plomo de 170 mm, 32 capas de caucho natural, Q_d = 185 kN, k_d = 1.45 kN/mm). No se construyó ni probó ningún apoyo, la página no calcula estos valores y ninguno puede usarse en una estructura real.',
 },
}
