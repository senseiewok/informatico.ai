#!/usr/bin/env python3
"""Folio P.13 (PHYSICS): Neural Weather Surrogates, Spectral Blurring & Quasigeostrophic Conservation Drift."""
from __future__ import annotations

SLUG = 'p13'

PILLAR = 'physics'

_SCITE = {
    'doi': '10.1126/science.adi2336',
    'fetched_on': '2026-12-08',
    'citing_publications': 1690,
    'supporting': 20,
    'mentioning': 1668,
    'contrasting': 2,
    'retracted': False,
    'summary': (
        'Scite index entry [observed: Scite ML citation classification, accessed 2026-12-08] for Lam, '
        'Sanchez-Gonzalez, Willson, et al., "Learning skillful medium-range global weather forecasting" '
        '(Science 382(6677), 1416–1421, 2023, DOI 10.1126/science.adi2336): 20 supporting, 1,668 mentioning, '
        'and 2 contrasting classified citation statements, with zero retraction notices. These counts describe '
        'that Science article, not this folio\'s idealized 1.5-layer quasigeostrophic wave model.'
    ),
}

FOLIO = {
    'folio_id': 'P.13',
    'slug': 'p13',
    'pillar': 'physics',
    'category_code': 'P',
    'parent_folios': ['P.07', 'P.12', 'M.09'],
    'lineage_mode': (
        'CONTINUATION · Continues P.12 Boltzmann–Navier–Stokes Limits, P.07 Aerodynamic Vortices & '
        'M.09 Continuum Transport into Neural Weather Surrogates & Conservation Guards'
    ),
    'title': (
        'Neural Weather Surrogates and Conservation Drift: Fast Autoregressive Storm Rollouts, '
        'Spectral Blurring, and Dual Energy–Enstrophy Guards'
    ),
    'subtitle': (
        'Examining how learned weather models such as GraphCast (Lam et al. 2023, DOI 10.1126/science.adi2336) '
        'and hybrid dynamical cores such as NeuralGCM (Kochkov et al. 2024, DOI 10.1038/s41586-024-07744-y) '
        'trade grid speed against long-horizon drift, illustrated on a dual-checked 1.5-layer quasigeostrophic '
        'storm-packet model.'
    ),
    'date_published': '2026-12-08',
    'date_redated': '2026-12-08',
    'current_edition': 'REV 1.0',
    'status_badge': 'NEURAL SURROGATE DRIFT · REV 1.0',
    'primary_kernel': 'skills/physics/p13/verify_p13_neural_weather_surrogate.py',
    'governing_law': (
        'ω_k = k U_* − β_* k / (k² + k_d²) · E = Σ |q_k|² / (k² + k_d²) · Z = Σ |q_k|² · '
        'g_CN(k, Δt) = (1 − i ω_k Δt / 2) / (1 + i ω_k Δt / 2)'
    ),
    'governing_law_latex': r"\omega_k = k U_* - \frac{\beta_* k}{k^2 + k_d^2}, \\ E = \sum \frac{|q_k|^2}{k^2 + k_d^2}, \quad Z = \sum |q_k|^2, \\ g_{\mathrm{CN}}(k, \Delta t) = \frac{1 - i\,\omega_k \Delta t / 2}{1 + i\,\omega_k \Delta t / 2}",
    'colophon': {
        'identifier': 'P.13 · Neural Weather Surrogates & Conservation Drift · DOI 10.1126/science.adi2336 · REV 1.0',
        'kernels': (
            '1.5-Layer QG Potential Vorticity Dispersion · Unitary Cayley Core vs. Physical-Space DFT+RK4 · '
            'Dual Energy–Enstrophy Guard & Energy-Only Rescaling Trap'
        ),
        'benchmarks': (
            'Model values (1D linear QG channel, T = 10.0 d, 40 × 6 h steps, β_s = 0.35): '
            'Classical & Hybrid E/E_0 = 1.000, Z/Z_0 = 1.000 (< 1e-12 Cayley, < 1e-9 RK4) · '
            'Unconstrained surrogate E/E_0 = 0.859, Z/Z_0 = 0.715, fine Z (k=4..8) = 0.131, '
            'NRMSE = 0.428, crest lag = 773 km · Energy-only rescale E/E_0 = 1.000 yet Z/Z_0 = 0.833'
        ),
        'bridge': (
            'Continues P.12/P.07/M.09 · Idealized 1D QG pedagogy alongside published 3D global weather papers, '
            'not an operational forecast tool'
        ),
    },
    'sliders': [
        {
            'label': 'Rollout Horizon (Lead Time)',
            'min': 1.0,
            'max': 15.0,
            'step': 0.5,
            'value': 10.0,
            'unit': ' days',
        },
        {
            'label': 'Surrogate Spectral Blur / Drift Coupling',
            'min': 0.0,
            'max': 1.0,
            'step': 0.05,
            'value': 0.35,
            'unit': ' β_s',
        },
    ],
    'steps': [
        (
            'Stage 1 (SINGLE RESULT · Published Fast Global Surrogates): Traditional numerical weather prediction '
            'marches fluid equations across global grids for hours on supercomputers. Trained on historical ERA5 '
            'reanalysis (Hersbach et al. 2020, DOI 10.1002/qj.3803), GraphCast (Lam et al. 2023, DOI '
            '10.1126/science.adi2336) generates a 10-day global forecast at 0.25-degree resolution in 6-hour '
            'autoregressive steps in under 1 minute on a single TPU and outperforms ECMWF HRES on 90% of 1,380 '
            'ERA5 verification targets. Pangu-Weather (Bi et al. 2023, DOI 10.1038/s41586-023-06185-3) uses '
            'hierarchical temporal steps to limit compounding rollout error.'
        ),
        (
            'Stage 2 (DERIVED · 1.5-Layer Quasigeostrophic Potential Vorticity Core): To inspect conservation drift '
            'cleanly without a black box, we build a pedagogical 1.5-layer quasigeostrophic channel of length scale '
            'L_0 = 4.5 × 10⁶ m, westerly jet U_0 = 15.0 m/s, planetary gradient β_phys = 1.6 × 10⁻¹¹ m⁻¹ s⁻¹, and '
            'Rossby deformation scale L_d = 1.5 × 10⁶ m (k_d = 3.0). Each potential vorticity mode q_k = −(k² + k_d²) ψ_k '
            'obeys ω_k = k U_* − β_* k / (k² + k_d²): planetary modes k = 1..3 retrograde westward (ω_2 = −0.381 rad/day) '
            'while storm modes k = 4..8 march eastward (ω_5 = +0.525 rad/day). The unitary Cayley step |g_CN| = 1 holds '
            'both total energy E = Σ |q_k|²/(k² + k_d²) and potential enstrophy Z = Σ |q_k|² within 10⁻¹² over 10 days, '
            'cross-checked within 10⁻⁹ by an independent 32-point physical-space DFT + RK4 solver.'
        ),
        (
            'Stage 3 (MODEL VALUE & BOUND · Autoregressive Blur, Drift, and the Energy-Only Rescaling Trap): '
            'In our hand-parameterized pedagogical surrogate (not fitted to GraphCast weights), each 6-hour step '
            'combines mean-squared-error smoothing (−γ_2 k²), biharmonic scale-selective hyperdiffusion (−γ_4 k⁴), '
            'low-mode secular drift (+ε_drift), and a small phase bias. At T = 10.0 days (40 steps, β_s = 0.35), '
            'total energy drops to E/E_0 = 0.859, potential enstrophy drops to Z/Z_0 = 0.715, fine-scale storm enstrophy '
            '(k = 4..8) falls to 0.131, peak amplitude falls to 55.6%, and the storm crest lags by 773 km. Crucially, '
            'applying naive global energy rescaling restores E/E_0 = 1.000 yet still leaves enstrophy depleted at '
            'Z/Z_0 = 0.833: global energy conservation is necessary, not sufficient, to keep storm peaks sharp.'
        ),
        (
            'Stage 4 (SINGLE RESULT & CONJECTURE · Differentiable Dynamical-Core Hybrids & Open Limits): '
            'NeuralGCM (Kochkov et al. 2024, DOI 10.1038/s41586-024-07744-y) pairs a differentiable spectral '
            'dynamical core for resolved flow with neural subgrid physics for clouds and radiation, reporting stable '
            'multi-decade climate trajectories under prescribed sea surface temperatures. In our 1D QG benchmark, '
            'keeping resolved waves inside the unitary dynamical core holds both E/E_0 = 1.000 and Z/Z_0 = 1.000. '
            'CONJECTURE / OPEN BOUNDARY: This linear 1D channel excludes 3D nonlinear triad cascades, baroclinic '
            'instability, and moist convection; transferring dual invariants into operational multi-decade climate '
            'forecasting remains an active research frontier.'
        ),
    ],
    'readouts': [
        {'label': 'Surrogate E/E₀ & Z/Z₀ (10 d)', 'value': 'E/E₀ = 0.859 · Z/Z₀ = 0.715 (MODEL VALUE)'},
        {'label': 'Energy-Only Trap & NRMSE', 'value': 'E-only Z/Z₀ = 0.833 · NRMSE = 0.428'},
        {'label': 'Classical & Hybrid Core', 'value': 'Classical & Hybrid: E/E₀ = 1.000 · Z/Z₀ = 1.000'},
        {'label': 'Dual Conservation Guard', 'value': 'SURROGATE CONSERVATION DRIFT (HYBRID GUARD NEEDED)'},
    ],
    'spec_plate': {
        'division': 'GEOPHYSICAL FLUID DYNAMICS / NEURAL WEATHER SURROGATES / CONSERVATION GUARDS',
        'title': '1.5-Layer QG Potential Vorticity Dispersion, Autoregressive Blurring & Dual E–Z Invariants',
        'body': (
            'Pairs published medium-range neural weather benchmarks (GraphCast DOI 10.1126/science.adi2336, '
            'Pangu-Weather DOI 10.1038/s41586-023-06185-3, NeuralGCM DOI 10.1038/s41586-024-07744-y, ERA5 '
            'DOI 10.1002/qj.3803) with a dual-method offline 1.5-layer QG Rossby storm-packet benchmark '
            '(unitary Cayley spectral core cross-checked against physical-space 32-point DFT + RK4).'
        ),
        'meta': (
            'Lam 2023 DOI 10.1126/science.adi2336 · Kochkov 2024 DOI 10.1038/s41586-024-07744-y · '
            'Bi 2023 DOI 10.1038/s41586-023-06185-3 · Hersbach 2020 DOI 10.1002/qj.3803'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE P.13-A · THE DOUBLE-PENALTY BLUR & ENERGY-ONLY RESCALING TRAP',
        'body': (
            'When a deterministic forecast trained with mean-squared error faces an uncertain storm track, predicting '
            'a sharp cyclone in slightly the wrong town incurs two penalties: a false alarm where predicted and a miss '
            'where the storm actually lands. Averaging over possibilities lowers squared error by smearing the peak. '
            'Simply rescaling global energy back to 100% hides that blur: in our 10-day model, E/E_0 returns to 1.000 '
            'while potential enstrophy Z/Z_0 stays stuck at 0.833.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE P.13-B · LINEAR 1D PEDAGOGY VS. 3D NONLINEAR ATMOSPHERES',
        'body': (
            'In this linear 1.5-layer QG channel, Fourier modes k = 1..8 evolve independently, so any unitary step '
            'preserves each |q_k|² individually. Real three-dimensional weather involves nonlinear triad energy and '
            'enstrophy cascades, baroclinic instability, topography, and moist convection. The toy model isolates the '
            'bookkeeping difference between E and Z; it is not a replacement for 3D atmospheric verification.'
        ),
    },
    'skill': {
        'filename': 'neural-weather-surrogate-drift-SKILL.md',
        'name': 'neural-weather-surrogate-drift',
        'description': (
            'Offline 1.5-layer quasigeostrophic Rossby storm-packet verifier comparing a unitary Cayley spectral '
            'core against an independent physical-space DFT+RK4 integrator and a pedagogical autoregressive surrogate '
            'with k^2 blur, k^4 hyperdiffusion, secular drift, and energy-only rescaling traps.'
        ),
        'rules': [
            'Check both total QG energy E = sum |q_k|^2/(k^2 + k_d^2) and potential enstrophy Z = sum |q_k|^2; reject any surrogate gate that checks global energy without tracking enstrophy.',
            'Cross-check unitary spectral rollouts against an independent physical-space RK4 integrator with zero shared solver code within tolerance 1e-6.',
            'Keep published 3D global ML weather benchmarks (DOI 10.1126/science.adi2336, DOI 10.1038/s41586-024-07744-y) explicitly separated from idealized 1D QG model values.',
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-12-08',
            'summary': (
                'REV 1.0 (Published 2026-12-08): Volume VII Physics Folio P.13 built from the approved '
                'ai_discovery queue topic neural-weather-surrogate-drift, pre-registered with skills/physics/p13/done.md '
                'and ledger.json before prose, pairing verified primary citations (GraphCast, NeuralGCM, Pangu-Weather, '
                'ERA5) with a dual-method 1.5-layer QG conservation verifier and split-screen interactive playground.'
            ),
            'opus': (
                'Cross-model check (cloud + local ornith-1.5:35b): upgraded vorticity '
                'formulation to 1.5-layer QG potential vorticity q_k = -(k^2+k_d^2) psi_k, added k^4 hyperdiffusion '
                'and 1,000-step high-k stress test, and added the energy-only rescaling planted defect.'
            ),
        },
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '20 MIN READ',
    'word_count': '3,850 WORDS',
    'scite': _SCITE,
}

LONGFORM_DATA = {
    'reading_time': '20 MIN READ',
    'word_count': '3,850 WORDS',
    'parent_folios': ['P.07', 'P.12', 'M.09'],
    'lineage_mode': (
        'CONTINUATION · Continues P.12 Boltzmann–Navier–Stokes Limits, P.07 Aerodynamic Vortices & '
        'M.09 Continuum Transport into Neural Weather Surrogates & Conservation Guards'
    ),
    'scite': _SCITE,
    'act1_title': (
        'Act I — Human Stakes & Speed vs. Drift: When a One-Minute Global Forecast Meets Forty Chained Steps'
    ),
    'act1_dropcap': (
        'Remi Lam and colleagues at Google DeepMind trained a graph neural network on forty years of global '
        'weather records and produced a ten-day global forecast in under one minute on a single accelerator chip. '
        'Traditional weather centers run massive supercomputers for hours to step fluid equations across millions '
        'of grid cells before issuing storm warnings. That speed gap raised an urgent physical question for '
        'forecasters, wind engineers, and climate modelers alike. When an artificial intelligence model replaces '
        'explicit fluid equations with learned six-hour jumps, it can race through preliminary storm and wind '
        'sweeps thousands of times faster. Yet feeding each predicted sky back in as the next starting point lets '
        'tiny mistakes compound step by step. Over days or weeks, sharp cyclone cores can blur into pale smudges, '
        'landfall timing can slip, and total atmospheric energy can quietly drift away from physical balance.'
    ),
    'act1_body': (
        'Why does an autoregressive weather surrogate feel almost magical over forty-eight hours and yet require '
        'careful physical scrutiny over ten days or a decade? Classical numerical weather prediction integrates '
        'conservation equations for mass, momentum, heat, and moisture across spherical grids at minute-scale time '
        'steps. That fidelity carries a heavy compute cost. Trained on decades of ERA5 reanalysis records '
        '(Hersbach et al. 2020, DOI 10.1002/qj.3803), data-driven models such as Pangu-Weather (Bi et al. 2023, '
        'DOI 10.1038/s41586-023-06185-3) and GraphCast (Lam et al. 2023, DOI 10.1126/science.adi2336) replace '
        'short physical sub-steps with learned multi-hour transitions. In their Science study, Lam and collaborators '
        'report that GraphCast generates a 10-day global 0.25-degree forecast in under 1 minute on a single TPU '
        'and outperforms ECMWF\'s operational deterministic forecast (HRES) on 90% of 1,380 ERA5 verification '
        'targets. Yet purely data-driven models optimize statistical error metrics rather than discrete fluid '
        'invariants, motivating hybrid dynamical cores like NeuralGCM (Kochkov et al. 2024, '
        'DOI 10.1038/s41586-024-07744-y) that keep a differentiable fluid solver inside the loop.'
    ),
    'pullquote': (
        '"A fast neural rollout can outperform a classical grid on medium-range targets while quietly trading '
        'away fine-scale vorticity; checking global energy without potential enstrophy hides the blur."'
    ),
    'chronology': [
        (
            '2020 · ERA5 Archive',
            'Hans Hersbach and collaborators at ECMWF document the ERA5 hourly global atmospheric reanalysis '
            '(DOI 10.1002/qj.3803), assembling decades of assimilated weather fields that later serve as the '
            'training and verification foundation for machine-learning weather models.'
        ),
        (
            '2023 · Pangu-Weather',
            'Kaifeng Bi and colleagues publish Pangu-Weather in Nature (DOI 10.1038/s41586-023-06185-3), '
            'introducing three-dimensional Earth-specific neural blocks and hierarchical time-step aggregation '
            'to reduce cumulative autoregressive rollout error.'
        ),
        (
            '2023 · GraphCast',
            'Remi Lam and collaborators publish GraphCast in Science (DOI 10.1126/science.adi2336), reporting '
            'ten-day global 0.25-degree forecasts in under one minute on a single TPU and higher skill than '
            'ECMWF HRES on 90% of 1,380 ERA5 verification targets.'
        ),
        (
            '2024 · NeuralGCM',
            'Dmitrii Kochkov, Stephan Hoyer, and colleagues publish NeuralGCM in Nature '
            '(DOI 10.1038/s41586-024-07744-y), coupling a differentiable spectral fluid core with learned '
            'subgrid physics to avoid severe multi-decade climate drift under prescribed ocean temperatures.'
        ),
    ],
    'act2_title': (
        'Act II — Physical Intuition: Why Global Energy Conservation Can Still Hide a Blurred Storm'
    ),
    'act2_analogy': (
        'Picture a spinning lazy Susan holding a shallow glass dish of chilled water marked with crisp rings of '
        'dark ink. A classical fluid solver measures every swirl with a fine ruler before nudging the dish forward '
        'a quarter turn, keeping the total ink and every sharp spiral intact. Now picture a fast sketchbook artist '
        'who glances at the dish, draws how it will look six hours later from memory, and then copies their own '
        'previous sketch forty times in a row. Each rapid sketch looks convincing at first, yet tiny hand tremors '
        'gradually soften the tight ink spirals into a broad pale wash and nudge the storm crest off mark. '
        'Where this analogy stops: a real three-dimensional atmosphere exchanges heat with oceans, forms clouds, '
        'and transfers energy nonlinearly across eddies of every size, whereas our dish and one-dimensional wave '
        'channel hold only dry, linear swirling waves.'
    ),
    'act2_plain_primer': (
        'Two physical controls govern the comparison in our interactive workbench below. The first slider, '
        'Rollout Horizon (Lead Time), counts how many six-hour forecast steps we chain together, from a short '
        'one-day outlook through a ten-day medium-range window out to fifteen days. Even a tiny error per step '
        'compounds exponentially as that chain grows longer. The second slider, Surrogate Spectral Blur / Drift '
        'Coupling, dials how strongly the unconstrained surrogate smooths sharp small-scale eddies and drifts in '
        'amplitude and wave speed during each six-hour leap. Setting it to zero recovers the inviscid fluid '
        'reference; turning it up exposes how quickly fine storm peaks wash out and how naive energy rescaling '
        'can mask that damage while leaving sharp vorticity depleted.'
    ),
    'act2_intuition': (
        'Why does a fast neural surrogate stay remarkably sharp for two or three days and then start losing '
        'storm intensity or drifting over longer rollouts? Every atmospheric flow obeys conservation laws that '
        'weigh large planetary waves and compact cyclones differently. In our 1.5-layer quasigeostrophic channel '
        '(DERIVED), total energy E = Σ |q_k|² / (k² + k_d²) weights broad planetary waves heavily because of the '
        'denominator k² + k_d², whereas potential enstrophy Z = Σ |q_k|² weights sharp fine-scale storm modes '
        'k = 4..8 on equal footing with planetary waves. Consequently, a surrogate that blurs high wavenumbers '
        'destroys potential enstrophy far faster than it changes global energy—and rescaling total energy back '
        'to 100% still leaves enstrophy and peak storm amplitude severely depleted.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Split-Screen Lead Time Sweep): In the playground above, press Roll Out or drag Lead '
            'Time from Day 1 to Day 15 while keeping Unconstrained selected. Watch the classical fluid crest stay '
            'crisp at E/E₀ = 100.0% and Z/Z₀ = 100.0% while the surrogate crest softens and drifts.'
        ),
        (
            'Experiment 2 (The Energy-Only Rescaling Trap): Switch the playground toggle to Energy-Only at Day 10 '
            'with β_s = 0.35. Notice that E/E₀ snaps right back to 100.0%, yet potential enstrophy Z/Z₀ stays '
            'stuck near 83.3% and the storm peak stays blurred—demonstrating why global energy conservation is '
            'necessary but not sufficient.'
        ),
        (
            'Experiment 3 (Physics-Checked Hybrid & Deep Lab): Toggle Physics-Checked to lock resolved wave modes '
            'inside the unitary dynamical core, then open the Deep Lab drawer to inspect the live E/E₀, Z/Z₀, and '
            'NRMSE bars alongside our dual-method Python verification scripts.'
        ),
    ],
    'act4_title': (
        'Act IV — Practical Use & Honest Limits: Fast Wind & Microclimate Sweeps With Physics in the Loop'
    ),
    'act4_human_ai': (
        'Fast neural surrogates are already reshaping how researchers explore atmospheric scenarios, provided '
        'conservation diagnostics ride alongside them. In preliminary wind-resource mapping, microclimate sweeps, '
        'or large storm-track ensembles, running hundreds of trial rollouts in minutes lets engineers identify '
        'which weather regimes deserve expensive high-resolution grid simulations. Kochkov et al. (2024, '
        'DOI 10.1038/s41586-024-07744-y) show with NeuralGCM that combining a differentiable spectral dynamical '
        'core with neural subgrid physics keeps multi-decade climate trajectories stable under prescribed ocean '
        'temperatures. Our open-source verifier and claim ledger keep the epistemic boundary explicit: published '
        'global benchmarks belong to their original Science and Nature studies, whereas our 1.5-layer QG channel '
        'is a transparent pedagogical sandbox for auditing conservation drift.'
    ),
    'cf_bridge': (
        'Cross-Disciplinary Transfer: Fast neural surrogates paired with explicit conservation checks mirror '
        'reduced-order transport modeling across continuum mechanics—whether screening urban wind canyons, '
        'coastal storm-surge ensembles, or multiscale advection–diffusion channels—where speed is valuable only '
        'when physical invariants remain auditable at every step.'
    ),
    'sources': [
        'Lam, R., Sanchez-Gonzalez, A., Willson, M., Wirnsberger, P., Fortunato, M., Alet, F., et al. (2023). '
        'Learning skillful medium-range global weather forecasting. Science, 382(6677), 1416–1421. '
        'DOI: 10.1126/science.adi2336.',
        'Kochkov, D., Yuval, J., Langmore, I., Norgaard, O., Smith, J., Mooers, G., et al. (2024). '
        'Neural general circulation models for weather and climate. Nature, 632, 1060–1066. '
        'DOI: 10.1038/s41586-024-07744-y.',
        'Bi, K., Xie, L., Zhang, H., Chen, X., Gu, X., & Tian, Q. (2023). '
        'Accurate medium-range global weather forecasting with 3D neural networks. Nature, 619, 533–538. '
        'DOI: 10.1038/s41586-023-06185-3.',
        'Hersbach, H., Bell, B., Berrisford, P., Hirahara, S., Horányi, A., Muñoz-Sabater, J., et al. (2020). '
        'The ERA5 global reanalysis. Quarterly Journal of the Royal Meteorological Society, 146(730), 1999–2049. '
        'DOI: 10.1002/qj.3803.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" '
        'aria-label="1.5-Layer QG Storm Rollout Comparison: Classical Unitary Core vs. Neural Surrogate Blur and Energy-Only Rescaling Trap">\n'
        '            <line x1="35" y1="186" x2="645" y2="186" stroke="currentColor" stroke-opacity="0.28"/>\n'
        '            <text x="40" y="22" font-size="10.5" font-weight="600" fill="currentColor">'
        '1.5-Layer QG Potential Vorticity · Classical vs. Surrogate Conservation (Day 10, β_s = 0.35)</text>\n'
        '            <path d="M 42 124 Q 95 122 138 118 Q 168 42 188 124 Q 214 148 252 122 Q 290 116 320 124" '
        'fill="none" stroke="var(--tp-prussian)" stroke-width="2.8"/>\n'
        '            <path d="M 42 124 Q 108 121 155 112 Q 198 78 228 122 Q 258 134 320 124" '
        'fill="none" stroke="var(--tp-minium)" stroke-width="2.4" stroke-dasharray="6,3"/>\n'
        '            <text x="42" y="164" font-size="9.5" fill="var(--tp-prussian)">Solid: Classical Cayley Core (E/E₀ = 1.000, Z/Z₀ = 1.000)</text>\n'
        '            <text x="42" y="178" font-size="9.5" fill="var(--tp-minium)">Dashed: Blurred Surrogate (55.6% peak, 773 km lag)</text>\n'
        '            <line x1="348" y1="32" x2="348" y2="186" stroke="currentColor" stroke-opacity="0.22"/>\n'
        '            <text x="366" y="48" font-size="9.5" font-weight="600" fill="currentColor">Surrogate Energy E/E₀</text>\n'
        '            <rect x="366" y="54" width="180" height="12" rx="4" fill="currentColor" fill-opacity="0.12"/>\n'
        '            <rect id="p13-svg-bar-e" data-reactive="1" x="366" y="54" width="155" height="12" rx="4" fill="var(--tp-prussian)"/>\n'
        '            <text x="366" y="90" font-size="9.5" font-weight="600" fill="currentColor">Surrogate Enstrophy Z/Z₀</text>\n'
        '            <rect x="366" y="96" width="180" height="12" rx="4" fill="currentColor" fill-opacity="0.12"/>\n'
        '            <rect id="p13-svg-bar-z" data-reactive="1" x="366" y="96" width="129" height="12" rx="4" fill="var(--tp-minium)"/>\n'
        '            <text x="366" y="132" font-size="9.5" font-weight="600" fill="currentColor">Energy-Only Rescale Z/Z₀ (Trap)</text>\n'
        '            <rect x="366" y="138" width="180" height="12" rx="4" fill="currentColor" fill-opacity="0.12"/>\n'
        '            <rect id="p13-svg-bar-eonly" data-reactive="1" x="366" y="138" width="150" height="12" rx="4" fill="var(--tp-sienna)"/>\n'
        '            <line x1="546" y1="42" x2="546" y2="158" stroke="var(--tp-verdigris)" stroke-width="1.5" stroke-dasharray="3,2"/>\n'
        '            <text x="552" y="106" font-size="9" fill="var(--tp-verdigris)">1.000 Ref</text>\n'
        '            <text id="p13-svg-status" x="40" y="206" font-size="9.8" fill="var(--tp-verdigris)">'
        'Day 10.0 · β_s=0.35 · Surrogate E/E₀=0.859, Z/Z₀=0.715 · E-only Z/Z₀=0.833</text>\n'
        '          </svg>'
    ),
    'act1_plain_bridge': (
        'In plain words, classic weather software works like a strict accountant. Every few minutes of simulated '
        'time, it checks that air mass, momentum, and energy balance across a global grid. That careful math '
        'takes supercomputers hours. A learned weather surrogate, such as GraphCast or Pangu-Weather, takes a '
        'shortcut. Trained on historical weather archives like the European Reanalysis version five (ERA5), it '
        'leaps six hours ahead in one neural pass. That leap can be fast and accurate for several days. The catch '
        'appears when you chain dozens of leaps together. Unsure of a storm\'s precise path, a model trained on '
        'average error tends to smear sharp wind peaks flat. Even worse, a tiny bias in every leap can make '
        'long-range energy drift. Pairing fast neural steps with a physical core helps keep both speed and balance.'
    ),
    'act1_stakes': (
        'Speed matters most when engineers and planners must explore many possible weather scenarios rather than '
        'one single forecast. A coastal wind-farm designer, a microclimate architect testing urban heat corridors, '
        'or an emergency planner tracking an ensemble of storm paths benefits enormously from running hundreds of '
        'trial rollouts in minutes instead of days. Yet fast answers are useful only if the reader knows when '
        'they remain physically faithful. In GraphCast (Lam et al. 2023, DOI 10.1126/science.adi2336), the authors '
        'report that their 0.25-degree autoregressive graph network outperforms ECMWF\'s operational deterministic '
        'system on 90% of 1,380 ERA5 verification targets out to ten days. At longer climate timescales, however, '
        'purely data-driven rollouts can drift or blow up unless physical dynamics stay in the loop, motivating '
        'hybrid architectures such as NeuralGCM (Kochkov et al. 2024, DOI 10.1038/s41586-024-07744-y).'
    ),
    'distill_diagram': {
        'analogy_title': 'Sketching a Spinning Ink Dish Forty Times',
        'analogy_sub': 'Each fast sketch softens fine vortex rings unless physics checks both energy and sharpness',
        'force_a_title': 'Rollout Horizon (Lead Time)',
        'force_a_sub': 'Chains 6-hour autoregressive steps from Day 1 through Day 15',
        'force_b_title': 'Surrogate Blur / Drift Coupling β_s',
        'force_b_sub': 'Controls high-k MSE smoothing, hyperdiffusion, and phase-speed lag',
        'threshold_title': 'Dual Energy + Enstrophy Guard (E/E₀ & Z/Z₀)',
        'threshold_pass': 'Physics-checked hybrid core preserves both E/E₀ = 1.000 and Z/Z₀ = 1.000',
        'threshold_fail': 'Unconstrained blur (or energy-only rescale) depletes enstrophy Z/Z₀ and shifts storm crests',
    },
    'act2_deepening': (
        'To separate mathematical derivations from published empirical results, we tag every step with its '
        'epistemic status. [SINGLE RESULT] Lam et al. (2023, DOI 10.1126/science.adi2336) report that GraphCast '
        'steps a 0.25-degree global atmospheric state forward in 6-hour increments, finishing a 10-day forecast '
        'in under 1 minute on one TPU and outperforming ECMWF HRES on 90% of 1,380 ERA5 verification targets. '
        '[DERIVED] On our idealized mid-latitude 1.5-layer quasigeostrophic channel (length scale L_0 = 4.5 × 10⁶ m, '
        'background westerly jet U_0 = 15.0 m/s giving U_* = 0.288 rad/day, planetary vorticity gradient '
        'β_phys = 1.6 × 10⁻¹¹ m⁻¹ s⁻¹ giving β_* = 6.2208 rad/day, and Rossby deformation radius L_d = 1.5 × 10⁶ m '
        'giving k_d = 3.0), potential vorticity q_k = −(k² + k_d²) ψ_k satisfies the dispersion relation '
        'ω_k = k U_* − β_* k / (k² + k_d²) across modes k = 1..8. Planetary modes k = 1..3 retrograde westward '
        '(ω_2 = −0.381046 rad/day) while synoptic storm modes k = 4..8 move eastward (ω_5 = +0.525176 rad/day). '
        'Stepping each mode by the unitary Cayley multiplier g_CN(k, Δt) = (1 − i ω_k Δt / 2)/(1 + i ω_k Δt / 2) '
        'satisfies |g_CN| = 1 identically, conserving E = Σ |q_k|²/(k² + k_d²) and Z = Σ |q_k|² within 10⁻¹² '
        '(cross-checked within 10⁻⁹ by an independent 32-point physical-space DFT + RK4 solver with zero shared '
        'code). [MODEL VALUE] Introducing a pedagogical surrogate step with 2nd-order MSE blur (−0.010 β_s k²), '
        '4th-order biharmonic hyperdiffusion (−0.00025 β_s k⁴), secular drift (+0.025 β_s), and phase lag '
        '(0.032 β_s k) yields at T = 10.0 days and β_s = 0.35: E/E_0 = 0.858725, Z/Z_0 = 0.714907, fine-scale '
        'storm enstrophy (k = 4..8) = 0.131361, NRMSE = 0.428465, peak ratio = 0.556, and crest lag = 773.1 km. '
        '[BOUND] Applying naive global energy rescaling q_k ← q_k √(E_0/E) forces E/E_0 = 1.000000 while leaving '
        'Z/Z_0 = 0.832521—a planted defect that our verifier rejects because global energy conservation without '
        'enstrophy tracking masks storm-core washout. A 1,000-step (250-day) stress test further verifies that '
        'correct damping drives the fine-scale tail (k = 4..8) below 10⁻¹⁰ whereas a sign-flipped hyperdiffusion blows up past 10⁶.'
    ),
    'act4_deepening': (
        'For fluid modelers, wind-energy planners, and microclimate engineers, the practical lesson is architectural '
        'rather than binary. Purely learned surrogates excel at rapid preliminary sweeps—screening hundreds of '
        'regional wind regimes or initial storm perturbations in minutes rather than waiting hours for a full '
        'grid run. Yet every sweep should stay coupled to physical conservation checks. [SINGLE RESULT] Kochkov et al. '
        '(2024, DOI 10.1038/s41586-024-07744-y) report that NeuralGCM retains a differentiable spectral dynamical '
        'core for resolved fluid motion while delegating unresolved subgrid physics to neural networks, avoiding '
        'severe climate drift across multi-decade simulations under prescribed sea surface temperatures. '
        '[CONJECTURE] Extending dual energy–enstrophy diagnostics from our linear 1.5-layer QG pedagogical model '
        'to forced-dissipative three-dimensional moist atmospheres—where nonlinear triad cascades, baroclinic '
        'instability, and latent heat release continually transfer energy across scales—remains an open challenge. '
        'We do not claim this 1D linear toy predicts operational hurricane tracks or validates any 3D GCM; its '
        'role is to make the mechanics of spectral blur, phase drift, and dual-invariant checking transparent and '
        'falsifiable in open code.'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Sunlit rotating glass and aluminum fluid annulus tank on limestone, with blue and teal dye '
        'curling into sharp vortices.'
    ),
    'caption': (
        'Conceptual Vision Plate P.13-V (Imagining What It Would Look Like) · AI-generated illustration of a '
        'sunlit rotating glass and aluminum laboratory annulus tank with Prussian-blue and teal dye swirling '
        'into sharp Rossby vortices and softly diffusing outer filaments: a loose picture of vortex sharpening '
        'versus spectral blur. It is not a laboratory flow measurement or an operational forecast.'
    ),
}

DISPATCH = {
    'kicker': 'FRONTIER AI & ATMOSPHERIC PHYSICS DISPATCH · NEURAL SURROGATES & CONSERVATION GUARDS (REV 1.0)',
    'headline': 'From GraphCast to NeuralGCM: Why Fast Weather Rollouts Still Need Physical Conservation Checks',
    'body': (
        'Lam et al. (2023, DOI 10.1126/science.adi2336) showed that a graph neural network trained on ERA5 '
        '(DOI 10.1002/qj.3803) can produce ten-day global forecasts in under one minute, while Kochkov et al. '
        '(2024, DOI 10.1038/s41586-024-07744-y) showed that pairing learned subgrid physics with a differentiable '
        'spectral dynamical core curbs multi-decade drift. Our 1.5-layer QG verifier isolates why tracking both '
        'energy E and potential enstrophy Z catches storm-core smoothing that global energy rescaling hides.'
    ),
}

META_3D = (
    '1.5-Layer Quasigeostrophic Potential Vorticity Rollout & Enstrophy Conservation Manifold',
    'X: Rollout Lead Time (Days) · Z: Surrogate Blur/Drift β_s · Y: Energy E/E₀ & Enstrophy Z/Z₀',
)

ES_TRANSLATION = {
    'title_es': (
        'Sustitutos Neuronales del Tiempo Atmosférico y Deriva de Conservación: Despliegues Rápidos de Tormentas, '
        'Desenfoque Espectral y Controles Duales de Energía y Enstrofía'
    ),
    'subtitle_es': (
        'Cómo los modelos neuronales de pronóstico como GraphCast (Lam et al. 2023, DOI 10.1126/science.adi2336) '
        'y los núcleos híbridos como NeuralGCM (Kochkov et al. 2024, DOI 10.1038/s41586-024-07744-y) equilibran '
        'velocidad y estabilidad física, analizado en un modelo cuasigeostrófico de 1.5 capas.'
    ),
    'why_es': (
        'Un modelo neuronal puede generar un pronóstico global de diez días en menos de un minuto, pero encadenar '
        'saltos de seis horas puede difuminar los núcleos de tormenta y hacer derivar la energía si no se vigilan '
        'tanto la energía total como la enstrofía potencial.'
    ),
    'bridge_es': (
        'Continúa los Folios P.12, P.07 y M.09: modelo cuasigeostrófico didáctico en 1D junto a resultados '
        'publicados de pronóstico global en 3D, no una herramienta operativa de alerta meteorológica.'
    ),
    'plain_es': (
        'En palabras sencillas, el software meteorológico clásico funciona como un contador estricto. Cada pocos '
        'minutos simulados comprueba que la masa de aire, el momento lineal y la energía cuadren en una malla global. '
        'Esa precisión consume horas en supercomputadoras. Un sustituto neuronal del tiempo, como GraphCast o '
        'Pangu-Weather, toma un atajo. Entrenado con registros históricos como el reanálisis europeo versión '
        'cinco (ERA5), salta seis horas hacia adelante en un solo paso neuronal. Ese salto puede ser rápido y '
        'preciso durante varios días. El problema aparece al encadenar decenas de saltos seguidos. Ante la duda '
        'sobre la trayectoria de una tormenta, un modelo entrenado con error cuadrático medio tiende a difuminar '
        'los picos de viento. Además, un pequeño sesgo repetido puede hacer derivar la energía. Combinar pasos '
        'neuronales veloces con un núcleo físico ayuda a conservar velocidad y equilibrio.'
    ),
    'deep_es': (
        'Para distinguir con rigor los resultados publicados de las derivaciones de este folio, cada enunciado '
        'declara su alcance epistémico. [RESULTADO ÚNICO] Lam et al. (2023, DOI 10.1126/science.adi2336) reportan '
        'que GraphCast genera pronósticos globales a 10 días con resolución de 0.25 grados en pasos autorregresivos '
        'de 6 horas en menos de 1 minuto en una sola TPU, superando a ECMWF HRES en 90% de 1,380 objetivos de '
        'verificación sobre ERA5 (Hersbach et al. 2020, DOI 10.1002/qj.3803). [DERIVADO] En nuestro canal '
        'cuasigeostrófico idealizado de 1.5 capas (escala L_0 = 4.5 × 10⁶ m, chorro U_0 = 15.0 m/s, gradiente '
        'planetario β_phys = 1.6 × 10⁻¹¹ m⁻¹ s⁻¹, radio de deformación L_d = 1.5 × 10⁶ m, k_d = 3.0), los modos '
        'de vorticidad potencial q_k = −(k² + k_d²) ψ_k cumplen ω_k = k U_* − β_* k / (k² + k_d²) para k = 1..8: '
        'las ondas planetarias k = 1..3 retroceden al oeste (ω_2 = −0.381046 rad/día) y los modos de tormenta '
        'k = 4..8 avanzan al este (ω_5 = +0.525176 rad/día). El paso unitario de Cayley |g_CN| = 1 conserva la '
        'energía E = Σ |q_k|²/(k² + k_d²) y la enstrofía potencial Z = Σ |q_k|² con un margen menor a 10⁻¹² '
        '(verificado con margen menor a 10⁻⁹ por un integrador independiente DFT + RK4 en espacio físico de 32 puntos). [VALOR DE '
        'MODELO] Con el sustituto didáctico en T = 10.0 días (40 pasos, β_s = 0.35), la energía cae a E/E_0 = '
        '0.858725, la enstrofía cae a Z/Z_0 = 0.714907, la enstrofía fina (k = 4..8) cae a 0.131361, el NRMSE '
        'alcanza 0.428465 y la cresta se desfasa 773.1 km. [COTA] Reescalar solo la energía global devuelve '
        'E/E_0 = 1.000000 pero deja Z/Z_0 = 0.832521, mostrando que vigilar solo energía no protege la nitidez '
        'de la tormenta. [RESULTADO ÚNICO] NeuralGCM (Kochkov et al. 2024, DOI 10.1038/s41586-024-07744-y) acopla '
        'un núcleo dinámico diferenciable con física subgrilla neuronal para contener la deriva multidecadal bajo '
        'temperaturas oceánicas prescritas. [CONJETURA] Llevar controles duales de este canal lineal 1D a atmósferas '
        'húmedas 3D no lineales con cascadas de tríadas sigue siendo un problema abierto.'
    ),
}
