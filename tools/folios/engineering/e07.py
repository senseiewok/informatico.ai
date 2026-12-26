#!/usr/bin/env python3
"""Folio E.07 (ENGINEERING): Long-Span Suspension Bridge Aeroelastic Flutter, Scanlan Derivatives & Physics-Informed Neural Network (PINN) Digital Twins."""
from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP

SLUG = 'e07'

PILLAR = 'engineering'


def _to_fixed_1(val: float) -> str:
    return str(Decimal.from_float(float(val)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))


_U_CRIT = 76.4
_SVG_PTS = []
for _u_sw in range(20, 86, 5):
    _x_sw = 410.0 + ((_u_sw - 20.0) / 65.0) * 225.0
    _q_sw = _u_sw / _U_CRIT
    _y_sw = 122.0 + 38.0 * (_q_sw * _q_sw)
    _SVG_PTS.append(f"{'M' if _u_sw == 20 else 'L'} {_to_fixed_1(_x_sw)} {_to_fixed_1(_y_sw)}")
_SVG_CURVE_D = ' '.join(_SVG_PTS)

_SCITE_RECORD = {
    'doi': '10.1061/JMCEA3.0001526',
    'fetched_on': '2026-12-19',
    'citing_publications': 1027,
    'supporting': 0,
    'mentioning': 160,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index (2026-12-19; Nicholson et al. 2021, DOI 10.1162/qss_a_00146) for Scanlan '
        '& Tomko 1971 (DOI 10.1061/JMCEA3.0001526): 1,027 citing publications (statement '
        'tallies: 0 supporting, 160 mentioning, 0 contrasting) and no retraction notice. '
        'Counts describe that paper, not this untested model.'
    ),
}

_DROPCAP = (
    'On November 7, 1940, four months after opening day, the first Tacoma Narrows Bridge twisted apart over '
    'Puget Sound. The wind was steady, about nineteen meters per second, and the suspended steel roadway rolled '
    'back and forth about once every five seconds before falling into the water. Why would a steady wind make a '
    "bridge twist harder and harder? Classrooms blamed forced resonance with the eddies shed in the deck's wake. "
    'Yet those eddies cycled about five times faster than the twisting deck. In 1971, Robert Scanlan and John '
    'Tomko measured how the air pushes on a moving deck, and in 1991 Yusuf Billah and Scanlan clarified what '
    "drove the failure: the twisting was self-excited, with the deck's own motion drawing energy from the wind. "
    'This folio is an explanation, not a bridge, structural, or wind design method, and none of its assumed '
    'model numbers may be used on a real bridge or structure.'
)

_PLAIN_BRIDGE = (
    'A long suspension bridge acts less like a rigid road and more like a tethered wing above '
    'water. Everyday gusts push and twist the suspended steel deck, and structural damping '
    'settles gentle motion. Above a critical wind speed, that margin may vanish. The twisting '
    'deck then changes how the air pushes on it, and that push feeds the next twist, adding energy on every '
    'cycle. Oscillations can grow until girders or hangers fail. Modern crossings shape '
    'streamlined box girders or open a central gap so wind passes with weaker rotational '
    'feedback. Engineers also seek stress estimates between sparse sensors along '
    'multi-kilometer spans. Here we pair flutter mechanics with an untested proposal for '
    'equation-guided machine learning; no bridge was instrumented and no neural network was '
    'trained for this page. This page explains the physics and is not a design method.'
)

