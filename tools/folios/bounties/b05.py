# -*- coding: utf-8 -*-
"""Open Bounties — Folio B.05: Pareto Symbolic Regression (PySR) & Sparse PDE Discovery (PySINDy + Dedalus) from Noisy Sensor Fields."""


FOLIO = {'slug': 'b05',
 'folio_id': 'B.05',
 'bounty_id': 'BOUNTY-P2',
 'cat': 'quantum',
 'plate_slug': 'b05',
 'pillar_label_en': 'Physics · Symbolic Regression & Sparse PDE Discovery',
 'pillar_label_es': 'Física · Regresión Simbólica y Descubrimiento de EDPs',
 'badge_en': 'GRAND CHALLENGE B.05 (P-2) · PYSR + PYSINDY + DEDALUS',
 'badge_es': 'GRAN RETO B.05 (P-2) · PYSR + PYSINDY + DEDALUS',
 'title': 'Pareto Symbolic Regression (PySR) & Sparse PDE Discovery (PySINDy + Dedalus) from Noisy '
          'Sensor Fields',
 'title_es': 'Regresión Simbólica de Pareto (PySR) y Descubrimiento Disperso de EDPs (PySINDy + '
             'Dedalus)',
 'subtitle': 'How Sequentially Thresholded Least Squares (STLSQ) and Pareto Minimum Description Length (MDL) can pick out the terms of an equation from noisy data. The model on this page shows only the pruning and scoring steps, on made-up weights for the viscous Burgers equation.',
 'subtitle_es': 'Cómo los mínimos cuadrados con umbral secuencial (STLSQ) y la longitud mínima de descripción de Pareto (MDL) pueden identificar los términos de una ecuación a partir de datos con ruido. El modelo de esta página muestra solo los pasos de poda y de puntaje, con pesos inventados para la ecuación viscosa de Burgers.',
 'why_en': 'Wind tunnels, ocean buoys and bridge accelerometers stream noisy data, and a black-box neural network cannot tell an engineer which physical terms are active. Pruning methods aim to hand back a short equation that a person can read and check on paper.',
 'why_es': 'Los túneles de viento, las boyas oceánicas y los acelerómetros de puentes generan datos con ruido, y una red neuronal de caja negra no le dice a un ingeniero qué términos físicos están activos. Los métodos de poda buscan devolver una ecuación corta que una persona pueda leer y comprobar en papel.',
 'why_it_matters': 'Wind tunnels, ocean buoys and bridge accelerometers stream noisy data, and a black-box neural network cannot tell an engineer which physical terms are active. Pruning methods aim to hand back a short equation that a person can read and check on paper.',
 'governing_law': 'u_t = −1.00 u·u_x + 0.10 u_xx (∀ |ξ_k| < λ = 0.05 ⇒ ξ_k = 0) · L_MDL = (N/2) '
                  'ln(MSE) + λ_MDL C_tree = −1073.45 nats (model value at σ = 0.02)',
 'governing_law_latex': r"u_t = -1.00\,u\,u_x + 0.10\,u_{xx}, \\ (\forall\,|\xi_k| < \lambda = 0.05 \Longrightarrow \xi_k = 0), \\ L_{\mathrm{MDL}} = \frac{N}{2}\ln(\mathrm{MSE}) + \lambda_{\mathrm{MDL}} C_{\mathrm{tree}}, \\ = -1073.45\;\mathrm{nats}\;(\text{model at }\sigma = 0.02)",
 'pass_pill_en': 'PASS · Support {u·u_x, u_xx} · MDL = −1073.5',
 'pass_pill_es': 'APROBADO · Soporte {u·u_x, u_xx} · MDL = −1073.5',
 'verifier_script': 'bounties/bounty_p2_pysr_pysindy_pde_discovery.py',
 'skill_dir': 'skills/bounties/b05',
 'skill_name': 'bounty-b05-pysr-pysindy-pde-discovery',
 'primary_doi': '10.1073/pnas.1517384113',
 'scite_summary': 'Brunton, Proctor & Kutz (2016) SINDy sparse discovery and Cranmer (2023) PySR '
                  'Pareto symbolic regression checked against Crossref and Scite.',
 'date_published': '2026-11-04',
 'date_redated': '2026-11-15',
 'current_edition': 'REV 1.3',
 'reading_time': '14 MIN READ',
 'companion_folios': [('physics',
                       'p12',
                       'Folio P.12',
                       "Hilbert's Sixth Problem: Atoms to Navier–Stokes PDEs"),
                      ('physics',
                       'p02',
                       'Folio P.02',
                       'Active Matter: Ciliary Metachronal Waves & Kuramoto Phase'),
                      ('engineering',
                       'e07',
                       'Folio E.07',
                       'Suspension Bridge Flutter & Physics-Informed Neural Twins'),
                      ('math',
                       'm07',
                       'Folio M.07',
                       'Formula 1 Optimal Energy Control & Fourier Neural Operators')],
 'external_links': [('MilesCranmer/PySR (Symbolic Regression)',
                     'https://github.com/MilesCranmer/PySR'),
                    ('dynamicslab/pysindy (Sparse PDE Discovery)',
                     'https://github.com/dynamicslab/pysindy'),
                    ('DedalusProject/dedalus (Spectral PDE Solver)',
                     'https://github.com/DedalusProject/dedalus'),
                    ('google/jax-md (Differentiable MD)', 'https://github.com/google/jax-md')],
 'act1_dropcap': "Picture a sensor measuring a wave in a fluid, with a little electrical noise in every reading. An ordinary fit to those readings returns a formula with six terms. Two are large, close to −1.00 and 0.10. Four are tiny: 0.004, −0.004, 0.003 and 0.005. Which terms are the physics, and which are only the noise? Johannes Kepler faced that choice by hand when he looked for the simplest law under Tycho Brahe's Mars observations. In 2016 Steven Brunton, Joshua Proctor and J. Nathan Kutz built a method on the assumption that the equations of many physical systems have only a few important terms. Their program searches for those few terms and sets the rest to zero. The six weights on this page are made up for the example; no measurements were taken.",
 'act1_body': 'Open-source PDE discovery workflows combine three external libraries: Dedalus (Burns '
              'et al. 2020, DOI 10.1103/PhysRevResearch.2.023068) for Chebyshev–Fourier spectral '
              'rollouts of viscous shock waves; PySINDy (de Silva et al. 2020, DOI '
              '10.21105/joss.02104) for Sequentially Thresholded Least Squares (STLSQ) across a '
              'candidate operator library Θ(u) = [1, u, u_x, u·u_x, u_xx, u³]; and Miles Cranmer\'s '
              'PySR (arXiv:2305.01582) for evolutionary symbolic regression that weighs accuracy '
              'against complexity. The description-length score used on this page, L_MDL = (N/2) '
              'ln(MSE) + λ_MDL C_tree, is the page\'s own, not PySR\'s. This folio\'s zero-dependency Python benchmark '
              '(bounties/bounty_p2_pysr_pysindy_pde_discovery.py) does not invoke those external '
              'packages at runtime; instead, it evaluates a self-contained synthetic 6-operator '
              'model (N = 200). At sensor noise σ = 0.02 and sparsity cutoff λ = 0.05, the model '
              'prunes all four spurious noise terms to zero and selects u_t = -1.00 u·u_x + 0.10 '
              'u_xx with model value L_MDL = -1073.45 nats.',
 'pullquote': "In this page's model, a cutoff of 0.05 erases four noise terms and keeps the two real ones.",
 'act1_title': 'Act I — Six terms in a fit, two of them real',
 'chronology': [('2009',
                 'Michael Schmidt and Hod Lipson report automated discovery of Hamiltonian '
                 'and Lagrangian invariants from motion-capture data.'),
                ('2016',
                 'Steven Brunton, Joshua Proctor, and J. Nathan Kutz introduce Sparse '
                 'Identification of Nonlinear Dynamics (SINDy, DOI 10.1073/pnas.1517384113).'),
                ('2020',
                 'Keaton Burns et al. release Dedalus spectral PDE solver (DOI '
                 '10.1103/PhysRevResearch.2.023068) and Brian de Silva et al. release PySINDy (DOI '
                 '10.21105/joss.02104).'),
                ('2023',
                 'Miles Cranmer releases PySR multi-population symbolic regression (arXiv:2305.01582).')],
 'act2_intuition': 'In the presence of sensor noise σ, ordinary least squares assigns '
                   'small non-zero weights ξ_k ≈ σ·d_k to every candidate operator in the library '
                   '[1, u, u_x, u·u_x, u_xx, u³], producing an overfitted polynomial that degrades '
                   'outside the training window. STLSQ zeros every coefficient with |ξ_k| < λ '
                   '= 0.05 and retains the surviving support. In this deterministic synthetic '
                   'benchmark, as long as the largest spurious drift stays below λ (0.25 σ < λ, '
                   'so σ < 0.20 at λ = 0.05) and λ stays at or below the perturbed viscosity weight '
                   '|0.10 − 0.02 σ| (0.0996 at σ = 0.02), the target support {u·u_x, u_xx} is '
                   'recovered; in addition, the synthetic Pareto MDL term favors C_tree = 6 over '
                   'C_tree = 11 for σ ≥ 0.015 (below σ ≈ 0.0144, the fixed 1.15 × 10^{-6} floor of '
                   'the C_tree = 11 curve triggers a Pareto alert even though STLSQ support stays '
                   'clean).',
 'sliders': [{'id': 'tp-bounty-s0',
              'label': 'Trajectory Sensor Noise Amplitude σ',
              'min': 0.0,
              'max': 0.25,
              'step': 0.01,
              'value': 0.02,
              'unit': 'σ = '},
             {'id': 'tp-bounty-s1',
              'label': 'STLSQ Sparsity Cutoff Threshold λ',
              'min': 0.01,
              'max': 0.2,
              'step': 0.01,
              'value': 0.05,
              'unit': 'λ = '}],
 'readouts': [{'label': 'Recovered PDE Support', 'value': "['u*u_x', 'u_xx'] (2 / 6 active)"},
              {'label': 'Law kept by the score', 'value': 'u_t = −u·u_x + 0.10 u_xx'},
              {'label': 'Pareto MDL Score L_MDL', 'value': '−1073.45 nats (C_tree = 6)'},
              {'label': 'Symbolic Discovery Gate', 'value': 'PASS · TARGET PDE SUPPORT'}],
 'steps': ['Stage 1: Reference Viscous Burgers Setup — Specify the reference viscous Burgers PDE '
           'u_t + u u_x = ν u_xx (ν = 0.10) on N = 200 sample points (external Dedalus '
           'Chebyshev–Fourier spectral rollouts apply to full fields; the offline harness models '
           'the 6-term operator weights directly).',
           'Stage 2: Noisy Operator Library Assembly — Construct Θ(u) = [1, u, u_x, u·u_x, u_xx, '
           'u³] with synthetic sensor-drift amplitude σ = 0.02.',
           'Stage 3: STLSQ Hard-Thresholding — Zero out all terms with |ξ_k| < λ = 0.05, '
           'pruning spurious weights [0.0036, -0.0044, 0.0030, 0.0050] to zero while '
           'retaining [-0.9992, 0.0996].',
           'Stage 4: Pareto MDL Selection — Evaluate L_MDL = (N/2) ln(MSE) + 0.45 C_tree across complexity levels C_tree ∈ {3, 6, 11}, selecting the lowest score, at C_tree = 6 (L_MDL = -1073.4509 nats at σ = 0.02, a narrow margin over -1073.35 at C_tree = 11).'],
 'rules': ['Target Support Recovery Invariant: STLSQ must recover the two-term support '
           "['u*u_x', 'u_xx'] with zero false-positive operators and zero false-negative physical "
           'terms.',
           'Viscosity Survival Bound (Underfit Prevention): Sparsity cutoff λ must satisfy λ ≤ |ν '
           '- 0.02 σ| = 0.0996 at σ = 0.02; setting λ ≥ 0.10 prunes the viscous dissipation term '
           'ν u_xx and leaves an inviscid shock truncation.',
           'Noise Rejection Bound (Overfit Prevention): Threshold λ must exceed max_{k ∉ S} |σ · '
           'd_k| = 0.25 σ; when 0.25 σ ≥ λ (σ ≥ 4λ), spurious terms (starting with u³) leak into '
           'the discovered PDE.'],
 'sidenote_1': {'kicker': 'SIDENOTE B.05-A · OVERFIT VS. UNDERFIT PHASE DIAGRAM',
                'body': 'Scrubbing λ to 0.10 or above at σ = 0.02 deletes ν u_xx (underfit), '
                        'whereas scrubbing λ down to 0.01 at high noise σ = 0.15 admits spurious '
                        'terms including u³ (overfit). Below σ ≈ 0.0144, STLSQ keeps the clean '
                        'support while the synthetic C_tree = 11 curve wins MDL.'},
 'sidenote_2': {'kicker': 'SIDENOTE B.05-B · WEAK FORMULATION FOR HIGH NOISE',
                'body': 'Integrating Θ(u) against smooth compact test functions φ(x,t) (Weak '
                        'SINDy) avoids differentiating raw noisy signals directly, improving '
                        'robustness under high measurement noise.'},
 'walkthrough': ['Check the canonical synthetic benchmark at σ = 0.02 and λ = 0.05: active PDE '
                 "terms are ['u*u_x', 'u_xx'] and model value L_MDL = -1073.45 nats (PASS).",
                 'Raise Sparsity Cutoff λ to 0.10 or above at σ = 0.02: observe the viscous diffusion '
                 'term 0.10 u_xx get pruned away, triggering an UNDERFIT alert.',
                 'Raise Noise σ to 0.22 while lowering λ to 0.02 (or click [⚡ Counterfactual '
                 'Axiom-Knockout]): watch spurious operators including u³ and u cross the '
                 'threshold, triggering an OVERFIT alert.'],
 't0_t1_certified': ['Self-contained synthetic STLSQ operator pruning and Pareto MDL harness in '
                     'bounties/bounty_p2_pysr_pysindy_pde_discovery.py (< 0.05s runtime, with '
                     '--planted-defect overfit/underfit controls; does not execute Dedalus, '
                     'PySINDy, PySR, or JAX-MD).',
                     'Primary literature references checked against Brunton, Proctor & Kutz '
                     '(2016, DOI 10.1073/pnas.1517384113), de Silva et al. (2020, DOI '
                     '10.21105/joss.02104), Burns et al. (2020, DOI '
                     '10.1103/PhysRevResearch.2.023068), and Cranmer (2023, arXiv:2305.01582).',
                     "Mounted live on Informatico.ai's Cover, Physics Hub, and Math Hub via "
                     'src/modules/physics-discovery-crucible.mjs.'],
 't2_t3_open_horizon': ['SRBench & PySR / PySINDy Open Research Track (open-source benchmark, no '
                        'cash prize): Extending automated symbolic discovery to 3D turbulent '
                        'closure tensors with energy-conserving symmetries checked in Lean 4.'],
 'sources': ['Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016). Discovering governing '
             'equations from data by sparse identification of nonlinear dynamical systems. '
             'Proceedings of the National Academy of Sciences, 113(15), 3932–3937. DOI '
             '10.1073/pnas.1517384113',
             'de Silva, B. M., Champion, K., Quade, M., Loiseau, J.-C., Kutz, J. N., & Brunton, S. '
             'L. (2020). PySINDy: A Python package for the sparse identification of nonlinear '
             'dynamical systems from data. Journal of Open Source Software, 5(49), 2104. DOI '
             '10.21105/joss.02104',
             'Burns, K. J., Vasil, G. M., Oishi, J. S., Lecoanet, D., & Brown, B. P. (2020). '
             'Dedalus: A flexible framework for numerical simulations with spectral methods. '
             'Physical Review Research, 2(2), 023068. DOI 10.1103/PhysRevResearch.2.023068',
             'Cranmer, M. (2023). Interpretable machine learning for science with PySR and '
             'SymbolicRegression.jl. arXiv:2305.01582'],
 'act1_plain_bridge': 'Real fluid sensors are messy. Probes in a river or wind tunnel record speed and pressure many times a second, while wire hum, temperature drift, and vibration add static to every reading. Feed those jittery numbers into an ordinary fit, and the math memorizes the static alongside the flow. You get back a cluttered formula packed with tiny terms that fail on the next test. The core challenge of physics discovery is separating real nature from sensor clutter. Most physical laws rely on only a handful of active effects, such as forward momentum steepening a wave while viscosity smooths its crest. A pruning rule sets every weight whose size falls below a chosen cutoff to zero. What survives is a short equation a person can read and check on paper. The model on this page never takes real measurements; it shows only that pruning step and the score that follows on made-up weights.',
 'act1_stakes': 'Modern wind tunnels, ocean buoys, and laboratory diagnostics record dense velocity '
                'and pressure fields far faster than analysts can fit equations by hand. A black-box '
                'network may interpolate those streams, yet its weights do not state which physical '
                'operators act on the flow or whether a candidate model obeys conservation structure '
                'outside the training range. Sparse identification (PySINDy) and evolutionary symbolic '
                'regression (PySR) aim to return compact equations that researchers may inspect, test '
                'against symmetries, and check on paper. This page isolates only the simulated '
                'thresholding and description-length steps on six made-up weights.',
 'act2_analogy': 'Think of an orchardist pruning an apple tree in early spring. The candidate '
                 'mathematical terms are branches competing for space. Only two carry the real fluid '
                 'motion: a steep branch pushing waves forward (nonlinear advection, u·u_x) and a '
                 'broad branch smoothing sharp crests (viscous diffusion, 0.10 u_xx). Storm wind has '
                 'tangled dry twigs and weeds onto the crown—sensor noise σ. Leave every twig in '
                 'place and the tree fills with clutter (overfitting with spurious terms like u^3). '
                 'Cut with shears set to threshold λ, and every twig thinner than λ drops to zero, '
                 'leaving the two main limbs. Where the analogy stops: STLSQ is arithmetic on fixed '
                 'columns, not a gardener\'s eye. If the true operator is missing from the library, '
                 'if candidate terms are collinear, or if numerical derivatives amplify noise, '
                 'pruning alone cannot recover the law.',
 'act2_plain_primer': 'Two sliders drive the workbench below. The first adjusts Trajectory Sensor Noise Amplitude σ from 0 to 0.25, simulating synthetic drift across all six candidate weights. At low values like σ = 0.02, the drift stays small; toward 0.25, it rivals the viscosity term. The second slider sets the STLSQ Sparsity Cutoff Threshold λ from 0.01 to 0.20, zeroing any weight whose magnitude is below λ. At σ = 0.02, if you set λ = 0.05, the filter strips away all four noise weights and keeps both Burgers terms. Watch both failure modes. Raise λ to 0.10 or above at σ = 0.02 and the cutoff prunes physical viscosity (UNDERFIT), while raising σ to 0.22 with λ = 0.02—or pressing Counterfactual Axiom-Knockout—lets spurious terms such as u³ bleed through (OVERFIT).',
 'distill_diagram_es': {
     'analogy_title': 'Tijeras de poda en un huerto de manzanos',
     'analogy_sub': 'Cortar brotes parásitos para dejar al descubierto las ramas principales.',
     'force_a_title': 'Intrusión de ruido de sensor (σ)',
     'force_a_sub': 'Contamina las mediciones con términos polinómicos espurios como u³ y u.',
     'force_b_title': 'Tamiz de dispersión STLSQ (λ)',
     'force_b_sub': 'Lleva a cero exacto los coeficientes pequeños (|ξ_k| < λ).',
     'threshold_title': 'Frontera de supervivencia viscosa (λ ≤ 0.10 − 0.02σ)',
     'threshold_eq': '0.25σ < λ ≤ 0.10 − 0.02σ (STLSQ) · σ ≥ 0.015 (MDL)',
     'threshold_sub': 'Equilibra el rechazo de ruido frente a la conservación de disipación viscosa.',
     'threshold_pass': 'Soporte {u·u_x, u_xx} recuperado con L_MDL = −1073.45 nats en σ = 0.02.',
     'threshold_fail': 'Subajuste: λ > 0.10 − 0.02σ; sobreajuste: 0.25σ ≥ λ; artefacto MDL: σ < 0.0144.',
 },
 'distill_diagram': {'analogy_title': 'The Pruned Apple Orchard Shears',
                     'analogy_sub': 'Cutting parasitic weed shoots to uncover strong, '
                                    'fruit-bearing limbs.',
                     'force_a_title': 'Sensor Noise Intrusion (σ)',
                     'force_a_sub': 'Corrupts sensor tracks with spurious polynomial terms like u³ '
                                    'and u.',
                     'force_b_title': 'STLSQ Sparsity Sieve (λ)',
                     'force_b_sub': 'Hard-thresholds small weights (|ξ_k| < λ) to exact numerical '
                                    'zero.',
                     'threshold_title': 'Viscous Survival Frontier (λ ≤ 0.10 − 0.02σ)',
                     'threshold_eq': '0.25σ < λ ≤ 0.10 − 0.02σ (STLSQ) · σ ≥ 0.015 (MDL)',
                     'threshold_sub': 'Balances noise rejection against viscous dissipation '
                                      'retention.',
                     'threshold_pass': 'Target support {u·u_x, u_xx} recovered with L_MDL = '
                                       '−1073.45 nats at σ = 0.02.',
                     'threshold_fail': 'Underfit: λ > 0.10 − 0.02σ; Overfit: 0.25σ ≥ λ; '
                                       'Low-noise Pareto artifact: σ < 0.0144.',
                     'caption': 'Plate B.05-D illustrates how Sequentially Thresholded Least '
                                'Squares and Pareto Minimum Description Length prune spurious '
                                'sensor noise to recover the viscous Burgers PDE in this model. '
                                'By tuning threshold λ between sensor drift and physical '
                                'viscosity ν, sparse regression isolates the two active '
                                'operators.'},
 'act2_deepening': 'The mathematical mechanics illustrated by this benchmark link spectral fluid data (as generated by external solvers like Dedalus) with sparse thresholding and information-theoretic model selection. In the offline Python harness (bounties/bounty_p2_pysr_pysindy_pde_discovery.py), rather than running Dedalus, PySINDy, or PySR directly, Stage 1 fixes the viscous Burgers target u_t + u u_x = ν u_xx (ν = 0.10) across N = 200 sample points and uses simulated noisy operator weights at amplitude σ = 0.02 over the six-term library Θ(u) = [1, u, u_x, u·u_x, u_xx, u^3], yielding [0.0036, -0.0044, 0.0030, -0.9992, 0.0996, 0.0050]. If uncorrected, those small parasitic weights corrupt long-term integration. Here, Sequentially Thresholded Least Squares (STLSQ) applies the hard cutoff |ξ_k| < λ = 0.05, zeroing all four spurious terms so the active support contracts to {u·u_x, u_xx}. Next, the Pareto Minimum Description Length functional L_MDL = (N/2) ln(MSE) + λ_MDL C_tree (with λ_MDL = 0.45) scores three complexity tiers C_tree ∈ {3, 6, 11}. At σ = 0.02, the synthetic MSE drops about 415-fold from 8.80 × 10^{-3} at C_tree = 3 (L_MDL = -471.95 nats) to 2.12 × 10^{-5} at C_tree = 6 (above the 1.2 × 10^{-6} noiseless floor), giving the lowest score, L_MDL = -1073.45 nats (-1073.4509 nats), by a narrow margin over the overfit C_tree = 11 cubic model (-1073.35 nats).',
 'act4_human_ai': 'Automated equation discovery splits the work between domain modeling and search. '
                  'Researchers choose conservation assumptions, boundary conditions, and physically '
                  'admissible candidate libraries. In full research workflows, Dedalus integrates '
                  'reference spectral fields, PySINDy runs sparse regression (STLSQ), and PySR '
                  'searches symbolic expression trees along a trade-off between error and complexity. '
                  'The algorithms propose candidates, not final laws. Researchers still check every '
                  'returned equation for dimensional consistency, physical symmetries, Galilean '
                  'invariance, and out-of-sample stability—and this page\'s Python harness runs only '
                  'a synthetic six-term pruning check, not those external packages.',
 'act4_deepening': 'In scientific computation, a check script that only prints PASS without '
                   'negative controls hides algorithmic regressions. The offline Python harness '
                   'bounties/bounty_p2_pysr_pysindy_pde_discovery.py and its companion SKILL.md '
                   'run a self-contained deterministic synthetic benchmark with zero external '
                   'dependencies (it does not invoke Dedalus, PySINDy, PySR, or JAX-MD). In '
                   'normal mode, it evaluates the baseline synthetic parameters (σ = 0.02, λ = '
                   '0.05), checking that STLSQ isolates the two-term support {u·u_x, u_xx} and '
                   'that Pareto Minimum Description Length selects C_tree = 6 at model value '
                   'L_MDL = -1073.4509 nats. Under --planted-defect, the script passes '
                   'counterfactual perturbations through the same evaluator—excessive sensor '
                   'noise (σ = 0.22 at λ = 0.05) so spurious u³ leakage triggers an OVERFIT '
                   'failure, and an elevated sparsity cutoff (λ = 0.15 at σ = 0.02) so pruning '
                   'physical viscosity triggers an UNDERFIT failure—and exits non-zero when '
                   'both planted defects fail as expected. Requiring explicit non-zero failure '
                   'codes keeps this synthetic benchmark reproducible and flags silent '
                   'regressions before publication.',
 'plain_es': 'Los sensores reales en un fluido tienen ruido. Las sondas en un río o un túnel de viento registran velocidad y presión muchas veces por segundo, mientras el ruido eléctrico de los sensores, la temperatura y la vibración agregan estática a cada lectura. Si entregas esos datos a un ajuste ordinario, la fórmula memoriza la estática junto con el flujo y devuelve términos diminutos que fallan en la siguiente prueba. Muchas leyes físicas dependen de unos pocos efectos activos, como el impulso que empina una ola mientras la viscosidad suaviza su cresta. Una regla de poda iguala a cero todo peso cuya magnitud quede por debajo de un corte elegido. De este modo, el algoritmo descarta el ruido engañoso y conserva solo los términos fundamentales del fluido en una ecuación corta que puede revisarse en papel. El modelo de esta página muestra solo ese paso de poda y el puntaje que le sigue, con pesos inventados; no toma mediciones.',
 'deep_es': 'La recuperación de ecuaciones diferenciales en derivadas parciales a partir de '
            'señales experimentales contaminadas descansa en el balance entre la minimización '
            'del error cuadrático y la penalización de complejidad estructural. En el flujo no '
            'lineal de Burgers, la advección inercial -u·u_x genera frentes de choque empinados, '
            'mientras que la difusión viscosa ν u_xx disipa energía a pequeña escala con '
            'viscosidad cinemática ν = 0.10. Al incorporar deriva de ruido de amplitud σ en '
            'nuestro banco sintético, la regresión ordinaria activa términos espurios como u^3 y '
            'desplazamientos lineales. Mediante el umbralizado duro STLSQ, cualquier coeficiente '
            'cuyo valor absoluto sea inferior a λ = 0.05 se anula a cero, aislando el soporte '
            '{u·u_x, u_xx}. La selección final se formaliza con la longitud mínima de '
            'descripción de Pareto (valor de modelo L_MDL = -1073.45 nats con σ = 0.02), '
            'mostrando que cuando el umbral satisface 0.25σ < λ ≤ 0.10 − 0.02σ, este modelo '
            'sintético recupera el soporte objetivo sin subajuste ni sobreajuste.',
 'easy_history_title_en': "How Human Pioneers Reached This Frontier: From Kepler's Mars Tables to "
                          'SINDy & PySR Symbolic Discovery',
 'easy_history_title_es': 'Cómo los Pioneros Humanos Llegaron a Esta Frontera: De las Tablas de '
                          'Marte de Kepler a SINDy y PySR',
 'easy_history_en': "In 1601 the German astronomer Johannes Kepler inherited crates of handwritten night-sky measurements of Mars recorded by Tycho Brahe. By hand, Kepler worked through about forty failed attempts, including a model that missed the data by up to eight arcminutes. Late in 1604, he found that Mars moves in an ellipse, after already showing that it sweeps equal areas in equal times. Two centuries later, Claude-Louis Navier (1822) and George Gabriel Stokes (1845) wrote the partial differential equations of viscous fluid motion by balancing momentum and viscous friction. That pattern held for four centuries. People studied noisy numbers, sometimes for decades, until they found a compact equation underneath.\n\nIn the 21st century, high-speed lasers and ocean sensors began recording dense fluid velocity fields. Standard deep neural networks turn that data into millions of weights that do not tell a physicist which forces are active. In 2009 Michael Schmidt and Hod Lipson showed that computers could evolve symbolic conservation laws from pendulum motion data. In 2016 Steven Brunton, Joshua Proctor, and J. Nathan Kutz observed that many physical systems obey equations with only a few terms. They tested their Sparse Identification of Nonlinear Dynamics (SINDy) method on examples from simple oscillators to vortex shedding behind an obstacle. Researchers also pair SINDy with Keaton Burns's Dedalus spectral solver and Miles Cranmer's PySR, an evolutionary search weighing accuracy against complexity. The description-length score on this page is the page's own, not PySR's.",
 'easy_history_es': 'En 1601, el astrónomo alemán Johannes Kepler heredó los cuadernos de observaciones nocturnas de Marte registradas por Tycho Brahe. Kepler pasó a mano por cerca de cuarenta intentos fallidos, entre ellos un modelo que se apartaba de los datos hasta ocho minutos de arco. A fines de 1604 encontró que Marte describe una elipse, tras haber deducido que barre áreas iguales en tiempos iguales. Dos siglos después, Claude-Louis Navier (1822) y George Gabriel Stokes (1845) escribieron las ecuaciones en derivadas parciales del movimiento de los fluidos viscosos al equilibrar el momento lineal y la fricción viscosa. Durante unos cuatrocientos años ese fue el método: la gente estudiaba números con ruido, a veces por décadas, hasta encontrar una ecuación compacta debajo.\n\nEn el siglo XXI, los láseres de alta velocidad y los sensores oceánicos comenzaron a registrar campos densos de velocidad. Las redes neuronales profundas convierten esos datos en millones de pesos que no le dicen a un físico qué fuerzas están activas. En 2009, Michael Schmidt y Hod Lipson mostraron que una computadora podía hacer evolucionar leyes simbólicas de conservación a partir de datos de un péndulo. En 2016, Steven Brunton, Joshua Proctor y J. Nathan Kutz observaron que muchos sistemas físicos obedecen ecuaciones con solo unos cuantos términos. Pusieron a prueba su método SINDy (Identificación Dispersa de Dinámica No Lineal) en ejemplos que van de osciladores simples al desprendimiento de vórtices detrás de un obstáculo. Quienes investigan también combinan SINDy con el programa espectral Dedalus de Keaton Burns y con PySR de Miles Cranmer, una búsqueda evolutiva que compara precisión con complejidad. El puntaje por longitud de descripción de esta página es propio de la página, no de PySR.',
 'history_milestones': [{'year': '1609, 1822 & 1845',
                         'who_en': 'Johannes Kepler, C.-L. Navier & G. G. Stokes',
                         'who_es': 'Johannes Kepler, C.-L. Navier y G. G. Stokes',
                         'title_en': 'Hand-Crafted Laws from Noisy Observations',
                         'title_es': 'Leyes Físicas Deducidas a Mano desde Datos con Ruido',
                         'summary_en': "Kepler distills Brahe's Mars tables into elliptical laws; Navier (1822) and Stokes (1845) write the equations of viscous fluids.",
                         'summary_es': 'Kepler destila las tablas de Marte en leyes elípticas; Navier (1822) y Stokes (1845) formulan las ecuaciones de los fluidos viscosos.',
                         'roadblock_en': 'Requires years or decades of manual human '
                                         'trial-and-error for each new physical regime.',
                         'roadblock_es': 'Requiere años o décadas de prueba y error manual humano '
                                         'para cada nuevo régimen físico.'},
                        {'year': '2009',
                         'who_en': 'Michael Schmidt & Hod Lipson',
                         'who_es': 'Michael Schmidt y Hod Lipson',
                         'title_en': 'Automated Evolutionary Discovery of Physical Invariants',
                         'title_es': 'Descubrimiento Evolutivo de Invariantes Físicos',
                         'summary_en': 'Extracts symbolic Hamiltonians and Lagrangians directly '
                                       'from double-pendulum motion-capture tracks.',
                         'summary_es': 'Extrae hamiltonianos y lagrangianos simbólicos '
                                       'directamente de capturas de movimiento de péndulos dobles.',
                         'roadblock_en': 'Pure genetic programming scales poorly to partial '
                                         'differential equations with noisy spatial derivatives.',
                         'roadblock_es': 'La programación genética pura escala con dificultad '
                                         'hacia ecuaciones en derivadas parciales con ruido '
                                         'espacial.'},
                        {'year': '2016',
                         'who_en': 'Steven Brunton, Joshua Proctor & J. Nathan Kutz',
                         'who_es': 'Steven Brunton, Joshua Proctor y J. Nathan Kutz',
                         'title_en': 'SINDy & Sequentially Thresholded Least Squares (STLSQ)',
                         'title_es': 'SINDy y Mínimos Cuadrados con Umbral Secuencial (STLSQ)',
                         'summary_en': 'Assumes that the equations of many physical systems have only a few terms in the operator library Θ(u), and zeroes out any weight |ξ_k| < λ iteratively.',
                         'summary_es': 'Supone que las ecuaciones de muchos sistemas físicos tienen solo unos cuantos términos en la biblioteca de operadores Θ(u) y anula de forma iterativa todo peso |ξ_k| < λ.',
                         'roadblock_en': 'Choosing cutoff λ too high deletes small physical '
                                         'viscosity ν u_xx; choosing λ too low leaks sensor noise.',
                         'roadblock_es': 'Un umbral λ demasiado alto borra la viscosidad real ν '
                                         'u_xx; un λ muy bajo deja pasar ruido espurio.'},
                        {'year': '2020',
                         'who_en': 'Keaton Burns (Dedalus) & Brian de Silva (PySINDy)',
                         'who_es': 'Keaton Burns (Dedalus) y Brian de Silva (PySINDy)',
                         'title_en': 'Spectral Rollouts & Open-Source PDE Pruning',
                         'title_es': 'Integración Espectral y Poda Abierta de EDPs',
                         'summary_en': 'Unites Chebyshev–Fourier spectral shock simulations in '
                                       'Dedalus with standardized sparse operator libraries in '
                                       'PySINDy.',
                         'summary_es': 'Une simulaciones espectrales Chebyshev–Fourier en Dedalus '
                                       'con bibliotecas estandarizadas de operadores en PySINDy.',
                         'roadblock_en': 'Linear operator libraries still need an '
                                         'information-theoretic criterion to rank free-form '
                                         'symbolic trees.',
                         'roadblock_es': 'Las bibliotecas de operadores aún requieren un criterio '
                                         'de teoría de la información para jerarquizar árboles '
                                         'simbólicos.'},
                        {'year': '2023–2026',
                         'who_en': 'Miles Cranmer (PySR) & This Page\'s MDL Score',
                         'who_es': 'Miles Cranmer (PySR) y el puntaje MDL de esta página',
                         'title_en': 'Minimum Description Length (L_MDL = −1073.45 nats)',
                         'title_es': 'Longitud Mínima de Descripción (L_MDL = −1073.45 nats)',
                         'summary_en': 'This page scores symbolic trees via L_MDL = (N/2) ln(MSE) + λ_MDL C_tree, selecting u_t = −u·u_x + 0.10 u_xx at C_tree = 6, the lowest score, by a narrow margin here.',
                         'summary_es': 'Esta página evalúa árboles mediante L_MDL = (N/2) ln(MSE) + λ_MDL C_tree, seleccionando u_t = −u·u_x + 0.10 u_xx en C_tree = 6, el puntaje más bajo, aquí por un margen estrecho.',
                         'roadblock_en': 'Extending reliable recovery to 3D turbulent closures '
                                         'with formal symmetry checks in Lean 4.',
                         'roadblock_es': 'Extender la recuperación confiable a cierres '
                                         'turbulentos 3D con verificación formal de simetrías en '
                                         'Lean 4.'}],
 'toy_model_title_en': 'Try It in Your Head in 20 Seconds: Snipping 4 Fake Noise Terms to Reveal a '
                       '2-Term Fluid Law',
 'toy_model_title_es': 'Pruébalo en tu Cabeza en 20 Segundos: Podar 4 Términos Falsos de Ruido '
                       'para Revelar una Ley de 2 Términos',
 'toy_model_en': 'Suppose a fluid wave obeys the clean 2-term Burgers law: u_t = −1.00 u·u_x + '
                 '0.10 u_xx (wave steepening plus viscosity). When a noisy sensor (σ = 0.02) '
                 'measures the wave, ordinary regression guesses a messy 6-term formula: u_t = '
                 '+0.004(1) − 0.004(u) + 0.003(u_x) − 0.999(u·u_x) + 0.100(u_xx) + 0.005(u³). Now '
                 'apply the STLSQ pruning rule with cutoff λ = 0.05: erase every number whose size is smaller '
                 'than 0.05! Instantly, 0.004, −0.004, 0.003, and 0.005 all drop to exact zero, '
                 'leaving only −1.00 u·u_x and +0.10 u_xx. Just be careful: if you raise the '
                 'scissors to λ = 0.10 or above, you accidentally snip off the real 0.10 u_xx viscosity '
                 'term (UNDERFIT)!',
 'toy_model_es': 'Supón que una onda en un fluido obedece la ley limpia de Burgers de 2 términos: '
                 'u_t = −1.00 u·u_x + 0.10 u_xx (empinamiento de la ola más viscosidad). Cuando un '
                 'sensor con ruido (σ = 0.02) mide la ola, una regresión común propone una fórmula '
                 'sucia de 6 términos: u_t = +0.004(1) − 0.004(u) + 0.003(u_x) − 0.999(u·u_x) + '
                 '0.100(u_xx) + 0.005(u³). Ahora aplica la tijera STLSQ con umbral λ = 0.05: '
                 '¡borra todo número cuyo valor absoluto sea menor a 0.05! Al instante, 0.004, −0.004, 0.003 y 0.005 caen '
                 'a cero exacto, dejando solo −1.00 u·u_x y +0.10 u_xx. Pero cuidado: si subes la '
                 'tijera a λ = 0.10 o más, ¡cortarás por accidente la viscosidad real 0.10 '
                 'u_xx (SUBAJUSTE)!',
 'act1_dropcap_es': 'Imagina un sensor que mide una ola en un fluido, con un poco de ruido eléctrico en cada lectura. Un ajuste ordinario de esas lecturas devuelve una fórmula de seis términos. Dos son grandes, cercanos a −1.00 y 0.10. Cuatro son diminutos: 0.004, −0.004, 0.003 y 0.005. ¿Cuáles términos son la física y cuáles son solo ruido? Johannes Kepler enfrentó esa decisión a mano cuando buscó la ley más simple detrás de las observaciones de Marte de Tycho Brahe. En 2016, Steven Brunton, Joshua Proctor y J. Nathan Kutz construyeron un método a partir del supuesto de que las ecuaciones de muchos sistemas físicos tienen solo unos cuantos términos importantes. Su programa busca esos pocos términos y lleva el resto a cero. Los seis pesos de esta página se inventaron para el ejemplo; no se tomó ninguna medición.',
 'act1_body_es': 'Los flujos de descubrimiento abierto de EDPs combinan tres bibliotecas externas: '
                 'Dedalus (Burns et al. 2020, DOI 10.1103/PhysRevResearch.2.023068) para '
                 'trayectorias espectrales Chebyshev–Fourier de ondas de choque viscosas; PySINDy '
                 '(de Silva et al. 2020, DOI 10.21105/joss.02104) para Mínimos Cuadrados con '
                 'Umbral Secuencial (STLSQ) sobre una biblioteca de operadores candidatos Θ(u) = '
                 '[1, u, u_x, u·u_x, u_xx, u³]; y PySR de Miles Cranmer (arXiv:2305.01582) para '
                 'la regresión simbólica evolutiva que compara precisión con complejidad. El puntaje '
                 'por longitud de descripción de esta página, L_MDL = (N/2) ln(MSE) + λ_MDL C_tree, '
                 'es propio de la página, no de PySR. El banco de pruebas en Python sin '
                 'dependencias de este folio (bounties/bounty_p2_pysr_pysindy_pde_discovery.py) '
                 'no ejecuta esos paquetes externos; en su lugar evalúa un modelo sintético '
                 'autocontenido de 6 operadores (N = 200). Con ruido de sensor σ = 0.02 y umbral '
                 'λ = 0.05, el modelo anula los cuatro términos espurios y selecciona u_t = -1.00 '
                 'u·u_x + 0.10 u_xx con valor de modelo L_MDL = -1073.45 nats.',
 'act1_stakes_es': 'Los túneles de viento, las boyas oceánicas y los diagnósticos de laboratorio '
                   'registran campos densos de velocidad y presión mucho más rápido de lo que un '
                   'analista puede ajustar ecuaciones a mano. Una red de caja negra puede '
                   'interpolar esas series, pero sus pesos no dicen qué operadores físicos actúan '
                   'sobre el flujo ni si el modelo respeta la conservación fuera del rango de '
                   'entrenamiento. La identificación dispersa (PySINDy) y la regresión simbólica '
                   'evolutiva (PySR) buscan devolver ecuaciones compactas que un investigador '
                   'pueda revisar en papel. Esta página aísla solo los pasos sintéticos de poda y '
                   'longitud de descripción sobre seis pesos inventados.',
 'pullquote_es': 'En el modelo de esta página, un corte de 0.05 borra cuatro términos de ruido y conserva los dos reales.',
 'act1_title_es': 'Acto I — Seis términos en un ajuste, dos de ellos reales',
 'act2_intuition_es': 'En presencia de ruido de sensor σ, los mínimos cuadrados ordinarios '
                      'asignan pequeños pesos no nulos ξ_k ≈ σ·d_k a cada operador candidato de '
                      'la biblioteca [1, u, u_x, u·u_x, u_xx, u³], produciendo un polinomio '
                      'sobreajustado que se degrada fuera de la ventana de entrenamiento. STLSQ '
                      'anula todo coeficiente con |ξ_k| < λ = 0.05 y conserva el soporte '
                      'sobreviviente. En este banco sintético determinista, mientras la deriva '
                      'espuria máxima se mantenga debajo de λ (0.25 σ < λ, es decir σ < 0.20 en '
                      'λ = 0.05) y λ no supere el peso viscoso perturbado |0.10 − 0.02 σ| '
                      '(0.0996 en σ = 0.02), el soporte objetivo {u·u_x, u_xx} se recupera; '
                      'además, la curva sintética MDL favorece C_tree = 6 sobre C_tree = 11 '
                      'para σ ≥ 0.015 (debajo de σ ≈ 0.0144, el piso fijo 1.15 × 10^{-6} de '
                      'C_tree = 11 dispara una alerta de Pareto aunque el soporte STLSQ siga '
                      'limpio).',
 'act2_analogy_es': 'Piensa en una persona que poda un manzano al inicio de la primavera. Los '
                    'términos matemáticos candidatos son ramas que compiten por espacio. Solo dos '
                    'llevan el movimiento real del fluido: una rama inclinada que empuja las olas '
                    'hacia adelante (la advección no lineal u·u_x) y una rama amplia que suaviza '
                    'las crestas agudas (la difusión viscosa 0.10 u_xx). El viento de una tormenta '
                    'enredó ramitas secas y maleza en la copa: el ruido del sensor σ. Con unas '
                    'tijeras calibradas en el umbral λ, toda ramita más delgada cae a cero y '
                    'quedan las dos ramas principales. Dónde termina la analogía: STLSQ es '
                    'aritmética sobre columnas fijas, no el ojo de un jardinero. Si el operador '
                    'real falta en la biblioteca, si dos términos son colineales o si las '
                    'derivadas numéricas amplifican el ruido, la poda por sí sola no recupera la '
                    'ley.',
 'act2_plain_primer_es': 'Dos deslizadores controlan el banco de pruebas de abajo. El primero '
                         'ajusta la Amplitud de Ruido del Sensor σ de 0.00 a 0.25, sumando deriva '
                         'sintética a los seis pesos candidatos. En σ = 0.02 la deriva es '
                         'pequeña; cerca de 0.25 compite con la viscosidad real. El segundo '
                         'deslizador fija el Umbral de Corte de Dispersión STLSQ λ de 0.01 a 0.20 '
                         'y anula todo peso cuyo valor absoluto sea menor que λ. En σ = 0.02 y λ = 0.05, el corte elimina '
                         'los cuatro pesos de ruido y conserva ambos términos de Burgers. Si '
                         'subes λ a 0.10 o más en σ = 0.02, el corte elimina la viscosidad física '
                         '(SUBAJUSTE). Si subes σ a 0.22 con λ = 0.02 —o pulsas Counterfactual '
                         'Axiom-Knockout— se cuelan términos espurios como u³ (SOBREAJUSTE).',
 'act2_deepening_es': 'La mecánica matemática ilustrada por este banco vincula datos espectrales de fluidos (como los generados por Dedalus) con umbralizado disperso y selección de modelos por teoría de la información. En el arnés en Python sin conexión (bounties/bounty_p2_pysr_pysindy_pde_discovery.py), sin ejecutar Dedalus, PySINDy ni PySR directamente, la Etapa 1 fija la ecuación viscosa de Burgers u_t + u u_x = ν u_xx (ν = 0.10) sobre N = 200 puntos de muestra y modela pesos con deriva σ = 0.02 sobre Θ(u) = [1, u, u_x, u·u_x, u_xx, u³]: [0.0036, -0.0044, 0.0030, -0.9992, 0.0996, 0.0050]. STLSQ aplica el corte duro |ξ_k| < λ = 0.05, anulando los cuatro términos parásitos y contrayendo el soporte a {u·u_x, u_xx}. A continuación, el funcional de Longitud Mínima de Descripción L_MDL = (N/2) ln(MSE) + λ_MDL C_tree (λ_MDL = 0.45) evalúa C_tree ∈ {3, 6, 11}. En σ = 0.02, el MSE sintético cae unas 415 veces, de 8.80 × 10^{-3} en C_tree = 3 (L_MDL = -471.95 nats) a 2.12 × 10^{-5} en C_tree = 6 (sobre el piso sin ruido de 1.2 × 10^{-6}), con el puntaje más bajo en L_MDL = -1073.45 nats (-1073.4509 nats), por un margen estrecho frente al modelo cúbico sobreajustado C_tree = 11 (-1073.35 nats).',
 'act4_human_ai_es': 'El descubrimiento automatizado de ecuaciones divide el trabajo entre el '
                     'modelado físico y la búsqueda. Quienes investigan eligen los supuestos de '
                     'conservación, las condiciones de frontera y las bibliotecas de operadores '
                     'admisibles Θ(u). En flujos completos de investigación, Dedalus integra '
                     'campos espectrales de referencia, PySINDy ejecuta la regresión dispersa '
                     '(STLSQ) y PySR explora árboles simbólicos equilibrando error y complejidad. '
                     'Los algoritmos proponen candidatos, no leyes definitivas. Cada ecuación '
                     'devuelta se revisa por consistencia dimensional, simetrías físicas, '
                     'invariancia galileana y estabilidad fuera de muestra; además, el arnés de '
                     'esta página corre solo una prueba sintética de poda con seis términos, no '
                     'esos paquetes externos.',
 'act4_deepening_es': 'En la computación científica, un script de verificación que solo imprime '
                      'APROBADO sin controles negativos oculta regresiones algorítmicas. El arnés '
                      'en Python bounties/bounty_p2_pysr_pysindy_pde_discovery.py y su guía '
                      'SKILL.md ejecutan un banco sintético determinista con cero dependencias '
                      'externas (sin invocar Dedalus, PySINDy, PySR ni JAX-MD). En modo normal '
                      'evalúa σ = 0.02 y λ = 0.05, comprobando que STLSQ aísla el soporte '
                      '{u·u_x, u_xx} y que el criterio MDL selecciona C_tree = 6 con valor de '
                      'modelo L_MDL = -1073.4509 nats. Con --planted-defect pasa perturbaciones '
                      'contrafactuales por el mismo evaluador —ruido excesivo σ = 0.22 en λ = '
                      '0.05 para provocar SOBREAJUSTE y umbral elevado λ = 0.15 en σ = 0.02 para '
                      'provocar SUBAJUSTE— y devuelve código de salida distinto de cero cuando '
                      'ambos defectos fallan según lo esperado.',
 'sidenote_1_es': {'kicker': 'NOTA AL MARGEN B.05-A · DIAGRAMA DE FASE SOBREAJUSTE VS. SUBAJUSTE',
                   'body': 'Subir λ a 0.10 o más en σ = 0.02 borra el término viscoso ν u_xx '
                           '(subajuste), mientras que bajar λ a 0.01 con ruido alto σ = 0.15 deja '
                           'pasar términos espurios incluido u³ (sobreajuste). Debajo de σ ≈ '
                           '0.0144, STLSQ conserva el soporte limpio pero la curva sintética '
                           'C_tree = 11 domina el MDL.'},
 'sidenote_2_es': {'kicker': 'NOTA AL MARGEN B.05-B · FORMULACIÓN DÉBIL PARA RUIDO ALTO',
                   'body': 'Integrar Θ(u) contra funciones de prueba suaves de soporte compacto '
                           'φ(x,t) (Weak SINDy) evita derivar señales ruidosas directamente y '
                           'mejora la robustez bajo ruido elevado.'},
 'walkthrough_es': ['Comprueba el banco sintético canónico en σ = 0.02 y λ = 0.05: los términos '
                    "activos de la EDP son ['u*u_x', 'u_xx'] y el valor de modelo es L_MDL = "
                    '-1073.45 nats (APROBADO).',
                    'Sube el Umbral de Corte de Dispersión λ a 0.10 o más con σ = 0.02: '
                    'observa cómo se poda el término de difusión viscosa 0.10 u_xx, disparando una '
                    'alerta de SUBAJUSTE (UNDERFIT).',
                    'Sube el Ruido σ a 0.22 mientras bajas λ a 0.02 (o pulsa [⚡ Counterfactual '
                    'Axiom-Knockout]): observa cómo operadores espurios como u³ y u cruzan el '
                    'umbral, disparando una alerta de SOBREAJUSTE (OVERFIT).'],
 'steps_es': ['Etapa 1: Configuración de Referencia de Burgers Viscoso — Define la EDP viscosa de '
              'Burgers u_t + u u_x = ν u_xx (ν = 0.10) sobre N = 200 puntos de muestra (los '
              'solucionadores espectrales externos como Dedalus integran campos completos; el '
              'arnés sin conexión modela directamente los 6 pesos de operadores).',
              'Etapa 2: Ensamblaje de la Biblioteca de Operadores con Ruido — Construye Θ(u) = [1, '
              'u, u_x, u·u_x, u_xx, u³] con amplitud sintética de deriva σ = 0.02.',
              'Etapa 3: Umbralizado Duro STLSQ — Anula todos los términos con |ξ_k| < λ = 0.05, '
              'podando los pesos espurios [0.0036, -0.0044, 0.0030, 0.0050] a cero mientras '
              'conserva [-0.9992, 0.0996].',
              'Etapa 4: Selección de Pareto MDL — Evalúa L_MDL = (N/2) ln(MSE) + 0.45 C_tree sobre los niveles de complejidad C_tree ∈ {3, 6, 11}, seleccionando el puntaje más bajo, en C_tree = 6 (L_MDL = -1073.4509 nats en σ = 0.02, por un margen estrecho frente a -1073.35 en C_tree = 11).'],
 'rules_es': ['Invariante de Recuperación de Soporte Objetivo: STLSQ debe recuperar el soporte de '
              "dos términos ['u*u_x', 'u_xx'] con cero operadores falsos positivos y cero términos "
              'físicos falsos negativos.',
              'Cota de Supervivencia de Viscosidad (Prevención de Subajuste): El umbral de '
              'dispersión λ debe satisfacer λ ≤ |ν - 0.02 σ| = 0.0996 en σ = 0.02; fijar λ ≥ 0.10 '
              'poda el término de disipación viscosa ν u_xx.',
              'Cota de Rechazo de Ruido (Prevención de Sobreajuste): El umbral λ debe superar '
              'max_{k ∉ S} |σ · d_k| = 0.25 σ; cuando 0.25 σ ≥ λ (σ ≥ 4λ), se filtran términos '
              'espurios como u³ en la EDP descubierta.'],
 't0_t1_certified_es': ['Banco sintético autocontenido de poda STLSQ y Pareto MDL en '
                        'bounties/bounty_p2_pysr_pysindy_pde_discovery.py (tiempo de ejecución '
                        '< 0.05 s, con controles negativos --planted-defect; no ejecuta Dedalus, '
                        'PySINDy, PySR ni JAX-MD).',
                        'Referencias primarias cotejadas frente a Brunton, Proctor & Kutz (2016, '
                        'DOI 10.1073/pnas.1517384113), de Silva et al. (2020, DOI '
                        '10.21105/joss.02104), Burns et al. (2020, DOI '
                        '10.1103/PhysRevResearch.2.023068) y Cranmer (2023, arXiv:2305.01582).',
                        'Montado en vivo en la Portada, el Hub de Física y el Hub de Matemáticas '
                        'de Informatico.ai mediante '
                        'src/modules/physics-discovery-crucible.mjs.'],
 't2_t3_open_horizon_es': ['SRBench y Pista Abierta de PySR / PySINDy (referencia de código '
                           'abierto sin premio monetario): Extender el descubrimiento simbólico '
                           'automatizado a tensores de cierre turbulento 3D con simetrías de '
                           'conservación de energía verificadas en Lean 4.']}
