#!/usr/bin/env python3
"""Folio A.12 (ARCHITECTURE): Tensegrity Cable-Strut Domes & Radiative Sky-Cooling Envelopes: Pellegrino Equilibrium Nullspaces, Prestress Stiffening & Zero-Energy Cooling."""
from __future__ import annotations

SLUG = 'a12'

PILLAR = 'architecture'

FOLIO = {'folio_id': 'A.12',
 'slug': 'a12',
 'pillar': 'architecture',
 'category_code': 'A',
 'parent_folios': ['A.04', 'A.08', 'A.10'],
 'lineage_mode': 'SYNTHESIS · Synthesizes A.04 Lightweight Exoskeletons, A.08 Radiative '
                 'Sky-Cooling & A.10 Deployable Skins',
 'title': 'Tensegrity Cable-Strut Domes & Radiative Sky-Cooling Envelopes: Pellegrino Equilibrium '
          'Nullspaces, Prestress Stiffening & Zero-Energy Cooling',
 'subtitle': 'Synthesizing Folios A.04, A.08, and A.10: an explanatory model—not a structural '
             'design method—pairing a 3-strut Snelson tensegrity prism equilibrium solver with a '
             'separate exterior 8–13 μm sky-cooling calculation.',
 'date_published': '2026-11-07',
 'date_redated': '2026-12-29',
 'current_edition': 'REV 1.2',
 'status_badge': 'TENSEGRITY & SKY-COOL · REV 1.2',
 'primary_kernel': 'skills/architecture/a12/verify_a12_tensegrity_skycooling.py',
 'governing_law': 'A t = f · K_T = K_E + K_G(t_0) ≻ 0 · q_net(T_a) = q_sky_net(T_a) − (1 − R_solar) I_sun',
 'governing_law_latex': r"A t = f, \quad K_T = K_E + K_G(t_0) \succ 0, \\ q_{\mathrm{net}}(T_a) = q_{\mathrm{sky,net}}(T_a) - (1 - R_{\mathrm{solar}}) I_{\mathrm{sun}}",
 'colophon': {'identifier': 'A.12 · Tensegrity Frameworks & Exterior 8–13 μm Sky-Cooling Pairing',
              'kernels': 'Pellegrino–Calladine 3-Strut Prism (s = 1, m = 1) · Tangent K_G(t_0) · '
                         'Linear 8–13 μm Sky-Cooling Model',
              'benchmarks': '3-strut prism (R = 3 m, H = 4 m, t_0 = 185 kN): uᵀK_Gu = +130.9 kN/m '
                            'free-free (+65.5 pinned), strut −303.6 kN, ring +129.3 kN · '
                            'q_net(T_a, 0.96) = 98.4 W/m² ⇒ ΔT ≈ −5.2 °C',
              'bridge': 'Synthesizes A.04/A.08/A.10 · Analogy: cellular tensegrity hypothesis '
                        '(Ingber 1993) ↔ prestressed cable nets'},
 'sliders': [{'label': 'Cable Prestress Self-Stress Level',
              'min': 40.0,
              'max': 320.0,
              'step': 5.0,
              'value': 185.0,
              'unit': ' kN'},
             {'label': '8–13 μm Atmospheric Window Emissivity',
              'min': 0.7,
              'max': 0.99,
              'step': 0.01,
              'value': 0.96,
              'unit': 'ε = '}],
 'steps': ['Stage 1 (3-Strut Prism): Three disjoint struts (1.089 m clearance) float inside nine '
           'cables at R = 3 m, H = 4 m, θ = 30° (Calladine 1978, DOI 10.1016/0020-7683(78)90052-5).',
           'Stage 2 (Subspaces): With j = 6, b = 12, b − 3j + 6 = 0; 18 × 12 matrix A (Pellegrino '
           '& Calladine 1986, DOI 10.1016/0020-7683(86)90014-4) has rank 11, s = 1, m = 1.',
           'Stage 3 (Geometric Stiffness): Summing all 12 members at t_0 = 185 kN gives '
           'uᵀK_Gu = +130.9 kN/m free-free (+65.5 pinned), strut −303.6 kN, ring +129.3 kN. '
           'Explanation only, not a design method.',
           'Stage 4 (Sky-Cooling Arithmetic): With R_solar = 0.97 (Raman et al. 2014, DOI '
           '10.1038/nature13883), I_sun = 1,000 W/m² (30.0 W/m² absorbed), q_sky = 133.75 ε W/m², '
           'and fixed h_comb = 18.9 W/(m²·K), ε = 0.96 gives q_net = 98.4 W/m² and ΔT ≈ −5.2 °C.'],
 'readouts': [{'label': 'Mechanism Stiffness uᵀ K_G(t_0) u',
               'value': '+130.9 kN/m (3-Strut Prism, Free-Free)'},
              {'label': 'Equilibrium Forces (A t_0 = 0)',
               'value': 'Strut −303.6 kN · Ring +129.3 kN (s=1, m=1)'},
              {'label': 'Net Daytime Sky-Cooling Flux',
               'value': '98.4 W/m² at T_a · ΔT ≈ −5.2 °C (Model)'},
              {'label': 'A.12 Model Boundary',
               'value': 'EXPLANATORY MODEL · NOT A DESIGN METHOD'}],
 'spec_plate': {'division': 'EXPLANATORY PAIRING · CSI 05 16 00 / 13 31 23 (NOT A DESIGN SPEC)',
                'title': 'Illustrative Pairing: 3-Strut Prism & 8–13 μm Sky-Cooling Arithmetic',
                'body': 'Explanatory pairing only, not a design method: a 3-strut tensegrity '
                        'solver paired conceptually with linear exterior roof-cooling arithmetic '
                        '(Raman et al. 2014 HfO₂/SiO₂ mirror; Mandal et al. 2018 porous '
                        'P(VdF-HFP) films). Not for real structures.',
                'meta': 'Pellegrino & Calladine 1986 · Raman et al. 2014 · Mandal et al. 2018 · '
                        'verify_a12_tensegrity_skycooling.py'},
 'sidenote_1': {'kicker': 'SIDENOTE A.12-A · ANALOGIES · SPOKED WHEELS, CELLS & SILVER ANTS',
                'body': 'Pretensioned bicycle spokes carry load by relieving tension inside a '
                        'stiff rim. Ingber (1993, DOI 10.1242/jcs.104.3.613) proposed a '
                        'tensegrity-like cytoskeleton model, while Saharan silver ant hairs '
                        'boost solar reflection and mid-IR emission (Shi et al. 2015, DOI '
                        '10.1126/science.aab3564).'},
 'sidenote_2': {'kicker': 'SIDENOTE A.12-B · OPEN TOOLS & THERMAL BOUNDARY',
                'body': 'compas-dev/compas and NREL/EnergyPlus can model statics and heat balance '
                        'separately; neither ran here. A cool roof surface does not replace '
                        'ventilation or offer heatwave safety guidance.'},
 'skill': {'filename': 'tensegrity-nullspace-skycooling-SKILL.md',
           'name': 'tensegrity-nullspace-skycooling',
           'description': 'Explanatory companion for Pellegrino-Calladine 3-strut tensegrity '
                          'prism subspaces (s=1, m=1), tangent prestress stiffness K_G(t_0), and '
                          'linear exterior 8-13 um sky-cooling arithmetic. Explanation only, not a '
                          'design method; no folio number may be used on a real structure.',
           'rules': ['Explanation only, not a structural or thermal design method: none of this '
                     "folio's numbers (185 kN, +130.9 kN/m, +65.5 kN/m, -303.6 kN, +129.3 kN, "
                     '98.4 W/m^2, -5.2 C) may be used on a real structure.',
                     'Verify 3-strut prism equilibrium subspaces A t = 0 and geometric stiffness '
                     'u^T K_G(t_0) u > 0 summing all 12 members (positive cable terms and negative '
                     'strut terms; Pellegrino & Calladine 1986, DOI '
                     '10.1016/0020-7683(86)90014-4); state free-free vs pinned-base normalization '
                     'and note that strut buckling, cable slackening, wind, and ponding are omitted.',
                     'Keep sky-cooling arithmetic separate from statics: q_net(T_a, eps) = '
                     '133.75*eps - 30.0 W/m^2 and Delta T = -q_net / 18.9 scale an assumed '
                     'constant linearly at fixed R_solar = 0.97, I_sun = 1,000 W/m^2, and h_comb = '
                     '18.9 W/(m^2*K); they are not a Planck spectral integral.']},
 'revisions': [{'edition': 'REV 1.2',
                'date': '2026-12-29',
                'summary': 'REV 1.2 (2026-12-29): Replaced uncomputed placeholders (+42.8 kN/m, '
                           '12.4 kg/m²) with a live 3-strut Snelson prism solver (R = 3 m, H = 4 m, '
                           'θ = 30°, s = 1, m = 1) and linear 8–13 μm sliders in solvers.mjs, '
                           'backed by verify_a12_tensegrity_skycooling.py. Shortened EN/ES-MX '
                           'prose and fixed Spanish terminology.',
                'opus': 'Two independent reviewers read the plan and diff; matrix, closed-form, '
                        'planted-defect, and Python-vs-Node parity ran via unittest.'},
               {'edition': 'REV 1.1',
                'date': '2026-11-14',
                'summary': 'REV 1.1 (2026-11-14): Grounding pass removing dramatized scenes, '
                           'unbuilt canopy claims, and unsourced mass/energy figures.',
                'opus': 'DOIs checked in Crossref and Scite; cooling arithmetic recomputed.'},
               {'edition': 'REV 1.0',
                'date': '2026-11-07',
                'summary': 'REV 1.0 (2026-11-07): Initial synthesis pairing Pellegrino & Calladine '
                           '(1986) with Raman et al. (2014).',
                'opus': 'Initial check of Calladine count b - 3j + 6 = s - m.'}],
 'volume': 6,
 'volume_code': 'VOL. 06',
 'reading_time': '10 MIN READ',
 'word_count': '2,550 WORDS',
 'scite': {'doi': '10.1126/science.aat9513',
           'fetched_on': '2026-11-21',
           'citing_publications': 2339,
           'supporting': 24,
           'mentioning': 1653,
           'contrasting': 4,
           'retracted': False,
           'summary': 'Scite index entry [observed: Scite ML citation classification, accessed '
                      '2026-11-21] for Mandal et al., Hierarchically porous polymer coatings for '
                      'highly efficient passive daytime radiative cooling (DOI '
                      '10.1126/science.aat9513): 2,339 citing publications (distinct from statement '
                      'tallies: 24 supporting, 1,653 mentioning, 4 contrasting) and no retraction '
                      "notice. Those counts describe that paper, not this folio's untested pairing."}}