FOLIO = {
    'folio_id': 'E.07',
    'slug': 'e07',
    'pillar': 'engineering',
    'category_code': 'E',
    'title': (
        'Long-Span Suspension Bridge Aeroelastic Flutter, Scanlan Derivatives & '
        'Physics-Informed Neural Network (PINN) Digital Twins'
    ),
    'subtitle': (
        "An explanation, not a bridge or wind design method: how Robert Scanlan's flutter "
        'derivatives frame twin-box deck stability with an untested sparse-sensing proposal.'
    ),
    'date_published': '2026-11-02',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.1',
    'status_badge': 'CIVIL & BRIDGE WIND · REV 1.1',
    'primary_kernel': 'tools/folios/engineering/e07.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'governing_law': (
        'ζ_net = ζ_s − (ρ B⁴ / [2 I_α]) A_2*(K) · L_total = L_data + λ_pde ‖R_pde‖² · '
        'CSI 05 12 00'
    ),
    'governing_law_latex': (
        r"\zeta_{\mathrm{net}} = \zeta_s - \frac{\rho B^4}{2 I_\alpha} A_2^*(K), \\ "
        r"L_{\mathrm{total}} = L_{\mathrm{data}} + \lambda_{\mathrm{pde}}\|R_{\mathrm{pde}}\|^2, "
        r"\quad \mathrm{CSI\;05\;12\;00}"
    ),
    'colophon': {
        'identifier': 'E.07 · Bridge Aeroelastic Flutter & Proposed PINN Monitoring · CSI 05 12 00',
        'kernels': 'Scanlan Derivatives A_2*(K), H_1*(K) · Proposed Beam PINN Loss',
        'benchmarks': (
            'Model estimates: U/(f_α B) = 6.15, K = 1.02 · untested fixed refs 76.4 m/s, +2.84%, 1.42%'
        ),
        'bridge': 'Sparse Bridge Accelerometer PINNs (untested)',
    },
    'sliders': [
        {
            'label': 'Mean Wind Velocity (U_wind)',
            'min': 20.0,
            'max': 85.0,
            'step': 1.0,
            'value': 52.0,
            'unit': ' m/s',
        },
        {
            'label': 'PINN Physics Loss Weight (λ_pde)',
            'min': '0.10',
            'max': '2.00',
            'step': '0.05',
            'value': '1.00',
            'unit': 'λ = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Modal Kinematics): Assumed deck B = 36.0 m with heave f_h = 0.095 Hz and '
            'torsion f_α = 0.235 Hz; illustrative estimates, not a surveyed bridge.'
        ),
        (
            'Stage 2 (Scanlan Scaling): Under 1971 2B² moment scaling with per-span I_α, '
            'A_2*(K) < 0 may resist twist; U is compared against assumed U_crit = 76.4 m/s.'
        ),
        (
            'Stage 3 (Proposed PINN Loss): Penalizing beam and torsion residuals R_pde in '
            'L_total = L_data + λ_pde ‖R_pde‖² could aid untested 8-sensor stress estimation; '
            'no network trained.'
        ),
        (
            'Stage 4 (Weld Fatigue Scope): Rib-to-deck weld stress estimates (Ya et al. 2011) '
            'might be compared with Load and Resistance Factor Design (LRFD) provisions; no '
            'check runs here.'
        ),
    ],
    'readouts': [
        {
            'label': 'Reduced Wind Velocity U/(f_α B)',
            'value': '6.15 · K = 1.02 (U = 52.0 m/s, model)',
        },
        {
            'label': 'Net Torsional Damping (ζ_net)',
            'value': '+2.84% ref (fixed text; U_crit = 76.4 m/s, not computed)',
        },
        {
            'label': 'PINN Virtual Stress Error',
            'value': '1.42% ref (fixed text; untested, no network trained)',
        },
        {
            'label': 'Bridge Aeroelastic Verdict',
            'value': 'STABLE IN MODEL (U < 76.4 m/s threshold)',
        },
    ],
    'sidenote_1': {
        'kicker': 'SIDENOTE E.07-A · TACOMA NARROWS FLUTTER VS. VORTEX RESONANCE',
        'body': (
            'Strouhal shedding f_s = St · U / D gave about 1 Hz at U = 19 m/s (for girder '
            'depth D ≈ 2.4 m and St ≈ 0.11 in Billah & Scanlan 1991, DOI 10.1119/1.16590), '
            'whereas Tacoma Narrows twisted at about 0.2 Hz under self-excited flutter '
            '(A_2*(K) > 0).'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE E.07-B · UNMEASURED WIND CAVEAT IN SPARSE RESIDUALS',
        'body': (
            'Penalizing bending E I ∂⁴h/∂x⁴ − H_w ∂²h/∂x² + m ∂²h/∂t² − L_aero and torsion '
            'I_α ∂²α/∂t² − G J ∂²α/∂x² − M_ae might curb curvature spikes if wind loads are '
            'estimated; without wind data, sparse inversion is ill-posed.'
        ),
    },
    'skill': {
        'filename': 'bridge-flutter-pinn-twin-SKILL.md',
        'name': 'bridge-flutter-pinn-twin',
        'description': (
            'Explanatory structural and wind companion on Scanlan bridge flutter derivatives, '
            'reduced velocity U/(f_alpha B), and proposed PINN sensing (not a design method).'
        ),
        'rules': [
            (
                'Explanation, not a bridge, structural, or wind design method: none of these '
                'assumed model numbers (B = 36.0 m, f_alpha = 0.235 Hz, U_crit = 76.4 m/s, '
                '+2.84%, 1.42%) may be used on a real bridge or structure.'
            ),
            (
                'Compute U_red = U / (f_alpha * B) and K = 2 * pi / U_red (about 6.15 and '
                '1.02 at U = 52.0 m/s, B = 36.0 m, f_alpha = 0.235 Hz).'
            ),
            (
                'Keep 1971 2B^2 moment scaling separate from 1994-1996 B^2 scaling: zeta_net = '
                'zeta_s - (rho * B^4 / (2 * I_alpha)) * A_2*^(1971)(K) with A_2*^(1996) = 2 * '
                'A_2*^(1971).'
            ),
            (
                'Separate computed U_red and the 76.4 m/s switch from untested fixed-text '
                'readouts (+2.84% damping, 1.42% PINN error); unmeasured wind makes sparse '
                'stress estimation ill-posed.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.1',
            'date': '2026-11-14',
            'summary': (
                'REV 1.1 (Redated 2026-11-14): Grounding revision. U_crit = 76.4 m/s, +2.84% '
                'damping, and 1.42% PINN error are labeled fixed illustrative estimates (no '
                'wind-tunnel test or trained network; compliance claims withdrawn), citing '
                'Scanlan & Tomko 1971, Billah & Scanlan 1991, Sarkar et al. 1994, Jain et al. '
                '1996, Chan et al. 2006, Ya et al. 2011, Yang et al. 2015, and Al-Adly & '
                'Kripakaran 2024.'
            ),
            'opus': (
                'Review: primary DOIs checked in Crossref and Scite with zero retractions, '
                'Scanlan 2B² moment scaling noted, and fixed-text readouts labeled.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-02',
            'summary': (
                'REV 1.0 (Published 2026-11-02): Volume IV monograph pairing Scanlan flutter '
                'derivatives with Raissi, Perdikaris & Karniadakis PINNs (DOI '
                '10.1016/j.jcp.2018.10.045).'
            ),
            'opus': (
                'Initial check: U_crit = 76.4 m/s and 1.42% figures reviewed; "Verified" '
                'withdrawn in REV 1.1 as untested model estimates.'
            ),
        },
    ],
    'volume': 4,
    'volume_code': 'VOL. 04',
    'reading_time': '10 MIN READ',
    'word_count': '2,570 WORDS',
    'scite': dict(_SCITE_RECORD),
}

LONGFORM_DATA = {
    'why_it_matters': (
        "Above a critical wind speed, a deck's twisting can grow until girders or hangers fail. Modern crossings "
        'shape the deck or open a gap down its middle so that the wind feeds the twist less.'
    ),
    'reading_time': '10 MIN READ',
    'word_count': '2,570 WORDS',
    'scite': dict(_SCITE_RECORD),
    'act1_title': 'Act I — The day Tacoma Narrows twisted apart',
    'act1_dropcap': _DROPCAP,
    'act1_plain_bridge': _PLAIN_BRIDGE,
    'act1_body': (
        'Modern crossings are shaped to weaken that feedback. Some use streamlined box girders. Others open a gap '
        'down the middle of the deck, and wind-tunnel studies of such twin-box decks suggest the slot may change the '
        'timing of the air pressure on the deck. Watching a span several kilometers long is a separate problem, '
        'because the sensors sit at separate points with long stretches between them.\n\nScanlan and Tomko (1971, DOI '
        '10.1061/JMCEA3.0001526; 1,027 citing publications in Scite, checked 2026-12-19) measured flutter '
        'derivatives on wind-tunnel deck models. Billah and Scanlan (1991, DOI 10.1119/1.16590) showed why forced '
        'resonance failed on Tacoma Narrows: self-excited torsional flutter drove the span. Wind-tunnel studies on '
        'twin-box decks suggest a central slot may alter pressure phase (Yang et al. 2015, DOI '
        '10.1061/(ASCE)BE.1943-5592.0000645). Monitoring kilometer-scale spans faces discrete sensor spacing, as on '
        'Tsing Ma (Chan et al. 2006, DOI 10.1016/j.engstruct.2005.09.018). Raissi, Perdikaris, and Karniadakis '
        '(2019, DOI 10.1016/j.jcp.2018.10.045; 30,872 citing publications) added equation residuals to network loss, '
        'tested on plates by Al-Adly and Kripakaran (2024, DOI 10.1017/dce.2024.4). Whether sparse gauges could '
        'estimate weld stress on a bridge is not yet verified; CSI 05 12 00 and AASHTO Load and Resistance Factor '
        'Design (LRFD) name scope only.'
    ),
    'act1_stakes': (
        'Static wind rules treat gusts as steady drag and miss how a flexing girder may alter '
        'its wake. In strong wind, a deck may enter torsional or coupled flutter (Jain, Jones '
        '& Scanlan 1996, DOI 10.1061/(ASCE)0733-9445(1996)122:7(716)). Below flutter onset, '
        'storm buffeting adds global cycles while wheel loads initiate local root and toe '
        'fatigue cracks in rib-to-deck welds of orthotropic steel decks (Ya, Yamada & Ishikawa '
        '2011, DOI 10.1061/(ASCE)BE.1943-5592.0000181). Pairing aeroelastic derivatives with '
        'physics-guided models might help focus inspection under stated assumptions, though '
        'that untested aim is not verified.'
    ),
    'pullquote': "Above a critical wind speed, the wind stops resisting the deck's twist and feeds energy into every swing.",
    'chronology': [
        (
            '1940',
            'First Tacoma Narrows Bridge fails at about 19 m/s under about 0.2 Hz torsional '
            'oscillation.',
        ),
        (
            '1971',
            'Scanlan & Tomko publish measured airfoil and bridge-deck flutter derivatives.',
        ),
        (
            '1991–1996',
            'Billah & Scanlan clarify Tacoma Narrows; Sarkar et al. (1994) and Jain et al. '
            '(1996) formalize coupled derivatives.',
        ),
        (
            '2006–2015',
            'Chan et al. (2006) trial Tsing Ma fiber-Bragg sensors; Ya et al. (2011) test weld '
            'fatigue; Yang et al. (2015) test slotted twin boxes.',
        ),
        (
            '2019–2024',
            'Raissi et al. (2019) introduce PINNs, tested on plates by Al-Adly & Kripakaran '
            '(2024); bridge stress estimation here remains untested.',
        ),
    ],
    'act2_title': (
        'Act II — How It Works: Scanlan Flutter Scaling & Proposed Residual Sensing'
    ),
    'act2_analogy': (
        'Hold your palm flat out a car window in steady airflow. Tilt the leading edge up and '
        'rushing air twists your wrist further; slotted twin-box decks vent air between boxes '
        'and may shift that pressure phase. The analogy stops at support restraint: an arm '
        'pivots at one shoulder, whereas continuous cables couple bounce and twist.'
    ),
    'act2_plain_primer': (
        'Our interactive plate separates browser calculations from two untested fixed-text '
        'reference cards. Mean Wind Velocity sweeps from 20.0 to 85.0 meters per second on an '
        'assumed 36.0-meter deck at 0.235 cycles per second (about 6.15 reduced velocity at '
        'default wind). Dragging it updates Reduced Wind Velocity, reduced frequency, the '
        'curve marker, and Bridge Aeroelastic Verdict at 76.4 meters per second, while Net '
        'Torsional Damping stays fixed text at +2.84 percent. PINN Physics Loss Weight sweeps '
        'from 0.10 to 2.00, updating its label while PINN Virtual Stress Error stays fixed '
        'text at 1.42 percent.'
    ),
    'distill_diagram': {
        'analogy_title': 'Hand Tilted in Airflow',
        'analogy_sub': 'Upward tilt catches wind and twists your wrist further',
        'force_a_title': 'Mean Wind Velocity',
        'force_a_sub': 'Raises U/(f_α B) toward the 76.4 m/s model threshold',
        'force_b_title': 'PINN Loss Weight',
        'force_b_sub': 'Weights proposed residuals; 1.42% stress card stays fixed text',
        'threshold_title': 'Model Flutter Boundary',
        'threshold_pass': 'U < 76.4 m/s (model): net damping assumed positive',
        'threshold_fail': 'U ≥ 76.4 m/s (model): illustrative self-excited flutter',
    },
    'act2_intuition': (
        'A deck of width B in crosswind U moves in heave h(x,t) and torsion α(x,t). With '
        'torsional frequency f_α and circular frequency ω = 2π f_α, reduced velocity is '
        'U_red = U / (f_α B) and reduced frequency is K = B ω / U = 2π / U_red. With air '
        'density ρ, Scanlan and Tomko (1971, DOI 10.1061/JMCEA3.0001526) scaled lift by '
        '(1/2) ρ U² (2 B) and moment by (1/2) ρ U² (2 B²) via derivatives H_i*(K) and '
        'A_i*(K). Sarkar, Jones, and Scanlan (1994, DOI '
        '10.1061/(ASCE)0733-9399(1994)120:8(1718)) and Jain, Jones, and Scanlan (1996, DOI '
        '10.1061/(ASCE)0733-9445(1996)122:7(716)) used (1/2) ρ U² B and (1/2) ρ U² B², where '
        'A_2*^(1996) = 2 A_2*^(1971) shifts the denominator from 2 I_α to 4 I_α. With '
        'structural damping ratio ζ_s and per-span inertia I_α (kg·m²/m), 1971 damping is '
        'ζ_net = ζ_s − (ρ B⁴ / [2 I_α]) A_2*(K). At B = 36.0 m, f_α = 0.235 Hz, and U = '
        '52.0 m/s, U_red = 6.15 and K = 1.02; +2.84% and U_crit = 76.4 m/s are fixed '
        'illustrative estimates, and L_total = L_data + λ_pde ‖R_pde‖² (1.42% fixed text) is '
        'an untested proposal.'
    ),
    'act2_deepening': (
        'As a qualitative picture, leading-edge separation can act in phase with pitch '
        'velocity; when A_2*(K) turns positive, wind may inject torsional energy (Billah & '
        'Scanlan 1991, DOI 10.1119/1.16590). Wind-tunnel tests on twin-box sections suggest a '
        'central slot modifies gap venting and pressure phase, raising critical flutter speed '
        'when suited to the section (Yang et al. 2015, DOI '
        '10.1061/(ASCE)BE.1943-5592.0000645). Automatic differentiation evaluates fourth-order '
        'derivatives without grid-difference noise (Raissi et al. 2019, DOI '
        '10.1016/j.jcp.2018.10.045; Al-Adly & Kripakaran 2024, DOI 10.1017/dce.2024.4), yet '
        'unmeasured gusts L_aero and M_ae leave 8-sensor stress estimation ill-posed without '
        'wind-load estimates.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Reduced Velocity & K): Sweep U_wind from 35.0 to 78.0 m/s. U/(f_α B) '
            'climbs from about 4.14 (K = 1.52) to 9.22 (K = 0.68), flipping the verdict at '
            '76.4 m/s while +2.84% stays fixed text.'
        ),
        (
            'Experiment 2 (PINN Loss Weight Label): Move λ_pde from 0.10 to 2.00 to update '
            'λ = … and the SVG note while 1.42% remains fixed untested text.'
        ),
        (
            'Experiment 3 (Four-Stage Stepper): Step Stages 1–4 across modal parameters, '
            'Scanlan 2B² scaling, ill-posed wind caveats, and proposed weld-fatigue scope.'
        ),
    ],
    'act4_title': 'Act IV — Sparse Monitoring Caveats & Open Research Questions',
    'act4_human_ai': (
        'Fiber-Bragg-grating (FBG) sensors were trialed on the Tsing Ma Bridge (Chan et al. '
        '2006, DOI 10.1016/j.engstruct.2005.09.018). As an untested proposal, sparse FBG and '
        'accelerometer data might pair with plate PINNs (Al-Adly & Kripakaran 2024, DOI '
        '10.1017/dce.2024.4) or Sparse Identification of Nonlinear Dynamics (SINDy) regression '
        '(Brunton et al. 2016, DOI 10.1073/pnas.1517384113) when estimating orthotropic deck '
        'weld loading under stated assumptions (Ya et al. 2011, DOI '
        '10.1061/(ASCE)BE.1943-5592.0000181). Scite tallies were checked on 2026-12-19 (DOI '
        '10.1162/qss_a_00146).'
    ),
    'act4_deepening': (
        'Optical gauges record local strain at discrete stations (Chan et al. 2006, DOI '
        '10.1016/j.engstruct.2005.09.018), whereas wheel loads nucleate fatigue cracks at '
        'welded U-rib-to-deck joints (Ya, Yamada & Ishikawa 2011, DOI '
        '10.1061/(ASCE)BE.1943-5592.0000181). Two caveats bound any proposed beam PINN: global '
        'beam equations could miss weld-toe notches without local submodeling, and surrogates '
        'may miscalibrate in extreme winds outside training records. Separating measured '
        'derivatives from fixed untested estimates keeps claims honest.'
    ),
    'cf_bridge': 'Standalone civil engineering explanation; untested proposal, not a design method.',
    'sources': [
        (
            'Scanlan, R. H., & Tomko, J. J. (1971). Airfoil and Bridge Deck Flutter '
            'Derivatives. J. Eng. Mech. Div. (ASCE), 97(6), 1717–1737. DOI: '
            '10.1061/JMCEA3.0001526.'
        ),
        (
            'Billah, K. Y., & Scanlan, R. H. (1991). Resonance, Tacoma Narrows bridge failure, '
            'and undergraduate physics textbooks. Am. J. Phys., 59(2), 118–124. DOI: '
            '10.1119/1.16590.'
        ),
        (
            'Sarkar, P. P., Jones, N. P., & Scanlan, R. H. (1994). Identification of '
            'Aeroelastic Parameters of Flexible Bridges. J. Eng. Mech., 120(8), 1718–1742. '
            'DOI: 10.1061/(ASCE)0733-9399(1994)120:8(1718).'
        ),
        (
            'Jain, A., Jones, N. P., & Scanlan, R. H. (1996). Coupled Flutter and Buffeting '
            'Analysis of Long-Span Bridges. J. Struct. Eng., 122(7), 716–725. DOI: '
            '10.1061/(ASCE)0733-9445(1996)122:7(716).'
        ),
        (
            'Simiu, E., & Scanlan, R. H. (1996). Wind Effects on Structures: Fundamentals and '
            'Applications to Design (3rd ed.). Wiley.'
        ),
        (
            'Chan, T. H. T., Yu, L., Tam, H. Y., Ni, Y. Q., Liu, S. Y., Chung, W. H., & '
            'Cheng, L. K. (2006). Fiber Bragg grating sensors for structural health monitoring '
            'of Tsing Ma bridge: Background and experimental observation. Eng. Struct., 28(5), '
            '648–659. DOI: 10.1016/j.engstruct.2005.09.018.'
        ),
        (
            'Ya, S., Yamada, K., & Ishikawa, T. (2011). Fatigue Evaluation of Rib-to-Deck '
            'Welded Joints of Orthotropic Steel Bridge Deck. J. Bridge Eng., 16(4), 492–499. '
            'DOI: 10.1061/(ASCE)BE.1943-5592.0000181.'
        ),
        (
            'Yang, Y., Wu, T., Ge, Y., & Kareem, A. (2015). Aerodynamic Stabilization '
            'Mechanism of a Twin Box Girder with Various Slot Widths. J. Bridge Eng., 20(3), '
            '04014067. DOI: 10.1061/(ASCE)BE.1943-5592.0000645.'
        ),
        (
            'Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016). Discovering governing '
            'equations from data by sparse identification of nonlinear dynamical systems. '
            'PNAS, 113(15), 3932–3937. DOI: 10.1073/pnas.1517384113.'
        ),
        (
            'Raissi, M., Perdikaris, P., & Karniadakis, G. E. (2019). Physics-informed neural '
            'networks: A deep learning framework for solving forward and inverse problems '
            'involving nonlinear partial differential equations. J. Comput. Phys., 378, '
            '686–707. DOI: 10.1016/j.jcp.2018.10.045.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
            'context of citations and classifies their intent using deep learning. Quant. Sci. '
            'Stud., 2(3), 882–898. DOI: 10.1162/qss_a_00146.'
        ),
        (
            'Al-Adly, A. I. F., & Kripakaran, P. (2024). Physics-informed neural networks for '
            'structural health monitoring: a case study for Kirchhoff-Love plates. '
            'Data-Centric Eng., 5, e6. DOI: 10.1017/dce.2024.4.'
        ),
        'AASHTO (2024). AASHTO LRFD Bridge Design Specifications (10th ed.) & CSI 05 12 00.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" '
        'aria-labelledby="tp-e07-svg-title">\n'
        '            <title id="tp-e07-svg-title">Illustrative twin-box bridge girder '
        'schematic and model threshold U_crit = 76.4 m/s (not wind-tunnel data)</title>\n'
        '            <line x1="40" y1="185" x2="640" y2="185" stroke="currentColor" '
        'stroke-opacity="0.35"/>\n'
        '            <path d="M 55 45 Q 200 155 345 45" fill="none" stroke="var(--tp-prussian)" '
        'stroke-width="2.5"/>\n'
        '            <line x1="115" y1="88" x2="115" y2="132" stroke="currentColor" '
        'stroke-width="1.2" stroke-dasharray="3,2"/>\n'
        '            <line x1="200" y1="100" x2="200" y2="132" stroke="currentColor" '
        'stroke-width="1.2" stroke-dasharray="3,2"/>\n'
        '            <line x1="285" y1="88" x2="285" y2="132" stroke="currentColor" '
        'stroke-width="1.2" stroke-dasharray="3,2"/>\n'
        '            <g id="tp-e07-deck-group" transform="translate(200, 134) rotate(-3.2)">\n'
        '              <polygon points="-115,-8 -14,-8 -22,8 -98,8" fill="var(--tp-stone)" '
        'stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '              <polygon points="14,-8 115,-8 98,8 22,8" fill="var(--tp-stone)" '
        'stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '              <circle cx="-65" cy="0" r="4.5" fill="var(--tp-verdigris)"/>\n'
        '              <circle cx="65" cy="0" r="4.5" fill="var(--tp-verdigris)"/>\n'
        '              <circle cx="0" cy="0" r="5" fill="var(--tp-minium)"/>\n'
        '            </g>\n'
        '            <path id="tp-e07-wind-stream" d="M 35 134 Q 140 118 200 134 T 365 130" '
        'fill="none" stroke="var(--tp-verdigris)" stroke-width="2" stroke-dasharray="6,4"/>\n'
        '            <line x1="385" y1="22" x2="385" y2="195" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="55" y="26" font-size="11" font-weight="600" '
        'fill="currentColor">Twin-Box Girder Schematic (B = 36 m, f_α = 0.235 Hz)</text>\n'
        '            <text id="tp-e07-svg-flutter-text" x="48" y="172" font-size="9.8" '
        'fill="var(--tp-verdigris)">U/(f_α B) = 6.15 · K = 1.02 · U_crit = 76.4 m/s (model)'
        '</text>\n'
        '            <text x="394" y="26" font-size="9.5" font-weight="600" '
        'fill="currentColor">Illustrative Threshold Schematic (20–85 m/s)</text>\n'
        f'            <path id="tp-e07-damping-curve" data-custom-curve="1" '
        f'd="{_SVG_CURVE_D}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.5"/>\n'
        '            <line x1="405" y1="160" x2="640" y2="160" stroke="var(--tp-minium)" '
        'stroke-width="1.5" stroke-dasharray="4,3"/>\n'
        '            <circle id="tp-e07-op-dot" cx="520.8" cy="139.6" r="6" '
        'fill="var(--tp-verdigris)"/>\n'
        '            <text x="410" y="154" font-size="9.2" fill="var(--tp-minium)">Assumed '
        'Threshold U_crit = 76.4 m/s</text>\n'
        '            <text id="tp-e07-pinn-text" x="405" y="178" font-size="9.5" '
        'fill="var(--tp-prussian)">λ_pde = 1.00 · 1.42% stress ref (fixed text, untested)'
        '</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Wind tunnel with a brass wedge model and a glowing teal wake curling off its trailing '
        'edge.'
    ),
    'caption': (
        'Conceptual Vision Plate E.07-V (Imagining What It Would Look Like) · AI-generated '
        'illustration of a brass wedge model in a wind tunnel: artistic impression only, not a '
        'measured bridge girder or wind-tunnel test.'
    ),
}

DISPATCH = {
    'kicker': 'FRONTIER CIVIL ENGINEERING DISPATCH · SCANLAN FLUTTER & SPARSE SENSING',
    'headline': 'Could Physics-Informed Neural Networks Aid Sparse Bridge Stress Estimation?',
    'body': (
        "Pairs Scanlan's flutter derivatives (DOI 10.1061/JMCEA3.0001526; Jain et al. 1996, "
        'DOI 10.1061/(ASCE)0733-9445(1996)122:7(716)) and twin-box slot mechanics (Yang et al. '
        '2015, DOI 10.1061/(ASCE)BE.1943-5592.0000645) with plate PINNs (Raissi et al. 2019, '
        'DOI 10.1016/j.jcp.2018.10.045; Al-Adly & Kripakaran 2024, DOI 10.1017/dce.2024.4); '
        'untested proposal.'
    ),
}

META_3D = (
    'Scanlan Aeroelastic Flutter Surface (Uncalibrated Heightfield)',
    'X: Spanwise Coordinate · Z: Wind Ratio · Y: Illustrative Uncalibrated Surface',
)

ES_TRANSLATION = {
    'act1_title_es': 'Acto I — El día que el Tacoma Narrows se retorció hasta caer',
    'title_es': (
        'Flameo Aeroelástico de Puentes Colgantes de Gran Claro, Derivadas de Scanlan y '
        'Gemelos Digitales PINN'
    ),
    'subtitle_es': (
        'Una explicación, no un método de diseño estructural ni eólico: cómo las derivadas de '
        'Robert Scanlan describen un tablero de doble cajón con una propuesta no probada de '
        'monitoreo.'
    ),
    'why_es': (
        'Por encima de una velocidad crítica del viento, la torsión del tablero puede crecer hasta que fallen las vigas o las péndolas. Los cruces modernos perfilan el tablero o le abren una ranura central para que el viento alimente '
        'menos ese giro.'
    ),
    'plain_es': (
        'Un puente colgante actúa menos como calzada fija y más como un ala sujeta sobre el '
        'agua. Las ráfagas cotidianas tuercen el tablero y el amortiguamiento del acero suele '
        'apagarlas. Sobre una velocidad crítica ese margen puede perderse. El aire empuja en '
        'fase con la torsión y mete energía en cada ciclo, como en Tacoma Narrows en 1940. Las '
        'oscilaciones pueden crecer hasta dañar péndolas o vigas. Los cruces modernos perfilan '
        'el cajón o abren una ranura central para reducir esa retroalimentación. También se '
        'estudia estimar esfuerzos entre pocos sensores. Este folio une esa física con una '
        'propuesta no probada de redes guiadas por ecuaciones, sin puente instrumentado ni red '
        'entrenada. Este folio es una explicación, no un método de diseño estructural, eólico '
        'ni de puentes, y ninguno de sus números supuestos puede usarse en un puente o '
        'estructura real.'
    ),
    'deep_es': (
        'Bajo el escalamiento 2B² de Scanlan y Tomko (1971, DOI 10.1061/JMCEA3.0001526) con '
        'inercia por metro I_α (kg·m²/m), ζ_net = ζ_s − (ρ B⁴ / [2 I_α]) A_2*^(1971)(K) = '
        'ζ_s − (ρ B⁴ / [4 I_α]) A_2*^(1996)(K), donde Sarkar et al. (1994, DOI '
        '10.1061/(ASCE)0733-9399(1994)120:8(1718)) y Jain et al. (1996, DOI '
        '10.1061/(ASCE)0733-9445(1996)122:7(716)) cumplen A_2*^(1996) = 2 A_2*^(1971). La '
        'ranura central modifica la fase de presiones (Yang et al. 2015, DOI '
        '10.1061/(ASCE)BE.1943-5592.0000645). Como propuesta no probada, vincula sensores '
        'ópticos (Chan et al. 2006, DOI 10.1016/j.engstruct.2005.09.018) con residuos PINN en '
        'placas (Raissi et al. 2019, DOI 10.1016/j.jcp.2018.10.045; Al-Adly y Kripakaran 2024, '
        'DOI 10.1017/dce.2024.4) frente a fatiga en uniones costilla-tablero '
        '(Ya et al. 2011, DOI 10.1061/(ASCE)BE.1943-5592.0000181). Con B = 36.0 m y f_α = '
        '0.235 Hz, el deslizador calcula U/(f_α B) y K y cambia el estado en 76.4 m/s; +2.84 % '
        'y 1.42 % son textos fijos ilustrativos no calculados.'
    ),
    'act1_dropcap_es': (
        'El 7 de noviembre de 1940, cuatro meses después de abrir, el primer puente de Tacoma Narrows se retorció '
        'hasta romperse sobre Puget Sound. El viento era constante, de unos diecinueve metros por segundo, y la '
        'calzada colgante de acero giraba de un lado a otro más o menos una vez cada cinco segundos antes de caer al '
        'agua. ¿Por qué un viento constante haría que un puente se torciera cada vez más? En las aulas se culpó a una '
        'resonancia forzada con los remolinos que se desprenden en la estela del tablero. Pero esos remolinos se '
        'sucedían unas cinco veces más rápido que el giro del tablero. En 1971, Robert Scanlan y John Tomko midieron '
        'cómo empuja el aire sobre un tablero en movimiento, y en 1991 Yusuf Billah y Scanlan aclararon qué impulsó '
        'la falla: la torsión era autoexcitada, y el propio movimiento del tablero tomaba energía del viento. Este '
        'folio es una explicación, no un método de diseño estructural, eólico ni de puentes, y ninguno de sus '
        'números supuestos puede usarse en un puente o estructura real.'
    ),
    'act1_body_es': (
        'Los cruces modernos se diseñan para debilitar esa retroalimentación. Algunos usan cajones de perfil '
        'aerodinámico. Otros abren una ranura a lo largo del centro del tablero, y los estudios en túnel de viento '
        'de esos tableros de doble cajón sugieren que la ranura puede cambiar el momento en que la presión del aire '
        'actúa sobre el tablero. Vigilar un claro de varios kilómetros es otro problema, porque los sensores están '
        'en puntos separados, con tramos largos entre uno y otro.\n\nScanlan y Tomko (1971, DOI '
        '10.1061/JMCEA3.0001526; 1,027 citas en Scite al 2026-12-19) midieron derivadas de flameo en túnel de '
        'viento, y Billah y Scanlan (1991, DOI 10.1119/1.16590) explicaron el flameo torsional autoexcitado de '
        'Tacoma Narrows. En doble cajón, una ranura central puede alterar la fase de presiones (Yang et al. 2015, '
        'DOI 10.1061/(ASCE)BE.1943-5592.0000645). En claros kilométricos los sensores son discretos, como en Tsing '
        'Ma (Chan et al. 2006, DOI 10.1016/j.engstruct.2005.09.018). Raissi, Perdikaris y Karniadakis (2019, DOI '
        '10.1016/j.jcp.2018.10.045; 30,872 citas) sumaron residuos físicos a la pérdida neuronal, enfoque probado en '
        'placas por Al-Adly y Kripakaran (2024, DOI 10.1017/dce.2024.4). No se ha comprobado si pocos sensores '
        'estiman esfuerzos en soldaduras de puentes; CSI 05 12 00 y AASHTO LRFD solo nombran el ámbito.'
    ),
    'act1_stakes_es': (
        'Las reglas estáticas tratan las ráfagas como arrastre fijo y omiten cómo una viga '
        'flexible altera su estela. Con viento fuerte, el tablero puede sufrir flameo torsional '
        'o acoplado (Jain, Jones y Scanlan 1996, DOI 10.1061/(ASCE)0733-9445(1996)122:7(716)). '
        'Antes del flameo, la turbulencia suma ciclos globales mientras las ruedas inician '
        'grietas de fatiga en soldaduras costilla-tablero de acero ortotrópico (Ya, Yamada e '
        'Ishikawa 2011, DOI 10.1061/(ASCE)BE.1943-5592.0000181). Unir derivadas aeroelásticas '
        'con modelos guiados por ecuaciones podría orientar la inspección bajo supuestos '
        'explícitos, objetivo aún no probado.'
    ),
    'pullquote_es': (
        'Por encima de una velocidad crítica, el viento deja de frenar el giro del tablero y le mete energía en cada '
        'oscilación.'
    ),
    'act2_analogy_es': (
        'Saca la palma plana por la ventanilla de un auto bajo flujo constante. Si inclinas '
        'hacia arriba el borde frontal, el aire tuerce aún más tu muñeca; los tableros de doble '
        'cajón ranurado ventilan aire entre ambos cajones y pueden desplazar esa fase de '
        'presión. La analogía termina en el apoyo: tu brazo pivota en un hombro, mientras los '
        'cables continuos acoplan flexión vertical y torsión.'
    ),
    'act2_plain_primer_es': (
        'Esta lámina separa cálculos del navegador de dos tarjetas fijas no probadas. Velocidad '
        'Media del Viento recorre de 20.0 a 85.0 m/s en un tablero supuesto de 36.0 m a 0.235 '
        'Hz (velocidad reducida inicial de 6.15). Al moverla actualizas la velocidad reducida, '
        'K, el punto en la curva y el veredicto en 76.4 m/s, mientras el amortiguamiento neto '
        'queda fijo en +2.84 %. Peso de Pérdida Física PINN recorre de 0.10 a 2.00 y cambia su '
        'etiqueta, mientras el error virtual PINN permanece fijo en 1.42 %.'
    ),
    'act2_intuition_es': (
        'Un tablero de ancho B bajo viento U oscila en flexión h(x,t) y torsión α(x,t). Con '
        'frecuencia f_α y ω = 2π f_α, U_red = U / (f_α B) y K = B ω / U = 2π / U_red. Con '
        'densidad ρ, Scanlan y Tomko (1971, DOI 10.1061/JMCEA3.0001526) escalaron sustentación '
        'con (1/2) ρ U² (2 B) y momento con (1/2) ρ U² (2 B²) vía H_i*(K) y A_i*(K). Sarkar, '
        'Jones y Scanlan (1994, DOI 10.1061/(ASCE)0733-9399(1994)120:8(1718)) y Jain, Jones y '
        'Scanlan (1996, DOI 10.1061/(ASCE)0733-9445(1996)122:7(716)) usaron (1/2) ρ U² B y '
        '(1/2) ρ U² B², donde A_2*^(1996) = 2 A_2*^(1971) pasa el denominador de 2 I_α a 4 I_α. '
        'Con ζ_s e I_α (kg·m²/m), en 1971 ζ_net = ζ_s − (ρ B⁴ / [2 I_α]) A_2*(K). En B = 36.0 '
        'm, f_α = 0.235 Hz y U = 52.0 m/s, U_red = 6.15 y K = 1.02; +2.84 % y 76.4 m/s son '
        'valores fijos ilustrativos, y L_total = L_data + λ_pde ‖R_pde‖² (1.42 % fijo) no está '
        'probada.'
    ),
    'act2_deepening_es': (
        'Cualitativamente, la separación en el borde de ataque puede ir en fase con el giro; si '
        'A_2*(K) es positiva, el viento inyecta energía torsional (Billah y Scanlan 1991, DOI '
        '10.1119/1.16590). En túnel de viento, una ranura central modifica ventilación y fase '
        'de presiones en doble cajón (Yang et al. 2015, DOI '
        '10.1061/(ASCE)BE.1943-5592.0000645). La diferenciación automática evalúa derivadas de '
        'cuarto orden sin ruido de malla (Raissi et al. 2019, DOI 10.1016/j.jcp.2018.10.045; '
        'Al-Adly y Kripakaran 2024, DOI 10.1017/dce.2024.4), pero sin medir L_aero y M_ae la '
        'inversión con 8 sensores queda mal planteada.'
    ),
    'act4_human_ai_es': (
        'Sensores FBG de fibra óptica se ensayaron en el puente Tsing Ma (Chan et al. 2006, DOI '
        '10.1016/j.engstruct.2005.09.018). Como propuesta no probada, datos dispersos de FBG y '
        'acelerómetros podrían combinarse con PINNs de placas (Al-Adly y Kripakaran 2024, DOI '
        '10.1017/dce.2024.4) o regresión SINDy (Brunton et al. 2016, DOI '
        '10.1073/pnas.1517384113) frente a cargas en soldaduras ortotrópicas bajo supuestos '
        'explícitos (Ya et al. 2011, DOI 10.1061/(ASCE)BE.1943-5592.0000181). Citas de Scite '
        'consultadas el 2026-12-19 (DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening_es': (
        'Los sensores ópticos miden deformación en puntos discretos (Chan et al. 2006, DOI '
        '10.1016/j.engstruct.2005.09.018), mientras las ruedas nuclean fatiga en soldaduras '
        'costilla-tablero (Ya, Yamada e Ishikawa 2011, DOI '
        '10.1061/(ASCE)BE.1943-5592.0000181). Dos límites acotan una PINN de viga: la teoría '
        'global omite entallas locales sin submodelado, y un modelo sustituto puede '
        'descalibrarse en tormentas fuera de sus datos. Separar derivadas medidas de cifras '
        'fijas no probadas mantiene honesto el alcance.'
    ),
    'disc_body_es': (
        'Relaciona las derivadas de flameo de Scanlan (DOI 10.1061/JMCEA3.0001526; Jain et al. '
        '1996, DOI 10.1061/(ASCE)0733-9445(1996)122:7(716)) y la mecánica de ranura en doble '
        'cajón (Yang et al. 2015, DOI 10.1061/(ASCE)BE.1943-5592.0000645) con PINNs en placas '
        '(Raissi et al. 2019, DOI 10.1016/j.jcp.2018.10.045; Al-Adly y Kripakaran 2024, DOI '
        '10.1017/dce.2024.4); propuesta no probada.'
    ),
    'steps_es': [
        (
            'Etapa 1 (Cinemática modal): Tablero supuesto B = 36.0 m con flexión f_h = 0.095 Hz '
            'y torsión f_α = 0.235 Hz; estimaciones ilustrativas, no de un puente medido.'
        ),
        (
            'Etapa 2 (Escalamiento de Scanlan): Bajo el escalamiento de momento 2B² de 1971 con '
            'I_α por metro, A_2*(K) < 0 puede oponerse al giro; U se compara con un umbral '
            'supuesto U_crit = 76.4 m/s.'
        ),
        (
            'Etapa 3 (Pérdida PINN propuesta): Penalizar residuos de flexión y torsión R_pde en '
            'L_total = L_data + λ_pde ‖R_pde‖² podría apoyar una estimación no probada con 8 '
            'sensores; no se entrenó ninguna red.'
        ),
        (
            'Etapa 4 (Alcance de fatiga en soldaduras): Las estimaciones de esfuerzo '
            'costilla-tablero (Ya et al. 2011) podrían cotejarse con criterios LRFD; aquí no se '
            'ejecuta ningún cálculo normativo.'
        ),
    ],
    'rules_es': [
        (
            'Explicación, no un método de diseño estructural, eólico ni de puentes: ninguno de '
            'estos números supuestos (B = 36.0 m, f_alpha = 0.235 Hz, U_crit = 76.4 m/s, '
            '+2.84 %, 1.42 %) puede usarse en un puente o estructura real.'
        ),
        (
            'Calcula U_red = U / (f_alpha * B) y K = 2 * pi / U_red (alrededor de 6.15 y 1.02 '
            'con U = 52.0 m/s, B = 36.0 m, f_alpha = 0.235 Hz).'
        ),
        (
            'Separa el escalamiento de momento 2B^2 de 1971 del escalamiento B^2 de 1994-1996: '
            'zeta_net = zeta_s - (rho * B^4 / (2 * I_alpha)) * A_2*^(1971)(K) con '
            'A_2*^(1996) = 2 * A_2*^(1971).'
        ),
        (
            'Distingue U_red calculada y el cambio en 76.4 m/s de las lecturas fijas no '
            'probadas (+2.84 % de amortiguamiento, 1.42 % de error PINN); el viento no medido '
            'deja mal planteada la inversión dispersa.'
        ),
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Velocidad reducida y K): Recorre U_wind de 35.0 a 78.0 m/s. '
            'U/(f_α B) sube de cerca de 4.14 (K = 1.52) a 9.22 (K = 0.68), cambiando el '
            'veredicto en 76.4 m/s mientras +2.84 % sigue como texto fijo.'
        ),
        (
            'Experimento 2 (Etiqueta de peso PINN): Mueve λ_pde de 0.10 a 2.00 para actualizar '
            'λ = … y la nota del esquema SVG mientras 1.42 % permanece como texto fijo no '
            'probado.'
        ),
        (
            'Experimento 3 (Secuencia de cuatro etapas): Recorre las Etapas 1–4 entre '
            'parámetros modales, escalamiento 2B² de Scanlan, límites por viento no medido y '
            'alcance propuesto de fatiga.'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Mano inclinada en el viento',
        'analogy_sub': 'Inclinar la palma atrapa el flujo y tuerce más tu muñeca',
        'force_a_title': 'Velocidad media del viento',
        'force_a_sub': 'Eleva U/(f_α B) hacia el umbral supuesto de 76.4 m/s',
        'force_b_title': 'Peso de pérdida PINN',
        'force_b_sub': 'Pondera residuos propuestos; la tarjeta de 1.42 % sigue fija',
        'threshold_title': 'Frontera ilustrativa de flameo',
        'threshold_pass': 'U < 76.4 m/s (modelo): amortiguamiento neto supuesto positivo',
        'threshold_fail': 'U ≥ 76.4 m/s (modelo): flameo autoexcitado ilustrativo',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA LATERAL E.07-A · FLAMEO EN TACOMA NARROWS FRENTE A RESONANCIA POR VÓRTICES',
        'body': (
            'El desprendimiento de Strouhal f_s = St · U / D daba cerca de 1 Hz a U = 19 m/s '
            '(con peralte D ≈ 2.4 m y St ≈ 0.11 en Billah y Scanlan 1991, DOI 10.1119/1.16590), '
            'mientras Tacoma Narrows giraba cerca de 0.2 Hz bajo flameo autoexcitado '
            '(A_2*(K) > 0).'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA LATERAL E.07-B · LÍMITE POR VIENTO NO MEDIDO EN RESIDUOS DISPERSOS',
        'body': (
            'Penalizar la flexión E I ∂⁴h/∂x⁴ − H_w ∂²h/∂x² + m ∂²h/∂t² − L_aero y la torsión '
            'I_α ∂²α/∂t² − G J ∂²α/∂x² − M_ae podría atenuar picos de curvatura si se estima el '
            'viento; sin datos eólicos, la inversión dispersa queda mal planteada.'
        ),
    },
}
