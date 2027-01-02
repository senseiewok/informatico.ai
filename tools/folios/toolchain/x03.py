# -*- coding: utf-8 -*-
"""Tech & Tools · The Toolbox — Folio X.03: The Small Architecture Studio's Vault, Timber & Reciprocal Frame Kit: Equilibrium to Open CAD."""

FOLIO = {
    'slug': 'x03',
    'folio_id': 'X.03',
    'tool_id': 'TOOL-ARCH-1',
    'cat': 'architecture',
    'plate_slug': 'x03',
    'pillar_label_en': "Small Architect's Studio Toolbox · Parabolic Voussoir Geometry & Open CAD",
    'pillar_label_es': 'Caja de Herramientas para Pequeños Despachos de Arquitectura · Geometría de Dovelas',
    'badge_en': "TOOLBOX X.03 · SMALL-STUDIO PARABOLIC VOUSSOIR & CAD AUDIT KIT (STEP · 3MF · DXF · GLB)",
    'badge_es': 'HERRAMIENTA X.03 · KIT ABIERTO DE DOVELAS PARABÓLICAS Y AUDITORÍA CAD (STEP · 3MF · DXF · GLB)',
    'title': "The Small Architecture Studio's Vault, Timber & Reciprocal Frame Kit: Equilibrium to Open CAD",
    'title_es': 'El Kit de Bóvedas, Madera y Marcos Recíprocos para Pequeños Estudios de Arquitectura',
    'subtitle': (
        "How an illustrative seven-voussoir parabolic arch is extruded in pure Python into "
        "auditable GLB, 3MF, Part-21 STEP, and R2000 DXF files alongside the classical middle-third "
        "rule from elastic theory and a two-band radiative sky-cooling balance."
    ),
    'subtitle_es': (
        'Cómo un arco parabólico ilustrativo de siete dovelas se extruye en Python puro hacia '
        'archivos auditables GLB, 3MF, STEP Parte 21 y DXF R2000, junto con la regla clásica del '
        'tercio medio de la teoría elástica y un balance radiativo diurno de dos bandas.'
    ),
    'why_en': (
        'Small architecture studios and students exploring compression arches benefit from '
        'geometry scripts they can read in plain text and check in Git. Here, make_x03.py '
        'extrudes seven illustrative parabolic voussoir blocks into 3D (.glb, .3mf, Part-21 '
        '.step) and 2D elevation (.dxf) files, while verify_x03 audits per-block closure, '
        'shoelace volume parity, middle-third eccentricity, and a two-band radiative balance.'
    ),
    'why_es': (
        'Los pequeños despachos de arquitectura y estudiantes que exploran arcos a compresión se '
        'benefician de rutinas geométricas legibles y auditables en Git. Aquí, make_x03.py '
        'extruye siete dovelas parabólicas ilustrativas hacia archivos 3D (.glb, .3mf, .step '
        'Parte 21) y plantillas 2D (.dxf), mientras verify_x03 comprueba topología, volumen por '
        'lazada, núcleo central y un balance radiativo de dos bandas.'
    ),
    'governing_law': (
        'H = q L² / (8 f) = 27.0 kN (q = 12 kN/m) · |e(x)| ≤ t / 6 = 66.67 mm · '
        'χ = 2 N_v = 14 · q_net(8–13 μm) ≥ 80 W/m²'
    ),
    'governing_law_latex': r"H = \frac{q L^2}{8 f} = 27.0\;\mathrm{kN}\;(q = 12\;\mathrm{kN/m}), \\ |e(x)| \le \frac{t}{6} = 66.67\;\mathrm{mm}, \\ \chi = 2 N_v = 14, \\ q_{\mathrm{net}}(8\text{--}13\;\mu\mathrm{m}) \ge 80\;\mathrm{W/m^2}",
    'pass_pill_en': 'PASS · 7 VOUSSOIRS · χ = 14 · H = 27.0 kN · q_net = 98.4 W/m² · STEP+3MF+DXF+GLB',
    'pass_pill_es': 'APROBADO · 7 DOVELAS · χ = 14 · H = 27.0 kN · q_net = 98.4 W/m² · STEP+3MF+DXF+GLB',
    'generator_script': 'skills/toolchain/x03/make_x03.py',
    'verifier_script': 'skills/toolchain/x03/verify_x03_toolchain_x03_small_architect_vault_kit.py',
    'skill_dir': 'skills/toolchain/x03',
    'skill_name': 'toolchain-x03-small-architect-vault-kit',
    'formats': ('glb', 'step', '3mf', 'dxf'),
    'primary_doi': '10.1016/0020-7683(66)90018-7',
    'scite_summary': (
        'Grounded in Maxwell (1864), Heyman (1966), Mirtich (1996), Raman et al. (2014), '
        'Akbarzadeh et al. (2015), Feeney et al. (2015), and Mandal et al. (2018), checked offline.'
    ),
    'date_published': '2026-11-08',
    'date_redated': '2026-11-10',
    'current_edition': 'REV 1.4',
    'reading_time': '20 MIN READ',
    'small_studio_kit_en': (
        'Small-Studio Open Stack (Python 3 stdlib + Blender 4.2 / Bonsai + FreeCAD 1.0 + QCAD '
        'Community Edition / LibreCAD; COMPAS MIT for further research): Run make_x03.py to emit '
        'an illustrative 7-voussoir arch in x03_artifact.glb (5,320 B), Part-21 POLY_LOOP '
        'x03_artifact.step (32,991 B), x03_artifact.3mf (2,491 B), and x03_artifact.dxf '
        '(4,777 B), audited offline by verify_x03.'
    ),
    'small_studio_kit_es': (
        'Stack Abierto para Pequeños Estudios (Python 3 stdlib + Blender 4.2 / Bonsai + FreeCAD '
        '1.0 + QCAD Community Edition / LibreCAD; COMPAS MIT para investigación adicional): '
        'Ejecuten make_x03.py para emitir un arco ilustrativo de 7 dovelas en x03_artifact.glb '
        '(5,320 B), x03_artifact.step Parte 21 (32,991 B), x03_artifact.3mf (2,491 B) y '
        'x03_artifact.dxf (4,777 B), auditados con verify_x03.'
    ),
    'companion_folios': [
        ('architecture', 'a11', 'Folio A.11', '3D Polyhedral Graphic Statics & Sky-Cooling Vaults'),
        ('architecture', 'a01', 'Folio A.01', 'Heyman Masonry Vaults & Glaser Thermal Nodes'),
        ('architecture', 'a02', 'Folio A.02', 'Reciprocal Timber Nexorade Gridshells'),
        ('engineering', 'e02', 'Folio E.02', 'Herschel–Bulkley Concrete Rheology'),
    ],
    'external_links': [
        ('compas-dev/compas (MIT Computational Architecture Framework)', 'https://github.com/compas-dev/compas'),
        ('Bonsai BIM / IfcOpenShell (Native Open BIM)', 'https://bonsaibim.org/'),
        ('FreeCAD 1.0 BIM & Arch Workbench', 'https://www.freecad.org/'),
    ],
    'act1_dropcap': (
        'In 1675, Robert Hooke hid a structural insight inside a Latin anagram: as hangs the '
        'flexible chain, so, inverted, stands the rigid arch. Builders had shaped stone vaults '
        'for centuries through proportion and trial. Yet mid-twentieth-century structural handbooks '
        'treated unreinforced masonry with elastic beam equations that flagged danger when slight '
        'joint tension appeared. In 1966, Jacques Heyman refocused masonry mechanics on geometry '
        'rather than material crushing. Under zero-tension and non-sliding assumptions, a masonry '
        'arch stands safely inside the model when an equilibrium thrust line fits within its '
        'stonework. Later researchers translated reciprocal force polygons into open digital '
        'scripts for small studios. Here, a standard-library Python generator extrudes seven '
        'illustrative parabolic voussoir blocks across four open file formats while a byte-level '
        'checker audits shared edges, block volumes, and elevation contours. The result is an '
        'educational geometry walkthrough, not a structural design method for a real vault.'
    ),
    'act1_plain_bridge': (
        'Stone and brick blocks carry heavy weight well when pressed together, yet crack easily '
        'when pulled apart. A curved arch channels downward weight into an inward path of '
        'compression from block to block. As long as that compression path stays inside the middle '
        'third of each joint, the blocks remain in contact without tensile cracking. On this page, '
        'a small architectural studio or student can explore an illustrative seven-block parabolic '
        'arch in the browser. Two sliders adjust the crown height and the thrust offset while '
        'horizontal thrust updates on screen. You can download four open geometry files for '
        'three-dimensional viewing, solid modeling, desktop printing, and flat template layout, '
        'then run the companion Python checker offline. This page is an explanation of arch '
        'equilibrium and file geometry, not a structural design method. None of its numbers or '
        'files may be used on a real structure.'
    ),
    'act1_body': (
        "Heyman’s 1966 paper 'The Stone Skeleton' (DOI 10.1016/0020-7683(66)90018-7) states three "
        'idealized masonry assumptions: zero tensile strength, compressive stress well below '
        'crushing, and no joint sliding. Within that model, the lower-bound safe theorem holds '
        'that an arch is stable if one thrust line in equilibrium with external loads lies inside '
        'the arch thickness. Maxwell (1864, DOI 10.1080/14786446408643663) linked planar frames to '
        'reciprocal force polygons, and Akbarzadeh, Van Mele, and Block (2015, DOI '
        '10.1016/j.cad.2015.01.006) extended reciprocal duality to three-dimensional polyhedral '
        'frames. In Folio X.03, make_x03.py does not call COMPAS or solve polyhedral statics: it '
        'extrudes seven illustrative parabolic hexahedra in Python stdlib into GLB, 3MF, a '
        'Part-21 POLY_LOOP sketch (.step; compare EDGE_LOOP STEP AP242 in Feeney et al., 2015, '
        'DOI 10.1115/1.4029050), and R2000 DXF, paired in our own combined educational example '
        'with a two-band sky-cooling balance drawing on Raman et al. (2014, DOI '
        '10.1038/nature13883, HfO₂/SiO₂ multilayer) and Mandal et al. (2018, DOI '
        '10.1126/science.aat9513, porous P(VdF-HFP) coating). This folio is an explanation, not a '
        'design method, and none of its numbers or files may be used on a real structure.'
    ),
    'act1_stakes': (
        'Moving multi-block geometry between a 3D viewer, a slicer, and a 2D CAD program can '
        'introduce flipped normals, merged vertices, unit mismatches, or 2D contours whose area '
        'disagrees with the 3D mesh. Keeping both the generator and a byte-level checker in '
        'standard Python lets small studios and students inspect each geometric rule in plain '
        'text. Offline, verify_x03 parses all four artifacts, checks seven disconnected '
        'twelve-triangle hexahedra, compares 3D signed volume against the 2D DXF shoelace quad sum '
        'times bay width, and tests planted defects.'
    ),
    'pullquote': (
        'Auditing seven closed hexahedra (χ = 14), DXF shoelace volume parity, and |e| ≤ t / 6 '
        'checks an educational geometry fixture; real vaults require licensed engineering for '
        'crushing, sliding, buckling, settlement, and asymmetric loads.'
    ),
    'chronology': [
        (
            '1675',
            'Robert Hooke publishes the inverted hanging-chain anagram for compression arches.',
        ),
        (
            '1864',
            'James Clerk Maxwell relates planar frames to reciprocal force polygons '
            '(DOI 10.1080/14786446408643663).',
        ),
        (
            '1966',
            "Jacques Heyman publishes 'The Stone Skeleton' (DOI 10.1016/0020-7683(66)90018-7), "
            'stating plastic limit assumptions and the lower-bound safe theorem for masonry.',
        ),
        (
            '2014–2018',
            'Raman et al. (2014, DOI 10.1038/nature13883) test photonic daytime sky cooling and '
            'Mandal et al. (2018, DOI 10.1126/science.aat9513) report porous P(VdF-HFP) coatings.',
        ),
        (
            '2015–2026',
            'Akbarzadeh, Van Mele, and Block (2015, DOI 10.1016/j.cad.2015.01.006) formulate '
            'polyhedral graphic statics alongside open Python research tools.',
        ),
    ],
    'act2_analogy': (
        'Hold a heavy brass chain loosely between your hands and let it settle under its own '
        'weight. Gravity pulls each link into a tension curve. If you could freeze those links '
        'rigid and flip the curve upside down, tension along the links would invert into '
        'compression along an arch. As long as that thrust line stays inside the middle third of '
        'each dry-stone block, adjacent faces stay pressed together without opening a tensile gap. '
        'Where the analogy stops: real masonry and timber vaults have finite crushing strength, '
        'finite joint friction, mortar bedding, support settlement, asymmetric live loads, and '
        'out-of-plane buckling that a hanging chain and a planar middle-third check do not model.'
    ),
    'act2_plain_primer': (
        'Two sliders and a mode toggle control the workbench below. Vault Crown Rise varies '
        'parabolic rise between 1,200 and 3,000 millimeters across a 6,000-millimeter span, '
        'recomputing the seven radial voussoirs in WebGL2 (and in custom browser GLB, STEP, and '
        'elevation DXF exports) while updating horizontal thrust under an assumed 12 '
        'kilonewton-per-meter load. Thrust Eccentricity varies offset from 0 to 110 millimeters '
        'against the 66.67-millimeter middle-third limit without animating a four-hinge mechanism '
        'in 3D. Readout cards 1 and 3 remain fixed reference text. Clicking Planted-Defect / '
        'Boundary Knockout sets eccentricity to 95 millimeters to trigger the kern alert, while '
        'verify_x03 --planted-defect flips Triangle 0 in memory.'
    ),
    'act2_intuition': (
        'Across span L = 6000 mm, crown rise f = 2000 mm, thickness t = 400 mm, and width '
        'b = 600 mm, centerline height follows z(x) = f(1 − (2x / L)²), funicular for an assumed '
        'uniform horizontal-projection load q = 12.0 kN/m. Mid-span moment balance gives '
        'horizontal thrust H = q L² / (8 f) = 27.0 kN, and keeping linear no-tension joint stress '
        'non-negative requires |e| ≤ t / 6 = 66.67 mm (baseline assumed |e| = 18.0 mm). Each block '
        'is a closed hexahedron (V = 8, E = 18, F = 12, χ = 2), giving aggregate V = 56, E = 126, '
        'F = 84, β_0 = 7, and χ = 14 across GLB, 3MF, and Part-21 STEP, with divergence volume '
        '1.7724 × 10⁹ mm³ (Mirtich, 1996, DOI 10.1080/10867651.1996.10487458; float32 GLB '
        'quantization delta 7.3 × 10⁻⁸) matching DXF shoelace area × 600 mm. An illustrative '
        'two-band Planck balance (8–13 μm and complement; assumed T_a = 303.15 K, q_solar = 890 '
        'W/m², R_solar = 0.96, ε_{8–13 μm} = 0.95, ε_out = 0.90, ε_{atm,win} = 0.25, '
        'ε_{atm,out} = 0.92, h_c = 8.3 W/(m²·K)) gives q_net = 98.43 W/m² (461.8 W over 4.6918 m², '
        'vs assumed 80.0 W/m² floor) and ΔT_eq = −7.08 °C (vs assumed −4.5 °C ceiling).'
    ),
    'act2_deepening': (
        'While Akbarzadeh et al. (2015, DOI 10.1016/j.cad.2015.01.006) build 3D equilibrium via '
        'reciprocal force polyhedra, make_x03.py evaluates planar normals n(x_k) = (−dz/dx, 1) / '
        '√(1 + (dz/dx)²) at eight x-stations and extrudes seven disjoint hexahedra. Because global '
        'V − E + F = 14 could be spoofed by merged shells, run_x03_vault_checks partitions the '
        'mesh into β_0 = 7 components and checks single-umbrella closure (3F = 2E, χ = 2) and '
        'positive volume on each block across GLB, millimeter 3MF, and the single-CLOSED_SHELL '
        'Part-21 POLY_LOOP STEP sketch, then audits the 28 CUT and 7 MOUNTAIN DXF R2000 LINEs.'
    ),
    'sliders': [
        {
            'id': 'tp-tool-s0',
            'label': 'Vault Crown Rise f',
            'min': 1200,
            'max': 3000,
            'step': 100,
            'value': 2000,
            'unit': ' mm',
        },
        {
            'id': 'tp-tool-s1',
            'label': 'Thrust Eccentricity |e| (vs t/6 = 66.67 mm)',
            'min': 0,
            'max': 110,
            'step': 1,
            'value': 18,
            'unit': ' mm',
        },
    ],
    'readouts': [
        {'label': '7-Voussoir Topology (V, E, F) (fixed)', 'value': 'V=56, E=126, F=84 · χ=14'},
        {'label': 'Thrust H & Middle-Third Kern', 'value': 'H = 27.0 kN · |e| = 18.0 ≤ 66.67 mm'},
        {'label': '2-Band Sky-Cooling Model (fixed)', 'value': 'q_net = 98.4 W/m² · ΔT_eq = −7.08 °C'},
        {'label': '4-Format & Kern Gate', 'value': 'GLB · STEP · 3MF · DXF PASS'},
    ],
    'steps': [
        'Stage 1: Parabolic Stations — Evaluate z(x_k) = f(1 − (2x_k/L)²) and unit normal n(x_k) '
        'at 8 stations (L = 6000, f = 2000, t = 400 mm; H = 27.0 kN at assumed q = 12 kN/m).',
        'Stage 2: Hexahedral Extrusion — Extrude 7 radial quads across b = 600 mm into disjoint '
        '(V, E, F, χ) = (8, 18, 12, 2) hexahedra (total V = 56, E = 126, F = 84, β_0 = 7, χ = 14).',
        'Stage 3: Four-Format Export & Radiative Balance — Emit GLB, Part-21 POLY_LOOP STEP, '
        'millimeter 3MF, and R2000 DXF, plus the two-band Planck flux over 4.6918 m².',
        'Stage 4: Parity & Knockout Audit — Check 7-block closure in GLB/STEP/3MF, DXF shoelace × '
        '600 mm volume match, |e| ≤ 66.67 mm, q_net ≥ 80 W/m², ΔT_eq ≤ −4.5 °C, and knockouts.',
    ],
    'rules': [
        'Explanation-Only Non-Design Rule: This folio and skill are an explanation of geometry '
        'and file checks, not a structural design method, omit sliding, crushing, buckling, and '
        'settlement checks, and none of their numbers or files may be used on a real structure.',
        'Four-Format 7-Block & DXF Shoelace Parity: GLB, millimeter 3MF, and Part-21 POLY_LOOP '
        'STEP must hold β_0 = 7 closed hexahedra ((8, 18, 12, χ = 2) each; total χ = 14) matching '
        'DXF R2000 ($INSUNITS = 4) CUT shoelace area × 600 mm within 10⁻⁴ relative error.',
        'Assumed-Constant Kern & Radiative Bounds: At assumed q = 12 kN/m and |e| = 18 mm, '
        'H = q L²/(8 f) = 27.0 kN and |e| ≤ t/6 = 66.67 mm, while the assumed two-band Planck '
        'balance (h_c = 8.3 W/(m²·K), ε_out = 0.90, ε_{atm,win} = 0.25, ε_{atm,out} = 0.92) '
        'satisfies q_net = 98.43 ≥ 80 W/m² and ΔT_eq = −7.08 ≤ −4.5 °C.',
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE X.03-A · 3D EXTRUSION VOLUME VS. 2D DXF SHOELACE SUM',
        'body': (
            'Extruding seven planar (x, z) quads across b = 600 mm means the DXF CUT shoelace '
            'area sum times b matches the 3D divergence volume (1.7724 × 10⁹ mm³).'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE X.03-B · PART-21 STEP SKETCH VS. COMPAS & BONSAI BIM',
        'body': (
            'x03_artifact.step is a stdlib Part-21 POLY_LOOP sketch; use build123d / FreeCAD for '
            'OpenCascade EDGE_LOOP STEP AP242 solids and MIT COMPAS or Bonsai BIM for research.'
        ),
    },
    'walkthrough': [
        'Orbit the 7-voussoir arch in the WebGL2 viewer below; Readouts 1 and 3 stay fixed cards.',
        'Drag Vault Crown Rise f to reshape the 7 voussoirs and H, or set Thrust Eccentricity '
        'past 66.67 mm (or click [⚡ Planted-Defect / Boundary Knockout], |e| = 95 mm) for the alert.',
        'Download x03_artifact.{dxf,step,3mf,glb} or run verify_x03 (and --planted-defect) locally.',
    ],
    't0_t1_certified': [
        'Stdlib generator (skills/toolchain/x03/make_x03.py) emitting x03_artifact.glb, Part-21 '
        'POLY_LOOP x03_artifact.step, millimeter x03_artifact.3mf, and R2000 x03_artifact.dxf.',
        'Verifier (verify_x03_toolchain_x03_small_architect_vault_kit.py + toolchain_x03_checks.py) '
        'checking β_0 = 7 hexahedra (χ = 14), DXF shoelace × 600 mm parity, MOUNTAIN chords, '
        'H = 27.0 kN, |e| ≤ 66.67 mm, two-band radiative bounds, and planted defects.',
        'Synchronized WebGL2 7-voussoir parabolic rebuild, readout parity, and custom GLB, STEP, '
        'and (x, z) elevation DXF export in src/modules/glb-viewer.mjs.',
    ],
    't2_t3_open_horizon': [
        'Educational Geometry Boundary: Every file on this page is an educational artifact and an '
        'explanation, not a structural design method; nothing is certified as load-bearing, '
        'printable, safe, or fit for any purpose.',
        'Open-Toolchain Horizon: 3D polyhedral graphic-statics vaults via COMPAS, OpenCascade '
        'EDGE_LOOP STEP AP242 solids, dew-point coupling, and IFC 4.3 exchange.',
    ],
    'sources': [
        'Maxwell, J. C. (1864). XLV. On reciprocal figures and diagrams of forces. Philosophical '
        'Magazine, 27(182), 250–261. DOI 10.1080/14786446408643663',
        'Heyman, J. (1966). The stone skeleton. International Journal of Solids and Structures, '
        '2(2), 249–279. DOI 10.1016/0020-7683(66)90018-7',
        'Mirtich, B. (1996). Fast and accurate computation of polyhedral mass properties. Journal '
        'of Graphics Tools, 1(2), 31–50. DOI 10.1080/10867651.1996.10487458',
        'Raman, A. P., Anoma, M. A., Zhu, L., Rephaeli, E., & Fan, S. (2014). Passive radiative '
        'cooling below ambient air temperature under direct sunlight. Nature, 515(7528), 540–544. '
        'DOI 10.1038/nature13883',
        'Akbarzadeh, M., Van Mele, T., & Block, P. (2015). On the equilibrium of funicular '
        'polyhedral frames and convex polyhedral force diagrams. Computer-Aided Design, 63, '
        '118–128. DOI 10.1016/j.cad.2015.01.006',
        'Feeney, A. B., Frechette, S. P., & Srinivasan, V. (2015). A portrait of an ISO STEP '
        'tolerancing standard as an enabler of smart manufacturing systems. Journal of Computing '
        'and Information Science in Engineering, 15(2), 021001. DOI 10.1115/1.4029050',
        'Mandal, J., Fu, Y., Overvig, A. C., Jia, M., Sun, K., Shi, N. N., Zhou, H., Xiao, X., '
        'Yu, N., & Yang, Y. (2018). Hierarchically porous polymer coatings for highly efficient '
        'passive daytime radiative cooling. Science, 362(6412), 315–319. DOI '
        '10.1126/science.aat9513',
        'Van Mele, T., et al. (2017–2026). COMPAS: A framework for computational research in '
        'architecture and structures (MIT License). https://github.com/compas-dev/compas',
    ],
    'act4_human_ai': (
        'Coding assistants scripting arch meshes can invert face normals, merge adjacent '
        'voussoirs, or omit DXF unit codes. Guided by SKILL.md, make_x03.py emits the four '
        'committed artifacts and manifest.json, while verify_x03 checks SHA-256 hashes, β_0 = 7 '
        'closed hexahedra (χ = 14) across GLB, STEP, and 3MF, DXF R2000 ($INSUNITS = 4) CUT '
        'shoelace area × 600 mm parity, MOUNTAIN parabolic chords, H = 27.0 kN, |e| ≤ 66.67 mm, '
        'and the two-band radiative bounds—catching geometric bugs without substituting for '
        'licensed structural engineering.'
    ),
    'act4_deepening': (
        'This kit links to four companion Folios. Folio A.01 pairs Heyman’s limit assumptions '
        '(1966, DOI 10.1016/0020-7683(66)90018-7) with Glaser vapor nodes. Folio A.11 studies '
        'polyhedral graphic statics (Akbarzadeh et al., 2015, DOI 10.1016/j.cad.2015.01.006) and '
        'daytime sky cooling from photonic multilayers (Raman et al., 2014, DOI '
        '10.1038/nature13883) to porous P(VdF-HFP) coatings (Mandal et al., 2018, DOI '
        '10.1126/science.aat9513). Folio A.02 examines reciprocal timber nexorades whose lap '
        'joints need bending and shear checks absent here, and Folio E.02 models '
        'Herschel–Bulkley mortar rheology.'
    ),
    'plain_es': (
        'Los bloques de piedra y ladrillo resisten bien cuando se comprimen entre sí, pero se '
        'agrietan con facilidad si trabajan a tensión. Un arco curvo encauza el peso vertical '
        'hacia una trayectoria interna de compresión de dovela en dovela. Mientras esa trayectoria '
        'permanezca dentro del tercio central de cada junta, las piezas mantienen contacto a '
        'compresión. En esta página, un taller pequeño de arquitectura o cualquier estudiante '
        'puede explorar un arco parabólico ilustrativo de siete dovelas directamente en su '
        'computadora. Dos deslizadores ajustan la flecha en la clave y la excentricidad mientras '
        'el empuje horizontal se actualiza en pantalla. Puedes descargar cuatro archivos '
        'abiertos para visualización tridimensional, modelado sólido, impresión de maquetas y '
        'trazo plano, y correr el verificador en Python fuera de línea. Este folio es una '
        'explicación, no un método de diseño estructural. Ninguna de sus cifras o archivos puede '
        'usarse en una estructura real.'
    ),
    'deep_es': (
        'Este ensamblaje ilustrativo de siete dovelas (L = 6000, f = 2000, t = 400, b = 600 mm; '
        'Heyman, 1966; Maxwell, 1864) evalúa z(x) = f(1 − (2x / L)²) bajo carga uniforme asumida '
        'q = 12.0 kN/m, dando H = q L² / (8 f) = 27.0 kN y |e| = 18.0 ≤ t / 6 = 66.67 mm. '
        'run_x03_vault_checks audita β_0 = 7 hexaedros cerrados (χ = 14) y volumen '
        '1.7724 × 10⁹ mm³ (Mirtich, 1996) en GLB, 3MF y el boceto Parte 21 STEP (Feeney et al., '
        '2015), igual al área por lazada CUT en DXF R2000 ($INSUNITS = 4) por 600 mm, más el '
        'balance radiativo asumido de dos bandas (h_c = 8.3 W/(m²·K), ε_out = 0.90, '
        'ε_{atm,win} = 0.25, ε_{atm,out} = 0.92; Raman et al., 2014; Mandal et al., 2018) con '
        'q_net = 98.43 W/m² y ΔT_eq = −7.08 °C. Este folio es una explicación, no un método de '
        'diseño estructural, y ninguna de sus cifras o archivos puede usarse en una estructura real.'
    ),
    'distill_diagram': {
        'analogy_title': 'The Inverted Hanging Chain',
        'analogy_sub': 'Chain tension inverts into arch compression within planar model limits.',
        'force_a_title': 'Vault Crown Rise (f)',
        'force_a_sub': 'Reshapes the 7 parabolic voussoirs and scales thrust H = q L² / (8 f).',
        'force_b_title': 'Thrust Line Eccentricity (|e|)',
        'force_b_sub': 'Offsets the planar compression resultant from joint mid-depth.',
        'threshold_title': 'Middle-Third Kern (|e| ≤ t/6 = 66.67 mm)',
        'threshold_pass': 'Offset |e| ≤ t/6 (66.67 mm): Planar model joint stays in compression.',
        'threshold_fail': 'Offset |e| > t/6 (66.67 mm): Exceeds planar middle-third kern bound.',
    },

 'act1_dropcap_es': 'En 1675, Robert Hooke ocultó una percepción estructural dentro de un anagrama en latín: así como cuelga la cadena flexible, así, invertida, se sostiene la bóveda rígida. Durante siglos, los constructores habían dado forma a las bóvedas de piedra mediante la proporción y el ensayo. Sin embargo, los manuales estructurales de mediados del siglo XX trataban la mampostería no reforzada con ecuaciones de vigas elásticas que señalaban peligro cuando aparecía una ligera tensión en las juntas. En 1966, Jacques Heyman reenfocó la mecánica de la mampostería en la geometría en lugar del aplastamiento del material. Bajo los supuestos de tensión cero y sin deslizamiento, un arco de mampostería se mantiene seguro dentro del modelo cuando una línea de empuje en equilibrio cabe dentro de su cantería. Investigadores posteriores tradujeron los polígonos de fuerzas recíprocas en scripts digitales abiertos para estudios pequeños. Aquí, un generador de Python de la biblioteca estándar extruye siete bloques de dovelas parabólicas ilustrativas en cuatro formatos de archivo abiertos, mientras que un verificador a nivel de bytes audita las aristas compartidas, los volúmenes de los bloques y los contornos de elevación. El resultado es un recorrido educativo de geometría, no un método de diseño estructural para una bóveda real.',
 'act1_body_es': "El artículo de Heyman de 1966 'The Stone Skeleton' (DOI 10.1016/0020-7683(66)90018-7) establece tres supuestos idealizados de la mampostería: resistencia a la tracción nula, esfuerzo de compresión muy por debajo del aplastamiento y ausencia de deslizamiento en las juntas. Dentro de ese modelo, el teorema de seguridad de límite inferior sostiene que un arco es estable si una línea de empuje en equilibrio con las cargas externas se encuentra dentro del espesor del arco. Maxwell (1864, DOI 10.1080/14786446408643663) vinculó los marcos planos con los polígonos de fuerzas recíprocas, y Akbarzadeh, Van Mele y Block (2015, DOI 10.1016/j.cad.2015.01.006) extendieron la dualidad recíproca a marcos poliédricos tridimensionales. En el Folio X.03, make_x03.py no llama a COMPAS ni resuelve estática poliédrica: extruye siete hexaedros parabólicos ilustrativos en Python stdlib hacia GLB, 3MF, un boceto Part-21 POLY_LOOP (.step; comparar EDGE_LOOP STEP AP242 en Feeney et al., 2015, DOI 10.1115/1.4029050) y R2000 DXF, combinados en nuestro propio ejemplo educativo con un dibujo de balance de enfriamiento celeste de dos bandas basado en Raman et al. (2014, DOI 10.1038/nature13883, multicapa de HfO₂/SiO₂) y Mandal et al. (2018, DOI 10.1126/science.aat9513, recubrimiento poroso de P(VdF-HFP)). Este folio es una explicación, no un método de diseño, y ninguno de sus números o archivos puede utilizarse en una estructura real.",
 'act1_stakes_es': 'Mover geometría de múltiples bloques entre un visor 3D, un slicer y un programa CAD 2D puede introducir normales invertidas, vértices fusionados, discrepancias de unidades o contornos 2D cuya área no coincida con la malla 3D. Mantener tanto el generador como un verificador a nivel de bytes en Python estándar permite que los estudios pequeños y los estudiantes inspeccionen cada regla geométrica en texto plano. De forma local, verify_x03 analiza los cuatro artefactos, verifica siete hexaedros desconectados de doce triángulos, compara el volumen con signo 3D frente a la suma de cuadriláteros por el método de la lazada del DXF 2D multiplicada por el ancho del tramo, y pone a prueba defectos implantados.',
 'pullquote_es': 'La auditoría de siete hexaedros cerrados (χ = 14), la paridad de volumen de la lazada del DXF y la comprobación de |e| ≤ t / 6 constituyen una pieza geométrica educativa; las bóvedas reales requieren ingeniería estructural con licencia para evaluar aplastamiento, deslizamiento, pandeo, asentamiento y cargas asimétricas.',
 'act2_analogy_es': 'Sostenga una cadena pesada de latón holgadamente entre las manos y deje que se asiente bajo su propio peso. La gravedad empuja cada eslabón hacia una curva de tensión. Si pudiera congelar esos eslabones para que fueran rígidos y voltear la curva hacia arriba, la tensión a lo largo de los eslabones se invertiría en compresión a lo largo de un arco. Mientras esa línea de empuje permanezca dentro del tercio medio de cada bloque de piedra seca, las caras adyacentes se mantendrán presionadas sin abrir una brecha de tracción. Aquí termina la analogía: las bóvedas reales de mampostería y madera tienen una resistencia al aplastamiento finita, fricción de junta finita, lecho de mortero, asentamiento de los soportes, cargas vivas asimétricas y pandeo fuera del plano que una cadena colgante y una verificación planar del tercio medio no modelan.',
 'act2_plain_primer_es': 'Dos deslizadores y un interruptor de modo controlan el banco de trabajo a continuación. El control Vault Crown Rise varía la elevación parabólica entre 1,200 y 3,000 milímetros en un tramo de 6,000 milímetros, recalculando las siete dovelas radiales en WebGL2 (y en las exportaciones personalizadas del navegador en GLB, STEP y DXF de elevación), mientras actualiza el empuje horizontal bajo una carga asumida de 12 kilonewtons por metro. El control Thrust Eccentricity varía el desplazamiento de 0 a 110 milímetros frente al límite del tercio medio de 66.67 milímetros, sin animar un mecanismo de cuatro bisagras en 3D. Las tarjetas de lectura 1 y 3 permanecen como texto de referencia fijo. Al hacer clic en Planted-Defect / Boundary Knockout, la excentricidad se establece en 95 milímetros para activar la alerta de núcleo (kern), mientras que verify_x03 --planted-defect invierte el Triángulo 0 en la memoria.',
 'act2_intuition_es': 'Para un claro L = 6000 mm, flecha f = 2000 mm, espesor t = 400 mm y ancho b = 600 mm, la altura de la línea central sigue z(x) = f(1 − (2x / L)²), siendo funicular para una carga asumida uniforme de proyección horizontal q = 12.0 kN/m. El equilibrio de momentos en el centro del claro resulta en un empuje horizontal H = q L² / (8 f) = 27.0 kN; mantener el esfuerzo lineal de la junta sin tensión no negativo requiere que |e| ≤ t / 6 = 66.67 mm (se asume una línea base de |e| = 18.0 mm). Cada bloque es un hexaedro cerrado (V = 8, E = 18, F = 12, χ = 2), lo que da un agregado de V = 56, E = 126, F = 84, β_0 = 7 y χ = 14 a través de GLB, 3MF y Part-21 STEP, con un volumen de divergencia de 1.7724 × 10⁹ mm³ (Mirtich, 1996, DOI 10.1080/10867651.1996.10487458; delta de cuantización GLB float32 7.3 × 10⁻⁸) que coincide con el área de cordones (shoelace) de DXF × 600 mm. Un balance de Planck ilustrativo de dos bandas (8–13 μm y complemento; asumidos T_a = 303.15 K, q_solar = 890 W/m², R_solar = 0.96, ε_{8–13 μm} = 0.95, ε_out = 0.90, ε_{atm,win} = 0.25, ε_{atm,out} = 0.92, h_c = 8.3 W/(m²·K)) arroja q_net = 98.43 W/m² (461.8 W sobre 4.6918 m², frente a un piso asumido de 80.0 W/m²) y ΔT_eq = −7.08 °C (frente a un techo asumido de −4.5 °C).',
 'act2_deepening_es': 'Mientras que Akbarzadeh et al. (2015, DOI 10.1016/j.cad.2015.01.006) construyen el equilibrio 3D mediante poliedros de fuerzas recíprocas, make_x03.py evalúa las normales planas n(x_k) = (−dz/dx, 1) / √(1 + (dz/dx)²) en ocho estaciones x y extruye siete hexaedros disjuntos. Debido a que el valor global V − E + F = 14 podría ser simulado mediante superficies fusionadas, run_x03_vault_checks particiona la malla en β_0 = 7 componentes y verifica el cierre de paraguas único (3F = 2E, χ = 2) y el volumen positivo en cada bloque a través de GLB, 3MF en milímetros y el boceto STEP Part-21 POLY_LOOP de una sola CLOSED_SHELL, para luego auditar las 28 líneas CUT y 7 líneas MOUNTAIN del DXF R2000.',
 'act4_human_ai_es': 'Los asistentes de programación que generan mallas de arcos pueden invertir las normales de las caras, fusionar dovelas adyacentes u omitir los códigos de unidades de DXF. Guiado por SKILL.md, make_x03.py genera los cuatro artefactos comprometidos y el archivo manifest.json, mientras que verify_x03 verifica los hashes SHA-256, los β_0 = 7 hexaedros cerrados (χ = 14) en GLB, STEP y 3MF, la paridad del área de cordones (shoelace) de DXF R2000 ($INSUNITS = 4) CUT × 600 mm, las cuerdas parabólicas de MOUNTAIN, H = 27.0 kN, |e| ≤ 66.67 mm y los límites radiativos de dos bandas, detectando errores geométricos sin sustituir la ingeniería estructural profesional colegiada.',
 'act4_deepening_es': 'Este kit se vincula a cuatro Folios complementarios. El Folio A.01 empareja los supuestos de límite de Heyman (1966, DOI 10.1016/0020-7683(66)90018-7) con los nodos de vapor de Glaser. El Folio A.11 estudia la estática gráfica poliédrica (Akbarzadeh et al., 2015, DOI 10.1016/j.cad.2015.01.006) y el enfriamiento diurno del cielo mediante multicapas fotónicas (Raman et al., 2014, DOI 10.1038/nature13883) hasta recubrimientos porosos de P(VdF-HFP) (Mandal et al., 2018, DOI 10.1126/science.aat9513). El Folio A.02 examina nexorades de madera recíprocas cuyas uniones solapadas requieren verificaciones de flexión y cortante ausentes aquí, y el Folio E.02 modela la reología del mortero de Herschel–Bulkley.',
 'steps_es': [
     'Etapa 1: Estaciones parabólicas — Evaluar z(x_k) = f(1 − (2x_k/L)²) y la normal unitaria n(x_k) en 8 estaciones (L = 6000, f = 2000, t = 400 mm; H = 27.0 kN para una q asumida = 12 kN/m).',
     'Etapa 2: Extrusión hexaédrica — Extruir 7 cuadriláteros radiales a través de b = 600 mm en hexaedros disjuntos (V, E, F, χ) = (8, 18, 12, 2) (total V = 56, E = 126, F = 84, β_0 = 7, χ = 14).',
     'Etapa 3: Exportación en cuatro formatos y balance radiativo — Generar GLB, Part-21 POLY_LOOP STEP, 3MF en milímetros y DXF R2000, además del flujo de Planck de dos bandas sobre 4.6918 m².',
     'Etapa 4: Auditoría de paridad y descartes — Verificar el cierre de 7 bloques en GLB/STEP/3MF, la coincidencia de volumen de área de cordones (shoelace) DXF × 600 mm, |e| ≤ 66.67 mm, q_net ≥ 80 W/m², ΔT_eq ≤ −4.5 °C y los descartes (knockouts).',
 ],
 'rules_es': [
     'Regla de no diseño: solo para fines explicativos: Este folio y habilidad son una explicación de geometría y verificaciones de archivos, no un método de diseño estructural; se omiten las verificaciones de deslizamiento, aplastamiento, pandeo y asentamiento, y ninguno de sus números o archivos puede utilizarse en una estructura real.',
     'Paridad de 7 bloques en cuatro formatos y área de cordones (shoelace) de DXF: GLB, 3MF en milímetros y Part-21 POLY_LOOP STEP deben contener β_0 = 7 hexaedros cerrados (cada uno con 8, 18, 12, χ = 2; total χ = 14) que coincidan con el área de cordones (shoelace) de DXF R2000 ($INSUNITS = 4) CUT × 600 mm con un error relativo menor a 10⁻⁴.',
     'Núcleo constante asumido y límites radiativos: Para una q asumida = 12 kN/m y |e| = 18 mm, H = q L²/(8 f) = 27.0 kN y |e| ≤ t/6 = 66.67 mm, mientras que el balance de Planck de dos bandas asumido (h_c = 8.3 W/(m²·K), ε_out = 0.90, ε_{atm,win} = 0.25, ε_{atm,out} = 0.92) satisface q_net = 98.43 ≥ 80 W/m² y ΔT_eq = −7.08 ≤ −4.5 °C.',
 ],
 'walkthrough_es': [
     'Orbiten el arco de 7 dovelas en el visor WebGL2 a continuación; las lecturas 1 y 3 permanecen como tarjetas fijas.',
     'Arrastren la Flecha del arco f para remodelar las 7 dovelas y H, o ajusten la Excentricidad del empuje más allá de 66.67 mm (o hagan clic en [⚡ Planted-Defect / Boundary Knockout], |e| = 95 mm) para activar la alerta.',
     'Descarguen x03_artifact.{dxf,step,3mf,glb} o ejecuten verify_x03 (y --planted-defect) localmente.',
 ],
 't0_t1_certified_es': [
     'Generador de la biblioteca estándar (skills/toolchain/x03/make_x03.py) que emite x03_artifact.glb, Part-21 POLY_LOOP x03_artifact.step, x03_artifact.3mf en milímetros y x03_artifact.dxf R2000.',
     'Verificador (verify_x03_toolchain_x03_small_architect_vault_kit.py + toolchain_x03_checks.py) que comprueba β_0 = 7 hexaedros (χ = 14), la paridad de área de cordones (shoelace) DXF × 600 mm, las cuerdas de MOUNTAIN, H = 27.0 kN, |e| ≤ 66.67 mm, los límites radiativos de dos bandas y los defectos implantados.',
     'Reconstrucción parabólica sincronizada de 7 dovelas en WebGL2, paridad de lectura y exportación personalizada de GLB, STEP y DXF de elevación (x, z) en src/modules/glb-viewer.mjs.',
 ],
 't2_t3_open_horizon_es': [
     'Límite de geometría educativa: Cada archivo en esta página es un artefacto educativo y una explicación, no un método de diseño estructural; nada está certificado como capaz de soportar carga, imprimible, seguro o apto para cualquier propósito.',
     'Horizonte de cadena de herramientas abierta: Bóvedas de estática gráfica poliédrica 3D mediante COMPAS, sólidos OpenCascade EDGE_LOOP STEP AP242, acoplamiento del punto de rocío e intercambio IFC 4.3.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'La cadena colgante invertida',
     'analogy_sub': 'La tensión de la cadena se invierte en compresión del arco dentro de los límites del modelo plano.',
     'force_a_title': 'Flecha del arco (f)',
     'force_a_sub': 'Remodela las 7 dovelas parabólicas y escala el empuje H = q L² / (8 f).',
     'force_b_title': 'Excentricidad de la línea de empuje (|e|)',
     'force_b_sub': 'Desplaza la resultante de compresión plana respecto a la profundidad media de la junta.',
     'threshold_title': 'Núcleo del tercio medio (|e| ≤ t/6 = 66.67 mm)',
     'threshold_pass': 'Desplazamiento |e| ≤ t/6 (66.67 mm): La junta del modelo plano permanece en compresión.',
     'threshold_fail': 'Desplazamiento |e| > t/6 (66.67 mm): Excede el límite del núcleo del tercio medio plano.',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA X.03-A · VOLUMEN DE EXTRUSIÓN 3D VS. SUMA DE ÁREA DE CORDONES (SHOELACE) DXF 2D',
     'body': 'Extruir siete cuadriláteros planos (x, z) a través de b = 600 mm significa que la suma del área de cordones (shoelace) de DXF CUT multiplicada por b coincide con el volumen de divergencia 3D (1.7724 × 10⁹ mm³).',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA X.03-B · BOCETO STEP PART-21 VS. COMPAS Y BONSAI BIM',
     'body': 'x03_artifact.step es un boceto stdlib Part-21 POLY_LOOP; utilicen build123d / FreeCAD para sólidos OpenCascade EDGE_LOOP STEP AP242 y MIT COMPAS o Bonsai BIM para investigación.',
 },
}
