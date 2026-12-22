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
 'subtitle': 'Educational Miura-ori geometry kit: a watertight Z-offset corrugated shell (.glb, '
             '.3mf) paired with a flat 2D crease pattern (.dxf) checked for Kawasaki–Justin angle '
             'sum and Maekawa parity.',
 'subtitle_es': 'Kit educativo de geometría Miura-ori: una carcasa corrugada hermética con '
                'desplazamiento en Z (.glb, .3mf) junto con un patrón de pliegue 2D (.dxf) '
                'verificado en suma de ángulos de Kawasaki–Justin y paridad de Maekawa.',
 'why_en': 'Small architectural studios and makers study folded screens, acoustic baffles, and '
           'corrugated canopies with 2D plotters, laser cutters, and 3D viewers. Folio X.04 pairs '
           'a thickened 2×2 corrugated shell (.glb, .3mf) with a separate clean-room ASCII DXF '
           '(R2000, millimeter units) flat pattern on CUT, MOUNTAIN, and VALLEY layers, checked in '
           'stdlib Python for manifold closure, Cavalieri volume, and interior-vertex '
           'flat-foldability.',
 'why_es': 'Los estudios pequeños de arquitectura y talleres de fabricación digital estudian '
           'celosías plegadas, paneles acústicos y cubiertas corrugadas con cortadoras láser y '
           'visores 3D. El Folio X.04 reúne una carcasa corrugada 2×2 (.glb, .3mf) y un patrón '
           'plano DXF ASCII (R2000, en milímetros) en capas CUT, MOUNTAIN y VALLEY, verificados '
           'en Python estándar en cierre manifold, volumen de Cavalieri y plegabilidad plana en '
           'el vértice interior.',
 'governing_law': '∑_{i=1}^4 (−1)^{i−1} α_i = 78° − 102° + 102° − 78° = 0° · |M − V| = 2 · V = '
                  'A_xy · h = 144,000 mm³',
 'governing_law_latex': r"\sum_{i=1}^{4} (-1)^{i-1} \alpha_i = 78^\circ - 102^\circ + 102^\circ - 78^\circ, \\ = 0^\circ, \quad |M - V| = 2, \\ V = A_{xy}\,h = 144{,}000\;\mathrm{mm}^3",
 'pass_pill_en': 'PASS · KAWASAKI Δα = 0° · |M−V| = 2 · GLB + 3MF + DXF',
 'pass_pill_es': 'APROBADO · KAWASAKI Δα = 0° · |M−V| = 2 · GLB + 3MF + DXF',
 'generator_script': 'skills/toolchain/x04/make_x04.py',
 'verifier_script': 'skills/toolchain/x04/verify_x04_toolchain_x04_miura_ori_dxf_fabricator.py',
 'skill_dir': 'skills/toolchain/x04',
 'skill_name': 'toolchain-x04-miura-ori-dxf-fabricator',
 'formats': ('glb', '3mf', 'dxf'),
 'primary_doi': '10.1073/pnas.1217998110',
 'scite_summary': 'Schenk & Guest (2013, DOI 10.1073/pnas.1217998110) and Chen, Peng & You (2015, '
                  'DOI 10.1126/science.aab2870) checked in the offline citation cache; no '
                  'retraction notice.',
 'date_published': '2026-11-08',
 'date_redated': '2026-11-08',
 'current_edition': 'REV 1.0',
 'reading_time': '16 MIN READ',
 'small_studio_kit_en': 'Open-Tool Inspection Kit (Inkscape / QCAD / LibreCAD + Blender): Open '
                        'x04_artifact.dxf in any 2D CAD viewer to inspect layers CUT (CONTINUOUS), '
                        'MOUNTAIN (DASHED), and VALLEY (DASHDOT), view the Z-offset 3D shell in '
                        'x04_artifact.glb, or inspect the millimeter mesh in x04_artifact.3mf.',
 'small_studio_kit_es': 'Kit de Inspección Abierto (Inkscape / QCAD / LibreCAD + Blender): Abre '
                        'x04_artifact.dxf en un visor CAD 2D para revisar las capas CUT '
                        '(CONTINUOUS), MOUNTAIN (DASHED) y VALLEY (DASHDOT), inspecciona la '
                        'carcasa 3D con desplazamiento en Z en x04_artifact.glb o abre la malla '
                        'en milímetros en x04_artifact.3mf.',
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
 'act1_dropcap': 'In Tokyo in 1985, aerospace engineer Koryo Miura published a folding pattern '
                 'built from linked parallelograms so large space membranes could pack tightly '
                 'and open along one coordinated motion. Instead of rolling loose sheets, his '
                 'crease grid let every facet move together. Mathematicians including Toshikazu '
                 'Kawasaki, Jacques Justin, and Jun Maekawa formulated the local angle and '
                 'fold-direction rules that let a four-crease junction fold flat without tearing. '
                 'Later researchers studied the same geometry in mechanics. Mark Schenk and Simon '
                 'Guest analyzed Miura-folded sheets as negative-Poisson-ratio metamaterials in '
                 '2013. In 2015, Yan Chen, Rui Peng, and Zhong You modeled kinematic offsets for '
                 'folding thick panels. Here we build a small corrugated tile and a flat crease '
                 'drawing, then verify both in Python. This folio is an explanation, not a design '
                 'method, and none of its numbers or files may be used on a real structure.',
 'act1_body': 'Demaine and O’Rourke (2007, DOI 10.1017/CBO9780511735172) present the two local '
              'flat-foldability conditions used here: the Kawasaki–Justin condition requires the '
              'alternating sum of consecutive sector angles around an interior degree-4 vertex to '
              'equal zero, and Maekawa’s theorem requires the difference between mountain and '
              'valley creases at that vertex to equal two. In 2013, Schenk and Guest analyzed '
              'Miura-folded sheets in PNAS (DOI 10.1073/pnas.1217998110), linking folded geometry '
              'to negative in-plane Poisson’s ratio and out-of-plane bending behavior. In 2015, '
              'Chen, Peng, and You studied thick-panel origami in Science (DOI '
              '10.1126/science.aab2870), introducing kinematic hinge arrangements for panels with '
              'finite thickness. Toolbox X.04 stays on the geometric side of that literature: it '
              'emits a fixed educational 3D tile and 2D crease drawing without modeling hinge '
              'mechanisms or structural loads.',
 'pullquote': 'At an interior degree-4 crease vertex, flat-foldability sets two testable checks in '
              'the 2D DXF: Kawasaki’s alternating angle sum equals zero and Maekawa’s '
              'mountain-valley difference equals two.',
 'chronology': [('1985',
                 'Koryo Miura publishes ISAS Report 618 on packaging and deploying large space '
                 'membranes with a single-motion parallelogram fold.'),
                ('2007',
                 'Erik D. Demaine and Joseph O’Rourke synthesize Kawasaki–Justin flat-foldability '
                 'and Maekawa parity in Geometric Folding Algorithms (DOI '
                 '10.1017/CBO9780511735172).'),
                ('2013–2015',
                 'Schenk & Guest (2013, DOI 10.1073/pnas.1217998110) analyze Miura-folded '
                 'metamaterials; Chen, Peng & You (2015, DOI 10.1126/science.aab2870) model '
                 'thick-panel origami.'),
                ('2026',
                 'Informatico.ai ships X.04: stdlib Python generation and byte-level verification '
                 'of a Z-offset GLB/3MF tile and layered R2000 DXF crease pattern.')],
 'act2_intuition': 'In the flat DXF pattern (x04_artifact.dxf), four creases meet at one interior '
                   'vertex (95.94174, 75.0) mm with sector angles 102°, 78°, 78°, and 102° in '
                   'cyclic order, giving Kawasaki sum ∑_{i=1}^4 (−1)^{i−1} α_i = 0° and Maekawa '
                   'parity |M − V| = |3 − 1| = 2 (three MOUNTAIN lines and one VALLEY line). For '
                   'the 3D tile (x04_artifact.glb and x04_artifact.3mf), build_x04_geometry() '
                   'constructs a 2×2 corrugated grid (dx = 80 mm, dy = 75 mm, fold height 22 mm, '
                   'horizontal zigzag shift 18.0 mm, corresponding to a 76.50° projected slant and '
                   '178 × 150 × 28 mm bounding box) and offsets all 9 top vertices vertically '
                   'along +Z by h = 6.0 mm. Because vertical Z-offset preserves projected area '
                   'A_xy = 24,000.0 mm², Cavalieri’s principle gives V = A_xy · h = 144,000.0 mm³ '
                   'across 18 vertices, 48 edges, and 32 triangles (Euler characteristic χ = 2). '
                   'Note that the 3D shell uses zigzag_x = 18.0 mm while the 2D DXF uses '
                   '75·cot(78°) ≈ 15.94 mm (width 175.94 mm); they are companion educational '
                   'artifacts, not a rigid kinematic match.',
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
 'steps': ['Stage 1: Flat DXF Crease Synthesis — Emit 12 R2000 LINE entities (AC1015, $INSUNITS = '
           '4 mm) on CUT (8), MOUNTAIN (3), and VALLEY (1) layers with 78°/102° sector angles at '
           'the interior degree-4 vertex so ∑(−1)^{i−1} α_i = 0° and |M − V| = 2.',
           'Stage 2: Cavalieri Z-Offset 3D Tile — Offset the 3×3 corrugated grid (dx = 80 mm, dy = '
           '75 mm, zigzag_x = 18 mm, fold_z = 22 mm) vertically by h = 6.0 mm and stitch the '
           'perimeter into an 18-vertex, 48-edge, 32-triangle closed 2-manifold (χ = 2).',
           'Stage 3: Multi-Format Serialization — Write x04_artifact.glb, x04_artifact.3mf (mm), '
           'x04_artifact.dxf, and manifest.json with SHA-256 digests and educational boundary '
           'metadata.',
           'Stage 4: Byte-Level & Planted-Defect Verification — Check SHA-256 hashes, GLB and 3MF '
           'manifoldness and volume (144,000.0 mm³), parsed DXF Kawasaki/Maekawa checks, plus '
           'in-memory Triangle-0 flip, malformed 3MF XML, and +6° Kawasaki knockouts.'],
 'rules': ['Educational Non-Design Boundary: This folio is an explanation, not a design method, '
           'and none of its numbers or files may be used on a real structure.',
           'Kawasaki–Justin Alternating Angle Invariant: At the interior degree-4 DXF vertex with '
           'cyclic sector angles (α_1, α_2, α_3, α_4), flat-foldability requires α_1 − α_2 + α_3 − '
           'α_4 = 0°.',
           'Maekawa Mountain–Valley Parity Invariant: At the interior degree-4 DXF vertex, '
           'Mountain (M) and Valley (V) creases must satisfy |M − V| = 2.',
           'Cavalieri Z-Offset Volume Identity: For the vertical +Z offset 3D tile, signed mesh '
           'volume in GLB and 3MF must match A_xy · h = 24,000.0 × 6.0 = 144,000.0 mm³ with χ = '
           '2.'],
 'sidenote_1': {'kicker': 'SIDENOTE X.04-A · THICK-PANEL HINGES ARE NOT MODELED HERE',
                'body': 'Folding physical sheets thicker than ~1 mm (such as 4–6 mm plywood or '
                        'aluminum composite) requires hinge clearances or offset rolling hinges '
                        '(Chen et al., Science 2015, DOI 10.1126/science.aab2870). make_x04.py '
                        'does not generate kerf cuts, bevels, or physical hinges.'},
 'sidenote_2': {'kicker': 'SIDENOTE X.04-B · ZERO-COST DXF INSPECTION',
                'body': 'x04_artifact.dxf uses ASCII R2000 (AC1015, $INSUNITS = 4) LINE entities '
                        'on layers CUT (ACI 7 CONTINUOUS), MOUNTAIN (ACI 1 DASHED), and VALLEY '
                        '(ACI 5 DASHDOT), opening cleanly in LibreCAD, QCAD Community Edition, '
                        'Inkscape, and Blender.'},
 'walkthrough': ['Orbit the Z-offset 3D tile in the WebGL2 viewer below; toggle Cross-Section to '
                 'inspect the uniform Δz = 6.0 mm vertical offset between top and bottom sheets.',
                 'Move the two sliders to scale the preview along X and Z and recalculate the '
                 'Kawasaki and volume readouts; click [⚡ Counterfactual Axiom-Knockout] to force '
                 'an obtuse angle of 108° and trigger the Kawasaki alert.',
                 'Download x04_artifact.dxf, x04_artifact.glb, and x04_artifact.3mf to inspect '
                 'the flat 2D crease lines beside the 3D mesh locally.'],
 't0_t1_certified': ['Deterministic generator (skills/toolchain/x04/make_x04.py) emitting '
                     'x04_artifact.glb, x04_artifact.3mf, x04_artifact.dxf, and manifest.json.',
                     'Stdlib verifier (verify_x04_toolchain_x04_miura_ori_dxf_fabricator.py) '
                     'checking SHA-256 hashes, GLB/3MF watertightness and 144,000.0 mm³ volume, '
                     'parsed DXF layers/Kawasaki sum/Maekawa parity, and planted-defect '
                     'knockouts.',
                     'Companion SKILL.md listing file commands, verification rules, and the '
                     'non-design boundary.'],
 't2_t3_open_horizon': ['Educational Geometry Boundary: Every file on this page is an educational '
                        'artifact; nothing is certified as load-bearing, printable, safe, or fit '
                        'for any purpose.',
                        'Future Edition 2 Extensions: Synchronizing the 3D zigzag angle with the '
                        '2D DXF sector angle and modeling thick-panel offset hinges.'],
 'sources': ['Miura, K. (1985). Method of packaging and deployment of large membranes in space. '
             'The Institute of Space and Astronautical Science Report, 618, 1–9.',
             'Schenk, M., & Guest, S. D. (2013). Geometry of Miura-folded metamaterials. '
             'Proceedings of the National Academy of Sciences, 110(9), 3276–3281. DOI '
             '10.1073/pnas.1217998110',
             'Chen, Y., Peng, R., & You, Z. (2015). Origami of thick panels. Science, 349(6246), '
             '396–400. DOI 10.1126/science.aab2870',
             "Demaine, E. D., & O'Rourke, J. (2007). Geometric Folding Algorithms: Linkages, "
             'Origami, Polyhedra. Cambridge University Press. DOI 10.1017/CBO9780511735172'],
 'act1_plain_bridge': 'In plain words: folding a flat sheet along zigzag creases turns a limp '
                      'surface into a stiff corrugated shell. Small studios and students can '
                      'study that geometry without paid software. The Python script beside this '
                      'page builds three open study files from scratch. First, a glTF Binary '
                      '(GLB) mesh opens in Blender so you can orbit the folded two-by-two tile. '
                      'Second, a 3D Manufacturing Format (3MF) file stores the same closed '
                      'millimeter solid for slicing software. Third, a Drawing Exchange Format '
                      '(DXF) file holds the flat crease pattern on separate cut, mountain, and '
                      'valley layers for LibreCAD or Inkscape. A separate Python verifier then '
                      'checks the file hashes, mesh closure, signed volume, and interior crease '
                      'angles. These sample files teach origami geometry only. They do not model '
                      'physical hinges, wind loads, or real building construction.',
 'act1_stakes': 'Transferring folded geometry between a 3D mesh viewer and a 2D crease drawing '
                'can introduce flipped normals, open seams, unit mismatches, or crease angles '
                'that fail to fold flat. Keeping both the generator and a byte-level verifier in '
                'standard-library Python lets any small studio or student inspect every rule in '
                'plain text before exporting a study model. The verifier checks geometry and file '
                'integrity only; real kinetic facades still require hinge engineering, material '
                'testing, and licensed structural review.',
 'act2_analogy': 'Hold a folded pocket road map by two opposite corners and pull gently. The map '
                 'opens in length and width at the same time; push the corners back and the '
                 'zigzag creases collapse without crumpling. That paired two-axis expansion is '
                 'auxetic motion. Where the picture stops: real paper stretches, tears, and bends '
                 'between folds, and our 3D sample uses a simple vertical thickness offset rather '
                 'than working hinges or thick-panel clearances.',
 'act2_plain_primer': 'Two sliders and one knockout toggle drive the browser preview below. The '
                      'Parallelogram Sector Angle slider sweeps γ from 55° to 85° (default 78°), '
                      'rescaling the loaded 3D mesh along X by max(0.15, cos(γ))/cos(78°) and '
                      'updating the Kawasaki alternating-sum readout. The Sheet Offset Thickness '
                      'slider sweeps h from 2 to 12 mm (default 6 mm), rescaling the mesh along Z '
                      'by h/6 and recalculating the Cavalieri volume V = 24,000 · h. Clicking '
                      'Counterfactual Axiom-Knockout fixes the second sector angle to 108° so the '
                      'alternating sum becomes nonzero (−6° at γ = 78°) and flips the status '
                      'cards. This preview scales the reference mesh and readouts; it does not '
                      'simulate solar shading, hinge bevels, or out-of-plane panel distortion.',
 'act2_deepening': 'Both artifacts are built inside tools/toolchain_uga.py (build_x04_geometry) '
                   'with zero external dependencies. For the 3D shell, a 3×3 top grid (dx = 80 '
                   'mm, dy = 75 mm, zigzag_x = 18.0 mm, fold_z = 22.0 mm) is duplicated 6.0 mm '
                   'lower along Z and stitched along all 8 perimeter edges into a watertight '
                   '18-vertex, 48-edge, 32-triangle genus-0 solid (χ = 2, V = 144,000.0 mm³). '
                   'This is a pure vertical Z-offset rather than Chen, Peng, and You’s (2015, DOI '
                   '10.1126/science.aab2870) thick-panel offset hinge geometry. Separately, the '
                   '2D DXF writes 12 LINE entities in millimeters ($ACADVER = AC1015, $INSUNITS = '
                   '4) with zigzag shift 75·cot(78°) ≈ 15.94 mm onto three named layers: CUT '
                   '(ACI 7, CONTINUOUS, 8 lines), MOUNTAIN (ACI 1, DASHED, 3 lines), and VALLEY '
                   '(ACI 5, DASHDOT, 1 line). No laser power or speed settings are written into '
                   'the DXF header.',
 'act4_human_ai': 'When an AI coding assistant modifies make_x04.py—for example changing sector '
                  'angles or thickness—silent errors such as flipped face winding, unit drift, or '
                  'broken Kawasaki angles can slip into the outputs. Running '
                  'verify_x04_toolchain_x04_miura_ori_dxf_fabricator.py after every edit checks '
                  'manifest SHA-256 digests, GLB and 3MF 2-manifold closure and 144,000.0 mm³ '
                  'Cavalieri volume, parsed DXF layers and Kawasaki/Maekawa invariants, and '
                  'planted-defect knockouts. The verifier catches geometry and format defects; it '
                  'does not check fabrication fit, hinge wear, or structural safety on site.',
 'act4_deepening': 'This toolbox entry links to four companion folios across the site. Folio A.10 '
                   'examines Miura-ori auxetic kinematics and solar-shading geometry in more '
                   'detail (Schenk & Guest 2013, DOI 10.1073/pnas.1217998110). Folio M.05 explores '
                   'AlphaGeometry 2 automated Euclidean reasoning, connecting discrete geometric '
                   'constraints to folded-sheet mechanisms. Folio A.04 covers pinned structural '
                   'equilibrium for facade cantilevers, while Folio A.09 studies bilayer '
                   'Timoshenko hygroscopic wood curvature. Together they show how one folding '
                   'geometry connects pure angle rules, mesh verification, and architectural '
                   'mechanics while keeping educational scripts distinct from structural design.',
 'plain_es': 'En palabras sencillas: doblar una hoja plana en pliegues en zigzag convierte una '
             'superficie flexible en una carcasa corrugada rígida. Los estudios pequeños y '
             'estudiantes pueden explorar esa geometría sin software de pago. El script de Python '
             'junto a esta página genera tres archivos abiertos desde cero. Primero, una malla '
             'glTF Binary (GLB) se abre en Blender para inspeccionar el módulo corrugado de dos '
             'por dos. Segundo, un archivo 3D Manufacturing Format (3MF) guarda el mismo sólido '
             'cerrado en milímetros para laminadores. Tercero, un archivo Drawing Exchange Format '
             '(DXF) reúne el patrón plano en capas separadas de corte, montaña y valle para '
             'LibreCAD o Inkscape. Un verificador de Python revisa hashes, cierre de malla, '
             'volumen y ángulos interiores. Este folio es una explicación, no un método de '
             'diseño, y ninguno de sus números ni archivos debe usarse en una estructura real.',
 'deep_es': 'En el patrón plano DXF (x04_artifact.dxf), cuatro pliegues coinciden en un vértice '
            'interior (95.94174, 75.0) mm con ángulos sectoriales de 102°, 78°, 78° y 102° en '
            'orden cíclico, dando suma de Kawasaki ∑_{i=1}^4 (−1)^{i−1} α_i = 0° y paridad de '
            'Maekawa |M − V| = |3 − 1| = 2 (tres líneas MOUNTAIN y una VALLEY). En la malla 3D '
            '(x04_artifact.glb y x04_artifact.3mf), build_x04_geometry() construye una rejilla '
            'corrugada de 2×2 (dx = 80 mm, dy = 75 mm, zigzag_x = 18.0 mm, 76.50°) con '
            'desplazamiento +Z de h = 6.0 mm (V = A_xy · h = 144,000.0 mm³, 18 vértices, 32 '
            'triángulos, χ = 2), mientras el DXF usa 75·cot(78°) ≈ 15.94 mm. Los deslizadores '
            'reescalan la vista previa en X por max(0.15, cos(γ))/cos(78°) y en Z por h/6; el '
            'defecto plantado fija el segundo ángulo en 108° (−6° en γ = 78°).',
 'distill_diagram': {'analogy_title': 'The Folded Pocket Road Map',
                     'analogy_sub': 'Two-axis auxetic unfolding; real paper stretches and Z-offset '
                                    'is not a physical hinge',
                     'force_a_title': 'Parallelogram Sector Angle (γ)',
                     'force_a_sub': 'Sets 2D DXF crease slant (78°/102°) and browser X preview '
                                    'scaling',
                     'force_b_title': 'Vertical Z-Offset Thickness (h)',
                     'force_b_sub': 'Sets uniform +Z shell offset and Cavalieri volume V = A_xy · h',
                     'threshold_title': 'Kawasaki Flat-Foldability (∑(-1)^(i-1) α_i = 0°)',
                     'threshold_pass': 'Interior DXF vertex: Δα = 0° and Maekawa parity |M−V| = 2',
                     'threshold_fail': 'Perturbed angle (108° knockout): Δα ≠ 0° fails flat-fold '
                                       'check'},
 'act1_dropcap_es': 'En Tokio en 1985, el ingeniero aeroespacial Koryo Miura publicó un patrón de '
                    'plegado de paralelogramos unidos para empacar grandes membranas espaciales y '
                    'desplegarlas en un solo movimiento coordinado. En lugar de enrollar láminas '
                    'sueltas, su rejilla de pliegues mueve cada faceta al mismo tiempo. '
                    'Matemáticos como Toshikazu Kawasaki, Jacques Justin y Jun Maekawa formularon '
                    'las reglas locales de ángulos y direcciones que permiten plegar plano un '
                    'vértice de cuatro pliegues sin rasgar el papel. Más adelante, Mark Schenk y '
                    'Simon Guest analizaron estas láminas como metamateriales con coeficiente de '
                    'Poisson negativo en 2013, y Yan Chen, Rui Peng y Zhong You modelaron el '
                    'plegado de paneles gruesos en 2015. Aquí generamos un módulo corrugado y un '
                    'patrón plano y revisamos ambos en Python. Este folio es una explicación, no '
                    'un método de diseño, y ninguno de sus números ni archivos debe usarse en una '
                    'estructura real.',
 'act1_body_es': 'Demaine y O’Rourke (2007, DOI 10.1017/CBO9780511735172) recogen las dos '
                 'condiciones locales de plegabilidad plana usadas aquí: la condición de '
                 'Kawasaki–Justin exige que la suma alternada de ángulos sectoriales alrededor de '
                 'un vértice interior de grado 4 sea cero, y el teorema de Maekawa exige que la '
                 'diferencia entre pliegues montaña y valle sea dos. En 2013, Schenk y Guest '
                 'analizaron láminas Miura-ori en PNAS (DOI 10.1073/pnas.1217998110), vinculando '
                 'la geometría plegada con un coeficiente de Poisson negativo en el plano y '
                 'rigidez fuera del plano. En 2015, Chen, Peng y You estudiaron origami de '
                 'paneles gruesos en Science (DOI 10.1126/science.aab2870), proponiendo esquemas '
                 'de bisagras para espesores finitos. El Toolbox X.04 se limita a la geometría: '
                 'emite un módulo 3D y un dibujo 2D educativos sin modelar bisagras ni cargas.',
 'act1_stakes_es': 'Pasar geometría plegada entre un visor 3D y un dibujo 2D de pliegues puede '
                   'introducir normales invertidas, costuras abiertas, errores de unidades o '
                   'ángulos que impiden el plegado plano. Mantener tanto el generador como el '
                   'verificador a nivel de bytes en Python estándar permite a cualquier estudio '
                   'pequeño o estudiante revisar cada regla en texto plano. El verificador solo '
                   'comprueba geometría e integridad de archivos; cualquier fachada cinética real '
                   'requiere ingeniería de bisagras, ensayos de material y revisión estructural '
                   'con licencia.',
 'pullquote_es': 'En un vértice interior de grado 4, la plegabilidad plana fija dos comprobaciones '
                 'verificables en el DXF 2D: la suma alternada de Kawasaki vale cero y la paridad '
                 'montaña-valle de Maekawa vale dos.',
 'act2_analogy_es': 'Sostén un mapa de bolsillo plegado por dos esquinas opuestas y jala con '
                    'suavidad. El mapa se abre a lo largo y a lo ancho al mismo tiempo; al juntar '
                    'las esquinas, las crestas y valles se recogen sin arrugarse. Esa expansión '
                    'simultánea en dos ejes es el comportamiento auxético. Hasta aquí llega la '
                    'analogía: el papel real se estira, se rasga y se dobla entre pliegues, y '
                    'nuestra muestra 3D usa un desplazamiento vertical simple en lugar de bisagras '
                    'físicas funcionales u holguras entre paneles.',
 'act2_plain_primer_es': 'Dos deslizadores y un botón de defecto plantado controlan la vista '
                         'previa del navegador. El deslizador Ángulo de Sector del Paralelogramo '
                         'recorre γ de 55° a 85° (valor base 78°), reescalando la malla 3D en X '
                         'por max(0.15, cos(γ))/cos(78°) y recalculando la suma alternada de '
                         'Kawasaki. El deslizador Espesor de Desplazamiento de la Lámina recorre '
                         'h de 2 a 12 mm (valor base 6 mm), reescalando en Z por h/6 y '
                         'actualizando V = 24,000 · h. Al activar la Anulación de Axioma '
                         'Contrafáctico, el segundo ángulo se fija en 108°, la suma alternada '
                         'deja de ser cero (−6° en γ = 78°) y cambia el aviso. Esta vista solo '
                         'reescala la malla y las lecturas; no simula sombreado solar, biseles '
                         'de bisagra ni deformación fuera del plano.',
 'act2_intuition_es': 'En el patrón plano DXF (x04_artifact.dxf), cuatro pliegues coinciden en un '
                      'vértice interior (95.94174, 75.0) mm con ángulos sectoriales de 102°, 78°, '
                      '78° y 102° en orden cíclico, dando suma de Kawasaki ∑_{i=1}^4 (−1)^{i−1} '
                      'α_i = 0° y paridad de Maekawa |M − V| = |3 − 1| = 2 (tres líneas MOUNTAIN '
                      'y una VALLEY). Para el módulo 3D (x04_artifact.glb y x04_artifact.3mf), '
                      'build_x04_geometry() arma una rejilla corrugada de 2×2 (dx = 80 mm, dy = 75 '
                      'mm, altura de pliegue 22 mm, desplazamiento zigzag_x = 18.0 mm con ángulo '
                      'proyectado de 76.50° y caja de 178 × 150 × 28 mm) y desplaza los 9 vértices '
                      'superiores en +Z por h = 6.0 mm. Como el desplazamiento en Z conserva el '
                      'área proyectada A_xy = 24,000.0 mm², el principio de Cavalieri da V = A_xy '
                      '· h = 144,000.0 mm³ con 18 vértices, 48 aristas, 32 triángulos y χ = 2. El '
                      'módulo 3D usa zigzag_x = 18.0 mm mientras el DXF usa 75·cot(78°) ≈ 15.94 mm '
                      '(ancho 175.94 mm); son artefactos educativos complementarios, no un acople '
                      'cinemático rígido.',
 'act2_deepening_es': 'Ambos artefactos se generan en tools/toolchain_uga.py (build_x04_geometry) '
                      'sin dependencias externas. Para la carcasa 3D, una rejilla superior de 3×3 '
                      '(dx = 80 mm, dy = 75 mm, zigzag_x = 18.0 mm, fold_z = 22.0 mm) se duplica '
                      '6.0 mm abajo en Z y se cierra a lo largo de las 8 aristas del perímetro en '
                      'un sólido hermético de género 0 con 18 vértices, 48 aristas y 32 triángulos '
                      '(χ = 2, V = 144,000.0 mm³). Es un desplazamiento vertical puro en Z, no la '
                      'geometría de bisagras desplazadas para paneles gruesos de Chen, Peng y You '
                      '(2015, DOI 10.1126/science.aab2870). Por separado, el DXF 2D escribe 12 '
                      'entidades LINE en milímetros ($ACADVER = AC1015, $INSUNITS = 4) con '
                      'corrimiento de 75·cot(78°) ≈ 15.94 mm en tres capas: CUT (ACI 7, '
                      'CONTINUOUS, 8 líneas), MOUNTAIN (ACI 1, DASHED, 3 líneas) y VALLEY (ACI 5, '
                      'DASHDOT, 1 línea). El encabezado DXF no incluye potencia ni velocidad de '
                      'corte láser.',
 'act4_human_ai_es': 'Cuando un asistente de IA modifica make_x04.py —por ejemplo al ajustar '
                     'ángulos o espesores—, pueden colarse normales invertidas, errores de '
                     'unidades o ángulos que rompen la regla de Kawasaki. Ejecutar '
                     'verify_x04_toolchain_x04_miura_ori_dxf_fabricator.py tras cada cambio '
                     'comprueba los hashes SHA-256, el cierre manifold y volumen de 144,000.0 mm³ '
                     'en GLB y 3MF, las capas e invariantes de Kawasaki y Maekawa al analizar el '
                     'DXF, y las pruebas de defectos plantados. El verificador detecta fallas de '
                     'geometría y formato; no evalúa tolerancias de taller, desgaste de bisagras '
                     'ni seguridad estructural en obra.',
 'act4_deepening_es': 'Esta entrada del Toolbox se enlaza con cuatro folios del sitio. El Folio '
                      'A.10 profundiza en la cinemática auxética Miura-ori y su geometría solar '
                      '(Schenk & Guest 2013, DOI 10.1073/pnas.1217998110). El Folio M.05 estudia '
                      'el razonamiento euclidiano automatizado de AlphaGeometry 2, ligando '
                      'restricciones angulares discretas con mecanismos plegados. El Folio A.04 '
                      'aborda el equilibrio articulado en voladizos de fachada, mientras el Folio '
                      'A.09 trata la curvatura higroscópica bicapa de Timoshenko en madera. En '
                      'conjunto muestran cómo una misma geometría de pliegue enlaza reglas '
                      'angulares, verificación de mallas y mecánica arquitectónica, separando '
                      'siempre el código educativo del diseño estructural.',
 'steps_es': [
     'Etapa 1: Síntesis del patrón plano DXF — Emitir 12 entidades LINE R2000 (AC1015, $INSUNITS = 4 mm) en capas CUT (8), MOUNTAIN (3) y VALLEY (1) con ángulos de 78°/102° en el vértice interior de grado 4 para que ∑(−1)^{i−1} α_i = 0° y |M − V| = 2.',
     'Etapa 2: Módulo 3D con desplazamiento Z de Cavalieri — Desplazar verticalmente por h = 6.0 mm la rejilla corrugada de 3×3 (dx = 80 mm, dy = 75 mm, zigzag_x = 18 mm, fold_z = 22 mm) y cerrar el perímetro en un manifold 2 hermético de 18 vértices, 48 aristas y 32 triángulos (χ = 2).',
     'Etapa 3: Exportación multiformato — Escribir x04_artifact.glb, x04_artifact.3mf (mm), x04_artifact.dxf y manifest.json con hashes SHA-256 y la frontera educativa.',
     'Etapa 4: Verificación a nivel de bytes y defectos plantados — Comprobar los hashes SHA-256, el cierre manifold y volumen (144,000.0 mm³) en GLB y 3MF, los invariantes de Kawasaki y Maekawa analizados en el DXF, y los descartes en memoria (Triángulo 0 invertido, XML 3MF malformado y perturbación +6° de Kawasaki).',
 ],
 'rules_es': [
     'Frontera educativa no estructural: Este folio es una explicación, no un método de diseño, y ninguno de sus números ni archivos debe usarse en una estructura real.',
     'Invariante de ángulo alterno de Kawasaki–Justin: En el vértice interior de grado 4 del DXF con ángulos sectoriales cíclicos (α_1, α_2, α_3, α_4), la plegabilidad plana requiere α_1 − α_2 + α_3 − α_4 = 0°.',
     'Invariante de paridad Montaña–Valle de Maekawa: En el vértice interior de grado 4 del DXF, los pliegues MOUNTAIN (M) y VALLEY (V) deben satisfacer |M − V| = 2.',
     'Identidad de volumen con desplazamiento Z de Cavalieri: Para el módulo 3D con desplazamiento +Z, el volumen con signo en GLB y 3MF debe igualar A_xy · h = 24,000.0 × 6.0 = 144,000.0 mm³ con χ = 2.',
 ],
 'walkthrough_es': [
     'Inspecciona el módulo 3D con desplazamiento en Z en el visor WebGL2; activa la Sección Transversal para ver el desplazamiento vertical constante Δz = 6.0 mm entre las caras superior e inferior.',
     'Mueve los dos deslizadores para escalar la vista previa en X y Z y recalcular Kawasaki y el volumen; haz clic en [⚡ Counterfactual Axiom-Knockout] para fijar el ángulo obtuso en 108° y activar la alerta de Kawasaki.',
     'Descarga x04_artifact.dxf, x04_artifact.glb y x04_artifact.3mf para revisar localmente las líneas planas 2D junto con la malla 3D.',
 ],
 't0_t1_certified_es': [
     'Generador determinista (skills/toolchain/x04/make_x04.py) que emite x04_artifact.glb, x04_artifact.3mf, x04_artifact.dxf y manifest.json.',
     'Verificador de stdlib (verify_x04_toolchain_x04_miura_ori_dxf_fabricator.py) que comprueba hashes SHA-256, cierre manifold y volumen de 144,000.0 mm³ en GLB/3MF, capas y reglas de Kawasaki/Maekawa analizadas en el DXF, y descartes por defectos plantados.',
     'Guía complementaria SKILL.md con comandos, reglas de verificación y frontera educativa no estructural.',
 ],
 't2_t3_open_horizon_es': [
     'Límite de Geometría Educativa: Cada archivo en esta página es un artefacto educativo; nada está certificado como estructural, imprimible, seguro o apto para cualquier propósito.',
     'Extensiones futuras de la Edición 2: Sincronizar el ángulo del zigzag 3D con el ángulo sectorial del DXF 2D y modelar bisagras desplazadas para paneles gruesos.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Mapa de bolsillo plegado',
     'analogy_sub': 'Despliegue auxético en dos ejes; el papel real se estira y el desplazamiento Z no es una bisagra física',
     'force_a_title': 'Ángulo de sector del paralelogramo (γ)',
     'force_a_sub': 'Fija la inclinación del pliegue DXF 2D (78°/102°) y la escala en X del visor',
     'force_b_title': 'Espesor de desplazamiento vertical Z (h)',
     'force_b_sub': 'Fija el desplazamiento +Z uniforme y el volumen de Cavalieri V = A_xy · h',
     'threshold_title': 'Plegabilidad plana de Kawasaki (∑(-1)^(i-1) α_i = 0°)',
     'threshold_pass': 'Vértice interior del DXF: Δα = 0° y paridad de Maekawa |M−V| = 2',
     'threshold_fail': 'Ángulo perturbado (anulación 108°): Δα ≠ 0° falla la plegabilidad plana',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA X.04-A · LAS BISAGRAS PARA PANELES GRUESOS NO SE MODELAN AQUÍ',
     'body': 'Plegar láminas reales de más de ~1 mm (como triplay de 4–6 mm o panel compuesto de aluminio) requiere holguras de bisagra o bisagras desplazadas (Chen et al., Science 2015, DOI 10.1126/science.aab2870). make_x04.py no genera ranuras, biseles ni bisagras físicas.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA X.04-B · INSPECCIÓN DE DXF SIN COSTO',
     'body': 'x04_artifact.dxf usa entidades LINE ASCII R2000 (AC1015, $INSUNITS = 4) en las capas CUT (ACI 7 CONTINUOUS), MOUNTAIN (ACI 1 DASHED) y VALLEY (ACI 5 DASHDOT), y se abre en LibreCAD, QCAD Community Edition, Inkscape y Blender.',
 },
}
