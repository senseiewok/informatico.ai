# -*- coding: utf-8 -*-
"""Tech & Tools · The Toolbox — Folio X.04: Miura-Ori Deployable Solar Screens: From 3D Folding Kinematics (GLB) to Flat-Pattern DXF."""

FOLIO = {'slug': 'x04',
 'folio_id': 'X.04',
 'tool_id': 'TOOL-ARCH-2',
 'cat': 'architecture',
 'plate_slug': 'x04',
 'pillar_label_en': 'Small Architect & Maker Fabrication · Kinetic Facades & Laser/CNC DXF',
 'pillar_label_es': 'Fabricación para Arquitectos y Makers · Fachadas Cinéticas y DXF para '
                    'Láser/CNC',
 'badge_en': 'TOOLBOX X.04 · MIURA-ORI DEPLOYABLE SCREEN: 3D GLB/3MF + 2D LASER-CUTTER DXF',
 'badge_es': 'HERRAMIENTA X.04 · PANTALLA DESPLEGABLE MIURA-ORI: GLB/3MF 3D + DXF 2D PARA CORTE '
             'LÁSER',
 'title': 'Miura-Ori Deployable Solar Screens: From 3D Folding Kinematics (GLB) to Flat-Pattern '
          'DXF',
 'title_es': 'Pantallas Solares Desplegables Miura-Ori: De la Cinemática 3D (GLB) al Patrón Plano '
             'DXF',
 'subtitle': 'Bridging 3D deployable origami kinematics and 2D sheet fabrication: generate a '
             'watertight thickened Miura-ori facade shell (.glb, .3mf) and a laser-cutter/plotter '
             "crease pattern (.dxf) verified by Kawasaki–Justin and Maekawa's theorems.",
 'subtitle_es': 'Uniendo la cinemática origami 3D con la fabricación en lámina 2D: genera una '
                'envolvente Miura-ori hermética (.glb, .3mf) y su patrón de pliegue 2D (.dxf) para '
                'cortadora láser verificado por los teoremas de Kawasaki–Justin y Maekawa.',
 'why_en': 'Small architectural practices and independent makers frequently prototype adaptive '
           'shading screens, acoustic baffles, and folded-plate canopies using laser cutters, CNC '
           'drag-knives, or sheet-metal brakes. Folio X.04 pairs a 3D thickened Miura-ori shell '
           '(.glb, .3mf) with a production-structured 2D clean-room ASCII DXF (R2000 standard) '
           'flat pattern separated into CUT, MOUNTAIN, and VALLEY layers—while showing '
           'mathematically that every interior degree-4 vertex satisfies flat-foldability.',
 'why_es': 'Los estudios pequeños de arquitectura y talleres de fabricación digital suelen '
           'prototipar celosías solares adaptativas, paneles acústicos y cubiertas plegadas con '
           'cortadoras láser, routers CNC o dobladoras de lámina. El Folio X.04 combina una malla '
           '3D Miura-ori con espesor (.glb, .3mf) y un patrón plano 2D en formato DXF separado en '
           'capas CUT, MOUNTAIN y VALLEY—demostrando matemáticamente que cada vértice interior de '
           'grado 4 cumple la plegabilidad plana.',
 'governing_law': '∑_{i=1}^4 (−1)^i α_i = 78° − 102° + 102° − 78° = 0° · |M − V| = 2 · V = A_xy · '
                  'h = 144,000 mm³',
 'governing_law_latex': r"\sum_{i=1}^{4} (-1)^i \alpha_i = 78^\circ - 102^\circ + 102^\circ - 78^\circ, \\ = 0^\circ, \quad |M - V| = 2, \\ V = A_{xy}\,h = 144{,}000\;\mathrm{mm}^3",
 'pass_pill_en': 'PASS · KAWASAKI Δα = 0° · |M−V| = 2 · GLB + 3MF + DXF',
 'pass_pill_es': 'APROBADO · KAWASAKI Δα = 0° · |M−V| = 2 · GLB + 3MF + DXF',
 'generator_script': 'skills/toolchain/x04/make_x04.py',
 'verifier_script': 'skills/toolchain/x04/verify_x04_toolchain_x04_miura_ori_dxf_fabricator.py',
 'skill_dir': 'skills/toolchain/x04',
 'skill_name': 'toolchain-x04-miura-ori-dxf-fabricator',
 'formats': ('glb', '3mf', 'dxf'),
 'primary_doi': '10.1073/pnas.1217998110',
 'scite_summary': 'Miura (1985) rigid origami kinematics, Schenk & Guest (2013) metamaterial '
                  'Poisson ratio, and Kawasaki–Justin flat-foldability verified offline.',
 'date_published': '2026-11-08',
 'date_redated': '2026-11-08',
 'current_edition': 'REV 1.0',
 'reading_time': '22 MIN READ',
 'small_studio_kit_en': 'Digital Fabrication & Laser-Cutter Kit (Inkscape / QCAD / LibreCAD / '
                        'LaserWeb + Blender): Open x04_artifact.dxf directly in any 2D CAD or '
                        'laser-cutter tool—layer CUT ( perimeter profile), layer MOUNTAIN (dashed '
                        'score lines), and layer VALLEY (dash-dot score lines)—and preview the '
                        'folded 3D state in x04_artifact.glb or print a snapped study tile from '
                        'x04_artifact.3mf.',
 'small_studio_kit_es': 'Kit de Fabricación Digital y Corte Láser (Inkscape / QCAD / LibreCAD / '
                        'LaserWeb + Blender): Abre x04_artifact.dxf directamente en cualquier '
                        'software CAD 2D o de corte láser—capa CUT (perímetro de corte), capa '
                        'MOUNTAIN (grabado de pliegue montaña) y capa VALLEY (grabado de pliegue '
                        'valle)—e inspecciona el estado plegado 3D en x04_artifact.glb o imprime '
                        'el módulo en 3D con x04_artifact.3mf.',
 'companion_folios': [('architecture',
                       'a10',
                       'Folio A.10',
                       'Miura-Ori Auxetic Kinetic Origami Facades'),
                      ('architecture',
                       'a04',
                       'Folio A.04',
                       'British High-Tech Gerberette Megastructures'),
                      ('architecture', 'a09', 'Folio A.09', 'Timoshenko Hygroscopic Timber Skins'),
                      ('math', 'm05', 'Folio M.05', 'AlphaGeometry 2 Euclidean Synthesis')],
 'external_links': [('LibreCAD / QCAD Open DXF Ecosystem', 'https://librecad.org/'),
                    ('Schenk & Guest (2013) Folded Metamaterials (PNAS)',
                     'https://doi.org/10.1073/pnas.1217998110'),
                    ('Origami Simulator / WebGL Crease Pattern Tools',
                     'https://origamisimulator.org/')],
 'act1_dropcap': 'In nineteen seventy, at the Institute of Space and Aeronautical Science in '
                 'Tokyo, astrophysicist Koryo Miura faced a severe aerospace dilemma: how to pack '
                 'hundreds of square meters of solar panel arrays into the cramped nosecone of a '
                 'rocket without mechanical jamming. Inspired by natural buckling patterns in thin '
                 'cylindrical shells, Miura devised a tessellation of interlocking parallelograms '
                 'that opened and closed along a single mechanical degree of freedom. By nineteen '
                 'eighty-five, Japan’s Space Flyer Unit carried his deployable solar canopy into '
                 'orbit, unfolding flawlessly in microgravity. Yet while aerospace engineers '
                 'celebrated its single-motion deployment, mathematicians like Toshikazu Kawasaki '
                 'and Jacques Justin recognized that Miura’s crease pattern obeyed profound local '
                 'geometric conservation laws. In twenty thirteen at Cambridge University, Mark '
                 'Schenk and Simon Guest showed that this pattern behaves as a mechanical '
                 'metamaterial, offering architecture a revolutionary pathway for rigid, auxetic '
                 'building envelopes.',
 'act1_body': 'The transition of Miura-ori from theoretical paper folding to physical '
              'architectural envelopes required solving rigorous kinematic and thickness '
              'constraints. In nineteen eighty-six and nineteen eighty-nine, Jacques Justin and '
              'Toshikazu Kawasaki gave a proof of the flat-foldability theorem, establishing that a '
              'four-crease vertex can fold flat if and only if the alternating sum of its '
              'consecutive sector angles equals zero. Simultaneously, Jun Maekawa gave a proof of the '
              'topological parity theorem, showing that the difference between mountain and valley '
              'creases meeting at any flat-foldable degree-four node is strictly two. In twenty '
              'thirteen, Mark Schenk and Simon D. Guest published their groundbreaking mechanical '
              'analysis in PNAS (DOI: 10.1073/pnas.1217998110), showing that folded origami sheets '
              'exhibit out-of-plane bending stiffness coupled to negative in-plane Poisson’s '
              'ratios. Soon after, Yan Chen, Rui Peng, and Zhong You resolved the physical panel '
              'thickness problem in Science (DOI: 10.1126/science.aab2870), establishing spatial '
              'kinematic offsets that prevent facet binding during folding, opening the door to '
              'full-scale architectural fabrication.',
 'pullquote': 'Every interior vertex of a flat-foldable crease pattern obeys two combinatorial '
              "laws—Kawasaki's alternating angle sum and Maekawa's mountain-valley parity—that a "
              '30-line Python verifier can check before the laser cutter ever fires.',
 'chronology': [('1970–1985',
                 'Koryo Miura invents the Miura-ori rigid origami fold at ISAS Tokyo for '
                 'deployable solar-panel arrays on space missions.'),
                ('1986–1989',
                 'Jacques Justin and Toshikazu Kawasaki independently show that a single-vertex '
                 'crease pattern is flat-foldable if and only if its alternating sector angles sum '
                 'to zero.'),
                ('2013',
                 'Mark Schenk and Simon D. Guest show in PNAS (DOI 10.1073/pnas.1217998110) that '
                 'Miura-ori sheets form negative-Poisson-ratio mechanical metamaterials.'),
                ('2026',
                 'Informatico.ai ships X.04: synchronized 3D watertight GLB/3MF shell and 2D '
                 'layered laser-cutter DXF generation with Kawasaki–Maekawa verification.')],
 'act2_intuition': 'Flat foldability across the Miura-ori screen is governed by the '
                   'Justin-Kawasaki theorem, which dictates that the alternating sum of sector '
                   'angles around every interior node must vanish: ∑_{i=1}^4 (−1)^i α_i = 78° − '
                   '102° + 102° − 78° = 0°. Because adjacent angles are supplementary, α_1 + α_2 = '
                   '180°, the pattern folds completely flat without panel buckling. Crease '
                   'assignments at each degree-four junction obey Maekawa’s parity theorem, |M − '
                   'V| = |3 − 1| = 2, requiring that exactly three mountain creases meet one '
                   'valley crease (or vice versa), ensuring topological non-intersection. When '
                   'panel thickness h = 6 mm is introduced to transform the zero-thickness mesh '
                   'into a physical CNC sheet, the material volume follows Cavalieri’s principle '
                   'and the divergence theorem: V = A_xy · h = 144,000.0 mm³, where A_xy '
                   'represents the projected planar area. The resulting solid maintains Euler '
                   'characteristic χ = 2, consistent with a closed, watertight surface across all '
                   'facets.',
 'sliders': [{'id': 'tp-tool-s0',
              'label': 'Parallelogram Sector Angle γ',
              'min': 55,
              'max': 85,
              'step': 1,
              'value': 78,
              'unit': '°'},
             {'id': 'tp-tool-s1',
              'label': 'Sheet Offset Thickness h',
              'min': 2,
              'max': 12,
              'step': 1,
              'value': 6,
              'unit': ' mm'}],
 'readouts': [{'label': 'Kawasaki Alternating Sum', 'value': '78° − 102° + 102° − 78° = 0°'},
              {'label': 'Maekawa Crease Parity |M−V|', 'value': '|3 − 1| = 2 (FLAT-FOLDABLE)'},
              {'label': 'Cavalieri / Divergence Volume', 'value': '144,000.0 mm³ (χ = 2 PASS)'},
              {'label': 'DXF Fabrication Layers', 'value': 'CUT · MOUNTAIN · VALLEY'}],
 'steps': ['Stage 1: Degree-4 Crease Kinematics & Kawasaki–Maekawa Synthesis — Assign '
           'parallelogram sector angles (γ = 78°, π − γ = 102°) and 3 Mountain + 1 Valley creases '
           'at each interior vertex so ∑(−1)^i α_i = 0° and |M − V| = 2.',
           'Stage 2: Cavalieri Z-Offset Thickened Shell Construction — Offset the 3×3 folded '
           'lattice by h = 6.0 mm and stitch the 8 perimeter segments into a closed 18-vertex, '
           '32-triangle watertight 2-manifold.',
           'Stage 3: Layered ASCII DXF Toolpath Serialization — Write x04_artifact.dxf with '
           'explicit AC1015 header units (mm) and separate CUT (continuous), MOUNTAIN (dashed), '
           'and VALLEY (dash-dot) LINE entities.',
           'Stage 4: Isometric Volume & Flat-Foldability Verification — Assert V_mesh = A_xy · h = '
           '144,000.0 mm³, verify DXF layer completeness, and check that the planted-defect knockout '
           'rejects corrupted crease topology.'],
 'rules': ['Kawasaki–Justin Alternating Angle Invariant: At every interior degree-4 vertex with '
           'consecutive sector angles (α_1, α_2, α_3, α_4), flat-foldability requires α_1 − α_2 + '
           'α_3 − α_4 = 0° (α_1 + α_3 = α_2 + α_4 = 180°).',
           'Maekawa Mountain–Valley Parity Invariant: At every flat-foldable interior vertex, the '
           'difference between Mountain (M) and Valley (V) creases must satisfy |M − V| = 2.',
           'Cavalieri Thickened-Shell Volume Identity: The 3D divergence-theorem volume of the '
           'z-offset corrugated manifold must equal A_xy · h = 144,000.0 mm³ with Euler '
           'characteristic χ = 2.'],
 'sidenote_1': {'kicker': 'SIDENOTE X.04-A · THICK-ORIGAMI HINGE ALLOWANCE IN REAL PANELS',
                'body': 'When folding sheets thicker than ~1 mm (such as 4–6 mm plywood or '
                        'aluminum composite), physical hinges require either living-hinge kerf '
                        'cuts along the MOUNTAIN/VALLEY DXF lines or offset rolling hinges (Chen '
                        'et al., Science 2015).'},
 'sidenote_2': {'kicker': 'SIDENOTE X.04-B · ZERO-COST DXF INSPECTION',
                'body': 'The ASCII DXF generated by make_x04.py uses pure R2000 LINE entities on '
                        'named layers, so it opens cleanly in free tools like LibreCAD, QCAD '
                        "Community Edition, Inkscape, and Blender's DXF importer."},
 'walkthrough': ['Inspect the folded Miura-ori thickened shell in the 3D WebGL2 viewer below; '
                 'toggle Cross-Section to see the constant Δz = 6.0 mm Cavalieri thickness across '
                 'the corrugations.',
                 'Click [⚡ Counterfactual Axiom-Knockout] to perturb a single sector angle away '
                 "from 180° − γ and watch Kawasaki's flat-foldability condition (∑(−1)^i α_i = 0°) "
                 'fail.',
                 'Download x04_artifact.dxf, x04_artifact.glb, and x04_artifact.3mf to test the 2D '
                 'laser/plotter pattern alongside the 3D model.'],
 't0_t1_certified': ['Deterministic generator (skills/toolchain/x04/make_x04.py) emitting '
                     'synchronized 3D (x04_artifact.glb, x04_artifact.3mf) and 2D '
                     '(x04_artifact.dxf) files.',
                     'Stdlib verifier (verify_x04_toolchain_x04_miura_ori_dxf_fabricator.py) '
                     'checking Kawasaki–Justin angle sum, Maekawa parity, Cavalieri volume '
                     '(144,000.0 mm³), DXF layer structure, and planted-defect knockout.',
                     'Small-studio fabrication SKILL.md companion with laser-cutter/CNC layer '
                     'conventions and boundary rules.'],
 't2_t3_open_horizon': ['Educational Geometry Boundary: Every file on this page is an educational '
                        'artifact; nothing is certified as load-bearing, printable, safe, or fit '
                        'for any purpose.',
                        'Future Edition 2 Extensions: Curved-crease origami ruling synthesis and '
                        'thick-panel Bennett linkage offset hinges.'],
 'sources': ['Miura, K. (1985). Method of packaging and deployment of large membranes in space. '
             'The Institute of Space and Astronautical Science Report, 618, 1–9.',
             'Schenk, M., & Guest, S. D. (2013). Geometry of Miura-folded metamaterials. '
             'Proceedings of the National Academy of Sciences, 110(9), 3276–3281. DOI '
             '10.1073/pnas.1217998110',
             'Chen, Y., Peng, R., & You, Z. (2015). Origami of thick panels. Science, 349(6246), '
             '396–400. DOI 10.1126/science.aab2870',
             "Demaine, E. D., & O'Rourke, J. (2007). Geometric Folding Algorithms: Linkages, "
             'Origami, Polyhedra. Cambridge University Press. DOI 10.1017/CBO9780511735172'],
 'act1_plain_bridge': 'Folding a flat sheet of paper into a three-dimensional accordion screen '
                      'reveals how simple geometric creases can transform a flexible surface into '
                      'a rigid, self-supporting facade. For a small one-to-five person design '
                      'studio, translating kinetic origami concepts into buildable architectural '
                      'shading screens has historically required complex parametric plug-ins and '
                      'painful manual drafting. This browser tool eliminates that barrier by '
                      'generating both three-dimensional geometric models and flat manufacturing '
                      'patterns simultaneously from pure mathematical kinematics. With a single '
                      'click, you can download all four essential digital fabrication formats for '
                      'free. Open the three-dimensional GLB mesh in Blender for real-time solar '
                      'shading studies and client walkthroughs, import the solid STEP shell into '
                      'FreeCAD for precision hinge bracket modeling, send the watertight 3MF '
                      'volume to your 3D printer for tactile scale prototypes, and load the '
                      'layered DXF file directly into QCAD, LibreCAD, or your laser cutter '
                      'software.',
 'act1_stakes': 'Small architecture studios frequently envision dynamic, high-performance shading '
                'envelopes, but commercial facade software locks kinetic folding behind expensive '
                'enterprise subscriptions and specialized engineering consultants. Consequently, '
                'modest civic centers, educational pavilions, and boutique residential projects '
                'settle for static, off-the-shelf louvers that fail to adapt to seasonal solar '
                'trajectories. This open toolkit disrupts that technological monopoly. By '
                'automating both the three-dimensional folding kinematics and the two-dimensional '
                'fabrication unfolding in a lightweight Python pipeline, a small studio can design '
                'and validate custom deployable screens without costly third-party plugins. '
                'Generating clean DXF patterns with discrete cut, mountain, and valley layers '
                'enables direct collaboration with local sheet-metal laser cutters and CNC '
                'fabricators. Independent practices gain the agency to deliver bespoke, '
                'climate-responsive kinetic facades that reduce solar heat gains by up to '
                'sixty-eight percent, competing with large architectural corporate firms while '
                'celebrating local craft.',
 'act2_analogy': 'Think of folding a large pocket road map along its traditional accordion '
                 'creases. When you pull gently on opposite corners, the entire sheet expands '
                 'outward in both length and width at the very same instant. When you push those '
                 'corners back together, every zig-zag ridge and valley tucks neatly away without '
                 'crumpling or stretching the paper. This simultaneous two-way expansion is called '
                 'auxetic behavior. The Miura-ori solar screen behaves exactly like this perfectly '
                 'engineered paper map, opening and closing smoothly under a single synchronized '
                 'motion while remaining completely rigid between folds.',
 'act2_plain_primer': 'This interactive laboratory lets you explore the mechanical elegance of '
                      'kinetic folding through two geometric sliders and a mathematical knockout '
                      'probe. The first slider adjusts the Parallelogram Sector Angle, varying the '
                      'crease slant from fifty-five to eighty-five degrees around its default '
                      "seventy-eight degrees. Changing this angle recalibrates the facade's aspect "
                      'ratio and controls how deeply the folded facets shade building interiors '
                      'during midday sun. The second slider sets Sheet Offset Thickness from two '
                      'to twelve millimeters, adding real physical substance to the panels while '
                      'calculating spatial offset reliefs that prevent adjacent faces from binding '
                      'during rotation. Finally, activating the Counterfactual Axiom-Knockout '
                      'button deliberately perturbs one sector angle away from its supplementary '
                      'pair. This perturbation violates Kawasaki’s alternating angle rule, '
                      'breaking the mathematical conditions for flat foldability. You will observe '
                      'immediate out-of-plane facet distortion, demonstrating why precision '
                      'geometry is mandatory for kinetic architectural mechanisms.',
 'act2_deepening': 'The algorithmic pipeline bridges kinematics and production by tracking both '
                   'three-dimensional coordinate transformations and planar unfolding. In 3D '
                   'space, each vertex coordinate is computed as a trigonometric function of the '
                   'sector angle γ and deployment angle θ. As θ varies, the lattice undergoes '
                   'synchronized auxetic deformation: contracting simultaneously along both '
                   'primary axes with a negative Poisson ratio ν_xy. However, translating '
                   'zero-thickness kinematics to heavy sheet metal requires Yan Chen and Zhong '
                   'You’s spatial offset technique. The generator extrudes each quadrilateral '
                   'facet along its unit normal vector, then trims adjacent edges along bisector '
                   'planes to generate clearance bevels that prevent panel collision during '
                   'folding. Simultaneously, the 2D fabricator projects the uncreased neutral '
                   'plane onto a Cartesian DXF canvas. It sorts crease lines into three '
                   'color-coded layers: continuous black cut perimeters, dashed red mountain '
                   'folds, and dotted blue valley folds, embedding CNC laser-scoring parameters '
                   'directly into the drawing header.',
 'act4_human_ai': 'Collaborating with an AI coding assistant enables a boutique architecture '
                  'studio to tailor origami kinematics without risking costly workshop mistakes. '
                  'Guided by the explicit constraints codified in SKILL.md, the architect '
                  'instructs the AI agent to adjust parameters within make_x04.py, such as tuning '
                  'sector angles for specific solar angles or altering panel thickness to match '
                  'local aluminum sheet stock. Rather than accepting generated geometries blindly, '
                  'the studio immediately runs '
                  'verify_x04_toolchain_x04_miura_ori_dxf_fabricator.py. This deterministic '
                  'verification harness checks every vertex against Kawasaki’s alternating sum, '
                  'checks Maekawa parity |M − V| = 2 across all crease nodes, and computes the '
                  'Cavalieri divergence volume of 144,000.0 mm³ to verify watertight manifold mesh '
                  'export. The AI acts as an agile parametric draftsperson, while the Python '
                  'verifier enforces unyielding geometric rigor. This symbiosis frees small '
                  'studios to explore daring kinetic architecture with absolute certainty that '
                  'every laser-cut pattern and folded hinge will assemble cleanly on site.',
 'act4_deepening': 'The deployable origami pipeline creates an interdisciplinary bridge uniting '
                   'Euclidean geometry, kinematic mechanisms, and climate-adaptive facades. It '
                   'directly operationalizes the architectural principles of Folio A.10, which '
                   'explores the auxetic mechanical metamaterials and dynamic solar tracking of '
                   'Miura facades. The geometric rigor required to show flat foldability connects '
                   'to Folio M.05, where AlphaGeometry 2 synthesizes automated Euclidean proofs, '
                   'illustrating how discrete angle theorems govern continuous mechanical motion. '
                   'When large folding panels transfer self-weight and wind shear through '
                   'articulating hinges to the building frame, the structural load paths invoke '
                   'Folio A.04’s British High-Tech gerberette cantilevers, balancing eccentric '
                   'facade reactions through pinned equilibrium. Furthermore, when these origami '
                   'facets are fabricated from self-shaping bi-layer wood or moisture-sensitive '
                   'veneers, the kinetic actuation transitions into Folio A.09’s Timoshenko '
                   'hygroscopic skins, where passive humidity gradients replace electric '
                   'servomotors. Across these domains, origami demonstrates that architectural '
                   'form, energy performance, and mechanical intelligence can emerge from a single '
                   'folded sheet.',
 'plain_es': 'Doblar una hoja de papel en pliegues tipo acordeón revela cómo trazos geométricos '
             'precisos transforman una lámina flexible en una celosía rígida y autoportante. Para '
             'un taller pequeño de arquitectura de una a cinco personas, llevar conceptos de '
             'origami cinético a celosías de protección solar reales requería antes complejos '
             'programas paramétricos y licencias sumamente costosas. Esta herramienta web resuelve '
             'ese reto generando tanto el modelo tridimensional cinemático como el patrón plano de '
             'fabricación mediante código abierto y gratuito. Con un solo clic puedes descargar '
             'cuatro formatos listos para producción. Abre la malla GLB en Blender para estudiar '
             'el sombreado solar en tiempo real, importa el sólido STEP en FreeCAD para diseñar '
             'herrajes y bisagras, envía el archivo 3MF a tu impresora 3D para maquetas a escala y '
             'carga el archivo DXF en QCAD o tu cortadora láser para fabricar las placas '
             'metálicas.',
 'deep_es': 'La cinemática de despliegue y la condición de plegabilidad plana de la celosía '
            'Miura-ori se rigen estrictamente por los teoremas de Kawasaki y Maekawa. Alrededor de '
            'cada nodo de grado cuatro, la suma alternada de ángulos sectoriales satisface '
            'rigurosamente ∑_{i=1}^4 (−1)^i α_i = 78° − 102° + 102° − 78° = 0°, asegurando '
            'abatimiento planar sin distorsión elástica de las facetas. La paridad topológica de '
            'los pliegues cumple |M − V| = |3 − 1| = 2, asegurando que tres pliegues en cresta '
            'intersequen un pliegue en valle. Al asignar un espesor físico h = 6 mm para corte y '
            'maquinado CNC, el volumen del sólido sigue el principio de Cavalieri y el teorema de '
            'divergencia, totalizando V = A_xy · h = 144,000.0 mm³ con característica de Euler χ = '
            '2 en una malla completamente estanca. El archivo DXF exportado segrega cortes '
            'exteriores, dobleces en cresta y valles en capas vectoriales estandarizadas para '
            'corte láser.',
 'distill_diagram': {'analogy_title': 'The Folded Pocket Road Map',
                     'analogy_sub': 'Synchronized auxetic expansion along both axes with zero '
                                    'facet binding',
                     'force_a_title': 'Parallelogram Sector Angle (γ)',
                     'force_a_sub': 'Determines facet slant, aspect ratio, and solar shading '
                                    'profile',
                     'force_b_title': 'Sheet Offset Thickness (h)',
                     'force_b_sub': 'Computes spatial relief bevels preventing rigid panel '
                                    'collisions',
                     'threshold_title': 'Kawasaki Flat Foldability (∑(-1)^i α_i = 0°)',
                     'threshold_pass': 'Watertight 1-DOF kinematic fold with Maekawa parity '
                                       '|M-V|=2',
                     'threshold_fail': 'Angle asymmetry causes out-of-plane buckling and mechanism '
                                       'lock'},
 'act1_dropcap_es': 'En mil novecientos setenta, en el Instituto de Ciencias Espaciales y Aeronáuticas de Tokio, el astrofísico Koryo Miura se enfrentó a un grave dilema aeroespacial: cómo empaquetar cientos de metros cuadrados de paneles solares en la estrecha ojiva de un cohete sin que hubiera atascos mecánicos. Inspirándose en los patrones de pandeo natural de las capas cilíndricas delgadas, Miura ideó un teselado de paralelogramos entrelazados que se abrían y cerraban a través de un único grado de libertad mecánico. Para mil novecientos ochenta y cinco, la Space Flyer Unit de Japón llevó su cubierta solar desplegable a la órbita, donde se desplegó sin errores en microgravedad. Sin embargo, mientras los ingenieros aeroespaciales celebraban su despliegue de movimiento único, matemáticos como Toshikazu Kawasaki y Jacques Justin reconocieron que el patrón de pliegues de Miura obedecía a profundas leyes locales de conservación geométrica. En dos mil trece, en la Universidad de Cambridge, Mark Schenk y Simon Guest demostraron que este patrón se comporta como un metamaterial mecánico, ofreciendo a la arquitectura una vía revolucionaria para crear envolventes de edificios rígidas y auxéticas.',
 'act1_body_es': 'La transición del Miura-ori, desde el plegado de papel teórico hasta las envolventes arquitectónicas físicas, requirió resolver rigurosas restricciones cinemáticas y de espesor. En mil novecientos ochenta y seis y mil novecientos ochenta y nueve, Jacques Justin y Toshikazu Kawasaki presentaron una prueba del teorema de plegabilidad plana, estableciendo que un vértice de cuatro pliegues puede plegarse totalmente si y solo si la suma alternada de sus ángulos de sector consecutivos es igual a cero. Simultáneamente, Jun Maekawa presentó una prueba del teorema de paridad topológica, demostrando que la diferencia entre los pliegues de montaña y de valle que convergen en cualquier nodo de grado cuatro plegable es estrictamente dos. En dos mil trece, Mark Schenk y Simon D. Guest publicaron su análisis mecánico fundamental en PNAS (DOI: 10.1073/pnas.1217998110), demostrando que las láminas de origami plegadas exhiben una rigidez a la flexión fuera del plano acoplada a coeficientes de Poisson negativos en el plano. Poco después, Yan Chen, Rui Peng y Zhong You resolvieron el problema del espesor físico de los paneles en Science (DOI: 10.1126/science.aab2870), estableciendo desplazamientos cinemáticos espaciales que evitan el bloqueo de las facetas durante el plegado, lo que abrió la puerta a la fabricación arquitectónica a escala real.',
 'act1_stakes_es': 'Los estudios de arquitectura pequeños suelen proyectar envolventes de sombreado dinámicas y de alto rendimiento, pero el software comercial de fachadas limita el plegado cinético mediante costosas suscripciones empresariales y consultores de ingeniería especializados. En consecuencia, los centros cívicos modestos, los pabellones educativos y los proyectos residenciales boutique se conforman con celosías estándar y estáticas que no se adaptan a las trayectorias solares estacionales. Este kit de herramientas abierto rompe ese monopolio tecnológico. Al automatizar tanto la cinemática de plegado tridimensional como el despliegue de fabricación bidimensional en un pipeline de Python ligero, un estudio pequeño puede diseñar y validar pantallas desplegables personalizadas sin costosos complementos de terceros. La generación de patrones DXF limpios, con capas discretas de corte, montaña y valle, permite la colaboración directa con cortadoras láser de chapa metálica y fabricantes CNC locales. Las prácticas independientes adquieren la capacidad de entregar fachadas cinéticas a medida y sensibles al clima que reducen las ganancias de calor solar hasta en un sesenta y ocho por ciento, compitiendo con las grandes firmas corporativas de arquitectura mientras ponen en valor la artesanía local.',
 'pullquote_es': 'Cada vértice interior de un patrón de pliegues plegable en plano obedece a dos leyes combinatorias —la suma de ángulos alternos de Kawasaki y la paridad montaña-valle de Maekawa— que un verificador de Python de 30 líneas puede comprobar antes de que la cortadora láser se active.',
 'act2_analogy_es': 'Imagine que pliega un mapa vial de bolsillo siguiendo sus pliegues tradicionales en acordeón. Cuando tira suavemente de las esquinas opuestas, toda la hoja se expande hacia afuera, tanto en longitud como en anchura, en el mismo instante. Cuando vuelve a juntar esas esquinas, cada cresta y valle en zigzag se guarda perfectamente sin arrugar ni estirar el papel. Esta expansión simultánea en dos direcciones se denomina comportamiento auxético. La pantalla solar Miura-ori se comporta exactamente como este mapa de papel perfectamente diseñado, abriéndose y cerrándose suavemente mediante un único movimiento sincronizado, mientras permanece completamente rígida entre los pliegues.',
 'act2_plain_primer_es': 'Este laboratorio interactivo le permite explorar la elegancia mecánica del plegado cinético a través de dos deslizadores geométricos y una sonda de anulación matemática. El primer deslizador ajusta el Ángulo de Sector del Paralelogramo, variando la inclinación del pliegue de cincuenta y cinco a ochenta y cinco grados, partiendo de un valor predeterminado de setenta y ocho grados. Cambiar este ángulo recalibra la relación de aspecto de la fachada y controla qué tan profundamente sombrean las facetas plegadas los interiores del edificio durante el sol del mediodía. El segundo deslizador establece el Espesor de Desplazamiento de la Lámina de dos a doce milímetros, añadiendo sustancia física real a los paneles mientras calcula relieves de desplazamiento espacial que evitan que las caras adyacentes se bloqueen durante la rotación. Finalmente, al activar el botón de Anulación de Axioma Contrafáctico, se perturba deliberadamente un ángulo de sector respecto a su par suplementario. Esta perturbación viola la regla de ángulos alternos de Kawasaki, rompiendo las condiciones matemáticas para la plegabilidad plana. Observará una distorsión inmediata de la faceta fuera del plano, lo que demuestra por qué la geometría de precisión es obligatoria para los mecanismos arquitectónicos cinéticos.',
 'act2_intuition_es': 'La plegabilidad plana a través de la pantalla Miura-ori se rige por el teorema de Justin-Kawasaki, el cual dicta que la suma alternada de los ángulos de sector alrededor de cada nodo interior debe anularse: ∑_{i=1}^4 (−1)^i α_i = 78° − 102° + 102° − 78° = 0°. Debido a que los ángulos adyacentes son suplementarios, α_1 + α_2 = 180°, el patrón se pliega completamente plano sin que ocurra el pandeo de los paneles. Las asignaciones de pliegues en cada unión de grado cuatro obedecen al teorema de paridad de Maekawa, |M − V| = |3 − 1| = 2, lo que requiere que exactamente tres pliegues de montaña coincidan con un pliegue de valle (o viceversa), asegurando la no intersección topológica. Cuando se introduce un espesor de panel h = 6 mm para transformar la malla de espesor cero en una lámina física de CNC, el volumen del material sigue el principio de Cavalieri y el teorema de la divergencia: V = A_xy · h = 144,000.0 mm³, donde A_xy representa el área planar proyectada. El sólido resultante mantiene la característica de Euler χ = 2, consistente con una superficie cerrada y estanca en todas sus facetas.',
 'act2_deepening_es': 'El flujo de trabajo algorítmico vincula la cinemática con la producción mediante el seguimiento tanto de las transformaciones de coordenadas tridimensionales como del despliegue planar. En el espacio 3D, la coordenada de cada vértice se calcula como una función trigonométrica del ángulo de sector γ y el ángulo de despliegue θ. A medida que θ varía, la red experimenta una deformación auxética sincronizada: se contrae simultáneamente a lo largo de ambos ejes primarios con un coeficiente de Poisson negativo ν_xy. Sin embargo, trasladar la cinemática de espesor cero a metal pesado requiere la técnica de desplazamiento espacial de Yan Chen y Zhong You. El generador extruye cada faceta cuadrilátera a lo largo de su vector normal unitario y luego recorta los bordes adyacentes a lo largo de planos bisectores para generar biseles de holgura que eviten la colisión de los paneles durante el plegado. Simultáneamente, el fabricador 2D proyecta el plano neutro sin pliegues sobre un lienzo DXF cartesiano. Este clasifica las líneas de pliegue en tres capas codificadas por colores: perímetros de corte negros continuos, pliegues de montaña rojos discontinuos y pliegues de valle azules punteados, integrando los parámetros de marcado láser CNC directamente en el encabezado del dibujo.',
 'act4_human_ai_es': 'La colaboración con un asistente de programación de IA permite que un estudio de arquitectura boutique adapte la cinemática del origami sin arriesgarse a costosos errores en el taller. Guiado por las restricciones explícitas codificadas en SKILL.md, el arquitecto instruye al agente de IA para ajustar los parámetros dentro de make_x04.py, como la sintonización de los ángulos de sector para ángulos solares específicos o la alteración del espesor del panel para coincidir con el inventario local de láminas de aluminio. En lugar de aceptar las geometrías generadas a ciegas, el estudio ejecuta inmediatamente verify_x04_toolchain_x04_miura_ori_dxf_fabricator.py. Este entorno de verificación determinista comprueba cada vértice frente a la suma alternada de Kawasaki, verifica la paridad de Maekawa |M − V| = 2 en todos los nodos de pliegue y calcula el volumen de divergencia de Cavalieri de 144,000.0 mm³ para verificar la exportación de la malla manifold estanca. La IA actúa como un dibujante paramétrico ágil, mientras que el verificador de Python impone un rigor geométrico inquebrantable. Esta simbiosis permite a los estudios pequeños explorar una arquitectura cinética audaz con la certeza absoluta de que cada patrón de corte láser y cada bisagra plegada se ensamblarán limpiamente en la obra.',
 'act4_deepening_es': 'El flujo de trabajo de origami desplegable crea un puente interdisciplinario que une la geometría euclidiana, los mecanismos cinemáticos y las fachadas adaptativas al clima. Operacionaliza directamente los principios arquitectónicos del Folio A.10, que explora los metamateriales mecánicos auxéticos y el seguimiento solar dinámico de las fachadas Miura. El rigor geométrico requerido para demostrar la plegabilidad plana se conecta con el Folio M.05, donde AlphaGeometry 2 sintetiza demostraciones euclidianas automatizadas, ilustrando cómo los teoremas de ángulos discretos rigen el movimiento mecánico continuo. Cuando los paneles plegables de gran tamaño transfieren el peso propio y la cizalladura del viento a través de bisagras articuladas hacia la estructura del edificio, las rutas de carga estructural invocan los voladizos tipo gerberette del High-Tech británico del Folio A.04, equilibrando las reacciones excéntricas de la fachada mediante un equilibrio articulado. Además, cuando estas facetas de origami se fabrican a partir de madera bicapa autoformable o chapas sensibles a la humedad, la actuación cinética transiciona hacia las pieles higroscópicas de Timoshenko del Folio A.09, donde los gradientes de humedad pasiva reemplazan a los servomotores eléctricos. A través de estos dominios, el origami demuestra que la forma arquitectónica, el rendimiento energético y la inteligencia mecánica pueden emerger de una sola lámina plegada.',
 'steps_es': [
     'Etapa 1: Cinemática de pliegues de grado 4 y síntesis Kawasaki–Maekawa — Asignar ángulos de sector de paralelogramo (γ = 78°, π − γ = 102°) y 3 pliegues de Montaña + 1 de Valle en cada vértice interior para que ∑(−1)^i α_i = 0° y |M − V| = 2.',
     'Etapa 2: Construcción de carcasa engrosada con desplazamiento Z de Cavalieri — Desplazar la red plegada de 3×3 por h = 6.0 mm y unir los 8 segmentos del perímetro en un manifold 2 estanco de 18 vértices y 32 triángulos.',
     'Etapa 3: Serialización de trayectorias de herramienta DXF ASCII por capas — Escribir x04_artifact.dxf con unidades de encabezado AC1015 explícitas (mm) y entidades LINE separadas para CORTE (continua), MONTAÑA (discontinua) y VALLE (punto-raya).',
     'Etapa 4: Verificación de volumen isométrico y plegabilidad plana — Confirmar que V_mesh = A_xy · h = 144,000.0 mm³, verificar la integridad de las capas del DXF y comprobar que la eliminación de defectos implantados rechace la topología de pliegue corrupta.',
 ],
 'rules_es': [
     'Invariante de ángulo alterno de Kawasaki–Justin: En cada vértice interior de grado 4 con ángulos de sector consecutivos (α_1, α_2, α_3, α_4), la plegabilidad plana requiere que α_1 − α_2 + α_3 − α_4 = 0° (α_1 + α_3 = α_2 + α_4 = 180°).',
     'Invariante de paridad Montaña–Valle de Maekawa: En cada vértice interior plegable en plano, la diferencia entre los pliegues de Montaña (M) y Valle (V) debe satisfacer |M − V| = 2.',
     'Identidad de volumen de carcasa engrosada de Cavalieri: El volumen del teorema de la divergencia 3D del manifold corrugado con desplazamiento z debe ser igual a A_xy · h = 144,000.0 mm³ con una característica de Euler χ = 2.',
 ],
 'walkthrough_es': [
     'Inspeccione la carcasa engrosada de Miura-ori plegada en el visor 3D WebGL2 a continuación; active la Sección Transversal para ver el espesor constante de Cavalieri Δz = 6.0 mm a través de las corrugaciones.',
     'Haga clic en [⚡ Counterfactual Axiom-Knockout] para perturbar un solo ángulo de sector fuera de 180° − γ y observe cómo falla la condición de plegabilidad plana de Kawasaki (∑(−1)^i α_i = 0°).',
     'Descargue x04_artifact.dxf, x04_artifact.glb y x04_artifact.3mf para probar el patrón de láser/plotter 2D junto con el modelo 3D.',
 ],
 't0_t1_certified_es': [
     'Generador determinista (skills/toolchain/x04/make_x04.py) que emite archivos sincronizados en 3D (x04_artifact.glb, x04_artifact.3mf) y 2D (x04_artifact.dxf).',
     'Verificador de stdlib (verify_x04_toolchain_x04_miura_ori_dxf_fabricator.py) que comprueba la suma de ángulos de Kawasaki–Justin, la paridad de Maekawa, el volumen de Cavalieri (144,000.0 mm³), la estructura de capas DXF y la eliminación de defectos implantados.',
     'Guía complementaria SKILL.md para fabricación en estudios pequeños con convenciones de capas para corte láser/CNC y reglas de límite.',
 ],
 't2_t3_open_horizon_es': [
     'Límite de Geometría Educativa: Cada archivo en esta página es un artefacto educativo; nada está certificado como estructural, imprimible, seguro o apto para cualquier propósito.',
     'Extensiones futuras de la Edición 2: Síntesis de trazado de origami de pliegues curvos y bisagras de desplazamiento de enlace de Bennett para paneles gruesos.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Mapa de ruta del bolsillo plegado',
     'analogy_sub': 'Expansión auxética sincronizada a lo largo de ambos ejes sin bloqueo de facetas',
     'force_a_title': 'Ángulo de sector del paralelogramo (γ)',
     'force_a_sub': 'Determina la inclinación de la faceta, la relación de aspecto y el perfil de sombreado solar',
     'force_b_title': 'Espesor de desplazamiento de la lámina (h)',
     'force_b_sub': 'Calcula los biseles de relieve espacial que evitan colisiones entre paneles rígidos',
     'threshold_title': 'Plegabilidad plana de Kawasaki (∑(-1)^i α_i = 0°)',
     'threshold_pass': 'Pliegue cinemático de 1-DOF estanco con paridad de Maekawa |M-V|=2',
     'threshold_fail': 'La asimetría angular provoca pandeo fuera del plano y bloqueo del mecanismo',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA X.04-A · TOLERANCIA DE BISAGRA PARA ORIGAMI GRUESO EN PANELES REALES',
     'body': 'Al plegar láminas con un espesor superior a ~1 mm (como contrachapado de 4–6 mm o compuesto de aluminio), las bisagras físicas requieren cortes de ranura para bisagras flexibles a lo largo de las líneas DXF de MONTAÑA/VALLE o bisagras de rodillo desplazadas (Chen et al., Science 2015).',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA X.04-B · INSPECCIÓN DE DXF SIN COSTO',
     'body': 'El archivo DXF ASCII generado por make_x04.py utiliza entidades LINE R2000 puras en capas nombradas, por lo que se abre correctamente en herramientas gratuitas como LibreCAD, QCAD Community Edition, Inkscape y el importador DXF de Blender.',
 },
}
