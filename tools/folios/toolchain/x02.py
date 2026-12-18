# -*- coding: utf-8 -*-
"""Tech & Tools · The Toolbox — Folio X.02: Code-First Parametric Solids & Measured STEP AP242, 3MF, and GLB Round-Trip Fidelity."""

FOLIO = {
    'slug': 'x02',
    'folio_id': 'X.02',
    'tool_id': 'TOOL-ENG-1',
    'cat': 'engineering',
    'plate_slug': 'x02',
    'pillar_label_en': 'Engineering Toolbox · Code-First Parametric CAD & STEP AP242',
    'pillar_label_es': 'Herramientas de Ingeniería · CAD Paramétrico en Código y STEP AP242',
    'badge_en': 'TOOLBOX X.02 · BUILD123D / CADQUERY KERNEL → STEP AP242 · 3MF · GLB AUDIT',
    'badge_es': 'HERRAMIENTA X.02 · KERNEL BUILD123D / CADQUERY → AUDITORÍA STEP AP242 · 3MF · GLB',
    'title': 'Code-First Parametric Solids & Measured STEP AP242, 3MF, and GLB Round-Trip Fidelity',
    'title_es': 'Sólidos Paramétricos en Código y Fidelidad Medida entre STEP AP242, 3MF y GLB',
    'subtitle': (
        'Authoring version-controlled Python solids for independent mechanical and civil '
        'engineers while auditing volume parity across STEP Part 21, 3MF, and GLB and computing chordal sagitta for a reference bore.'
    ),
    'subtitle_es': (
        'Modelado de sólidos paramétricos en Python bajo control de versiones para ingenieros '
        'mecánicos y civiles independientes, auditando la paridad de volumen entre STEP Parte 21, 3MF y GLB y calculando la sagita cordal de un barreno de referencia.'
    ),
    'why_en': (
        "Independent engineers and small hardware shops shouldn't need "
        'commercial CAD licenses costing thousands of dollars per seat just to version-control a bracket, clevis, or structural node '
        'in Git. Code-first CAD in Python lets you parameterize dimensions as readable equations, '
        'review diffs in pull requests, and audit neutral exchange files offline for mesh '
        'topology and chordal tessellation error.'
    ),
    'why_es': (
        'Los ingenieros independientes y talleres pequeños no deberían pagar licencias comerciales de miles de dólares por usuario solo para versionar una ménsula o nodo estructural '
        'en Git. El CAD en código Python permite parametrizar cada cota, revisar cambios en '
        'pull requests y auditar archivos neutros fuera de línea en topología de malla y sagita '
        'cordal.'
    ),
    'governing_law': (
        'h_sagitta = R (1 − cos(π / N)) · V_step = V_flange + V_boss = 43,200 mm³ · ΔV / V < 10⁻⁶'
    ),
    'governing_law_latex': r"h_{\mathrm{sagitta}} = R\left(1 - \cos\frac{\pi}{N}\right), \\ V_{\mathrm{step}} = V_{\mathrm{flange}} + V_{\mathrm{boss}} = 43{,}200\;\mathrm{mm}^3, \\ \frac{\Delta V}{V} < 10^{-6}",
    'pass_pill_en': 'PASS · V = 43,200 mm³ · h_32 = 0.0722 mm · STEP (Part 21) + 3MF + GLB',
    'pass_pill_es': 'APROBADO · V = 43,200 mm³ · h_32 = 0.0722 mm · STEP (Part 21) + 3MF + GLB',
    'generator_script': 'skills/toolchain/x02/make_x02.py',
    'verifier_script': 'skills/toolchain/x02/verify_x02_toolchain_x02_parametric_step_3mf_roundtrip.py',
    'skill_dir': 'skills/toolchain/x02',
    'skill_name': 'toolchain-x02-parametric-step-3mf-roundtrip',
    'formats': ('glb', 'step', '3mf'),
    'primary_doi': '10.1115/1.4029050',
    'scite_summary': (
        'Grounded in Braid (1975), Requicha (1980), Cha Zhang & Tsuhan Chen (2001), and '
        'Feeney et al. (2015) ISO 10303-242 STEP AP242 exchange semantics.'
    ),
    'date_published': '2026-11-08',
    'date_redated': '2026-11-08',
    'current_edition': 'REV 1.0',
    'reading_time': '22 MIN READ',
    'small_studio_kit_en': (
        "Independent Engineer's Open Stack (build123d Apache-2.0 + FreeCAD 1.0 + OrcaSlicer): "
        'Use build123d or CadQuery on OpenCascade to export STEP B-rep solids with EDGE_LOOP boundaries for CNC shops (check which STEP schema your exporter writes), open x02_artifact.3mf and x02_artifact.glb in slicers '
        'or Blender, and run verify_x02 to audit our illustrative Part-21 STEP sketch, 3MF, and '
        'GLB for 43,200.0 mm³ volume and chordal sagitta bounds.'
    ),
    'small_studio_kit_es': (
        'Stack Abierto para Ingenieros Independientes (build123d Apache-2.0 + FreeCAD 1.0 + '
        'OrcaSlicer): Usa build123d o CadQuery sobre OpenCascade para exportar sólidos STEP B-rep con EDGE_LOOP para talleres CNC (revisa qué esquema STEP escribe tu exportador), abre x02_artifact.3mf y '
        'x02_artifact.glb en laminadores o Blender, y ejecuta verify_x02 para auditar el boceto ilustrativo Parte 21, 3MF y GLB en volumen (43,200.0 mm³) y sagita cordal.'
    ),
    'companion_folios': [
        ('engineering', 'e10', 'Folio E.10', '3D Concrete Printing Thixotropy & Suiker Buckling'),
        ('engineering', 'e06', 'Folio E.06', 'ASCE 7-22 Lead-Rubber Seismic Base Isolation'),
        ('engineering', 'e11', 'Folio E.11', 'SIMP Topology Optimization & Inerter Dampers'),
        ('math', 'm05', 'Folio M.05', 'AlphaGeometry 2 Neuro-Symbolic Euclidean Synthesis'),
    ],
    'external_links': [
        ('gumyr/build123d (Apache-2.0 Python BREP CAD)', 'https://github.com/gumyr/build123d'),
        ('CadQuery/cadquery (Apache-2.0 Parametric CAD)', 'https://github.com/CadQuery/cadquery'),
        ('3MF Consortium Core Specification', 'https://github.com/3MFConsortium/spec_core'),
    ],
    'act1_dropcap': (
        'At the University of Cambridge Computer-Aided Design Group in 1975, Ian Braid described a technique that synthesizes solids from primitive shapes such as a cube, wedge, or cylinder, which can be added or subtracted (DOI 10.1145/360715.360727). A wireframe drawing stores only lines, which cannot separate solid metal from empty air; a solid model has to say which side of each face is material. At the University of Rochester in 1980, Aristides Requicha set out a theory of regularized point sets for rigid solids (DOI 10.1145/356827.356833). Coarse polygon approximations bring a second problem, illustrated on this page: replacing a round locating bore with a handful of flat chords pulls the wall inward, which can pinch a mating pin. Auditing vertex pairing, enclosed '
        'volume, and chordal sagitta still guards open geometry files before any material is cut.'
    ),
    'act1_body': (
        'For decades, mechanical and structural engineering workflows relied on closed-source '
        'CAD programs whose binary files stripped parametric history or broke trimmed surfaces '
        'during translation. Building on the boundary-representation work of Braid (1975, DOI: '
        '10.1145/360715.360727) and the regularized solid-modeling theory of Requicha (1980, '
        'DOI: 10.1145/356827.356833), ISO 10303-242 STEP AP242 (described by Feeney et al., 2015, DOI: 10.1115/1.4029050) is an application protocol for exchanging product models, serialized in ISO 10303-21 clear text. A B-rep kernel such as OpenCascade, scripted through Apache-2.0 Python libraries such as build123d or CadQuery, writes STEP solids through EDGE_LOOP, ADVANCED_FACE, and SHAPE_DEFINITION_REPRESENTATION entities. '
        'In Folio X.02, our zero-dependency stdlib script make_x02.py emits a rectilinear '
        'stepped clevis pedestal (60 × 40 × 12 mm flange plus 40 × 20 × 18 mm boss) as 16 '
        'vertices and 28 triangles across binary glTF 2.0 (GLB), 3MF Core 1.2.3, and an '
        'illustrative Part-21 STEP entity sketch, while bounding cylindrical chordal sagitta.'
    ),
    'pullquote': (
        'Code-first CAD turns a mechanical part from an opaque binary file into an inspectable '
        'Python function: parameters go in, and open artifacts come out with checked 2-manifold '
        'topology, signed volume, and bounded chordal sagitta.'
    ),
    'chronology': [
        (
            '1975–1980',
            'Ian Braid at Cambridge (DOI 10.1145/360715.360727) and Aristides Requicha at '
            'Rochester (DOI 10.1145/356827.356833) describe solid synthesis from primitives and regularized set operations on solids.',
        ),
        (
            '1994–2015',
            'ISO 10303 pairs Part 21 ASCII clear-text encoding with ISO 10303-242 STEP AP242 '
            'Managed Model-Based 3D Engineering (Feeney et al., 2015, DOI 10.1115/1.4029050).',
        ),
        (
            '2001–2015',
            'Cha Zhang and Tsuhan Chen (DOI 10.1109/ICIP.2001.958278) use signed tetrahedral mesh volume integration; the 3MF Consortium releases unit-aware XML/ZIP '
            '3MF Core to replace unitless 1987 STL triangle soup.',
        ),
        (
            '2018–2026',
            'CadQuery 2 and build123d (Apache-2.0) bring Python scripting to OpenCascade so '
            'independent engineers can version-control parametric B-rep parts in Git.',
        ),
    ],
    'act2_intuition': (
        'Converting a smooth analytic cylinder into a triangle mesh for browser viewing or '
        'additive slicing introduces predictable polygon discretization error. For a circular '
        'locating bore of radius R approximated by an inscribed regular N-gon, the radial '
        'distance from the circular arc to the midpoint of each flat chord follows the sagitta '
        'relation h = R(1 − cos(π / N)), which behaves for large N as approximately R π² / '
        '(2 N²). On a reference bore of radius R = 15 mm, coarse tessellation at N = 12 facets '
        'pulls each chord inward by 0.5111 mm (and 1.1418 mm at N = 8), which could cause a '
        'precision dowel pin to bind. Raising N to 28 brings the sagitta down to 0.0943 mm '
        '(within a 0.10 mm clearance budget), and N = 32 reaches 0.0722 mm. By contrast, our '
        'exported stepped pedestal has purely planar orthogonal walls, so its 28 triangular '
        'facets enclose V = 43,200.0 mm³ without curved-surface discretization loss.'
    ),
    'sliders': [
        {
            'id': 'tp-tool-s0',
            'label': 'Circumferential Tessellation Facets N',
            'min': 8,
            'max': 64,
            'step': 4,
            'value': 32,
            'unit': 'N = ',
        },
        {
            'id': 'tp-tool-s1',
            'label': 'Upper Boss Height H_boss',
            'min': 10,
            'max': 30,
            'step': 2,
            'value': 18,
            'unit': ' mm',
        },
    ],
    'readouts': [
        {'label': 'Planar B-Rep / Mesh Volume', 'value': '43,200.0 mm³ (ΔV = 0.00%)'},
        {'label': 'Chordal Sagitta Error h(N)', 'value': '0.0722 mm (at R=15, N=32)'},
        {'label': 'STEP Part-21 Entity Audit', 'value': 'CLOSED_SHELL · 28 FACES PASS'},
        {'label': '3MF & GLB Parity Verdict', 'value': 'PASS · SHA-256 VERIFIED'},
    ],
    'steps': [
        'Stage 1: Parametric Stepped-Pedestal Mesh — Construct the 4-ring rectilinear stepped '
        'pedestal (60 × 40 × 12 mm base flange plus 40 × 20 × 18 mm boss) as a single 16-vertex, '
        '28-triangle closed 2-manifold with analytical volume 28,800 + 14,400 = 43,200.0 mm³.',
        'Stage 2: Illustrative ISO 10303-21 Part-21 STEP Sketch — Serialize 16 VERTEX_POINT '
        'records and 28 triangular POLY_LOOP / PLANE face records in millimeter units (#7) for '
        'text inspection (use build123d / OpenCascade when EDGE_LOOP STEP AP242 import is needed).',
        'Stage 3: Deterministic 3MF Core 1.2.3 & GLB Packaging — Serialize the same 16 vertices '
        'and 28 triangles into fixed-timestamp 3MF ZIP XML and Khronos glTF 2.0 binary buffers '
        'with SHA-256 provenance recorded in manifest.json.',
        'Stage 4: Cross-Format Parity & Chordal Sagitta Audit — Parse STEP, 3MF, and GLB to '
        'check V = 16, F = 28, χ = 2, millimeter units in STEP and 3MF, and signed volume 43,200.0 mm³ (Cha '
        'Zhang & Tsuhan Chen, 2001, DOI: 10.1109/ICIP.2001.958278), plus h(15, 32) = 0.072229 mm '
        '≤ 0.10 mm (N ≥ 28).',
    ],
    'rules': [
        'Cross-Format Topology, Unit & Volume Parity: Parsed DATA records in x02_artifact.step, '
        'millimeter XML in x02_artifact.3mf, and binary buffers in x02_artifact.glb must agree '
        'on V = 16, E = 42, F = 28, Euler χ = 2, and signed volume 43,200.0 mm³.',
        'Chordal Sagitta Clearance Bound: For a reference bore of radius R = 15 mm faceted into '
        'N chords, h = R(1 − cos(π/N)) equals 0.072229 mm at N = 32; keeping h ≤ 0.10 mm '
        'requires N ≥ 28 (whereas coarse N = 8 yields 1.1418 mm).',
        'Provenance & Planted-Defect Gate: Manifest SHA-256 hashes must match make_x02.py and '
        'all three artifacts, and verify_x02 must reject a flipped triangle normal, dropped STEP '
        'face, or unescaped ampersands in 3MF XML.',
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE X.02-A · WHY 3MF & STEP REPLACE UNITLESS 1987 STL',
        'body': (
            'Legacy 1987 STL files store disconnected triangle coordinates without units, '
            'shared vertex indices, or provenance metadata. Both 3MF Core 1.2.3 and STEP Part 21 '
            'declare explicit millimeter units and indexed vertex topology.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE X.02-B · ILLUSTRATIVE PART-21 SKETCH VS. OPENCASCADE STEP AP242',
        'body': (
            'Because make_x02.py uses only Python stdlib, x02_artifact.step is an illustrative '
            'Part-21 POLY_LOOP sketch rather than an OpenCascade-importable EDGE_LOOP + '
            'SHAPE_DEFINITION_REPRESENTATION solid. The file declares the AP242 schema name in its header but describes its faces with POLY_LOOP; export an importable STEP solid via build123d or CadQuery.'
        ),
    },
    'walkthrough': [
        'Rotate the stepped clevis pedestal in the WebGL2 inspector below and toggle Wireframe '
        'to inspect the 16-vertex, 28-triangle shoulder terrace at z = 12 mm.',
        'Drag Circumferential Tessellation Facets N from 32 down below 28 (or click [⚡ '
        'Planted-Defect / Boundary Knockout], which sets N = 8) to watch h = R(1 − cos(π/N)) '
        'cross the 0.10 mm clearance threshold.',
        'Download x02_artifact.3mf, x02_artifact.glb, and x02_artifact.step to inspect them, or clone the repository and run verify_x02 locally (and with --planted-defect) to inspect the JSON round-trip report.',
    ],
    't0_t1_certified': [
        'Stdlib generator (skills/toolchain/x02/make_x02.py) emitting watertight glTF 2.0 '
        '(.glb), 3MF Core 1.2.3 (.3mf), and an illustrative Part-21 STEP entity sketch (.step) '
        'for a stepped rectilinear pedestal.',
        'Stdlib verifier (verify_x02_toolchain_x02_parametric_step_3mf_roundtrip.py) parsing '
        'STEP DATA entities, 3MF XML, and GLB binary buffers for millimeter unit declarations (STEP and 3MF; the GLB has no unit tag), watertight '
        'χ = 2 topology, 43,200.0 mm³ signed volume, and h(15, 32) = 0.072229 mm ≤ 0.10 mm.',
        'Primary-source grounding in Braid (1975), Requicha (1980), Cha Zhang & Tsuhan Chen '
        '(2001), and Feeney et al. (2015) with offline DOI cache verification.',
    ],
    't2_t3_open_horizon': [
        'Educational Geometry Boundary: Every file on this page is an educational artifact; '
        'nothing is certified as load-bearing, printable, safe, or fit for any purpose.',
        'OpenCascade STEP AP242 Horizon: Full EDGE_LOOP, SHAPE_DEFINITION_REPRESENTATION, and '
        'CYLINDRICAL_SURFACE / NURBS STEP AP242 export requires build123d or CadQuery on '
        'OpenCascade rather than the stdlib Part-21 sketch shipped here.',
    ],
    'sources': [
        'Braid, I. C. (1975). The synthesis of solids bounded by many faces. Communications of '
        'the ACM, 18(4), 209–216. DOI 10.1145/360715.360727',
        'Requicha, A. A. G. (1980). Representations for rigid solids: Theory, methods, and '
        'systems. ACM Computing Surveys, 12(4), 437–464. DOI 10.1145/356827.356833',
        'Cha Zhang, & Tsuhan Chen. (2001). Efficient feature extraction for 2D/3D objects in '
        'mesh representation. Proceedings 2001 International Conference on Image Processing '
        '(ICIP), 3, 935–938. DOI 10.1109/ICIP.2001.958278',
        'Feeney, A. B., Frechette, S. P., & Srinivasan, V. (2015). A portrait of an ISO STEP '
        'tolerancing standard as an enabler of smart manufacturing systems. Journal of '
        'Computing and Information Science in Engineering, 15(2), 021001. DOI 10.1115/1.4029050',
        'Robinson, W. H. (1982). Lead-rubber hysteretic bearings suitable for protecting '
        'structures during earthquakes. Earthquake Engineering & Structural Dynamics, 10(4), '
        '593–604. DOI 10.1002/eqe.4290100408',
        'Sigmund, O. (2001). A 99 line topology optimization code written in Matlab. Structural '
        'and Multidisciplinary Optimization, 21(2), 120–127. DOI 10.1007/s001580050176',
        'Suiker, A. S. J. (2018). Mechanical performance of wall structures in 3D printing '
        'processes: Theory, design tools and experiments. International Journal of Mechanical '
        'Sciences, 137, 145–170. DOI 10.1016/j.ijmecsci.2018.01.010',
        'Trinh, T. H., Wu, Y., Le, Q. V., He, H., & Luong, T. (2024). Solving olympiad geometry '
        'without human demonstrations. Nature, 625, 476–482. DOI 10.1038/s41586-023-06747-5',
        'ISO 10303-242:2022 & ISO 10303-21:2016. Managed model-based 3D engineering (STEP '
        'AP242) and clear text encoding of the exchange structure.',
        '3MF Consortium. (2023). 3D Manufacturing Format Core Specification v1.2.3; and '
        'build123d Contributors (2023–2026), Apache-2.0 Python CAD library, '
        'https://github.com/gumyr/build123d',
    ],
    'act1_plain_bridge': (
        'Designing a metal bracket in code works much like writing a clear workshop recipe. '
        'Instead of dragging lines by hand, you state each measurement as a rule. Set a '
        'sixty-millimeter base flange and center a stepped mounting boss on top. Change one '
        'number, and the whole part updates together. Trouble often begins when you send that '
        'file to a machine shop or a printer. Milling software reads smooth analytic '
        'boundaries, whereas triangle-mesh printers chop curved holes into flat facets. Each '
        'flat facet pulls the wall slightly inward, so a locating pin may bind during assembly. '
        'On this page, you can turn a stepped pedestal in three dimensions and test how facet '
        'count changes bore clearance. Download the open files and run the companion Python '
        'script offline to check vertex, face, and volume counts yourself.'
    ),
    'act1_stakes': (
        'For an independent mechanical consultant or small hardware shop, silent geometry loss '
        'across file exports can stall fabrication. When a cylindrical bore of fifteen-millimeter '
        'radius is faceted into twelve chords instead of twenty-eight or thirty-two, inward '
        'chordal sagitta grows past half a millimeter, which may seize a hardened dowel pin '
        'during fit-up. At the same time, commercial CAD suites often cost several thousand '
        'dollars per seat annually and lock parametric feature trees inside proprietary binaries '
        'that Git cannot diff. Pairing Apache-2.0 Python kernels such as build123d or CadQuery '
        'with neutral STEP AP242 (Feeney et al., 2015, DOI: 10.1115/1.4029050), 3MF, and GLB '
        'workflows lets small teams keep dimensions in plain text, run automated byte-level '
        'topology checks in continuous integration, and share auditable artifacts with CNC '
        'machinists and additive fabricators.'
    ),
    'act2_analogy': (
        'A carpenter cutting a Japanese watari-ago notched timber joint planes each mortise and '
        'tenon cheek flat so opposing shoulders meet at clean right angles. Paring away a '
        'quarter-millimeter too much wood leaves the beam loose; leaving a proud ridge stops '
        'the joint from seating. Solid modeling requires similar geometric discipline so '
        'adjacent faces share edges cleanly without stray gaps. Where the analogy stops: timber '
        'swells with humidity and yields slightly along its grain, whereas digital boundary and '
        'mesh files fail through unpaired half-edges or polygon chordal shrinkage before any '
        'physical load is applied.'
    ),
    'act2_plain_primer': (
        'Two sliders and a knockout toggle control the interactive workbench below. The first '
        'slider sets Circumferential Tessellation Facets, modeling how many flat polygon sides '
        'approximate a fifteen-millimeter reference locating bore. At coarse settings such as '
        'eight or twelve facets, the flat chords pull inward across the opening and exceed a '
        'tenth-millimeter pin-clearance budget; at twenty-eight facets or higher, the chordal '
        'deviation stays within budget. The second slider adjusts Upper Boss Height on the '
        'stepped pedestal, updating the calculated block volume while keeping the base flange '
        'fixed. Clicking the Planted-Defect / Boundary Knockout button drops the facet slider to '
        'eight so the clearance alert fires in the browser, while running the Python verifier '
        'with its planted-defect flag flips a triangle normal in memory to test manifold '
        'rejection.'
    ),
    'act2_deepening': (
        'In Requicha’s (1980, DOI: 10.1145/356827.356833) solid-modeling framework, a valid '
        'rigid body is a regular closed point set (an r-set), which excludes dangling faces and edges. The stricter orientable 2-manifold condition used on this page is the mesh check in verify_x02, not a statement from that paper. Full B-rep kernels such as '
        'OpenCascade construct stepped solids via regularized Boolean union, dissolving the '
        'shared interior patch at z = 12 mm and exporting EDGE_LOOP boundaries. Our stdlib '
        'generator make_x02.py builds the same stepped polyhedron directly by stitching four '
        'rectangular vertex rings—outer 60 × 40 mm rings at z = 0 and z = 12 mm, stepping inward '
        'across an eight-triangle shoulder terrace to inner 40 × 20 mm rings at z = 12 and z = '
        '30 mm—into 16 shared vertices, 42 undirected edges, and 28 outward counter-clockwise '
        'triangles (3F = 2E, Euler characteristic χ = V − E + F = 2). Evaluating the signed '
        'origin-tetrahedron sum V = (1/6) ∑ v₀ · (v₁ × v₂) (Cha Zhang & Tsuhan Chen, 2001, DOI: '
        '10.1109/ICIP.2001.958278) yields 43,200.0 mm³ across GLB, 3MF, and the Part-21 sketch.'
    ),
    'act4_human_ai': (
        'Language models asked to write parametric Python CAD scripts can draft flange and boss '
        'dimensions quickly, yet they may also hallucinate API calls, invert face winding, or '
        'confuse faceted meshes with OpenCascade EDGE_LOOP B-reps. Folio X.02 pairs human '
        'tolerance specification with a deterministic offline check in verify_x02 rather than '
        'trusting generated files by eye. The human engineer sets the interface dimensions and '
        'the 0.10 mm bore-sagitta ceiling; make_x02.py emits the reference .glb, .3mf, and '
        'illustrative .step files alongside manifest.json; and verify_x02 checks SHA-256 hashes, millimeter unit declarations in STEP and 3MF (the GLB stores the same numbers with no unit tag), watertight χ = 2 topology, and 43,200.0 mm³ signed volume across all three files, checks h(15, 32) = 0.072229 mm ≤ 0.10 mm (requiring '
        'N ≥ 28), and verifies that flipped normals, dropped STEP faces, and malformed 3MF XML '
        'are rejected.'
    ),
    'act4_deepening': (
        'Verified parametric geometry connects directly to four companion Folios on '
        'Informatico.ai. In seismic isolation (Folio E.06), lead-rubber elastomeric bearings '
        '(Robinson, 1982, DOI: 10.1002/eqe.4290100408) are round parts of the kind a faceted file only approximates. In additive construction (Folio E.10), '
        'the mechanical model of printed wall structures by Suiker (2018, DOI: 10.1016/j.ijmecsci.2018.01.010) concerns walls built layer by layer, the kind of geometry a slicer derives from a solid file. In structural optimization (Folio E.11), density fields from SIMP '
        'penalization (Sigmund, 2001, DOI: 10.1007/s001580050176) require boundary '
        'reconstruction into watertight solids before machining or printing. And in formal '
        'geometry (Folio M.05), neuro-symbolic Euclidean synthesis in AlphaGeometry (Trinh et '
        'al., 2024, DOI: 10.1038/s41586-023-06747-5) mirrors the pairing of symbolic rules with '
        'an independent geometric checker.'
    ),
    'plain_es': (
        'Diseñar un soporte metálico mediante código funciona como escribir una receta clara de '
        'taller. En vez de arrastrar líneas a mano en la computadora, ustedes definen cada '
        'medida como una regla. Fijan una brida base de sesenta milímetros y centran encima un '
        'bloque escalonado. Cambian un número y toda la pieza se actualiza junta. El problema '
        'suele aparecer al compartir el archivo con un taller de maquinado o impresión. El '
        'maquinado lee fronteras geométricas continuas, mientras las mallas de impresión cortan '
        'los barrenos redondos en caras planas. Cada cara plana reduce un poco el claro '
        'interior y un pasador de acero puede atorarse al ensamblar. Aquí pueden girar el '
        'pedestal en tres dimensiones y probar cómo el número de divisiones afecta esa holgura. '
        'También pueden descargar los archivos abiertos y correr la rutina en Python para '
        'revisar vértices, caras y volumen.'
    ),
    'deep_es': (
        'El intercambio de sólidos entre formatos abiertos distingue las fronteras B-rep '
        'analíticas de las mallas trianguladas (Braid, 1975; Requicha, 1980). En OpenCascade '
        '(build123d o CadQuery), el protocolo ISO 10303-242 (STEP AP242; Feeney et al., 2015) '
        'codificado en texto ISO 10303-21 emplea EDGE_LOOP y SHAPE_DEFINITION_REPRESENTATION; '
        'nuestro generador en biblioteca estándar make_x02.py emite un boceto ilustrativo Parte 21 con 16 puntos VERTEX_POINT y 28 bucles POLY_LOOP cuya malla cerrada en '
        'milímetros coincide en topología (χ = 2) y volumen con signo (43,200.0 mm³; Cha Zhang '
        'y Tsuhan Chen, 2001) con 3MF y GLB. Para un barreno de referencia R = 15 mm aproximado '
        'por N facetas, la sagita cordal h = R(1 − cos(π/N)) mide 0.5111 mm en N = 12, baja a '
        '0.0722 mm en N = 32 y exige N ≥ 28 para mantenerse dentro de 0.10 mm.'
    ),
    'distill_diagram': {
        'analogy_title': 'The Notched Timber & Sliding Fit',
        'analogy_sub': 'Planed flat cheeks and bounded clearances let mating joints seat cleanly.',
        'force_a_title': 'Analytic B-Rep Solid (STEP AP242)',
        'force_a_sub': 'Closed OpenCascade EDGE_LOOP shells in ISO 10303-242 (or planar Part-21 sketch).',
        'force_b_title': 'Chordal Tessellation Sagitta h(N)',
        'force_b_sub': 'Polygon discretization pulls cylindrical bore walls inward by h(N).',
        'threshold_title': 'Pin Clearance Tolerance (h ≤ 0.10 mm)',
        'threshold_pass': 'Fine Tessellation (N ≥ 28): h ≤ 0.10 mm, locating pins slide clear.',
        'threshold_fail': 'Coarse Facets (N < 28): Sagitta h > 0.10 mm, locating pins may bind.',
    },

 'act1_dropcap_es': 'En 1975, en el Grupo de Diseño Asistido por Computadora de la Universidad de Cambridge, Ian Braid describió una técnica que sintetiza sólidos a partir de formas primitivas, como un cubo, una cuña o un cilindro, que pueden sumarse o restarse (DOI 10.1145/360715.360727). Un dibujo de estructura alámbrica solo almacena líneas, las cuales no pueden separar el metal sólido del aire vacío; un modelo sólido debe indicar qué lado de cada cara es material. En 1980, en la Universidad de Rochester, Aristides Requicha estableció una teoría de conjuntos de puntos regularizados para sólidos rígidos (DOI 10.1145/356827.356833). Las aproximaciones poligonales gruesas presentan un segundo problema, ilustrado en esta página: reemplazar un orificio de centrado redondo con un puñado de cuerdas planas desplaza la pared hacia adentro, lo que puede apretar un pasador de acoplamiento. La auditoría del emparejamiento de vértices, el volumen encerrado y la sagita cordal sigue siendo una protección para los archivos de geometría abiertos antes de que se realice cualquier corte de material.',
 'act1_body_es': 'Durante décadas, los flujos de trabajo de ingeniería mecánica y estructural dependieron de programas de CAD de código cerrado, cuyos archivos binarios eliminaban el historial paramétrico o rompían las superficies recortadas durante la traducción. Basándose en el trabajo de representación de contornos de Braid (1975, DOI: 10.1145/360715.360727) y en la teoría de modelado de sólidos regularizados de Requicha (1980, DOI: 10.1145/356827.356833), el ISO 10303-242 STEP AP242 (descrito por Feeney et al., 2015, DOI: 10.1115/1.4029050) es un protocolo de aplicación para el intercambio de modelos de productos, serializado en texto plano ISO 10303-21. Un núcleo B-rep como OpenCascade, programado mediante librerías de Python bajo licencia Apache-2.0 como build123d o CadQuery, escribe sólidos STEP a través de entidades EDGE_LOOP, ADVANCED_FACE y SHAPE_DEFINITION_REPRESENTATION. En Folio X.02, nuestro script de stdlib sin dependencias make_x02.py genera un pedestal de horquilla escalonado rectilíneo (brida de 60 × 40 × 12 mm más un saliente de 40 × 20 × 18 mm) como 16 vértices y 28 triángulos en formatos binarios glTF 2.0 (GLB), 3MF Core 1.2.3 y un esquema ilustrativo de entidad STEP Part-21, mientras limita la sagita cordal cilíndrica.',
 'act1_stakes_es': 'Para un consultor mecánico independiente o un pequeño taller de hardware, la pérdida silenciosa de geometría en las exportaciones de archivos puede detener la fabricación. Cuando un orificio cilíndrico de quince milímetros de radio se faceta en doce cuerdas en lugar de veintiocho o treinta y dos, la sagita cordal interna crece más de medio milímetro, lo que puede atascar un pasador guía endurecido durante el ensamblaje. Al mismo tiempo, las suites de CAD comerciales suelen costar varios miles de dólares por licencia anual y encierran los árboles de características paramétricas en binarios propietarios que Git no puede comparar mediante diff. Combinar núcleos de Python Apache-2.0 como build123d o CadQuery con flujos de trabajo neutrales de STEP AP242 (Feeney et al., 2015, DOI: 10.1115/1.4029050), 3MF y GLB permite que los equipos pequeños mantengan las dimensiones en texto plano, ejecuten verificaciones de topología automatizadas a nivel de byte en integración continua y compartan artefactos auditables con maquinistas CNC y fabricantes aditivos.',
 'pullquote_es': 'El CAD basado en código transforma una pieza mecánica de un archivo binario opaco en una función de Python inspeccionable: se ingresan parámetros y se obtienen artefactos abiertos con topología de variedad 2 (2-manifold) verificada, volumen con signo y sagita cordal limitada.',
 'act2_analogy_es': 'Un carpintero que realiza una unión de madera entallada japonesa watari-ago cepilla cada mejilla de la caja y la espiga para que queden planas y los hombros opuestos se encuentren en ángulos rectos perfectos. Retirar un cuarto de milímetro de madera en exceso deja la viga floja; dejar un relieve prominente impide que la unión asiente. El modelado de sólidos requiere una disciplina geométrica similar para que las caras adyacentes compartan aristas limpiamente sin huecos residuales. Aquí termina la analogía: la madera se hincha con la humedad y cede ligeramente a lo largo de su veta, mientras que los archivos de malla y de contorno digitales fallan debido a semi-aristas no emparejadas o a la contracción cordal de los polígonos antes de que se aplique cualquier carga física.',
 'act2_plain_primer_es': 'Dos deslizadores y un interruptor de desactivación controlan el banco de trabajo interactivo a continuación. El primer deslizador establece las Facetas de Teselación Circunferencial, modelando cuántos lados de polígono plano aproximan un orificio de centrado de referencia de quince milímetros. En configuraciones gruesas, como ocho o doce facetas, las cuerdas planas se desplazan hacia adentro en la abertura y exceden el margen de tolerancia del pasador de una décima de milímetro; con veintiocho facetas o más, la desviación cordal se mantiene dentro del margen. El segundo deslizador ajusta la Altura del Saliente Superior en el pedestal escalonado, actualizando el volumen calculado del bloque mientras mantiene fija la brida base. Al hacer clic en el botón Planted-Defect / Boundary Knockout, el deslizador de facetas baja a ocho para que se active la alerta de tolerancia en el navegador, mientras que la ejecución del verificador de Python con su bandera de defecto plantado invierte una normal de triángulo en la memoria para probar el rechazo de la variedad (manifold).',
 'act2_intuition_es': 'Convertir un cilindro analítico suave en una malla de triángulos para su visualización en el navegador o para el laminado aditivo introduce un error de discretización poligonal predecible. Para un agujero de centrado circular de radio R aproximado por un N-gono regular inscrito, la distancia radial desde el arco circular hasta el punto medio de cada cuerda plana sigue la relación de la sagita h = R(1 − cos(π / N)), que para valores grandes de N se comporta aproximadamente como R π² / (2 N²). En un agujero de referencia de radio R = 15 mm, una teselación gruesa con N = 12 facetas desplaza cada cuerda hacia adentro 0.5111 mm (y 1.1418 mm con N = 8), lo que podría provocar que un pasador de precisión se atasque. Aumentar N a 28 reduce la sagita a 0.0943 mm (dentro de un margen de tolerancia de 0.10 mm), y con N = 32 se alcanza 0.0722 mm. Por el contrario, nuestro pedestal escalonado exportado tiene paredes ortogonales puramente planas, por lo que sus 28 facetas triangulares encierran V = 43,200.0 mm³ sin pérdida por discretización de superficies curvas.',
 'act2_deepening_es': 'En el marco de modelado de sólidos de Requicha (1980, DOI: 10.1145/356827.356833), un cuerpo rígido válido es un conjunto de puntos cerrado regular (un r-set), lo que excluye caras y aristas sueltas. La condición más estricta de variedad 2-manifold orientable utilizada en esta página es la verificación de malla en verify_x02, no una declaración de dicho artículo. Los núcleos B-rep completos, como OpenCascade, construyen sólidos escalonados mediante la unión booleana regularizada, disolviendo el parche interior compartido en z = 12 mm y exportando los límites EDGE_LOOP. Nuestro generador de la stdlib make_x02.py construye el mismo poliedro escalonado directamente uniendo cuatro anillos de vértices rectangulares —anillos exteriores de 60 × 40 mm en z = 0 y z = 12 mm, escalando hacia adentro a través de una terraza de hombro de ocho triángulos hasta anillos interiores de 40 × 20 mm en z = 12 y z = 30 mm— en 16 vértices compartidos, 42 aristas no dirigidas y 28 triángulos en sentido antihorario hacia el exterior (3F = 2E, característica de Euler χ = V − E + F = 2). La evaluación de la suma signada de tetraedros respecto al origen V = (1/6) ∑ v₀ · (v₁ × v₂) (Cha Zhang & Tsuhan Chen, 2001, DOI: 10.1109/ICIP.2001.958278) arroja 43,200.0 mm³ en los archivos GLB, 3MF y el boceto Part-21.',
 'act4_human_ai_es': 'Los modelos de lenguaje a los que se les pide escribir scripts de CAD paramétricos en Python pueden redactar dimensiones de bridas y salientes rápidamente; sin embargo, también pueden alucinar llamadas a la API, invertir el sentido de las caras o confundir mallas facetadas con B-reps EDGE_LOOP de OpenCascade. El Folio X.02 empareja la especificación de tolerancia humana con una verificación determinista fuera de línea en verify_x02, en lugar de confiar en los archivos generados a simple vista. El ingeniero humano establece las dimensiones de la interfaz y el límite de la sagita del agujero de 0.10 mm; make_x02.py emite el archivo de referencia .glb, .3mf y los archivos .step ilustrativos junto con manifest.json; y verify_x02 verifica los hashes SHA-256, las declaraciones de unidades en milímetros en STEP y 3MF (el GLB almacena los mismos números sin etiqueta de unidad), la topología estanca χ = 2 y el volumen signada de 43,200.0 mm³ en los tres archivos, comprueba que h(15, 32) = 0.072229 mm ≤ 0.10 mm (requiriendo N ≥ 28), y verifica que se rechacen las normales invertidas, las caras STEP omitidas y el XML de 3MF mal formado.',
 'act4_deepening_es': 'La geometría paramétrica verificada se conecta directamente con cuatro Folios complementarios en Informatico.ai. En el aislamiento sísmico (Folio E.06), los apoyos elastoméricos de caucho con núcleo de plomo (Robinson, 1982, DOI: 10.1002/eqe.4290100408) son piezas redondas del tipo que un archivo facetado solo puede aproximar. En la construcción aditiva (Folio E.10), el modelo mecánico de estructuras de muros impresos de Suiker (2018, DOI: 10.1016/j.ijmecsci.2018.01.010) se refiere a muros construidos capa por capa, el tipo de geometría que un slicer deriva de un archivo sólido. En la optimización estructural (Folio E.11), los campos de densidad mediante penalización SIMP (Sigmund, 2001, DOI: 10.1007/s001580050176) requieren la reconstrucción de fronteras en sólidos estancos antes del mecanizado o la impresión. Y en la geometría formal (Folio M.05), la síntesis euclidiana neuro-simbólica en AlphaGeometry (Trinh et al., 2024, DOI: 10.1038/s41586-023-06747-5) refleja el emparejamiento de reglas simbólicas con un verificador geométrico independiente.',
 'steps_es': [
     'Etapa 1: Malla de pedestal escalonado paramétrico — Construir el pedestal escalonado rectilíneo de 4 anillos (brida de base de 60 × 40 × 12 mm más saliente de 40 × 20 × 18 mm) como una variedad 2-manifold cerrada de 16 vértices y 28 triángulos con un volumen analítico de 28,800 + 14,400 = 43,200.0 mm³.',
     'Etapa 2: Boceto ilustrativo STEP Part-21 ISO 10303-21 — Serializar 16 registros VERTEX_POINT y 28 registros de cara POLY_LOOP / PLANE triangulares en unidades de milímetros (#7) para inspección de texto (utilizar build123d / OpenCascade cuando se requiera la importación de STEP AP242 EDGE_LOOP).',
     'Etapa 3: Empaquetado GLB y 3MF Core 1.2.3 determinista — Serializar los mismos 16 vértices y 28 triángulos en un XML de 3MF ZIP con marca de tiempo fija y buffers binarios de glTF 2.0 de Khronos, con la procedencia SHA-256 registrada en manifest.json.',
     'Etapa 4: Paridad entre formatos y auditoría de la sagita de la cuerda — Analizar STEP, 3MF y GLB para verificar V = 16, F = 28, χ = 2, unidades en milímetros en STEP y 3MF, y volumen signada de 43,200.0 mm³ (Cha Zhang & Tsuhan Chen, 2001, DOI: 10.1109/ICIP.2001.958278), además de h(15, 32) = 0.072229 mm ≤ 0.10 mm (N ≥ 28).',
 ],
 'rules_es': [
     'Paridad de topología, unidades y volumen entre formatos: Los registros DATA analizados en x02_artifact.step, el XML en milímetros en x02_artifact.3mf y los buffers binarios en x02_artifact.glb deben coincidir en V = 16, E = 42, F = 28, Euler χ = 2 y volumen signada de 43,200.0 mm³.',
     'Límite de tolerancia de la sagita de la cuerda: Para un agujero de referencia de radio R = 15 mm facetado en N cuerdas, h = R(1 − cos(π/N)) es igual a 0.072229 mm con N = 32; mantener h ≤ 0.10 mm requiere N ≥ 28 (mientras que un N = 8 grueso produce 1.1418 mm).',
     'Filtro de procedencia y defectos implantados: Los hashes SHA-256 del manifiesto deben coincidir con make_x02.py y los tres artefactos, y verify_x02 debe rechazar una normal de triángulo invertida, una cara STEP omitida o ampersands sin escapar en el XML de 3MF.',
 ],
 'walkthrough_es': [
     'Rota el pedestal de horquilla escalonado en el inspector WebGL2 a continuación y activa la vista de estructura alámbrica (Wireframe) para inspeccionar la terraza de hombro de 16 vértices y 28 triángulos en z = 12 mm.',
     'Arrastra las Facetas de teselación circunferencial N desde 32 hacia abajo de 28 (o haz clic en [⚡ Planted-Defect / Boundary Knockout], que establece N = 8) para observar cómo h = R(1 − cos(π/N)) cruza el umbral de tolerancia de 0.10 mm.',
     'Descarga x02_artifact.3mf, x02_artifact.glb y x02_artifact.step para inspeccionarlos, o clona el repositorio y ejecuta verify_x02 localmente (y con --planted-defect) para inspeccionar el reporte de ida y vuelta (round-trip) en JSON.',
 ],
 't0_t1_certified_es': [
     'Generador de la stdlib (skills/toolchain/x02/make_x02.py) que genera archivos glTF 2.0 (.glb) estancos, 3MF Core 1.2.3 (.3mf) y un boceto ilustrativo de entidades STEP Part-21 (.step) para un pedestal rectilíneo escalonado.',
     'Verificador de la stdlib (verify_x02_toolchain_x02_parametric_step_3mf_roundtrip.py) que analiza entidades DATA de STEP, XML de 3MF y buffers binarios de GLB para declaraciones de unidades en milímetros (STEP y 3MF; el GLB no tiene etiqueta de unidad), topología estanca χ = 2, volumen signada de 43,200.0 mm³ y h(15, 32) = 0.072229 mm ≤ 0.10 mm.',
     'Fundamentación en fuentes primarias en Braid (1975), Requicha (1980), Cha Zhang & Tsuhan Chen (2001) y Feeney et al. (2015) con verificación de caché de DOI fuera de línea.',
 ],
 't2_t3_open_horizon_es': [
     'Límite de geometría educativa: Cada archivo en esta página es un artefacto educativo; nada está certificado como soporte de carga, imprimible, seguro o apto para cualquier propósito.',
     'Horizonte STEP AP242 de OpenCascade: La exportación completa de EDGE_LOOP, SHAPE_DEFINITION_REPRESENTATION y CYLINDRICAL_SURFACE / NURBS en STEP AP242 requiere build123d o CadQuery sobre OpenCascade, en lugar del boceto Part-21 de la stdlib incluido aquí.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'La madera entallada y el ajuste deslizante',
     'analogy_sub': 'Las caras planas cepilladas y las tolerancias delimitadas permiten que las juntas de acoplamiento asienten limpiamente.',
     'force_a_title': 'Sólido B-Rep analítico (STEP AP242)',
     'force_a_sub': 'Capas EDGE_LOOP cerradas de OpenCascade en ISO 10303-242 (o boceto planar Part-21).',
     'force_b_title': 'Sagita de teselación de cuerda h(N)',
     'force_b_sub': 'La discretización poligonal desplaza las paredes del agujero cilíndrico hacia adentro por h(N).',
     'threshold_title': 'Tolerancia de holgura del pasador (h ≤ 0.10 mm)',
     'threshold_pass': 'Teselación fina (N ≥ 28): h ≤ 0.10 mm, los pasadores de centrado deslizan sin obstrucciones.',
     'threshold_fail': 'Facetas gruesas (N < 28): Sagita h > 0.10 mm, los pasadores de centrado pueden atascarse.',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA X.02-A · POR QUÉ 3MF Y STEP REEMPLAZAN AL STL DE 1987 SIN UNIDADES',
     'body': 'Los archivos STL heredados de 1987 almacenan coordenadas de triángulos desconectados sin unidades, índices de vértices compartidos ni metadatos de procedencia. Tanto 3MF Core 1.2.3 como STEP Part 21 declaran explícitamente unidades en milímetros y topología de vértices indexados.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA X.02-B · BOCETO ILUSTRATIVO PART-21 VS. OPENCASCADE STEP AP242',
     'body': 'Debido a que make_x02.py utiliza únicamente la stdlib de Python, x02_artifact.step es un boceto ilustrativo POLY_LOOP de Part-21 en lugar de un sólido EDGE_LOOP + SHAPE_DEFINITION_REPRESENTATION importable en OpenCascade. El archivo declara el nombre del esquema AP242 en su encabezado, pero describe sus caras con POLY_LOOP; exporte un sólido STEP importable mediante build123d o CadQuery.',
 },
}
