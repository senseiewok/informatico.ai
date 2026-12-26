#!/usr/bin/env python3
"""Folio E.12 (ENGINEERING): Silicon-to-Grid Safety: Control Barrier Functions, Firefly-Synchronized Renewable Grids & the Case for a Verified Relay Processor."""
from __future__ import annotations

SLUG = 'e12'

PILLAR = 'engineering'

_SCITE_RECORD = {
    'doi': '10.1109/TAC.2016.2638961',
    'fetched_on': '2026-12-01',
    'citing_publications': 3626,
    'supporting': 8,
    'mentioning': 2523,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index (observed: Scite ML classification, 2026-12-01; Nicholson et al. 2021, '
        'DOI 10.1162/qss_a_00146) for Ames, Xu, Grizzle & Tabuada 2017 '
        '(DOI 10.1109/TAC.2016.2638961): 3,626 citing publications (statement tallies: '
        '8 supporting, 2,523 mentioning, 0 contrasting) and no retraction notice. '
        'These counts describe that 2017 paper, not this untested model.'
    ),
}

_DROPCAP = (
    'Along tidal rivers in Southeast Asia, mangrove trees full of fireflies flash together at dusk without any '
    'conductor. A continental power grid has to hold a shared rhythm too, near sixty cycles per second. What '
    'keeps that rhythm steady when a generator suddenly drops out, and part of the power comes from sources with '
    'nothing that spins? In 1968, John and Elisabeth Buck studied how neighboring fireflies adjust their timing '
    'to reach one shared rhythm. In 1975, Yoshiki Kuramoto wrote a compact model showing how coupled oscillators '
    'lock into step. For a century, heavy spinning steel turbines inside steam and water plants steadied the '
    "grid's frequency. Solar panels and batteries supply clean power without spinning metal, so a sudden "
    'generator loss moves the frequency faster. Software can make battery converters mimic rotating machines and '
    'guard safe frequency bounds, provided the underlying computer chip behaves as specified. This folio is an '
    'explanation, not a power-grid, inverter, or protection-relay design method, and none of its assumed model '
    'numbers may be used on a real power system or structure.'
)

_PLAIN_BRIDGE = (
    'Picture a continental power grid as a giant tandem bicycle pedaled by thousands of '
    'generators together. Heavy steam and water turbines once acted like massive flywheels that '
    'kept the pedals turning smoothly uphill. Solar panels and batteries have no spinning '
    'flywheels. When lightning trips a major power line on a hot afternoon, a light grid loses '
    'speed quickly. To keep the lights on, electrical engineers program battery inverters to '
    'behave like spinning machines and to fall into step with each other, creating synthetic '
    'momentum out of digital control. Control software can still issue an unsafe command. '
    'Engineers can therefore add a mathematical safety filter that nudges risky commands back '
    'inside safe limits. Because that filter runs on a computer chip, researchers also check '
    'small processor designs with proof software. Every number on this page comes from a '
    'simplified teaching model, not a real grid.'
)

