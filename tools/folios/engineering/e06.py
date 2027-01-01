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
 'primary_kernel': 'skills/engineering/e06/verify_e06_seismic_isolation.py',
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
 'steps': ['Stage 1 (Fixed-Base Response): Assuming S_D1 = 0.60 S_DS at S_DS = 1.00 g, the '
           'plateau ends at T_s = 0.60 s; a fixed-base frame at T_fixed = 0.65 s sits at '
           'S_a = 0.60/0.65 = 0.92 g.',
           'Stage 2 (Period Lengthening, T_M = 2.85 s): Shifting to 2.85 s on the 1/T branch cuts '
           'S_a to 0.60/2.85 = 0.21 g, about 77% below the fixed-base value before damping.',
           'Stage 3 (Bilinear Hysteretic Damping): Lead-core yielding dissipates '
           'E_loop = 4 Q_d (D_M − D_y) per cycle. Here β_eff = 22% comes from the slider, giving '
           'B_M = 1.54 by interpolating 1.5 (20%) and 1.7 (30%).',
           'Stage 4 (Model Check, Not a Code Check): D_M = g S_D1 T_M / (4π² B_M) = 276 mm '
           '(inside the assumed 400 mm moat) and C_s = S_D1 / (T_M B_M) = 0.137. Drift, floor '
           'acceleration, and ASCE/SEI 7-22 Chapter 17 design were not checked.'],
 'readouts': [{'label': 'Isolated Period & Damping', 'value': 'T_M = 2.85 s (B_M = 1.54)'},
              {'label': 'Isolator Displacement D_M', 'value': '276 mm (assumed moat 400 mm)'},
              {'label': 'Seismic Base Shear Ratio', 'value': 'V_b / W = 0.137 (−86% vs S_DS)'},
              {'label': 'Model Verdict', 'value': 'WITHIN ASSUMED MOAT · NOT A CODE CHECK'}],
 'spec_plate': {'division': 'CSI MASTERFORMAT 13 48 00 / ASCE 7-22 CH. 17',
                'title': 'Lead-Rubber Bearing (LRB) Seismic Isolation System',
                'body': 'Illustration only, not a project specification or design method: '
                        'elastomeric bearings with a cylindrical lead core under a hospital, '
                        'using assumed T_M = 2.85 s and β_eff = 22%.',
                'meta': 'Illustration · ASCE/SEI 7-22 Chapter 17 requires prototype testing; '
                        'none was done for this page'},
 'sidenote_1': {'kicker': 'SIDENOTE E.06-A · DAMPING FACTOR B_M & DISPLACEMENT',
                'body': 'In the damping table, B_M = 1.0 at 5%, 1.5 at 20%, and 1.7 at 30%; '
                        'interpolation gives B_M ≈ 1.54 at 22%, cutting D_M = (g S T_M)/(4π² B_M) '
                        'by 1 − 1/1.54 ≈ 35%. Take the exact table and spectral input from the '
                        'current standard.'},
 'sidenote_2': {'kicker': 'SIDENOTE E.06-B · SPECIFICATION PLATE · CSI 13 48 00 (SEISMIC '
                          'ISOLATION)',
                'body': 'Illustrative 950 mm lead-rubber bearing (170 mm lead core, 32 rubber '
                        'layers, Q_d = 185 kN, k_d = 1.45 kN/mm). No bearing was built or tested, '
                        'the sliders do not compute these values, and none may be used on a real '
                        'structure.'},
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
                     'Check that D_M = (g * S * T_M) / (4 * pi^2 * B_M) stays within the moat '
                     'clearance and that story drift meets governing code limits; take S, B_M, '
                     'and drift limits from the current standard, not from this skill.']},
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

