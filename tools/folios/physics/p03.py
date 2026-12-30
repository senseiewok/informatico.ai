#!/usr/bin/env python3
"""Folio P.03 (PHYSICS): Soft Matter Rheology and Anomalous Subdiffusion in Entangled Mucin Hydrogels."""
from __future__ import annotations

SLUG = 'p03'

PILLAR = 'physics'

_SCITE = {
    'doi': '10.1103/PhysRevLett.74.1250',
    'fetched_on': '2026-11-08',
    'citing_publications': 1778,
    'supporting': 36,
    'mentioning': 1783,
    'contrasting': 3,
    'retracted': False,
    'summary': (
        'Scite index entry for Mason & Weitz 1995 (DOI 10.1103/PhysRevLett.74.1250), '
        'checked 2026-11-08 [observed: Scite ML citation classification]: 1,778 citing '
        'publications (36 supporting, 1,783 mentioning, 3 contrasting), 0 retractions.'
    ),
}

FOLIO = {
    'category_code': 'P',
    'colophon': {
        'benchmarks': 'Carreau 1972 · de Gennes 1979 · Mason & Weitz 1995 · Lai et al. 2007/2009',
        'bridge': 'Mesh Steric Threshold ↔ Non-Viral Airway Delivery Research Context',
        'identifier': 'P.03 · Soft Matter & Subdiffusion',
        'kernels': 'Carreau Shear-Thinning (a=2) · de Gennes Scaling ξ ~ w^(−0.75) · Ogston Void K',
    },
    'current_edition': 'REV 1.2',
    'date_published': '2026-11-01',
    'date_redated': '2026-11-02',
    'folio_id': 'P.03',
    'governing_law': 'η(γ̇) = η_∞ + (η_0 − η_∞)[1 + (λ γ̇)²]^((n−1)/2) · ξ_mesh ~ w^(−0.75)',
    'governing_law_latex': (
        r"\eta(\dot{\gamma}) = \eta_\infty + (\eta_0 - \eta_\infty)\left[1 + (\lambda \dot{\gamma})^2\right]^{(n-1)/2}, "
        r"\\ \xi_{\mathrm{mesh}} \sim w^{-0.75}"
    ),
    'kernel_verdict': 'Checked against stdlib Carreau, de Gennes & 3D Ogston script',
    'kernel_verdict_es': 'Comprobado con el script stdlib Carreau, de Gennes y Ogston 3D',
    'pillar': 'physics',
    'primary_kernel': 'skills/physics/p03/verify_p03_mucus_rheology.py',
    'reading_time': '10 MIN READ',
    'readouts': [
        {'label': 'Mesh Pore Size (ξ_mesh)', 'value': '140.0 nm (w = 2.0%, ξ_0 = 140 nm model)'},
        {'label': 'Subdiffusion Exponent (α)', 'value': '0.814 (d_p/ξ = 0.464, K = 0.844, model)'},
        {'label': 'Zero-Shear Viscosity (η_0)', 'value': '0.055 Pa·s (η(10 s⁻¹) = 0.034 Pa·s, model)'},
        {'label': 'Transport Regime', 'value': 'MOBILE PENETRATION (d_p < ξ, MODEL)'},
    ],
    'revisions': [
        {
            'date': '2026-11-02',
            'edition': 'REV 1.2',
            'opus': (
                'Grounding update (2026-12-30): added stdlib verifier with 3D Crofton Ogston Monte Carlo '
                'and Carreau monotonicity checks, wired live bilingual JS solver, resolved 300/65 nm vs '
                '140/49.5 nm contradictions, separated Carreau (1972) from Yasuda (1979/1981), clarified '
                'Ogston void fraction K vs diffusivity D/D_0, and corrected SIMPLIFY-DN trial context.'
            ),
            'summary': (
                'REV 1.2 (2026-11-02): Carreau (a = 2, n = 0.30) shear-thinning rheology and assumed '
                'de Gennes scaling ξ(w) = 140*(2/w)^0.75 nm for 65 nm particles across 2% (α = 0.814) '
                'vs 8% solids (ξ = 49.5 nm, α = 0.152).'
            ),
        },
        {
            'date': '2026-11-01',
            'edition': 'REV 1.1',
            'opus': 'Added illustrative rheometry bench sketch and aerosol filtration boundary notes.',
            'summary': (
                'REV 1.1 (2026-11-01): Added CSI MasterFormat 11 53 43 / 23 41 33 laboratory rheometry '
                'bench sketch and shear-thinning subdiffusion context.'
            ),
        },
        {
            'date': '2026-11-01',
            'edition': 'REV 1.0',
            'opus': 'Initial monograph on mucus gel Carreau rheology and anomalous subdiffusion.',
            'summary': (
                'REV 1.0 (2026-11-01): Soft matter mucus gel rheology and nanoparticle anomalous '
                'subdiffusion.'
            ),
        },
    ],
    'scite': _SCITE,
    'sidenote_1': {
        'body': (
            'In this reduced model (ξ_0 = 140 nm at w_0 = 2%), a 65 nm neutral bead stays mobile '
            '(α = 0.814). At 8% solids (ξ = 49.5 nm), steric caging drops α to 0.152. Real mucus '
            'spans broad pore sizes, so these figures illustrate scaling rather than a clinical rule.'
        ),
        'kicker': 'SIDENOTE P.03-A · MODEL THRESHOLDS VS. REAL AIRWAY MUCUS',
    },
    'sidenote_2': {
        'body': (
            'In Mason & Weitz passive microrheology (DOI 10.1103/PhysRevLett.74.1250), thermal '
            'trajectories yield ⟨Δr²(t)⟩ = 6 D_α t^α, with D_α in m²·s^(−α). This folio uses a '
            'piecewise teaching closure for α(d_p/ξ) that steps from 0.60 to 0.20 at d_p = ξ.'
        ),
        'kicker': 'SIDENOTE P.03-B · PASSIVE MICRORHEOLOGY & CLOSURE SCOPE (DOI 10.1103/PhysRevLett.74.1250)',
    },
    'skill': {
        'description': (
            'AI-agnostic soft-matter physics skill for Carreau shear-thinning, de Gennes flexible-chain '
            'mesh scaling, Ogston static void fraction, and nanoparticle subdiffusion (not medical advice).'
        ),
        'filename': 'mucus-soft-matter-SKILL.md',
        'name': 'mucus-soft-matter',
        'rules': [
            'Scale assumed flexible-chain mesh pore diameter as xi = 140 * (2.0 / w)^0.75 nm for w in [1, 10]%.',
            'Evaluate 4-parameter Carreau viscosity (a = 2, n = 0.30). Verify d(eta)/d(gamma_dot) < 0 and d(tau)/d(gamma_dot) > 0.',
            'Distinguish Ogston static void fraction K = exp(-pi*(r_p/xi)^2) from Ogston-Johnson diffusivity D/D_0 ~ exp(-sqrt(pi)*r_p/xi).',
            'Qualify plug thresholds (w >= 7.0%) with d_p >= xi. Treat outputs as an educational model, not medical advice.',
        ],
    },
    'sliders': [
        {
            'label': 'Mucin Solids Fraction (w)',
            'max': 10.0,
            'min': 1.0,
            'step': 0.5,
            'unit': '%',
            'value': 2.0,
        },
        {
            'label': 'Nanoparticle Diameter (d_p)',
            'max': 150.0,
            'min': 20.0,
            'step': 5.0,
            'unit': 'nm',
            'value': 65.0,
        },
    ],
    'slug': 'p03',
    'spec_plate': {
        'body': (
            'Illustrative bench sketch, not a tested product or medical device: an aerosol '
            'particle-tracking rheometer with a HEPA-filtered air loop used to frame the de Gennes '
            'and generalized Stokes–Einstein scalings in this folio.'
        ),
        'division': 'CSI MASTERFORMAT 11 53 43 / 23 41 33',
        'meta': 'Lai et al. PNAS 2007 · Mason & Weitz PRL 1995 · Illustrative lab sketch',
        'title': 'Aerosolized Particle Rheometer & HEPA Clean-Air Loop (Illustrative Sketch)',
    },
    'status_badge': 'REDATED REV 1.2',
    'steps': [
        (
            'Stage 1 (Healthy 2% Reference Mesh): Assumed ξ_0 = 140.0 nm at w = 2.0% keeps a 65 nm '
            'bead mobile. Model α = 0.814 and Ogston void K = 0.844.'
        ),
        (
            'Stage 2 (Carreau Shear-Thinning): Under the 4-parameter Carreau law (a = 2, n = 0.30), '
            '10 s⁻¹ shear cuts viscosity ~38% at 2% solids (0.055 → 0.034 Pa·s). At 8% solids, '
            '10 s⁻¹ drops it ~8.5× (8.98 → 1.06 Pa·s) and 100 s⁻¹ drops it ~42×.'
        ),
        (
            'Stage 3 (Dehydration & Mesh Shrinkage): Raising solids to 8.0% shrinks model ξ to '
            '49.5 nm via w^(−0.75). That crosses below d_p = 65 nm inside the w ≥ 7% plug zone.'
        ),
        (
            'Stage 4 (Steric Caging Cutoff): Once d_p ≥ ξ, the piecewise closure drops α to 0.152 '
            'for 65 nm beads at 8% solids. A 20 nm bead stays mobile (α = 0.809 at 10% solids).'
        ),
    ],
    'subtitle': (
        'Carreau shear-thinning, de Gennes flexible-chain mesh scaling, Ogston void exclusion, and '
        'anomalous subdiffusion of nanoparticles in entangled airway mucin hydrogels.'
    ),
    'title': 'Soft Matter Rheology and Anomalous Subdiffusion in Entangled Mucin Hydrogels',
    'volume': 2,
    'volume_code': 'VOL. 02',
    'word_count': '2,560 WORDS',
}

