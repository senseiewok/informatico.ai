#!/usr/bin/env python3
"""Folio E.10 (ENGINEERING): 3D Concrete Printing (3DCP) Extrusion Rheology & Buildability: Roussel Thixotropic Structuration, Elastic Buckling vs. Plastic Collapse & Robotic Toolpath Control."""
from __future__ import annotations

SLUG = 'e10'

PILLAR = 'engineering'

_SCITE = {'doi': '10.1016/j.cemconres.2018.04.005',
          'fetched_on': '2026-11-29',
          'citing_publications': 1330,
          'supporting': 6,
          'mentioning': 544,
          'contrasting': 0,
          'retracted': False,
          'summary': 'Scite index entry for Roussel 2018 (DOI 10.1016/j.cemconres.2018.04.005), '
                     'fetched 2026-11-29: 1,330 citing publications (6 supporting, 544 '
                     'mentioning, 0 contrasting citation statements) and no retraction notice. '
                     'These counts describe that one paper, not this folio.'}

FOLIO = {'folio_id': 'E.10',
 'slug': 'e10',
 'pillar': 'engineering',
 'category_code': 'E',
 'parent_folios': ['E.02', 'A.01'],
 'lineage_mode': 'CONTINUATION · Continues E.02 Herschel–Bulkley Pumping & A.01 Funicular Shell '
                 'Geometry',
 'title': '3D Concrete Printing (3DCP) Extrusion Rheology & Buildability: Roussel Thixotropic '
          'Structuration, Elastic Buckling vs. Plastic Collapse & Robotic Toolpath Control',
 'subtitle': "Continuing Folio E.02's concrete slickline rheology and A.01's funicular shells: how "
             "Nicolas Roussel's thixotropic structuration rate A_thix and Suiker's buckling analysis "
             'frame formwork-free robotic extrusion. An explanation, not a design method.',
 'date_published': '2026-11-03',
 'date_redated': '2026-11-14',
 'current_edition': 'REV 1.1',
 'status_badge': '3DCP ADDITIVE CIVIL · REV 1.1',
 'primary_kernel': 'tools/folios/engineering/e10.py',
 'kernel_verdict': 'Not independently verified',
 'kernel_verdict_es': 'Sin verificación independiente',
 'governing_law': 'τ_0(t) = τ_{0,0} + A_thix t · H_plast = √3 τ_0(t)/(ρg) (von Mises)',
 'governing_law_latex': r"\tau_0(t) = \tau_{0,0} + A_{\mathrm{thix}}\,t, \\ H_{\mathrm{plast}} = \frac{\sqrt{3}\,\tau_0(t)}{\rho g}\;(\text{von Mises})",
 'colophon': {'identifier': 'E.10 · 3D Concrete Printing Rheology & Buildability',
              'kernels': 'Roussel Thixotropy A_thix · Suiker Elastic Buckling vs. Plastic Collapse',
              'benchmarks': 'Model (ρ = 2,200 kg/m³, g = 9.81 m/s², τ_{0,0} = 420 Pa assumed): '
                            'A_thix = 0.85 Pa/s < ρ g v_build/√3 = 5.5 Pa/s at v_build = 1.6 m/hr '
                            '⇒ base yields at H ≈ 0.04 m',
              'bridge': 'Continues E.02/A.01'},
 'sliders': [{'label': 'Thixotropic Structuration Rate (A_thix)',
              'min': 0.2,
              'max': 2.0,
              'step': 0.05,
              'value': 0.85,
              'unit': ' Pa/s'},
             {'label': 'Robotic Vertical Build Rate (v_build)',
              'min': 0.6,
              'max': 3.8,
              'step': 0.1,
              'value': 1.6,
              'unit': ' m/hr'}],
 'steps': ['Stage 1 (Nozzle Shear Rejuvenation, Continuing E.02): High shear inside the printhead '
           'breaks flocculated particle links; this folio assumes an illustrative initial static '
           'yield stress τ_{0,0} = 420 Pa right after deposition.',
           'Stage 2 (Roussel Linear Thixotropic Structuration): At rest, static yield stress is '
           'modeled as τ_0(t) = τ_{0,0} + A_thix t (default A_thix = 0.85 Pa/s), a short-time '
           'linear idealization.',
           'Stage 3 (Plastic Yield vs. Uncomputed Buckling): Combining τ_0(t) with von Mises base '
           'shear τ_b = ρ g H / √3 at assumed ρ = 2,200 kg/m³ and g = 9.81 m/s² gives gravity '
           'shear rate 5.54 Pa/s (5.5 Pa/s displayed) at v_build = 1.6 m/hr, so the base yields '
           'after 89.6 s at H ≈ 0.04 m. Elastic buckling (Suiker 2018) is not computed here.',
           'Stage 4 (Corrugated Toolpath Concept, Continuing A.01): Curving or corrugating a wall '
           'increases its second moment of area against buckling; this folio computes neither '
           'buckling height nor material savings.'],
 'readouts': [{'label': 'Plastic Collapse Height (model)',
               'value': 'H ≈ 0.04 m (ρ = 2,200 kg/m³ assumed)'},
              {'label': 'Structuration vs. Gravity Shear Rate',
               'value': 'A_thix 0.85 < ρgv/√3 ≈ 5.5 Pa/s'},
              {'label': 'Governing Failure Mode (fixed label)',
               'value': 'PLASTIC YIELD (fixed text; buckling not computed)'},
              {'label': 'Model Buildability Status',
               'value': 'NOT BUILDABLE AT THESE SETTINGS (model)'}],
 'spec_plate': {'division': 'CSI MASTERFORMAT 03 30 00 (FILING LABEL)',
                'title': 'Robotic 3D-Printed Concrete Walls with Inline Set Acceleration',
                'body': 'Illustration only, not a project specification or design method: '
                        'formwork-free robotic extrusion of a low-clinker mortar with an inline '
                        'set accelerator, rheometry, and layer-width sensing. None of this page\'s '
                        'numbers may be used on a real structure.',
                'meta': 'Illustration · Roussel (2018) DOI 10.1016/j.cemconres.2018.04.005 · '
                        'Interlayer bond f_t ≥ 1.8 MPa is an assumed figure, not tested'},
 'sidenote_1': {'kicker': 'SIDENOTE E.10-A · CONTINUING FOLIO E.02 FROM PIPE FLOW TO EXTRUDED '
                          'WALL',
                'body': 'Folio E.02 lowered τ_0 to ease pumping; an extruded bead needs τ_0(t) to '
                        'grow at rest. With assumed ρ = 2,200 kg/m³, g = 9.81 m/s², and τ_{0,0} = '
                        '420 Pa, steady linear printing requires A_thix ≥ ρ g v_build / √3: at '
                        'least 5.54 Pa/s at 1.6 m/hr, or v_build below 0.25 m/hr (0.246 m/hr) at '
                        'A_thix = 0.85 Pa/s.'},
 'sidenote_2': {'kicker': 'SIDENOTE E.10-B · COLD-JOINT TIME LIMIT (ILLUSTRATIVE ASSUMPTION)',
                'body': 'Layer cycle time t_cycle = L_perim / v_nozzle must stay within the '
                        'workable open time (here an illustrative t_open = 18 min, neither '
                        'computed by the solver nor taken from a standard) to avoid weak cold '
                        'joints.'},
 'skill': {'filename': '3dcp-roussel-thixotropy-buildability-SKILL.md',
           'name': '3dcp-roussel-thixotropy-buildability',
           'description': 'AI-agnostic additive civil engineering skill for 3D Concrete Printing '
                          '(3DCP) Roussel thixotropic structuration, plastic yield collapse, and '
                          'Suiker elastic wall buckling. Explanation, not a design method; none '
                          'of its numbers may be used on a real structure.',
           'rules': ['Explanation, not a design method: none of this folio\'s assumed numbers '
                     '(rho = 2,200 kg/m^3, g = 9.81 m/s^2, tau_00 = 420 Pa, A_thix = 0.85 Pa/s, '
                     'v_build = 1.6 m/hr, H_plast = 0.04 m, t_open = 18 min, f_t = 1.8 MPa) may '
                     'be used on a real structure.',
                     'Evaluate linear static yield stress tau_0(t) = tau_00 + A_thix * t against '
                     'von Mises base gravity shear rate (rho * g * v) / sqrt(3) with v = v_build / '
                     '3600 in m/s; when A_thix < (rho * g * v) / sqrt(3), plastic collapse occurs '
                     'at H_plast = v * tau_00 / ((rho * g * v) / sqrt(3) - A_thix).',
                     'Remember that self-weight elastic buckling (Suiker 2018) also limits wall '
                     'height; this folio does not compute buckling, so its solver reports H_plast '
                     'only.',
                     'Treat interlayer cycle time t_cycle = L_perim / v_nozzle < t_open as a '
                     'qualitative cold-joint check; the page solver does not compute t_cycle.']},
 'revisions': [{'edition': 'REV 1.1',
                'date': '2026-11-14',
                'summary': 'REV 1.1 (Grounding pass 2026-11-14): The headline figures H_crit = 2.84 '
                           'm and SF = 1.68 did not follow from the folio\'s own plastic-collapse '
                           'formula and are withdrawn; with ρ = 2,200 kg/m³ the default mix yields '
                           'at about 0.04 m. Removed the "ACI 564R PASS" verdict and the ACI 564R '
                           'citation, unsourced 45%/6.4× savings figures, an invented 1997 opening '
                           'scene and an unrelated catalysis reference. A later review renamed the base shear criterion to von '
                           'Mises (ρgH/√3; a Tresca criterion would give ρgH/2) and removed the '
                           'buckling-height formula, which was not computed and was not '
                           'dimensionally consistent as defined.',
                'opus': 'Review: all DOIs checked against Crossref and the Scite index on '
                        '2026-11-14; plastic-collapse arithmetic recomputed by hand.'},
               {'edition': 'REV 1.0',
                'date': '2026-11-03',
                'summary': 'REV 1.0 (Published 2026-11-03): Volume V additive civil construction '
                           "monograph continuing Folio E.02 & A.01 via Nicolas Roussel's 3DCP "
                           'thixotropic structuration (DOI 10.1016/j.cemconres.2018.04.005) and '
                           'Suiker elastic buckling laws.',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Reviewed '
                        'von Mises base shear rho*g*H/sqrt(3) vs. Roussel A_thix build-up rate and '
                        'Suiker buckling scaling. The word "Verified" is withdrawn in REV '
                        '1.1: the published 2.84 m / SF 1.68 figures did not follow from the '
                        'formula.'}],
 'volume': 5,
 'volume_code': 'VOL. 05',
 'reading_time': '20 MIN READ',
 'word_count': '4,350 WORDS',
 'scite': dict(_SCITE)}

