#!/usr/bin/env python3
"""Folio P.01 (PHYSICS): Non-Equilibrium Fluctuation-Dissipation Theorems and Allosteric Gating Energetics."""
from __future__ import annotations

SLUG = 'p01'

PILLAR = 'physics'

_SCITE = {
    'doi': '10.1088/0034-4885/75/12/126001',
    'fetched_on': '2026-11-08',
    'citing_publications': 4173,
    'supporting': 76,
    'mentioning': 5055,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index entry for Seifert 2012 (DOI 10.1088/0034-4885/75/12/126001), '
        'checked 2026-11-08 [observed: Scite ML citation classification]: 4,173 citing '
        'publications (76 supporting, 5,055 mentioning, 0 contrasting), 0 retractions.'
    ),
}

FOLIO = {
    'category_code': 'P',
    'colophon': {
        'benchmarks': 'Onsager 1931 · Keizer 1987 · Harada & Sasa 2005 · Csanády et al. 2006 · Seifert 2012 · Barato & Seifert 2015',
        'bridge': 'Hill–Keizer Non-Equilibrium Gating Cycle ↔ ABC-Transporter Allosteric Context',
        'identifier': 'P.01 · Non-Equilibrium Gating',
        'kernels': '3-State 2-Cycle Hill Network · Keizer Lyapunov Covariance · Koza/TUR Cumulants · RK4 Cross-Check',
    },
    'current_edition': 'REV 1.2',
    'date_published': '2026-11-01',
    'date_redated': '2026-11-02',
    'folio_id': 'P.01',
    'governing_law': 'σ_ij = −k_B (∂²S / ∂α_i ∂α_j)⁻¹ · A_r = k_B T ln(v_r⁺ / v_r⁻)',
    'governing_law_latex': r"\sigma_{ij} = -k_B \left(\frac{\partial^2 S}{\partial \alpha_i \partial \alpha_j}\right)^{-1}, \\ A_r = k_B T \ln\frac{v_r^+}{v_r^-}",
    'kernel_verdict': 'Checked against stdlib 3-state Hill–Keizer–Seifert & RK4 script',
    'kernel_verdict_es': 'Comprobado con el script stdlib Hill–Keizer–Seifert de 3 estados y RK4',
    'pillar': 'physics',
    'primary_kernel': 'skills/physics/p01/verify_p01_keizer_fdt.py',
    'reading_time': '10 MIN READ',
    'readouts': [
        {'label': 'Coupling Efficiency (η_c)', 'value': '0.881 (J_prod = 0.974 s⁻¹, model)'},
        {'label': 'Dissipation Ratio (R_df = 1/η_c)', 'value': '1.135 (Σ̇ = 20.35 k_B/s, model)'},
        {'label': 'Open Probability & TUR (P_O, Q_TUR)', 'value': 'P_O = 0.122 · Q_TUR = 20.27 ≥ 2 (model)'},
        {'label': 'Gating Regime', 'value': 'STABLE COUPLED CYCLE (η_c ≥ 0.75, MODEL)'},
    ],
    'revisions': [
        {
            'date': '2026-11-02',
            'edition': 'REV 1.2',
            'opus': (
                'Grounding update (2026-12-28): wired 3-state, 2-cycle Hill–Keizer–Seifert '
                'solver and RK4 Lyapunov verifier (verify_p01_keizer_fdt.py), aligned slider '
                'units to k_B T (18.4 k_B T = 47.45 kJ/mol at 310.15 K) and [-80, +20] mV, '
                'fixed American English spelling, and shortened bilingual prose.'
            ),
            'summary': (
                'REV 1.2 (2026-11-02): Keizer covariance (M Σ + Σ M^T + Γ = 0), '
                'broken-detailed-balance circulation (Q_23 = −J_prod), and Barato–Seifert TUR floor.'
            ),
        },
        {
            'date': '2026-11-01',
            'edition': 'REV 1.1',
            'opus': 'Added cryo-EM suite environmental context and Harada–Sasa citation links.',
            'summary': 'REV 1.1 (2026-11-01): Added microcalorimetry specification context and Harada–Sasa references.',
        },
        {
            'date': '2026-11-01',
            'edition': 'REV 1.0',
            'opus': 'Initial monograph on non-equilibrium fluctuation-dissipation and ATP-driven gating.',
            'summary': 'REV 1.0 (2026-11-01): Non-equilibrium fluctuation-dissipation theory for ATP-driven gating cycles.',
        },
    ],
    'scite': _SCITE,
    'sidenote_1': {
        'body': (
            'Under the stated 3-state, 2-cycle model at 310.15 K (E_2 = 1.0, E_3^0 = 3.5 k_B T, '
            'z_g = 0.60, k_b^0 = 20 s⁻¹, k_s^0 = 0.15 s⁻¹), the coupled cycle yields η_c = 0.881 '
            'and R_df = 1.135 at −30 mV. Dropping k_b^0 to 0.04 s⁻¹ models an uncoupled trap '
            '(η_c = 0.096, R_df = 10.463); this is a teaching analogy, not a measured drug mechanism.'
        ),
        'kicker': 'SIDENOTE P.01-A · TWO-CYCLE MODEL PARAMETERS & SCOPE',
    },
    'sidenote_2': {
        'body': (
            'Harada and Sasa (DOI 10.1103/PhysRevLett.95.130602) connected broken detailed balance '
            'to excess heat dissipation in driven Langevin systems. For discrete Markov cycles, '
            'Barato and Seifert (DOI 10.1103/PhysRevLett.114.158101) bounded current precision by '
            'Q_TUR = Σ̇ · (2 D_prod / J_prod²) ≥ 2, checked here at every driven slider point.'
        ),
        'kicker': 'SIDENOTE P.01-B · HARADA–SASA DISSIPATION & TUR FLOOR',
    },
    'skill': {
        'description': (
            'AI-agnostic physics skill for the 3-state, 2-cycle Hill–Keizer–Seifert '
            'non-equilibrium gating model, Lyapunov covariance, and Barato–Seifert TUR bound.'
        ),
        'filename': 'keizer-fluctuation-dissipation-SKILL.md',
        'name': 'keizer-fluctuation-dissipation',
        'rules': [
            'Enforce local detailed balance on every edge so productive and slip cycles share cycle affinity A_ATP / (k_B T) and vanish identically at A_ATP = 0.',
            'Solve M*Sigma + Sigma*M^T + Gamma = 0 for the 2x2 Keizer covariance and check Q_23 = (M*Sigma - Sigma*M^T)_23 = -J_prod as the broken-detailed-balance witness.',
            'Track coupling efficiency eta_c = J_prod / (J_prod + J_slip), dissipation ratio R_df = 1 / eta_c, and Q_TUR >= 2; label all outputs as illustrative teaching-model values, not medical advice.',
        ],
    },
    'sliders': [
        {
            'label': 'ATP Chemical Affinity (A_ATP)',
            'max': 25.0,
            'min': 0.0,
            'step': 0.2,
            'unit': 'k_B T',
            'value': 18.4,
        },
        {
            'label': 'Transmembrane Potential (V_m)',
            'max': 20.0,
            'min': -80.0,
            'step': 5.0,
            'unit': 'mV',
            'value': -30.0,
        },
    ],
    'slug': 'p01',
    'spec_plate': {
        'body': (
            'Generalized 2×2 Keizer covariance M Σ + Σ M^T + Γ = 0 coupled to a 3-state, 2-cycle '
            'Hill Markov network at T = 310.15 K (RT = 2.5787 kJ/mol, RT/F = 26.7267 mV). '
            'Educational physics model, not a clinical or laboratory specification.'
        ),
        'division': 'CSI MASTERFORMAT 11 53 00 / 13 21 00 (CONTEXT)',
        'meta': 'Keizer 1987 · Harada & Sasa 2005 · Csanády et al. 2006 · Seifert 2012 · Barato & Seifert 2015',
        'title': 'Single-Molecule Patch-Clamp & Microcalorimetry Context',
    },
    'status_badge': 'REDATED REV 1.2',
    'steps': [
        (
            'Stage 1 (Equilibrium vs. Driven Cycle): At A_ATP = 0, detailed balance forces zero '
            'net current (J_prod = 0) and zero dissipation (Σ̇ = 0), with equilibrium open fraction '
            'P_O^eq = 0.041 at V_m = −30 mV.'
        ),
        (
            'Stage 2 (Keizer Covariance & Circulation): Solving M Σ + Σ M^T + Γ = 0 gives a '
            'positive-definite covariance Σ, while antisymmetric circulation Q_23 = −J_prod '
            'measures broken detailed balance.'
        ),
        (
            'Stage 3 (Uncoupled Trap vs. Rescued Hinge): Lowering the pore-opening hinge rate '
            'k_b^0 from 20 to 0.04 s⁻¹ collapses modeled coupling η_c to 0.096 (R_df = 10.463); '
            'restoring k_b^0 to 11 s⁻¹ lifts η_c back to 0.869.'
        ),
        (
            'Stage 4 (Stationary Cycle & TUR Floor): At 18.4 k_B T (47.45 kJ/mol) and −30 mV, '
            'the coupled model runs at η_c = 0.881, R_df = 1.135, P_O = 0.122, and Q_TUR = 20.27 ≥ 2.'
        ),
    ],
    'subtitle': (
        "How Keizer's non-equilibrium covariance, Harada–Sasa dissipation, and a 2-cycle Hill "
        'network separate coupled molecular gating from futile fuel burn.'
    ),
    'title': 'Non-Equilibrium Fluctuation-Dissipation Theorems and Allosteric Gating Energetics',
    'volume': 1,
    'volume_code': 'VOL. 01',
    'word_count': '2,610 WORDS',
}

