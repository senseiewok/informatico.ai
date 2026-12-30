#!/usr/bin/env python3
"""Folio E.08 (ENGINEERING): Earth-Pressure-Balance Tunnel Boring Machines (EPB-TBM), Peck–Mair Gaussian Settlement Troughs & GNN Subsurface Digital Twins."""
from __future__ import annotations

SLUG = 'e08'

PILLAR = 'engineering'

_SCITE_RECORD = {
    'doi': '10.1680/geot.1993.43.2.315',
    'fetched_on': '2026-12-29',
    'citing_publications': 626,
    'total_smart_citations': 231,
    'supporting': 7,
    'mentioning': 200,
    'contrasting': 0,
    'unclassified': 24,
    'retracted': False,
    'summary': (
        'In the Scite index on 2026-12-29 (ML citation classification; Nicholson et al. 2021, '
        'DOI 10.1162/qss_a_00146), Mair, Taylor & Bracegirdle 1993 '
        '(DOI 10.1680/geot.1993.43.2.315) had 626 citing publications (231 classified '
        'statements: 7 supporting, 200 mentioning, 0 contrasting, 24 unclassified) and no '
        'retraction notice. Those counts describe that paper, not this teaching folio.'
    ),
}

_DROPCAP = (
    'Miners worked inside thirty-six cast-iron cells, advancing timber boards a few inches at a '
    'time while bricklayers built the masonry arch right behind them. This was the Thames Tunnel '
    'in London, begun in 1825. Its iron frames disturbed the ground overhead and left engineers '
    'with a lasting question: how does removing earth deep underground reshape the street and '
    'buildings above? The frames formed a tunneling shield, patented in 1818 by the French-born '
    'engineer Marc Isambard Brunel. Common accounts recall the shipworm, a marine mollusk that '
    'rasps through wet timber and lines its burrow as it goes. After river floods and a '
    'seven-year halt, Marc and Isambard Kingdom Brunel opened the tunnel in 1843 under an '
    'active port. Everything here is an untested teaching model, not a geotechnical or '
    'structural design method, and none of its numbers may be used on a real tunnel or structure.'
)

_PLAIN_BRIDGE = (
    'Digging a subway tunnel under a busy city works like drawing sand from an hourglass base. '
    'About twenty meters down, a boring machine cuts wet clay and may relieve part of the '
    "earth's support pressure. Small inward movements could let nearby soil creep into narrow "
    'gaps around the moving shield. Because saturated clay deforms with little immediate volume '
    'change, deep movement may spread upward through the overlying ground. At street level, a '
    'wide, shallow bowl-shaped dip can form. When one side of a brick building sinks more than '
    'the other, mortar joints might crack and buried pipes could strain. Crews limit that dip by '
    'holding pressurized soil paste against the cutting face and injecting grout behind each '
    'concrete ring. This page also sketches an untested graph-network forecast idea that is not '
    'yet verified; none of its simulated estimates may be used on a real project.'
)

