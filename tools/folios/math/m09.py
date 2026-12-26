#!/usr/bin/env python3
"""Folio M.09 (MATH): Monge–Kantorovich Optimal Transport, Benamou–Brenier Wasserstein-2 Geodesic Fluid Dynamics, Sinkhorn Entropic Regularization & Flow Matching."""
from __future__ import annotations

SLUG = 'm09'

PILLAR = 'math'

_SCITE = {
    'doi': '10.1007/s002110050002',
    'fetched_on': '2026-12-26',
    'citing_publications': 2593,
    'total_smart_citations': 2223,
    'supporting': 21,
    'mentioning': 2196,
    'contrasting': 0,
    'unclassified': 6,
    'retracted': False,
    'summary': (
        'Scite index [observed: Scite ML citation classification, accessed '
        '2026-12-26]: 0 retractions; 2,593 citing publications and 2,223 '
        'classified citation statements (21 supporting, 2,196 mentioning, '
        '0 contrasting, 6 unclassified) for Benamou & Brenier 2000 '
        '(DOI 10.1007/s002110050002). Counts describe that paper, not this folio.'
    ),
}

FOLIO = {'folio_id': 'M.09',
 'slug': 'm09',
 'pillar': 'math',
 'category_code': 'M',
 'parent_folios': ['M.04', 'M.07', 'M.08'],
 'lineage_mode': 'TRIAD_SYNTHESIS · Synthesizes M.04 PFR Entropic Distance, M.07 Pontryagin '
                 'Control & M.08 Riemannian Geodesics',
 'title': 'Monge–Kantorovich Optimal Transport, Benamou–Brenier Wasserstein-2 Geodesic Fluid '
          'Dynamics, Sinkhorn Entropic Regularization & Flow Matching',
 'subtitle': 'Synthesizing Folios M.04, M.07, and M.08: how Jean-David Benamou and Yann Brenier '
             'recast quadratic Wasserstein-2 optimal transport as a pressureless fluid flow of '
             'least kinetic energy. Under the stated assumptions, numbers are 1D and 4-bin model '
             'values.',
 'date_published': '2026-11-03',
 'date_redated': '2026-11-14',
 'current_edition': 'REV 1.1',
 'status_badge': 'OPTIMAL TRANSPORT · REV 1.1',
 'primary_kernel': 'skills/math/m09/verify_m09_wasserstein_sinkhorn.py',
 'kernel_verdict': 'Checked against stdlib Bures–Wasserstein & log-Sinkhorn script',
 'kernel_verdict_es': 'Comprobado con el script stdlib Bures–Wasserstein y log-Sinkhorn',
 'governing_law': 'W_2²(μ_0, μ_1) = inf ∫_0^1 ∫ ρ|v|² dx dt · ∂_t ρ + ∇·(ρ∇ψ) = 0 · ∂_t ψ + ½|∇ψ|² '
                  '= 0',
 'governing_law_latex': r"W_2^2(\mu_0,\mu_1) = \inf \int_0^1 \int \rho |v|^2\,dx\,dt, \\ \partial_t \rho + \nabla \cdot (\rho \nabla \psi) = 0, \quad \partial_t \psi + \frac{1}{2}|\nabla \psi|^2 = 0",
 'colophon': {'identifier': 'M.09 · Benamou–Brenier Wasserstein-2 Optimal Transport',
              'kernels': 'Benamou–Brenier Continuity & HJB · Bures–Wasserstein 1D · Log-Domain '
                         'Sinkhorn Scaling',
              'benchmarks': '1D Gaussians N(−1.05, 0.83²)→N(1.05, 1.47²): W_2² = 4.82 · t = 0.50 '
                            '(σ = 1.15) · 4-bin Sinkhorn ε = 0.05 (96 steps)',
              'bridge': 'Synthesizes M.04/M.07/M.08 · Waddington-OT trajectory inference '
                        '(Schiebinger et al. 2019) as a method reference'},
 'sliders': [{'label': 'McCann Geodesic Transport Time (t_geo)',
              'min': 0.0,
              'max': 1.0,
              'step': 0.05,
              'value': 0.5,
              'unit': 't = '},
             {'label': 'Sinkhorn Entropic Regularization (eps_reg)',
              'min': 0.01,
              'max': 0.5,
              'step': 0.01,
              'value': 0.05,
              'unit': 'ε = '}],
 'steps': ['Stage 1 (Kantorovich Couplings): Relaxes Monge maps T_# μ_0 = μ_1 into a linear '
           'program over couplings π ∈ Π(μ_0, μ_1) when discrete mass splits (DOI '
           '10.1561/2200000073).',
           'Stage 2 (Brenier Polar Factorization, DOI 10.1002/cpa.3160440402): When μ_0, μ_1 ∈ '
           'P_2(ℝ^d) and μ_0 vanishes on Lebesgue-null sets, T(x) = ∇Φ(x) = x + ∇ψ_0(x) for convex '
           'Φ.',
           'Stage 3 (Benamou–Brenier Geodesic, DOI 10.1007/s002110050002): Minimizing ½∬ ρ|v|² dx '
           'dt = ½W_2² under ∂_t ρ + ∇·(ρv) = 0 gives v = ∇ψ and ∂_t ψ + ½|∇ψ|² = 0 (DOI '
           '10.1006/aima.1997.1634).',
           'Stage 4 (Log-Sinkhorn Scaling, arXiv:1306.0895): Penalty ε KL(π || μ_0⊗μ_1) on the '
           '4-bin [0, 1] grid (LP cost 1/30) converges in 96 steps at ε = 0.05 with bias +0.0029.'],
 'readouts': [{'label': 'Squared Wasserstein Distance (W_2², model)',
               'value': 'W_2²(0→0.50) = 1.20 (full W_2² = 4.82, model)'},
              {'label': 'McCann Geodesic State (m_t, σ_t, model)',
               'value': 'm_0.50 = 0.00 · σ_0.50 = 1.15 (mixture σ = 1.59, model)'},
              {'label': 'Log-Sinkhorn Scaling (4-bin grid, model)',
               'value': '96 steps at ε = 0.05 (⟨C,π_ε⟩ = 0.0362, bias +0.0029, model)'},
              {'label': 'Transport Regime (model)',
               'value': 'MODERATE ENTROPIC SMOOTHING (O(ε) bias, 1D Gaussian & 4-bin model)'}],
 'spec_plate': {'division': 'APPLIED MATHEMATICS & OPTIMAL TRANSPORT · TEACHING STUDY',
                'title': 'Benamou–Brenier Fluid Geodesic & Entropic Sinkhorn Study',
                'body': 'Teaching study under the stated assumptions pairing 1D Gaussian '
                        'displacement interpolation with a simulated 4-bin log-Sinkhorn solver '
                        '(bias caveat). Cited studies are not re-run or verified here.',
                'meta': 'Cited, not reproduced: Brenier 1991 (DOI 10.1002/cpa.3160440402) · '
                        'Benamou & Brenier 2000 (DOI 10.1007/s002110050002) · Peyré & Cuturi 2019 '
                        '(DOI 10.1561/2200000073)'},
 'sidenote_1': {'kicker': 'SIDENOTE M.09-A · OTTO CALCULUS (2001) & MONGE–AMPÈRE CAVEAT',
                'body': 'Felix Otto (2001, DOI 10.1081/PDE-100002243) introduced a formal '
                        'Riemannian calculus on probability densities for porous-medium gradient '
                        'flows. For smooth positive densities f and g with g ∘ ∇Φ > 0, det(D²Φ) = '
                        'f / (g ∘ ∇Φ) holds classically, and in a weak Aleksandrov sense '
                        'otherwise.'},
 'sidenote_2': {'kicker': 'SIDENOTE M.09-B · SNAPSHOT TRAJECTORY INFERENCE (WADDINGTON-OT)',
                'body': 'Because single-cell RNA sequencing destroys cells at each timepoint, '
                        'Schiebinger et al. (2019, DOI 10.1016/j.cell.2019.01.006; erratum DOI '
                        '10.1016/j.cell.2019.02.026) used optimal transport across 315,000 '
                        'profiles over 18 days to estimate ancestor-descendant couplings.'},
 'skill': {'filename': 'wasserstein-optimal-transport-benamou-brenier-SKILL.md',
           'name': 'wasserstein-optimal-transport-benamou-brenier',
           'description': 'AI-agnostic optimal-transport skill for Monge-Kantorovich couplings, '
                          'Brenier polar factorization, Benamou-Brenier Wasserstein-2 fluid '
                          'geodesics, Bures-Wasserstein Gaussian displacement interpolation, and '
                          'entropic Sinkhorn scaling.',
           'rules': ['Relate W_2^2(mu_0, mu_1) = inf int_0^1 int rho |v|^2 dx dt under d_t rho + '
                     'nabla.(rho v) = 0 to kinetic action (1/2) W_2^2 = inf int_0^1 int (1/2) rho '
                     '|v|^2 dx dt, giving v = nabla psi and d_t psi + (1/2)|nabla psi|^2 = 0 (DOI '
                     '10.1007/s002110050002).',
                     'Check that mu_0 vanishes on Lebesgue-null sets before asserting T = nabla '
                     'Phi (DOI 10.1002/cpa.3160440402), and interpolate both mean m_t = (1-t)m_0 + '
                     't m_1 and spread along 1D McCann paths (DOI 10.1006/aima.1997.1634; DOI '
                     '10.1016/j.exmath.2018.01.002).',
                     'Under the stated assumptions, stabilize Sinkhorn updates in the log domain '
                     'for small epsilon > 0, check L1 marginal error against 1e-12 with its '
                     'O(epsilon) bias caveat, and keep simulated 4-bin counts distinct from '
                     'high-D data (arXiv:1306.0895).']},
 'revisions': [{'edition': 'REV 1.1',
                'date': '2026-11-14',
                'summary': 'REV 1.1 (Redated 2026-11-14): Grounding revision. W_2² = 4.82, σ_t = '
                           "1.15 and Sinkhorn counts are labeled as model values, and the 'QED "
                           "PASS' verdict is withdrawn. The claims that optimal transport has "
                           'reconstructed basal-to-ionocyte trajectories and that flow matching '
                           'designs lipid nanoparticles are withdrawn; the bridge now describes a '
                           'possible analysis, sourced to Schiebinger et al. 2019 and the 2018 '
                           'ionocyte papers. The invented 1781 scene is trimmed.',
                'opus': 'Review: DOIs checked in Crossref and Scite on 2026-11-14 (refreshed '
                        '2026-12-26 with stdlib 1D & 4-bin verifier). Added Schiebinger et al. '
                        '2019 (DOI 10.1016/j.cell.2019.01.006), Montoro et al. 2018 (DOI '
                        '10.1038/s41586-018-0393-7) and Plasschaert et al. 2018 (DOI '
                        '10.1038/s41586-018-0394-6).'},
               {'edition': 'REV 1.0',
                'date': '2026-11-03',
                'summary': 'REV 1.0 (Published 2026-11-03): Volume V mathematical monograph '
                           "synthesizing Folios M.04, M.07 & M.08 via Benamou & Brenier's dynamic "
                           'fluid formulation of Wasserstein-2 optimal transport (DOI '
                           '10.1007/s002110050002).',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                        'Bures-Wasserstein closed-form metric, HJB optimality d_t psi + 0.5|nabla '
                        "psi|^2 = 0, and log-Sinkhorn convergence. (REV 1.1: this 'verified' "
                        'wording is withdrawn; no independent check was run.)'}],
 'volume': 5,
 'volume_code': 'VOL. 05',
 'reading_time': '18 MIN READ',
 'word_count': '4,350 WORDS',
 'scite': _SCITE}

