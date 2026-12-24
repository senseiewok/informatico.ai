#!/usr/bin/env python3
"""Folio P.05 (PHYSICS): Quantum WKB Barrier Penetration, Bell Parabolic Tunneling Corrections, and Hydrogen Isotope Effects."""
from __future__ import annotations

SLUG = 'p05'

PILLAR = 'physics'

_SCITE = {
    'doi': '10.1103/RevModPhys.35.724',
    'fetched_on': '2026-12-24',
    'citing_publications': 742,
    'supporting': 5,
    'mentioning': 466,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index entry for Löwdin 1963 (DOI 10.1103/RevModPhys.35.724), checked '
        '2026-12-24 [observed: Scite ML citation classification]: 742 citing '
        'publications (5 supporting, 466 mentioning, 0 contrasting), 0 retractions.'
    ),
}

FOLIO = {
    'category_code': 'P',
    'colophon': {
        'benchmarks': 'Gamow 1928 · Bell 1959 · DOI 10.1103/RevModPhys.35.724',
        'bridge': '1D Parabolic WKB Tunneling ↔ Enzymatic Isotope Context',
        'identifier': 'P.05 · Quantum & Chemical Physics',
        'kernels': 'T_WKB = exp(−πΔx√(2mΔV)/(2ℏ)) · κ_tun = (u_b/2)/sin(u_b/2)',
    },
    'current_edition': 'REV 1.1',
    'date_published': '2026-11-01',
    'date_redated': '2026-11-02',
    'folio_id': 'P.05',
    'governing_law': 'T_WKB ~ exp(−2/ℏ ∫√(2m(V−E))dx) · κ_tun = (u_b/2)/sin(u_b/2)',
    'governing_law_latex': r"T_{\mathrm{WKB}} \sim \exp\left(-\frac{2}{\hbar}\int \sqrt{2m(V(x)-E)}\,dx\right), \\ \kappa_{\mathrm{tun}} = \frac{u_b / 2}{\sin(u_b / 2)}",
    'kernel_verdict': 'Checked against stdlib parabolic WKB & Bell script',
    'kernel_verdict_es': 'Comprobado con el script stdlib parabólico WKB y Bell',
    'pillar': 'physics',
    'primary_kernel': 'skills/physics/p05/verify_p05_wkb_bell_tunneling.py',
    'reading_time': '18 MIN READ',
    'readouts': [
        {'label': 'WKB Parabolic Transmission T_WKB(H)', 'value': '4.15 × 10⁻⁹ (Δx = 0.95 Å, model)'},
        {'label': 'Bell Tunneling Factor κ_tun(H)', 'value': '2.47 (u_b = 4.23 at 310 K, model)'},
        {'label': 'Bell H/D Tunneling Ratio κ_H / κ_D', 'value': '1.65 (κ_D = 1.50; ZPE excluded, model)'},
        {'label': 'Bell Parabolic Regime', 'value': 'MODERATE TUNNELING CORRECTION (u_b ≥ 4.0 MODEL)'},
    ],
    'revisions': [
        {
            'date': '2026-11-02',
            'edition': 'REV 1.1',
            'opus': 'Grounding update (2026-12-24): CODATA-2022 parabolic WKB & Bell (1959) checks; uncomputed claims withdrawn.',
            'summary': 'REV 1.1 (2026-11-02): Parabolic WKB action, Bell factor kappa_tun, and Marcus reorganization context.',
        },
        {
            'date': '2026-11-01',
            'edition': 'REV 1.0',
            'opus': 'Initial WKB mass scaling and Bell parabolic factor.',
            'summary': 'REV 1.0 (2026-11-01): Initial monograph on WKB barrier penetration.',
        },
    ],
    'scite': _SCITE,
    'sidenote_1': {
        'body': (
            'Under stated assumptions (Bell parabola 0 < u_b < 2π, masses 1.0078 u and '
            '2.0141 u, T = 310 K), Δx = 0.95 Å and ΔV = 8.0 kcal/mol give u_b(H) = 4.23, '
            'κ_tun(H) = 2.47, κ_tun(D) = 1.50, and κ_H / κ_D = 1.65.'
        ),
        'kicker': 'SIDENOTE P.05-A · BELL FACTOR & CROSSOVER',
    },
    'sidenote_2': {
        'body': (
            'C–H stretch zero-point energy loss by itself yields an estimated H/D ratio of '
            'approximately 6.5–7 near 300–310 K; larger ratios suggest tunneling '
            '(Klinman & Kohen 2013, DOI 10.1146/annurev-biochem-051710-133623).'
        ),
        'kicker': 'SIDENOTE P.05-B · ZPE LIMIT VS. TUNNELING',
    },
    'skill': {
        'description': (
            'AI-agnostic physics skill for 1D parabolic WKB penetration, Bell '
            'parabolic tunneling factors, and H/D isotope ratio decomposition.'
        ),
        'filename': 'wkb-quantum-tunneling-catalysis-SKILL.md',
        'name': 'wkb-quantum-tunneling-catalysis',
        'rules': [
            'For 1D parabola V(x)-E = Delta V*(1-(2x/Delta x)^2), compute 2*S_E/hbar = pi*Delta x*sqrt(2*m*Delta V)/(2*hbar) and T_WKB = exp(-2*S_E/hbar) in CODATA-2022 SI units.',
            'Evaluate Bell (1959) kappa_tun = (u_b/2)/sin(u_b/2) with u_b = hbar*omega_b/(k_B*T) and omega_b = 2*sqrt(2*Delta V/m)/Delta x for 0 <= u_b < 2*pi, rejecting u_b >= 2*pi.',
            'Separate T_WKB(H)/T_WKB(D), Bell kappa_H/kappa_D, and full H/D ratios, as C-H zero-point energy loss by itself gives roughly 6.5-7 at 300-310 K.',
        ],
    },
    'sliders': [
        {
            'label': 'Parabolic Barrier Width (Δx)',
            'max': 1.40,
            'min': 0.85,
            'step': 0.01,
            'unit': ' Å',
            'value': 0.95,
        },
        {
            'label': 'Effective Barrier Height (ΔV)',
            'max': 10.0,
            'min': 4.0,
            'step': 0.2,
            'unit': ' kcal/mol',
            'value': 8.0,
        },
    ],
    'slug': 'p05',
    'status_badge': 'REDATED REV 1.1',
    'steps': [
        'Stage 1 (Marcus λ): Solvent fluctuations align donor and acceptor levels (DOI 10.1063/1.1742723).',
        'Stage 2 (Width Δx): Narrowing Δx from 1.10 to 0.95 Å at 8.0 kcal/mol raises T_WKB(H) 21.1× to 4.15 × 10⁻⁹.',
        'Stage 3 (Bell κ_tun): At ν̃_b = 910.9 cm⁻¹ and 310 K, u_b(H) = 4.23 gives κ_tun(H) = 2.47 (DOI 10.1039/TF9595500001).',
        'Stage 4 (Isotope Mass): Deuterium gives u_b(D) = 2.99 and κ_tun(D) = 1.50, so κ_H / κ_D = 1.65.',
    ],
    'subtitle': (
        "How George Gamow's semiclassical barrier integral, Ronald Bell's parabolic "
        "tunneling factor, and Rudolph Marcus's reorganization picture frame hydrogen "
        "and deuterium transfer across narrow energy barriers."
    ),
    'title': 'Quantum WKB Barrier Penetration, Bell Parabolic Tunneling Corrections, and Hydrogen Isotope Effects',
    'volume': 3,
    'volume_code': 'VOL. 03',
    'word_count': '3,900 WORDS',
}

