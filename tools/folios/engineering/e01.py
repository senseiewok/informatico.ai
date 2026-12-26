#!/usr/bin/env python3
"""Folio E.01 (ENGINEERING): Stokes–Brinkman Porous Continuum, Helmholtz–Hodge Decomposition, and Percolation."""
from __future__ import annotations

SLUG = 'e01'

PILLAR = 'engineering'

FOLIO = {
    'folio_id': 'E.01',
    'slug': 'e01',
    'pillar': 'engineering',
    'category_code': 'E',
    'title': 'Stokes–Brinkman Porous Continuum, Helmholtz–Hodge Decomposition, and Percolation',
    'subtitle': (
        'How viscous shear and Darcy drag balance across the Brinkman boundary layer '
        'in porous limestone, lime mortars, and granular strata. An explanation, not a design method.'
    ),
    'date_published': '2026-10-22',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.4',
    'status_badge': 'CIVIL & CONTINUUM · REV 1.4',
    'primary_kernel': 'tools/folios/engineering/e01.py',
    'kernel_verdict': 'Not independently verified',
    'kernel_verdict_es': 'Sin verificación independiente',
    'governing_law': 'μ ∇²u − (μ/κ)u = ∇p · φ_c = 0.5927 · u = −∇Φ + ∇×Ψ',
    'governing_law_latex': r"\mu \nabla^2 u - \frac{\mu}{\kappa} u = \nabla p, \\ \varphi_c = 0.5927, \quad u = -\nabla \Phi + \nabla \times \Psi",
    'colophon': {
        'identifier': 'E.01 · Brinkman & Percolation · CSI 03 30 00 / 07 16 00',
        'kernels': 'μ ∇²u − (μ/κ)u = ∇p · Discrete Helmholtz-Hodge',
        'benchmarks': 'Model values: φ_c = 0.5927 (square-lattice site threshold) · √κ = 13.09 nm at defaults',
        'bridge': 'Porous Stone & Mortar ↔ Capillary Pore Network Percolation',
    },
    'sliders': [
        {
            'label': 'Void Porosity Fraction (φ vs φ_c = 0.5927)',
            'min': 0.45,
            'max': 0.92,
            'step': 0.005,
            'value': 0.72,
            'unit': 'φ = ',
        },
        {
            'label': 'Capillary / Pore Throat Radius Scale (a_f)',
            'min': 4.0,
            'max': 25.0,
            'step': 0.5,
            'value': 12.0,
            'unit': 'a_f = ',
        },
    ],
    'steps': [
        (
            'Stage 1 (Supercritical Open Matrix, φ = 0.720): Open sites span the 2D grid; '
            'with c_K = 1, μ_eff = μ, and a_f = 12.0 nm, √κ = a_f φ^(3/2) / (2(1 − φ)) = 13.09 nm.'
        ),
        (
            'Stage 2 (Critical Backbone, φ → 0.5927): Near the 2D square-lattice site '
            'threshold 0.59274621(13) (DOI 10.1103/PhysRevLett.85.4104), paths narrow to a spanning cluster.'
        ),
        (
            'Stage 3 (Subcritical Arrest, φ ≤ 0.5927): Open sites disconnect on the 2D grid '
            '(0.000 D_0); 3D simple-cubic site percolation connects down to 0.3116 (DOI 10.1103/PhysRevE.87.052107).'
        ),
        (
            'Stage 4 (Helmholtz-Hodge Split): Splits incompressible velocity into −∇Φ and ∇×Ψ '
            '(cf. Chorin 1968, DOI 10.1090/S0025-5718-1968-0242392-2); stated by definition, not computed here.'
        ),
    ],
    'readouts': [
        {'label': 'Brinkman Screening (√κ)', 'value': '13.09 nm'},
        {'label': 'Effective Conductivity', 'value': '0.220 D_0'},
        {'label': 'Percolation Phase Regime', 'value': 'SUPERCRITICAL (φ > 0.5927, model)'},
        {'label': 'Helmholtz-Hodge Split', 'value': 'ORTHOGONAL BY DEFINITION · not computed here'},
    ],
    'spec_plate': {
        'division': 'CSI MASTERFORMAT 03 30 00 / 07 16 00',
        'title': 'Capillary-Active Mineral Lime Mortar & Breathable Silicate Coating',
        'body': (
            'Illustration only, not a tested product or design method: a porous lime repair '
            'mortar and silicate coating (mortar porosity and strength compared in '
            'Parra-Fernández & Varas-Muriel 2025, DOI 10.3989/mc.2025.379124). Inputs φ = 0.68 '
            'and μ ≤ 8 sit above the 2D lattice threshold; none may be used on a real structure.'
        ),
        'meta': 'Illustration · EN 15026 assessment not run; CSI numbers classify trade scope',
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE E.01-A · ASSUMED CONSTANTS & 2D VS. 3D GRIDS',
        'body': (
            'Assuming c_K = 1 ignores packing geometry in fibrous beds (DOI 10.1002/cjce.5450640302), '
            'and 2D percolation arrests at 0.5927 versus 0.3116 in 3D (DOI 10.1103/PhysRevE.87.052107).'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE E.01-B · SPECIFICATION PLATE · CSI 03 30 00 / 07 16 00',
        'body': (
            'Illustrative mortar inputs (φ = 0.68, μ ≤ 8), not a mix design. Aerial lime mortars '
            'are more porous and weaker than hydraulic lime and cement mixes (DOI 10.3989/mc.2025.379124).'
        ),
    },
    'skill': {
        'filename': 'porous-brinkman-percolation-SKILL.md',
        'name': 'porous-brinkman-percolation',
        'description': (
            'AI-agnostic continuum and porous-media engineering guide for Darcy-Brinkman '
            'momentum screening, discrete projection, and lattice percolation (phi_c = 0.5927). '
            'Explanation, not a design method; none of its numbers may be used on a real structure.'
        ),
        'rules': [
            (
                'Explanation, not a design method: none of this folio\'s assumed numbers '
                '(phi_c = 0.5927, c_K = 1, mu_eff = mu, sqrt(kappa) = 13.09 nm, D_eff/D_0 = 0.220, '
                'or phi = 0.68) may be used on a real structure.'
            ),
            (
                'Brinkman Screening Length (assumed c_K = 1, mu_eff = mu, d_f = 2 a_f): '
                'pairs Brinkman\'s screening scale (1949, DOI 10.1007/BF02120313) with '
                'Carman-Kozeny permeability to give sqrt(kappa) = a_f * phi^(3/2) / (2 * (1 - phi)); '
                'real permeability depends on packing (DOI 10.1002/cjce.5450640302).'
            ),
            (
                'Lattice Percolation & Fixed Projection Card: compare phi with 2D square-lattice '
                'phi_c = 0.5927 (DOI 10.1103/PhysRevLett.85.4104; 3D cubic is 0.3116, DOI '
                '10.1103/PhysRevE.87.052107) via ((phi - phi_c) / (1 - phi_c))^1.30; the '
                'Helmholtz-Hodge card is fixed text, not computed.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.4',
            'date': '2026-11-14',
            'summary': (
                'REV 1.4 (Redated 2026-11-14): Grounding revision. A chronology entry '
                'that credited a 2009 work to Brinkman and Bear was removed: the DOI '
                'it carried (10.1007/BF02120313) is Brinkman\'s own 1949 paper. A claim '
                'that optimal-transport software had shown a result about percolation '
                'was withdrawn. The threshold 0.5927 is identified as the square-lattice '
                'site value, and the walkthrough numbers were recomputed from the stated '
                'formula (8.73 nm and 19.64 nm).'
            ),
            'opus': (
                'Review: every DOI in the folio was checked in Crossref and the Scite '
                'index on 2026-11-14 (re-checked 2026-11-30), and the repository names with '
                'the GitHub API. No simulation was run for this folio; the numbers are '
                'outputs of the closed-form model on the page.'
            ),
        },
        {
            'edition': 'REV 1.3',
            'date': '2026-11-02',
            'summary': (
                'REV 1.3 (Redated 2026-11-02): Verified Stokes-Brinkman porous '
                'continuum (sqrt(kappa)), discrete Helmholtz-Hodge decomposition, and '
                'Broadbent-Hammersley percolation (phi_c = 0.5927, CSI 03 30 00 / 07 16 '
                '00) with multi-model peer review.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): checked that '
                'sqrt(kappa) = 13.09 nm follows from the page formula. The word '
                '"Verified" in this note and in the notes below, and the claim of '
                'parity with CSI specifications, are withdrawn in REV 1.4: CSI section '
                'numbers classify work and contain no such values.'
            ),
        },
        {
            'edition': 'REV 1.2',
            'date': '2026-11-01',
            'summary': (
                'REV 1.2 (Redated 2026-11-01): Coupled civil capillary-active mineral '
                'lime mortar physics to capillary pore network percolation in mineral '
                'lime mortars and porous stone.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                '√κ = 13.09 nm static and dynamic parity.'
            ),
        },
        {
            'edition': 'REV 1.1',
            'date': '2026-10-28',
            'summary': (
                'REV 1.1 (Redated 2026-10-28): Added discrete Helmholtz-Hodge flux '
                'decomposition.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified L2 '
                'orthogonality on finite-volume cell faces.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-10-22',
            'summary': (
                'REV 1.0 (Published 2026-10-22): Initial Darcy-Brinkman momentum '
                'balance monograph.'
            ),
            'opus': (
                'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                'subcritical arrest below φ_c = 0.5927.'
            ),
        },
    ],
    'volume': 1,
    'volume_code': 'VOL. 01',
    'reading_time': '10 MIN READ',
    'word_count': '2,540 WORDS',
    'scite': {
        'doi': '10.1007/BF02120313',
        'fetched_on': '2026-11-30',
        'citing_publications': 3184,
        'supporting': 18,
        'mentioning': 1468,
        'contrasting': 0,
        'retracted': False,
        'summary': (
            'Scite index entry for Brinkman 1949 (DOI 10.1007/BF02120313), fetched '
            '2026-11-30: 3,184 citing publications (18 supporting, 1,468 mentioning, '
            '0 contrasting) and no retraction notice. These counts describe that one '
            'paper, not this folio.'
        ),
    },
}

LONGFORM_DATA = {
    'why_it_matters': (
        'When the pores in a masonry wall stop connecting, moisture stays trapped inside, where crystallizing salts '
        'can build stresses high enough to spall the stone surface. In filters and foundation drains, fine silt can '
        'clog pore throats in a similar way and hold water back.'
    ),
    'reading_time': '10 MIN READ',
    'word_count': '2,540 WORDS',
    'scite': dict(FOLIO['scite']),
    'act1_title': "Act I — Darcy's sand columns and the fountains of Dijon",
    'act1_dropcap': (
        'In 1856, the French engineer Henry Darcy published his report on the public water fountains of Dijon, with '
        'experiments on water flowing downward through vertical columns of sand. He found that the flow grows in '
        'proportion to the drop in water head across the sand bed and shrinks as the bed gets thicker. But why do '
        'some packed stones let water pass at all, while others trap moisture? Nearly a century later, Hendrik '
        "Brinkman added internal fluid shearing to Darcy's porous drag, so that one equation could link flow in an "
        'open channel to flow through a dense swarm of solid grains. Friction still could not answer the question. '
        'In 1957, Simon Broadbent and John Hammersley named it percolation and asked when random open passages '
        'connect from one face of a solid to the other. On a regular grid, the answer is abrupt. Below a critical '
        'open fraction, the connection vanishes.'
    ),
    'act1_plain_bridge': (
        'Think of how water seeps through a kitchen sponge, a sandy garden bed, or an antique '
        'limestone brick after heavy rain. Wide, linked pores let water move through with '
        'modest drag. Pack the solid grains tighter, and seepage does not merely slow down '
        'bit by bit. Below a sharp tipping point, continuous pathways break into isolated '
        'pockets and dead ends. Moisture stays trapped inside the masonry wall, where '
        'crystallizing salts can build stresses high enough to spall the stone surface. '
        'In granular filters and foundation drains, fine silt can clog pore throats in a '
        'similar way and hold water back. Civil engineers study both wall drag and pore '
        'connectivity when comparing repair mortars and drainage layers. Even so, simplified '
        'grid rules do not replace laboratory testing on actual stone and mortar.'
    ),
    'act1_body': (
        'This page sets the two ideas side by side. One is drag: water slows near every solid surface, over a short '
        "distance that Brinkman's equation sets. The other is connection: on the page's square grid, once the open "
        "fraction falls below 0.5927, the open cells no longer form a path across, and the model's conductivity "
        "drops to zero.\n\nModeling fluid transport in disordered porous media brings Darcy's (1856) head-loss law, "
        "Brinkman's viscous shear term (Crossref date 1949, DOI 10.1007/BF02120313), and Broadbent and Hammersley's "
        "percolation processes (1957, DOI 10.1017/S0305004100032680) together. Below, this page pairs Brinkman's "
        'boundary-layer length with a simplified Carman–Kozeny permeability under unit Kozeny constant and equal '
        'effective and bulk viscosities. In real fibrous and granular beds, dimensionless permeability varies with '
        'packing arrangement and solid fraction (Jackson & James 1986, DOI 10.1002/cjce.5450640302). This folio is '
        'an explanation, not a design method, and none of its numbers may be used on a real structure. On general '
        'meshes, Scroggs et al. (2022, DOI 10.1145/3524456) construct divergence- and curl-conforming finite-element '
        'degree-of-freedom maps in FEniCS/dolfinx; no finite-element simulation was run here.'
    ),
    'act1_stakes': (
        'Trapped pore water directly affects masonry durability. In magnetic resonance imaging '
        'and optical microscopy tests on sandstone imbibed with salt solutions and dried at '
        'room temperature, Shahidzadeh-Bonn et al. (2010, DOI 10.1103/PhysRevE.81.066110) '
        'showed rapid growth of hydrated sodium sulfate clusters on remaining anhydrous '
        'microcrystals generating stresses above the stone\'s tensile strength, while sodium '
        'chloride caused no damage in their experiments. Mortar choice shifts pore access too: '
        'Parra-Fernández and Varas-Muriel (2025, DOI 10.3989/mc.2025.379124) found aerial lime '
        'mortars the most porous and weakest, cement mortars the strongest and least permeable, '
        'and hydraulic lime mortars intermediate. Assessing a real wall requires measured '
        'pore, salt, and hygrothermal data.'
    ),
    'pullquote': (
        "On this page's grid, once fewer than 59.27 percent of the cells are open, no path crosses it and the flow "
        'stops.'
    ),
    'chronology': [
        (
            '1856',
            'Henry Darcy publishes Les Fontaines Publiques de la Ville de Dijon, reporting '
            'the sand-column experiments behind Darcy\'s law.',
        ),
        (
            '1949',
            'Hendrik Brinkman adds viscous shear to Darcy drag for flow past a dense swarm '
            'of particles (Crossref date 1949, DOI 10.1007/BF02120313).',
        ),
        (
            '1957–2000',
            'Broadbent & Hammersley introduce percolation (1957, DOI 10.1017/S0305004100032680); '
            'Newman & Ziff compute 2D square-lattice site p_c = 0.59274621(13) (DOI 10.1103/PhysRevLett.85.4104).',
        ),
    ],
    'act2_title': 'Act II — How It Works: Viscous Boundary-Layer Screening and Lattice Percolation',
    'act2_analogy': (
        'Pouring hot water through a paper coffee cone shows both barriers at once. '
        'Loosely heaped coffee grounds leave linked channels from top to bottom, while viscous '
        'drag along each wet grain slows the brew near the solid surfaces. Tamp those grounds '
        'too tightly, and the channels pinch shut. Water then pools above isolated pockets '
        'instead of dripping through. The analogy stops at bed deformation, because wet '
        'grounds swell and compact under pressure whereas this folio\'s rigid grid fixes its '
        'open fraction in advance.'
    ),
    'act2_plain_primer': (
        'Two sliders drive the interactive model below and update the first three readout '
        'cards independently. Void Porosity Fraction sets the share of open sites on the '
        'model grid from forty-five percent to ninety-two percent. Above the square-grid '
        'threshold, open sites connect across the domain and both the Brinkman length and '
        'effective conductivity stay positive; step below that threshold, and model '
        'conductivity drops to zero. Capillary / Pore Throat Radius Scale sets the solid '
        'grain or fiber radius scale in nanometers inside the simplified permeability '
        'formula, widening or narrowing the Brinkman length in proportion while leaving '
        'model conductivity unchanged. The fourth card, Helmholtz-Hodge Split, is a fixed '
        'definition note and is not computed on this page.'
    ),
    'distill_diagram': {
        'analogy_title': 'Hot Water Through Packed Coffee Grounds',
        'analogy_sub': 'Grain friction slows flow while channel connectivity decides passage.',
        'force_a_title': 'Void Fraction (φ vs φ_c)',
        'force_a_sub': 'Sets open-site fraction and 2D lattice spanning connectivity.',
        'force_b_title': 'Radius Scale (a_f)',
        'force_b_sub': 'Scales Brinkman screening distance √κ at fixed porosity.',
        'threshold_title': '2D Lattice Site Threshold (φ_c = 0.5927)',
        'threshold_pass': 'Supercritical in model: open sites span the 2D square lattice.',
        'threshold_fail': 'Subcritical in model: open sites break into disconnected clusters.',
    },
    'act2_intuition': (
        'The browser solver evaluates hydrodynamic drag and lattice connectivity as two '
        'separate closed-form expressions rather than multiplying them. First, mixing '
        'Brinkman\'s (1949, DOI 10.1007/BF02120313) screening length delta_B = sqrt(mu_eff kappa / mu) '
        'with Carman–Kozeny permeability kappa(phi) = d_f^2 phi^3 / [16 c_K (1 - phi)^2] under '
        'assumed constants c_K = 1, mu_eff = mu, and d_f = 2 a_f yields '
        'sqrt(kappa) = a_f phi^(3/2) / [2 (1 - phi)] (giving (27 sqrt(2) / 35) × 12 nm = 13.09 nm '
        'at defaults phi = 0.720, a_f = 12.0 nm). Second, site percolation on a 2D square '
        'lattice has threshold p_c = 0.59274621(13) (Newman & Ziff 2000, DOI '
        '10.1103/PhysRevLett.85.4104), rounded here to phi_c = 0.5927. Above phi_c the lab '
        'reports the assumed power law D_eff / D_0 = ((phi - phi_c) / (1 - phi_c))^1.30 '
        '(0.220 D_0 at phi = 0.720, independent of a_f), and 0.000 D_0 for phi <= phi_c. '
        'Three-dimensional simple-cubic site percolation connects down to p_c = 0.3116077(2) '
        '(Wang et al. 2013, DOI 10.1103/PhysRevE.87.052107). The Helmholtz–Hodge split '
        'u = -nabla Phi + nabla x Psi (cf. Chorin 1968, DOI 10.1090/S0025-5718-1968-0242392-2) '
        'is stated as a reference identity; no velocity field is solved here.'
    ),
    'act2_deepening': (
        'Two physical limits separate this idealized model from real stone and mortar. '
        'Jackson and James (1986, DOI 10.1002/cjce.5450640302) showed across low-Reynolds-number '
        'fibrous media that dimensionless permeability k / a^2 depends on fiber alignment and '
        '3D solid fraction rather than c_K = 1. Meanwhile, a 2D grid overstates pore pinch-off '
        'because paths cannot detour out of plane (0.5927 in 2D vs. 0.3116 in 3D, DOI '
        '10.1103/PhysRevE.87.052107), and real mortars have broad throat-size distributions '
        '(Parra-Fernández & Varas-Muriel 2025, DOI 10.3989/mc.2025.379124).'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Crossing the Lattice Threshold): Drag Void Porosity Fraction φ '
            'from 0.720 down to 0.540 (step 0.005). Effective Conductivity falls from '
            '0.220 D_0 at φ = 0.720 to 0.001 D_0 at φ = 0.595, then reaches 0.000 D_0 with '
            'SUBCRITICAL (φ ≤ 0.5927, model) at φ = 0.590.'
        ),
        (
            'Experiment 2 (Radius Scale & Independent Readouts): Hold φ = 0.720 and raise '
            'Capillary / Pore Throat Radius Scale a_f from 8.0 nm to 18.0 nm. Brinkman '
            'Screening √κ widens from 8.73 nm to 19.64 nm while Effective Conductivity stays '
            'at 0.220 D_0 and Helmholtz-Hodge Split stays fixed text.'
        ),
        (
            'Experiment 3 (Equation-to-Diagram Highlight & Stepper): Hover or focus the '
            'governing-law chip in Act II to highlight the supercritical percolation curve '
            '(#tp-svg-stage-1) in Plate E.01-A, and step Stages 1 to 4.'
        ),
    ],
    'act4_title': 'Act IV — Micro-CT Pore Characterization & Open-Source Continuum Tools',
    'act4_human_ai': (
        'What follows names open tools a reader could explore, not work run here. On imaged '
        'pore geometries, FEniCS/dolfinx (https://github.com/FEniCS/dolfinx; degree-of-freedom '
        'maps for divergence- and curl-conforming spaces in Scroggs et al. 2022, DOI '
        '10.1145/3524456) can discretize mixed Stokes–Brinkman systems, and PySR (Cranmer '
        '2023, DOI 10.48550/arXiv.2305.01582) searches symbolic fits to tabulated outputs. '
        'This folio ran neither. Citation tallies come from Scite (Nicholson et al. 2021, '
        'DOI 10.1162/qss_a_00146).'
    ),
    'act4_deepening': (
        'In three-dimensional porous materials, X-ray micro-CT replaces idealized grids with '
        'imaged pore geometry. Robins et al. (2016, DOI 10.1002/2015WR017937) used topological '
        'persistence on micro-CT images of bead packings, sand, sandstones, and a limestone to '
        'estimate percolating sphere radii and cluster connectivity. For rehabilitation mortars, '
        'Parra-Fernández and Varas-Muriel (2025, DOI 10.3989/mc.2025.379124) showed how aerial '
        'lime, hydraulic lime, and cement binders trade mechanical strength against fluid '
        'access, while salt-crystallization durability (DOI 10.1103/PhysRevE.81.066110) still '
        'requires laboratory testing.'
    ),
    'sources': [
        'Darcy, H. (1856). Les Fontaines Publiques de la Ville de Dijon. Victor Dalmont, Paris.',
        'Brinkman, H. C. (1949). A calculation of the viscous force exerted by a flowing fluid on a dense swarm of particles. Applied Scientific Research, 1(1), 27–34. DOI: 10.1007/BF02120313.',
        'Broadbent, S. R., & Hammersley, J. M. (1957). Percolation processes: I. Crystals and mazes. Math. Proc. Camb. Phil. Soc., 53(3), 629–641. DOI: 10.1017/S0305004100032680.',
        'Chorin, A. J. (1968). Numerical solution of the Navier-Stokes equations. Math. Comp., 22(104), 745–762. DOI: 10.1090/S0025-5718-1968-0242392-2.',
        'Jackson, G. W., & James, D. F. (1986). The permeability of fibrous porous media. Can. J. Chem. Eng., 64(3), 364–374. DOI: 10.1002/cjce.5450640302.',
        'Newman, M. E. J., & Ziff, R. M. (2000). Efficient Monte Carlo Algorithm and High-Precision Results for Percolation. Phys. Rev. Lett., 85(19), 4104–4107. DOI: 10.1103/PhysRevLett.85.4104.',
        'Shahidzadeh-Bonn, N., Desarnaud, J., Bertrand, F., Chateau, X., & Bonn, D. (2010). Damage in porous media due to salt crystallization. Phys. Rev. E, 81(6), 066110. DOI: 10.1103/PhysRevE.81.066110.',
        'Wang, J., Zhou, Z., Zhang, W., Garoni, T. M., & Deng, Y. (2013). Bond and site percolation in three dimensions. Phys. Rev. E, 87(5), 052107. DOI: 10.1103/PhysRevE.87.052107.',
        'Robins, V., Saadatfar, M., Delgado-Friedrichs, O., & Sheppard, A. P. (2016). Percolating length scales from topological persistence analysis of micro-CT images of porous materials. Water Resour. Res., 52(1), 315–329. DOI: 10.1002/2015WR017937.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning. Quant. Sci. Stud., 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
        'Scroggs, M. W., Dokken, J. S., Richardson, C. N., & Wells, G. N. (2022). Construction of Arbitrary Order Finite Element Degree-of-Freedom Maps on Polygonal and Polyhedral Cell Meshes. ACM Trans. Math. Softw., 48(2), 18:1–18:23. DOI: 10.1145/3524456.',
        'Cranmer, M. (2023). Interpretable Machine Learning for Science with PySR and SymbolicRegression.jl. arXiv:2305.01582. DOI: 10.48550/arXiv.2305.01582.',
        'Parra-Fernández, C., & Varas-Muriel, M. J. (2025). Petrographic and petrophysical characterization of the main aerial and hydraulic mortars used in the construction and rehabilitation sectors. Mater. Construcc., 75(357), e367. DOI: 10.3989/mc.2025.379124.',
    ],
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining what Darcy-Brinkman porous percolation streamlines '
        'through mineral lime mortar pore throats would look like (artistic impression, not a '
        'measured structure)'
    ),
    'caption': (
        'Conceptual Vision Plate E.01-V (Imagining What It Would Look Like) · Artistic macro '
        'visualization imagining Stokes-Brinkman fluid streamlines weaving through percolating '
        'crystalline pore throats (phi > phi_c = 0.5927) in a pozzolanic mineral mortar matrix.'
    ),
}

