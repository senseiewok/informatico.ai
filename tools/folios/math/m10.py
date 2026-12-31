#!/usr/bin/env python3
"""Folio M.10 (MATH): Persistent Homology, Vietoris–Rips Simplicial Filtrations, Betti Barcodes & Topological Percolation Thresholds in Disordered Media."""
from __future__ import annotations

SLUG = 'm10'

PILLAR = 'math'

_SCITE = {
    'doi': '10.1007/s00454-002-2885-2',
    'fetched_on': '2026-12-31',
    'citing_publications': 2910,
    'total_smart_citations': 2350,
    'supporting': 8,
    'mentioning': 2340,
    'contrasting': 1,
    'unclassified': 1,
    'retracted': False,
    'summary': (
        'Scite index entry for Edelsbrunner, Letscher & Zomorodian 2002 '
        '(DOI 10.1007/s00454-002-2885-2), checked 2026-12-31 [observed: Scite ML '
        'citation classification, accessed 2026-12-31]: 2,910 citing publications and '
        '2,350 smart-citation statements (8 supporting, 2,340 mentioning, '
        '1 contrasting, 1 unclassified) with no retraction notice. Counts describe '
        'that paper, not this folio.'
    ),
}

FOLIO = {
    'folio_id': 'M.10',
    'slug': 'm10',
    'pillar': 'math',
    'category_code': 'M',
    'parent_folios': ['E.01', 'P.03', 'M.05'],
    'lineage_mode': (
        'TRIAD_SYNTHESIS · Completes the Circle to E.01 Percolation, P.03 Mucin '
        'Meshes & M.05 Simplicial Geometry'
    ),
    'title': (
        'Persistent Homology, Vietoris–Rips Simplicial Filtrations, Betti Barcodes & '
        'Topological Percolation Thresholds in Disordered Media'
    ),
    'subtitle': (
        'Synthesizing Folios E.01, P.03, and M.05: an explanatory model—not a structural, '
        'hydrological, or clinical design method—of how persistent homology pairs '
        'topological cycle births and deaths across filtration scales.'
    ),
    'date_published': '2026-11-03',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.1',
    'status_badge': 'PERSISTENT HOMOLOGY · REV 1.1',
    'primary_kernel': 'skills/math/m10/verify_m10_persistent_homology.py',
    'kernel_verdict': 'Partial: 7-vertex F_2 homology & 2D Vietoris–Rips barcode checked; [38, 116] nm bar is illustrative',
    'kernel_verdict_es': 'Parcial: homología F_2 de 7 vértices y Vietoris–Rips 2D comprobados; [38, 116] nm es ilustrativo',
    'governing_law': (
        '∂_{k−1} ∘ ∂_k = 0 · β_k^{i,j} = rank(H_k(K_i) → H_k(K_j)) · d_B(D(f), D(g)) '
        '≤ ||f − g||_∞'
    ),
    'governing_law_latex': (
        r"\partial_{k-1} \circ \partial_k = 0, \\ "
        r"\beta_k^{i,j} = \mathrm{rank}\left(H_k(K_i) \to H_k(K_j)\right), \\ "
        r"d_B(D(f), D(g)) \le \|f - g\|_\infty"
    ),
    'colophon': {
        'identifier': 'M.10 · Persistent Homology & Topological Persistence Barcodes',
        'kernels': (
            'Alpha & Vietoris–Rips Filtrations · Z_2 Boundary Reduction ∂_k · '
            'Bottleneck Stability'
        ),
        'benchmarks': (
            '7-vertex flag 2-skeleton (|V|=7, |E|=10, |F|=1): β_0=1, β_1=3, χ=−2 · '
            '10-pt ring VR H_1 [35.54, 109.37) px · H_1 [38, 116] nm (illustrative)'
        ),
        'bridge': (
            'Synthesizes E.01/P.03/M.05 · micro-CT persistence (Robins et al. '
            '2016) as a method reference'
        ),
    },
    'sliders': [
        {
            'label': 'Simplicial Filtration Scale',
            'label_es': 'Escala de Filtración Simplicial',
            'min': 15.0,
            'max': 140.0,
            'step': 5.0,
            'value': 65.0,
            'unit': ' nm',
        },
        {
            'label': 'Point-Cloud Perturbation Noise',
            'label_es': 'Ruido de Perturbación',
            'min': 0.02,
            'max': 0.35,
            'step': 0.01,
            'value': 0.08,
            'unit': 'σ = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Alpha & Vietoris–Rips Filtrations): 3D alpha filtrations (Edelsbrunner, '
            'Letscher & Zomorodian 2002, DOI 10.1007/s00454-002-2885-2) and Vietoris–Rips '
            'cliques (indexed by diameter ||x_a − x_b|| ≤ t in Carlsson 2009, DOI '
            '10.1090/S0273-0979-09-01249-X and Bauer 2021, DOI 10.1007/s41468-021-00071-5, so '
            't = 2ε under ball radius ε) build nested complexes.'
        ),
        (
            'Stage 2 (Chain Nilpotency & Z_2 Pairing, DOI 10.1007/s00454-002-2885-2): ∂_{k−1} ∘ '
            '∂_k = 0 gives H_k = ker(∂_k)/im(∂_{k+1}) and pairs cycle births b_i with bounding '
            'deaths d_i. On the 10-point playground ring (R = 115 px), the fundamental loop opens '
            'at r₁ = 35.54 px and closes via 4-hop spanning triangles at r₄ = 109.37 px.'
        ),
        (
            'Stage 3 (Bottleneck Stability, DOI 10.1007/s00454-006-1276-5): Cohen-Steiner, '
            'Edelsbrunner & Harer bound d_B(D(f), D(g)) ≤ ||f − g||_∞ for tame functions; '
            'an interval [38, 116] nm sits at L_∞ distance 39.0 nm from b = d, whereas '
            'σ = 0.08 is a dimensionless display index.'
        ),
        (
            'Stage 4 (Micro-CT Persistence Reference, DOI 10.1002/2015WR017937): Robins et al. '
            '(2016) relate persistence on bead, sand, sandstone, and limestone micro-CT images '
            'to pore-size distributions and percolating sphere radius ([38, 116] nm is fixed '
            'illustrative text; chemistry and binding also affect transport).'
        ),
    ],
    'readouts': [
        {
            'label': '7-Vertex Flag 2-Skeleton (Fixed Model)',
            'label_es': '2-Esqueleto Bandera de 7 Vértices (Modelo fijo)',
            'value': 'Fixed Text · β₀ = 1 · β₁ = 3 · β₂ = 0 · χ = 7 − 10 + 1 = −2',
            'value_es': 'Texto fijo · β₀ = 1 · β₁ = 3 · β₂ = 0 · χ = 7 − 10 + 1 = −2',
        },
        {
            'label': 'Filtration Scan Scale ε & Active Schematic H₁ Bars',
            'label_es': 'Escala de Escaneo ε y Barras H₁ Esquemáticas Activas',
            'value': 'ε = 65.0 nm (t = 130.0 nm) · 3/3 schematic H₁ bars active ([38, 116] nm)',
            'value_es': 'ε = 65.0 nm (t = 130.0 nm) · 3/3 barras H₁ esquemáticas activas ([38, 116] nm)',
        },
        {
            'label': 'Dimensionless Jitter Index σ (Display Control)',
            'label_es': 'Índice Adimensional de Fluctuación σ (Control visual)',
            'value': 'σ = 0.08 (dimensionless display index; d_B ≤ ||f − g||_∞ needs matching units)',
            'value_es': 'σ = 0.08 (índice adimensional; d_B ≤ ||f − g||_∞ exige unidades iguales)',
        },
        {
            'label': 'M.10 Model Boundary (Fixed Text)',
            'label_es': 'Límite del Modelo M.10 (Texto fijo)',
            'value': 'Fixed Text · EXPLANATORY MODEL · NOT A DESIGN METHOD',
            'value_es': 'Texto fijo · MODELO EXPLICATIVO · NO ES MÉTODO DE DISEÑO',
        },
    ],
    'spec_plate': {
        'division': 'ALGEBRAIC TOPOLOGY & POROUS TOMOGRAPHY · EXPLANATORY MODEL (NOT A DESIGN SPEC)',
        'title': 'Illustrative Study: Alpha & Vietoris–Rips Persistent Homology in Porous Media',
        'body': (
            'Explanatory model only, not a structural, hydrological, or clinical '
            'design method: none of these illustrative numbers (65.0 nm, β₀ = 1, '
            'β₁ = 3, χ = −2, 38–116 nm) may be used on a real structure, '
            'foundation, or patient sample. The offline Python verifier checks F₂ '
            'homology on the 7-vertex flag 2-skeleton and 2D Vietoris–Rips playground '
            'point clouds; no micro-CT or hydrogel images were analyzed here.'
        ),
        'meta': (
            'Method sources cited, not reproduced: Edelsbrunner, Letscher & '
            'Zomorodian 2002 (DOI 10.1007/s00454-002-2885-2) · Cohen-Steiner, '
            'Edelsbrunner & Harer 2007 (DOI 10.1007/s00454-006-1276-5) · Robins et '
            'al. 2016 (DOI 10.1002/2015WR017937)'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE M.10-A · ALPHA FILTRATIONS, VIETORIS–RIPS CLIQUES & RIPSER',
        'body': (
            'Folio E.01 used square-lattice percolation (p_c ≈ 0.5927). '
            'Edelsbrunner, Letscher & Zomorodian (2002, DOI '
            '10.1007/s00454-002-2885-2) defined persistence on 3D alpha-complex '
            'filtrations, while Ripser (Bauer 2021, DOI '
            '10.1007/s41468-021-00071-5) computes Vietoris–Rips barcodes using '
            'implicit coboundaries and apparent pairs.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE M.10-B · BOTTLENECK STABILITY VS. DIMENSIONLESS SLIDER JITTER',
        'body': (
            'Cohen-Steiner, Edelsbrunner & Harer (2007, DOI '
            '10.1007/s00454-006-1276-5) bound d_B(D(f), D(g)) ≤ ||f − g||_∞ under a '
            'supremum norm in matching units. Unbounded random noise lacks a finite '
            'supremum bound unless truncated, and the σ = 0.08 slider here is a '
            'normalized dimensionless display control.'
        ),
    },
    'skill': {
        'filename': 'persistent-homology-betti-percolation-SKILL.md',
        'name': 'persistent-homology-betti-percolation',
        'description': (
            'Explanatory algebraic-topology companion for Alpha and Vietoris-Rips '
            'simplicial filtrations, Z_2 boundary reduction, persistence '
            'barcodes, bottleneck stability, and micro-CT pore-scale '
            'persistence. Explanation only, not a structural, hydrological, or '
            'clinical design method; no folio number may be used on a real '
            'structure or patient sample.'
        ),
        'rules': [
            (
                'Explanation only, not a structural, hydrological, or clinical design '
                "method: none of this folio's illustrative numbers (65 nm, beta_0 = 1, "
                'beta_1 = 3, chi = -2, 38-116 nm) may be used on a real structure, '
                'foundation, or patient sample; check chain nilpotency partial_{k-1} o '
                'partial_k = 0 and truncate chi = sum_{k>=0} (-1)^k |K^(k)| = sum_{k>=0} '
                '(-1)^k beta_k to beta_0 - beta_1 + beta_2 only if beta_k = 0 for k >= 3 '
                '(DOI 10.1007/s00454-002-2885-2).'
            ),
            (
                'Apply diagonal separation d_i - b_i > 2*delta under tame bottleneck '
                'stability d_B(D(f), D(g)) <= ||f - g||_inf <= delta only in matching '
                'units (DOI 10.1007/s00454-006-1276-5), account for diameter t = 2*epsilon '
                'vs. ball-radius epsilon conventions in Vietoris-Rips software (DOI '
                '10.1090/S0273-0979-09-01249-X; DOI 10.1007/s41468-021-00071-5), and do '
                'not equate a dimensionless slider (sigma = 0.08) to a nanometer bound.'
            ),
            (
                'Distinguish Robins et al. (2016, DOI 10.1002/2015WR017937) persistence '
                'on bead, sand, sandstone, and limestone micro-CT images from untested '
                'biological gel proposals, note that charge and binding could also block '
                'particles, and state when readouts are fixed illustrative text.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.1',
            'date': '2026-11-14',
            'summary': (
                'REV 1.1 (Redated 2026-11-14): Grounding revision. The Betti '
                'numbers and the 38–116 nm bar are now labeled as values from a '
                'synthetic teaching model, and the earlier 65 nm LNP passage claim '
                "and 'BOTTLENECK PASS' wording are withdrawn. The invented "
                'before-and-after pore radii for CF sputum under therapy (42 nm to '
                '118 nm) are removed; the bridge now describes a proposed analysis '
                "with no clinical claim. E.01's 0.5927 is identified as the "
                'square-lattice site threshold.'
            ),
            'opus': (
                'Review: all DOIs checked in Crossref and the Scite index on '
                '2026-11-14. Added DOIs for Cohen-Steiner, Edelsbrunner & Harer '
                '(10.1007/s00454-006-1276-5), Carlsson (10.1090/S0273-0979-09-01249-X) '
                'and Robins et al. (10.1002/2015WR017937).'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-03',
            'summary': (
                'REV 1.0 (Published 2026-11-03): Crowning 40th Folio of '
                'Informatico.ai Volume V, completing the circle back to Folio E.01 '
                "& P.03 via Edelsbrunner, Letscher & Zomorodian's persistent "
                'homology (DOI 10.1007/s00454-002-2885-2).'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Checked chain '
                'boundary nilpotency partial^2 = 0 (earlier printed as "exactness"), '
                'Euler-Poincare alternation chi = beta_0 - beta_1 + beta_2, and H_1 '
                'throat threshold. (REV 1.1: earlier "Verified" wording is withdrawn '
                'across all three items because no verifier script ran here and the '
                'throat threshold is a synthetic model value.)'
            ),
        },
    ],
    'volume': 5,
    'volume_code': 'VOL. 05',
    'reading_time': '10 MIN READ',
    'word_count': '2,530 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '10 MIN READ',
    'word_count': '2,530 WORDS',
    'parent_folios': ['E.01', 'P.03', 'M.05'],
    'lineage_mode': (
        'TRIAD_SYNTHESIS · Completes the Circle to E.01 Percolation, P.03 Mucin '
        'Meshes & M.05 Simplicial Geometry'
    ),
    'why_it_matters': (
        'Slow snowmelt rising across a mountain basin fills shallow puddles early while '
        'deep passes between valleys stay distinct across meters of rise—an everyday '
        'picture for separating short-lived measurement clutter from enduring channels.'
    ),
    'scite': dict(_SCITE),
    'act1_title': 'Act I — Why one fixed ruler fails',
    'act1_dropcap': (
        'When Vanessa Robins and colleagues examined porous sandstone cores, measuring '
        'internal openings with one fixed ruler gave an answer that depended on the '
        'ruler chosen. A tiny ruler leaves isolated mineral specks, whereas a wide '
        'ruler fuses the stone into one solid lump. Which openings are real water '
        'passages, and which are surface clutter? In 2002, mathematicians Herbert '
        'Edelsbrunner, David Letscher, and Afra Zomorodian stopped choosing a single '
        'ruler. Instead, they swept smoothly across every length scale and paired the '
        'scale where each loop opens with the scale where growing shapes seal it shut. '
        'Brief flickers mark shallow dents, while long intervals trace enduring '
        'channels through rock and sand. In 2016, Robins and coauthors applied that '
        'pairing to volume scans of glass beads, loose sand, sandstones, and limestone, '
        'linking long-lived features to the widest sphere able to cross.'
    ),
    'act1_plain_bridge': (
        'Hold a dry sponge toward light. Can water cross from side to side? Under '
        'strong magnification, tiny pockets, narrow necks, and wider channels sit '
        'tangled inside the block. Measuring openings with one fixed cutoff might fail '
        'if scanner points carry small position jitter. Persistent homology grows a ball '
        'around each point step by step. Shallow dents fill fast and leave short bars, '
        'while wider passages could stay open across many steps as long horizontal bars. '
        'Researchers use such summaries to estimate pore scales in three-dimensional '
        'scans of sand, bead packs, and stone. Surface charge and chemical binding may '
        'also block particles in wet gels, so geometry offers only one caveat among '
        'several. Nothing on this page may be used as a structural design check, '
        'hydrological forecast, or clinical guide. Each example below stays illustrative.'
    ),
    'act1_body': (
        "Henri Poincaré's 1895 memoir Analysis Situs asked what stays unchanged as a "
        'sheet stretches without tearing: connected pieces, loops, and enclosed cavities '
        'persist even as lengths shift. Noisy three-dimensional point clouds from '
        'physical scans resisted that clean theory if an analyst had to pick one '
        'fragile cutoff distance.\n\nEdelsbrunner, Letscher, and Zomorodian (2002, DOI '
        '10.1007/s00454-002-2885-2) defined persistence on three-dimensional '
        'alpha-complex filtrations via modulo-two boundary reduction, pairing each cycle '
        'birth with its filling simplex. Gunnar Carlsson (2009, DOI '
        '10.1090/S0273-0979-09-01249-X) surveyed Vietoris–Rips and Čech point-cloud '
        'barcodes, and Cohen-Steiner, Edelsbrunner, and Harer (2007, DOI '
        '10.1007/s00454-006-1276-5) bounded diagram shifts under tame perturbations by '
        'the supremum norm. Robins et al. (2016, DOI 10.1002/2015WR017937) applied '
        'persistence to micro-CT images of bead packings, sand, sandstones, and '
        'limestone to estimate percolating sphere radii.'
    ),
    'act1_stakes': (
        'Explicit boundary matrices for dense Vietoris–Rips clique filtrations could '
        'exhaust memory. Ulrich Bauer (2021, DOI 10.1007/s41468-021-00071-5) lowered '
        'time and memory in Ripser using implicit coboundaries and apparent-pair '
        'gradients. This folio is an explanation, not a design method for structures, '
        'foundations, rock engineering, hydrology, or clinical care, and none of its '
        'numbers may be used on a real structure or patient sample.'
    ),
    'pullquote': (
        '"Persistent homology replaces a single fragile threshold choice with a nested '
        "simplicial filtration, pairing each topological cycle's birth scale with the "
        'scale where a bounding chain fills it."'
    ),
    'chronology': [
        (
            '1895–1900',
            'Henri Poincaré publishes Analysis Situs and its early complements, studying '
            'manifold homologies, Betti numbers, and polyhedral subdivisions.',
        ),
        (
            '2002',
            'Edelsbrunner, Letscher & Zomorodian formulate alpha-complex topological '
            'persistence and modulo-two filtration pairing (DOI '
            '10.1007/s00454-002-2885-2).',
        ),
        (
            '2007–2009',
            'Cohen-Steiner, Edelsbrunner & Harer show bottleneck stability for tame '
            'functions (DOI 10.1007/s00454-006-1276-5); Carlsson surveys point-cloud '
            'persistence barcodes (DOI 10.1090/S0273-0979-09-01249-X).',
        ),
        (
            '2016–2021',
            'Robins et al. relate micro-CT persistence to percolating sphere radii in '
            'bead, sand, and rock scans (DOI 10.1002/2015WR017937); Bauer publishes '
            'Ripser for Vietoris–Rips barcodes (DOI 10.1007/s41468-021-00071-5).',
        ),
    ],
    'act2_title': (
        'Act II — How It Works: Alpha & Vietoris–Rips Filtrations, Z_2 Boundary '
        'Reduction & Bottleneck Stability'
    ),
    'act2_intuition': (
        'For a finite point cloud X in ℝ^d, Carlsson (2009, DOI '
        '10.1090/S0273-0979-09-01249-X) and Ripser (Bauer 2021, DOI '
        '10.1007/s41468-021-00071-5) index Vietoris–Rips cliques by diameter t '
        '(||x_a − x_b|| ≤ t, so t = 2ε for ball radius ε), whereas 3D alpha filtrations '
        'restrict to Delaunay subcomplexes (DOI 10.1007/s00454-002-2885-2). Over Z_2, '
        '∂_{k−1} ∘ ∂_k = 0 gives H_k = ker(∂_k)/im(∂_{k+1}) of rank β_k, and χ = β_0 − '
        'β_1 + β_2 when β_k = 0 for k ≥ 3. In Plate M.10-A, the abstract 7-vertex flag '
        '2-skeleton (planar sketch, not to 2D 2ε scale: |V| = 7, |E| = 10, |F| = 1 '
        'triangle, zero 4-cliques, three chordless 4-cycles) has β_0 = 1, β_1 = 3, '
        'β_2 = 0, and χ = −2. On the 10-point playground ring (R = 115 px), the 1-cycle '
        'opens at r₁ = 35.54 px and closes via 4-hop triangles at r₄ = 109.37 px.'
    ),
    'act2_deepening': (
        'Cohen-Steiner, Edelsbrunner, and Harer (2007, DOI 10.1007/s00454-006-1276-5) '
        'bounded bottleneck shift by d_B(D(f), D(g)) ≤ ||f − g||_∞ for tame functions. '
        'Each birth-death pair (b_i, d_i) lies at L_∞ distance (d_i − b_i)/2 from b = d '
        '(39.0 nm for the illustrative [38, 116] nm bar). Under a uniform bound δ in '
        'matching units, bars with d_i − b_i > 2δ stay off b = d, whereas Slider 2 '
        '(σ = 0.08) is a dimensionless display index.'
    ),
    'act2_analogy': (
        'Spring snowmelt rising slowly across a mountain basin separates shallow dips '
        'from deep valley passes. Small hollows fill within centimeters of water rise, '
        'while deep passes linking neighboring valleys stay distinct across many meters. '
        'Where the analogy stops: rising water sweeps one height across a '
        'two-dimensional terrain, whereas a three-dimensional simplicial filtration '
        'connects pairwise distances and can enclose hollow cavities.'
    ),
    'act2_plain_primer': (
        'In the Deep Lab drawer, Simplicial Filtration Scale sweeps the growing ball '
        'radius from 15.0 to 140.0 nanometers (default 65.0 nanometers, or 130.0 '
        'nanometers in pairwise diameter), moving the vertical scan line across three '
        'fixed illustrative loop bars from 38 to 116, 48 to 96, and 60 to 72 '
        'nanometers. Point-Cloud Perturbation Noise sweeps a dimensionless display '
        'index from 0.02 to 0.35 (default about 0.08). The first and fourth readout '
        'cards stay fixed text for the seven-vertex model and non-design scope.'
    ),
    'distill_diagram': {
        'analogy_title': 'The Flooding Mountain Pass',
        'analogy_sub': 'Rising water merges shallow hollows fast; 3D clique filtrations differ',
        'force_a_title': 'Simplicial Filtration Scale',
        'force_a_sub': 'Indexes ball radius ε as simplices enter and bound cycles',
        'force_b_title': 'Uniform Perturbation Bound δ',
        'force_b_sub': 'Tame stability bounds diagram shift by d_B ≤ ||f − g||_∞',
        'threshold_title': 'Diagonal Separation vs. Collapse',
        'threshold_pass': 'Model: bars with d_i − b_i > 2δ stay off the b = d diagonal',
        'threshold_fail': 'Model: bars with d_i − b_i ≤ 2δ might shift onto b = d',
    },
    'walkthrough': [
        (
            'Experiment 1 (2D Bubble-Grower Ring & Figure-8): In the playground below, '
            'sweep Bubble Radius on the 10-point ring across 35.54 px (loop birth) and '
            '109.37 px (4-hop triangle fill), or switch to Figure-8 (β₁ = 2 at 48 px).'
        ),
        (
            'Experiment 2 (Simplicial Filtration Scale ε): In the Deep Lab, sweep ε '
            'across 15.0–140.0 nm to move the scan line across the three schematic H₁ '
            'bars ([38, 116], [48, 96], [60, 72] nm); the 7-vertex β₁ = 3 card stays fixed.'
        ),
        (
            'Experiment 3 (Dimensionless Jitter σ & Four Stages): Sweep σ (0.02–0.35, '
            'dimensionless display index, not equated to nm) and step Stages 1–4.'
        ),
    ],
    'act4_title': 'Act IV — Micro-CT Porous Tomography, Implicit Coboundary Solvers & Open Frontiers',
    'act4_human_ai': (
        'Robins et al. (2016, DOI 10.1002/2015WR017937) related persistence in '
        'micro-CT images of bead packings, sand, sandstones, and limestone to '
        'pore-size distributions and percolating sphere radius, complementing Folios '
        'E.01 and E.09 while Ripser (Bauer 2021, DOI 10.1007/s41468-021-00071-5) cuts '
        'Vietoris–Rips memory via implicit coboundaries.'
    ),
    'act4_deepening': (
        'Pairing micro-CT persistence (DOI 10.1002/2015WR017937) with flow solvers '
        'could suggest porous descriptors, though voxel resolution, segmentation, and '
        'wetting alter permeability and were not tested here. Multi-parameter '
        'persistence (Carlsson 2009, DOI 10.1090/S0273-0979-09-01249-X) remains an '
        'open mathematical problem, not an engineering design code.'
    ),
    'cf_bridge': (
        'Triad Synthesis Note (E.01 + P.03 + M.05 -> M.10): Button et al. (2012, DOI '
        '10.1126/science.1223012) proposed the airway gel-on-brush model separating '
        'mucus from epithelia. Whether micro-CT persistence methods (DOI '
        '10.1002/2015WR017937) transfer to imaged biopolymer gels remains untested, and '
        'charge or binding might still trap particles; nothing here is clinical guidance.'
    ),
    'sources': [
        (
            'Edelsbrunner, H., Letscher, D., & Zomorodian, A. (2002). Topological persistence '
            'and simplification. Discrete & Computational Geometry, 28(4), 511–533. DOI: '
            '10.1007/s00454-002-2885-2.'
        ),
        (
            'Cohen-Steiner, D., Edelsbrunner, H., & Harer, J. (2007). Stability of '
            'persistence diagrams. Discrete & Computational Geometry, 37(1), 103–120. DOI: '
            '10.1007/s00454-006-1276-5.'
        ),
        (
            'Carlsson, G. (2009). Topology and data. Bulletin of the American Mathematical '
            'Society, 46(2), 255–308. DOI: 10.1090/S0273-0979-09-01249-X.'
        ),
        (
            'Button, B., Cai, L.-H., Ehre, C., Kesimer, M., Hill, D. B., Sheehan, J. K., '
            'Boucher, R. C., & Rubinstein, M. (2012). A periciliary brush promotes the lung '
            'health by separating the mucus layer from airway epithelia. Science, 337(6097), '
            '937–941. DOI: 10.1126/science.1223012.'
        ),
        (
            'Robins, V., Saadatfar, M., Delgado-Friedrichs, O., & Sheppard, A. P. (2016). '
            'Percolating length scales from topological persistence analysis of micro-CT '
            'images of porous materials. Water Resources Research, 52(1), 315–329. DOI: '
            '10.1002/2015WR017937.'
        ),
        (
            'Bauer, U. (2021). Ripser: efficient computation of Vietoris–Rips persistence '
            'barcodes. Journal of Applied and Computational Topology, 5(3), 391–423. DOI: '
            '10.1007/s41468-021-00071-5.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
            'context of citations and classifies their intent using deep learning '
            '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
            '10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" id="tp-m10-svg-stage" viewBox="0 0 680 220" role="img" '
        'aria-label="Abstract combinatorial 7-vertex flag 2-skeleton (|V|=7, |E|=10, |F|=1, '
        'beta_0=1, beta_1=3, chi=-2) and schematic H0/H1 persistence barcode diagram '
        '(illustration, not data)">\n'
        '            <line x1="40" y1="188" x2="640" y2="188" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <g id="tp-m10-simplicial-complex" transform="translate(172, 112)">\n'
        '              <polygon points="-28,-16 28,-16 0,26" fill="var(--tp-prussian)" '
        'fill-opacity="0.22" stroke="var(--tp-prussian)" stroke-width="1.8"/>\n'
        '              <line x1="-28" y1="-16" x2="0" y2="-60" stroke="var(--tp-minium)" '
        'stroke-width="2.2"/>\n'
        '              <line x1="0" y1="-60" x2="76" y2="-8" stroke="var(--tp-minium)" '
        'stroke-width="2.2"/>\n'
        '              <line x1="76" y1="-8" x2="28" y2="-16" stroke="var(--tp-minium)" '
        'stroke-width="2.2"/>\n'
        '              <line x1="76" y1="-8" x2="38" y2="52" stroke="var(--tp-minium)" '
        'stroke-width="2.2"/>\n'
        '              <line x1="38" y1="52" x2="0" y2="26" stroke="var(--tp-minium)" '
        'stroke-width="2.2"/>\n'
        '              <line x1="38" y1="52" x2="-68" y2="20" stroke="var(--tp-minium)" '
        'stroke-width="2.2"/>\n'
        '              <line x1="-68" y1="20" x2="-28" y2="-16" stroke="var(--tp-minium)" '
        'stroke-width="2.2"/>\n'
        '              <circle cx="-28" cy="-16" r="4.8" fill="var(--tp-prussian)"/>\n'
        '              <circle cx="28" cy="-16" r="4.8" fill="var(--tp-prussian)"/>\n'
        '              <circle cx="0" cy="26" r="4.8" fill="var(--tp-prussian)"/>\n'
        '              <circle cx="0" cy="-60" r="4.8" fill="var(--tp-verdigris)"/>\n'
        '              <circle cx="76" cy="-8" r="4.8" fill="var(--tp-verdigris)"/>\n'
        '              <circle cx="38" cy="52" r="4.8" fill="var(--tp-verdigris)"/>\n'
        '              <circle cx="-68" cy="20" r="4.8" fill="var(--tp-verdigris)"/>\n'
        '            </g>\n'
        '            <text id="tp-m10-svg-left-head" x="24" y="26" font-size="9.4" font-weight="600" '
        'fill="currentColor">7-Vertex Flag 2-Skeleton (|V|=7, |E|=10, |F|=1)</text>\n'
        '            <text id="tp-m10-svg-betti-text" x="24" y="203" font-size="9.4" '
        'fill="var(--tp-verdigris)">Fixed Invariants: β₀ = 1 · β₁ = 3 Loops · χ = −2</text>\n'
        '            <line x1="350" y1="24" x2="350" y2="195" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text id="tp-m10-svg-right-head" x="358" y="26" font-size="9.4" font-weight="600" '
        'fill="currentColor">Schematic Barcode ([15, 140] nm Teaching Axis)</text>\n'
        '            <line x1="380" y1="56" x2="625" y2="56" stroke="var(--tp-prussian)" '
        'stroke-width="4"/>\n'
        '            <line x1="380" y1="74" x2="465" y2="74" stroke="var(--tp-prussian)" '
        'stroke-width="4"/>\n'
        '            <line id="tp-m10-h1-bar-main" x1="425.1" y1="114" x2="578.0" y2="114" '
        'stroke="var(--tp-verdigris)" stroke-width="5"/>\n'
        '            <line id="tp-m10-h1-bar-mid" x1="444.7" y1="134" x2="538.8" y2="134" '
        'stroke="var(--tp-verdigris)" stroke-width="4"/>\n'
        '            <line id="tp-m10-h1-bar-short" x1="468.2" y1="154" x2="491.7" y2="154" '
        'stroke="var(--tp-minium)" stroke-width="3"/>\n'
        '            <line id="tp-m10-eps-scan" x1="478.0" y1="42" x2="478.0" y2="174" '
        'stroke="var(--tp-minium)" stroke-width="1.8" stroke-dasharray="4,3"/>\n'
        '            <text id="tp-m10-svg-bar-note" x="492" y="103" font-size="9" fill="var(--tp-verdigris)">H₁ bar: '
        '[38, 116] nm (illustrative)</text>\n'
        '            <text id="tp-m10-stab-text" x="358" y="203" font-size="8.8" '
        'fill="var(--tp-prussian)">ε=65.0 nm (3/3) · d_B ≤ ||f−g||_∞ (illustration, not data)</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': 'Teal threads joining small steel pins into triangles and clusters on a dark graphite board.',
    'caption': (
        'Conceptual Vision Plate M.10-V (Imagining What It Would Look Like) · AI-generated '
        'illustration of a board of pins joined by glowing thread wherever two lie within one '
        'reach: a physical picture of a Vietoris–Rips complex at a single scale. The equations '
        'and the fixed model live in the deterministic plates below.'
    ),
}

DISPATCH = {
    'kicker': (
        'ALGEBRAIC TOPOLOGY & POROUS TOMOGRAPHY · SYNTHESIZING E.01, P.03 & M.05 · '
        'PERSISTENT HOMOLOGY'
    ),
    'headline': 'Persistent Homology, Bottleneck Stability & Percolating Sphere Scales in Micro-CT Porous Media',
    'body': (
        "Synthesizing Folios E.01, P.03, and M.05, Edelsbrunner, Letscher, and Zomorodian's "
        'alpha-complex persistence (DOI 10.1007/s00454-002-2885-2) pairs cycle births and '
        'deaths across scales, while Robins et al. (2016, DOI 10.1002/2015WR017937) relate '
        'micro-CT persistence in bead, sand, and rock scans to percolating sphere radii.'
    ),
}

META_3D = (
    'Vietoris–Rips Filtration & Betti Persistence Landscape (illustration, not data)',
    'X: Filtration Scale ε (nm) · Z: Cycle Homology Class · Y: Persistence Lifetime (illustration, not data)',
)

ES_TRANSLATION = {
    'title_es': (
        'Homología Persistente, Filtraciones Simpliciales de Vietoris–Rips, Códigos de '
        'Barras de Betti y Umbrales Topológicos de Percolación en Medios Desordenados'
    ),
    'subtitle_es': (
        'Sintetizando los Folios E.01, P.03 y M.05: un modelo explicativo—no un método '
        'de diseño estructural, hidrológico ni clínico—sobre cómo la homología '
        'persistente empareja nacimientos y cierres de ciclos a través de las escalas.'
    ),
    'why_es': (
        'El deshielo lento en una cuenca llena pronto las pozas someras mientras los '
        'pasos profundos entre valles permanecen distintos durante metros de ascenso: '
        'una imagen cotidiana para separar ruido breve de conductos persistentes.'
    ),
    'plain_es': (
        'Sostén una esponja de cocina seca frente a una lámpara de escritorio. '
        '¿Puede cruzar el agua de un lado al otro? Bajo aumento aparecen huecos '
        'diminutos, cuellos estrechos y conductos amplios entrelazados. Medirlos con '
        'un solo corte fijo podría fallar si el escáner introduce pequeños desvíos de '
        'posición. La homología persistente hace crecer paso a paso una esfera '
        'alrededor de cada punto. Las muescas superficiales se llenan rápido y dejan '
        'barras cortas, mientras los conductos amplios siguen abiertos durante muchos '
        'pasos como barras horizontales largas. Estos resúmenes ayudan a estimar '
        'escalas de poro en tomografías tridimensionales de arena, esferas y roca. La '
        'carga eléctrica y la adhesión química también pueden frenar partículas en '
        'geles húmedos, por lo que la geometría es solo una condición. Nada aquí puede '
        'usarse como guía estructural, hidrológica ni clínica. Cada ejemplo es '
        'ilustrativo.'
    ),
    'deep_es': (
        'Edelsbrunner, Letscher y Zomorodian (2002, DOI 10.1007/s00454-002-2885-2) '
        'definieron la persistencia sobre filtraciones alfa 3D módulo dos, y Ripser '
        '(Bauer 2021, DOI 10.1007/s41468-021-00071-5) indexa cliques de Vietoris–Rips '
        'por diámetro t = 2ε. En la Lámina M.10-A, el 2-esqueleto bandera abstracto de '
        '7 vértices (|V| = 7, |E| = 10, |F| = 1) tiene β_0 = 1, β_1 = 3, β_2 = 0 y '
        'χ = −2; en el anillo de 10 puntos (R = 115 px), el ciclo nace en 35.54 px y '
        'cierra en 109.37 px, mientras [38, 116] nm (distancia L_∞ de 39.0 nm a b = d) '
        'es ilustrativo y σ = 0.08 es adimensional.'
    ),
    'bridge_es': (
        'Nota conceptual, no un resultado: Button et al. (2012, DOI '
        '10.1126/science.1223012) propusieron el modelo de gel sobre cepillo periciliar '
        'en la vía aérea. Si los resúmenes de persistencia de Robins et al. (2016, DOI '
        '10.1002/2015WR017937) sirven en geles biológicos es una pregunta no probada, y '
        'la carga o unión química puede frenar partículas; nada aquí es consejo médico.'
    ),
    'act1_title_es': 'Acto I — Por qué falla una sola regla fija',
    'act1_dropcap_es': (
        'Cuando Vanessa Robins y sus colegas analizaron núcleos de arenisca porosa, medir '
        'las aberturas internas con una sola regla fija daba una respuesta que dependía de '
        'la regla elegida. Una regla diminuta deja granos aislados; una regla ancha funde '
        'la roca en un solo bloque sólido. ¿Cuáles aberturas son conductos reales y cuáles '
        'son desorden superficial? En 2002, Herbert Edelsbrunner, David Letscher y Afra '
        'Zomorodian dejaron de elegir una sola regla. Recorrieron todas las escalas y '
        'emparejaron la escala en que se abre cada ciclo con la escala donde las formas '
        'crecientes lo cierran. Los destellos breves marcan muescas someras; los intervalos '
        'largos trazan canales duraderos en roca y arena. En 2016, Robins y coautores '
        'aplicaron ese emparejamiento a escaneos volumétricos de esferas, arena, areniscas '
        'y caliza para estimar la mayor esfera capaz de cruzar.'
    ),
    'act1_body_es': (
        'La memoria Analysis Situs de Henri Poincaré (1895) preguntó qué permanece sin '
        'cambios cuando una lámina se estira sin romperse: piezas conectadas, ciclos y '
        'cavidades persisten aunque cambien las longitudes. Las nubes de puntos '
        'tridimensionales con ruido de escaneos físicos resistieron esa teoría cuando había '
        'que fijar un solo umbral frágil.\n\nEdelsbrunner, Letscher y Zomorodian (2002, DOI '
        '10.1007/s00454-002-2885-2) definieron la persistencia sobre complejos alfa '
        'tridimensionales mediante reducción de frontera módulo dos. Gunnar Carlsson (2009, '
        'DOI 10.1090/S0273-0979-09-01249-X) revisó códigos de barras de Vietoris–Rips y '
        'Čech, y Cohen-Steiner, Edelsbrunner y Harer (2007, DOI 10.1007/s00454-006-1276-5) '
        'acotaron el desplazamiento de diagramas bajo perturbaciones dóciles con la norma '
        'del supremo. Robins et al. (2016, DOI 10.1002/2015WR017937) relacionaron la '
        'persistencia en micro-CT de esferas, arena, areniscas y caliza con el radio de la '
        'esfera percolante.'
    ),
    'act1_stakes_es': (
        'Las matrices explícitas para filtraciones densas de Vietoris–Rips pueden agotar la '
        'memoria. Ulrich Bauer (2021, DOI 10.1007/s41468-021-00071-5) redujo tiempo y '
        'memoria en Ripser con cofronteras implícitas y pares aparentes. Este folio es una '
        'explicación, no un método de diseño para estructuras, cimentaciones, hidrología ni '
        'atención clínica, y ninguno de sus números puede usarse en una estructura real o '
        'muestra de paciente.'
    ),
    'pullquote_es': (
        '"La homología persistente sustituye la elección de un único umbral frágil por una '
        'filtración simplicial anidada, vinculando la escala de nacimiento de cada ciclo '
        'topológico con la escala en la que una cadena delimitadora lo rellena".'
    ),
    'act2_analogy_es': (
        'El deshielo de primavera que sube lentamente por una cuenca montañosa separa las '
        'depresiones someras de los pasos profundos entre valles. Los huecos pequeños se '
        'llenan con pocos centímetros de agua, mientras que los pasos entre valles vecinos '
        'permanecen distintos durante muchos metros. Donde termina la analogía: el agua '
        'recorre una sola altura sobre un terreno bidimensional, mientras que una filtración '
        'simplicial tridimensional conecta distancias por pares y encierra cavidades huecas.'
    ),
    'act2_plain_primer_es': (
        'En el cajón del Deep Lab, la Escala de Filtración Simplicial barre el radio de '
        'la esfera de 15.0 a 140.0 nanómetros (referencia 65.0 nanómetros, o 130.0 '
        'nanómetros de diámetro), moviendo la línea vertical sobre tres barras '
        'esquemáticas fijas de 38 a 116, 48 a 96 y 60 a 72 nanómetros. El Ruido de '
        'Perturbación recorre un índice visual adimensional de 0.02 a 0.35 (referencia '
        '0.08). La primera y la cuarta tarjeta permanecen en texto fijo para el modelo '
        'de siete vértices y el límite fuera de diseño.'
    ),
    'act2_intuition_es': (
        'Para una nube finita X en ℝ^d, Carlsson (2009, DOI 10.1090/S0273-0979-09-01249-X) y '
        'Ripser (Bauer 2021, DOI 10.1007/s41468-021-00071-5) indexan cliques de '
        'Vietoris–Rips por diámetro t (||x_a − x_b|| ≤ t, con t = 2ε para radio ε), mientras '
        'las filtraciones alfa 3D se restringen a subcomplejos de Delaunay (DOI '
        '10.1007/s00454-002-2885-2). Sobre Z_2, ∂_{k−1} ∘ ∂_k = 0 define H_k = '
        'ker(∂_k)/im(∂_{k+1}) de rango β_k, y χ = β_0 − β_1 + β_2 cuando β_k = 0 para '
        'k ≥ 3. En la Lámina M.10-A, el 2-esqueleto bandera abstracto de 7 vértices (|V| = '
        '7, |E| = 10, |F| = 1 triángulo, cero 4-cliques, tres 4-ciclos sin cuerdas) da '
        'β_0 = 1, β_1 = 3, β_2 = 0 y χ = −2. En el anillo interactivo de 10 puntos (R = 115 '
        'px), el ciclo se abre en r₁ = 35.54 px y cierra por triángulos de 4 saltos en '
        'r₄ = 109.37 px.'
    ),
    'act2_deepening_es': (
        'Cohen-Steiner, Edelsbrunner y Harer (2007, DOI 10.1007/s00454-006-1276-5) acotaron '
        'la distancia de cuello de botella mediante d_B(D(f), D(g)) ≤ ||f − g||_∞ para '
        'funciones dóciles. Cada par (b_i, d_i) dista (d_i − b_i)/2 en norma L_∞ de la '
        'diagonal b = d (39.0 nm para la barra ilustrativa [38, 116] nm). Bajo una cota '
        'uniforme δ en las mismas unidades, barras con d_i − b_i > 2δ quedan fuera de b = d, '
        'mientras que el Deslizador 2 (σ = 0.08) es un índice visual adimensional.'
    ),
    'act4_human_ai_es': (
        'Robins et al. (2016, DOI 10.1002/2015WR017937) vincularon la persistencia en '
        'imágenes de micro-CT de esferas, arena, areniscas y caliza con tamaños de poro y '
        'el radio de la esfera percolante, complementando los Folios E.01 y E.09, mientras '
        'Ripser (Bauer 2021, DOI 10.1007/s41468-021-00071-5) ahorra memoria con cofronteras '
        'implícitas.'
    ),
    'act4_deepening_es': (
        'Unir persistencia en micro-CT (DOI 10.1002/2015WR017937) con modelos de flujo '
        'podría sugerir descriptores porosos, aunque la resolución de vóxel, segmentación y '
        'humectación cambian la permeabilidad y no se probaron aquí. La persistencia '
        'multiparamétrica (Carlsson 2009, DOI 10.1090/S0273-0979-09-01249-X) sigue siendo '
        'un problema matemático abierto, no una norma de diseño.'
    ),
    'disc_body_es': (
        'Sintetizando los Folios E.01, P.03 y M.05, la persistencia del complejo alfa de '
        'Edelsbrunner, Letscher y Zomorodian (DOI 10.1007/s00454-002-2885-2) empareja '
        'nacimientos y cierres de ciclos entre escalas, mientras Robins et al. (2016, DOI '
        '10.1002/2015WR017937) relacionan micro-CT en esferas, arena y roca con radios '
        'percolantes.'
    ),
    'steps_es': [
        (
            'Etapa 1 (Filtraciones Alfa y Vietoris–Rips): Las filtraciones alfa 3D '
            '(Edelsbrunner, Letscher & Zomorodian 2002, DOI 10.1007/s00454-002-2885-2) y '
            'los cliques de Vietoris–Rips (diámetro ||x_a − x_b|| ≤ t en Carlsson 2009, DOI '
            '10.1090/S0273-0979-09-01249-X y Bauer 2021, DOI 10.1007/s41468-021-00071-5, '
            't = 2ε bajo radio ε) construyen complejos anidados.'
        ),
        (
            'Etapa 2 (Nilpotencia de Cadena y Emparejamiento Z_2, DOI '
            '10.1007/s00454-002-2885-2): ∂_{k−1} ∘ ∂_k = 0 define H_k = ker(∂_k)/im(∂_{k+1}) '
            'y empareja nacimientos b_i con cierres d_i. En el anillo de 10 puntos (R = 115 '
            'px), el ciclo se abre en r₁ = 35.54 px y cierra por triángulos de 4 saltos en '
            'r₄ = 109.37 px.'
        ),
        (
            'Etapa 3 (Estabilidad de Cuello de Botella, DOI 10.1007/s00454-006-1276-5): '
            'Cohen-Steiner, Edelsbrunner y Harer acotan d_B(D(f), D(g)) ≤ ||f − g||_∞ para '
            'funciones dóciles; el intervalo ilustrativo [38, 116] nm dista 39.0 nm en norma '
            'L_∞ de b = d, mientras σ = 0.08 es un índice adimensional.'
        ),
        (
            'Etapa 4 (Referencia de Persistencia en Micro-CT, DOI 10.1002/2015WR017937): '
            'Robins et al. (2016) relacionan la persistencia en micro-CT de esferas, arena, '
            'arenisca y caliza con tamaños de poro y radio percolante ([38, 116] nm es texto '
            'ilustrativo fijo; la carga y la unión química también afectan el transporte).'
        ),
    ],
    'rules_es': [
        (
            'Solo para fines explicativos, no es un método de diseño estructural, hidrológico '
            'ni de asesoría médica: ninguno de los números ilustrativos de este folio (65 nm, '
            'beta_0 = 1, beta_1 = 3, chi = -2, 38-116 nm) puede usarse en una estructura real, '
            'cimentación o muestra de paciente; revisa la nilpotencia partial_{k-1} o '
            'partial_k = 0 y trunca chi a beta_0 - beta_1 + beta_2 solo si beta_k = 0 para '
            'k >= 3 (DOI 10.1007/s00454-002-2885-2).'
        ),
        (
            'Aplica la separación diagonal d_i - b_i > 2*delta bajo d_B(D(f), D(g)) <= '
            '||f - g||_inf <= delta solo en unidades coincidentes (DOI '
            '10.1007/s00454-006-1276-5), distingue diámetro t = 2*epsilon frente a radio '
            'epsilon en Vietoris-Rips (DOI 10.1090/S0273-0979-09-01249-X; DOI '
            '10.1007/s41468-021-00071-5), y no iguales un índice adimensional (sigma = '
            '0.08) con nanómetros.'
        ),
        (
            'Distingue la persistencia de Robins et al. (2016, DOI 10.1002/2015WR017937) en '
            'imágenes de micro-CT de esferas, arena, arenisca y caliza frente a propuestas no '
            'probadas en geles biológicos, nota que la carga y la unión química pueden frenar '
            'partículas, e indica cuándo las lecturas son texto ilustrativo fijo.'
        ),
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Anillo y Ocho en el espacio interactivo): Arrastra el Radio de '
            'burbuja en el anillo de 10 puntos por 35.54 px (apertura del ciclo) y 109.37 px '
            '(relleno por triángulos de 4 saltos), o cambia a Ocho (β₁ = 2 en 48 px).'
        ),
        (
            'Experimento 2 (Escala de Filtración Simplicial ε): En el Deep Lab, barre ε entre '
            '15.0 y 140.0 nm para mover la línea de escaneo sobre las tres barras H₁ '
            'esquemáticas ([38, 116], [48, 96], [60, 72] nm); la tarjeta β₁ = 3 queda fija.'
        ),
        (
            'Experimento 3 (Fluctuación adimensional σ y Cuatro Etapas): Barre σ (0.02–0.35, '
            'índice visual adimensional, sin igualarlo a nm) y recorre las Etapas 1–4.'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'El paso de montaña inundado',
        'analogy_sub': 'El agua que sube fusiona rápido los huecos someros; las filtraciones 3D difieren',
        'force_a_title': 'Escala de Filtración Simplicial',
        'force_a_sub': 'Indexa el radio de la bola ε cuando entran símplices y cierran ciclos',
        'force_b_title': 'Cota de Perturbación Uniforme δ',
        'force_b_sub': 'La estabilidad dócil acota el cambio del diagrama con d_B ≤ ||f − g||_∞',
        'threshold_title': 'Separación Diagonal frente a Colapso',
        'threshold_pass': 'Modelo: las barras con d_i − b_i > 2δ quedan fuera de la diagonal b = d',
        'threshold_fail': 'Modelo: las barras con d_i − b_i ≤ 2δ pueden desplazarse hacia b = d',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA LATERAL M.10-A · FILTRACIONES ALFA, CLIQUES DE VIETORIS–RIPS Y RIPSER',
        'body': (
            'El Folio E.01 utilizó percolación en red cuadrada (p_c ≈ 0.5927). Edelsbrunner, '
            'Letscher y Zomorodian (2002, DOI 10.1007/s00454-002-2885-2) definieron la '
            'persistencia en complejos alfa 3D, mientras Ripser (Bauer 2021, DOI '
            '10.1007/s41468-021-00071-5) calcula códigos de barras de Vietoris–Rips con '
            'cofronteras implícitas y pares aparentes.'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA LATERAL M.10-B · ESTABILIDAD DE CUELLO DE BOTELLA VS. ÍNDICE ADIMENSIONAL',
        'body': (
            'Cohen-Steiner, Edelsbrunner y Harer (2007, DOI 10.1007/s00454-006-1276-5) acotan '
            'd_B(D(f), D(g)) ≤ ||f − g||_∞ bajo norma del supremo en unidades iguales. El '
            'ruido aleatorio no acotado carece de supremo finito sin truncamiento, y σ = 0.08 '
            'aquí es un control visual adimensional.'
        ),
    },
}