FOLIO = {
    'folio_id': 'E.08',
    'slug': 'e08',
    'pillar': 'engineering',
    'category_code': 'E',
    'title': (
        'Earth-Pressure-Balance Tunnel Boring Machines (EPB-TBM), Peck–Mair Gaussian Settlement '
        'Troughs & GNN Subsurface Digital Twins'
    ),
    'subtitle': (
        'An explanatory geotechnical model, not a tunneling or structural design method: how '
        'Peck and Mair model surface settlement troughs S(y) = S_max exp(−y² / 2i²), paired '
        'with an untested GNN twin proposal; no number here belongs on a real tunnel.'
    ),
    'date_published': '2026-11-02',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.1',
    'status_badge': 'CIVIL & GEOTECH TUNNELING · REV 1.1',
    'primary_kernel': 'skills/engineering/e08/verify_e08_peck_mair_tbm.py',
    'kernel_verdict': 'Checked against stdlib Peck–Mair Gaussian & Simpson script',
    'kernel_verdict_es': 'Comprobado con el script stdlib Peck–Mair gaussiano y Simpson',
    'governing_law': (
        'S(y) = S_max exp(−y² / 2i²) · V_s = V_L (π D² / 4) · i = K (z_0 − z) · CSI 31 71 19'
    ),
    'governing_law_latex': (
        r"S(y) = S_{\max}\exp\left(-\frac{y^2}{2i^2}\right), \\ "
        r"V_s = V_L \frac{\pi D^2}{4}, \\ "
        r"i = K(z_0 - z), \\ "
        r"\mathrm{CSI\;31\;71\;19}"
    ),
    'colophon': {
        'identifier': 'E.08 · EPB-TBM & Peck–Mair Settlement · Teaching Model',
        'kernels': 'Peck–Mair Gaussian Trough · Simpson Quadrature · GNN Proposal',
        'benchmarks': 'D = 9.8 m · z_0 = 24.0 m · V_L = 0.75% ⇒ S_max = 18.8 mm (1 / 1,050)',
        'bridge': 'EPB Foam Conditioning ↔ Yield-Stress Rheology (analogy only)',
    },
    'sliders': [
        {
            'label': 'TBM Face Support Pressure (P_face)',
            'min': 80.0,
            'max': 360.0,
            'step': 5.0,
            'value': 210.0,
            'unit': ' kPa',
        },
        {
            'label': 'Geotechnical Volume Loss Ratio (V_L)',
            'min': 0.2,
            'max': 2.5,
            'step': 0.05,
            'value': 0.75,
            'unit': '%',
        },
    ],
    'steps': [
        (
            'Stage 1 (Assumed Chamber Pressure, Anagnostou & Kovári 1996, DOI '
            '10.1016/0886-7798(96)00017-X): Under stated assumptions at z_0 = 24.0 m, '
            'P_face = 210.0 kPa is an uncoupled point, not yet a soil-profile stability check.'
        ),
        (
            'Stage 2 (Soil Conditioning, Merritt & Mair 2006, DOI 10.1680/geot.2006.56.9.605; '
            'Budach & Thewes 2015, DOI 10.1016/j.tust.2015.08.006): Foam may condition soil in '
            'the screw conveyor; a slump of about 120 to 180 mm is an illustrative caveat.'
        ),
        (
            'Stage 3 (Peck–Mair Trough, DOI 10.1680/geot.1993.43.2.315): Under stated '
            'assumptions, V_L = 0.75% across D = 9.8 m estimates V_s = 0.566 m³/m, '
            'S_max = 18.8 mm at i = 12.0 m, and β_max = e^(−1/2) S_max / i ≈ 1 / 1,050.'
        ),
        (
            'Stage 4 (Proposed GNN Twin): Torque and grout data might suggest updates under '
            'the simulated β_max ≤ 1/500 model limit (cf. Skempton & MacDonald 1956, DOI '
            '10.1680/ipeds.1956.12202); untested proposal, not verified.'
        ),
    ],
    'readouts': [
        {
            'label': 'Surface Inflection Width (i = K z_0)',
            'label_es': 'Semiancho de inflexión (i = K z_0)',
            'value': '12.0 m (K = 0.50, z_0 = 24.0 m, surface clay)',
        },
        {
            'label': 'Centerline Max Settlement (Model, S_max)',
            'label_es': 'Asentamiento máximo central (modelo, S_max)',
            'value': '18.8 mm (at V_L = 0.75%, illustrative)',
        },
        {
            'label': 'Peak Inflection Slope (Model, β_max)',
            'label_es': 'Pendiente máxima de inflexión (modelo, β_max)',
            'value': '1 / 1,050 (≤ 1/500 model limit)',
        },
        {
            'label': 'Model Slope Window (Not a Design Check)',
            'label_es': 'Ventana del modelo (no es diseño)',
            'value': 'WITHIN MODEL WINDOW (ASSUMED FACE BALANCE)',
        },
    ],
    'spec_plate': {
        'division': 'CONCEPT NOTE · CSI 31 71 19 FILING LABEL (NOT A SPEC)',
        'title': '9.8 m EPB-TBM & Peck–Mair Settlement Teaching Concept Note',
        'body': (
            'Explanatory teaching note, not a project specification or tunneling design method: '
            'pressurized EPB excavation, tail-void grouting, precast segmental rings, and an '
            'untested GNN monitoring idea (CSI 31 71 19 is a filing label only). No number here '
            'may be used on a real tunnel or structure.'
        ),
        'meta': (
            'Explanatory note · Mair, Taylor & Bracegirdle 1993, DOI 10.1680/geot.1993.43.2.315 '
            '· β_max ≤ 1/500 is an illustrative model threshold, not a code rule'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE E.08-A · CONSERVATION OF SOIL VOLUME IN PECK–MAIR TROUGHS',
        'body': (
            'Integrating S(y) = S_max exp(−y² / 2i²) over (−∞, +∞) gives V_s = √(2π) i S_max = '
            'V_L (π D² / 4), with erf(1/√2) ≈ 68.3% of V_s inside [−i, +i] and peak slope '
            'β_max = e^(−1/2) S_max / i at y = ±i.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE E.08-B · CONCEPT NOTE · CSI 31 71 19 / GNN TWIN PROPOSAL',
        'body': (
            'A Graph Neural Network could connect borehole logs and ring sensors to explore '
            'settlement trends ahead of the shield; untested proposal, neither built nor '
            'evaluated here.'
        ),
    },
    'skill': {
        'filename': 'epb-tbm-peck-settlement-SKILL.md',
        'name': 'epb-tbm-peck-settlement',
        'description': (
            'Explanatory geotechnical reference (not a tunneling or structural design method) '
            'for Peck-Mair Gaussian surface settlement troughs, assumed EPB face support, and an '
            'untested GNN proposal; no number here may be used on a real tunnel or structure.'
        ),
        'rules': [
            (
                'Explanatory teaching model, not a geotechnical, tunneling, or structural design '
                'method (none of its numbers may be used on a real tunnel or structure): compute '
                'surface clay inflection half-width i = K * z_0 (K = 0.50 at z = 0; constant K '
                'below the surface is a simplification) and excavated area A_t = pi * D^2 / 4.'
            ),
            (
                'Evaluate undrained trough volume V_s = (V_L / 100) * A_t, centerline settlement '
                'S_max = V_s / (sqrt(2 * pi) * i), and peak inflection slope '
                'beta_max = exp(-1/2) * S_max / i ≈ 0.6065 * S_max / i at y = +/- i.'
            ),
            (
                'Treat P_face = 210.0 kPa as an uncoupled operating label (no soil-profile check '
                'is computed here) and beta_max <= 1/500 (V_L < 1.578%, or V_L <= 1.55% on the '
                '0.05% slider grid at D = 9.8 m, i = 12.0 m) as an illustrative teaching '
                'threshold, not a code rule.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.1',
            'date': '2026-11-14',
            'summary': (
                'REV 1.1 (Redated 2026-11-14): Grounding revision. Described the Graph Neural '
                'Network twin as an untested proposal (withdrawing 50 m look-ahead, "GNN PASS", '
                'and "Rankine pass" claims), labeled the 1/500 slope threshold as a model choice '
                'rather than a standard, scoped constant K = 0.50 to surface clay, trimmed the '
                'Brunel account, and marked the foam bridge as an analogy.'
            ),
            'opus': (
                'Review: DOIs checked in Crossref and Scite (refreshed 2026-12-29); '
                'verify_e08_peck_mair_tbm.py recomputes Gaussian Simpson volume conservation, '
                'S_max = 18.8 mm, 1 / 1,050 peak slope, and the 1.58% crossover.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-02',
            'summary': (
                'REV 1.0 (Published 2026-11-02): Inaugural Volume IV geotechnical tunneling '
                'monograph pairing Peck-Mair Gaussian settlement troughs '
                '(DOI 10.1680/geot.1993.43.2.315) with EPB-TBM chamber mechanics and a GNN '
                'subsurface twin proposal.'
            ),
            'opus': (
                'Arithmetic check: Gaussian integral V_s = sqrt(2*pi)*i*S_max = 0.566 m³/m and '
                'S_max = 18.8 mm at V_L = 0.75%, D = 9.8 m, i = 12.0 m; no field validation '
                'claimed.'
            ),
        },
    ],
    'volume': 4,
    'volume_code': 'VOL. 04',
    'reading_time': '10 MIN READ',
    'word_count': '2,570 WORDS',
    'scite': _SCITE_RECORD,
}

LONGFORM_DATA = {
    'why_it_matters': (
        'Uneven settlement beneath a brick facade shears mortar joints and strains buried '
        'utilities. Tunneling crews limit surface dips by holding conditioned soil paste under '
        'pressure at the cutterhead and grouting behind each precast ring.'
    ),
    'reading_time': '10 MIN READ',
    'word_count': '2,570 WORDS',
    'scite': _SCITE_RECORD,
    'act1_title': 'Act I — Thirty-six iron cells under the Thames',
    'act1_dropcap': _DROPCAP,
    'act1_plain_bridge': _PLAIN_BRIDGE,
    'act1_body': (
        'Field measurements turned that question into a curve. In 1969, Ralph B. Peck compiled '
        'soft-ground tunnel settlement records and matched the surface dip with an inverted '
        'Gaussian bell curve tied to volume loss. In 1993, Robert J. Mair, R. N. Taylor, and '
        'A. Bracegirdle showed that subsurface clay profiles appear consistent with a Gaussian '
        'form, though they widen relative to depth below the surface '
        '(DOI 10.1680/geot.1993.43.2.315).\n\n'
        'Skempton and Chrimes (1994, DOI 10.1680/geot.1994.44.2.191) reconstructed the geology '
        'and flooding of the Thames drive from archival records. Under stated assumptions, this '
        'folio evaluates the ground surface with a clay width factor of 0.50 on machines about '
        'ten meters wide. Face-support mechanics in Earth-Pressure-Balance Tunnel Boring '
        'Machines (EPB-TBMs) are analyzed by Anagnostou and Kovári (1996, DOI '
        '10.1016/0886-7798(96)00017-X) and Mair (2008, DOI 10.1680/geot.2008.58.9.695). Feeding '
        'telemetry to a Graph Neural Network (GNN) might help explore forecasts, but remains an '
        'untested proposal that is not yet verified (CSI MasterFormat 31 71 19 is a filing label).'
    ),
    'act1_stakes': (
        'Urban tunneling seeks to limit distortion in overlying masonry and utilities (Mair 2008, '
        'DOI 10.1680/geot.2008.58.9.695). Low face pressure in permeable ground may trigger soil '
        'inflow, whereas excess pressure could heave pavement (Anagnostou & Kovári 1996, DOI '
        '10.1016/0886-7798(96)00017-X). Skempton and MacDonald (1956, DOI '
        '10.1680/ipeds.1956.12202) suggested an angular-distortion limit of about one in five '
        'hundred against panel cracking, and Boscardin and Cording (1989, DOI '
        '10.1061/(ASCE)0733-9410(1989)115:1(1)) coupled angular distortion with horizontal '
        'tensile strain. With that caveat, this simulated teaching model uses one in five '
        'hundred on transverse trough slope as an illustrative estimate, not a code rule.'
    ),
    'pullquote': (
        "In this page's surface-clay model, a 9.8 m bore at 24.0 m depth losing 0.75% of its "
        'area gives an 18.8 mm centerline dip and a 1 / 1,050 peak slope.'
    ),
    'chronology': [
        (
            '1825',
            'Marc & Isambard Kingdom Brunel drive the Thames Tunnel shield (Skempton & Chrimes '
            '1994, DOI 10.1680/geot.1994.44.2.191).',
        ),
        (
            '1969',
            'Ralph B. Peck relates soft-ground surface settlement troughs to an inverted '
            'Gaussian curve and volume loss.',
        ),
        (
            '1993',
            'Mair, Taylor & Bracegirdle publish clay subsurface settlement profiles in '
            'Géotechnique (DOI 10.1680/geot.1993.43.2.315).',
        ),
        (
            '1996',
            'Anagnostou & Kovári publish EPB shield face stability conditions '
            '(DOI 10.1016/0886-7798(96)00017-X).',
        ),
        (
            '2026',
            'Untested teaching proposal pairing EPB-TBM telemetry with a physics-constrained '
            'GNN subsurface twin (not built).',
        ),
    ],
    'act2_title': 'Act II — Chamber Pressure Balance & Peck–Mair Gaussian Troughs',
    'act2_analogy': (
        'Slide a flat wooden spatula sideways deep inside a bowl of thick chocolate pudding. '
        'Draw paste away faster than you advance and the top settles into a smooth, wide hollow; '
        'push paste ahead too hard and the surface bulges. Undrained saturated clay above a '
        'tunnel shield deforms at nearly constant volume over short timescales when small voids '
        'open around the cut. Where the analogy stops: layered sands and gravels drain, dilate, '
        'and arch loads across grains in ways uniform pudding does not.'
    ),
    'act2_plain_primer': (
        'Two sliders drive the Deep Lab. TBM Face Support Pressure sweeps eighty to three '
        'hundred sixty kilopascals; with no soil profile modeled, it updates the pressure label '
        'and SVG footer only. Geotechnical Volume Loss Ratio sweeps zero point two to two point '
        'five percent, scaling dip and slope past the one-in-five-hundred model limit near one '
        'point five eight percent.'
    ),
    'distill_diagram': {
        'analogy_title': 'Spatula Moving Through Thick Pudding',
        'analogy_sub': 'Deep undrained voids spread upward into a wide surface bowl',
        'force_a_title': 'Assumed Face Pressure (P_face)',
        'force_a_sub': 'Represents chamber paste support (uncoupled label in this widget)',
        'force_b_title': 'Volume Loss Ratio (V_L)',
        'force_b_sub': 'Sets undrained trough volume V_s and peak inflection slope β_max',
        'threshold_title': 'Illustrative Slope Window (β_max ≤ 1/500)',
        'threshold_pass': 'Within model window: β_max ≤ 1/500 (V_L ≤ 1.55% on 0.05% grid; crossover ≈ 1.578%)',
        'threshold_fail': 'Outside model window: β_max > 1/500 (V_L ≥ 1.60% on the 0.05% slider grid)',
    },
    'act2_intuition': (
        'For a circular bore of diameter D at axis depth z_0, chamber support P_face resists '
        "earth and pore pressure σ_h0 = K_0 σ'_v + u_0 (Anagnostou & Kovári 1996, DOI "
        '10.1016/0886-7798(96)00017-X). In undrained clay, inward ground loss V_L produces '
        'surface trough volume V_s = V_L (π D² / 4) per meter. Peck (1969) and Mair, Taylor & '
        'Bracegirdle (1993, DOI 10.1680/geot.1993.43.2.315) write S(y) = S_max exp(−y² / [2 i²]) '
        'with surface inflection half-width i = K z_0, S_max = V_s / (√(2π) i), one-sigma '
        'volume share erf(1/√2) ≈ 68.3% inside [−i, +i], and peak slope β_max = e^(−1/2) S_max / '
        'i ≈ 0.6065 S_max / i at y = ±i (where S″(±i) = 0). At D = 9.8 m, z_0 = 24.0 m, K = 0.50, '
        'and V_L = 0.75%, A_t = 75.43 m², V_s = 0.566 m³/m, i = 12.0 m, S_max = 18.8 mm, and '
        '1 / β_max ≈ 1,052 (printed as 1 / 1,050), inside the 1/500 model limit (crossover '
        'V_L ≈ 1.58%).'
    ),
    'act2_deepening': (
        'Chamber pressure control relies on conditioned muck flow. Untreated plastic clay may '
        'clog the cutterhead, whereas surfactant foam could turn spoil into a compliant paste '
        'along the screw conveyor (Merritt & Mair 2006, DOI 10.1680/geot.2006.56.9.605; Budach '
        '& Thewes 2015, DOI 10.1016/j.tust.2015.08.006; a slump of approximately 120 to 180 mm '
        'is an illustrative estimate). Tail-void grouting may limit ground convergence behind '
        'the shield (Mair 2008, DOI 10.1680/geot.2008.58.9.695). Representing rings and '
        'boreholes as graph nodes might suggest trends, but is not verified.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Assumed Chamber Pressure): Move P_face across 80 to 360 kPa around '
            '210.0 kPa. Because no site soil profile is coupled here, P_face updates the '
            'pressure readout and SVG footer while V_L, S_max, and β_max stay unchanged.'
        ),
        (
            'Experiment 2 (Peck–Mair Trough & 1.58% Crossover): Sweep V_L from 0.75% '
            '(S_max = 18.8 mm, 1 / 1,050) across 1.55% (38.9 mm, 1 / 510) to 1.60% (40.1 mm, '
            '1 / 490) and 2.00% (50.2 mm, 1 / 390), tripping the 1/500 model alert.'
        ),
        (
            'Experiment 3 (Four Stages & Verifier): Step Stages 1–4 and run '
            'skills/engineering/e08/verify_e08_peck_mair_tbm.py to check Simpson O(h⁴) '
            'quadrature and central-difference inflection slope.'
        ),
    ],
    'act4_title': 'Act IV — Subsurface Telemetry Proposals, Open Solvers & Scope Limits',
    'act4_human_ai': (
        'An untested research proposal could pair TBM torque, screw-conveyor mass balance, and '
        'surface settlement arrays with a graph-structured surrogate. Readers can inspect '
        'elastoplastic finite-element mechanics in FEniCS/dolfinx '
        '(https://github.com/FEniCS/dolfinx, Scroggs et al. 2022, DOI 10.1145/3524456) and '
        'sparse dynamical identification in dynamicslab/pysindy (Brunton et al. 2016, DOI '
        '10.1073/pnas.1517384113); neither package was run for this folio.'
    ),
    'act4_deepening': (
        'Field tunneling involves mechanisms omitted from a two-dimensional surface Gaussian '
        '(Mair 2008, DOI 10.1680/geot.2008.58.9.695): three-dimensional junctions, multi-year '
        'pore-pressure consolidation, building stiffness interaction, and heterogeneous mixed '
        'faces. Real underground works require site investigation, standards, and licensed '
        'geotechnical engineers.'
    ),
    'cf_bridge': (
        'Standalone geotechnical folio for civil readers. As a vocabulary analogy only, '
        'surfactant foam lowers clay yield stress in a screw conveyor, sharing continuum terms '
        'with yield-stress gels elsewhere; no biological fluid is modeled here.'
    ),
    'sources': [
        'Skempton, A. W., & MacDonald, D. H. (1956). The allowable settlements of buildings. '
        'Proceedings of the Institution of Civil Engineers, 5(6), 727–768. DOI: '
        '10.1680/ipeds.1956.12202.',
        'Peck, R. B. (1969). Deep excavations and tunneling in soft ground. Proc. 7th ICSMFE, '
        'Mexico City, State-of-the-Art Vol., 225–290.',
        'Boscardin, M. D., & Cording, E. J. (1989). Building Response to Excavation-Induced '
        'Settlement. J. Geotech. Eng. (ASCE), 115(1), 1–21. DOI: '
        '10.1061/(ASCE)0733-9410(1989)115:1(1).',
        'Mair, R. J., Taylor, R. N., & Bracegirdle, A. (1993). Subsurface settlement profiles '
        'above tunnels in clays. Géotechnique, 43(2), 315–320. DOI: '
        '10.1680/geot.1993.43.2.315.',
        'Skempton, A. W., & Chrimes, M. M. (1994). Thames Tunnel: geology, site investigation '
        'and geotechnical problems. Géotechnique, 44(2), 191–216. DOI: '
        '10.1680/geot.1994.44.2.191.',
        'Anagnostou, G., & Kovári, K. (1996). Face stability conditions with '
        'earth-pressure-balanced shields. Tunnelling and Underground Space Technology, 11(2), '
        '165–173. DOI: 10.1016/0886-7798(96)00017-X.',
        'Merritt, A. S., & Mair, R. J. (2006). Mechanics of tunnelling machine screw conveyors: '
        'model tests. Géotechnique, 56(9), 605–615. DOI: 10.1680/geot.2006.56.9.605.',
        'Mair, R. J. (2008). Tunnelling and geotechnics: new horizons. Géotechnique, 58(9), '
        '695–736. DOI: 10.1680/geot.2008.58.9.695.',
        'Budach, C., & Thewes, M. (2015). Application ranges of EPB shields in coarse ground '
        'based on laboratory research. Tunnelling and Underground Space Technology, 50, '
        '296–304. DOI: 10.1016/j.tust.2015.08.006.',
        'Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016). Discovering governing equations '
        'from data by sparse identification of nonlinear dynamical systems '
        '(https://github.com/dynamicslab/pysindy). PNAS, 113(15), 3932–3937. DOI: '
        '10.1073/pnas.1517384113.',
        'CSI MasterFormat 31 71 19, Tunnel Excavation by TBM (filing classification only).',
        'Scroggs, M. W., Dokken, J. S., Richardson, C. N., & Wells, G. N. (2022). Construction '
        'of Arbitrary Order Finite Element Degree-of-Freedom Maps on Polygonal and Polyhedral '
        'Cell Meshes (https://github.com/FEniCS/dolfinx). ACM Trans. Math. Softw., 48(2), '
        '18:1–18:23. DOI: 10.1145/3524456.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
        'context of citations and classifies their intent using deep learning '
        '(https://scite.ai). Quant. Sci. Stud., 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" '
        'aria-labelledby="tp-e08-svg-title">\n'
        '            <title id="tp-e08-svg-title">Illustrative Peck–Mair Gaussian surface '
        'settlement trough S(y) = S_max exp(−y² / 2i²) across −36 to +36 m above a 9.8 m EPB '
        'tunnel model at z_0 = 24.0 m</title>\n'
        '            <line x1="60" y1="42" x2="620" y2="42" stroke="currentColor" '
        'stroke-opacity="0.35" stroke-dasharray="4,3"/>\n'
        '            <line x1="340" y1="42" x2="340" y2="188" stroke="currentColor" '
        'stroke-opacity="0.25" stroke-dasharray="3,3"/>\n'
        '            <line x1="250" y1="36" x2="250" y2="72" stroke="var(--tp-prussian)" '
        'stroke-width="1.5" stroke-dasharray="3,2"/>\n'
        '            <line x1="430" y1="36" x2="430" y2="72" stroke="var(--tp-prussian)" '
        'stroke-width="1.5" stroke-dasharray="3,2"/>\n'
        '            <g id="tp-svg-stage-1">\n'
        '              <path id="tp-e08-trough-path" data-custom-curve="1" '
        'd="M 70.0 42.2 L 92.5 42.5 L 115.0 43.0 L 137.5 43.7 L 160.0 44.9 L 182.5 46.7 '
        'L 205.0 49.0 L 227.5 51.9 L 250.0 55.1 L 272.5 58.3 L 295.0 61.1 L 317.5 63.0 '
        'L 340.0 63.6 L 362.5 63.0 L 385.0 61.1 L 407.5 58.3 L 430.0 55.1 L 452.5 51.9 '
        'L 475.0 49.0 L 497.5 46.7 L 520.0 44.9 L 542.5 43.7 L 565.0 43.0 L 587.5 42.5 '
        'L 610.0 42.2" fill="none" stroke="var(--tp-minium)" stroke-width="2.8" '
        'vector-effect="non-scaling-stroke"/>\n'
        '            </g>\n'
        '            <circle id="tp-e08-center-dot" cx="340.0" cy="63.6" r="5.5" '
        'fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.5"/>\n'
        '            <circle id="tp-e08-tbm-shield" cx="340" cy="158" r="28" '
        'fill="var(--tp-stone)" stroke="var(--tp-prussian)" stroke-width="2.6"/>\n'
        '            <circle cx="340" cy="158" r="21" fill="none" stroke="var(--tp-verdigris)" '
        'stroke-width="1.6" stroke-dasharray="5,3"/>\n'
        '            <text id="tp-e08-smax-text" x="68" y="22" font-size="10.5" '
        'font-weight="600" fill="var(--tp-minium)">Model: S_max = 18.8 mm · β_max = 1 / 1,050 '
        '(V_L = 0.75%, i = 12.0 m)</text>\n'
        '            <text x="196" y="34" font-size="9.5" fill="var(--tp-prussian)">−i = −12.0 '
        'm</text>\n'
        '            <text x="436" y="34" font-size="9.5" fill="var(--tp-prussian)">+i = +12.0 '
        'm</text>\n'
        '            <text id="tp-e08-tbm-text" x="68" y="206" font-size="10" '
        'fill="var(--tp-verdigris)">Assumed P_face = 210.0 kPa (uncoupled) · D = 9.8 m, '
        'z_0 = 24.0 m · GNN proposal (untested)</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Glass block of dark soil with a steel tunnel boring model inside and a smooth surface '
        'trough traced by a teal line.'
    ),
    'alt_es': (
        'Bloque de vidrio con suelo oscuro, un modelo de tuneladora de acero y una cubeta '
        'superficial trazada en turquesa.'
    ),
    'caption': (
        'Conceptual Vision Plate E.08-V (Imagining What It Would Look Like) · AI-generated '
        'illustration of a miniature steel tunnel boring machine inside soil beneath a '
        'teal-traced surface trough: a loose, futuristic picture of ground settlement over a '
        'bore. It is not a geotechnical prediction or a field survey.'
    ),
    'caption_es': (
        'Lámina conceptual E.08-V (imaginando cómo se vería) · Ilustración generada con IA de '
        'una tuneladora de acero en miniatura dentro de suelo bajo una cubeta superficial '
        'trazada en turquesa: imagen libre del asentamiento sobre una galería. No es una '
        'predicción geotécnica ni un levantamiento de campo.'
    ),
}

DISPATCH = {
    'kicker': 'GEOTECHNICAL TEACHING DISPATCH · PECK–MAIR TROUGHS & GNN SUBSURFACE PROPOSAL',
    'headline': (
        'Peck–Mair Surface Settlement Troughs and an Untested Graph-Network Telemetry Proposal'
    ),
    'body': (
        'Building on Peck (1969) and Mair, Taylor & Bracegirdle (1993, DOI '
        '10.1680/geot.1993.43.2.315; Mair 2008, DOI 10.1680/geot.2008.58.9.695), this teaching '
        'model gives S_max = 18.8 mm and slope 1 / 1,050 at V_L = 0.75% (not a design method; '
        'no GNN was trained).'
    ),
}

META_3D = (
    'Illustrative Peck–Mair Surface Settlement Trough Surface (Model)',
    'X: Transverse Offset y / i · Z: Normalized Advance · Y: Model Settlement Surface',
)

ES_TRANSLATION = {
    'act1_title_es': 'Acto I — Treinta y seis celdas de hierro bajo el Támesis',
    'title_es': (
        'Tuneladoras de Equilibrio de Presión de Tierras (EPB-TBM), Cubetas Gaussianas de '
        'Peck–Mair y Gemelos Subterráneos GNN'
    ),
    'subtitle_es': (
        'Modelo geotécnico explicativo, no un método de diseño estructural ni de túneles: cómo '
        'Peck y Mair modelan la cubeta S(y) = S_max exp(−y² / 2i²) junto a una propuesta GNN no '
        'probada; ninguna cifra debe usarse en una obra real.'
    ),
    'why_es': (
        'Un hundimiento disparejo bajo una fachada de ladrillo agrieta las juntas de mortero y '
        'tensa las tuberías enterradas. Las cuadrillas limitan ese descenso sosteniendo pasta '
        'acondicionada a presión en el frente e inyectando lechada tras cada anillo.'
    ),
    'plain_es': (
        'Excavar un túnel de metro bajo una ciudad activa se parece a sacar arena de la base de '
        'un reloj de arena. Veinte metros abajo, la tuneladora corta arcilla húmeda y alivia '
        'parte del empuje natural del suelo. Pequeños desplazamientos dejan que la tierra vecina '
        'ocupe los huecos alrededor del escudo en avance. Como la arcilla saturada casi no cambia '
        'de volumen al instante, ese movimiento profundo sube por los estratos superiores. En la '
        'calle se forma una depresión ancha y baja llamada cubeta de asentamiento. Si un muro '
        'de ladrillo baja más de un lado que del otro, el mortero se agrieta y las tuberías se '
        'fuerzan. Las cuadrillas reducen ese hundimiento manteniendo pasta de suelo a presión en '
        'el frente e inyectando lechada tras cada anillo. Esta página es una explicación '
        'educativa, no un método de diseño geotécnico ni estructural, y ninguna cifra pertenece '
        'a una obra real.'
    ),
    'deep_es': (
        'En campo, la estabilidad requiere equilibrar la presión de cámara con el empuje del '
        'terreno y del agua (Anagnostou y Kovári 1996, DOI 10.1016/0886-7798(96)00017-X) y '
        'acondicionar el suelo en el tornillo sinfín (Merritt y Mair 2006, DOI '
        '10.1680/geot.2006.56.9.605; Mair 2008, DOI 10.1680/geot.2008.58.9.695). Aquí '
        'P_face = 210.0 kPa es un valor supuesto no acoplado, y V_L gobierna la cubeta '
        'superficial (Mair et al. 1993, DOI 10.1680/geot.1993.43.2.315): D = 9.8 m, z_0 = 24.0 m, '
        'K = 0.50 y V_L = 0.75% dan S_max = 18.8 mm y pendiente 1 / 1,050 (recalculado por '
        'verify_e08_peck_mair_tbm.py; no es diseño).'
    ),
    'bridge_es': (
        'La espuma surfactante reduce el esfuerzo de fluencia de la arcilla en el tornillo '
        'sinfín, vocabulario compartido con otros geles. Es sólo una analogía: este folio no '
        'modela fluidos biológicos ni trata de salud.'
    ),
    'act1_dropcap_es': (
        'Los mineros trabajaban dentro de treinta y seis celdas de hierro fundido, adelantando '
        'tablones unos centímetros cada vez mientras los albañiles levantaban el arco de '
        'mampostería detrás. Era el Túnel del Támesis en Londres, iniciado en 1825. Sus marcos '
        'alteraron el suelo superior y dejaron una pregunta duradera: ¿cómo cambia la calle '
        'cuando retiras tierra a gran profundidad? Esos marcos formaban un escudo patentado en '
        '1818 por Marc Isambard Brunel, asociado en relatos comunes con el teredo que perfora '
        'madera húmeda y recubre su galería. Tras inundaciones y siete años de pausa, Marc e '
        'Isambard Kingdom Brunel abrieron el túnel en 1843 bajo un puerto activo. Todo en esta '
        'página es un modelo educativo explicativo, no un método de diseño geotécnico ni '
        'estructural, y ninguna de sus cifras puede usarse en un túnel o estructura real.'
    ),
    'act1_body_es': (
        'Las mediciones convirtieron esa pregunta en una curva. En 1969, Ralph B. Peck reunió '
        'registros de asentamiento en suelo blando y ajustó la depresión superficial con una '
        'campana gaussiana invertida ligada a la pérdida de volumen. En 1993, Robert J. Mair, '
        'R. N. Taylor y A. Bracegirdle mostraron que en arcilla los perfiles bajo la superficie '
        'conservan forma gaussiana, aunque se ensanchan en proporción con la profundidad '
        '(DOI 10.1680/geot.1993.43.2.315).\n\n'
        'Skempton y Chrimes (1994, DOI 10.1680/geot.1994.44.2.191) reconstruyeron la geología e '
        'inundaciones de aquella obra. Este folio evalúa la superficie z = 0 con K = 0.50 para '
        'arcillas. El soporte del frente en tuneladoras EPB-TBM se analiza en Anagnostou y '
        'Kovári (1996, DOI 10.1016/0886-7798(96)00017-X) y Mair (2008, DOI '
        '10.1680/geot.2008.58.9.695). Alimentar una Red Neuronal de Grafos (GNN) es sólo una '
        'propuesta no probada (CSI 31 71 19 es etiqueta de archivo).'
    ),
    'act1_stakes_es': (
        'La excavación urbana busca limitar distorsiones en mampostería y ductos (Mair 2008, DOI '
        '10.1680/geot.2008.58.9.695). Perder presión en suelo permeable puede causar entrada de '
        'material, mientras un exceso levanta el pavimento (Anagnostou y Kovári 1996, DOI '
        '10.1016/0886-7798(96)00017-X). Skempton y MacDonald (1956, DOI 10.1680/ipeds.1956.12202) '
        'propusieron cerca de 1/500 de distorsión angular frente a fisuración de muros, y '
        'Boscardin y Cording (1989, DOI 10.1061/(ASCE)0733-9410(1989)115:1(1)) acoplaron '
        'deformación horizontal. Aquí β_max ≤ 1/500 es un umbral ilustrativo, no una norma.'
    ),
    'pullquote_es': (
        'En el modelo superficial de esta página, un túnel de 9.8 m a 24.0 m de profundidad con '
        '0.75% de pérdida de área produce 18.8 mm de descenso central y pendiente 1 / 1,050.'
    ),
    'act2_analogy_es': (
        'Desliza una espátula plana de madera de lado en el fondo de un tazón de pudín espeso. '
        'Si retiras pasta más rápido de lo que avanzas, la superficie baja en una depresión '
        'ancha y suave; si empujas de más, se abulta. La arcilla saturada no drenada sobre un '
        'escudo se deforma casi a volumen constante a corto plazo cuando se abren pequeños '
        'huecos. Dónde termina la analogía: las arenas y gravas estratificadas drenan, dilatan y '
        'arquean cargas entre granos de formas que un pudín uniforme no reproduce.'
    ),
    'act2_plain_primer_es': (
        'En el laboratorio profundo ajustas dos controles. La Presión de Soporte del Frente '
        'recorre la presión supuesta entre ochenta y trescientos sesenta kilopascales; al no '
        'modelarse un perfil estratigráfico, moverla actualiza la etiqueta y el pie del esquema '
        'sin cambiar el asentamiento. La Relación de Pérdida de Volumen varía el área perdida '
        'de cero punto veinte a dos punto cincuenta por ciento, escalando descenso y pendiente '
        'hasta cruzar 1/500 cerca de 1.58% entre 1.55% y 1.60%.'
    ),
    'act2_intuition_es': (
        'En un túnel de diámetro D a profundidad z_0, la presión P_face equilibra esfuerzo '
        "horizontal efectivo y presión de poro σ_h0 = K_0 σ'_v + u_0 (Anagnostou y Kovári 1996, "
        'DOI 10.1016/0886-7798(96)00017-X). En arcilla no drenada, la pérdida V_L genera un '
        'volumen V_s = V_L (π D² / 4) por metro. Peck (1969) y Mair, Taylor y Bracegirdle (1993, '
        'DOI 10.1680/geot.1993.43.2.315) escriben S(y) = S_max exp(−y² / [2 i²]) con '
        'i = K z_0 en superficie, S_max = V_s / (√(2π) i), fracción erf(1/√2) ≈ 68.3% dentro de '
        '[−i, +i] y pendiente máxima β_max = e^(−1/2) S_max / i ≈ 0.6065 S_max / i en y = ±i '
        '(donde S″(±i) = 0). Con D = 9.8 m, z_0 = 24.0 m, K = 0.50 y V_L = 0.75%, A_t = 75.43 m², '
        'V_s = 0.566 m³/m, i = 12.0 m, S_max = 18.8 mm y 1 / β_max ≈ 1,052 (mostrado como '
        '1 / 1,050, cruce 1/500 en V_L ≈ 1.58%).'
    ),
    'act2_deepening_es': (
        'Regular la cámara depende de acondicionar el material excavado. La arcilla plástica sin '
        'tratar obstruye el cabezal, mientras la espuma surfactante forma una pasta de baja '
        'permeabilidad en el tornillo sinfín (Merritt y Mair 2006, DOI 10.1680/geot.2006.56.9.605; '
        'Budach y Thewes 2015, DOI 10.1016/j.tust.2015.08.006; el revenimiento de 120 a 180 mm '
        'es ilustrativo). La lechada anular limita la convergencia tras el escudo (Mair 2008, '
        'DOI 10.1680/geot.2008.58.9.695). Representar sondeos y anillos en una GNN sigue sin '
        'construirse ni probarse.'
    ),
    'act4_human_ai_es': (
        'Una propuesta educativa no probada podría combinar torque, flujo en el tornillo sinfín '
        'y nivelaciones con un sustituto en grafos. Puedes explorar elementos finitos '
        'elastoplásticos en FEniCS/dolfinx (https://github.com/FEniCS/dolfinx, Scroggs et al. '
        '2022, DOI 10.1145/3524456) e identificación dispersa en dynamicslab/pysindy (Brunton '
        'et al. 2016, DOI 10.1073/pnas.1517384113); ninguno se ejecutó en este folio.'
    ),
    'act4_deepening_es': (
        'Las obras subterráneas reales incluyen efectos omitidos en una gaussiana bidimensional '
        '(Mair 2008, DOI 10.1680/geot.2008.58.9.695): cruces tridimensionales, consolidación '
        'por drenaje durante años, rigidez propia de cada edificio y frentes mixtos. Todo '
        'proyecto real exige estudios de sitio, normas e ingeniería geotécnica con licencia.'
    ),
    'disc_body_es': (
        'Basándose en Peck (1969) y Mair, Taylor y Bracegirdle (1993, DOI '
        '10.1680/geot.1993.43.2.315; Mair 2008, DOI 10.1680/geot.2008.58.9.695), este modelo '
        'educativo da S_max = 18.8 mm y pendiente 1 / 1,050 a V_L = 0.75% (no es diseño; no se '
        'entrenó ninguna GNN).'
    ),
    'steps_es': [
        (
            'Etapa 1 (Presión de cámara supuesta, Anagnostou y Kovári 1996, DOI '
            '10.1016/0886-7798(96)00017-X): A z_0 = 24.0 m, P_face = 210.0 kPa es un punto '
            'supuesto no acoplado con V_L, no una revisión estratigráfica.'
        ),
        (
            'Etapa 2 (Acondicionamiento, Merritt y Mair 2006, DOI 10.1680/geot.2006.56.9.605; '
            'Budach y Thewes 2015, DOI 10.1016/j.tust.2015.08.006): La espuma acondiciona el '
            'suelo en el tornillo sinfín; 120 a 180 mm de revenimiento es ilustrativo.'
        ),
        (
            'Etapa 3 (Cubeta de Peck–Mair, DOI 10.1680/geot.1993.43.2.315): V_L = 0.75% en '
            'D = 9.8 m da V_s = 0.566 m³/m, S_max = 18.8 mm con i = 12.0 m y '
            'β_max = e^(−1/2) S_max / i ≈ 1 / 1,050.'
        ),
        (
            'Etapa 4 (Propuesta GNN): Torque y lechada podrían orientar ajustes frente al umbral '
            'ilustrativo β_max ≤ 1/500 (cf. Skempton y MacDonald 1956, DOI '
            '10.1680/ipeds.1956.12202); propuesta no construida.'
        ),
    ],
    'rules_es': [
        (
            'Modelo educativo explicativo, no un método de diseño geotécnico, de túneles ni '
            'estructural (ninguna cifra puede usarse en un túnel o estructura real): calcula '
            'i = K * z_0 en superficie (K = 0.50 en z = 0; K constante en profundidad es una '
            'simplificación) y A_t = pi * D^2 / 4.'
        ),
        (
            'Evalúa V_s = (V_L / 100) * A_t, S_max = V_s / (sqrt(2 * pi) * i) y la pendiente '
            'máxima de inflexión beta_max = exp(-1/2) * S_max / i ≈ 0.6065 * S_max / i en '
            'y = +/- i.'
        ),
        (
            'Trata P_face = 210.0 kPa como etiqueta operativa no acoplada y beta_max <= 1/500 '
            '(V_L < 1.578%, o V_L <= 1.55% en pasos de 0.05% para D = 9.8 m, i = 12.0 m) como '
            'umbral educativo, no normativo.'
        ),
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Presión supuesta): Mueve P_face entre 80 y 360 kPa alrededor de '
            '210.0 kPa. Sin perfil de suelo acoplado, P_face actualiza su etiqueta y el pie del '
            'SVG sin cambiar V_L, S_max ni β_max.'
        ),
        (
            'Experimento 2 (Cubeta y cruce en 1.58%): Varía V_L de 0.75% (18.8 mm, 1 / 1,050) '
            'pasando por 1.55% (38.9 mm, 1 / 510) a 1.60% (40.1 mm, 1 / 490) y 2.00% (50.2 mm, '
            '1 / 390), activando la alerta 1/500 del modelo.'
        ),
        (
            'Experimento 3 (Etapas y verificador): Recorre las Etapas 1–4 y ejecuta '
            'skills/engineering/e08/verify_e08_peck_mair_tbm.py para comprobar Simpson O(h⁴) y '
            'la pendiente en y = ±i.'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Espátula avanzando en pudín espeso',
        'analogy_sub': 'Los vacíos no drenados suben como una depresión ancha en superficie',
        'force_a_title': 'Presión supuesta del frente (P_face)',
        'force_a_sub': 'Representa el soporte de pasta en cámara (etiqueta no acoplada)',
        'force_b_title': 'Relación de pérdida de volumen (V_L)',
        'force_b_sub': 'Fija el volumen V_s y la pendiente máxima de inflexión β_max',
        'threshold_title': 'Ventana ilustrativa de pendiente (β_max ≤ 1/500)',
        'threshold_pass': 'Dentro del modelo: β_max ≤ 1/500 (V_L ≤ 1.55% en pasos de 0.05%; cruce ≈ 1.578%)',
        'threshold_fail': 'Fuera del modelo: β_max > 1/500 (V_L ≥ 1.60% en pasos de 0.05%)',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA E.08-A · CONSERVACIÓN DE VOLUMEN EN CUBETAS DE PECK–MAIR',
        'body': (
            'Integrar S(y) = S_max exp(−y² / 2i²) sobre (−∞, +∞) da V_s = √(2π) i S_max = '
            'V_L (π D² / 4), con erf(1/√2) ≈ 68.3% dentro de [−i, +i] y pendiente máxima '
            'β_max = e^(−1/2) S_max / i en y = ±i.'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA E.08-B · NOTA CONCEPTUAL · CSI 31 71 19 / PROPUESTA GNN',
        'body': (
            'Una Red Neuronal de Grafos podría enlazar sondeos y sensores de anillos para '
            'explorar tendencias de asentamiento; propuesta no probada ni construida aquí.'
        ),
    },
}