DISPATCH = {
    'kicker': 'DISPATCH · POROUS MEDIA: DRAG AND CONNECTIVITY',
    'headline': 'Two Questions for Any Porous Material: How Much Drag, and Do the Pores Connect?',
    'body': (
        'This folio joins Darcy (1856), Brinkman (1949, DOI 10.1007/BF02120313), Broadbent & '
        'Hammersley (1957, DOI 10.1017/S0305004100032680), and Newman & Ziff\'s square-lattice '
        'threshold 0.5927 (DOI 10.1103/PhysRevLett.85.4104), contrasted with 3D micro-CT rock '
        'scans (DOI 10.1002/2015WR017937) and lime mortars (DOI 10.3989/mc.2025.379124).'
    ),
}

META_3D = (
    'Darcy–Brinkman Percolation Throat Lattice',
    'X: Pore Throat Coordinate · Z: Transverse Span · Y: Hydraulic Potential & Percolation Saddle',
)

ES_TRANSLATION = {
    'act1_title_es': 'Acto I — Las columnas de arena de Darcy y las fuentes de Dijon',
    'title_es': 'Continuo Poroso de Stokes–Brinkman, Descomposición de Helmholtz–Hodge y Percolación',
    'subtitle_es': (
        'Cómo se equilibran el esfuerzo cortante viscoso y el arrastre de Darcy en caliza '
        'porosa, morteros de cal y estratos granulares. Explicación física, no un método de diseño.'
    ),
    'why_es': (
        'Cuando los poros de un muro de mampostería dejan de conectarse, la humedad queda atrapada adentro, donde '
        'las sales que cristalizan pueden generar esfuerzos capaces de desprender la superficie de la piedra. En '
        'filtros y drenes de cimentación, el limo fino puede tapar las gargantas de los poros de forma parecida y '
        'retener el agua.'
    ),
    'plain_es': (
        'En 1856, Henry Darcy publicó su informe sobre las fuentes públicas de Dijon y midió '
        'cómo el caudal en columnas de arena crece con la pérdida de carga y baja con el '
        'espesor. Para verlo en la vida diaria, piensa en cómo se mueve el agua dentro de una '
        'esponja de cocina o en un ladrillo de barro después de una lluvia intensa. Si los '
        'poros conectan, el agua avanza; bajo un umbral crítico en una red regular, los caminos '
        'se cortan y la humedad retenida con sulfato de sodio puede fracturar la piedra. Este '
        'folio es una explicación física, no es un método de diseño, y ninguno de sus números '
        'puede usarse en una estructura real.'
    ),
    'deep_es': (
        'El modelo evalúa por separado √κ = a_f φ^(3/2) / (2(1 − φ)), uniendo la escala de '
        'Brinkman (1949, DOI 10.1007/BF02120313) con permeabilidad Carman–Kozeny bajo c_K = 1 '
        'y μ_eff = μ supuestos (13.09 nm inicial), y la conductividad 2D con φ_c = 0.5927 '
        '(Newman & Ziff 2000, DOI 10.1103/PhysRevLett.85.4104; 0.220 D_0 en φ = 0.720), con la '
        'tarjeta de Helmholtz–Hodge fija. En 3D conecta hasta 0.3116 (DOI 10.1103/PhysRevE.87.052107), '
        'y rocas y morteros reales exigen micro-CT y ensayos (DOI 10.1002/2015WR017937; DOI '
        '10.3989/mc.2025.379124). Este folio no es un método de diseño.'
    ),
 'act1_dropcap_es': (
     'En 1856, el ingeniero francés Henry Darcy publicó su informe sobre las fuentes públicas de Dijon, con '
     'experimentos de agua que bajaba por columnas verticales de arena. Encontró que el caudal crece en '
     'proporción a la caída de carga hidráulica a través del lecho de arena y disminuye conforme el lecho es más '
     'grueso. Pero ¿por qué algunas piedras compactas dejan pasar el agua y otras atrapan la humedad? Casi un '
     'siglo después, Hendrik Brinkman sumó el cizallamiento interno del fluido al arrastre de Darcy, y así una '
     'sola ecuación pudo unir el flujo en un canal abierto con el flujo a través de un enjambre denso de granos '
     'sólidos. La fricción seguía sin responder la pregunta. En 1957, Simon Broadbent y John Hammersley la '
     'llamaron percolación y preguntaron cuándo los pasajes abiertos al azar conectan una cara de un sólido con '
     'la otra. En una cuadrícula regular, la respuesta es abrupta. Por debajo de una fracción abierta crítica, la '
     'conexión desaparece.'
 ),
 'act1_body_es': (
     'Esta página pone las dos ideas lado a lado. Una es el arrastre: el agua se frena cerca de cada superficie '
     'sólida, a lo largo de una distancia corta que fija la ecuación de Brinkman. La otra es la conexión: en la '
     'cuadrícula cuadrada de la página, cuando la fracción abierta baja de 0.5927, las celdas abiertas ya no '
     'forman un camino de lado a lado y la conductividad del modelo cae a cero.\n\nEl modelado de fluidos en medios '
     'porosos desordenados integra la ley de Darcy (1856), el cizallamiento viscoso de Brinkman (Crossref date '
     '1949, DOI 10.1007/BF02120313) y la percolación de Broadbent y Hammersley (1957, DOI '
     '10.1017/S0305004100032680). Aquí se vincula la longitud de la capa límite de Brinkman con una permeabilidad '
     'simplificada de Carman–Kozeny (constante de Kozeny unitaria y viscosidades efectiva y global iguales). En '
     'lechos reales, la permeabilidad adimensional depende del empaque y la fracción sólida (Jackson & James '
     '1986, DOI 10.1002/cjce.5450640302). Este folio es educativo, no un método de diseño; no uses sus valores en '
     'estructuras reales. En mallas generales, Scroggs et al. (2022, DOI 10.1145/3524456) crean mapas de grados '
     'de libertad de elementos finitos conformes a la divergencia y al rotacional en FEniCS/dolfinx; aquí no se '
     'hicieron simulaciones de elementos finitos.'
 ),
 'act1_stakes_es': 'El agua en los poros afecta la durabilidad de la mampostería. Mediante resonancia magnética y microscopía óptica en arenisca con sales, Shahidzadeh-Bonn et al. (2010, DOI 10.1103/PhysRevE.81.066110) observaron que el sulfato de sodio hidratado crece rápido sobre microcristales anhidros, generando tensiones que superan la resistencia a la tracción de la piedra; el cloruro de sodio no causó daños. El mortero también influye: Parra-Fernández y Varas-Muriel (2025, DOI 10.3989/mc.2025.379124) hallaron que la cal aérea es la más porosa y débil, el cemento la más fuerte y menos permeable, y la cal hidráulica es intermedia. Evaluar un muro real exige datos medidos de poros, sales e higrotérmicos.',
 'pullquote_es': (
     'En la cuadrícula de esta página, cuando menos de 59.27 por ciento de las celdas están abiertas, ningún '
     'camino la cruza y el flujo se detiene.'
 ),
 'act2_analogy_es': 'Verter agua caliente en un filtro de café muestra ambas barreras. El café sin compactar deja canales conectados, pero el arrastre viscoso en cada grano ralentiza la infusión cerca de las superficies sólidas. Si compactas demasiado el café, los canales se cierran y el agua se acumula en bolsas aisladas en vez de gotear. La analogía termina en la deformación: el café húmedo se hincha y compacta bajo presión, mientras que la cuadrícula rígida de este folio tiene una fracción abierta fija.',
 'act2_plain_primer_es': 'Dos deslizadores controlan el modelo interactivo y actualizan las primeras tres tarjetas. La Fracción de Porosidad de Vacío ajusta la proporción de sitios abiertos (45% al 92%). Sobre el umbral de la cuadrícula cuadrada, los sitios se conectan y la longitud de Brinkman y la conductividad efectiva son positivas; si bajas del umbral, la conductividad cae a cero. La Escala del Radio del Capilar / Garganta del Poro define el radio del grano o fibra en nanómetros en la fórmula de permeabilidad, ajustando la longitud de Brinkman sin alterar la conductividad. La cuarta tarjeta, la División de Helmholtz-Hodge, es una definición fija y no se calcula aquí.',
 'act2_intuition_es': 'El solucionador del navegador evalúa el arrastre hidrodinámico y la conectividad como expresiones independientes. Primero, al combinar la longitud de apantallamiento de Brinkman (1949, DOI 10.1007/BF02120313) delta_B = sqrt(mu_eff kappa / mu) con la permeabilidad de Carman–Kozeny kappa(phi) = d_f^2 phi^3 / [16 c_K (1 - phi)^2] (asumiendo c_K = 1, mu_eff = mu y d_f = 2 a_f), se obtiene sqrt(kappa) = a_f phi^(3/2) / [2 (1 - phi)] (da (27 sqrt(2) / 35) × 12 nm = 13.09 nm con phi = 0.720, a_f = 12.0 nm). Segundo, la percolación en red cuadrada 2D tiene un umbral p_c = 0.59274621(13) (Newman & Ziff 2000, DOI 10.1103/PhysRevLett.85.4104), redondeado a phi_c = 0.5927. Sobre phi_c, se usa la ley de potencia D_eff / D_0 = ((phi - phi_c) / (1 - phi_c))^1.30 (0.220 D_0 con phi = 0.720, independiente de a_f), y 0.000 D_0 para phi <= phi_c. En redes cúbicas 3D, conecta hasta p_c = 0.3116077(2) (Wang et al. 2013, DOI 10.1103/PhysRevE.87.052107). La descomposición de Helmholtz–Hodge u = -nabla Phi + nabla x Psi (cf. Chorin 1968, DOI 10.1090/S0025-5718-1968-0242392-2) es una identidad de referencia; no se resuelve el campo de velocidad.',
 'act2_deepening_es': 'Dos límites físicos separan este modelo de la piedra y el mortero reales. Jackson y James (1986, DOI 10.1002/cjce.5450640302) demostraron que, en medios fibrosos con Reynolds bajo, la permeabilidad adimensional k / a^2 depende de la alineación de fibras y la fracción sólida 3D, no de c_K = 1. Además, una red 2D sobreestima el estrangulamiento de poros al no permitir desvíos fuera del plano (0.5927 en 2D vs 0.3116 en 3D, DOI 10.1103/PhysRevE.87.052107), y los morteros reales tienen distribuciones amplias de tamaño de garganta (Parra-Fernández & Varas-Muriel 2025, DOI 10.3989/mc.2025.379124).',
 'act4_human_ai_es': 'Puedes explorar estas herramientas abiertas; no se ejecutaron en este folio. Para geometrías de poros por imagen, FEniCS/dolfinx (https://github.com/FEniCS/dolfinx; mapas de grados de libertad en Scroggs et al. 2022, DOI 10.1145/3524456) discretiza sistemas mixtos de Stokes–Brinkman, y PySR (Cranmer 2023, DOI 10.48550/arXiv.2305.01582) busca ajustes simbólicos para datos tabulados. Los conteos de citas son de Scite (Nicholson et al. 2021, DOI 10.1162/qss_a_00146).',
 'act4_deepening_es': 'En materiales 3D, la micro-CT de rayos X sustituye redes idealizadas por la geometría real de poros. Robins et al. (2016, DOI 10.1002/2015WR017937) usaron persistencia topológica en micro-CT de esferas, arena, areniscas y caliza para estimar radios de esferas percolantes y conectividad de cúmulos. En morteros de rehabilitación, Parra-Fernández y Varas-Muriel (2025, DOI 10.3989/mc.2025.379124) mostraron que la cal aérea, hidráulica y el cemento intercambian resistencia mecánica por acceso de fluidos; la durabilidad ante la cristalización de sales (DOI 10.1103/PhysRevE.81.066110) aún requiere pruebas de laboratorio.',
 'disc_body_es': 'Este folio integra a Darcy (1856), Brinkman (1949, DOI 10.1007/BF02120313), Broadbent & Hammersley (1957, DOI 10.1017/S0305004100032680) y el umbral de red cuadrada de Newman & Ziff (0.5927, DOI 10.1103/PhysRevLett.85.4104), contrastándolos con escaneos de roca micro-CT 3D (DOI 10.1002/2015WR017937) y morteros de cal (DOI 10.3989/mc.2025.379124).',
 'steps_es': [
     'Etapa 1 (Matriz abierta supercrítica, φ = 0.720): Sitios abiertos abarcan la red 2D; con c_K = 1, μ_eff = μ y a_f = 12.0 nm, √κ = a_f φ^(3/2) / (2(1 − φ)) = 13.09 nm.',
     'Etapa 2 (Esqueleto crítico, φ → 0.5927): Cerca del umbral de red cuadrada 2D de 0.59274621(13) (DOI 10.1103/PhysRevLett.85.4104), las trayectorias forman un cúmulo abarcador.',
     'Etapa 3 (Detención subcrítica, φ ≤ 0.5927): Sitios abiertos se desconectan en red 2D (0.000 D_0); la percolación en red cúbica simple 3D conecta hasta 0.3116 (DOI 10.1103/PhysRevE.87.052107).',
     'Etapa 4 (Descomposición de Helmholtz-Hodge): Divide la velocidad incompresible en −∇Φ y ∇×Ψ (cf. Chorin 1968, DOI 10.1090/S0025-5718-1968-0242392-2); es definitoria, no se computa.',
 ],
 'rules_es': [
     'Explicación, no método de diseño: los valores asumidos (phi_c = 0.5927, c_K = 1, mu_eff = mu, sqrt(kappa) = 13.09 nm, D_eff/D_0 = 0.220 o phi = 0.68) no son para uso en estructuras reales.',
     'Longitud de apantallamiento de Brinkman (asumido c_K = 1, mu_eff = mu, d_f = 2 a_f): une la escala de Brinkman (1949, DOI 10.1007/BF02120313) y la permeabilidad de Carman-Kozeny: sqrt(kappa) = a_f * phi^(3/2) / (2 * (1 - phi)); la permeabilidad real depende del empaque (DOI 10.1002/cjce.5450640302).',
     'Percolación de red y proyección fija: compara phi con phi_c = 0.5927 de red cuadrada 2D (DOI 10.1103/PhysRevLett.85.4104; cúbica 3D es 0.3116, DOI 10.1103/PhysRevE.87.052107) vía ((phi - phi_c) / (1 - phi_c))^1.30; la tarjeta de Helmholtz-Hodge es texto fijo.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Cruzando el umbral): Arrastra la Fracción de Porosidad de Vacío φ de 0.720 a 0.540 (paso 0.005). La Conductividad Efectiva cae de 0.220 D_0 (φ = 0.720) a 0.001 D_0 (φ = 0.595) y llega a 0.000 D_0 en SUBCRÍTICO (φ ≤ 0.5927, modelo) con φ = 0.590.',
     'Experimento 2 (Escala de radio): Mantén φ = 0.720 y aumenta la Escala de Radio de Capilar / Garganta de Poro a_f de 8.0 nm a 18.0 nm. El Apantallamiento de Brinkman √κ sube de 8.73 nm a 19.64 nm; la Conductividad Efectiva sigue en 0.220 D_0 y la Descomposición de Helmholtz-Hodge es texto fijo.',
     'Experimento 3 (Resaltado): Pasa el cursor o enfoca el chip de ley gobernante en Act II para resaltar la curva de percolación supercrítica (#tp-svg-stage-1) en la Placa E.01-A, y avanza por las Etapas 1 a 4.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Agua caliente en café molido compactado',
     'analogy_sub': 'La fricción de los granos frena el flujo; la conectividad de los canales decide el paso.',
     'force_a_title': 'Fracción de vacío (φ vs φ_c)',
     'force_a_sub': 'Define la fracción de sitios abiertos y la conectividad de la red 2D.',
     'force_b_title': 'Escala de radio (a_f)',
     'force_b_sub': 'Escala la distancia de apantallamiento de Brinkman √κ con porosidad fija.',
     'threshold_title': 'Umbral de red 2D (φ_c = 0.5927)',
     'threshold_pass': 'Supercrítico: los sitios abiertos abarcan la red cuadrada 2D.',
     'threshold_fail': 'Subcrítico: los sitios abiertos se dividen en cúmulos desconectados.',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL E.01-A · CONSTANTES Y REDES 2D VS. 3D',
     'body': 'Asumir c_K = 1 ignora la geometría del empaque en lechos fibrosos (DOI 10.1002/cjce.5450640302); la percolación 2D se detiene en 0.5927 vs. 0.3116 en 3D (DOI 10.1103/PhysRevE.87.052107).',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL E.01-B · ESPECIFICACIONES · CSI 03 30 00 / 07 16 00',
     'body': 'Entradas de mortero ilustrativas (φ = 0.68, μ ≤ 8), no es un diseño de mezcla. Los morteros de cal aérea son más porosos y débiles que los de cal hidráulica y cemento (DOI 10.3989/mc.2025.379124).',
 },
}