LONGFORM_DATA = {
    'reading_time': '10 MIN READ',
    'word_count': '2,560 WORDS',
    'scite': _SCITE,
    'act1_title': "Act I — Pierre-Gilles de Gennes's Scaling Laws, Carreau Shear-Thinning, and Mucin Subdiffusion",
    'act1_dropcap': (
        'In the autumn of 1979, at the Collège de France in Paris, physicist Pierre-Gilles de Gennes '
        'finished Scaling Concepts in Polymer Physics. Rather than tracking every chemical bond, he '
        'stepped back to study coarse geometry. Long polymer chains crowded into a solvent weave a '
        'springy three-dimensional net whose pore spacing obeys a simple power law. That same '
        'scaling picture applies to both industrial plastics and biological gels. Seven years '
        'earlier, in 1972, Pierre Carreau had written a four-parameter flow equation showing how '
        'entangled polymer liquids resist gentle nudges yet thin out under brisk shear. Kenji Yasuda '
        'later generalized the knee between those two regimes. When microscopic beads try to drift '
        'through a crowded mucin web, however, ordinary diffusion stalls. The beads bounce inside '
        'tiny pockets instead of spreading smoothly across the gel.'
    ),
    'act1_plain_bridge': (
        'To understand how medicine moves through the lungs, picture the protective mucus blanket as '
        'a dense tangled fishing net. In a healthy airway, that net holds mostly water. The gaps '
        'between mucin strands stay wide enough for tiny, non-sticky carriers to slip past in minutes. '
        'When an airway dries out and swells with inflammation, far more protein strands crowd into '
        'the same volume. The open gaps shrink tightly, turning a loose mesh into a cramped felt. '
        'Larger particles then jam inside a single pocket and stop making headway. Even a small '
        'particle stalls if its outer shell grabs onto sticky patches along the strands. Gentle '
        'stirring or a strong cough can briefly thin the gel by aligning tangled fibers. Measuring '
        'those pore sizes and surface forces helps scientists study why some coatings glide through '
        'mucus while others stop cold.'
    ),
    'act1_body': (
        'When nanoparticles enter an entangled mucin hydrogel whose mesh spacing approaches their '
        'diameter, ordinary Brownian motion breaks down. Mean squared displacement no longer grows '
        'linearly with time. Instead, trajectories turn subdiffusive as steric caging and temporary '
        'adhesion trap particles in local pockets. This folio adopts de Gennes\'s 1979 flexible-chain '
        'good-solvent scaling—a negative three-quarter power law in solids fraction—as an illustrative '
        'teaching law. By contrast, stiffer semiflexible filament networks analyzed by MacKintosh, '
        'Käs, and Janmey (1995, DOI 10.1103/PhysRevLett.75.4425) follow a gentler inverse square-root '
        'concentration scaling. Real airway mucus combines flexible glycosylated regions, disulfide '
        'cross-links, and variable hydration, so the three-quarter scaling here is a stated model '
        'assumption.'
    ),
    'act1_stakes': (
        'For a century, formulation science leaned on the classical Stokes–Einstein equation. That '
        'relation predicts diffusion speed from a single bulk liquid viscosity measured in a cup '
        'viscometer. It works well in water or glycerol. Mucus is different because it behaves as a '
        'viscoelastic mesh with distinct fluid pores and solid-like strands. A bulk viscometer '
        'averages both together and hides the microscopic corridors between fibers. In human mucus, '
        'multiple-particle tracking showed that sticky particles can slow down by several orders of '
        'magnitude even when pores are wider than the bead. Pure steric exclusion becomes severe only '
        'once particle diameter approaches or exceeds the local mesh opening.'
    ),
    'pullquote': (
        '"Raising model mucin solids from 2% to 8% shrinks the assumed mesh from 140.0 nm to '
        '49.5 nm (ξ ~ w^−0.75) and lifts zero-shear viscosity from 0.055 to 8.98 Pa·s."'
    ),
    'chronology': [
        (
            '1972',
            'Pierre Carreau publishes the 4-parameter shear-thinning constitutive law; Kenji '
            'Yasuda later generalizes the transition exponent (1979 thesis; Yasuda, Armstrong & '
            'Cohen 1981).',
        ),
        (
            '1979',
            'Pierre-Gilles de Gennes publishes Scaling Concepts in Polymer Physics, deriving '
            'flexible good-solvent correlation scaling with a three-quarter power law.',
        ),
        (
            '1995',
            'Thomas Mason & David Weitz introduce generalized Stokes–Einstein optical microrheology '
            'for viscoelastic fluids (DOI 10.1103/PhysRevLett.74.1250).',
        ),
        (
            '2009',
            'Lai, Wang & Hanes review mucus-penetrating nanoparticles and dense PEG coatings that '
            'reduce mucin adhesion (DOI 10.1016/j.addr.2008.11.002).',
        ),
    ],
    'act2_title': 'Act II — How It Actually Works: Mesh Scaling, Ogston Exclusion & Carreau Thinning',
    'act2_analogy': (
        'Picture crossing a busy airport terminal on foot. Carrying a compact, smooth backpack, you '
        'weave cleanly between travelers. Hauling a wide sofa stops you the moment the crowd tightens '
        'below the sofa\'s width. Wearing a coat covered in sticky Velcro stalls you even in a '
        'half-empty concourse because every sleeve grabs you. The analogy stops at passive crowding: '
        'travelers do not shear-thin like Carreau polymers, form disulfide cross-links, or ride '
        'active ciliary waves.'
    ),
    'act2_plain_primer': (
        'Two sliders drive Plate P.03-A. The first knob sets the Mucin Solids Fraction, which '
        'controls how tightly the polymer net packs together across the gel. At two percent solids, '
        'the model pore measures 140 nanometers; by eight percent, it shrinks to 49.5 nanometers. '
        'The second knob sets Nanoparticle Diameter. Keep the bead smaller than the pore and it '
        'stays mobile. Once bead diameter meets or passes the pore opening, steric caging triggers '
        'and the subdiffusion exponent drops sharply.'
    ),
    'distill_diagram': {
        'analogy_title': 'Crowded Terminal & Smooth vs. Sticky Luggage',
        'analogy_sub': 'Small non-sticky carriers slip past; oversized or adhesive ones stall',
        'force_a_title': 'Mucin Solids Fraction (w)',
        'force_a_sub': 'Shrinks correlation mesh pore as w^(−0.75)',
        'force_b_title': 'Nanoparticle Diameter (d_p)',
        'force_b_sub': 'Sets steric clearance ratio d_p / ξ and void fraction K',
        'threshold_title': 'Steric Clearance Cutoff (d_p < ξ_mesh)',
        'threshold_pass': 'Mobile transport (d_p < ξ): α stays above 0.60 in the teaching model',
        'threshold_fail': 'Steric caging (d_p ≥ ξ): piecewise closure drops to α ≤ 0.20',
    },
    'act2_intuition': (
        'A spherical bead of diameter d_p = 2 r_p inside a mucin gel faces two hurdles: mesh '
        'steric exclusion and surface adhesion. Dense neutral coatings such as polyethylene glycol '
        '(PEG) or polysarcosine lipids (DOI 10.1016/j.bioactmat.2024.03.017) reduce adhesive '
        'binding in published preclinical work, leaving geometry as the main filter. For infinite '
        'random thin fibers of density L_v = 1/ξ², Ogston\'s 1958 theory gives the static void '
        'fraction K(r_p, ξ) = exp(−π [r_p / ξ]²). Hydrodynamic diffusivity scales more gently '
        'under Ogston–Johnson obstruction as D / D_0 ~ exp(−√π r_p / ξ). In our assumed model '
        '(ξ_0 = 140 nm at 2%), raising solids 2.5-fold to 5% shrinks ξ to 70.4 nm (0.503×). That '
        'lowers K for a 65 nm bead modestly from 0.844 to 0.512. At 8% solids (ξ = 49.5 nm), K is '
        '0.258 for 65 nm beads. By contrast, a 150 nm bead drops to K = 7.4 × 10⁻⁴, more than '
        'three orders of magnitude below unity.'
    ),
    'act2_deepening': (
        'To model shear-thinning without extra free parameters, the companion script uses the '
        '4-parameter Carreau (1972) law, the a = 2 case of Carreau–Yasuda with n = 0.30. '
        'Illustrative zero-shear viscosity η_0(w) = 0.01 exp(0.85 w) Pa·s and relaxation time '
        'λ(w) = 0.05 w^1.8 s rise with solids. The high-shear solvent floor stays at η_∞ = '
        '0.001 Pa·s. At high shear rates (λ γ̇ ≫ 1), the excess viscosity log-log slope approaches '
        'n − 1 = −0.70, while shear stress τ = γ̇ η(γ̇) increases strictly (dτ/dγ̇ > 0). At 2% '
        'solids, ciliary-scale shear (10 s⁻¹) lowers model viscosity by ~38% (0.055 → 0.034 Pa·s). '
        'At 8% solids, 10 s⁻¹ drops viscosity ~8.5× (8.98 → 1.06 Pa·s), and cough-scale shear '
        '(100 s⁻¹) drops it ~42× (to 0.213 Pa·s). Because frequency without strain amplitude '
        '(γ̇ = ω γ_0) does not set shear rate, these steady-shear numbers are order-of-magnitude '
        'guides.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (de Gennes Mesh Scaling): Slide w from 2.0% (ξ = 140.0 nm, α = 0.814, '
            'K = 0.844) to 8.0% (ξ = 49.5 nm, α = 0.152, K = 0.258) at d_p = 65 nm to see steric '
            'caging trigger once d_p ≥ ξ.'
        ),
        (
            'Experiment 2 (Carreau Shear-Thinning): Compare the η_0 and η(10 s⁻¹) readout at 2.0% '
            'solids (0.055 → 0.034 Pa·s) against 8.0% solids (8.98 → 1.06 Pa·s); high-shear log-log '
            'slope approaches n − 1 = −0.70.'
        ),
        (
            'Experiment 3 (Particle Size Independence of Plug Alert): Set w = 10.0% (ξ = 41.9 nm) '
            'and drag d_p down to 20 nm. Even inside high-solids mucus, d_p < ξ keeps model α = '
            '0.809, whereas d_p = 150 nm collapses K to 7.4 × 10⁻⁴.'
        ),
    ],
    'act4_title': 'Act IV — Human + AI Co-Design & Laboratory Specification Context',
    'act4_human_ai': (
        'Multiple-particle tracking microscopy paired with trajectory classifiers estimates local '
        'pore-size distributions from microliter mucus samples. Differentiable Brownian and polymer '
        'simulations in jax-md/jax-md (https://github.com/jax-md/jax-md, '
        'DOI 10.1088/1742-5468/ac3ae9) and symbolic scaling search in MilesCranmer/PySR '
        '(DOI 10.48550/arXiv.2305.01582) help researchers test candidate scaling laws offline, with '
        'folio references checked against the Scite citation index (DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening': (
        'Modern mucosal transport studies pair high-speed fluorescence video microscopy with '
        'automated tracking of hundreds of individual probe beads. Rather than reporting one bulk '
        'viscosity, researchers map full distributions of ensemble and time-averaged subdiffusion '
        'exponents. Coarse-grained simulations explore how polymer brush density and chain length '
        'alter mucin contacts before wet-lab synthesis. Open questions include how shear-thinning '
        'interacts with heterogeneous DNA-rich sputum domains and how to validate coarse continuum '
        'closures against primary human airway samples without over-extrapolating toy parameters.'
    ),
    'cf_bridge': (
        'Independent open-source research, not medical advice. In cystic fibrosis clinical trials, '
        'the SIMPLIFY master trial (NCT04378153) and its dornase alfa discontinuation sub-study '
        '(NCT06350474) studied mucoactive therapy withdrawal in people aged 12 and older taking '
        'stable elexacaftor/tezacaftor/ivacaftor—a separate population from people with '
        'modulator-ineligible genotypes. ClinicalTrials.gov does not evaluate safety or efficacy; '
        'listing on the registry does not denote government endorsement. This soft-matter model '
        'illustrates how solids fraction and particle size interact in an idealized gel and does not '
        'predict clinical outcomes or guide treatment.'
    ),
    'sources': [
        'de Gennes, P.-G. (1979). Scaling Concepts in Polymer Physics. Cornell University Press.',
        'Carreau, P. J. (1972). Rheological equations from molecular network theories. Transactions of the Society of Rheology, 16(1), 99–127.',
        'Lai, S. K., Wang, Y.-Y., & Hanes, J. (2009). Mucus-penetrating nanoparticles for drug and gene delivery to mucosal tissues. Adv. Drug Deliv. Rev., 61(2), 158–171. DOI: 10.1016/j.addr.2008.11.002.',
        'Mason, T. G., & Weitz, D. A. (1995). Optical Measurements of Frequency-Dependent Linear Viscoelastic Moduli of Complex Fluids. Physical Review Letters, 74(7), 1250–1253. DOI: 10.1103/PhysRevLett.74.1250.',
        'Schoenholz, S. S., & Cubuk, E. D. (2021). JAX, M.D.: A framework for differentiable physics (jax-md/jax-md, https://github.com/jax-md/jax-md). Journal of Statistical Mechanics: Theory and Experiment, 2021(12), 124016. DOI: 10.1088/1742-5468/ac3ae9.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Log-log power-law '
        'mean squared displacement slopes for Fickian water, active P.03 model state, and 8 percent '
        'caged reference">\n'
        '            <line x1="60" y1="180" x2="620" y2="180" stroke="currentColor" stroke-opacity="0.4"/>\n'
        '            <line x1="60" y1="30" x2="60" y2="180" stroke="currentColor" stroke-opacity="0.4"/>\n'
        '            <line x1="60" y1="180" x2="580" y2="35.0" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.5" stroke-dasharray="4,4"/>\n'
        '            <line id="tp-p03-active-line" x1="60" y1="180" x2="580" y2="61.9" stroke="var(--tp-verdigris)" stroke-width="3"/>\n'
        '            <line x1="60" y1="180" x2="580" y2="157.9" stroke="var(--tp-minium)" stroke-width="2.2" stroke-dasharray="5,4"/>\n'
        '            <text id="tp-p03-banner-text" x="668" y="22" text-anchor="end" font-size="11" font-weight="600" fill="var(--tp-verdigris)">Model · w = 2.0% · ξ = 140.0 nm · d_p = 65 nm · α = 0.814</text>\n'
        '            <text id="tp-p03-sub-text" x="668" y="38" text-anchor="end" font-size="10" fill="currentColor">Ogston void K = 0.844 · η_0 = 0.055 Pa·s · η(10 s⁻¹) = 0.034 Pa·s</text>\n'
        '            <text x="586" y="39" font-size="9.5" fill="currentColor">α = 1.00 (water)</text>\n'
        '            <text x="586" y="161" font-size="9.5" fill="var(--tp-minium)">8%, 65 nm (α = 0.152)</text>\n'
        '            <text x="165" y="204" font-size="10.5" fill="currentColor">Log-Log Power-Law MSD ⟨Δr²(t)⟩ = 6 D_α t^α (D_α in m²·s^(−α))</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining what PEGylated lipid nanoparticles diffusing through a '
        'cross-linked mucin polymer meshwork would look like (artistic impression, not a measured '
        'structure)'
    ),
    'caption': (
        'Conceptual Vision Plate P.03-V (Imagining What It Would Look Like) · Artistic '
        'soft-matter visualization imagining spherical lipid nanoparticles navigating pores '
        'within a 3D viscoelastic mucin glycoprotein mesh.'
    ),
}

