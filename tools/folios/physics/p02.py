#!/usr/bin/env python3
"""Folio P.02 (PHYSICS): Active Matter Hydrodynamics and Ciliary Metachronal Wave Synchronization."""
from __future__ import annotations

SLUG = 'p02'

PILLAR = 'physics'

_SCITE = {
    'doi': '10.1016/s0022-5193(86)80098-4',
    'fetched_on': '2026-11-08',
    'citing_publications': 186,
    'supporting': 13,
    'mentioning': 196,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index entry for Fulford & Blake 1986 (DOI 10.1016/s0022-5193(86)80098-4), '
        'checked 2026-11-08 [observed: Scite ML citation classification]: 186 citing '
        'publications (13 supporting, 196 mentioning, 0 contrasting), 0 retractions.'
    ),
}

FOLIO = {
    'category_code': 'P',
    'colophon': {
        'benchmarks': 'Fulford & Blake 1986 · Button et al. 2012 · Kuramoto 1975',
        'bridge': 'Sakaguchi–Kuramoto Phase Locking ↔ Airway Periciliary Clearance Context',
        'identifier': 'P.02 · Active Matter & Cilia',
        'kernels': 'Sakaguchi–Kuramoto Mean Field · Ott–Antonsen Order Parameter · RK4 Cross-Check',
    },
    'current_edition': 'REV 1.2',
    'date_published': '2026-11-01',
    'date_redated': '2026-11-02',
    'folio_id': 'P.02',
    'governing_law': '∂_t θ_i = ω_i + (K/N) ∑_j sin(θ_j − θ_i − α) · r = √(1 − K_c/K) · v_wave = λ_0 f_coll',
    'governing_law_latex': r"\partial_t \theta_i = \omega_i + \frac{K}{N}\sum_{j=1}^{N}\sin(\theta_j - \theta_i - \alpha), \\ r = \sqrt{1 - \frac{2\gamma}{K\cos\alpha}}, \quad v_{\mathrm{wave}} = \lambda_0 f_{\mathrm{coll}}",
    'kernel_verdict': 'Checked against stdlib Sakaguchi–Kuramoto & RK4 script',
    'kernel_verdict_es': 'Comprobado con el script stdlib Sakaguchi–Kuramoto y RK4',
    'pillar': 'physics',
    'primary_kernel': 'skills/physics/p02/verify_p02_kuramoto_cilia.py',
    'reading_time': '18 MIN READ',
    'readouts': [
        {'label': 'Collective Beat Frequency (f_coll)', 'value': '11.74 Hz (f_drive = 14.00 Hz, model)'},
        {'label': 'Metachronal Phase Speed (v_wave)', 'value': '281.8 μm/s (λ_0 = 24 μm assumed, model)'},
        {'label': 'Kuramoto Order Parameter (r)', 'value': '0.879 (K/K_c = 4.41, model)'},
        {'label': 'Synchronization Regime', 'value': 'SYNCHRONIZED METACHRONAL WAVE (r ≥ 0.70, MODEL)'},
    ],
    'revisions': [
        {
            'date': '2026-11-02',
            'edition': 'REV 1.2',
            'opus': (
                'Grounding update (2026-12-26): wired exact Sakaguchi–Kuramoto / Ott–Antonsen solver '
                'with RK4 N=240 verification, resolved stale 180/336 um/s and 0.92/0.88 contradictions, '
                'fixed American English spelling, and documented all-to-all mean-field caveats.'
            ),
            'summary': (
                'REV 1.2 (2026-11-02): Sakaguchi–Kuramoto phase-lag synchronization '
                '(K_c = 2*gamma/cos(alpha) = 7.255 rad/s) and periciliary clearance transition.'
            ),
        },
        {
            'date': '2026-11-01',
            'edition': 'REV 1.1',
            'opus': 'Added Stokesian two-layer airway epithelium context and citation checks.',
            'summary': 'REV 1.1 (2026-11-01): Added periciliary liquid threshold context and active-matter references.',
        },
        {
            'date': '2026-11-01',
            'edition': 'REV 1.0',
            'opus': 'Initial monograph on low-Reynolds ciliary arrays and Kuramoto phase locking.',
            'summary': 'REV 1.0 (2026-11-01): Active matter ciliary carpet beating and phase synchronization.',
        },
    ],
    'scite': _SCITE,
    'sidenote_1': {
        'body': (
            'Under the stated reduced model (L_c = 7.0 μm, h_col = 3.5 μm, w = 2.0%, '
            'γ = π rad/s, α = π/6), effective coupling K crosses K_c = 7.255 rad/s at '
            'h_PCL = 5.17 μm, reaches r = 0.70 at h_PCL = 5.83 μm, and plateaus for '
            'h_PCL ≥ 7.0 μm.'
        ),
        'kicker': 'SIDENOTE P.02-A · CLEARANCE THRESHOLDS IN THE REDUCED MODEL',
    },
    'sidenote_2': {
        'body': (
            'The closed-form Ott–Antonsen solution applies strictly to all-to-all coupling '
            'with a Lorentzian frequency spread. It does not derive metachronal wavelength '
            'λ_0 = 24 μm or antiplectic direction from a 3D Stokeslet lattice; both are '
            'stated inputs, and v_wave = λ_0 f_coll is wave phase speed, not net mucus '
            'advection velocity.'
        ),
        'kicker': 'SIDENOTE P.02-B · MEAN-FIELD SCOPE & PHASE SPEED VS. ADVECTION',
    },
    'skill': {
        'description': (
            'AI-agnostic physics skill for the Sakaguchi–Kuramoto ciliary phase-locking '
            'model, critical coupling K_c = 2*gamma/cos(alpha), and periciliary clearance '
            'thresholds.'
        ),
        'filename': 'ciliary-active-matter-SKILL.md',
        'name': 'ciliary-active-matter',
        'rules': [
            'Compute critical coupling K_c = 2*gamma/cos(alpha) = 4*pi/sqrt(3) = 7.2552 rad/s for Lorentzian half-width gamma = pi rad/s and phase lag alpha = pi/6.',
            'For K > K_c, compute exact all-to-all order parameter r = sqrt(1 - K_c/K) and collective angular frequency Omega = 2*pi*f_drive - 0.5*K*sin(alpha)*(1 + r^2); report v_wave = lambda_0*f_coll as phase speed on the locked branch only.',
            'Flag steric collapse when h_PCL <= 3.5 um, desynchronization when K <= K_c (h_PCL <= 5.17 um at w = 2.0% or w >= 9.27% at h_PCL = 7.0 um), and keep all-to-all model outputs distinct from 3D tissue measurements.',
        ],
    },
    'sliders': [
        {
            'label': 'Periciliary Layer Height (h_PCL)',
            'max': 10.0,
            'min': 2.0,
            'step': 0.2,
            'unit': 'μm',
            'value': 7.0,
        },
        {
            'label': 'Mucus Solids Concentration',
            'max': 10.0,
            'min': 1.0,
            'step': 0.5,
            'unit': '%',
            'value': 2.0,
        },
    ],
    'slug': 'p02',
    'spec_plate': {
        'body': (
            'Educational reduced model pairing Sakaguchi–Kuramoto mean-field phase locking '
            'with stated Stokesian clearance scaling and an independent N = 240 RK4 check.'
        ),
        'division': 'ACTIVE MATTER & MICROHYDRODYNAMICS MODEL',
        'meta': 'Fulford & Blake 1986 · Kuramoto 1975 · Button et al. 2012 · RK4 N=240 Parity',
        'title': 'Sakaguchi–Kuramoto Ciliary Synchronization & Periciliary Clearance Model',
    },
    'status_badge': 'REDATED REV 1.2',
    'steps': [
        'Stage 1 (Baseline Drive, f_0 = 14.0 Hz): Individual airway cilia beat with intrinsic frequency spread γ = π rad/s (0.50 Hz) in low-Reynolds-number Stokes flow (Re ~ 10⁻⁴).',
        'Stage 2 (Phase-Lag Coupling, α = π/6): Viscous coupling K(h, w) = K_0 s(h)² / D(w) must exceed K_c = 2γ / cos(α) = 7.255 rad/s for collective locking to emerge.',
        'Stage 3 (Locked Branch, r = 0.879): At default h_PCL = 7.0 μm and w = 2.0%, K = 32.0 rad/s locks the mode at f_coll = 11.74 Hz and phase speed v_wave = λ_0 f_coll = 281.8 μm/s (assumed λ_0 = 24 μm).',
        'Stage 4 (Desynchronization & Collapse): Compressing h_PCL to 5.0 μm (K = 5.88 < K_c) or raising mucus solids to 10.0% (K = 6.40 < K_c) drops r to 0; steric collapse occurs at h_PCL ≤ 3.5 μm.',
    ],
    'subtitle': (
        'Low-Reynolds-number hydrodynamics, Sakaguchi–Kuramoto phase-lag synchronization, '
        'and how periciliary layer height and mucus solids govern collective ciliary wave '
        'coherence in a reduced mean-field model.'
    ),
    'title': 'Active Matter Hydrodynamics and Ciliary Metachronal Wave Synchronization',
    'volume': 1,
    'volume_code': 'VOL. 01',
    'word_count': '3,400 WORDS',
}

