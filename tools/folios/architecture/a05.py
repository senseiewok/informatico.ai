#!/usr/bin/env python3
"""Folio A.05 (ARCHITECTURE): Acoustic Sabine–Eyring Reverberation, Diffusive Coffered Vaults, and Speech Intelligibility (STI ≥ 0.68)."""
from __future__ import annotations

SLUG = 'a05'

PILLAR = 'architecture'

_SCITE_RECORD = {
    'doi': '10.1121/1.1915175',
    'fetched_on': '2026-12-23',
    'citing_publications': 254,
    'supporting': 4,
    'mentioning': 84,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index entry [observed: Scite ML citation classification, accessed 2026-12-23; '
        'Nicholson et al. 2021, DOI 10.1162/qss_a_00146] for Eyring, Reverberation Time in "Dead" '
        'Rooms (DOI 10.1121/1.1915175): 254 citing publications (distinct from 88 classified '
        'citation statements — 4 supporting, 84 mentioning, 0 contrasting — out of 98 total smart '
        "citations including 10 unclassified) and no retraction notice. Does not verify this folio's "
        'untested estimates.'
    ),
}

FOLIO = {
    'folio_id': 'A.05',
    'slug': 'a05',
    'pillar': 'architecture',
    'category_code': 'A',
    'title': 'Acoustic Sabine–Eyring Reverberation, Diffusive Coffered Vaults, and Speech Intelligibility (STI ≥ 0.68)',
    'subtitle': (
        'An architectural-acoustics explanation, not a design method: how Sabine decay, Eyring '
        'logarithmic absorption, and Schroeder prime-sequence coffers model room reverberation.'
    ),
    'date_published': '2026-11-01',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.2',
    'status_badge': 'REDATED REV 1.2',
    'primary_kernel': 'tools/folios/architecture/a05.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'colophon': {
        'identifier': 'A.05 · Architectural Acoustics · Teaching Model',
        'kernels': 'T_60,Eyring = 0.62 s (model) · Linear Surrogates: STI = 0.74, C_50 = +4.8 dB',
        'benchmarks': 'Assumed V = 2,400 m³, S = 1,075 m², α_bar = 0.44 → Eyring 0.62 s, Sabine 0.82 s',
        'bridge': 'Reverberation Decay & Phase-Grating Scattering',
    },
    'sliders': [
        {
            'label': 'Mean Acoustic Absorption Coefficient (α_bar)',
            'min': 0.12,
            'max': 0.72,
            'step': 0.02,
            'value': 0.44,
            'unit': 'α_bar = ',
        },
        {
            'label': 'Schroeder QRD Prime Modulus (p_QRD)',
            'min': 5,
            'max': 23,
            'step': 2,
            'value': 13,
            'unit': 'p = ',
        },
    ],
    'steps': [
        'Stage 1 (Early Window, cf. Bradley 1986, DOI 10.1121/1.393908): Reflections within about 50 ms '
        'aid speech; C_50 = +4.8 dB is an illustrative linear T_60 estimate.',
        'Stage 2 (Schroeder Diffusion, DOI 10.1121/1.382601): For prime p and λ_0 = c/f_0, well depths '
        'd_n = (n² mod p)·λ_0/(2p) scatter reflections.',
        'Stage 3 (Perforated Veneer, cf. Maa 1998, DOI 10.1121/1.423870): Maa models micro-perforated '
        'panels; this untested sketch assumes α_bar = 0.44.',
        'Stage 4 (Eyring Decay, DOI 10.1121/1.1915175): Assuming V = 2,400 m³ and S = 1,075 m², Eyring '
        'estimates 0.62 s (Sabine 0.82 s); STI = 0.74 is a linear estimate, not MTF (DOI 10.1121/1.384464).',
    ],
    'readouts': [
        {'label': 'Eyring Reverberation T_60 (Model)', 'value': '0.62 s (vs 1.85 s illustrative untreated)'},
        {'label': 'Speech Transmission Index (Linear Surrogate)', 'value': '0.74 (folio target ≥ 0.68)'},
        {'label': 'Early Clarity Index C_50 (Linear Surrogate)', 'value': '+4.8 dB'},
        {'label': 'Folio Targets Note (Fixed Text)', 'value': 'FIXED TEXT · ILLUSTRATIVE MODEL ESTIMATES (NOT MEASURED)'},
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE A.05-A · EYRING VS SABINE',
        'body': (
            "In absorptive rooms Sabine's formula predicts longer decay than Eyring's "
            '-S·ln(1 - α_bar) estimate (Eyring 1930, DOI 10.1121/1.1915175) in a diffuse field.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.05-B · CSI 09 84 00 CONCEPT NOTE (NOT A SPEC)',
        'body': (
            'Untested concept sketch, not a spec or real design: 0.8 mm perforated oak coffers over '
            'mineral wool (cf. Maa 1998, DOI 10.1121/1.423870); acoustic and fire ratings are not yet tested.'
        ),
    },
    'skill': {
        'filename': 'tectonic-acoustics-sabine-eyring-SKILL.md',
        'name': 'tectonic-acoustics-sabine-eyring',
        'description': (
            'Explanatory architectural-acoustics companion for Sabine and Eyring decay, Schroeder QRD '
            'diffusers, and linear clarity surrogates. Explanation only, not a design method.'
        ),
        'rules': [
            'Scope caveat (untested, not verified) — explanation only, not an architectural or '
            'room-acoustics design method; none of its numbers may be used on a real room or structure.',
            'Eyring decay and linear surrogates — under stated assumptions (V = 2,400 m^3, S = 1,075 m^2, '
            'alpha_bar = 0.44), Eyring T_60 = 0.161 V / (-S ln(1 - alpha_bar)) (DOI 10.1121/1.1915175) '
            'estimates 0.62 s (Sabine 0.82 s); STI (0.67 at 0.32 vs 0.69 at 0.34) and C_50 are linear '
            'T_60 caveats, not IEC 60268-16 or ISO 3382-1 values.',
            'Schroeder wells and fixed readout — prime-p depths d_n = (n^2 mod p) * c / (2 p f_0) follow '
            'DOI 10.1121/1.382601; Slider 2 (odd 5..23, composite 9, 15, 21) updates its p label and '
            'schematic 3D wave/lens amplitude without changing T_60, while Readout 4 is fixed text.',
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.2',
            'date': '2026-11-14',
            'summary': (
                'REV 1.2 (Redated 2026-11-14): Grounding revision. Sabine is corrected from 0.73 s to 0.82 s (same room as Eyring 0.62 s), STI 0.74 and C_50 +4.8 dB are labeled illustrative estimates, and earlier ISO 3382 rating and alarm-fatigue claims are withdrawn. Eyring and the 1979 QRD diffuser now cite DOI 10.1121/1.1915175 and DOI 10.1121/1.382601, STI cites IEC 60268-16, NC-28 is aligned, and the midnight scene is replaced by a plain account. A grounding pass on 2026-11-21 added Steeneken and Houtgast 1980, two Bradley 1986 papers, Maa 1998, Busch-Vishniac et al. 2005 and Zhu et al. 2017, and refreshed the Scite note.'
            ),
            'opus': (
                'Review: references checked by DOI in Crossref and the Scite index; Scite literature suggests '
                'that Eyring estimates shorter decay than Sabine in absorptive rooms.'
            ),
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-11-02',
            'summary': (
                'REV 1.1 (Redated 2026-11-02): Added Eyring decay T_60 = 0.62 s and an STI value with '
                'Schroeder prime QRD diffusion and a portable companion skill.'
            ),
            'opus': (
                "Cross-model check of the model text (Gemini 4 Argon + Qwen 3.8 27B). Its earlier 'verified' "
                'and ISO 3382 compliance wording is withdrawn in REV 1.2: nothing was measured.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-01',
            'summary': (
                'REV 1.0 (Published 2026-11-01): Initial 5-Act monograph on Sabine-Eyring reverberation, '
                'Schroeder QRD timber vaults, and clinical speech intelligibility.'
            ),
            'opus': (
                "Cross-model check of the model text (Gemini 4 Argon + Qwen 3.8 27B). Its earlier 'verified' "
                'wording is withdrawn in REV 1.2.'
            ),
        },
    ],
    'governing_law': 'T_60 = 0.161V / [−S ln(1−α)] · STI = 0.74',
    'governing_law_latex': r"T_{60} = \frac{0.161\,V}{-S\ln(1 - \alpha)}, \\ \mathrm{STI} = 0.74",
    'volume': 3,
    'volume_code': 'VOL. 03',
    'reading_time': '8 MIN READ',
    'word_count': '2,100 WORDS',
    'scite': dict(_SCITE_RECORD),
}

LONGFORM_DATA = {
    'reading_time': '8 MIN READ',
    'word_count': '2,100 WORDS',
    'scite': dict(_SCITE_RECORD),
    'why_it_matters': (
        'Listening in an echoey room feels like reading through fogged glasses: early reflections may '
        'support each syllable while late echoes blur consonants, though background noise also limits speech.'
    ),
    'act1_title': "Act I — Wallace Sabine's Cushions at Harvard and Reverberant Speech",
    'act1_dropcap': (
        'Harvard University opened its Fogg Art Museum in 1895 with a semicircular lecture room where '
        'spoken lectures echoed and blurred. The university asked Wallace Clement Sabine, a young physics '
        'instructor, to learn why listeners struggled to follow a speaker. As his 1922 Collected Papers on '
        'Acoustics recount, Sabine sounded an organ pipe, shut off the wind, and timed how long the tone '
        'lingered. He repeated that timing at night while helpers carried upholstered seat cushions into '
        'the room from a neighboring hall. Adding cushions shortened the audible ring step by step, '
        'linking room volume and soft surface absorption to sound decay. Later acousticians asked how '
        'stepped ceilings could scatter sound rather than focus sharp echoes. This folio is an acoustic '
        'explanation, not an architectural or room-acoustics design method, and none of its numbers may be '
        'used on a real room or structure.'
    ),
    'act1_plain_bridge': (
        'Anyone who has tried to talk inside a tiled bathroom or a crowded cafeteria knows how tiring '
        'lingering sound can be. Hard walls, ceilings, and floors bounce a voice back and forth across the '
        'room. Loud vowels keep ringing in the air and may cover up the quiet consonants of the next word. '
        'In busy wards, classrooms, and public halls, both lingering echo and background noise could make '
        'ordinary conversation hard to follow. Room acoustics softens that blur in two distinct ways. '
        'Porous wall and ceiling linings soak up sound energy so echoes fade sooner. Stepped wooden '
        'recesses scatter reflections across wide angles instead of focusing harsh bounce. This untested '
        'teaching page estimates decay from average absorption and plots illustrative clarity surrogates. '
        'It is an explanation, not a design method, and none of its numbers may be used on a real room or structure.'
    ),
    'act1_body': (
        'Sabine linked decay time to volume and absorption. In 1930 Carl F. Eyring derived a logarithmic '
        'estimate for absorptive rooms (DOI 10.1121/1.1915175; Scite index, Nicholson et al. 2021, DOI '
        '10.1162/qss_a_00146). Manfred Schroeder proposed maximum-length diffusers in 1975 (DOI '
        '10.1121/1.380425) and prime quadratic-residue wells in 1979 (DOI 10.1121/1.382601). Steeneken and '
        'Houtgast defined STI in 1980 (DOI 10.1121/1.384464, IEC 60268-16); ISO 3382-1 covers measurements. '
        'A reader could simulate waves in FEniCS/dolfinx (https://github.com/FEniCS/dolfinx, DOI '
        '10.1145/3524456) or check residues in mathlib4 (DOI 10.1145/3372885.3373824); neither simulation ran here.'
    ),
    'act1_stakes': (
        'Hard plaster, glass, and terrazzo keep rooms reflective, while ward noise measured at Johns '
        'Hopkins Hospital by Busch-Vishniac et al. (2005, DOI 10.1121/1.2118327) may add masking. Bradley '
        '(1986, DOI 10.1121/1.393907; DOI 10.1121/1.393908) found that room speech scores track early-to-late '
        'ratios combined with signal-to-noise ratio. Heavy foam might deaden speech, whereas bare vaults '
        'focus echoes.'
    ),
    'pullquote': (
        'Reverberation is not only an aesthetic matter: when sound lingers, one syllable can mask the next '
        'and speech becomes harder to follow.'
    ),
    'chronology': [
        (
            '1895–1900',
            'Wallace Clement Sabine measures the Fogg lecture room at Harvard, formulates his inverse '
            'reverberation law, and advises on Boston Symphony Hall (Sabine 1922).',
        ),
        (
            '1930',
            'Carl F. Eyring derives a logarithmic reverberation formula for absorptive rooms '
            '(DOI 10.1121/1.1915175).',
        ),
        (
            '1979–1980',
            'Manfred R. Schroeder proposes prime quadratic-residue ceilings (DOI 10.1121/1.382601); '
            'Steeneken and Houtgast formulate the Speech Transmission Index (DOI 10.1121/1.384464).',
        ),
        (
            '1986',
            'John S. Bradley relates early-to-late ratios and noise to speech intelligibility '
            '(DOI 10.1121/1.393907).',
        ),
    ],
    'act2_title': 'Act II — Eyring Decay & Linear Clarity Surrogates',
    'act2_analogy': (
        'Listening in an echoey hall feels like reading fine print through a smudged lens. Early '
        'reflections sharpen each syllable, whereas late echoes smear consonants. Diffusers and porous '
        'linings may clear part of that blur. Where the analogy stops: sound unfolds over time, and '
        'background noise might still mask speech after echoes fade.'
    ),
    'act2_plain_primer': (
        'Mean Acoustic Absorption Coefficient runs from 0.12 to 0.72 in steps of 0.02 around 0.44. '
        'Raising it shortens estimated Eyring decay time, deepens the schematic 3D wells, and lifts '
        'two linear clarity estimates (bounded from 0.42 to 0.88, crossing 0.68 between 0.32 and 0.34). '
        'Schroeder QRD Prime Modulus steps through odd integers 5 to 23, including composite 9, 15, and 21. '
        'Moving it updates its label and schematic 3D wave amplitude without altering decay time, while '
        'Readout 4 stays fixed text.'
    ),
    'distill_diagram': {
        'analogy_title': 'Smudged Lens vs Clear Early Sound',
        'analogy_sub': 'Early reflections support speech; late reverberation blurs consonants',
        'force_a_title': 'Mean Absorption (α_bar)',
        'force_a_sub': 'Sweeps 0.12 to 0.72; lowers Eyring T_60 and shifts linear surrogates',
        'force_b_title': 'Odd Modulus Slider (p)',
        'force_b_sub': 'Steps 5 to 23; scales schematic 3D wave amplitude only (T_60 unchanged)',
        'threshold_title': 'Illustrative Model Surrogate (Not for Design)',
        'threshold_pass': 'Model surrogate ≥ 0.68 from α_bar = 0.34 upward (0.69 vs 0.67 at 0.32)',
        'threshold_fail': 'Model surrogate < 0.68 for α_bar ≤ 0.32; noise unmodeled',
    },
    'act2_intuition': (
        'Under stated assumptions (V = 2,400 m³, about S = 1,075 m², alpha_bar = 0.44), Eyring '
        'T_60 = 0.161 · V / [−S · ln(1 − alpha_bar)] (DOI 10.1121/1.1915175) estimates 0.6199 s (0.62 s), '
        'below Sabine 0.8169 s (0.82 s). For prime p, Schroeder depths d_n = (c / [2 f_0 p]) · (n² mod p) '
        'give a flat discrete Fourier power spectrum (DOI 10.1121/1.382601). Widget STI = clamp(0.74 − '
        '0.22 · [T_60 − 0.62], 0.42, 0.88) and C_50 = 4.8 − 6.5 · (T_60 − 0.62) are linear T_60 estimates, '
        'not Steeneken–Houtgast MTF (DOI 10.1121/1.384464) or Bradley predictors (DOI 10.1121/1.393907).'
    ),
    'act2_deepening': (
        'As alpha_bar nears one in Eyring, estimated decay approaches zero (DOI 10.1121/1.1915175). Prime-p '
        'Schroeder wells act as a phase grating over [f_0, (p − 1) f_0] (DOI 10.1121/1.382601); composite '
        'odd stops (9, 15, 21) do not. Maa (1998, DOI 10.1121/1.423870) analyzed micro-perforated absorbers; '
        'this untested sketch assumes approximately alpha_bar = 0.44.'
    ),
    'walkthrough': [
        'Experiment 1 (Sabine vs. Eyring): At alpha_bar = 0.44 (V = 2,400 m³, S = 1,075 m²), compare '
        'Eyring 0.62 s (0.6199 s) with Sabine 0.82 s (0.8169 s).',
        'Experiment 2 (0.32 vs. 0.34 Step & Slider 2): Step alpha_bar from 0.32 (0.93 s, STI 0.67, alert) '
        'to 0.34 (0.87 s, STI 0.69); move p (5–23) to scale schematic 3D wave amplitude without changing T_60.',
        'Experiment 3 (Fixed Readout 4 & Noise): Observe that Readout 4 stays fixed text; real rooms also depend '
        'on noise (Bradley 1986, DOI 10.1121/1.393908).',
    ],
    'act4_title': 'Act IV — Wave Solvers, Metasurface Diffusers & Model Limits',
    'act4_human_ai': (
        'A designer could simulate room waves in FEniCS/dolfinx (https://github.com/FEniCS/dolfinx, DOI '
        '10.1145/3524456) and check residues in leanprover-community/mathlib4 (DOI 10.1145/3372885.3373824) '
        'before ISO 3382-1 testing. Neither simulation was run here.'
    ),
    'act4_deepening': (
        'Zhu et al. (2017, DOI 10.1103/PhysRevX.7.021034) reported an ultrathin metasurface Schroeder '
        'diffuser about an order of magnitude thinner than conventional wells. Whether tunable coffers could '
        'shift a room between about 0.5 s and 1.8 s is an untested question not verified here.'
    ),
    'sources': [
        'Sabine, W. C. (1922). Collected Papers on Acoustics. Harvard University Press.',
        'Eyring, C. F. (1930). Reverberation time in "dead" rooms. J. Acoust. Soc. Am., 1(2A), 217–241. '
        'DOI: 10.1121/1.1915175.',
        'Schroeder, M. R. (1975). Diffuse sound reflection by maximum-length sequences. J. Acoust. Soc. Am., '
        '57(1), 149–150. DOI: 10.1121/1.380425.',
        'Schroeder, M. R. (1979). Binaural dissimilarity and optimum ceilings for concert halls: More lateral '
        'sound diffusion. J. Acoust. Soc. Am., 65(4), 958–963. DOI: 10.1121/1.382601.',
        'Steeneken, H. J. M., & Houtgast, T. (1980). A physical method for measuring speech-transmission quality. '
        'J. Acoust. Soc. Am., 67(1), 318–326. DOI: 10.1121/1.384464.',
        'Bradley, J. S. (1986). Predictors of speech intelligibility in rooms. J. Acoust. Soc. Am., 80(3), '
        '837–845. DOI: 10.1121/1.393907.',
        'Bradley, J. S. (1986). Speech intelligibility studies in classrooms. J. Acoust. Soc. Am., 80(3), '
        '846–854. DOI: 10.1121/1.393908.',
        'Maa, D.-Y. (1998). Potential of microperforated panel absorber. J. Acoust. Soc. Am., 104(5), '
        '2861–2866. DOI: 10.1121/1.423870.',
        'Busch-Vishniac, I. J., et al. (2005). Noise levels in Johns Hopkins Hospital. J. Acoust. Soc. Am., '
        '118(6), 3629–3645. DOI: 10.1121/1.2118327.',
        'Zhu, Y., Fan, X., Liang, B., Cheng, J., & Jing, Y. (2017). Ultrathin acoustic metasurface-based '
        'Schroeder diffuser. Phys. Rev. X, 7(2), 021034. DOI: 10.1103/PhysRevX.7.021034.',
        'ISO 3382-1:2009 & IEC 60268-16; named as context only (STI >= 0.68 and NC-28 are folio caveats).',
        'The mathlib Community (2020). The Lean mathematical library. Proc. CPP, 367–381. '
        'DOI: 10.1145/3372885.3373824.',
        'Scroggs, M. W., Dokken, J. S., Richardson, C. N., & Wells, G. N. (2022). DOF maps on polyhedral meshes '
        '(FEniCS/dolfinx, https://github.com/FEniCS/dolfinx). ACM Trans. Math. Softw., 48(2), 18:1–18:23. '
        'DOI: 10.1145/3524456.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations '
        'and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, '
        '2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-labelledby="tp-a05-svg-title">\n'
        '            <title id="tp-a05-svg-title">Eyring decay schematic (illustration, not measured)</title>\n'
        '            <line x1="60" y1="184" x2="620" y2="184" stroke="currentColor" stroke-opacity="0.4"/>\n'
        '            <line x1="60" y1="24" x2="60" y2="184" stroke="currentColor" stroke-opacity="0.4"/>\n'
        '            <path data-custom-curve="1" d="M 60 36 L 560 182" fill="none" stroke="var(--tp-minium)" stroke-width="2" '
        'stroke-dasharray="5,4"/>\n'
        '            <path id="tp-svg-stage-1" data-custom-curve="1" d="M 60 36 L 365 182" fill="none" stroke="var(--tp-verdigris)" stroke-width="3"/>\n'
        '            <rect x="60" y="36" width="110" height="148" fill="var(--tp-prussian)" fill-opacity="0.12"/>\n'
        '            <text x="68" y="56" font-size="12" fill="var(--tp-prussian)">Early (0–50 ms)</text>\n'
        '            <text x="68" y="76" font-size="12" fill="var(--tp-prussian)">C_50 +4.8 dB (illus.)</text>\n'
        '            <text x="395" y="96" font-size="12" fill="var(--tp-minium)">Untreated ref: 1.85 s</text>\n'
        '            <text id="tp-a05-eyring-label" x="305" y="142" font-size="12" fill="var(--tp-verdigris)">Eyring: 0.62 s · STI 0.74 (illus.)</text>\n'
        '            <text x="175" y="206" font-size="12" fill="currentColor">Schematic Decay (ms) · Model Only (Not Measured)</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': 'White acoustic diffuser panel of square wells in stepped depths with cool teal shading in the deep recesses.',
    'caption': (
        'Conceptual Vision Plate A.05-V (Imagining What It Would Look Like) · AI-generated illustration of a '
        'white stepped square-well acoustic diffuser panel: a loose, futuristic picture of prime-sequence '
        'sound scattering. It is not an acoustic chamber measurement.'
    ),
}

DISPATCH = {
    'kicker': 'ACOUSTIC TEACHING DISPATCH · EYRING DECAY & SCHROEDER DIFFUSERS',
    'headline': 'Eyring Decay & Schroeder Diffuser Geometry: An Explanatory Room Model',
    'body': (
        "Pairing Eyring's formula (DOI 10.1121/1.1915175) with Schroeder diffuser geometry "
        '(DOI 10.1121/1.382601), this folio models an assumed 2,400 m³ room (T_60 = 0.62 s, clamped linear '
        'STI estimate 0.74) beside metasurface diffusers (Zhu et al. 2017, DOI 10.1103/PhysRevX.7.021034). '
        'Explanation only, not a design method; no room was measured.'
    ),
}

META_3D = (
    'Schematic Period-7 Diffuser Vault (Illustration, Not Solved from d_n)',
    'X / Z: 11 Stepped Strips (mod 7) · Y: Uncalibrated Depth (α_bar) & Wave Ripple (p)',
)

ES_TRANSLATION = {
    'title_es': (
        'Reverberación Acústica de Sabine–Eyring, Bóvedas Difusoras de Residuo Cuadrático y Claridad del Habla '
        '(STI ≥ 0.68)'
    ),
    'subtitle_es': (
        'Explicación de acústica arquitectónica, no un método de diseño: cómo la ley de Sabine, la '
        'absorción logarítmica de Eyring y los casetones primos de Schroeder modelan la reverberación.'
    ),
    'act1_title_es': 'Acto I — Los cojines de Wallace Sabine en Harvard y el habla reverberante',
    'why_es': (
        'Escuchar en una sala con eco es como leer con lentes empañados: los reflejos tempranos apoyan cada '
        'sílaba y los tardíos la vuelven borrosa, aunque el ruido de fondo también limita el habla.'
    ),
    'plain_es': (
        'Conversar en un baño con azulejos o en una cafetería llena cansa pronto cuando el sonido tarda en '
        'apagarse. Los muros, pisos y techos duros hacen rebotar la voz de un lado a otro. Las vocales '
        'fuertes siguen sonando y pueden tapar las consonantes suaves que vienen después. En hospitales, '
        'aulas y salas públicas, tanto el eco largo como el ruido de fondo dificultan seguir una plática '
        'cotidiana. La acústica arquitectónica atiende ese problema por dos vías complementarias. Los forros '
        'porosos absorben energía sonora para que el eco caiga antes, mientras los casetones escalonados de '
        'madera dispersan los rebotes. Esta página didáctica estima el decaimiento a partir de la absorción '
        'media y traza sustitutos lineales ilustrativos de claridad. Es una explicación, no un método de '
        'diseño arquitectónico ni acústico, y ninguna de sus cifras puede usarse en una sala ni estructura real.'
    ),
    'deep_es': '',
    'act1_dropcap_es': (
        'La Universidad de Harvard inauguró su Museo de Arte Fogg en 1895 con un aula semicircular donde '
        'las conferencias resonaban y se confundían. La universidad pidió a Wallace Clement Sabine, joven '
        'instructor de física, averiguar por qué costaba seguir la voz. Según sus Collected Papers on '
        'Acoustics de 1922, Sabine hizo sonar un tubo de órgano, cortó el aire y cronometró cuánto tardaba '
        'en apagarse el tono. Repitió esa medición de noche mientras traían cojines de un auditorio vecino. '
        'Añadir cojines acortó el decaimiento paso a paso, vinculando volumen y absorción con la caída del '
        'sonido. Más tarde, los especialistas en acústica se preguntaron cómo un techo escalonado podría '
        'dispersar el sonido en lugar de concentrar ecos marcados. Este folio es una '
        'explicación acústica, no un método de diseño arquitectónico ni acústico, y ninguna de sus cifras '
        'puede usarse en una sala ni estructura real.'
    ),
    'act1_body_es': (
        'Sabine vinculó reverberación con volumen y absorción. En 1930 Carl F. Eyring formuló una estimación '
        'logarítmica (DOI 10.1121/1.1915175; Scite, Nicholson et al. 2021, DOI 10.1162/qss_a_00146). '
        'Manfred Schroeder propuso difusores en 1975 (DOI 10.1121/1.380425) y pozos primos en 1979 (DOI '
        '10.1121/1.382601). Steeneken y Houtgast definieron el STI en 1980 (DOI 10.1121/1.384464, IEC '
        '60268-16); ISO 3382-1 cubre mediciones. FEniCS/dolfinx (https://github.com/FEniCS/dolfinx, DOI '
        '10.1145/3524456) o mathlib4 (DOI 10.1145/3372885.3373824) podrían simular ondas o residuos; '
        'ninguna simulación corrió aquí.'
    ),
    'act1_stakes_es': (
        'El yeso, el vidrio y el terrazo dejan salas reflectantes, mientras el ruido hospitalario medido en '
        'Johns Hopkins por Busch-Vishniac et al. (2005, DOI 10.1121/1.2118327) puede añadir enmascaramiento. '
        'Bradley (1986, DOI 10.1121/1.393907; DOI 10.1121/1.393908) relacionó claridad con energía '
        'temprana-tardía y señal-ruido. Demasiada espuma apaga la voz y una bóveda desnuda concentra ecos.'
    ),
    'pullquote_es': (
        'La reverberación no es solo una cuestión estética: cuando el sonido persiste, una sílaba puede '
        'enmascarar a la siguiente y el habla se vuelve más difícil de seguir.'
    ),
    'act2_analogy_es': (
        'Escuchar en un salón con eco se parece a leer letra pequeña con una lupa manchada. Los reflejos '
        'tempranos apoyan cada sílaba, mientras los ecos tardíos mezclan consonantes. Difusores y forros '
        'porosos reducen parte de esa borrosidad. Donde termina la analogía: el sonido transcurre en el '
        'tiempo y el ruido de fondo puede seguir tapando la voz.'
    ),
    'act2_plain_primer_es': (
        'El Coeficiente de Absorción Acústica Promedio va de 0.12 a 0.72 en pasos de 0.02 desde 0.44. '
        'Subirlo acorta el tiempo de caída de Eyring, profundiza los pozos 3D esquemáticos y mueve dos '
        'sustitutos lineales de claridad (acotados de 0.42 a 0.88, cruzando 0.68 entre 0.32 y 0.34). '
        'El Módulo Primo QRD de Schroeder recorre impares de 5 a 23, incluidos los compuestos 9, 15 y 21. '
        'Moverlo cambia su etiqueta y la onda esquemática 3D sin alterar el decaimiento, mientras la '
        'Lectura 4 muestra texto fijo.'
    ),
    'act2_intuition_es': (
        'Con V = 2,400 m³, S = 1,075 m² y alpha_bar = 0.44 supuestos, Eyring T_60 = 0.161 · V / [−S · '
        'ln(1 − alpha_bar)] (DOI 10.1121/1.1915175) da 0.6199 s (0.62 s), menor que Sabine 0.8169 s '
        '(0.82 s). Para p primo, d_n = (c / [2 f_0 p]) · (n² mod p) da espectro plano (DOI 10.1121/1.382601). '
        'STI = clamp(0.74 − 0.22 · [T_60 − 0.62], 0.42, 0.88) y C_50 = 4.8 − 6.5 · (T_60 − 0.62) son '
        'sustitutos lineales, no valores MTF (DOI 10.1121/1.384464) ni de Bradley (DOI 10.1121/1.393907).'
    ),
    'act2_deepening_es': (
        'Al acercarse alpha_bar a uno en Eyring, el decaimiento tiende a cero (DOI 10.1121/1.1915175). '
        'Para p primo, el difusor actúa sobre [f_0, (p − 1) f_0] (DOI 10.1121/1.382601); los impares '
        'compuestos (9, 15, 21) no. Maa (1998, DOI 10.1121/1.423870) analizó paneles microperforados; '
        'este bosquejo no probado supone alpha_bar = 0.44.'
    ),
    'act4_human_ai_es': (
        'Podrían simularse ondas en FEniCS/dolfinx (https://github.com/FEniCS/dolfinx, DOI 10.1145/3524456) '
        'y revisarse residuos en mathlib4 (DOI 10.1145/3372885.3373824) antes de medir según ISO 3382-1. '
        'Ninguna simulación se ejecutó aquí.'
    ),
    'act4_deepening_es': (
        'Zhu et al. (2017, DOI 10.1103/PhysRevX.7.021034) reportaron un difusor planar ultradelgado de '
        'metasuperficie. Si casetones ajustables podrían mover una sala entre 0.5 s y 1.8 s sigue abierto.'
    ),
    'disc_body_es': (
        'Combinando Eyring (DOI 10.1121/1.1915175) con difusores de Schroeder (DOI 10.1121/1.382601), este '
        'folio modela un salón supuesto de 2,400 m³ (T_60 = 0.62 s, STI lineal 0.74) junto a metasuperficies '
        '(Zhu et al. 2017, DOI 10.1103/PhysRevX.7.021034). Explicación, no diseño; nada fue medido.'
    ),
    'steps_es': [
        'Etapa 1 (Ventana temprana, cf. Bradley 1986, DOI 10.1121/1.393908): Reflejos en ~50 ms apoyan la '
        'voz; C_50 = +4.8 dB es un sustituto lineal.',
        'Etapa 2 (Difusión de Schroeder, DOI 10.1121/1.382601): Para primo p y λ_0 = c/f_0, pozos '
        'd_n = (n² mod p)·λ_0/(2p) dispersan sonido.',
        'Etapa 3 (Chapa perforada, cf. Maa 1998, DOI 10.1121/1.423870): Maa modela paneles microperforados; '
        'este bosquejo no probado supone α_bar = 0.44.',
        'Etapa 4 (Decaimiento de Eyring, DOI 10.1121/1.1915175): Con V = 2,400 m³ y S = 1,075 m² supuestos, '
        'Eyring da 0.62 s (Sabine 0.82 s); STI = 0.74 es sustituto lineal, no MTF (DOI 10.1121/1.384464).',
    ],
    'rules_es': [
        'Alcance explicativo (no probado) — explicación didáctica, no método de diseño arquitectónico ni '
        'acústico; ninguna cifra puede usarse en una sala ni estructura real.',
        'Eyring y sustitutos lineales — con V = 2,400 m³, S = 1,075 m² y alpha_bar = 0.44 supuestos, '
        'Eyring (DOI 10.1121/1.1915175) da 0.62 s (Sabine 0.82 s); STI (0.67 en 0.32 vs 0.69 en 0.34) y '
        'C_50 son sustitutos lineales, no valores IEC 60268-16 ni ISO 3382-1.',
        'Pozos de Schroeder y lectura fija — para p primo, d_n sigue DOI 10.1121/1.382601; el Deslizador 2 '
        '(impares 5..23, compuestos 9, 15, 21) cambia su etiqueta p y la amplitud esquemática 3D/lentes sin '
        'alterar T_60, y la Lectura 4 es fija.',
    ],
    'walkthrough_es': [
        'Experimento 1 (Sabine vs. Eyring): En alpha_bar = 0.44 (V = 2,400 m³, S = 1,075 m²), compara '
        'Eyring 0.62 s (0.6199 s) frente a Sabine 0.82 s (0.8169 s).',
        'Experimento 2 (Paso 0.32 a 0.34 y p): Pasa alpha_bar de 0.32 (0.93 s, STI 0.67, alerta) a 0.34 '
        '(0.87 s, STI 0.69); mueve p (5–23) para escalar la onda esquemática 3D sin cambiar T_60.',
        'Experimento 3 (Lectura 4 fija y ruido): La Lectura 4 permanece fija; las salas reales dependen '
        'también del ruido (Bradley 1986, DOI 10.1121/1.393908).',
    ],
    'distill_diagram_es': {
        'analogy_title': 'Lupa manchada vs sonido temprano claro',
        'analogy_sub': 'Las reflexiones tempranas apoyan la voz; el eco tardío mezcla consonantes',
        'force_a_title': 'Absorción media (α_bar)',
        'force_a_sub': 'Rango 0.12 a 0.72; reduce T_60 de Eyring y mueve sustitutos lineales',
        'force_b_title': 'Deslizador impar (p)',
        'force_b_sub': 'Pasos 5 a 23; escala amplitud esquemática 3D sin cambiar T_60',
        'threshold_title': 'Sustituto del modelo (No para diseño)',
        'threshold_pass': 'Sustituto ≥ 0.68 desde α_bar = 0.34 (0.69 frente a 0.67 en 0.32)',
        'threshold_fail': 'Sustituto < 0.68 para α_bar ≤ 0.32; ruido no modelado',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA A.05-A · EYRING VS SABINE',
        'body': (
            'En salas absorbentes, Sabine predice un decaimiento más largo que la estimación '
            '-S·ln(1 - α_bar) de Eyring (Eyring 1930, DOI 10.1121/1.1915175) en campo difuso.'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA A.05-B · NOTA CONCEPTUAL CSI 09 84 00 (NO ES ESPECIFICACIÓN)',
        'body': (
            'Bosquejo conceptual no probado, no especificación ni diseño real: casetones de roble '
            'perforado de 0.8 mm sobre lana mineral (cf. Maa 1998, DOI 10.1121/1.423870), sin ensayo aún.'
        ),
    },
}
