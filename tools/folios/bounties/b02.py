# -*- coding: utf-8 -*-
"""Open Bounties — Folio B.02: $5M XPRIZE Quantum Applications & Unitary Foundation: Surface-Code Thresholds & FeMoCo Catalysis."""

FOLIO = {'slug': 'b02',
 'folio_id': 'B.02',
 'bounty_id': 'BOUNTY-P1',
 'cat': 'quantum',
 'plate_slug': 'b02',
 'pillar_label_en': 'Quantum Physics & Fault-Tolerant QEC',
 'pillar_label_es': 'Física Cuántica y Corrección de Errores Tolerante a Fallos',
 'badge_en': 'GRAND CHALLENGE B.02 (P-1) · XPRIZE FINALISTS-ONLY + UNITARY MICROGRANTS',
 'badge_es': 'GRAN RETO B.02 (P-1) · XPRIZE CERRADO + MICROBECAS UNITARY',
 'title': '$5M XPRIZE Quantum Applications & Unitary Foundation: Surface-Code Thresholds & FeMoCo '
          'Catalysis',
 'title_es': 'XPRIZE Quantum ($5M) y Unitary Foundation: Umbrales de Código de Superficie y '
             'Catálisis FeMoCo',
 'subtitle': "How Kitaev's topological surface-code stabilizers in Stim and PySCF active-space "
             'Hamiltonians quantify the physical qubit footprint needed to simulate '
             'room-temperature biological nitrogen fixation.',
 'subtitle_es': 'Cómo los estabilizadores topológicos de código de superficie en Stim y los '
                'hamiltonianos de espacio activo en PySCF cuantifican los qubits físicos '
                'necesarios para simular la fijación biológica de nitrógeno.',
 'why_en': 'Fertilizer plants make ammonia near 450 °C and 200 atmospheres, burn large amounts of natural gas, and account for roughly 1–2% of global carbon dioxide emissions. Working out how the bacterial enzyme does the same job at room temperature could inform catalysts for lower-carbon agriculture.',
 'why_es': 'Las plantas de fertilizantes fabrican amoníaco cerca de 450 °C y 200 atmósferas, queman grandes cantidades de gas natural y generan alrededor de 1–2% de las emisiones globales de dióxido de carbono. Entender cómo la enzima bacteriana hace el mismo trabajo a temperatura ambiente podría orientar catalizadores para una agricultura con menos carbono.',
 'why_it_matters': 'Fertilizer plants make ammonia near 450 °C and 200 atmospheres, burn large amounts of natural gas, and account for roughly 1–2% of global carbon dioxide emissions. Working out how the bacterial enzyme does the same job at room temperature could inform catalysts for lower-carbon agriculture.',
 'governing_law': 'P_L = 0.03 (p_phys / p_th)^((d+1)/2) · Q_phys = 2 · N_tiles · d² (d = 27 ⇒ P_L '
                  '= 3.00 × 10⁻¹⁶)',
 'governing_law_latex': r"P_L = 0.03\left(\frac{p_{\mathrm{phys}}}{p_{\mathrm{th}}}\right)^{(d+1)/2}, \\ Q_{\mathrm{phys}} = 2\,N_{\mathrm{tiles}}\,d^2, \\ (d = 27 \Longrightarrow P_L = 3.00 \times 10^{-16})",
 'pass_pill_en': 'PASS · P_L = 3.00e-16 · 428,652 Qubits',
 'pass_pill_es': 'APROBADO · P_L = 3.00e-16 · 428,652 Qubits',
 'verifier_script': 'bounties/bounty_p1_surface_code_femoco.py',
 'skill_dir': 'skills/bounties/b02',
 'skill_name': 'bounty-b02-surface-code-femoco',
 'primary_doi': '10.1103/PhysRevA.86.032324',
 'scite_summary': 'Primary DOIs for Fowler et al. (2012), Reiher et al. (2017), Gidney (2021), '
                  'and Sun et al. (2020) are cached and verified offline against Crossref metadata.',
 'date_published': '2026-11-04',
 'date_redated': '2026-11-15',
 'current_edition': 'REV 1.3',
 'reading_time': '15 MIN READ',
 'companion_folios': [('physics',
                       'p11',
                       'Folio P.11',
                       'Surface-Code Quantum Error Correction & FeMoCo Clean Nitrogen'),
                      ('physics',
                       'p12',
                       'Folio P.12',
                       "Hilbert's Sixth Problem: Colliding Atoms to Navier–Stokes"),
                      ('physics',
                       'p05',
                       'Folio P.05',
                       'Quantum Tunneling: WKB Barrier Penetration & Marcus Theory'),
                      ('math',
                       'm12',
                       'Folio M.12',
                       'Anthropic Lean 4 Complexity & Post-Quantum Lattices')],
 'external_links': [('Metriq.info Quantum Benchmark Registry (Self-Service)', 'https://metriq.info/'),
                    ('Unitary Foundation Microgrants (Rolling <= $4,000)',
                     'https://unitary.foundation/grants/'),
                    ('unitaryHACK Archive (2026 Cycle Concluded June 2026)',
                     'https://unitaryhack.dev/'),
                    ('quantumlib/Stim (Stabilizer QEC)', 'https://github.com/quantumlib/Stim'),
                    ('pyscf/pyscf (Electronic Structure)', 'https://github.com/pyscf/pyscf')],
 'act1_dropcap': "A fertilizer plant makes ammonia by forcing nitrogen and hydrogen together near 450 °C and 200 atmospheres. Bacteria on the roots of clover and beans do the same reaction at room temperature, with an enzyme cluster called FeMoCo. Chemists want to know how the cluster does it, and the calculation is very hard because 54 of its electrons act together. In 2026 ordinary computers did reach chemical accuracy for the resting energy of one widely studied FeMoCo model; the path of the reaction is a harder question. A quantum computer could model that chemistry natively, but only if its error correction holds up across billions of steps. So this page asks a builder's question: how many physical qubits would that protection take?",
 'act1_body': "Why is FeMoCo ([Fe₇MoS₉C]) so hard for classical computers? Its open d-shell iron and molybdenum atoms share 54 strongly correlated electrons across 54 spatial orbitals (108 spin-orbitals), embedded in a 108-qubit Fock space of dimension 2¹⁰⁸ ≈ 3.2 × 10³² where single-reference density functional theory and low-order approximations are unreliable. The 2026 classical result is the estimate by Zhai et al. (DOI 10.1126/sciadv.aeg7106) of the ground-state energy of a widely studied FeMoCo model to chemical accuracy. Quantum Phase Estimation (QPE) and qubitized block-encoding can resolve FeMoCo's active-space energy to chemical accuracy (1.6 mHa = 1 kcal/mol) in polynomial time, but only if every logical gate survives billions of syndrome-extraction cycles without a single logical bit-flip or phase-flip error. The $5M XPRIZE Quantum Applications competition (now in finalist evaluation; wildcard registration closed in March 2026 and the wildcard finalists were named in May 2026) challenged researchers to produce rigorous fault-tolerant resource estimates for high-impact SDG problems, while Unitary Foundation's self-service Metriq.info and rolling microgrants support open benchmarks built on Craig Gidney's megahertz stabilizer simulator (quantumlib/Stim) and Qiming Sun's ab-initio quantum chemistry engine (pyscf/pyscf).",
 'pullquote': "In this page's illustrative model, 428,652 physical qubits are enough to keep errors in check when each gate fails once in a thousand tries.",
 'act1_title': 'Act I — A furnace, a soil bacterium and one enzyme',
 'chronology': [('1997',
                 'Alexei Kitaev introduces toric and topological surface codes, encoding logical '
                 'qubits into non-local homology cycles.'),
                ('2012',
                 'Austin Fowler, Matteo Mariantoni, John Martinis, and Andrew Cleland report a '
                 'surface-code threshold of 0.57% per step in their simulations and describe a '
                 'magic-state factory architecture (DOI 10.1103/PhysRevA.86.032324).'),
                ('2017',
                 'Markus Reiher, Nathan Wiebe, Dave Wecker, Matthias Troyer, and Krysta Svore '
                 'publish the first fault-tolerant FeMoCo nitrogenase resource estimate (DOI '
                 '10.1073/pnas.1619152114).'),
                ('2021',
                 'Craig Gidney releases quantumlib/Stim (DOI 10.22331/q-2021-07-06-497), enabling '
                 'megahertz stabilizer syndrome sampling.'),
                ('2024–2026',
                 'XPRIZE Quantum Applications ($5M) selects 7 Phase I (Dec 2025) and 5 Wildcard '
                 '(May 2026) finalists, with Wildcard registration closed since March 2026; '
                 'unitaryHACK 2026 concludes '
                 '(3–17 June 2026), leaving rolling Unitary Foundation microgrants (<= $4,000) '
                 'and self-service Metriq.info benchmarks active.')],
 'act2_intuition': 'A planar rotated surface code of odd distance d arranges 2d² physical qubits '
                   'on a checkerboard of X-type and Z-type four-body stabilizers. Any error chain '
                   'shorter than (d+1)/2 is uniquely paired by minimum-weight perfect matching '
                   '(PyMatching), causing the logical error rate per round to plummet as P_L ≈ '
                   '0.03 (p_phys / p_th)^((d+1)/2) whenever the physical gate error p_phys stays '
                   'below the threshold p_th ≈ 0.01.',
 'sliders': [{'id': 'tp-bounty-s0',
              'label': 'Surface-Code Distance d',
              'min': 7,
              'max': 35,
              'step': 2,
              'value': 27,
              'unit': 'd = '},
             {'id': 'tp-bounty-s1',
              'label': 'Physical Gate Error Rate p_phys',
              'min': 0.0005,
              'max': 0.012,
              'step': 0.0005,
              'value': 0.001,
              'unit': 'p = '}],
 'readouts': [{'label': 'Logical Error / Round P_L',
               'value': '3.00 × 10⁻¹⁶ (at d = 27, p = 0.001)'},
              {'label': 'Active-Volume Logical Tiles',
               'value': '294 tiles (114 data + 180 factory)'},
              {'label': 'Total Physical Qubit Footprint', 'value': '428,652 physical qubits'},
              {'label': 'Verifier Verdict (Worked Example)', 'value': 'PASS · FAULT-TOLERANT REGIME'}],
 'steps': ['Stage 1: Active-Space Problem Framing (External PySCF Context) — In electronic-structure '
           'workflows, packages such as PySCF extract the 54-electron, 54-orbital FeMoCo active-space '
           'integrals for qubitized walk operators (not executed by this folio\'s Python script).',
           'Stage 2: Threshold Scaling Context (External Stim / Fowler Model) — Stabilizer simulators '
           'such as Stim sample syndrome circuits; this harness evaluates the ratio (p_phys / p_th) from the formula in Fowler et al. (2012), which is 0.10 at p_phys = 10⁻³ with this page’s rounded p_th = 10⁻² (the paper reports 0.57%).',
           'Stage 3: Code Distance Selection for Deep Toffoli Circuits — Choose odd code distance '
           'd = 27 so the exponent (d+1)/2 = 14 drives P_L = 0.03 × 10⁻¹⁴ = 3.00 × 10⁻¹⁶ below this '
           'folio\'s 10⁻¹² per-round logical error ceiling.',
           'Stage 4: Illustrative Tile & Magic-State Footprint — Sum this folio\'s illustrative 114 '
           'logical data/routing tiles and 180 magic-state distillation tiles (294 tiles × 2d² = '
           '428,652 physical qubits).'],
 'rules': ['Sub-Threshold Suppression Invariant: In this scaling model, exponential suppression with '
           'increasing odd distance d requires p_phys < p_th = 0.01; at p_phys ≥ p_th, widening '
           'the lattice fails the sub-threshold condition.',
           "Per-Round Error Ceiling: This folio's worked example requires per-round logical error "
           'P_L < 10⁻¹²; at p_phys = 0.001 and d = 27, P_L = 3.00 × 10⁻¹⁶ clears the ceiling by '
           'more than three orders of magnitude.',
           'Physical Qubit Footprint Conservation: With n_data_tiles ≥ 1 and n_factory_tiles ≥ 1, '
           'total physical qubits scale as Q_phys = 2 × (n_data_tiles + n_factory_tiles) × d² = '
           '2 × 294 × 27² = 428,652 at the reference layout.'],
 'sidenote_1': {'kicker': 'SIDENOTE B.02-A · THRESHOLD PHASE TRANSITION',
                'body': 'Dragging p_phys across p_th = 0.01 in the workbench triggers the '
                        'statistical-mechanics disorder transition of the random-plaquette gauge '
                        'model: error strings percolate across the lattice.'},
 'sidenote_2': {'kicker': 'SIDENOTE B.02-B · WHY FEMOCO MATTERS FOR CLIMATE',
                'body': 'Replacing high-temperature Haber–Bosch steam reforming with ambient '
                        'catalytic nitrogen fixation targets roughly 1–2% of global anthropogenic '
                        'CO₂ emissions.'},
 'walkthrough': ['Verify the reference benchmark at d = 27 and p_phys = 0.0010: P_L = 3.00 × 10⁻¹⁶ '
                 'per syndrome round and Q_phys = 428,652 physical qubits (PASS).',
                 'Lower Code Distance d from 27 down to 15 at p_phys = 0.0010: watch Q_phys drop '
                 'to 132,300 qubits while P_L rises to 3.00 × 10⁻¹⁰, failing the 10⁻¹² '
                 'per-round survival ceiling.',
                 'Drag p_phys above 0.0100 (or click [⚡ Counterfactual Axiom-Knockout (Boundary '
                 'Violation)]): observe the model cross the 1% threshold into ALERT · THRESHOLD '
                 'COLLAPSE.'],
 't0_t1_certified': ['Zero-dependency surface-code scaling and illustrative tile-footprint model '
                     'in bounties/bounty_p1_surface_code_femoco.py (< 0.05s runtime), with strict '
                     'input validation and --planted-defect negative controls.',
                     'Evaluates Fowler et al. (2012)\'s phenomenological formula P_L = 0.03 (p_phys / p_th)^((d+1)/2) '
                     'and Q_phys = 2 (N_data + N_factory) d²; the 114 + 180 tile layout is this '
                     'folio\'s illustrative choice, not a figure taken from Reiher et al. (2017). '
                     'The script does not run Stim, PySCF, PyMatching, or Lean 4.',
                     'Suitable as an open educational resource-estimation example, for instance for Unitary Foundation\'s Metriq.info registry.'],
 't2_t3_open_horizon': ['XPRIZE Quantum Applications ($5M purse; Wildcard registration closed in March 2026): '
                        'Only the 12 Phase I and Wildcard finalists remain eligible to compete in '
                        'the competition itself; this page stands as a reference resource study.',
                        'Active open participation routes: Submit rolling Unitary Foundation '
                        'microgrant proposals (up to $4,000 via unitary.foundation/grants/), log '
                        'reproducible benchmarks directly at metriq.info, or contribute open '
                        'issues/PRs to quantumlib/Stim and pyscf/pyscf (annual unitaryHACK 2026 '
                        'ran 3–17 June 2026).'],
 'sources': ['Zhai, H., et al. (2026). Classical quantum chemical solution of the FeMo-cofactor model to chemical accuracy and its implications. Science Advances, 12(43), eaeg7106. DOI: 10.1126/sciadv.aeg7106.',
  'Fowler, A. G., Mariantoni, M., Martinis, J. M., & Cleland, A. N. (2012). Surface codes: Towards practical large-scale quantum computation. Physical Review A, 86(3), 032324. DOI 10.1103/PhysRevA.86.032324',
  'Reiher, M., Wiebe, N., Svore, K. M., Wecker, D., & Troyer, M. (2017). Elucidating reaction mechanisms on quantum computers. Proceedings of the National Academy of Sciences, 114(29), 7555–7560. DOI 10.1073/pnas.1619152114',
  'Gidney, C. (2021). Stim: a fast stabilizer circuit simulator. Quantum, 5, 497. DOI 10.22331/q-2021-07-06-497',
  'Sun, Q., et al. (2020). Recent developments in the PySCF program package. The Journal of Chemical Physics, 153(2), 024109. DOI 10.1063/5.0006074',
  'Erisman, J. W., Sutton, M. A., Galloway, J., Klimont, Z., & Winiwarter, W. (2008). How a century of ammonia synthesis changed the world. Nature Geoscience, 1(10), 636–639.'],
 'act1_plain_bridge': "Modern food production relies heavily on synthetic nitrogen fertilizer. Industrial chemical plants make that fertilizer through the Haber–Bosch process, combining nitrogen and hydrogen near 450 degrees Celsius and 200 atmospheres of pressure. That reaction consumes large amounts of natural gas and accounts for roughly 1–2% of global carbon dioxide emissions. By contrast, humble bacteria living quietly in ordinary garden soil carry out nitrogen fixation at room temperature and ambient pressure using an enzyme cofactor called FeMoCo. Why can't human scientists simply copy the bacteria? Because many electrons inside FeMoCo act together, and its full reaction is still very hard to calculate. In 2026 ordinary computers did reach chemical accuracy for the resting energy of one widely studied model; the path of the reaction is a harder question. Fault-tolerant quantum computers could model that chemistry natively, but only if error correction holds up across deep circuits. This folio walks through a simplified resource-scaling model to illustrate how gate error rate and code distance trade off against physical qubit count.",
 'act1_stakes': 'Replacing high-temperature Haber–Bosch ammonia synthesis with ambient catalytic '
                'nitrogen fixation is a major long-term target in chemical engineering. Industrial '
                'ammonia plants operate near 450 °C and 200 atmospheres and contribute roughly '
                '1–2% of global carbon dioxide emissions. Clarifying the electronic reaction '
                'pathway of the iron-molybdenum cofactor FeMoCo ([Fe₇MoS₉C]) could inform future '
                'catalyst design for lower-carbon agriculture and ammonia-based energy carriers.\n'
                '\n'
                "Estimating FeMoCo's ground-state electronic energies to chemical accuracy "
                '(1.6 mHa, about 1 kcal/mol) via quantum phase estimation requires deep circuits '
                'on the order of billions of fault-tolerant non-Clifford gates in published '
                'resource estimates. On uncorrected quantum hardware, noise corrupts fragile '
                'superpositions within microseconds. Topological quantum error correction—such as '
                "Kitaev's rotated surface code—encodes one logical qubit across a grid of noisy "
                'physical qubits. The $5M XPRIZE Quantum Applications competition (Wildcard '
                "registration closed in March 2026) and Unitary Foundation's Metriq registry frame the question "
                'this folio illustrates: under a phenomenological surface-code scaling law, how '
                'do gate error rate and code distance change the physical qubit count? In open '
                'research workflows, stabilizer simulators such as Stim and quantum chemistry '
                'packages such as PySCF sit upstream of resource models like '
                'P_L ≈ 0.03 (p_phys / p_th)^((d+1)/2).',
 'act2_analogy': 'Imagine weaving a patterned silk carpet during a sandstorm. Each physical qubit '
                 'acts like a single silk thread, and the physical gate error rate p_phys is the '
                 'rate at which sand grains snap threads. The threshold p_th marks the limit of the '
                 'loom: if threads snap faster than roughly one in a hundred per cycle '
                 '(p_phys ≥ 1%), repairs fall behind and the pattern frays. Below that threshold '
                 '(p_phys < p_th), grouping threads into a wider square tile of odd distance d '
                 'lets four-body stabilizer checks catch local breaks before they merge. A logical '
                 'error occurs only when an unbroken chain of (d+1)/2 faults spans the tile, so '
                 'widening d reduces the logical error rate P_L exponentially while total thread '
                 'count grows quadratically as 2 · N_tiles · d². Where this analogy stops: real '
                 'qubits suffer correlated amplitude and phase errors, leakage, and circuit-level '
                 'hook errors that are much richer than independent snapped threads.',
 'act2_plain_primer': 'Our interactive console exposes two parameters of this scaling model. The '
                      'first slider sets the Surface-Code Distance d across odd integers from 7 to '
                      '35. Widening the grid raises the minimum fault chain (d+1)/2 needed for a '
                      'logical error. At d = 27 and p_phys = 0.001, the model yields P_L = '
                      '3.00 × 10⁻¹⁶ per round across an illustrative layout of 294 logical tiles '
                      '(428,652 physical qubits), clearing the folio\'s 10⁻¹² per-round ceiling. '
                      'The second slider varies the Physical Gate Error Rate p_phys from 0.0005 to '
                      '0.012. Crossing the 1% threshold (p_th = 0.01)—either by dragging p_phys '
                      'above 0.010 or clicking [⚡ Counterfactual Axiom-Knockout (Boundary '
                      'Violation)]—flips the regime. Above threshold, larger grids accumulate noise '
                      'faster than stabilizers suppress it, and the readout switches to ALERT · '
                      'THRESHOLD COLLAPSE.',
 'distill_diagram_es': {
     'analogy_title': 'El tapiz de seda en la tormenta de arena',
     'analogy_sub': 'Puntadas entrelazadas reparan hilos rotos antes de cruzar la tesela',
     'force_a_title': 'Distancia del código de superficie d',
     'force_a_sub': 'Alarga exponencialmente la ruta mínima de fallo (d+1)/2',
     'force_b_title': 'Tasa de error físico de compuerta p_phys',
     'force_b_sub': 'Ruido de hardware compitiendo contra el umbral del 1% (p_th)',
     'threshold_title': 'Umbral tolerante a fallos del código de superficie',
     'threshold_eq': 'P_L = 0.03 · (p_phys / 0.01)^((d+1)/2)',
     'threshold_sub': 'Debajo de p_phys < 1% la supresión de errores es exponencial',
     'threshold_pass': 'Supresión exponencial: P_L = 3.00e-16; circuitos Toffoli sobreviven',
     'threshold_fail': 'Colapso de umbral: p_phys > 1% amplifica errores; la red se rompe',
 },
 'distill_diagram': {'analogy_title': 'The Sandstorm Silk Tapestry',
                     'analogy_sub': 'Interlocking stitches repair snapped threads before tears '
                                    'cross tile',
                     'force_a_title': 'Surface-Code Distance d',
                     'force_a_sub': 'Exponentially lengthens minimum fault path (d+1)/2 across the '
                                    'tile',
                     'force_b_title': 'Physical Gate Error Rate p_phys',
                     'force_b_sub': 'Hardware noise competing against the 1% stabilizer threshold '
                                    'p_th',
                     'threshold_title': 'Surface-Code Fault-Tolerant Threshold',
                     'threshold_eq': 'P_L = 0.03 · (p_phys / 0.01)^((d+1)/2)',
                     'threshold_sub': 'Sub-threshold p_phys < 1% yields exponential error '
                                      'suppression',
                     'threshold_pass': 'Exponential suppression: P_L = 3.00e-16; deep Toffoli '
                                       'circuits survive',
                     'threshold_fail': 'Threshold collapse: p_phys > 1% amplifies errors; lattice '
                                       'frays',
                     'caption': 'Visual Intuition Bridge Plate B.02-D: Below the 1% gate '
                                'threshold, expanding surface-code distance exponentially '
                                'suppresses logical errors to enable FeMoCo quantum simulation.'},
 'act2_deepening': 'The quantitative foundation of fault-tolerant quantum error correction rests '
                   'on statistical mechanics and topological homology. A rotated planar surface '
                   'code represents a single logical qubit using a two-dimensional grid of '
                   'physical qubits, alternating between X-type star operators and Z-type '
                   'plaquette operators. Because star and plaquette stabilizers commute locally, '
                   'syndrome measurements extract discrete error eigenvalues without disturbing '
                   'the encoded logical state. When physical gate errors occur with independent '
                   'probability p_phys below the threshold p_th ≈ 0.01, error chains behave like '
                   'domain walls in a two-dimensional random-plaquette Ising gauge model. '
                   'Minimum-weight perfect matching decoders (such as PyMatching) pair syndrome '
                   'defects when fault chains stay short; a logical failure occurs when an '
                   'undetected chain spans at least (d+1)/2 physical sites across the distance-d '
                   'lattice.\n'
                   '\n'
                   'Fowler et al. (2012) summarize this sub-threshold behavior with the '
                   'phenomenological scaling law P_L ≈ 0.03 (p_phys / p_th)^((d+1)/2). '
                   'Evaluating this expression at our worked-example inputs of d = 27 and '
                   'p_phys = 0.001 yields a suppression factor of (0.001 / 0.01)¹⁴ = 10⁻¹⁴, '
                   'giving P_L = 3.00 × 10⁻¹⁶ per syndrome extraction round. For the illustrative '
                   'tile layout used in this folio—114 data/routing tiles plus 180 magic-state '
                   'distillation factory tiles (N_tiles = 294, chosen as a worked example rather '
                   'than copied from Reiher et al. 2017)—each rotated tile uses 2d² physical '
                   'qubits, yielding a model footprint of Q_phys = 2 × 294 × 27² = 428,652 '
                   'physical qubits. At P_L = 3.00 × 10⁻¹⁶ per round, the model clears the '
                   '10⁻¹² per-round ceiling by more than three orders of magnitude; end-to-end '
                   'algorithm survival probability depends on total active-volume spacetime '
                   'tile-rounds, which this simplified formula does not simulate.',
 'act4_human_ai': 'Bridging fault-tolerant quantum error correction and practical catalytic '
                  'chemistry involves distinct open-source software layers. Quantum chemists use '
                  'ab-initio packages such as PySCF (pyscf/pyscf) to compute molecular orbital '
                  'integrals and evaluate active-space Hamiltonians for transition-metal clusters '
                  'like FeMoCo. Quantum architects separately use stabilizer simulators such as '
                  "Craig Gidney's Stim (quantumlib/Stim) to sample syndrome circuits and estimate "
                  'thresholds under realistic circuit-level noise models.\n'
                  '\n'
                  'In broader research, machine-learning decoders and automated compilers explore '
                  'magic-state factory layouts, lattice-surgery routing, and compressed tensor '
                  'representations (such as tensor hypercontraction) to reduce non-Clifford gate '
                  'counts, while formal verification projects investigate checking Clifford '
                  'identities in proof assistants such as Lean 4 (none of those external engines '
                  'are executed by this folio\'s Python script). Public benchmarks on Unitary '
                  "Foundation's Metriq.info registry make it possible to compare resource "
                  'assumptions openly so teams can test candidate hardware budgets rather than '
                  'relying on opaque estimates.',
 'act4_deepening': 'In quantum computing resource studies, omitted magic-state distillation '
                   'factories or unstated threshold assumptions can make qubit budgets look far '
                   'smaller than they are. To keep this worked example transparent and checkable, '
                   'Informatico pairs Folio B.02 with a small, zero-dependency Python script '
                   '(bounties/bounty_p1_surface_code_femoco.py) and an open SKILL.md companion.\n'
                   '\n'
                   'The script executes in milliseconds using Python standard-library arithmetic. '
                   'It does not run Stim, PySCF, PyMatching, Lean 4, or an active-space FeMoCo '
                   'Hamiltonian calculation. Instead, it evaluates Fowler et al. (2012)\'s '
                   'phenomenological formula P_L = 0.03 (p_phys / p_th)^((d+1)/2) alongside this '
                   'folio\'s illustrative tile count Q_phys = 2 × (n_data_tiles + n_factory_tiles) '
                   '× d² (default 114 data + 180 factory tiles). It rejects invalid inputs such as '
                   'even code distances or out-of-range probabilities, and checks three conditions: '
                   'sub-threshold operation (p_phys < p_th = 0.01), per-round error below the '
                   'folio\'s ceiling (P_L < 10⁻¹²), and nonzero distillation factory allocation '
                   '(n_factory_tiles ≥ 1). Running with --planted-defect exercises three failure '
                   'controls—at-threshold noise (p_phys = 0.01), shallow distance (d = 15, '
                   'P_L = 3.00 × 10⁻¹⁰), and omitted distillation factories (n_factory_tiles = 0)—'
                   'and exits non-zero only when all three fail as expected. That is a scripted '
                   'consistency check, not peer review.',
 'plain_es': 'Gran parte de la producción moderna de alimentos depende de fertilizantes nitrogenados sintéticos. Las plantas químicas fabrican este amoníaco mediante el proceso industrial Haber–Bosch, combinando nitrógeno e hidrógeno cerca de 450 grados Celsius y 200 atmósferas de presión, lo que genera alrededor de 1–2% de las emisiones globales de dióxido de carbono. En contraste, bacterias del suelo fijan nitrógeno a temperatura y presión ambiente usando un cofactor enzimático llamado FeMoCo. Los científicos no han podido imitar a la bacteria porque muchos electrones dentro de FeMoCo actúan en conjunto y su reacción completa sigue siendo muy difícil de calcular. En 2026, computadoras convencionales alcanzaron precisión química en la energía del estado base de un modelo muy estudiado; el camino de la reacción es una pregunta más difícil. Las computadoras cuánticas tolerantes a fallos podrían modelar esta química de forma nativa, pero el ruido ambiental degrada los qubits en microsegundos. El código de superficie agrupa qubits físicos en teselas lógicas que suprimen el error exponencialmente por debajo del umbral del 1%. Este simulador ilustra cómo cambian el error lógico y el conteo de qubits físicos al variar la distancia de código y el ruido de compuerta.',
 'deep_es': 'Este ejemplo desarrollado para FeMoCo ilustra el equilibrio entre la distancia '
            'topológica impar d y la tasa de error físico de compuerta p_phys. El modelo usa un '
            'diseño ilustrativo de 294 teselas lógicas (114 de datos y 180 de destilación de '
            'estados mágicos, elección propia de este folio y no tomada de Reiher et al. 2017). '
            'Bajo la ley fenomenológica de Fowler et al. (2012), P_L = 0.03 (p_phys / '
            'p_th)^((d+1)/2), la supresión exponencial requiere p_phys < p_th ≈ 0.01. Con '
            'd = 27 y p_phys = 0.001, la tasa de error por ciclo baja a 3.00 × 10⁻¹⁶, por debajo '
            'del techo de 10⁻¹² de este folio, con una huella de 428,652 qubits físicos '
            '(Q_phys = 2 · N_teselas · d²). Cruzar el 1% de error físico rompe el régimen '
            'sub-umbral.',
 'easy_history_title_en': 'How Human Pioneers Reached This Frontier: From Fertilizer Furnaces & Topological Loops to Stim & XPRIZE Quantum',
 'easy_history_title_es': 'Cómo los Pioneros Humanos Llegaron a Esta Frontera: De los Hornos de Fertilizante y los Lazos Topológicos a Stim y XPRIZE Quantum',
 'easy_history_en': "In 1909 Fritz Haber showed in the laboratory how to turn nitrogen from the air into ammonia. By 1913 Carl Bosch had made it work at factory scale. By one estimate, the fertilizer it makes now helps feed close to half the world's people (Erisman and colleagues, 2008). The industrial recipe needs pressures of 200 atmospheres and furnaces at 450 °C, and it burns vast quantities of fossil gas. Meanwhile, soil bacteria on the roots of clover and beans perform the same reaction at room temperature using a metallic enzyme cluster called FeMoCo ([Fe₇MoS₉C]). For decades, chemists have tried to model how FeMoCo splits the triple bond of nitrogen. The difficulty is its 54 interacting electrons, whose joint states span a space of dimension 2¹⁰⁸ ≈ 3.2 × 10³². In 2026 a classical calculation did estimate the ground-state energy of a widely studied FeMoCo model to chemical accuracy (Zhai and colleagues, 2026); the reaction pathway remains a harder question.\n\nTo simulate quantum chemistry natively, physicists turned to quantum computers and met a second obstacle: hardware fragility. A stray thermal vibration spoils a physical qubit in microseconds. In 1997 the Russian physicist Alexei Kitaev proposed stitching qubits into a topological checkerboard, so that errors are caught by neighborhood parity checks without peeking at the fragile quantum state. In 2012 Austin Fowler and colleagues found a threshold of 0.57% per step in their simulations and showed that below the threshold a wider surface code suppresses logical errors exponentially. This page's model uses a rounded threshold of 1%, which makes its numbers more optimistic than the paper's. In 2017 Markus Reiher and collaborators calculated the first concrete qubit budget for FeMoCo, and in 2021 Craig Gidney released Stim, which made it possible to test millions of syndrome cycles in seconds and is now widely used in open quantum error-correction work.",
 'easy_history_es': 'En 1909, Fritz Haber mostró en el laboratorio cómo convertir el nitrógeno del aire en amoníaco. En 1913, Carl Bosch ya lo había llevado a escala industrial. Según una estimación, el fertilizante que produce ayuda hoy a alimentar a casi la mitad de la población mundial (Erisman y colaboradores, 2008). La receta industrial exige presiones de 200 atmósferas y hornos a 450 °C, y quema enormes volúmenes de gas natural. Mientras tanto, bacterias del suelo en las raíces del trébol y del frijol realizan la misma reacción a temperatura ambiente con un cúmulo metálico llamado FeMoCo ([Fe₇MoS₉C]). Durante décadas, los químicos han intentado simular cómo FeMoCo rompe el triple enlace del nitrógeno. La dificultad son sus 54 electrones en interacción, cuyos estados conjuntos ocupan un espacio de dimensión 2¹⁰⁸ ≈ 3.2 × 10³². En 2026, un cálculo clásico sí estimó con precisión química la energía del estado base de un modelo de FeMoCo muy estudiado (Zhai y colaboradores, 2026); la ruta de la reacción sigue siendo una pregunta más difícil.\n\nPara simular la química cuántica de forma nativa, los físicos recurrieron a las computadoras cuánticas y se toparon con un segundo obstáculo: la fragilidad del hardware. Cualquier vibración térmica arruina un qubit físico en microsegundos. En 1997, el físico ruso Alexei Kitaev propuso tejer los qubits en un tablero topológico, para detectar errores con controles de paridad entre vecinos sin mirar el frágil estado cuántico. En 2012, Austin Fowler y sus colegas encontraron en sus simulaciones un umbral de 0.57% por paso y mostraron que, por debajo del umbral, un código de superficie más ancho reduce el error lógico de forma exponencial. El modelo de esta página usa un umbral redondeado de 1%, lo que vuelve sus números más optimistas que los del artículo. En 2017, Markus Reiher y su equipo calcularon el primer presupuesto concreto de qubits para FeMoCo, y en 2021 Craig Gidney publicó Stim, que permite probar millones de ciclos de síndrome en segundos y hoy se usa mucho en el trabajo abierto de corrección cuántica de errores.',
 'history_milestones': [{'year': '1997',
                         'who_en': 'Alexei Kitaev',
                         'who_es': 'Alexei Kitaev',
                         'title_en': 'Topological Toric & Surface Codes',
                         'title_es': 'Códigos Topológicos Tóricos y de Superficie',
                         'summary_en': 'Encodes logical qubits non-locally across a 2D lattice of '
                                       'commuting four-body X and Z stabilizers.',
                         'summary_es': 'Codifica qubits lógicos de forma no local en una red 2D de '
                                       'estabilizadores conmutativos X y Z de cuatro cuerpos.',
                         'roadblock_en': 'Requires high-rate syndrome extraction circuits without '
                                         'spreading hook errors across tiles.',
                         'roadblock_es': 'Requiere circuitos rápidos de extracción de síndromes sin '
                                         'propagar errores de gancho entre teselas.'},
                        {'year': '2012',
                         'who_en': 'Austin Fowler, John Martinis & Colleagues',
                         'who_es': 'Austin Fowler, John Martinis y Colegas',
                         'title_en': 'The Surface-Code Threshold & Magic States',
                         'title_es': 'El Umbral del Código de Superficie y las Fábricas de Estados Mágicos',
                         'summary_en': 'Reports a threshold of 0.57% in simulations and the P_L = 0.03 '
                                       '(p_phys / p_th)^((d+1)/2) scaling with 15-to-1 T-factories.',
                         'summary_es': 'Reporta un umbral de 0.57% en sus simulaciones y la ley P_L = 0.03 (p_phys / '
                                       'p_th)^((d+1)/2) con fábricas 15 a 1 de compuertas T.',
                         'roadblock_en': 'Distillation factories dominate total physical qubit '
                                         'footprint for deep chemistry circuits.',
                         'roadblock_es': 'Las fábricas de destilación dominan la huella total de '
                                         'qubits físicos en circuitos químicos profundos.'},
                        {'year': '2017',
                         'who_en': 'Markus Reiher, Matthias Troyer & Krysta Svore',
                         'who_es': 'Markus Reiher, Matthias Troyer y Krysta Svore',
                         'title_en': 'First Fault-Tolerant FeMoCo Resource Estimate',
                         'title_es': 'Primera Estimación Tolerante a Fallos para FeMoCo',
                         'summary_en': 'Maps nitrogenase [Fe₇MoS₉C] active-space Quantum Phase '
                                       'Estimation into concrete logical Toffoli and qubit budgets.',
                         'summary_es': 'Traduce la Estimación de Fase Cuántica del espacio activo '
                                       'de [Fe₇MoS₉C] en presupuestos concretos de Toffolis y qubits.',
                         'roadblock_en': 'Initial Trotter decompositions needed over 10¹⁴ gates '
                                         'before tensor hypercontraction (THC).',
                         'roadblock_es': 'Las primeras descomposiciones de Trotter exigían más de '
                                         '10¹⁴ compuertas antes de la hipercontracción tensorial.'},
                        {'year': '2021',
                         'who_en': 'Craig Gidney & Qiming Sun',
                         'who_es': 'Craig Gidney y Qiming Sun',
                         'title_en': 'Stim Megahertz QEC & PySCF Integrals',
                         'title_es': 'Simulación Megahertz en Stim e Integrales en PySCF',
                         'summary_en': 'Stim samples stabilizer syndromes at megahertz speeds '
                                       'while PySCF computes open-shell active-space Hamiltonians.',
                         'summary_es': 'Stim muestrea síndromes estabilizadores a velocidad de '
                                       'megahertz mientras PySCF calcula hamiltonianos de espacio activo.',
                         'roadblock_en': 'Bridging ab-initio orbital integrals to active-volume '
                                         'lattice surgery remained fragmented.',
                         'roadblock_es': 'Conectar las integrales orbitales ab-initio con la '
                                         'cirugía de red de volumen activo seguía fragmentado.'},
                        {'year': '2024–2026',
                         'who_en': 'XPRIZE Quantum Applications & Unitary Foundation',
                         'who_es': 'XPRIZE Quantum Applications y Unitary Foundation',
                         'title_en': 'Standardized Open Resource Benchmarks',
                         'title_es': 'Estándares Abiertos de Recursos Tolerantes a Fallos',
                         'summary_en': 'This folio\'s worked example: sub-threshold d = 27 (P_L = 3 × 10⁻¹⁶, 428,652 qubits) for a 54-electron FeMoCo model; a worked example, not a prize result.',
                         'summary_es': 'Ejemplo desarrollado de este folio: régimen d = 27 (P_L = 3 × 10⁻¹⁶, 428,652 qubits) para un modelo de FeMoCo de 54 electrones; un ejemplo desarrollado, no un resultado de premio.',
                         'roadblock_en': 'Physical quantum processors must still scale from ~10³ '
                                         'to 4.3 × 10⁵ sub-threshold qubits.',
                         'roadblock_es': 'Los procesadores cuánticos físicos aún deben escalar de '
                                         '~10³ a 4.3 × 10⁵ qubits bajo el umbral.'}],
 'toy_model_title_en': 'Try It in Your Head in 20 Seconds: How Distance d Crushes Quantum Noise',
 'toy_model_title_es': 'Pruébalo en tu Cabeza en 20 Segundos: Cómo la Distancia d Aplasta el Ruido '
                       'Cuántico',
 'toy_model_en': 'Suppose a physical qubit flips by mistake once every thousand steps (p_phys = '
                 '0.001), which is 10 times cleaner than the 1% surface-code threshold (p_th = '
                 '0.01). That gives a suppression ratio of p_phys / p_th = 0.001 / 0.01 = '
                 '0.10 (one-tenth). Now watch what happens when we weave a small distance d = 3 '
                 'patch: an error chain needs (3 + 1) / 2 = 2 simultaneous steps to fool the patch, '
                 'so the logical error drops to 0.03 × (0.10)² = 3 × 10⁻⁴. Widen the patch to d = '
                 '7, and it needs (7 + 1) / 2 = 4 steps: 0.03 × (0.10)⁴ = 3 × 10⁻⁶. At our worked '
                 'example of d = 27, it needs (27 + 1) / 2 = 14 steps, pushing the error to 0.03 × '
                 '10⁻¹⁴ = 3.00 × 10⁻¹⁶ per cycle across 2 × 294 × 27² = 428,652 physical qubits.',
 'toy_model_es': 'Supón que un qubit físico falla una vez cada mil operaciones (p_phys = 0.001), es '
                 'decir, 10 veces más limpio que el umbral del 1% del código de superficie (p_th = '
                 '0.01). Eso da una razón de supresión de p_phys / p_th = 0.001 / 0.01 = '
                 '0.10 (un décimo). Ahora mira qué ocurre al tejer un parche pequeño de distancia '
                 'd = 3: una cadena de error necesita (3 + 1) / 2 = 2 fallos simultáneos para '
                 'engañar al parche, bajando el error lógico a 0.03 × (0.10)² = 3 × 10⁻⁴. Con d = '
                 '7, necesita (7 + 1) / 2 = 4 fallos: 0.03 × (0.10)⁴ = 3 × 10⁻⁶. En nuestro ejemplo '
                 'con d = 27, exige (27 + 1) / 2 = 14 pasos, reduciendo el error a 0.03 '
                 '× 10⁻¹⁴ = 3.00 × 10⁻¹⁶ por ciclo usando 2 × 294 × 27² = 428,652 qubits físicos.',
 'act1_dropcap_es': 'Una planta de fertilizantes fabrica amoníaco al forzar la unión de nitrógeno e hidrógeno cerca de 450 °C y 200 atmósferas. Las bacterias en las raíces del trébol y del frijol hacen la misma reacción a temperatura ambiente, con un cúmulo enzimático llamado FeMoCo. Los químicos quieren saber cómo lo logra, y el cálculo es muy difícil porque 54 de sus electrones actúan en conjunto. En 2026, computadoras convencionales sí alcanzaron precisión química en la energía del estado base de un modelo de FeMoCo muy estudiado; el camino de la reacción es una pregunta más difícil. Una computadora cuántica podría modelar esa química de forma nativa, pero solo si su corrección de errores aguanta miles de millones de pasos. Por eso esta página hace una pregunta práctica: ¿cuántos qubits físicos costaría esa protección?',
 'act1_body_es': '¿Por qué FeMoCo ([Fe₇MoS₉C]) es tan difícil para las computadoras clásicas? Sus átomos de hierro y molibdeno de capa d abierta comparten 54 electrones fuertemente correlacionados en 54 orbitales espaciales (108 espín-orbitales), inmersos en un espacio de Fock de 108 qubits de dimensión 2¹⁰⁸ ≈ 3.2 × 10³² donde la teoría del funcional de la densidad de referencia única y las aproximaciones de orden bajo no son confiables. El resultado clásico de 2026 es la estimación de Zhai et al. (DOI 10.1126/sciadv.aeg7106) de la energía del estado base de un modelo de FeMoCo muy estudiado, con precisión química. La Estimación de Fase Cuántica (QPE) y la codificación por bloques qubitizada pueden resolver la energía del espacio activo de FeMoCo con precisión química (1.6 mHa = 1 kcal/mol) en tiempo polinomial, pero solo si cada compuerta lógica sobrevive a miles de millones de ciclos de extracción de síndromes sin un solo error lógico de inversión de bit o de fase. La competencia XPRIZE Quantum Applications de 5 millones de dólares (en evaluación de finalistas; el registro Wildcard cerró en marzo de 2026 y sus finalistas se anunciaron en mayo de 2026) retó a los investigadores a producir estimaciones rigurosas de recursos tolerantes a fallos para problemas de alto impacto ambiental, mientras que el registro abierto Metriq.info y las microbecas continuas de Unitary Foundation impulsan los bancos de pruebas de código abierto construidos sobre el simulador estabilizador de megahertz de Craig Gidney (quantumlib/Stim) y el motor de química cuántica ab-initio de Qiming Sun (pyscf/pyscf).',
 'act1_stakes_es': 'Reemplazar la síntesis industrial de amoníaco Haber–Bosch de alta temperatura por '
                   'fijación catalítica a temperatura ambiente es un objetivo de largo plazo en '
                   'ingeniería química. Las plantas industriales operan cerca de 450 °C y 200 '
                   'atmósferas y generan alrededor de 1–2% de las emisiones globales de dióxido '
                   'de carbono. Aclarar la ruta electrónica de reacción del cofactor de '
                   'hierro-molibdeno FeMoCo ([Fe₇MoS₉C]) podría orientar futuros catalizadores para '
                   'una agricultura con menor huella de carbono y portadores de energía basados en '
                   'amoníaco.\n'
                   '\n'
                   'Estimar las energías electrónicas de FeMoCo con precisión química (1.6 mHa, '
                   'cerca de 1 kcal/mol) mediante estimación de fase cuántica exige circuitos '
                   'profundos del orden de miles de millones de compuertas no-Clifford en las '
                   'estimaciones publicadas. En procesadores sin corrección, el ruido destruye las '
                   'superposiciones cuánticas en microsegundos. La corrección topológica mediante '
                   'el código de superficie rotado de Kitaev codifica un qubit lógico sobre una '
                   'cuadrícula de qubits físicos ruidosos. La competencia XPRIZE Quantum '
                   'Applications de 5 millones de dólares (el registro Wildcard cerró en marzo de '
                   '2026) y el registro abierto Metriq de Unitary Foundation enmarcan la pregunta '
                   'que este folio ilustra: bajo una ley fenomenológica de escalamiento, ¿cómo '
                   'cambian la tasa de error y la distancia el conteo de qubits físicos? En flujos '
                   'de investigación abiertos, simuladores estabilizadores como Stim y paquetes de '
                   'química cuántica como PySCF anteceden a modelos de recursos como '
                   'P_L ≈ 0.03 (p_phys / p_th)^((d+1)/2).',
 'pullquote_es': 'En el modelo ilustrativo de esta página, 428,652 qubits físicos bastan para mantener a raya los errores cuando cada compuerta falla una vez cada mil intentos.',
 'act1_title_es': 'Acto I — Un horno, una bacteria del suelo y una enzima',
 'act2_intuition_es': 'Un código de superficie plano rotado de distancia impar d dispone 2d² qubits '
                      'físicos sobre un tablero de ajedrez de estabilizadores de cuatro cuerpos '
                      'tipo X y tipo Z. En el régimen sub-umbral (p_phys < p_th ≈ 0.01), un '
                      'decodificador de acoplamiento perfecto de peso mínimo (como PyMatching) '
                      'empareja las cadenas cortas de errores menores que (d+1)/2, y la tasa de '
                      'error lógico por ciclo escala aproximadamente como '
                      'P_L ≈ 0.03 (p_phys / p_th)^((d+1)/2).',
 'act2_analogy_es': 'Imagina tejer una alfombra de seda con un patrón geométrico durante una '
                    'tormenta de arena. Cada qubit físico actúa como un hilo de seda individual y '
                    'el ruido físico de compuerta p_phys es el ritmo al que los granos de arena '
                    'rompen hilos. El umbral crítico p_th marca el límite del telar: si se rompe '
                    'más de un hilo de cada cien por ciclo (p_phys ≥ 1%), las reparaciones se '
                    'quedan atrás y el patrón se deshilacha. Por debajo de ese umbral '
                    '(p_phys < p_th), agrupar los hilos en una tesela cuadrada de distancia impar d '
                    'permite que las puntadas estabilizadoras de cuatro cuerpos detecten roturas '
                    'locales antes de que se conecten. Solo ocurre un error lógico cuando una '
                    'cadena ininterrumpida de (d+1)/2 fallos cruza toda la tesela, por lo que '
                    'ampliar d reduce P_L de forma exponencial mientras el total de hilos crece '
                    'cuadráticamente como 2 · N_tiles · d². Dónde termina esta analogía: los qubits '
                    'reales sufren errores correlacionados de amplitud y fase, fugas fuera del '
                    'subespacio computacional y errores de gancho a nivel de circuito, mucho más '
                    'complejos que hilos rotos independientes.',
 'act2_plain_primer_es': 'Nuestra consola interactiva expone dos parámetros de este modelo de '
                         'escalamiento. El primer control ajusta la Distancia del Código de '
                         'Superficie d sobre enteros impares de 7 a 35. Al ensanchar la cuadrícula '
                         'aumenta la cadena mínima de fallos (d+1)/2 necesaria para producir un '
                         'error lógico. En d = 27 y p_phys = 0.001, el modelo arroja P_L = '
                         '3.00 × 10⁻¹⁶ por ciclo sobre un diseño ilustrativo de 294 teselas '
                         'lógicas (428,652 qubits físicos), por debajo del techo de 10⁻¹² de este '
                         'folio. El segundo control varía la Tasa de Error Físico de Compuerta '
                         'p_phys de 0.0005 a 0.012. Cruzar el umbral del 1% (p_th = 0.01)—ya sea '
                         'arrastrando p_phys por encima de 0.010 o pulsando [⚡ Supresión '
                         'Contrafactual de Axiomas (Violación de Umbral)]—invierte el régimen: por '
                         'encima del umbral, las cuadrículas mayores acumulan más ruido del que '
                         'suprimen y la lectura cambia a ALERT · THRESHOLD COLLAPSE.',
 'act2_deepening_es': 'El fundamento cuantitativo de la corrección de errores cuánticos tolerante '
                      'a fallos descansa sobre la mecánica estadística y la homología topológica. '
                      'Un código de superficie plano rotado representa un solo qubit lógico '
                      'mediante una cuadrícula bidimensional de qubits físicos que alterna entre '
                      'operadores estrella de tipo X y operadores plaqueta de tipo Z. Debido a que '
                      'los estabilizadores estrella y plaqueta conmutan localmente, las mediciones '
                      'de síndrome extraen valores propios discretos de error sin perturbar el '
                      'estado lógico codificado. Cuando los errores físicos de compuerta ocurren '
                      'con probabilidad independiente p_phys por debajo del umbral p_th ≈ 0.01, las '
                      'cadenas de error se comportan como paredes de dominio en un modelo calibre '
                      'de Ising bidimensional de plaquetas aleatorias. Los decodificadores de '
                      'acoplamiento perfecto de peso mínimo (como PyMatching) emparejan las cadenas '
                      'cortas de fallos; un error lógico ocurre cuando una cadena no detectada '
                      'abarca al menos (d+1)/2 sitios físicos a través de la red de distancia d.\n'
                      '\n'
                      'Fowler et al. (2012) resumen este comportamiento sub-umbral mediante la ley '
                      'fenomenológica P_L ≈ 0.03 (p_phys / p_th)^((d+1)/2). Evaluar esta expresión '
                      'en nuestro ejemplo desarrollado de d = 27 y p_phys = 0.001 da un factor de '
                      'supresión de (0.001 / 0.01)¹⁴ = 10⁻¹⁴, arrojando P_L = 3.00 × 10⁻¹⁶ por '
                      'ronda de extracción de síndrome. Para el diseño ilustrativo de teselas de '
                      'este folio—114 teselas de datos/enrutamiento más 180 teselas de destilación '
                      'de estados mágicos (N_tiles = 294, elección ilustrativa propia y no tomada '
                      'de Reiher et al. 2017)—cada tesela rotada usa 2d² qubits físicos, dando '
                      'una huella de modelo de Q_phys = 2 × 294 × 27² = 428,652 qubits físicos. '
                      'Con P_L = 3.00 × 10⁻¹⁶ por ronda, el modelo queda más de tres órdenes de '
                      'magnitud por debajo del techo de 10⁻¹² por ronda; la probabilidad total de '
                      'supervivencia del algoritmo depende del volumen espacio-temporal total de '
                      'teselas y rondas, que esta fórmula simplificada no simula.',
 'act4_human_ai_es': 'Conectar la corrección de errores cuánticos tolerante a fallos con la '
                     'catálisis química práctica involucra capas distintas de software abierto. '
                     'Los químicos cuánticos usan paquetes ab-initio como PySCF (pyscf/pyscf) para '
                     'calcular integrales de orbitales moleculares y evaluar hamiltonianos de '
                     'espacio activo en cúmulos de metales de transición como FeMoCo. Por su parte, '
                     'los arquitectos cuánticos utilizan simuladores estabilizadores como Stim de '
                     'Craig Gidney (quantumlib/Stim) para muestrear circuitos de síndrome y estimar '
                     'umbrales bajo modelos de ruido a nivel de circuito.\n'
                     '\n'
                     'En la investigación más amplia, decodificadores de aprendizaje automático y '
                     'compiladores exploran arreglos de fábricas de estados mágicos, enrutamiento '
                     'de cirugía de red y compresiones tensoriales (como hipercontracción '
                     'tensorial) para reducir el conteo de compuertas no-Clifford, mientras '
                     'proyectos de verificación formal estudian comprobar identidades de Clifford '
                     'en asistentes como Lean 4 (ninguno de estos motores externos se ejecuta en el '
                     'script en Python de este folio). Los registros públicos como Metriq.info de '
                     'Unitary Foundation permiten comparar supuestos de recursos de forma abierta '
                     'para estimar y poner a prueba presupuestos candidatos de hardware en lugar '
                     'de depender de cifras opacas.',
 'act4_deepening_es': 'En los estudios de recursos de computación cuántica, omitir las fábricas de '
                      'destilación de estados mágicos o dejar implícitos los supuestos de umbral '
                      'puede hacer que los presupuestos de qubits parezcan mucho menores de lo que '
                      'son. Para mantener este ejemplo desarrollado transparente y comprobable, '
                      'Informatico acompaña el Folio B.02 con un script pequeño en Python sin '
                      'dependencias externas (bounties/bounty_p1_surface_code_femoco.py) y un '
                      'acompañante abierto SKILL.md.\n'
                      '\n'
                      'El script se ejecuta en milisegundos con aritmética de la biblioteca '
                      'estándar. No ejecuta Stim, PySCF, PyMatching, Lean 4 ni un cálculo del '
                      'hamiltoniano de espacio activo de FeMoCo. En su lugar, evalúa la fórmula '
                      'fenomenológica de Fowler et al. (2012) P_L = 0.03 (p_phys / '
                      'p_th)^((d+1)/2) junto con el conteo ilustrativo de teselas de este folio '
                      'Q_phys = 2 × (n_data_tiles + n_factory_tiles) × d² (por defecto 114 de '
                      'datos + 180 de destilación). Rechaza entradas inválidas como distancias '
                      'pares o probabilidades fuera de rango y comprueba tres condiciones: '
                      'operación sub-umbral (p_phys < p_th = 0.01), error por ronda por debajo del '
                      'techo del folio (P_L < 10⁻¹²) y asignación no nula de fábricas de '
                      'destilación (n_factory_tiles ≥ 1). Ejecutarlo con --planted-defect ejercita '
                      'tres controles de fallo—ruido en el umbral (p_phys = 0.01), distancia '
                      'insuficiente (d = 15, P_L = 3.00 × 10⁻¹⁰) y fábricas omitidas '
                      '(n_factory_tiles = 0)—y sale con código distinto de cero solo si los tres '
                      'fallan según lo previsto. Es una comprobación por script, no revisión por '
                      'pares.',
 'sidenote_1_es': {'kicker': 'NOTA AL MARGEN B.02-A · TRANSICIÓN DE FASE DEL UMBRAL',
                   'body': 'Arrastrar p_phys a través de p_th = 0.01 en el banco de pruebas '
                           'dispara la transición de desorden de mecánica estadística del modelo '
                           'calibre de plaquetas aleatorias: las cadenas de error percolan por toda '
                           'la red.'},
 'sidenote_2_es': {'kicker': 'NOTA AL MARGEN B.02-B · POR QUÉ FEMOCO IMPORTA PARA EL CLIMA',
                   'body': 'Reemplazar el reformado con vapor Haber–Bosch de alta temperatura por '
                           'fijación catalítica de nitrógeno a temperatura ambiente apunta '
                           'aproximadamente a 1–2% de las emisiones globales antropogénicas de '
                           'CO₂.'},
 'walkthrough_es': ['Verifica el punto de referencia en d = 27 y p_phys = 0.0010: P_L = '
                    '3.00 × 10⁻¹⁶ por ronda de síndrome y Q_phys = 428,652 qubits físicos '
                    '(PASS).',
                    'Reduce la Distancia del Código d de 27 a 15 con p_phys = 0.0010: observa cómo '
                    'Q_phys baja a 132,300 qubits mientras P_L sube a 3.00 × 10⁻¹⁰, fallando el '
                    'techo por ronda de 10⁻¹².',
                    'Arrastra p_phys por encima de 0.0100 (o pulsa [⚡ Supresión Contrafactual de '
                    'Axiomas (Violación de Umbral)]): observa cómo el modelo cruza el umbral del '
                    '1% y pasa a ALERT · THRESHOLD COLLAPSE.'],
 'steps_es': ['Etapa 1: Marco de Espacio Activo (Contexto Externo PySCF) — En flujos de estructura '
              'electrónica, paquetes como PySCF extraen las integrales del espacio activo de 54 '
              'electrones y 54 orbitales de FeMoCo para operadores qubitizados (no ejecutado por '
              'el script en Python de este folio).',
              'Etapa 2: Contexto de Escalamiento de Umbral (Stim / Modelo de Fowler) — Los '
              'simuladores estabilizadores como Stim muestrean circuitos de síndrome; este script '
              'evalúa la razón (p_phys / p_th) de la fórmula de Fowler et al. (2012), que vale 0.10 en p_phys = 10⁻³ con el umbral redondeado de esta página, p_th = 10⁻² (el artículo reporta 0.57%).',
              'Etapa 3: Selección de Distancia de Código para Circuitos Profundos — Elige la '
              'distancia impar d = 27 para que el exponente (d+1)/2 = 14 lleve P_L = 0.03 × '
              '10⁻¹⁴ = 3.00 × 10⁻¹⁶ por debajo del techo por ronda de 10⁻¹² de este folio.',
              'Etapa 4: Huella Ilustrativa de Teselas y Estados Mágicos — Suma las 114 teselas de '
              'datos/enrutamiento y 180 teselas de destilación elegidas como ejemplo ilustrativo '
              'en este folio (294 teselas × 2d² = 428,652 qubits físicos).'],
 'rules_es': ['Invariante de Supresión Sub-Umbral: En este modelo de escalamiento, la supresión '
              'exponencial al aumentar la distancia impar d requiere p_phys < p_th = 0.01; con '
              'p_phys ≥ p_th, ampliar la red incumple la condición sub-umbral.',
              'Techo de Error por Ronda: El ejemplo desarrollado de este folio exige un error '
              'lógico por ronda P_L < 10⁻¹²; con p_phys = 0.001 y d = 27, P_L = 3.00 × 10⁻¹⁶ '
              'supera el techo por más de tres órdenes de magnitud.',
              'Conservación de la Huella de Qubits Físicos: Con n_data_tiles ≥ 1 y '
              'n_factory_tiles ≥ 1, el total de qubits físicos escala como Q_phys = 2 × '
              '(n_data_tiles + n_factory_tiles) × d² = 2 × 294 × 27² = 428,652 en el diseño de '
              'referencia.'],
 't0_t1_certified_es': ['Modelo sin dependencias de escalamiento de código de superficie y huella '
                        'ilustrativa de teselas en bounties/bounty_p1_surface_code_femoco.py '
                        '(tiempo de ejecución < 0.05 s), con validación de entradas y controles '
                        'negativos --planted-defect.',
                        'Evalúa la fórmula fenomenológica de Fowler et al. (2012) P_L = 0.03 '
                        '(p_phys / p_th)^((d+1)/2) y Q_phys = 2 (N_data + N_factory) d²; el '
                        'diseño de 114 + 180 teselas es una elección ilustrativa de este folio, no '
                        'una cifra tomada de Reiher et al. (2017). El script no ejecuta Stim, '
                        'PySCF, PyMatching ni Lean 4.',
                        'Adecuado como ejemplo educativo abierto de estimación de recursos, por ejemplo para el registro Metriq.info de Unitary Foundation.'],
 't2_t3_open_horizon_es': ['XPRIZE Quantum Applications (bolsa de $5M; el registro Wildcard cerró en marzo de 2026): '
                           'Solo los 12 finalistas de Fase I y Wildcard '
                           'continúan en competencia; este folio permanece como estudio de referencia.',
                           'Rutas abiertas vigentes: Postular a las microbecas continuas de Unitary '
                           'Foundation (hasta $4,000 USD en unitary.foundation/grants/), registrar '
                           'bancos reproducibles en metriq.info o colaborar en PRs en quantumlib/Stim '
                           'y pyscf/pyscf (la edición unitaryHACK 2026 concluyó del 3 al 17 de junio de 2026).']}