LONGFORM_DATA = {'reading_time': '10 MIN READ',
 'word_count': '2,550 WORDS',
 'parent_folios': ['A.04', 'A.08', 'A.10'],
 'lineage_mode': 'SYNTHESIS · Synthesizes A.04 Lightweight Exoskeletons, A.08 Radiative '
                 'Sky-Cooling & A.10 Deployable Skins',
 'scite': {'doi': '10.1126/science.aat9513',
           'fetched_on': '2026-11-21',
           'citing_publications': 2339,
           'supporting': 24,
           'mentioning': 1653,
           'contrasting': 4,
           'retracted': False,
           'summary': 'Scite index entry [observed: Scite ML citation classification, accessed '
                      '2026-11-21] for Mandal et al., Hierarchically porous polymer coatings for '
                      'highly efficient passive daytime radiative cooling (DOI '
                      '10.1126/science.aat9513): 2,339 citing publications (distinct from statement '
                      'tallies: 24 supporting, 1,653 mentioning, 4 contrasting) and no retraction '
                      "notice. Those counts describe that paper, not this folio's untested pairing."},
 'act1_title': "Act I — Snelson's struts hanging in a web of cords",
 'act1_dropcap': 'In the late 1940s, the art student Kenneth Snelson met Buckminster Fuller at '
                 'Black Mountain College in North Carolina. Snelson built small sculptures in '
                 'which wooden struts hung apart inside a taut web of cords. Fuller named the '
                 'principle tensegrity, blending tension and integrity to describe isolated '
                 'compression bars held inside continuous tension. On paper, pin-jointed frames '
                 'of that kind look loose and unstable. At Cambridge in 1978 and 1986, '
                 'Christopher Calladine and Sergio Pellegrino showed how to count both their '
                 'internal states of self-stress and their small mechanism motions. They also '
                 'showed when initial cable pull stiffens a frame that would otherwise sway. '
                 'This folio pairs a three-strut tensegrity prism solver with a separate exterior '
                 'roof-cooling calculation. It is an explanation, not a structural design method, '
                 'and none of its numbers may be used on a real structure.',
 'act1_plain_bridge': 'In plain words, a long beam spanning a hall bends under its own weight. '
                      'Its top edge squeezes while its bottom stretches. Thin steel cables cannot '
                      'resist squeezing, yet they carry heavy pull for their weight. In a '
                      'prestressed cable canopy, short compression struts push outward against a '
                      'continuous net of taut cables anchored at a perimeter ring. Tightening '
                      'those cables before weather loads arrive adds geometric stiffness to small '
                      'sway modes in an idealized pin-jointed model. Separately, physics teams '
                      'tested bright polymer and multilayer films that reflect sunlight while '
                      'shedding heat upward through a clear infrared sky band. Pairing such a '
                      'film with a cable roof remains an untested concept, and cooling a surface '
                      'does not replace ventilation or heatwave safety. This folio is an '
                      'explanation, not a design method, and none of its numbers may be used on a '
                      'real structure.',
 'act1_body': 'Calladine (1978, DOI 10.1016/0020-7683(78)90052-5) generalized Maxwell’s 1864 '
              'frame count to track self-stress states and mechanisms; Pellegrino and Calladine '
              '(1986, DOI 10.1016/0020-7683(86)90014-4) extracted the four subspaces of matrix A '
              'to test first-order prestress stiffening. Separately, Raman et al. (2014, DOI '
              '10.1038/nature13883) and Mandal et al. (2018, DOI 10.1126/science.aat9513) '
              'measured daytime sub-ambient cooling on HfO₂/SiO₂ mirrors and porous P(VdF-HFP) '
              "films. 'Zero-energy cooling' here refers only to passive emission in those lab "
              'films, not whole-building cooling. This folio is an explanation, not a design '
              'method.',
 'act1_stakes': 'Long-span roofs face dead weight, wind uplift, ponding, and asymmetric loads. '
                'Cable-strut frames shift tension to slender cables and compression to short '
                'struts, trading bending depth for high ring anchorage forces. Pairing a '
                'tensegrity module with a radiative roof film remains untested: this folio '
                'estimates no building steel mass or indoor cooling.',
 'pullquote': '"In an idealized pin-jointed model, cable prestress adds positive geometric '
              'stiffness across all 12 members; in separate material tests, 8–13 μm emitters '
              'cool below ambient air."',
 'chronology': [('1948–1962',
                 "Snelson's floating-strut sculptures and Fuller's term 'tensegrity'."),
                ('1978–1986',
                 'Calladine (DOI 10.1016/0020-7683(78)90052-5) and Pellegrino (DOI '
                 '10.1016/0020-7683(86)90014-4) formalize matrix subspaces and prestress '
                 'stiffening.'),
                ('2014–2018',
                 'Raman et al. (DOI 10.1038/nature13883) and Mandal et al. (DOI '
                 '10.1126/science.aat9513) report daytime radiative cooling below ambient.')],
 'act2_title': 'Act II — Intuition: Prestress Stiffening & 8–13 μm Emission',
 'act2_analogy': 'Picture a spoked bicycle wheel. A loose spoke bends between two fingers, yet '
                 'tightening every spoke inside a rigid rim carries a rider by relieving existing '
                 'tension. Where the analogy stops: a bicycle rim sees predictable hub loads, '
                 'whereas a cable-strut roof faces wind uplift, ponding, cable creep, strut '
                 'buckling, and support movement.',
 'act2_plain_primer': 'Below, two live sliders drive separate models. Cable Prestress sets '
                      'saddle-cable tension on a 3-strut tensegrity prism (radius 3 m, height '
                      '4 m) and updates forces and mechanism stiffness. Emissivity scales the '
                      'exterior sky-cooling flux linearly. (The earlier Snip-a-Cable canvas is '
                      'a separate 6-strut interactive toy.)',
 'distill_diagram': {'analogy_title': 'Spoked Bicycle Wheel (Analogy)',
                     'analogy_sub': 'Pretensioned spokes carry load by relieving tension inside a '
                                    'stiff rim',
                     'force_a_title': 'Cable Prestress Self-Stress Level (t_0)',
                     'force_a_sub': 'Drives 3-strut prism forces and uᵀK_G(t_0)u live',
                     'force_b_title': '8–13 μm Atmospheric Window Emissivity (ε)',
                     'force_b_sub': 'Linearly scales assumed sky exchange at fixed h_comb',
                     'threshold_title': 'Prestress Stiffening: uᵀ K_G(t_0) u > 0 (All 12 Members)',
                     'threshold_pass': 'At 185 kN & ε = 0.96: +130.9 kN/m · 98.4 W/m² · −5.2 °C',
                     'threshold_fail': 'Slack cables (t_0 ≤ 0) lose stiffening; real buckling/wind '
                                       'unmodeled'},
 'act2_intuition': "Calladine (1978, DOI 10.1016/0020-7683(78)90052-5) wrote b − 3j + 6 = s − m, "
                   'and Pellegrino & Calladine (1986, DOI 10.1016/0020-7683(86)90014-4) solved '
                   'A t = f via matrix subspaces. The Deep Lab solves a 3-strut Snelson prism: '
                   'j = 6 joints (R = 3.0 m, H = 4.0 m, twist θ = 30°) and b = 12 members—6 ring '
                   'cables (L_h = √3 R = 5.196 m), 3 inclined saddle cables (B_k–T_k, '
                   'L_v = √(H² + (2 − √3) R²) = 4.291 m), and 3 disjoint struts (B_k–T_{k+1}, '
                   'L_s = √(H² + (2 + √3) R²) = 7.042 m, clearance 1.089 m). At θ = 30°, 18 × 12 '
                   'matrix A has rank 11 (tol 10⁻¹⁰), giving s = 1 self-stress (force densities '
                   'q_m = t_m / L_m: q_s = −q_v, q_h = q_v / √3) and m = 1 internal mechanism u '
                   'orthogonal to 6 rigid-body modes (twist 25° yields rank 12, s = m = 0). At '
                   't_0 = 185 kN, strut force is −303.6 kN and ring tension is +129.3 kN. Summing '
                   'all 12 members (positive cables, negative struts) in K_G(t_0) gives free-free '
                   'unit-norm (‖u‖₂ = 1 in ℝ¹⁸) stiffness uᵀ K_G u = (8√3 H² / (4H² + R²)) '
                   '(t_0 / L_v) = +130.9 kN/m; pinning the bottom ring (ℝ⁹) halves it to +65.5 '
                   'kN/m. This checks first-order stiffening only, not buckling or slackening.',
 'act2_deepening': 'Separately, q_net(T_a, ε) = ε q_sky,ref − (1 − R_solar) I_sun linearly scales '
                   'an assumed constant rather than integrating Planck spectra. With R_solar = '
                   '0.97 (Raman et al. 2014, DOI 10.1038/nature13883) and assumed I_sun = 1,000 '
                   'W/m² (30.0 W/m² absorbed), scaling assumed q_sky,ref = 133.75 W/m² at fixed '
                   'h_comb = 18.9 W/(m²·K) (freezing R_solar, humidity, and 4εσT_a³) gives at '
                   'ε = 0.96: q_sky,net = 128.4 W/m², q_net = 98.4 W/m², and ΔT ≈ −5.2 °C '
                   '(heating crossover ε ≈ 0.224). Raman et al. (2014) measured 4.9 °C below '
                   'ambient; Mandal et al. (2018, DOI 10.1126/science.aat9513) measured about '
                   '6 °C on porous P(VdF-HFP). Not for real structures.',
 'walkthrough': ['Experiment 1 (Prestress t_0): Sweep 40–320 kN (default 185 kN). Stiffness '
                 'scales from +28.3 to +226.5 kN/m (+130.9), strut from −65.6 to −525.2 kN '
                 '(−303.6), and ring from +28.0 to +223.7 kN (+129.3).',
                 'Experiment 2 (Emissivity ε): Sweep 0.70–0.99 (default 0.96). Linear flux shifts '
                 'from 63.6 to 102.4 W/m² (98.4) and estimated ΔT from −3.4 to −5.4 °C (−5.2).',
                 'Experiment 3 (Verifier): Step Stages 1–4 or run '
                 'verify_a12_tensegrity_skycooling.py offline to check A, K_G(t_0), and cooling.'],
 'act4_title': 'Act IV — Open Questions: Form-Finding & Weathering',
 'act4_human_ai': 'compas-dev/compas (https://github.com/compas-dev/compas) and NREL/EnergyPlus '
                  '(https://github.com/NREL/EnergyPlus) model statics and heat balance '
                  'independently; neither ran here. Pairing cable nets with porous coatings '
                  '(Mandal et al. 2018, DOI 10.1126/science.aat9513) is untested, and −5.2 °C '
                  'describes a modeled roof surface, not plaza air.',
 'act4_deepening': 'Real prototypes require nonlinear checks for slackening, strut buckling, '
                   'wind flutter, ponding, anchorage, and ground radiation. Coating durability '
                   'under ultraviolet light, cyclic strain, humidity, and dust remains open. No '
                   'number here may be used in design.',
 'cf_bridge': 'Explanatory Monograph (A.04 + A.08 + A.10 → A.12): 3-strut Snelson prism solver '
              'and separate linear sky-cooling arithmetic; not a structural design method.',
 'sources': ['Mandal, J., Fu, Y., Overvig, A. C., Jia, M., Sun, K., Shi, N. N., Zhou, H., Xiao, '
             'X., Yu, N., & Yang, Y. (2018). Hierarchically porous polymer coatings for highly '
             'efficient passive daytime radiative cooling. Science, 362(6412), 315–319. DOI: '
             '10.1126/science.aat9513.',
             'Pellegrino, S., & Calladine, C. R. (1986). Matrix analysis of statically and '
             'kinematically indeterminate frameworks. International Journal of Solids and '
             'Structures, 22(4), 409–428. DOI: 10.1016/0020-7683(86)90014-4.',
             "Calladine, C. R. (1978). Buckminster Fuller's 'Tensegrity' structures and Clerk "
             "Maxwell's rules for the construction of stiff frames. International Journal of "
             'Solids and Structures, 14(2), 161–172. DOI: 10.1016/0020-7683(78)90052-5.',
             'Raman, A. P., Anoma, M. A., Zhu, L., Rephaeli, E., & Fan, S. (2014). Passive '
             'radiative cooling below ambient air temperature under direct sunlight. Nature, 515, '
             '540–544. DOI: 10.1038/nature13883.',
             'Ingber, D. E. (1993). Cellular tensegrity: defining new rules of biological design '
             'that govern the cytoskeleton. Journal of Cell Science, 104(3), 613–627. DOI: '
             '10.1242/jcs.104.3.613.',
             'Shi, N. N., Tsai, C.-C., Camino, F., Bernard, G. D., Yu, N., & Wehner, R. (2015). '
             'Keeping cool: Enhanced optical reflection and radiative heat dissipation in Saharan '
             'silver ants. Science, 349(6245), 298–301. DOI: 10.1126/science.aab3564.',
             'Open-Source Context: NREL/EnergyPlus (https://github.com/NREL/EnergyPlus) & '
             'compas-dev/compas (https://github.com/compas-dev/compas). Named as tools a reader '
             'could inspect; neither was run for this folio.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="3-Strut '
        'Snelson Tensegrity Prism and Separate 8-13 Micrometer Exterior Sky-Cooling '
        'Arithmetic Schematic">\n'
        '            <line x1="35" y1="188" x2="645" y2="188" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <text x="44" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">3-Strut Snelson Prism (R=3 m, H=4 m, θ=30°): s=1, m=1</text>\n'
        '            <path d="M 48 164 Q 198 46 348 164" fill="none" stroke="var(--tp-verdigris)" '
        'stroke-width="2.4" stroke-dasharray="6,3"/>\n'
        '            <line x1="112" y1="96" x2="146" y2="152" stroke="var(--tp-prussian)" '
        'stroke-width="4"/>\n'
        '            <line x1="198" y1="72" x2="198" y2="138" stroke="var(--tp-prussian)" '
        'stroke-width="4"/>\n'
        '            <line x1="284" y1="96" x2="250" y2="152" stroke="var(--tp-prussian)" '
        'stroke-width="4"/>\n'
        '            <g id="tp-a12-cable-net" stroke="var(--tp-minium)" stroke-width="2.1">\n'
        '              <line x1="48" y1="164" x2="146" y2="152"/>\n'
        '              <line x1="146" y1="152" x2="198" y2="138"/>\n'
        '              <line x1="198" y1="138" x2="250" y2="152"/>\n'
        '              <line x1="250" y1="152" x2="348" y2="164"/>\n'
        '            </g>\n'
        '            <text id="tp-a12-stiff-text" x="44" y="178" font-size="9.5" fill="var(--tp-prussian)">3-Strut Prism: '
        'uᵀK_Gu = +130.9 kN/m · Strut −303.6 kN</text>\n'
        '            <line x1="376" y1="24" x2="376" y2="192" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="394" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">Separate 8–13 μm Exterior Sky-Cooling Model</text>\n'
        '            <path d="M 398 148 Q 515 112 632 148" fill="var(--tp-stone)" '
        'fill-opacity="0.35" stroke="var(--tp-verdigris)" stroke-width="3"/>\n'
        '            <line x1="445" y1="42" x2="465" y2="126" stroke="var(--tp-minium)" '
        'stroke-width="2"/>\n'
        '            <line x1="465" y1="126" x2="488" y2="42" stroke="var(--tp-minium)" '
        'stroke-width="2" stroke-dasharray="4,3"/>\n'
        '            <line id="tp-a12-ir-ray" x1="555" y1="124" x2="555" y2="38" stroke="var(--tp-verdigris)" '
        'stroke-width="3.6"/>\n'
        '            <text x="396" y="62" font-size="9" fill="var(--tp-minium)">R_solar = '
        '0.97 (30 W/m² abs.)</text>\n'
        '            <text x="564" y="62" font-size="9" fill="var(--tp-verdigris)">8–13 μm '
        'Window</text>\n'
        '            <text id="tp-a12-cool-text" x="392" y="178" font-size="9.5" fill="var(--tp-verdigris)">Model '
        '(ε=0.96): q_net(T_a) = 98.4 W/m² · ΔT ≈ −5.2 °C</text>\n'
        '            <text x="44" y="206" font-size="10" fill="var(--tp-verdigris)">Explanatory '
        'Model · Live Sliders · Not a Design Method</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what a floating-compression tensegrity '
        'cable-strut canopy paired with a white radiative-cooling roof membrane over a civic '
        'plaza would look like (artistic impression, not a measured structure or specification)',
 'caption': 'Conceptual Vision Plate A.12-V (Imagining What It Would Look Like) · Artistic '
            'architectural visualization (synthesizing Folios A.04, A.08 & A.10) imagining a '
            'cable-strut canopy paired with an exterior 8–13 μm radiative-cooling membrane.'}

DISPATCH = {'kicker': 'FRONTIER TENSEGRITY & RADIATIVE COOLING DISPATCH · A.12 · REV 1.2',
 'headline': 'Explanatory Model: Pellegrino–Calladine 3-Strut Prism & Exterior 8–13 μm '
             'Sky-Cooling Arithmetic',
 'body': "Solves Pellegrino & Calladine's 3-strut Snelson prism (DOI "
         '10.1016/0020-7683(86)90014-4; t_0 = 185 kN ⇒ +130.9 kN/m free-free, +65.5 pinned, '
         'strut −303.6 kN, ring +129.3 kN) beside separate linear sky-cooling arithmetic (Raman '
         'et al. 2014; Mandal et al. 2018; 98.4 W/m², −5.2 °C at ε = 0.96). Explanation only, not '
         'a design method.'}

META_3D = ('Pellegrino Tensegrity Geometric Stiffness & 8–13 μm Sky-Cooling Surface',
 'X: Cable Prestress t_0 · Z: LWIR Emissivity ε_LWIR · Y: Conceptual Stiffness & Cooling Surface')

ES_TRANSLATION = {'title_es': 'Domos de Tensegridad Cable-Puntal y Envolventes de Enfriamiento Radiativo: '
             'Subespacios Nulos de Pellegrino y Enfriamiento sin Energía',
 'subtitle_es': 'Sintetizando los Folios A.04, A.08 y A.10: un modelo explicativo —no un método '
                'de diseño estructural— que combina un solucionador de equilibrio para un prisma '
                'de tensegridad de 3 puntales con un cálculo separado de enfriamiento radiativo '
                'exterior de 8–13 μm.',
 'act1_title_es': 'Acto I — Los puntales de Snelson suspendidos en una red de cuerdas',
 'why_es': 'Como una rueda de bicicleta cuyos rayos tensados sostienen carga dentro de un rin '
           'rígido, una red pretensada mantiene puntales aislados en equilibrio en el modelo '
           'idealizado. Dónde termina la analogía: una cubierta real enfrenta viento, '
           'encharcamiento, pandeo y fluencia que una rueda no representa.',
 'bridge_es': 'Modelo explicativo (no un método de diseño): el laboratorio calcula en vivo las '
              'fuerzas y rigidez de un prisma de 3 puntales y el flujo lineal de enfriamiento '
              'radiativo en azotea.',
 'plain_es': 'En palabras sencillas, una viga larga sobre un salón se flexiona bajo su propio '
             'peso. Su borde superior se comprime y el inferior se estira. Los cables delgados de '
             'acero no resisten compresión, pero soportan gran tracción con poco peso. En una '
             'cubierta pretensada de cables y puntales, barras cortas empujan contra una red '
             'continua de cables anclada en un anillo perimetral. Tensar esos cables antes de '
             'recibir cargas climáticas aporta rigidez geométrica a los pequeños modos de balanceo '
             'en un modelo idealizado. Aparte, equipos de física han probado películas poliméricas '
             'y multicapa que reflejan el sol y emiten calor por la banda infrarroja del cielo. '
             'Unir esa película con una cubierta de cables sigue sin probarse, y enfriar una '
             'superficie no sustituye la ventilación ni protege ante olas de calor. Este folio es '
             'una explicación, no un método de diseño, y ninguno de sus números puede usarse en '
             'una estructura real.',
 'deep_es': 'En la parte estructural, C. R. Calladine (1978, DOI 10.1016/0020-7683(78)90052-5) y '
            'Sergio Pellegrino con Calladine (1986, DOI 10.1016/0020-7683(86)90014-4) redujeron la '
            'matriz de equilibrio para separar autoesfuerzos t_0 y mecanismos. Aquí el laboratorio '
            'resuelve un prisma de Snelson de 3 puntales (R = 3 m, H = 4 m, giro θ = 30°, j = 6, '
            'b = 12, rango 11, s = 1, m = 1): con t_0 = 185 kN en los cables diagonales, la rigidez '
            'geométrica libre del mecanismo (sumando los 12 elementos) es +130.9 kN/m (+65.5 kN/m '
            'con aro inferior articulado), con puntal en −303.6 kN y aro en +129.3 kN. Por '
            'separado, escalando linealmente 133.75 ε W/m² con R_solar = 0.97 (Raman et al. 2014, '
            'DOI 10.1038/nature13883) bajo 1,000 W/m² y h_comb fijo de 18.9 W/(m²·K), ε = 0.96 da '
            '98.4 W/m² y −5.2 °C (Mandal et al. 2018, DOI 10.1126/science.aat9513). Es solo una '
            'explicación, no un método de diseño.',
 'act1_dropcap_es': 'A finales de la década de 1940, el estudiante de arte Kenneth Snelson conoció a '
                    'Buckminster Fuller en el Black Mountain College de Carolina del Norte. '
                    'Snelson construyó pequeñas esculturas donde puntales de madera colgaban '
                    'separados dentro de una red tensa de cuerdas. Fuller llamó tensegridad a ese '
                    'principio, combinando tensión e integridad para describir barras de '
                    'compresión aisladas dentro de una tensión continua. En el papel, estos marcos '
                    'articulados parecen sueltos e inestables. En Cambridge, en 1978 y 1986, '
                    'Christopher Calladine y Sergio Pellegrino mostraron cómo contar tanto sus '
                    'estados internos de autoesfuerzo como sus pequeños modos de mecanismo, y '
                    'cuándo el pretensado inicial rigidiza un marco que de otro modo oscilaría. '
                    'Este folio combina un solucionador de prisma de tres puntales con un cálculo '
                    'independiente de enfriamiento en cubierta. Es una explicación, no un método '
                    'de diseño estructural, y ninguno de sus números puede usarse en una obra real.',
 'act1_body_es': 'C. R. Calladine (1978, DOI 10.1016/0020-7683(78)90052-5) generalizó el conteo de '
                 'marcos de Maxwell de 1864 para incluir estados de autoesfuerzo y mecanismos '
                 'infinitesimales. Sergio Pellegrino y Calladine (1986, DOI '
                 '10.1016/0020-7683(86)90014-4) emplearon los cuatro subespacios de la matriz de '
                 'equilibrio A para separar tensiones internas de los modos cinemáticos y evaluar '
                 'la rigidización geométrica de primer orden. Por separado, Raman et al. (2014, '
                 'DOI 10.1038/nature13883) midieron enfriamiento radiativo diurno subambiental con '
                 'siete capas de HfO₂/SiO₂ sobre espejo de plata y silicio, y Mandal et al. (2018, '
                 'DOI 10.1126/science.aat9513) midieron recubrimientos poliméricos porosos de '
                 "P(VdF-HFP) bajo sol directo. 'Enfriamiento sin energía' en el título alude solo "
                 'a emisión superficial pasiva sin compresor en esas muestras, no al enfriamiento '
                 'de un edificio completo. Este folio es una explicación, no un método de diseño, '
                 'y ninguno de sus números puede usarse en una estructura real.',
 'act1_stakes_es': 'Las cubiertas de grandes claros cargan su peso propio junto con succión de '
                   'viento, encharcamiento y cargas vivas asimétricas. Las estructuras de cables y '
                   'puntales concentran la tracción en cables esbeltos y la compresión en puntales '
                   'cortos, cambiando peralte de flexión por altas fuerzas de anclaje perimetral. '
                   'Mientras tanto, las cubiertas soleadas absorben calor solar. Combinar un módulo '
                   'pretensado con recubrimiento radiativo sigue sin probarse: este folio no estima '
                   'masa de acero de un edificio ni promete enfriar interiores o plazas.',
 'pullquote_es': '"En un modelo articulado idealizado, el pretensado aporta rigidez geométrica '
                 'positiva al sumar los 12 elementos sobre el modo de mecanismo; en pruebas '
                 'separadas, los emisores selectivos de 8–13 μm enfrían por debajo del aire."',
 'act2_analogy_es': 'Imagina una rueda de bicicleta con rayos. Un rayo flojo se dobla entre dos '
                    'dedos, pero tensar todos los rayos dentro de un rin rígido permite cargar al '
                    'ciclista porque el peso alivia tensión existente en lugar de comprimir los '
                    'alambres. Dónde termina la analogía: una rueda depende de un rin circular '
                    'rígido y cargas previsibles en la maza, mientras que una cubierta real '
                    'enfrenta viento, encharcamiento, fluencia de cables, pandeo de puntales y '
                    'asentamiento de apoyos.',
 'act2_plain_primer_es': 'Abajo, el laboratorio abre dos controles en vivo antes de los símbolos. '
                         'El deslizador de pretensado fija la tensión del cable diagonal en un '
                         'prisma de tensegridad de 3 puntales (radio 3 m, altura 4 m) y recalcula '
                         'sus fuerzas y rigidez del mecanismo. El deslizador de emisividad de '
                         '8–13 μm escala linealmente el flujo radiativo exterior y la caída '
                         'térmica estimada. (El lienzo previo de cortar cables es un juguete '
                         'interactivo separado de 6 puntales.)',
 'act2_intuition_es': 'Calladine (1978, DOI 10.1016/0020-7683(78)90052-5) extendió el conteo de '
                      'Maxwell a b − 3j + 6 = s − m, y Pellegrino y Calladine (1986, DOI '
                      '10.1016/0020-7683(86)90014-4) relacionaron fuerzas internas t con cargas '
                      'nodales f mediante A t = f. Aquí el laboratorio resuelve un prisma de '
                      'Snelson de 3 puntales: j = 6 nodos (triángulo inferior de radio R = 3.0 m '
                      'en z = 0; triángulo superior en z = H = 4.0 m girado θ = 30°) y b = 12 '
                      'elementos —6 cables de aro (L_h = √3 R = 5.196 m), 3 cables diagonales '
                      '(B_k–T_k, L_v = √(H² + (2 − √3) R²) = 4.291 m) y 3 puntales disjuntos '
                      '(B_k–T_{k+1}, L_s = √(H² + (2 + √3) R²) = 7.042 m, separación mínima '
                      '1.089 m). En θ = 30°, la matriz A de 18 × 12 tiene rango 11 (tolerancia '
                      '10⁻¹⁰), dando s = 1 estado de autoesfuerzo (densidades de fuerza '
                      'q_m = t_m / L_m en razón q_s = −q_v y q_h = q_v / √3) y m = 1 mecanismo '
                      'interno u en ker(Aᵀ) ortogonal a los 6 modos rígidos (un giro fuera de '
                      'equilibrio como 25° da rango 12, s = 0, m = 0). Con t_0 = 185 kN, cada '
                      'puntal toma −303.6 kN y cada cable de aro +129.3 kN. Sumando los 12 '
                      'elementos —términos positivos de cables y negativos de puntales— en '
                      'K_G(t_0), la rigidez libre normalizada (‖u‖₂ = 1 en ℝ¹⁸) resulta '
                      'uᵀ K_G(t_0) u = (8√3 H² / (4H² + R²)) (t_0 / L_v) = +130.9 kN/m; fijar el '
                      'aro inferior (ℝ⁹) la reduce a la mitad (+65.5 kN/m). Esto verifica solo la '
                      'rigidización geométrica de primer orden del modelo idealizado, no el pandeo '
                      'ni la pérdida de tensión.',
 'act2_deepening_es': 'Independientemente de la estática, el laboratorio evalúa q_net(T_a, ε) = '
                      'ε q_sky,ref − (1 − R_solar) I_sun como un escalamiento lineal de una '
                      'constante supuesta, no una integral espectral de Planck. Con R_solar = 0.97 '
                      '(Raman et al. 2014, DOI 10.1038/nature13883, siete capas de HfO₂/SiO₂ sobre '
                      'espejo de plata y silicio) bajo I_sun = 1,000 W/m² se absorben 30.0 W/m². '
                      'Escalando el intercambio celeste supuesto q_sky,ref(T_a) = 133.75 W/m² con '
                      'ε a h_comb fijo de 18.9 W/(m²·K) (manteniendo constantes R_solar, la '
                      'humedad atmosférica y la parte radiativa 4εσT_a³), ε = 0.96 arroja '
                      'q_sky,net = 128.4 W/m², q_net(T_a) = 98.4 W/m² y ΔT ≈ −5.2 °C (el cruce '
                      'hacia calentamiento ocurre en ε = 30 / 133.75 ≈ 0.224). Como referencia, '
                      'Raman et al. (2014) midieron 4.9 °C bajo ambiente y Mandal et al. (2018, '
                      'DOI 10.1126/science.aat9513) midieron cerca de 6 °C en películas porosas '
                      'de P(VdF-HFP). Ninguna cifra puede usarse en una estructura real.',
 'act4_human_ai_es': 'Herramientas abiertas como compas-dev/compas '
                     '(https://github.com/compas-dev/compas) y NREL/EnergyPlus '
                     '(https://github.com/NREL/EnergyPlus) permiten estudiar por separado matrices '
                     'de equilibrio y balances térmicos. Unir redes pretensadas con recubrimientos '
                     'radiativos porosos (Mandal et al. 2018, DOI 10.1126/science.aat9513) sigue '
                     'sin probarse: este folio no ejecutó ninguna herramienta y −5.2 °C describe '
                     'una superficie modelada, no aire más frío debajo.',
 'act4_deepening_es': 'Un prototipo real exige verificar aflojamiento no lineal de cables, pandeo '
                      'de puntales, flameo por viento, encharcamiento, anclaje del anillo y '
                      'radiación ascendente del suelo. Cómo resisten los recubrimientos radiativos '
                      '(Raman et al. 2014; Mandal et al. 2018) ante radiación ultravioleta, '
                      'deformación cíclica, humedad y polvo sigue abierto. Ningún número aquí '
                      'puede usarse en diseño.',
 'disc_body_es': 'Este folio resuelve la matriz de equilibrio de Pellegrino y Calladine para un '
                 'prisma de Snelson de 3 puntales (DOI 10.1016/0020-7683(86)90014-4; R = 3 m, '
                 'H = 4 m, t_0 = 185 kN ⇒ uᵀK_Gu = +130.9 kN/m libre, +65.5 kN/m articulado, '
                 'puntal −303.6 kN, aro +129.3 kN) junto con un cálculo lineal separado de '
                 'enfriamiento en azotea citando a Raman et al. (DOI 10.1038/nature13883) y '
                 'Mandal et al. (DOI 10.1126/science.aat9513; 98.4 W/m² y −5.2 °C en ε = 0.96). '
                 'Solo es un modelo explicativo, no un método de diseño.',
 'steps_es': [
     'Etapa 1 (Prisma de Snelson de 3 Puntales): Tres puntales de compresión disjuntos (separación 1.089 m) flotan dentro de nueve cables tensados con R = 3 m, H = 4 m y giro θ = 30° (Calladine 1978, DOI 10.1016/0020-7683(78)90052-5).',
     'Etapa 2 (Subespacios de Equilibrio): Con j = 6 nodos y b = 12 barras, b − 3j + 6 = 0; la reducción de la matriz A de 18 × 12 (Pellegrino & Calladine 1986, DOI 10.1016/0020-7683(86)90014-4) da rango 11, s = 1 autoesfuerzo y m = 1 mecanismo interno.',
     'Etapa 3 (Rigidez Geométrica y Límite de Seguridad): Sumando los 12 elementos en K_G(t_0) con t_0 = 185 kN se obtiene uᵀK_Gu = +130.9 kN/m libre (+65.5 kN/m con aro inferior articulado), puntal −303.6 kN y aro +129.3 kN. Solo es una explicación, no un método de diseño.',
     'Etapa 4 (Aritmética Separada de Enfriamiento): Con R_solar = 0.97 (Raman et al. 2014, DOI 10.1038/nature13883) bajo I_sun = 1,000 W/m² (30.0 W/m² absorbidos) y escalamiento lineal q_sky = 133.75 ε W/m² a h_comb fijo de 18.9 W/(m²·K), ε = 0.96 da q_net = 98.4 W/m² y ΔT ≈ −5.2 °C.',
 ],
 'rules_es': [
     'Solo es una explicación, no un método de diseño estructural ni térmico: ninguna cifra de este folio (185 kN, +130.9 kN/m, +65.5 kN/m, -303.6 kN, +129.3 kN, 98.4 W/m^2, -5.2 C) puede usarse en una estructura real.',
     'Verifica los subespacios de equilibrio A t = 0 y la rigidez geométrica u^T K_G(t_0) u > 0 sumando los 12 elementos (cables positivos y puntales negativos; Pellegrino & Calladine 1986, DOI 10.1016/0020-7683(86)90014-4); indica la normalización libre frente a base fija y que se omiten pandeo, aflojamiento, viento y encharcamiento.',
     'Mantén separada la aritmética radiativa de la estática: q_net(T_a, eps) = 133.75*eps - 30.0 W/m^2 y Delta T = -q_net / 18.9 escalan linealmente una constante supuesta a R_solar = 0.97, I_sun = 1,000 W/m^2 y h_comb = 18.9 W/(m^2*K) fijos; no son una integral espectral de Planck.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Pretensado de Cables t_0): Arrastra el pretensado de 40 a 320 kN (valor base 185 kN). La rigidez del mecanismo uᵀK_Gu escala linealmente de +28.3 a +226.5 kN/m (+130.9 kN/m en 185 kN), la compresión del puntal de −65.6 a −525.2 kN (−303.6 kN) y la tensión de aro de +28.0 a +223.7 kN (+129.3 kN).',
     'Experimento 2 (Emisividad de Ventana ε): Arrastra la emisividad de 8–13 μm de 0.70 a 0.99 (valor base 0.96). El flujo neto lineal cambia de 63.6 a 102.4 W/m² (98.4 W/m² en 0.96) y el ΔT estimado de −3.4 a −5.4 °C (−5.2 °C en 0.96).',
     'Experimento 3 (Selector de 4 Etapas y Verificador): Recorre las Etapas 1–4 sobre la lámina o ejecuta verify_a12_tensegrity_skycooling.py sin conexión para revisar la matriz de equilibrio 18 × 12, la rigidez geométrica 18 × 18 y la aritmética radiativa.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Rueda de Bicicleta con Rayos (Analogía)',
     'analogy_sub': 'Los rayos pretensados soportan carga al aliviar tensión dentro de un rin rígido',
     'force_a_title': 'Nivel de Autoesfuerzo de Pretensado (t_0)',
     'force_a_sub': 'Calcula en vivo fuerzas y uᵀK_G(t_0)u del prisma de 3 puntales',
     'force_b_title': 'Emisividad de la Ventana de 8–13 μm (ε)',
     'force_b_sub': 'Escala linealmente el intercambio celeste supuesto a h_comb fijo',
     'threshold_title': 'Rigidización por Pretensado: uᵀ K_G(t_0) u > 0 (12 Elementos)',
     'threshold_pass': 'En 185 kN y ε = 0.96: +130.9 kN/m · 98.4 W/m² · −5.2 °C',
     'threshold_fail': 'Cables flojos (t_0 ≤ 0) pierden rigidez; pandeo y viento sin modelar',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA A.12-A · ANALOGÍAS · RUEDAS CON RAYOS, CÉLULAS Y HORMIGAS PLATEADAS',
     'body': 'Una rueda de bicicleta carga peso porque sus rayos pretensados resisten aliviando tensión dentro de un rin rígido. Donald Ingber propuso un equilibrio similar a la tensegridad en el citoesqueleto celular (1993, DOI 10.1242/jcs.104.3.613). Aparte, las hormigas plateadas del Sahara tienen pelos triangulares que elevan la reflexión solar y la emisión infrarroja media (Shi et al. 2015, DOI 10.1126/science.aab3564).',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA A.12-B · HERRAMIENTAS ABIERTAS Y LÍMITE DE SEGURIDAD TÉRMICA',
     'body': 'Herramientas abiertas como compas-dev/compas (estática) y NREL/EnergyPlus (balance térmico) pueden evaluar partes de esta idea por separado; este folio no ejecutó ninguna. Una cubierta fría no es una medida de seguridad térmica, no sustituye la ventilación ni el enfriamiento mecánico y no ofrece guía ante olas de calor.',
 },
}
