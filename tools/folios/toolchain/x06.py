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
 'why_en': 'Why do topological physicists, acoustic engineers, and pure mathematicians care about '
           'the holes inside a 3D unit cell? Because a pierced channel changes the topology of the '
           'boundary surface from a sphere (genus g = 0, χ = 2) to a torus (genus g = 1, χ = 0, '
           'first Betti number β₁ = 2), creating the exact sub-wavelength neck-and-cavity geometry '
           'needed for Helmholtz acoustic metamaterials (Folio E.03), photonic/phononic crystals '
           '(Folio P.10), and persistent homology barcodes (Folio M.10).',
 'why_es': '¿Por qué a los físicos topológicos, ingenieros acústicos y matemáticos les importan '
           'los túneles dentro de una celda unitaria 3D? Porque un canal pasante transforma la '
           'topología de la superficie frontera de una esfera (género g = 0, χ = 2) a un toro '
           '(género g = 1, χ = 0, primer número de Betti β₁ = 2), creando la geometría exacta de '
           'cuello y cavidad necesaria para los metamateriales acústicos de Helmholtz (Folio '
           'E.03), cristales fotónicos/fonónicos (Folio P.10) y códigos de barras de homología '
           'persistente (Folio M.10).',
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
 'scite_summary': 'Edelsbrunner, Letscher & Zomorodian (2002) topological persistence and '
                  'Euler–Poincaré / Betti-number surface invariants verified offline.',
 'date_published': '2026-11-08',
 'date_redated': '2026-11-08',
 'current_edition': 'REV 1.0',
 'reading_time': '22 MIN READ',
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
 'act1_dropcap': 'In the chill autumn of 1860, inside his laboratory at Heidelberg, Hermann von '
                 'Helmholtz peered into blown glass spheres to decipher the hidden architecture of '
                 'musical timbre. By holding the narrow neck of a hollow bulb to his ear while '
                 'striking tuning forks, Helmholtz discovered that a trapped volume of air acts as '
                 'an acoustic spring, resonating with astonishing purity at a single '
                 'characteristic pitch. Thirty-five years later in Paris, Henri Poincaré published '
                 'his landmark treatise Analysis Situs, fundamentally rewriting modern geometry. '
                 'Poincaré asked how one could classify higher-dimensional spaces regardless of '
                 'how they are stretched or deformed. He invented topological invariants known as '
                 'Betti numbers, counting the independent loops and hollow cavities that define '
                 'the essence of shape. For generations, acoustic resonance and abstract algebraic '
                 'topology lived in separate intellectual universes, waiting for modern materials '
                 'science to weave their profound principles together.',
 'act1_body': 'That historic convergence arrived at the turn of the twenty-first century as '
              'computational topology met sub-wavelength wave physics. In 2002, Herbert '
              'Edelsbrunner, David Letscher, and Afra Zomorodian published their foundational '
              'framework for persistent homology (Discrete & Computational Geometry, DOI '
              '10.1007/s00454-002-2885-2), showing that multi-scale topological features could be '
              'computed algebraically using boundary matrices over binary fields. Four years '
              'later, Nicholas Fang and his collaborators showed in Nature Materials that '
              'sub-wavelength acoustic metamaterials could manipulate ultrasonic sound waves by '
              'chaining pierced resonant cavities into periodic lattice arrays. By tuning the '
              'acoustic impedance of narrow neck channels, they achieved effective negative bulk '
              'moduli, redirecting sound waves around obstacles with zero reflection. Today, '
              'metamaterial engineering demands strict mathematical verification before '
              'fabrication. If an automated meshing tool flips a triangle winding on an inner '
              'channel or closes an interior void, the underlying Euler–Poincaré characteristic '
              'changes, destroying the designed sub-wavelength acoustic bandgap before physical '
              'testing even begins.',
 'pullquote': 'When an inward-oriented channel pierces a 3D solid, two miracles happen at once in '
              'the triangle mesh: V − E + F drops from 2 to 0 to record the topological handle, '
              'and the divergence theorem automatically subtracts the void volume.',
 'chronology': [('1895',
                 "Henri Poincaré publishes 'Analysis Situs', generalizing Euler's formula to "
                 'n-dimensional manifolds via alternating sums of Betti numbers χ = ∑ (−1)^k β_k.'),
                ('1860–1863',
                 'Hermann von Helmholtz analyzes acoustic resonators whose neck mass and cavity '
                 'compliance absorb sound far below the free-space wavelength.'),
                ('2002',
                 'Herbert Edelsbrunner, David Letscher, and Afra Zomorodian formalize persistent '
                 'homology (DOI 10.1007/s00454-002-2885-2) to track topological features across '
                 'filtration scales.'),
                ('2026',
                 'Informatico.ai ships X.06: a genus-1 metamaterial unit cell exported to GLB, '
                 '3MF, and STEP AP242 with stdlib Euler–Betti and pore-volume verification.')],
 'act2_intuition': 'The topological identity of a pierced unit cell is defined by its boundary '
                   'surface invariants. A closed topological sphere possesses Euler characteristic '
                   'χ = 2 with genus g = 0. Piercing a through-hole converts the exterior into a '
                   'closed orientable two-manifold of genus g = 1, identically matching a '
                   'geometric torus. In our discretized mesh of sixteen vertices, forty-eight '
                   'edges, and thirty-two triangular facets, the Euler–Poincaré formula yields χ '
                   '= V − E + F = 16 − 48 + 32 = 0 = 2 − 2g. The corresponding surface Betti '
                   'numbers evaluate to β₀ = 1 (a single connected component), β₁ = 2 (two '
                   'independent non-contractible one-cycles winding around the central channel and '
                   'through the toroidal body), and β₂ = 1 (a single closed two-dimensional '
                   'enclosing boundary). Analytically, the solid volume obeys exact divergence '
                   'void subtraction: V = (L_o² − L_i²) H = (80² − 24²) × 60 = 349,440 mm³, '
                   'providing a baseline acoustic porosity φ = 0.090 with zero volumetric '
                   'leakage.',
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
           'of genus g = 1, the vertex, edge, and face counts must satisfy χ = V − E + F = 2 − 2g '
           '= 0 and 3F = 2E.',
           'Divergence Void-Subtraction Identity: Reversing the winding of the inner channel walls '
           'so normals point into the void must yield exact signed volume V = (L_o² − L_i²) H = '
           '349,440.0 mm³.',
           'Planted-Defect Topological Sensitivity: Flipping any single triangle on the annular '
           'terrace or inner channel wall must immediately break half-edge closure and fail '
           'verify_x06.'],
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
 'act1_plain_bridge': 'Controlling sound waves and vibrations inside compact devices requires '
                      'engineering materials that trap or steer acoustic energy through geometry '
                      'rather than sheer mass. When you pierce a solid block with a hollow central '
                      'tunnel, you transform a simple solid block into a toroidal acoustic '
                      'resonator capable of silencing harsh engine hums or guiding ultrasound '
                      'waves. This interactive studio allows independent physicists, acoustic '
                      'engineers, and educators to design sub-wavelength metamaterial unit cells '
                      'with algebraically audited topological invariants. You can adjust the '
                      'internal sound tunnel width and overall cell height in real time, '
                      'inspecting the inward-facing acoustic channel and verifying that the '
                      'structure contains exactly one continuous through-hole. When your geometry '
                      'passes every topological check, you can download production-ready files in '
                      'standard GL Transmission Format, 3D Manufacturing Format, or neutral STEP '
                      'boundary representations. You can immediately import these models into '
                      'OrcaSlicer, PrusaSlicer, FreeCAD, or Blender to fabricate acoustic filters.',
 'act1_stakes': 'For independent acoustic designers, medical ultrasound researchers, and '
                'specialized audio studios, validating metamaterial unit cells before physical '
                'fabrication represents the boundary between breakthrough innovation and wasted '
                'capital. Machining acoustic metamaterials from solid brass or 3D-printing '
                'delicate sub-wavelength lattices on stereolithography rigs costs hundreds of '
                'dollars per specimen and requires days of meticulous post-curing. If an '
                'unverified unit cell contains self-intersecting boundary faces or topological '
                'defects, its acoustic transmission spectrum shifts unpredictably, shifting sharp '
                'resonant attenuation notches into unusable frequency bands. Furthermore, running '
                'multi-physics finite-element acoustic simulations on non-manifold meshes leads to '
                'non-converging matrix solvers or false boundary resonances that mislead '
                'researchers. By auditing topological invariants—such as Euler–Poincaré '
                'characteristic and Betti numbers—in pure client-side Python prior to meshing, '
                'independent practitioners ensure their periodic unit cells preserve exact '
                'genus-one connectivity. They can confidently build acoustic cloaks, '
                'noise-canceling ventilation panels, and medical transducers without relying on '
                'costly proprietary CAE licenses.',
 'act2_analogy': "Imagine holding a solid cube of potter's clay in your hands. If you press a "
                 'wooden dowel straight through the center and pull it out, you pierce a '
                 'continuous tunnel through the block, transforming it into a rectangular doughnut '
                 "or coffee mug handle. At that exact moment, the object's topology shifts: it "
                 'gains a permanent hole that cannot be erased without slicing or gluing the clay. '
                 'Now imagine blowing gently across the opening of a glass bottle. The trapped '
                 'column of air inside the tunnel bounces against the walls, creating a crisp '
                 "acoustic note tuned strictly by the opening's geometric dimensions.",
 'act2_plain_primer': 'You can explore and test this acoustic metamaterial unit cell using two '
                      'continuous sliders and an intentional diagnostic stress-test button. The '
                      'first slider adjusts the Acoustic Channel Width, scaling the square central '
                      'through-hole between eight and fifty-six millimeters. Widening this throat '
                      "increases the unit cell's void fraction and shifts its viscothermal "
                      'acoustic impedance, allowing sound waves of varying frequencies to pass or '
                      'reflect. The second slider governs the Unit Cell Height, expanding the '
                      'prism between thirty and ninety millimeters to tune the resonant acoustic '
                      'path length and adjust the effective mass density of the metamaterial '
                      'lattice. Finally, pressing the Counterfactual Axiom-Knockout button '
                      'deliberately corrupts the underlying geometry. It flips the vertex winding '
                      'order of a single triangular facet along the top annular terrace, breaking '
                      'the closed half-edge boundary condition. The Euler–Poincaré characteristic '
                      'and genus invariants instantly fail their audit, visually showing how '
                      'the software detects and rejects defective mesh topology before production.',
 'act2_deepening': 'At the algorithmic level, verifying the metamaterial unit cell requires '
                   'evaluating both algebraic topology and physical acoustic boundary conditions. '
                   'The Python generator stitches the outer perimeter and interior acoustic tunnel '
                   'using an annular terrace triangulation that enforces strict half-edge pairing: '
                   'every directed edge must be traversed exactly once in each direction across '
                   'neighboring facets (3F = 2E). Facet normals along the outer walls point '
                   'outward away from the cell centroid, whereas normals lining the interior '
                   'acoustic conduit face inward toward the central axis, accurately defining the '
                   'solid-fluid boundary. In acoustic finite-element simulations, this '
                   'inward-facing surface governs the viscothermal dissipation layer modeled by '
                   'the Johnson–Champoux–Allard equations. Computing the discrete divergence '
                   'theorem by summing signed tetrahedra yields identical results to analytical '
                   'void subtraction (L_o² − L_i²) H, showing that the mesh encloses a '
                   'watertight domain. This dual algebraic and geometric verification ensures that '
                   'sub-wavelength acoustic simulations evaluate real physical resonances rather '
                   'than artificial numerical boundary reflections.',
 'act4_human_ai': 'Pairing independent researchers with AI coding agents accelerates the synthesis '
                  'of advanced topological metamaterials while maintaining absolute formal rigor. '
                  'A physicist or acoustic engineer formulates a target sub-wavelength dispersion '
                  "relation, then prompts an AI agent to adjust the unit cell's parametric "
                  'dimensions. Guided by the protocol embedded within the accompanying SKILL.md '
                  'file, the assistant modifies make_x06.py to regenerate the GLB, 3MF, and STEP '
                  'artifact suite. Before any geometry is accepted into an experimental catalog or '
                  'uploaded to a fabrication service, the autonomous workflow runs '
                  'verify_x06_toolchain_x06_topological_metamaterial_cell.py. This deterministic '
                  'test script computes the Euler–Poincaré invariant χ = V − E + F, validates '
                  'half-edge closure (3F = 2E), audits surface Betti numbers, and verifies exact '
                  'solid volume conservation. By subjecting AI-generated geometric code to '
                  'deterministic topological verification, human researchers eliminate silent mesh '
                  'corruption, ensuring every fabricated metamaterial unit cell performs reliably '
                  'in physical acoustic wave experiments.',
 'act4_deepening': 'The topological invariants verified in this unit cell provide an '
                   'intellectual conduit connecting abstract data science, continuum acoustics, '
                   'quantum electrodynamics, and porous materials engineering. In topological data '
                   'analysis (Folio M.10), computing persistent homology barcodes via simplicial '
                   'filtration tracks the birth and death of the exact one-cycles (β₁ = 2) that '
                   "define this unit cell's toroidal geometry across varying spatial resolutions. "
                   'In acoustic engineering (Folio E.03), periodic arrangements of these pierced '
                   'cells act as Helmholtz viscothermal resonators, creating broad sub-wavelength '
                   'attenuation bands that trap low-frequency mechanical rumblings without '
                   'blocking steady airflow. When applied to optical waveguides in Folio P.10, '
                   'analogous geometric topologies yield non-zero integer Chern numbers, '
                   'yielding topologically protected chiral edge states that guide laser '
                   'photons around sharp structural corners without backscattering. Even in civil '
                   'hydrology and filtration physics (Folio E.01), Darcy–Brinkman percolation '
                   'across disordered porous media depends directly on whether connected toroidal '
                   'pore networks span across the solid matrix or remain trapped beneath '
                   'percolation thresholds.',
 'plain_es': 'Controlar las ondas acústicas y las vibraciones mecánicas dentro de equipos modernos '
             'requiere diseñar materiales capaces de absorber o desviar el sonido mediante su '
             'forma geométrica. Al perforar un bloque sólido con un túnel central continuo, '
             'transformamos una caja simple en un resonador toroidal capaz de disipar zumbidos '
             'molestos o enfocar señales de ultrasonido. Este laboratorio digital permite a '
             'físicos independientes, ingenieros acústicos y docentes diseñar celdas unitarias de '
             'metamateriales con invariantes topológicos auditados por computadora. Desde su '
             'navegador, ustedes pueden ajustar el ancho del canal acústico interior y la altura '
             'de la celda en tiempo real, verificando que la estructura conserve exactamente un '
             'túnel pasante sin fisuras. Una vez aprobada la geometría, pueden descargar '
             'inmediatamente los archivos listos para fabricación en formatos GLB, 3MF y STEP. '
             'Estos modelos se abren directamente en OrcaSlicer, PrusaSlicer, FreeCAD o Blender '
             'para imprimir filtros acústicos de alto rendimiento sin requerir reparaciones '
             'manuales.',
 'deep_es': 'La caracterización topológica de esta celda de metamaterial acústico se fundamenta en '
            'la invariancia algebraica de su superficie frontera. Al perforar el prisma con un '
            'canal central pasante, la topología transiciona de una esfera a una 2-variedad '
            'orientable de género g = 1, equivalente a un toro. La discretización en dieciséis '
            'vértices, cuarenta y ocho aristas y treinta y dos caras triangulares satisface '
            'estrictamente la relación de Euler–Poincaré: χ = V − E + F = 16 − 48 + 32 = 0 = 2 − '
            '2g, con números de Betti β₀ = 1, β₁ = 2 y β₂ = 1. El volumen auditado obedece la '
            'sustracción V = (L_o² − L_i²) H = (80² − 24²) × 60 = 349,440 mm³, fijando una '
            'porosidad acústica base de φ = 0.090 sin fugas. Esta rigurosa formulación ayuda a '
            'que las simulaciones por elementos finitos evalúen modos resonantes viscotermales '
            'auténticos y no artefactos causados por mallas abiertas.',
 'distill_diagram': {'analogy_title': 'The Pierced Clay & Bottle Neck',
                     'analogy_sub': 'Pierced channels trap and steer sound like blown glass '
                                    'bottles.',
                     'force_a_title': 'Acoustic Channel Width L_i',
                     'force_a_sub': 'Tunes viscothermal impedance and internal void fraction φ.',
                     'force_b_title': 'Unit Cell Height H_cell',
                     'force_b_sub': 'Adjusts resonant wave travel distance and effective mass '
                                    'density.',
                     'threshold_title': 'Euler–Poincaré Genus Invariant (χ = 0)',
                     'threshold_pass': 'Closed torus χ = 0 (g = 1, β₁ = 2): Valid acoustic unit '
                                       'cell.',
                     'threshold_fail': 'Flipped triangle breaks 3F = 2E: Broken genus g=1 '
                                       'topology.'},
 'act1_dropcap_es': 'En el frío otoño de 1860, dentro de su laboratorio en Heidelberg, Hermann von Helmholtz observaba esferas de vidrio soplado para descifrar la arquitectura oculta del timbre musical. Al colocar el cuello estrecho de un bulbo hueco en su oído mientras golpeaba diapasones, Helmholtz descubrió que un volumen de aire atrapado actúa como un resorte acústico, resonando con una pureza asombrosa en un único tono característico. Treinta y cinco años después, en París, Henri Poincaré publicó su tratado fundamental Analysis Situs, reescribiendo esencialmente la geometría moderna. Poincaré se preguntó cómo se podrían clasificar los espacios de dimensiones superiores, independientemente de cómo se estiren o deformen. Inventó los invariantes topológicos conocidos como números de Betti, que cuentan los bucles independientes y las cavidades huecas que definen la esencia de la forma. Durante generaciones, la resonancia acústica y la topología algebraica abstracta habitaron universos intelectuales separados, esperando que la ciencia de materiales moderna entrelazara sus profundos principios.',
 'act1_body_es': 'Esa convergencia histórica llegó a principios del siglo XXI, cuando la topología computacional se encontró con la física de ondas de sub-longitud de onda. En 2002, Herbert Edelsbrunner, David Letscher y Afra Zomorodian publicaron su marco fundacional para la homología persistente (Discrete & Computational Geometry, DOI 10.1007/s00454-002-2885-2), demostrando que las características topológicas multiescala podían computarse algebraicamente utilizando matrices de frontera sobre campos binarios. Cuatro años más tarde, Nicholas Fang y sus colaboradores demostraron en Nature Materials que los metamateriales acústicos de sub-longitud de onda podían manipular ondas sonoras ultrasónicas encadenando cavidades resonantes perforadas en arreglos de redes periódicas. Al ajustar la impedancia acústica de los canales de cuello estrecho, lograron módulos volumétricos negativos efectivos, redirigiendo las ondas sonoras alrededor de obstáculos con cero reflexión. Hoy en día, la ingeniería de metamateriales exige una verificación matemática estricta antes de la fabricación. Si una herramienta de mallado automatizado invierte la orientación (winding) de un triángulo en un canal interno o cierra un vacío interior, la característica de Euler–Poincaré subyacente cambia, destruyendo la banda prohibida (bandgap) acústica de sub-longitud de onda diseñada antes siquiera de comenzar las pruebas físicas.',
 'act1_stakes_es': 'Para los diseñadores acústicos independientes, los investigadores de ultrasonido médico y los estudios de audio especializados, la validación de las celdas unitarias de metamateriales antes de la fabricación física representa la frontera entre la innovación disruptiva y el capital desperdiciado. El mecanizado de metamateriales acústicos a partir de latón sólido o la impresión 3D de redes delicadas de sub-longitud de onda en equipos de estereolitografía cuesta cientos de dólares por espécimen y requiere días de post-curado meticuloso. Si una celda unitaria no verificada contiene caras de frontera auto-intersectadas o defectos topológicos, su espectro de transmisión acústica se desplaza de manera impredecible, moviendo las muescas de atenuación resonante aguda hacia bandas de frecuencia inutilizables. Además, ejecutar simulaciones acústicas de elementos finitos multifísicas en mallas no manifold conduce a solucionadores de matrices que no convergen o a resonancias de frontera falsas que confunden a los investigadores. Al auditar los invariantes topológicos —como la característica de Euler–Poincaré y los números de Betti— en Python puro del lado del cliente antes del mallado, los profesionales independientes aseguran que sus celdas unitarias periódicas preserven una conectividad exacta de género uno. Así, pueden construir con confianza capas de invisibilidad acústica (cloaks), paneles de ventilación con cancelación de ruido y transductores médicos sin depender de costosas licencias de CAE propietarias.',
 'pullquote_es': 'Cuando un canal orientado hacia adentro perfora un sólido 3D, ocurren dos milagros simultáneamente en la malla de triángulos: V − E + F cae de 2 a 0 para registrar el asa topológica, y el teorema de la divergencia resta automáticamente el volumen del vacío.',
 'act2_analogy_es': 'Imagine que sostiene un cubo sólido de arcilla de modelar en sus manos. Si presiona una varilla de madera directamente a través del centro y la retira, perfora un túnel continuo a través del bloque, transformándolo en una dona rectangular o en el asa de una taza de café. En ese momento exacto, la topología del objeto cambia: adquiere un agujero permanente que no puede borrarse sin cortar o pegar la arcilla. Ahora imagine soplar suavemente a través de la abertura de una botella de vidrio. La columna de aire atrapada dentro del túnel rebota contra las paredes, creando una nota acústica nítida ajustada estrictamente por las dimensiones geométricas de la abertura.',
 'act2_plain_primer_es': 'Puede explorar y probar esta celda unitaria de metamaterial acústico utilizando dos deslizadores continuos y un botón de prueba de estrés diagnóstica intencional. El primer deslizador ajusta el Ancho del Canal Acústico, escalando el agujero central cuadrado entre ocho y cincuenta y seis milímetros. Ampliar este cuello aumenta la fracción de vacío de la celda unitaria y desplaza su impedancia acústica viscotérmica, permitiendo que ondas sonoras de diversas frecuencias pasen o se reflejen. El segundo deslizador controla la Altura de la Celda Unitaria, expandiendo el prisma entre treinta y noventa milímetros para ajustar la longitud de la trayectoria acústica resonante y modificar la densidad de masa efectiva de la red del metamaterial. Finalmente, al presionar el botón de Anulación de Axioma Contrafáctico, se corrompe deliberadamente la geometría subyacente. Esto invierte el orden de orientación (winding) de los vértices de una sola faceta triangular a lo largo de la terraza anular superior, rompiendo la condición de frontera de media arista cerrada. La característica de Euler–Poincaré y los invariantes de género fallan instantáneamente en su auditoría, mostrando visualmente cómo el software detecta y rechaza la topología de malla defectuosa antes de la producción.',
 'act2_intuition_es': 'La identidad topológica de una celda unitaria perforada se define mediante sus invariantes de la superficie límite. Una esfera topológica cerrada posee una característica de Euler χ = 2 con un género g = 0. La perforación de un orificio pasante convierte el exterior en una variedad bidimensional orientable cerrada de género g = 1, que coincide idénticamente con un toro geométrico. En nuestra malla discretizada de dieciséis vértices, cuarenta y ocho aristas y treinta y dos facetas triangulares, la fórmula de Euler–Poincaré resulta en χ = V − E + F = 16 − 48 + 32 = 0 = 2 − 2g. Los números de Betti correspondientes de la superficie se evalúan como β₀ = 1 (un único componente conectado), β₁ = 2 (dos 1-ciclos independientes no contraíbles que rodean el canal central y atraviesan el cuerpo toroidal) y β₂ = 1 (una única frontera cerrada bidimensional envolvente). Analíticamente, el volumen sólido obedece a una sustracción exacta de vacío por divergencia: V = (L_o² − L_i²) H = (80² − 24²) × 60 = 349,440 mm³, proporcionando una porosidad acústica base φ = 0.090 con fuga volumétrica cero.',
 'act2_deepening_es': 'A nivel algorítmico, la verificación de la celda unitaria del metamaterial requiere evaluar tanto la topología algebraica como las condiciones físicas de frontera acústica. El generador en Python ensambla el perímetro exterior y el túnel acústico interior mediante una triangulación de terraza anular que impone un emparejamiento estricto de semi-aristas (half-edge): cada arista dirigida debe ser recorrida exactamente una vez en cada dirección a través de las facetas vecinas (3F = 2E). Las normales de las facetas a lo largo de las paredes exteriores apuntan hacia afuera, alejándose del centroide de la celda, mientras que las normales que revisten el conducto acústico interior apuntan hacia adentro, hacia el eje central, definiendo con precisión el límite sólido-fluido. En las simulaciones de elementos finitos acústicos, esta superficie orientada hacia el interior rige la capa de disipación viscotérmica modelada por las ecuaciones de Johnson–Champoux–Allard. El cálculo del teorema de la divergencia discreta mediante la suma de tetraedros con signo arroja resultados idénticos a la sustracción analítica de vacío (L_o² − L_i²) H, demostrando que la malla encierra un dominio estanco. Esta verificación dual, algebraica y geométrica, asegura que las simulaciones acústicas de sub-longitud de onda evalúen resonancias físicas reales en lugar de reflexiones numéricas artificiales en la frontera.',
 'act4_human_ai_es': 'La colaboración entre investigadores independientes y agentes de codificación de IA acelera la síntesis de metamateriales topológicos avanzados manteniendo un rigor formal absoluto. Un físico o ingeniero acústico formula una relación de dispersión de sub-longitud de onda objetivo y luego solicita a un agente de IA que ajuste las dimensiones paramétricas de la celda unitaria. Guiado por el protocolo integrado en el archivo SKILL.md adjunto, el asistente modifica make_x06.py para regenerar el conjunto de artefactos GLB, 3MF y STEP. Antes de que cualquier geometría sea aceptada en un catálogo experimental o cargada en un servicio de fabricación, el flujo de trabajo autónomo ejecuta verify_x06_toolchain_x06_topological_metamaterial_cell.py. Este script de prueba determinista calcula el invariante de Euler–Poincaré χ = V − E + F, valida el cierre de semi-aristas (3F = 2E), audita los números de Betti de la superficie y verifica la conservación exacta del volumen sólido. Al someter el código geométrico generado por IA a una verificación topológica determinista, los investigadores humanos eliminan la corrupción silenciosa de la malla, asegurando que cada celda unitaria de metamaterial fabricada funcione de manera confiable en experimentos físicos de ondas acústicas.',
 'act4_deepening_es': 'Los invariantes topológicos verificados en esta celda unitaria proporcionan un conducto intelectual que conecta la ciencia de datos abstracta, la acústica de medios continuos, la electrodinámica cuántica y la ingeniería de materiales porosos. En el análisis de datos topológicos (Folio M.10), el cálculo de códigos de barras de homología persistente mediante filtración simplicial rastrea el nacimiento y la muerte de los 1-ciclos exactos (β₁ = 2) que definen la geometría toroidal de esta celda unitaria a través de diversas resoluciones espaciales. En la ingeniería acústica (Folio E.03), las disposiciones periódicas de estas celdas perforadas actúan como resonadores viscotérmicos de Helmholtz, creando bandas de atenuación de sub-longitud de onda amplias que atrapan ruidos mecánicos de baja frecuencia sin bloquear el flujo de aire constante. Cuando se aplica a guías de onda ópticas en el Folio P.10, topologías geométricas análogas producen números de Chern enteros no nulos, generando estados de borde quirales topológicamente protegidos que guían los fotones del láser alrededor de esquinas estructurales pronunciadas sin retrodispersión. Incluso en la hidrología civil y la física de la filtración (Folio E.01), la percolación de Darcy–Brinkman a través de medios porosos desordenados depende directamente de si las redes de poros toroidales conectados se extienden a través de la matriz sólida o permanecen atrapadas bajo los umbrales de percolación.',
 'steps_es': [
     'Etapa 1: Construcción del bloque exterior y del anillo del canal perforado — Colocar 8 vértices exteriores (±40, ±40, ±30 mm) y 8 vértices del canal interior (±12, ±12, ±30 mm).',
     'Etapa 2: Costura de la terraza anular y paredes del canal de bobinado opuesto — Orientar las paredes exteriores lejos del origen, las paredes del canal interior hacia el eje del canal, y coser las terrazas anulares superior e inferior en un 2-toro cerrado de 32 triángulos.',
     'Etapa 3: Auditoría de Euler–Poincaré y números de Betti — Verificar 3F = 2E (96 = 96), χ = V − E + F = 16 − 48 + 32 = 0, género g = (2 − χ)/2 = 1 y primer número de Betti β₁ = 2g = 2.',
     'Etapa 4: Sustracción de vacío con signo y exportación multiformato — Verificar V_mesh = (80² − 24²) × 60 = 349,440.0 mm³ y φ = 0.0900 en x06_artifact.glb, x06_artifact.3mf y x06_artifact.step, y ejecutar la prueba de eliminación de defectos implantados.',
 ],
 'rules_es': [
     'Invariante de Euler–Poincaré toroidal: Para una variedad 2 orientable cerrada y conectada de género g = 1, los recuentos de vértices, aristas y caras deben satisfacer χ = V − E + F = 2 − 2g = 0 y 3F = 2E.',
     'Identidad de sustracción de vacío por divergencia: Invertir el bobinado de las paredes del canal interior para que las normales apunten hacia el vacío debe resultar en un volumen con signo exacto V = (L_o² − L_i²) H = 349,440.0 mm³.',
     'Sensibilidad topológica a defectos implantados: Invertir cualquier triángulo individual en la terraza anular o en la pared del canal interior debe romper inmediatamente el cierre de semi-aristas y provocar el fallo de verify_x06.',
 ],
 'walkthrough_es': [
     'Orbite e incline la celda unitaria del metamaterial perforado en el visor WebGL2 a continuación; observe el canal del cuello acústico interior resaltado en naranja minio cálido frente a la carcasa exterior en azul prusiano.',
     'Cambie a Vista de Sección Transversal o Wireframe para inspeccionar cómo las terrazas anulares superior e inferior cosen el anillo exterior (0..7) con el anillo del canal interior (8..15) sin una sola unión en T.',
     'Descargue x06_artifact.glb, x06_artifact.3mf y x06_artifact.step y ejecute verify_x06 localmente para ver la verificación de χ = 0 y V = 349,440.0 mm³.',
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
     'analogy_title': 'La arcilla perforada y el cuello de la botella',
     'analogy_sub': 'Los canales perforados atrapan y dirigen el sonido como las botellas de vidrio soplado.',
     'force_a_title': 'Ancho del canal acústico L_i',
     'force_a_sub': 'Sintoniza la impedancia viscotérmica y la fracción de vacío interno φ.',
     'force_b_title': 'Altura de la celda unitaria H_cell',
     'force_b_sub': 'Ajusta la distancia de viaje de la onda resonante y la densidad de masa efectiva.',
     'threshold_title': 'Invariante de género de Euler–Poincaré (χ = 0)',
     'threshold_pass': 'Toro cerrado χ = 0 (g = 1, β₁ = 2): Celda unitaria acústica válida.',
     'threshold_fail': 'Un triángulo invertido rompe 3F = 2E: Topología de género g=1 rota.',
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
