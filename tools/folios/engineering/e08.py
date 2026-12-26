#!/usr/bin/env python3
"""Folio E.08 (ENGINEERING): Earth-Pressure-Balance Tunnel Boring Machines (EPB-TBM), Peck–Mair Gaussian Settlement Troughs & GNN Subsurface Digital Twins."""
from __future__ import annotations

SLUG = 'e08'

PILLAR = 'engineering'

FOLIO = {'folio_id': 'E.08',
 'slug': 'e08',
 'pillar': 'engineering',
 'category_code': 'E',
 'title': 'Earth-Pressure-Balance Tunnel Boring Machines (EPB-TBM), Peck–Mair Gaussian Settlement '
          'Troughs & GNN Subsurface Digital Twins',
 'subtitle': "How Ralph Peck and Robert Mair's conservation-of-volume Gaussian settlement trough "
             'S(y) = S_max exp(−y² / 2i²) governs urban underground tunneling, coupled with Graph '
             'Neural Network subsurface digital twins.',
 'date_published': '2026-11-02',
 'date_redated': '2026-11-14',
 'current_edition': 'REV 1.1',
 'status_badge': 'CIVIL & GEOTECH TUNNELING · REV 1.1',
 'primary_kernel': 'tools/continuum_verify.py',
 'governing_law': 'S(y) = S_max exp(−y² / 2i²) · V_s = V_L (π D² / 4) · i = K (z_0 − z) · CSI 31 '
                  '71 19',
 'governing_law_latex': r"S(y) = S_{\max}\exp\left(-\frac{y^2}{2i^2}\right), \\ V_s = V_L \frac{\pi D^2}{4}, \\ i = K(z_0 - z), \\ \mathrm{CSI\;31\;71\;19}",
 'colophon': {'identifier': 'E.08 · EPB-TBM Tunneling & Peck–Mair Settlement · CSI 31 71 19',
              'kernels': 'Peck–Mair Gaussian Trough · Anagnostou–Kovári Face Equilibrium · GNN '
                         'Twin',
              'benchmarks': 'D = 9.8 m · z_0 = 24.0 m · V_L = 0.75% ⇒ S_max = 18.8 mm',
              'bridge': 'EPB Foam Yield-Stress Conditioning ↔ Yield-Stress Gel Flow (analogy only)'},
 'sliders': [{'label': 'TBM Face Support Pressure (P_face)',
              'min': 80.0,
              'max': 360.0,
              'step': 5.0,
              'value': 210.0,
              'unit': ' kPa'},
             {'label': 'Geotechnical Volume Loss Ratio (V_L)',
              'min': 0.2,
              'max': 2.5,
              'step': 0.05,
              'value': 0.75,
              'unit': '%'}],
 'steps': ['Stage 1 (Chamber Balance, Anagnostou & Kovári 1996, DOI 10.1016/0886-7798(96)00017-X): At z_0 = 24.0 m, P_face = 210 kPa is an assumed point under stated assumptions, not a soil-profile check.',
           'Stage 2 (Soil Conditioning, Merritt & Mair 2006, DOI 10.1680/geot.2006.56.9.605; Budach & Thewes 2015, DOI 10.1016/j.tust.2015.08.006): Foam may condition clay or coarse ground in the screw conveyor; about 120 mm slump is illustrative.',
           'Stage 3 (Peck Trough, DOI 10.1680/geot.1993.43.2.315): V_L = 0.75% across D = 9.8 m gives V_s = 0.566 m³ per meter and S_max = 18.8 mm at i = 12.0 m.',
           'Stage 4 (Proposed GNN Twin): Torque and grout pressures could suggest updates to keep β_max < 1/500 (cf. Skempton & MacDonald 1956, DOI 10.1680/ipeds.1956.12202). Untested; no network was built.'],
 'readouts': [{'label': 'Trough Inflection Width (i = K z_0)',
               'value': '12.0 m (K = 0.50, z_0 = 24 m)'},
              {'label': 'Centerline Max Settlement (S_max)', 'value': '18.8 mm (at V_L = 0.75%)'},
              {'label': 'Max Trough Slope (β_max)', 'value': '1 / 1,050 (< 1/500 model limit)'},
              {'label': 'Geotechnical TBM Verdict', 'value': 'WITHIN MODEL WINDOW (ASSUMED FACE BALANCE)'}],
 'spec_plate': {'division': 'CSI MASTERFORMAT 31 71 19 / PRECAST SEGMENTAL LINING',
                'title': '9.8 m Earth-Pressure-Balance TBM & Precast Fiber-Reinforced Segmental '
                         'Lining',
                'body': 'Pressurized EPB shield excavation with two-component tail-void grouting, '
                        'EPDM-gasketed C60/75 precast rings, and proposed InSAR + GNN monitoring. '
                        'Design sketch only, not a project specification.',
                'meta': 'Anchor: Mair, Taylor & Bracegirdle 1993, DOI 10.1680/geot.1993.43.2.315 · β ≤ 1/500 is the limit chosen for this model'},
 'sidenote_1': {'kicker': 'SIDENOTE E.08-A · CONSERVATION OF SOIL VOLUME IN PECK–MAIR TROUGHS',
                'body': 'Integrating S(y) = S_max exp(−y² / 2i²) over (−∞, +∞) gives V_s = √(2π) i '
                        'S_max = V_L (π D² / 4). With i = K z_0, S_max scales as 1 / z_0 and '
                        'maximum slope falls at y = ±i.'},
 'sidenote_2': {'kicker': 'SIDENOTE E.08-B · SPECIFICATION PLATE · CSI 31 71 19 / GNN SUBSURFACE '
                          'TWIN',
                'body': 'A Graph Neural Network might link borehole strata and lining rings under Mohr–Coulomb constraints to estimate settlement about tens of meters ahead. Untested proposal, not yet built or verified.'},
 'skill': {'filename': 'epb-tbm-peck-settlement-SKILL.md',
           'name': 'epb-tbm-peck-settlement',
           'description': 'AI-agnostic geotechnical and tunneling civil engineering skill for '
                          'EPB-TBM face pressure equilibrium, Peck-Mair Gaussian settlement '
                          'troughs, and GNN subsurface digital twins.',
           'rules': ['Compute trough inflection distance i = K * (z_0 - z) (K about 0.5 for clays at the surface, lower for sands; treat constant K below the surface as a simplification) and tunnel cross-sectional area A_t = pi * D^2 / '
                     '4.',
                     'Calculate centerline maximum settlement S_max = (V_L * A_t) / (sqrt(2 * pi) '
                     '* i) and maximum transverse slope beta_max = 0.6065 * S_max / i at y = +/- '
                     'i.',
                     'Verify EPB face pressure P_face stays between active collapse pressure '
                     'sigma_h,active + u_0 and passive blowout pressure sigma_v0.']},
 'revisions': [{'edition': 'REV 1.1',
                'date': '2026-11-14',
                'summary': 'REV 1.1 (Redated 2026-11-14): Grounding revision. The Graph Neural Network digital twin is now described as a proposal: no network was built, and the claims of 50 m look-ahead forecasts, "GNN PASS" and a "Rankine pass" verdict are withdrawn. The 1/500 slope limit is labeled as the choice of this model, not a value taken from a named standard, and the page now says that a constant K below the surface is a simplification of what Mair, Taylor & Bracegirdle (1993) reported. The Brunel opening is cut back to the commonly told account, and the foam note is marked as an analogy.',
                'opus': 'Review: references checked by DOI in the Scite index on 2026-11-14; S_max = 18.8 mm and the slope 1/1,050 were recomputed by hand from the stated law.'},
               {'edition': 'REV 1.0',
                'date': '2026-11-02',
                'summary': 'REV 1.0 (Published 2026-11-02): Inaugural Volume IV geotechnical & '
                           'underground tunneling monograph uniting Peck-Mair Gaussian settlement '
                           'troughs (DOI 10.1680/geot.1993.43.2.315) with EPB-TBM chamber '
                           'mechanics and GNN subsurface digital twins.',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                        'exact Gaussian integral V_s = sqrt(2*pi)*i*S_max = 0.565 m^3/m and S_max '
                        '= 18.8 mm at V_L = 0.75%, D = 9.8 m, i = 12.0 m. This was an arithmetic check only; no other verification is claimed.'}],
 'volume': 4,
 'volume_code': 'VOL. 04',
 'reading_time': '11 MIN READ',
 'word_count': '2,680 WORDS',
 'scite': {'doi': '10.1680/geot.1993.43.2.315',
           'fetched_on': '2026-11-08',
           'citing_publications': 575,
           'supporting': 6,
           'mentioning': 183,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for Mair, Taylor & Bracegirdle 1993 (DOI 10.1680/geot.1993.43.2.315), fetched 2026-11-08: 575 citing publications (6 supporting, 183 mentioning, 0 contrasting) and no retraction notice. These counts describe that one paper, not this folio.'}}

LONGFORM_DATA = {'why_it_matters': (
                     'If one side of a historic brick building sinks more than another, mortar joints crack and buried pipes '
                     'strain. Crews limit the dip by pressurizing soil paste at the cutting face and grouting behind each '
                     'concrete ring.'
                 ),
                 'reading_time': '11 MIN READ',
 'word_count': '2,680 WORDS',
 'scite': {'doi': '10.1680/geot.1993.43.2.315',
           'fetched_on': '2026-11-08',
           'citing_publications': 575,
           'supporting': 6,
           'mentioning': 183,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for Mair, Taylor & Bracegirdle 1993 (DOI 10.1680/geot.1993.43.2.315), fetched 2026-11-08: 575 citing publications (6 supporting, 183 mentioning, 0 contrasting) and no retraction notice. These counts describe that one paper, not this folio.'},
 'act1_title': 'Act I — Thirty-six iron cells under the Thames',
 'act1_dropcap': (
     'Miners worked inside thirty-six cast-iron cells, advancing timber boards a few inches at a time while '
     'bricklayers built the masonry arch right behind them. This was the Thames Tunnel in London, begun in 1825. '
     'Its iron frames disturbed the ground overhead and left engineers with a lasting question: how does removing '
     'earth deep underground reshape the street and buildings above? The frames were a tunneling shield, which '
     'the French-born engineer Marc Isambard Brunel had patented in 1818. Accounts of the invention recall the '
     'shipworm, a marine mollusk that rasps through wet timber and lines its burrow as it goes. After river '
     'floods and a seven-year halt, Marc and Isambard Kingdom Brunel opened the tunnel in 1843. Their shield '
     'showed that waterlogged clay, silt, and sand could be tunneled under an active port without trenching.'
 ),
 'act1_plain_bridge': 'In plain words, digging a subway tunnel under a busy city works like '
                      'drawing sand from an hourglass base. Twenty meters down, a boring machine '
                      "cuts wet clay. Cutting relieves part of the earth's natural support "
                      'pressure. Even a few millimeters of inward slip let surrounding soil creep '
                      'into tiny gaps around the moving shield. Because saturated clay deforms with '
                      'little immediate volume change, that deep movement rises slowly through the '
                      'overlying ground layers. At street level, a broad, shallow bowl-shaped dip '
                      'forms. If one side of a historic brick building sinks more than another, '
                      'mortar joints crack and buried utility pipes strain. Crews limit that dip by '
                      'pressurizing conditioned soil paste at the cutting face and grouting behind '
                      'each concrete ring. This folio also sketches, as an untested proposal, how '
                      'graph-based machine learning could help forecast ground movement from machine '
                      'data.',
 'act1_body': (
     'An answer came from measurements. In 1969, Ralph B. Peck gathered settlement data from soft-ground tunnels '
     'and fit the dip at the surface with an inverted bell curve, deepest above the tunnel and fading to either '
     'side. In 1993, Robert J. Mair, R. N. Taylor, and A. Bracegirdle showed that the dips below the surface in '
     'clay have the same shape, though they are wider at depth than a constant width factor gives. '
     'Earth-pressure-balance tunnel boring machines about ten meters wide balance the pressure at the cutting '
     'face with conditioned muck.\n\nSkempton and Chrimes (1994, DOI 10.1680/geot.1994.44.2.191) reconstructed the '
     'geology and flooding of that Thames drive from original records. The clay profiles are in Mair, Taylor, and '
     'Bracegirdle (1993, DOI 10.1680/geot.1993.43.2.315). This folio works at the surface with a constant 0.5 '
     'factor for clays. Face-pressure balance in Earth-Pressure-Balance Tunnel Boring Machines (EPB-TBMs) is '
     'treated by Anagnostou and Kovári (1996, DOI 10.1016/0886-7798(96)00017-X) and by Mair (2008, DOI '
     '10.1680/geot.2008.58.9.695). Thrust and grout data could feed a Graph Neural Network (GNN) forecast; no '
     'model was built, accuracy is not claimed, and CSI MasterFormat 31 71 19 is named only for classification.'
 ),
 'act1_stakes': 'Urban tunneling must protect masonry buildings and utilities overhead (Mair 2008, '
                'DOI 10.1680/geot.2008.58.9.695). Losing face pressure in silt or sand can trigger '
                'inflow and a sinkhole, whereas excess pressure heaves pavement and strains pipes '
                '(Anagnostou & Kovári 1996, DOI 10.1016/0886-7798(96)00017-X). Differential '
                'settlement is often the tighter limit because uneven sinking shears mortar joints. '
                'Skempton and MacDonald (1956, DOI 10.1680/ipeds.1956.12202) gave about one in five '
                'hundred as an angular-distortion limit against wall cracking. Boscardin and Cording '
                '(1989, DOI 10.1061/(ASCE)0733-9410(1989)115:1(1)) showed that excavation damage '
                'couples angular distortion with horizontal tensile strain. This folio uses one in '
                'five hundred on trough slope as an illustrative model limit, not a code rule.',
 'pullquote': (
     "In this page's model, a 9.8 m tunnel 24 m down that loses 0.75 percent of its volume lowers the street by "
     'up to 18.8 mm.'
 ),
 'chronology': [('1825',
                 'Marc & Isambard Kingdom Brunel drive the Thames Tunnel shield (Skempton & '
                 'Chrimes 1994, DOI 10.1680/geot.1994.44.2.191).'),
                ('1969',
                 'Ralph B. Peck relates soft-ground surface settlement troughs to an inverted '
                 'Gaussian curve and volume loss.'),
                ('1993',
                 'Mair, Taylor & Bracegirdle publish clay subsurface settlement profiles in Géotechnique (DOI 10.1680/geot.1993.43.2.315).'),
                ('1996',
                 'Anagnostou & Kovári publish EPB shield face stability conditions (DOI 10.1016/0886-7798(96)00017-X).'),
                ('2026',
                 'Design-study proposal pairing EPB-TBM telemetry with a physics-constrained GNN subsurface twin.')],
 'act2_title': 'Act II — How It Actually Works: EPB Chamber Pressure Balance + Peck–Mair Gaussian '
               'Troughs',
 'act2_analogy': 'Push a wooden spatula sideways deep inside thick chocolate pudding. '
                 'Draw pudding out too fast and the top dips into a wide, shallow hollow; press '
                 'too hard and the surface bulges upward. Soft saturated clay above a tunnel shield '
                 'deforms in a similar short-term constant-volume way when small voids open. The '
                 'analogy stops in layered or free-draining ground, because sand and gravel change '
                 'volume and arch loads in ways uniform pudding cannot.',
 'act2_plain_primer': 'Two sliders drive the workbench below. TBM Face Support Pressure sets the '
                      'assumed chamber paste pressure; with no soil profile stated, moving it '
                      'updates the pressure label and stage preview without changing the numerical '
                      'settlement readouts. Geotechnical Volume Loss Ratio sets the percentage of '
                      'tunnel area lost into gaps around the shield, directly setting centerline '
                      'settlement and trough slope. Stepping volume loss from one point five five '
                      'percent to one point six zero percent crosses the one in five hundred slope '
                      'limit near one point five eight percent and trips the model alert.',
 'distill_diagram': {'analogy_title': 'Spatula Slicing Thick Pudding',
                     'analogy_sub': 'Underground voids propagate upward as smooth surface dips',
                     'force_a_title': 'Chamber Face Pressure (P_face)',
                     'force_a_sub': 'Balances earth and pore-water pressure to prevent ground '
                                    'collapse',
                     'force_b_title': 'Volume Loss Ratio (V_L)',
                     'force_b_sub': 'Quantifies lost ground propagating into surface settlement',
                     'threshold_title': 'Active Collapse vs. Passive Heave Window',
                     'threshold_pass': 'Within model window: Trough slope stays under 1/500 (V_L '
                                       'below ~1.58%)',
                     'threshold_fail': 'Failure: Face collapse creates surface sinkhole or street '
                                       'heave'},
 'act2_intuition': 'As an EPB-TBM of diameter D advances at depth z_0, chamber pressure P_face '
                   "balances horizontal effective stress and pore pressure sigma_h0 = K_0 sigma'_v "
                   '+ u_0 (Anagnostou & Kovári 1996, DOI 10.1016/0886-7798(96)00017-X). Below '
                   'active support, inward soil yield creates volume loss V_L, giving undrained '
                   'clay trough volume V_s = V_L (pi D^2 / 4). Peck (1969) and Mair, Taylor & '
                   'Bracegirdle (1993, DOI 10.1680/geot.1993.43.2.315) model settlement by S(y) = '
                   'S_max exp(-y^2 / [2 i^2]) with i = K (z_0 - z), S_max = V_s / (sqrt(2 pi) i), '
                   'and peak slope beta_max = 0.6065 S_max / i at y = +-i. For D = 9.8 m, V_L = '
                   '0.75%, K = 0.5, and z_0 = 24 m, V_s = 0.566 m^3/m, i = 12.0 m, S_max = 18.8 mm, '
                   'and beta_max = 1/1,050, within the 1/500 model threshold (cf. Skempton & '
                   'MacDonald 1956, DOI 10.1680/ipeds.1956.12202). In the widget, P_face = 210 kPa '
                   'is an assumed operating point uncoupled from V_L.',
 'act2_deepening': 'Plenum pressure control relies on conditioned muck rheology. Untreated clay can '
                   'clog the cutterhead and screw conveyor. Surfactant-polymer foam turns excavated '
                   'soil into a low-permeability paste that dissipates pressure steadily along the '
                   'conveyor (Merritt & Mair 2006, DOI 10.1680/geot.2006.56.9.605; Budach & Thewes '
                   '2015, DOI 10.1016/j.tust.2015.08.006; the slump of 120 to 180 millimeters used '
                   'here is illustrative). Two-component tail-void grout limits ground relaxation '
                   'behind the shield (Mair 2008, DOI 10.1680/geot.2008.58.9.695). A Graph Neural '
                   'Network could represent boreholes, sensors, and rings as graph nodes; that '
                   'proposal was neither built nor tested here.',
 'walkthrough': ['Experiment 1 (Assumed Chamber Pressure): Drag TBM Face Support Pressure P_face '
                 'around its 210 kPa default. With no soil profile stated, P_face updates the '
                 'pressure label and stage preview without altering V_L, S_max, or β_max readouts '
                 '(Anagnostou & Kovári 1996, DOI 10.1016/0886-7798(96)00017-X).',
                 'Experiment 2 (Peck–Mair Trough & 1/500 Limit): Sweep Volume Loss Ratio V_L (%) '
                 'from 0.40% to 1.80% (DOI 10.1680/geot.1993.43.2.315). Watch S_max deepen and the '
                 'verdict flip past the 1/500 model slope limit (~1.58% crossover) on the step from '
                 '1.55% to 1.60%.',
                 'Experiment 3 (Four-Stage Spine & Proposed GNN): Step through Stages 1 to 4 to '
                 'inspect assumed chamber balance, screw-conveyor conditioning (DOI '
                 '10.1680/geot.2006.56.9.605), Peck integration, and the untrained GNN proposal.'],
 'act4_title': 'Act IV — Geotechnical Tunneling Telemetry, Lab Sustainability & Upstream Discovery '
               'Threads',
 'act4_human_ai': 'In urban tunneling, a GNN digital twin could pair cutterhead torque, conveyor mass flow, and InSAR radar to suggest foam and grout adjustments. Readers can explore elastoplastic excavation in FEniCS/dolfinx (https://github.com/FEniCS/dolfinx, DOI 10.1145/3524456) and sparse system identification in dynamicslab/pysindy (Brunton et al. 2016, DOI 10.1073/pnas.1517384113); neither was run here.',
 'act4_deepening': 'Tunneling engineers could pair empirical mechanics with machine-learning '
                   'surrogates as an exploratory tool, though no such system is simulated here. '
                   'Open field problems remain central (Mair 2008, DOI 10.1680/geot.2008.58.9.695): '
                   'three-dimensional response at skewed junctions, multi-year clay drainage '
                   'consolidation, and distributed fiber-optic strain sensing in precast rings. '
                   'Every data-driven forecast still requires validation against field settlement '
                   'arrays.',
 'cf_bridge': 'Standalone geotechnical folio for tunneling engineers. As a vocabulary analogy only, surfactant foam lowers clay yield stress in the screw conveyor, and yield-stress rheology also describes gels in other fields. This folio models no biological fluid, and nothing here bears on health or treatment.',
 'sources': ['Skempton, A. W., & MacDonald, D. H. (1956). The allowable settlements of buildings. '
             'Proceedings of the Institution of Civil Engineers, 5(6), 727–768. DOI: '
             '10.1680/ipeds.1956.12202.',
             'Peck, R. B. (1969). Deep excavations and tunneling in soft ground. Proc. 7th ICSMFE, '
             'Mexico City, State-of-the-Art Vol., 225–290.',
             'Boscardin, M. D., & Cording, E. J. (1989). Building Response to Excavation-Induced '
             'Settlement. J. Geotech. Eng. (ASCE), 115(1), 1–21. DOI: '
             '10.1061/(ASCE)0733-9410(1989)115:1(1).',
             'Mair, R. J., Taylor, R. N., & Bracegirdle, A. (1993). Subsurface settlement profiles '
             'above tunnels in clays. Géotechnique, 43(2), 315–320. DOI: '
             '10.1680/geot.1993.43.2.315.',
             'Skempton, A. W., & Chrimes, M. M. (1994). Thames Tunnel: geology, site investigation '
             'and geotechnical problems. Géotechnique, 44(2), 191–216. DOI: '
             '10.1680/geot.1994.44.2.191.',
             'Anagnostou, G., & Kovári, K. (1996). Face stability conditions with '
             'earth-pressure-balanced shields. Tunnelling and Underground Space Technology, 11(2), '
             '165–173. DOI: 10.1016/0886-7798(96)00017-X.',
             'Merritt, A. S., & Mair, R. J. (2006). Mechanics of tunnelling machine screw '
             'conveyors: model tests. Géotechnique, 56(9), 605–615. DOI: '
             '10.1680/geot.2006.56.9.605.',
             'Mair, R. J. (2008). Tunnelling and geotechnics: new horizons. Géotechnique, 58(9), '
             '695–736. DOI: 10.1680/geot.2008.58.9.695.',
             'Budach, C., & Thewes, M. (2015). Application ranges of EPB shields in coarse ground '
             'based on laboratory research. Tunnelling and Underground Space Technology, 50, '
             '296–304. DOI: 10.1016/j.tust.2015.08.006.',
             'Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016). Discovering governing equations from data by sparse identification of nonlinear dynamical systems (https://github.com/dynamicslab/pysindy). PNAS, 113(15), 3932–3937. DOI: 10.1073/pnas.1517384113.',
             'CSI MasterFormat 31 71 19, Tunnel Excavation by TBM (classification only).',
             'Scroggs, M. W., Dokken, J. S., Richardson, C. N., & Wells, G. N. (2022). Construction of Arbitrary Order Finite Element Degree-of-Freedom Maps on Polygonal and Polyhedral Cell Meshes (https://github.com/FEniCS/dolfinx). ACM Trans. Math. Softw., 48(2), 18:1–18:23. DOI: 10.1145/3524456.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quant. Sci. Stud., 2(3), 882–898. DOI: 10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Peck-Mair Gaussian '
        'surface settlement trough S(y) above an Earth-Pressure-Balance Tunnel Boring Machine">\n'
        '            <line x1="40" y1="42" x2="640" y2="42" stroke="currentColor" '
        'stroke-opacity="0.35" stroke-dasharray="4,3"/>\n'
        '            <path id="tp-e08-trough-path" d="M 60 42 Q 210 43 265 62 Q 340 88 415 62 Q '
        '470 43 620 42" fill="var(--tp-minium-soft)" stroke="var(--tp-minium)" stroke-width="3"/>\n'
        '            <line x1="340" y1="42" x2="340" y2="188" stroke="currentColor" '
        'stroke-opacity="0.25" stroke-dasharray="3,3"/>\n'
        '            <line x1="250" y1="36" x2="250" y2="68" stroke="var(--tp-prussian)" '
        'stroke-width="1.5"/>\n'
        '            <line x1="430" y1="36" x2="430" y2="68" stroke="var(--tp-prussian)" '
        'stroke-width="1.5"/>\n'
        '            <circle id="tp-e08-tbm-shield" cx="340" cy="148" r="34" '
        'fill="var(--tp-stone)" stroke="var(--tp-prussian)" stroke-width="3"/>\n'
        '            <circle cx="340" cy="148" r="26" fill="none" stroke="var(--tp-verdigris)" '
        'stroke-width="1.8" stroke-dasharray="5,3"/>\n'
        '            <text x="52" y="18" font-size="10.5" font-weight="600" '
        'fill="currentColor">Peck–Mair Gaussian Settlement Trough S(y) = S_max exp(−y² / '
        '2i²)</text>\n'
        '            <text id="tp-e08-smax-text" x="352" y="88" font-size="10.5" font-weight="600" '
        'fill="var(--tp-minium)">S_max = 18.8 mm (V_L = 0.75% · i = 12.0 m)</text>\n'
        '            <text x="195" y="35" font-size="9.5" fill="var(--tp-prussian)">−i = −12.0 '
        'm</text>\n'
        '            <text x="436" y="35" font-size="9.5" fill="var(--tp-prussian)">+i = +12.0 '
        'm</text>\n'
        '            <text id="tp-e08-tbm-text" x="195" y="204" font-size="10.5" '
        'fill="var(--tp-verdigris)">EPB-TBM (D = 9.8 m · z_0 = 24.0 m) · P_face = 210 kPa · GNN '
        'Twin (proposed)</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what a 10-meter Earth-Pressure-Balance Tunnel Boring '
        'Machine excavating beneath historic urban foundations with a translucent Peck-Mair '
        'Gaussian settlement trough above would look like (artistic impression, not a measured '
        'structure)',
 'caption': 'Conceptual Vision Plate E.08-V (Imagining What It Would Look Like) · Artistic '
            'geotechnical cross-section imagining an Earth-Pressure-Balance Tunnel Boring Machine '
            '(EPB-TBM) boring through saturated clay beneath a city street while a Graph Neural '
            'Network digital twin monitors the Peck–Mair Gaussian settlement trough.'}

DISPATCH = {'kicker': 'FRONTIER GEOTECHNICAL DISPATCH · EPB-TBM TELEMETRY & GNN SUBSURFACE DIGITAL TWINS',
 'headline': 'Could Graph Neural Networks and Peck–Mair Gaussian Troughs Forecast Urban Settlement Ahead of the Cutterhead?',
 'body': "Building on Peck (1969) and Mair, Taylor & Bracegirdle (1993, DOI 10.1680/geot.1993.43.2.315; Mair 2008, DOI 10.1680/geot.2008.58.9.695), this folio proposes feeding TBM torque, chamber pressure, and InSAR radar to a physics-constrained GNN. Default slope is 1/1,050; no network was trained."}

META_3D = ('EPB-TBM Peck–Mair Gaussian Settlement Trough',
 'X: Transverse Offset x / i · Z: Tunnel Face Advance · Y: Subsurface Volume-Loss Settlement S(x)')

ES_TRANSLATION = {'act1_title_es': 'Acto I — Treinta y seis celdas de hierro bajo el Támesis',
                  'title_es': 'Tuneladoras de Equilibrio de Presión de Tierras (EPB-TBM), Cubetas Gaussianas de '
             'Peck–Mair y Gemelos Subterráneos GNN',
 'subtitle_es': 'Cómo la cubeta gaussiana de asentamiento por conservación de volumen de Peck y '
                'Mair S(y) = S_max exp(−y² / 2i²) gobierna la excavación urbana con TBM, acoplada '
                'con Redes Neuronales de Grafos (GNN).',
 'why_es': (
     'Si un edificio histórico de ladrillo se hunde disparejo, las juntas se agrietan y las tuberías enterradas quedan forzadas. Las cuadrillas limitan ese descenso sosteniendo pasta de suelo a presión en el frente de '
     'corte e inyectando lechada detrás de cada anillo de concreto.'
 ),
 'plain_es': 'En palabras sencillas, excavar un túnel de metro bajo una ciudad activa se parece a '
             'sacar arena de la base de un reloj de arena. Veinte metros abajo, la tuneladora '
             'corta arcilla saturada. Ese corte alivia parte del empuje natural del terreno. Basta '
             'que el suelo ceda unos milímetros para que la tierra vecina ocupe el hueco alrededor '
             'del escudo en avance. Como la arcilla saturada casi no cambia de volumen al '
             'instante, ese movimiento profundo sube lentamente por los estratos superiores. En la '
             'calle aparece entonces una depresión ancha y suave llamada cubeta de asentamiento. '
             'Si un edificio histórico de ladrillo se hunde disparejo, las juntas se agrietan y '
             'las tuberías subterráneas quedan forzadas. Las cuadrillas reducen ese descenso '
             'sosteniendo pasta acondicionada a presión en el frente e inyectando lechada anular '
             'tras cada anillo. Este folio plantea además, como propuesta no probada, usar redes '
             'de grafos para pronosticar movimientos del terreno.',
 'deep_es': 'En campo, la estabilidad exige equilibrar la presión de cámara con el empuje del '
            'terreno y del agua (Anagnostou y Kovári 1996, DOI 10.1016/0886-7798(96)00017-X), '
            'acondicionando la arcilla en el tornillo sinfín e inyectando lechada anular (Merritt y '
            'Mair 2006, DOI 10.1680/geot.2006.56.9.605; Mair 2008, DOI 10.1680/geot.2008.58.9.695). '
            'En este laboratorio, P_face = 210 kPa es un punto supuesto que no altera V_L, mientras '
            'que V_L gobierna la cubeta de Peck y Mair (1993, DOI 10.1680/geot.1993.43.2.315). Con '
            'D = 9.8 m, V_L = 0.75 %, K = 0.5 y z_0 = 24 m resulta S_max = 18.8 mm y pendiente '
            '1/1,050, bajo el límite ilustrativo de 1/500 (cf. Skempton y MacDonald 1956, DOI '
            '10.1680/ipeds.1956.12202; Boscardin y Cording 1989, DOI '
            '10.1061/(ASCE)0733-9410(1989)115:1(1)). La red GNN propuesta no se entrenó.',
 'bridge_es': 'El acondicionamiento con espumas reduce el esfuerzo de fluencia de la arcilla en el tornillo sinfín, vocabulario común con otros geles. Es solo una analogía: este folio no modela fluidos biológicos ni trata de salud.',
 'act1_dropcap_es': (
     'Los mineros trabajaban dentro de treinta y seis celdas de hierro fundido, avanzando los tablones de madera '
     'unos centímetros cada vez, mientras los albañiles levantaban el arco de mampostería justo detrás de ellos. '
     'Era el Túnel del Támesis, en Londres, iniciado en 1825. Sus marcos de hierro perturbaban el terreno de '
     'arriba y dejaron a los ingenieros una pregunta que sigue vigente: ¿cómo cambian la calle y los edificios '
     'cuando se retira tierra muy por debajo de ellos? Esos marcos eran un escudo para excavar túneles, que el '
     'ingeniero nacido en Francia Marc Isambard Brunel había patentado en 1818. Los relatos sobre el invento '
     'recuerdan al teredo, un molusco marino que raspa la madera mojada y va recubriendo su galería mientras '
     'avanza. Tras inundaciones del río y una pausa de siete años, Marc e Isambard Kingdom Brunel abrieron el '
     'túnel en 1843. Su escudo mostró que se podía excavar en arcilla, limo y arena empapados, bajo un puerto en '
     'actividad, sin abrir zanjas.'
 ),
 'act1_body_es': (
     'Una respuesta llegó de las mediciones. En 1969, Ralph B. Peck reunió datos de asentamiento de túneles en '
     'terreno blando y ajustó la depresión de la superficie con una campana invertida, más honda sobre el túnel y '
     'cada vez más suave hacia los lados. En 1993, Robert J. Mair, R. N. Taylor y A. Bracegirdle mostraron que, '
     'en arcilla, las depresiones bajo la superficie tienen la misma forma, aunque en profundidad son más anchas '
     'de lo que da un factor de ancho constante. Las tuneladoras de equilibrio de presión de tierras, de unos '
     'diez metros de ancho, equilibran la presión en el frente de corte con material excavado y acondicionado.\n\n'
     'Skempton y Chrimes (1994, DOI 10.1680/geot.1994.44.2.191) reconstruyeron la geología y las inundaciones de '
     'esa excavación del Támesis a partir de registros originales. Los perfiles en arcilla están en Mair, Taylor '
     'y Bracegirdle (1993, DOI 10.1680/geot.1993.43.2.315). Este folio trabaja en la superficie con un factor '
     'constante de 0.5 para arcillas. El equilibrio de presiones en el frente de las Máquinas Tuneladoras de '
     'Equilibrio de Presiones de Tierra (EPB-TBMs) se trata en Anagnostou y Kovári (1996, DOI '
     '10.1016/0886-7798(96)00017-X) y en Mair (2008, DOI 10.1680/geot.2008.58.9.695). Los datos de empuje y '
     'lechada podrían alimentar un pronóstico de Red Neuronal de Grafos (GNN); no se construyó ningún modelo, no '
     'se afirma ninguna precisión y el CSI MasterFormat 31 71 19 se menciona únicamente para fines de '
     'clasificación.'
 ),
 'act1_stakes_es': 'La tunelación urbana debe proteger los edificios de mampostería y los servicios superiores (Mair 2008, DOI 10.1680/geot.2008.58.9.695). Perder la presión del frente en limo o arena puede provocar infiltraciones y un socavón, mientras que el exceso de presión levanta el pavimento y tensa las tuberías (Anagnostou & Kovári 1996, DOI 10.1016/0886-7798(96)00017-X). El asentamiento diferencial suele ser el límite más estricto porque el hundimiento desigual cizalla las juntas de mortero. Skempton y MacDonald (1956, DOI 10.1680/ipeds.1956.12202) establecieron aproximadamente uno en quinientos como límite de distorsión angular para evitar el agrietamiento de los muros. Boscardin y Cording (1989, DOI 10.1061/(ASCE)0733-9410(1989)115:1(1)) demostraron que el daño por excavación vincula la distorsión angular con la deformación unitaria de tensión horizontal. Este folio utiliza uno en quinientos en la pendiente de la cubeta como un límite de modelo ilustrativo, no como una regla de código.',
 'pullquote_es': (
     'En el modelo de esta página, un túnel de 9.8 m a 24 m de profundidad que pierde 0.75 por ciento de su '
     'volumen baja la calle hasta 18.8 mm.'
 ),
 'act2_analogy_es': 'Empuja una espátula de madera lateralmente a gran profundidad dentro de un pudín de chocolate espeso. Saca el pudín demasiado rápido y la parte superior se hunde en un hueco ancho y superficial; presiona demasiado fuerte y la superficie se abulta hacia arriba. La arcilla blanda saturada sobre un escudo de túnel se deforma de una manera similar de volumen constante a corto plazo cuando se abren pequeños vacíos. La analogía termina en terrenos estratificados o de drenaje libre, porque la arena y la grava cambian el volumen y las cargas de arco de formas que un pudín uniforme no puede.',
 'act2_plain_primer_es': 'Dos deslizadores controlan el banco de trabajo de abajo. La Presión de Soporte del Frente de la TBM establece la presión asumida de la pasta de la cámara; como no se indica un perfil del suelo, moverlo actualiza la etiqueta de presión y la vista previa de la etapa sin cambiar las lecturas numéricas de asentamiento. La Relación de Pérdida de Volumen Geotécnica establece el porcentaje del área del túnel perdida en los huecos alrededor del escudo, definiendo directamente el asentamiento de la línea central y la pendiente de la cubeta. Si cambias la pérdida de volumen de 1.55 % a 1.60 %, cruzas el límite de pendiente de uno en quinientos cerca del 1.58 % y activas la alerta del modelo.',
 'act2_intuition_es': "Cuando una TBM-EPB de diámetro D avanza a una profundidad z_0, la presión de la cámara P_face equilibra el esfuerzo efectivo horizontal y la presión de poros sigma_h0 = K_0 sigma'_v + u_0 (Anagnostou & Kovári 1996, DOI 10.1016/0886-7798(96)00017-X). Bajo el soporte activo, la fluencia del suelo hacia adentro genera una pérdida de volumen V_L, lo que resulta en un volumen de la cubeta de asentamiento en arcilla no drenada V_s = V_L (pi D^2 / 4). Peck (1969) y Mair, Taylor & Bracegirdle (1993, DOI 10.1680/geot.1993.43.2.315) modelan el asentamiento mediante S(y) = S_max exp(-y^2 / [2 i^2]) con i = K (z_0 - z), S_max = V_s / (sqrt(2 pi) i), y una pendiente máxima beta_max = 0.6065 S_max / i en y = +-i. Para D = 9.8 m, V_L = 0.75%, K = 0.5 y z_0 = 24 m, V_s = 0.566 m^3/m, i = 12.0 m, S_max = 18.8 mm y beta_max = 1/1,050, lo cual está dentro del umbral del modelo de 1/500 (cf. Skempton & MacDonald 1956, DOI 10.1680/ipeds.1956.12202). En el widget, P_face = 210 kPa es un punto de operación asumido, desvinculado de V_L.",
 'act2_deepening_es': 'El control de la presión del pleno depende de la reología del material excavado acondicionado. La arcilla sin tratar puede obstruir el cabezal de corte y el transportador de tornillo. La espuma de surfactante-polímero convierte el suelo excavado en una pasta de baja permeabilidad que disipa la presión de manera constante a lo largo del transportador (Merritt & Mair 2006, DOI 10.1680/geot.2006.56.9.605; Budach & Thewes 2015, DOI 10.1016/j.tust.2015.08.006; el asentamiento de 120 a 180 milímetros usado aquí es ilustrativo). El relleno de cola de dos componentes limita la relajación del terreno detrás del escudo (Mair 2008, DOI 10.1680/geot.2008.58.9.695). Una Red Neuronal de Grafos podría representar los sondeos, los sensores y los anillos como nodos de un grafo; dicha propuesta no se construyó ni se probó aquí.',
 'act4_human_ai_es': 'En la tunelización urbana, un gemelo digital GNN podría combinar el torque del cabezal de corte, el flujo másico del transportador y el radar InSAR para sugerir ajustes en la espuma y el relleno. Puedes explorar la excavación elastoplástica en FEniCS/dolfinx (https://github.com/FEniCS/dolfinx, DOI 10.1145/3524456) y la identificación de sistemas dispersos en dynamicslab/pysindy (Brunton et al. 2016, DOI 10.1073/pnas.1517384113); ninguno de los dos se ejecutó aquí.',
 'act4_deepening_es': 'Los ingenieros de tunelización podrían combinar la mecánica empírica con sustitutos de aprendizaje automático como una herramienta exploratoria, aunque aquí no se simula ningún sistema de este tipo. Los problemas de campo abiertos siguen siendo fundamentales (Mair 2008, DOI 10.1680/geot.2008.58.9.695): la respuesta tridimensional en intersecciones oblicuas, la consolidación por drenaje de arcillas a lo largo de varios años y la detección de deformaciones mediante fibra óptica distribuida en anillos prefabricados. Cada pronóstico basado en datos aún requiere validación frente a arreglos de asentamiento en campo.',
 'disc_body_es': 'Basándose en Peck (1969) y Mair, Taylor & Bracegirdle (1993, DOI 10.1680/geot.1993.43.2.315; Mair 2008, DOI 10.1680/geot.2008.58.9.695), este folio propone alimentar una GNN con restricciones físicas con el torque de la TBM, la presión de la cámara y el radar InSAR. La pendiente predeterminada es 1/1,050; no se entrenó ninguna red.',
 'steps_es': [
     'Etapa 1 (Equilibrio de la Cámara, Anagnostou & Kovári 1996, DOI 10.1016/0886-7798(96)00017-X): A z_0 = 24.0 m, P_face = 210 kPa es un punto asumido bajo las premisas establecidas, no una verificación del perfil del suelo.',
     'Etapa 2 (Acondicionamiento del Suelo, Merritt & Mair 2006, DOI 10.1680/geot.2006.56.9.605; Budach & Thewes 2015, DOI 10.1016/j.tust.2015.08.006): La espuma puede acondicionar la arcilla o el terreno grueso en el transportador de tornillo; un asentamiento de unos 120 mm es ilustrativo.',
     'Etapa 3 (Cubeta de Peck, DOI 10.1680/geot.1993.43.2.315): V_L = 0.75% para D = 9.8 m da como resultado V_s = 0.566 m³ por metro y S_max = 18.8 mm en i = 12.0 m.',
     'Etapa 4 (Propuesta de Gemelo GNN): El torque y las presiones de relleno podrían sugerir actualizaciones para mantener β_max < 1/500 (cf. Skempton & MacDonald 1956, DOI 10.1680/ipeds.1956.12202). No probado; no se construyó ninguna red.',
 ],
 'rules_es': [
     'Calcula la distancia de inflexión de la cubeta i = K * (z_0 - z) (K es aproximadamente 0.5 para arcillas en la superficie, menor para arenas; trata la constante K bajo la superficie como una simplificación) y el área de la sección transversal del túnel A_t = pi * D^2 / 4.',
     'Calcula el asentamiento máximo en el eje central S_max = (V_L * A_t) / (sqrt(2 * pi) * i) y la pendiente transversal máxima beta_max = 0.6065 * S_max / i en y = +/- i.',
     'Verifica que la presión de frente de la EPB P_face se mantenga entre la presión de colapso activo sigma_h,active + u_0 y la presión de levantamiento pasivo sigma_v0.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Presión de Cámara Asumida): Arrastra la Presión de Soporte del Frente de la TBM P_face alrededor de su valor predeterminado de 210 kPa. Al no haber un perfil de suelo establecido, P_face actualiza la etiqueta de presión y la vista previa de la etapa sin alterar las lecturas de V_L, S_max o β_max (Anagnostou & Kovári 1996, DOI 10.1016/0886-7798(96)00017-X).',
     'Experimento 2 (Cubeta de Peck–Mair y Límite de 1/500): Varía la Relación de Pérdida de Volumen V_L (%) de 0.40% a 1.80% (DOI 10.1680/geot.1993.43.2.315). Observa cómo S_max aumenta y el veredicto cambia al superar el límite de pendiente del modelo de 1/500 (~cruce en 1.58%) en el paso de 1.55% a 1.60%.',
     'Experimento 3 (Estructura de Cuatro Etapas y Propuesta GNN): Recorre las Etapas 1 a 4 para inspeccionar el equilibrio de cámara asumido, el acondicionamiento del transportador de tornillo (DOI 10.1680/geot.2006.56.9.605), la integración de Peck y la propuesta de GNN no entrenada.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Espátula cortando un pudín espeso',
     'analogy_sub': 'Los vacíos subterráneos se propagan hacia arriba como hundimientos suaves en la superficie',
     'force_a_title': 'Presión del Frente de la Cámara (P_face)',
     'force_a_sub': 'Equilibra la presión de la tierra y del agua de los poros para evitar el colapso del terreno',
     'force_b_title': 'Relación de Pérdida de Volumen (V_L)',
     'force_b_sub': 'Cuantifica el terreno perdido que se propaga como asentamiento en la superficie',
     'threshold_title': 'Ventana de Colapso Activo frente a Levantamiento Pasivo',
     'threshold_pass': 'Dentro de la ventana del modelo: La pendiente de la cubeta se mantiene por debajo de 1/500 (V_L inferior a ~1.58%)',
     'threshold_fail': 'Falla: El colapso del frente crea un socavón en la superficie o un levantamiento de la calle',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL E.08-A · CONSERVACIÓN DEL VOLUMEN DEL SUELO EN CUBETAS DE PECK–MAIR',
     'body': 'La integración de S(y) = S_max exp(−y² / 2i²) sobre (−∞, +∞) da como resultado V_s = √(2π) i S_max = V_L (π D² / 4). Con i = K z_0, S_max escala como 1 / z_0 y la pendiente máxima cae en y = ±i.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL E.08-B · PLACA DE ESPECIFICACIONES · CSI 31 71 19 / GEMELO SUBSUPERFICIAL GNN',
     'body': 'Una Red Neuronal de Grafos podría vincular los estratos de los sondeos y los anillos del revestimiento bajo restricciones de Mohr–Coulomb para estimar el asentamiento con decenas de metros de antelación. Propuesta no probada, aún no construida ni verificada.',
 },
}