LONGFORM_DATA = {'reading_time': '18 MIN READ',
 'word_count': '4,350 WORDS',
 'parent_folios': ['M.04', 'M.07', 'M.08'],
 'lineage_mode': 'TRIAD_SYNTHESIS · Synthesizes M.04 PFR Entropic Distance, M.07 Pontryagin '
                 'Control & M.08 Riemannian Geodesics',
 'scite': _SCITE,
 'act1_title': 'Act I — Uniting M.04 Entropy, M.07 Optimal Control & M.08 Riemannian Geodesics: '
               "From Gaspard Monge's Earthworks to Wasserstein-2 Fluid Dynamics",
 'act1_dropcap': 'In 1781 the French mathematician Gaspard Monge presented a famous memoir in '
                 'Paris on cuts and fills for moving excavated soil into distant trenches. Workers '
                 'had to haul every single shovelful with minimal total labor. Crossing cart paths '
                 'wasted effort, while splitting one load across separate pits broke a strict '
                 'one-to-one assignment. For two centuries, large grids stalled combinatorial '
                 'searches and early linear programs. In 1942 Leonid Kantorovich relaxed rigid '
                 'maps into joint couplings that minimize expected transport cost, and in 1991 '
                 'Yann Brenier linked quadratic maps to convex potentials. In 2000 Jean-David '
                 'Benamou and Yann Brenier recast quadratic optimal transport as the smooth flow '
                 'of a pressureless fluid carrying mass with least kinetic energy. That fluid '
                 'picture turned an old earthwork problem into a clear geometry of moving '
                 'densities.',
 'act1_plain_bridge': 'Have you ever watched a video editor fade one portrait out while fading '
                      'another portrait in at the same time? Halfway through, two ghostly faces '
                      'overlap on screen like a double exposure. Plain averaging blends pixel '
                      'values in place without moving any visual feature across the frame. Optimal '
                      'transport instead treats brightness or probability weight like fine sand '
                      'and slides each grain along a straight path. A single shape travels intact '
                      'instead of smearing in place. Adding a small smoothing penalty lets '
                      'computers approximate that transport plan through alternating row and '
                      'column matrix scalings. Similar tools may help in freight routing, computer '
                      'graphics, generative flow models, and cell time-course studies. Under the '
                      'stated assumptions on this page, the interactive lab recomputes a '
                      'simulated bell-curve path and a four-bin smoothing model.',
 'act1_body': "Monge's map might fail when a discrete source atom splits across two targets; "
              'Kantorovich relaxed transport in 1942 into a linear program over couplings (Peyré & '
              'Cuturi 2019, DOI 10.1561/2200000073). Brenier (1991, DOI 10.1002/cpa.3160440402) '
              'linked quadratic transport to convex gradients and the Monge–Ampère equation. '
              'McCann (1997, DOI 10.1006/aima.1997.1634) introduced displacement interpolation for '
              'gas energies. Benamou and Brenier (2000, DOI 10.1007/s002110050002) recast '
              'quadratic transfer in fluid mechanics via an augmented Lagrangian method.',
 'act1_stakes': 'General linear-programming solvers grow costly once discrete histograms pass a '
                'few hundred bins. Marco Cuturi (2013, arXiv:1306.0895) added an entropic penalty '
                'solved by Sinkhorn–Knopp matrix scaling with an entropic bias caveat. Lipman et '
                'al. (2023, arXiv:2210.02747) paired displacement paths with simulation-free Flow '
                'Matching on ImageNet. Schiebinger et al. (2019, DOI 10.1016/j.cell.2019.01.006) '
                'used optimal transport on 315,000 single-cell profiles over 18 days to estimate '
                'reprogramming trajectories; how far such models might help in other tissues is '
                'untested and not verified here.',
 'pullquote': '"Benamou and Brenier recast quadratic Wasserstein-2 mass transfer as a pressureless '
              'fluid flow whose particles move along straight characteristics guided by a '
              'Hamilton–Jacobi potential."',
 'chronology': [('1781',
                 'Gaspard Monge formulates the cut-and-fill earthwork transport problem (déblais '
                 'et remblais).'),
                ('1942–1991',
                 'Kantorovich relaxes transport to linear programming over couplings; Brenier '
                 'characterizes quadratic maps via convex gradients (DOI 10.1002/cpa.3160440402).'),
                ('1997–2001',
                 'McCann introduces displacement interpolation (DOI 10.1006/aima.1997.1634); '
                 'Benamou & Brenier publish the fluid formulation (DOI 10.1007/s002110050002); '
                 'Otto develops formal Riemannian gradient-flow calculus (DOI '
                 '10.1081/PDE-100002243).'),
                ('2013–2023',
                 'Cuturi introduces entropic Sinkhorn distances (arXiv:1306.0895; DOI '
                 '10.1561/2200000073); Lipman et al. pair displacement paths with Flow Matching '
                 '(arXiv:2210.02747).')],
 'act2_title': 'Act II — How It Works: Benamou–Brenier Continuity, Bures–Wasserstein Geodesics & '
               'Sinkhorn Scaling',
 'act2_intuition': 'Felix Otto (2001, DOI 10.1081/PDE-100002243) introduced a formal Riemannian '
                   'calculus on probability densities with potential tangents v = ∇ψ. For positive '
                   'definite Σ_0 and Σ_1, Bhatia, Jain, and Lim (2019, DOI '
                   '10.1016/j.exmath.2018.01.002) study d_BW(Σ_0, Σ_1) = [Tr Σ_0 + Tr Σ_1 − 2 '
                   'Tr(Σ_0^(1/2) Σ_1 Σ_0^(1/2))^(1/2)]^(1/2), giving W_2² = ||m_0 − m_1||² + '
                   'd_BW(Σ_0, Σ_1)² for Gaussians. In 1D, McCann’s path (1997, DOI '
                   '10.1006/aima.1997.1634) keeps ρ_t Gaussian with m_t = (1 − t)m_0 + t m_1 and '
                   'σ_t = (1 − t)σ_0 + t σ_1. Under the stated assumptions for N(−1.05, 0.83²) and '
                   'N(1.05, 1.47²), W_2² = 2.10² + 0.64² = 4.8196, approximately 4.82, with '
                   'midpoint m_0.50 = 0.00 and σ_0.50 = 1.15, whereas ½μ_0 + ½μ_1 inflates spread '
                   'to approximately 1.59 (and could split into two peaks at wider separation).',
 'act2_deepening': 'In Benamou and Brenier’s formulation (2000, DOI 10.1007/s002110050002), '
                   'W_2²(μ_0, μ_1) = inf ∫_0^1 ∫ ρ|v|² dx dt under ∂_t ρ + ∇·(ρv) = 0. Dual to '
                   '½|x − y|², optimality gives v = ∇ψ and ∂_t ψ + ½|∇ψ|² = 0; in 1D, centered '
                   'ψ(t, x) = ½((σ_1 − σ_0)/σ_t)(x − m_t)² + (m_1 − m_0)(x − m_t) + ½(m_1 − m_0)² t '
                   'satisfies both equations. Rays ẋ = ∇ψ give T(x) = x + ∇ψ_0(x) = ∇Φ(x) when μ_0 '
                   'vanishes on Lebesgue-null sets (Brenier 1991, DOI 10.1002/cpa.3160440402), '
                   'with det(D²Φ) = f / (g ∘ ∇Φ) for smooth positive densities. On our simulated '
                   '4-bin grid x_i = i/3 (μ_0 = [0.15, 0.35, 0.35, 0.15], μ_1 = [0.10, 0.25, 0.40, '
                   '0.25], LP cost 1/30, approximately 0.0333), log-Sinkhorn (arXiv:1306.0895) at '
                   'tolerance 10⁻¹² takes 96 steps at ε = 0.05 (cost 0.0362, bias +0.0029), '
                   'suggesting faster convergence with larger ε.',
 'act2_analogy': 'Everyday analogy: Raking fallen leaves across a yard into a compost bin shows '
                 'coordinated transport. A blower scatters dry leaves into wide clouds. When rakes '
                 'advance together, each leaf travels a straight lane with minimal effort. Where '
                 'the analogy stops: leaves are rigid solids pushed by hand, whereas '
                 'Benamou–Brenier transport evolves a pressureless density and Sinkhorn '
                 'regularization blurs mass across neighbors.',
 'act2_plain_primer': 'Two sliders drive the simulated model below under the stated assumptions. '
                      'McCann Geodesic Transport Time sweeps transport time from 0.00 to 1.00 '
                      'between the two reference bell curves, updating the sub-arc squared '
                      'distance, mean, spread, and moving wave packet. Sinkhorn Entropic '
                      'Regularization sweeps smoothing from 0.01 to 0.50 on the four-bin unit '
                      'interval benchmark, suggesting fewer matrix-scaling steps (about 145 down '
                      'to 13) as smoothing bias caveats grow.',
 'distill_diagram': {'analogy_title': 'The Synchronized Leaf Rake',
                     'analogy_sub': 'Coordinated lanes carry mass cleanly; discrete leaves stop '
                                    'short of fluid blur',
                     'force_a_title': 'McCann Geodesic Time t_geo',
                     'force_a_sub': 'Indexes displacement path ρ_t along straight Hamilton–Jacobi '
                                    'characteristics',
                     'force_b_title': 'Sinkhorn Entropic Blur eps_reg',
                     'force_b_sub': 'Smooths couplings π_ij = u_i K_ij v_j for matrix scaling with '
                                    'O(ε) bias',
                     'threshold_title': 'Displacement Geodesic vs. Mixture Spread',
                     'threshold_pass': '1D Gaussian displacement path keeps symmetric Gaussian '
                                       'spread σ_0.5 = 1.15',
                     'threshold_fail': 'Linear mixture ½μ_0 + ½μ_1 inflates spread to σ_mix = '
                                       '1.59 (two peaks when far apart)'},
 'walkthrough': ['Experiment 1 (Transport Time Slider): Sweep t_geo across 0.00–1.00 to move '
                 '(m_t, σ_t) from (−1.05, 0.83) through (0.00, 1.15) to (1.05, 1.47) with '
                 'W_2²(0→t) = t²·4.82.',
                 'Experiment 2 (Entropic Regularization Slider): Vary eps_reg from 0.01 to 0.50 '
                 'to watch simulated 4-bin log-Sinkhorn drop from 145 to 13 steps while bias '
                 'rises from <10⁻⁴ (for ε ≤ 0.02) to +0.1021.',
                 'Experiment 3 (Four-Stage Stepper): Step through Stages 1–4 for Kantorovich '
                 'couplings, Brenier maps, Benamou–Brenier geodesics, and Sinkhorn scaling.'],
 'act4_title': 'Act IV — Flow Matching, Snapshot Biology & Open High-Dimensional Questions',
 'act4_human_ai': 'Lipman et al. (2023, arXiv:2210.02747) connect displacement interpolation to '
                  'simulation-free Flow Matching for continuous normalizing flows. In civil '
                  'engineering, Monge’s 1781 cut-and-fill problem motivated computational '
                  'transport (Peyré & Cuturi 2019, DOI 10.1561/2200000073), though real grading '
                  'involves soil swell and haul-grade caveats that could shift costs and are not '
                  'modeled here.',
 'act4_deepening': 'Schiebinger et al. (2019, DOI 10.1016/j.cell.2019.01.006) used Waddington-OT '
                   'to estimate couplings across reprogramming snapshots over 18 days. '
                   'Unregularized Wasserstein estimation faces steep high-dimensional sample '
                   'caveats, and extending dynamic transport to curved groups such as SE(3) might '
                   'require regularizers not yet settled.',
 'cf_bridge': 'Standalone Mathematical Monograph (M.04 + M.07 + M.08 -> M.09): Montoro et al. '
              '(2018, DOI 10.1038/s41586-018-0393-7) and Plasschaert et al. (2018, DOI '
              '10.1038/s41586-018-0394-6) identified rare FOXI1-positive airway ionocytes '
              'replenished by basal progenitors as a major source of CFTR transcripts. '
              'Waddington-OT trajectory estimation could be explored on airway time-course data, '
              'but that idea is untested and not verified here, and nothing on this page is '
              'clinical advice.',
 'sources': ['Brenier, Y. (1991). Polar factorization and monotone rearrangement of vector-valued '
             'functions. Comm. Pure Appl. Math., 44(4), 375–417. DOI: 10.1002/cpa.3160440402.',
             'McCann, R. J. (1997). A convexity principle for interacting gases. Advances in '
             'Mathematics, 128(1), 153–179. DOI: 10.1006/aima.1997.1634.',
             'Benamou, J.-D., & Brenier, Y. (2000). A computational fluid mechanics solution to '
             'the Monge-Kantorovich mass transfer problem. Numerische Mathematik, 84(3), 375–393. '
             'DOI: 10.1007/s002110050002.',
             'Otto, F. (2001). The geometry of dissipative evolution equations: The porous medium '
             'equation. Comm. Partial Differential Equations, 26(1–2), 101–174. DOI: '
             '10.1081/PDE-100002243.',
             'Cuturi, M. (2013). Sinkhorn distances: Lightspeed computation of optimal transport. '
             'NeurIPS, 26, 2292–2300. arXiv:1306.0895.',
             'Bhatia, R., Jain, T., & Lim, Y. (2019). On the Bures–Wasserstein distance between '
             'positive definite matrices. Expositiones Mathematicae, 37(2), 165–191. DOI: '
             '10.1016/j.exmath.2018.01.002.',
             'Peyré, G., & Cuturi, M. (2019). Computational optimal transport: With applications '
             'to data sciences. Found. Trends Mach. Learn., 11(5–6), 355–607. DOI: '
             '10.1561/2200000073.',
             'Lipman, Y., et al. (2023). Flow matching for generative modeling. ICLR 2023. '
             'arXiv:2210.02747.',
             'Schiebinger, G., et al. (2019). Optimal-transport analysis of single-cell gene '
             'expression identifies developmental trajectories in reprogramming. Cell, 176(4), '
             '928–943.e22. DOI: 10.1016/j.cell.2019.01.006.',
             'Montoro, D. T., et al. (2018). A revised airway epithelial hierarchy includes '
             'CFTR-expressing ionocytes. Nature, 560(7718), 319–324. DOI: '
             '10.1038/s41586-018-0393-7.',
             'Plasschaert, L. W., et al. (2018). A single-cell atlas of the airway epithelium '
             'reveals the CFTR-rich pulmonary ionocyte. Nature, 560(7718), 377–381. DOI: '
             '10.1038/s41586-018-0394-6.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning. Quant. Sci. '
             'Stud., 2(3), 882–898. DOI: 10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Benamou-Brenier '
        'Wasserstein-2 optimal transport geodesic wave packet interpolation and Sinkhorn entropic '
        'coupling diagram">\n'
        '            <line x1="40" y1="185" x2="640" y2="185" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <path d="M 65.1 185.0 Q 95.0 54.9 124.9 185.0" fill="var(--tp-prussian)" '
        'fill-opacity="0.18" stroke="var(--tp-prussian)" stroke-width="2" '
        'stroke-dasharray="4,3"/>\n'
        '            <path d="M 242.1 185.0 Q 295.0 111.5 347.9 185.0" fill="var(--tp-verdigris)" '
        'fill-opacity="0.18" stroke="var(--tp-verdigris)" stroke-width="2" '
        'stroke-dasharray="4,3"/>\n'
        '            <path id="tp-m09-geodesic-packet" d="M 153.6 185.0 Q 195.0 91.1 236.4 185.0" '
        'fill="var(--tp-minium)" fill-opacity="0.32" stroke="var(--tp-minium)" '
        'stroke-width="2.8"/>\n'
        '            <line x1="95" y1="120" x2="295" y2="148" stroke="var(--tp-minium)" '
        'stroke-width="1.6" stroke-dasharray="5,3"/>\n'
        '            <text x="52" y="26" font-size="10.5" font-weight="600" '
        'fill="currentColor">Benamou–Brenier W₂ Geodesic ρ(t, x) (∂_t ρ + ∇·(ρ ∇ψ) = 0)</text>\n'
        '            <text id="tp-m09-svg-w2-text" x="52" y="206" font-size="10" '
        'fill="var(--tp-verdigris)">W₂²(0→0.50) = 1.20 (full 4.82) · m_t = 0.00, σ_t = '
        '1.15</text>\n'
        '            <line x1="365" y1="24" x2="365" y2="195" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="382" y="26" font-size="10" font-weight="600" '
        'fill="currentColor">Brenier Convex Map T(x) = x + ∇ψ₀(x) = ∇Φ(x)</text>\n'
        '            <path id="tp-m09-map-curve" d="M 390 172 Q 507.5 112.0 625 52" fill="none" '
        'stroke="var(--tp-prussian)" stroke-width="2.80"/>\n'
        '            <circle id="tp-m09-op-dot" cx="507.5" cy="112.0" r="6" '
        'fill="var(--tp-minium)"/>\n'
        '            <text x="390" y="68" font-size="9.5" fill="var(--tp-prussian)">HJB '
        'Optimality: ∂_t ψ + ½|∇ψ|² = 0</text>\n'
        '            <text id="tp-m09-sinkhorn-text" x="390" y="206" font-size="10" '
        'fill="var(--tp-verdigris)">4-Bin Log-Sinkhorn: ε = 0.05 · 96 steps · bias '
        '+0.0029</text>\n'
        '          </svg>'}

PLATE_CAPTION = {
    'alt': 'Two soft mounds of pale powder linked by fine grains along straight brushed titanium rails on a glossy white table.',
    'caption': 'Conceptual Vision Plate M.09-V (Imagining What It Would Look Like) · AI-generated illustration of pale powder grains moving between two mounds along straight titanium rails: a loose, futuristic picture of optimal mass transport. The equations live in the deterministic plates below.',
}

DISPATCH = {'kicker': 'OPTIMAL TRANSPORT DISPATCH · BRENIER MAPS, FLUID GEODESICS & SINKHORN SCALING',
 'headline': 'Benamou–Brenier Dynamic Optimal Transport, McCann Geodesics & Entropic Scaling',
 'body': 'Links Brenier’s polar factorization (DOI 10.1002/cpa.3160440402) and McCann’s '
         'displacement interpolation (DOI 10.1006/aima.1997.1634) with Benamou & Brenier’s fluid '
         'formulation (DOI 10.1007/s002110050002), Otto’s calculus (DOI 10.1081/PDE-100002243), '
         'and Sinkhorn scaling (arXiv:1306.0895; DOI 10.1561/2200000073). Under the stated '
         'assumptions, values shown are simulated model outputs.'}

META_3D = ('Benamou–Brenier Wasserstein-2 Geodesic Transport Bridge',
 'X: Spatial Domain x · Z: Geodesic Time t ∈ [0,1] · Y: Optimal Transport Density ρ(t, x)')

ES_TRANSLATION = {'title_es': 'Transporte Óptimo de Monge–Kantorovich, Dinámica de Fluidos Geodésica Wasserstein-2 '
             'de Benamou–Brenier, Regularización Entrópica de Sinkhorn y Flow Matching',
 'subtitle_es': 'Sintetizando los Folios M.04, M.07 y M.08: cómo Jean-David Benamou y Yann Brenier '
                'replantearon el transporte óptimo Wasserstein-2 como un flujo sin presión de '
                'mínima energía cinética. Los valores mostrados provienen del modelo 1D y Sinkhorn.',
 'why_es': 'Fundir dos retratos en el mismo sitio mezcla brillos sin mover formas; el '
           'transporte óptimo desliza cada porción de masa por carriles rectos como una fila '
           'coordinada de rastrillos.',
 'plain_es': 'En 1781 en París, Gaspard Monge estudió cortes y rellenos para mover tierra hacia '
             'zanjas con el menor esfuerzo total. ¿Has notado que al fundir dos retratos en un '
             'editor de video aparecen dos rostros superpuestos a mitad de la transición? '
             'Promediar píxeles en su sitio mezcla brillos sin desplazar formas. El transporte '
             'óptimo trata el peso de cada imagen como arena fina y desliza cada grano en línea '
             'recta. Así una figura viaja entera sin difuminarse en el lugar. Una penalización '
             'suave aproxima ese plan en computadora escalando filas y columnas de una matriz. '
             'Estas ideas se estudian en logística, gráficas, modelos generativos y biología '
             'celular. En esta página el laboratorio recalcula una trayectoria gaussiana en 1D y '
             'un modelo de Sinkhorn de cuatro nodos.',
 'deep_es': 'Kantorovich relajó el problema de Monge a un programa lineal sobre acoplamientos '
            '(DOI 10.1561/2200000073), y Brenier (1991, DOI 10.1002/cpa.3160440402) caracterizó el '
            'mapa óptimo con gradientes convexos cuando la medida inicial se anula en conjuntos '
            'nulos de Lebesgue. Benamou y Brenier (2000, DOI 10.1007/s002110050002) minimizaron la '
            'energía cinética de un fluido sin presión bajo continuidad y Hamilton–Jacobi sobre '
            'trayectorias de McCann (DOI 10.1006/aima.1997.1634; Otto 2001, DOI '
            '10.1081/PDE-100002243). Con Bures–Wasserstein (Bhatia et al. 2019, DOI '
            '10.1016/j.exmath.2018.01.002), para N(−1.05, 0.83²) y N(1.05, 1.47²) resulta W_2² = '
            '4.8196 (≈ 4.82) y σ_0.5 = 1.15 frente a σ_mix = 1.59 en la mezcla lineal; en la '
            'malla de 4 nodos en [0, 1], Sinkhorn en dominio logarítmico (arXiv:1306.0895) '
            'converge en 96 pasos para ε = 0.05 con sesgo +0.0029.',
 'bridge_es': 'Pregunta hipotética, no un resultado: Montoro et al. (2018, DOI '
              '10.1038/s41586-018-0393-7) y Plasschaert et al. (2018, DOI '
              '10.1038/s41586-018-0394-6) describieron ionocitos ricos en CFTR, y métodos como '
              'Waddington-OT (DOI 10.1016/j.cell.2019.01.006) podrían explorarse en series '
              'temporales aéreas, lo cual no ha sido probado ni verificado aquí ni constituye '
              'orientación clínica.',
 'act1_dropcap_es': 'En 1781, el matemático francés Gaspard Monge presentó en París una memoria sobre cortes y rellenos para trasladar tierra excavada hacia trincheras distantes. Los trabajadores debían cargar cada palada con el mínimo esfuerzo total. Cruzar los caminos de las carretas desperdiciaba energía, mientras que dividir una carga entre fosas distintas rompía una asignación uno a uno. Durante dos siglos, las rejillas grandes estancaron las búsquedas combinatorias y los primeros programas lineales. En 1942, Leonid Kantorovich flexibilizó los mapas rígidos mediante acoplamientos conjuntos que minimizan el costo esperado, y en 1991 Yann Brenier vinculó los mapas cuadráticos con potenciales convexos. En 2000, Jean-David Benamou y Yann Brenier reformularon el transporte óptimo cuadrático como el flujo suave de un fluido sin presión de mínima energía cinética. Esa imagen convirtió un problema de movimiento de tierras en una geometría clara de densidades en movimiento.',
 'act1_body_es': 'El mapa uno a uno de Monge puede fallar cuando un átomo discreto se divide entre dos destinos; Leonid Kantorovich relajó el transporte en 1942 a un programa lineal sobre acoplamientos conjuntos (Peyré & Cuturi 2019, DOI 10.1561/2200000073). Yann Brenier (1991, DOI 10.1002/cpa.3160440402) dio una factorización polar que vincula el transporte cuadrático con gradientes convexos y la ecuación de Monge–Ampère. Robert J. McCann (1997, DOI 10.1006/aima.1997.1634) introdujo la interpolación de desplazamiento en medidas de probabilidad euclidianas, estableciendo convexidad de desplazamiento para energías de gases interactuantes. Jean-David Benamou y Yann Brenier (2000, DOI 10.1007/s002110050002) plantearon la transferencia cuadrática en mecánica de fluidos con un método lagrangiano aumentado.',
 'act1_stakes_es': 'Los solucionadores generales de programación lineal se vuelven costosos cuando los histogramas discretos superan unos cientos de celdas. Marco Cuturi (2013, arXiv:1306.0895) añadió una penalización entrópica resuelta con escalado de Sinkhorn–Knopp a cambio de un sesgo entrópico. Lipman et al. (2023, arXiv:2210.02747) combinaron trayectorias de desplazamiento con Flow Matching sin simulación en ImageNet. Schiebinger et al. (2019, DOI 10.1016/j.cell.2019.01.006) aplicaron transporte óptimo a 315,000 perfiles unicelulares durante 18 días; su desempeño en otros tejidos no ha sido probado ni verificado aquí.',
 'pullquote_es': '"Benamou y Brenier reformularon la transferencia de masa cuadrática de Wasserstein-2 como un flujo de fluido sin presión cuyas partículas se mueven a lo largo de características rectas guiadas por un potencial de Hamilton–Jacobi."',
 'act2_analogy_es': 'Rastrillar hojas secas de un jardín hacia una composta cerca de la barda muestra la diferencia entre movimiento disperso y transporte coordinado. Un soplador dispersa las hojas en nubes anchas. Cuando una fila de rastrillos avanza junta, cada hoja viaja por un carril recto hacia el contenedor con mínimo esfuerzo perdido. Dónde termina la analogía: las hojas son sólidos rígidos discretos empujados a mano, mientras que el transporte de Benamou–Brenier evoluciona una densidad continua sin presión y la regularización de Sinkhorn reparte masa entre destinos vecinos.',
 'act2_plain_primer_es': 'Dos deslizadores controlan el modelo abajo. McCann Geodesic Transport Time recorre el tiempo de transporte de 0.00 a 1.00 entre las dos curvas de referencia, actualizando la distancia cuadrada recorrida, la media, la dispersión y el paquete de onda. Sinkhorn Entropic Regularization recorre el suavizado de 0.01 a 0.50 en la malla de cuatro nodos sobre el intervalo unitario, recalculando los pasos en dominio logarítmico (145 a 13 pasos) y el sesgo entrópico.',
 'act2_intuition_es': 'Felix Otto (2001, DOI 10.1081/PDE-100002243) introdujo un cálculo riemanniano formal sobre densidades con tangentes v = ∇ψ. Para matrices definidas positivas Σ_0 y Σ_1, Bhatia, Jain y Lim (2019, DOI 10.1016/j.exmath.2018.01.002) estudian d_BW(Σ_0, Σ_1) = [Tr Σ_0 + Tr Σ_1 − 2 Tr(Σ_0^(1/2) Σ_1 Σ_0^(1/2))^(1/2)]^(1/2), dando W_2² = ||m_0 − m_1||² + d_BW(Σ_0, Σ_1)² en gaussianas. En 1D, la trayectoria de McCann (1997, DOI 10.1006/aima.1997.1634) conserva ρ_t gaussiana con m_t = (1 − t)m_0 + t m_1 y σ_t = (1 − t)σ_0 + t σ_1. Para N(−1.05, 0.83²) y N(1.05, 1.47²), W_2² = 2.10² + 0.64² = 4.8196 (≈ 4.82) con punto medio m_0.50 = 0.00 y σ_0.50 = 1.15, mientras que la mezcla lineal ½μ_0 + ½μ_1 eleva la dispersión a σ_mix = 1.59 (y solo forma dos picos con mayor separación).',
 'act2_deepening_es': 'En Benamou y Brenier (2000, DOI 10.1007/s002110050002), W_2²(μ_0, μ_1) = inf ∫_0^1 ∫ ρ|v|² dx dt bajo ∂_t ρ + ∇·(ρv) = 0. Dual a ½|x − y|², la optimalidad da v = ∇ψ y ∂_t ψ + ½|∇ψ|² = 0; en 1D, el potencial centrado ψ(t, x) = ½((σ_1 − σ_0)/σ_t)(x − m_t)² + (m_1 − m_0)(x − m_t) + ½(m_1 − m_0)² t satisface ambas ecuaciones. Los rayos ẋ = ∇ψ producen T(x) = x + ∇ψ_0(x) = ∇Φ(x) cuando μ_0 se anula en conjuntos nulos de Lebesgue (Brenier 1991, DOI 10.1002/cpa.3160440402), con det(D²Φ) = f / (g ∘ ∇Φ) en densidades suaves. En nuestra malla x_i = i/3 (μ_0 = [0.15, 0.35, 0.35, 0.15], μ_1 = [0.10, 0.25, 0.40, 0.25], costo LP 1/30 ≈ 0.0333), Sinkhorn logarítmico (arXiv:1306.0895) con tolerancia 10⁻¹² toma 96 pasos en ε = 0.05 (costo 0.0362, sesgo +0.0029).',
 'act4_human_ai_es': 'Lipman et al. (2023, arXiv:2210.02747) conectan la interpolación de desplazamiento con Flow Matching sin simulación. En ingeniería civil, el problema de corte y relleno de Monge de 1781 motivó el transporte computacional (Peyré & Cuturi 2019, DOI 10.1561/2200000073), aunque la nivelación real incluye factores de expansión y pendiente no modelados aquí.',
 'act4_deepening_es': 'Schiebinger et al. (2019, DOI 10.1016/j.cell.2019.01.006) usaron Waddington-OT para acoplar instantáneas de reprogramación durante 18 días. La estimación de Wasserstein sin regularizar enfrenta costos muestrales altos en muchas dimensiones, y extender el transporte dinámico a grupos curvos como SE(3) sigue abierto.',
 'disc_body_es': 'Vincula la factorización polar de Brenier (DOI 10.1002/cpa.3160440402) y la interpolación de McCann (DOI 10.1006/aima.1997.1634) con la formulación fluida de Benamou & Brenier (DOI 10.1007/s002110050002), el cálculo de Otto (DOI 10.1081/PDE-100002243) y el escalado de Sinkhorn (arXiv:1306.0895; DOI 10.1561/2200000073). Los valores provienen del modelo.',
 'steps_es': [
     'Etapa 1 (Acoplamientos de Kantorovich): Relaja los mapas de Monge T_# μ_0 = μ_1 en un programa lineal sobre acoplamientos π ∈ Π(μ_0, μ_1) cuando la masa discreta se divide (DOI 10.1561/2200000073).',
     'Etapa 2 (Factorización Polar de Brenier, DOI 10.1002/cpa.3160440402): Cuando μ_0, μ_1 ∈ P_2(ℝ^d) y μ_0 desaparece en conjuntos nulos de Lebesgue, T(x) = ∇Φ(x) = x + ∇ψ_0(x) para Φ convexo.',
     'Etapa 3 (Geodésica de Benamou–Brenier, DOI 10.1007/s002110050002): Minimizar ½∬ ρ|v|² dx dt = ½W_2² bajo ∂_t ρ + ∇·(ρv) = 0 resulta en v = ∇ψ y ∂_t ψ + ½|∇ψ|² = 0 (DOI 10.1006/aima.1997.1634).',
     'Etapa 4 (Escalado Log-Sinkhorn, arXiv:1306.0895): La penalización ε KL(π || μ_0⊗μ_1) en la malla de 4 nodos en [0, 1] (costo LP 1/30) converge en 96 pasos en ε = 0.05 con sesgo +0.0029.',
 ],
 'rules_es': [
     'Relaciona W_2^2(mu_0, mu_1) = inf int_0^1 int rho |v|^2 dx dt bajo d_t rho + nabla.(rho v) = 0 con la acción cinética (1/2) W_2^2 = inf int_0^1 int (1/2) rho |v|^2 dx dt, dando v = nabla psi y d_t psi + (1/2)|nabla psi|^2 = 0 (DOI 10.1007/s002110050002).',
     'Revisa que mu_0 se anule en conjuntos nulos de Lebesgue antes de afirmar T = nabla Phi (DOI 10.1002/cpa.3160440402), e interpola media m_t = (1-t)m_0 + t m_1 y dispersión en trayectorias 1D de McCann (DOI 10.1006/aima.1997.1634; DOI 10.1016/j.exmath.2018.01.002).',
     'Bajo los supuestos establecidos, estabiliza Sinkhorn en dominio logarítmico para epsilon > 0 pequeño, verifica el error marginal L1 frente a 1e-12 con su sesgo O(epsilon), y distingue conteos simulados de 4 nodos de datos reales (arXiv:1306.0895).',
 ],
 'walkthrough_es': [
     'Experimento 1 (Deslizador de Tiempo de Transporte): Recorre t_geo entre 0.00–1.00 para llevar (m_t, σ_t) de (−1.05, 0.83) por (0.00, 1.15) hasta (1.05, 1.47) con W_2²(0→t) = t²·4.82.',
     'Experimento 2 (Deslizador de Regularización Entrópica): Varía eps_reg de 0.01 a 0.50 para ver cómo log-Sinkhorn de 4 nodos baja de 145 a 13 pasos mientras el sesgo sube de <10⁻⁴ (para ε ≤ 0.02) a +0.1021.',
     'Experimento 3 (Selector de Cuatro Etapas): Avanza por las Etapas 1–4 para revisar acoplamientos de Kantorovich, mapas de Brenier, geodésicas de Benamou–Brenier y escalado de Sinkhorn.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'El rastrillo de hojas sincronizado',
     'analogy_sub': 'Carriles coordinados transportan la masa con limpieza; las hojas discretas se detienen antes del desenfoque fluido',
     'force_a_title': 'Tiempo de Geodésica de McCann t_geo',
     'force_a_sub': 'Indexa la trayectoria de desplazamiento ρ_t a lo largo de características rectas de Hamilton–Jacobi',
     'force_b_title': 'Desenfoque Entrópico de Sinkhorn eps_reg',
     'force_b_sub': 'Suaviza los acoplamientos π_ij = u_i K_ij v_j para el escalado de matrices con un sesgo de O(ε)',
     'threshold_title': 'Geodésica de Desplazamiento frente a Mezcla Lineal',
     'threshold_pass': 'La trayectoria gaussiana 1D mantiene una dispersión gaussiana simétrica σ_0.5 = 1.15',
     'threshold_fail': 'La mezcla lineal ½μ_0 + ½μ_1 eleva la dispersión a σ_mix = 1.59 (dos picos con mayor separación)',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA M.09-A · CÁLCULO DE OTTO (2001) Y SALVAGUARDA DE MONGE–AMPÈRE',
     'body': 'Felix Otto (2001, DOI 10.1081/PDE-100002243) introdujo un cálculo riemanniano formal sobre densidades de probabilidad para flujos de gradiente en medios porosos. Para densidades positivas suaves f y g con g ∘ ∇Φ > 0, det(D²Φ) = f / (g ∘ ∇Φ) se cumple clásicamente, y de lo contrario, en un sentido débil de Aleksandrov.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA M.09-B · INFERENCIA DE TRAYECTORIA DE INSTANTÁNEAS (WADDINGTON-OT)',
     'body': 'Debido a que la secuenciación de ARN de célula única destruye las células en cada punto temporal, Schiebinger et al. (2019, DOI 10.1016/j.cell.2019.01.006; erratum DOI 10.1016/j.cell.2019.02.026) utilizaron el transporte óptimo a través de 315,000 perfiles durante 18 días para estimar los acoplamientos ancestro-descendiente.',
 },
}