FOLIO = {
    'folio_id': 'E.12',
    'slug': 'e12',
    'pillar': 'engineering',
    'category_code': 'E',
    'parent_folios': ['E.06', 'P.02', 'M.07'],
    'lineage_mode': (
        'SYNTHESIS · Synthesizes E.06 Infrastructure Resilience, P.02 Kuramoto Synchronization '
        '& M.07 Optimal Control'
    ),
    'title': (
        'Silicon-to-Grid Safety: Control Barrier Functions, Firefly-Synchronized Renewable Grids '
        '& the Case for a Verified Relay Processor'
    ),
    'subtitle': (
        "An explanation, not a grid or relay design method (Folios E.06, P.02, M.07): virtual "
        "synchronous inverters, Control Barrier Functions, and RISC-V Coq precedents."
    ),
    'date_published': '2026-11-07',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.1',
    'status_badge': 'SILICON-TO-GRID · REV 1.1',
    'primary_kernel': 'tools/folios/engineering/e12.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'governing_law': 'sup_u [L_f h(x) + L_g h(x) u] ≥ −α(h(x)) · M dΔω/dt + D Δω = P_m − P_e',
    'governing_law_latex': r"\sup_u \left[L_f h(x) + L_g h(x) u\right] \ge -\alpha(h(x)), \\ M\frac{d\Delta\omega}{dt} + D\Delta\omega = P_m - P_e",
    'colophon': {
        'identifier': 'E.12 · RISC-V & Grid Control Barrier Functions',
        'kernels': 'CBF h(x) ≥ 0 (Ames et al. 2017) · Swing Equation · Coq (Rocq) RV32I',
        'benchmarks': 'Model (240 Euler steps): RoCoF 0.42 Hz/s · nadir 59.82 Hz (+0.72 Hz; relay proof assumed)',
        'bridge': 'Synthesizes E.06/P.02/M.07 · Firefly Phase-Locking ↔ Grid-Forming Inverters',
    },
    'sliders': [
        {
            'label': 'Virtual Synchronous Inertia Constant (H_virt)',
            'min': 1.0,
            'max': 8.0,
            'step': 0.2,
            'value': 4.8,
            'unit': ' s',
        },
        {
            'label': 'CBF Barrier Rate (α_CBF)',
            'min': 0.5,
            'max': 5.0,
            'step': 0.1,
            'value': 2.4,
            'unit': ' s⁻¹',
        },
    ],
    'steps': [
        (
            'Stage 1 (Oscillator Coupling, Continuing P.02): Inverters couple phase angles via '
            'M d²θ_i/dt² + D dθ_i/dt = P_i − ∑ K_ij sin(θ_i − θ_j), studied in lossless/overdamped '
            'network models by Dörfler et al. (2013, DOI 10.1073/pnas.1212134110); fireflies are '
            'an analogy, not the same equation.'
        ),
        (
            'Stage 2 (Synthetic Inertia): With f_0 = 60 Hz and ΔP = 1.2 GW on S_base = 125/7 ≈ '
            '17.86 GW (Zhong & Weiss 2011, DOI 10.1109/TIE.2010.2048839), RoCoF_0 = 2.016 / H_virt '
            'is 0.42 Hz/s at 4.8 s and stays below 0.50 Hz/s only for H_virt > 4.032 s (4.2 s step).'
        ),
        (
            'Stage 3 (CBF-QP Filter, Continuing M.07): Enforcing L_f h(x) + L_g h(x) u ≥ −α(h(x)) '
            'keeps the modeled state in h(x) ≥ 0 while the QP stays feasible with headroom '
            '(Ames et al. 2017, DOI 10.1109/TAC.2016.2638961).'
        ),
        (
            'Stage 4 (Assumed Silicon Layer): Kami (DOI 10.1145/3110268) and Erbsen et al. '
            '(DOI 10.1145/3453483.3454065) verify base-integer RV32I systems in Coq (Rocq); a '
            'verified protection-relay processor here is assumed, not shown.'
        ),
    ],
    'readouts': [
        {'label': 'Grid Frequency Nadir (f_min)', 'value': '59.82 Hz (model value)'},
        {'label': 'Initial RoCoF Before Filter', 'value': '0.42 Hz/s (< 0.50 model limit)'},
        {'label': 'CBF Barrier Margin h(x)', 'value': '+0.72 Hz above 59.1 Hz trip (model)'},
        {'label': 'CBF Filter State', 'value': 'IDLE · constraint slack (model)'},
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE E.12-A · CROSS-FIELD ANALOGY · FIREFLIES FLASHING AS ONE',
        'body': (
            'Turbines steadied 60 Hz grids with spinning steel; grid-forming inverters mimic a '
            'rotating machine and fall into step with neighbors like riverside fireflies. '
            'PyPSA/PyPSA (DOI 10.5334/jors.188) models dispatch networks, not this reduced ODE.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE E.12-B · VERIFIED HARDWARE · CHECKED PRECEDENTS VS. OPEN GAP',
        'body': (
            'Kami (DOI 10.1145/3110268) verifies base-integer RISC-V cores in Coq (Rocq), and '
            'Erbsen et al. (2021, DOI 10.1145/3453483.3454065) verify an embedded RV32I stack. '
            'Neither includes a floating-point QP solver or substation relay.'
        ),
    },
    'skill': {
        'filename': 'verified-riscv-cbf-grid-sync-SKILL.md',
        'name': 'verified-riscv-cbf-grid-sync',
        'description': (
            'Explanatory companion for Virtual Synchronous Machine (VSM) inverters, Control '
            'Barrier Function (CBF-QP) filters, and Coq (Rocq) RISC-V precedents; explanation '
            'only, not a grid or relay design method.'
        ),
        'rules': [
            (
                'This folio is an explanation, not a power-grid, inverter, or protection-relay '
                'design method; none of its assumed model numbers may be used on a real power '
                'system or structure.'
            ),
            (
                'Assuming f_0 = 60 Hz, Delta_P = 1.2 GW, S_base = 125/7 ≈ 17.86 GW '
                '(K = f_0 * Delta_P / (2 * S_base) = 2.016 Hz, RoCoF_0 = K / H_virt), ramp '
                'T_d = 6/7 s, 240 Euler steps, and f_trip = 59.1 Hz, integrate '
                'df/dt = max(-RoCoF_0 * (1 - t/T_d), -alpha_CBF * (f - 59.1)); RoCoF_0 < 0.50 Hz/s '
                'requires H_virt > 4.032 s (4.2 s step).'
            ),
            (
                'Treat relay silicon verification as an unbuilt assumption; cite Kami '
                '(DOI 10.1145/3110268) and Erbsen et al. 2021 (DOI 10.1145/3453483.3454065) '
                'strictly for base-integer RV32I Coq (Rocq) proofs, never as a verified grid relay.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.1',
            'date': '2026-11-14',
            'summary': (
                'REV 1.1 (Redated 2026-11-14): Grounding revision. Withdraws an unsourced '
                '180-million-line RISC-V proof claim from REV 1.0, cites Kami (DOI 10.1145/3110268) '
                'and Erbsen et al. 2021 (DOI 10.1145/3453483.3454065) as small-scale Coq (Rocq) '
                'precedents, credits Buck & Buck 1968 (DOI 10.1126/science.159.3821.1319), and '
                'marks all page figures as labeled model values.'
            ),
            'opus': (
                'Review: DOIs checked in Crossref and Ames et al. (2017) & Dörfler et al. (2013) '
                'in Scite; Kami and Erbsen et al. bounded to their abstracts.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-07',
            'summary': (
                'REV 1.0 (Published 2026-11-07): Volume VI monograph synthesizing E.06, P.02, '
                'and M.07 with Control Barrier Functions (DOI 10.1109/TAC.2016.2638961) and '
                'PyPSA/PyPSA.'
            ),
            'opus': (
                'Initial check (2026-11-07) of the swing equation and CBF-QP condition; '
                'processor-proof provenance withdrawn in REV 1.1.'
            ),
        },
    ],
    'volume': 6,
    'volume_code': 'VOL. 06',
    'reading_time': '11 MIN READ',
    'word_count': '2,780 WORDS',
    'scite': dict(_SCITE_RECORD),
}

LONGFORM_DATA = {
    'why_it_matters': (
        'When a grid with little spinning metal loses a generator or a major line, its frequency falls quickly. '
        'Programming battery inverters to behave like spinning machines is one way engineers try to keep the lights '
        'on.'
    ),
    'reading_time': '11 MIN READ',
    'word_count': '2,780 WORDS',
    'parent_folios': ['E.06', 'P.02', 'M.07'],
    'lineage_mode': (
        'SYNTHESIS · Synthesizes E.06 Infrastructure Resilience, P.02 Kuramoto Synchronization '
        '& M.07 Optimal Control'
    ),
    'scite': dict(_SCITE_RECORD),
    'act1_title': 'Act I — How fireflies and power grids keep time',
    'act1_dropcap': _DROPCAP,
    'act1_plain_bridge': _PLAIN_BRIDGE,
    'act1_body': (
        'This page takes three steps. First, battery inverters can be programmed to follow the same equation of '
        'motion as a spinning generator, which gives the grid a kind of inertia made in software. Second, a '
        'mathematical safety filter, called a control barrier function, checks each command and nudges a risky one '
        'back inside safe limits, for as long as a safe command exists. Third, the filter runs on a chip, and '
        'researchers check small processor designs with proof software. No verified processor for a protection relay '
        'has been built; this page assumes one.\n\nBuck & Buck (1968, DOI 10.1126/science.159.3821.1319) analyzed '
        'synchronous firefly flashing, Kuramoto (1975, DOI 10.1007/BFb0013365) modeled coupled-oscillator '
        'entrainment, and Milano et al. (2018, DOI 10.23919/PSCC.2018.8450880) surveyed low-inertia power grids. '
        'First, Virtual Synchronous Machine (VSM) inverters emulate a generator swing equation (Zhong & Weiss 2011, '
        'DOI 10.1109/TIE.2010.2048839), related to lossless and overdamped smart-grid synchronization models in '
        'Dörfler, Chertkov & Bullo (2013, DOI 10.1073/pnas.1212134110; Scite ML classification observed 2026-12-01, '
        'Nicholson et al. 2021, DOI 10.1162/qss_a_00146: 1,043 citing publications, statement tallies 11 supporting, '
        '894 mentioning, 5 contrasting, 0 retractions). PyPSA/PyPSA (Brown, Hörsch & Schlachtberger 2018, DOI '
        '10.5334/jors.188) models network dispatch rather than the reduced swing ODE solved here. Second, Control '
        'Barrier Functions (Ames, Xu, Grizzle & Tabuada 2017, DOI 10.1109/TAC.2016.2638961; related optimal-control '
        'examples in Limebeer et al. 2014, DOI 10.1080/00207179.2014.900705, and Chao Sun et al. 2015, DOI '
        '10.1109/tcst.2014.2359176) keep the modeled state inside a safe set while the quadratic program stays '
        'feasible. Third, Kami (Choi et al. 2017, DOI 10.1145/3110268) and Erbsen et al. (2021, DOI '
        '10.1145/3453483.3454065) verify small base-integer RISC-V systems in Coq (now Rocq); a verified grid '
        'protection relay processor is an unbuilt assumption, and this folio is not a design method.'
    ),
    'act1_stakes': (
        'When grid frequency falls past emergency thresholds, under-frequency relays disconnect '
        'equipment to prevent turbine or transformer damage, and cascading trips can interrupt '
        'regional service (Milano et al. 2018, DOI 10.23919/PSCC.2018.8450880). As synchronous '
        'machines retire, the initial rate of change of frequency after a power loss scales '
        'inversely with remaining inertia, shrinking response margins. Because protection '
        'algorithms execute on digital hardware, machine-checked hardware proofs aim to rule out '
        'specification-to-RTL logic bugs under stated proof assumptions, while leaving '
        'fabrication defects, analog sensor drift, converter current saturation, and unmodeled '
        'grid dynamics outside the theorem.'
    ),
    'pullquote': (
        "With 4.8 seconds of software inertia, this page's model grid dips to 59.82 Hz after a generator loss; with "
        '1.2 seconds, to 59.28.'
    ),
    'chronology': [
        (
            '1942',
            'Mitio Nagumo states the subtangentiality condition for forward-invariant sets in '
            'ordinary differential equations.',
        ),
        (
            '1968',
            'John and Elisabeth Buck analyze rhythmic synchronous firefly flashing '
            '(Science, DOI 10.1126/science.159.3821.1319).',
        ),
        (
            '1975',
            'Yoshiki Kuramoto formulates coupled nonlinear oscillator entrainment '
            '(DOI 10.1007/BFb0013365; Folio P.02).',
        ),
        (
            '2011–2013',
            'Zhong & Weiss introduce synchronverters (DOI 10.1109/TIE.2010.2048839); Dörfler, '
            'Chertkov & Bullo analyze oscillator-network synchronization '
            '(DOI 10.1073/pnas.1212134110).',
        ),
        (
            '2017',
            'Ames et al. formalize Control Barrier Function quadratic programs '
            '(DOI 10.1109/TAC.2016.2638961); Choi et al. publish Kami in Coq '
            '(DOI 10.1145/3110268).',
        ),
        (
            '2021',
            'Erbsen et al. verify a simple embedded software-and-RISC-V stack end-to-end in Coq '
            '(DOI 10.1145/3453483.3454065).',
        ),
    ],
    'act2_title': (
        'Act II — Simplified Mechanics: Virtual Inertia, Barrier Filtering & Assumed Silicon'
    ),
    'act2_analogy': (
        'Along a dark riverbank, neighboring fireflies nudge their flash timing into step while '
        'a curved highway guardrail turns a drifting wheel back inside the lane. Grid-forming '
        'inverters play the role of that shared rhythm, and a Control Barrier Function acts like '
        'the lane boundary inside control software. Where the analogy stops: fireflies carry no '
        'megawatt currents or converter current limits, a steel guardrail cannot run out of '
        'battery power headroom, and published Coq proofs cover small base-integer RISC-V cores '
        'rather than commercial substation protection relays.'
    ),
    'act2_plain_primer': (
        'Two sliders drive the reduced single-bus calculation below. Virtual Synchronous Inertia '
        'Constant sweeps synthetic momentum from one to eight seconds, slowing the initial '
        'frequency drop after an assumed generator loss. Next, CBF Barrier Rate sweeps the '
        'safety-filter rate from one-half to five per second, setting how close frequency may '
        'approach the assumed trip line before extra reserve power is requested in the model.'
    ),
    'distill_diagram': {
        'analogy_title': 'Riverbank Fireflies & Lane Guardrail (Analogy)',
        'analogy_sub': 'Phase coupling paired with a modeled software boundary',
        'force_a_title': 'Virtual Inertia (H_virt)',
        'force_a_sub': 'Sweeps 1.0 to 8.0 s under assumed 1.2 GW loss on 17.86 GW base',
        'force_b_title': 'CBF Barrier Rate (α_CBF)',
        'force_b_sub': 'Sweeps 0.5 to 5.0 s⁻¹ across 240 Euler steps over 6/7 s',
        'threshold_title': 'Explanatory Grid Model (Not for Design)',
        'threshold_pass': 'At 4.8 s, 2.4 s⁻¹: nadir 59.82 Hz, RoCoF 0.42 Hz/s (< 0.50 limit)',
        'threshold_fail': 'Alert: H_virt ≤ 4.032 s gives RoCoF ≥ 0.50 Hz/s, or −RoCoF(1−t/T_d) < −α_CBF h activates CBF',
    },
    'act2_intuition': (
        'Mixing Zhong & Weiss (2011, DOI 10.1109/TIE.2010.2048839) with Ames et al. (2017, '
        'DOI 10.1109/TAC.2016.2638961) in a single-bus teaching reduction, an assumed loss '
        'ΔP = 1.2 GW at f_0 = 60 Hz on an assumed base S_base = 125/7 ≈ 17.86 GW gives '
        'K = f_0 ΔP / (2 S_base) = 2.016 Hz and initial RoCoF_0 = 2.016 / H_virt Hz/s. Thus '
        'RoCoF_0 < 0.50 Hz/s requires H_virt > 4.032 s (4.2 s is the first passing 0.2 s slider '
        'step at 0.48 Hz/s, whereas 4.0 s gives 0.504 Hz/s). Assuming fast reserves close the '
        'deficit linearly over T_d = 6/7 ≈ 0.857 s and setting an illustrative trip boundary '
        'f_trip = 59.1 Hz with h(f) = f − 59.1 Hz, the browser integrates '
        'df/dt = max(−RoCoF_0(1 − t/T_d), −α_CBF(f − 59.1)) in 240 forward-Euler steps '
        '(matching the exact piecewise ODE within 0.003 Hz across the slider grid). Neither '
        '0.50 Hz/s nor 59.1 Hz is a grid-code design value.'
    ),
    'act2_deepening': (
        'At default H_virt = 4.8 s and α_CBF = 2.4 s⁻¹, nominal decay stays gentler than '
        '−α_CBF(f − 59.1), leaving the filter IDLE with RoCoF_0 = 0.42 Hz/s and nadir '
        '59.82 Hz (+0.72 Hz margin). Dropping H_virt to 1.2 s raises RoCoF_0 to 1.68 Hz/s and '
        'lowers the unfiltered nadir to 59.28 Hz. At H_virt = 1.0 s and α_CBF = 2.4 s⁻¹, the '
        'barrier clamps the trajectory at 59.24 Hz and requests +154 MW in the 240-step Euler '
        'run (~153 MW in exact continuous integration); tightening α_CBF to 0.5 s⁻¹ intervenes '
        'earlier, lifting the nadir to 59.71 Hz while requesting +932 MW. On hardware, Kami '
        '(Choi et al. 2017, DOI 10.1145/3110268) and Erbsen et al. (2021, '
        'DOI 10.1145/3453483.3454065) verify base-integer RV32I pipelines and a simple embedded '
        'system in Coq, leaving real-time floating-point QP solvers and relay I/O open.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Virtual Inertia & 4.032 s RoCoF Cutoff): Drag H_virt from 1.2 s '
            '(nadir 59.28 Hz, RoCoF 1.68 Hz/s) past 4.0 s (0.504 Hz/s, above limit) and 4.2 s '
            '(0.48 Hz/s) to 4.8 s (59.82 Hz, 0.42 Hz/s).'
        ),
        (
            'Experiment 2 (CBF Filter Intervention): Set H_virt = 1.0 s so the filter turns '
            'ACTIVE (+154 MW in the 240-step solver, nadir 59.24 Hz), then lower α_CBF from '
            '2.4 to 0.5 s⁻¹ (+932 MW requested, nadir 59.71 Hz).'
        ),
        (
            'Experiment 3 (Scope & 3D Caveat): Toggle [⚛ Quantum · WEF]; '
            'Plate B is an uncalibrated 3D heightfield, relay silicon proof is unbuilt, and no '
            'number here sizes real protection equipment.'
        ),
    ],
    'act4_title': 'Act IV — Open Research Horizons & Practical Boundaries',
    'act4_human_ai': (
        'Open-source capacity planners such as PyPSA/PyPSA (https://github.com/PyPSA/PyPSA, '
        'DOI 10.5334/jors.188), Control Barrier Function filters (Ames et al. 2017, '
        'DOI 10.1109/TAC.2016.2638961), and Coq hardware proofs (Choi et al. 2017, '
        'DOI 10.1145/3110268; Erbsen et al. 2021, DOI 10.1145/3453483.3454065) sit in separate '
        'communities today. Connecting them is open research: this folio is an explanation, not '
        'a deployed system or a grid design method.'
    ),
    'act4_deepening': (
        'Three gaps separate this single-bus sketch from substation hardware: multi-bus '
        'transmission networks with reactive voltage dynamics, inverter current saturation and '
        'communication delays (Milano et al. 2018, DOI 10.23919/PSCC.2018.8450880; contrasting '
        'citations to lossless oscillator reductions in Dörfler et al. 2013, '
        'DOI 10.1073/pnas.1212134110), and extending machine-checked RV32I proofs to real-time '
        'numerical solvers and analog sensor interfaces.'
    ),
    'cf_bridge': (
        'Standalone cyber-physical explanation (E.06 + P.02 + M.07 → E.12): educational model '
        'for control and hardware-verification readers; offers no grid-code, clinical, or '
        'structural guidance.'
    ),
    'sources': [
        'Ames, A. D., Xu, X., Grizzle, J. W., & Tabuada, P. (2017). Control Barrier Function '
        'Based Quadratic Programs for Safety Critical Systems. IEEE Transactions on Automatic '
        'Control, 62(8), 3861–3876. DOI: 10.1109/TAC.2016.2638961.',
        'Dörfler, F., Chertkov, M., & Bullo, F. (2013). Synchronization in complex oscillator '
        'networks and smart grids. Proceedings of the National Academy of Sciences, 110(6), '
        '2005–2010. DOI: 10.1073/pnas.1212134110.',
        'Zhong, Q.-C., & Weiss, G. (2011). Synchronverters: Inverters That Mimic Synchronous '
        'Generators. IEEE Transactions on Industrial Electronics, 58(4), 1259–1267. '
        'DOI: 10.1109/TIE.2010.2048839.',
        'Milano, F., Dörfler, F., Hug, G., Hill, D. J., & Verbič, G. (2018). Foundations and '
        'Challenges of Low-Inertia Systems (Invited Paper). 2018 Power Systems Computation '
        'Conference (PSCC), 1–25. DOI: 10.23919/PSCC.2018.8450880.',
        'Choi, J., Vijayaraghavan, M., Sherman, B., Chlipala, A., & Arvind (2017). Kami: a '
        'platform for high-level parametric hardware specification and its modular verification. '
        'Proceedings of the ACM on Programming Languages, 1(ICFP), 1–30. DOI: 10.1145/3110268.',
        'Erbsen, A., Gruetter, S., Choi, J., Wood, C., & Chlipala, A. (2021). Integration '
        'verification across software and hardware for a simple embedded system. Proceedings of '
        'the 42nd ACM SIGPLAN International Conference on Programming Language Design and '
        'Implementation (PLDI), 604–619. DOI: 10.1145/3453483.3454065.',
        'Buck, J., & Buck, E. (1968). Mechanism of Rhythmic Synchronous Flashing of Fireflies. '
        'Science, 159(3821), 1319–1327. DOI: 10.1126/science.159.3821.1319.',
        'Kuramoto, Y. Self-entrainment of a population of coupled non-linear oscillators. '
        'International Symposium on Mathematical Problems in Theoretical Physics, Lecture Notes '
        'in Physics 39, 420–422. Springer, 1975 (Crossref dates the online record 2005). '
        'DOI: 10.1007/BFb0013365.',
        'Brown, T., Hörsch, J., & Schlachtberger, D. (2018). PyPSA: Python for Power System '
        'Analysis. Journal of Open Research Software, 6(1), 4. DOI: 10.5334/jors.188. '
        'Repository: https://github.com/PyPSA/PyPSA.',
        'Limebeer, D. J. N., Perantoni, G., & Rao, A. V. (2014). Optimal control of Formula One '
        'car energy recovery systems. International Journal of Control, 87(10), 2065–2080. '
        'DOI: 10.1080/00207179.2014.900705.',
        'Chao Sun, Moura, S. J., Hu, X., Hedrick, J. K., & Sun, F. (2015). Velocity Predictors '
        'for Predictive Energy Management in Hybrid Electric Vehicles. IEEE Transactions on '
        'Control Systems Technology, 23(3), 1197–1204. DOI: 10.1109/tcst.2014.2359176.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
        'context of citations and classifies their intent using deep learning '
        '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. '
        'DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" '
        'aria-labelledby="tp-e12-svg-title">\n'
        '            <title id="tp-e12-svg-title">Control Barrier Function safe set, 240-step '
        'VSM frequency response model, and assumed RISC-V processor layer</title>\n'
        '            <line x1="35" y1="188" x2="645" y2="188" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <text x="44" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">CBF-QP Forward-Invariant Safe Set C = {x : h(x) ≥ 0}</text>\n'
        '            <ellipse cx="195" cy="112" rx="135" ry="62" fill="var(--tp-verdigris)" '
        'fill-opacity="0.14" stroke="var(--tp-verdigris)" stroke-width="2.4"/>\n'
        '            <path data-custom-curve="1" d="M 88 145 Q 165 65 285 92" fill="none" '
        'stroke="var(--tp-prussian)" stroke-width="3"/>\n'
        '            <line x1="255" y1="84" x2="318" y2="54" stroke="var(--tp-minium)" '
        'stroke-width="2" stroke-dasharray="4,3"/>\n'
        '            <circle cx="285" cy="92" r="5.5" fill="var(--tp-verdigris)"/>\n'
        '            <text x="85" y="118" font-size="9.5" fill="var(--tp-prussian)">L_f h(x) + L_g '
        'h(x)u ≥ −α(h(x))</text>\n'
        '            <text x="235" y="48" font-size="9" fill="var(--tp-minium)">Blocked Unsafe '
        'Command</text>\n'
        '            <line x1="365" y1="24" x2="365" y2="192" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="382" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">Processor Layer (assumed) + 60 Hz VSM Model</text>\n'
        '            <rect x="386" y="46" width="242" height="52" rx="6" fill="var(--tp-stone)" '
        'fill-opacity="0.3" stroke="var(--tp-prussian)" stroke-width="1.8"/>\n'
        '            <text x="400" y="68" font-size="9.5" font-weight="600" '
        'fill="var(--tp-prussian)">RISC-V relay processor: proof assumed</text>\n'
        '            <text x="400" y="86" font-size="9" fill="var(--tp-verdigris)">Precedents: '
        'Kami 2017 · Erbsen et al. 2021 (RV32I)</text>\n'
        '            <path id="tp-e12-freq-curve" data-custom-curve="1" '
        'd="M 386 124 Q 456 132.7 526 127.3 L 626 125.9" fill="none" '
        'stroke="var(--tp-verdigris)" stroke-width="2.6"/>\n'
        '            <text id="tp-e12-nadir-text" x="386" y="176" font-size="9.5" '
        'fill="var(--tp-prussian)">Model VSM Frequency Nadir: 59.82 Hz (RoCoF 0.42 Hz/s)</text>\n'
        '            <text id="tp-e12-status-text" x="44" y="206" font-size="10" '
        'fill="var(--tp-verdigris)">CBF-QP IDLE · +0.72 Hz above 59.1 Hz trip (model)</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Rows of white equipment units lit at dusk by the sea, beside a rainbow-sheened silicon '
        'wafer and a chip.'
    ),
    'caption': (
        'Conceptual Vision Plate E.12-V (Imagining What It Would Look Like) · Artistic '
        'cyber-physical illustration (synthesizing Folios E.06, P.02 & M.07) imagining '
        'grid-forming battery units beside a RISC-V wafer. It is not a measured substation, and '
        'a verified protection-relay processor remains an unbuilt assumption.'
    ),
}

DISPATCH = {
    'kicker': 'CYBER-PHYSICAL TEACHING DISPATCH · LOW-INERTIA GRIDS, CBF FILTERS & COQ PRECEDENTS',
    'headline': (
        'Control Barrier Functions and Virtual Inertia in a Reduced Grid Model, with RV32I Proof '
        'Precedents'
    ),
    'body': (
        'Low-inertia grids face faster frequency swings (Milano et al. 2018, '
        'DOI 10.23919/PSCC.2018.8450880). Pairing Control Barrier Function QP filters (Ames et '
        'al. 2017, DOI 10.1109/TAC.2016.2638961) with an assumed single-bus virtual-inertia '
        'model illustrates safety filtering, while Kami (DOI 10.1145/3110268) and Erbsen et al. '
        '(DOI 10.1145/3453483.3454065) verify small base-integer RISC-V designs rather than '
        'commercial grid relays.'
    ),
}

META_3D = (
    'Schematic 3D Surface: Grid RoCoF & CBF Barrier Margin (Illustrative)',
    'X: Virtual Inertia H_virt · Z: CBF Rate α_CBF · Y: Uncalibrated Illustrative Heightfield (Not Solved from Multi-Bus Grid ODEs)',
)

ES_TRANSLATION = {
    'act1_title_es': 'Acto I — Cómo llevan el ritmo las luciérnagas y las redes eléctricas',
    'title_es': (
        'Seguridad del Silicio a la Red Eléctrica: Funciones de Barrera de Control, Redes '
        'Renovables Sincronizadas y el Argumento por un Relevador Verificado'
    ),
    'subtitle_es': (
        'Explicación de ingeniería, no un método de diseño eléctrico, de inversores ni de '
        'relevadores (Folios E.06, P.02 y M.07): inversores síncronos virtuales, barreras CBF y '
        'precedentes RISC-V en Coq.'
    ),
    'why_es': (
        'Cuando una red con poco metal girando pierde un generador o una línea troncal, su frecuencia cae rápido. '
        'Programar los inversores de las baterías para que se comporten como máquinas giratorias es una de las '
        'formas en que los ingenieros buscan evitar apagones.'
    ),
    'plain_es': (
        'Imagina una red eléctrica continental como una bicicleta tándem pedaleada por miles de '
        'generadores. Las pesadas turbinas de vapor y agua actuaban como grandes volantes que '
        'sostenían el ritmo de sesenta ciclos por segundo. Los paneles solares y las baterías no '
        'tienen piezas giratorias. Si un rayo abre una línea troncal, una red ligera pierde '
        'velocidad más rápido. Para evitar apagones, los ingenieros programan los inversores de '
        'baterías para que se comporten como máquinas giratorias y se acompasen entre sí, '
        'creando inercia sintética mediante software. Como el software puede equivocarse, un '
        'filtro matemático bloquea órdenes fuera del margen seguro, respaldado en investigación '
        'por pequeños chips verificados con asistentes de pruebas. Este folio es una '
        'explicación, no un método de diseño eléctrico, de inversores ni de relevadores, y '
        'ninguno de sus números puede usarse en una red o estructura real.'
    ),
    'deep_es': (
        'Con f_0 = 60 Hz, ΔP = 1.2 GW y S_base = 125/7 ≈ 17.86 GW asumidos (Zhong y Weiss 2011, '
        'DOI 10.1109/TIE.2010.2048839; modelos sin pérdidas en Dörfler et al. 2013, '
        'DOI 10.1073/pnas.1212134110), RoCoF_0 = 2.016 / H_virt da 0.42 Hz/s a H_virt = 4.8 s '
        '(bajo 0.50 Hz/s solo si H_virt > 4.032 s; 4.2 s en la rejilla). Integrando 240 pasos '
        'de Euler sobre T_d = 6/7 s con frontera ilustrativa 59.1 Hz (Ames et al. 2017, '
        'DOI 10.1109/TAC.2016.2638961), el mínimo es 59.82 Hz (+0.72 Hz; 59.24 Hz y +154 MW a '
        '1.0 s, 2.4 s⁻¹; 59.71 Hz y +932 MW a 0.5 s⁻¹). Kami (DOI 10.1145/3110268) y Erbsen et '
        'al. (DOI 10.1145/3453483.3454065) verifican núcleos RV32I simples en Coq (Rocq), no un '
        'relevador comercial.'
    ),
    'bridge_es': (
        'En el modelo reducido, la condición CBF mantiene h(f) = f − 59.1 ≥ 0 mientras haya '
        'factibilidad y potencia disponible; verificar el procesador de un relevador real sigue '
        'abierto y ninguna cifra aquí dimensiona equipos reales.'
    ),
 'act1_dropcap_es': (
     'A lo largo de los ríos de marea del sudeste asiático, manglares llenos de luciérnagas destellan al unísono '
     'al anochecer, sin que nadie las dirija. Una red eléctrica continental también tiene que sostener un ritmo '
     'compartido, cerca de sesenta ciclos por segundo. ¿Qué mantiene firme ese ritmo cuando un generador se '
     'desconecta de golpe y parte de la energía viene de fuentes en las que nada gira? En 1968, John y Elisabeth '
     'Buck estudiaron cómo las luciérnagas vecinas ajustan su tiempo hasta llegar a un solo ritmo. En 1975, '
     'Yoshiki Kuramoto escribió un modelo compacto que muestra cómo los osciladores acoplados entran en paso. '
     'Durante un siglo, las pesadas turbinas de acero que giran en las plantas de vapor y de agua estabilizaron '
     'la frecuencia de la red. Los paneles solares y las baterías entregan energía limpia sin metal que gire, así '
     'que la pérdida repentina de un generador mueve la frecuencia más rápido. El software puede hacer que los '
     'convertidores de las baterías imiten a las máquinas giratorias y cuiden los límites seguros de frecuencia, '
     'siempre que el chip en el que corre se comporte como se especificó. Este folio es una explicación, no un '
     'método de diseño eléctrico, de inversores ni de relevadores, y ninguno de sus números puede usarse en una '
     'red o estructura real.'
 ),
 'act1_body_es': (
     'Esta página avanza en tres pasos. Primero, los inversores de las baterías pueden programarse para seguir la '
     'misma ecuación de movimiento que un generador giratorio, lo que le da a la red una inercia hecha con '
     'software. Segundo, un filtro matemático de seguridad, llamado función de barrera de control, revisa cada '
     'orden y regresa las riesgosas al margen seguro, mientras exista una orden segura. Tercero, ese filtro corre '
     'en un chip, y hay investigadores que revisan diseños pequeños de procesadores con software de pruebas '
     'formales. No se ha construido un procesador verificado para un relevador de protección; esta página lo '
     'supone.\n\nBuck & Buck (1968, DOI 10.1126/science.159.3821.1319) analizaron el parpadeo sincrónico de las '
     'luciérnagas, Kuramoto (1975, DOI 10.1007/BFb0013365) modeló el arrastre de osciladores acoplados, y Milano '
     'et al. (2018, DOI 10.23919/PSCC.2018.8450880) estudiaron las redes eléctricas de baja inercia. Primero, los '
     'inversores de Máquina Sincrónica Virtual (VSM) emulan la ecuación de oscilación de un generador (Zhong & '
     'Weiss 2011, DOI 10.1109/TIE.2010.2048839), lo cual está relacionado con los modelos de sincronización de '
     'redes inteligentes sin pérdidas y sobreamortiguados en Dörfler, Chertkov & Bullo (2013, DOI '
     '10.1073/pnas.1212134110; clasificación de Scite ML observada el 2026-12-01, Nicholson et al. 2021, DOI '
     '10.1162/qss_a_00146: 1,043 publicaciones que citan, el recuento de declaraciones es de 11 que apoyan, 894 '
     'que mencionan, 5 que contrastan y 0 retractaciones). PyPSA/PyPSA (Brown, Hörsch & Schlachtberger 2018, DOI '
     '10.5334/jors.188) modela el despacho de red en lugar de la ODE de oscilación reducida que se resuelve aquí. '
     'Segundo, las Funciones de Barrera de Control (Ames, Xu, Grizzle & Tabuada 2017, DOI '
     '10.1109/TAC.2016.2638961; ejemplos de control óptimo relacionados en Limebeer et al. 2014, DOI '
     '10.1080/00207179.2014.900705, y Chao Sun et al. 2015, DOI 10.1109/tcst.2014.2359176) mantienen el estado '
     'modelado dentro de un conjunto seguro mientras el programa cuadrático siga siendo factible. Tercero, Kami '
     '(Choi et al. 2017, DOI 10.1145/3110268) y Erbsen et al. (2021, DOI 10.1145/3453483.3454065) verifican '
     'sistemas RISC-V pequeños de enteros base en Coq (ahora Rocq); un procesador de relevador de protección de '
     'red verificado es una suposición no construida, y este folio no es un método de diseño.'
 ),
 'act1_stakes_es': 'Cuando la frecuencia de la red cae por debajo de los umbrales de emergencia, los relevadores de baja frecuencia desconectan el equipo para evitar daños en la turbina o el transformador, y los disparos en cascada pueden interrumpir el servicio regional (Milano et al. 2018, DOI 10.23919/PSCC.2018.8450880). A medida que las máquinas sincrónicas se retiran, la tasa de cambio inicial de la frecuencia tras una pérdida de potencia escala inversamente con la inercia restante, reduciendo los márgenes de respuesta. Debido a que los algoritmos de protección se ejecutan en hardware digital, las pruebas de hardware verificadas por máquina buscan descartar errores de lógica de especificación a RTL bajo las suposiciones de prueba establecidas, mientras dejan fuera del teorema los defectos de fabricación, la deriva del sensor analógico, la saturación de corriente del convertidor y la dinámica de la red no modelada.',
 'pullquote_es': (
     'Con 4.8 segundos de inercia por software, la red del modelo de esta página cae a 59.82 Hz tras perder un '
     'generador; con 1.2 segundos, a 59.28.'
 ),
 'act2_analogy_es': 'En la orilla de un río oscuro, las luciérnagas vecinas ajustan el tiempo de sus destellos para sincronizarse, mientras que la barrera de seguridad curva de una carretera devuelve una rueda que se desvía al carril. Los inversores formadores de red cumplen la función de ese ritmo compartido, y una Función de Barrera de Control actúa como el límite del carril dentro del software de control. Dónde termina la analogía: las luciérnagas no transportan corrientes de megavatios ni tienen límites de corriente de convertidor, una barrera de seguridad de acero no puede quedarse sin reserva de energía de batería, y las pruebas de Coq publicadas cubren núcleos RISC-V pequeños de enteros base en lugar de relevadores de protección de subestaciones comerciales.',
 'act2_plain_primer_es': 'Dos deslizadores controlan el cálculo reducido de bus único que aparece abajo. La Constante de Inercia Sincrónica Virtual ajusta el momento sintético de uno a ocho segundos, lo que reduce la caída inicial de frecuencia tras una pérdida asumida del generador. Después, la Tasa de Barrera CBF ajusta la tasa del filtro de seguridad de medio a cinco por segundo, definiendo qué tan cerca puede llegar la frecuencia a la línea de disparo asumida antes de que el modelo solicite potencia de reserva adicional.',
 'act2_intuition_es': 'Mezclando Zhong & Weiss (2011, DOI 10.1109/TIE.2010.2048839) con Ames et al. (2017, DOI 10.1109/TAC.2016.2638961) en una reducción didáctica de barra única, una pérdida asumida ΔP = 1.2 GW a f_0 = 60 Hz sobre una base asumida S_base = 125/7 ≈ 17.86 GW da K = f_0 ΔP / (2 S_base) = 2.016 Hz y un RoCoF_0 inicial = 2.016 / H_virt Hz/s. Por lo tanto, que RoCoF_0 < 0.50 Hz/s requiere H_virt > 4.032 s (4.2 s es el primer paso del deslizador que supera los 0.2 s a 0.48 Hz/s, mientras que 4.0 s da 0.504 Hz/s). Asumiendo que las reservas rápidas cierran el déficit linealmente durante T_d = 6/7 ≈ 0.857 s y estableciendo un límite de disparo ilustrativo f_trip = 59.1 Hz con h(f) = f − 59.1 Hz, el navegador integra df/dt = max(−RoCoF_0(1 − t/T_d), −α_CBF(f − 59.1)) en 240 pasos de Euler hacia adelante (lo que coincide con la ODE exacta a trozos con un margen de 0.003 Hz en la cuadrícula del deslizador). Ni 0.50 Hz/s ni 59.1 Hz son valores de diseño de código de red.',
 'act2_deepening_es': 'Con el H_virt = 4.8 s y α_CBF = 2.4 s⁻¹ predeterminados, el decaimiento nominal se mantiene más suave que −α_CBF(f − 59.1), dejando el filtro inactivo (IDLE) con RoCoF_0 = 0.42 Hz/s y un nadir de 59.82 Hz (margen de +0.72 Hz). Bajar H_virt a 1.2 s eleva el RoCoF_0 a 1.68 Hz/s y reduce el nadir sin filtrar a 59.28 Hz. Con H_virt = 1.0 s y α_CBF = 2.4 s⁻¹, la barrera limita la trayectoria a 59.24 Hz y solicita +154 MW en la ejecución de Euler de 240 pasos (~153 MW en la integración continua exacta); ajustar α_CBF a 0.5 s⁻¹ interviene antes, elevando el nadir a 59.71 Hz mientras solicita +932 MW. En hardware, Kami (Choi et al. 2017, DOI 10.1145/3110268) y Erbsen et al. (2021, DOI 10.1145/3453483.3454065) verifican tuberías (pipelines) RV32I de enteros base y un sistema embebido simple en Coq, dejando abiertos los solucionadores QP de punto flotante en tiempo real y la E/S de relevadores.',
 'act4_human_ai_es': 'Los planificadores de capacidad de código abierto como PyPSA/PyPSA (https://github.com/PyPSA/PyPSA, DOI 10.5334/jors.188), los filtros de Función de Barrera de Control (Ames et al. 2017, DOI 10.1109/TAC.2016.2638961) y las pruebas de hardware en Coq (Choi et al. 2017, DOI 10.1145/3110268; Erbsen et al. 2021, DOI 10.1145/3453483.3454065) pertenecen hoy a comunidades distintas. Conectarlos es un campo de investigación abierta: este folio es una explicación, no un sistema implementado ni un método de diseño de red.',
 'act4_deepening_es': 'Tres brechas separan este bosquejo de barra única del hardware de subestación: las redes de transmisión de barras múltiples con dinámica de voltaje reactivo, la saturación de corriente del inversor y los retardos de comunicación (Milano et al. 2018, DOI 10.23919/PSCC.2018.8450880; contrastando con las citas de reducciones de osciladores sin pérdidas en Dörfler et al. 2013, DOI 10.1073/pnas.1212134110), y la extensión de las pruebas RV32I verificadas por máquina a solucionadores numéricos en tiempo real e interfaces de sensores analógicos.',
 'disc_body_es': 'Las redes de baja inercia enfrentan oscilaciones de frecuencia más rápidas (Milano et al. 2018, DOI 10.23919/PSCC.2018.8450880). Combinar los filtros QP de Función de Barrera de Control (Ames et al. 2017, DOI 10.1109/TAC.2016.2638961) con un modelo asumido de inercia virtual de barra única ilustra el filtrado de seguridad, mientras que Kami (DOI 10.1145/3110268) y Erbsen et al. (DOI 10.1145/3453483.3454065) verifican diseños RISC-V de enteros base pequeños en lugar de relevadores de red comerciales.',
 'steps_es': [
     'Etapa 1 (Acoplamiento de osciladores, continuación de P.02): Los inversores acoplan los ángulos de fase mediante M d²θ_i/dt² + D dθ_i/dt = P_i − ∑ K_ij sin(θ_i − θ_j), estudiado en modelos de redes sin pérdidas/sobreamortiguadas por Dörfler et al. (2013, DOI 10.1073/pnas.1212134110); las luciérnagas son una analogía, no la misma ecuación.',
     'Etapa 2 (Inercia sintética): Con f_0 = 60 Hz y ΔP = 1.2 GW sobre S_base = 125/7 ≈ 17.86 GW (Zhong & Weiss 2011, DOI 10.1109/TIE.2010.2048839), RoCoF_0 = 2.016 / H_virt es 0.42 Hz/s a 4.8 s y se mantiene por debajo de 0.50 Hz/s solo para H_virt > 4.032 s (paso de 4.2 s).',
     'Etapa 3 (Filtro CBF-QP, continuación de M.07): Forzar L_f h(x) + L_g h(x) u ≥ −α(h(x)) mantiene el estado modelado en h(x) ≥ 0 mientras que el QP se mantiene factible con margen (Ames et al. 2017, DOI 10.1109/TAC.2016.2638961).',
     'Etapa 4 (Capa de silicio asumida): Kami (DOI 10.1145/3110268) y Erbsen et al. (DOI 10.1145/3453483.3454065) verifican sistemas RV32I de enteros base en Coq (Rocq); aquí se asume un procesador de relevador de protección verificado, pero no se muestra.',
 ],
 'rules_es': [
     'Este folio es una explicación, no un método de diseño de red eléctrica, inversor o relevador de protección; ninguno de sus números de modelo asumidos puede usarse en un sistema o estructura eléctrica real.',
     'Asumiendo f_0 = 60 Hz, Delta_P = 1.2 GW, S_base = 125/7 ≈ 17.86 GW (K = f_0 * Delta_P / (2 * S_base) = 2.016 Hz, RoCoF_0 = K / H_virt), rampa T_d = 6/7 s, 240 pasos de Euler y f_trip = 59.1 Hz, integra df/dt = max(-RoCoF_0 * (1 - t/T_d), -alpha_CBF * (f - 59.1)); RoCoF_0 < 0.50 Hz/s requiere H_virt > 4.032 s (paso de 4.2 s).',
     'Trata la verificación del silicio del relevador como una suposición no construida; cita a Kami (DOI 10.1145/3110268) y Erbsen et al. 2021 (DOI 10.1145/3453483.3454065) estrictamente para pruebas de RV32I de enteros base en Coq (Rocq), nunca como un relevador de red verificado.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Inercia virtual y corte de RoCoF de 4.032 s): Arrastra H_virt desde 1.2 s (nadir 59.28 Hz, RoCoF 1.68 Hz/s) pasando por 4.0 s (0.504 Hz/s, arriba del límite) y 4.2 s (0.48 Hz/s) hasta 4.8 s (59.82 Hz, 0.42 Hz/s).',
     'Experimento 2 (Intervención del filtro CBF): Pon H_virt = 1.0 s para que el filtro se vuelva ACTIVO (+154 MW en el solucionador de 240 pasos, nadir 59.24 Hz), luego baja α_CBF de 2.4 a 0.5 s⁻¹ (+932 MW solicitados, nadir 59.71 Hz).',
     'Experimento 3 (Alcance y advertencia 3D): Cambia [⚛ Quantum · WEF]; la Placa B es un campo de altura 3D no calibrado, la prueba del silicio del relevador no ha sido construida y ningún número aquí dimensiona equipo de protección real.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Luciérnagas a la orilla del río y barrera de seguridad de carril (Analogía)',
     'analogy_sub': 'Acoplamiento de fase combinado con un límite de software modelado',
     'force_a_title': 'Inercia virtual (H_virt)',
     'force_a_sub': 'Varía de 1.0 a 8.0 s bajo una pérdida asumida de 1.2 GW en una base de 17.86 GW',
     'force_b_title': 'Tasa de barrera CBF (α_CBF)',
     'force_b_sub': 'Varía de 0.5 a 5.0 s⁻¹ a través de 240 pasos de Euler durante 6/7 s',
     'threshold_title': 'Modelo de red explicativo (No apto para diseño)',
     'threshold_pass': 'A 4.8 s, 2.4 s⁻¹: nadir 59.82 Hz, RoCoF 0.42 Hz/s (< límite de 0.50)',
     'threshold_fail': 'Alerta: H_virt ≤ 4.032 s da RoCoF ≥ 0.50 Hz/s, o −RoCoF(1−t/T_d) < −α_CBF h activa el CBF',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA E.12-A · ANALOGÍA ENTRE CAMPOS · LUCIÉRNAGAS PARPADEANDO AL UNÍSONO',
     'body': 'Las turbinas estabilizaban las redes de 60 Hz con acero giratorio; los inversores formadores de red imitan una máquina rotativa y se sincronizan con sus vecinos como luciérnagas a la orilla de un río. PyPSA/PyPSA (DOI 10.5334/jors.188) modela redes de despacho, no esta ODE reducida.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA E.12-B · HARDWARE VERIFICADO · PRECEDENTES VERIFICADOS VS. BRECHA ABIERTA',
     'body': 'Kami (DOI 10.1145/3110268) verifica núcleos RISC-V de enteros base en Coq (Rocq), y Erbsen et al. (2021, DOI 10.1145/3453483.3454065) verifican una pila RV32I embebida. Ninguno incluye un solucionador QP de punto flotante o un relevador de subestación.',
 },
}