LONGFORM_DATA = {
    'reading_time': '18 MIN READ',
    'word_count': '3,900 WORDS',
    'scite': _SCITE,
    'act1_title': "Act I — Gamow's Alpha Decay, WKB Wave Penetration, and Hydrogen Transfer",
    'act1_dropcap': (
        "At the University of Göttingen in 1928, the young theoretical physicist George Gamow "
        "examined an observation from Ernest Rutherford's nuclear laboratory that classical "
        "mechanics could not explain. Alpha particles escaping from radioactive uranium carried "
        "barely four million electron volts of kinetic energy, yet the repulsive electric hill "
        "around the nucleus towered past twenty-five million. Classically, a particle crossing "
        "that hill seemed as impossible as a wooden ball rolling over a mountain pass unpushed. "
        "Building on Erwin Schrödinger's wave mechanics, Gregor Wentzel, Hendrik Kramers, and "
        "Léon Brillouin gave Gamow a tool. He showed that a matter wave bleeds straight through "
        "a narrow energy barrier. Three decades later, physical chemists asked whether light "
        "hydrogen nuclei might also cross chemical barriers at body temperature rather than "
        "climbing over the top. Today that wave picture guides quantitative tests of proton and "
        "hydride transfer in solution and inside enzymes."
    ),
    'act1_plain_bridge': (
        "Toss a tennis ball at a brick wall and it bounces back. To cross classically, reacting "
        "atoms must gather enough heat to climb over an energy hill before bonds rearrange. A "
        "proton is different. Its light mass lets wave behavior matter across short atomic "
        "distances. Across a thin energy barrier, part of that matter wave leaks through to the "
        "far side without climbing over. Shave off a fraction of an angstrom, and that "
        "transmitted wave tail grows steeply. Swap ordinary hydrogen for heavier deuterium, and "
        "heavier mass damps the wave much faster. Chemists compare those reaction speeds to "
        "estimate when wave leakage adds to ordinary heat-driven crossing. How much this effect "
        "speeds enzymes remains debated, and our simplified model makes no claim about gene "
        "editing or care. Treat these curves as an educational physics toy, not medical advice."
    ),
    'act1_body': (
        "Wentzel–Kramers–Brillouin (WKB) action scales with the square root of mass, so a "
        "proton—with a thermal wavelength of about one angstrom at 310 K—crosses a narrow "
        "barrier faster than heavier nuclei (Gamow 1928, DOI 10.1007/BF01343196). Rudolph "
        "Marcus formulated solvent reorganization in 1956 (DOI 10.1063/1.1742723), and Ronald "
        "Bell derived a parabolic crest multiplier in 1959 (DOI 10.1039/TF9595500001). Per-Olov "
        "Löwdin suggested DNA proton tautomerism (DOI 10.1103/RevModPhys.35.724), while Judith "
        "Klinman and Amnon Kohen reviewed enzyme isotope data consistent with donor–acceptor "
        "compression (DOI 10.1146/annurev-biochem-051710-133623; 9 supporting, 1 contrasting)."
    ),
    'act1_stakes': (
        "Three distinctions prevent overclaiming. First, carbon–hydrogen stretch zero-point "
        "energy loss yields a semiclassical H/D ratio of approximately six to seven near 310 K "
        "without tunneling. Second, ground-level WKB ratios span orders of magnitude, whereas "
        "thermal crossing clusters near the crest. Third, Bell's untruncated formula holds "
        "below two pi, a caveat enforced here."
    ),
    'pullquote': (
        '"In the 1D parabolic model at 8.0 kcal/mol, narrowing width by 0.15 Å—from 1.10 Å to '
        '0.95 Å—raises ground-level protium WKB transmission twenty-one-fold."'
    ),
    'chronology': [
        ('1928', 'George Gamow models nuclear alpha decay via semiclassical barrier penetration (DOI 10.1007/BF01343196).'),
        ('1956', 'Rudolph A. Marcus formulates solvent reorganization free energy for charge transfer (DOI 10.1063/1.1742723).'),
        ('1959', 'Ronald P. Bell derives the parabolic barrier tunneling multiplier κ_tun (DOI 10.1039/TF9595500001).'),
        ('1963–2013', 'Per-Olov Löwdin examines DNA base-pair protons (DOI 10.1103/RevModPhys.35.724); Klinman & Kohen review enzyme isotope effects (DOI 10.1146/annurev-biochem-051710-133623).'),
    ],
    'act2_title': 'Act II — 1D Parabolic WKB Action and Bell Curvature Factor',
    'act2_analogy': (
        "Stand beside a wall between two quiet rooms while a low hum plays next door. Thick "
        "masonry blocks the sound. Replace it with thin drywall and part of the sound wave "
        "passes straight into your room, rising fast as the panel thins. The analogy stops at "
        "quantum probability: drywall carries classical air vibrations, whereas a Schrödinger "
        "wave sets the chance of finding one indivisible proton across a barrier."
    ),
    'act2_plain_primer': (
        "Open the Deep Lab drawer below. Two sliders run the one-dimensional parabolic "
        "calculator at an assumed temperature of 310 Kelvin. Parabolic Barrier Width spans 0.85 "
        "to 1.40 angstroms, and Effective Barrier Height spans 4.0 to 10.0 kilocalories per "
        "mole. Narrowing Parabolic Barrier Width from 1.10 to 0.95 angstroms at about 8.0 "
        "kilocalories per mole lifts ground-level protium transmission twenty-one-fold. Raising "
        "Effective Barrier Height damps base leakage yet sharpens crest curvature, lifting "
        "Bell's thermal multiplier."
    ),
    'distill_diagram': {
        'analogy_title': 'Thin Partition Wave Leakage',
        'analogy_sub': 'Narrowing the barrier boosts transmitted wave amplitude exponentially',
        'force_a_title': 'Parabolic Barrier Width (Δx)',
        'force_a_sub': 'Base turning-point span (0.85–1.40 Å) setting WKB action length',
        'force_b_title': 'Effective Barrier Height (ΔV)',
        'force_b_sub': 'Crest height (4.0–10.0 kcal/mol) setting momentum decay & curvature',
        'threshold_title': 'Bell Curvature Window (0 < u_b < 2π at 310 K)',
        'threshold_pass': 'u_b ≥ 4.0: moderate parabolic tunneling boost (κ_tun ≥ 2.20, model)',
        'threshold_fail': 'Wide / shallow barrier (u_b < 4.0): near-classical thermal crossing',
    },
    'act2_intuition': (
        "Under the stated assumptions, we model V(x) − E = ΔV [1 − (2x / Δx)²] on [−Δx/2, +Δx/2] "
        "with CODATA-2022 constants and free-atom masses m_H = 1.007825 u and m_D = 2.014102 u. "
        "The WKB integral 2 S_E / ℏ = (π Δx / (2ℏ)) √(2m ΔV) gives T_WKB(m) = exp(−2 S_E / ℏ). "
        "At Δx = 0.95 Å and ΔV = 8.0 kcal/mol, 2 S_E / ℏ is 19.30 (H) and 27.28 (D), giving "
        "T_WKB(H) = 4.15 × 10⁻⁹ and T_WKB(D) = 1.41 × 10⁻¹². Across the simulated box, "
        "2 S_E / ℏ > 12.2 matches 1 / (1 + exp(2 S_E / ℏ)) within five parts per million."
    ),
    'act2_deepening': (
        "At assumed T = 310 K, Boltzmann weighting favors the crest, where ω_b = 2 √(2 ΔV / m) / Δx "
        "(ν̃_b = 910.9 cm⁻¹ for H at defaults). Bell (1959, DOI 10.1039/TF9595500001) derived "
        "κ_tun = (u_b / 2) / sin(u_b / 2) for u_b = ℏ ω_b / (k_B T) < 2π. At 0.95 Å and 8.0 "
        "kcal/mol, u_b(H) = 4.23 gives κ_tun(H) = 2.47 and u_b(D) = 2.99 gives κ_tun(D) = 1.50 "
        "(κ_H / κ_D = 1.65; finite-barrier truncation lowers κ_tun by about four percent at "
        "u_b = 5.28). Marcus reorganization λ may align wells beforehand (DOI 10.1063/1.1742723)."
    ),
    'walkthrough': [
        'Experiment 1 (Width Compression): Drag Δx from 1.10 Å to 0.95 Å at ΔV = 8.0 kcal/mol; T_WKB(H) rises 21.1× (1.97 × 10⁻¹⁰ to 4.15 × 10⁻⁹) and κ_tun(H) moves from 1.89 to 2.47.',
        'Experiment 2 (Sharp Crest Corner): Set ΔV = 10.0 kcal/mol at Δx = 0.85 Å (u_b(H) = 5.28 < 2π) to reach κ_tun(H) = 5.51 and κ_H / κ_D = 2.82.',
        'Experiment 3 (Wide Shallow Limit): Set Δx = 1.40 Å and ΔV = 4.0 kcal/mol (u_b(H) = 2.03) to watch κ_tun(H) drop to 1.19 and κ_H / κ_D approach 1.09.',
    ],
    'act4_title': 'Act IV — Open Quantum Software & Cross-Disciplinary Context',
    'act4_human_ai': (
        "Beyond 1D parabolas, physicists simulate multidimensional paths using NetKet 3 "
        "(netket/netket, https://github.com/netket/netket, Vicentini et al. 2022, DOI "
        "10.21468/SciPostPhysCodeb.7), QuTiP, and PySCF. None ran here; our stdlib script "
        "recomputes 1D WKB and Bell terms with Scite-checked sources (DOI 10.1162/qss_a_00146)."
    ),
    'act4_deepening': (
        "Protein fluctuations modulating donor–acceptor distances remain studied (Klinman & "
        "Kohen 2013, DOI 10.1146/annurev-biochem-051710-133623), comparing compressed geometries "
        "against zero-point energy and preorganization."
    ),
    'cf_bridge': (
        "Cross-disciplinary context (not modeled here): prime editing corrected CFTR variants "
        "in organoids and airway cells (Bulcaen et al. 2024, DOI 10.1016/j.xcrm.2024.101544). "
        "Any tunneling role in editors is untested outside this 1D model; not medical advice."
    ),
    'sources': [
        'Gamow, G. (1928). Zur Quantentheorie des Atomkernes. Zeitschrift für Physik, 51, 204–212. DOI: 10.1007/BF01343196.',
        'Marcus, R. A. (1956). On the Theory of Oxidation-Reduction Reactions Involving Electron Transfer. I. The Journal of Chemical Physics, 24(5), 966–978. DOI: 10.1063/1.1742723.',
        'Bell, R. P. (1959). The tunnel effect correction for parabolic potential barriers. Transactions of the Faraday Society, 55, 1–4. DOI: 10.1039/TF9595500001.',
        'Löwdin, P.-O. (1963). Proton Tunneling in DNA and its Biological Implications. Reviews of Modern Physics, 35(3), 724–732. DOI: 10.1103/RevModPhys.35.724.',
        'Klinman, J. P., & Kohen, A. (2013). Hydrogen Tunneling Links Protein Dynamics to Enzyme Catalysis. Annual Review of Biochemistry, 82, 471–496. DOI: 10.1146/annurev-biochem-051710-133623.',
        'Vicentini, F., et al. (2022). NetKet 3: Machine Learning Toolbox for Many-Body Quantum Systems (netket/netket, https://github.com/netket/netket). SciPost Physics Codebases, 7. DOI: 10.21468/SciPostPhysCodeb.7.',
        'Bulcaen, M., et al. (2024). Prime editing functionally corrects cystic fibrosis-causing CFTR mutations in human organoids and airway epithelial cells. Cell Reports Medicine, 5(5), 101544. DOI: 10.1016/j.xcrm.2024.101544.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="1D parabolic WKB '
        'barrier penetration and Bell curvature factor schematic (model illustration)">\n'
        '            <line x1="60" y1="185" x2="620" y2="185" stroke="currentColor" '
        'stroke-opacity="0.4"/>\n'
        '            <path id="tp-p05-barrier-path" d="M 80 175 L 239.0 148 Q 290 -12.0 341.0 148 L 560 175" '
        'fill="var(--tp-prussian)" fill-opacity="0.12" stroke="var(--tp-prussian)" '
        'stroke-width="2.5"/>\n'
        '            <path id="tp-p05-wave-path" d="M 99.0 148 Q 116.5 128 134.0 148 Q 151.5 168 169.0 148 '
        'Q 186.5 128 204.0 148 Q 221.5 168 239.0 148 L 341.0 148 Q 358.5 138.4 376.0 148 Q 393.5 157.6 411.0 148 '
        'Q 428.5 138.4 446.0 148 Q 463.5 157.6 481.0 148" fill="none" '
        'stroke="var(--tp-minium)" stroke-width="2.8"/>\n'
        '            <text id="tp-p05-crest-text" x="180" y="21" font-size="11" fill="var(--tp-prussian)">Parabolic '
        'Barrier Crest ΔV = 8.0 kcal/mol · T = 310 K (assumed)</text>\n'
        '            <text id="tp-p05-telemetry-text" x="155" y="38" font-size="11" fill="var(--tp-minium)">Δx = 0.95 Å · '
        'T_WKB(H) = 4.15 × 10⁻⁹ · κ_tun(H) = 2.47 · κ_H/κ_D = 1.65</text>\n'
        '            <text x="175" y="204" font-size="11" fill="currentColor">1D Proton-Transfer '
        'Coordinate x (Å) · Truncated Parabolic Model</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': 'Translucent teal glass bead in a brushed steel hollow beside a steep ridge, with a second bead beyond the ridge.',
    'caption': (
        'Conceptual Vision Plate P.05-V (Imagining What It Would Look Like) · AI-generated '
        'illustration of a teal glass sphere in a steel hollow with a fainter sphere beyond '
        'a ridge: a loose picture of barrier leakage, not a quantum experiment.'
    ),
}

DISPATCH = {
    'kicker': 'QUANTUM & CHEMICAL PHYSICS · GAMOW WKB ACTION & BELL PARABOLIC FACTOR',
    'headline': 'Semiclassical Parabolic Barrier Penetration and Bell Isotope Multipliers',
    'body': (
        "Pairing Gamow's WKB integral (DOI 10.1007/BF01343196) with Bell's parabolic factor "
        "(DOI 10.1039/TF9595500001) and Löwdin's hydrogen-bond paper (DOI "
        "10.1103/RevModPhys.35.724), this folio computes 1D parabolic transmission while keeping "
        "gene editing (Bulcaen et al. 2024, DOI 10.1016/j.xcrm.2024.101544) separate as "
        "unmodeled context."
    ),
}

META_3D = (
    '1D Parabolic WKB Barrier Ridge & Evanescent Wave Packet (model)',
    'X: Coordinate x (Å) · Z: Width Δx · Y: Potential V(x) − E',
)

ES_TRANSLATION = {
    'title_es': 'Penetración Cuántica de Barrera WKB, Corrección Parabólica de Bell y Efectos Isotópicos de Hidrógeno',
    'subtitle_es': (
        'Cómo la integral semiclásica de barrera de George Gamow, el factor parabólico de '
        'tunelamiento de Ronald Bell y la reorganización de Rudolph Marcus enmarcan la '
        'transferencia de hidrógeno y deuterio a través de barreras estrechas.'
    ),
    'why_es': (
        'La activación térmica clásica equivale a lanzar una pelota sobre una barda; el modelo '
        'WKB estima cómo la cola de onda de un protón cruza una barrera estrecha.'
    ),
    'plain_es': (
        'Lanza una pelota de tenis contra una barda de ladrillo y rebotará. En la química '
        'clásica, los átomos necesitan reunir calor suficiente para subir una colina de energía '
        'y reaccionar. Un protón es distinto. Su masa tan ligera vuelve visible su carácter '
        'ondulatorio en distancias atómicas cortas. Frente a una barrera de energía delgada, '
        'una fracción de esa onda cruza al otro lado. Si la barrera se adelgaza una fracción '
        'de ángstrom, la cola transmitida crece de golpe. Al cambiar hidrógeno común por '
        'deuterio más pesado, la mayor masa amortigua la onda con rapidez. En química se '
        'comparan ambas velocidades para estimar cuándo ese cruce ondulatorio suma al térmico. '
        'Cuánto acelera a las enzimas sigue en debate, y este modelo educativo no afirma nada '
        'sobre edición genética ni atención clínica.'
    ),
    'deep_es': (
        'El modelo 1D de parábola truncada combina la acción WKB de Gamow con el factor térmico '
        'de Bell (1959, DOI 10.1039/TF9595500001) a T = 310 K asumida. En Δx = 0.95 Å y '
        'ΔV = 8.0 kcal/mol, T_WKB(H) = 4.15 × 10⁻⁹ (21.1× sobre 1.97 × 10⁻¹⁰ en 1.10 Å), '
        'mientras u_b(H) = 4.23 da κ_tun(H) = 2.47, κ_tun(D) = 1.50 y κ_H / κ_D = 1.65 sin ZPE.'
    ),
    'bridge_es': (
        'Contexto interdisciplinario (no modelado aquí): el prime editing ha corregido variantes '
        'de CFTR en organoides humanos y epitelio respiratorio (Bulcaen et al. 2024, DOI '
        '10.1016/j.xcrm.2024.101544). Si el efecto túnel participa en enzimas editoras es una '
        'pregunta no probada fuera de este modelo 1D, y nada aquí es asesoría médica.'
    ),
    'act1_dropcap_es': (
        'En la Universidad de Göttingen en 1928, el joven físico teórico George Gamow examinó '
        'una observación experimental del laboratorio nuclear de Ernest Rutherford que la '
        'mecánica clásica no lograba explicar. Las partículas alfa que escapaban del uranio '
        'radiactivo portaban apenas cuatro millones de electronvoltios de energía cinética, '
        'aunque la colina eléctrica repulsiva alrededor del núcleo superaba los veinticinco '
        'millones. Clásicamente, cruzar esa colina parecía tan imposible como ver una esfera de '
        'madera subir sin impulso un puerto de montaña. Apoyándose en la mecánica ondulatoria '
        'de Erwin Schrödinger, Gregor Wentzel, Hendrik Kramers y Léon Brillouin ofrecieron a '
        'Gamow una herramienta nueva. Mostró así que una onda de materia atraviesa una barrera '
        'estrecha de energía. Tres décadas después, la fisicoquímica preguntó si núcleos ligeros '
        'de hidrógeno también cruzan barreras químicas a temperatura corporal en vez de remontar '
        'la cima. Hoy ese modelo ondulatorio guía pruebas cuantitativas de transferencia de '
        'protones y de hidruro en solución y en enzimas.'
    ),
    'act1_body_es': (
        'Como la acción de Wentzel–Kramers–Brillouin (WKB) escala con la raíz cuadrada de la '
        'masa, un protón —con longitud de onda térmica cercana a un ángstrom a 310 K— penetra '
        'una barrera estrecha con menor atenuación que núcleos pesados (Gamow 1928, DOI '
        '10.1007/BF01343196). En 1956 Rudolph Marcus formuló la reorganización del solvente '
        '(DOI 10.1063/1.1742723), y en 1959 Ronald Bell derivó el factor parabólico de cresta '
        '(DOI 10.1039/TF9595500001). En 1963 Per-Olov Löwdin sugirió tautómeros en ADN (DOI '
        '10.1103/RevModPhys.35.724), y Klinman con Kohen revisaron efectos isotópicos en '
        'enzimas (DOI 10.1146/annurev-biochem-051710-133623; 9 citas de apoyo y 1 contrastante).'
    ),
    'act1_stakes_es': (
        'Distinguir penetración de barrera y activación térmica exige separar tres cantidades. '
        'Primero, la pérdida de energía vibracional de punto cero en un enlace carbono–hidrógeno '
        'ya produce una razón hidrógeno/deuterio cercana a seis o siete a temperatura corporal '
        'sin efecto túnel. Segundo, la transmisión WKB basal cambia varios órdenes de magnitud '
        'entre isótopos, mientras a 310 K el cruce térmico ocurre cerca de la cima parabólica. '
        'Tercero, la fórmula no truncada de Bell vale solo mientras su curvatura adimensional '
        'permanezca debajo de dos pi.'
    ),
    'pullquote_es': (
        '"En el modelo parabólico 1D a 8.0 kcal/mol, estrechar 0.15 Å —de 1.10 Å a 0.95 Å— '
        'eleva 21.1 veces la transmisión basal WKB del protio."'
    ),
    'act2_analogy_es': (
        'Párate junto al muro entre dos cuartos silenciosos mientras suena un tono grave al '
        'lado. La mampostería gruesa bloquea el sonido. Si la cambias por un panel delgado de '
        'tablaroca, parte de la onda acústica pasa directo a tu cuarto y crece conforme se '
        'adelgaza. La analogía termina en la probabilidad cuántica: la tablaroca transmite '
        'vibraciones clásicas de aire, mientras la onda de Schrödinger fija la probabilidad de '
        'hallar un protón indivisible al otro lado.'
    ),
    'act2_plain_primer_es': (
        'Abre el cajón Deep Lab de abajo. Dos controles manejan la calculadora parabólica 1D a '
        '310 Kelvin asumidos. El Ancho Parabólico de Barrera va de 0.85 a 1.40 ángstroms y la '
        'Altura Efectiva de Barrera va de 4.0 a 10.0 kilocalorías por mol. Reducir el Ancho '
        'Parabólico de Barrera de 1.10 a 0.95 ángstroms con 8.0 kilocalorías por mol multiplica '
        'veintiún veces la transmisión basal del protio. Subir la Altura Efectiva de Barrera '
        'frena el cruce basal pero agudiza la cima y eleva el factor de Bell.'
    ),
    'act2_intuition_es': (
        'Modelamos la barrera entre ±Δx/2 como V(x) − E = ΔV [1 − (2x / Δx)²] con constantes '
        'CODATA-2022 y masas de átomo libre m_H = 1.007825 u y m_D = 2.014102 u. Integrar '
        '2 S_E / ℏ = (2/ℏ) ∫ √(2m [V(x) − E]) dx entrega (π Δx / (2ℏ)) √(2m ΔV) y '
        'T_WKB(m) = exp(−2 S_E / ℏ). En Δx = 0.95 Å y ΔV = 8.0 kcal/mol, 2 S_E / ℏ vale 19.30 '
        'para protio y 27.28 para deuterio, dando T_WKB(H) = 4.15 × 10⁻⁹ y T_WKB(D) = 1.41 × '
        '10⁻¹², a menos de cinco partes por millón de la expresión de Kemble–Hill–Wheeler.'
    ),
    'act2_deepening_es': (
        'A T = 310 K asumida, el peso de Boltzmann favorece energías cercanas a la cresta, con '
        'ω_b = 2 √(2 ΔV / m) / Δx (ν̃_b = 910.9 cm⁻¹ para protio en el valor inicial). Ronald '
        'Bell (1959, DOI 10.1039/TF9595500001) mostró que para una parábola no truncada con '
        'u_b = ℏ ω_b / (k_B T) < 2π el factor térmico es κ_tun = (u_b / 2) / sin(u_b / 2). En '
        '0.95 Å y 8.0 kcal/mol, u_b(H) = 4.23 da κ_tun(H) = 2.47 y u_b(D) = 2.99 da '
        'κ_tun(D) = 1.50 (κ_H / κ_D = 1.65; el truncamiento finito reduce κ_tun cerca de cuatro '
        'por ciento en u_b = 5.28). La reorganización de Marcus λ alinea antes los pozos '
        '(DOI 10.1063/1.1742723).'
    ),
    'act4_human_ai_es': (
        'Más allá de parábolas 1D, la fisicoquímica simula rutas multidimensionales con '
        'integrales de trayectoria y paquetes abiertos como NetKet 3 (netket/netket, '
        'https://github.com/netket/netket, Vicentini et al. 2022, DOI '
        '10.21468/SciPostPhysCodeb.7), QuTiP y PySCF. Ninguno se ejecutó aquí; el verificador '
        'stdlib recalcula las fórmulas 1D WKB y Bell con citas revisadas en Scite '
        '(DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening_es': (
        'Cómo modulan las vibraciones proteicas la distancia donador–aceptor en enzimas sigue '
        'en estudio (Klinman & Kohen 2013, DOI 10.1146/annurev-biochem-051710-133623). Los '
        'cálculos de instantones comparan geometrías comprimidas frente a energía de punto cero '
        'y preorganización electrostática.'
    ),
    'disc_body_es': (
        'Combinando la integral WKB de Gamow (DOI 10.1007/BF01343196) con el factor parabólico '
        'de Bell (DOI 10.1039/TF9595500001) y el estudio de Löwdin (DOI '
        '10.1103/RevModPhys.35.724), este folio calcula transmisión 1D manteniendo la edición '
        'genética (Bulcaen et al. 2024, DOI 10.1016/j.xcrm.2024.101544) como contexto externo.'
    ),
    'steps_es': [
        'Etapa 1 (Reorganización de Marcus λ): Fluctuaciones del solvente alinean niveles donador y aceptor (Marcus 1956, DOI 10.1063/1.1742723).',
        'Etapa 2 (Estrechamiento Δx): Reducir Δx de 1.10 Å a 0.95 Å con ΔV = 8.0 kcal/mol sube T_WKB(H) 21.1×, de 1.97 × 10⁻¹⁰ a 4.15 × 10⁻⁹.',
        'Etapa 3 (Factor de Bell κ_tun): Con ν̃_b = 910.9 cm⁻¹ y T = 310 K asumida, u_b(H) = 4.23 da κ_tun(H) = 2.47 (DOI 10.1039/TF9595500001).',
        'Etapa 4 (Escalamiento Isotópico): El deuterio (2.0141 u) baja u_b(D) a 2.99 y κ_tun(D) a 1.50, dando κ_H / κ_D = 1.65 sin punto cero.',
    ],
    'rules_es': [
        'Para la parábola truncada 1D V(x)-E = Delta V*(1-(2x/Delta x)^2), evalúa 2*S_E/hbar = pi*Delta x*sqrt(2*m*Delta V)/(2*hbar) y T_WKB = exp(-2*S_E/hbar) en unidades SI CODATA-2022.',
        'Aplica Bell (1959) kappa_tun = (u_b/2)/sin(u_b/2) con u_b = hbar*omega_b/(k_B*T) y omega_b = 2*sqrt(2*Delta V/m)/Delta x en 0 <= u_b < 2*pi, rechazando u_b >= 2*pi.',
        'Separa T_WKB(H)/T_WKB(D) basal, kappa_H/kappa_D térmica de Bell y el efecto isotópico total, pues la pérdida de punto cero C-H por sí misma da cerca de 6.5-7 a 300-310 K.',
    ],
    'walkthrough_es': [
        'Experimento 1 (Compresión Δx): Mueve Δx de 1.10 Å a 0.95 Å en ΔV = 8.0 kcal/mol; T_WKB(H) sube 21.1× y κ_tun(H) pasa de 1.89 a 2.47.',
        'Experimento 2 (Cresta Aguda): Sube ΔV a 10.0 kcal/mol en Δx = 0.85 Å (u_b(H) = 5.28 < 2π) para alcanzar κ_tun(H) = 5.51 y κ_H / κ_D = 2.82.',
        'Experimento 3 (Barrera Ancha): Ajusta Δx a 1.40 Å y ΔV a 4.0 kcal/mol (u_b(H) = 2.03) para ver κ_tun(H) bajar a 1.19 y κ_H / κ_D a 1.09.',
    ],
    'distill_diagram_es': {
        'analogy_title': 'Filtración Ondulatoria en un Panel Delgado',
        'analogy_sub': 'Estrechar la barrera eleva exponencialmente la amplitud transmitida',
        'force_a_title': 'Ancho Parabólico de Barrera (Δx)',
        'force_a_sub': 'Tramo entre puntos de retorno (0.85–1.40 Å) en la acción WKB',
        'force_b_title': 'Altura Efectiva de Barrera (ΔV)',
        'force_b_sub': 'Cresta (4.0–10.0 kcal/mol) que fija atenuación y curvatura',
        'threshold_title': 'Ventana de Curvatura de Bell (0 < u_b < 2π a 310 K)',
        'threshold_pass': 'u_b ≥ 4.0: corrección parabólica moderada (κ_tun ≥ 2.20, modelo)',
        'threshold_fail': 'Barrera ancha o baja (u_b < 4.0): cruce térmico casi clásico',
    },
    'sidenote_1_es': {
        'body': (
            'Bajo los supuestos declarados (parábola de Bell 0 < u_b < 2π, masas libres 1.0078 u '
            'y 2.0141 u, T = 310 K), Δx = 0.95 Å y ΔV = 8.0 kcal/mol dan u_b(H) = 4.23 '
            '(κ_tun = 2.47), u_b(D) = 2.99 (κ_tun = 1.50) y κ_H / κ_D = 1.65.'
        ),
        'kicker': 'NOTA LATERAL P.05-A · FACTOR PARABÓLICO DE BELL Y CRUCE',
    },
    'sidenote_2_es': {
        'body': (
            'La pérdida semiclásica de energía vibracional de punto cero en un enlace C–H '
            'produce por sí misma una razón H/D cercana a 6.5–7 a 300–310 K sin efecto túnel; '
            'valores bastante mayores sugieren tunelamiento (Klinman & Kohen 2013, DOI '
            '10.1146/annurev-biochem-051710-133623).'
        ),
        'kicker': 'NOTA LATERAL P.05-B · PUNTO CERO VS. EFECTO TÚNEL',
    },
}