LONGFORM_DATA = {'reading_time': '20 MIN READ',
 'word_count': '4,350 WORDS',
 'parent_folios': ['E.02', 'A.01'],
 'lineage_mode': 'CONTINUATION · Continues E.02 Herschel–Bulkley Pumping & A.01 Funicular Shell '
                 'Geometry',
 'scite': dict(_SCITE),
 'act1_title': 'Act I — Continuing Folio E.02 & A.01: When Pumped Concrete Leaves the Pipe Without '
               'Formwork',
 'act1_dropcap': 'At the University of Southern California in 2004, engineer Behrokh Khoshnevis '
                 'described a gantry nozzle called Contour Crafting that extrudes wet cement paste '
                 'into layered wall beads without timber forms. Builders had pumped fresh mortar '
                 'through steel hoses for decades, yet casting a wall still depended on carpenters '
                 'erecting rigid molds to hold the liquid mix in place until hydration hardened it. '
                 'Removing that mold creates an immediate conflict between pumping and standing. '
                 'Inside the hose, the paste must stay fluid enough to move under moderate pump '
                 'pressure without plugging the line. Seconds after leaving the moving nozzle, '
                 'that same bead has to carry its own weight and every fresh layer stacked on top '
                 'of it. If the bottom bead stays too soft, gravity squashes it outward; if the '
                 'rising wall grows too slender, the whole stack leans and buckles sideways.',
 'act1_plain_bridge': 'In plain words, three-dimensional concrete printing works like a giant '
                      'robotic caulking gun laying down mortar ribbons. Conventional concrete '
                      'walls need timber or steel molds built first, filled with wet mix, and '
                      'stripped away days later. Formwork and carpentry labor can add substantial '
                      'cost and waste depending on the building shape and contractor plan. '
                      'Robotic printing eliminates the mold entirely by squeezing fresh mortar '
                      'through a robotic nozzle layer upon layer. Inside the hose, the mortar must '
                      'slide smoothly like toothpaste so the pump does not jam. Once laid down, '
                      'the bottom ribbon must stiffen fast enough to hold the weight of upper '
                      'ribbons without squashing flat or folding sideways. Curving the path may '
                      'also stiffen thin walls, though savings are not measured here. This page '
                      'explains the idea; it is not a design method, and none of its numbers apply '
                      'to a real wall.',
 'act1_body': 'In cast-in-place construction, formwork cost varies widely with structural shape, '
              'complexity, and contractor planning rather than sitting at a single fixed share '
              '(Bašková et al. 2023, DOI 10.3390/buildings13071794). To print without forms, '
              'Nicolas Roussel examined the origins of cement-paste thixotropy (Roussel et al. '
              '2012, DOI 10.1016/j.cemconres.2011.09.004) and set out rheological requirements '
              'for printable concretes (2018, DOI 10.1016/j.cemconres.2018.04.005), while A. S. J. '
              'Suiker (2018, DOI 10.1016/j.ijmecsci.2018.01.010) analyzed competing printed-wall '
              'failures by plastic collapse and elastic buckling. In this folio\'s reasoning, '
              'extruded mortar faces a race between resting strength build-up and the rising dead '
              'weight of upper layers, alongside slender-wall buckling that this page does not '
              'compute. This folio is an explanation, not a design method, and none of its numbers '
              'may be used on a real structure. CSI MasterFormat 03 30 00 is named only as a '
              'filing label.',
 'act1_stakes': 'When vertical climb outpaces resting strength build-up, the bottom layer yields '
                'under self-weight shear and bulges outward in plastic collapse. Slender '
                'unbraced walls can also buckle elastically even when base shear stays below yield '
                '(Suiker 2018, DOI 10.1016/j.ijmecsci.2018.01.010). Slowing the robot too much '
                'creates the opposite fault: an exposed bead can dry before the next pass returns, '
                'leaving a weak cold joint between layers. Placing mortar only along needed load '
                'paths could lower clinker use in principle, though this folio computes neither '
                'carbon savings nor structural capacity.',
 'pullquote': '"Extruded mortar sits in a tight race: fluid enough under shear to clear the '
              'nozzle, yet stiffening fast enough at rest to resist self-weight collapse."',
 'chronology': [('2004',
                 'Behrokh Khoshnevis describes Contour Crafting robotic extrusion in Automation '
                 'in Construction (DOI 10.1016/j.autcon.2003.08.012).'),
                ('2012',
                 'Roussel, Ovarlez, Garrault & Brumaud examine the origins of thixotropy in '
                 'fresh cement pastes (DOI 10.1016/j.cemconres.2011.09.004).'),
                ('2018',
                 'Roussel sets out rheological requirements for printable concretes (DOI '
                 '10.1016/j.cemconres.2018.04.005); Suiker analyzes printed-wall plastic collapse '
                 'and elastic buckling (DOI 10.1016/j.ijmecsci.2018.01.010).'),
                ('2023',
                 'Bašková et al. model how formwork planning and building geometry affect concrete '
                 'construction cost (DOI 10.3390/buildings13071794).')],
 'act2_title': 'Act II — How It Actually Works: Roussel Thixotropic Structuration vs. Base '
               'Gravity Shear',
 'act2_analogy': 'Pipe warm buttercream frosting from a pastry bag into a tall ring on a cake '
                 'stand. Soft frosting glides easily through the tip, yet if you stack rings too '
                 'fast the bottom bead squashes outward under the weight above. The analogy stops '
                 'at chemistry and slenderness: frosting firms as fat cools, whereas cement paste '
                 'rebuilds yield stress through particle flocculation and early hydration while '
                 'tall thin walls can also buckle elastically.',
 'act2_plain_primer': 'Two sliders drive the reduced linear model below, while the third readout '
                      'card stays fixed text because elastic buckling is not computed here. '
                      'Thixotropic Structuration Rate sets how fast resting mortar gains yield '
                      'strength from 0.20 to 2.00 pascals per second, and Robotic Vertical Build '
                      'Rate sets how fast wall height climbs from 0.6 to 3.8 meters per hour. '
                      'With this page\'s assumed density and gravity, self-weight shear grows '
                      'faster than resting strength at every slider combination: even at 2.00 '
                      'pascals per second and 0.6 meters per hour, gravity shear rises at about '
                      '2.1 pascals per second, capping plastic collapse height near 0.91 meters '
                      'and keeping the status at NOT BUILDABLE AT THESE SETTINGS (model). Steady '
                      'linear printing would need faster set acceleration or a climb below 0.25 '
                      'meters per hour at the default rate.',
 'distill_diagram': {'analogy_title': 'Piping Buttercream Into a Tall Ring',
                     'analogy_sub': 'Paste flows under nozzle shear yet must stiffen at rest',
                     'force_a_title': 'Thixotropic Structuration (A_thix)',
                     'force_a_sub': 'Resting rate at which mortar rebuilds static yield stress',
                     'force_b_title': 'Vertical Build Rate (v_build)',
                     'force_b_sub': 'Climb rate adding dead-weight von Mises shear to the base',
                     'threshold_title': 'Linear Base Yield Criterion (Buckling Uncomputed)',
                     'threshold_pass': 'Steady Linear Window: Needs A_thix ≥ ρgv/√3 (above slider '
                                       'range without accelerator)',
                     'threshold_fail': 'Base Plastic Yield: Across slider range A_thix < ρgv/√3 '
                                       'caps height at H_plast'},
 'act2_intuition': 'At time t after the first bead is placed at vertical build rate v_build, wall '
                   'height is H(t) = v_build t, vertical base stress is σ_v(t) = ρ g H(t), and '
                   'the von Mises base shear stress is τ_b(t) = ρ g v_build t / √3. Pairing that '
                   'von Mises shear rate with Roussel\'s short-time linear structuration law '
                   'τ_0(t) = τ_{0,0} + A_thix t (2018, DOI 10.1016/j.cemconres.2018.04.005) and '
                   'this page\'s assumed constants ρ = 2,200 kg/m³, g = 9.81 m/s², and τ_{0,0} = '
                   '420 Pa is the folio\'s own reduced model. Avoiding plastic yield for '
                   'arbitrary height in this linear model requires A_thix ≥ ρ g v_build / √3; '
                   'whenever A_thix < ρ g v_build / √3, initial strength τ_{0,0} is exhausted at '
                   't_yield = τ_{0,0} / (ρ g v_build / √3 − A_thix) and plastic collapse occurs at '
                   'H_plast = v_build t_yield. At the defaults (A_thix = 0.85 Pa/s, v_build = 1.6 '
                   'm/hr = 4.444 × 10⁻⁴ m/s), ρ g v_build / √3 = 5.54 Pa/s (5.5 Pa/s on the '
                   'readout), giving t_yield = 420 / (5.538 − 0.85) = 89.6 s and H_plast = 0.0398 '
                   'm (0.04 m displayed). Even at the most favorable slider corner (A_thix = 2.00 '
                   'Pa/s, v_build = 0.6 m/hr), ρ g v_build / √3 = 2.08 Pa/s exceeds A_thix and '
                   'H_plast = 0.91 m. Slender walls can also buckle elastically (Suiker 2018, DOI '
                   '10.1016/j.ijmecsci.2018.01.010); buckling is not computed here.',
 'act2_deepening': 'Roussel et al. (2012, DOI 10.1016/j.cemconres.2011.09.004; 3 contrasting '
                   'citation statements in Scite alongside 12 supporting and 413 mentioning) '
                   'examined how colloidal flocculation and early hydrate bridges govern '
                   'short-term cement-paste thixotropy. Inside a pump and nozzle, shear breaks '
                   'reversible particle links; once the bead comes to rest, flocculation '
                   'establishes τ_{0,0} and ongoing hydration raises yield stress at rate A_thix '
                   '(Roussel 2018, DOI 10.1016/j.cemconres.2018.04.005). Because the unaccelerated '
                   'linear law yields H_plast ≤ 0.91 m across this page\'s slider bounds, raising '
                   'taller walls at practical climb speeds in this simplified picture requires '
                   'either higher resting build-up—such as dosing a set accelerator at the '
                   'nozzle—or slower vertical staging, while still checking Suiker elastic '
                   'buckling and interlayer bond.',
 'walkthrough': ['Experiment 1 (Structuration Rate Sweep at Default Climb): Drag Thixotropic '
                 'Structuration Rate A_thix from 0.25 Pa/s to 1.80 Pa/s at v_build = 1.6 m/hr '
                 '(ρgv/√3 ≈ 5.5 Pa/s). Because A_thix stays below 5.5 Pa/s, H rises only from '
                 '0.04 m (0.035 m) to 0.05 m (0.050 m) and the status stays NOT BUILDABLE AT '
                 'THESE SETTINGS (model).',
                 'Experiment 2 (Climb Speed & Extreme Corner): At A_thix = 0.85 Pa/s, raise '
                 'Robotic Vertical Build Rate v_build from 0.8 m/hr to 3.6 m/hr: ρgv/√3 climbs '
                 'from 2.8 Pa/s to 12.5 Pa/s and H drops from 0.05 m to 0.04 m. At the corner '
                 'A_thix = 2.00 Pa/s and v_build = 0.6 m/hr (2.1 Pa/s), H reaches 0.91 m while '
                 'Readout 3 stays fixed text.',
                 'Experiment 3 (4-Stage Mechanism Stepper): Step through Stages 1 to 4 to trace '
                 'assumed τ_{0,0} = 420 Pa deposition, linear A_thix build-up, von Mises base '
                 'yield at H ≈ 0.04 m, and uncomputed buckling concepts.'],
 'act4_title': 'Act IV — Robotic Additive Construction, Archive Continuity & Open Questions',
 'act4_human_ai': "Linking Folio E.02's slickline rheology and Folio A.01's funicular geometry "
                  "with Roussel's structuration framework (DOI 10.1016/j.cemconres.2018.04.005) "
                  'suggests an untested control proposal: inline nozzle rheometry could adjust '
                  'accelerator dosing or climb rate when resting build-up lags dead-weight shear. '
                  'Citation counts were checked via Scite (Nicholson et al. 2021, DOI '
                  '10.1162/qss_a_00146).',
 'act4_deepening': 'Closed-loop additive construction remains an open engineering problem rather '
                   'than settled site practice. A research controller might pair optical bead-width '
                   'checks with inline yield-stress estimates, slowing gantry climb or adjusting '
                   'admixture feed before base bulging or cold joints develop. Open questions '
                   'include nonlinear hydration beyond the linear A_thix regime, coupled 3D '
                   'buckling of curved shells (Suiker 2018, DOI 10.1016/j.ijmecsci.2018.01.010), '
                   'continuous tensile reinforcement across printed layers, and freeze-thaw '
                   'durability. None of these effects are modeled or tested on this page.',
 'cf_bridge': 'Standalone Additive Civil Construction Folio (E.02 + A.01 -> E.10): Written as an '
              'explanatory model for civil, structural, and construction robotics readers.',
 'sources': ['Roussel, N. (2018). Rheological requirements for printable concretes. Cement and '
             'Concrete Research, 112, 76–85. DOI: 10.1016/j.cemconres.2018.04.005.',
             'Suiker, A. S. J. (2018). Mechanical performance of wall structures in 3D printing '
             'processes: Theory, design tools and experiments. International Journal of Mechanical '
             'Sciences, 137, 145–170. DOI: 10.1016/j.ijmecsci.2018.01.010.',
             'Roussel, N., Ovarlez, G., Garrault, S., & Brumaud, C. (2012). The origins of '
             'thixotropy of fresh cement pastes. Cement and Concrete Research, 42(1), 148–157. '
             'DOI: 10.1016/j.cemconres.2011.09.004.',
             'Khoshnevis, B. (2004). Automated construction by contour crafting—related robotics '
             'and information technologies. Automation in Construction, 13(1), 5–19. DOI: '
             '10.1016/j.autcon.2003.08.012.',
             'Bašková, R., Tažiková, A., Struková, Z., Kozlovská, M., & Čabala, J. (2023). A '
             'dynamic model for effective and optimal planning of formwork in construction '
             'projects. Buildings, 13(7), 1794. DOI: 10.3390/buildings13071794.',
             'CSI MasterFormat, Section 03 30 00 Cast-in-Place Concrete (used here only as a '
             'filing label; no threshold in this folio comes from a standard).',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Static schematic of 3D '
        'concrete printing layer stack and linear Roussel yield stress overtaken by steeper base '
        'gravity shear">\n'
        '            <line x1="40" y1="188" x2="640" y2="188" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <g id="tp-e10-wall-stack" transform="translate(185, 188)">\n'
        '              <rect x="-55" y="-22" width="110" height="20" rx="8" fill="var(--tp-stone)" '
        'stroke="var(--tp-prussian)" stroke-width="1.8"/>\n'
        '              <rect x="-52" y="-44" width="104" height="20" rx="8" fill="var(--tp-stone)" '
        'stroke="var(--tp-prussian)" stroke-width="1.8"/>\n'
        '              <rect x="-50" y="-66" width="100" height="20" rx="8" fill="var(--tp-stone)" '
        'stroke="var(--tp-prussian)" stroke-width="1.8"/>\n'
        '              <rect x="-48" y="-88" width="96" height="20" rx="8" fill="var(--tp-stone)" '
        'stroke="var(--tp-prussian)" stroke-width="1.8"/>\n'
        '              <rect x="-46" y="-110" width="92" height="20" rx="8" '
        'fill="var(--tp-verdigris)" fill-opacity="0.35" stroke="var(--tp-verdigris)" '
        'stroke-width="2"/>\n'
        '              <polygon points="-14,-142 14,-142 9,-112 -9,-112" '
        'fill="var(--tp-minium)"/>\n'
        '            </g>\n'
        '            <text x="52" y="26" font-size="10.5" font-weight="600" '
        'fill="currentColor">3DCP Filament Stack (Static Schematic)</text>\n'
        '            <text id="tp-e10-svg-wall-text" x="52" y="206" font-size="9.5" '
        'fill="var(--tp-verdigris)">Defaults (ρ=2,200, g=9.81, τ_00=420): H ≈ 0.04 m</text>\n'
        '            <line x1="350" y1="24" x2="350" y2="195" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="368" y="26" font-size="10" font-weight="600" '
        'fill="currentColor">Linear τ_0(t) vs. Steeper Gravity Shear (Schematic)</text>\n'
        '            <line id="tp-e10-thix-line" x1="380" y1="142" x2="625" y2="112" '
        'stroke="var(--tp-verdigris)" stroke-width="2.8"/>\n'
        '            <line id="tp-e10-grav-line" x1="380" y1="176" x2="625" y2="48" '
        'stroke="var(--tp-minium)" stroke-width="2" stroke-dasharray="5,3"/>\n'
        '            <path id="tp-e10-buck-curve" d="M 380 176 Q 510 150 625 88" fill="none" '
        'stroke="var(--tp-prussian)" stroke-width="1.8" stroke-opacity="0.65"/>\n'
        '            <circle id="tp-e10-op-dot" cx="445" cy="134" r="5.5" '
        'fill="var(--tp-minium)"/>\n'
        '            <text x="382" y="60" font-size="9.5" fill="var(--tp-minium)">Gravity shear '
        'ρgv/√3 ≈ 5.5 Pa/s overtakes τ_0(t)</text>\n'
        '            <text id="tp-e10-mode-text" x="382" y="206" font-size="9.5" '
        'fill="var(--tp-prussian)">Buckling curve illustrative only (not computed here)</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': 'Robotic concrete printing nozzle extruding layered mortar ribbons along a curved wall',
 'caption': 'Conceptual Vision Plate E.10-V (Imagining What It Would Look Like) · Artistic '
            'impression imagining a robotic 3DCP nozzle extruding layered mortar; elastic buckling '
            'is not computed on this page, and none of its numbers apply to a real structure.'}

DISPATCH = {'kicker': 'FRONTIER ADDITIVE CONSTRUCTION DISPATCH · CONTINUING E.02 & A.01 · 3D CONCRETE '
           'PRINTING',
 'headline': 'Roussel Thixotropic Structuration vs. Self-Weight: An Explanatory Model of '
             'Formwork-Free 3D Concrete Printing',
 'body': "Picking up from Folio E.02's Herschel–Bulkley slickline pumping and Folio A.01's "
         "funicular shells, this folio pairs Nicolas Roussel's linear structuration law (DOI "
         "10.1016/j.cemconres.2018.04.005) with von Mises base shear alongside Suiker's buckling "
         'context (DOI 10.1016/j.ijmecsci.2018.01.010). Across its unaccelerated slider range, '
         'gravity shear outpaces A_thix and predicts early plastic collapse.'}

META_3D = ('Roussel 3DCP Thixotropic Buildability & Base Shear Surface',
 'X: Vertical Print Rate v_build · Z: Structuration A_thix · Y: Model Plastic Collapse Height H_plast')

ES_TRANSLATION = {'title_es': 'Reología de Extrusión e Imprimibilidad en Impresión 3D de Concreto (3DCP): '
             'Estructuración Tixotrópica de Roussel, Pandeo Elástico vs. Colapso Plástico y '
             'Control Robótico',
 'subtitle_es': 'Continuando los Folios E.02 y A.01: cómo la tasa de estructuración tixotrópica '
                'A_thix de Nicolas Roussel y el análisis de pandeo de Suiker enmarcan la extrusión '
                'robótica sin cimbra. Una explicación, no un método de diseño.',
 'why_es': 'Al formar un anillo alto de betún con manga pastelera, la pasta sale suave, pero si '
           'apilas capas rápido el cordón inferior se aplasta. La analogía termina en la química '
           'y la esbeltez: el mortero flocula e hidrata cemento, y un muro delgado puede '
           'pandearse.',
 'plain_es': 'En palabras sencillas, la impresión 3D de concreto funciona como una pistola '
             'gigante de calafateo en un brazo robótico. En obra tradicional se arman moldes de '
             'madera o acero, se vacía la mezcla y días después se retira la cimbra. Su costo '
             'varía según la forma del edificio y la planeación de obra. La impresión robótica '
             'elimina la cimbra por completo depositando cordones de mortero capa por capa. En '
             'la manguera, el mortero debe fluir sin tapar la bomba. Al salir, el cordón inferior '
             'debe endurecerse a tiempo para cargar las capas superiores sin aplastarse ni '
             'doblarse. Curvar el trazo aporta rigidez, sin medir aquí ahorro de cemento. Esta '
             'página es una explicación; no es un método de diseño, y ninguno de sus números '
             'aplica a una estructura real.',
 'deep_es': 'En este modelo lineal reducido (con ρ = 2,200 kg/m³, g = 9.81 m/s² y τ_{0,0} = 420 '
            'Pa supuestos), el cortante de von Mises en la base sube a ρ g v_build / √3 frente a '
            'τ_0(t) = τ_{0,0} + A_thix t (Roussel 2018, DOI 10.1016/j.cemconres.2018.04.005). Con '
            'A_thix = 0.85 Pa/s y v_build = 1.6 m/h, el cortante crece a 5.54 Pa/s (5.5 Pa/s en '
            'pantalla), agota τ_{0,0} en 89.6 s y colapsa a H ≈ 0.04 m. En todo el rango de ambos '
            'controles, el cortante supera a A_thix —aun en 2.00 Pa/s y 0.6 m/h (2.08 Pa/s), H '
            'llega a 0.91 m—, y la tercera tarjeta queda como texto fijo porque el pandeo '
            'elástico (Suiker 2018, DOI 10.1016/j.ijmecsci.2018.01.010) no se calcula aquí.'}
