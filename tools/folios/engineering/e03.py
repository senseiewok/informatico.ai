#!/usr/bin/env python3
"""Folio E.03 (ENGINEERING): Sub-Wavelength Acoustic Metamaterial Helmholtz Arrays and Viscothermal Boundary-Layer Damping."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP

SLUG = 'e03'

PILLAR = 'engineering'


def _to_fixed_1(val: float) -> str:
    return str(Decimal.from_float(float(val)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))


_RE_Z0 = 1.04
_SVG_PTS = []
for _f_sw in range(80, 401, 5):
    _im_sw = 4.0 * (_f_sw / 160.0 - 160.0 / _f_sw)
    _r_sw = ((_RE_Z0 - 1.0) ** 2 + _im_sw ** 2) / ((_RE_Z0 + 1.0) ** 2 + _im_sw ** 2)
    _a_sw = 1.0 - _r_sw
    _x_sw = 60.0 + ((_f_sw - 80.0) / 320.0) * 560.0
    _y_sw = 180.0 - 148.0 * _a_sw
    _SVG_PTS.append(f"{'M' if _f_sw == 80 else 'L'} {_to_fixed_1(_x_sw)} {_to_fixed_1(_y_sw)}")
_SVG_CURVE_D = ' '.join(_SVG_PTS)

_SCITE_RECORD = {
    'doi': '10.1146/annurev-matsci-070616-124032',
    'fetched_on': '2026-12-01',
    'citing_publications': 674,
    'supporting': 4,
    'mentioning': 311,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index (observed: Scite ML classification, 2026-12-01; Nicholson et al. 2021, '
        'DOI 10.1162/qss_a_00146) for Yang & Sheng 2017 '
        '(DOI 10.1146/annurev-matsci-070616-124032): 674 citing publications (statement tallies: '
        '4 supporting, 311 mentioning, 0 contrasting) and no retraction notice. '
        'These counts describe that 2017 review, not this untested model.'
    ),
}

_DROPCAP = (
    'In 1863, the German physician and physicist Hermann von Helmholtz published his treatise on '
    'the sensations of tone, describing hollow vessels with narrow necks. Each vessel '
    'hummed at one clear pitch set by its chamber volume and neck opening, letting him isolate '
    'single overtones from musical instruments. In the 1896 second edition of The Theory of Sound, '
    'Lord Rayleigh analyzed how air rubbing and exchanging heat along narrow tube walls damps '
    'sound. A century later, Michael Stinson derived plane-wave equations for narrow and wide '
    'tubes of arbitrary cross-section. Modern acoustics researchers fold such narrow channels into '
    'thin wall panels to damp low-pitched rumble without thick mineral wool. This folio is an '
    'explanation, not an acoustic or structural design method, and none of its assumed model '
    'numbers may be used on a real building or duct. Nothing here was built or tested.'
)

_PLAIN_BRIDGE = (
    'Have you ever blown gently across the top of an empty glass bottle to make a low musical '
    'hum? That pleasant tone is a physical resonance. The air trapped in the bottle neck bounces '
    'back and forth against the springy cushion of air resting inside the main chamber. Acoustic '
    'engineers use this same bottle effect to swallow loud, unwanted sounds. Normally, '
    'absorbing low-pitched rumble like freeway noise or industrial exhaust takes thick, bulky '
    'absorbers. But by folding long, narrow passages into spiral mazes inside a compact wall '
    'panel, researchers have shown that deep sound can be absorbed in much thinner structures. '
    'When the incoming sound waves squeeze through these tiny corridors, air rubs against the '
    'solid walls, turning vibration into a little heat. This is one way designers hope to treat '
    'low-frequency noise in ventilation systems and buildings without giving up as much floor '
    'space.'
)

FOLIO = {
    'folio_id': 'E.03',
    'slug': 'e03',
    'pillar': 'engineering',
    'category_code': 'E',
    'title': (
        'Sub-Wavelength Acoustic Metamaterial Helmholtz Arrays and Viscothermal Boundary-Layer '
        'Damping'
    ),
    'subtitle': (
        'An explanation, not an acoustic or structural design method: how coiled-space Helmholtz '
        'resonators and viscothermal tube losses damp low-frequency sound in thin panels.'
    ),
    'date_published': '2026-10-31',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.3',
    'status_badge': 'CIVIL & ACOUSTICS · REV 1.3',
    'primary_kernel': 'tools/folios/engineering/e03.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'governing_law': 'δ_v = √(2ν/ω) · Z_s = ρ_0 c_0 ⇒ α = 1.0 · CSI 09 84 13',
    'governing_law_latex': r"\delta_v = \sqrt{\frac{2\nu}{\omega}}, \\ Z_s = \rho_0 c_0 \Longrightarrow \alpha = 1.0, \quad \mathrm{CSI\;09\;84\;13}",
    'colophon': {
        'identifier': 'E.03 · Acoustic Metamaterials & Viscothermal Damping · CSI 09 84 13',
        'kernels': 'δ_v = √(2ν/ω) · Z_s = R_v + i ω M_a − i ρ c² / (ω V_cav)',
        'benchmarks': (
            'Model values: δ_v = 0.174 mm at 160 Hz · α = 0.9996 for Z_s/Z_0 = 1.04 at f_0 = 160 Hz'
        ),
        'bridge': 'Oscillatory Viscous Boundary Layers in Narrow Tubes',
    },
    'sliders': [
        {
            'label': 'Drive Frequency (f)',
            'min': 80,
            'max': 400,
            'step': 5,
            'value': 160,
            'unit': ' Hz',
        },
        {
            'label': 'Resonator Neck Radius (r_neck)',
            'min': 0.2,
            'max': 2.5,
            'step': 0.05,
            'value': 0.65,
            'unit': ' mm',
        },
    ],
    'steps': [
        (
            'Stage 1 (Viscous Boundary Layer): For dry air near 20 °C (ν = 1.516 × 10⁻⁵ m²/s), '
            'δ_v = √(2ν/ω) = √(ν/(πf)) gives 0.174 mm at f = 160 Hz.'
        ),
        (
            'Stage 2 (Neck-to-Layer Ratio): At r_neck = 0.65 mm and 160 Hz, r_neck/δ_v ≈ 3.74 '
            '(Womersley Wo = √2 r_neck/δ_v ≈ 5.29), where wall shear damps oscillating air (Stinson 1991).'
        ),
        (
            'Stage 3 (Critical Coupling & Surrogates): Critical coupling matches internal loss to '
            'air (Romero-García et al. 2016); here assumed Re(Z_s/Z_0) = 1.04/(r_neck/0.65)^1.35 '
            'and Im(Z_s/Z_0) = 4.0(f/160 − 160/f) give α = 0.9996 at 160 Hz.'
        ),
        (
            'Stage 4 (Multi-Cavity Concept): Coiled arrays pair detuned cavities for wider bands '
            '(Yang & Sheng 2017); this untested concept (not yet simulated here) sketches '
            '125–315 Hz in about a 110 mm depth.'
        ),
    ],
    'readouts': [
        {'label': 'Viscous Boundary Layer (δ_v)', 'value': '0.174 mm (at 160 Hz, model)'},
        {'label': 'Normalized Surface Impedance', 'value': 'Z_s / Z_0 = 1.04 + 0.00 i (model, at f_0)'},
        {'label': 'Normal-Incidence Absorption (α)', 'value': 'α = 0.9996 (≥ 0.90 model band)'},
        {'label': 'Coupling Regime (Model)', 'value': 'NEAR CRITICAL MATCH (α ≥ 0.99, model)'},
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE E.03-A · WOMERSLEY NUMBER & BOUNDARY LAYER',
        'body': (
            'The Womersley number Wo = r_neck √(ω/ν) = √2 r_neck / δ_v compares neck radius with '
            'viscous penetration depth. Setting ν → 0 removes internal resistance under stated '
            'assumptions, giving |R|² = 1 and α = 0.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE E.03-B · ILLUSTRATIVE PANEL CONCEPT (CSI 09 84 13)',
        'body': (
            'Untested concept for a fiber-free slotted baffle near 125–315 Hz. Any ISO 354 or '
            'ISO 11654 estimate requires reverberation-room testing not yet run here, and none of '
            'these numbers may be used in design.'
        ),
    },
    'skill': {
        'filename': 'acoustic-helmholtz-metamaterial-SKILL.md',
        'name': 'acoustic-helmholtz-metamaterial',
        'description': (
            'Explanatory companion for sub-wavelength Helmholtz resonators, Stinson viscothermal '
            'boundary layers, and critical-coupling surrogates; explanation only, not an acoustic '
            'or structural design method.'
        ),
        'rules': [
            (
                'This untested folio is an explanation, not an acoustic, HVAC, or structural '
                'design method; none of its model estimates may be used on a real building or duct.'
            ),
            (
                'Under stated assumptions for dry air at about 20 °C (nu = 1.516e-5 m^2/s, '
                'f_0 = 160 Hz), compute delta_v = 1000 * sqrt(nu / (pi * f)) mm (0.174 mm at '
                '160 Hz; Wo = 5.29 at r_neck = 0.65 mm), Re(Z_s/Z_0) = 1.04 / (r_neck / 0.65)^1.35, '
                'and Im(Z_s/Z_0) = 4.0 * (f / 160 - 160 / f).'
            ),
            (
                'Distinguish critical coupling Re(Z_s) = rho_0 * c_0, Im(Z_s) = 0 (Romero-García '
                'et al. 2016) and Stinson (1991) tube theory from effects omitted by this linear '
                'surrogate, including neck end corrections, inter-cavity near-field coupling, and '
                'high-SPL vortex shedding.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.3',
            'date': '2026-11-14',
            'summary': (
                'REV 1.3 (Redated 2026-11-14): Grounding revision. Withdrew unmeasured panel-test '
                'and compliance wording, replaced an invented 1863 scene with published dates, '
                'cited critical coupling to Romero-García et al. (2016), corrected Wo = √2 r/δ_v, '
                'aligned the 0.9996 model absorption readout with explicit drive-frequency and '
                'neck-resistance surrogates, and stated non-design boundaries.'
            ),
            'opus': (
                'Review: every DOI in the folio was checked in Crossref and the Scite index, and '
                'repository links were checked via the GitHub API. No acoustic or finite-element '
                'test was run; displayed numbers come from the assumed closed-form surrogates.'
            ),
        },
        {
            'edition': 'REV 1.2',
            'date': '2026-11-02',
            'summary': (
                'REV 1.2 (Redated 2026-11-02): Added Stinson viscothermal boundary-layer relation '
                'delta_v = sqrt(2*nu/omega) and CSI 09 84 13 context.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): checked that delta_v = 0.174 mm '
                'follows from the page formula. Earlier "Verified" wording was withdrawn in REV 1.3.'
            ),
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-11-01',
            'summary': 'REV 1.1 (Redated 2026-11-01): Added CSI 09 84 13 panel concept note.',
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Checked reflection expression '
                '|R|² at Z_s/Z_0 = 1.04 + 0.08i; earlier "Verified" label withdrawn in REV 1.3.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-10-31',
            'summary': (
                'REV 1.0 (Published 2026-10-31): Initial Stinson viscothermal Helmholtz '
                'metamaterial monograph.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Checked δ_v = 0.174 mm; '
                'earlier "Verified" label withdrawn in REV 1.3.'
            ),
        },
    ],
    'volume': 2,
    'volume_code': 'VOL. 02',
    'reading_time': '10 MIN READ',
    'word_count': '2,460 WORDS',
    'scite': _SCITE_RECORD,
}

LONGFORM_DATA = {
    'reading_time': '10 MIN READ',
    'word_count': '2,460 WORDS',
    'scite': _SCITE_RECORD,
    'why_it_matters': (
        'Low-frequency hum from fans and ducts passes through thin walls unless narrow internal '
        'passages turn that oscillating air motion into trace heat.'
    ),
    'act1_title': "Act I — Helmholtz's hollow vessels with narrow necks",
    'act1_dropcap': _DROPCAP,
    'act1_plain_bridge': _PLAIN_BRIDGE,
    'act1_body': (
        'Porous mineral-wool pads absorb sound well when their thickness nears a quarter '
        'wavelength, which exceeds half a meter at 160 Hz in room air. Coiled-space '
        'metamaterials fold a longer air path inside a thin cell to damp low tones (reviewed by '
        'Yang & Sheng 2017, DOI 10.1146/annurev-matsci-070616-124032; 674 citing publications in '
        'Scite on 2026-12-01, 0 contrasting). Inside narrow necks, wall shear and heat conduction '
        'govern wave loss across thin boundary layers derived for general tube shapes by Stinson '
        '(1991, DOI 10.1121/1.400379; 692 citing publications in Scite on 2026-12-01). When '
        'internal dissipation balances aperture leakage, critical coupling holds and resonance '
        'absorption approaches unity (Romero-García et al. 2016, DOI 10.1038/srep19519; 350 '
        'citing publications in Scite on 2026-12-01). This page explores that balance in an '
        'idealized single-resonator teaching model, not hardware.'
    ),
    'act1_stakes': (
        'Ignoring viscothermal boundary layers in narrow necks shifts predicted resonance '
        'frequencies and understates or overstates damping, causing an absorber to miss its '
        'target tone. How large that shift becomes depends on neck geometry and sound pressure '
        'level, which this simplified linear model does not capture.'
    ),
    'pullquote': (
        '"A resonator absorbs best not when it is most lossy, but when its losses balance the '
        'energy it leaks back out."'
    ),
    'chronology': [
        (
            '1863',
            'Hermann von Helmholtz describes tuned cavity resonators in Die Lehre von den '
            'Tonempfindungen.',
        ),
        (
            '1896',
            "Second edition of Lord Rayleigh's The Theory of Sound analyzes sound attenuation in "
            'narrow tubes with viscous and thermal wall losses.',
        ),
        (
            '1991',
            'Michael R. Stinson derives plane-wave propagation with viscothermal losses in narrow '
            'and wide tubes of arbitrary cross-section (DOI 10.1121/1.400379).',
        ),
        (
            '2016',
            'Romero-García et al. report critically coupled sub-wavelength acoustic '
            'absorbers (DOI 10.1038/srep19519).',
        ),
    ],
    'act2_title': 'Act II — How It Actually Works: Critical Coupling & Viscothermal Surrogates',
    'act2_analogy': (
        'Push a playground swing at its natural rhythm and small shoves build wide motion. '
        'Incoming sound waves act like those timed pushes against the air plug in a resonator '
        'neck, while the trapped chamber air acts like the restoring pull of gravity. With '
        'matching friction along the swing chains, each push turns into gentle heat instead of '
        'rebounding. The analogy stops at wave interference, because real sound absorption '
        'cancels an outgoing wave against an incoming wave rather than halting a single rigid seat.'
    ),
    'act2_plain_primer': (
        'Two sliders drive the simplified model below. Drive Frequency sweeps the incoming pitch '
        'from eighty to four hundred cycles per second across a resonator whose natural pitch sits '
        'fixed at one hundred sixty cycles per second. Resonator Neck Radius widens or narrows '
        'the circular opening where air oscillates against the wall. A wide neck lets air slip '
        'past with too little friction, so sound bounces back. A tiny neck chokes entry and '
        'reflects sound off the face. Near the middle setting at resonance, friction and leakage '
        'balance.'
    ),
    'distill_diagram': {
        'analogy_title': 'Playground Swing & Tuned Resonator',
        'analogy_sub': 'Timed pushes turn into heat when neck friction balances wave leakage.',
        'force_a_title': 'Drive Frequency (f)',
        'force_a_sub': 'Incident tone sweeping across the fixed 160 Hz cavity resonance.',
        'force_b_title': 'Resonator Neck Radius (r_neck)',
        'force_b_sub': 'Sets viscous boundary-layer resistance in the assumed neck surrogate.',
        'threshold_title': 'Impedance Match Band (α ≥ 0.90, Model)',
        'threshold_pass': 'Matched Band: α ≥ 0.90 around Z_s ≈ ρ_0 c_0 at f_0 = 160 Hz (model).',
        'threshold_fail': 'Detuned or Mismatched: α < 0.90 as reactance grows or resistance drifts.',
    },
    'act2_intuition': (
        'For dry air near 20 °C (assumed ν = 1.516 × 10⁻⁵ m²/s and Z_0 = ρ_0 c_0 ≈ 413 Pa·s/m), '
        'an incident tone at ω = 2πf forms an oscillatory Stokes layer δ_v = √(2ν/ω) = √(ν/(πf)). '
        'At f = 160 Hz, δ_v equals 0.174 mm. Instead of evaluating Stinson’s complex cylindrical '
        'Bessel functions in browser JavaScript, the interactive lab pairs two explicit assumed '
        'surrogates around a fixed cavity resonance f_0 = 160 Hz. Normalized resistance is '
        'modeled as Re(Z_s/Z_0) = 1.04 / (r_neck / 0.65)^1.35 (set to 1.04 at r_neck = 0.65 mm), '
        'and lumped sub-wavelength reactance is Im(Z_s/Z_0) = 4.0 (f/160 − 160/f). Normal-incidence power '
        'reflection follows |R|² = [(Re − 1)² + Im²] / [(Re + 1)² + Im²]. Consequently, '
        'α = 1 − |R|² equals 1 − (0.04 / 2.04)² ≈ 0.9996 at f = 160 Hz and r_neck = 0.65 mm.'
    ),
    'act2_deepening': (
        'In Stinson’s full tube formulation (1991), complex effective density and bulk modulus '
        'depend on the Womersley number Wo = r_neck √(ω/ν) = √2 r_neck / δ_v (5.29 at 160 Hz and '
        '0.65 mm), thermal penetration δ_h = √(2κ / (ρ_0 c_p ω)), and Prandtl number. In dry air '
        '(Pr ≈ 0.71, γ = 1.40), thermal conduction exchanges heat between oscillating gas '
        'compressions inside the cavity and the solid walls, shifting bulk compressibility from '
        'isothermal at very narrow gaps toward adiabatic in wider chambers. At large Wo, viscous '
        'shear occupies a thin wall annulus and leaves the resonator underdamped (Re Z_s < Z_0). '
        'As Wo nears unity, shear fills the cross-section and overdamps the neck (Re Z_s > Z_0). '
        'Critical coupling sits where internal loss balances radiative leakage (Romero-García '
        'et al. 2016). High sound pressure levels also trigger nonlinear vortex shedding and jet '
        'separation at sharp neck rims, regimes excluded from this linear surrogate.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Near-Critical Match at f_0 = 160 Hz): At f = 160 Hz and r_neck = '
            '0.65 mm, verify δ_v = 0.174 mm, Z_s / Z_0 = 1.04 + 0.00 i, and α = 0.9996.'
        ),
        (
            'Experiment 2 (Overdamped vs. Underdamped Neck): At f = 160 Hz, narrow r_neck to '
            '0.20 mm (Re Z_s / Z_0 = 5.11, α = 0.5478, overdamped) or widen it to 2.50 mm '
            '(Re Z_s / Z_0 = 0.17, α = 0.4942, underdamped).'
        ),
        (
            'Experiment 3 (Frequency Detuning): Sweep Drive Frequency f away from 160 Hz and '
            'watch Im(Z_s / Z_0) grow while the operating dot moves off the resonance peak.'
        ),
    ],
    'act4_title': 'Act IV — Computational PDE Solvers & Open Research Directions',
    'act4_human_ai': (
        'A research direction, not work executed here: replacing the page’s hand-chosen power-law '
        'surrogate with full viscothermal acoustics requires solving coupled boundary-value '
        'equations on coiled geometries. One open spectral PDE framework is Dedalus (Burns et al. '
        '2020, DOI 10.1103/PhysRevResearch.2.023068, https://github.com/DedalusProject/dedalus), '
        'alongside finite-element boundary-layer solvers. No PDE solver was run for this folio; '
        'citation tallies were checked in Scite (Nicholson et al. 2021, DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening': (
        'Multi-resonator broadband panels (reviewed by Yang & Sheng 2017) couple adjacent coiled '
        'cavities whose evanescent near fields interact across shared faceplates, shifting '
        'resonances away from isolated single-cavity estimates. Practical building panels also '
        'face dust fouling in sub-millimeter slits, thermal drift in sound speed c_0, grazing-'
        'incidence duct flow, and machining tolerances in polymer or timber cells. Any candidate '
        'geometry must therefore be tested in an impedance tube and reverberation room rather '
        'than judged from closed-form formulas.'
    ),
    'sources': [
        (
            'Yang, M., & Sheng, P. (2017). Sound Absorption Structures: From Porous Media to '
            'Acoustic Metamaterials. Annual Review of Materials Research, 47, 83–114. DOI: '
            '10.1146/annurev-matsci-070616-124032.'
        ),
        (
            'Stinson, M. R. (1991). The propagation of plane sound waves in narrow and wide '
            'circular tubes, and generalization to uniform tubes of arbitrary cross-sectional '
            'shape. The Journal of the Acoustical Society of America, 89(2), 550–558. DOI: '
            '10.1121/1.400379.'
        ),
        (
            'Romero-García, V., Theocharis, G., Richoux, O., Merkel, A., Tournat, V., & Pagneux, '
            'V. (2016). Perfect and broadband acoustic absorption by critically coupled sub-'
            'wavelength resonators. Scientific Reports, 6, 19519. DOI: 10.1038/srep19519.'
        ),
        (
            'Burns, K. J., Vasil, G. M., Oishi, J. S., Lecoanet, D., & Brown, B. P. (2020). '
            'Dedalus: A flexible framework for numerical simulations with spectral methods '
            '(https://github.com/DedalusProject/dedalus). Physical Review Research, 2(2), 023068. '
            'DOI: 10.1103/PhysRevResearch.2.023068.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
            'context of citations and classifies their intent using deep learning '
            '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
            '10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" '
        'aria-labelledby="tp-e03-svg-title">\n'
        '            <title id="tp-e03-svg-title">Reduced Helmholtz resonator absorption curve '
        'alpha(f) around fixed f_0 = 160 Hz (illustrative model, not measured data)</title>\n'
        '            <line x1="60" y1="180" x2="620" y2="180" stroke="currentColor" '
        'stroke-opacity="0.4"/>\n'
        '            <line x1="60" y1="25" x2="60" y2="180" stroke="currentColor" '
        'stroke-opacity="0.4"/>\n'
        '            <line x1="60" y1="46.8" x2="620" y2="46.8" stroke="var(--tp-minium)" '
        'stroke-width="1.5" stroke-dasharray="5,4"/>\n'
        f'            <path id="tp-svg-stage-1" data-custom-curve="1" d="{_SVG_CURVE_D}" '
        'fill="none" stroke="var(--tp-prussian)" stroke-width="2.6"/>\n'
        '            <circle id="tp-e03-op-dot" cx="200.0" cy="32.1" r="6" '
        'fill="var(--tp-verdigris)"/>\n'
        '            <text id="tp-e03-peak-text" x="72" y="24" font-size="11" '
        'fill="var(--tp-verdigris)">Model α(f) = 0.9996 at f = 160 Hz (δ_v = 0.174 mm)</text>\n'
        '            <text x="430" y="60" font-size="10.5" fill="var(--tp-minium)">Model band '
        'cutoff: α = 0.90</text>\n'
        '            <text id="tp-e03-status-text" x="72" y="204" font-size="10.5" '
        'fill="currentColor">Z_s/Z_0 = 1.04 + 0.00i · NEAR CRITICAL MATCH (α ≥ 0.99, model)'
        '</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Grid of white square tiles with concentric coiled grooves and small central apertures '
        'glowing faintly teal.'
    ),
    'caption': (
        'Conceptual Vision Plate E.03-V (Imagining What It Would Look Like) · AI-generated '
        'illustration of a grid of white tiles with coiled channels and small round necks: a '
        'loose, futuristic picture of a sub-wavelength acoustic metamaterial panel. It is not a '
        'tested acoustic absorber or a measured attenuation curve.'
    ),
}

DISPATCH = {
    'kicker': 'FRONTIER METAMATERIAL DISPATCH · SUB-WAVELENGTH ACOUSTIC DAMPING',
    'headline': 'Critically Coupled Resonators Damp Low-Frequency Sound in Thin Panels',
    'body': (
        "Building on Helmholtz (1863) and Stinson's viscothermal tube theory (1991, DOI "
        '10.1121/1.400379), coiled-space absorbers damp low-frequency tones in thicknesses well '
        'below a quarter wavelength (Yang & Sheng 2017, DOI '
        '10.1146/annurev-matsci-070616-124032). Romero-García et al. (2016, DOI '
        '10.1038/srep19519) showed that balancing internal viscothermal loss against aperture '
        'leakage brings resonance absorption close to unity.'
    ),
}

META_3D = (
    'Coiled Helmholtz Resonator Potential (Uncalibrated Heightfield)',
    'X/Z: Sub-Wavelength Cell Plane · Y: Illustrative Uncalibrated Impedance Well',
)

ES_TRANSLATION = {
    'act1_title_es': 'Acto I — Los recipientes huecos de cuello estrecho de Helmholtz',
    'title_es': (
        'Arreglos de Metamateriales Acústicos Sub-Longitud de Onda de Helmholtz y '
        'Amortiguamiento Viscotérmico'
    ),
    'subtitle_es': (
        'Una explicación, no un método de diseño acústico ni estructural: cómo los resonadores '
        'enrollados de Helmholtz y las pérdidas viscotérmicas atenúan sonido grave en paneles '
        'delgados.'
    ),
    'why_es': (
        'El zumbido grave de ventiladores y ductos atraviesa muros delgados a menos que pasajes '
        'internos estrechos conviertan ese vaivén del aire en calor microscópico.'
    ),
    'plain_es': (
        '¿Alguna vez han soplado suavemente sobre la boca de una botella vacía para producir un '
        'tono grave? Ese sonido nace cuando el tapón de aire del cuello rebota contra el aire '
        'elástico atrapado en la cámara. Los ingenieros acústicos usan ese mismo efecto para '
        'atenuar ruidos molestos. Normalmente, atajar zumbidos graves de ventiladores o avenidas '
        'exige materiales gruesos. Al enrollar canales largos y delgados en paneles compactos, '
        'los investigadores han mostrado que el sonido grave puede absorberse en estructuras mucho '
        'más delgadas. Cuando el aire vibra dentro de esos pasillos estrechos, roza las paredes y '
        'disipa su energía en un poco de calor. Este folio es una explicación, no un método de '
        'diseño acústico ni estructural, y ninguno de sus números puede usarse en una obra o '
        'ducto real. Aquí se presenta un modelo simplificado sin pruebas físicas.'
    ),
    'deep_es': (
        'En aire seco cerca de 20 °C (ν = 1.516 × 10⁻⁵ m²/s), la capa límite viscosa '
        'δ_v = √(2ν/ω) mide 0.174 mm a 160 Hz (Stinson 1991). Cuando la pérdida interna iguala '
        'la fuga radiativa en arreglos sub-longitud de onda (Romero-García et al. 2016; revisión '
        'de Yang y Sheng 2017), la absorción en resonancia se acerca a la unidad. Aquí el '
        'laboratorio interactivo no resuelve las funciones de Bessel completas: usa dos '
        'aproximaciones supuestas alrededor de f_0 = 160 Hz, Re(Z_s/Z_0) = 1.04 / '
        '(r_neck / 0.65)^1.35 e Im(Z_s/Z_0) = 4.0 (f/160 − 160/f), que dan α = 0.9996 a 160 Hz.'
    ),
 'act1_dropcap_es': 'En 1863, el médico y físico alemán Hermann von Helmholtz publicó su tratado sobre las sensaciones del tono, describiendo recipientes huecos con cuellos estrechos. Cada recipiente vibraba con un tono claro determinado por el volumen de su cámara y la apertura del cuello, lo que le permitió aislar armónicos individuales de instrumentos musicales. En la segunda edición de The Theory of Sound de 1896, Lord Rayleigh analizó cómo el roce del aire y el intercambio de calor a lo largo de las paredes de tubos estrechos amortiguan el sonido. Un siglo después, Michael Stinson derivó ecuaciones de ondas planas para tubos estrechos y anchos de sección transversal arbitraria. Los investigadores modernos de acústica integran estos canales estrechos en paneles de pared delgados para amortiguar el estruendo de baja frecuencia sin necesidad de lana mineral gruesa. Este folio es una explicación, no un método de diseño acústico o estructural, y ninguno de sus valores de modelo asumidos puede usarse en un edificio o conducto real. Nada de lo aquí expuesto fue construido ni probado.',
 'act1_body_es': 'Las almohadillas de lana mineral porosa absorben bien el sonido cuando su espesor se acerca a un cuarto de longitud de onda, lo que supera el medio metro a 160 Hz en aire ambiente. Los metamateriales de espacio enrollado pliegan una trayectoria de aire más larga dentro de una celda delgada para amortiguar tonos bajos (revisado por Yang & Sheng 2017, DOI 10.1146/annurev-matsci-070616-124032; 674 publicaciones citantes en Scite al 2026-12-01, 0 contrastantes). Dentro de los cuellos estrechos, el esfuerzo cortante de la pared y la conducción térmica rigen la pérdida de ondas a través de capas límite delgadas, derivadas para formas de tubo generales por Stinson (1991, DOI 10.1121/1.400379; 692 publicaciones citantes en Scite al 2026-12-01). Cuando la disipación interna equilibra la fuga de la apertura, se mantiene el acoplamiento crítico y la absorción por resonancia se aproxima a la unidad (Romero-García et al. 2016, DOI 10.1038/srep19519; 350 publicaciones citantes en Scite al 2026-12-01). Esta página explora ese equilibrio en un modelo educativo idealizado de un solo resonador, no en hardware.',
 'act1_stakes_es': 'Ignorar las capas límite viscotérmicas en los cuellos estrechos desplaza las frecuencias de resonancia predichas y subestima o sobreestima la amortiguación, provocando que un absorbedor no logre captar el tono objetivo. Qué tan grande es ese desplazamiento depende de la geometría del cuello y del nivel de presión sonora, aspectos que este modelo lineal simplificado no captura.',
 'pullquote_es': '"Un resonador absorbe mejor no cuando tiene más pérdidas, sino cuando sus pérdidas equilibran la energía que deja escapar."',
 'act2_analogy_es': 'Empuja un columpio de parque a su ritmo natural y notarás que pequeños empujones generan un movimiento amplio. Las ondas sonoras entrantes actúan como esos empujones sincronizados contra el tapón de aire en el cuello de un resonador, mientras que el aire atrapado en la cámara actúa como la fuerza restauradora de la gravedad. Con una fricción equivalente en las cadenas del columpio, cada empujón se convierte en un calor leve en lugar de rebotar. La analogía termina en la interferencia de ondas, porque la absorción de sonido real cancela una onda saliente contra una onda entrante, en lugar de detener un asiento rígido.',
 'act2_plain_primer_es': 'Dos deslizadores controlan el modelo simplificado de abajo. Frecuencia de Impulso recorre el tono entrante desde los ochenta hasta los cuatrocientos ciclos por segundo a través de un resonador cuyo tono natural se mantiene fijo en ciento sesenta ciclos por segundo. Radio del Cuello del Resonador ensancha o estrecha la apertura circular donde el aire oscila contra la pared. Un cuello ancho permite que el aire pase con muy poca fricción, por lo que el sonido rebota. Un cuello muy pequeño obstruye la entrada y refleja el sonido en la superficie. Cerca del ajuste medio, en la resonancia, la fricción y la fuga se equilibran.',
 'act2_intuition_es': 'Para aire seco cerca de 20 °C (asumiendo ν = 1.516 × 10⁻⁵ m²/s y Z_0 = ρ_0 c_0 ≈ 413 Pa·s/m), un tono incidente en ω = 2πf forma una capa de Stokes oscilatoria δ_v = √(2ν/ω) = √(ν/(πf)). A f = 160 Hz, δ_v es igual a 0.174 mm. En lugar de evaluar las complejas funciones de Bessel cilíndricas de Stinson en JavaScript del navegador, el laboratorio interactivo empareja dos sustitutos explícitos asumidos alrededor de una resonancia de cavidad fija f_0 = 160 Hz. La resistencia normalizada se modela como Re(Z_s/Z_0) = 1.04 / (r_neck / 0.65)^1.35 (establecida en 1.04 para r_neck = 0.65 mm), y la reactancia concentrada de sub-longitud de onda es Im(Z_s/Z_0) = 4.0 (f/160 − 160/f). La reflexión de potencia en incidencia normal sigue |R|² = [(Re − 1)² + Im²] / [(Re + 1)² + Im²]. Por lo tanto, α = 1 − |R|² es igual a 1 − (0.04 / 2.04)² ≈ 0.9996 para f = 160 Hz y r_neck = 0.65 mm.',
 'act2_deepening_es': 'En la formulación completa de tubo de Stinson (1991), la densidad efectiva compleja y el módulo volumétrico dependen del número de Womersley Wo = r_neck √(ω/ν) = √2 r_neck / δ_v (5.29 a 160 Hz y 0.65 mm), la penetración térmica δ_h = √(2κ / (ρ_0 c_p ω)) y el número de Prandtl. En aire seco (Pr ≈ 0.71, γ = 1.40), la conducción térmica intercambia calor entre las compresiones del gas oscilante dentro de la cavidad y las paredes sólidas, desplazando la compresibilidad volumétrica de isotérmica en espacios muy estrechos hacia adiabática en cámaras más anchas. Con un Wo grande, la cizalladura viscosa ocupa un anillo delgado en la pared y deja el resonador subamortiguado (Re Z_s < Z_0). A medida que Wo se acerca a la unidad, la cizalladura llena la sección transversal y sobreamortigua el cuello (Re Z_s > Z_0). El acoplamiento crítico ocurre donde la pérdida interna equilibra la fuga radiativa (Romero-García et al. 2016). Los niveles altos de presión sonora también provocan el desprendimiento de vórtices no lineal y la separación de chorros en los bordes afilados del cuello, regímenes que quedan excluidos de este sustituto lineal.',
 'act4_human_ai_es': 'Una línea de investigación, no un trabajo ejecutado aquí: reemplazar el sustituto de ley de potencia elegido manualmente de la página con acústica viscotérmica completa requiere resolver ecuaciones de valor en la frontera acopladas en geometrías enrolladas. Un marco de EDPs espectrales abierto es Dedalus (Burns et al. 2020, DOI 10.1103/PhysRevResearch.2.023068, https://github.com/DedalusProject/dedalus), junto con solucionadores de capa límite de elementos finitos. No se ejecutó ningún solucionador de EDP para este folio; los conteos de citas se verificaron en Scite (Nicholson et al. 2021, DOI 10.1162/qss_a_00146).',
 'act4_deepening_es': 'Los paneles de banda ancha multirresonadores (revisados por Yang & Sheng 2017) acoplan cavidades enrolladas adyacentes cuyos campos cercanos evanescentes interactúan a través de placas frontales compartidas, desplazando las resonancias respecto a las estimaciones de una sola cavidad aislada. Los paneles de construcción prácticos también enfrentan el ensuciamiento por polvo en ranuras submilimétricas, la deriva térmica en la velocidad del sonido c_0, el flujo de conducto en incidencia rasante y las tolerancias de mecanizado en celdas de polímero o madera. Por lo tanto, cualquier geometría candidata debe probarse en un tubo de impedancia y en una sala de reverberación, en lugar de juzgarse mediante fórmulas de forma cerrada.',
 'disc_body_es': 'Basándose en Helmholtz (1863) y la teoría de tubos viscotérmicos de Stinson (1991, DOI 10.1121/1.400379), los absorbedores de espacio enrollado amortiguan tonos de baja frecuencia en espesores muy inferiores a un cuarto de longitud de onda (Yang & Sheng 2017, DOI 10.1146/annurev-matsci-070616-124032). Romero-García et al. (2016, DOI 10.1038/srep19519) demostraron que equilibrar la pérdida viscotérmica interna con la fuga de la apertura acerca la absorción por resonancia a la unidad.',
 'steps_es': [
     'Etapa 1 (Capa límite viscosa): Para aire seco cerca de 20 °C (ν = 1.516 × 10⁻⁵ m²/s), δ_v = √(2ν/ω) = √(ν/(πf)) da como resultado 0.174 mm a f = 160 Hz.',
     'Etapa 2 (Relación cuello-capa): Para r_neck = 0.65 mm y 160 Hz, r_neck/δ_v ≈ 3.74 (Womersley Wo = √2 r_neck/δ_v ≈ 5.29), donde la cizalladura de la pared amortigua el aire oscilante (Stinson 1991).',
     'Etapa 3 (Acoplamiento crítico y sustitutos): El acoplamiento crítico iguala la pérdida interna con el aire (Romero-García et al. 2016); aquí se asume que Re(Z_s/Z_0) = 1.04/(r_neck/0.65)^1.35 e Im(Z_s/Z_0) = 4.0(f/160 − 160/f) dan α = 0.9996 a 160 Hz.',
     'Etapa 4 (Concepto de multicavidad): Las matrices enrolladas emparejan cavidades desintonizadas para obtener bandas más anchas (Yang & Sheng 2017); este concepto no probado (aún no simulado aquí) esboza un rango de 125–315 Hz en una profundidad de unos 110 mm.',
 ],
 'rules_es': [
     'Este folio no probado es una explicación, no un método de diseño acústico, de HVAC o estructural; ninguna de sus estimaciones de modelo puede usarse en un edificio o conducto real.',
     'Bajo las suposiciones establecidas para aire seco a unos 20 °C (nu = 1.516e-5 m^2/s, f_0 = 160 Hz), calcula delta_v = 1000 * sqrt(nu / (pi * f)) mm (0.174 mm a 160 Hz; Wo = 5.29 para r_neck = 0.65 mm), Re(Z_s/Z_0) = 1.04 / (r_neck / 0.65)^1.35, e Im(Z_s/Z_0) = 4.0 * (f / 160 - 160 / f).',
     'Distingue el acoplamiento crítico Re(Z_s) = rho_0 * c_0, Im(Z_s) = 0 (Romero-García et al. 2016) y la teoría de tubos de Stinson (1991) de los efectos omitidos por este sustituto lineal, incluyendo las correcciones de extremo del cuello, el acoplamiento de campo cercano entre cavidades y el desprendimiento de vórtices a altos niveles de presión sonora (SPL).',
 ],
 'walkthrough_es': [
     'Experimento 1 (Ajuste casi crítico en f_0 = 160 Hz): A f = 160 Hz y r_neck = 0.65 mm, verifica que δ_v = 0.174 mm, Z_s / Z_0 = 1.04 + 0.00 i y α = 0.9996.',
     'Experimento 2 (Cuello sobreamortiguado vs. subamortiguado): A f = 160 Hz, reduce r_neck a 0.20 mm (Re Z_s / Z_0 = 5.11, α = 0.5478, sobreamortiguado) o amplíalo a 2.50 mm (Re Z_s / Z_0 = 0.17, α = 0.4942, subamortiguado).',
     'Experimento 3 (Desintonización de frecuencia): Varía la frecuencia de excitación f alejándola de los 160 Hz y observa cómo crece Im(Z_s / Z_0) mientras el punto de operación se desplaza fuera del pico de resonancia.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Columpio de parque y resonador sintonizado',
     'analogy_sub': 'Los empujones rítmicos se convierten en calor cuando la fricción del cuello equilibra la fuga de la onda.',
     'force_a_title': 'Frecuencia de excitación (f)',
     'force_a_sub': 'Tono incidente que recorre la resonancia fija de la cavidad a 160 Hz.',
     'force_b_title': 'Radio del cuello del resonador (r_neck)',
     'force_b_sub': 'Establece la resistencia de la capa límite viscosa en el sustituto del cuello asumido.',
     'threshold_title': 'Banda de acoplamiento de impedancia (α ≥ 0.90, Modelo)',
     'threshold_pass': 'Banda acoplada: α ≥ 0.90 alrededor de Z_s ≈ ρ_0 c_0 a f_0 = 160 Hz (modelo).',
     'threshold_fail': 'Desintonizada o desajustada: α < 0.90 a medida que la reactancia crece o la resistencia deriva.',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL E.03-A · NÚMERO DE WOMERSLEY Y CAPA LÍMITE',
     'body': 'El número de Womersley Wo = r_neck √(ω/ν) = √2 r_neck / δ_v compara el radio del cuello con la profundidad de penetración viscosa. Establecer ν → 0 elimina la resistencia interna bajo las suposiciones establecidas, dando |R|² = 1 y α = 0.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL E.03-B · CONCEPTO DE PANEL ILUSTRATIVO (CSI 09 84 13)',
     'body': 'Concepto no probado para un deflector ranurado sin fibras cerca de 125–315 Hz. Cualquier estimación ISO 354 o ISO 11654 requiere pruebas en sala de reverberación que aún no se han realizado aquí, y ninguno de estos números puede usarse en el diseño.',
 },
}