LONGFORM_DATA = {
    'reading_time': '10 MIN READ',
    'word_count': '2,610 WORDS',
    'scite': _SCITE,
    'act1_title': "Act I — From Einstein's Brownian Collisions to Driven Molecular Cycles",
    'act1_dropcap': (
        'In the spring of 1905, Albert Einstein sat at his desk in Bern and explained why pollen '
        'grains danced under Robert Brown’s microscope in 1827. Water was not a smooth jelly. '
        'Hidden atoms struck each grain from every side, causing both random kicks and viscous '
        'drag. Two decades later, John Johnson and Harry Nyquist measured that same thermal hiss '
        'inside quiet copper resistors. In 1931, Lars Onsager showed that systems resting close to '
        'thermal balance obey a clean symmetry when time runs backward. Living cells break that '
        'symmetry on purpose. Microscopic protein channels burn chemical fuel to turn random '
        'jiggling into a one-way mechanical cycle. When the link between fuel and gate snaps, the '
        'motor still burns energy as heat while the doorway stays shut. Explaining that failure '
        'requires tracking heat loss and forward loops together.'
    ),
    'act1_plain_bridge': (
        'Think of an ion channel as a microscopic doorway set into the outer wall of a living '
        'cell. This doorway opens and closes so vital mineral salts can pass through. The cell '
        'operates this gate like a tiny motor that runs on chemical fuel. When the motor burns a '
        'fuel packet, that chemical push pulls the door latch open. When the linkage holds, salt '
        'flows steadily and fluid stays balanced. If a genetic change weakens the hinge between '
        'the fuel dock and the latch, the motor spins in place. It burns fuel packets and dumps '
        'wasted heat into the cell while the door barely budges. Adding extra fuel does not fix a '
        'broken hinge. Treating this gate as a driven heat engine explains why restoring the '
        'mechanical linkage matters more than pouring in more fuel.'
    ),
    'act1_body': (
        'Between 1987 and 2015, Joel Keizer, Takahiro Harada, Shin-ichi Sasa, Udo Seifert, and '
        'Andre Barato built a quantitative grammar for driven molecular machines. When an '
        'allosteric channel consumes adenosine triphosphate (ATP) at chemical affinity '
        'A_r = k_B T ln(v_r^+ / v_r^-), detailed balance breaks and a steady probability current '
        'circulates around discrete Hill states (Harada & Sasa, DOI 10.1103/PhysRevLett.95.130602; '
        'Seifert, DOI 10.1088/0034-4885/75/12/126001). Single-molecule patch-clamp recordings of '
        'cystic fibrosis transmembrane conductance regulator (CFTR) channels showed that ATP '
        'hydrolysis drives an irreversible gating cycle (Csanády, Nairn & Gadsby, DOI '
        '10.1085/jgp.200609558). Barato and Seifert then bounded the relative variance of any '
        'steady-state cycle current by the Thermodynamic Uncertainty Relation (TUR), '
        'Q_TUR = Σ̇ · (2 D / J²) ≥ 2 (DOI 10.1103/PhysRevLett.114.158101).'
    ),
    'act1_stakes': (
        'Start from the wrong answer an equilibrium formula gives. Classical equilibrium models '
        'assume detailed balance: every forward transition matches its reverse, so cycle current '
        'J = 0 and entropy production Σ̇ = 0. A second trap is the fuel-only assumption, which '
        'expects more ATP to open any sluggish channel. In a 2-cycle Hill network with a futile '
        'hydrolysis slip chord, coupling efficiency η_c = J_prod / (J_prod + J_slip) depends on '
        'the kinetic branching ratio at the ATP-bound state, not on fuel supply A_ATP. In this '
        'folio’s uncoupled preset (hinge rate k_b^0 = 0.04 s⁻¹), raising A_ATP from 18.4 to '
        '25.0 k_B T leaves η_c stuck at 0.096 while wasted entropy production jumps from 3.05 to '
        '4.14 k_B/s. Only a non-equilibrium cycle model separates useful work from futile heat.'
    ),
    'pullquote': (
        '"An ATP-driven ion channel is not a passive pipe: without an intact mechanical hinge, '
        'extra chemical fuel only accelerates futile heat dissipation."'
    ),
    'chronology': [
        ('1905', 'Albert Einstein relates Brownian diffusion D to mobility and temperature k_B T / γ.'),
        ('1931', 'Lars Onsager derives reciprocal relations L_ij = L_ji near equilibrium (DOI 10.1103/PhysRev.37.405).'),
        ('1987', 'Joel Keizer formulates covariance dynamics dΣ/dt = M Σ + Σ M^T + Γ for steady states.'),
        ('2005', 'Takahiro Harada and Shin-ichi Sasa link excess heat to fluctuation-response breakdown (DOI 10.1103/PhysRevLett.95.130602).'),
        ('2006', 'László Csanády, Angus Nairn, and David Gadsby analyze irreversible CFTR gating thermodynamics (DOI 10.1085/jgp.200609558).'),
        ('2012', 'Udo Seifert unifies stochastic thermodynamics for driven molecular machines (DOI 10.1088/0034-4885/75/12/126001).'),
        ('2015', 'Andre Barato and Udo Seifert derive the Thermodynamic Uncertainty Relation Q_TUR ≥ 2 (DOI 10.1103/PhysRevLett.114.158101).'),
    ],
    'act2_title': 'Act II — How It Works: Two Competing Cycles & Keizer Covariance',
    'act2_analogy': (
        'Push down on a bicycle pedal while climbing a steep road. When the chain grips the rear '
        'sprocket, most of your leg work turns the wheel forward. If the chain slips off the '
        'teeth, your legs spin fast and generate sweat while the bicycle stalls. A derailleur '
        'guide arm snaps the chain back onto the cog so pedaling drives motion again. The analogy '
        'stops at thermal noise: a steel chain stays put when you stop pedaling, whereas water '
        'molecules hammer a protein billions of times per second and drive steps backward when '
        'chemical fuel drops.'
    ),
    'act2_plain_primer': (
        'Two sliders control the reduced 3-state gate on Plate P.01-A. The first slider sets ATP '
        'Chemical Affinity, measured in thermal energy units k_B T (at body temperature 310.15 K, '
        '18.4 k_B T equals 47.45 kJ/mol). Sliding it down to 0 removes all chemical drive and '
        'returns the gate to quiet thermal equilibrium. The second slider sets Transmembrane '
        'Potential in millivolts, from −80 mV to +20 mV. Negative voltage tilts the open state '
        'lower in energy, lifting coupling efficiency; positive voltage opposes opening and lets '
        'more cycles leak through the futile slip path. Watch how coupling efficiency, dissipation '
        'ratio, open fraction, and the uncertainty product respond together.'
    ),
    'distill_diagram': {
        'analogy_title': 'Bicycle Sprocket & Slipping Chain',
        'analogy_sub': 'Chain engagement sets the fraction of work reaching the wheel',
        'force_a_title': 'ATP Chemical Affinity (A_ATP)',
        'force_a_sub': 'Chemical drive (0–25 k_B T) powering forward cycle flux',
        'force_b_title': 'Transmembrane Potential (V_m)',
        'force_b_sub': 'Membrane voltage (−80 to +20 mV) tilting the open-state energy',
        'threshold_title': 'Coupling Threshold (η_c ≥ 0.75 · R_df ≤ 2.0)',
        'threshold_pass': 'Coupled cycle: productive pore opening dominates futile slip',
        'threshold_fail': 'Slip-limited or trapped: fuel burns as heat while pore stays shut',
    },
    'act2_intuition': (
        'The standalone verifier (skills/physics/p01/verify_p01_keizer_fdt.py) solves a 3-state, '
        '2-cycle continuous-time Markov network: closed apo (C_0), closed ATP-bound (C_ATP), and '
        'open conductive (O). Every edge obeys local detailed balance at T = 310.15 K '
        '(RT = 2.5787 kJ/mol, RT/F = 26.7267 mV). Both the productive gating loop '
        '(C_0 → C_ATP → O → C_0) and the futile slip loop (C_0 → C_ATP → C_0) share cycle '
        'affinity a_ATP = A_ATP / (k_B T), while the voltage term E_3(V_m) = E_3^0 + z_g F V_m / RT '
        'cancels around closed conformational loops so static voltage cannot create perpetual '
        'motion. At the stated illustrative defaults (k_b^0 = 20 s⁻¹, k_s^0 = 0.15 s⁻¹, '
        '18.4 k_B T, −30 mV), the model yields η_c = 0.881, R_df = 1.135, P_O = 0.122, and '
        'J_prod = 0.974 s⁻¹. Depolarizing to +20 mV pulls η_c down to 0.719 (below 0.75). '
        'Cutting the hinge rate to k_b^0 = 0.04 s⁻¹ illustrates an uncoupled G551D-like trap '
        '(η_c = 0.096, R_df = 10.463, P_O = 0.002), while restoring k_b^0 = 11 s⁻¹ lifts η_c to '
        '0.869. All rate constants are stated teaching parameters, not measured CFTR rates.'
    ),
    'act2_deepening': (
        'Eliminating p_1 = 1 − p_2 − p_3 reduces the 3-state master equation to a 2×2 Keizer '
        'linear system with drift matrix M and noise matrix Γ. Solving M Σ + Σ M^T + Γ = 0 in '
        'closed form—and cross-checking with 4th-order Runge–Kutta integration (max error '
        '2.8 × 10⁻¹²)—produces a symmetric positive-definite covariance Σ. Broken detailed '
        'balance appears in Keizer’s antisymmetric circulation matrix Q = M Σ − Σ M^T, whose '
        'off-diagonal entry satisfies Q_23 = −J_prod identically and vanishes at A_ATP = 0. '
        'Total entropy production Σ̇ = (J_prod + J_slip) a_ATP matches the edge-by-edge '
        'Schnakenberg sum to machine precision. Differentiating the tilted generator '
        'det(λ I − W(u)) = 0 yields current variance 2 D_prod and Q_TUR = Σ̇ · (2 D_prod / J_prod²), '
        'which stays above the Barato–Seifert floor of 2 (20.27 at default; 2.45 at 1.0 k_B T).'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Equilibrium Limit): Drag ATP Chemical Affinity from 18.4 k_B T down to '
            '0.0 k_B T. Watch J_prod and Σ̇ drop to zero as the gate settles to P_O^eq = 0.041.'
        ),
        (
            'Experiment 2 (Electro-Allosteric Threshold): Sweep Transmembrane Potential V_m from '
            '−80 mV to +20 mV at 18.4 k_B T. Watch η_c fall from 0.954 to 0.719, crossing 0.75.'
        ),
        (
            'Experiment 3 (Check the Verifier): Run verify_p01_keizer_fdt.py to compare the '
            'coupled baseline (η_c = 0.881) against the uncoupled trap preset (η_c = 0.096, '
            'R_df = 10.463) even at maximum fuel 25.0 k_B T.'
        ),
    ],
    'act4_title': 'Act IV — Human + AI Co-Design & Single-Molecule Inference Context',
    'act4_human_ai': (
        'Extracting Markov transition rates from noisy single-molecule patch-clamp traces is '
        'hard because short dwells hide beneath thermal current noise. Differentiable molecular '
        'simulators such as jax-md/jax-md (DOI 10.1088/1742-5468/ac3ae9) and sparse dynamical '
        'discovery tools such as dynamicslab/pysindy (DOI 10.1073/pnas.1517384113) help '
        'researchers fit candidate rate graphs and test thermodynamic bounds like Q_TUR ≥ 2 '
        'against empirical dwell histograms. Citation context for the folio’s references is '
        'tracked via the Scite index (DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening': (
        'A model that passes thermodynamic checks still needs experimental validation. Fitting '
        'current traces with a 3-state graph cannot by itself identify atomic binding pockets '
        'or separate multi-step conformational intermediates that share similar dwell times. '
        'What the non-equilibrium framework supplies is a falsifiable filter: any proposed gating '
        'mechanism must respect Second Law positivity (Σ̇ ≥ 0), detailed balance at zero drive, '
        'and the Barato–Seifert uncertainty floor before it is compared with laboratory data.'
    ),
    'cf_bridge': (
        'In Cystic Fibrosis biology, Class III gating variants such as G551D impair ATP-coupled '
        'CFTR channel opening (Csanády et al., DOI 10.1085/jgp.200609558). Clinically approved '
        'potentiators such as ivacaftor and deutivacaftor (in Alyftrek, DOI '
        '10.58347/tml.2025.1724a) are the clinical context that motivates this physical analogy; '
        'this educational folio does not model clinical binding sites or predict patient outcomes.'
    ),
    'sources': [
        'Onsager, L. (1931). Reciprocal relations in irreversible processes. I. Physical Review, 37(4), 405–426. DOI: 10.1103/PhysRev.37.405.',
        'Keizer, J. (1987). Statistical Thermodynamics of Nonequilibrium Processes. Springer.',
        'Harada, T., & Sasa, S. (2005). Equality connecting energy dissipation with a violation of the fluctuation-response relation. Physical Review Letters, 95(13), 130602. DOI: 10.1103/PhysRevLett.95.130602.',
        'Csanády, L., Nairn, A. C., & Gadsby, D. C. (2006). Thermodynamics of CFTR channel gating: A spreading conformational change initiates an irreversible gating cycle. Journal of General Physiology, 128(5), 523–533. DOI: 10.1085/jgp.200609558.',
        'Seifert, U. (2012). Stochastic thermodynamics, fluctuation theorems and molecular machines. Reports on Progress in Physics, 75(12), 126001. DOI: 10.1088/0034-4885/75/12/126001.',
        'Barato, A. C., & Seifert, U. (2015). Thermodynamic uncertainty relation for biomolecular processes. Physical Review Letters, 114(15), 158101. DOI: 10.1103/PhysRevLett.114.158101.',
        'Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016). Discovering governing equations from data by sparse identification of nonlinear dynamical systems. PNAS, 113(15), 3932–3937. DOI: 10.1073/pnas.1517384113.',
        'Schoenholz, S. S., & Cubuk, E. D. (2021). JAX, M.D.: A framework for differentiable physics. Journal of Statistical Mechanics: Theory and Experiment, 2021(12), 124016. DOI: 10.1088/1742-5468/ac3ae9.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning. Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Hill-Keizer '
        '3-state 2-cycle non-equilibrium gating diagram and open-probability drive curve">\n'
        '            <circle id="tp-p01-cycle-ring" cx="165" cy="110" r="64" fill="none" stroke="var(--tp-verdigris)" stroke-width="3"/>\n'
        '            <path d="M 165 46 L 179 56 L 163 62 Z" fill="var(--tp-verdigris)"/>\n'
        '            <text x="58" y="26" font-size="11" fill="var(--tp-verdigris)">Productive Loop (η_c = 0.881 · R_df = 1.135)</text>\n'
        '            <text id="tp-p01-drive-text" x="98" y="114" font-size="11" fill="currentColor">A_ATP = 18.4 k_B T</text>\n'
        '            <line x1="335" y1="178" x2="625" y2="178" stroke="currentColor" stroke-opacity="0.4"/>\n'
        '            <line x1="335" y1="34" x2="335" y2="178" stroke="currentColor" stroke-opacity="0.4"/>\n'
        '            <path d="M 345 162 Q 430 92 615 78" fill="none" stroke="var(--tp-verdigris)" stroke-width="3"/>\n'
        '            <circle cx="378" cy="174" r="5" fill="var(--tp-minium)"/>\n'
        '            <circle id="tp-p01-op-dot" cx="543.5" cy="88.6" r="6.5" fill="var(--tp-verdigris)"/>\n'
        '            <text x="388" y="172" font-size="10.5" fill="var(--tp-minium)">Uncoupled trap (η_c = 0.096)</text>\n'
        '            <text id="tp-p01-status-text" x="342" y="26" font-size="10.5" fill="var(--tp-verdigris)">P_O = 0.122 · J_prod = 0.974 s⁻¹ · Q_TUR = 20.27</text>\n'
        '            <text x="382" y="202" font-size="11" fill="currentColor">ATP Chemical Affinity A_ATP (k_B T)</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining an ABC-transporter ion channel in a lipid bilayer '
        '(artistic impression, not an atomic structure).'
    ),
    'caption': (
        'Conceptual Vision Plate P.01-V · Artistic molecular visualization of an ABC-transporter '
        'channel in a phospholipid bilayer (artistic impression, not an atomic coordinate model).'
    ),
}

