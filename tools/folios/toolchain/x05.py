# -*- coding: utf-8 -*-
"""Tech & Tools · The Toolbox — Folio X.05: Topology-Optimized Structural Struts to Watertight 3MF & Build-Plate Overhang Audit."""

FOLIO = {
    'slug': 'x05',
    'folio_id': 'X.05',
    'tool_id': 'TOOL-FAB-1',
    'cat': 'engineering',
    'plate_slug': 'x05',
    'pillar_label_en': 'Additive & Structural Toolbox · Tapered Struts to Watertight 3MF',
    'pillar_label_es': 'Herramientas Aditivas y Estructurales · Puntales Ahusados a 3MF Hermético',
    'badge_en': 'TOOLBOX X.05 · TAPERED STRUT FRUSTUM → MANIFOLD 3MF · GLB · STEP + OVERHANG AUDIT',
    'badge_es': 'HERRAMIENTA X.05 · TRONCO AHUSADO → 3MF · GLB · STEP HERMÉTICO + AUDITORÍA DE VOLADIZO',
    'title': 'Topology-Optimized Structural Struts to Watertight 3MF & Build-Plate Overhang Audit',
    'title_es': 'Puntales Estructurales Optimizados por Topología a 3MF Hermético y Auditoría de Voladizo',
    'subtitle': (
        'How an illustrative four-station tapered strut is triangulated into closed 2-manifold 3MF, '
        'GLB, and Part-21 STEP files while pure Python checks frustum volume and build-plate overhang slope.'
    ),
    'subtitle_es': (
        'Cómo un puntal ahusado ilustrativo de cuatro estaciones se triangula en archivos cerrados '
        '2-variedad 3MF, GLB y STEP Parte 21 mientras Python puro audita el volumen y el ángulo de voladizo.'
    ),
    'why_en': (
        'Thresholding a voxel topology-optimization grid into triangles can leave open seams, '
        'inverted normals, or steep overhangs that stall desktop slicers. Stitching an illustrative '
        'tapered strut from closed rings—and checking half-edge pairing, volume, and wall tilt '
        'offline—turns an opaque export into an inspectable geometric record.'
    ),
    'why_es': (
        'Convertir una malla de vóxeles de optimización topológica en triángulos puede dejar bordes '
        'abiertos, normales invertidas o voladizos pronunciados que detienen los laminadores. Tejer '
        'un puntal ahusado ilustrativo desde anillos cerrados permite auditar semi-aristas, volumen '
        'y pendiente de pared fuera de línea.'
    ),
    'governing_law': (
        'V = ∑_{k=1}^3 (h_k / 3)(A_{k-1} + A_k + √(A_{k-1} A_k)) = 46,080 mm³ · '
        'θ_wall = arcsin(max(0, −n_f · ẑ)) = arctan(max(0, Δhw) / Δz) = 14.04° ≤ 45°'
    ),
    'governing_law_latex': r"V = \sum_{k=1}^{3}\frac{h_k}{3}\left(A_{k-1} + A_k + \sqrt{A_{k-1} A_k}\right), \\ = 46{,}080\;\mathrm{mm}^3, \\ \theta_{\mathrm{wall}} = \arcsin\left(\max(0, -n_f \cdot \hat{z})\right), \\ = \arctan\left(\frac{\max(0, \Delta hw)}{\Delta z}\right) = 14.04^\circ \le 45^\circ",
    'pass_pill_en': 'PASS · V = 46,080 mm³ · θ_max = 14.04° ≤ 45° · 3MF+GLB+STEP',
    'pass_pill_es': 'APROBADO · V = 46,080 mm³ · θ_max = 14.04° ≤ 45° · 3MF+GLB+STEP',
    'generator_script': 'skills/toolchain/x05/make_x05.py',
    'verifier_script': 'skills/toolchain/x05/verify_x05_toolchain_x05_simp_manifold_3mf.py',
    'skill_dir': 'skills/toolchain/x05',
    'skill_name': 'toolchain-x05-simp-manifold-3mf',
    'formats': ('glb', '3mf', 'step'),
    'primary_doi': '10.1007/s001580050176',
    'scite_summary': (
        'Grounded in Michell (1904), Bendsøe (1989), Bendsøe & Sigmund (1999), Sigmund (2001), '
        'Mirtich (1996), Crane et al. (2013), and Feeney et al. (2015), checked offline.'
    ),
    'date_published': '2026-11-08',
    'date_redated': '2026-11-08',
    'current_edition': 'REV 1.0',
    'reading_time': '22 MIN READ',
    'small_studio_kit_en': (
        'Independent Structural & Maker Stack (Manifold Apache-2.0 + OrcaSlicer / PrusaSlicer + '
        'FreeCAD): Run make_x05.py to emit x05_artifact.3mf (1,769 B), x05_artifact.glb (2,936 B), '
        'and Part-21 x05_artifact.step (11,824 B), then run verify_x05 to check half-edge closure, '
        'frustum volume, and lateral overhang slope.'
    ),
    'small_studio_kit_es': (
        'Stack Abierto para Ingenieros y Makers (Manifold Apache-2.0 + OrcaSlicer / PrusaSlicer + '
        'FreeCAD): Ejecuten make_x05.py para generar x05_artifact.3mf (1,769 B), x05_artifact.glb '
        '(2,936 B) y x05_artifact.step Parte 21 (11,824 B), y corran verify_x05 para auditar '
        'semi-aristas, volumen de tronco piramidal y pendiente de voladizo.'
    ),
    'companion_folios': [
        ('engineering', 'e11', 'Folio E.11', 'SIMP Topology Optimization & Inerter Dampers'),
        ('physics', 'p07', 'Folio P.07', 'Formula 1 Ground-Effect Venturi Aerodynamics'),
        ('engineering', 'e10', 'Folio E.10', '3D Concrete Printing Thixotropy & Suiker Buckling'),
        ('math', 'm09', 'Folio M.09', 'Benamou–Brenier Wasserstein-2 Optimal Transport'),
    ],
    'external_links': [
        ('elalish/manifold (Apache-2.0 Exact Manifold CSG)', 'https://github.com/elalish/manifold'),
        ('3MF Consortium Core & Beam Lattice Specifications', 'https://github.com/3MFConsortium/spec_core'),
        ('TopOpt Group (DTU Mechanical Engineering)', 'https://www.topopt.mek.dtu.dk/'),
    ],
    'act1_dropcap': (
        'In 1904, the Australian engineer Anthony George Maldon Michell derived minimum-volume frame '
        'layouts whose tension and compression members follow orthogonal curves. Workshop mills could '
        'rarely carve such branching ribs from solid metal stock. Eight decades later in Denmark, '
        'Martin Bendsøe and Ole Sigmund recast layout optimization as continuous material '
        'distribution across finite-element grids. Yet turning a pixelated density grid into a clean '
        'solid boundary remains tricky. Thresholded voxel surfaces can leave stepped facets, open '
        'seams, or inverted triangles that stall additive slicers. Rather than extracting noisy '
        'isosurfaces, this page constructs an illustrative four-station tapered strut directly from '
        'closed square rings. A standard-library verification script then audits every shared edge, '
        'enclosed cubic millimeter, and outward wall tilt across three open file formats. The result '
        'is an educational geometry walkthrough, never a structural design method for a real '
        'load-bearing part.'
    ),
    'act1_plain_bridge': (
        'Think of a digital part for a three-dimensional printer like a cardboard shell taped along '
        'every corner, where one open seam or flipped triangle leaves slicing software unable to '
        'separate solid interior from empty air. Steep overhangs pose a second hurdle. Walls leaning '
        'far past vertical sag without temporary supports beneath them. Here, an illustrative '
        'tapered strut is stitched from four horizontal square rings so every edge pairs cleanly by '
        'construction. Move the two browser sliders to adjust its middle waist and top flare while '
        'volume and wall tilt update live on screen. Download the neutral files and run the Python '
        'checker offline on your own geometry. This page is an explanation of mesh and overhang '
        'geometry, not a structural design method. '
        'None of its numbers or files may be used on a real structure.'
    ),
    'act1_body': (
        'Bendsøe (1989, DOI 10.1007/bf01650949) posed shape optimization as material distribution, '
        'Bendsøe and Sigmund (1999, DOI 10.1007/s004190050248) compared power-law interpolation '
        'against microstructural bounds, and Sigmund (2001, DOI 10.1007/s001580050176) published a '
        '99-line compliance-minimization code. Exporting solid files requires boundaries that '
        'separate interior from exterior (Requicha, 1980, DOI 10.1145/356827.356833), as enforced in '
        'Emmett Lalish’s Apache-2.0 Manifold library and unit-indexed 3MF Core v1.2.3 archives. '
        'Here, make_x05.py builds a prescribed four-ring strut—an illustrative fixture, not a '
        'finite-element SIMP output—into x05_artifact.3mf (1,769 B), x05_artifact.glb (2,936 B), and '
        'an illustrative Part-21 POLY_LOOP sketch x05_artifact.step (11,824 B; compare full analytic '
        'EDGE_LOOP STEP AP242 exchange in Feeney, Frechette, & Srinivasan, 2015, DOI '
        '10.1115/1.4029050). This folio is an explanation, not a design method, and none of its '
        'numbers or files may be used on a real structure.'
    ),
    'act1_stakes': (
        'When an exported mesh carries an unpaired half-edge, a flipped normal, or an unnoticed '
        'downward ledge, smooth shading can hide the flaw until a slicer or mesher aborts. Checking '
        'closure and wall tilt in standard Python lets solo engineers, students, and small workshops '
        'inspect open mesh archives in continuous integration without paid repair suites. The '
        'companion verifier parses all three committed files, checks single-shell edge pairing, '
        'recomputes the three-segment frustum volume sum, and audits every non-base facet normal '
        'against an illustrative forty-five-degree overhang rule of thumb.'
    ),
    'pullquote': (
        'Checking half-edge closure (3F = 2E) and facet overhang tilt θ_wall = arcsin(max(0, −n_f · '
        'ẑ)) verifies only a geometric mesh; qualifying any real structural part requires physical '
        'engineering analysis and testing that this educational script never performs.'
    ),
    'chronology': [
        (
            '1904',
            'A. G. M. Michell derives analytical minimum-volume frame layouts along orthogonal '
            'strain trajectories (DOI 10.1080/14786440409463229).',
        ),
        (
            '1989–2001',
            'Martin Bendsøe (1989, DOI 10.1007/bf01650949), Bendsøe and Ole Sigmund (1999, DOI '
            '10.1007/s004190050248), and Sigmund (2001, DOI 10.1007/s001580050176) establish '
            'material-distribution interpolation and the 99-line educational SIMP code.',
        ),
        (
            '1996–2015',
            'Brian Mirtich (1996, DOI 10.1080/10867651.1996.10487458) formulates polyhedral '
            'divergence-volume integration; Feeney et al. (2015, DOI 10.1115/1.4029050) review the '
            'ISO 10303-242 STEP AP242 exchange and PMI tolerancing standard.',
        ),
        (
            '2026',
            'Informatico.ai ships X.05: an illustrative four-station tapered strut exported to 3MF, '
            'GLB, and Part-21 STEP with frustum-volume and facet-overhang verification.',
        ),
    ],
    'act2_analogy': (
        'Picture a mason corbeling flat courses of brick outward from a pillar, stepping each layer '
        'slightly past the one below without wooden falsework. So long as each outward step stays '
        'modest relative to course height, the wall rests stably while its outer faces form one '
        'continuous skin. Where the analogy stops: real masonry resists collapse through mortar '
        'bedding, friction, and dead-weight compression, whereas our digital audit measures only '
        'combinatorial triangle pairing and geometric facet slope without modeling gravity, polymer '
        'rheology, thermal warping, or buckling.'
    ),
    'act2_plain_primer': (
        'Two sliders and one mode toggle drive the workbench below. Mid-Span Waist Width sets the '
        'full square width at the thirty-two-millimeter waist between 12 and 36 millimeters '
        '(widening past 32 millimeters also tilts the middle segment outward). Upper Head Flare adds '
        '0 to 24 millimeters of outward half-width per side at the forty-eight-millimeter crown '
        'relative to the waist, raising lateral overhang from 0 degrees to 14.04 degrees at 4 '
        'millimeters and crossing 45 degrees above 16 millimeters. The second readout card stays '
        'fixed text because all slider settings keep the same 28-triangle connectivity. Clicking the '
        'Planted-Defect / Boundary Knockout button resets Mid-Span Waist Width to 24 millimeters and '
        'sets Upper Head Flare to 20 millimeters (51.34 degrees, 66,560.0 cubic millimeters) to fire '
        'the browser overhang alert, while running the Python verifier with its planted-defect flag '
        'flips Triangle 0 in memory to test half-edge rejection.'
    ),
    'act2_intuition': (
        'Two elementary relations govern the illustrative strut across z ∈ {0, 16, 32, 48} mm with '
        'square half-widths hw ∈ {20, 16, 12, 16} mm (areas A ∈ {1,600, 1,024, 576, 1,024} mm²). '
        'Summing the square-frustum formula across the three h_k = 16 mm segments gives V = '
        '∑_{k=1}^3 (h_k / 3)(A_{k-1} + A_k + √(A_{k-1} A_k)) = 20,821.33 + 12,629.33 + 12,629.33 = '
        '46,080.0 mm³, matching the boundary divergence sum V = (1/6) ∑ v_0 · (v_1 × v_2) (Mirtich, '
        '1996, DOI 10.1080/10867651.1996.10487458). A lateral wall rising by Δz with outward '
        'half-width change Δhw = Δw / 2 has unit normal n_f = (Δz, 0, −Δhw) / √(Δz² + Δhw²) on the '
        '+X face, so −n_f · ẑ = sin θ_wall (whereas arccos(−n_f · ẑ) = 75.96° is the polar '
        'complement). Thus θ_wall = arcsin(max(0, −n_f · ẑ)) = arctan(max(0, Δhw) / Δz) equals 0° '
        'below z = 32 mm and arctan(4 / 16) = 14.04° on the flared head, within an assumed 45.0° '
        'rule-of-thumb ceiling (not a material constant). Paired half-edges (3F = 2E; Crane et al., '
        '2013, DOI 10.1145/2504435.2504442) close V = 16, E = 42, F = 28 into χ = 2.'
    ),
    'act2_deepening': (
        'In Requicha’s (1980, DOI 10.1145/356827.356833) framework, rigid solids are regular closed '
        'point sets; the stricter single-shell 2-manifold and overhang checks here belong to '
        'run_x05_strut_checks in tools/toolchain_x05_checks.py. Build-plate contact is identified '
        'strictly by vertex elevation (all three vertices at z = 0 mm), never by n_z ≈ −1 alone: the '
        '2 base facets sit on the bed, whereas any suspended horizontal soffit at z > 0 evaluates '
        'arcsin(1) = 90.0° and fails closed. Across the other 26 facets, 2 crown facets face +Z, 16 '
        'lower wall facets taper inward at −14.0362° (0° overhang), and 8 head facets flare outward '
        'at +14.0362°. In src/modules/glb-viewer.mjs, slider moves update the z = 32 and z = 48 '
        'rings, recompute WebGL2 vertex normals and signed volume, and evaluate max(0, hw_2 − 16, '
        'Δhw_top) for live GLB and Part-21 STEP export.'
    ),
    'sliders': [
        {
            'id': 'tp-tool-s0',
            'label': 'Mid-Span Waist Width',
            'min': 12,
            'max': 36,
            'step': 2,
            'value': 24,
            'unit': ' mm',
        },
        {
            'id': 'tp-tool-s1',
            'label': 'Upper Head Flare',
            'min': 0,
            'max': 24,
            'step': 2,
            'value': 4,
            'unit': ' mm',
        },
    ],
    'readouts': [
        {'label': '3-Stage Frustum Volume', 'value': '46,080.0 mm³ (ΔV = 0.00%)'},
        {'label': '2-Manifold Closure (V, E, F)', 'value': 'V=16, E=42, F=28 · χ=2'},
        {'label': 'Max Wall Overhang Angle θ', 'value': '14.04° ≤ 45.0° (GEOMETRY)'},
        {'label': '3MF / GLB / STEP Gate', 'value': 'PASS · DEFECT REJECTED'},
    ],
    'steps': [
        'Stage 1: Four-Station Strut Rings — Place square stations along z ∈ {0, 16, 32, 48} mm with '
        'half-widths hw ∈ {20, 16, 12, 16} mm (widths 40, 32, 24, 32 mm).',
        'Stage 2: Single-Shell 2-Manifold Triangulation — Stitch consecutive rings with outward '
        'counter-clockwise quads and seal z = 0 and z = 48 into V = 16, E = 42, F = 28, β_0 = 1, χ = 2.',
        'Stage 3: Frustum & Cross-Format Volume Parity — Sum V = ∑_{k=1}^3 (16/3)(A_{k-1} + A_k + '
        '√(A_{k-1}A_k)) = 46,080.0 mm³ against divergence volume (Mirtich, 1996, DOI '
        '10.1080/10867651.1996.10487458) across GLB, 3MF, and Part-21 STEP.',
        'Stage 4: Elevation-Gated Overhang Audit — Check non-base facets (outside z = 0 mm) for '
        'θ_f = arcsin(max(0, −n_f · ẑ)) = 14.0362° ≤ 45.0° and reject flipped normals, Δhw_top = '
        '20 mm (51.34°), and z > 0 horizontal soffits (90.0°).',
    ],
    'rules': [
        'Explanation-Only Non-Design Rule: This folio and skill are an explanation of mesh closure '
        'and overhang geometry, not a structural design method, and none of their numbers or files '
        'may be used on a real structure.',
        'Cross-Format Frustum & Manifold Parity: GLB, millimeter 3MF ([Content_Types].xml, '
        '_rels/.rels, 3D/3dmodel.model, identity transform), and Part-21 STEP POLY_LOOP entities '
        'must match V = 16, E = 42, F = 28, β_0 = 1, χ = 2, and V = 46,080.0 mm³.',
        'Elevation-Gated Overhang & Knockout Rule: Excluding only z = 0 mm base facets, every '
        'normal n_f must satisfy θ_f = arcsin(max(0, −n_f · ẑ)) ≤ 45.0° (assumed geometric bound, '
        'not a printability claim), rejecting flipped normals, flare > 16 mm, and z > 0 soffits.',
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE X.05-A · ARCSIN OVERHANG VS. POLAR ARCCOS COMPLEMENT',
        'body': (
            'For outward wall normal n_f = (Δz, 0, −Δhw)/√(Δz² + Δhw²), −n_f · ẑ equals sin θ_wall, '
            'so tilt from vertical is arcsin(−n_f · ẑ) = arctan(Δhw/Δz) = 14.04°, whereas '
            'arccos(−n_f · ẑ) = 75.96° measures angle from −ẑ.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE X.05-B · FIXED 3MF TIMESTAMPS & PART-21 STEP SKETCH',
        'body': (
            'write_3mf pins ZipInfo.date_time for Git reproducibility, and write_step_ap242 emits an '
            'illustrative Part-21 POLY_LOOP sketch (use build123d or CadQuery on OpenCascade for '
            'EDGE_LOOP STEP AP242 solids).'
        ),
    },
    'walkthrough': [
        'Inspect the four-station strut in the WebGL2 viewer below; the flared upper head '
        '(z ∈ [32, 48] mm) in amber inclines outward at 14.04° from vertical.',
        'Slide Mid-Span Waist Width to reshape the waist volume, or drag Upper Head Flare past '
        '16 mm (or click [⚡ Planted-Defect / Boundary Knockout (Verifier FAIL)], setting waist '
        '24 mm and flare 20 mm → 51.34° and 66,560.0 mm³) to trigger the overhang alert.',
        'Download x05_artifact.3mf, x05_artifact.glb, and x05_artifact.step, or run '
        'verify_x05_toolchain_x05_simp_manifold_3mf.py (and with --planted-defect) locally.',
    ],
    't0_t1_certified': [
        'Deterministic stdlib generator (skills/toolchain/x05/make_x05.py) emitting '
        'x05_artifact.3mf (1,769 B), x05_artifact.glb (2,936 B), and an illustrative Part-21 '
        'POLY_LOOP x05_artifact.step (11,824 B).',
        'Byte-level verifier (verify_x05_toolchain_x05_simp_manifold_3mf.py + '
        'tools/toolchain_x05_checks.py) checking β_0 = 1, χ = 2, 46,080.0 mm³ frustum/divergence '
        'parity, θ_max = 14.0362° ≤ 45.0° across GLB, STEP, and 3MF, and overhang/normal knockouts.',
        'Synchronized WebGL2 4-ring deformation, normal recomputation, and custom GLB/STEP/DXF '
        'export in src/modules/glb-viewer.mjs.',
    ],
    't2_t3_open_horizon': [
        'Educational Geometry Boundary: Every file on this page is an educational artifact and an '
        'explanation, not a structural design method; nothing is certified as load-bearing, '
        'printable, safe, or fit for any purpose.',
        'Open-Toolchain Horizon: Coupled finite-element SIMP extraction to 3MF Beam Lattice '
        '(<beamlattice>) and OpenCascade EDGE_LOOP STEP AP242 export via build123d.',
    ],
    'sources': [
        'Michell, A. G. M. (1904). LVIII. The limits of economy of material in frame-structures. '
        'Philosophical Magazine, 8(47), 589–597. DOI 10.1080/14786440409463229',
        'Requicha, A. A. G. (1980). Representations for rigid solids: Theory, methods, and systems. '
        'ACM Computing Surveys, 12(4), 437–464. DOI 10.1145/356827.356833',
        'Bendsøe, M. P. (1989). Optimal shape design as a material distribution problem. Structural '
        'Optimization, 1(4), 193–202. DOI 10.1007/bf01650949',
        'Mirtich, B. (1996). Fast and accurate computation of polyhedral mass properties. Journal of '
        'Graphics Tools, 1(2), 31–50. DOI 10.1080/10867651.1996.10487458',
        'Bendsøe, M. P., & Sigmund, O. (1999). Material interpolation schemes in topology '
        'optimization. Archive of Applied Mechanics, 69(9–10), 635–654. DOI 10.1007/s004190050248',
        'Benamou, J.-D., & Brenier, Y. (2000). A computational fluid mechanics solution to the '
        'Monge-Kantorovich mass transfer problem. Numerische Mathematik, 84(3), 375–393. DOI '
        '10.1007/s002110050002',
        'Sigmund, O. (2001). A 99 line topology optimization code written in Matlab. Structural and '
        'Multidisciplinary Optimization, 21(2), 120–127. DOI 10.1007/s001580050176',
        'Smith, M. C. (2002). Synthesis of mechanical networks: The inerter. IEEE Transactions on '
        'Automatic Control, 47(10), 1648–1662. DOI 10.1109/tac.2002.803532',
        'Katz, J. (2006). Aerodynamics of race cars. Annual Review of Fluid Mechanics, 38, 27–63. '
        'DOI 10.1146/annurev.fluid.38.050304.092016',
        'Crane, K., de Goes, F., Desbrun, M., & Schröder, P. (2013). Digital geometry processing '
        'with discrete exterior calculus. ACM SIGGRAPH 2013 Courses, Art. 7. DOI '
        '10.1145/2504435.2504442',
        'Feeney, A. B., Frechette, S. P., & Srinivasan, V. (2015). A portrait of an ISO STEP '
        'tolerancing standard as an enabler of smart manufacturing systems. Journal of Computing and '
        'Information Science in Engineering, 15(2), 021001. DOI 10.1115/1.4029050',
        'Suiker, A. S. J. (2018). Mechanical performance of wall structures in 3D printing '
        'processes: Theory, design tools and experiments. International Journal of Mechanical '
        'Sciences, 137, 145–170. DOI 10.1016/j.ijmecsci.2018.01.010',
        'Lalish, E. (2023–2026). Manifold: Exact manifold triangular meshes (Apache-2.0), '
        'https://github.com/elalish/manifold; and 3MF Consortium (2023), 3MF Core Specification '
        'v1.2.3, https://github.com/3MFConsortium/spec_core',
    ],
    'act4_human_ai': (
        'Coding agents asked to script 3D brackets can misstate overhang trigonometry, omit 3MF '
        'archive relationships, or leave seams open. Guided by SKILL.md, make_x05.py emits '
        'x05_artifact.3mf, x05_artifact.glb, x05_artifact.step, and manifest.json, while verify_x05 '
        'checks SHA-256 hashes, 3MF OPC entries and millimeter units, single-shell closure (3F = 2E, '
        'χ = 2), 46,080.0 mm³ frustum and divergence volume parity across all three files, and '
        'non-base (outside z = 0 mm) overhang tilt θ_f = arcsin(max(0, −n_f · ẑ)) ≤ 45.0°, rejecting '
        'flipped normals, 20 mm flare knockouts (51.34°), and z > 0 horizontal soffits (90.0°).'
    ),
    'act4_deepening': (
        'Closed frustum meshes connect to four companion Folios on Informatico.ai. In Folio E.11, '
        'SIMP density fields (Sigmund, 2001, DOI 10.1007/s001580050176) and mechanical inerter '
        'networks (Smith, 2002, DOI 10.1109/tac.2002.803532) require watertight boundary conversion '
        'before fabrication. In Folio P.07, underbody Venturi tunnels (Katz, 2006, DOI '
        '10.1146/annurev.fluid.38.050304.092016) load slender aero stays where mesh checks never '
        'replace structural testing. In Folio E.10, Suiker (2018, DOI 10.1016/j.ijmecsci.2018.01.010) '
        'models buckling and plastic collapse of 3D-printed walls omitted by purely geometric '
        'overhang rules. And in Folio M.09, Benamou and Brenier (2000, DOI 10.1007/s002110050002) '
        'formulate Monge–Kantorovich mass transfer as continuum density flow between cross-sections.'
    ),
    'plain_es': (
        'Piensen en una pieza digital para impresión tridimensional como una maqueta de cartón '
        'sellada en cada arista, donde una unión abierta o un triángulo invertido impide distinguir '
        'el interior sólido del aire vacío. Los voladizos crean otro reto. Las paredes muy '
        'inclinadas ceden sin soportes temporales debajo. Aquí se teje un puntal ahusado ilustrativo '
        'con cuatro anillos cuadrados horizontales para cerrar cada arista desde el origen. Ustedes '
        'pueden mover los dos controles para ajustar la cintura central y el ensanchamiento superior '
        'mientras cambian el volumen y la inclinación. Descarguen los archivos abiertos y corran el '
        'verificador en Python fuera de línea. Este folio es una explicación, no un método de diseño '
        'estructural. Ninguna de sus cifras o archivos puede usarse en una estructura real.'
    ),
    'deep_es': (
        'Este puntal ilustrativo en z ∈ {0, 16, 32, 48} mm con semianchos hw ∈ {20, 16, 12, 16} mm '
        '(no una corrida SIMP; Bendsøe, 1989; Sigmund, 2001) suma V = ∑_{k=1}^3 (h_k / 3)(A_{k-1} + '
        'A_k + √(A_{k-1} A_k)) = 46,080.0 mm³, igual al volumen por divergencia (Mirtich, 1996) en '
        'GLB, 3MF y el boceto Parte 21 POLY_LOOP STEP (compárese con STEP AP242 analítico en Feeney '
        'et al., 2015). En cada pared lateral con Δhw = Δw / 2, θ_wall = arcsin(max(0, −n_f · ẑ)) = '
        'arctan(max(0, Δhw) / Δz) = 14.04° ≤ 45.0° (arccos(−n_f · ẑ) = 75.96° es el complemento '
        'polar), y run_x05_strut_checks audita χ = 2 y 3F = 2E (Crane et al., 2013) excluyendo solo '
        'la base en z = 0 mm. Este folio es una explicación, no un método de diseño estructural, y '
        'ninguna de sus cifras o archivos puede usarse en una estructura real.'
    ),
    'distill_diagram': {
        'analogy_title': 'The Stepped Brick Corbel',
        'analogy_sub': 'Modest outward steps and sealed seams hold shape without falsework.',
        'force_a_title': 'Mid-Span Waist Width (w_2)',
        'force_a_sub': 'Sets the z = 32 mm square waist section and enclosed frustum volume.',
        'force_b_title': 'Upper Head Flare (Δhw_top)',
        'force_b_sub': 'Widens the z = 48 mm crown per side and steepens wall overhang.',
        'threshold_title': 'Geometric Overhang Rule of Thumb (θ ≤ 45°)',
        'threshold_pass': 'Wall tilt θ = 14.04° ≤ 45°: Within geometric overhang bound.',
        'threshold_fail': 'Flare past 16 mm forces θ > 45°: Exceeds geometric overhang bound.',
    },
 'act1_dropcap_es': 'En 1904, el ingeniero australiano Anthony George Maldon Michell derivó diseños de armazón de volumen mínimo cuyos elementos de tensión y compresión siguen curvas ortogonales. Las fresadoras de taller rara vez podían tallar tales costillas ramificadas a partir de bloques de metal sólido. Ocho décadas después, en Dinamarca, Martin Bendsøe y Ole Sigmund reformularon la optimización del diseño como una distribución continua de material a través de rejillas de elementos finitos. Sin embargo, convertir una rejilla de densidad pixelada en un límite sólido limpio sigue siendo complicado. Las superficies de vóxeles umbralizadas pueden dejar facetas escalonadas, costuras abiertas o triángulos invertidos que detienen los laminadores aditivos. En lugar de extraer isosuperficies ruidosas, esta página construye un puntal cónico de cuatro estaciones ilustrativo directamente a partir de anillos cuadrados cerrados. Un script de verificación de la biblioteca estándar audita entonces cada arista compartida, cada milímetro cúbico encerrado y la inclinación exterior de la pared en tres formatos de archivo abiertos. El resultado es un recorrido geométrico educativo, nunca un método de diseño estructural para una pieza real de carga.',
 'act1_body_es': 'Bendsøe (1989, DOI 10.1007/bf01650949) planteó la optimización de la forma como distribución de material; Bendsøe y Sigmund (1999, DOI 10.1007/s004190050248) compararon la interpolación de ley de potencia frente a los límites microestructurales, y Sigmund (2001, DOI 10.1007/s001580050176) publicó un código de minimización de cumplimiento de 99 líneas. La exportación de archivos sólidos requiere límites que separen el interior del exterior (Requicha, 1980, DOI 10.1145/356827.356833), tal como se aplica en la biblioteca Manifold bajo licencia Apache-2.0 de Emmett Lalish y en los archivos 3MF Core v1.2.3 indexados por unidad. Aquí, make_x05.py construye un puntal de cuatro anillos prescrito —un accesorio ilustrativo, no un resultado SIMP de elementos finitos— en x05_artifact.3mf (1,769 B), x05_artifact.glb (2,936 B) y un boceto ilustrativo Part-21 POLY_LOOP x05_artifact.step (11,824 B; compárese con el intercambio analítico EDGE_LOOP STEP AP242 completo en Feeney, Frechette, & Srinivasan, 2015, DOI 10.1115/1.4029050). Este folio es una explicación, no un método de diseño, y ninguno de sus números o archivos puede utilizarse en una estructura real.',
 'act1_stakes_es': 'Cuando una malla exportada tiene una media arista no emparejada, una normal invertida o un saliente descendente inadvertido, el sombreado suavizado puede ocultar el defecto hasta que un laminador o generador de mallas aborta el proceso. Verificar el cierre y la inclinación de la pared en Python estándar permite que ingenieros independientes, estudiantes y pequeños talleres inspeccionen archivos de malla abiertos en integración continua sin necesidad de suites de reparación pagadas. El verificador complementario analiza los tres archivos comprometidos, comprueba el emparejamiento de aristas de capa única, recalcula la suma del volumen del tronco de tres segmentos y audita cada normal de la faceta que no sea la base frente a una regla empírica de voladizo de cuarenta y cinco grados.',
 'pullquote_es': 'La verificación del cierre de media arista (3F = 2E) y la inclinación del voladizo de la faceta θ_wall = arcsin(max(0, −n_f · ẑ)) valida únicamente una malla geométrica; calificar cualquier pieza estructural real requiere análisis y pruebas de ingeniería física que este script educativo nunca realiza.',
 'act2_analogy_es': 'Imagine a un albañil creando ménsulas con hiladas planas de ladrillo hacia afuera de un pilar, desplazando cada capa ligeramente más allá de la anterior sin usar cimbra de madera. Mientras cada escalón exterior se mantenga modesto en relación con la altura de la hilada, la pared descansa establemente mientras sus caras exteriores forman una piel continua. Aquí termina la analogía: la albañilería real resiste el colapso mediante el lecho de mortero, la fricción y la compresión por peso muerto, mientras que nuestra auditoría digital mide únicamente el emparejamiento combinatorio de triángulos y la pendiente geométrica de la faceta, sin modelar la gravedad, la reología de polímeros, la deformación térmica o el pandeo.',
 'act2_plain_primer_es': 'Dos deslizadores y un conmutador de modo controlan el banco de trabajo a continuación. El Ancho de la Cintura Central establece el ancho cuadrado total en la cintura de treinta y dos milímetros entre 12 y 36 milímetros (ampliar más de 32 milímetros también inclina el segmento medio hacia afuera). El Ensanchamiento de la Cabeza Superior añade de 0 a 24 milímetros de semi-ancho exterior por lado en la corona de cuarenta y ocho milímetros en relación con la cintura, elevando el voladizo lateral de 0 grados a 14.04 grados a los 4 milímetros y superando los 45 grados por encima de los 16 milímetros. La segunda tarjeta de lectura permanece como texto fijo porque todas las configuraciones del deslizador mantienen la misma conectividad de 28 triángulos. Al hacer clic en el botón de Defecto Plantado / Eliminación de Límite, el Ancho de la Cintura Central se restablece a 24 milímetros y el Ensanchamiento de la Cabeza Superior se fija en 20 milímetros (51.34 grados, 66,560.0 milímetros cúbicos) para activar la alerta de voladizo del navegador, mientras que ejecutar el verificador de Python con su bandera de defecto plantado invierte el Triángulo 0 en la memoria para probar el rechazo de media arista.',
 'act2_intuition_es': 'Dos relaciones elementales rigen el puntal ilustrativo a través de z ∈ {0, 16, 32, 48} mm con semianchos cuadrados hw ∈ {20, 16, 12, 16} mm (áreas A ∈ {1,600, 1,024, 576, 1,024} mm²). La suma de la fórmula del tronco de pirámide cuadrada a través de los tres segmentos h_k = 16 mm resulta en V = ∑_{k=1}^3 (h_k / 3)(A_{k-1} + A_k + √(A_{k-1} A_k)) = 20,821.33 + 12,629.33 + 12,629.33 = 46,080.0 mm³, lo cual coincide con la suma de divergencia de frontera V = (1/6) ∑ v_0 · (v_1 × v_2) (Mirtich, 1996, DOI 10.1080/10867651.1996.10487458). Una pared lateral que asciende en Δz con un cambio de semiancho hacia el exterior Δhw = Δw / 2 tiene una normal unitaria n_f = (Δz, 0, −Δhw) / √(Δz² + Δhw²) en la cara +X, por lo que −n_f · ẑ = sin θ_wall (mientras que arccos(−n_f · ẑ) = 75.96° es el complemento polar). Por lo tanto, θ_wall = arcsin(max(0, −n_f · ẑ)) = arctan(max(0, Δhw) / Δz) es igual a 0° por debajo de z = 32 mm y arctan(4 / 16) = 14.04° en el cabezal acampanado, dentro de un límite empírico asumido de 45.0° (no es una constante del material). Las semi-aristas emparejadas (3F = 2E; Crane et al., 2013, DOI 10.1145/2504435.2504442) cierran V = 16, E = 42, F = 28 en χ = 2.',
 'act2_deepening_es': 'En el marco de Requicha (1980, DOI 10.1145/356827.356833), los sólidos rígidos son conjuntos de puntos cerrados regulares; las verificaciones más estrictas de variedad 2-manifold de capa única y de voladizos aquí pertenecen a run_x05_strut_checks en tools/toolchain_x05_checks.py. El contacto con la placa de impresión se identifica estrictamente por la elevación del vértice (los tres vértices en z = 0 mm), nunca solo por n_z ≈ −1: las 2 facetas de la base se asientan en la cama, mientras que cualquier plafón horizontal suspendido en z > 0 evalúa arcsin(1) = 90.0° y falla el cierre. Entre las otras 26 facetas, 2 facetas de la corona miran hacia +Z, 16 facetas de la pared inferior se estrechan hacia adentro a −14.0362° (voladizo de 0°) y 8 facetas del cabezal se expanden hacia afuera a +14.0362°. En src/modules/glb-viewer.mjs, los movimientos del deslizador actualizan los anillos de z = 32 y z = 48, recalculan las normales de los vértices de WebGL2 y el volumen con signo, y evalúan max(0, hw_2 − 16, Δhw_top) para la exportación en vivo de GLB y STEP Part-21.',
 'act4_human_ai_es': 'Los agentes de programación a los que se les pide crear scripts para soportes 3D pueden exponer incorrectamente la trigonometría de los voladizos, omitir las relaciones de los archivos 3MF o dejar costuras abiertas. Guiado por SKILL.md, make_x05.py genera x05_artifact.3mf, x05_artifact.glb, x05_artifact.step y manifest.json, mientras que verify_x05 verifica los hashes SHA-256, las entradas OPC de 3MF y las unidades en milímetros, el cierre de capa única (3F = 2E, χ = 2), la paridad de volumen entre el tronco y la divergencia de 46,080.0 mm³ en los tres archivos, y la inclinación del voladizo fuera de la base (fuera de z = 0 mm) θ_f = arcsin(max(0, −n_f · ẑ)) ≤ 45.0°, rechazando normales invertidas, descartes por expansión de 20 mm (51.34°) y plafones horizontales en z > 0 (90.0°).',
 'act4_deepening_es': 'Las mallas de tronco cerradas se conectan con cuatro Folios complementarios en Informatico.ai. En el Folio E.11, los campos de densidad SIMP (Sigmund, 2001, DOI 10.1007/s001580050176) y las redes de inerters mecánicos (Smith, 2002, DOI 10.1109/tac.2002.803532) requieren una conversión de frontera estanca antes de la fabricación. En el Folio P.07, los túneles Venturi del subchasis (Katz, 2006, DOI 10.1146/annurev.fluid.38.050304.092016) cargan tirantes aerodinámicos esbeltos donde las verificaciones de malla nunca sustituyen las pruebas estructurales. En el Folio E.10, Suiker (2018, DOI 10.1016/j.ijmecsci.2018.01.010) modela el pandeo y el colapso plástico de paredes impresas en 3D omitidos por las reglas geométricas puras de voladizo. Y en el Folio M.09, Benamou y Brenier (2000, DOI 10.1007/s002110050002) formulan la transferencia de masa de Monge–Kantorovich como un flujo de densidad de continuo entre secciones transversales.',
 'steps_es': [
     'Etapa 1: Anillos del puntal de cuatro estaciones — Colocar estaciones cuadradas a lo largo de z ∈ {0, 16, 32, 48} mm con semianchos hw ∈ {20, 16, 12, 16} mm (anchos de 40, 32, 24, 32 mm).',
     'Etapa 2: Triangulación de variedad 2-manifold de capa única — Unir anillos consecutivos con cuadriláteros en sentido antihorario hacia el exterior y sellar z = 0 y z = 48 en V = 16, E = 42, F = 28, β_0 = 1, χ = 2.',
     'Etapa 3: Paridad de volumen entre el tronco y formatos cruzados — Sumar V = ∑_{k=1}^3 (16/3)(A_{k-1} + A_k + √(A_{k-1}A_k)) = 46,080.0 mm³ frente al volumen de divergencia (Mirtich, 1996, DOI 10.1080/10867651.1996.10487458) en GLB, 3MF y STEP Part-21.',
     'Etapa 4: Auditoría de voladizos restringida por elevación — Verificar facetas que no sean la base (fuera de z = 0 mm) para θ_f = arcsin(max(0, −n_f · ẑ)) = 14.0362° ≤ 45.0° y rechazar normales invertidas, Δhw_top = 20 mm (51.34°) y plafones horizontales en z > 0 (90.0°).',
 ],
 'rules_es': [
     'Regla de no diseño solo para fines explicativos: Este folio y habilidad son una explicación del cierre de malla y la geometría de voladizos, no un método de diseño estructural, y ninguno de sus números o archivos puede utilizarse en una estructura real.',
     'Paridad de tronco y variedad en formatos cruzados: GLB, 3MF en milímetros ([Content_Types].xml, _rels/.rels, 3D/3dmodel.model, transformación de identidad) y entidades POLY_LOOP de STEP Part-21 deben coincidir en V = 16, E = 42, F = 28, β_0 = 1, χ = 2, y V = 46,080.0 mm³.',
     'Regla de voladizo y descarte restringida por elevación: Excluyendo únicamente las facetas de la base en z = 0 mm, cada normal n_f debe satisfacer θ_f = arcsin(max(0, −n_f · ẑ)) ≤ 45.0° (límite geométrico asumido, no una afirmación de imprimibilidad), rechazando normales invertidas, expansiones > 16 mm y plafones en z > 0.',
 ],
 'walkthrough_es': [
     'Inspeccione el puntal de cuatro estaciones en el visor WebGL2 a continuación; el cabezal superior acampanado (z ∈ [32, 48] mm) en color ámbar se inclina hacia afuera a 14.04° respecto a la vertical.',
     'Deslice el Ancho de la Cintura Central para remodelar el volumen de la cintura, o arrastre la Expansión del Cabezal Superior más allá de 16 mm (o haga clic en [⚡ Planted-Defect / Boundary Knockout (Verifier FAIL)], estableciendo la cintura en 24 mm y la expansión en 20 mm → 51.34° y 66,560.0 mm³) para activar la alerta de voladizo.',
     'Descargue x05_artifact.3mf, x05_artifact.glb y x05_artifact.step, o ejecute verify_x05_toolchain_x05_simp_manifold_3mf.py (y con --planted-defect) localmente.',
 ],
 't0_t1_certified_es': [
     'Generador determinista de stdlib (skills/toolchain/x05/make_x05.py) que emite x05_artifact.3mf (1,769 B), x05_artifact.glb (2,936 B) y un boceto ilustrativo POLY_LOOP de STEP Part-21 x05_artifact.step (11,824 B).',
     'Verificador a nivel de bytes (verify_x05_toolchain_x05_simp_manifold_3mf.py + tools/toolchain_x05_checks.py) que comprueba β_0 = 1, χ = 2, paridad de tronco/divergencia de 46,080.0 mm³, θ_max = 14.0362° ≤ 45.0° en GLB, STEP y 3MF, y descartes de voladizo/normal.',
     'Deformación sincronizada de 4 anillos en WebGL2, recálculo de normales y exportación personalizada de GLB/STEP/DXF en src/modules/glb-viewer.mjs.',
 ],
 't2_t3_open_horizon_es': [
     'Límite de geometría educativa: Cada archivo en esta página es un artefacto educativo y una explicación, no un método de diseño estructural; nada está certificado como capaz de soportar carga, imprimible, seguro o apto para cualquier propósito.',
     'Horizonte de cadena de herramientas abierta: Extracción de SIMP de elementos finitos acoplada a Beam Lattice de 3MF (<beamlattice>) y exportación STEP AP242 EDGE_LOOP de OpenCascade a través de build123d.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'La ménsula de ladrillo escalonada',
     'analogy_sub': 'Escalones exteriores modestos y costuras selladas mantienen la forma sin cimbras.',
     'force_a_title': 'Ancho de la Cintura Central (w_2)',
     'force_a_sub': 'Establece la sección cuadrada de la cintura en z = 32 mm y el volumen del tronco encerrado.',
     'force_b_title': 'Expansión del Cabezal Superior (Δhw_top)',
     'force_b_sub': 'Ensancha la corona en z = 48 mm por lado y aumenta la inclinación del voladizo de la pared.',
     'threshold_title': 'Regla empírica de voladizo geométrico (θ ≤ 45°)',
     'threshold_pass': 'Inclinación de pared θ = 14.04° ≤ 45°: Dentro del límite de voladizo geométrico.',
     'threshold_fail': 'La expansión más allá de 16 mm fuerza θ > 45°: Excede el límite de voladizo geométrico.',
 },
 'sidenote_1_es': {
     'kicker': 'SIDENOTE X.05-A · VOLADIZO ARCSIN VS. COMPLEMENTO POLAR ARCCOS',
     'body': 'Para la normal de la pared exterior n_f = (Δz, 0, −Δhw)/√(Δz² + Δhw²), −n_f · ẑ es igual a sin θ_wall, por lo que la inclinación respecto a la vertical es arcsin(−n_f · ẑ) = arctan(Δhw/Δz) = 14.04°, mientras que arccos(−n_f · ẑ) = 75.96° mide el ángulo desde −ẑ.',
 },
 'sidenote_2_es': {
     'kicker': 'SIDENOTE X.05-B · MARCAS DE TIEMPO 3MF FIJAS Y BOCETO STEP PART-21',
     'body': 'write_3mf fija ZipInfo.date_time para la reproducibilidad en Git, y write_step_ap242 emite un boceto ilustrativo POLY_LOOP de STEP Part-21 (use build123d o CadQuery en OpenCascade para sólidos EDGE_LOOP STEP AP242).',
 },
}
