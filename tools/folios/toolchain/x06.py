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
 'subtitle': 'Generate pierced toroidal unit-cell meshes in neutral 3D formats and check Euler '
             'genus, boundary-matrix Betti numbers, orientability, and void volume in standard '
             'Python.',
 'subtitle_es': 'Genera mallas toroidales perforadas en formatos 3D abiertos y comprueba el género '
                'de Euler, los números de Betti, la orientabilidad y el volumen en Python '
                'estándar.',
 'why_en': 'Why does a single through-hole matter in a 3D unit-cell mesh? Piercing a closed '
           'surface turns a sphere into a single-handle torus, linking persistent homology '
           '(Folio M.10) with cavity and lattice geometry (Folios E.03 and P.10).',
 'why_es': '¿Por qué importa un túnel pasante en la malla 3D de una celda unitaria? Perforar una '
           'superficie cerrada convierte una esfera en un toro de un asa, vinculando la homología '
           'persistente (Folio M.10) con cavidades y redes periódicas (Folios E.03 y P.10).',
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
 'small_studio_kit_en': 'Physics & Math Mesh Kit (Python 3 stdlib + Blender + FreeCAD): Generate '
                        'the genus-1 pierced cell (x06_artifact.glb, .3mf, .step), inspect inward '
                        'channel normals vs. outward walls in WebGL2, and run verify_x06.',
 'small_studio_kit_es': 'Kit de Malla Física y Matemática (Python 3 stdlib + Blender + FreeCAD): '
                        'Genera la celda perforada de género 1 (x06_artifact.glb, .3mf, .step), '
                        'revisa las normales interiores frente a las exteriores en WebGL2 y '
                        'ejecuta verify_x06.',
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
 'act1_dropcap': 'In Heidelberg during the 1860s, Hermann von Helmholtz studied hollow glass and '
                 'brass spheres to isolate individual harmonic overtones inside musical sounds. '
                 'Each hollow vessel responded to a characteristic pitch governed by its enclosed '
                 'air volume and opening geometry. Enrico Betti later introduced connectivity '
                 'counts for higher-dimensional spaces, and in 1895 Henri Poincaré published '
                 'Analysis Situs in Paris, naming those invariants Betti numbers to classify '
                 'closed surfaces under continuous bending and stretching. Together they '
                 'distinguish a closed sphere surface from a doughnut-shaped torus pierced by one '
                 'continuous tunnel. Modern periodic-media research draws from both traditions by '
                 'pairing perforated unit cells with computational topology. This toolbox page '
                 'focuses on the discrete mesh geometry of that bridge. It checks whether a '
                 'pierced block forms an orientable single-hole surface before you open it in '
                 'free desktop tools, without running acoustic simulations or claiming fitness '
                 'for physical fabrication.',
 'act1_body': 'In 2002, Herbert Edelsbrunner, David Letscher, and Afra Zomorodian published their '
              'framework for persistent homology (DOI 10.1007/s00454-002-2885-2). Their method '
              'computes topological features across filtration scales from boundary matrices over '
              'binary fields. Four years later, Nicholas Fang and colleagues reported ultrasonic '
              'metamaterials built from sub-wavelength cavities that exhibited an effective '
              'negative bulk modulus (DOI 10.1038/nmat1644). Before a unit-cell mesh enters '
              'downstream simulation or visual inspection, checking its discrete topology catches '
              'silent mesh defects early. If a meshing step flips an inner channel triangle, '
              'pinches two non-adjacent vertices together, or glues a twisted seam, half-edge '
              'orientation, vertex-link closure, or signed void volume fails.',
 'pullquote': 'When an inward-oriented channel pierces a 3D solid, two geometric facts hold at '
              'once in the triangle mesh: V − E + F drops from 2 to 0 for the through-hole, and '
              'signed-tetrahedron volume subtracts the inner void.',
 'chronology': [('1860–1863',
                 'Hermann von Helmholtz uses hollow acoustic resonators in Heidelberg to isolate '
                 'individual harmonic overtones.'),
                ('1895',
                 "Henri Poincaré's 'Analysis Situs' names Enrico Betti's connectivity counts and "
                 "links them to Euler's formula χ = ∑ (−1)^k β_k."),
                ('2002',
                 'Herbert Edelsbrunner, David Letscher, and Afra Zomorodian formalize persistent '
                 'homology over binary boundary matrices (DOI 10.1007/s00454-002-2885-2).'),
                ('2026',
                 'Informatico.ai ships X.06: an educational genus-1 mesh in GLB, 3MF, and STEP '
                 'with offline stdlib Betti-number, orientability, and volume checks.')],
 'act2_intuition': 'The topological class of this pierced block rests on its closed boundary '
                   'surface. A triangulated sphere surface has Euler characteristic χ = 2 and '
                   'genus g = 0. Piercing one straight tunnel turns that boundary into a '
                   'connected, closed, orientable two-manifold of genus g = 1, homeomorphic to a '
                   'torus. On the 16-vertex, 48-edge, 32-triangle baseline mesh, the Euler sum '
                   'gives χ = V − E + F = 16 − 48 + 32 = 0 = 2 − 2g. Bitwise row reduction over '
                   'F₂ on boundary matrices ∂₁ (16 × 48) and ∂₂ (48 × 32) yields rank(∂₁) = 15 '
                   'and rank(∂₂) = 31, giving Betti numbers β₀ = 1, β₁ = 2, and β₂ = 1. Integer '
                   '2-cycle closure ∂₂^ℤ([M]) = 0 rules out a non-orientable Klein bottle that '
                   'could share the same F₂ counts, while single-umbrella vertex links rule out '
                   'pinched spheres. Signed volume matches analytical void subtraction V = '
                   '(L_o² − L_i²) H = (80² − 24²) × 60 = 349,440 mm³ with open-area porosity '
                   'φ = L_i² / L_o² = 0.090.',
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
 'steps': ['Stage 1: Coaxial Outer & Inner Rings — Place 8 outer vertices (±40, ±40, ±30 mm) and '
           '8 inner channel vertices (±12, ±12, ±30 mm).',
           'Stage 2: Annular Terraces & Opposite Wall Winding — Point outer normals outward, inner '
           'channel normals into the tunnel, and stitch top and bottom annular terraces.',
           'Stage 3: Manifold, Betti & Orientability Audit — Check single-umbrella vertex links, '
           'rank_F2(∂₁) = 15, rank_F2(∂₂) = 31, β = (1, 2, 1), and integer 2-cycle closure.',
           'Stage 4: Void Subtraction & Cross-Format Parity — Check V = 349,440.0 mm³ and φ = '
           '0.0900 across GLB, 3MF, and STEP, and reject planted defects.'],
 'rules': ['Single-Shell Orientable Torus Invariant: Single-umbrella vertex links, integer 2-cycle '
           'closure ∂₂^ℤ([M]) = 0, and F₂ ranks (15, 31) fix g = 1 and β = (1, 2, 1).',
           'Divergence Void-Subtraction Identity: Inward channel normals and outward outer-wall '
           'normals yield signed volume V = (L_o² − L_i²) H = 349,440.0 mm³ across GLB, 3MF, and STEP.',
           'Planted-Defect & Negative Controls: verify_x06 rejects a flipped triangle, a '
           '(16, 48, 32) Klein bottle, a pinched sphere, and malformed 3MF XML.'],
 'sidenote_1': {'kicker': 'SIDENOTE X.06-A · WHY χ = 0 BY ITSELF DOES NOT IDENTIFY A TORUS',
                'body': 'A non-orientable (16, 48, 32) Klein bottle and a two-pinched sphere '
                        'could both pass a naive χ = 0 or F₂ Betti (1, 2, 1) check. Pairing '
                        'single-umbrella vertex links with integer 2-cycle closure isolates an '
                        'orientable genus-1 torus.'},
 'sidenote_2': {'kicker': 'SIDENOTE X.06-B · BRIDGING E.03, P.10 & M.10',
                'body': 'This pierced unit-cell mesh links three Informatico.ai tracks: '
                        'viscothermal resonator acoustics (E.03), periodic photonic lattices '
                        '(P.10), and persistent-homology Betti barcodes (M.10).'},
 'walkthrough': ['Orbit the pierced unit cell in the WebGL2 viewer below; the inner square channel '
                 'appears in warm minium orange inside the Prussian-blue outer walls.',
                 'Toggle Cross-Section or Wireframe to inspect how the annular terraces stitch '
                 'outer vertices (0..7) to inner channel vertices (8..15) without T-junctions.',
                 'Download x06_artifact.glb, x06_artifact.3mf, and x06_artifact.step, then run '
                 'verify_x06 locally to check β = (1, 2, 1) and V = 349,440.0 mm³.'],
 't0_t1_certified': ['Deterministic generator (skills/toolchain/x06/make_x06.py) emitting genus-1 '
                     'toroidal unit-cell artifacts in .glb, .3mf, and .step formats.',
                     'Stdlib verifier (verify_x06_toolchain_x06_topological_metamaterial_cell.py) '
                     'checking single-umbrella links, F₂ Betti numbers (1, 2, 1), Z-orientability, '
                     'wall normals, and GLB/3MF/STEP volume 349,440.0 mm³.',
                     'Cross-pillar geometric link connecting Engineering (E.03), Physics (P.10), '
                     'and Mathematics (M.10).'],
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
             'Zomorodian, A., & Carlsson, G. (2004). Computing persistent homology. Discrete & '
             'Computational Geometry, 33(2), 249–274. DOI 10.1007/s00454-004-1146-y',
             'Crane, K. (2018). Discrete Differential Geometry: An Applied Introduction. Carnegie '
             'Mellon University.'],
 'act1_plain_bridge': 'In plain words: piercing a solid block with one straight tunnel turns its '
                      'surface from a sphere into a torus for resonator cells. That single '
                      'opening changes the seam and orientation checks a triangle mesh must pass '
                      'before any simulation begins. If one inner wall triangle flips backward, '
                      'downstream software may misread solid material and empty air. On this page '
                      'you can rotate that pierced mesh in three dimensions and see how channel '
                      'width changes remaining volume. An offline Python script checks vertex '
                      'links, loop counts, surface orientability, wall normals, and signed volume '
                      'across the three downloadable files. It also tests broken and twisted '
                      'control meshes on purpose to see that invalid geometry fails. The '
                      'downloadable viewing, printing, and computer-aided design files here are '
                      'educational geometry artifacts, not acoustic estimates. Nothing on this '
                      'page is printable, load-bearing, or fit for physical construction.',
 'act1_stakes': 'When an unchecked unit-cell mesh carries inverted face orientations, pinched '
                'vertices, or open seams, downstream finite-element acoustic simulations may fail '
                'to converge or may produce spurious boundary reflections. Checking vertex-link '
                'closure, boundary-matrix Betti numbers, integer orientability, and signed void '
                'volume in standard-library Python catches those mesh defects offline before '
                'anyone opens the geometry in Blender, FreeCAD, or a slicer. This page is an '
                'explanation, not a design method. It does not run acoustic simulations, estimate '
                'fabrication costs, or evaluate printability, structural capacity, or material '
                'safety under physical loads.',
 'act2_analogy': "Picture holding a solid cube of potter's clay. Push a square wooden dowel "
                 'straight through the center and pull it clear. That one continuous tunnel turns '
                 'a sphere-like boundary into a rectangular doughnut with a permanent handle that '
                 'cannot vanish without cutting or sealing the clay. Where this picture stops: '
                 'the mesh on this page has a uniform square channel rather than a narrow neck '
                 'opening into a wider bottle cavity, and checking its topological hole does not '
                 'simulate sound waves, air viscosity, or wall stiffness.',
 'act2_plain_primer': 'The workbench below provides two sliders, three custom export buttons, and '
                      'a knockout toggle. Acoustic Channel Width adjusts the inner square tunnel '
                      'from 8 to 56 millimeters inside the fixed 80-millimeter outer block, while '
                      'Unit Cell Height scales cell thickness from 30 to 90 millimeters. Moving '
                      'either slider updates the live 3D inner-channel mesh, custom browser '
                      'downloads, solid volume, and open-area porosity, without estimating '
                      'acoustic impedance. The Betti card displays fixed baseline text. Pressing '
                      'Counterfactual Axiom-Knockout switches the Euler and verdict cards to '
                      'defect alerts while browser exports still follow the current sliders; the '
                      'actual triangle-flip, Klein-bottle, pinched-sphere, and 3MF checks run '
                      'offline in verify_x06.',
 'act2_deepening': 'At the algorithmic level, the offline verifier pairs combinatorial manifold '
                   'checks with linear algebra over binary and integer coefficients. First, it '
                   'checks paired half-edges, dual face-edge connectivity, and a single umbrella '
                   'cycle around each vertex, ruling out pinched non-manifold shells that could '
                   'otherwise mimic torus counts. Next, bitwise row reduction on ∂₁ and ∂₂ over '
                   'F₂ checks ∂₁ ∘ ∂₂ = 0 and computes Betti numbers (1, 2, 1), alongside two '
                   'explicit 1-cycles that span H₁. Summing signed edge incidences verifies '
                   'integer 2-cycle closure ∂₂^ℤ([M]) = 0 to exclude non-orientable Klein-bottle '
                   'gluings. Finally, facet normals and signed tetrahedra match analytical void '
                   'subtraction (80² − 24²) × 60 = 349,440.0 mm³ across GLB, 3MF, and STEP, while '
                   'viscothermal acoustic simulations such as Johnson–Champoux–Allard remain '
                   'outside this geometry checker.',
 'act4_human_ai': 'When a researcher asks a coding assistant to modify parametric dimensions in '
                  'make_x06.py and rebuild the GLB, 3MF, and STEP files, the companion SKILL.md '
                  'workflow pairs generation with an offline deterministic check. Running '
                  'verify_x06_toolchain_x06_topological_metamaterial_cell.py checks single-shell '
                  'vertex links, F₂ Betti ranks, integer orientability, inward and outward wall '
                  'normals, and cross-format volume parity at 349,440.0 mm³. It also checks that '
                  'a flipped triangle, a Klein bottle, a pinched sphere, and malformed 3MF XML '
                  'each fail closed. That workflow catches mesh corruption deterministically while '
                  'leaving acoustic simulation, cost estimates, and physical testing to dedicated '
                  'engineering workflows.',
 'act4_deepening': 'The genus-1 mesh on this page serves as a concrete geometric link across four '
                   'companion folios without claiming to solve their physics here. In topological '
                   'data analysis (Folio M.10), persistent homology tracks the birth and death of '
                   'the two one-cycles (β₁ = 2) that characterize a toroidal surface across '
                   'filtration scales. In acoustics (Folio E.03), periodic cavities motivate '
                   'viscothermal Helmholtz resonator simulations. In photonics (Folio P.10), '
                   'integer Chern invariants classify wave bands in periodic media. In porous-flow '
                   'studies (Folio E.01), Darcy–Brinkman percolation depends on whether void '
                   'channels connect across a solid matrix, under each companion folio’s stated '
                   'assumptions.',
 'plain_es': 'En palabras sencillas: perforar un bloque macizo con un túnel recto convierte su '
             'superficie de una esfera en un toro para celdas de resonador. Ese orificio '
             'cambia las reglas de cierre y orientación que debe cumplir la malla triangular '
             'antes de simular. Si un triángulo interior queda invertido, un programa numérico '
             'confunde el material sólido con el aire vacío. En esta página puedes girar esa '
             'celda en tres dimensiones y probar cómo el ancho del canal cambia el volumen '
             'restante. Un verificador en Python sin conexión comprueba los abanicos de vértices, '
             'los números de Betti, la orientabilidad entera, las normales y el volumen en los '
             'tres formatos descargables. También somete mallas rotas y torcidas de control para '
             'comprobar que fallan. Todo archivo aquí es un artefacto geométrico educativo, no '
             'un cálculo acústico ni una pieza apta para fabricar o soportar carga.',
 'deep_es': 'La clase topológica de este bloque perforado depende de su superficie frontera '
            'cerrada. Al abrir un canal pasante, la frontera pasa de una esfera (χ = 2, g = 0) a '
            'una 2-variedad conexa, cerrada y orientable de género g = 1, homeomorfa a un toro. '
            'En la malla base de 16 vértices, 48 aristas y 32 triángulos se cumple χ = V − E + F '
            '= 0 = 2 − 2g. La reducción por filas sobre F₂ en ∂₁ y ∂₂ arroja rangos 15 y 31 con '
            'números de Betti β₀ = 1, β₁ = 2 y β₂ = 1, mientras el 2-ciclo fundamental entero '
            '∂₂^ℤ([M]) = 0 descarta una botella de Klein y los abanicos simples descartan esferas '
            'pellizcadas. El volumen con signo iguala (80² − 24²) × 60 = 349,440 mm³ con '
            'porosidad φ = 0.090 en GLB, 3MF y STEP, sin simular propagación acústica.',
 'distill_diagram': {'analogy_title': 'The Pierced Clay Block',
                     'analogy_sub': 'One straight square tunnel turns a sphere-like surface into a '
                                    'genus-1 torus.',
                     'force_a_title': 'Acoustic Channel Width L_i',
                     'force_a_sub': 'Resizes the inner 3D tunnel (±L_i/2), custom exports, '
                                    'porosity φ = L_i² / 80², and volume.',
                     'force_b_title': 'Unit Cell Height H_cell',
                     'force_b_sub': 'Scales cell height (±H_cell/2), custom exports, and volume '
                                    'V = (80² − L_i²) H_cell.',
                     'threshold_title': 'Orientable Genus-1 Torus Invariant (χ = 0, β₁ = 2)',
                     'threshold_pass': 'Single-shell orientable mesh with χ = 0 and β = (1, 2, 1) '
                                       'passes offline geometry checks.',
                     'threshold_fail': 'Flipped triangle, Klein bottle, or pinched sphere fails '
                                       'closed in offline verify_x06.'},
 'act1_dropcap_es': 'En Heidelberg durante la década de 1860, Hermann von Helmholtz estudió '
                    'esferas huecas de vidrio y latón para aislar armónicos individuales dentro '
                    'de sonidos musicales complejos. Cada recipiente hueco respondía a un tono '
                    'fijado por su volumen de aire y su abertura. Enrico Betti introdujo después '
                    'medidas de conectividad para espacios de dimensión superior, y en 1895 Henri '
                    'Poincaré publicó Analysis Situs en París, llamando números de Betti a esos '
                    'invariantes para clasificar superficies cerradas bajo deformación continua. '
                    'Así se distingue la superficie cerrada de una esfera frente a un toro con '
                    'forma de dona atravesado por un túnel. Esta herramienta aborda solo el lado '
                    'geométrico discreto de ese puente. Revisa si un bloque perforado forma una '
                    'superficie orientable de un solo túnel antes de abrirlo en software libre, '
                    'sin simular ondas sonoras ni afirmar aptitud física.',
 'act1_body_es': 'En 2002, Herbert Edelsbrunner, David Letscher y Afra Zomorodian formalizaron la '
                 'homología persistente (DOI 10.1007/s00454-002-2885-2). Su método calcula rasgos '
                 'topológicos multiescala mediante matrices de frontera sobre campos binarios. '
                 'Cuatro años después, Nicholas Fang y sus colaboradores reportaron '
                 'metamateriales ultrasónicos con cavidades sub-longitud de onda y módulo '
                 'efectivo negativo (DOI 10.1038/nmat1644). Revisar la topología discreta antes '
                 'de simular o visualizar una malla detecta defectos silenciosos a tiempo. Si un '
                 'paso de mallado invierte un triángulo interior, pellizca dos vértices o cose '
                 'una unión torcida, fallan las semi-aristas, los abanicos de vértices o el '
                 'volumen con signo.',
 'act1_stakes_es': 'Cuando una malla sin revisar contiene caras invertidas, vértices pellizcados '
                   'o costuras abiertas, las simulaciones acústicas de elementos finitos '
                   'pueden no converger o generar reflexiones espurias. Comprobar los abanicos de '
                   'vértices, los números de Betti sobre matrices de frontera, la orientabilidad '
                   'entera y el volumen con signo en Python estándar detecta esos defectos antes '
                   'de abrir el archivo en Blender, FreeCAD o un laminador. Esta página es una '
                   'explicación, no un método de diseño. No ejecuta simulaciones acústicas, no '
                   'estima costos ni evalúa imprimibilidad o seguridad.',
 'pullquote_es': 'Cuando un canal orientado hacia adentro perfora un sólido 3D, ocurren dos hechos '
                 'geométricos a la vez en la malla de triángulos: V − E + F cae de 2 a 0 por el '
                 'túnel pasante, y el volumen con signo resta el vacío interior.',
 'act2_analogy_es': 'Toma un cubo macizo de barro de alfarero. Empuja una varilla cuadrada de '
                    'madera en línea recta por el centro y retírala por completo. Ese túnel '
                    'continuo transforma una frontera parecida a una esfera en una dona '
                    'rectangular con un asa permanente que no desaparece sin cortar ni sellar el '
                    'barro. Dónde termina esta imagen: la malla de esta página tiene un canal '
                    'cuadrado uniforme y no un cuello angosto conectado a una cámara amplia, y '
                    'comprobar su topología no simula ondas sonoras ni rigidez.',
 'act2_plain_primer_es': 'El banco de abajo ofrece dos deslizadores, tres botones de exportación '
                         'y un botón de anulación. El primer deslizador ajusta el ancho del canal '
                         'interior (L_i) de 8 a 56 milímetros dentro del bloque fijo de 80 '
                         'milímetros, y el segundo escala la altura (H_cell) de 30 a 90 '
                         'milímetros. Al moverlos cambian el canal 3D en vivo, las descargas '
                         'personalizadas del navegador, el volumen sólido y la porosidad. La '
                         'tarjeta de Betti muestra texto fijo. Al pulsar Anulación de Axioma '
                         'Contrafáctico, las tarjetas de Euler y veredicto pasan a alerta visual '
                         'mientras las exportaciones siguen los deslizadores; las pruebas reales '
                         'corren sin conexión en verify_x06.',
 'act2_intuition_es': 'La identidad topológica de este bloque perforado depende de su superficie '
                      'frontera cerrada. Una esfera triangulada tiene característica de Euler '
                      'χ = 2 y género g = 0. Perforar un túnel pasante convierte la frontera en '
                      'una 2-variedad conexa, cerrada y orientable de género g = 1, homeomorfa a '
                      'un toro. En la malla base de 16 vértices, 48 aristas y 32 triángulos se '
                      'tiene χ = V − E + F = 16 − 48 + 32 = 0 = 2 − 2g. La reducción por filas '
                      'sobre F₂ en ∂₁ (16 × 48) y ∂₂ (48 × 32) da rangos 15 y 31, por lo que '
                      'β₀ = 1, β₁ = 2 y β₂ = 1. El cierre entero ∂₂^ℤ([M]) = 0 descarta una '
                      'botella de Klein y los abanicos simples descartan pellizcos. El volumen '
                      'cumple V = (80² − 24²) × 60 = 349,440 mm³ con porosidad φ = 0.090.',
 'act2_deepening_es': 'A nivel discreto, el verificador sin conexión combina topología '
                      'combinatoria con álgebra lineal sobre coeficientes binarios y enteros. '
                      'Primero comprueba semi-aristas emparejadas, conectividad dual y un único '
                      'abanico cíclico en cada vértice para descartar esferas pellizcadas. Luego '
                      'verifica ∂₁ ∘ ∂₂ = 0 sobre F₂, los números de Betti (1, 2, 1) y dos '
                      '1-ciclos independientes que generan H₁. Después suma incidencias con signo '
                      'para comprobar ∂₂^ℤ([M]) = 0 y excluir botellas de Klein no orientables. '
                      'Por último, revisa normales interiores y exteriores y el volumen '
                      '349,440.0 mm³ en GLB, 3MF y STEP, sin simular disipación acústica.',
 'act4_human_ai_es': 'Cuando alguien pide a un asistente de código cambiar dimensiones en '
                     'make_x06.py y regenerar los archivos GLB, 3MF y STEP, el flujo de SKILL.md '
                     'exige pasar el verificador sin conexión antes de aceptar el resultado. '
                     'Ejecutar verify_x06_toolchain_x06_topological_metamaterial_cell.py revisa '
                     'abanicos de vértices, rangos de Betti sobre F₂, orientabilidad entera, '
                     'normales de pared y paridad de volumen en 349,440.0 mm³. También comprueba '
                     'el rechazo de un triángulo invertido, una botella de Klein, una esfera '
                     'pellizcada y un XML 3MF malformado, dejando la simulación acústica a '
                     'herramientas especializadas.',
 'act4_deepening_es': 'La malla de género 1 de esta página sirve como puente geométrico entre '
                      'cuatro folios hermanos sin resolver su física aquí. En análisis '
                      'topológico de datos (Folio M.10), la homología persistente sigue el '
                      'nacimiento y la muerte de los dos 1-ciclos (β₁ = 2) de un toro. En '
                      'acústica (Folio E.03), las cavidades perforadas motivan simulaciones '
                      'viscotérmicas de Helmholtz. En fotónica (Folio P.10), los números enteros '
                      'de Chern clasifican bandas en redes periódicas. En medios porosos (Folio '
                      'E.01), el flujo de Darcy–Brinkman depende de canales conectados.',
 'steps_es': [
     'Etapa 1: Anillos exterior e interior coaxiales — Colocar 8 vértices exteriores (±40, ±40, ±30 mm) y 8 vértices interiores (±12, ±12, ±30 mm).',
     'Etapa 2: Terrazas anulares y orientación opuesta — Apuntar las normales exteriores hacia afuera, las del canal hacia el túnel y coser las terrazas anulares.',
     'Etapa 3: Auditoría de variedad, Betti y orientabilidad — Comprobar abanicos simples, rank_F2(∂₁) = 15, rank_F2(∂₂) = 31, β = (1, 2, 1) y cierre entero ∂₂^ℤ([M]) = 0.',
     'Etapa 4: Sustracción de vacío y paridad multiformato — Comprobar V = 349,440.0 mm³ y φ = 0.0900 en GLB, 3MF y STEP, y rechazar defectos implantados.',
 ],
 'rules_es': [
     'Invariante de toro orientable de una sola hoja: Los abanicos simples, el cierre entero ∂₂^ℤ([M]) = 0 y los rangos sobre F₂ (15, 31) fijan g = 1 y β = (1, 2, 1).',
     'Identidad de sustracción de vacío por divergencia: Las normales interiores hacia el canal y exteriores hacia afuera dan V = (L_o² − L_i²) H = 349,440.0 mm³ en GLB, 3MF y STEP.',
     'Controles negativos y defecto implantado: verify_x06 rechaza un triángulo invertido, una botella de Klein (16, 48, 32), una esfera pellizcada y XML 3MF malformado.',
 ],
 'walkthrough_es': [
     'Orbita la celda perforada en el visor WebGL2 de abajo; el canal cuadrado interior aparece en naranja minio frente a las paredes exteriores en azul prusiano.',
     'Cambia a Sección Transversal o Wireframe para revisar cómo las terrazas anulares unen los vértices exteriores (0..7) con los interiores (8..15) sin uniones en T.',
     'Descarga x06_artifact.glb, x06_artifact.3mf y x06_artifact.step, y ejecuta verify_x06 localmente para comprobar β = (1, 2, 1) y V = 349,440.0 mm³.',
 ],
 't0_t1_certified_es': [
     'Generador determinista (skills/toolchain/x06/make_x06.py) que emite artefactos de celda unitaria toroidal de género 1 en formatos .glb, .3mf y .step.',
     'Verificador estándar (verify_x06_toolchain_x06_topological_metamaterial_cell.py) que comprueba abanicos de vértices, números de Betti (1, 2, 1), orientabilidad entera, normales y volumen 349,440.0 mm³ en GLB, 3MF y STEP.',
     'Vínculo geométrico interdisciplinario entre Ingeniería (E.03), Física (P.10) y Matemáticas (M.10).',
 ],
 't2_t3_open_horizon_es': [
     'Límite de geometría educativa: Cada archivo en esta página es un artefacto educativo; nada está certificado como estructural, imprimible, seguro o apto para cualquier propósito.',
     'Extensiones futuras de la Edición 2: Extracción por tetraedros marchantes (marching-tetrahedra) de superficies mínimas triplemente periódicas (celda unitaria de Gyroid de Schoen género g = 3) y códigos de barras de filtración de Vietoris–Rips.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'El bloque de barro perforado',
     'analogy_sub': 'Un túnel cuadrado recto convierte una frontera esférica en un toro de género 1.',
     'force_a_title': 'Ancho del canal acústico L_i',
     'force_a_sub': 'Ajusta el túnel 3D interior (±L_i/2), las exportaciones, φ = L_i² / 80² y el volumen.',
     'force_b_title': 'Altura de la celda unitaria H_cell',
     'force_b_sub': 'Escala la altura (±H_cell/2), las exportaciones y el volumen V = (80² − L_i²) H_cell.',
     'threshold_title': 'Invariante de toro orientable de género 1 (χ = 0, β₁ = 2)',
     'threshold_pass': 'Malla orientable de una hoja con χ = 0 y β = (1, 2, 1) supera el control geométrico.',
     'threshold_fail': 'Un triángulo invertido, botella de Klein o esfera pellizcada falla en verify_x06.',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA X.06-A · POR QUÉ χ = 0 POR SÍ MISMO NO IDENTIFICA UN TORO',
     'body': 'Una botella de Klein no orientable (16, 48, 32) y una esfera con dos pellizcos cumplen χ = 0 y Betti (1, 2, 1) sobre F₂. Combinar abanicos simples con cierre entero ∂₂^ℤ([M]) = 0 aísla un toro orientable de género 1.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA X.06-B · CONECTANDO E.03, P.10 Y M.10',
     'body': 'Esta celda unitaria perforada conecta tres pilares de Informatico.ai: acústica viscotérmica de resonadores (E.03), redes fotónicas periódicas (P.10) y códigos de barras de Betti (M.10).',
 },
}
