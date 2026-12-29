#!/usr/bin/env python3
"""Folio A.11 (ARCHITECTURE): 3D Polyhedral Graphic Statics & Airy Stress Surfaces: Maxwell–Rankine Reciprocal Polyhedra, Guastavino Tile Vaulting & Zero-Rebar Floors."""
from __future__ import annotations

SLUG = 'a11'

PILLAR = 'architecture'

FOLIO = {'folio_id': 'A.11',
 'slug': 'a11',
 'pillar': 'architecture',
 'category_code': 'A',
 'parent_folios': ['A.01', 'A.02'],
 'lineage_mode': 'CONTINUATION · Continues A.01 Funicular Masonry Vaults & A.02 Reciprocal '
                 'Gridshells',
 'title': '3D Polyhedral Graphic Statics & Airy Stress Surfaces: Maxwell–Rankine Reciprocal '
          'Polyhedra, Guastavino Tile Vaulting & Zero-Rebar Floors',
 'subtitle': 'An explanatory model—not a structural design method—pairing a 3D 4-rib reciprocal '
             'force pyramid and a 2D parabolic Airy stress bowl with a separate lumped roof '
             'sky-cooling calculation.',
 'date_published': '2026-11-07',
 'date_redated': '2026-12-29',
 'current_edition': 'REV 1.7',
 'status_badge': '3D STATICS + SKY-COOLING · REV 1.7',
 'primary_kernel': 'skills/architecture/a11/verify_a11_polyhedral_statics.py',
 'governing_law': 'σ_xx = Φ_yy · σ_yy = Φ_xx · Φ_xx, Φ_yy < 0, det(H_Φ) > 0 (2D Airy) · N_i ∝ A_i^* (3D) · q_net(T_a)',
 'governing_law_latex': r"\sigma_{xx} = \Phi_{yy}, \quad \sigma_{yy} = \Phi_{xx}, \\ \Phi_{xx}, \Phi_{yy} < 0, \quad \det(H_\Phi) > 0\;(\text{2D Airy}), \\ N_i \propto A_i^*\;(\text{3D}), \quad q_{\mathrm{net}}(T_a)",
 'colophon': {'identifier': 'A.11 · 3D Polyhedral Graphic Statics & Sky-Cooling Vaults · REV 1.7',
              'kernels': '3D 4-Rib Dual Pyramid (Γ ⊥ Γ*) · 2D Airy Membrane · Lumped Roof Calc',
              'benchmarks': 'ζ = 1.15, f/L = 0.16: N = 94.3 kN, H = 89.8 kN · H_proj = 44.92 kN/m, det(H_Φ) = +2018.0 (kN/m)² · q_net = 98.4 W/m², ΔT_eq ≈ −7.08 °C',
              'bridge': 'Continues A.01/A.02 · Separate 7-voussoir arch kit in Toolbox X.03'},
 'sliders': [{'label': 'Reciprocal Force Polyhedron Scale (ζ_dual)',
              'min': 0.5,
              'max': 2.0,
              'step': 0.05,
              'value': 1.15,
              'unit': 'ζ = '},
             {'label': 'Ribbed Vault Crown Rise-to-Span (f / L)',
              'min': 0.08,
              'max': 0.3,
              'step': 0.01,
              'value': 0.16,
              'unit': 'f/L = '}],
 'steps': ['Stage 1 (2D Airy Surface): Under tension-positive resultants (N_xx = Φ_yy, N_yy = Φ_xx), '
           'Maxwell (1864, DOI 10.1080/14786446408643663; 1870, DOI 10.1017/S0080456800026351) '
           'linked frames to stress functions. On a 10 m parabolic dome (w = 11.5 kN/m², f/L = 0.16), '
           'Pucher balance gives H_proj = 44.92 kN/m (Block & Ochsendorf 2007).',
           'Stage 2 (3D Dual Polyhedra): Akbarzadeh, Van Mele & Block (2015, DOI '
           '10.1016/j.cad.2015.01.006) pair each bar perpendicular to a closed face (N_i ∝ A_i^*). '
           'For four crown ribs under P = 115.0 kN at f/L = 0.16, a 5-face pyramid closes to '
           '< 1e-12 kN with H = 89.8 kN and N = 94.3 kN.',
           'Stage 3 (Concavity & Boundary): 2D compression needs Φ_xx < 0, Φ_yy < 0, and det(H_Φ) '
           '= +2018.0 (kN/m)² > 0; det > 0 alone also allows tension. Explanation only, not a '
           'structural design method; none of its numbers may be used on a real structure.',
           'Stage 4 (Lumped Roof Cooling): On an exposed roof only (Mandal et al. 2018, DOI '
           '10.1126/science.aat9513), R_solar = 0.96 under 890 W/m² absorbs 35.6 W/m². With lumped '
           'sky exchange 134.0 W/m² and h_comb = 13.9 W/(m²·K), q_net(T_a) = 98.4 W/m² and '
           'ΔT_eq ≈ −7.08 °C. Toolbox X.03 (/toolchain/x03/) holds a separate arch kit.'],
 'readouts': [{'label': '2D Airy Concavity & Projected Thrust',
               'value': '−44.92 kN/m · det(H_Φ) = +2018.0 (kN/m)²'},
              {'label': '3D Dual Polyhedron Cell (4-Rib Crown)',
               'value': 'Rib N = 94.3 kN · Thrust H = 89.8 kN (Γ ⊥ Γ*)'},
              {'label': 'Separate 8–13 μm Roof Sky-Cooling',
               'value': '98.4 W/m² at T_a · ΔT_eq ≈ −7.08 °C (Fixed Roof Calc)'},
              {'label': 'A.11 Model Boundary',
               'value': 'EXPLANATORY MODEL · NOT A DESIGN METHOD'}],
 'spec_plate': {'division': 'EXPLANATORY PAIRING · CSI 04 20 00 / 07 56 00 (NOT A DESIGN SPEC)',
                'title': 'Illustrative Pairing: 3D Polyhedral Crown Cell & Lumped Roof Sky-Cooling',
                'body': 'Explanatory pairing only, not a design method: a 4-rib reciprocal pyramid '
                        'and 2D Airy bowl paired conceptually on an exposed roof with lumped '
                        'P(VdF-HFP) sky-cooling arithmetic (R_solar = 0.96). None of these '
                        'numbers may be used on a real structure.',
                'meta': 'Akbarzadeh et al. 2015 (DOI 10.1016/j.cad.2015.01.006) · Raman et al. 2014 '
                        '(DOI 10.1038/nature13883) · Mandal et al. 2018 (DOI '
                        '10.1126/science.aat9513)'},
 'sidenote_1': {'kicker': 'SIDENOTE A.11-A · ANALOGY · SOAP FOAM & GUASTAVINO TILE VAULTS',
                'body': 'Rafael Guastavino and his son emigrated from Spain in 1881 and built '
                        'hundreds of thin timbrel tile vaults in the United States (López López et '
                        'al. 2023, DOI 10.3390/buildings13082052). Rankine sketched 3D force '
                        'diagrams in 1864; Akbarzadeh et al. (2015) formalized convex polyhedral '
                        'cells more than a century later.'},
 'sidenote_2': {'kicker': 'SIDENOTE A.11-B · DAYTIME SKY-COOLING & TOOLBOX X.03',
                'body': 'Mandal et al. (2018, DOI 10.1126/science.aat9513) measured porous '
                        'P(VdF-HFP) coatings about 6 °C below ambient under 890 W/m² and about '
                        '96 W/m² of cooling under 750 W/m². Under fixed assumptions, this folio '
                        'computes 98.4 W/m² at air temperature. Toolbox X.03 (/toolchain/x03/) '
                        'offers a separate 7-voussoir arch STEP AP242/GLB kit.'},
 'skill': {'filename': '3d-polyhedral-graphic-statics-SKILL.md',
           'name': '3d-polyhedral-graphic-statics',
           'description': 'Explanatory companion for 3D polyhedral graphic statics, 2D Airy '
                          'concavity, and lumped roof 8–13 μm sky-cooling arithmetic. Explanation '
                          'only, not a structural design method; no folio number may be used on a '
                          'real structure.',
           'rules': ['Explanation only, not a structural design method: no thrust, force, or '
                     'cooling number from this folio may be used on a real structure.',
                     'In 3D reciprocal force diagrams Gamma^*, verify both polyhedral closure '
                     '(||sum a_i*|| < 1e-12 kN) and face-to-rib orthogonality (Gamma perp Gamma*, '
                     'N_i = k_F * A_i*); closure alone does not ensure equilibrium.',
                     'In a 2D Airy model (tension-positive N_xx = Phi_yy, N_yy = Phi_xx), check '
                     'Phi_xx < 0, Phi_yy < 0, tr(H_Phi) < 0, and det(H_Phi) > 0 for one load case; '
                     'det > 0 alone also allows pure tension, and this does not check buckling or '
                     'support movement.',
                     'For an exposed roof only, treat q_net(T_a) = q_sky_net(T_a) - '
                     'q_solar*(1 - R_solar) and Delta T_eq = -q_net(T_a) / h_comb as a lumped '
                     'arithmetic check that omits atmospheric-window spectral transmissivity.']},
 'revisions': [{'edition': 'REV 1.7',
                'date': '2026-12-29',
                'summary': 'REV 1.7 (Redated 2026-12-29): Added verify_a11_polyhedral_statics.py '
                           '(3D crown pyramid, 2D Airy shell, roof cooling, planted-defect control), '
                           'live bilingual solver in solvers.mjs, playground H/W ratio, localized '
                           'Spanish X.03 links, and shorter EN/ES-MX prose.',
                'opus': 'Two reviewers checked the design packet and diff.'},
               {'edition': 'REV 1.6',
                'date': '2026-11-21',
                'summary': 'REV 1.6 (Redated 2026-11-21): Added non-design boundaries, separated '
                           '2D Airy from 3D polyhedra and roofs from floors, and added Maxwell (1864).',
                'opus': 'Two reviewers checked solvers.mjs and citations offline.'},
               {'edition': 'REV 1.5',
                'date': '2026-11-14',
                'summary': 'REV 1.5 (Redated 2026-11-14): Grounding pass adding Küpfer et al. '
                           '(2025) and removing unmeasured wording.',
                'opus': 'DOIs checked in Crossref and Scite.'},
               {'edition': 'REV 1.0',
                'date': '2026-11-07',
                'summary': 'REV 1.0 (Published 2026-11-07): Initial Volume VI monograph continuing '
                           'A.01 & A.02.',
                'opus': 'Initial publication; placeholders replaced in REV 1.5–1.7.'}],
 'volume': 6,
 'volume_code': 'VOL. 06',
 'reading_time': '12 MIN READ',
 'word_count': '2,880 WORDS',
 'scite': {'doi': '10.1016/j.cad.2015.01.006',
           'fetched_on': '2026-11-08',
           'citing_publications': 93,
           'supporting': 0,
           'mentioning': 55,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for Akbarzadeh, Van Mele & Block, On the equilibrium of '
                      'funicular polyhedral frames and convex polyhedral force diagrams (DOI '
                      '10.1016/j.cad.2015.01.006), checked 2026-11-08: 93 citing publications (0 '
                      'supporting, 55 mentioning, 0 contrasting) and no retraction notice. The '
                      "counts describe that paper, not this folio's model."}}

