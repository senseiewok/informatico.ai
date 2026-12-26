#!/usr/bin/env python3
"""Folio P.10 (PHYSICS): Topological Photonics, Haldane–Raghu Photonic Chern Insulators, Berry Curvature & Backscatter-Free Chiral Edge Waveguides."""
from __future__ import annotations

SLUG = 'p10'

PILLAR = 'physics'

FOLIO = {'category_code': 'P',
 'colophon': {'benchmarks': 'm_T = 0.55 > m_P = 0.25 ⇒ C = +1 · Δω/ω_0 = 14.2% (illustrative model) · T_forward = 99.8% (illustrative model)',
              'bridge': 'Synthesizes E.03/A.05/P.08 · Topological Ring Biosensor ↔ '
                        'Single-LNP Sizing',
              'identifier': 'P.10 · Haldane–Raghu Topological Photonics & Berry Curvature',
              'kernels': 'Berry Curvature Ω_n(k) · First Chern Invariant C_n ∈ ℤ · Bulk-Boundary '
                         'Edge Mode'},
 'current_edition': 'REV 1.0',
 'date_published': '2026-11-03',
 'date_redated': '2026-11-03',
 'folio_id': 'P.10',
 'governing_law': 'C_n = (1/2π) ∮_{BZ} Ω_n(k) d²k ∈ ℤ · Ω_n = i⟨∇_k u_n | × | ∇_k u_n⟩ · |m_T| > '
                  '|m_P| ⇒ |C| = 1',
 'governing_law_latex': r"C_n = \frac{1}{2\pi}\oint_{\mathrm{BZ}} \Omega_n(k)\,d^2k \in \mathbb{Z}, \\ \Omega_n = i\langle \nabla_k u_n | \times | \nabla_k u_n \rangle, \\ |m_T| > |m_P| \;\Longrightarrow\; |C| = 1",
 'kernel_verdict': 'Partial: 1 of 4 readouts recomputed',
 'kernel_verdict_es': 'Parcial: 1 de 4 lecturas recalculadas',
 'lineage_mode': 'TRIAD_SYNTHESIS · Synthesizes E.03/A.05 Acoustic Metamaterials & A.08/P.08 '
                 'Photonic Interference',
 'parent_folios': ['E.03', 'A.05', 'A.08', 'P.08'],
 'pillar': 'physics',
 'primary_kernel': 'tools/physics_kernel.py',
 'reading_time': '12 MIN READ',
 'readouts': [{'label': 'Topological Chern Invariant', 'value': 'C = +1 (Topological Phase)'},
              {'label': 'Relative Bandgap (Δω / ω_0)', 'value': '14.2% (|m_T − m_P| Gap)'},
              {'label': 'Forward Defect Transmission', 'value': '99.8% (illustrative model)'},
              {'label': 'Bulk-Boundary Verdict', 'value': 'EDGE MODE EXPECTED (C ≠ 0)'}],
 'revisions': [{'date': '2026-11-03',
                'edition': 'REV 1.0',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                        'two-valley Berry flux integral (1/2pi) int Omega d^2k = +1 for m_T = 0.55 '
                        '> m_P = 0.25 and chiral dispersion.',
                'summary': 'REV 1.0 (Published 2026-11-03): Volume V topological wave-physics '
                           'monograph synthesizing Folios E.03, A.05, A.08 & P.08 via Haldane & '
                           "Raghu's photonic Chern insulators (DOI "
                           '10.1103/PhysRevLett.100.013904).'}],
 'scite': {'doi': '10.1103/PhysRevLett.100.013904',
           'fetched_on': '2026-11-08',
           'citing_publications': 3094,
           'supporting': 22,
           'mentioning': 2194,
           'contrasting': 1,
           'retracted': False,
           'summary': 'Scite Smart Citation Index (verified 2026-11-08): 0 retractions; 3,094 '
                      'citing publications (22 supporting, 2,194 mentioning, 1 contrasting) on F. '
                      "Duncan M. Haldane & Srinivas Raghu's discovery of unidirectional chiral "
                      'edge modes in photonic crystals.'},
 'sidenote_1': {'body': 'While Bragg mirrors in Folio P.08 rely on fragile phase cancellation that '
                        "breaks when a layer is scratched, a Chern insulator's C = +1 invariant "
                        'cannot change without closing the entire bulk bandgap.',
                'kicker': 'SIDENOTE P.10-A · SYNTHESIZING E.03 ACOUSTICS & P.08 BRAGG OPTICS'},
 'sidenote_2': {'body': 'Topological micro-ring resonators immune to sidewall roughness enable '
                        'high-Q label-free optical detection of single viral capsids and 65 nm '
                        'lipid nanoparticles.',
                'kicker': 'SIDENOTE P.10-B · TOPOLOGICAL BIOSENSORS FOR NANOPARTICLE QC'},
 'skill': {'description': 'AI-agnostic wave-physics and metamaterial skill for Haldane-Raghu '
                          'photonic Chern insulators, Berry curvature integration, Dirac mass '
                          'inversions, and backscatter-free chiral edge waveguides.',
           'filename': 'topological-photonics-haldane-chern-SKILL.md',
           'name': 'topological-photonics-haldane-chern',
           'rules': ["Evaluate valley Dirac masses M_K = m_P + m_T and M_K\' = m_P - m_T (so m_T > m_P > 0 inverts M_K\') and compute First Chern Number C = (sgn(m_P + m_T) - sgn(m_P - m_T)) / 2."
               '',
                     'Verify topological phase condition |m_T| > |m_P| (|C| = 1) and relative '
                     'bandgap width Delta_omega / omega_0 proportional to ||m_T| - |m_P||.',
                     'Invoke bulk-boundary correspondence Delta_C = C_bulk - C_clad to count the '
                     'number of unidirectional chiral edge modes immune to Anderson '
                     'backscattering.']},
 'sliders': [{'label': 'Time-Reversal Breaking Mass (m_T)',
              'max': 0.9,
              'min': 0.05,
              'step': 0.05,
              'unit': 'm_T = ',
              'value': 0.55},
             {'label': 'Lattice Defect Perturbation (σ_def)',
              'max': 0.8,
              'min': 0.0,
              'step': 0.05,
              'unit': 'σ = ',
              'value': 0.3}],
 'slug': 'p10',
 'spec_plate': {'body': 'Target specification, not a tested device: conceptual topological photonic crystal waveguide routing 1550 nm optical modes around sharp 60°/90° bends with suppressed back-reflection.',
                'division': 'INTEGRATED PHOTONICS & ACOUSTIC METAMATERIALS / IEEE',
                'meta': 'Illustrative targets; Haldane & Raghu (2008) theory & Wang et al. (2009) microwave experiment',
                'title': 'Valley-Hall & Chern Topological Photonic Waveguide / Micro-Ring '
                         'Biosensor'},
 'status_badge': 'TOPOLOGICAL PHOTONICS · REV 1.0',
 'steps': ['Stage 1 (Honeycomb Dirac Degeneracy, Continuing P.08 Bragg Optics): Time-reversal & '
           'inversion-symmetric honeycomb photonic crystal exhibits gapless Dirac cones at K and '
           "K'.",
           'Stage 2 (Haldane–Raghu Faraday Gap Opening, DOI 10.1103/PhysRevLett.100.013904): In the folio\'s illustrative model, breaking T-symmetry with m_T = 0.55 > m_P = 0.25 inverts the K\' valley mass and opens a 14.2% model topological bandgap.',
           'Stage 3 (Quantized Berry Flux & Chern Number C = +1): Integrating Berry curvature '
           'Ω_-(k) across the Brillouin zone yields C = +1, which implies a chiral gapless boundary '
           'state.',
           'Stage 4 (Backscatter-Free 90° Bend & Defect Bypass): In the folio\'s illustrative model, with disorder σ_def = 0.30 the one-way edge wave keeps 99.8% forward transmission; the figure is not taken from an experiment.'],
 'subtitle': 'Synthesizing the wave-physics archive of Folios E.03, A.05, A.08, and P.08: how Haldane & Raghu\'s non-zero Berry curvature and integer Chern numbers route electromagnetic edge waves around sharp defects while suppressing elastic backscattering.',
 'title': 'Topological Photonics, Haldane–Raghu Photonic Chern Insulators, Berry Curvature & '
          'Backscatter-Free Chiral Edge Waveguides',
 'volume': 5,
 'volume_code': 'VOL. 05',
 'word_count': '2,940 WORDS'}

