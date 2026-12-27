#!/usr/bin/env python3
"""Folio P.11 (PHYSICS): Fault-Tolerant Quantum Computing & Clean Nitrogen Fixation: Surface-Code Stabilizers, Non-Abelian Anyon Braiding & FeMoCo Catalysis."""
from __future__ import annotations

SLUG = 'p11'

PILLAR = 'physics'

FOLIO = {'folio_id': 'P.11',
 'slug': 'p11',
 'pillar': 'physics',
 'category_code': 'P',
 'parent_folios': ['P.05', 'P.10'],
 'lineage_mode': 'CONTINUATION · Continues P.05 WKB Quantum Tunneling & P.10 Topological Chern '
                 'Invariants',
 'title': 'Fault-Tolerant Quantum Computing & Clean Nitrogen Fixation: Surface-Code Stabilizers, '
          'Non-Abelian Anyon Braiding & FeMoCo Catalysis',
 'subtitle': "Continuing Folio P.05's quantum tunneling and P.10's topological invariants: how "
             'surface-code parity checks in Stim, non-Abelian Majorana braiding, and PySCF '
             'active-space quantum simulation could one day inform the search for '
             'ambient-temperature nitrogen fertilizer without fossil-fuel steam reforming.',
 'date_published': '2026-11-07',
 'date_redated': '2026-11-07',
 'current_edition': 'REV 1.0',
 'status_badge': 'QUANTUM QEC & FEMOCO · REV 1.0',
 'primary_kernel': 'skills/physics/p11/verify_p11_surface_code_femoco.py',
 'kernel_verdict': 'Checked against stdlib rotated-stabilizer & threshold script',
 'kernel_verdict_es': 'Comprobado con el script stdlib de estabilizadores rotados y umbral',
 'governing_law': 'p_L ≈ 0.03 (p / p_th)^((d+1)/2) · [A_s, B_p] = 0 · H_FeMoCo |Ψ_0⟩ = E_0 |Ψ_0⟩',
 'governing_law_latex': r"p_L \approx 0.03 \left(\frac{p}{p_{\mathrm{th}}}\right)^{(d+1)/2}, \quad [A_s, B_p] = 0, \\ H_{\mathrm{FeMoCo}} |\Psi_0\rangle = E_0 |\Psi_0\rangle",
 'colophon': {'identifier': 'P.11 · Surface-Code Quantum Error Correction & FeMoCo Catalysis · '
                            'Stim / PySCF',
              'kernels': 'Rotated Surface-Code Stabilizers [A_s, B_p] = 0 (728 Checks at d = 27) · '
                         'Model Threshold p_th = 1% (Fowler 2012: 0.57%)',
              'benchmarks': 'd = 27 · p_phys = 0.001 ⇒ p_L = 3.0 × 10⁻¹⁶/cycle · 2d² = 1,458 '
                            '(bare patch 2d² − 1 = 1,457) · ΔE_FeMoCo ≤ 1.0 kcal/mol target',
              'bridge': 'Continues P.05/P.10 · Choir Harmony Error Detection & Stabilizer '
                        'Topology ↔ Clean Nitrogen Fixation'},
 'sliders': [{'label': 'Surface-Code Distance (d_code)',
              'min': 5,
              'max': 31,
              'step': 2,
              'value': 27,
              'unit': 'd = '},
             {'label': 'Physical Two-Qubit Gate Error (p_phys)',
              'min': 0.0005,
              'max': 0.015,
              'step': 0.0005,
              'value': 0.001,
              'unit': 'p = '}],
 'steps': ["Stage 1 (The Classical Memory Wall in FeMoCo): Nitrogenase's iron-molybdenum cofactor "
           'FeMoCo ([Fe7MoS9C]) couples correlated d-orbital electrons whose full active-space '
           'state vector may outgrow classical supercomputer RAM in direct wave-function simulations.',
           'Stage 2 (Rotated Stabilizers & GF(2) Rank, Continuing P.10): A distance-27 rotated '
           'surface-code patch places 729 data qubits and 728 commuting X/Z checks ([A_s, B_p] = 0, '
           'bare patch 2d² − 1 = 1,457; rounded tile estimate 2d² = 1,458) around 1 logical qubit.',
           'Stage 3 (Exponential Suppression Below Model p_th = 1%): Under the illustrative '
           'p_L = 0.03 (p / p_th)^((d+1)/2) simulation model (Fowler et al. 2012 estimate p_th '
           'about 0.57%), p = 0.001 at d = 27 gives p_L = 3.0 × 10⁻¹⁶; above 0.01 larger d may amplify error.',
           'Stage 4 (Proposed FeMoCo QPE Resource Target): Resource estimates ask how logical data '
           'tiles and magic-state factories paired with PySCF Hamiltonians could one day target '
           '≤ 1.0 kcal/mol chemical accuracy (fixed target readout; not yet run as a quantum simulation).'],
 'readouts': [{'label': 'Logical Error per Cycle (p_L)', 'value': '3.0 × 10⁻¹⁶ (Fault-Tolerant)'},
              {'label': 'Physical Qubits per Logical (2d²)', 'value': '1,458 Physical / Logical'},
              {'label': 'FeMoCo Active-Space Precision', 'value': '≤ 1.0 kcal/mol (Target, Not Run)'},
              {'label': 'WEF Clean Fertilizer Verdict', 'value': 'RESOURCE ESTIMATE ONLY'}],
 'spec_plate': {'division': 'QUANTUM ERROR CORRECTION / TOPOLOGICAL STABILIZER CODES / STIM & '
                            'PYSCF',
                'title': 'Rotated Surface-Code Resource Model for FeMoCo Quantum Phase Estimation '
                         '(Explanatory Model)',
                'body': 'Explanatory resource model, not an executed quantum simulation: '
                        'distance-27 rotated planar stabilizer lattice (2d² − 1 = 1,457 bare '
                        'patch; 2d² = 1,458 tile unit) framing active-space QPE budgets for '
                        '[Fe7MoS9C].',
                'meta': 'Fowler et al. (2012) DOI 10.1103/PhysRevA.86.032324 & Reiher et al. '
                        '(2017) DOI 10.1073/pnas.1619152114'},
 'sidenote_1': {'kicker': 'SIDENOTE P.11-A · ROTATED PATCH (2d² − 1) VS. TILE UNIT (2d²)',
                'body': 'A single odd-distance rotated planar patch holds d² data qubits and '
                        'd² − 1 syndrome ancillas (2d² − 1 = 1,457 at d = 27); resource tables '
                        'round each tile to 2d² = 1,458 to include one routing/corner slot.'},
 'sidenote_2': {'kicker': 'SIDENOTE P.11-B · OPEN-SOURCE QUANTUM ECOSYSTEM · STIM & PYSCF',
                'body': 'Researchers rehearse stabilizer syndrome rounds on laptops with Craig '
                        "Gidney's quantumlib/Stim and build active-space molecular integrals in "
                        'pyscf/pyscf before any large fault-tolerant machine exists.'},
 'skill': {'filename': 'quantum-surface-code-femoco-SKILL.md',
           'name': 'quantum-surface-code-femoco',
           'description': 'AI-agnostic quantum physics skill for rotated planar surface-code '
                          'stabilizer simulations, threshold scaling estimates, and FeMoCo '
                          'resource-estimate caveats.',
           'rules': ['Check on the d x d rotated planar grid (odd d) that all (d^2 - 1)/2 X-star '
                     'and (d^2 - 1)/2 Z-plaquette stabilizers commute pairwise ([A_s, B_p] = 0) '
                     'with GF(2) rank d^2 - 1, encoding k = 1 logical qubit of distance d.',
                     'Evaluate illustrative per-round scaling estimates p_L = min(0.5, 0.03 * '
                     '(p_phys / p_th)^((d + 1) // 2)) with classroom p_th = 0.01 (noting Fowler '
                     'et al. 2012 circuit-level simulations estimate p_th about 0.57%) and require '
                     'p_L < 1e-12 for deep QPE circuits that might one day be attempted.',
                     'Disclose the caveat that 2*d^2 (1,458 at d = 27) estimates the rounded '
                     'unit-cell tile footprint beside the bare 2*d^2 - 1 (1,457) rotated patch, '
                     'and that <= 1.0 kcal/mol is a fixed target readout that could inform future '
                     'work, not yet run as a fault-tolerant simulation.']},
 'revisions': [{'edition': 'REV 1.0',
                'date': '2026-11-07',
                'summary': 'REV 1.0 (Published 2026-11-07): Volume VI Quantum Physics & WEF Grand '
                           'Challenge flagship continuing Folios P.05 (DOI '
                           '10.1103/revmodphys.35.724) and P.10 (DOI '
                           '10.1103/PhysRevLett.100.013904) via quantumlib/Stim and pyscf/pyscf.',
                'opus': 'Updated with stdlib verifier '
                        'skills/physics/p11/verify_p11_surface_code_femoco.py (GF(2) rotated '
                        'stabilizer commutation, rank d² − 1, BFS/coset distance d, and four-regime '
                        'threshold parity) and bilingual JS solver tests.'}],
 'volume': 6,
 'volume_code': 'VOL. 06',
 'reading_time': '11 MIN READ',
 'word_count': '2,750 WORDS',
 'scite': {'doi': '10.1103/PhysRevA.86.032324',
           'fetched_on': '2026-11-08',
           'citing_publications': 4235,
           'supporting': 34,
           'mentioning': 3799,
           'contrasting': 3,
           'retracted': False,
           'summary': 'Scite index entry [observed: Scite ML citation classification, accessed '
                      '2026-11-08] for Fowler et al. (DOI 10.1103/PhysRevA.86.032324): 4,235 '
                      'citing publications (distinct from statement tallies: 34 supporting, 3,799 '
                      'mentioning, 3 contrasting) and no retraction notice. Counts describe that '
                      "2012 paper, not this folio's illustrative 1% slider model."}}