LONGFORM_DATA = {
    'reading_time': '18 MIN READ',
    'word_count': '3,400 WORDS',
    'scite': _SCITE,
    'act1_title': "Act I — Huygens's Clocks, Taylor's Micro-Swimmers, and Metachronal Waves",
    'act1_dropcap': (
        'In February 1665, confined to his bed in The Hague with a lingering fever, '
        'Christiaan Huygens watched two brass pendulum clocks hanging from one wooden ceiling beam. '
        'No matter how he started them swinging, within half an hour their heavy pendulums locked into '
        'opposite rhythms. Tiny mechanical vibrations traveling through the shared timber gently nudged the two '
        'clocks into step. Nearly three centuries later, Geoffrey Ingram Taylor examined a '
        'related hydrodynamic question in Cambridge: how do microscopic filaments swim when '
        'viscous drag completely overwhelms inertia? Taylor showed that flexible beating hairs push long-range '
        'flow fields through the surrounding liquid. Across human airways, millions of '
        'microscopic cilia beat together without a single nerve connecting one hair to the next. Fluid stresses '
        'carry timing cues between neighbors, turning separate strokes into coordinated traveling waves.'
    ),
    'act1_plain_bridge': (
        'Millions of microscopic hairs line our breathing passages like a living carpet whose job is to sweep dust and debris up toward the throat. '
        'Random beating would fail. '
        'If each hair moved on its own schedule, the carpet would merely stir liquid back and forth in place without moving anything forward. '
        'Instead, neighboring hairs move in a smooth sequence, much like fans doing the wave around a crowded stadium. '
        'No nerve connects them. '
        'When one hair pushes water during its power stroke, that small wake nudges nearby hairs to follow a split second later. '
        'A clear watery cushion about seven microns deep gives each hair room to stand upright and complete its stroke cleanly. '
        'When that cushion shrinks or the overlying mucus thickens with solids, viscous drag overwhelms the fluid nudge, breaking the shared rhythm and stopping the traveling wave.'
    ),
    'act1_body': (
        'In 1972, John R. Blake modeled airway cilia as slender-body Stokeslets operating '
        'above a solid no-slip boundary wall. Three years later, Yoshiki Kuramoto formulated '
        'a tractable phase-oscillator model showing how distributed oscillators with spread '
        'frequencies lock above a sharp coupling threshold (Kuramoto 1975). '
        'In 1986, Fulford and Blake modeled mucociliary transport in '
        'the lung as a two-layer low-Reynolds-number flow coupling a watery periciliary layer '
        'to an overlying mucus blanket (DOI 10.1016/s0022-5193(86)80098-4). Later '
        'experiments by Button and colleagues (Science 2012, DOI 10.1126/science.1223012) '
        'showed that a periciliary polymer brush near seven microns thick helps keep mucus '
        'from collapsing onto epithelial cilia. Together, these foundations show why geometric '
        'clearance and viscous load set whether collective phase locking can persist.'
    ),
    'act1_stakes': (
        'Ships and propellers push water using inertia, accelerating a fluid mass backward '
        'to move forward. Inside human airways, cilia are only about seven microns long and '
        'beat at Reynolds numbers near 10⁻⁴, where viscous friction dominates completely. '
        'Under linear, time-reversible Stokes flow, Edward Purcell showed in 1977 that any '
        'reciprocal back-and-forth hinge motion yields zero net propulsion. Cilia bypass '
        'that symmetry with a two-part cycle: an upright, extended power stroke near the '
        'mucus underside and a curled recovery stroke close to the cell surface. When '
        'dehydration compresses the periciliary layer, cilia lose room to extend, viscous '
        'drag rises, and hydrodynamic coupling drops below the locking threshold.'
    ),
    'pullquote': (
        '"At Reynolds number ~ 10⁻⁴, reciprocal motion goes nowhere; cilia rely on an '
        'asymmetric stroke cycle and viscous phase coupling above K_c to sustain a '
        'metachronal wave."'
    ),
    'chronology': [
        ('1665', 'Christiaan Huygens documents anti-phase locking of pendulum clocks on a shared beam.'),
        ('1972', 'John R. Blake formulates wall-bounded Stokeslet image flows for ciliated surfaces.'),
        ('1975', 'Yoshiki Kuramoto derives the synchronization threshold for coupled phase oscillators (Lecture Notes in Physics, 39).'),
        ('1986', 'Fulford and Blake model two-layer low-Reynolds mucociliary transport (DOI 10.1016/s0022-5193(86)80098-4).'),
        ('2012', 'Button et al. characterize the periciliary brush separating mucus from airway epithelia (DOI 10.1126/science.1223012).'),
    ],
    'act2_title': 'Act II — How It Works: Sakaguchi–Kuramoto Phase Locking & Clearance Scaling',
    'act2_analogy': (
        'Picture fans in a stadium doing the wave. Nobody sprints around the stands; each '
        'person stands and sits a fraction of a second after their neighbor, sending a fast '
        'ripple across the arena. Airway cilia likewise stay anchored to the cell wall while '
        'timed phase delays create a traveling surface wave. Where the analogy stops: '
        'stadium fans coordinate by sight and push no heavy fluid, whereas cilia have no '
        'vision or shared nerves and couple only through viscous liquid drag.'
    ),
    'act2_plain_primer': (
        'Two sliders drive the interactive model below. The first slider sets Periciliary '
        'Layer Height (h_PCL), the depth of the watery cushion around seven-micron cilia. '
        'At seven microns or deeper, the model gives each cilium full clearance and coupling '
        'plateaus. Below seven microns, clearance shrinks until coupling drops below the '
        'locking threshold at 5.17 microns (at two percent solids), and steric collapse pins '
        'the cilia at 3.5 microns. The second slider sets Mucus Solids Concentration (w), '
        'which raises viscous drag quadratically in the model. At two percent solids and '
        'seven microns depth, the array locks strongly; by ten percent solids, viscous load '
        'pushes coupling below threshold and the coherent wave disappears.'
    ),
    'distill_diagram': {
        'analogy_title': 'Stadium Wave Metachronal Relay',
        'analogy_sub': 'Anchored cilia create a traveling phase ripple through viscous coupling',
        'force_a_title': 'Periciliary Layer Height (h_PCL)',
        'force_a_sub': 'Clearance height for upright power strokes (plateaus at ≥ 7.0 μm)',
        'force_b_title': 'Mucus Solids Concentration (w)',
        'force_b_sub': 'Viscous load D(w) opposing hydrodynamic coupling',
        'threshold_title': 'Coupling Threshold (K > K_c = 7.255 rad/s)',
        'threshold_pass': 'Locked branch (h_PCL > 5.17 μm at w = 2%; r ≥ 0.70 above 5.83 μm)',
        'threshold_fail': 'Unlocked (K ≤ K_c) or steric collapse (h_PCL ≤ 3.5 μm): v_wave = 0',
    },
    'act2_intuition': (
        'Each cilium executes an asymmetric stroke in low-Reynolds-number fluid (Re ~ 10⁻⁴), '
        'with an extended power stroke and a tucked recovery stroke. To turn that qualitative '
        'picture into a checkable calculation, this folio uses an all-to-all Sakaguchi–Kuramoto '
        'mean-field model with Lorentzian natural-frequency half-width γ = π rad/s (0.50 Hz) '
        'and phase lag α = π/6 rad. The exact critical coupling is K_c = 2γ / cos(α) = '
        '4π / √3 ≈ 7.255 rad/s. Above K_c, the stationary order parameter is r = √(1 − K_c / K), '
        'and phase frustration shifts the locked collective angular frequency to '
        'Ω = 2π f_drive − (K/2) sin(α) (1 + r²). At the stated baseline (h_PCL = 7.0 μm, '
        'w = 2.0%, f_0 = 14.0 Hz, K_0 = 32.0 rad/s), K / K_c = 4.41 gives r = 0.879 and '
        'f_coll = 11.74 Hz. Pairing f_coll with an assumed wavelength λ_0 = 24.0 μm yields '
        'a wave phase speed v_wave = 281.8 μm/s.'
    ),
    'act2_deepening': (
        'Transparency about reduced-model assumptions matters here. First, the closed-form '
        'Ott–Antonsen expressions for r and Ω are exact for uniform all-to-all coupling '
        '(K_ij = K/N) in the N → ∞ limit with Lorentzian frequency spread; our offline script '
        'cross-checks them against RK4 integration of N = 240 oscillators (giving r ≈ 0.881 '
        'and f_coll ≈ 11.74 Hz at default). A spatial 2D lattice with Blake image Stokeslets '
        '(decaying as h²/d³ above a no-slip wall) can also form local defects and chimeras '
        'that a mean-field order parameter omits. Second, the model scales coupling as '
        'K(h, w) = K_0 s(h)² / D(w) with clearance fraction s(h) = clamp((h − 3.5)/3.5, 0, 1) '
        'and drag factor D(w) = (1 + 0.20 (w/2)²) / 1.20. Thus coupling plateaus flat for '
        'h_PCL ≥ 7.0 μm, and f_0 = 14.0 Hz is the baseline drive at (h ≥ 7.0 μm, w = 2.0%), '
        'not an unloaded zero-mucus limit (at w = 1.0%, D = 0.875 raises f_coll to 13.38 Hz). '
        'Third, λ_0 = 24.0 μm and antiplectic wave sense are stated inputs rather than outputs '
        'of K_ij, so v_wave = λ_0 f_coll is wave phase speed rather than net mucus advection '
        'speed. Because v_wave is reported only on the locked branch (K > K_c), crossing '
        'threshold at h_c = 5.17 μm (w = 2%) or w_c = 9.27% (h = 7 μm) produces a step jump '
        'in v_wave while r rises continuously from zero.'
    ),
    'walkthrough': [
        'Experiment 1 (Default Locked State): At h_PCL = 7.0 μm and w = 2.0%, observe K/K_c = 4.41, Kuramoto order parameter r = 0.879, collective frequency f_coll = 11.74 Hz, and phase speed v_wave = 281.8 μm/s.',
        'Experiment 2 (Periciliary Compression): Lower Periciliary Layer Height from 7.0 μm to 5.6 μm (partial coherence, r = 0.608), then to 5.0 μm where K = 5.88 < K_c = 7.26 rad/s drops r and v_wave to zero, and to 3.4 μm for steric collapse.',
        'Experiment 3 (Mucus Viscous Load): Return h_PCL to 7.0 μm and raise Mucus Solids Concentration toward 10.0%; viscous load D(w) = 5.0 pushes K = 6.40 below K_c and extinguishes the synchronized wave.',
    ],
    'act4_title': 'Act IV — Computational Methods, Verification & Research Context',
    'act4_human_ai': (
        'High-speed video microscopy of airway epithelial cultures paired with optical-flow '
        'phase analysis lets researchers estimate beat frequency, spatial coherence, and '
        'metachronal wave patterns from image sequences. Open-source computational tools '
        'support complementary pieces of this workflow: sparse system identification in '
        'dynamicslab/pysindy (DOI 10.1073/pnas.1517384113) fits candidate low-dimensional '
        'dynamical equations to time-series data, while spectral PDE solvers such as '
        'DedalusProject/dedalus (Burns et al. 2020, DOI 10.1103/PhysRevResearch.2.023068) '
        'simulate continuum fluid layers. Primary literature references on this page are '
        'cross-checked against the citation cache and Scite index (DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening': (
        'In this folio, the interactive browser solver and the standalone Python verifier '
        '(skills/physics/p02/verify_p02_kuramoto_cilia.py) implement the exact same '
        'Sakaguchi–Kuramoto formulas and pass automated Node.js parity tests across slider '
        'regimes. The verifier also integrates N = 240 coupled oscillators via fourth-order '
        'Runge–Kutta to check both the locked state above K_c and the incoherent state below '
        'K_c without relying solely on closed-form algebra. Open research questions remain '
        'beyond this reduced model: how patchy tissue damage, non-Newtonian mucus yield '
        'stress, and full three-dimensional hydrodynamic interactions shape local clearance '
        'in living airways.'
    ),
    'cf_bridge': (
        'Cross-disciplinary context (not modeled here): Button et al. (2012, DOI '
        '10.1126/science.1223012) describe how airway surface dehydration compresses the '
        'periciliary brush in cystic fibrosis airway disease. Whether approved CFTR '
        'modulators or investigational approaches such as ENaC blockers or inhaled nucleic-acid '
        'therapies restore mucociliary clearance in patients depends on clinical and tissue '
        'evidence outside this educational 1D phase-oscillator model. Independent open-source '
        'research, not medical advice.'
    ),
    'sources': [
        'Fulford, G. R., & Blake, J. R. (1986). Muco-ciliary transport in the lung. Journal of Theoretical Biology, 121(4), 381–402. DOI: 10.1016/s0022-5193(86)80098-4.',
        'Kuramoto, Y. (1975). Self-entrainment of a population of coupled non-linear oscillators. Lecture Notes in Physics, 39, 420–422.',
        'Button, B., et al. (2012). A Periciliary Brush Promotes the Lung Health by Separating the Mucus Layer from Airway Epithelia. Science, 337(6097), 937–941. DOI: 10.1126/science.1223012.',
        'Blake, J. R. (1972). A model for the micro-structure in ciliated organisms. Journal of Fluid Mechanics, 55(1), 1–23.',
        'Purcell, E. M. (1977). Life at low Reynolds number. American Journal of Physics, 45(1), 3–11.',
        'Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016). Discovering governing equations from data by sparse identification of nonlinear dynamical systems (dynamicslab/pysindy). PNAS, 113(15), 3932–3937. DOI: 10.1073/pnas.1517384113.',
        'Burns, K. J., Vasil, G. M., Oishi, J. S., Lecoanet, D., & Brown, B. P. (2020). Dedalus: A flexible framework for numerical simulations with spectral methods. Physical Review Research, 2(2), 023068. DOI: 10.1103/PhysRevResearch.2.023068.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning. Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Sakaguchi-Kuramoto '
        'ciliary array and periciliary clearance model illustration">\n'
        '            <rect id="tp-p02-mucus-bar" x="55" y="82.5" width="570" height="25.5" '
        'fill="var(--tp-verdigris)" fill-opacity="0.18" stroke="var(--tp-verdigris)" stroke-width="2"/>\n'
        '            <line x1="55" y1="168" x2="625" y2="168" stroke="currentColor" stroke-width="2.5"/>\n'
        '            <path d="M 110 168 Q 105 132 135 108" fill="none" stroke="var(--tp-prussian)" stroke-width="3"/>\n'
        '            <path d="M 175 168 Q 175 128 210 104" fill="none" stroke="var(--tp-prussian)" stroke-width="3"/>\n'
        '            <path d="M 240 168 Q 250 132 280 110" fill="none" stroke="var(--tp-prussian)" stroke-width="3"/>\n'
        '            <path d="M 305 168 Q 330 146 345 134" fill="none" stroke="var(--tp-minium)" stroke-width="2.5"/>\n'
        '            <path d="M 370 168 Q 395 148 405 138" fill="none" stroke="var(--tp-minium)" stroke-width="2.5"/>\n'
        '            <path d="M 435 168 Q 430 132 465 108" fill="none" stroke="var(--tp-prussian)" stroke-width="3"/>\n'
        '            <path d="M 500 168 Q 500 128 535 104" fill="none" stroke="var(--tp-prussian)" stroke-width="3"/>\n'
        '            <path id="tp-p02-wave-path" d="M 80 118.0 Q 112.5 101.7 145 118.0 Q 177.5 134.3 210 118.0 '
        'Q 242.5 101.7 275 118.0 Q 307.5 134.3 340 118.0 Q 372.5 101.7 405 118.0 Q 437.5 134.3 470 118.0 '
        'Q 502.5 101.7 535 118.0 Q 567.5 134.3 600 118.0" fill="none" stroke="var(--tp-prussian)" '
        'stroke-width="2" stroke-dasharray="5 4"/>\n'
        '            <text id="tp-p02-banner-text" x="62" y="24" font-size="11" fill="var(--tp-verdigris)">'
        'Sakaguchi–Kuramoto (model) · r = 0.879 · f_coll = 11.74 Hz · v_wave = 281.8 μm/s</text>\n'
        '            <text id="tp-p02-sub-text" x="62" y="196" font-size="11" fill="currentColor">'
        'h_PCL = 7.0 μm · solids w = 2.0% · K/K_c = 4.41 (α = π/6, λ_0 = 24 μm assumed)</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining airway epithelial cilia beating in a '
        'coordinated metachronal wave beneath a translucent mucus layer (artistic impression, '
        'not a measured micrograph)'
    ),
    'caption': (
        'Conceptual Vision Plate P.02-V (Imagining What It Would Look Like) · Artistic '
        'illustration imagining a carpet of airway cilia beating in a coordinated wave '
        'beneath the mucus layer; not a measured micrograph.'
    ),
}

DISPATCH = {
    'kicker': 'ACTIVE MATTER HYDRODYNAMICS · SAKAGUCHI–KURAMOTO PHASE LOCKING',
    'headline': 'Sakaguchi–Kuramoto Phase Locking and Periciliary Clearance Thresholds',
    'body': (
        'Active-matter modeling (Fulford & Blake 1986, DOI 10.1016/s0022-5193(86)80098-4; '
        'Kuramoto 1975; Button et al. 2012, DOI '
        '10.1126/science.1223012) frames how periciliary layer height and mucus solids load '
        'govern whether coupled airway cilia stay above the synchronization threshold.'
    ),
}

META_3D = (
    'Sakaguchi–Kuramoto Antiplectic Ciliary Phase Wave (model)',
    'X: Streamwise Epithelial Axis · Z: Spanwise Cilia Array · Y: Metachronal Phase Wave Height',
)

ES_TRANSLATION = {
    'title_es': 'Hidrodinámica de Materia Activa y Sincronización de Ondas Metacrónicas Ciliares',
    'subtitle_es': (
        'Hidrodinámica a bajo número de Reynolds, sincronización con desfase de '
        'Sakaguchi–Kuramoto y cómo la altura periciliar y los sólidos del moco gobiernan '
        'la coherencia colectiva en un modelo reducido de campo medio.'
    ),
    'why_es': (
        'Como la ola en un estadio donde cada persona se levanta un instante después de su '
        'vecina, millones de cilios coordinan su batido a través del fluido sin nervios.'
    ),
    'plain_es': (
        'Millones de pelitos microscópicos cubren nuestras vías respiratorias como una '
        'alfombra viva. Su tarea es barrer polvo y partículas hacia la garganta. '
        'Si cada pelito se moviera al azar, el líquido solo se agitaría en el mismo sitio. '
        'En cambio, los vecinos se mueven en secuencia, como la ola en un estadio de futbol. '
        'Ningún nervio conecta un pelito con otro. '
        'Cuando uno empuja el agua, su pequeña corriente invita al vecino a seguirlo. '
        'Un colchón de agua de unas siete micras permite que cada cilio se estire por completo. '
        'Si esa capa se mantiene hidratada y el moco ligero, el acoplamiento aguanta. '
        'Si el colchón se encoge o el moco se vuelve espeso, el arrastre vence al empuje. '
        'El ritmo compartido se rompe y la onda viajera se detiene.'
    ),
    'deep_es': (
        'Este folio implementa un modelo de campo medio de Sakaguchi–Kuramoto con dispersión '
        'lorentziana γ = π rad/s (0.50 Hz) y desfase α = π/6, comprobado por integración RK4 '
        'de N = 240 osciladores. En el punto base (h_PCL = 7.0 μm, w = 2.0%), K/K_c = 4.41 '
        'produce r = 0.879, f_coll = 11.74 Hz y velocidad de fase v_wave = 281.8 μm/s con '
        'λ_0 = 24 μm asumida; por debajo de h_PCL = 5.17 μm o por encima de w = 9.27%, '
        'K ≤ K_c y la onda coherente desaparece.'
    ),
    'bridge_es': (
        'Contexto interdisciplinario (no modelado aquí): Button et al. (2012, DOI '
        '10.1126/science.1223012) describen cómo la deshidratación superficial comprime el '
        'cepillo periciliar en la fibrosis quística. Si los moduladores aprobados de CFTR o '
        'enfoques en investigación restauran el aclaramiento mucociliar depende de evidencia '
        'clínica fuera de este modelo educativo. Investigación independiente, no asesoría médica.'
    ),
    'act1_dropcap_es': (
        'En febrero de 1665, en cama en La Haya por una fiebre persistente, Christiaan '
        'Huygens observó dos relojes de péndulo colgados de una misma viga de madera. '
        'Sin importar cómo los pusiera en marcha, en media hora sus péndulos quedaban en '
        'ritmo opuesto y sincronizado. Vibraciones diminutas en la viga los alineaban. '
        'Casi tres siglos después, Geoffrey Ingram Taylor estudió una pregunta cercana en '
        'Cambridge: cómo nadan los filamentos microscópicos cuando la fricción viscosa domina '
        'a la inercia. Taylor mostró que las fibras en movimiento crean campos de flujo de '
        'largo alcance. En las vías respiratorias humanas, millones de cilios laten en '
        'conjunto sin cables nerviosos entre ellos; el fluido comparte la señal de tiempo y '
        'organiza ondas viajeras.'
    ),
    'act1_body_es': (
        'En 1972, John R. Blake modeló los cilios respiratorios como Stokeslets de cuerpo '
        'esbelto sobre una pared sólida sin deslizamiento. Tres años después, Yoshiki '
        'Kuramoto formuló un modelo de osciladores de fase que muestra cómo frecuencias '
        'distintas se acoplan al superar un umbral crítico (Kuramoto 1975). '
        'En 1986, Fulford y Blake modelaron el transporte mucociliar '
        'pulmonar como un flujo de dos capas a bajo número de Reynolds que acopla la capa '
        'periciliar acuosa con el manto de moco (DOI 10.1016/s0022-5193(86)80098-4). '
        'Experimentos posteriores de Button y colaboradores (Science 2012, DOI '
        '10.1126/science.1223012) mostraron que un cepillo periciliar cercano a siete micras '
        'ayuda a separar el moco del epitelio. Juntas, estas bases explican por qué el '
        'espacio libre y la carga viscosa deciden si la sincronización persiste.'
    ),
    'act1_stakes_es': (
        'Los barcos y las hélices impulsan agua gracias a la inercia. En las vías '
        'respiratorias humanas, los cilios miden cerca de siete micras y trabajan a números '
        'de Reynolds cercanos a 10⁻⁴, donde la fricción viscosa domina por completo. En flujo '
        'de Stokes lineal y reversible en el tiempo, Edward Purcell mostró en 1977 que un '
        'movimiento simétrico de ida y vuelta no produce propulsión neta. Los cilios rompen '
        'esa simetría con un ciclo en dos tiempos: un golpe de empuje erguido cerca del moco '
        'y un golpe de regreso encogido junto a la pared celular. Si la deshidratación encoge '
        'la capa periciliar, falta espacio para estirarse, sube el arrastre y el acoplamiento '
        'cae por debajo del umbral.'
    ),
    'pullquote_es': (
        '"A número de Reynolds ~ 10⁻⁴, un vaivén simétrico no avanza; los cilios dependen '
        'de un batido asimétrico y de un acoplamiento viscoso por encima de K_c para sostener '
        'una onda metacrónica."'
    ),
    'act2_analogy_es': (
        'Imagina un estadio donde el público hace la ola. Nadie corre por las gradas; cada '
        'persona se levanta y se sienta una fracción de segundo después de su vecina, creando '
        'un pulso veloz alrededor de la cancha. Los cilios respiratorios también siguen '
        'anclados a la célula mientras sus desfases forman una onda superficial. Donde '
        'termina la analogía: en el estadio la gente se coordina con la vista y no empuja '
        'fluido pesado, mientras que los cilios no ven ni comparten nervios y se acoplan solo '
        'por arrastre viscoso en el líquido.'
    ),
    'act2_plain_primer_es': (
        'Dos deslizadores controlan el modelo interactivo. El primero ajusta la Altura de la '
        'Capa Periciliar (h_PCL), la profundidad del colchón acuoso alrededor de cilios de '
        'siete micras. A partir de siete micras el modelo otorga holgura completa y el '
        'acoplamiento llega a una meseta. Por debajo de siete micras el acoplamiento cae '
        'hasta cruzar el umbral crítico en 5.17 micras (con dos por ciento de sólidos), y el '
        'colapso estérico detiene los cilios en 3.5 micras. El segundo deslizador ajusta la '
        'Concentración de Sólidos del Moco (w), que eleva la carga viscosa de forma cuadrática '
        'en el modelo. Con dos por ciento de sólidos y siete micras el sistema se acopla; al '
        'llegar a diez por ciento la carga viscosa rompe la sincronización y la onda cesa.'
    ),
    'act2_intuition_es': (
        'Cada cilio ejecuta un golpe asimétrico a bajo número de Reynolds (Re ~ 10⁻⁴). Para '
        'volver esa imagen un cálculo comprobable, este folio usa un modelo de campo medio '
        'todo-con-todo de Sakaguchi–Kuramoto con semiancho lorentziano γ = π rad/s (0.50 Hz) '
        'y desfase α = π/6 rad. El acoplamiento crítico exacto es K_c = 2γ / cos(α) = '
        '4π / √3 ≈ 7.255 rad/s. Por encima de K_c, el parámetro de orden estacionario es '
        'r = √(1 − K_c / K) y el desfase desplaza la frecuencia angular colectiva a '
        'Ω = 2π f_drive − (K/2) sin(α) (1 + r²). En el estado base (h_PCL = 7.0 μm, '
        'w = 2.0%, f_0 = 14.0 Hz, K_0 = 32.0 rad/s), K / K_c = 4.41 entrega r = 0.879 y '
        'f_coll = 11.74 Hz. Con una longitud de onda asumida λ_0 = 24.0 μm se obtiene la '
        'velocidad de fase v_wave = 281.8 μm/s.'
    ),
    'act2_deepening_es': (
        'Conviene dejar claros los límites del modelo reducido. Primero, las fórmulas '
        'cerradas de Ott–Antonsen para r y Ω son exactas para acoplamiento uniforme '
        'todo-con-todo (K_ij = K/N) en el límite N → ∞ con distribución lorentziana; nuestro '
        'script sin conexión las contrasta con integración RK4 de N = 240 osciladores '
        '(r ≈ 0.881 y f_coll ≈ 11.74 Hz en el valor base). Una red espacial 2D con '
        'Stokeslets imagen de Blake (decaimiento h²/d³ sobre pared sólida) puede presentar '
        'defectos locales ausentes en el campo medio. Segundo, el modelo escala '
        'K(h, w) = K_0 s(h)² / D(w) con fracción libre s(h) = clamp((h − 3.5)/3.5, 0, 1) y '
        'carga viscosa D(w) = (1 + 0.20 (w/2)²) / 1.20. Así, el acoplamiento se aplana para '
        'h_PCL ≥ 7.0 μm y f_0 = 14.0 Hz es la frecuencia base en (h ≥ 7.0 μm, w = 2.0%), no '
        'un límite sin carga (en w = 1.0%, D = 0.875 eleva f_coll a 13.38 Hz). Tercero, '
        'λ_0 = 24.0 μm y el sentido antipléctico son entradas asumidas, por lo que '
        'v_wave = λ_0 f_coll es velocidad de fase y no rapidez neta de arrastre del moco. '
        'Al definir v_wave solo en la rama acoplada (K > K_c), cruzar el umbral en '
        'h_c = 5.17 μm (w = 2%) o w_c = 9.27% (h = 7 μm) produce un salto en v_wave mientras '
        'r crece de manera continua desde cero.'
    ),
    'act4_human_ai_es': (
        'La microscopía de video de alta velocidad en cultivos epiteliales, combinada con '
        'análisis de fase por flujo óptico, permite estimar frecuencia de batido, coherencia '
        'espacial y patrones metacrónicos a partir de imágenes. Herramientas de código abierto '
        'cubren etapas complementarias: la identificación dispersa en dynamicslab/pysindy '
        '(DOI 10.1073/pnas.1517384113) ajusta ecuaciones dinámicas candidatas a series de '
        'tiempo, mientras que solucionadores espectrales de EDP como DedalusProject/dedalus '
        '(Burns et al. 2020, DOI 10.1103/PhysRevResearch.2.023068) simulan capas de fluido '
        'continuo. Las citas primarias de esta página se contrastan contra el caché de citas '
        'y el índice Scite (DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening_es': (
        'En este folio, el solucionador del navegador y el verificador independiente en '
        'Python (skills/physics/p02/verify_p02_kuramoto_cilia.py) ejecutan las mismas '
        'ecuaciones de Sakaguchi–Kuramoto y superan pruebas automáticas de paridad en Node.js. '
        'El verificador integra además N = 240 osciladores mediante Runge–Kutta de cuarto '
        'orden para comprobar tanto la rama acoplada sobre K_c como la pérdida de coherencia '
        'bajo K_c. Fuera de este modelo reducido siguen abiertas preguntas clave: cómo el '
        'daño heterogéneo en parches, el esfuerzo de fluencia no newtoniano del moco y las '
        'interacciones hidrodinámicas en tres dimensiones moldean el transporte en tejido vivo.'
    ),
    'disc_body_es': (
        'El modelado de materia activa (Fulford & Blake 1986, DOI '
        '10.1016/s0022-5193(86)80098-4; Kuramoto 1975; Button et al. '
        '2012, DOI 10.1126/science.1223012) enmarca cómo la altura periciliar y la carga de '
        'sólidos del moco determinan si los cilios acoplados superan el umbral de sincronización.'
    ),
    'steps_es': [
        'Etapa 1 (Impulso base, f_0 = 14.0 Hz): Los cilios laten con dispersión intrínseca γ = π rad/s (0.50 Hz) en flujo de Stokes (Re ~ 10⁻⁴).',
        'Etapa 2 (Acoplamiento con desfase, α = π/6): El acoplamiento viscoso K(h, w) = K_0 s(h)² / D(w) debe superar K_c = 2γ / cos(α) = 7.255 rad/s para lograr bloqueo colectivo.',
        'Etapa 3 (Rama acoplada, r = 0.879): En el punto base h_PCL = 7.0 μm y w = 2.0%, K = 32.0 rad/s fija f_coll = 11.74 Hz y velocidad de fase v_wave = λ_0 f_coll = 281.8 μm/s (con λ_0 = 24 μm asumida).',
        'Etapa 4 (Desincronización y colapso): Comprimir h_PCL a 5.0 μm (K = 5.88 < K_c) o subir sólidos del moco a 10.0% (K = 6.40 < K_c) lleva r a 0; el colapso estérico ocurre en h_PCL ≤ 3.5 μm.',
    ],
    'rules_es': [
        'Calcular el acoplamiento crítico K_c = 2*gamma/cos(alpha) = 4*pi/sqrt(3) = 7.2552 rad/s para semiancho lorentziano gamma = pi rad/s y desfase alpha = pi/6.',
        'Para K > K_c, calcular el parámetro de orden exacto todo-con-todo r = sqrt(1 - K_c/K) y la frecuencia angular colectiva Omega = 2*pi*f_drive - 0.5*K*sin(alpha)*(1 + r^2); reportar v_wave = lambda_0*f_coll como velocidad de fase solo en la rama acoplada.',
        'Marcar colapso estérico cuando h_PCL <= 3.5 um, desincronización cuando K <= K_c (h_PCL <= 5.17 um en w = 2.0% o w >= 9.27% en h_PCL = 7.0 um), y distinguir las salidas del modelo de campo medio de mediciones en tejido 3D.',
    ],
    'walkthrough_es': [
        'Experimento 1 (Estado acoplado base): En h_PCL = 7.0 μm y w = 2.0%, observa K/K_c = 4.41, parámetro de orden de Kuramoto r = 0.879, frecuencia colectiva f_coll = 11.74 Hz y velocidad de fase v_wave = 281.8 μm/s.',
        'Experimento 2 (Compresión periciliar): Reduce la Altura de la Capa Periciliar de 7.0 μm a 5.6 μm (coherencia parcial, r = 0.608), luego a 5.0 μm donde K = 5.88 < K_c = 7.26 rad/s anula r y v_wave, y a 3.4 μm para colapso estérico.',
        'Experimento 3 (Carga viscosa del moco): Regresa h_PCL a 7.0 μm y sube la Concentración de Sólidos hacia 10.0%; la carga D(w) = 5.0 empuja K = 6.40 por debajo de K_c y apaga la onda sincronizada.',
    ],
    'distill_diagram_es': {
        'analogy_title': 'Relevo metacrónico de la ola del estadio',
        'analogy_sub': 'Cilios anclados crean una onda de fase viajera por acoplamiento viscoso',
        'force_a_title': 'Altura de la capa periciliar (h_PCL)',
        'force_a_sub': 'Holgura para golpes erguidos (meseta a partir de ≥ 7.0 μm)',
        'force_b_title': 'Concentración de sólidos del moco (w)',
        'force_b_sub': 'Carga viscosa D(w) que frena el acoplamiento hidrodinámico',
        'threshold_title': 'Umbral de acoplamiento (K > K_c = 7.255 rad/s)',
        'threshold_pass': 'Rama acoplada (h_PCL > 5.17 μm en w = 2%; r ≥ 0.70 arriba de 5.83 μm)',
        'threshold_fail': 'Desincronizada (K ≤ K_c) o colapso estérico (h_PCL ≤ 3.5 μm): v_wave = 0',
    },
    'sidenote_1_es': {
        'body': (
            'En el modelo reducido declarado (L_c = 7.0 μm, h_col = 3.5 μm, w = 2.0%, '
            'γ = π rad/s, α = π/6), el acoplamiento K cruza K_c = 7.255 rad/s en '
            'h_PCL = 5.17 μm, alcanza r = 0.70 en h_PCL = 5.83 μm y entra en meseta para '
            'h_PCL ≥ 7.0 μm.'
        ),
        'kicker': 'NOTA LATERAL P.02-A · UMBRALES DE HOLGURA EN EL MODELO REDUCIDO',
    },
    'sidenote_2_es': {
        'body': (
            'La solución cerrada de Ott–Antonsen aplica estrictamente al acoplamiento '
            'todo-con-todo con frecuencias lorentzianas. No deduce la longitud de onda '
            'λ_0 = 24 μm ni el sentido antipléctico desde una red de Stokeslets en 3D; '
            'ambos son entradas asumidas, y v_wave = λ_0 f_coll es velocidad de fase, no '
            'rapidez neta de arrastre del moco.'
        ),
        'kicker': 'NOTA LATERAL P.02-B · ALCANCE DE CAMPO MEDIO Y VELOCIDAD DE FASE',
    },
}