DISPATCH = {
    'kicker': 'FRONTIER BIOPHYSICS DISPATCH · NON-EQUILIBRIUM GATING & TUR BOUNDS',
    'headline': 'Stochastic Thermodynamics Separates Coupled Gating From Futile Fuel Burn',
    'body': (
        'Combining Keizer’s covariance matrix with Csanády’s irreversible gating cycle '
        '(DOI 10.1085/jgp.200609558) and the Barato–Seifert uncertainty bound '
        '(DOI 10.1103/PhysRevLett.114.158101) shows why fuel supply alone cannot rescue an '
        'uncoupled hinge. Triple modulators such as Alyftrek (DOI 10.58347/tml.2025.1724a) '
        'provide clinical context; this folio models neither binding sites nor patient outcomes.'
    ),
}

META_3D = (
    'Keizer Non-Equilibrium ATP Double-Well Landscape',
    'X: Conformational Reaction Coordinate · Z: Fluctuation Mode · Y: Tilted Free Energy ΔG(x)',
)

ES_TRANSLATION = {
    'title_es': 'Teoremas de Fluctuación-Disipación Fuera del Equilibrio y Energética de Compuerta Alostérica',
    'subtitle_es': (
        'Cómo la covarianza de Keizer, la disipación de Harada–Sasa y una red de Hill de dos '
        'ciclos distinguen la apertura acoplada del gasto inútil de combustible.'
    ),
    'why_es': (
        'Un ciclo acoplado transmite 88% de su impulso químico a la apertura del poro en el '
        'modelo; cuando la bisagra se desacopla, añadir combustible solo produce calor.'
    ),
    'plain_es': (
        'Imagina una compuerta microscópica en la pared de una célula que deja pasar sales '
        'minerales indispensables. Esta compuerta funciona como un motor pequeño que consume '
        'combustible químico. Cuando la conexión entre el combustible y el pestillo está firme, '
        'el empuje abre la puerta y el fluido se mantiene equilibrado. Si un cambio genético '
        'debilita esa bisagra, el motor gira en vacío. Quema paquetes de combustible y suelta '
        'calor inútil mientras el poro casi no se mueve. Darle más combustible no repara una '
        'bisagra suelta. Analizar esta compuerta como una máquina térmica fuera del equilibrio '
        'explica por qué restaurar el acoplamiento mecánico importa más que sumar combustible.'
    ),
    'deep_es': (
        'El verificador en Python (skills/physics/p01/verify_p01_keizer_fdt.py) resuelve una red '
        'de Markov de 3 estados y 2 ciclos a 310.15 K. Dos controles regulan el modelo: la '
        'afinidad química de ATP (0 a 25 k_B T; 18.4 k_B T = 47.45 kJ/mol) y el voltaje de '
        'membrana (−80 a +20 mV). En el punto base acoplado, el modelo arroja η_c = 0.881, '
        'R_df = 1.135, P_O = 0.122 y Q_TUR = 20.27 ≥ 2. En la variante desacoplada '
        '(k_b^0 = 0.04 s⁻¹), η_c cae a 0.096 incluso con combustible al máximo.'
    ),
    'bridge_es': (
        'Contextualiza por qué los potenciadores alostéricos (ivacaftor y deutivacaftor en '
        'Alyftrek) se estudian en variantes de apertura del transportador ABC; este folio '
        'educativo no modela sitios de unión ni predice resultados clínicos.'
    ),
    'act1_dropcap_es': (
        'En la primavera de 1905, Albert Einstein explicó desde Berna por qué los granos de polen '
        'danzaban bajo el microscopio de Robert Brown en 1827. El agua no era un medio continuo '
        'quieto. Átomos invisibles golpeaban cada grano por todos lados, causando tanto los '
        'saltos aleatorios como el arrastre viscoso. Veinte años después, John Johnson y Harry '
        'Nyquist midieron ese mismo murmullo térmico en resistencias de cobre. En 1931, Lars '
        'Onsager mostró que los sistemas cerca del equilibrio obedecen una simetría limpia al '
        'invertir el tiempo. Las células vivas rompen esa simetría a propósito. Sus canales '
        'proteicos consumen combustible químico para convertir el azar térmico en un ciclo de un '
        'solo sentido. Cuando el enlace entre el combustible y la compuerta falla, el motor '
        'disipa calor mientras la puerta sigue cerrada.'
    ),
    'act1_body_es': (
        'Entre 1987 y 2015, Joel Keizer, Takahiro Harada, Shin-ichi Sasa, Udo Seifert y Andre '
        'Barato formalizaron la termodinámica de máquinas moleculares impulsadas. Al consumir '
        'adenosín trifosfato (ATP) con afinidad química A_r = k_B T ln(v_r^+ / v_r^-), se rompe '
        'el balance detallado y circula una corriente estacionaria entre estados de Hill '
        '(Harada & Sasa, DOI 10.1103/PhysRevLett.95.130602; Seifert, DOI '
        '10.1088/0034-4885/75/12/126001). Los registros de molécula única en canales CFTR '
        'mostraron un ciclo de apertura irreversible acoplado a la hidrólisis de ATP (Csanády, '
        'Nairn & Gadsby, DOI 10.1085/jgp.200609558). Barato y Seifert acotaron la precisión de '
        'cualquier corriente estacionaria mediante la Relación de Incertidumbre Termodinámica '
        '(TUR), Q_TUR = Σ̇ · (2 D / J²) ≥ 2 (DOI 10.1103/PhysRevLett.114.158101).'
    ),
    'act1_stakes_es': (
        'Partamos de la respuesta errónea del equilibrio clásico. Un modelo de balance detallado '
        'impone corriente nula (J = 0) y disipación nula (Σ̇ = 0). Otro error común supone que '
        'subir el ATP abre cualquier compuerta lenta. En una red de Hill de 2 ciclos con una ruta '
        'de deslizamiento inútil, la eficiencia η_c = J_prod / (J_prod + J_slip) depende de la '
        'razón cinética en el estado unido a ATP, no del combustible A_ATP. En el ajuste '
        'desacoplado de este folio (k_b^0 = 0.04 s⁻¹), subir A_ATP de 18.4 a 25.0 k_B T deja '
        'η_c fijo en 0.096 mientras la disipación sube de 3.05 a 4.14 k_B/s. Solo un modelo de '
        'no equilibrio distingue el trabajo útil del calor desperdiciado.'
    ),
    'pullquote_es': (
        '"Un canal impulsado por ATP no es un tubo pasivo: sin una bisagra mecánica acoplada, '
        'más combustible solo acelera la pérdida de calor."'
    ),
    'act2_analogy_es': (
        'Al subir una cuesta en bicicleta, cada pedalada empuja la rueda trasera cuando la cadena '
        'sujeta bien el piñón. Si la cadena se sale de los dientes, tus piernas giran rápido y '
        'generan calor mientras la bicicleta queda quieta. El desviador devuelve la cadena al '
        'engrane para recuperar el avance. La analogía termina donde empieza el ruido térmico: una '
        'cadena de acero no retrocede sola al dejar de pedalear, mientras que las moléculas de '
        'agua golpean una proteína miles de millones de veces por segundo e invierten pasos '
        'cuando baja el combustible químico.'
    ),
    'act2_plain_primer_es': (
        'En la Lámina P.01-A, la afinidad química y el voltaje de membrana gobiernan la compuerta '
        'de 3 estados. El primer control fija la Afinidad Química de ATP en unidades térmicas '
        'k_B T (a 310.15 K, 18.4 k_B T equivalen a 47.45 kJ/mol). Bajarlo a 0 elimina el impulso '
        'químico y devuelve el sistema al equilibrio térmico. El segundo fija el Potencial '
        'Transmembrana de −80 mV a +20 mV. Un voltaje negativo estabiliza el estado abierto y '
        'eleva el acoplamiento; uno positivo dificulta la apertura y desvía más ciclos hacia la '
        'fuga inútil. Observa cómo cambian a la vez eficiencia, disipación, probabilidad de '
        'apertura y cota TUR.'
    ),
    'act2_intuition_es': (
        'El verificador autónomo (skills/physics/p01/verify_p01_keizer_fdt.py) resuelve una red '
        'de Markov de 3 estados y 2 ciclos: cerrado apo (C_0), cerrado con ATP (C_ATP) y abierto '
        '(O). Cada transición cumple el balance detallado local a T = 310.15 K '
        '(RT = 2.5787 kJ/mol, RT/F = 26.7267 mV). Tanto el ciclo productivo '
        '(C_0 → C_ATP → O → C_0) como el ciclo inútil (C_0 → C_ATP → C_0) comparten afinidad '
        'a_ATP = A_ATP / (k_B T), mientras el voltaje E_3(V_m) = E_3^0 + z_g F V_m / RT se '
        'cancela en bucles cerrados para evitar movimiento perpetuo. En el punto base ilustrativo '
        '(k_b^0 = 20 s⁻¹, k_s^0 = 0.15 s⁻¹, 18.4 k_B T, −30 mV), el modelo da η_c = 0.881, '
        'R_df = 1.135, P_O = 0.122 y J_prod = 0.974 s⁻¹. Despolarizar a +20 mV baja η_c a 0.719 '
        '(por debajo de 0.75). Reducir k_b^0 a 0.04 s⁻¹ ilustra una trampa desacoplada '
        '(η_c = 0.096, R_df = 10.463, P_O = 0.002), y elevarlo a 11 s⁻¹ recupera η_c = 0.869. '
        'Todas las constantes son parámetros educativos, no tasas medidas de CFTR.'
    ),
    'act2_deepening_es': (
        'Al eliminar p_1 = 1 − p_2 − p_3, la ecuación maestra de 3 estados se reduce a un sistema '
        'lineal de Keizer de 2×2 con matriz de deriva M y matriz de ruido Γ. Resolver '
        'M Σ + Σ M^T + Γ = 0 en forma cerrada —comprobado con integración Runge–Kutta de orden 4 '
        '(error máximo 2.8 × 10⁻¹²)— produce una covarianza Σ simétrica definida positiva. La '
        'ruptura del balance detallado aparece en la circulación antisimétrica Q = M Σ − Σ M^T, '
        'donde Q_23 = −J_prod y se anula en A_ATP = 0. La producción de entropía '
        'Σ̇ = (J_prod + J_slip) a_ATP coincide con la suma por aristas de Schnakenberg. Derivar '
        'el generador inclinado det(λ I − W(u)) = 0 da la varianza 2 D_prod y '
        'Q_TUR = Σ̇ · (2 D_prod / J_prod²) ≥ 2 (20.27 en el punto base; 2.45 en 1.0 k_B T).'
    ),
    'act4_human_ai_es': (
        'Inferir tasas de Markov a partir de trazos de patch-clamp de molécula única es difícil '
        'porque las aperturas breves se mezclan con ruido térmico. Simuladores diferenciables '
        'como jax-md/jax-md (DOI 10.1088/1742-5468/ac3ae9) y herramientas de descubrimiento '
        'disperso como dynamicslab/pysindy (DOI 10.1073/pnas.1517384113) ayudan a ajustar '
        'grafos de tasas y contrastar cotas termodinámicas como Q_TUR ≥ 2 contra histogramas '
        'empíricos. El contexto de citas de las referencias se consulta en Scite '
        '(DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening_es': (
        'Un modelo que cumple las cotas termodinámicas sigue necesitando contraste experimental. '
        'Ajustar trazos de corriente con 3 estados no identifica por sí solo bolsillos de unión '
        'atómicos ni separa estados intermedios con tiempos de residencia parecidos. Lo que aporta '
        'el marco fuera del equilibrio es un filtro falsable: toda propuesta cinética debe '
        'respetar Σ̇ ≥ 0, el balance detallado en impulso nulo y el piso de incertidumbre '
        'Q_TUR ≥ 2 antes de compararse con datos de laboratorio.'
    ),
    'disc_body_es': (
        'Combinar la covarianza de Keizer con el ciclo irreversible de Csanády '
        '(DOI 10.1085/jgp.200609558) y la cota de Barato y Seifert '
        '(DOI 10.1103/PhysRevLett.114.158101) muestra por qué el combustible por sí solo no '
        'rescata una bisagra desacoplada. Los moduladores triples como Alyftrek '
        '(DOI 10.58347/tml.2025.1724a) dan contexto clínico; este folio no modela sitios de unión '
        'ni resultados en pacientes.'
    ),
    'steps_es': [
        (
            'Etapa 1 (Equilibrio vs. ciclo impulsado): En A_ATP = 0, el balance detallado impone '
            'corriente nula (J_prod = 0) y disipación nula (Σ̇ = 0), con P_O^eq = 0.041 en −30 mV.'
        ),
        (
            'Etapa 2 (Covarianza y circulación de Keizer): Resolver M Σ + Σ M^T + Γ = 0 produce '
            'una covarianza Σ definida positiva y circulación antisimétrica Q_23 = −J_prod.'
        ),
        (
            'Etapa 3 (Trampa desacoplada vs. bisagra rescatada): Bajar k_b^0 de 20 a 0.04 s⁻¹ '
            'hunde η_c a 0.096 (R_df = 10.463); elevar k_b^0 a 11 s⁻¹ recupera η_c = 0.869.'
        ),
        (
            'Etapa 4 (Ciclo estacionario y cota TUR): En 18.4 k_B T (47.45 kJ/mol) y −30 mV, el '
            'modelo acoplado da η_c = 0.881, R_df = 1.135, P_O = 0.122 y Q_TUR = 20.27 ≥ 2.'
        ),
    ],
    'rules_es': [
        'Cumplir balance detallado local en cada arista para que ambos ciclos compartan afinidad A_ATP / (k_B T) y se anulen en A_ATP = 0.',
        'Resolver M*Sigma + Sigma*M^T + Gamma = 0 para la covarianza de Keizer 2x2 y verificar Q_23 = (M*Sigma - Sigma*M^T)_23 = -J_prod.',
        'Reportar η_c = J_prod / (J_prod + J_slip), R_df = 1 / η_c y Q_TUR ≥ 2 como valores ilustrativos del modelo, no asesoría médica.',
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Límite de equilibrio): Arrastra Afinidad Química de ATP de 18.4 a '
            '0.0 k_B T y observa cómo J_prod y Σ̇ caen a cero con P_O^eq = 0.041.'
        ),
        (
            'Experimento 2 (Umbral electro-alostérico): Barre Potencial Transmembrana V_m de '
            '−80 mV a +20 mV en 18.4 k_B T; η_c baja de 0.954 a 0.719 y cruza 0.75.'
        ),
        (
            'Experimento 3 (Ejecutar el verificador): Corre verify_p01_keizer_fdt.py para '
            'comparar la base acoplada (η_c = 0.881) con la trampa desacoplada (η_c = 0.096, '
            'R_df = 10.463) incluso a 25.0 k_B T.'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Piñón de bicicleta y cadena que patina',
        'analogy_sub': 'El enganche fija qué fracción del esfuerzo mueve la rueda',
        'force_a_title': 'Afinidad química de ATP (A_ATP)',
        'force_a_sub': 'Impulso químico (0–25 k_B T) que sostiene el flujo cíclico',
        'force_b_title': 'Potencial transmembrana (V_m)',
        'force_b_sub': 'Voltaje de membrana (−80 a +20 mV) que inclina el estado abierto',
        'threshold_title': 'Umbral de acoplamiento (η_c ≥ 0.75 · R_df ≤ 2.0)',
        'threshold_pass': 'Ciclo acoplado: la apertura productiva domina sobre la fuga',
        'threshold_fail': 'Limitado o atrapado: el combustible se disipa mientras la puerta sigue cerrada',
    },
    'sidenote_1_es': {
        'body': (
            'En el modelo de 3 estados y 2 ciclos a 310.15 K (E_2 = 1.0, E_3^0 = 3.5 k_B T, '
            'z_g = 0.60, k_b^0 = 20 s⁻¹, k_s^0 = 0.15 s⁻¹), el ciclo acoplado da η_c = 0.881 y '
            'R_df = 1.135 en −30 mV. Bajar k_b^0 a 0.04 s⁻¹ modela una trampa desacoplada '
            '(η_c = 0.096, R_df = 10.463); es una analogía educativa, no un mecanismo clínico.'
        ),
        'kicker': 'NOTA LATERAL P.01-A · PARÁMETROS Y ALCANCE DEL MODELO',
    },
    'sidenote_2_es': {
        'body': (
            'Harada y Sasa (DOI 10.1103/PhysRevLett.95.130602) vincularon la ruptura del balance '
            'detallado con el calor disipado en exceso. Para ciclos de Markov discretos, Barato y '
            'Seifert (DOI 10.1103/PhysRevLett.114.158101) acotaron la precisión mediante '
            'Q_TUR = Σ̇ · (2 D_prod / J_prod²) ≥ 2, comprobada en cada punto impulsado.'
        ),
        'kicker': 'NOTA LATERAL P.01-B · DISIPACIÓN DE HARADA–SASA Y COTA TUR',
    },
}
