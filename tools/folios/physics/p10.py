#!/usr/bin/env python3
"""Folio P.10 (PHYSICS): Topological Photonics, Haldane–Raghu Photonic Chern Insulators, Berry Curvature & Backscatter-Free Chiral Edge Waveguides."""
from __future__ import annotations

SLUG = 'p10'

PILLAR = 'physics'

FOLIO = {'category_code': 'P',
 'colophon': {'benchmarks': 'm_T = 0.55 > m_P = 0.25 ⇒ C = +1 · Δω/ω_0 = 14.2% (47.3|m_T−m_P| model) · T_forward = 99.8% (illustrative model)',
              'bridge': 'Synthesizes E.03/A.05/P.08 · Disorder-Tolerant Waveguides & Optical Cavities',
              'identifier': 'P.10 · Haldane–Raghu Topological Photonics & Berry Curvature',
              'kernels': 'Berry Curvature Ω_n(k) · First Chern Invariant C_n ∈ ℤ · FHS Lattice Plaquette Check'},
 'current_edition': 'REV 1.0',
 'date_published': '2026-11-03',
 'date_redated': '2026-11-03',
 'folio_id': 'P.10',
 'governing_law': 'C_n = (1/2π) ∮_{BZ} Ω_n(k) d²k ∈ ℤ · Ω_n = i⟨∇_k u_n | × | ∇_k u_n⟩ · |m_T| > '
                  '|m_P| ⇒ |C| = 1',
 'governing_law_latex': r"C_n = \frac{1}{2\pi}\oint_{\mathrm{BZ}} \Omega_n(k)\,d^2k \in \mathbb{Z}, \\ \Omega_n = i\langle \nabla_k u_n | \times | \nabla_k u_n \rangle, \\ |m_T| > |m_P| \;\Longrightarrow\; |C| = 1",
 'kernel_verdict': 'Checked against stdlib Berry-flux & FHS lattice script',
 'kernel_verdict_es': 'Comprobado con el script stdlib de flujo de Berry y red FHS',
 'lineage_mode': 'TRIAD_SYNTHESIS · Synthesizes E.03/A.05 Acoustic Metamaterials & A.08/P.08 '
                 'Photonic Interference',
 'parent_folios': ['E.03', 'A.05', 'A.08', 'P.08'],
 'pillar': 'physics',
 'primary_kernel': 'skills/physics/p10/verify_p10_haldane_chern.py',
 'reading_time': '11 MIN READ',
 'readouts': [{'label': 'Topological Chern Invariant', 'value': 'C = +1 (Topological Phase)'},
              {'label': 'Relative Bandgap (Δω / ω_0)', 'value': '14.2% (|m_T − m_P| model gap)'},
              {'label': 'Forward Defect Transmission', 'value': '99.8% (illustrative model)'},
              {'label': 'Bulk-Boundary Verdict', 'value': 'EDGE MODE EXPECTED (C ≠ 0, MODEL)'}],
 'revisions': [{'date': '2026-11-03',
                'edition': 'REV 1.0',
                'opus': 'Updated with stdlib verifier skills/physics/p10/verify_p10_haldane_chern.py '
                        '(two-valley Berry quadrature + discrete Haldane FHS lattice Chern check) '
                        'and bilingual JS solver parity tests.',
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
           'summary': 'Scite index entry [observed: Scite ML citation classification, accessed '
                      '2026-11-08] for Haldane & Raghu (DOI 10.1103/PhysRevLett.100.013904): '
                      '3,094 citing publications (distinct from statement tallies: 22 supporting, '
                      '2,194 mentioning, 1 contrasting) and no retraction notice. Counts describe '
                      "that 2008 paper, not this folio's illustrative slider model."},
 'sidenote_1': {'body': 'Unlike Bragg mirrors in Folio P.08, which rely on phase cancellation that '
                        "degrades when a layer is scratched, a Chern insulator's integer C = +1 "
                        'cannot jump to 0 without closing the bulk bandgap at |m_T| = |m_P|.',
                'kicker': 'SIDENOTE P.10-A · SYNTHESIZING E.03 ACOUSTICS & P.08 BRAGG OPTICS'},
 'sidenote_2': {'body': 'Ozawa et al. (2019) note that scaling non-reciprocal photonic Chern '
                        'insulators from microwaves to optical frequencies remains limited by weak '
                        'magneto-optical response, material absorption, and out-of-plane radiation.',
                'kicker': 'SIDENOTE P.10-B · PRACTICAL LIMITS AT OPTICAL WAVELENGTHS'},
 'skill': {'description': 'AI-agnostic wave-physics skill for Haldane-Raghu photonic Chern '
                          'insulators, two-valley Berry curvature quadrature, discrete FHS lattice '
                          'Chern checks, and the folio illustrative slider model.',
           'filename': 'topological-photonics-haldane-chern-SKILL.md',
           'name': 'topological-photonics-haldane-chern',
           'rules': ["Evaluate valley Dirac masses M_K = m_P + m_T and M_K' = m_P - m_T (with "
                     'fixed m_P = 0.25) and compute First Chern Number C = (sgn(M_K) - sgn(M_K\')) / 2; '
                     'flag gap closing (C undefined) when |m_T| == |m_P|.',
                     'Cross-check continuum Berry curvature quadrature against the discrete '
                     'Fukui-Hatsugai-Suzuki (FHS) plaquette sum in '
                     'skills/physics/p10/verify_p10_haldane_chern.py (C = +1 at m_T = 0.55, C = 0 '
                     'at m_T = 0.15, C = -1 at m_T = -0.55).',
                     'Disclose that the page slider bandgap (47.3 * |m_T - m_P|) and forward '
                     'transmission curves (max(96.5, 99.9 - 0.4*sigma_def) for C=+1; '
                     'max(18.0, 92.0 - 85.0*sigma_def) for C=0 and at the gap-closing boundary '
                     'm_T = m_P) are illustrative teaching formulas, not FDTD simulations or lab data.']},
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
 'spec_plate': {'body': 'Explanatory teaching model, not a tested device: conceptual topological '
                        'photonic crystal waveguide illustrating chiral edge routing around sharp '
                        'bends; real optical losses and magnetic bias limits are omitted.',
                'division': 'INTEGRATED PHOTONICS & ACOUSTIC METAMATERIALS / IEEE',
                'meta': 'Illustrative model; Haldane & Raghu (2008) theory & Wang et al. (2009) '
                        'microwave observation',
                'title': 'Haldane–Raghu Photonic Chern Waveguide (Explanatory Model)'},
 'status_badge': 'TOPOLOGICAL PHOTONICS · REV 1.0',
 'steps': ['Stage 1 (Honeycomb Dirac Degeneracy, Continuing P.08 Bragg Optics): A honeycomb '
           'photonic crystal with both time-reversal and inversion symmetry hosts gapless Dirac '
           "cones at the K and K' Brillouin-zone corners.",
           'Stage 2 (Haldane–Raghu Faraday Gap Opening, DOI 10.1103/PhysRevLett.100.013904): With '
           'fixed m_P = 0.25, setting m_T = 0.55 inverts M_K\' = m_P − m_T = −0.30; the folio '
           'linear scaling 47.3|m_T − m_P| prints a 14.2% illustrative model gap (0.0% at m_T = 0.25).',
           'Stage 3 (Quantized Berry Flux & Chern Number C = +1): Both continuum valley quadrature '
           'and discrete FHS lattice plaquettes on the 2D Haldane Hamiltonian give C = +1 for '
           'm_T = 0.55, C = 0 for m_T = 0.15, and C = −1 for m_T = −0.55.',
           'Stage 4 (Illustrative Defect-Routing Readout): At σ_def = 0.30, the slider piecewise '
           'model prints 99.8% forward transmission for C = +1 (99.9 − 0.4 σ_def) versus 66.5% '
           'for C = 0 (92.0 − 85.0 σ_def); these are illustrative formulas, not measured data.'],
 'subtitle': 'Synthesizing Folios E.03, A.05, A.08, and P.08: how broken time-reversal symmetry '
             'and integer Chern numbers create one-way electromagnetic edge channels in an '
             'explanatory two-valley model.',
 'title': 'Topological Photonics, Haldane–Raghu Photonic Chern Insulators, Berry Curvature & '
          'Backscatter-Free Chiral Edge Waveguides',
 'volume': 5,
 'volume_code': 'VOL. 05',
 'word_count': '2,730 WORDS'}

LONGFORM_DATA = {'reading_time': '11 MIN READ',
 'word_count': '2,730 WORDS',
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
           'summary': 'Scite index entry [observed: Scite ML citation classification, accessed '
                      '2026-11-08] for Haldane & Raghu (DOI 10.1103/PhysRevLett.100.013904): '
                      '3,094 citing publications (distinct from statement tallies: 22 supporting, '
                      '2,194 mentioning, 1 contrasting) and no retraction notice. Counts describe '
                      "that 2008 paper, not this folio's illustrative slider model."},
 'act1_title': 'Act I — Synthesizing E.03, A.05, A.08 & P.08: How Berry Curvature Creates '
               'One-Way Light & Sound Highways',
 'act1_dropcap': 'In March 2005, Princeton physicists F. Duncan M. Haldane and Srinivas Raghu asked '
                 'a startling question about light. For decades, physicists treated one-way '
                 'boundary currents as a fragile quantum effect reserved for cold electrons inside '
                 'strong magnetic fields. Haldane and Raghu tested whether ordinary light waves '
                 'moving through a regular grid of transparent rods could share that same '
                 'topological protection. Back in 1988, Haldane had studied a honeycomb lattice '
                 'where breaking time-reversal symmetry gave energy bands an integer winding '
                 'invariant without uniform magnetic fields. Applying that idea to classical '
                 'electromagnetic waves, the pair added a magnetic optical twist to a hexagonal '
                 'rod array. That twist opens a directional frequency gap and turns the boundary '
                 'between opposite domains into a one-way channel for light. Around sharp bends or '
                 'missing rods, backward reflection stays suppressed when material absorption '
                 'remains low.',
 'act1_body': 'In that study (Physical Review Letters, January 2008, DOI '
              '10.1103/PhysRevLett.100.013904), Haldane and Raghu proposed theoretically that '
              'topological Chern band invariants extend from quantum electrons to classical '
              'electromagnetic waves when time-reversal symmetry is broken in a periodic medium '
              '(breaking spatial inversion symmetry leaves the Chern number at zero). Starting '
              'from Dirac-cone degeneracies at the corners of a two-dimensional hexagonal '
              'dielectric-rod crystal and adding a non-reciprocal Faraday perturbation, they opened '
              'a directional bandgap whose Bloch bands carry non-zero Berry curvature and integer '
              'First Chern Numbers. By bulk-boundary correspondence, an interface where the total '
              'Chern number below the gap changes hosts unidirectional chiral edge modes. In 2009, '
              'Wang, Chong, Joannopoulos, and Soljačić (Nature, DOI 10.1038/nature08293) '
              'experimentally observed this one-way, backscattering-immune electromagnetic edge '
              'transport at microwave frequencies in a magneto-optical ferrite-rod photonic '
              'crystal, routing waves past metallic scatterers without measurable back-reflection.',
 'pullquote': '"When the bulk Brillouin zone carries a non-zero integer Chern number, '
              'backscattering at the boundary is suppressed because no backward-propagating edge '
              'state exists inside the bulk bandgap."',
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
                 'Wang, Chong, Joannopoulos & Soljačić observe unidirectional '
                 'backscattering-immune microwave edge modes around metallic obstacles at MIT '
                 '(DOI 10.1038/nature08293).')],
 'act2_title': 'Act II — How It Actually Works: Berry Curvature Ω_n(k), Chern Invariants & '
               'Bulk-Boundary Protection',
 'act2_intuition': 'Uniting the periodic Bragg optics of Folio P.08 with the differential geometry '
                   'of Folio M.08, consider a 2D honeycomb photonic crystal whose Dirac points at '
                   'K and K\' follow the two-band valley Hamiltonian H(q) = v_D * (tau_z * q_x * '
                   'sigma_x + q_y * sigma_y) + M_tau * sigma_z, where tau_z = +1 at K and −1 at '
                   'K\', and M_tau = m_P + tau_z * m_T combines inversion-breaking mass m_P and '
                   'time-reversal-breaking mass m_T. The lower-band Berry curvature concentrates '
                   'near each valley as Omega_-(q) = tau_z * v_D^2 * M_tau / (2 * (v_D^2 * |q|^2 + '
                   'M_tau^2)^(3/2)). Integrating over both valleys yields C = (1 / 2*pi) * '
                   'oint_{BZ} Omega_-(k) d^2k = (sgn(m_P + m_T) − sgn(m_P − m_T)) / 2, which '
                   'matches an independent discrete Fukui–Hatsugai–Suzuki (FHS) plaquette sum on '
                   'the full Haldane honeycomb Hamiltonian (skills/physics/p10/verify_p10_haldane_chern.py). '
                   'With fixed m_P = 0.25, setting m_T = 0.55 gives M_K = +0.80, M_K\' = −0.30, and '
                   'C = +1; at m_T = 0.25, M_K\' = 0 closes the bulk gap so C is undefined; at '
                   'm_T = 0.15, both masses stay positive and C = 0. For the interactive lab, this '
                   'folio uses an assumed linear bandgap scaling Δω/ω_0 = 47.3 * |m_T − m_P| '
                   '(14.2% at m_T = 0.55; 4.7% at m_T = 0.15) and illustrative piecewise forward '
                   'transmission formulas: max(96.5, 99.9 − 0.4 * σ_def) for C = +1 (99.8% at '
                   'σ_def = 0.30) and max(18.0, 92.0 − 85.0 * σ_def) for C = 0 and at the '
                   'gap-closing boundary m_T = m_P (66.5% at σ_def = 0.30). Open tensor-network '
                   'tools like ITensor/ITensors.jl '
                   '(https://github.com/ITensor/ITensors.jl, DOI 10.21468/SciPostPhysCodeb.4) serve '
                   'related lattice computations, and references were checked via Scite (DOI '
                   '10.1162/qss_a_00146).',
 'act2_analogy': 'Picture a divided expressway where every lane runs forward with no reverse ramp. '
                 'When a stalled truck blocks the right lane, traffic curves into the open lane '
                 'and keeps moving ahead. A chiral edge mode behaves much the same way inside its '
                 'bandgap: with no backward state available at that frequency, elastic reflection '
                 'around a missing rod is suppressed. Where the analogy stops: real photonic '
                 'crystals still lose energy to material absorption and out-of-plane radiation, '
                 'and closing the bulk bandgap when the magnetic twist matches the crystal '
                 'symmetry barrier destroys the one-way edge state altogether.',
 'walkthrough': ['Experiment 1 (Topological Phase Transition & Gap Closing at m_T = 0.25): Drag '
                 'Time-Reversal Breaking Mass m_T from 0.05 across the critical Dirac gap-closing '
                 'point m_T = m_P = 0.25 (where C is undefined and model gap hits 0.0%) up to '
                 '0.90. Watch the Chern number jump from C = 0 (trivial) to C = +1 (topological).',
                 'Experiment 2 (Illustrative Disorder Response σ_def): Sweep Lattice Defect '
                 'Perturbation σ_def from 0.0 to 0.80. In the folio illustrative curves, the '
                 'trivial phase (C = 0) falls from 92.0% to 24.0% (a 68.0-point drop, or 76.0% '
                 'loss from 100%, at σ_def = 0.80), while the C = +1 curve stays between 99.9% '
                 'and 99.6% (99.8% at σ_def = 0.30).',
                 'Experiment 3 (Berry Flux & Lattice Check): Step through Stages 1 to 4 to inspect '
                 'Dirac-cone splitting, valley mass inversion, FHS lattice Chern numbers, and the '
                 'boundary between the integer topological invariant and the illustrative slider '
                 'curves.'],
 'act4_title': 'Act IV — Topological Wave Engineering, Archive Triad & Open Experimental Hurdles',
 'act4_human_ai': 'Connecting Folio E.03\'s sub-wavelength acoustic metamaterials, Folio A.05\'s '
                  'room-acoustics diffusers, and Folio P.08\'s Bragg photonics, researchers are '
                  'exploring laboratory prototypes of topological acoustic waveguides and '
                  'disorder-tolerant photonic resonators (Ozawa et al., 2019).',
 'cf_bridge': 'Standalone Wave-Physics Flagship & Triad Synthesis (E.03 + A.05 + P.08 -> P.10): '
              'Written for optical physicists, metamaterial engineers, and photonics researchers. '
              'Open research question: whether low-loss topological optical cavities can one day '
              'reduce sidewall-roughness scatter in compact microfluidic particle sensors remains '
              'untested at optical wavelengths due to material absorption and weak magnetic '
              'response (Ozawa et al., 2019).',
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
             'Haldane, F. D. M. (1988). Model for a quantum Hall effect without Landau levels: '
             'Condensed-matter realization of the "parity anomaly". Physical Review Letters, '
             '61(18), 2015–2018.',
             'Fukui, T., Hatsugai, Y., & Suzuki, H. (2005). Chern numbers in discretized Brillouin '
             'zone: Efficient method of computing (spin) Hall conductances. Journal of the '
             'Physical Society of Japan, 74(6), 1674–1677.',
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
        '            <circle id="tp-p10-op-dot" cx="517.1" cy="103.9" r="6" fill="var(--tp-verdigris)"/>\n'
        '            <text x="382" y="115" font-size="9.5" fill="var(--tp-verdigris)">One-Way '
        'Chiral Edge State (v_g = dω/dk &gt; 0)</text>\n'
        '            <text id="tp-p10-gap-text" x="382" y="206" font-size="10" '
        'fill="var(--tp-prussian)">Model Topological Bandgap Δω/ω_0 = 14.2% (C = +1)</text>\n'
        '          </svg>',
 'act1_plain_bridge': 'In plain words, light inside a regular fiber behaves like cars on a narrow '
                      'two-way mountain road. When a rockslide blocks a lane, cars brake and turn '
                      'back. In ordinary optical circuits, a tiny scratch, dust speck, or sharp '
                      'corner sends part of the beam straight backward. That reflection wastes '
                      'power and scrambles signals. Topological photonics addresses this by '
                      'building a one-way boundary channel for light. By giving a crystal lattice '
                      'a directional magnetic twist, physicists remove backward-moving states '
                      'inside a target frequency band. Because no backward path exists at that '
                      'frequency, an incoming wave has nowhere to bounce. When the beam meets a '
                      'missing rod or a ninety-degree bend, it detours around the flaw and keeps '
                      'moving forward. Real crystals still absorb some light, and bulk leakage '
                      'remains a practical limit. Even so, the geometry offers a calmer route for '
                      'optical links and compact sensors.',
 'act1_stakes': "Tracing wave physics from Michael Berry's 1984 geometric phase to modern "
                'photonic crystals explains why classical waveguides hit a hard scattering limit. '
                'Conventional optical chips rely on index guiding and constructive interference. '
                'As etched silicon waveguides shrink, microscopic sidewall roughness scatters '
                'light backward and creates Fabry–Pérot ripples that degrade signals. Because '
                'ordinary waveguides obey time-reversal symmetry, every forward mode shares its '
                'frequency with an equal backward twin. Any flaw couples energy into that reverse '
                'channel. Haldane and Raghu broke time-reversal symmetry so that bulk bands carry '
                'a non-zero Chern number, removing the backward edge state inside the gap.',
 'act2_plain_primer': 'Two controls drive the illustrative model below. Time-Reversal Breaking '
                      'Mass adjusts the magnetic twist applied to the crystal lattice against a '
                      'fixed symmetry barrier of 0.25. Below 0.25 the crystal sits in a trivial '
                      'phase, at 0.25 the bulk bandgap closes so the topological count is '
                      'undefined, and above 0.25 a one-way edge channel opens. Lattice Defect '
                      'Perturbation dials up simulated flaws such as missing rods or ninety-degree '
                      'bends. In the illustrative slider curves, defect loss grows steeply in the '
                      'trivial phase while staying near flat in the topological phase; real '
                      'crystals still face absorption and radiation loss.',
 'distill_diagram': {'analogy_title': 'Divided One-Way Expressway Detour',
                     'analogy_sub': 'Traffic curves around a stalled vehicle with no reverse ramp',
                     'force_a_title': 'Time-Reversal Breaking m_T',
                     'force_a_sub': 'Inverts valley mass M_K\' above m_P = 0.25 to yield C = +1',
                     'force_b_title': 'Lattice Defect Disorder σ_def',
                     'force_b_sub': 'Tests illustrative forward transmission against bends and flaws',
                     'threshold_title': 'Chern Inversion Transition |m_T| > |m_P| (Gap Closes at 0.25)',
                     'threshold_pass': 'Quantized Chern C = +1 edge mode (model transmission 99.8%)',
                     'threshold_fail': 'Trivial phase (C = 0): 66.5% model forward transmission at σ_def = 0.30'},
 'act2_deepening': 'Bulk-boundary correspondence connects the interior band topology to edge '
                   'transport. Geometrically, Berry curvature plays the role of an effective '
                   'magnetic field across the closed torus of the Brillouin zone. Integrating '
                   'that curvature over the torus quantizes the total flux to an integer multiple '
                   'of two pi: the First Chern Number C. Where a C = +1 crystal meets air or a '
                   'trivial C = 0 insulator, the invariant jump Delta_C = 1 implies a single '
                   'gapless chiral edge branch spanning the bulk bandgap. Its group velocity '
                   'v_g = d_omega/dk keeps one sign across the gap, so no counter-propagating '
                   'edge mode exists for elastic backscattering. That topological protection '
                   'still requires an open bulk gap and low material absorption.',
 'act4_deepening': 'Recent photonics research uses inverse design and topology optimization to '
                   'search for dielectric geometries that widen topological bandgaps while '
                   'lowering magnetic bias demands (Ozawa et al., 2019). The central engineering '
                   'challenge is moving from gigahertz microwave ferrite rigs to room-temperature '
                   'near-infrared and visible silicon chips where magneto-optical effects are '
                   'orders of magnitude weaker. Researchers are investigating synthetic gauge '
                   'fields, time modulation, and coupled-resonator lattices to mimic broken '
                   'time-reversal symmetry without bulky magnets. Whether such architectures can '
                   'outperform conventional low-loss waveguides once material absorption and '
                   'out-of-plane scattering are included remains an open experimental question.'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what a honeycomb topological photonic Chern insulator '
        'crystal routing a glowing unidirectional chiral light wave seamlessly around a sharp '
        '90-degree structural defect without backscattering would look like (artistic impression, '
        'not a measured structure)',
 'caption': 'Conceptual Vision Plate P.10-V (Imagining What It Would Look Like) · Artistic '
            'wave-physics visualization (synthesizing Folios E.03, A.05, A.08 & P.08) imagining a '
            'Haldane–Raghu topological photonic honeycomb lattice where quantized Berry curvature '
            '(C = +1) guides a chiral edge wave around a 90° obstacle.'}