LONGFORM_DATA = {'reading_time': '11 MIN READ',
 'word_count': '2,750 WORDS',
 'parent_folios': ['P.05', 'P.10'],
 'lineage_mode': 'CONTINUATION · Continues P.05 WKB Quantum Tunneling & P.10 Topological Chern '
                 'Invariants',
 'scite': {'doi': '10.1103/PhysRevA.86.032324',
           'fetched_on': '2026-11-08',
           'citing_publications': 4235,
           'supporting': 34,
           'mentioning': 3799,
           'contrasting': 3,
           'retracted': False,
           'summary': 'Scite index entry [observed: Scite ML citation classification, accessed '
                      '2026-11-08] for Fowler et al. (DOI 10.1103/PhysRevA.86.032324): 4,235 '
                      'citing publications (distinct from statement tallies: 34 supporting, 3,799 '
                      'mentioning, 3 contrasting) and no retraction notice. Counts describe that '
                      "2012 paper, not this folio's illustrative 1% slider model."},
 'act1_title': 'Act I — Cool Fact & Human Story: Half the Nitrogen in Your Body Came From a 450 °C '
               'Factory—Yet a Soil Bacterium Makes It at Room Temperature',
 'act1_dropcap': 'In 1909, German chemists Fritz Haber and Carl Bosch turned thin air into liquid '
                 'ammonia inside a steel pressure vessel on a laboratory bench in Karlsruhe. Their '
                 'industrial process still requires temperatures of about four hundred and fifty '
                 'degrees Celsius and crushing pressures of approximately two hundred atmospheres. '
                 'Today that high-heat reaction feeds nearly half of humanity through synthetic '
                 'crop fertilizer. Running those furnaces also burns fossil fuel and emits about '
                 'two percent of global carbon dioxide every year. Yet in damp garden soil outside '
                 'any window, root bacteria fix nitrogen gently at room temperature and ordinary '
                 'air pressure. They rely on an iron-molybdenum enzyme cluster whose shared '
                 'electrons move in tight step as nitrogen binds. Simulating all of those '
                 'entangled electron states at once rapidly outgrows the memory of classical '
                 'supercomputers.',
 'act1_body': 'Inside that biological cluster, seven iron atoms and one molybdenum atom share '
              'dozens of strongly correlated electrons across sulfur bridges. Representing the '
              'full active-space quantum state across fifty-four to seventy-six spatial orbitals '
              'demands far more complex amplitudes than classical memory can store whole. In 2026, '
              'Huanchen Zhai and colleagues bypassed full state storage by ranking competing '
              'configurations classically and estimating the ground-state energy of a benchmark '
              'cluster model to chemical accuracy (Science Advances, DOI 10.1126/sciadv.aeg7106). '
              'Solving one static model energy, however, is not the full multi-step catalytic '
              'pathway. Exploring whether future quantum processors could trace reaction steps '
              "directly extends Folio P.05's tunneling physics (Löwdin 1963, DOI "
              "10.1103/revmodphys.35.724) and Folio P.10's topological invariants (Haldane & "
              'Raghu 2008, DOI 10.1103/PhysRevLett.100.013904) into fault-tolerant quantum error '
              'correction (Fowler et al. 2012, DOI 10.1103/PhysRevA.86.032324; Reiher et al. '
              '2017, DOI 10.1073/pnas.1619152114).',
 'pullquote': '"You cannot measure a quantum bit directly without collapsing its superposition—so '
              'the topological surface code listens like a choir director: checking whether '
              'neighboring qubits sing in harmony without ever asking which note they hold."',
 'chronology': [('1909–1913',
                 'Fritz Haber and Carl Bosch industrialize high-pressure ammonia synthesis (450 '
                 '°C, 200 bar), feeding billions at a 1.8% global CO2 cost.'),
                ('1997–2003',
                 'Alexei Kitaev formulates toric/surface topological quantum error-correcting '
                 'codes and non-Abelian anyon braiding.'),
                ('2017',
                 'Reiher et al. estimate the resources a fault-tolerant quantum computer would need '
                 'to study the FeMoCo cluster of nitrogenase.'),
                ('2024–2026',
                 'Google Quantum AI and Collaborators report below-threshold surface-code memory '
                 'operation (DOI 10.1038/s41586-024-08449-y), while open-source quantumlib/Stim, '
                 'pyscf/pyscf, and Qiskit/qiskit let researchers rehearse QPE resource estimates.')],
 'act2_title': "Act II — Cross-Field Intuition: The Choir Director's Parity Check & Stabilizer "
               'Lattices',
 'act2_intuition': 'Classical memory protects a bit by copying it (0 -> 000), whereas the quantum '
                   'no-cloning rule forbids copying alpha|0> + beta|1> and direct readout collapses '
                   'relative phase. In a rotated odd-distance d x d surface-code patch, d² data '
                   'qubits sit on grid vertices while d² − 1 syndrome ancillas occupy alternating '
                   'four-body interior squares and opposite-parity two-body boundary tiles: '
                   '(d² − 1)/2 measure X-stars A_s and (d² − 1)/2 measure Z-plaquettes B_p. Every '
                   'A_s shares 0 or 2 data qubits with every B_p, so all pairs commute '
                   '([A_s, B_p] = 0) with GF(2) rank d² − 1 (728 independent checks on 729 data '
                   'qubits at d = 27), leaving k = 1 logical qubit of minimum chain weight d and '
                   'correction radius t = (d − 1)/2 = 13 '
                   '(skills/physics/p11/verify_p11_surface_code_femoco.py). A bare rotated patch '
                   'uses d² + (d² − 1) = 2d² − 1 = 1,457 physical qubits; the slider prints the '
                   'rounded asymptotic tile unit 2d² = 1,458 (adding one routing/corner slot, so '
                   '294 data plus distillation tiles total 428,652 qubits). For per-round logical '
                   'error, this folio uses an illustrative 1% classroom threshold p_th = 0.01 in '
                   'p_L = 0.03 (p_phys / p_th)^((d+1)/2) (whereas Fowler et al. 2012, DOI '
                   '10.1103/PhysRevA.86.032324, report a circuit-level threshold near p_th = '
                   '0.57%), capping p_L at the 0.50 random-flip ceiling above p_th where the '
                   'low-error power law breaks down. Readout 3 (≤ 1.0 kcal/mol) is fixed text '
                   'naming the chemical-accuracy target from Reiher et al. (2017, DOI '
                   '10.1073/pnas.1619152114), not a computed slider output. Open stabilizer '
                   'simulators such as quantumlib/Stim (https://github.com/quantumlib/Stim, DOI '
                   '10.22331/q-2021-07-06-497) rehearse syndrome rounds on laptops, and citations '
                   'were checked via Scite (DOI 10.1162/qss_a_00146).',
 'act2_analogy': 'A conductor leading a large symphony choir cannot stop the performance and ask '
                 'single singers to shout their notes without ruining the music. Instead, she '
                 'listens for whether neighboring voices stay in tune with each other. When two '
                 'neighbors clash, she hears where harmony broke without learning which specific '
                 'pitch either singer holds, letting the choir adjust on the fly. Where the '
                 'analogy stops: real stabilizer checks use physical two-qubit gates and ancilla '
                 'readouts that are noisy themselves, so circuits must repeat syndrome rounds in '
                 'time and keep hardware gate error below threshold or extra checks amplify '
                 'mistakes.',
 'walkthrough': ['Experiment 1 (Sub-Threshold Distance Scaling d): At p_phys = 0.0010, drag '
                 'Surface-Code Distance d from 5 to 27. Watch p_L drop across 11 orders of '
                 'magnitude (3.0 × 10⁻⁵ to 3.0 × 10⁻¹⁶ per cycle) while the 2d² tile estimate '
                 'grows from 50 to 1,458 (bare rotated patch 2d² − 1: 49 to 1,457).',
                 'Experiment 2 (Crossing the 1% Model Threshold p_th = 0.01): Sweep Physical Gate '
                 'Error p_phys from 0.0005 across p_th = 0.0100 up to 0.0150. At p = 0.0100, p_L '
                 'sticks at 3.0 × 10⁻² for every d; above 0.0100, raising d may amplify error '
                 'toward the 0.50 coin-flip cap.',
                 'Experiment 3 (3×3 Syndrome Puzzle & Fixed Target Caveat): In the 3×3 playable '
                 'grid above, select X Flip and press Heal Error, then compare a single flip '
                 'against the 3-qubit diagonal (q1, q5, q9) to see silent logical failure, while '
                 'noting Readout 3 (≤ 1.0 kcal/mol) is a fixed target, not yet a simulated energy.'],
 'act4_title': 'Act IV — Open-Source Quantum Compilers, Resource Estimates & Catalytic Limits',
 'act4_human_ai': 'Open stabilizer simulators (https://github.com/quantumlib/Stim), circuit SDKs '
                  '(https://github.com/Qiskit/qiskit, https://github.com/PennyLaneAI/pennylane), '
                  'and electronic-structure packages (https://github.com/pyscf/pyscf) let '
                  'researchers audit active-space Hamiltonians and surface-code syndrome budgets '
                  'transparently on ordinary workstations.',
 'cf_bridge': 'Standalone Fault-Tolerant Quantum Physics & Catalysis Flagship (P.05 + P.10 -> '
              'P.11): Written for quantum error correction, condensed-matter physics, and '
              'computational catalysis readers; all FeMoCo figures are resource targets, not '
              'completed quantum simulations.',
 'sources': ['Fowler, A. G., Mariantoni, M., Martinis, J. M., & Cleland, A. N. (2012). Surface '
             'codes: Towards practical large-scale quantum computation. Physical Review A, 86(3), '
             '032324. DOI: 10.1103/PhysRevA.86.032324.',
             'Reiher, M., Wiebe, N., Svore, K. M., Wecker, D., & Troyer, M. (2017). Elucidating '
             'reaction mechanisms on quantum computers. Proceedings of the National Academy of '
             'Sciences, 114(29), 7555–7560. DOI: 10.1073/pnas.1619152114.',
             'Google Quantum AI and Collaborators. (2025). Quantum error correction below the '
             'surface code threshold. Nature, 638, 920–926. DOI: 10.1038/s41586-024-08449-y.',
             'Zhai, H., et al. (2026). Classical quantum chemical solution of the FeMo-cofactor '
             'model to chemical accuracy and its implications. Science Advances, 12(43), '
             'eaeg7106. DOI: 10.1126/sciadv.aeg7106.',
             'Kitaev, A. Y. (2003). Fault-tolerant quantum computation by anyons. Annals of '
             'Physics, 303(1), 2–30.',
             'Haldane, F. D. M., & Raghu, S. (2008). Possible Realization of Directional Optical '
             'Waveguides in Photonic Crystals with Broken Time-Reversal Symmetry. Physical Review '
             'Letters, 100(1), 013904. DOI: 10.1103/PhysRevLett.100.013904.',
             'Löwdin, P.-O. (1963). Proton Tunneling in DNA and its Biological Implications. '
             'Reviews of Modern Physics, 35(3), 724–732. DOI: 10.1103/revmodphys.35.724.',
             'Gidney, C. (2021). Stim: a fast stabilizer circuit simulator (quantumlib/Stim, '
             'https://github.com/quantumlib/Stim). Quantum, 5, 497. DOI: '
             '10.22331/q-2021-07-06-497.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Rotated '
        'Surface-Code Quantum Error Correction Stabilizer Lattice and FeMoCo Resource Target '
        'Schematic">\n'
        '            <line x1="35" y1="188" x2="645" y2="188" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <text x="44" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">Rotated Surface-Code Stabilizers [A_s, B_p] = 0 (Stim)</text>\n'
        '            <g transform="translate(68, 44)">\n'
        '              <rect x="0" y="0" width="44" height="44" fill="var(--tp-verdigris)" '
        'fill-opacity="0.22" stroke="var(--tp-verdigris)" stroke-width="1.8"/>\n'
        '              <rect x="44" y="0" width="44" height="44" fill="var(--tp-prussian)" '
        'fill-opacity="0.18" stroke="var(--tp-prussian)" stroke-width="1.8"/>\n'
        '              <rect x="88" y="0" width="44" height="44" fill="var(--tp-verdigris)" '
        'fill-opacity="0.22" stroke="var(--tp-verdigris)" stroke-width="1.8"/>\n'
        '              <rect x="0" y="44" width="44" height="44" fill="var(--tp-prussian)" '
        'fill-opacity="0.18" stroke="var(--tp-prussian)" stroke-width="1.8"/>\n'
        '              <rect x="44" y="44" width="44" height="44" fill="var(--tp-verdigris)" '
        'fill-opacity="0.22" stroke="var(--tp-verdigris)" stroke-width="1.8"/>\n'
        '              <rect x="88" y="44" width="44" height="44" fill="var(--tp-prussian)" '
        'fill-opacity="0.18" stroke="var(--tp-prussian)" stroke-width="1.8"/>\n'
        '              <circle cx="44" cy="44" r="5.5" fill="var(--tp-minium)"/>\n'
        '              <circle cx="88" cy="44" r="5.5" fill="var(--tp-verdigris)"/>\n'
        '              <text x="14" y="26" font-size="9.5" font-weight="600" '
        'fill="var(--tp-verdigris)">A_s(X)</text>\n'
        '              <text x="58" y="26" font-size="9.5" font-weight="600" '
        'fill="var(--tp-prussian)">B_p(Z)</text>\n'
        '            </g>\n'
        '            <text id="tp-p11-params-text" x="44" y="158" font-size="9.5" '
        'fill="var(--tp-prussian)">d = 27 (patch 2d²−1 = 1,457) · p = 0.0010 &lt; p_th = 0.01</text>\n'
        '            <text id="tp-p11-plog-text" x="44" y="176" font-size="9.5" '
        'fill="var(--tp-verdigris)">p_L = 3.0 × 10⁻¹⁶ per cycle (Model Scaling)</text>\n'
        '            <line x1="335" y1="24" x2="335" y2="192" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="354" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">FeMoCo [Fe7MoS9C] Active-Space Target (Schematic)</text>\n'
        '            <path d="M 358 148 Q 455 36 552 148" fill="none" stroke="var(--tp-minium)" '
        'stroke-width="2.2" stroke-dasharray="5,3"/>\n'
        '            <path d="M 358 148 Q 455 96 552 154" fill="none" stroke="var(--tp-verdigris)" '
        'stroke-width="3.0"/>\n'
        '            <rect x="366" y="158" width="220" height="7" fill="var(--tp-stone)" '
        'stroke="currentColor" stroke-opacity="0.25"/>\n'
        '            <rect id="tp-p11-supp-bar" x="366" y="158" width="189.7" height="7" '
        'fill="var(--tp-verdigris)"/>\n'
        '            <circle id="tp-p11-op-dot" cx="518.3" cy="126" r="5.5" '
        'fill="var(--tp-verdigris)"/>\n'
        '            <text x="366" y="54" font-size="9" fill="var(--tp-minium)">Haber–Bosch (450 '
        '°C, 200 bar, 1.8% Global CO2)</text>\n'
        '            <text x="366" y="112" font-size="9.5" '
        'fill="var(--tp-verdigris)">Biological Nitrogenase Path (Ambient Soil)</text>\n'
        '            <text x="354" y="179" font-size="9.5" fill="var(--tp-prussian)">Fixed QPE '
        'Target: ≤ 1.0 kcal/mol (Resource Estimate, Not Run)</text>\n'
        '            <text x="44" y="206" font-size="10" '
        'fill="var(--tp-verdigris)">quantumlib/Stim + pyscf/pyscf: Explanatory Resource '
        'Model</text>\n'
        '          </svg>',
 'act1_plain_bridge': 'In plain words, half the nitrogen atoms inside your body right now came '
                      'from giant fertilizer plants burning fossil fuels. Yet right under our '
                      'feet, tiny soil microbes make that same fertilizer gently at room '
                      'temperature. Chemists want to understand that natural recipe, but storing '
                      "the active electrons' full quantum state at once takes far more numbers "
                      'than any classical supercomputer can hold. A large fault-tolerant quantum '
                      'computer might one day run that simulation because it stores entangled '
                      'states directly. Real quantum bits, however, are fragile. Stray heat and '
                      'control noise may flip them constantly. Quantum error correction addresses '
                      'this limit through collective checks. By arranging hundreds of physical '
                      'bits into a shared checkerboard, neighbor tiles could spot hardware slips '
                      'without reading or collapsing the underlying calculation. That reliability '
                      'might one day help chemists test big catalytic models.',
 'act1_stakes': 'From early ammonia reactors to modern density functional theory, computational '
                'chemistry has hit a steep wall when electrons correlate strongly. Standard '
                'classical approximations treat each electron as moving through an averaged '
                'charge cloud. Inside multi-metal iron-sulfur clusters, however, open-shell '
                'electrons lock into competing spin arrangements where single-reference '
                'shortcuts may miss reaction barriers by many kilocalories per mole. Quantum '
                'phase estimation could offer a route to estimate model active-space energies '
                'within about one kilocalorie per mole, provided millions of coherent gate '
                'operations finish without a logical slip. Reaching such deep simulations demands '
                'logical error estimates well below one part in a trillion per round. Without a '
                'stabilizer code operating below its physical noise threshold, environmental '
                'decoherence scrambles the register long before energy estimation converges.',
 'act2_plain_primer': 'The threshold board below responds to two controls. Surface-Code '
                      'Distance sets the odd edge length of the checkerboard lattice, spreading '
                      'one logical qubit across a wider mesh of data and helper qubits so an '
                      'uncorrectable chain needs more simultaneous faults from edge to edge. '
                      'Physical Two-Qubit Gate Error sets the per-round hardware noise rate '
                      'against the one-percent classroom threshold. Below one percent, widening '
                      'the grid suppresses logical failures exponentially; above one percent, '
                      'widening the grid amplifies logical failures until the readout hits a '
                      'fifty-percent coin-flip ceiling.',
 'distill_diagram': {'analogy_title': 'Choir Conductor Checking Neighbor Tuning',
                     'analogy_sub': 'Hears local pitch clashes without asking single voices their notes',
                     'force_a_title': 'Surface-Code Distance d',
                     'force_a_sub': 'Widens the d × d grid so logical chains require (d+1)/2 faults',
                     'force_b_title': 'Physical Gate Error p_phys',
                     'force_b_sub': 'Hardware noise per round tested from 0.05% across 1% to 1.5%',
                     'threshold_title': 'Model Surface-Code Threshold p_th = 1% (Fowler 2012: 0.57%)',
                     'threshold_pass': 'Below p_th: exponential suppression (3.0 × 10⁻¹⁶ at d = 27, p = 0.1%)',
                     'threshold_fail': 'Above p_th: larger d amplifies logical error up to the 0.50 cap'},
 'act2_deepening': 'Syndrome decoding turns physical hardware slips into a matching problem on a '
                   'space-time graph. When a Pauli X or Z fault hits an interior data qubit, it '
                   'flips two adjacent syndrome checks from plus one to minus one, lighting up '
                   'the endpoints of an error string while interior links cancel mod 2. '
                   'Minimum-weight perfect matching decoders pair those endpoints across space '
                   'and repeated measurement rounds. Logical operators X_L and Z_L span opposite '
                   'boundaries of the rotated patch with minimum Hamming weight d, so any pattern '
                   'of at most (d − 1)/2 faults stays uniquely correctable while (d + 1)/2 aligned '
                   'faults can trick the decoder into completing a boundary-to-boundary flip. '
                   'Coupling logical data patches with magic-state distillation factories '
                   'supplies the non-Clifford T gates counted in fault-tolerant chemistry '
                   'estimates.',
 'act4_deepening': 'Recent work tightens both sides of the catalysis resource gap. On the '
                   'decoding side, fast minimum-weight and neural belief-matching decoders '
                   'trained on Stim circuit shots track syndrome streams toward superconducting '
                   'cycle times, while hardware groups test logical memory below threshold '
                   '(Google Quantum AI and Collaborators, 2025). On the chemistry side, classical '
                   'tensor-network and selected-configuration benchmarks (Zhai et al., 2026) push '
                   'static FeMoCo cluster energies to chemical accuracy, and compact active-space '
                   'encodings such as Reiher et al. (2017) keep logical data qubits in the '
                   'hundreds alongside distillation factories. As Reiher et al. (2017) caution, '
                   'replacing industrial Haber–Bosch plants with homogeneous catalysts remains '
                   'unrealistic today, though sharper electronic-structure tools could clarify '
                   'how iron-sulfur sites bind and reduce dinitrogen.'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what a fault-tolerant topological surface-code quantum '
        'processor braided with luminous stabilizer parity checks decoding the iron-molybdenum '
        'nitrogenase enzyme cofactor would look like (artistic impression, not a measured '
        'structure)',
 'caption': 'Conceptual Vision Plate P.11-V · Artistic impression (continuing Folios P.05 & P.10) '
            'imagining a surface-code processor beside the FeMoCo nitrogenase cofactor.'}

DISPATCH = {'kicker': 'FRONTIER QUANTUM ERROR CORRECTION & CATALYSIS DISPATCH · QUANTUMLIB/STIM & PYSCF',
 'headline': 'Below-Threshold Surface-Code Stabilizers & Open-Source Quantum Chemistry Frame FeMoCo Resource Estimates',
 'body': 'Synthesizing topological protection (DOI 10.1103/PhysRevLett.100.013904) and quantum '
         'tunneling (DOI 10.1103/revmodphys.35.724) with open-source quantumlib/Stim stabilizer '
         'circuits and pyscf/pyscf active-space Hamiltonians frames the resource question for '
         'simulating FeMoCo to chemical accuracy on a fault-tolerant machine; no such simulation '
         'has been run.'}

META_3D = ('Kitaev Surface-Code Threshold & FeMoCo QPE Energy Surface',
 'X: Code Distance d · Z: Physical Error p_phys · Y: Logical Error log10(p_L) & FeMoCo Barrier')

ES_TRANSLATION = {'title_es': 'Computación Cuántica Tolerante a Fallos y Fijación Limpia de Nitrógeno: '
             'Estabilizadores de Código de Superficie, Trenzado de Anyones y FeMoCo',
 'subtitle_es': 'Continuando los Folios P.05 y P.10: cómo los códigos de superficie en Stim, el '
                'trenzado no abeliano y la simulación cuántica en PySCF podrían orientar algún '
                'día la búsqueda de fertilizantes a temperatura ambiente.',
 'why_es': 'La mitad del nitrógeno en tu ADN viene de fábricas a 450 °C que emiten el 1.8% del CO2 '
           'mundial, pero una bacteria del suelo lo fija a temperatura ambiente; la corrección '
           'de errores cuánticos actúa como quien dirige un coro y detecta desafinaciones sin '
           'colapsar la nota.',
 'bridge_es': 'Los estabilizadores conmutativos [A_s, B_p] = 0 suprimen exponencialmente el error '
              'lógico bajo el umbral modelo del 1%; las cifras para FeMoCo son metas de recursos.',
 'plain_es': 'Considera que la mitad del nitrógeno en nuestros cuerpos proviene de gigantescas '
             'fábricas industriales que queman combustibles fósiles a cuatrocientos cincuenta '
             'grados para producir fertilizantes. Sin embargo, bajo nuestros pies, diminutas '
             'bacterias del suelo realizan esa misma tarea química a temperatura ambiente y sin '
             'contaminar. La química busca entender esa receta natural, pero guardar a la vez el '
             'estado cuántico completo de los electrones activos exige más números de los que '
             'caben en cualquier supercomputadora clásica. Un procesador cuántico tolerante a '
             'fallos quizá podría abordar ese cálculo porque representa estados entrelazados de '
             'forma directa, pero sus bits físicos son muy frágiles frente al calor y al ruido. '
             'La corrección de errores cuánticos enfrenta este límite agrupando cientos de bits '
             'físicos en un tablero compartido que detecta fallas locales sin destruir el cálculo.',
 'deep_es': 'En el modelo ilustrativo con umbral p_th = 1% (Fowler et al. 2012 reportan 0.57%), '
            'el primer deslizador ajusta la distancia impar d de la cuadrícula rotada (2d² − 1 '
            'qubits en el parche desnudo y 2d² por celda asintótica) y el segundo varía el error '
            'físico p_phys desde 0.0005 hasta 0.0150, cruzando p_th = 0.0100 donde la supresión '
            'exponencial se invierte en amplificación de errores; la tercera lectura (≤ 1.0 '
            'kcal/mol) es una meta fija de recursos para FeMoCo aún no ejecutada.',
 'act1_dropcap_es': 'En 1909, los químicos alemanes Fritz Haber y Carl Bosch convirtieron el '
                    'nitrógeno del aire en amoniaco líquido dentro de un reactor de acero a alta '
                    'presión. Su proceso industrial todavía exige temperaturas cercanas a '
                    'cuatrocientos cincuenta grados Celsius y presiones de unas doscientas '
                    'atmósferas. Hoy esa reacción alimenta a casi la mitad de la humanidad, pero '
                    'mantener esos hornos quema combustibles fósiles y emite cerca del dos por '
                    'ciento del dióxido de carbono mundial. Mientras tanto, en la tierra húmeda '
                    'de cualquier jardín, bacterias simbióticas fijan nitrógeno a temperatura '
                    'ambiente y presión atmosférica normal mediante un cúmulo enzimático de '
                    'hierro y molibdeno cuyos electrones se mueven de forma fuertemente '
                    'acoplada, desbordando la memoria de las supercomputadoras clásicas.',
 'act1_body_es': 'Dentro de ese cofactor biológico, siete átomos de hierro y uno de molibdeno '
                 'comparten docenas de electrones correlacionados a través de puentes de azufre. '
                 'Representar de golpe el estado cuántico completo de cincuenta y cuatro a setenta '
                 'y seis orbitales espaciales exige más amplitudes complejas de las que cabe '
                 'guardar en memoria clásica. En 2026, Huanchen Zhai y colegas rodearon ese muro '
                 'al ordenar configuraciones en competencia y estimar de forma clásica la energía '
                 'basal de un modelo de referencia del FeMoCo con precisión química (Science '
                 'Advances, DOI 10.1126/sciadv.aeg7106). Ese avance calcula una energía estática '
                 'de un modelo, no la ruta catalítica completa. Explorar si futuros procesadores '
                 'cuánticos podrían seguir pasos de reacción extiende el efecto túnel del Folio '
                 'P.05 (Löwdin 1963, DOI 10.1103/revmodphys.35.724) y la topología del Folio P.10 '
                 '(Haldane y Raghu 2008, DOI 10.1103/PhysRevLett.100.013904) hacia códigos de '
                 'superficie tolerantes a fallos (Fowler et al. 2012, DOI '
                 '10.1103/PhysRevA.86.032324; Reiher et al. 2017, DOI 10.1073/pnas.1619152114).',
 'act1_stakes_es': 'Desde los primeros reactores de amoniaco hasta la teoría moderna del funcional '
                   'de la densidad, la química computacional choca con un muro cuando los '
                   'electrones se correlacionan con fuerza. Las aproximaciones clásicas habituales '
                   'tratan a cada electrón como si viajara por una nube promedio. En cúmulos '
                   'polimetálicos de hierro y azufre, sin embargo, los electrones abiertos se '
                   'acoplan en múltiples estados de espín donde los atajos de referencia única '
                   'pueden desviar barreras de reacción por muchas kilocalorías por mol. La '
                   'estimación de fase cuántica ofrece una vía teórica para acotar energías de '
                   'espacio activo dentro de una kilocaloría por mol si millones de compuertas '
                   'coherentes terminan sin fallos lógicos, lo que exige tasas de error por ronda '
                   'muy inferiores a una parte en un billón bajo el umbral de ruido físico.',
 'pullquote_es': '"No se puede medir un bit cuántico directamente sin colapsar su superposición; '
                 'por eso el código de superficie escucha como quien dirige un coro: comprueba si '
                 'las voces vecinas cantan afinadas sin preguntar qué nota sostiene cada una."',
 'act2_analogy_es': 'Quien dirige un gran coro sinfónico no puede detener el concierto para pedir '
                    'que cada cantante grite su nota a solas sin arruinar la obra. En cambio, '
                    'escucha si las voces vecinas mantienen la afinación entre sí. Cuando dos '
                    'voces contiguas chocan, detecta dónde se rompió la armonía sin averiguar qué '
                    'nota particular canta cada persona, y el conjunto corrige el desliz sobre la '
                    'marcha. Dónde termina la analogía: las mediciones reales de estabilizadores '
                    'usan compuertas físicas de dos qubits y lecturas auxiliares que también '
                    'introducen ruido, por lo que hay que repetir rondas en espacio y tiempo y '
                    'mantener el error físico bajo el umbral para no amplificar las fallas.',
 'act2_plain_primer_es': 'El tablero ilustrativo de abajo responde a dos controles. Distancia del '
                         'Código de Superficie fija el lado impar del tablero, repartiendo un '
                         'qubit lógico en una malla mayor de qubits de datos y auxiliares para '
                         'que una cadena incorregible exija más fallas alineadas de borde a borde. '
                         'Error de Compuerta Física ajusta el ruido del hardware frente al umbral '
                         'didáctico del uno por ciento: por debajo del uno por ciento, agrandar '
                         'la red reduce el error lógico de forma exponencial; por encima, agrandar '
                         'la red amplifica el error hasta el tope aleatorio del cincuenta por ciento.',
 'act2_intuition_es': 'La memoria clásica protege un bit copiándolo (0 -> 000), mientras que la '
                      'regla de no clonación cuántica impide copiar alpha|0> + beta|1> y medirlo '
                      'destruye su fase. En un parche planar rotado de distancia impar d × d, d² '
                      'qubits de datos ocupan los vértices y d² − 1 qubits de síndrome ocupan '
                      'cuadros interiores alternados de cuatro cuerpos y losetas de borde de paridad '
                      'opuesta de dos cuerpos: (d² − 1)/2 miden estrellas X (A_s) y (d² − 1)/2 '
                      'plaquetas Z (B_p). Cada A_s comparte 0 o 2 qubits con cada B_p, así que '
                      'conmutan por pares ([A_s, B_p] = 0) con rango GF(2) igual a d² − 1 (728 '
                      'chequeos independientes sobre 729 qubits de datos en d = 27), dejando k = 1 '
                      'qubit lógico de peso mínimo d y radio de corrección t = (d − 1)/2 = 13 '
                      '(skills/physics/p11/verify_p11_surface_code_femoco.py). El parche desnudo '
                      'suma 2d² − 1 = 1,457 qubits físicos; el deslizador imprime la celda '
                      'asintótica 2d² = 1,458 (con una ranura de ruteo, dando 428,652 qubits en '
                      '294 celdas de datos y destilación). La ley p_L = 0.03 (p_phys / p_th)^((d+1)/2) '
                      'usa un umbral didáctico p_th = 0.01 (Fowler et al. 2012, DOI '
                      '10.1103/PhysRevA.86.032324, reportan p_th ≈ 0.57%) con tope físico en 0.50 '
                      'sobre p_th. La lectura 3 (≤ 1.0 kcal/mol) es texto fijo que indica la meta '
                      'de precisión química de Reiher et al. (2017, DOI 10.1073/pnas.1619152114), '
                      'no un resultado calculado. Simuladores abiertos como quantumlib/Stim '
                      '(https://github.com/quantumlib/Stim, DOI 10.22331/q-2021-07-06-497) ensayan '
                      'rondas de síndrome y las citas se revisaron en Scite (DOI 10.1162/qss_a_00146).',
 'act2_deepening_es': 'La decodificación de síndromes convierte fallas físicas en un problema de '
                      'emparejamiento sobre un grafo espacio-temporal. Cuando un error de Pauli X '
                      'o Z golpea un qubit interior, invierte el signo de dos estabilizadores '
                      'vecinos de más uno a menos uno y marca solo los extremos de la cadena de '
                      'error. Algoritmos de emparejamiento perfecto de peso mínimo unen esos '
                      'defectos a lo largo del espacio y de rondas repetidas. Los operadores '
                      'lógicos X_L y Z_L cruzan bordes opuestos con peso mínimo d, de modo que '
                      'hasta (d − 1)/2 fallas son corregibles y (d + 1)/2 fallas alineadas pueden '
                      'completar un cruce lógico, mientras las factorías de estados mágicos aportan '
                      'las compuertas T no Clifford de las estimaciones químicas.',
 'act4_human_ai_es': 'Simuladores abiertos de estabilizadores (https://github.com/quantumlib/Stim), '
                     'SDKs de circuitos (https://github.com/Qiskit/qiskit, '
                     'https://github.com/PennyLaneAI/pennylane) y motores de estructura '
                     'electrónica (https://github.com/pyscf/pyscf) permiten auditar en una '
                     'computadora común tanto Hamiltonianos de espacio activo como presupuestos '
                     'de corrección de errores.',
 'act4_deepening_es': 'Investigaciones recientes acotan ambos lados de esa brecha de recursos. En '
                      'decodificación, algoritmos rápidos entrenados con millones de muestras de '
                      'Stim procesan síndromes cerca del ritmo de reloj superconductor, mientras '
                      'experimentos prueban memorias lógicas bajo el umbral (Google Quantum AI y '
                      'colaboradores, 2025). En química cuántica, métodos clásicos de redes '
                      'tensoriales y configuraciones seleccionadas (Zhai et al., 2026) alcanzan '
                      'precisión química en la energía basal de un modelo del FeMoCo, y espacios '
                      'activos compactos como el de cincuenta y cuatro orbitales de Reiher et al. '
                      '(2017) mantienen los qubits lógicos de datos en cientos junto a factorías '
                      'de destilación. Como advierten Reiher et al. (2017), sustituir plantas '
                      'Haber–Bosch con catalizadores homogéneos sigue siendo poco realista hoy, '
                      'aunque entender el mecanismo podría orientar futuros catalizadores.',
 'disc_body_es': 'La síntesis de la protección topológica (DOI 10.1103/PhysRevLett.100.013904) y '
                 'el efecto túnel cuántico (DOI 10.1103/revmodphys.35.724) con circuitos abiertos '
                 'de quantumlib/Stim y Hamiltonianos de espacio activo en pyscf/pyscf enmarca qué '
                 'recursos exigiría simular FeMoCo con precisión química; no se ha ejecutado tal '
                 'simulación tolerante a fallos.',
 'steps_es': [
     'Etapa 1 (El muro de memoria clásica en FeMoCo): El cofactor FeMoCo ([Fe7MoS9C]) acopla '
     'electrones d correlacionados cuyo vector completo de espacio activo rebasa la RAM clásica.',
     'Etapa 2 (Estabilizadores rotados y rango GF(2), continuación P.10): Un parche rotado d = 27 '
     'reúne 729 qubits de datos y 728 chequeos X/Z conmutantes ([A_s, B_p] = 0; parche 2d² − 1 = '
     '1,457; celda 2d² = 1,458) en torno a 1 qubit lógico.',
     'Etapa 3 (Supresión exponencial bajo p_th = 1%): Con la ley ilustrativa p_L = 0.03 '
     '(p / p_th)^((d+1)/2) (Fowler et al. 2012 reportan 0.57%), p = 0.001 en d = 27 da p_L = '
     '3.0 × 10⁻¹⁶/ciclo; sobre p_th = 0.01 crecer d amplifica el error.',
     'Etapa 4 (Meta propuesta de recursos QPE para FeMoCo): Los estudios de recursos estiman cómo '
     'celdas lógicas y factorías T junto a PySCF apuntarían a ≤ 1.0 kcal/mol (lectura fija de meta; '
     'simulación no ejecutada).',
 ],
 'rules_es': [
     'Comprobar en la red planar rotada d × d (d impar) que los (d² − 1)/2 estabilizadores X y '
     '(d² − 1)/2 estabilizadores Z conmutan por pares ([A_s, B_p] = 0) con rango GF(2) igual a '
     'd² − 1, codificando k = 1 qubit lógico de distancia d.',
     'Evaluar p_L = min(0.5, 0.03 * (p_phys / p_th)^((d + 1) // 2)) con p_th = 0.01 didáctico '
     '(indicando el umbral 0.57% de Fowler et al. 2012) y exigir p_L < 1e-12 para circuitos QPE.',
     'Indicar que 2d² (1,458 en d = 27) es la celda unitaria asintótica junto al parche rotado '
     'desnudo 2d² − 1 (1,457), y que ≤ 1.0 kcal/mol es una lectura fija de meta no ejecutada.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Escala con la distancia d bajo el umbral): Con p_phys = 0.0010, arrastra d de '
     '5 a 27. Observa cómo p_L baja 11 órdenes de magnitud (3.0 × 10⁻⁵ a 3.0 × 10⁻¹⁶ por ciclo) '
     'mientras la celda 2d² pasa de 50 a 1,458 (parche rotado 2d² − 1: 49 a 1,457).',
     'Experimento 2 (Cruce del umbral modelo p_th = 0.01): Varía p_phys desde 0.0005 cruzando '
     'p_th = 0.0100 hasta 0.0150. En p = 0.0100, p_L queda en 3.0 × 10⁻² para todo d; sobre 0.0100, '
     'subir d amplifica el error hacia el tope 0.50.',
     'Experimento 3 (Reto 3×3 y frontera de meta fija): En la cuadrícula jugable 3×3 de arriba, '
     'elige Error X y pulsa Corregir, luego compara un error aislado con la diagonal de 3 qubits '
     '(q1, q5, q9) que produce un fallo lógico silencioso, y nota que la Lectura 3 (≤ 1.0 kcal/mol) '
     'es una etiqueta fija de meta.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Dirección coral que escucha la afinación vecina',
     'analogy_sub': 'Detecta choques locales de tono sin pedir a cada voz su nota',
     'force_a_title': 'Distancia d del Código de Superficie',
     'force_a_sub': 'Amplía la red d × d para exigir (d+1)/2 fallas por cadena lógica',
     'force_b_title': 'Error de Compuerta Física p_phys',
     'force_b_sub': 'Ruido por ronda evaluado desde 0.05% cruzando 1% hasta 1.5%',
     'threshold_title': 'Umbral Modelo p_th = 1% (Fowler 2012: 0.57%)',
     'threshold_pass': 'Bajo p_th: supresión exponencial (3.0 × 10⁻¹⁶ en d = 27, p = 0.1%)',
     'threshold_fail': 'Sobre p_th: mayor d amplifica el error lógico hasta el tope 0.50',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL P.11-A · PARCHE ROTADO (2d² − 1) FRENTE A CELDA (2d²)',
     'body': 'Un parche planar rotado de distancia impar reúne d² qubits de datos y d² − 1 '
             'auxiliares de síndrome (2d² − 1 = 1,457 en d = 27); las tablas de recursos redondean '
             'cada celda a 2d² = 1,458 al incluir una ranura de ruteo.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL P.11-B · ECOSISTEMA ABIERTO · STIM Y PYSCF',
     'body': 'Cualquier grupo puede ensayar millones de rondas de estabilizadores con '
             'quantumlib/Stim de Craig Gidney y armar integrales de espacio activo en pyscf/pyscf '
             'en una laptop común.',
 },
}