DISPATCH = {
    'kicker': 'FRONTIER SOFT MATTER DISPATCH · DE GENNES SCALING & MUCIN SUBDIFFUSION',
    'headline': 'Single-Particle Tracking Connects Polymer Mesh Scaling and Surface Shielding in Human Mucus',
    'body': (
        'Pairing de Gennes polymer correlation scaling with Mason–Weitz generalized Stokes–Einstein '
        'microrheology (Phys. Rev. Lett. DOI 10.1103/PhysRevLett.74.1250), multiple-particle '
        'tracking (Lai et al. PNAS 2007, DOI 10.1073/pnas.0608611104) showed that densely PEGylated '
        'polymeric nanoparticles diffused rapidly through fresh undiluted human cervicovaginal mucus.'
    ),
}

META_3D = (
    'Carreau Entangled Mucin Mesh & Shear Furrow',
    'X/Z: Mucin Biopolymer Network Plane · Y: Viscoelastic Energy & Shear-Thinning Trough',
)

ES_TRANSLATION = {
    'title_es': 'Reología de Materia Blanda y Subdifusión Anómala en Hidrogeles Entrelazados de Mucina',
    'subtitle_es': (
        'Adelgazamiento por corte de Carreau, escalamiento de malla de de Gennes, exclusión de '
        'Ogston y subdifusión anómala de nanopartículas en hidrogeles de moco bronquial.'
    ),
    'why_es': (
        'Cruzar una terminal llena de gente es ágil con una mochila compacta y lisa, pero imposible '
        'si cargas un sofá ancho o vistes una chamarra pegajosa que se atora en cada paso.'
    ),
    'plain_es': (
        'Para entender cómo viajan los medicamentos por los pulmones, imagina que el moco protector '
        'es como una red de pescar enredada. En una vía respiratoria sana, esa red contiene sobre '
        'todo agua. Los espacios entre las hebras de mucina permiten que cápsulas diminutas y no '
        'adhesivas avancen en pocos minutos. Cuando la vía se deshidrata y se inflama, muchas más '
        'hebras se apilan en el mismo volumen. Los huecos se cierran y convierten la malla abierta '
        'en un fieltro tupido. Las partículas grandes se atascan dentro de un solo bolsillo. Incluso '
        'una partícula pequeña se frena si su cubierta se pega a los hilos. Estudiar el tamaño de '
        'esos poros y la adhesión superficial ayuda a entender por qué ciertos recubrimientos '
        'avanzan y otros se detienen.'
    ),
    'deep_es': (
        'Este modelo educativo combina tres relaciones de materia blanda: el escalamiento de '
        'cadenas flexibles de de Gennes ξ(w) = 140·(2/w)^0.75 nm, la ley de Carreau de cuatro '
        'parámetros (a = 2, n = 0.30) y la fracción estática de vacío de Ogston K = '
        'exp(−π [r_p/ξ]²). Al subir los sólidos de mucina de 2% a 8%, el poro del modelo cae de '
        '140.0 nm a 49.5 nm. Para una partícula de 65 nm, el cierre por tramos pasa de α = 0.814 a '
        'α = 0.152 una vez que d_p ≥ ξ; una partícula de 20 nm permanece móvil (α = 0.809 incluso '
        'al 10% de sólidos). Al mismo tiempo, un cizallamiento de 10 s⁻¹ reduce la viscosidad del '
        'modelo en 38% al 2% de sólidos y ~8.5× al 8% de sólidos.'
    ),
    'bridge_es': (
        'Investigación independiente, no asesoría médica. En ensayos clínicos de fibrosis quística, '
        'el estudio maestro SIMPLIFY (NCT04378153) y su subestudio de suspensión de dornasa alfa '
        '(NCT06350474) evaluaron personas de 12 años o más bajo tratamiento estable con '
        'elexacaftor/tezacaftor/ivacaftor, una población distinta de quienes tienen genotipos no '
        'elegibles para moduladores. ClinicalTrials.gov no evalúa seguridad ni eficacia; aparecer '
        'en el registro no implica respaldo gubernamental. Este modelo físico ilustra la relación '
        'entre sólidos y tamaño de partícula en un gel idealizado y no predice desenlaces clínicos.'
    ),
    'act1_dropcap_es': (
        'En el otoño de 1979, en el Collège de France de París, el físico Pierre-Gilles de Gennes '
        'terminó Scaling Concepts in Polymer Physics. En lugar de rastrear cada enlace químico, dio '
        'un paso atrás para mirar la geometría gruesa. Las cadenas largas apretadas en un solvente '
        'tejen una red tridimensional flexible cuyos poros siguen una ley de potencia sencilla. Esa '
        'misma imagen de escala aplica tanto a plásticos industriales como a geles biológicos. Siete '
        'años antes, en 1972, Pierre Carreau publicó una ecuación de flujo de cuatro parámetros que '
        'describe cómo los líquidos poliméricos resisten empujes suaves pero se adelgazan bajo '
        'cizallamiento intenso. Kenji Yasuda generalizó después la curva de transición entre ambos '
        'regímenes. Sin embargo, cuando esferas microscópicas intentan cruzar una red de mucina '
        'densa, la difusión ordinaria se frena y las partículas rebotan dentro de pequeños bolsillos.'
    ),
    'act1_body_es': (
        'Cuando una nanopartícula entra en un hidrogel de mucina entrelazada cuyo espaciado de malla '
        'se acerca a su diámetro, el movimiento browniano ordinario falla. El desplazamiento '
        'cuadrático medio deja de crecer linealmente con el tiempo y pasa a subdifusión por '
        'atrapamiento estérico y adhesión transitoria. Este folio adopta el escalamiento de cadenas '
        'flexibles en buen solvente de de Gennes (1979), ξ ~ w^(−3/4), como ley educativa '
        'ilustrativa. En contraste, las redes de filamentos semiflexibles analizadas por MacKintosh, '
        'Käs y Janmey (1995, DOI 10.1103/PhysRevLett.75.4425) siguen un escalamiento geométrico más '
        'suave, ξ ~ c^(−1/2). El moco real combina regiones flexibles, enlaces disulfuro e '
        'hidratación variable, por lo que el exponente −3/4 aquí es una suposición declarada del '
        'modelo.'
    ),
    'act1_stakes_es': (
        'Durante un siglo, las formulaciones dependieron de la relación clásica de Stokes–Einstein, '
        'que predice la difusión a partir de una sola viscosidad macroscópica. Ese enfoque funciona '
        'muy bien en agua o glicerol. El moco es distinto porque actúa como una malla viscoelástica '
        'con poros líquidos y fibras elásticas. Un viscómetro de copa promedia ambos y oculta los '
        'pasillos microscópicos entre cadenas. El seguimiento de partículas en moco humano mostró '
        'que las partículas pegajosas pueden frenarse varios órdenes de magnitud incluso cuando los '
        'poros son más anchos que la esfera; la exclusión puramente estérica domina cuando el '
        'diámetro se acerca o supera la abertura local de la malla.'
    ),
    'pullquote_es': (
        '"Elevar los sólidos de mucina del modelo de 2% a 8% reduce la malla asumida de 140.0 nm a '
        '49.5 nm (ξ ~ w^−0.75) y sube la viscosidad a corte cero de 0.055 a 8.98 Pa·s."'
    ),
    'act2_analogy_es': (
        'Piensa en cruzar una terminal de aeropuerto llena de pasajeros. Con una mochila compacta y '
        'lisa esquivas a la gente sin chocar. Si arrastras un sofá ancho, quedas atorado en cuanto '
        'los pasillos se estrechan por debajo de su anchura. Si vistes una chamarra cubierta de '
        'Velcro, te detienes incluso en una sala medio vacía porque cada manga se pega. La analogía '
        'termina en el apiñamiento pasivo: los viajeros no se adelgazan por corte como un polímero '
        'de Carreau, no forman enlaces disulfuro ni viajan sobre ondas ciliares activas.'
    ),
    'act2_plain_primer_es': (
        'El tablero interactivo de la Lámina P.03-A responde a dos controles. El primero fija la '
        'Fracción de Sólidos de Mucina y regula qué tan apretada está la red polimérica. Al dos '
        'por ciento de sólidos el poro del modelo mide 140 nanómetros; al ocho por ciento baja a '
        '49.5 nanómetros. El segundo control fija el Diámetro de la Nanopartícula. Mientras el '
        'diámetro sea menor que el poro, el modelo mantiene móvil a la partícula; en cuanto lo '
        'iguala o supera, se activa el atrapamiento estérico y el exponente de subdifusión cae '
        'bruscamente.'
    ),
    'act2_intuition_es': (
        'Una nanopartícula esférica de diámetro d_p = 2 r_p dentro de un gel de mucina enfrenta dos '
        'barreras distintas: exclusión estérica por la malla y adhesión no específica a dominios '
        'hidrofóbicos o cargados. Recubrimientos neutros densos de polietilenglicol (PEG) o lípidos '
        'de polisarcosina (DOI 10.1016/j.bioactmat.2024.03.017) reducen la adhesión en estudios '
        'preclínicos publicados, dejando a la geometría como filtro principal. Para fibras delgadas '
        'aleatorias con densidad L_v = 1/ξ², la teoría de Ogston (1958) da la fracción estática de '
        'volumen libre K(r_p, ξ) = exp(−π [r_p / ξ]²), distinta de la difusividad hidrodinámica de '
        'Ogston–Johnson D / D_0 ~ exp(−√π r_p / ξ). En nuestro modelo (ξ_0 = 140 nm al 2%), subir '
        'los sólidos 2.5 veces a 5% reduce ξ a 70.4 nm (0.503×) y baja K de 0.844 a 0.512 para '
        'partículas de 65 nm. Al 8% de sólidos (ξ = 49.5 nm), K vale 0.258 para 65 nm, mientras '
        'que una partícula de 150 nm cae a K = 7.4 × 10⁻⁴ (más de tres órdenes de magnitud).'
    ),
    'act2_deepening_es': (
        'Para modelar el adelgazamiento por corte sin parámetros libres extra, el script compañero '
        'evalúa la ley de Carreau de cuatro parámetros (1972), el caso a = 2 de Carreau–Yasuda con '
        'n = 0.30. La viscosidad ilustrativa a corte cero η_0(w) = 0.01 exp(0.85 w) Pa·s y el '
        'tiempo de relajación λ(w) = 0.05 w^1.8 s crecen rápido con los sólidos, con piso de '
        'solvente η_∞ = 0.001 Pa·s. A tasas altas (λ γ̇ ≫ 1), la pendiente log-log del exceso de '
        'viscosidad tiende a n − 1 = −0.70 y el esfuerzo de corte τ = γ̇ η(γ̇) crece de forma '
        'estricta (dτ/dγ̇ > 0). Al 2% de sólidos, un corte de 10 s⁻¹ reduce la viscosidad en ~38% '
        '(0.055 → 0.034 Pa·s); al 8% la reduce ~8.5× (8.98 → 1.06 Pa·s), y un corte de tos de '
        '100 s⁻¹ la reduce ~42× (a 0.213 Pa·s). Como una frecuencia oscilatoria no define una tasa '
        'de corte sin amplitud de deformación (γ̇ = ω γ_0), estas cifras ilustran órdenes de '
        'magnitud.'
    ),
    'act4_human_ai_es': (
        'La microscopía de seguimiento de partículas múltiples junto con clasificadores de '
        'trayectorias estima distribuciones locales de tamaño de poro en microlitros de moco. '
        'Simulaciones brownianas diferenciables en jax-md/jax-md (https://github.com/jax-md/jax-md, '
        'DOI 10.1088/1742-5468/ac3ae9) y búsqueda simbólica en MilesCranmer/PySR '
        '(DOI 10.48550/arXiv.2305.01582) permiten probar leyes de escala fuera de línea, con las '
        'referencias verificadas en el índice Scite (DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening_es': (
        'Los estudios modernos de transporte mucoso combinan videomicroscopía de fluorescencia de '
        'alta velocidad con rastreo automatizado de cientos de esferas trazadoras. En lugar de '
        'reportar una sola viscosidad macroscópica, mapean distribuciones completas de exponentes de '
        'subdifusión. Las simulaciones de grano grueso exploran cómo la densidad del cepillo '
        'polimérico altera el contacto con la mucina antes de la síntesis en laboratorio. Siguen '
        'abiertas preguntas sobre cómo interactúa el adelgazamiento por corte con dominios ricos en '
        'ADN y cómo validar cierres simples frente a muestras primarias sin sobreinterpretar '
        'parámetros ilustrativos.'
    ),
    'disc_body_es': (
        'Combinando el escalamiento de correlación polimérica de de Gennes y la microrreología de '
        'Stokes–Einstein generalizada de Mason–Weitz (Phys. Rev. Lett. DOI '
        '10.1103/PhysRevLett.74.1250), el seguimiento de partículas múltiples (Lai et al. PNAS '
        '2007, DOI 10.1073/pnas.0608611104) mostró que nanopartículas poliméricas con recubrimiento '
        'denso de PEG se difundieron rápido en moco cervicovaginal humano fresco sin diluir.'
    ),
    'steps_es': [
        (
            'Etapa 1 (Malla de referencia al 2%): Con ξ_0 = 140.0 nm asumido a w = 2.0%, una '
            'partícula neutra de 65 nm cumple d_p < ξ (modelo α = 0.814, vacío estático de Ogston '
            'K = 0.844).'
        ),
        (
            'Etapa 2 (Adelgazamiento por corte de Carreau): Bajo la ley de Carreau de 4 parámetros '
            '(a = 2, n = 0.30), un corte de 10 s⁻¹ baja la viscosidad ~38% al 2% de sólidos '
            '(0.055 → 0.034 Pa·s) y ~8.5× al 8% (8.98 → 1.06 Pa·s), llegando a ~42× a 100 s⁻¹.'
        ),
        (
            'Etapa 3 (Deshidratación y cierre de malla): Subir los sólidos a 8.0% reduce el poro del '
            'modelo a ξ = 49.5 nm vía w^(−0.75), por debajo de d_p = 65 nm (alerta de tapón w ≥ 7%).'
        ),
        (
            'Etapa 4 (Corte por atrapamiento estérico): Cuando d_p ≥ ξ, el cierre por tramos cae a '
            'α < 0.20 (α = 0.152 para 65 nm al 8%), mientras una partícula de 20 nm sigue móvil '
            '(α = 0.809 incluso al 10%).'
        ),
    ],
    'rules_es': [
        'Escalar el poro de malla asumido de cadenas flexibles como xi = 140 * (2.0 / w)^0.75 nm para w en [1, 10]%.',
        'Evaluar la viscosidad de Carreau (a = 2, n = 0.30) y comprobar d(eta)/d(gamma_dot) < 0 y d(tau)/d(gamma_dot) > 0.',
        'Distinguir la fracción de vacío estático de Ogston K = exp(-pi*(r_p/xi)^2) de la difusividad hidrodinámica D/D_0 ~ exp(-sqrt(pi)*r_p/xi).',
        'Calificar la alerta de tapón (w >= 7.0%) con d_p >= xi; usar este modelo como material educativo, no asesoría médica ni guía clínica.',
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Escalamiento de malla de de Gennes): Desliza w de 2.0% (ξ = 140.0 nm, '
            'α = 0.814, K = 0.844) a 8.0% (ξ = 49.5 nm, α = 0.152, K = 0.258) con d_p = 65 nm para '
            'ver activarse el atrapamiento estérico cuando d_p ≥ ξ.'
        ),
        (
            'Experimento 2 (Adelgazamiento por corte de Carreau): Compara η_0 y η(10 s⁻¹) al 2.0% '
            '(0.055 → 0.034 Pa·s) frente al 8.0% (8.98 → 1.06 Pa·s); la pendiente log-log a alto '
            'corte tiende a n − 1 = −0.70.'
        ),
        (
            'Experimento 3 (Independencia por tamaño de partícula): Fija w = 10.0% (ξ = 41.9 nm) y '
            'baja d_p a 20 nm. Incluso en moco denso, d_p < ξ mantiene α = 0.809, mientras d_p = '
            '150 nm colapsa K a 7.4 × 10⁻⁴.'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Terminal abarrotada y equipaje liso frente a pegajoso',
        'analogy_sub': 'Portadores pequeños y lisos pasan; los grandes o adhesivos se detienen',
        'force_a_title': 'Fracción de sólidos de mucina (w)',
        'force_a_sub': 'Reduce el poro de correlación como w^(−0.75)',
        'force_b_title': 'Diámetro de la nanopartícula (d_p)',
        'force_b_sub': 'Define la razón estérica d_p / ξ y el vacío K',
        'threshold_title': 'Umbral de paso estérico (d_p < ξ_mesh)',
        'threshold_pass': 'Transporte móvil (d_p < ξ): α permanece por encima de 0.60 en el modelo',
        'threshold_fail': 'Atrapamiento estérico (d_p ≥ ξ): el cierre por tramos cae a α ≤ 0.20',
    },
    'sidenote_1_es': {
        'body': (
            'En este modelo reducido (ξ_0 = 140 nm a w_0 = 2%), una partícula neutra de 65 nm pasa '
            'de móvil (α = 0.814) a atrapada (α = 0.152) al llegar al 8% de sólidos (ξ = 49.5 nm). '
            'El moco real presenta distribuciones amplias de poros, por lo que estas cifras ilustran '
            'el escalamiento y no constituyen una regla clínica.'
        ),
        'kicker': 'NOTA LATERAL P.03-A · UMBRALES DEL MODELO FRENTE AL MOCO REAL',
    },
    'sidenote_2_es': {
        'body': (
            'En la microrreología pasiva de Mason y Weitz (DOI 10.1103/PhysRevLett.74.1250), las '
            'trayectorias térmicas dan ⟨Δr²(t)⟩ = 6 D_α t^α, donde D_α tiene unidades anómalas '
            'm²·s^(−α). Este folio usa un cierre educativo por tramos para α(d_p/ξ) con un salto de '
            '0.60 a 0.20 en d_p = ξ, no un ajuste empírico suave.'
        ),
        'kicker': 'NOTA LATERAL P.03-B · MICRORREOLOGÍA PASIVA Y ALCANCE DEL CIERRE (DOI 10.1103/PhysRevLett.74.1250)',
    },
}