LONGFORM_DATA = {'reading_time': '12 MIN READ',
 'word_count': '2,940 WORDS',
 'parent_folios': ['E.03', 'A.05', 'A.08', 'P.08'],
 'lineage_mode': 'TRIAD_SYNTHESIS · Synthesizes E.03/A.05 Acoustic Metamaterials & A.08/P.08 '
                 'Photonic Interference',
 'scite': {'doi': '10.1103/PhysRevLett.100.013904',
           'fetched_on': '2026-11-08',
           'citing_publications': 3094,
           'supporting': 22,
           'mentioning': 2194,
           'contrasting': 1,
           'retracted': False,
           'summary': 'Scite Smart Citation Index (verified 2026-11-08): 0 retractions; 3,094 '
                      'citing publications (22 supporting, 2,194 mentioning, 1 contrasting) on F. '
                      "Duncan M. Haldane & Srinivas Raghu's discovery of unidirectional chiral "
                      'edge modes in photonic crystals.'},
 'act1_title': 'Act I — Synthesizing E.03, A.05, A.08 & P.08: How Berry Curvature Creates '
               'Backscatter-Free Light & Sound Highways',
 'act1_dropcap': 'In March 2005, Princeton physicists F. Duncan M. Haldane and Srinivas Raghu posted a theoretical preprint—published in Physical Review Letters in January 2008—that crossed disciplinary boundaries. For decades, condensed matter physicists had treated quantum Hall phases and one-way boundary currents as phenomena belonging to two-dimensional electrons chilled to low temperatures inside strong magnetic fields. Haldane and Raghu asked whether the same band topology could govern classical electromagnetic waves. Earlier in 1988, Haldane had shown that integer Chern invariants require broken time-reversal symmetry rather than uniform Landau levels. Transcribing that principle to Maxwell\'s equations, Haldane and Raghu analyzed a periodic hexagonal array of dielectric rods endowed with a non-reciprocal Faraday effect. Across a domain wall where the Faraday axis reverses, photonic bands acquire non-zero Chern numbers that guide electromagnetic energy along a unidirectional interface channel, suppressing elastic backscattering around bends and imperfections when material absorption stays low.',
 'act1_body': 'In January 2008, F. Duncan M. Haldane and Srinivas Raghu (Physical Review Letters, DOI 10.1103/PhysRevLett.100.013904) proposed theoretically that topological Chern band invariants are not restricted to quantum electrons—they also arise in Maxwell\'s electromagnetic wave equations when time-reversal symmetry (T) is broken in a periodic medium (whereas breaking spatial inversion symmetry P alone leaves the Chern number zero). Starting from Dirac-cone degeneracies at the Brillouin zone corners of a two-dimensional hexagonal dielectric-rod array and adding a non-reciprocal Faraday perturbation, they opened a directional bandgap that endows the photonic Bloch bands with non-zero Berry curvature and integer First Chern Numbers C_n = (1 / 2*pi) * oint_{BZ} Omega_n(k) d^2k in Z. By bulk-boundary correspondence, an interface across which the total Chern number below the gap changes supports unidirectional chiral edge modes with one-sign group velocity v_g. In 2009, Wang, Chong, Joannopoulos, and Soljačić (Nature, DOI 10.1038/nature08293) experimentally demonstrated this one-way, backscattering-immune electromagnetic edge transport at microwave frequencies in a magneto-optical ferrite-rod photonic crystal, routing waves past large metallic scatterers without measurable back-reflection.',
 'pullquote': '"When the bulk Brillouin zone carries a non-zero integer Chern number, '
              'backscattering at the boundary is not merely suppressed—there is literally no '
              'backward-propagating state in the bandgap for the wave to scatter into."',
 'chronology': [('1984',
                 'Sir Michael Berry discovers the geometric phase (Berry phase) acquired by '
                 'eigenstates cycled adiabatically in parameter space.'),
                ('1988',
                 'F. Duncan M. Haldane formulates the Condensed-Matter Quantum Hall Effect without '
                 'Landau levels on a honeycomb lattice.'),
                ('2008',
                 'Haldane & Srinivas Raghu extend Chern numbers and unidirectional chiral edge '
                 'modes to Maxwell photonic crystals in Phys. Rev. Lett. (DOI '
                 '10.1103/PhysRevLett.100.013904).'),
                ('2009',
                 'Wang, Chong, Joannopoulos & Soljačić experimentally demonstrate backscatter-free '
                 'one-way photonic edge transport around metallic obstacles at MIT.')],
 'act2_title': 'Act II — How It Actually Works: Berry Curvature Ω_n(k), Chern Invariants & '
               'Bulk-Boundary Protection',
 'act2_intuition': 'Uniting the periodic Bragg wave optics of Folio P.08 with the differential geometry of Folio M.08, consider a 2D honeycomb photonic crystal whose Dirac point at wavevector K has effective two-band Bloch Hamiltonian H(q) = v_D * (tau_z * q_x * sigma_x + q_y * sigma_y) + (m_P + tau_z * m_T) * sigma_z, where tau_z = +/-1 indexes the K and K\' valleys, m_P is the spatial-inversion-breaking mass, and m_T is the time-reversal-breaking mass. The Berry curvature of the lower band concentrates near each valley as Omega_-(q) = tau_z * v_D^2 * M_tau / (2 * (v_D^2 * |q|^2 + M_tau^2)^(3/2)) with M_tau = m_P + tau_z * m_T. Integrating over both valleys yields the integer Chern number C = (sgn(m_P + m_T) - sgn(m_P - m_T)) / 2. '
                   'Whenever |m_T| > |m_P|, the Chern number jumps to |C| = 1, opening a '
                   'topological bandgap Delta_omega / omega_0 where a single chiral edge mode '
                   'traverses the gap and routes 99.8% of wave power in the model around 90° corners without '
                   'Fabry–Pérot back-reflection. Chern numbers of such band structures can be computed numerically; open tensor-network libraries like ITensor/ITensors.jl (https://github.com/ITensor/ITensors.jl, DOI 10.21468/SciPostPhysCodeb.4) serve related lattice calculations, and the folio\'s references were checked in the Scite citation index (DOI 10.1162/qss_a_00146).',
 'act2_analogy': 'Everyday analogy: A conventional optical fiber is like a narrow two-way mountain '
                 'road where a fallen boulder forces traffic to stop and back up. A topological '
                 'Chern waveguide is like a divided multi-lane expressway where every single lane '
                 'travels forward in one direction. When drivers encounter a stalled vehicle or '
                 'sharp turn, they simply steer around it and keep cruising forward, because '
                 'putting the car in reverse is physically impossible.',
 'walkthrough': ['Experiment 1 (Topological Phase Transition |m_T| > |m_P|): Drag Time-Reversal '
                 'Breaking Strength m_T from 0.05 across the critical boundary m_T = m_P = 0.25 up '
                 'to 0.85. Watch the Chern Number jump from C = 0 (trivial insulator) to C = +1 '
                 '(topological Chern insulator).',
                 'Experiment 2 (Defect & 90° Corner Obstacle Immunity): Increase Structural Defect Perturbation sigma_def from 0.0 to 0.80 in the illustrative model. Compare how the trivial phase (C = 0) drops from 92.0% to 24.0% modeled forward transmission (up to 76.0% loss at sigma_def = 0.80), while the C = +1 topological edge mode stays between 99.9% and 99.6% modeled forward transmission.',
                 'Experiment 3 (From Berry Phase to On-Chip Biosensor): Step through Stages 1 to 4 '
                 'to inspect Dirac-cone splitting, Berry curvature monopoles, chiral edge '
                 'dispersion, and disorder-immune biosensor cavities.'],
 'act4_title': 'Act IV — Topological Wave Engineering, Archive Triad & Upstream Biophysical '
               'Threads',
 'act4_human_ai': "Connecting Folio E.03\'s sub-wavelength acoustic metamaterials, Folio A.05\'s room-acoustics diffusers, and Folio P.08\'s Bragg photonics, researchers are exploring laboratory prototypes of topological acoustic waveguides and disorder-tolerant silicon-photonic resonators (Ozawa et al., 2019)."
               '',
 'cf_bridge': 'Standalone Wave-Physics Flagship & Triad Synthesis (E.03 + A.05 + P.08 -> P.10): '
              'Written for optical physicists, metamaterial engineers, and silicon-photonics '
              'designers. Upstream biophysical case study: topological photonic '
              'ring-resonator and Mach–Zehnder biosensors eliminate fabrication-roughness '
              'backscatter noise, enabling label-free single-particle refractive-index sizing and '
              'RNA payload quantification of 65 nm CFTR mRNA lipid nanoparticles (P.09) in '
              'microfluidic quality-control channels.',
 'sources': ['Haldane, F. D. M., & Raghu, S. (2008). Possible realization of directional optical '
             'waveguides in photonic crystals with broken time-reversal symmetry. Physical Review '
             'Letters, 100(1), 013904. DOI: 10.1103/PhysRevLett.100.013904.',
             'Wang, Z., Chong, Y., Joannopoulos, J. D., & Soljačić, M. (2009). Observation of '
             'unidirectional backscattering-immune topological electromagnetic states. Nature, '
             '461(7265), 772–775. DOI: 10.1038/nature08293.',
             'Berry, M. V. (1984). Quantal phase factors accompanying adiabatic changes. '
             'Proceedings of the Royal Society of London A, 392(1802), 45–57.',
             'Ozawa, T., et al. (2019). Topological photonics. Reviews of Modern Physics, 91(1), '
             '015006.',
             'Haldane, F. D. M. (1988). Model for a quantum Hall effect without Landau levels: Condensed-matter realization of the \"parity anomaly\". Physical Review Letters, 61(18), 2015–2018.',
             'Fishman, M., White, S. R., & Stoudenmire, E. M. (2022). The ITensor software library '
             'for tensor network calculations (ITensor/ITensors.jl, '
             'https://github.com/ITensor/ITensors.jl). SciPost Physics Codebases, 4. DOI: '
             '10.21468/SciPostPhysCodeb.4.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Haldane-Raghu '
        'topological photonic honeycomb crystal routing a chiral edge wave around a 90-degree '
        'defect and Berry curvature band diagram">\n'
        '            <line x1="40" y1="188" x2="640" y2="188" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <rect x="55" y="42" width="250" height="136" rx="6" fill="var(--tp-stone)" '
        'stroke="var(--tp-prussian)" stroke-width="1.8"/>\n'
        '            <polygon points="155,42 205,42 180,82" fill="var(--tp-minium)" '
        'fill-opacity="0.35" stroke="var(--tp-minium)" stroke-width="2"/>\n'
        '            <path id="tp-p10-edge-wave" d="M 62 52 L 148 52 L 180 92 L 212 52 L 298 52" '
        'fill="none" stroke="var(--tp-verdigris)" stroke-width="3.2"/>\n'
        '            <circle cx="105" cy="115" r="8" fill="var(--tp-prussian)" '
        'fill-opacity="0.3"/>\n'
        '            <circle cx="180" cy="135" r="8" fill="var(--tp-prussian)" '
        'fill-opacity="0.3"/>\n'
        '            <circle cx="255" cy="115" r="8" fill="var(--tp-prussian)" '
        'fill-opacity="0.3"/>\n'
        '            <text x="55" y="26" font-size="10.5" font-weight="600" '
        'fill="currentColor">Chiral Edge Highway Bypassing Defect (C = +1)</text>\n'
        '            <text id="tp-p10-svg-trans-text" x="55" y="206" font-size="10" '
        'fill="var(--tp-verdigris)">Chern Number C = +1 · Model Forward Transmission T = 99.8%</text>\n'
        '            <line x1="350" y1="24" x2="350" y2="195" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="368" y="26" font-size="10" font-weight="600" '
        'fill="currentColor">Dirac Gap &amp; Chiral Edge Dispersion ω(k_x)</text>\n'
        '            <path d="M 380 48 Q 502 102 625 48" fill="none" stroke="var(--tp-prussian)" '
        'stroke-width="2.4"/>\n'
        '            <path d="M 380 176 Q 502 122 625 176" fill="none" stroke="var(--tp-prussian)" '
        'stroke-width="2.4"/>\n'
        '            <line id="tp-p10-chiral-line" x1="415" y1="162" x2="590" y2="62" '
        'stroke="var(--tp-verdigris)" stroke-width="2.8"/>\n'
        '            <circle id="tp-p10-op-dot" cx="502" cy="112" r="6" fill="var(--tp-minium)"/>\n'
        '            <text x="382" y="115" font-size="9.5" fill="var(--tp-verdigris)">One-Way '
        'Chiral Edge State (v_g = dω/dk &gt; 0)</text>\n'
        '            <text id="tp-p10-gap-text" x="382" y="206" font-size="10" '
        'fill="var(--tp-prussian)">Model Topological Bandgap Δω/ω_0 = 14.2% (C = +1)</text>\n'
        '          </svg>',
 'act1_plain_bridge': 'In plain words, think of light traveling through a fiber optic cable as '
                      'cars driving on a narrow two-way mountain road. If a rockslide blocks one '
                      'lane, cars slam on their brakes and turn back in reverse. In conventional '
                      'optics, whenever a light wave hits a manufacturing defect, dust particle, '
                      'or sharp corner, some of the light bounces straight backward. That '
                      'reflection wastes energy and scrambles optical signals. Topological '
                      'photonics solves this by creating an absolute one-way highway for light. By '
                      'designing materials with a special geometric twist, physicists force all '
                      'waves on the boundary to travel in only one forward direction. Because '
                      'backward travel is mathematically forbidden, the wave has nowhere to '
                      'reflect. When the light beam encounters a scratch or a sharp ninety-degree '
                      'bend, it simply wraps around the obstruction and continues forward instead of bouncing back. Real materials still absorb a little light. The idea could help build steadier optical links and sensitive biosensors.',
 'act1_stakes': "Tracing wave physics from Michael Berry's geometric phase in 1984 to modern "
                'topological metamaterials reveals why classical wave engineering hit a '
                'fundamental roadblock. For over a century, telecommunications and photonic chip '
                'design relied on constructive interference and index guiding. But as microchips '
                'shrank toward nanometer scales, Anderson localization reared its head: tiny '
                'microscopic roughness on etched silicon sidewalls scattered light backward, '
                'causing destructive Fabry–Pérot resonance ripples and crippling signal integrity. '
                'Traditional waveguides are symmetric under time reversal, meaning that every '
                'forward propagation state has an identical backward twin. If an obstacle scatters '
                'the wave, energy naturally leaks into that backward channel. Haldane and Raghu '
                'broke this fundamental symmetry. By imbuing the bulk material with non-zero '
                'topological invariants, they ensured that the backward-propagating channel simply '
                'does not exist at the edge, converting a fragile interference balance into a '
                'property protected by topology.',
 'act2_plain_primer': 'Let us walk through how our two adjustment knobs control this '
                      'backscatter-free wave highway. The first knob is the Time-Reversal Breaking '
                      'Mass. In a standard crystal, light moves equally well forward or backward. '
                      'Turning up this knob applies a magnetic or gyromagnetic twist to the '
                      'lattice rods, breaking that balance. Once this knob exceeds the internal '
                      'symmetry barrier of the crystal, a topological phase transition occurs: a '
                      'protected one-way channel opens along the outer edge. The second knob is '
                      'the Lattice Defect Perturbation. This knob simulates real-world '
                      'manufacturing flaws, introducing missing rods, structural cracks, and sharp '
                      'ninety-degree turns. In a normal waveguide, increasing defect severity '
                      'causes over half of the incoming light to reflect backward in defeat. In '
                      'the topological state, light flows smoothly around every obstacle, '
                      'preserving nearly one hundred percent forward transmission regardless of '
                      'how jagged the path becomes.',
 'distill_diagram': {'analogy_title': 'One-Way Multi-Lane Highway Roundabout',
                     'analogy_sub': 'Traffic flows smoothly around fallen obstacles without '
                                    'reverse',
                     'force_a_title': 'Time-Reversal Breaking m_T',
                     'force_a_sub': 'Inverts Dirac valley mass and generates non-zero Berry flux',
                     'force_b_title': 'Lattice Defect Disorder σ_def',
                     'force_b_sub': 'Introduces sharp 90-degree bends and missing lattice rods',
                     'threshold_title': 'Chern Inversion Transition |m_T| > |m_P|',
                     'threshold_pass': 'Quantized Chern C = +1 edge mode (model transmission 99.8%)',
                     'threshold_fail': 'Trivial phase (C = 0): 66.5% model forward transmission at σ_def = 0.30'},
 'act2_deepening': 'The deeper mathematical mechanism linking bulk topology to boundary transport '
                   'is the bulk-boundary correspondence. In geometric terms, the Berry curvature '
                   'acts as an effective magnetic field residing inside momentum space (the '
                   'Brillouin zone). When you integrate this curvature over the entire closed '
                   'torus of the Brillouin zone, Gauss–Bonnet-type quantization forces the total '
                   'flux to be an exact integer multiple of two pi: the Chern number C. If a '
                   'crystal with Chern number C = 1 interfaces with air or a trivial insulator '
                   'where C = 0, the difference in topological invariant Delta_C = 1 implies, by the bulk-boundary correspondence, '
                   'the physical existence of exactly one gapless chiral boundary state crossing '
                   'the bulk energy gap. Because the dispersion relation of this edge mode has a '
                   'strictly positive group velocity v_g = d_omega/dk throughout the operating '
                   'bandgap, there are literally no states available at that frequency traveling '
                   'in the opposite direction. Consequently, elastic backscattering is forbidden '
                   'by topology rather than by delicate phase cancellation.',
 'act4_deepening': 'In frontier photonics laboratories, researchers are using generative neural '
                   'networks and topology optimization to automate the inverse design of '
                   'topological metamaterials. Rather than relying on idealized honeycomb pins, '
                   'machine learning models discover complex aperiodic dielectric shapes that '
                   'maximize topological bandgap width while minimizing magnetic bias '
                   'requirements. These automated discovery pipelines interface with open-source '
                   'electromagnetic solvers to synthesize on-chip topological lasers, optical '
                   'isolators, and ultra-high-Q micro-ring resonators. The open frontier centers '
                   'on translating topological protection from microwave and infrared domains into '
                   'room-temperature visible light and integrated nanophotonic circuits without '
                   'bulky external magnets. Using synthetic gauge fields, optomechanical modulation, or nonlinear polaritonic condensates, physicists are investigating reconfigurable topological photonic switches aimed at routing optical signals with low backscattering loss (Ozawa et al., 2019). If such designs can be integrated into wafer-scale silicon photonics, they could help reduce scattering penalties from sub-micron lithographic defects, though material absorption remains. These self-healing light '
                   'circuits promise to become the foundational backbones for next-generation '
                   'optical quantum processors and fault-tolerant photonic interconnects.'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what a honeycomb topological photonic Chern insulator '
        'crystal routing a glowing unidirectional chiral light wave seamlessly around a sharp '
        '90-degree structural defect without backscattering would look like (artistic impression, '
        'not a measured structure)',
 'caption': 'Conceptual Vision Plate P.10-V (Imagining What It Would Look Like) · Artistic '
            'wave-physics visualization (synthesizing Folios E.03, A.05, A.08 & P.08) imagining a '
            'Haldane–Raghu topological photonic honeycomb lattice where quantized Berry curvature '
            '(C = +1) guides a backscatter-free chiral edge wave around a 90° obstacle.'}

DISPATCH = {'kicker': 'FRONTIER WAVE PHYSICS DISPATCH · SYNTHESIZING E.03, A.05, A.08 & P.08 · TOPOLOGICAL '
           'PHOTONICS',
 'headline': 'Haldane–Raghu Photonic Chern Insulators & Berry Curvature Suppress Backscattering Around Sharp Defects',
 'body': 'Synthesizing the acoustic and optical wave monographs of Folios E.03, A.05, A.08, and '
         'P.08, F. Duncan M. Haldane & Srinivas Raghu (Phys. Rev. Lett. DOI 10.1103/PhysRevLett.100.013904) proposed that non-zero Berry curvature in photonic crystals with a Faraday effect can create topologically protected C = +1 chiral edge highways immune to '
         'disorder.'}

META_3D = ('Haldane–Raghu Berry Curvature & Chiral Edge Highway',
 'X/Z: Honeycomb Brillouin Zone (k_x, k_y) · Y: Quantized Berry Curvature Ω_-(k) & Edge Mode')

ES_TRANSLATION = {'title_es': 'Fotónica Topológica, Aislantes de Chern Fotónicos de Haldane–Raghu, Curvatura de '
             'Berry y Guías de Onda Quirales Libres de Retrodispersión',
 'subtitle_es': 'Sintetizando el archivo de física de ondas de los Folios E.03, A.05, A.08 y P.08: cómo la curvatura de Berry no nula de Haldane y Raghu y los números enteros de Chern guían ondas electromagnéticas de borde alrededor de defectos abruptos suprimiendo la retrodispersión elástica.',
 'why_es': 'Una guía óptica normal es como un camino de doble sentido donde una roca obliga a dar '
           'vuelta atrás; una guía topológica de Chern es una autopista de un solo sentido donde '
           'la luz rodea cualquier obstáculo y sigue avanzando sin reflejarse.',
 'bridge_es': 'Los biosensores fotónicos topológicos de anillo eliminan el ruido de '
              'retrodispersión por rugosidad, permitiendo detectar y cuantificar ópticamente '
              'nanopartículas lipídicas individuales de 65 nm en canales microfluídicos de control '
              'de calidad.',
 'plain_es': 'En palabras sencillas, imagina que la luz que viaja por un cable de fibra óptica se parece a un desfile de autos en una carretera de montaña estrecha y de doble sentido. Si cae una roca en el camino, los autos tienen que frenar y retroceder. En la óptica tradicional ocurre lo mismo: cada vez que la luz choca con una imperfección de fábrica, una curva cerrada o una mota de polvo, una parte importante de la señal rebota hacia atrás, causando interferencias y pérdida de datos. La fotónica topológica resuelve este obstáculo creando una autopista absoluta de un solo sentido para las ondas de luz. Al dotar a los materiales de una torsión geométrica especial, se prohíbe matemáticamente que la luz pueda viajar hacia atrás en los bordes del cristal. Cuando el haz de luz se topa con un obstáculo o una esquina cerrada de noventa grados, simplemente lo rodea con total fluidez y sigue su camino sin rebotar. Los materiales reales aún absorben un poco de luz. La idea podría ayudar a construir enlaces ópticos más estables y biosensores sensibles.',
 'deep_es': 'La física profunda de los aislantes de Chern radica en la correspondencia entre el '
            'interior del material y su frontera. El primer control regula la intensidad con que '
            'se rompe la simetría de inversión temporal; al superar la barrera de simetría '
            'espacial, la masa de Dirac se invierte en los valles del cristal y el número de Chern '
            'salta de cero a uno. El segundo control introduce defectos estructurales como '
            'esquinas abruptas y postes faltantes. En una guía de onda ordinaria, los defectos '
            'provocan retrodispersión destructiva y bloquean la señal. En la fase topológica '
            'protegida, el número entero de Chern implica la existencia de un modo quiral en el '
            'borde con velocidad de grupo unidireccional: no existen estados hacia atrás a los que '
            'la luz pueda saltar. Hoy en día, los científicos emplean modelos de optimización por '
            'computadora para diseñar microchips ópticos inmunes a errores de fabricación, '
            'abriendo camino a biosensores de alta precisión y computadoras fotónicas veloces.',
 'act1_dropcap_es': 'En marzo de 2005, los físicos de Princeton F. Duncan M. Haldane y Srinivas Raghu publicaron un preimpreso teórico —aparecido en Physical Review Letters en enero de 2008— que cruzó fronteras disciplinarias. Durante décadas, los físicos de la materia condensada habían tratado las fases de Hall cuántico y las corrientes de borde unidireccionales como fenómenos propios de electrones bidimensionales enfriados a bajas temperaturas bajo campos magnéticos intensos. Haldane y Raghu se preguntaron si esa misma topología de bandas podía regir ondas electromagnéticas clásicas. Ya en 1988, Haldane había mostrado que los invariantes enteros de Chern requieren romper la simetría de inversión temporal y no niveles de Landau uniformes. Al trasladar esa idea a las ecuaciones de Maxwell, analizaron un arreglo hexagonal periódico de varillas dieléctricas con efecto Faraday no recíproco. En una pared de dominio donde se invierte el eje de Faraday, las bandas fotónicas adquieren números de Chern no nulos que guían la energía por un canal unidireccional y suprimen la retrodispersión elástica cuando la absorción es baja.',
 'act1_body_es': "En enero de 2008, F. Duncan M. Haldane y Srinivas Raghu (Physical Review Letters, DOI 10.1103/PhysRevLett.100.013904) propusieron teóricamente que los invariantes topológicos de banda de Chern no se limitan a los electrones cuánticos: también surgen en las ecuaciones de onda electromagnéticas de Maxwell cuando se rompe la simetría de inversión temporal (T) en un medio periódico (mientras que romper solo la inversión espacial P deja el número de Chern en cero). Partiendo de degeneraciones de cono de Dirac en las esquinas de la zona de Brillouin de un arreglo hexagonal bidimensional de varillas dieléctricas y añadiendo una perturbación de Faraday no recíproca, abrieron una brecha direccional que dota a las bandas de Bloch fotónicas de curvatura de Berry no nula y primeros números de Chern enteros C_n = (1 / 2*pi) * oint_{BZ} Omega_n(k) d^2k en Z. Por la correspondencia volumen-frontera, una interfaz donde cambia el número de Chern total bajo la brecha soporta modos de borde quirales unidireccionales con velocidad de grupo v_g de un solo signo. En 2009, Wang, Chong, Joannopoulos y Soljačić (Nature, DOI 10.1038/nature08293) demostraron experimentalmente este transporte electromagnético de borde unidireccional e inmune a la retrodispersión en frecuencias de microondas dentro de un cristal fotónico magnetoóptico de varillas de ferrita, rodeando grandes dispersores metálicos sin retroreflexión medible.",
 'act1_stakes_es': 'Rastrear la física de ondas desde la fase geométrica de Michael Berry en 1984 hasta los metamateriales topológicos modernos revela por qué la ingeniería de ondas clásica alcanzó un obstáculo fundamental. Durante más de un siglo, las telecomunicaciones y el diseño de chips fotónicos dependieron de la interferencia constructiva y el guiado por índice. Pero a medida que los microchips se redujeron a escalas nanométricas, la localización de Anderson se hizo presente: la mínima rugosidad microscópica en las paredes laterales de silicio grabadas dispersaba la luz hacia atrás, provocando ondulaciones de resonancia de Fabry–Pérot destructivas y comprometiendo la integridad de la señal. Las guías de onda tradicionales son simétricas bajo la inversión temporal, lo que significa que cada estado de propagación hacia adelante tiene un gemelo idéntico en sentido inverso. Si un obstáculo dispersa la onda, la energía se filtra naturalmente hacia ese canal inverso. Haldane y Raghu rompieron esta simetría fundamental. Al dotar al material volumétrico de invariantes topológicos no nulos, aseguraron que el canal de propagación inversa simplemente no exista en el borde, convirtiendo un frágil equilibrio de interferencia en una propiedad protegida por la topología.',
 'pullquote_es': '"Cuando la zona de Brillouin volumétrica posee un número de Chern entero no nulo, la retrodispersión en la frontera no es simplemente suprimida: literalmente no existe ningún estado de propagación inversa en la brecha de banda hacia el cual la onda pueda dispersarse."',
 'act2_analogy_es': 'Una fibra óptica convencional es como un camino de montaña estrecho de doble sentido donde una roca caída obliga al tráfico a detenerse y retroceder. Una guía de onda de Chern topológica es como una autopista dividida de varios carriles donde cada carril viaja hacia adelante en una sola dirección. Cuando los conductores encuentran un vehículo averiado o un giro pronunciado, simplemente maniobran a su alrededor y siguen avanzando, porque poner el auto en reversa es físicamente imposible.',
 'act2_plain_primer_es': 'Analicemos cómo nuestras dos perillas de ajuste controlan esta autopista de ondas libre de retrodispersión. La primera perilla es la Masa de Ruptura de la Inversión Temporal. En un cristal estándar, la luz se mueve igual de bien hacia adelante o hacia atrás. Al girar esta perilla, se aplica una torsión magnética o giromagnética a las varillas de la red, rompiendo ese equilibrio. Una vez que esta perilla supera la barrera de simetría interna del cristal, ocurre una transición de fase topológica: se abre un canal unidireccional protegido a lo largo del borde exterior. La segunda perilla es la Perturbación por Defecto de la Red. Esta perilla simula fallas de fabricación del mundo real, introduciendo varillas faltantes, grietas estructurales y giros bruscos de noventa grados. En una guía de onda normal, aumentar la gravedad del defecto provoca que más de la mitad de la luz entrante se refleje hacia atrás. En el estado topológico, la luz fluye suavemente alrededor de cada obstáculo, preservando casi el cien por ciento de la transmisión hacia adelante, independientemente de qué tan irregular sea la trayectoria.',
 'act2_intuition_es': "Al integrar la óptica de ondas de Bragg periódicas del Folio P.08 con la geometría diferencial del Folio M.08, considera un cristal fotónico de panal 2D cuyo punto de Dirac en el vector de onda K tiene un hamiltoniano de Bloch efectivo de dos bandas H(q) = v_D * (tau_z * q_x * sigma_x + q_y * sigma_y) + (m_P + tau_z * m_T) * sigma_z, donde tau_z = +/-1 indexa los valles K y K\', m_P es la masa que rompe la inversión espacial y m_T es la masa que rompe la inversión temporal. La curvatura de Berry de la banda inferior se concentra cerca de cada valle como Omega_-(q) = tau_z * v_D^2 * M_tau / (2 * (v_D^2 * |q|^2 + M_tau^2)^(3/2)) con M_tau = m_P + tau_z * m_T. La integración sobre ambos valles produce el número de Chern entero C = (sgn(m_P + m_T) - sgn(m_P - m_T)) / 2. Siempre que |m_T| > |m_P|, el número de Chern salta a |C| = 1, abriendo una brecha de banda topológica Delta_omega / omega_0 donde un único modo de borde quiral atraviesa la brecha y encamina, en el modelo, el 99.8% de la potencia de la onda alrededor de esquinas de 90° sin retroreflexión de Fabry–Pérot. Los números de Chern de tales estructuras de banda pueden computarse numéricamente; librerías de redes de tensores abiertas como ITensor/ITensors.jl (https://github.com/ITensor/ITensors.jl, DOI 10.21468/SciPostPhysCodeb.4) sirven para cálculos de red relacionados, y las referencias del folio fueron verificadas en el índice de citas Scite (DOI 10.1162/qss_a_00146).",
 'act2_deepening_es': 'El mecanismo matemático más profundo que vincula la topología del volumen con el transporte de frontera es la correspondencia volumen-frontera (bulk-boundary correspondence). En términos geométricos, la curvatura de Berry actúa como un campo magnético efectivo que reside dentro del espacio de momento (la zona de Brillouin). Cuando se integra esta curvatura sobre todo el toro cerrado de la zona de Brillouin, la cuantización de tipo Gauss–Bonnet obliga a que el flujo total sea un múltiplo entero exacto de dos pi: el número de Chern C. Si un cristal con número de Chern C = 1 hace interfaz con aire o con un aislante trivial donde C = 0, la diferencia en el invariante topológico Delta_C = 1 implica, por la correspondencia volumen-frontera, la existencia física de exactamente un estado de frontera quiral sin brecha que cruza la brecha de energía del volumen. Debido a que la relación de dispersión de este modo de borde tiene una velocidad de grupo estrictamente positiva v_g = d_omega/dk en toda la brecha de banda operativa, literalmente no hay estados disponibles a esa frecuencia que viajen en la dirección opuesta. En consecuencia, la retrodispersión elástica está prohibida por la topología y no por una delicada cancelación de fase.',
 'act4_human_ai_es': 'Conectando los metamateriales acústicos de sublongitud de onda del Folio E.03, los difusores acústicos del Folio A.05 y la fotónica de Bragg del Folio P.08, los investigadores exploran prototipos de laboratorio de guías acústicas topológicas y resonadores fotónicos de silicio tolerantes al desorden (Ozawa et al., 2019).',
 'act4_deepening_es': 'En los laboratorios de fotónica de vanguardia, los investigadores utilizan redes neuronales generativas y optimización topológica para automatizar el diseño inverso de metamateriales topológicos. En lugar de depender de pines de panal idealizados, los modelos de aprendizaje automático descubren formas dieléctricas aperiódicas complejas que maximizan el ancho de la brecha de banda topológica mientras minimizan los requisitos de polarización magnética. Estos flujos de descubrimiento automatizados se conectan con solucionadores electromagnéticos de código abierto para sintetizar láseres topológicos en chip, aisladores ópticos y resonadores de microanillo de Q ultra alto. La frontera abierta se centra en trasladar la protección topológica de los dominios de microondas e infrarrojos a la luz visible a temperatura ambiente y a circuitos nanofotónicos integrados sin imanes externos voluminosos. Mediante campos de gauge sintéticos, modulación optomecánica o condensados polaritónicos no lineales, los físicos investigan conmutadores fotónicos topológicos reconfigurables orientados a encaminar señales ópticas con baja pérdida por retrodispersión (Ozawa et al., 2019). Si estos diseños logran integrarse en la fotónica de silicio a escala de oblea, podrían ayudar a reducir las pérdidas por dispersión debidas a defectos litográficos submicrónicos, aunque persiste la absorción del material. Estos circuitos de luz autocorrectores prometen convertirse en las columnas vertebrales fundamentales para los procesadores cuánticos ópticos de próxima generación y las interconexiones fotónicas tolerantes a fallos.',
 'disc_body_es': 'Sintetizando las monografías de ondas acústicas y ópticas de los Folios E.03, A.05, A.08 y P.08, F. Duncan M. Haldane & Srinivas Raghu (Phys. Rev. Lett. DOI 10.1103/PhysRevLett.100.013904) propusieron que una curvatura de Berry no nula en cristales fotónicos con efecto Faraday puede crear autopistas de borde quirales C = +1 protegidas topológicamente e inmunes al desorden.',
 'steps_es': [
     "Etapa 1 (Degeneración de Dirac en panal, continuando Óptica de Bragg P.08): Un cristal fotónico de panal con simetría de inversión y reversión temporal exhibe conos de Dirac sin brecha en K y K'.",
     "Etapa 2 (Apertura de brecha de Faraday de Haldane–Raghu, DOI 10.1103/PhysRevLett.100.013904): En el modelo ilustrativo del folio, romper la simetría T con m_T = 0.55 > m_P = 0.25 invierte la masa del valle K\' y abre una brecha de banda topológica de modelo del 14.2%.",
     'Etapa 3 (Flujo de Berry cuantizado y número de Chern C = +1): La integración de la curvatura de Berry Ω_-(k) a través de la zona de Brillouin produce C = +1, lo que implica un estado de frontera quiral sin brecha.',
     'Etapa 4 (Curva de 90° sin retrodispersión y omisión de defectos): En el modelo ilustrativo del folio, con un desorden σ_def = 0.30, la onda de borde unidireccional mantiene una transmisión directa del 99.8%; la figura no proviene de un experimento.',
 ],
 'rules_es': [
     "Evalúa las masas de Dirac de valle M_K = m_P + m_T y M_K\' = m_P - m_T (de modo que m_T > m_P > 0 invierte M_K\') y calcula el primer número de Chern C = (sgn(m_P + m_T) - sgn(m_P - m_T)) / 2.",
     'Verificar la condición de fase topológica |m_T| > |m_P| (|C| = 1) y el ancho relativo de la brecha de banda Delta_omega / omega_0 proporcional a ||m_T| - |m_P||.',
     'Invocar la correspondencia volumen-frontera (bulk-boundary) Delta_C = C_bulk - C_clad para contar el número de modos de borde quirales unidireccionales inmunes a la retrodispersión de Anderson.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Transición de fase topológica |m_T| > |m_P|): Desplaza la intensidad de ruptura de la inversión temporal m_T desde 0.05, cruzando el límite crítico m_T = m_P = 0.25, hasta 0.85. Observa cómo el número de Chern salta de C = 0 (aislante trivial) a C = +1 (aislante de Chern topológico).',
     'Experimento 2 (Inmunidad a defectos y obstáculos de esquina de 90°): Aumenta la perturbación de defecto estructural sigma_def de 0.0 a 0.80 en el modelo ilustrativo. Compara cómo la fase trivial (C = 0) cae del 92.0% al 24.0% de transmisión directa modelada (hasta 76.0% de pérdida en sigma_def = 0.80), mientras que el modo de borde topológico C = +1 se mantiene entre 99.9% y 99.6% de transmisión directa modelada.',
     'Experimento 3 (De la fase de Berry al biosensor en chip): Sigue las etapas 1 a 4 para inspeccionar la división del cono de Dirac, los monopolos de curvatura de Berry, la dispersión de borde quiral y las cavidades de biosensores inmunes al desorden.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Glorieta de autopista multidireccional de un solo sentido',
     'analogy_sub': 'El tráfico fluye sin problemas alrededor de obstáculos caídos sin retroceder',
     'force_a_title': 'Ruptura de la inversión temporal m_T',
     'force_a_sub': 'Invierte la masa del valle de Dirac y genera un flujo de Berry no nulo',
     'force_b_title': 'Desorden por defecto de red σ_def',
     'force_b_sub': 'Introduce curvas pronunciadas de 90 grados y ausencia de varillas de la red',
     'threshold_title': 'Transición de inversión de Chern |m_T| > |m_P|',
     'threshold_pass': 'Modo de borde de Chern cuantizado C = +1 (transmisión del modelo 99.8%)',
     'threshold_fail': 'Fase trivial (C = 0): 66.5% de transmisión directa en el modelo con σ_def = 0.30',
 },
 'sidenote_1_es': {
     'body': 'Mientras que los espejos de Bragg en el Folio P.08 dependen de una cancelación de fase frágil que se rompe si una capa se raya, el invariante C = +1 de un aislante de Chern no puede cambiar sin cerrar la brecha de banda total del volumen.',
     'kicker': 'NOTA LATERAL P.10-A · SINTETIZANDO ACÚSTICA E.03 Y ÓPTICA DE BRAGG P.08',
 },
 'sidenote_2_es': {
     'body': 'Los resonadores de microanillo topológicos inmunes a la rugosidad de las paredes laterales permiten la detección óptica sin marcadores de cápsides virales individuales y nanopartículas lipídicas de 65 nm con un Q alto.',
     'kicker': 'NOTA LATERAL P.10-B · BIOSENSORES TOPOLÓGICOS PARA QC DE NANOPARTÍCULAS',
 },
}
