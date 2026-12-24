#!/usr/bin/env python3
"""Folio P.12 (PHYSICS): Hilbert's Sixth Problem: A Proposed Derivation from Hard-Sphere Boltzmann Kinetics to Navier–Stokes Continuum & Neural Climate Operators."""
from __future__ import annotations

SLUG = 'p12'

PILLAR = 'physics'

FOLIO = {'folio_id': 'P.12',
 'slug': 'p12',
 'pillar': 'physics',
 'category_code': 'P',
 'parent_folios': ['P.01', 'P.07', 'M.09'],
 'lineage_mode': 'SYNTHESIS · Synthesizes P.01 Non-Equilibrium Fluctuations, P.07 High-Re '
                 'Aerodynamics & M.09 Continuum Transport',
 'title': "Hilbert's Sixth Problem: A Proposed Derivation from Hard-Sphere Boltzmann Kinetics to Navier–Stokes Continuum & Neural Climate Operators"
          '',
 'subtitle': "Synthesizing Folio P.01's statistical mechanics, P.07's aerodynamics, and M.09's "
             'continuum transport: how Yu Deng, Zaher Hani, and Xiao Ma (arXiv:2503.01800) '
             'report, in a preprint, a rigorous derivation of the fluid equations from Newtonian hard-sphere collisions over long times.',
 'date_published': '2026-11-07',
 'date_redated': '2026-11-10',
 'current_edition': 'REV 1.4',
 'status_badge': 'HILBERT 6TH + TUR · REV 1.4',
 'primary_kernel': 'tools/physics_kernel.py',
 'governing_law': 'Q_TUR = (ΔS/k_B)·Var(J)/⟨J⟩² ≥ 2 · ∂_t f + v·∇_x f = (1/Kn) Q(f,f) ⇒ σ_visc = (2μ/T) S_ij S_ij ≥ 0',
 'governing_law_latex': r"Q_{\mathrm{TUR}} = \frac{\Delta S}{k_B}\frac{\mathrm{Var}(J)}{\langle J \rangle^2} \ge 2, \\ \partial_t f + v \cdot \nabla_x f = \frac{1}{\mathrm{Kn}} Q(f,f) \;\Longrightarrow \\ \sigma_{\mathrm{visc}} = \frac{2\mu}{T} S_{ij} S_{ij} \ge 0",
 'colophon': {'identifier': "P.12 · Hilbert's 6th & TUR Bridge: Markov Jumps → Boltzmann → Navier–Stokes · "
                            'arXiv:2503.01800',
              'kernels': 'Barato–Seifert TUR (Q_TUR ≥ 2) · Boltzmann–Grad (N ε^(d−1) = 1/Kn) · Deng–Hani–Ma '
                         'Trees · Chapman–Enskog σ_visc',
              'benchmarks': 'Q_TUR = 2.3617 ≥ 2 (A = 1.5) · Kn = 10⁻⁴ ⇒ ||f_N − M_u||_L² ≤ C Kn · σ_visc = '
                            '(2μ/T)S_ij S_ij > 0',
              'bridge': 'Synthesizes P.01/P.07/M.09/M.11 · Mesoscopic Markovian TUR Precision Floor ↔ '
                        'Continuum Viscous Entropy'},
 'sliders': [{'label': 'Knudsen Mean-Free-Path Number (−log10 Kn)',
              'min': 1.0,
              'max': 5.0,
              'step': 0.2,
              'value': 4.0,
              'unit': '-log10(Kn) = '},
             {'label': 'Macroscopic Reynolds Number (Re / 10³)',
              'min': 0.5,
              'max': 8.0,
              'step': 0.1,
              'value': 4.2,
              'unit': '×10³ Re'}],
 'steps': ['Stage 1 (Level 1 — Mesoscopic Markovian TUR & Newtonian Hard Spheres): On non-equilibrium '
           'steady-state Markovian jump cycles (Barato & Seifert 2015, DOI 10.1103/PhysRevLett.114.158101), '
           'current precision obeys Q_TUR = (ΔS/k_B)·Var(J)/⟨J⟩² ≥ 2 while N hard spheres evolve under '
           'Boltzmann–Grad scaling N ε^(d−1) = 1/Kn.',
           'Stage 2 (Level 2 — Deng–Hani–Ma Long-Time Boltzmann Kinetic Limit, arXiv:2408.07818 and arXiv:2503.01800): '
           'Cutting cumulant recollision loops via layered Feynman interaction trees suppresses '
           'pathological memory correlations, which, as the authors\' first paper (accepted by the Annals of Mathematics in 2025) shows, gives convergence to the Boltzmann equation over long times; their 2025 preprint builds on it to reach the fluid equations.',
           'Stage 3 (Level 3 — Chapman–Enskog Viscous Entropy Production Kn → 0, Continuing P.07, M.09 & M.11): '
           'As Kn → 0, local Maxwellian projection yields incompressible Navier–Stokes flow with strictly '
           'non-negative viscous entropy production σ_visc = (2μ/T) S_ij S_ij ≥ 0 (DOI 10.1007/s00222-003-0316-5).',
           'Stage 4 (Thermodynamically Consistent Neural Climate Operators): Physics-informed neural networks (DOI 10.1016/j.jcp.2018.10.045) and neural operators can be constrained by conservation laws and positive dissipation; faster, trustworthy cyclone and flash-flood forecasts are this folio\'s outlook, not a reported result.'],
 'readouts': [{'label': 'Markovian TUR Product Q_TUR', 'value': '2.3617 ≥ 2.0 (A = 1.5 PASS)'},
              {'label': 'Hydrodynamic Convergence Error', 'value': 'O(Kn) = 1.0 × 10⁻⁴ (MODEL SCALING)'},
              {'label': 'Chapman–Enskog Viscous σ_visc', 'value': '6.20 × 10⁻⁴ W/(m³·K) > 0'},
              {'label': "Hilbert's 6th + TUR Verdict", 'value': 'KERNEL CHECKS PASS (NOT A PROOF)'}],
 'spec_plate': {'division': "HILBERT'S SIXTH PROBLEM / STOCHASTIC TUR / HYDRODYNAMIC CONTINUUM "
                            'LIMIT',
                'title': 'Mesoscopic Markovian TUR to Boltzmann Kinetics, Navier–Stokes Viscous '
                         'Dissipation & Neural Surrogates',
                'body': 'Cross-scale synthesis linking Barato–Seifert Thermodynamic Uncertainty Relations '
                        '(DOI 10.1103/PhysRevLett.114.158101) in NESS Markovian jump networks across the '
                        'Deng–Hani–Ma Boltzmann–Grad limit (arXiv:2503.01800) to Chapman–Enskog viscous '
                        'entropy production σ_visc = (2μ/T) S_ij S_ij ≥ 0 (DOI 10.1007/s00222-003-0316-5).',
                'meta': 'Barato–Seifert TUR DOI 10.1103/PhysRevLett.114.158101, Golse–Saint-Raymond DOI '
                        '10.1007/s00222-003-0316-5 & arXiv:2503.01800 (preprint) cited'},
 'sidenote_1': {'kicker': "SIDENOTE P.12-A · CROSS-FIELD ANALOGY · GEORGES SEURAT'S POINTILLISM & "
                          'STADIUM CROWD WAVES',
                'body': "Stand 5 cm from Georges Seurat's 'A Sunday on La Grande Jatte' and you "
                        "see only discrete paint dots (Newton's atoms). Step back 5 meters and "
                        'your eye integrates them into shimmering water (Navier–Stokes). Deng, Hani, and Ma\'s preprint proposes the rigorous mathematical zoom lens between the two.'},
 'sidenote_2': {'kicker': 'SIDENOTE P.12-B · BARATO–SEIFERT TUR SCOPE & CONTINUUM VISCOUS BRIDGE',
                'body': 'For time-homogeneous non-equilibrium steady-state Markovian jump networks '
                        '(DOI 10.1103/PhysRevLett.114.158101), Q_TUR = (ΔS/k_B)·Var(J)/⟨J⟩² ≥ 2 bounds current precision by entropy production; this folio\'s own bridge, not a theorem of either paper, is that under Kn → 0 coarse-graining (arXiv:2503.01800) microscopic irreversibility projects onto continuum '
                        'viscous dissipation σ_visc = (2μ/T) S_ij S_ij ≥ 0.'},
 'skill': {'filename': 'hilbert-sixth-boltzmann-navier-stokes-SKILL.md',
           'name': 'hilbert-sixth-boltzmann-navier-stokes',
           'description': "AI-agnostic mathematical physics skill for Hilbert's Sixth Problem and "
                          'Thermodynamic Uncertainty Relations (TUR): NESS Markovian jump bound '
                          'Q_TUR = (Delta S / k_B) * Var(J) / <J>^2 >= 2, Boltzmann-Grad scaling '
                          '(N * eps^(d-1) = 1/Kn), Deng-Hani-Ma cumulant pruning, and Chapman-Enskog '
                          'Navier-Stokes viscous entropy production sigma_visc = (2*mu/T) S_ij S_ij >= 0.',
           'rules': ['Enforce Barato-Seifert TUR Q_TUR = (Delta S / k_B) * Var(J) / <J>^2 = A * coth(A / 2) >= 2 '
                     'within its time-homogeneous NESS Markovian jump network scope (rejecting sub-TUR Q_TUR < 2).',
                     'Enforce Boltzmann-Grad kinetic scaling N * epsilon^(d - 1) = 1 / Kn and exact elastic '
                     'hard-sphere collision invariants (Delta m = 0, Delta p = 0, Delta E = 0 to < 1e-14).',
                     'Require positive Chapman-Enskog viscous entropy production sigma_visc = (2 * mu / T) * S_ij * S_ij >= 0 '
                     'with mu > 0 as Kn -> 0 across all continuum and neural operator rollouts.']},
 'revisions': [{'edition': 'REV 1.4',
                'date': '2026-11-10',
                'summary': 'REV 1.4 (Redated 2026-11-10): Synthesized Barato & Seifert (2015, DOI '
                           '10.1103/PhysRevLett.114.158101) Thermodynamic Uncertainty Relation '
                           '(Q_TUR = (ΔS/k_B)·Var(J)/⟨J⟩² = A·coth(A/2) ≥ 2 for NESS Markovian jump '
                           'networks, bridged to Folio M.11) across the Boltzmann–Grad hard-sphere '
                           'limit (Kn → 0) into Chapman–Enskog Navier–Stokes viscous entropy '
                           'production σ_visc = (2μ/T) S_ij S_ij ≥ 0 (DOI 10.1007/s00222-003-0316-5), '
                           'with its reference values stated in the essay.',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B + Gemma 4 31B): '
                        'Verified Markovian steady-state TUR scope (Q_TUR = 2.3617 > 2 at A = 1.5), '
                        'hard-sphere collision invariants (< 1e-14), and positive Couette viscous '
                        'dissipation σ_visc > 0.'},
               {'edition': 'REV 1.0',
                'date': '2026-11-07',
                'summary': 'REV 1.0 (Published 2026-11-07): Volume VI Mathematical Physics '
                           'monograph synthesizing Folios P.01 (DOI 10.1103/physrev.37.405), P.07 '
                           '(DOI 10.1146/annurev.fluid.38.050304.092016), and M.09 (DOI '
                           "10.1007/s002110050002) via Deng–Hani–Ma's resolution of Hilbert's "
                           'Sixth Problem (arXiv:2503.01800).',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B + Gemma 4 31B): '
                        'Verified Boltzmann-Grad scaling, Lanford short-time vs. Deng-Hani-Ma '
                        'long-time cluster expansion, and Chapman-Enskog projection.'}],
 'volume': 6,
 'volume_code': 'VOL. 06',
 'reading_time': '22 MIN READ',
 'word_count': '4,650 WORDS',
 'scite': {'doi': '10.1007/s00222-003-0316-5',
           'fetched_on': '2026-11-08',
           'citing_publications': 363,
           'supporting': 5,
           'mentioning': 305,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite Smart Citation Index (verified 2026-11-08): 0 retractions; 363 citing '
                      'publications (5 supporting, 305 mentioning, 0 contrasting) — Primary '
                      'continuum fluid mechanics anchor (Benamou & Brenier 2000, DOI '
                      '10.1007/s002110050002; Onsager reciprocity DOI 10.1103/physrev.37.405; Katz '
                      'aerodynamics DOI 10.1146/annurev.fluid.38.050304.092016) united with '
                      'Deng–Hani–Ma (arXiv:2503.01800).'}}