DISPATCH = {'kicker': 'FRONTIER WAVE PHYSICS DISPATCH · SYNTHESIZING E.03, A.05, A.08 & P.08 · TOPOLOGICAL '
           'PHOTONICS',
 'headline': 'Haldane–Raghu Photonic Chern Insulators & Berry Curvature Suppress Backscattering Around Sharp Defects',
 'body': 'Synthesizing the acoustic and optical wave monographs of Folios E.03, A.05, A.08, and '
         'P.08, F. Duncan M. Haldane & Srinivas Raghu (Phys. Rev. Lett. DOI 10.1103/PhysRevLett.100.013904) '
         'proposed that non-zero Berry curvature in photonic crystals with a Faraday effect creates '
         'C = +1 chiral edge channels that suppress elastic backscattering around defects.'}

META_3D = ('Haldane–Raghu Berry Curvature & Chiral Edge Highway',
 'X/Z: Honeycomb Brillouin Zone (k_x, k_y) · Y: Quantized Berry Curvature Ω_-(k) & Edge Mode')

ES_TRANSLATION = {'title_es': 'Fotónica Topológica, Aislantes de Chern Fotónicos de Haldane–Raghu, Curvatura de '
             'Berry y Guías de Onda Quirales Libres de Retrodispersión',
 'subtitle_es': 'Sintetizando los Folios E.03, A.05, A.08 y P.08: cómo romper la simetría de '
                'inversión temporal y los números enteros de Chern crean canales electromagnéticos '
                'de borde en un solo sentido en un modelo explicativo de dos valles.',
 'why_es': 'Una guía óptica normal es como un camino de doble sentido donde una roca obliga a dar '
           'vuelta atrás; una guía topológica de Chern es como una autopista dividida de un solo '
           'sentido donde la luz rodea obstáculos dentro de su brecha de banda.',
 'bridge_es': 'Pregunta abierta de investigación: si las cavidades fotónicas topológicas de bajas '
              'pérdidas podrán reducir la dispersión por rugosidad en sensores microfluídicos '
              'sigue abierto a frecuencias ópticas por la absorción del material (Ozawa et al., 2019).',
 'plain_es': 'En palabras sencillas, la luz dentro de una fibra normal se comporta como autos en '
             'una carretera angosta de doble sentido. Si cae una roca en un carril, los autos '
             'frenan y dan vuelta atrás. En circuitos ópticos comunes, un rasguño diminuto, una '
             'mota de polvo o una curva cerrada devuelven parte del haz hacia atrás. Ese rebote '
             'desperdicia potencia y ensucia la señal. La fotónica topológica aborda este límite '
             'creando un canal de borde en un solo sentido para la luz. Al dar al cristal un giro '
             'magnético direccional, los físicos eliminan los estados en reversa dentro de una '
             'banda de frecuencias. Sin camino de regreso en esa frecuencia, la onda no tiene a '
             'dónde rebotar. Al encontrar una varilla faltante o una esquina de noventa grados, '
             'rodea el defecto y sigue adelante. Los cristales reales aún absorben algo de luz y '
             'las fugas siguen importando, pero esta geometría abre rutas más estables para '
             'enlaces ópticos y sensores.',
 'deep_es': 'La correspondencia volumen-frontera enlaza la topología interior con el borde. El '
            'primer control ajusta la ruptura de inversión temporal m_T frente a la barrera fija '
            'm_P = 0.25 y rige la brecha lineal ilustrativa 47.3|m_T − m_P|: debajo de 0.25 el '
            'cristal es trivial (C = 0), en m_T = 0.25 se cierra la brecha de Dirac y C queda '
            'indefinido, y arriba de 0.25 emerge C = +1 (comprobado por cuadratura de Berry y '
            'plaquetas FHS en verify_p10_haldane_chern.py). El segundo control σ_def rige las '
            'curvas ilustrativas de transmisión directa (99.9 − 0.4 σ_def para C = +1; '
            '92.0 − 85.0 σ_def para C = 0 y en el cierre de brecha), no mediciones de laboratorio.',
 'act1_dropcap_es': 'En marzo de 2005, los físicos de Princeton F. Duncan M. Haldane y Srinivas '
                    'Raghu plantearon una pregunta inesperada sobre la luz. Durante décadas, los '
                    'físicos trataron las corrientes de borde unidireccionales como un efecto '
                    'cuántico delicado reservado a electrones fríos bajo campos magnéticos '
                    'intensos. Haldane y Raghu estudiaron si las ondas de luz comunes dentro de '
                    'una red regular de varillas transparentes podían compartir esa protección '
                    'topológica. En 1988, Haldane había analizado una red de panal donde romper la '
                    'simetría de inversión temporal dotaba a las bandas de energía de un invariante '
                    'entero sin campos magnéticos uniformes. Al trasladar esa idea a las ondas '
                    'electromagnéticas clásicas, añadieron un giro magnetoóptico a un arreglo '
                    'hexagonal de varillas. Ese giro abre una brecha direccional de frecuencias y '
                    'convierte la frontera entre dominios opuestos en un canal de un solo sentido. '
                    'En curvas cerradas o varillas faltantes, la reflexión hacia atrás queda '
                    'suprimida mientras la absorción del material sea baja.',
 'act1_body_es': 'En ese estudio (Physical Review Letters, enero de 2008, DOI '
                 '10.1103/PhysRevLett.100.013904), Haldane y Raghu propusieron teóricamente que '
                 'los invariantes topológicos de banda de Chern se extienden de los electrones '
                 'cuánticos a las ondas electromagnéticas clásicas al romper la simetría de '
                 'inversión temporal en un medio periódico (romper la inversión espacial deja el '
                 'número de Chern en cero). Partiendo de degeneraciones de cono de Dirac en las '
                 'esquinas de un cristal hexagonal bidimensional de varillas dieléctricas y '
                 'añadiendo una perturbación de Faraday no recíproca, abrieron una brecha '
                 'direccional cuyas bandas de Bloch portan curvatura de Berry no nula y primeros '
                 'números de Chern enteros. Por la correspondencia volumen-frontera, una interfaz '
                 'donde cambia el número de Chern total bajo la brecha aloja modos de borde '
                 'quirales unidireccionales. En 2009, Wang, Chong, Joannopoulos y Soljačić '
                 '(Nature, DOI 10.1038/nature08293) observaron experimentalmente este transporte '
                 'de borde unidireccional sin retrodispersión en microondas dentro de un cristal '
                 'fotónico magnetoóptico de ferrita, rodeando obstáculos metálicos sin '
                 'retroreflexión medible.',
 'act1_stakes_es': 'Seguir la física de ondas desde la fase geométrica de Michael Berry en 1984 '
                   'hasta los cristales fotónicos modernos explica por qué las guías clásicas '
                   'chocan con un límite de dispersión. Los chips ópticos comunes dependen del '
                   'guiado por índice y de la interferencia constructiva. Al encoger las guías de '
                   'silicio grabadas, la rugosidad microscópica de sus paredes dispersa luz hacia '
                   'atrás y genera ondulaciones de Fabry–Pérot que degradan la señal. Como las '
                   'guías comunes respetan la simetría temporal, cada modo hacia adelante comparte '
                   'frecuencia con un gemelo hacia atrás. Cualquier defecto acopla energía a ese '
                   'canal inverso. Haldane y Raghu rompieron esa simetría para que las bandas de '
                   'volumen carguen un número de Chern no nulo, eliminando el estado de borde en '
                   'reversa dentro de la brecha.',
 'pullquote_es': '"Cuando la zona de Brillouin de volumen porta un número de Chern entero no nulo, '
                 'la retrodispersión en la frontera se suprime porque no existe un estado de borde '
                 'en sentido contrario dentro de la brecha de banda."',
 'act2_analogy_es': 'Piensa en una autopista dividida donde todos los carriles avanzan sin rampa '
                    'de retorno. Si un camión detenido bloquea el carril derecho, el tráfico rodea '
                    'el obstáculo por el carril libre y sigue adelante. Un modo de borde quiral '
                    'actúa de forma parecida dentro de su brecha de banda: sin un estado hacia '
                    'atrás a esa frecuencia, se suprime la reflexión elástica alrededor de una '
                    'varilla faltante. Dónde termina la analogía: los cristales fotónicos reales '
                    'aún pierden energía por absorción del material y radiación fuera del plano, y '
                    'cerrar la brecha de volumen cuando el giro magnético iguala la barrera de '
                    'simetría del cristal destruye por completo el modo de borde unidireccional.',
 'act2_plain_primer_es': 'El modelo ilustrativo de abajo responde a dos controles. La Masa de '
                         'Ruptura de Inversión Temporal ajusta el giro magnético aplicado a la red '
                         'frente a una barrera fija de simetría de 0.25. Debajo de 0.25 el cristal '
                         'es trivial, en 0.25 la brecha de volumen se cierra y el conteo topológico '
                         'queda indefinido, y arriba de 0.25 se abre un canal de borde en un solo '
                         'sentido. La Perturbación por Defecto de Red aumenta fallas simuladas como '
                         'varillas faltantes o esquinas de noventa grados. En las curvas '
                         'ilustrativas del deslizador, la pérdida crece rápido en la fase trivial '
                         'y casi no cambia en la fase topológica; los cristales reales aún sufren '
                         'absorción y pérdidas por radiación.',
 'act2_intuition_es': "Al unir la óptica periódica de Bragg del Folio P.08 con la geometría "
                      "diferencial del Folio M.08, considera un cristal fotónico de panal 2D cuyos "
                      "puntos de Dirac en K y K' siguen el hamiltoniano de dos bandas H(q) = v_D * "
                      "(tau_z * q_x * sigma_x + q_y * sigma_y) + M_tau * sigma_z, con tau_z = +1 "
                      "en K y −1 en K', y M_tau = m_P + tau_z * m_T combinando la masa de ruptura "
                      "espacial m_P y temporal m_T. La curvatura de Berry de la banda inferior es "
                      "Omega_-(q) = tau_z * v_D^2 * M_tau / (2 * (v_D^2 * |q|^2 + M_tau^2)^(3/2)). "
                      "Integrar sobre ambos valles da C = (1 / 2*pi) * oint_{BZ} Omega_-(k) d^2k = "
                      "(sgn(m_P + m_T) − sgn(m_P − m_T)) / 2, en acuerdo con la suma discreta de "
                      "plaquetas Fukui–Hatsugai–Suzuki (FHS) en el hamiltoniano completo de "
                      "Haldane (skills/physics/p10/verify_p10_haldane_chern.py). Con m_P = 0.25 "
                      "fijo, m_T = 0.55 da M_K = +0.80, M_K' = −0.30 y C = +1; en m_T = 0.25, "
                      "M_K' = 0 cierra la brecha y C queda indefinido; en m_T = 0.15, ambas masas "
                      "son positivas y C = 0. Para el laboratorio interactivo, este folio usa una "
                      "escala lineal asumida Δω/ω_0 = 47.3 * |m_T − m_P| (14.2% en m_T = 0.55; "
                      "4.7% en m_T = 0.15) y fórmulas ilustrativas por tramos de transmisión: "
                      "max(96.5, 99.9 − 0.4 * σ_def) para C = +1 (99.8% en σ_def = 0.30) y "
                      "max(18.0, 92.0 − 85.0 * σ_def) para C = 0 y en el cierre de brecha "
                      "m_T = m_P (66.5% en σ_def = 0.30). "
                      "Librerías abiertas como ITensor/ITensors.jl "
                      "(https://github.com/ITensor/ITensors.jl, DOI 10.21468/SciPostPhysCodeb.4) "
                      "sirven para cálculos de red relacionados, y las referencias se revisaron en "
                      "Scite (DOI 10.1162/qss_a_00146).",
 'act2_deepening_es': 'La correspondencia volumen-frontera conecta la topología interior de bandas '
                      'con el transporte en el borde. Geométricamente, la curvatura de Berry actúa '
                      'como un campo magnético efectivo sobre el toro cerrado de la zona de '
                      'Brillouin. Integrar esa curvatura sobre el toro cuantiza el flujo total en '
                      'un múltiplo entero de dos pi: el primer número de Chern C. Cuando un cristal '
                      'con C = +1 colinda con aire o un aislante trivial C = 0, el salto '
                      'Delta_C = 1 implica una única rama de borde quiral sin brecha que cruza la '
                      'brecha de volumen. Su velocidad de grupo v_g = d_omega/dk conserva un solo '
                      'signo en toda la brecha, así que no hay modo de borde en sentido opuesto '
                      'para retrodispersión elástica. Esa protección topológica aún requiere una '
                      'brecha abierta y baja absorción material.',
 'act4_human_ai_es': 'Conectando los metamateriales acústicos del Folio E.03, los difusores '
                     'acústicos del Folio A.05 y la fotónica de Bragg del Folio P.08, los '
                     'investigadores exploran prototipos de laboratorio de guías acústicas '
                     'topológicas y resonadores fotónicos tolerantes al desorden (Ozawa et al., '
                     '2019).',
 'act4_deepening_es': 'La investigación reciente en fotónica aplica diseño inverso y optimización '
                      'topológica para buscar geometrías dieléctricas que ensanchen las brechas '
                      'topológicas reduciendo el sesgo magnético (Ozawa et al., 2019). El reto '
                      'central de ingeniería es pasar de montajes de ferrita en microondas a chips '
                      'de silicio en infrarrojo cercano y luz visible a temperatura ambiente, donde '
                      'los efectos magnetoópticos son órdenes de magnitud más débiles. Los físicos '
                      'investigan campos de gauge sintéticos, modulación temporal y redes de '
                      'resonadores acoplados para imitar la ruptura temporal sin imanes '
                      'voluminosos. Si estas arquitecturas superan a las guías convencionales de '
                      'bajas pérdidas al incluir absorción y dispersión fuera del plano sigue '
                      'siendo una pregunta experimental abierta.',
 'disc_body_es': 'Sintetizando las monografías de ondas acústicas y ópticas de los Folios E.03, '
                 'A.05, A.08 y P.08, F. Duncan M. Haldane y Srinivas Raghu (Phys. Rev. Lett. DOI '
                 '10.1103/PhysRevLett.100.013904) propusieron que una curvatura de Berry no nula '
                 'en cristales fotónicos con efecto Faraday crea canales de borde quirales C = +1 '
                 'que suprimen la retrodispersión elástica alrededor de defectos.',
 'steps_es': [
     "Etapa 1 (Degeneración de Dirac en panal, continuando Óptica de Bragg P.08): Un cristal "
     "fotónico de panal con simetría temporal y de inversión presenta conos de Dirac sin brecha "
     "en las esquinas K y K' de la zona de Brillouin.",
     "Etapa 2 (Apertura de brecha de Faraday de Haldane–Raghu, DOI 10.1103/PhysRevLett.100.013904): "
     "Con m_P = 0.25 fijo, m_T = 0.55 invierte M_K' = m_P − m_T = −0.30; la escala lineal del "
     "folio 47.3|m_T − m_P| muestra una brecha ilustrativa de 14.2% (0.0% en m_T = 0.25).",
     'Etapa 3 (Flujo de Berry cuantizado y número de Chern C = +1): Tanto la cuadratura continua '
     'por valles como las plaquetas discretas FHS del hamiltoniano de Haldane 2D dan C = +1 para '
     'm_T = 0.55, C = 0 para m_T = 0.15 y C = −1 para m_T = −0.55.',
     'Etapa 4 (Lectura ilustrativa de desvío ante defectos): Con σ_def = 0.30, el modelo por '
     'tramos del deslizador muestra 99.8% de transmisión directa para C = +1 (99.9 − 0.4 σ_def) '
     'frente a 66.5% para C = 0 (92.0 − 85.0 σ_def); son fórmulas ilustrativas, no mediciones.',
 ],
 'rules_es': [
     "Evalúa las masas de Dirac de valle M_K = m_P + m_T y M_K' = m_P - m_T (con m_P = 0.25 fijo) "
     "y calcula C = (sgn(M_K) - sgn(M_K')) / 2; marca cierre de brecha (C indefinido) si |m_T| == |m_P|.",
     'Contrasta la cuadratura continua de curvatura de Berry con la suma discreta de plaquetas '
     'Fukui-Hatsugai-Suzuki (FHS) en skills/physics/p10/verify_p10_haldane_chern.py (C = +1 en '
     'm_T = 0.55, C = 0 en m_T = 0.15, C = -1 en m_T = -0.55).',
     'Declara que la brecha del deslizador (47.3 * |m_T - m_P|) y las curvas de transmisión '
     '(max(96.5, 99.9 - 0.4*sigma_def) para C=+1; max(18.0, 92.0 - 85.0*sigma_def) para C=0 y en '
     'el cierre de brecha m_T = m_P) son fórmulas didácticas ilustrativas, no mediciones.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Transición topológica y cierre de brecha en m_T = 0.25): Desplaza m_T desde '
     '0.05, pasando por el punto crítico m_T = m_P = 0.25 (donde C queda indefinido y la brecha '
     'cae a 0.0%), hasta 0.90. Observa el salto de C = 0 (trivial) a C = +1 (topológico).',
     'Experimento 2 (Respuesta ilustrativa al desorden σ_def): Recorre σ_def de 0.0 a 0.80. En las '
     'curvas ilustrativas del folio, la fase trivial (C = 0) baja de 92.0% a 24.0% (caída de 68.0 '
     'puntos, o 76.0% de pérdida respecto a 100%, en σ_def = 0.80), mientras la curva C = +1 sigue '
     'entre 99.9% y 99.6% (99.8% en σ_def = 0.30).',
     'Experimento 3 (Flujo de Berry y comprobación de red): Recorre las etapas 1 a 4 para revisar '
     'la apertura de Dirac, la inversión de masa, el número de Chern FHS y la frontera entre el '
     'invariante topológico entero y las curvas ilustrativas del deslizador.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Desvío en autopista dividida de un solo sentido',
     'analogy_sub': 'El tráfico rodea un vehículo detenido sin rampa de retorno',
     'force_a_title': 'Ruptura de inversión temporal m_T',
     'force_a_sub': "Invierte la masa del valle M_K' arriba de m_P = 0.25 para dar C = +1",
     'force_b_title': 'Desorden por defecto de red σ_def',
     'force_b_sub': 'Evalúa la transmisión directa ilustrativa ante curvas y fallas',
     'threshold_title': 'Transición de inversión de Chern |m_T| > |m_P| (cierre en 0.25)',
     'threshold_pass': 'Modo de borde de Chern cuantizado C = +1 (transmisión modelo 99.8%)',
     'threshold_fail': 'Fase trivial (C = 0): 66.5% de transmisión directa en el modelo con σ_def = 0.30',
 },
 'sidenote_1_es': {
     'body': 'A diferencia de los espejos de Bragg del Folio P.08, que dependen de una cancelación '
             'de fase frágil si una capa se raya, el entero C = +1 de un aislante de Chern no '
             'puede saltar a 0 sin cerrar la brecha de volumen en |m_T| = |m_P|.',
     'kicker': 'NOTA LATERAL P.10-A · SINTETIZANDO ACÚSTICA E.03 Y ÓPTICA DE BRAGG P.08',
 },
 'sidenote_2_es': {
     'body': 'Ozawa et al. (2019) señalan que llevar aislantes de Chern fotónicos no recíprocos '
             'de microondas a frecuencias ópticas sigue limitado por la respuesta magnetoóptica '
             'débil, la absorción del material y la radiación fuera del plano.',
     'kicker': 'NOTA LATERAL P.10-B · LÍMITES PRÁCTICOS EN FRECUENCIAS ÓPTICAS',
 },
}
