# -*- coding: utf-8 -*-
"""Tech & Tools · The Toolbox — Folio X.06: Sub-Wavelength Acoustic & Topological Metamaterial Unit Cells: Genus g = 1 & Betti-Number Verification."""

FOLIO = {'slug': 'x06',
 'folio_id': 'X.06',
 'tool_id': 'TOOL-PHYS-MATH-1',
 'cat': 'physics_math',
 'plate_slug': 'x06',
 'pillar_label_en': 'Physics & Math Explorer Toolbox · Topological Genus & Acoustic Metamaterials',
 'pillar_label_es': 'Herramientas de Física y Matemáticas · Género Topológico y Metamateriales '
                    'Acústicos',
 'badge_en': 'TOOLBOX X.06 · GENUS-1 METAMATERIAL UNIT CELL (χ = 0 · β₁ = 2 · GLB · 3MF · STEP)',
 'badge_es': 'HERRAMIENTA X.06 · CELDA UNITARIA DE METAMATERIAL GÉNERO-1 (χ = 0 · β₁ = 2 · GLB · '
             '3MF · STEP)',
 'title': 'Sub-Wavelength Acoustic & Topological Metamaterial Unit Cells: Genus g = 1 & '
          'Betti-Number Verification',
 'title_es': 'Celdas Unitarias de Metamateriales Acústicos y Topológicos: Verificación de Género g '
             '= 1 y Números de Betti',
 'subtitle': 'Empowering independent physicists, acoustic designers, and math educators to '
             'generate pierced toroidal metamaterial unit cells (.glb, .3mf, .step) and verify '
             'Euler–Poincaré χ = V − E + F = 2 − 2g = 0 and Betti numbers (β₀=1, β₁=2, β₂=1) in '
             'stdlib Python.',
 'subtitle_es': 'Empoderando a físicos independientes, diseñadores acústicos y educadores '
                'matemáticos para generar celdas unitarias toroidales de metamateriales (.glb, '
                '.3mf, .step) y verificar Euler–Poincaré χ = V − E + F = 2 − 2g = 0 y los números '
                'de Betti (β₀=1, β₁=2, β₂=1) en Python puro.',
 'why_en': 'Why do topological physicists, acoustic engineers, and mathematicians care about '
           'through-holes in a 3D unit cell? Because a pierced channel changes the boundary '
           'surface from a sphere (genus g = 0, χ = 2) to a torus (genus g = 1, χ = 0, '
           'first Betti number β₁ = 2), giving a simple genus-1 test mesh that links persistent '
           'homology (Folio M.10) with resonator and periodic-lattice topics (Folios E.03 and '
           'P.10).',
 'why_es': '¿Por qué a los físicos topológicos, ingenieros acústicos y matemáticos les importan '
           'los túneles pasantes en una celda unitaria 3D? Porque un canal pasante cambia la '
           'superficie frontera de una esfera (género g = 0, χ = 2) a un toro (género g = 1, '
           'χ = 0, primer número de Betti β₁ = 2), lo que ofrece una malla de prueba sencilla de '
           'género 1 que vincula la homología persistente (Folio M.10) con temas de resonadores y '
           'redes periódicas (Folios E.03 y P.10).',
 'governing_law': 'χ = V − E + F = 16 − 48 + 32 = 0 = 2 − 2g (g = 1, β₁ = 2) · V = (L_o² − L_i²) H '
                  '= 349,440 mm³ · φ = 0.090',
 'governing_law_latex': r"\chi = V - E + F = 16 - 48 + 32 = 0 = 2 - 2g, \\ (g = 1,\; \beta_1 = 2), \\ V = (L_o^2 - L_i^2)H = 349{,}440\;\mathrm{mm}^3, \\ \varphi = 0.090",
 'pass_pill_en': 'PASS · GENUS g = 1 (χ = 0) · V = 349,440 mm³ · GLB+3MF+STEP',
 'pass_pill_es': 'APROBADO · GÉNERO g = 1 (χ = 0) · V = 349,440 mm³ · GLB+3MF+STEP',
 'generator_script': 'skills/toolchain/x06/make_x06.py',
 'verifier_script': 'skills/toolchain/x06/verify_x06_toolchain_x06_topological_metamaterial_cell.py',
 'skill_dir': 'skills/toolchain/x06',
 'skill_name': 'toolchain-x06-topological-metamaterial-cell',
 'formats': ('glb', '3mf', 'step'),
 'primary_doi': '10.1007/s00454-002-2885-2',
 'scite_summary': 'Edelsbrunner, Letscher & Zomorodian (2002) persistent-homology reference '
                  'checked in the offline citation cache; no retraction notice.',
 'date_published': '2026-11-08',
 'date_redated': '2026-12-22',
 'current_edition': 'REV 1.1',
 'reading_time': '20 MIN READ',
 'small_studio_kit_en': 'Independent Physicist, Acoustic Designer & Math Educator Kit (Python 3 '
                        'stdlib + Blender + FreeCAD + Ripser/GUDHI): Generate a genus-1 pierced '
                        'metamaterial unit cell (x06_artifact.glb, x06_artifact.3mf, '
                        'x06_artifact.step), inspect the inward-facing acoustic neck normals vs. '
                        'outward cell walls in WebGL2, and verify χ = V − E + F = 0 with '
                        'verify_x06.',
 'small_studio_kit_es': 'Kit para Físicos Independientes, Diseñadores Acústicos y Educadores '
                        'Matemáticos (Python 3 stdlib + Blender + FreeCAD + Ripser/GUDHI): Genera '
                        'una celda unitaria de metamaterial de género 1 (x06_artifact.glb, '
                        'x06_artifact.3mf, x06_artifact.step), inspecciona las normales del canal '
                        'acústico interior frente a las paredes exteriores en WebGL2 y verifica χ '
                        '= V − E + F = 0 con verify_x06.',
 'companion_folios': [('math',
                       'm10',
                       'Folio M.10',
                       'Persistent Homology Barcodes & Topological Data Analysis'),
                      ('engineering',
                       'e03',
                       'Folio E.03',
                       'Helmholtz Viscothermal Acoustic Metamaterials'),
                      ('physics',
                       'p10',
                       'Folio P.10',
                       'Topological Photonics & Integer Chern Numbers'),
                      ('engineering', 'e01', 'Folio E.01', 'Darcy–Brinkman Porous Percolation')],
 'external_links': [('GUDHI Library (MIT/GPL Topological Data Analysis)',
                     'https://gudhi.inria.fr/'),
                    ('scikit-tda / Ripser.py (MIT Persistent Homology)',
                     'https://github.com/scikit-tda/ripser.py'),
                    ('mikedh/trimesh (MIT Mesh Topology Inspector)',
                     'https://github.com/mikedh/trimesh')],
 'act1_dropcap': 'In his laboratory in 1860 at Heidelberg, Hermann von Helmholtz studied blown '
                 'glass spheres to analyze musical timbre. Holding a narrow bulb neck to his ear '
                 'while striking tuning forks, he observed that trapped air behaves like an '
                 'acoustic spring with a characteristic pitch. Thirty-five years later in Paris, '
                 'Henri Poincaré published Analysis Situs and reshaped how mathematicians classify '
                 'spaces under stretching and bending. He introduced Betti numbers to count '
                 'independent loops and enclosed cavities that distinguish a solid ball from a '
                 'doughnut shape. Modern metamaterial research borrows ideas from both traditions, '
                 'pairing periodic cavities with computational geometry. This toolbox page focuses '
                 'strictly on the mesh geometry side of that bridge. It checks whether a pierced '
                 'block forms a closed, single-hole surface before you open it in free desktop '
                 'tools, without modeling acoustic waves or claiming fitness for physical '
                 'fabrication.',
 'act1_body': 'In 2002, Herbert Edelsbrunner, David Letscher, and Afra Zomorodian published their '
              'framework for persistent homology (Discrete & Computational Geometry, DOI '
              '10.1007/s00454-002-2885-2), showing how multi-scale topological features can be '
              'computed algebraically from boundary matrices over binary fields. Four years later, '
              'Nicholas Fang and colleagues reported in Nature Materials (DOI 10.1038/nmat1644) '
              'that ultrasonic metamaterials built from resonant cavities can exhibit an effective '
              'negative bulk modulus. In digital geometry workflows, checking mesh topology before '
              'downstream simulation or inspection catches silent errors early. If a meshing step '
              'flips a triangle orientation on an inner channel or leaves an open seam, half-edge '
              'orientation consistency fails, signed volume shifts, and the discrete '
              'Euler–Poincaré check no longer holds.',
 'pullquote': 'When an inward-oriented channel pierces a 3D solid, two geometric facts hold at '
              'once in the triangle mesh: V − E + F drops from 2 to 0 for the through-hole, and '
              'signed-tetrahedron volume subtracts the inner void.',
 'chronology': [('1860–1863',
                 'Hermann von Helmholtz analyzes acoustic resonators whose neck mass and cavity '
                 'compliance respond to sound below the free-space wavelength.'),
                ('1895',
                 "Henri Poincaré publishes 'Analysis Situs', generalizing Euler's formula to "
                 'n-dimensional manifolds via alternating sums of Betti numbers χ = ∑ (−1)^k β_k.'),
                ('2002',
                 'Herbert Edelsbrunner, David Letscher, and Afra Zomorodian formalize persistent '
                 'homology (DOI 10.1007/s00454-002-2885-2) to track topological features across '
                 'filtration scales.'),
                ('2026',
                 'Informatico.ai ships X.06: an educational genus-1 mesh exported to GLB, 3MF, '
                 'and STEP with offline stdlib Euler–Betti and volume checks.')],
 'act2_intuition': 'The topological identity of this pierced block rests on its boundary surface '
                   'invariants. A closed sphere has Euler characteristic χ = 2 and genus g = 0. '
                   'Piercing a straight through-hole turns the boundary into a closed orientable '
                   'two-manifold of genus g = 1, topologically equivalent to a torus. In the '
                   'baseline mesh of 16 vertices, 48 edges, and 32 triangular facets, the '
                   'Euler–Poincaré sum gives χ = V − E + F = 16 − 48 + 32 = 0 = 2 − 2g. The '
                   'surface Betti numbers are β₀ = 1 (one connected surface), β₁ = 2 (two '
                   'independent non-contractible loops around the central tunnel and through the '
                   'torus), and β₂ = 1 (one closed enclosing shell). Analytically, the solid '
                   'volume obeys void subtraction: V = (L_o² − L_i²) H = (80² − 24²) × 60 = '
                   '349,440 mm³, giving an open-area porosity φ = L_i² / L_o² = 0.090.',
 'sliders': [{'id': 'tp-tool-s0',
              'label': 'Acoustic Channel Width L_i',
              'min': 8,
              'max': 56,
              'step': 4,
              'value': 24,
              'unit': ' mm'},
             {'id': 'tp-tool-s1',
              'label': 'Unit Cell Height H_cell',
              'min': 30,
              'max': 90,
              'step': 6,
              'value': 60,
              'unit': ' mm'}],
 'readouts': [{'label': 'Euler–Poincaré & Genus', 'value': 'V=16, E=48, F=32 · χ=0 (g=1)'},
              {'label': 'Surface Betti Numbers', 'value': 'β₀ = 1 · β₁ = 2 · β₂ = 1'},
              {'label': 'Solid Volume & Porosity φ', 'value': '349,440 mm³ · φ = 9.00%'},
              {'label': 'GLB / 3MF / STEP Verdict', 'value': 'PASS · DEFECT REJECTED'}],
 'steps': ['Stage 1: Outer Block & Pierced Channel Ring Construction — Place 8 outer vertices '
           '(±40, ±40, ±30 mm) and 8 inner channel vertices (±12, ±12, ±30 mm).',
           'Stage 2: Annular Terrace Stitching & Opposite-Winding Channel Walls — Orient outer '
           'walls away from the origin, inner channel walls toward the channel axis, and stitch '
           'top/bottom annular terraces into a 32-triangle closed 2-torus.',
           'Stage 3: Euler–Poincaré & Betti-Number Audit — Verify 3F = 2E (96 = 96), χ = V '
           '− E + F = 16 − 48 + 32 = 0, genus g = (2 − χ)/2 = 1, and first Betti number β₁ = 2g = '
           '2.',
           'Stage 4: Signed Void Subtraction & Multi-Format Export — Check V_mesh = (80² − 24²) '
           '× 60 = 349,440.0 mm³ and φ = 0.0900 across x06_artifact.glb, x06_artifact.3mf, and '
           'x06_artifact.step, and run the planted-defect knockout.'],
 'rules': ['Toroidal Euler–Poincaré Invariant: For a single connected closed orientable 2-manifold '
           'of genus g = 1, the vertex, edge, and face counts satisfy χ = V − E + F = 2 − 2g '
           '= 0 and 3F = 2E.',
           'Divergence Void-Subtraction Identity: Orienting the inner channel walls so normals '
           'point into the void yields signed volume V = (L_o² − L_i²) H = 349,440.0 mm³.',
           'Planted-Defect Orientation Check: Flipping triangle 0 breaks half-edge orientation '
           'consistency and signed volume, causing verify_x06 to fail.'],
 'sidenote_1': {'kicker': 'SIDENOTE X.06-A · WHY GENUS g = 1 TESTS WHAT CONVEX BOXES CANNOT',
                'body': "A verifier that only ever checks χ = 2 could hard-code Euler's sphere "
                        "formula. By testing χ = 2 (X.01, X.02, X.04, X.05), χ = 14 (X.03's 7 "
                        "voussoirs), and χ = 0 (X.06's genus-1 resonator), our topological "
                        'verifier is exercised across three distinct homology classes.'},
 'sidenote_2': {'kicker': 'SIDENOTE X.06-B · BRIDGING E.03, P.10 & M.10',
                'body': 'This single downloadable unit cell connects three pillars of '
                        'Informatico.ai: acoustic viscothermal metamaterials (E.03), periodic '
                        'photonic/phononic lattices (P.10), and persistent homology Betti barcodes '
                        '(M.10).'},
 'walkthrough': ['Orbit and tilt the pierced metamaterial unit cell in the WebGL2 viewer below; '
                 'notice the inner acoustic neck channel highlighted in warm minium orange against '
                 'the Prussian-blue outer shell.',
                 'Toggle Cross-Section or Wireframe to inspect how the top and bottom annular '
                 'terraces stitch the outer ring (0..7) to the inner channel ring (8..15) without '
                 'a single T-junction.',
                 'Download x06_artifact.glb, x06_artifact.3mf, and x06_artifact.step and run '
                 'verify_x06 locally to see χ = 0 and V = 349,440.0 mm³ verified.'],
 't0_t1_certified': ['Deterministic generator (skills/toolchain/x06/make_x06.py) emitting genus-1 '
                     'toroidal unit-cell artifacts in .glb, .3mf, and .step formats.',
                     'Stdlib topological verifier '
                     '(verify_x06_toolchain_x06_topological_metamaterial_cell.py) testing χ = V '
                     '− E + F = 0, genus g = 1, β₁ = 2, signed volume 349,440.0 mm³, and '
                     'planted-defect rejection.',
                     'Cross-pillar bridge connecting Engineering (E.03), Physics (P.10), and '
                     'Mathematics (M.10).'],
 't2_t3_open_horizon': ['Educational Geometry Boundary: Every file on this page is an educational '
                        'artifact; nothing is certified as load-bearing, printable, safe, or fit '
                        'for any purpose.',
                        'Future Edition 2 Extensions: Triply periodic minimal surface (Schoen '
                        'Gyroid genus g = 3 unit cell) marching-tetrahedra extraction and '
                        'Vietoris–Rips filtration barcodes.'],
 'sources': ['Edelsbrunner, H., Letscher, D., & Zomorodian, A. (2002). Topological persistence and '
             'simplification. Discrete & Computational Geometry, 28(4), 511–533. DOI '
             '10.1007/s00454-002-2885-2',
             'Fang, N., et al. (2006). Ultrasonic metamaterials with negative modulus. Nature '
             'Materials, 5(6), 452–456. DOI 10.1038/nmat1644',
             'Zomorodian, A., & Carlsson, G. (2005). Computing persistent homology. Discrete & '
             'Computational Geometry, 33(2), 249–274. DOI 10.1007/s00454-004-1146-y',
             'Crane, K. (2018). Discrete Differential Geometry: An Applied Introduction. Carnegie '
             'Mellon University.'],
 'act1_plain_bridge': 'In plain words: piercing a solid block with one straight through-hole '
                      'changes its surface from a ball to a doughnut. That single hole changes '
                      'the geometric checks a mesh must pass before any simulation begins. In '
                      'this browser workbench, two sliders change the hole width and cell '
                      'height. Moving them updates only the solid volume and open-area '
                      'porosity. The topology and Betti cards show fixed baseline text, and '
                      'the knockout button toggles an alert state. An offline Python script '
                      'checks the real mesh seams, face orientations, Euler count, and signed '
                      'volume. That script also flips one triangle on purpose to verify that '
                      'broken meshes fail. The downloadable three-dimensional viewing, '
                      'printing, and computer-aided design files are educational geometry '
                      'artifacts only. Nothing on this page is certified as printable, safe, or '
                      'fit for any physical purpose, nor is it production-ready or an acoustic '
                      'estimate.',
 'act1_stakes': 'When an unverified unit-cell mesh contains inverted face orientations, open '
                'seams, or self-intersecting walls, downstream finite-element acoustic simulations '
                'may fail to converge or may produce spurious boundary reflections. Checking the '
                'Euler–Poincaré characteristic, half-edge closure, and signed void volume in '
                'standard-library Python offline catches those mesh defects before anyone opens '
                'the geometry in Blender, FreeCAD, or a slicer. This page does not run acoustic '
                'simulations, estimate fabrication costs, or evaluate printability or material '
                'safety. It offers an inspectable geometry testbed so readers can check genus-one '
                'mesh invariants without proprietary software, leaving physical design and '
                'testing to qualified engineering workflows.',
 'act2_analogy': "Picture holding a solid cube of potter's clay. Press a wooden dowel straight "
                 'through the center and pull it out. You have pierced one continuous tunnel '
                 'through the block, turning a sphere-like surface into a rectangular doughnut '
                 'with one permanent handle that cannot disappear without slicing or gluing the '
                 'clay. Where this picture stops: the block on this page has a uniform square '
                 'through-hole rather than a narrow neck opening into a wider bottle cavity, and '
                 'checking its topological hole does not model sound waves, air viscosity, or '
                 'wall stiffness.',
 'act2_plain_primer': 'The workbench below provides two sliders and a knockout toggle. The first '
                      'slider adjusts Acoustic Channel Width (L_i) from 8 to 56 millimeters, and '
                      'the second adjusts Unit Cell Height (H_cell) from 30 to 90 millimeters. '
                      'Moving either slider recomputes only two geometric quantities in the '
                      'browser: solid volume V = (80² − L_i²) H_cell and open-area porosity '
                      'φ = L_i² / 80². The Euler–Poincaré and Betti-number cards display fixed '
                      'text for the baseline 16-vertex mesh, and the browser does not model '
                      'acoustic impedance or mass density. Pressing Counterfactual Axiom-Knockout '
                      'switches the browser verdict card to an alert state; the actual '
                      'triangle-0 winding flip and malformed-3MF XML rejection run offline inside '
                      'verify_x06_toolchain_x06_topological_metamaterial_cell.py.',
 'act2_deepening': 'At the algorithmic level, the generator and verifier check algebraic '
                   'topology and signed-volume closure on the discretized boundary mesh. The '
                   'Python generator stitches the outer perimeter to the inner channel with an '
                   'annular terrace triangulation that pairs every directed edge once in each '
                   'direction across neighboring facets (3F = 2E). Outer wall normals point away '
                   'from the centroid, while inner channel normals point toward the central axis '
                   'to mark the solid-void boundary. Summing signed tetrahedra via the discrete '
                   'divergence theorem matches analytical void subtraction (L_o² − L_i²) H = '
                   '349,440.0 mm³, checking watertight closure. Acoustic dissipation models such '
                   'as Johnson–Champoux–Allard are not implemented on this page; this verifier '
                   'audits mesh geometry only, not physical wave response.',
 'act4_human_ai': 'When a researcher asks a coding assistant to modify parametric dimensions in '
                  'make_x06.py and regenerate the GLB, 3MF, and STEP files, the companion '
                  'SKILL.md protocol pairs generation with an offline deterministic check. '
                  'Running verify_x06_toolchain_x06_topological_metamaterial_cell.py computes the '
                  'Euler–Poincaré sum χ = V − E + F, checks half-edge pairing (3F = 2E), audits '
                  'the signed volume against (L_o² − L_i²) H, and rejects a planted flipped '
                  'triangle and malformed 3MF XML. That workflow catches mesh corruption '
                  'deterministically, while leaving acoustic modeling, manufacturing tolerances, '
                  'and physical validation outside the scope of this educational tool.',
 'act4_deepening': 'The genus-1 mesh on this page serves as a concrete geometric link across '
                   'four companion folios without claiming to solve their physics here. In '
                   'topological data analysis (Folio M.10), persistent homology tracks the birth '
                   'and death of one-cycles (β₁ = 2) that define a toroidal boundary across '
                   'filtration scales. In acoustics (Folio E.03), periodic cavities motivate '
                   'viscothermal Helmholtz resonator models. In photonics (Folio P.10), '
                   'topological band invariants such as integer Chern numbers classify wave '
                   'modes in periodic media. In porous-flow studies (Folio E.01), Darcy–Brinkman '
                   'percolation depends on whether void channels connect across a solid matrix. '
                   'Each companion folio carries its own domain equations and limits.',
 'plain_es': 'En palabras sencillas: perforar un bloque sólido con un túnel recto cambia su '
             'superficie de una esfera a una dona. Ese único orificio modifica las comprobaciones '
             'geométricas que debe pasar la malla. En este banco de trabajo del navegador, dos '
             'deslizadores cambian el ancho del túnel y la altura de la celda. Al moverlos, solo '
             'se recalculan el volumen sólido y la porosidad de área abierta. Las tarjetas de '
             'topología y números de Betti muestran texto base fijo, y el botón de anulación solo '
             'activa un estado de alerta visual. Un script de Python sin conexión revisa las '
             'costuras reales, la orientación de caras, la suma de Euler y el volumen con signo. '
             'También invierte un triángulo a propósito para comprobar que una malla rota falla. '
             'Los archivos descargables de visualización, impresión y diseño asistido son solo '
             'artefactos geométricos educativos. Nada en esta página está listo para fabricación '
             'ni certificado como imprimible, seguro o apto para uso físico.',
 'deep_es': 'La caracterización topológica de esta celda perforada se apoya en los invariantes '
            'de su superficie frontera. Al atravesar el prisma con un canal pasante, la frontera '
            'pasa de una esfera a una 2-variedad orientable de género g = 1, equivalente a un '
            'toro. La malla base de 16 vértices, 48 aristas y 32 caras triangulares satisface la '
            'relación de Euler–Poincaré: χ = V − E + F = 16 − 48 + 32 = 0 = 2 − 2g, con números '
            'de Betti β₀ = 1, β₁ = 2 y β₂ = 1. El volumen revisado coincide con la sustracción '
            'V = (L_o² − L_i²) H = (80² − 24²) × 60 = 349,440 mm³, con una porosidad de área '
            'abierta φ = L_i² / L_o² = 0.090. Esta página revisa solo la geometría de la malla '
            'sin ejecutar simulaciones acústicas ni validar fabricación.',
 'distill_diagram': {'analogy_title': 'The Pierced Clay Block',
                     'analogy_sub': 'One straight through-hole turns a sphere-like surface into a '
                                    'genus-1 torus.',
                     'force_a_title': 'Acoustic Channel Width L_i',
                     'force_a_sub': 'Updates open-area porosity φ = L_i² / 80² and solid volume in '
                                    'the browser.',
                     'force_b_title': 'Unit Cell Height H_cell',
                     'force_b_sub': 'Scales solid volume V = (80² − L_i²) H_cell linearly in the '
                                    'browser.',
                     'threshold_title': 'Euler–Poincaré Genus Invariant (χ = 0)',
                     'threshold_pass': 'Closed genus-1 mesh χ = 0 (g = 1, β₁ = 2): Educational '
                                       'artifact passes geometry check.',
                     'threshold_fail': 'Flipped triangle breaks half-edge orientation and signed '
                                       'volume in offline verify_x06.'},
 'act1_dropcap_es': 'En su laboratorio en 1860 en Heidelberg, Hermann von Helmholtz estudió esferas de vidrio soplado para analizar el timbre musical. Al acercar el cuello angosto de un bulbo al oído mientras hacía sonar diapasones, observó que el aire atrapado se comporta como un resorte acústico con un tono característico. Treinta y cinco años después en París, Henri Poincaré publicó Analysis Situs y transformó la manera en que las matemáticas clasifican los espacios bajo estiramiento y flexión. Introdujo los números de Betti para contar los bucles independientes y las cavidades cerradas que distinguen una esfera sólida de una dona. La investigación moderna en metamateriales toma ideas de ambas tradiciones, combinando cavidades periódicas con geometría computacional. Esta herramienta se enfoca únicamente en el lado geométrico de ese puente: revisa si un bloque perforado forma una superficie cerrada de un solo túnel antes de abrirlo en programas libres, sin modelar ondas sonoras ni afirmar aptitud para fabricación.',
 'act1_body_es': 'En 2002, Herbert Edelsbrunner, David Letscher y Afra Zomorodian publicaron su marco para la homología persistente (Discrete & Computational Geometry, DOI 10.1007/s00454-002-2885-2), mostrando cómo calcular rasgos topológicos multiescala de forma algebraica mediante matrices de frontera sobre campos binarios. Cuatro años después, Nicholas Fang y sus colaboradores reportaron en Nature Materials (DOI 10.1038/nmat1644) que metamateriales ultrasónicos con cavidades resonantes pueden presentar un módulo volumétrico efectivo negativo. En flujos de geometría digital, revisar la topología de la malla antes de simular o inspeccionar detecta errores silenciosos a tiempo. Si un paso de mallado invierte la orientación de un triángulo en el canal interior o deja una costura abierta, falla la consistencia de semi-aristas, cambia el volumen con signo y deja de cumplirse la comprobación discreta de Euler–Poincaré.',
 'act1_stakes_es': 'Cuando una malla de celda unitaria sin revisar contiene caras con orientación invertida, costuras abiertas o paredes auto-intersectadas, los solucionadores acústicos de elementos finitos pueden no converger o producir reflexiones numéricas espurias. Comprobar la característica de Euler–Poincaré, el cierre de semi-aristas y el volumen con signo en Python estándar sin conexión detecta esos defectos geométricos antes de abrir el archivo en Blender, FreeCAD o un laminador. Esta página no ejecuta simulaciones acústicas, no estima costos de fabricación ni evalúa imprimibilidad o seguridad material. Ofrece un banco geométrico abierto para revisar invariantes de género uno sin software propietario, dejando el diseño físico y las pruebas a flujos de ingeniería calificados.',
 'pullquote_es': 'Cuando un canal orientado hacia adentro perfora un sólido 3D, ocurren dos hechos geométricos a la vez en la malla de triángulos: V − E + F cae de 2 a 0 por el túnel pasante, y el volumen con signo resta el vacío interior.',
 'act2_analogy_es': 'Imagina sostener un cubo sólido de arcilla de modelar. Presiona una varilla de madera en línea recta por el centro y retírala. Acabas de perforar un túnel continuo que convierte una superficie parecida a una esfera en una dona rectangular con un asa permanente que no puede desaparecer sin cortar ni pegar la arcilla. Dónde termina esta imagen: el bloque de esta página tiene un túnel cuadrado uniforme y no un cuello angosto conectado a una cavidad amplia, y comprobar su agujero topológico no modela ondas sonoras, viscosidad del aire ni rigidez de las paredes.',
 'act2_plain_primer_es': 'El banco de trabajo de abajo ofrece dos deslizadores y un botón de anulación. El primer deslizador ajusta el Ancho del Canal Acústico (L_i) de 8 a 56 milímetros y el segundo ajusta la Altura de la Celda Unitaria (H_cell) de 30 a 90 milímetros. Al moverlos, el navegador recalcula solo dos magnitudes geométricas: el volumen sólido V = (80² − L_i²) H_cell y la porosidad de área abierta φ = L_i² / 80². Las tarjetas de Euler–Poincaré y números de Betti muestran texto fijo para la malla base de 16 vértices, y el navegador no modela impedancia acústica ni densidad de masa. Al presionar Anulación de Axioma Contrafáctico, solo cambia el estado de alerta de la tarjeta; la inversión real del triángulo 0 y el rechazo de XML 3MF malformado corren sin conexión en verify_x06_toolchain_x06_topological_metamaterial_cell.py.',
 'act2_intuition_es': 'La identidad topológica de este bloque perforado depende de los invariantes de su superficie frontera. Una esfera cerrada tiene característica de Euler χ = 2 y género g = 0. Perforar un túnel pasante convierte la frontera en una 2-variedad orientable cerrada de género g = 1, equivalente a un toro. En la malla base de 16 vértices, 48 aristas y 32 caras triangulares, la suma de Euler–Poincaré da χ = V − E + F = 16 − 48 + 32 = 0 = 2 − 2g. Los números de Betti de la superficie son β₀ = 1 (una superficie conectada), β₁ = 2 (dos 1-ciclos independientes alrededor del túnel central y a través del toro) y β₂ = 1 (una frontera cerrada). Analíticamente, el volumen sólido cumple V = (L_o² − L_i²) H = (80² − 24²) × 60 = 349,440 mm³, con porosidad de área abierta φ = L_i² / L_o² = 0.090.',
 'act2_deepening_es': 'A nivel algorítmico, el generador y el verificador revisan la topología algebraica y el cierre de volumen con signo sobre la malla frontera discretizada. El generador en Python une el perímetro exterior con el canal interior mediante una triangulación de terraza anular que empareja cada arista dirigida una vez en cada sentido entre caras vecinas (3F = 2E). Las normales de las paredes exteriores apuntan hacia afuera del centroide, mientras que las del canal interior apuntan hacia el eje central para marcar la frontera sólido-vacío. Sumar tetraedros con signo mediante el teorema discreto de la divergencia coincide con la sustracción analítica (L_o² − L_i²) H = 349,440.0 mm³, comprobando el cierre hermético. Los modelos de disipación acústica como Johnson–Champoux–Allard no están implementados aquí; este verificador audita solo la geometría de la malla, no la respuesta física de ondas.',
 'act4_human_ai_es': 'Cuando una persona pide a un asistente de código ajustar dimensiones paramétricas en make_x06.py y regenerar los archivos GLB, 3MF y STEP, el protocolo del archivo SKILL.md acopla la generación con una comprobación determinista sin conexión. Ejecutar verify_x06_toolchain_x06_topological_metamaterial_cell.py calcula la suma de Euler–Poincaré χ = V − E + F, revisa el emparejamiento de semi-aristas (3F = 2E), compara el volumen con signo frente a (L_o² − L_i²) H y rechaza un triángulo invertido implantado y un XML 3MF malformado. Ese flujo detecta la corrupción de malla de manera determinista, mientras deja el modelado acústico, las tolerancias de fabricación y la validación física fuera del alcance de esta herramienta educativa.',
 'act4_deepening_es': 'La malla de género 1 de esta página sirve como puente geométrico concreto entre cuatro folios hermanos sin pretender resolver su física aquí. En análisis de datos topológicos (Folio M.10), la homología persistente sigue el nacimiento y la desaparición de los 1-ciclos (β₁ = 2) que definen una frontera toroidal a través de escalas de filtración. En acústica (Folio E.03), las cavidades periódicas motivan modelos viscotérmicos de resonadores de Helmholtz. En fotónica (Folio P.10), invariantes topológicos de banda como los números enteros de Chern clasifican modos de onda en medios periódicos. En flujo poroso (Folio E.01), la percolación de Darcy–Brinkman depende de si los canales vacíos se conectan a través de la matriz sólida. Cada folio hermano presenta sus propias ecuaciones y límites.',
 'steps_es': [
     'Etapa 1: Construcción del bloque exterior y del anillo del canal perforado — Colocar 8 vértices exteriores (±40, ±40, ±30 mm) y 8 vértices del canal interior (±12, ±12, ±30 mm).',
     'Etapa 2: Costura de la terraza anular y paredes del canal con orientación opuesta — Orientar las paredes exteriores lejos del origen, las paredes del canal interior hacia el eje del canal, y coser las terrazas anulares superior e inferior en un 2-toro cerrado de 32 triángulos.',
     'Etapa 3: Auditoría de Euler–Poincaré y números de Betti — Verificar 3F = 2E (96 = 96), χ = V − E + F = 16 − 48 + 32 = 0, género g = (2 − χ)/2 = 1 y primer número de Betti β₁ = 2g = 2.',
     'Etapa 4: Sustracción de vacío con signo y exportación multiformato — Verificar V_mesh = (80² − 24²) × 60 = 349,440.0 mm³ y φ = 0.0900 en x06_artifact.glb, x06_artifact.3mf y x06_artifact.step, y ejecutar la prueba de rechazo de defectos implantados.',
 ],
 'rules_es': [
     'Invariante de Euler–Poincaré toroidal: Para una 2-variedad orientable cerrada y conectada de género g = 1, los recuentos de vértices, aristas y caras satisfacen χ = V − E + F = 2 − 2g = 0 y 3F = 2E.',
     'Identidad de sustracción de vacío por divergencia: Orientar las paredes del canal interior para que las normales apunten hacia el vacío produce un volumen con signo V = (L_o² − L_i²) H = 349,440.0 mm³.',
     'Prueba de orientación con defecto implantado: Invertir el triángulo 0 rompe la consistencia de orientación de semi-aristas y el volumen con signo, haciendo fallar verify_x06.',
 ],
 'walkthrough_es': [
     'Orbita e inclina la celda unitaria perforada en el visor WebGL2 de abajo; observa el canal interior resaltado en naranja minio cálido frente a la carcasa exterior en azul prusiano.',
     'Cambia a Vista de Sección Transversal o Wireframe para inspeccionar cómo las terrazas anulares superior e inferior cosen el anillo exterior (0..7) con el anillo interior (8..15) sin uniones en T.',
     'Descarga x06_artifact.glb, x06_artifact.3mf y x06_artifact.step y ejecuta verify_x06 localmente para comprobar χ = 0 y V = 349,440.0 mm³.',
 ],
 't0_t1_certified_es': [
     'Generador determinista (skills/toolchain/x06/make_x06.py) que emite artefactos de celda unitaria toroidal de género 1 en formatos .glb, .3mf y .step.',
     'Verificador topológico de la biblioteca estándar (verify_x06_toolchain_x06_topological_metamaterial_cell.py) que prueba χ = V − E + F = 0, género g = 1, β₁ = 2, volumen con signo 349,440.0 mm³ y el rechazo de defectos implantados.',
     'Puente interdisciplinario que conecta Ingeniería (E.03), Física (P.10) y Matemáticas (M.10).',
 ],
 't2_t3_open_horizon_es': [
     'Límite de geometría educativa: Cada archivo en esta página es un artefacto educativo; nada está certificado como estructural, imprimible, seguro o apto para cualquier propósito.',
     'Extensiones futuras de la Edición 2: Extracción por tetraedros marchantes (marching-tetrahedra) de superficies mínimas triplemente periódicas (celda unitaria de Gyroid de Schoen género g = 3) y códigos de barras de filtración de Vietoris–Rips.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'El bloque de arcilla perforado',
     'analogy_sub': 'Un túnel recto convierte una superficie parecida a una esfera en un toro de género 1.',
     'force_a_title': 'Ancho del canal acústico L_i',
     'force_a_sub': 'Actualiza en el navegador la porosidad de área abierta φ = L_i² / 80² y el volumen sólido.',
     'force_b_title': 'Altura de la celda unitaria H_cell',
     'force_b_sub': 'Escala linealmente el volumen sólido V = (80² − L_i²) H_cell en el navegador.',
     'threshold_title': 'Invariante de género de Euler–Poincaré (χ = 0)',
     'threshold_pass': 'Malla cerrada de género 1 χ = 0 (g = 1, β₁ = 2): Artefacto educativo supera el control geométrico.',
     'threshold_fail': 'Un triángulo invertido rompe la orientación de semi-aristas y el volumen en verify_x06.',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA X.06-A · POR QUÉ LAS PRUEBAS DE GÉNERO g = 1 VERIFICAN LO QUE LAS CAJAS CONVEXAS NO PUEDEN',
     'body': 'Un verificador que solo comprobara χ = 2 podría tener codificada la fórmula de la esfera de Euler. Al probar χ = 2 (X.01, X.02, X.04, X.05), χ = 14 (las 7 dovelas de X.03) y χ = 0 (el resonador de género 1 de X.06), nuestro verificador topológico se ejercita a través de tres clases de homología distintas.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA X.06-B · CONECTANDO E.03, P.10 Y M.10',
     'body': 'Esta única celda unitaria descargable conecta tres pilares de Informatico.ai: metamateriales viscotérmicos acústicos (E.03), redes fotónicas/fonónicas periódicas (P.10) y códigos de barras de Betti de homología persistente (M.10).',
 },
}