LONGFORM_DATA = {'reading_time': '12 MIN READ',
 'word_count': '2,880 WORDS',
 'parent_folios': ['A.01', 'A.02'],
 'lineage_mode': 'CONTINUATION · Continues A.01 Funicular Masonry Vaults & A.02 Reciprocal '
                 'Gridshells',
 'scite': {'doi': '10.1016/j.cad.2015.01.006',
           'fetched_on': '2026-11-08',
           'citing_publications': 93,
           'supporting': 0,
           'mentioning': 55,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for Akbarzadeh, Van Mele & Block, On the equilibrium of '
                      'funicular polyhedral frames and convex polyhedral force diagrams (DOI '
                      '10.1016/j.cad.2015.01.006), checked 2026-11-08: 93 citing publications (0 '
                      'supporting, 55 mentioning, 0 contrasting) and no retraction notice. The '
                      "counts describe that paper, not this folio's model."},
 'act1_title': "Act I — Maxwell's force diagrams and Guastavino's tile vaults",
 'act1_dropcap': 'In 1864, James Clerk Maxwell published a paper on reciprocal figures and diagrams '
                 'of forces. When a flat frame drawing is the projection of a closed polyhedron, '
                 'its bars carry balanced internal forces. Six years later, Maxwell read that '
                 'lifted polyhedron as an Airy stress surface for flat frames. Masonry vaults work '
                 'on the same balance. Stone and clay tile resist squeezing far better than '
                 'pulling, so a curved vault stands when gravity travels through it in '
                 'compression. Rafael Guastavino and his son left Spain in 1881 and built hundreds '
                 'of thin timbrel tile vaults across the United States. López López and colleagues '
                 "documented those structures in 2023. This folio connects Maxwell's geometry to "
                 'three-dimensional force polyhedra and a separate roof-cooling calculation. It is '
                 'an explanation, not a structural design method.',
 'act1_plain_bridge': 'In plain words, stone and plain concrete react very differently to pushing '
                      'and pulling. Pull a stone block apart and it cracks. Squeeze it and it '
                      'carries heavy weight. A flat concrete slab bends under gravity, stretching '
                      'its bottom face and needing steel bars to hold that tension. An arched '
                      'vault redirects weight along curved paths so neighboring blocks press '
                      'together in compression. Modern geometry tools map those internal pushes as '
                      'three-dimensional polyhedra. When every cell closes and each face stays '
                      'perpendicular to its rib, modeled forces balance at each joint for one '
                      'assumed load. Perimeter ties or walls still must hold outward thrust. A '
                      'separate arithmetic check also sketches daytime sky cooling on an exposed '
                      'roof. This folio is an explanation, not a design method, and none of its '
                      'numbers may be used on a real structure.',
 'act1_body': "Folio A.01 traced Hooke's chain and Heyman's limit theorems (1995, DOI "
              '10.1017/cbo9781107050310). López López et al. (2023, DOI 10.3390/buildings13082052) '
              'survey Guastavino tile vaults. Real vaults span three dimensions. Maxwell (1864, DOI '
              '10.1080/14786446408643663; 1870, DOI 10.1017/S0080456800026351) linked frames to '
              'polyhedra and Airy surfaces, and Calladine (1978, DOI 10.1016/0020-7683(78)90052-5) '
              'formalized frame counts. Block and Ochsendorf (2007) projected 3D vault forces onto '
              '2D Airy surfaces. Akbarzadeh, Van Mele, and Block (2015, DOI '
              '10.1016/j.cad.2015.01.006) extended this to 3D convex force polyhedra, beside open '
              'tools like COMPAS (https://github.com/compas-dev/compas). Separately, we check a '
              'lumped roof cooling balance citing Raman et al. (2014, DOI 10.1038/nature13883) and '
              'Mandal et al. (2018, DOI 10.1126/science.aat9513), and link Toolbox X.03 '
              '(/toolchain/x03/). Explanation only, not a structural design method; none of its '
              'numbers may be used on a real structure.',
 'act1_stakes': 'Flat reinforced-concrete slabs bend under gravity and need steel bars for tension, '
                'where moisture and carbonation can cause corrosion. Küpfer et al. (2025, DOI '
                '10.1088/1755-1315/1554/1/012083) report one published unreinforced funicular floor '
                'using about one-third the material of a flat slab. Outward thrust still needs ties '
                'or abutments.',
 'pullquote': '"In 3D graphic statics, a closed force polyhedron orthogonal to its ribs expresses '
              'nodal balance for one modeled load, and a concave 2D Airy surface marks compression '
              'in the model. Neither is a design check for a real vault."',
 'chronology': [('1864–1870',
                 'Rankine (1864, DOI 10.1080/14786446408643629) and Maxwell (1864, DOI '
                 '10.1080/14786446408643663; 1870, DOI 10.1017/S0080456800026351) link equilibrium '
                 'frames to polyhedra and stress functions.'),
                ('1881 onward',
                 'Rafael Guastavino and his son emigrate from Spain and build hundreds of timbrel '
                 'tile vaults in the United States (López López et al. 2023, DOI '
                 '10.3390/buildings13082052).'),
                ('1978–2015',
                 'Calladine (DOI 10.1016/0020-7683(78)90052-5), Heyman (DOI '
                 '10.1017/cbo9781107050310), Block & Ochsendorf (2007), and Akbarzadeh et al. '
                 '(DOI 10.1016/j.cad.2015.01.006) formalize frame counts, limit analysis, Thrust '
                 'Network Analysis, and 3D polyhedral statics.'),
                ('2014–2018',
                 'Raman et al. (DOI 10.1038/nature13883) and Mandal et al. (DOI '
                 '10.1126/science.aat9513) measure daytime radiative sky cooling; this folio pairs '
                 'a lumped roof calculation with graphic statics as an explanatory model.')],
 'act2_title': 'Act II — Cross-Field Intuition: Soap-Foam Dual Polyhedra & Concave Stress Bowls',
 'act2_analogy': 'Picture a cluster of soap bubbles resting inside a wire frame. Each bubble cell '
                 'is closed on every side, so surface-tension pulls meet in balance at every seam. '
                 'Flip that picture upside down: tension pulls become compressive pushes along '
                 'stone ribs, and closed cells encode balanced forces at each joint. Where the '
                 'analogy stops: soap films carry uniform tension without buckling, sliding, or '
                 'support settlement. A real stone vault could still hinge, slide, crush, or '
                 'collapse under uneven live loads even when an idealized force cell closes.',
 'act2_plain_primer': 'Two sliders drive the Deep Lab below. The Reciprocal Force Polyhedron Scale '
                      'knob scales the applied gravity load on both separate statics models: a '
                      'four-rib crown pyramid and a circular parabolic Airy shell. Larger scale '
                      'raises every bar force and horizontal thrust proportionally. The Ribbed '
                      'Vault Crown Rise-to-Span knob changes arch steepness: shallower vaults '
                      'push harder sideways, while steeper rises carry load more directly downward. '
                      'The separate roof sky-cooling card holds fixed lumped arithmetic and does '
                      'not change with the statics sliders.',
 'distill_diagram': {'analogy_title': 'Inverted Soap-Bubble Foam (Analogy)',
                     'analogy_sub': 'Closed cells represent static balance for one idealized load case',
                     'force_a_title': 'Reciprocal Force Polyhedron Scale (ζ_dual)',
                     'force_a_sub': 'Scales crown load P = 100ζ kN & shell load w = 10ζ kN/m²',
                     'force_b_title': 'Ribbed Vault Crown Rise-to-Span (f / L)',
                     'force_b_sub': 'Sets vault steepness; shallower arches raise outward thrust',
                     'threshold_title': '2D Airy Concavity & 3D Dual Orthogonality (Γ ⊥ Γ*)',
                     'threshold_pass': 'Φ_xx, Φ_yy < 0, det(H_Φ) > 0 and closed orthogonal 3D cell',
                     'threshold_fail': 'Non-orthogonal face, saddle det < 0, or convex tension bowl'},
 'act2_intuition': '3D polyhedral graphic statics (Akbarzadeh et al. 2015, DOI '
                   '10.1016/j.cad.2015.01.006) pairs a form diagram Γ with a convex force polyhedron '
                   'Γ^*. Each strut is perpendicular to a dual face f_i^*, with axial force '
                   'N_i ∝ A_i^* (1 u² = 1 kN here). Our verifier builds a 4-rib crown joint on '
                   'L = 10 m under P = 100·ζ_dual kN (115.0 kN at ζ = 1.15). Its dual is a 5-face '
                   'square pyramid with base side s = √P and apex height h^* = √P / (4 f/L). At '
                   'f/L = 0.16, closure holds to < 1e-12 kN and every face stays orthogonal to its '
                   'rib. Horizontal thrust is H = P / (8 f/L) = 89.8 kN, and rib force is '
                   'N = A_rib^* = 94.3 kN. Halving h^* keeps closure intact yet breaks orthogonality '
                   'and equilibrium. Separately, take a circular parabolic shell z(x, y) = '
                   'f(1 − (x² + y²)/(L/2)²) under w = 10·ζ_dual kN/m² (Block & Ochsendorf 2007). '
                   'The tension-positive Airy bowl Φ(x, y) = −½ H_proj (x² + y²) yields projected '
                   'resultants N_xx = N_yy = −H_proj = −wL / (16 f/L) = −44.92 kN/m and det(H_Φ) = '
                   '+2018.0 (kN/m)². Requiring tr(H_Φ) < 0 and det(H_Φ) > 0 rules out saddles '
                   '(det < 0) and tension bowls (det > 0, tr > 0).',
 'act2_deepening': 'Separately from vault statics, a lumped roof-only toy model cites Raman et al. '
                   '(2014, DOI 10.1038/nature13883) and Mandal et al. (2018, DOI '
                   '10.1126/science.aat9513). Assuming R_solar = 0.96 under 890 W/m² absorbs '
                   '35.6 W/m². A fixed sky exchange of 134.0 W/m² at T_a = 303.15 K (30.0 °C)—'
                   'omitting spectral atmospheric transmissivity—leaves q_net(T_a) = 98.4 W/m². '
                   'With assumed h_comb = 13.9 W/(m²·K), ΔT_eq ≈ −7.08 °C. Below R_crit = 378/445 '
                   '≈ 0.8494, sunlight heats the roof (R = 0.80 gives −44.0 W/m²). Mandal et al. '
                   'measured about 6 °C below ambient under 890 W/m². Interior cooling is unmodeled; '
                   'none of these numbers may be used on a real building.',
 'walkthrough': ['Experiment 1 (Scale ζ_dual): Drag ζ_dual from 0.50 to 2.00 at f/L = 0.16. 3D rib '
                 'force N scales from 41.0 kN to 164.1 kN (H from 39.1 kN to 156.3 kN), Airy '
                 'H_proj rises from 19.53 to 78.13 kN/m, and det(H_Φ) grows from +381.5 to +6103.5 '
                 '(kN/m)². The roof card stays fixed at 98.4 W/m² and −7.08 °C.',
                 'Experiment 2 (Rise-to-Span f / L): Drag f/L from 0.08 to 0.30 at ζ = 1.15. '
                 'Steeper rise cuts H from 179.7 kN to 47.9 kN (N from 182.0 kN to 55.9 kN) and '
                 'lowers H_proj from 89.84 to 23.96 kN/m (det(H_Φ) from +8071.9 to +574.0 (kN/m)²).',
                 'Experiment 3 (Stages & 3D Orbit): Step through Stages 1–4 above the plate or '
                 'drag the 3D preview to orbit.'],
 'act4_title': 'Act IV — Open Research Directions: Open-Source Graphic Statics & Passive Roof '
               'Coatings',
 'act4_human_ai': 'Open tools like compas-dev/compas (https://github.com/compas-dev/compas) and '
                  'Toolbox X.03 (/toolchain/x03/) let readers test compression geometry openly. '
                  'Pairing roof vaults with porous P(VdF-HFP) coatings (Mandal et al. 2018, DOI '
                  '10.1126/science.aat9513) is untested; this folio estimates no steel or cooling '
                  'savings.',
 'act4_deepening': 'The verifier checks one symmetric 4-rib crown cell and parabolic membrane; no '
                   'COMPAS or finite-element run was performed. Real structures still need seismic, '
                   'buckling, settlement, falsework, and coating-weathering checks (Raman et al. '
                   '2014, DOI 10.1038/nature13883; Mandal et al. 2018, DOI 10.1126/science.aat9513).',
 'cf_bridge': 'Explanatory Architecture Monograph (A.01 + A.02 → A.11; separate arch kit in '
              'Toolbox X.03): Verifies a 3D 4-rib reciprocal pyramid, 2D parabolic Airy concavity, '
              'and lumped roof sky-cooling arithmetic; not a structural design method.',
 'sources': ['Rankine, W. J. M. (1864). XVII. Principle of the equilibrium of polyhedral '
             'frames. The London, Edinburgh, and Dublin Philosophical Magazine and Journal of '
             'Science, 27(180), 92. DOI: 10.1080/14786446408643629.',
             'Maxwell, J. C. (1864). XLV. On reciprocal figures and diagrams of forces. The '
             'London, Edinburgh, and Dublin Philosophical Magazine and Journal of Science, '
             '27(182), 250–261. DOI: 10.1080/14786446408643663.',
             'Maxwell, J. C. (1870). On Reciprocal Figures, Frames, and Diagrams of Forces. '
             'Transactions of the Royal Society of Edinburgh, 26(1), 1–40. DOI: '
             '10.1017/S0080456800026351.',
             'Akbarzadeh, M., Van Mele, T., & Block, P. (2015). On the equilibrium of funicular '
             'polyhedral frames and convex polyhedral force diagrams. Computer-Aided Design, 63, '
             '118–128. DOI: 10.1016/j.cad.2015.01.006.',
             'Raman, A. P., Anoma, M. A., Zhu, L., Rephaeli, E., & Fan, S. (2014). Passive '
             'radiative cooling below ambient air temperature under direct sunlight. Nature, '
             '515(7528), 540–544. DOI: 10.1038/nature13883.',
             'Mandal, J., Fu, Y., Overvig, A. C., Jia, M., Sun, K., Shi, N. N., Zhou, H., Xiao, '
             'X., Yu, N., & Yang, Y. (2018). Hierarchically porous polymer coatings for highly '
             'efficient passive daytime radiative cooling. Science, 362(6412), 315–319. DOI: '
             '10.1126/science.aat9513.',
             'Heyman, J. (1995). The Stone Skeleton: Structural Engineering of Masonry '
             'Architecture. Cambridge University Press. DOI: 10.1017/cbo9781107050310.',
             "Calladine, C. R. (1978). Buckminster Fuller's 'Tensegrity' structures and Clerk "
             "Maxwell's rules for the construction of stiff frames. International Journal of "
             'Solids and Structures, 14(2), 161–172. DOI: 10.1016/0020-7683(78)90052-5.',
             'Block, P., & Ochsendorf, J. (2007). Thrust Network Analysis: A new methodology for '
             'three-dimensional equilibrium. Journal of the IASS, 48(3), 167–173.',
             'López López, D., et al. (2023). Multi-Level Numerical Modelling and Analysis of '
             'Tile Vaults. Buildings, 13(8), 2052. DOI: 10.3390/buildings13082052.',
             'Küpfer, C., Bertola, N., Jayasinghe, A., Orr, J., & Fivet, C. (2025). Concrete '
             'floors: multi-criteria analysis of conventional and novel solutions. IOP Conference '
             'Series: Earth and Environmental Science, 1554(1), 012083. DOI: '
             '10.1088/1755-1315/1554/1/012083.',
             'Open-Source Stack: COMPAS computational framework for architecture and structures '
             '(https://github.com/compas-dev/compas) & Informatico Toolbox X.03 (/toolchain/x03/).',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="3D Polyhedral '
        'Graphic Statics Form Diagram Vault and Reciprocal Minkowski Force Polyhedron">\n'
        '            <line x1="35" y1="188" x2="645" y2="188" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <text id="tp-a11-form-title" x="44" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">Form Diagram Γ: 4-Rib Vault &amp; 2D Airy Shell (L = 10 m)</text>\n'
        '            <path id="tp-a11-vault-curve" d="M 52 162 Q 195 89.1 338 162" fill="var(--tp-stone)" '
        'fill-opacity="0.28" stroke="var(--tp-prussian)" stroke-width="3.2"/>\n'
        '            <path id="tp-a11-inner-curve" d="M 86 142 Q 195 103.6 304 142" fill="none" stroke="var(--tp-verdigris)" '
        'stroke-width="2.2"/>\n'
        '            <line x1="52" y1="72" x2="338" y2="72" stroke="currentColor" '
        'stroke-opacity="0.45" stroke-width="2"/>\n'
        '            <line id="tp-a11-load-1" x1="110" y1="72" x2="110" y2="138.4" stroke="var(--tp-prussian)" '
        'stroke-width="1.8"/>\n'
        '            <line id="tp-a11-load-2" x1="195" y1="72" x2="195" y2="125.6" stroke="var(--tp-prussian)" '
        'stroke-width="1.8"/>\n'
        '            <line id="tp-a11-load-3" x1="280" y1="72" x2="280" y2="138.4" stroke="var(--tp-prussian)" '
        'stroke-width="1.8"/>\n'
        '            <text id="tp-a11-airy-text" x="54" y="178" font-size="9.5" fill="var(--tp-verdigris)">2D Airy: '
        'H_proj = 44.92 kN/m · det(H_Φ) = +2018.0 (kN/m)²</text>\n'
        '            <line x1="368" y1="24" x2="368" y2="192" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text id="tp-a11-dual-title" x="386" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">Reciprocal 5-Face Force Pyramid Γ* (N_i ∝ A_i*)</text>\n'
        '            <g id="tp-a11-dual-group" transform="translate(508, 108) scale(0.91)">\n'
        '              <polygon points="-58,34 -18,48 58,28 18,14" '
        'fill="var(--tp-verdigris)" fill-opacity="0.20" stroke="var(--tp-prussian)" '
        'stroke-width="2.0"/>\n'
        '              <polygon points="-58,34 -18,48 0,-54" '
        'fill="var(--tp-prussian)" fill-opacity="0.10" stroke="var(--tp-prussian)" '
        'stroke-width="2.0"/>\n'
        '              <polygon points="-18,48 58,28 0,-54" '
        'fill="var(--tp-verdigris)" fill-opacity="0.14" stroke="var(--tp-prussian)" '
        'stroke-width="2.0"/>\n'
        '              <line x1="58" y1="28" x2="0" y2="-54" stroke="var(--tp-prussian)" '
        'stroke-width="2.0"/>\n'
        '              <line x1="18" y1="14" x2="0" y2="-54" stroke="var(--tp-minium)" '
        'stroke-width="1.6" stroke-dasharray="4 3"/>\n'
        '              <circle cx="0" cy="-54" r="4.5" fill="var(--tp-minium)"/>\n'
        '            </g>\n'
        '            <text id="tp-a11-dual-text" x="386" y="178" font-size="9.5" fill="var(--tp-prussian)">3D Cell Γ*: '
        'Rib N = 94.3 kN · Thrust H = 89.8 kN</text>\n'
        '            <text id="tp-a11-footer-text" x="44" y="206" font-size="10" '
        'fill="var(--tp-verdigris)">Explanatory Model · Γ ⊥ Γ* Verified · Not a Design Method</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what a dry-stacked limestone and Guastavino tile '
        'funicular vaulted hall with glowing 3D reciprocal force polyhedra suspended in midair '
        'would look like (artistic impression, not a measured structure)',
 'caption': 'Conceptual Vision Plate A.11-V (Imagining What It Would Look Like) · Artistic '
            'visualization imagining an unreinforced ribbed vault beside a 3D reciprocal force '
            'polyhedron.'}

DISPATCH = {'kicker': 'FRONTIER COMPUTATIONAL ARCHITECTURE DISPATCH · A.11 · REV 1.7',
 'headline': '3D Polyhedral Graphic Statics, 2D Airy Concavity & Lumped Roof Sky-Cooling',
 'body': 'This folio verifies a 4-rib 3D reciprocal pyramid (Akbarzadeh et al. 2015, DOI '
         '10.1016/j.cad.2015.01.006) and a 2D Airy shell beside a fixed roof cooling check '
         '(Raman et al. 2014, DOI 10.1038/nature13883; Mandal et al. 2018, DOI '
         '10.1126/science.aat9513). At ζ = 1.15 and f/L = 0.16, N = 94.3 kN, H = 89.8 kN, '
         'H_proj = 44.92 kN/m, and q_net = 98.4 W/m² (−7.08 °C). Küpfer et al. (2025) report '
         'one unreinforced funicular floor using about one-third the material of a flat slab. '
         'Explanatory model only, not a design method.'}

META_3D = ('Maxwell–Airy 3D Concave Stress & Thrust Network Surface',
 'X: Span Coordinate x/L · Z: Transverse Coordinate y/L · Y: Airy Stress Potential Φ(x, y)')

ES_TRANSLATION = {'title_es': 'Estática Gráfica Poliédrica 3D y Superficies de Esfuerzo de Airy: Poliedros '
             'Recíprocos de Maxwell, Bóvedas de Guastavino y Pisos sin Acero',
 'subtitle_es': 'Modelo explicativo —no un método de diseño estructural— que combina una pirámide '
                'recíproca de fuerzas 3D y una membrana parabólica de Airy 2D con un cálculo '
                'aparte de enfriamiento radiativo en azotea.',
 'act1_title_es': 'Acto I — Los diagramas de fuerzas de Maxwell y las bóvedas tabicadas de los Guastavino',
 'why_es': 'Como una espuma de jabón con celdas cerradas, un poliedro de fuerzas cerrado y '
           'ortogonal a sus nervios expresa equilibrio nodal para una carga idealizada. Dónde '
           'termina la analogía: una bóveda real puede pandearse, deslizarse o colapsar si cambian '
           'las cargas o ceden los apoyos. Este folio es una explicación, no un método de diseño, '
           'y ninguno de sus números puede usarse en una estructura real.',
 'bridge_es': 'Modelo explicativo (no un método de diseño): el laboratorio calcula en vivo la '
              'pirámide 3D de 4 nervios y la membrana de Airy 2D, mientras la tarjeta de azotea '
              'conserva su cálculo fijo aparte.',
 'plain_es': 'En palabras sencillas, la piedra y el concreto simple reaccionan muy distinto al '
             'jalón y al empuje. Si jalas un bloque de piedra, se agrieta rápido. Si lo comprimes, '
             'carga un peso enorme. Una losa plana de concreto se flexiona por gravedad, estira su '
             'cara inferior y necesita varillas de acero para resistir esa tensión. Una bóveda '
             'curva dirige el peso por trayectorias curvas para que los bloques se empujen en '
             'compresión. Con programas modernos de geometría, esos empujes se trazan como '
             'poliedros en tres dimensiones. Cuando cada celda cierra y cada cara permanece '
             'perpendicular a su nervio, las fuerzas del modelo se equilibran en el nodo para una '
             'carga supuesta. Muros o tirantes siguen siendo necesarios contra el empuje lateral. '
             'Un cálculo aparte ilustra el enfriamiento radiativo en una azotea expuesta. Este '
             'folio es una explicación, no un método de diseño, y ninguno de sus números puede '
             'usarse en una estructura real.',
 'deep_es': 'Este folio es una explicación, no un método de diseño, y ninguno de sus números puede '
            'usarse en una estructura real. Separa dos modelos estáticos para claro L = 10 m en el '
            'estado base ζ = 1.15 y f/L = 0.16: una membrana parabólica 2D de Airy (Block y '
            'Ochsendorf 2007) con resultantes proyectadas N_xx = Φ_yy = N_yy = Φ_xx = −44.92 kN/m '
            'y det(H_Φ) = +2018.0 (kN/m)², y una pirámide recíproca 3D de 5 caras para 4 nervios '
            'en corona bajo P = 115.0 kN (Akbarzadeh et al. 2015, DOI 10.1016/j.cad.2015.01.006), '
            'con empuje H = 89.8 kN y compresión axial N = A_rib^* = 94.3 kN. Aparte, solo para '
            'azotea expuesta, un cálculo global fijo cita a Raman et al. (2014, DOI '
            '10.1038/nature13883) y Mandal et al. (2018, DOI 10.1126/science.aat9513): con '
            'R_solar = 0.96 bajo 890 W/m² (35.6 W/m² absorbidos), 134.0 W/m² hacia el cielo y '
            'h_comb = 13.9 W/(m²·K), obtiene q_net(T_a) = 98.4 W/m² y ΔT_eq ≈ −7.08 °C. La '
            'Herramienta X.03 (/es-mx/toolchain/x03/) ofrece un kit aparte de arco de 7 dovelas.',
 'act1_dropcap_es': 'En 1864, James Clerk Maxwell publicó un artículo sobre figuras recíprocas y '
                    'diagramas de fuerzas. Mostró que cuando el dibujo de un marco plano es la '
                    'proyección de un poliedro cerrado, sus barras cargan fuerzas internas '
                    'equilibradas. Seis años después, interpretó ese poliedro elevado como una '
                    'superficie de esfuerzo de Airy para marcos planos. Las bóvedas de mampostería '
                    'dependen del mismo equilibrio. La piedra y el ladrillo de barro resisten '
                    'mucho mejor la compresión que la tensión, así que una bóveda curva se '
                    'sostiene cuando la gravedad viaja por ella en compresión. Rafael Guastavino y '
                    'su hijo salieron de España en 1881 y construyeron cientos de bóvedas '
                    'tabicadas delgadas en Estados Unidos. López López y sus colegas documentaron '
                    'esas obras en 2023. Este folio conecta la geometría de Maxwell con poliedros '
                    'de fuerzas 3D y un cálculo aparte de enfriamiento en azotea. Es una '
                    'explicación, no un método de diseño estructural.',
 'act1_body_es': 'El Folio A.01 revisó la cadena colgante de Hooke y los teoremas límite de Heyman '
                 '(The Stone Skeleton, 1995, DOI 10.1017/cbo9781107050310), y López López et al. '
                 '(2023, DOI 10.3390/buildings13082052) documentan bóvedas tabicadas de '
                 'Guastavino. Las bóvedas reales trabajan en tres dimensiones. Maxwell (1864, DOI '
                 '10.1080/14786446408643663; 1870, DOI 10.1017/S0080456800026351) vinculó los '
                 'marcos planos con poliedros y superficies de Airy, y Calladine (1978, DOI '
                 '10.1016/0020-7683(78)90052-5) formalizó el conteo de rigidez. Block y Ochsendorf '
                 '(2007) proyectaron empujes 3D sobre superficies de Airy 2D, y Akbarzadeh, Van '
                 'Mele y Block (2015, DOI 10.1016/j.cad.2015.01.006) llevaron el método a '
                 'poliedros de fuerzas convexos 3D, junto con herramientas abiertas como COMPAS '
                 '(https://github.com/compas-dev/compas). Aparte, revisamos un cálculo global de '
                 'azotea con Raman et al. (2014, DOI 10.1038/nature13883) y Mandal et al. (2018, '
                 'DOI 10.1126/science.aat9513), y enlazamos la Herramienta X.03 '
                 '(/es-mx/toolchain/x03/). Es solo una explicación, no un método de diseño, y '
                 'ninguno de sus números puede usarse en una estructura real.',
 'act1_stakes_es': 'Las losas planas de concreto armado trabajan en flexión y dependen de varillas '
                   'de acero contra la tensión, donde la humedad y la carbonatación pueden causar '
                   'corrosión. Las bóvedas funiculares sin armado buscan reducir material en la '
                   'propia bóveda: Küpfer et al. (2025, DOI 10.1088/1755-1315/1554/1/012083) '
                   'reportan un piso funicular no reforzado publicado con cerca de un tercio del '
                   'material de una losa plana convencional. El empuje lateral aún exige tirantes '
                   'o apoyos, y la durabilidad queda fuera de este folio.',
 'pullquote_es': '"En estática gráfica 3D, un poliedro de fuerzas cerrado y ortogonal a sus '
                 'nervios expresa equilibrio nodal para una carga modelada, y una superficie de '
                 'Airy 2D cóncava marca compresión en el modelo. Ninguno es una revisión de diseño '
                 'para una bóveda real."',
 'act2_analogy_es': 'Imagina un grupo de burbujas de jabón dentro de un marco de alambre. Cada '
                    'celda está cerrada por todos lados, así que las tensiones superficiales se '
                    'equilibran en cada arista. Invierte esa imagen: las tensiones pasan a ser '
                    'empujes de compresión a lo largo de nervios de piedra, y las celdas cerradas '
                    'codifican fuerzas equilibradas en cada unión. Dónde termina la analogía: las '
                    'películas de jabón trabajan en tensión uniforme sin pandeo, deslizamiento ni '
                    'asentamiento de apoyos. Una bóveda real podría articularse, deslizarse o '
                    'colapsar bajo cargas vivas desiguales aunque cierre una celda idealizada.',
 'act2_plain_primer_es': 'La escala del poliedro y la relación flecha-claro gobiernan el '
                         'Laboratorio Profundo. La primera perilla escala la carga vertical en los '
                         'dos modelos estáticos separados: la pirámide de corona de 4 nervios y la '
                         'cáscara parabólica 2D de Airy. Subirla aumenta todas las fuerzas y el '
                         'empuje lateral en proporción. La segunda perilla cambia la pendiente del '
                         'arco: las bóvedas más planas empujan más hacia afuera y las más '
                         'peraltadas bajan la carga más vertical. La tarjeta de enfriamiento en '
                         'azotea conserva un cálculo global fijo aparte.',
 'act2_intuition_es': 'La estática gráfica poliédrica 3D (Akbarzadeh et al. 2015, DOI '
                      '10.1016/j.cad.2015.01.006) empareja un diagrama de forma 3D Γ con un '
                      'poliedro convexo de fuerzas Γ^*. Cada barra es perpendicular a una cara '
                      'dual f_i^*, con fuerza axial N_i proporcional al área A_i^* (aquí 1 u² = 1 '
                      'kN). Nuestro verificador construye un nodo de corona de 4 nervios sobre '
                      'claro L = 10 m bajo P = 100·ζ_dual kN (115.0 kN en ζ = 1.15). Su dual es '
                      'una pirámide cuadrada de 5 caras con lado de base s = √P y altura h^* = '
                      '√P / (4 f/L). En f/L = 0.16, el cierre poliédrico cumple < 1e-12 kN, cada '
                      'cara queda perpendicular a su nervio, el empuje horizontal vale H = P / '
                      '(8 f/L) = 89.8 kN y la compresión axial vale N = A_rib^* = 94.3 kN. '
                      'Reducir h^* a la mitad mantiene cerrada la pirámide pero rompe la '
                      'ortogonalidad y el equilibrio: cerrar no basta. Aparte, en una cáscara '
                      'parabólica circular z(x, y) = f(1 − (x² + y²)/(L/2)²) bajo carga uniforme '
                      'w = 10·ζ_dual kN/m² (Block y Ochsendorf 2007), la función de Airy '
                      'Φ(x, y) = −½ H_proj (x² + y²) da resultantes proyectadas N_xx = Φ_yy = '
                      'N_yy = Φ_xx = −H_proj = −wL / (16 f/L) = −44.92 kN/m y det(H_Φ) = +2018.0 '
                      '(kN/m)². Exigir tr(H_Φ) < 0 y det(H_Φ) > 0 descarta sillas de montar '
                      '(det < 0) y cuencos convexos en tensión (det > 0, tr > 0).',
 'act2_deepening_es': 'Este folio reúne dos cálculos separados —estática de bóvedas y balance '
                      'radiativo solo en azotea— con fines explicativos. Para una cubierta '
                      'exterior expuesta (no un entrepiso), citando a Raman et al. (2014, DOI '
                      '10.1038/nature13883) y Mandal et al. (2018, DOI 10.1126/science.aat9513), '
                      'un modelo ilustrativo global supone reflectancia solar R_solar = 0.96 bajo '
                      '890 W/m² de sol, absorbiendo (1 − 0.96) × 890 = 35.6 W/m². Con un '
                      'intercambio fijo con el cielo de 134.0 W/m² a T_a = 303.15 K (30.0 °C) '
                      '—sin modelar transmisividad espectral atmosférica— se obtiene q_net(T_a) = '
                      '134.0 − 35.6 = 98.4 W/m². Dividir entre h_comb = 13.9 W/(m²·K) estima '
                      'ΔT_eq ≈ −7.08 °C; debajo de R_crit = 378/445 ≈ 0.8494 el sol calienta la '
                      'azotea (R = 0.80 da −44.0 W/m²). Como referencia, Mandal et al. midieron '
                      'cerca de 6 °C bajo ambiente con 890 W/m². El enfriamiento interior no se '
                      'modela y ninguno de estos números puede usarse en un edificio real.',
 'act4_human_ai_es': 'Paquetes abiertos como compas-dev/compas '
                     '(https://github.com/compas-dev/compas) y exportadores CAD neutrales como la '
                     'Herramienta X.03 (/es-mx/toolchain/x03/) dejan inspeccionar geometría en '
                     'compresión sin licencias propietarias. Combinar bóvedas de azotea con '
                     'recubrimientos porosos de P(VdF-HFP) (Mandal et al. 2018, DOI '
                     '10.1126/science.aat9513) es una idea no probada; este folio no estima '
                     'ahorros de acero, costo ni enfriamiento.',
 'act4_deepening_es': 'El verificador revisa un solo nodo de 4 nervios y una membrana parabólica; '
                      'no se ejecutó COMPAS ni elemento finito. Toda estructura real exige '
                      'revisión sísmica, pandeo, asentamiento de apoyos, cimbra e intemperismo '
                      'de recubrimientos de 8–13 μm (Raman et al. 2014, DOI 10.1038/nature13883; '
                      'Mandal et al. 2018, DOI 10.1126/science.aat9513).',
 'disc_body_es': 'Este folio verifica una pirámide recíproca 3D de 4 nervios (Akbarzadeh et al. '
                 '2015, DOI 10.1016/j.cad.2015.01.006) y una membrana parabólica de Airy 2D junto '
                 'con un cálculo global aparte de azotea que cita a Raman et al. (2014, DOI '
                 '10.1038/nature13883) y Mandal et al. (2018, DOI 10.1126/science.aat9513). En '
                 'ζ = 1.15 y f/L = 0.16, el nervio carga 94.3 kN (empuje 89.8 kN), el empuje 2D '
                 'vale 44.92 kN/m y el cálculo fijo de azotea da 98.4 W/m² (−7.08 °C). Küpfer et '
                 'al. (2025) reportan un piso funicular no reforzado con cerca de un tercio del '
                 'material de una losa plana. Solo modelo explicativo, no un método de diseño.',
 'steps_es': [
     'Etapa 1 (Superficie de Airy 2D): Con resultantes en tensión positiva (N_xx = Φ_yy, '
     'N_yy = Φ_xx, N_xy = −Φ_xy), Maxwell (1864, DOI 10.1080/14786446408643663; 1870, DOI '
     '10.1017/S0080456800026351) ligó marcos planos a funciones de esfuerzo. En una cúpula '
     'parabólica circular (L = 10 m, w = 11.5 kN/m², f/L = 0.16), Pucher da H_proj = 44.92 kN/m '
     '(Block y Ochsendorf 2007).',
     'Etapa 2 (Poliedros Recíprocos 3D Γ ↔ Γ^*): Aparte, Akbarzadeh, Van Mele y Block (2015, DOI '
     '10.1016/j.cad.2015.01.006) asocian cada barra perpendicular a una cara de celda cerrada '
     '(N_i ∝ A_i^*). Para 4 nervios simétricos bajo P = 115.0 kN en f/L = 0.16, la pirámide de '
     '5 caras cierra a < 1e-12 kN con H = 89.8 kN y N = 94.3 kN.',
     'Etapa 3 (Concavidad y Límite del Modelo): La compresión pura 2D exige Φ_xx < 0, Φ_yy < 0 y '
     'det(H_Φ) > 0 (+2018.0 (kN/m)² en el estado base); det > 0 solo también admite tensión pura. '
     'Este folio es una explicación, no un método de diseño estructural, y ninguno de sus números '
     'puede usarse en una estructura real.',
     'Etapa 4 (Enfriamiento Aparte en Azotea): Solo en azotea expuesta, un modelo global ilustrativo '
     'que cita a Mandal et al. (2018, DOI 10.1126/science.aat9513) fija R_solar = 0.96 bajo '
     '890 W/m² (35.6 W/m² absorbidos) y 134.0 W/m² hacia el cielo a T_a = 303.15 K. Con '
     'h_comb = 13.9 W/(m²·K), q_net(T_a) = 98.4 W/m² y ΔT_eq ≈ −7.08 °C. La Herramienta X.03 '
     '(/es-mx/toolchain/x03/) ofrece un kit aparte de arco de 7 dovelas.',
 ],
 'rules_es': [
     'Solo explicación, no un método de diseño estructural: ningún valor de empuje, fuerza o '
     'enfriamiento de este folio puede usarse en una estructura real.',
     'En diagramas de fuerza recíproca 3D Gamma^*, verifica tanto el cierre poliédrico '
     '(||sum a_i*|| < 1e-12 kN) como la ortogonalidad cara-nervio (Gamma perp Gamma*, '
     'N_i = k_F * A_i*); el cierre por sí solo no garantiza equilibrio.',
     'En un modelo de Airy 2D (tensión positiva N_xx = Phi_yy, N_yy = Phi_xx), revisa que '
     'Phi_xx < 0, Phi_yy < 0, tr(H_Phi) < 0 y det(H_Phi) > 0 para una carga; det > 0 solo también '
     'admite tensión pura, y esto no revisa pandeo ni asentamiento de apoyos.',
     'Solo para azotea expuesta, trata q_net(T_a) = q_sky_net(T_a) - q_solar*(1 - R_solar) y '
     'Delta T_eq = -q_net(T_a) / h_comb como un cálculo global que omite transmisividad espectral.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Escala de Fuerza Recíproca ζ_dual): Arrastra ζ_dual de 0.50 a 2.00 con '
     'f/L = 0.16. La fuerza axial 3D N crece linealmente de 41.0 kN a 164.1 kN (empuje H de '
     '39.1 kN a 156.3 kN), mientras el empuje 2D de Airy H_proj sube de 19.53 kN/m a 78.13 kN/m '
     'y det(H_Φ) pasa de +381.5 a +6103.5 (kN/m)². La tarjeta de azotea permanece fija en '
     '98.4 W/m² y −7.08 °C.',
     'Experimento 2 (Relación Flecha-Claro f / L): Arrastra f/L de 0.08 a 0.30 con ζ = 1.15. Una '
     'bóveda más peraltada baja el empuje 3D H de 179.7 kN a 47.9 kN (fuerza N de 182.0 kN a '
     '55.9 kN) y reduce el empuje 2D de Airy de 89.84 kN/m a 23.96 kN/m (det(H_Φ) de +8071.9 a '
     '+574.0 (kN/m)²).',
     'Experimento 3 (Selector de 4 Etapas y Órbita 3D): Pulsa las Etapas 1 a 4 arriba de la placa '
     'para inspeccionar la concavidad de Airy 2D, el poliedro dual 3D, los límites de seguridad '
     'y el balance aparte de azotea, o orbita la vista 3D.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Espuma de Burbujas de Jabón Invertida (Analogía)',
     'analogy_sub': 'Las celdas cerradas representan el equilibrio estático para una carga idealizada',
     'force_a_title': 'Escala del Poliedro de Fuerza Recíproca (ζ_dual)',
     'force_a_sub': 'Escala carga de corona P = 100ζ kN y cáscara w = 10ζ kN/m²',
     'force_b_title': 'Relación Flecha-Claro de la Bóveda de Nervios (f / L)',
     'force_b_sub': 'Fija la pendiente del arco; bóvedas planas elevan el empuje',
     'threshold_title': 'Concavidad Airy 2D y Ortogonalidad Dual 3D (Γ ⊥ Γ*)',
     'threshold_pass': 'Φ_xx, Φ_yy < 0, det(H_Φ) > 0 y celda 3D cerrada y ortogonal',
     'threshold_fail': 'Cara no ortogonal, silla det < 0 o cuenco convexo en tensión',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA A.11-A · ANALOGÍA · ESPUMA DE JABÓN Y BÓVEDAS DE GUASTAVINO',
     'body': 'Rafael Guastavino y su hijo emigraron de España en 1881 y construyeron cientos de '
             'bóvedas tabicadas delgadas en Estados Unidos (López López et al. 2023, DOI '
             '10.3390/buildings13082052). Rankine esbozó diagramas de fuerzas 3D en 1864; '
             'Akbarzadeh et al. (2015) formalizaron las celdas poliédricas convexas más de un '
             'siglo después.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA A.11-B · ENFRIAMIENTO EN AZOTEA Y HERRAMIENTA X.03',
     'body': 'Mandal et al. (2018, DOI 10.1126/science.aat9513) midieron recubrimientos porosos de '
             'P(VdF-HFP) cerca de 6 °C bajo ambiente con 890 W/m² y cerca de 96 W/m² de '
             'enfriamiento con 750 W/m². Bajo supuestos fijos, este folio calcula 98.4 W/m² a '
             'temperatura del aire. La Herramienta X.03 (/es-mx/toolchain/x03/) ofrece un kit '
             'aparte de arco de 7 dovelas en STEP AP242/GLB.',
 },
}