LONGFORM_DATA = {'reading_time': '9 MIN READ',
 'word_count': '2,420 WORDS',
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
 'act1_dropcap': 'In 1932 Maurice Biot drew a single curve that changed earthquake engineering: '
                 'the earthquake response spectrum, a plot showing how strongly simple structures '
                 'with different natural sway periods react to the same shaking ground. Fifty '
                 'years later, a hospital still faced a stubborn trap. A frame built stiff enough '
                 'to survive collapse could still slam instruments, pipes, and ceilings hard '
                 'enough to shut the building down. Newmark and Hall\'s 1982 monograph Earthquake '
                 'Spectra and Design set out design spectra for structures allowed to yield under '
                 'strong shaking. That same year, William Robinson reported tests of laminated '
                 'lead-rubber bearings already used beneath structures in New Zealand. His unit '
                 'combined vertical load support, horizontal flexibility, and plastic energy '
                 'absorption inside one pad. Together, those three ideas asked whether engineers '
                 'could let the ground move instead of fighting every jolt.',
 'act1_plain_bridge': 'An earthquake does not push a building steadily like wind. '
                      'It jerks the soil back and forth several times a second. A stiff building '
                      'tries to follow every sudden reversal, so its upper floors whip hard even '
                      'when its columns stay standing. Base isolation changes that match. '
                      'Engineers place thick pads of alternating rubber and steel, each holding a '
                      'soft lead plug at its center, beneath the lowest slab. Those pads hold the '
                      'building\'s weight without sagging, yet stretch easily sideways. Instead of '
                      'snapping along with rapid ground jerks, the whole structure drifts in one '
                      'slow, gentle swing while the lead plug warms and absorbs motion. The '
                      'building still needs a wide open gap around its base so it does not strike '
                      'the surrounding soil wall. How much the floors calm down depends on the '
                      'structure and the quake, and this page is an explanation, not a design '
                      'method.',
 'act1_body': 'ASCE/SEI 7-22 Chapter 17 (DOI 10.1061/9780784415788) sets requirements for '
              'seismically isolated buildings. Here the bearings lengthen an assumed fixed-base '
              'period of 0.65 s to 2.85 s on the falling (1/T) spectral branch while the lead '
              'core dissipates energy in bilinear hysteresis loops. Together those effects lower '
              'the modeled base shear coefficient from 0.92 to 0.137, about 85%. This folio is an '
              'explanation, not a design method, and none of its numbers may be used on a real '
              'structure. Real floor accelerations and continued operation depend on the building, '
              'the earthquake, and non-structural systems.',
 'act1_stakes': 'Yielding can prevent collapse and still leave a hospital unusable. In this model '
                'the fixed-base frame sees 0.92 g spectral acceleration, versus 0.21 g isolated '
                'before damping. ASCE/SEI 7-22 Chapter 17 requires isolator testing and a check '
                'that displacements stay inside the moat clearance; this page did neither.',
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
 'act2_analogy': 'Standing stiff-legged on a braking subway car throws you off balance because '
                 'the jolt travels straight up your spine. Flex your knees, and the floor lurches '
                 'beneath you while your upper body stays calmer. Seismic base isolation gives a '
                 'building flexible knees so the ground shifts below while upper floors move less. '
                 'Where the analogy stops: your muscles adjust on every jolt, whereas a '
                 'rubber-and-lead bearing has fixed stiffness, heats up under repeated cycles, and '
                 'hits a hard stop if ground motion exceeds the surrounding moat.',
 'act2_plain_primer': 'Two controls steer this model. Design Spectral Acceleration sets how '
                      'strongly the ground shakes. Effective Hysteretic Damping sets how much '
                      'energy the bearings dissipate each cycle; here it is a slider input, not '
                      'computed from a bearing. Raise shaking and isolator displacement grows in '
                      'proportion; raise damping and the damping factor rises, so displacement '
                      'shrinks. The readout checks displacement against an assumed 400 mm moat. '
                      'It is a model check, not a code check.',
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
 'act2_intuition': 'An isolated building follows M * u_ddot + C * u_dot + F_s(u, u_dot) = '
                   '-M * r * u_ddot_g(t), where bilinear restoring force F_s(u) combines lead '
                   'yield strength Q_d and post-yield rubber stiffness k_d * u. At peak '
                   'displacement D_M, secant stiffness k_eff = Q_d / D_M + k_d sets isolated '
                   'period T_M = 2 * pi * sqrt(W / (g * k_eff)), and loop damping '
                   'beta_eff = E_loop / (2 * pi * k_eff * D_M^2) raises factor B_M. Under the '
                   'stated assumptions (S_D1 = 0.60 S_DS = 0.60 g, T_M = 2.85 s, B_M = 1.54), '
                   'equivalent-linear estimates give D_M = 9.81 × 0.60 × 2.85 / (4π² × 1.54) m = '
                   '276 mm and C_s = 0.60 / (2.85 × 1.54) = 0.137. Both S_D1 = 0.60 S_DS and '
                   'C_s = S_D1 / (T_M B_M) are simplifications of this page, not the standard\'s '
                   'design procedure; real projects run nonlinear response-history analyses, '
                   'and none was run here.',
 'act2_deepening': 'Robinson (1982, DOI 10.1002/eqe.4290100408) found that lead plugs yield in '
                   'shear at about 10.5 MPa, converting cyclic work into heat. Yang et al. (2026, '
                   'DOI 10.3390/polym18111306) tested full-scale bearings and measured sharp early '
                   'drops in strength and loop energy, citing lead-core temperatures of 150–200 °C. '
                   'Nonlinear response-history models could track that heating; this '
                   'equivalent-linear estimate does not.',
 'walkthrough': ['Experiment 1 (Spectral Demand): Sweep S_DS from 0.60 g to 1.60 g. D_M scales '
                 'with S_DS; at 22% damping it crosses the assumed 400 mm moat at S_DS = 1.45 g '
                 '(D_M = 400.1 mm), switching the readout to EXCEEDS ASSUMED MOAT.',
                 'Experiment 2 (Hysteretic Damping): Sweep beta_eff from 8% to 28%. Factor B_M '
                 'rises from 1.12 to 1.66, trimming D_M in proportion.',
                 'Experiment 3 (4-Stage Stepper): Step through Stages 1 to 4 to compare fixed-base '
                 'response, period lengthening, lead hysteresis, and the non-code moat check.'],
 'act4_title': 'Act IV — Real-Time Structural Health Monitoring & the Structural & Civil '
               'Engineering Specification Bridge',
 'act4_human_ai': 'Proposal, not a deployed system: accelerometers across the isolation plane '
                  'could feed a Bouc–Wen model to estimate post-quake displacement before '
                  'inspection. Readers could explore sparse identification (dynamicslab/pysindy, '
                  'https://github.com/dynamicslab/pysindy, DOI 10.1073/pnas.1517384113) or '
                  'FEniCS/dolfinx (DOI 10.1145/3524456); neither was run here, and post-quake '
                  'safety decisions belong to qualified engineers. Citations were checked via '
                  'Scite (DOI 10.1162/qss_a_00146).',
 'act4_deepening': 'As a research direction, accelerometers and displacement sensors could '
                   'estimate peak floor accelerations, bearing shifts, and residual offsets right '
                   'after shaking. Those estimates could help prioritize inspections, though they '
                   'may not replace physical inspection or a qualified engineer\'s clearance. No '
                   'system removes seismic risk.',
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
 'body': "Building on Biot's 1932 response spectrum and Robinson's lead-rubber bearing tests "
         '(1982, DOI 10.1002/eqe.4290100408), ASCE/SEI 7-22 Chapter 17 '
         '(DOI 10.1061/9780784415788) sets rules for isolated buildings. In this page\'s '
         'equivalent-linear model, T_M = 2.85 s with 22% damping cuts the base shear coefficient '
         'from 0.92 to 0.137.'}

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
           'mientras que flexionar las piernas deja que el piso se mueva debajo de ti con menos '
           'sacudida en el torso.',
 'plain_es': 'Un sismo no empuja un edificio de forma constante como el '
             'viento. Sacude el suelo de un lado a otro varias veces por segundo. Un edificio '
             'rígido intenta seguir cada tirón brusco, así que sus pisos altos se azotan aunque '
             'sus columnas sigan en pie. El aislamiento de base cambia ese acople. Los ingenieros '
             'colocan apoyos gruesos de caucho y acero, con un núcleo blando de plomo en el '
             'centro, debajo de la losa inferior. Esos apoyos cargan el peso del edificio sin '
             'aplastarse, pero se deforman con facilidad hacia los lados. En lugar de brincar al '
             'ritmo rápido del suelo, la estructura se mece despacio mientras el plomo absorbe '
             'energía. Aun así requiere una fosa libre alrededor para no chocar con el muro del '
             'terreno. Cuánto se calma un edificio depende de la obra y del sismo; esta página '
             'explica la idea, no es un método de diseño, y ninguno de sus números puede usarse '
             'en una estructura real.',
 'deep_es': 'En este modelo, los apoyos alargan un periodo supuesto de 0.65 s a 2.85 s en la rama '
            'descendente (1/T), y el plomo disipa energía por histéresis bilineal. El coeficiente '
            'de cortante basal baja de 0.92 a 0.137 y el desplazamiento es de 276 mm, dentro de '
            'la fosa supuesta de 400 mm. Es una estimación lineal equivalente: no se corrió '
            'análisis no lineal ni verificación normativa según ASCE/SEI 7-22.',
 'act1_dropcap_es': 'En 1932, Maurice Biot trazó una sola curva que transformó la ingeniería '
                    'sísmica: el espectro de respuesta sísmica, una gráfica que muestra con qué '
                    'fuerza reaccionan estructuras sencillas de distintos periodos naturales ante '
                    'un mismo sismo. Cincuenta años después, un hospital aún enfrentaba un dilema '
                    'difícil. Un marco lo bastante rígido para evitar el colapso todavía podía '
                    'sacudir equipos, tuberías y plafones hasta dejar el edificio fuera de '
                    'servicio. En 1982, Nathan Newmark y William Hall publicaron Earthquake '
                    'Spectra and Design, estableciendo espectros de diseño para estructuras que '
                    'fluyen ante sismos intensos. Ese mismo año, William Robinson reportó pruebas '
                    'de apoyos laminados de caucho y plomo que ya operaban en Nueva Zelanda. Su '
                    'unidad reunió soporte vertical, flexibilidad horizontal y absorción plástica '
                    'de energía en una sola pieza. Juntas, estas tres ideas preguntaron si se '
                    'podía dejar mover el suelo en vez de pelear contra cada sacudida.',
 'act1_body_es': 'El Capítulo 17 de ASCE/SEI 7-22 (DOI 10.1061/9780784415788) establece requisitos '
                 'para edificios aislados. Aquí los apoyos alargan un periodo supuesto de 0.65 s a '
                 '2.85 s en la rama (1/T) mientras el núcleo de plomo disipa energía en ciclos '
                 'bilineales. Juntos bajan el cortante basal modelado de 0.92 a 0.137 (alrededor '
                 'de 85%). Este folio es una explicación, no un método de diseño, y ninguno de sus '
                 'valores puede usarse en una estructura real. El desempeño real depende del '
                 'edificio, del sismo y de los elementos no estructurales.',
 'act1_stakes_es': 'Fluir evita el colapso, pero puede dejar inutilizable a un hospital. En este '
                   'modelo el marco de base fija recibe 0.92 g de aceleración espectral frente a '
                   '0.21 g aislado antes del amortiguamiento. ASCE/SEI 7-22 Capítulo 17 exige '
                   'ensayar los aisladores y revisar la holgura de la fosa; esta página no hace '
                   'ninguna de las dos cosas.',
 'pullquote_es': '"El aislamiento no hace que el suelo se mueva menos. Permite que el suelo se '
                 'mueva debajo del edificio, para que los pisos superiores se muevan menos".',
 'act2_analogy_es': 'Si te paras con las piernas rígidas en un vagón de metro que frena de golpe, '
                    'pierdes el equilibrio porque el tirón sube directo por tu columna. Flexiona '
                    'las rodillas y el piso se sacude abajo mientras tu torso se mantiene más '
                    'calmo. El aislamiento sísmico da al edificio rodillas flexibles para que el '
                    'suelo se desplace abajo y los pisos altos se muevan menos. Dónde termina la '
                    'analogía: tus músculos se ajustan en cada sacudida, mientras que un apoyo de '
                    'caucho y plomo tiene rigidez fija, se calienta con ciclos repetidos y topa '
                    'si el movimiento rebasa la fosa perimetral.',
 'act2_plain_primer_es': 'Dos controles mueven este modelo. La Aceleración Espectral de Diseño '
                         'fija qué tan fuerte se sacude el suelo. El Amortiguamiento Histerético '
                         'Efectivo fija cuánta energía disipan los apoyos en cada ciclo; aquí es '
                         'un deslizador directo, no un cálculo del apoyo. Sube la sacudida y el '
                         'desplazamiento crece en proporción; sube el amortiguamiento y el factor '
                         'sube, reduciendo el desplazamiento. La lectura compara ese valor con una '
                         'fosa asumida de 400 mm. Es una verificación del modelo, no normativa.',
 'act2_intuition_es': 'Un edificio aislado sigue M * u_ddot + C * u_dot + F_s(u, u_dot) = '
                      '-M * r * u_ddot_g(t), donde la fuerza bilineal F_s(u) suma la resistencia '
                      'a la fluencia del plomo Q_d y la rigidez post-fluencia k_d * u. En el '
                      'desplazamiento pico D_M, la rigidez secante k_eff = Q_d / D_M + k_d fija el '
                      'periodo T_M = 2 * pi * sqrt(W / (g * k_eff)), y el amortiguamiento '
                      'beta_eff = E_loop / (2 * pi * k_eff * D_M^2) eleva B_M. Con los supuestos '
                      'de esta página (S_D1 = 0.60 S_DS = 0.60 g, T_M = 2.85 s, B_M = 1.54), '
                      'D_M = 9.81 × 0.60 × 2.85 / (4π² × 1.54) m = 276 mm y '
                      'C_s = 0.60 / (2.85 × 1.54) = 0.137. Tanto S_D1 = 0.60 S_DS como '
                      'C_s = S_D1 / (T_M B_M) son simplificaciones propias, no el procedimiento '
                      'normativo; un diseño real exige análisis no lineales de historia de '
                      'respuesta, y aquí no se ejecutó ninguno.',
 'act2_deepening_es': 'Robinson (1982, DOI 10.1002/eqe.4290100408) halló que el plomo fluye por '
                      'cortante cerca de 10.5 MPa, convirtiendo el trabajo cíclico en calor. Yang '
                      'et al. (2026, DOI 10.3390/polym18111306) probaron apoyos a escala real y '
                      'midieron caídas rápidas de resistencia y energía disipada, citando '
                      'temperaturas de 150–200 °C en el núcleo de plomo. Los modelos no lineales '
                      'pueden incluir este calentamiento; este modelo lineal equivalente no lo '
                      'hace.',
 'act4_human_ai_es': 'Propuesta, no un sistema instalado: acelerómetros a ambos lados del plano '
                     'de aislamiento podrían alimentar un modelo de Bouc–Wen para estimar el '
                     'desplazamiento antes de inspeccionar. Puedes explorar identificación dispersa '
                     '(dynamicslab/pysindy, https://github.com/dynamicslab/pysindy, '
                     'DOI 10.1073/pnas.1517384113) o FEniCS/dolfinx (DOI 10.1145/3524456); '
                     'ninguno se corrió aquí, y las decisiones tras un sismo corresponden a '
                     'ingenieros calificados. Las citas se revisaron en Scite '
                     '(DOI 10.1162/qss_a_00146).',
 'act4_deepening_es': 'Como línea de investigación, acelerómetros y sensores de desplazamiento '
                      'podrían estimar aceleraciones de piso, corrimientos y desplazamientos '
                      'residuales tras un sismo para priorizar inspecciones. No sustituyen la '
                      'inspección física ni el dictamen de un ingeniero calificado. Ningún sistema '
                      'elimina el riesgo sísmico.',
 'disc_body_es': 'A partir del espectro de Biot (1932) y las pruebas de apoyos de caucho y plomo '
                 'de Robinson (1982, DOI 10.1002/eqe.4290100408), ASCE/SEI 7-22 Capítulo 17 '
                 '(DOI 10.1061/9780784415788) regula edificios aislados. En el modelo lineal '
                 'equivalente de esta página, T_M = 2.85 s con 22% de amortiguamiento baja el '
                 'coeficiente de cortante basal de 0.92 a 0.137.',
 'steps_es': [
     'Etapa 1 (Respuesta de base fija): Con S_D1 = 0.60 S_DS a S_DS = 1.00 g, la meseta termina '
     'en T_s = 0.60 s; un marco fijo en T_fixed = 0.65 s queda en S_a = 0.60/0.65 = 0.92 g.',
     'Etapa 2 (Alargamiento del periodo, T_M = 2.85 s): Pasar a 2.85 s en la rama 1/T reduce '
     'S_a a 0.60/2.85 = 0.21 g, alrededor de 77% menos antes del amortiguamiento.',
     'Etapa 3 (Amortiguamiento histerético bilineal): La fluencia del plomo disipa '
     'E_loop = 4 Q_d (D_M − D_y) por ciclo. Aquí β_eff = 22% viene del deslizador y da B_M = 1.54 '
     'al interpolar entre 1.5 (20%) y 1.7 (30%).',
     'Etapa 4 (Verificación del modelo, no normativa): D_M = g S_D1 T_M / (4π² B_M) = 276 mm '
     '(dentro de la fosa asumida de 400 mm) y C_s = S_D1 / (T_M B_M) = 0.137. No se revisaron '
     'deriva, aceleración de piso ni un diseño ASCE/SEI 7-22 Capítulo 17.',
 ],
 'rules_es': [
     'Explicación, no un método de diseño: ninguno de los números asumidos en este folio '
     '(T_M = 2.85 s, beta_eff = 22%, B_M = 1.54, D_M = 276 mm, C_s = 0.137, la fosa de 400 mm, '
     'las dimensiones del apoyo) puede usarse en una estructura real.',
     'Calcula la rigidez secante del aislador k_eff = Q_d / D_M + k_d y el periodo aislado '
     'efectivo T_M = 2 * pi * sqrt(W / (g * k_eff)).',
     'Evalúa la energía histerética bilineal E_loop = 4 * Q_d * (D_M - D_y), el amortiguamiento '
     'equivalente beta_eff = E_loop / (2 * pi * k_eff * D_M^2) y el factor B_M de ASCE 7-22.',
     'Revisa que D_M = (g * S * T_M) / (4 * pi^2 * B_M) respete la holgura de la fosa y los '
     'límites de deriva del código vigente; toma S, B_M y los límites de deriva de la edición '
     'actual de la norma, no de esta habilidad.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Demanda espectral): Sube S_DS de 0.60 g a 1.60 g. D_M crece con S_DS; al '
     '22% de amortiguamiento rebasa la fosa asumida de 400 mm desde S_DS = 1.45 g '
     '(D_M = 400.1 mm), cambiando la lectura a SUPERA LA FOSA ASUMIDA.',
     'Experimento 2 (Amortiguamiento histerético): Sube beta_eff de 8% a 28%. El factor B_M '
     'pasa de 1.12 a 1.66 y reduce D_M en proporción.',
     'Experimento 3 (Pasos de 4 etapas): Recorre las Etapas 1 a 4 para comparar base fija, '
     'alargamiento del periodo, histéresis del plomo y la revisión no normativa de la fosa.',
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
     'body': 'En la tabla de amortiguamiento, B_M = 1.0 al 5%, 1.5 al 20% y 1.7 al 30%; interpolar '
             'da B_M ≈ 1.54 al 22%, reduciendo D_M = (g S T_M)/(4π² B_M) en 1 − 1/1.54 ≈ 35%. '
             'Toma la tabla exacta y el valor espectral de la norma vigente.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA E.06-B · PLACA DE ESPECIFICACIONES · CSI 13 48 00 (AISLAMIENTO SÍSMICO)',
     'body': 'Apoyo ilustrativo de 950 mm de diámetro (núcleo de plomo de 170 mm, 32 capas de '
             'caucho, Q_d = 185 kN, k_d = 1.45 kN/mm). No se construyó ni ensayó ningún apoyo, '
             'los deslizadores no calculan estos valores y ninguno puede usarse en una estructura '
             'real.',
 },
}