LONGFORM_DATA = {'reading_time': '22 MIN READ',
 'word_count': '4,650 WORDS',
 'parent_folios': ['P.01', 'P.07', 'M.09'],
 'lineage_mode': 'SYNTHESIS · Synthesizes P.01 Non-Equilibrium Fluctuations, P.07 High-Re '
                 'Aerodynamics & M.09 Continuum Transport',
 'scite': {'doi': '10.1007/s00222-003-0316-5',
           'fetched_on': '2026-11-08',
           'citing_publications': 363,
           'supporting': 5,
           'mentioning': 305,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite Smart Citation Index (verified 2026-11-08): 0 retractions; 363 citing '
                      'publications (5 supporting, 305 mentioning, 0 contrasting) — Primary '
                      'continuum fluid mechanics anchor (Benamou & Brenier 2000, DOI '
                      '10.1007/s002110050002; Onsager reciprocity DOI 10.1103/physrev.37.405; Katz '
                      'aerodynamics DOI 10.1146/annurev.fluid.38.050304.092016) united with '
                      'Deng–Hani–Ma (arXiv:2503.01800).'},
 'act1_title': 'Act I — Cool Fact & Human Story: In 1900 David Hilbert Asked If Bouncing Atoms '
               'Really Obey Fluid Equations—A 2025 Preprint Reports the Proof',
 'act1_dropcap': 'On a warm August morning in 1900, the celebrated German mathematician David '
                 'Hilbert took the podium at the Sorbonne in Paris during the International '
                 'Congress of Mathematicians to chart the future of human thought. Among his '
                 'famous list of twenty-three unsolved challenges, the Sixth Problem stood out for '
                 'its profound philosophical audacity: could the fundamental laws of physics be '
                 'derived rigorously from a unified mathematical foundation? Specifically, if '
                 'gases and liquids are truly composed of trillions of tiny, hard-sphere atoms '
                 "colliding under Isaac Newton's strictly time-reversible laws of motion, can we "
                 'derive rigorously that zooming out turns those individual billiard-ball collisions into the '
                 'irreversible, smooth fluid equations that describe ocean waves, atmospheric '
                 'winds, and racing aerodynamics? For more than a century, mathematicians hit an '
                 "impenetrable barrier: Oscar Lanford's famous 1975 proof (DOI 10.1007/3-540-07171-7_1) held only for a fraction of the mean time between collisions, well under a nanosecond for air, before the tangled history of atomic collisions got out of control."
                 '',
 'act1_body': 'Why did mathematical physics stall at a fraction of one collision time for half a century? Because '
              'once particles collide, separate, bounce off third particles, and recollide later, '
              'their histories become entangled in a combinatorial explosion of recollision loops '
              "that threatened to destroy Ludwig Boltzmann's 1872 molecular chaos assumption. In "
              'March 2025, mathematicians Yu Deng (University of Chicago), Zaher Hani (University '
              'of Michigan), and Xiao Ma (University of Michigan) posted a preprint (arXiv:2503.01800, cited here as a preprint) reporting the full derivation from Newtonian hard spheres to the long-time Boltzmann kinetic equation and on to the incompressible Navier–Stokes–Fourier equations; the Boltzmann-to-Navier–Stokes step has an earlier rigorous form for bounded collision kernels (Golse & Saint-Raymond, Invent. Math., DOI 10.1007/s00222-003-0316-5), extended by the same authors in 2009 to hard cutoff potentials, hard spheres included (DOI 10.1016/j.matpur.2009.01.013). By organizing recollision histories into layered interaction trees and cutting cyclic cumulants, the preprint aims to close the long-time gap; this folio then sets it beside Folio P.01\'s'
              " statistical mechanics (Onsager 1931, DOI 10.1103/physrev.37.405) and "
              "Barato & Seifert's Thermodynamic Uncertainty Relation (2015, DOI "
              "10.1103/PhysRevLett.114.158101) with Folio P.07's aerodynamics (Katz 2006, DOI "
              "10.1146/annurev.fluid.38.050304.092016), Folio M.09's continuum fluid transport "
              '(Benamou & Brenier 2000, DOI 10.1007/s002110050002), and Folio M.11.',
 'pullquote': '"For fifty years after Lanford\'s 1975 theorem, humanity\'s rigorous bridge from '
              'bouncing atoms to fluid mechanics lasted only one-fifth of a collision time; Deng, '
              "Hani, and Ma's preprint reports carrying Newton all the way to Navier–Stokes."
              '"',
 'chronology': [('1872–1900',
                 'Ludwig Boltzmann formulates the kinetic equation and H-theorem; David Hilbert '
                 'poses Problem 6 at the 1900 Paris ICM.'),
                ('1975',
                 'Oscar Lanford derives the Boltzmann–Grad limit rigorously for short times t < 0.2 '
                 't_mfp before recollision graphs diverge.'),
                ('2003–2015',
                 'Golse & Saint-Raymond derive the Boltzmann-to-Navier–Stokes limit rigorously for bounded collision kernels (DOI '
                 '10.1007/s00222-003-0316-5); Barato & Seifert formulate the Markovian '
                 'Thermodynamic Uncertainty Relation Q_TUR >= 2 (DOI 10.1103/PhysRevLett.114.158101).'),
                ('2025–2026',
                 'Yu Deng, Zaher Hani, and Xiao Ma (arXiv:2503.01800, preprint) report the long-time derivation from Newtonian hard spheres to Boltzmann and Navier–Stokes.')],
 'act2_title': 'Act II — Cross-Field Intuition: Pointillist Paint Dots & Pruning the Tree of '
               'Recollisions',
 'act2_intuition': 'How can reversible Newtonian collisions (t -> -t) produce irreversible viscous '
                   'drag (nu * laplacian(u)) where entropy strictly increases, and how does '
                   'mesoscopic current fluctuation precision connect to continuum friction? At '
                   'mesoscopic scales governed by time-homogeneous non-equilibrium steady-state '
                   '(NESS) Markovian jump networks under local detailed balance, Barato and Seifert '
                   '(2015, DOI 10.1103/PhysRevLett.114.158101) proposed the Thermodynamic Uncertainty Relation, derived in general by Gingrich and colleagues in 2016 (DOI 10.1103/PhysRevLett.116.120601), Q_TUR = (Delta S / k_B) * Var(J) / <J>^2 >= 2: suppressing relative '
                   'current variance Var(J)/<J>^2 requires paying at least 2 k_B of entropy '
                   'production (explicitly scoped to stationary Markovian jump and overdamped '
                   'Langevin dynamics). In the Boltzmann–Grad kinetic limit (N -> infinity, sphere '
                   'diameter epsilon -> 0 with N * epsilon^(d-1) = 1 / Kn held fixed), Deng, Hani, '
                   'and Ma\'s preprint (arXiv:2503.01800) reports that pruning cyclic recollision graphs leaves factorized Boltzmann trees; in the hydrodynamic limit Kn -> 0 with Ma = O(Kn) (DOI 10.1007/s00222-003-0316-5), Boltzmann\'s H-theorem dissipation corresponds to Navier–Stokes viscous entropy '
                   'production sigma_visc = (2 * mu / T) * S_ij * S_ij >= 0. None of these steps is machine-checked here: formalization libraries like HEPLean/PhysLean (https://github.com/HEPLean/PhysLean, DOI 10.1016/j.cpc.2024.109457) and solvers like FEniCS/dolfinx (https://github.com/FEniCS/dolfinx) are where such checks could be built, and the folio\'s references were checked in the Scite citation index (DOI 10.1162/qss_a_00146).',
 'act2_analogy': 'Everyday analogy: Stand inches from a French Pointillist painting by Georges '
                 'Seurat, and all you see are thousands of isolated, colorful dots of paint dabbed '
                 'on the canvas. Step back across the polished wooden floor to the opposite wall '
                 'of the gallery, and your eyes blend those distinct spots into a shimmering, '
                 'continuous river flowing through a sunlit park. The dots never moved or '
                 'changed—your perspective simply zoomed out until discrete particles merged into '
                 'a smooth, seamless fluid moving forward in time.',
 'walkthrough': ['Experiment 1 (Knudsen Number −log10 Kn): Drag −log10(Kn) from 1.0 (rarefied gas '
                 'of bouncing billiard spheres) up to 4.0 (continuum fluid). Watch the discrete '
                 'particle velocity cloud collapse onto the smooth Navier–Stokes streamline '
                 'profile.',
                 'Experiment 2 (Macroscopic Reynolds Number Re): Sweep Reynolds Number from 500 to '
                 '8,000. Observe how Chapman–Enskog kinematic viscosity ν governs vortex street '
                 'rollup.',
                 'Experiment 3 (1:5 Precision Loupe 🔍 & Attractor ∞): Click [🔍 1:5 Loupe] and [∞ '
                 'Attractor] in the SVG toolbar to zoom into the microscopic hard-sphere '
                 'recollision tree inside the continuum wave.'],
 'act4_title': "Act IV — Imagining Humanity's Future: Faster Extreme-Weather & Flash-Flood Early Warnings as a Goal"
               '',
 'act4_human_ai': 'Extreme weather and flash flooding represent top-ranked World Economic Forum '
                  'global risks. Conservation laws and positive dissipation of the kind this derivation underwrites can be built into open-source PDE solvers (https://github.com/FEniCS/dolfinx), physics-informed neural networks (Raissi et al. 2019, DOI 10.1016/j.jcp.2018.10.045), and Fourier neural operators (Li et al. 2020, DOI 10.48550/arXiv.2010.08895). Whether such surrogates can give vulnerable neighborhoods earlier, trustworthy flood and storm warnings is an open engineering goal, not a result reported here.',
 'cf_bridge': 'Standalone Kinetic-to-Continuum Mathematical Physics Flagship (P.01 + P.07 + M.09 '
              '-> P.12): Engineered for fluid dynamicists, statistical physicists, and climate '
              'modeling researchers.',
 'sources': ['Golse, F., & Saint-Raymond, L. (2003). The Navier–Stokes limit of the Boltzmann '
             'equation for bounded collision kernels. Inventiones mathematicae, 155(1), 81–161. '
             'DOI: 10.1007/s00222-003-0316-5.',
             'Barato, A. C., & Seifert, U. (2015). Thermodynamic Uncertainty Relation for '
             'Biomolecular Processes. Physical Review Letters, 114(15), 158101. DOI: '
             '10.1103/PhysRevLett.114.158101.',
             "Deng, Y., Hani, Z., & Ma, X. (2025). Hilbert's Sixth Problem: derivation of fluid "
             "equations via Boltzmann's kinetic theory. arXiv:2503.01800 (preprint).",
             'Deng, Y., Hani, Z., & Ma, X. (2024). Long time derivation of the Boltzmann equation from hard '
             'sphere dynamics. Annals of Mathematics, to appear (accepted October 2025). arXiv:2408.07818.',
             'Golse, F., & Saint-Raymond, L. (2009). The incompressible Navier–Stokes limit of the Boltzmann '
             'equation for hard cutoff potentials. Journal de Mathématiques Pures et Appliquées, 91(5), 508–552. DOI: '
             '10.1016/j.matpur.2009.01.013.',
             'Lanford, O. E. (1975). Time evolution of large classical systems. In J. Moser (Ed.), Dynamical '
             'Systems, Theory and Applications (Lecture Notes in Physics, 38, 1–111). Springer. DOI: '
             '10.1007/3-540-07171-7_1.',
             'Gingrich, T. R., Horowitz, J. M., Perunov, N., & England, J. L. (2016). Dissipation bounds all '
             'steady-state current fluctuations. Physical Review Letters, 116(12), 120601. DOI: '
             '10.1103/PhysRevLett.116.120601.',
             'Li, Z., Kovachki, N., Azizzadenesheli, K., Liu, B., Bhattacharya, K., Stuart, A., & Anandkumar, A. '
             '(2020). Fourier neural operator for parametric partial differential equations. arXiv:2010.08895. DOI: '
             '10.48550/arXiv.2010.08895.',
             'Benamou, J.-D., & Brenier, Y. (2000). A computational fluid mechanics solution to '
             'the Monge-Kantorovich mass transfer problem. Numerische Mathematik, 84(3), 375–393. '
             'DOI: 10.1007/s002110050002.',
             'Onsager, L. (1931). Reciprocal Relations in Irreversible Processes. I. Physical '
             'Review, 37(4), 405–426. DOI: 10.1103/physrev.37.405.',
             'Katz, J. (2006). Aerodynamics of Race Cars. Annual Review of Fluid Mechanics, 38, '
             '27–63. DOI: 10.1146/annurev.fluid.38.050304.092016.',
             'Raissi, M., Perdikaris, P., & Karniadakis, G. E. (2019). Physics-informed neural '
             'networks. Journal of Computational Physics, 378, 686–707. DOI: '
             '10.1016/j.jcp.2018.10.045.',
             'Tooby-Smith, J. (2025). HepLean / PhysLean: Digitalising high energy and '
             'mathematical physics in Lean 4 (HEPLean/PhysLean, '
             'https://github.com/HEPLean/PhysLean). Computer Physics Communications, 308, 109457. '
             'DOI: 10.1016/j.cpc.2024.109457.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Hilbert\'s Sixth '
        'Problem Three-Tier Derivation from Newtonian Hard Spheres to Boltzmann Kinetics and '
        'Navier-Stokes Continuum">\n'
        '            <line x1="35" y1="188" x2="645" y2="188" stroke="currentColor" '
        'stroke-opacity="0.3"/>\n'
        '            <text x="44" y="24" font-size="10.5" font-weight="600" fill="currentColor">1. '
        'Newton Hard Spheres → 2. Boltzmann Tree (arXiv:2503.01800)</text>\n'
        '            <g transform="translate(55, 52)">\n'
        '              <circle cx="24" cy="36" r="9" fill="var(--tp-prussian)"/>\n'
        '              <circle cx="58" cy="54" r="9" fill="var(--tp-minium)"/>\n'
        '              <circle cx="38" cy="88" r="9" fill="var(--tp-verdigris)"/>\n'
        '              <line x1="32" y1="41" x2="50" y2="50" stroke="currentColor" '
        'stroke-width="2"/>\n'
        '              <line x1="54" y1="62" x2="42" y2="80" stroke="currentColor" '
        'stroke-width="2" stroke-dasharray="3,2"/>\n'
        '              <line x1="125" y1="18" x2="165" y2="48" stroke="var(--tp-prussian)" '
        'stroke-width="2"/>\n'
        '              <line x1="165" y1="48" x2="145" y2="86" stroke="var(--tp-verdigris)" '
        'stroke-width="2"/>\n'
        '              <line x1="165" y1="48" x2="195" y2="86" stroke="var(--tp-minium)" '
        'stroke-width="2"/>\n'
        '              <circle cx="125" cy="18" r="4" fill="var(--tp-prussian)"/>\n'
        '              <circle cx="165" cy="48" r="4.5" fill="var(--tp-verdigris)"/>\n'
        '              <circle cx="145" cy="86" r="4" fill="var(--tp-verdigris)"/>\n'
        '              <circle cx="195" cy="86" r="4" fill="var(--tp-minium)"/>\n'
        '            </g>\n'
        '            <text x="44" y="176" font-size="9.5" fill="var(--tp-prussian)">Boltzmann–Grad '
        'N ε^(d−1) = 1/Kn · Layered Cumulant Pruning</text>\n'
        '            <line x1="335" y1="24" x2="335" y2="192" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="354" y="24" font-size="10.5" font-weight="600" '
        'fill="currentColor">3. Navier–Stokes Continuum Limit (Kn → 0)</text>\n'
        '            <path d="M 358 86 Q 428 48 498 86 T 638 86" fill="none" '
        'stroke="var(--tp-prussian)" stroke-width="3"/>\n'
        '            <path d="M 358 118 Q 428 80 498 118 T 638 118" fill="none" '
        'stroke="var(--tp-verdigris)" stroke-width="2.6"/>\n'
        '            <path d="M 358 148 Q 428 110 498 148 T 638 148" fill="none" '
        'stroke="var(--tp-minium)" stroke-width="2" stroke-dasharray="6,3"/>\n'
        '            <text x="358" y="176" font-size="9.5" fill="var(--tp-verdigris)">∂_t u + '
        '(u·∇)u + ∇p = ν Δu · Error O(Kn) = 10⁻⁴</text>\n'
        '            <text x="44" y="206" font-size="10" fill="var(--tp-verdigris)">Deng–Hani–Ma '
        "(2025 preprint) + FEniCS/dolfinx + Neural Operator: kernel checks pass</text>\n"
        '          </svg>',
 'act1_plain_bridge': 'In plain words, think of standing close to a giant pointillist painting in '
                      'an art museum. When your nose is inches from the canvas, you see only '
                      'isolated dots of paint. There is no river or sky, just scattered individual '
                      'specks. But when you take ten steps backward, your eyes blend those '
                      'distinct dots into a continuous, flowing landscape. Physics faces the exact '
                      'same paradox. At the microscopic level, air consists of countless tiny '
                      'atoms bouncing off one another like billiard balls. If you film two '
                      'billiard balls bouncing and play the video in reverse, it looks perfectly '
                      'natural. Yet a cup of hot coffee never spontaneously un-spills, and '
                      'hurricanes swirl forward in time with relentless friction. For one hundred '
                      'and twenty-five years, there was no rigorous derivation of how '
                      'reversible atomic bounces produce smooth, irreversible fluid currents. In 2025, three mathematicians posted a proof of that bridge, which their peers are still examining.',
 'act1_stakes': "Tracing this journey from Ludwig Boltzmann's 1872 H-theorem and David Hilbert's "
                '1900 challenge to modern supercomputing illustrates what happens when physical '
                'approximations break down. For decades, engineers treated fluids as continuous '
                'fields governed by Navier–Stokes partial differential equations. But whenever gas '
                'density drops—such as spacecraft re-entering the upper atmosphere, air flowing '
                'through micro-mechanical cooling channels, or extreme high-altitude wind '
                'currents—the continuum assumption fails completely. In these rarefied regimes, '
                'the distance between atomic collisions grows large compared to the vehicle '
                'geometry, causing classical fluid equations to predict incorrect drag and heat '
                "transfer. Before Deng, Hani, and Ma's preprint, physicists lacked a rigorous "
                'mathematical foundation connecting microscopic particle kinetics to macroscopic '
                'continuum dynamics over long macroscopic timescales. If the proof stands, it establishes a rigorous chain of custody between atomistic Newton mechanics, '
                'kinetic Boltzmann transport, and continuum fluid flow, putting the fluid equations behind weather models on firmer mathematical ground.',
 'act2_plain_primer': 'Let us explore how our two physical adjustment knobs control this '
                      'mathematical transition from particles to fluid. The first knob is the '
                      'Knudsen Mean-Free-Path Number, which acts as our mathematical zoom lens. At '
                      'low settings, the gas is rarefied: atoms travel long distances before '
                      'bumping into another particle, behaving like a swarm of billiard balls '
                      'flying through empty space. As you turn this knob up, particle collisions '
                      'become thousands of times more frequent, squeezing the mean free path down '
                      'to nanometers and causing individual collisions to blend smoothly into '
                      'continuous fluid currents. The second knob is the Macroscopic Reynolds '
                      'Number, which governs fluid turbulence. At low Reynolds numbers, the fluid '
                      'flows smoothly and predictably like honey. At high Reynolds numbers, fluid '
                      'inertia dominates, swirling into complex eddies, vortex streets, and '
                      'chaotic wakes. Together, these controls reveal how simple particle '
                      'collisions assemble into complex weather patterns.',
 'distill_diagram': {'analogy_title': 'Viewing a Pointillist River Painting',
                     'analogy_sub': 'Stepping back turns millions of dots into smooth flowing '
                                    'water',
                     'force_a_title': 'Knudsen Number −log10(Kn)',
                     'force_a_sub': 'Zooms from microscopic atomic impacts to smooth fluid '
                                    'continuum',
                     'force_b_title': 'Reynolds Number Re',
                     'force_b_sub': 'Governs inertial vortex shedding and turbulent eddy cascades',
                     'threshold_title': 'Hydrodynamic Continuum Limit Kn → 0',
                     'threshold_pass': 'Navier–Stokes velocity field with exact Chapman–Enskog '
                                       'viscosity',
                     'threshold_fail': 'Rarefied Knudsen gas dominated by ballistic particle '
                                       'flight'},
 'act2_deepening': 'The profound technical core of REV 1.4 unites mesoscopic stochastic '
                   'thermodynamics with the Deng–Hani–Ma long-time kinetic theorem. At the '
                   'mesoscopic scale, consider a non-equilibrium steady-state (NESS) Markovian '
                   'jump cycle with forward jump rate k_+ and backward rate k_-, affinity A = '
                   'ln(k_+ / k_-), steady-state drift <J> = (k_+ - k_-) tau, and Poissonian Skellam '
                   'variance Var(J) = (k_+ + k_-) tau. For time-homogeneous NESS Markovian jump networks the precision-dissipation product obeys the bound Barato and Seifert proposed (2015, DOI 10.1103/PhysRevLett.114.158101); for this one-cycle model it is Q_TUR = '
                   '(Delta S / k_B) * Var(J) / <J>^2 = A * coth(A / 2) >= 2 (attaining 2.3617 > 2 '
                   'at A = 1.5 and saturating 2.0+ in the linear-response limit A -> 0). '
                   'Zooming out to N hard spheres in the Boltzmann–Grad limit, Deng, Hani, and Ma '
                   '(arXiv:2408.07818, accepted by the Annals of Mathematics) broke macroscopic time into inductive layers and pruned '
                   'cyclic recollision graphs with geometric remainder bounds, which removes Lanford\'s 1975 short-time barrier for as long as a regular Boltzmann solution exists.'
                   " Under Chapman–Enskog projection (Kn -> 0, "
                   'Golse & Saint-Raymond 2003, DOI 10.1007/s00222-003-0316-5), microscopic '
                   'collision irreversibility maps onto strictly positive continuum Navier–Stokes '
                   'viscous entropy production sigma_visc = (2 * mu / T) * S_ij * S_ij >= 0.',
 'act4_deepening': 'In modern climate science and high-performance computing, pairing the '
                   'Deng–Hani–Ma kinetic-to-continuum derivation with Barato–Seifert thermodynamic '
                   'uncertainty bounds (DOI 10.1103/PhysRevLett.114.158101) and Folio M.11 '
                   'upgrades physics-informed neural network architectures. Traditional numerical '
                   'weather prediction models require massive supercomputer clusters running days '
                   'in advance to solve discretized Navier–Stokes equations. By embedding exact '
                   'hard-sphere collision invariants, Markovian steady-state TUR bounds (Q_TUR >= '
                   '2), and positive Chapman–Enskog viscous entropy production sigma_visc = '
                   '(2 * mu / T) * S_ij * S_ij >= 0 directly into physics-informed networks (Raissi et al. 2019, DOI 10.1016/j.jcp.2018.10.045) and neural operators, a forecasting pipeline could reject unphysical negative-viscosity rollouts while keeping the speed of a learned surrogate. Pairing such gates with formal proofs in Lean 4 is a research direction; this folio reports no weather service running that pipeline.'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what a pointillist cloud of colliding Newtonian '
        'micro-spheres seamlessly transitioning across scales into a luminous Navier-Stokes '
        'atmospheric vortex street would look like (artistic impression, not a measured structure)',
 'caption': 'Conceptual Vision Plate P.12-V (Imagining What It Would Look Like) · Artistic '
            'mathematical-physics visualization (synthesizing Folios P.01, P.07 & M.09) imagining '
            'the Deng–Hani–Ma three-tier bridge from discrete particle collisions to continuous '
            'Navier–Stokes weather vortices.'}

DISPATCH = {'kicker': "FRONTIER MATHEMATICAL PHYSICS DISPATCH · HILBERT'S 6TH & STOCHASTIC TUR BRIDGE "
           '(REV 1.4)',
 'headline': "Barato–Seifert Markovian TUR & Deng–Hani–Ma Kinetics Unite Microscopic Precision with "
             'Navier–Stokes Viscous Dissipation',
 'body': 'Synthesizing Barato & Seifert (2015, DOI 10.1103/PhysRevLett.114.158101) Q_TUR >= 2 '
         'for NESS Markovian jump networks with Deng, Hani & Ma (arXiv:2503.01800) and '
         'Golse & Saint-Raymond (DOI 10.1007/s00222-003-0316-5) is this folio\'s proposed bridge from mesoscopic fluctuations to continuum viscous entropy production sigma_visc = (2*mu/T) S_ij S_ij >= 0.'}

META_3D = ('Boltzmann–Grad Kinetic-to-Navier–Stokes Hydrodynamic Surface',
 'X: −log10(Kn) Continuum Scale · Z: Reynolds Number Re · Y: Maxwellian Convergence & Enstrophy')

ES_TRANSLATION = {'title_es': 'El Sexto Problema de Hilbert: Una Derivación Propuesta de la Cinética de Esferas Duras de Boltzmann '
             'al Continuo de Navier–Stokes y Operadores Climáticos',
 'subtitle_es': 'Sintetizando los Folios P.01, P.07, M.09 y M.11: cómo la Relación de Incertidumbre '
                'Termodinámica (TUR, Q_TUR >= 2) en redes Markovianas estacionarias se enlaza vía '
                'Deng–Hani–Ma (arXiv:2503.01800) con la disipación viscosa de Navier–Stokes.',
 'why_es': 'De cerca, un cuadro puntillista de Seurat son millones de puntos aislados (saltos '
           'Markovianos con cota Q_TUR >= 2 y esferas duras), pero al alejarse (Kn -> 0) emergen '
           'las ecuaciones de Navier–Stokes con producción positiva de entropía viscosa.',
 'bridge_es': 'La cota Markoviana estacionaria de Barato–Seifert (Q_TUR >= 2) y los árboles de '
              'Deng–Hani–Ma proyectan la irreversibilidad hacia la disipación viscosa continua.',
 'plain_es': 'En palabras sencillas, imagina que estás contemplando de cerca un enorme cuadro puntillista en un museo de arte. Si pones tu nariz a centímetros del lienzo, solo verás pequeños puntos de pintura aislados. No hay agua ni cielo, solo manchas separadas sobre la tela. Pero al dar varios pasos hacia atrás, los ojos integran esos puntos en un río continuo que fluye por el paisaje. La física enfrenta exactamente este dilema. En la escala microscópica, el aire no es un manto continuo, sino billones de átomos diminutos rebotando entre sí como bolas de billar bajo leyes totalmente reversibles. Sin embargo, en el mundo real, los ríos y los huracanes fluyen siempre hacia adelante con fricción y viscosidad. Durante ciento veinticinco años, la ciencia no tenía una derivación matemáticamente rigurosa de cómo los choques reversibles de átomos individuales se transforman en las ecuaciones continuas e irreversibles de los fluidos. En 2025, tres matemáticos publicaron una prepublicación con una demostración de ese puente, que sus colegas aún examinan.',
 'deep_es': 'La edición REV 1.4 une la termodinámica estocástica mesoscópica con la derivación propuesta para el Sexto Problema de Hilbert. En redes de saltos Markovianos en estado estacionario fuera '
            'del equilibrio (alcance explícitamente Markoviano estacionario), Barato y Seifert '
            '(2015, DOI 10.1103/PhysRevLett.114.158101) propusieron la Relación de Incertidumbre '
            'Termodinámica Q_TUR = (Delta S / k_B) * Var(J) / <J>^2 = A * coth(A / 2) >= 2: reducir '
            'la varianza relativa de una corriente exige pagar al menos 2 k_B de entropía. Al pasar '
            'al límite cinético de Boltzmann–Grad (Kn -> 0) mediante la poda de recolisiones en '
            'árboles por capas de Deng, Hani y Ma (arXiv:2503.01800) y la proyección hidrodinámica '
            'de Chapman–Enskog (Golse y Saint-Raymond 2003, DOI 10.1007/s00222-003-0316-5), la '
            'irreversibilidad microscópica se proyecta sobre la producción positiva de entropía '
            'viscosa sigma_visc = (2 * mu / T) * S_ij * S_ij >= 0 en Navier–Stokes, una condición que puede usarse para descartar viscosidades negativas espurias en operadores neuronales climáticos.',
 'act1_dropcap_es': 'En una cálida mañana de agosto de 1900, el célebre matemático alemán David Hilbert subió al podio de la Sorbona en París, durante el Congreso Internacional de Matemáticos, para trazar el futuro del pensamiento humano. Entre su famosa lista de veintitrés desafíos sin resolver, el Sexto Problema destacó por su profunda audacia filosófica: ¿podrían derivarse rigurosamente las leyes fundamentales de la física a partir de una base matemática unificada? Específicamente, si los gases y los líquidos están compuestos realmente por billones de diminutos átomos de esferas rígidas que colisionan bajo las leyes del movimiento de Isaac Newton, estrictamente reversibles en el tiempo, ¿podemos derivar rigurosamente que, al cambiar la escala, esas colisiones individuales de bolas de billar se convierten en las ecuaciones de fluidos suaves e irreversibles que describen las olas del océano, los vientos atmosféricos y la aerodinámica de las carreras? Durante más de un siglo, los matemáticos chocaron con una barrera impenetrable: la famosa demostración de Oscar Lanford de 1975 (DOI 10.1007/3-540-07171-7_1) se mantenía solo durante una fracción del tiempo medio entre colisiones —muy por debajo de un nanosegundo para el aire— antes de que la compleja historia de las colisiones atómicas se volviera incontrolable.',
 'act1_body_es': '¿Por qué se estancó la física matemática en una fracción de un tiempo de colisión durante medio siglo? Porque una vez que las partículas colisionan, se separan, rebotan en terceras partículas y vuelven a colisionar más tarde, sus historias se entrelazan en una explosión combinatoria de bucles de recolisión que amenazaban con destruir el supuesto de caos molecular de Ludwig Boltzmann de 1872. En marzo de 2025, los matemáticos Yu Deng (University of Chicago), Zaher Hani (University of Michigan) y Xiao Ma (University of Michigan) publicaron un preprint (arXiv:2503.01800, citado aquí como preprint) que reporta la derivación completa desde las esferas rígidas newtonianas hasta la ecuación cinética de Boltzmann de tiempo prolongado y, posteriormente, hasta las ecuaciones incompresibles de Navier–Stokes–Fourier; el paso de Boltzmann a Navier–Stokes tiene una forma rigurosa anterior para núcleos de colisión acotados (Golse & Saint-Raymond, Invent. Math., DOI 10.1007/s00222-003-0316-5), extendida por los mismos autores en 2009 a potenciales de corte rígido, incluyendo esferas rígidas (DOI 10.1016/j.matpur.2009.01.013). Al organizar las historias de recolisión en árboles de interacción por capas y cortar los cumulantes cíclicos, el preprint pretende cerrar la brecha del tiempo prolongado; este folio lo sitúa entonces junto a la mecánica estadística del Folio P.01 (Onsager 1931, DOI 10.1103/physrev.37.405) y la Relación de Incertidumbre Termodinámica de Barato & Seifert (2015, DOI 10.1103/PhysRevLett.114.158101) con la aerodinámica del Folio P.07 (Katz 2006, DOI 10.1146/annurev.fluid.38.050304.092016), el transporte de fluidos en el continuo del Folio M.09 (Benamou & Brenier 2000, DOI 10.1007/s002110050002) y el Folio M.11.',
 'act1_stakes_es': 'Rastrear este camino desde el teorema H de Ludwig Boltzmann de 1872 y el desafío de David Hilbert de 1900 hasta la supercomputación moderna ilustra lo que sucede cuando las aproximaciones físicas fallan. Durante décadas, los ingenieros trataron los fluidos como campos continuos gobernados por las ecuaciones diferenciales parciales de Navier–Stokes. Pero siempre que la densidad del gas disminuye —como ocurre con las naves espaciales que reingresan a la atmósfera superior, el aire que fluye a través de canales de enfriamiento micromecánicos o las corrientes de viento extremas a gran altitud— el supuesto de continuo falla completamente. En estos regímenes rarefactos, la distancia entre las colisiones atómicas aumenta considerablemente en comparación con la geometría del vehículo, lo que provoca que las ecuaciones de fluidos clásicas predigan incorrectamente la resistencia y la transferencia de calor. Antes del preprint de Deng, Hani y Ma, los físicos carecían de una base matemática rigurosa que conectara la cinética de partículas microscópicas con la dinámica de continuos macroscópicos en escalas de tiempo macroscópicas prolongadas. Si la demostración se sostiene, establece un vínculo riguroso entre la mecánica atomística de Newton, el transporte cinético de Boltzmann y el flujo de fluidos en el continuo, otorgando un fundamento matemático más sólido a las ecuaciones de fluidos que sustentan los modelos meteorológicos.',
 'pullquote_es': '"Durante cincuenta años después del teorema de Lanford de 1975, el puente riguroso de la humanidad desde los átomos que rebotan hasta la mecánica de fluidos duraba solo una quinta parte de un tiempo de colisión; el preprint de Deng, Hani y Ma reporta llevar a Newton hasta Navier–Stokes."',
 'act2_analogy_es': 'Colócate a unos centímetros de una pintura puntillista francesa de Georges Seurat y todo lo que verás serán miles de puntos de pintura coloridos y aislados aplicados sobre el lienzo. Al retroceder sobre el piso de madera pulida hasta la pared opuesta de la galería, tus ojos fundirán esos puntos distintos en un río continuo y brillante que fluye a través de un parque iluminado por el sol. Los puntos nunca se movieron ni cambiaron; tu perspectiva simplemente se alejó hasta que las partículas discretas se fusionaron en un fluido suave y sin costuras que avanza en el tiempo.',
 'act2_plain_primer_es': 'Exploremos cómo nuestras dos perillas de ajuste físico controlan esta transición matemática de partículas a fluido. La primera perilla es el Número de camino libre medio de Knudsen, que actúa como nuestro lente de zoom matemático. En ajustes bajos, el gas está rarefacto: los átomos recorren largas distancias antes de chocar con otra partícula, comportándose como un enjambre de bolas de billar que vuelan a través del espacio vacío. A medida que giras esta perilla hacia arriba, las colisiones de partículas se vuelven miles de veces más frecuentes, reduciendo el camino libre medio a nanómetros y haciendo que las colisiones individuales se fundan suavemente en corrientes de fluidos continuas. La segunda perilla es el Número de Reynolds macroscópico, que gobierna la turbulencia del fluido. Con números de Reynolds bajos, el fluido fluye de manera suave y predecible, como la miel. Con números de Reynolds altos, domina la inercia del fluido, arremolinándose en remolinos complejos, calles de vórtices y estelas caóticas. Juntos, estos controles revelan cómo las simples colisiones de partículas se ensamblan en patrones climáticos complejos.',
 'act2_intuition_es': '¿Cómo pueden las colisiones newtonianas reversibles (t -> -t) producir un arrastre viscoso irreversible (nu * laplacian(u)) donde la entropía aumenta estrictamente, y cómo se conecta la precisión de las fluctuaciones de corriente mesoscópicas con la fricción del continuo? En escalas mesoscópicas gobernadas por redes de saltos markovianas en estado estacionario de no equilibrio (NESS) homogéneas en el tiempo bajo un balance detallado local, Barato y Seifert (2015, DOI 10.1103/PhysRevLett.114.158101) propusieron la Relación de Incertidumbre Termodinámica, derivada en general por Gingrich y colaboradores en 2016 (DOI 10.1103/PhysRevLett.116.120601), Q_TUR = (Delta S / k_B) * Var(J) / <J>^2 >= 2: suprimir la varianza relativa de la corriente Var(J)/<J>^2 requiere pagar al menos 2 k_B de producción de entropía (explícitamente limitado a saltos markovianos estacionarios y dinámicas de Langevin sobreamortiguadas). En el límite cinético de Boltzmann–Grad (N -> infinity, diámetro de la esfera epsilon -> 0 con N * epsilon^(d-1) = 1 / Kn constante), el preprint de Deng, Hani y Ma (arXiv:2503.01800) reporta que la poda de grafos de recolisión cíclicos deja árboles de Boltzmann factorizados; en el límite hidrodinámico Kn -> 0 con Ma = O(Kn) (DOI 10.1007/s00222-003-0316-5), la disipación del teorema H de Boltzmann corresponde a la producción de entropía viscosa de Navier–Stokes sigma_visc = (2 * mu / T) * S_ij * S_ij >= 0. Ninguno de estos pasos ha sido verificado computacionalmente aquí: las librerías de formalización como HEPLean/PhysLean (https://github.com/HEPLean/PhysLean, DOI 10.1016/j.cpc.2024.109457) y los resolvedores como FEniCS/dolfinx (https://github.com/FEniCS/dolfinx) son donde podrían construirse tales verificaciones, y las referencias del folio fueron consultadas en el índice de citas Scite (DOI 10.1162/qss_a_00146).',
 'act2_deepening_es': 'El núcleo técnico fundamental de REV 1.4 une la termodinámica estocástica mesoscópica con el teorema cinético de tiempo largo de Deng–Hani–Ma. En la escala mesoscópica, considere un ciclo de saltos markovianos en estado estacionario de no equilibrio (NESS) con una tasa de salto hacia adelante k_+ y una tasa hacia atrás k_-, afinidad A = ln(k_+ / k_-), deriva en estado estacionario <J> = (k_+ - k_-) tau, y varianza de Skellam poissoniana Var(J) = (k_+ + k_-) tau. Para redes de saltos markovianas NESS homogéneas en el tiempo, el producto precisión-disipación obedece la cota propuesta por Barato y Seifert (2015, DOI 10.1103/PhysRevLett.114.158101); para este modelo de un solo ciclo es Q_TUR = (Delta S / k_B) * Var(J) / <J>^2 = A * coth(A / 2) >= 2 (alcanzando 2.3617 > 2 en A = 1.5 y saturando 2.0+ en el límite de respuesta lineal A -> 0). Ampliando la perspectiva a N esferas rígidas en el límite de Boltzmann–Grad, Deng, Hani y Ma (arXiv:2503.01800) dividieron el tiempo macroscópico en capas inductivas y podaron grafos de recolisión cíclicos con cotas geométricas del residuo, lo cual (arXiv:2408.07818, aceptado por Annals of Mathematics) elimina la barrera de tiempo corto de Lanford de 1975 mientras exista una solución regular de la ecuación de Boltzmann. Bajo la proyección de Chapman–Enskog (Kn -> 0, Golse & Saint-Raymond 2003, DOI 10.1007/s00222-003-0316-5), la irreversibilidad de las colisiones microscópicas se mapea en una producción de entropía viscosa de Navier–Stokes del continuo estrictamente positiva sigma_visc = (2 * mu / T) * S_ij * S_ij >= 0.',
 'act4_human_ai_es': 'El clima extremo y las inundaciones repentinas representan riesgos globales de primer nivel según el Foro Económico Mundial. Las leyes de conservación y la disipación positiva que sustenta esta derivación pueden integrarse en resolvedores de PDE de código abierto (https://github.com/FEniCS/dolfinx), redes neuronales informadas por la física (Raissi et al. 2019, DOI 10.1016/j.jcp.2018.10.045) y operadores neuronales de Fourier (Li et al. 2020, DOI 10.48550/arXiv.2010.08895). Determinar si tales modelos sustitutos pueden proporcionar advertencias de inundaciones y tormentas más tempranas y confiables para los vecindarios vulnerables es un objetivo de ingeniería pendiente, no un resultado reportado aquí.',
 'act4_deepening_es': 'En la ciencia climática moderna y la computación de alto rendimiento, el emparejamiento de la derivación cinético-continuo de Deng–Hani–Ma con las cotas de incertidumbre termodinámica de Barato–Seifert (DOI 10.1103/PhysRevLett.114.158101) y el Folio M.11 mejora las arquitecturas de redes neuronales informadas por la física. Los modelos numéricos tradicionales de predicción meteorológica requieren clústeres de supercomputadoras masivos que operen con días de antelación para resolver las ecuaciones de Navier–Stokes discretizadas. Al integrar invariantes de colisión de esferas rígidas exactos, cotas TUR de estado estacionario markoviano (Q_TUR >= 2) y producción de entropía viscosa de Chapman–Enskog positiva sigma_visc = (2 * mu / T) * S_ij * S_ij >= 0 directamente en redes informadas por la física (Raissi et al. 2019, DOI 10.1016/j.jcp.2018.10.045) y operadores neuronales, un flujo de pronóstico podría rechazar ejecuciones de viscosidad negativa no físicas mientras mantiene la velocidad de un sustituto aprendido. Vincular tales compuertas con pruebas formales en Lean 4 es una dirección de investigación; este folio no reporta ningún servicio meteorológico que esté ejecutando dicho flujo.',
 'disc_body_es': 'La síntesis de Q_TUR >= 2 de Barato & Seifert (2015, DOI 10.1103/PhysRevLett.114.158101) para redes de saltos markovianas NESS con los trabajos de Deng, Hani & Ma (arXiv:2503.01800) y Golse & Saint-Raymond (DOI 10.1007/s00222-003-0316-5) constituye el puente propuesto en este folio desde las fluctuaciones mesoscópicas hasta la producción de entropía viscosa del continuo sigma_visc = (2*mu/T) S_ij S_ij >= 0.',
 'steps_es': [
     'Etapa 1 (Nivel 1 — TUR Markoviana Mesoscópica y Esferas Rígidas Newtonianas): En ciclos de saltos markovianos en estado estacionario de no equilibrio (Barato & Seifert 2015, DOI 10.1103/PhysRevLett.114.158101), la precisión de la corriente obedece a Q_TUR = (ΔS/k_B)·Var(J)/⟨J⟩² ≥ 2 mientras N esferas rígidas evolucionan bajo el escalamiento de Boltzmann–Grad N ε^(d−1) = 1/Kn.',
     'Etapa 2 (Nivel 2 — Límite Cinético de Boltzmann de Tiempo Largo de Deng–Hani–Ma, arXiv:2408.07818 y arXiv:2503.01800): El corte de bucles de recolisión de cumulantes mediante árboles de interacción de Feynman por capas suprime las correlaciones de memoria patológicas, lo que, según demuestra el primer artículo de los autores, aceptado por Annals of Mathematics en 2025, permite la convergencia a la ecuación de Boltzmann en tiempos largos; el preprint de 2025 se basa en esto para alcanzar las ecuaciones de fluidos.',
     'Etapa 3 (Nivel 3 — Producción de Entropía Viscosa de Chapman–Enskog Kn → 0, continuando P.07, M.09 y M.11): Cuando Kn → 0, la proyección maxwelliana local produce un flujo de Navier–Stokes incompresible con producción de entropía viscosa estrictamente no negativa σ_visc = (2μ/T) S_ij S_ij ≥ 0 (DOI 10.1007/s00222-003-0316-5).',
     'Etapa 4 (Operadores Climáticos Neuronales Termodinámicamente Consistentes): Las redes neuronales informadas por la física (DOI 10.1016/j.jcp.2018.10.045) y los operadores neuronales pueden restringirse mediante leyes de conservación y disipación positiva; los pronósticos de ciclones e inundaciones repentinas más rápidos y confiables son la perspectiva de este folio, no un resultado reportado.',
 ],
 'rules_es': [
     'Aplicar la TUR de Barato-Seifert Q_TUR = (Delta S / k_B) * Var(J) / <J>^2 = A * coth(A / 2) >= 2 dentro de su alcance de redes de saltos markovianas NESS homogéneas en el tiempo (rechazando valores sub-TUR Q_TUR < 2).',
     'Aplicar el escalamiento cinético de Boltzmann-Grad N * epsilon^(d - 1) = 1 / Kn e invariantes exactos de colisión elástica de esferas rígidas (Delta m = 0, Delta p = 0, Delta E = 0 hasta < 1e-14).',
     'Requerir producción de entropía viscosa de Chapman-Enskog positiva sigma_visc = (2 * mu / T) * S_ij * S_ij >= 0 con mu > 0 cuando Kn -> 0 en todas las ejecuciones de operadores neuronales y del continuo.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Número de Knudsen −log10 Kn): Desplaza −log10(Kn) desde 1.0 (gas rarefactor de esferas de billar rebotando) hasta 4.0 (fluido continuo). Observa cómo la nube de velocidad de partículas discretas colapsa hacia el perfil suave de líneas de corriente de Navier–Stokes.',
     'Experimento 2 (Número de Reynolds Macroscópico Re): Varía el Número de Reynolds de 500 a 8,000. Observa cómo la viscosidad cinemática ν de Chapman–Enskog rige la formación de la calle de vórtices.',
     'Experimento 3 (Lupa de Precisión 1:5 🔍 y Atractor ∞): Haz clic en [🔍 Lupa 1:5] y [∞ Atractor] en la barra de herramientas SVG para hacer zoom en el árbol de recolisión microscópico de esferas rígidas dentro de la onda del continuo.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Observando una pintura puntillista de un río',
     'analogy_sub': 'Al alejarse, millones de puntos se convierten en agua fluyendo suavemente',
     'force_a_title': 'Número de Knudsen −log10(Kn)',
     'force_a_sub': 'Hace zoom desde los impactos atómicos microscópicos hasta el continuo fluido suave',
     'force_b_title': 'Número de Reynolds Re',
     'force_b_sub': 'Rige el desprendimiento de vórtices inerciales y las cascadas de remolinos turbulentos',
     'threshold_title': 'Límite del Continuo Hidrodinámico Kn → 0',
     'threshold_pass': 'Campo de velocidad de Navier–Stokes con viscosidad exacta de Chapman–Enskog',
     'threshold_fail': 'Gas de Knudsen rarefactor dominado por el vuelo balístico de partículas',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL P.12-A · ANALOGÍA INTERDISCIPLINARIA · EL PUNTILLISMO DE GEORGES SEURAT Y LAS OLAS DE MULTITUDES EN ESTADIOS',
     'body': "Colóquese a 5 cm de 'Un domingo de verano en la isla de la Grande Jatte' de Georges Seurat y verá solo puntos de pintura discretos (los átomos de Newton). Aléjese 5 metros y su ojo los integrará en agua centelleante (Navier–Stokes). El preprint de Deng, Hani y Ma propone la lente de zoom matemática rigurosa entre ambos.",
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL P.12-B · ALCANCE DE LA TUR DE BARATO–SEIFERT Y EL PUENTE VISCOSO DEL CONTINUO',
     'body': 'Para redes de saltos markovianas en estado estacionario de no equilibrio homogéneas en el tiempo (DOI 10.1103/PhysRevLett.114.158101), Q_TUR = (ΔS/k_B)·Var(J)/⟨J⟩² ≥ 2 acota la precisión de la corriente mediante la producción de entropía; el puente propio de este folio, no un teorema de ninguno de los artículos, es que bajo el coarse-graining de Kn → 0 (arXiv:2503.01800), la irreversibilidad microscópica se proyecta en la disipación viscosa del continuo σ_visc = (2μ/T) S_ij S_ij ≥ 0.',
 },
}
