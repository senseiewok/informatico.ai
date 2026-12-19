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
 'act1_dropcap_es': 'Remi Lam y sus colegas de Google DeepMind entrenaron una red neuronal de grafos utilizando cuarenta años de registros meteorológicos globales y produjeron un pronóstico global de diez días en menos de un minuto en un solo chip acelerador. Los centros meteorológicos tradicionales utilizan supercomputadoras masivas durante horas para procesar ecuaciones de fluidos a través de millones de celdas de malla antes de emitir alertas de tormentas. Esa brecha de velocidad planteó una pregunta física urgente para pronosticadores, ingenieros de viento y modeladores climáticos por igual. Cuando un modelo de inteligencia artificial reemplaza las ecuaciones de fluidos explícitas por saltos de seis horas aprendidos, puede ejecutar barridos preliminares de tormentas y vientos miles de veces más rápido. Sin embargo, alimentar cada cielo predicho como el siguiente punto de partida permite que pequeños errores se acumulen paso a paso. A lo largo de días o semanas, los núcleos nítidos de los ciclones pueden convertirse en manchas pálidas, el momento del impacto en tierra puede variar y la energía atmosférica total puede desviarse silenciosamente del equilibrio físico.',
 'act1_body_es': '¿Por qué un sustituto meteorológico autorregresivo parece casi mágico durante cuarenta y ocho horas y, sin embargo, requiere un escrutinio físico cuidadoso durante diez días o una década? La predicción numérica del tiempo clásica integra ecuaciones de conservación de masa, momento, calor y humedad a través de mallas esféricas con pasos temporales a escala de minutos. Esa fidelidad conlleva un alto costo computacional. Entrenados con décadas de registros de reanálisis ERA5 (Hersbach et al. 2020, DOI 10.1002/qj.3803), los modelos basados en datos como Pangu-Weather (Bi et al. 2023, DOI 10.1038/s41586-023-06185-3) y GraphCast (Lam et al. 2023, DOI 10.1126/science.adi2336) reemplazan los subpasos físicos cortos por transiciones de varias horas aprendidas. En su estudio de Science, Lam y sus colaboradores informan que GraphCast genera un pronóstico global de 10 días con una resolución de 0.25 grados en menos de 1 minuto en una sola TPU y supera el pronóstico determinista operativo (HRES) del ECMWF en el 90% de 1,380 objetivos de verificación de ERA5. No obstante, los modelos puramente basados en datos optimizan métricas de error estadístico en lugar de invariantes de fluidos discretos, lo que motiva la creación de núcleos dinámicos híbridos como NeuralGCM (Kochkov et al. 2024, DOI 10.1038/s41586-024-07744-y) que mantienen un solucionador de fluidos diferenciable dentro del ciclo.',
 'act1_stakes_es': 'La velocidad es fundamental cuando los ingenieros y planificadores deben explorar muchos escenarios meteorológicos posibles en lugar de un solo pronóstico. Un diseñador de parques eólicos costeros, un arquitecto de microclimas que evalúa corredores de calor urbano o un planificador de emergencias que rastrea un conjunto de trayectorias de tormentas se benefician enormemente al ejecutar cientos de simulaciones (rollouts) de prueba en minutos en lugar de días. Sin embargo, las respuestas rápidas son útiles solo si el lector sabe cuándo siguen siendo físicamente fieles. En GraphCast (Lam et al. 2023, DOI 10.1126/science.adi2336), los autores informan que su red de grafos autorregresiva de 0.25 grados supera el sistema determinista operativo del ECMWF en el 90% de 1,380 objetivos de verificación de ERA5 hasta los diez días. No obstante, en escalas temporales climáticas más largas, las simulaciones puramente basadas en datos pueden divergir o volverse inestables a menos que la dinámica física permanezca en el ciclo, lo que motiva arquitecturas híbridas como NeuralGCM (Kochkov et al. 2024, DOI 10.1038/s41586-024-07744-y).',
 'pullquote_es': '"Una simulación neuronal rápida puede superar a una malla clásica en objetivos de rango medio mientras sacrifica silenciosamente la vorticidad de escala fina; verificar la energía global sin la enstropía potencial oculta el desenfoque."',
 'act2_analogy_es': 'Imagine una bandeja giratoria que sostiene un plato de vidrio poco profundo con agua fría marcada con anillos nítidos de tinta oscura. Un solucionador de fluidos clásico mide cada remolino con una regla fina antes de mover el plato un cuarto de vuelta, manteniendo intactos la tinta total y cada espiral nítida. Ahora imagine a un artista de bocetos rápidos que mira el plato, dibuja de memoria cómo se verá seis horas después y luego copia su propio boceto anterior cuarenta veces seguidas. Cada boceto rápido parece convincente al principio, pero los pequeños temblores de la mano suavizan gradualmente las espirales de tinta apretadas hasta convertirlas en un lavado pálido y desplazan la cresta de la tormenta de su marca. Aquí termina la analogía: una atmósfera tridimensional real intercambia calor con los océanos, forma nubes y transfiere energía de manera no lineal a través de remolinos de todos los tamaños, mientras que nuestro plato y el canal de ondas unidimensional contienen solo ondas giratorias lineales y secas.',
 'act2_plain_primer_es': 'Dos controles físicos rigen la comparación en nuestra mesa de trabajo interactiva a continuación. El primer deslizador, Horizonte de simulación (Tiempo de adelanto), cuenta cuántos pasos de pronóstico de seis horas encadenamos, desde una perspectiva corta de un día hasta una ventana de rango medio de diez días o quince días. Incluso un error mínimo por paso se acumula exponencialmente a medida que la cadena se alarga. El segundo deslizador, Acoplamiento de desenfoque espectral / deriva del sustituto, ajusta con qué intensidad el sustituto no restringido suaviza los remolinos nítidos de pequeña escala y deriva en amplitud y velocidad de onda durante cada salto de seis horas. Al establecerlo en cero, se recupera la referencia de fluido no viscoso; al aumentarlo, se expone la rapidez con la que se desvanecen los picos nítidos de las tormentas y cómo un reescalado de energía ingenuo puede enmascarar ese daño mientras deja la vorticidad nítida agotada.',
 'act2_intuition_es': '¿Por qué un modelo sustituto neuronal rápido se mantiene notablemente nítido durante dos o tres días y luego comienza a perder intensidad de tormenta o a presentar deriva en proyecciones más largas? Todo flujo atmosférico obedece leyes de conservación que ponderan de manera distinta las ondas planetarias grandes y los ciclones compactos. En nuestro canal cuasigeostrófico de 1.5 capas (DERIVADO), la energía total E = Σ |q_k|² / (k² + k_d²) pondera fuertemente las ondas planetarias amplias debido al denominador k² + k_d², mientras que la enstropía potencial Z = Σ |q_k|² pondera los modos de tormenta nítidos de escala fina k = 4..8 en igualdad de condiciones que las ondas planetarias. En consecuencia, un sustituto que desenfoque los números de onda altos destruye la enstropía potencial mucho más rápido de lo que altera la energía global; incluso si se reescala la energía total al 100%, la enstropía y la amplitud máxima de la tormenta permanecen severamente agotadas.',
 'act2_deepening_es': 'Para separar las derivaciones matemáticas de los resultados empíricos publicados, etiquetamos cada paso con su estatus epistémico. [RESULTADO ÚNICO] Lam et al. (2023, DOI 10.1126/science.adi2336) informan que GraphCast avanza un estado atmosférico global de 0.25 grados en incrementos de 6 horas, completando un pronóstico de 10 días en menos de 1 minuto en una TPU y superando al ECMWF HRES en el 90% de 1,380 objetivos de verificación de ERA5. [DERIVADO] En nuestro canal cuasigeostrófico idealizado de latitudes medias de 1.5 capas (escala de longitud L_0 = 4.5 × 10⁶ m, chorro zonal oeste de fondo U_0 = 15.0 m/s que resulta en U_* = 0.288 rad/día, gradiente de vorticidad planetaria β_phys = 1.6 × 10⁻¹¹ m⁻¹ s⁻¹ que resulta en β_* = 6.2208 rad/día, y radio de deformación de Rossby L_d = 1.5 × 10⁶ m que resulta en k_d = 3.0), la vorticidad potencial q_k = −(k² + k_d²) ψ_k satisface la relación de dispersión ω_k = k U_* − β_* k / (k² + k_d²) a través de los modos k = 1..8. Los modos planetarios k = 1..3 retrogradan hacia el oeste (ω_2 = −0.381046 rad/día), mientras que los modos de tormenta sinópticos k = 4..8 se desplazan hacia el este (ω_5 = +0.525176 rad/día). El avance de cada modo mediante el multiplicador unitario de Cayley g_CN(k, Δt) = (1 − i ω_k Δt / 2)/(1 + i ω_k Δt / 2) satisface |g_CN| = 1 idénticamente, conservando E = Σ |q_k|²/(k² + k_d²) y Z = Σ |q_k|² con una precisión de 10⁻¹² (verificado cruzadamente con 10⁻⁹ mediante un resolvedor independiente de DFT en espacio físico de 32 puntos + RK4 sin código compartido). [VALOR DEL MODELO] La introducción de un paso de sustituto pedagógico con desenfoque MSE de 2.º orden (−0.010 β_s k²), hiperdifusión biharmónica de 4.º orden (−0.00025 β_s k⁴), deriva secular (+0.025 β_s) y desfase de fase (0.032 β_s k) produce, para T = 10.0 días y β_s = 0.35: E/E_0 = 0.858725, Z/Z_0 = 0.714907, enstropía de tormenta de escala fina (k = 4..8) = 0.131361, NRMSE = 0.428465, relación de pico = 0.556 y desfase de cresta = 773.1 km. [LÍMITE] La aplicación de un reescalado ingenuo de la energía global q_k ← q_k √(E_0/E) fuerza E/E_0 = 1.000000 mientras deja Z/Z_0 = 0.832521; este es un defecto implantado que nuestro verificador rechaza porque la conservación de la energía global sin el seguimiento de la enstropía enmascara el desvanecimiento del núcleo de la tormenta. Una prueba de estrés de 1,000 pasos (250 días) verifica además que el amortiguamiento correcto lleva la cola de escala fina (k = 4..8) por debajo de 10⁻¹⁰, mientras que una hiperdifusión con signo invertido diverge más allá de 10⁶.',
 'act4_human_ai_es': 'Los modelos sustitutos neuronales rápidos ya están transformando la manera en que los investigadores exploran escenarios atmosféricos, siempre que cuenten con diagnósticos de conservación integrados. En el mapeo preliminar de recursos eólicos, barridos de microclimas o ensambles de trayectorias de tormentas grandes, ejecutar cientos de proyecciones de prueba en minutos permite a los ingenieros identificar qué regímenes meteorológicos merecen simulaciones de malla de alta resolución costosas. Kochkov et al. (2024, DOI 10.1038/s41586-024-07744-y) demuestran con NeuralGCM que la combinación de un núcleo dinámico espectral diferenciable con física de submalla neuronal mantiene estables las trayectorias climáticas de varias décadas bajo temperaturas oceánicas prescritas. Nuestro verificador de código abierto y el registro de afirmaciones mantienen explícito el límite epistémico: los puntos de referencia globales publicados pertenecen a sus estudios originales de Science y Nature, mientras que nuestro canal QG de 1.5 capas es un entorno pedagógico transparente para auditar la deriva de conservación.',
 'act4_deepening_es': 'Para los modeladores de fluidos, planificadores de energía eólica e ingenieros de microclimas, la lección práctica es arquitectónica más que binaria. Los sustitutos basados puramente en aprendizaje destacan en los barridos preliminares rápidos: permiten filtrar cientos de regímenes eólicos regionales o perturbaciones iniciales de tormentas en minutos, en lugar de esperar horas por una ejecución de malla completa. No obstante, cada barrido debe permanecer acoplado a verificaciones de conservación física. [RESULTADO ÚNICO] Kochkov et al. (2024, DOI 10.1038/s41586-024-07744-y) informan que NeuralGCM conserva un núcleo dinámico espectral diferenciable para el movimiento de fluidos resuelto, mientras delega la física de submalla no resuelta a redes neuronales, evitando una deriva climática severa en simulaciones de varias décadas bajo temperaturas superficiales del mar prescritas. [CONJETURA] Extender los diagnósticos duales de energía y enstropía de nuestro modelo pedagógico lineal QG de 1.5 capas a atmósferas húmedas tridimensionales forzadas-disipativas —donde las cascadas de tríadas no lineales, la inestabilidad baroclínica y la liberación de calor latente transfieren continuamente energía entre escalas— sigue siendo un desafío abierto. No afirmamos que este modelo lineal 1D prediga trayectorias operativas de huracanes o valide cualquier GCM 3D; su función es hacer que la mecánica del desenfoque espectral, la deriva de fase y la verificación de invariantes duales sean transparentes y falsables en código abierto.',
 'disc_body_es': 'Lam et al. (2023, DOI 10.1126/science.adi2336) demostraron que una red neuronal de grafos entrenada con ERA5 (DOI 10.1002/qj.3803) puede producir pronósticos globales de diez días en menos de un minuto, mientras que Kochkov et al. (2024, DOI 10.1038/s41586-024-07744-y) demostraron que emparejar la física de submalla aprendida con un núcleo dinámico espectral diferenciable frena la deriva de varias décadas. Nuestro verificador QG de 1.5 capas aísla por qué el seguimiento tanto de la energía E como de la enstropía potencial Z detecta el suavizado del núcleo de la tormenta que el reescalado de la energía global oculta.',
 'steps_es': [
     'Etapa 1 (RESULTADO ÚNICO · Sustitutos Globales Rápidos Publicados): La predicción numérica del tiempo tradicional procesa ecuaciones de fluidos a través de mallas globales durante horas en supercomputadoras. Entrenado con el reanálisis histórico ERA5 (Hersbach et al. 2020, DOI 10.1002/qj.3803), GraphCast (Lam et al. 2023, DOI 10.1126/science.adi2336) genera un pronóstico global de 10 días con una resolución de 0.25 grados en pasos autorregresivos de 6 horas en menos de 1 minuto en una sola TPU y supera al ECMWF HRES en el 90% de 1,380 objetivos de verificación de ERA5. Pangu-Weather (Bi et al. 2023, DOI 10.1038/s41586-023-06185-3) utiliza pasos temporales jerárquicos para limitar el error acumulado de la proyección.',
     'Etapa 2 (DERIVADO · Núcleo de Vorticidad Potencial Cuasigeostrófica de 1.5 Capas): Para inspeccionar la deriva de conservación de manera clara y sin una caja negra, construimos un canal cuasigeostrófico pedagógico de 1.5 capas con una escala de longitud L_0 = 4.5 × 10⁶ m, chorro zonal oeste U_0 = 15.0 m/s, gradiente planetario β_phys = 1.6 × 10⁻¹¹ m⁻¹ s⁻¹ y escala de deformación de Rossby L_d = 1.5 × 10⁶ m (k_d = 3.0). Cada modo de vorticidad potencial q_k = −(k² + k_d²) ψ_k obedece a ω_k = k U_* − β_* k / (k² + k_d²): los modos planetarios k = 1..3 retrogradan hacia el oeste (ω_2 = −0.381 rad/día), mientras que los modos de tormenta k = 4..8 avanzan hacia el este (ω_5 = +0.525 rad/día). El paso unitario de Cayley |g_CN| = 1 mantiene tanto la energía total E = Σ |q_k|²/(k² + k_d²) como la enstropía potencial Z = Σ |q_k|² con una precisión de 10⁻¹² durante 10 días, verificado cruzadamente con 10⁻⁹ mediante un resolvedor independiente de DFT en espacio físico de 32 puntos + RK4.',
     'Etapa 3 (VALOR DEL MODELO y LÍMITE · Desenfoque Autorregresivo, Deriva y la Trampa del Reescalado Solo de Energía): En nuestro sustituto pedagógico parametrizado manualmente (no ajustado a los pesos de GraphCast), cada paso de 6 horas combina un suavizado de error cuadrático medio (−γ_2 k²), hiperdifusión selectiva de escala biharmónica (−γ_4 k⁴), deriva secular de modo bajo (+ε_drift) y un pequeño sesgo de fase. A T = 10.0 días (40 pasos, β_s = 0.35), la energía total cae a E/E_0 = 0.859, la enstropía potencial cae a Z/Z_0 = 0.715, la enstropía de tormenta de escala fina (k = 4..8) cae a 0.131, la amplitud máxima cae al 55.6% y la cresta de la tormenta se desfasa 773 km. Crucialmente, la aplicación de un reescalado ingenuo de la energía global restaura E/E_0 = 1.000, pero deja la enstropía agotada en Z/Z_0 = 0.833: la conservación de la energía global es necesaria, pero no suficiente, para mantener nítidos los picos de las tormentas.',
     'Etapa 4 (RESULTADO ÚNICO y CONJETURA · Híbridos de Núcleo Dinámico Diferenciable y Límites Abiertos): NeuralGCM (Kochkov et al. 2024, DOI 10.1038/s41586-024-07744-y) empareja un núcleo dinámico espectral diferenciable para el flujo resuelto con física de submalla neuronal para nubes y radiación, informando trayectorias climáticas estables de varias décadas bajo temperaturas superficiales del mar prescritas. En nuestro benchmark QG 1D, mantener las ondas resueltas dentro del núcleo dinámico unitario mantiene tanto E/E_0 = 1.000 como Z/Z_0 = 1.000. CONJETURA / LÍMITE ABIERTO: Este canal lineal 1D excluye las cascadas de tríadas no lineales 3D, la inestabilidad baroclínica y la convección húmeda; transferir los invariantes duales al pronóstico climático operativo de varias décadas sigue siendo una frontera de investigación activa.',
 ],
 'rules_es': [
     'Verificar tanto la energía QG total E = sum |q_k|^2/(k^2 + k_d^2) como la enstropía potencial Z = sum |q_k|^2; rechazar cualquier compuerta de sustitución que verifique la energía global sin rastrear la enstropía.',
     'Verificar cruzadamente las proyecciones espectrales unitarias contra un integrador RK4 independiente en espacio físico, sin código de resolvedor compartido, con una tolerancia de 1e-6.',
     'Mantener los puntos de referencia de ML meteorológico global 3D publicados (DOI 10.1126/science.adi2336, DOI 10.1038/s41586-024-07744-y) explícitamente separados de los valores del modelo QG 1D idealizado.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Barrido de Tiempo de Adelanto en Pantalla Dividida): En el entorno de pruebas anterior, presione Roll Out o arrastre el Lead Time del Día 1 al Día 15 mientras mantiene seleccionada la opción Unconstrained. Observe cómo la cresta de fluido clásica se mantiene nítida en E/E₀ = 100.0% y Z/Z₀ = 100.0%, mientras que la cresta del sustituto se suaviza y presenta deriva.',
     'Experimento 2 (La Trampa del Reescalado Solo de Energía): Cambie el interruptor del entorno a Energy-Only en el Día 10 con β_s = 0.35. Note que E/E₀ regresa inmediatamente al 100.0%, pero la enstropía potencial Z/Z₀ permanece estancada cerca del 83.3% y el pico de la tormenta sigue desenfocado, demostrando por qué la conservación de la energía global es necesaria pero no suficiente.',
     'Experimento 3 (Híbrido con Verificación Física y Deep Lab): Active Physics-Checked para bloquear los modos de onda resueltos dentro del núcleo dinámico unitario, luego abra el cajón Deep Lab para inspeccionar las barras en vivo de E/E₀, Z/Z₀ y NRMSE junto con nuestros scripts de verificación de Python de método dual.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Dibujar un plato de tinta giratorio cuarenta veces',
     'analogy_sub': 'Cada boceto rápido suaviza los anillos de vórtice finos a menos que la física verifique tanto la energía como la nitidez',
     'force_a_title': 'Horizonte de Proyección (Tiempo de Adelanto)',
     'force_a_sub': 'Encadena pasos autorregresivos de 6 horas desde el Día 1 hasta el Día 15',
     'force_b_title': 'Acoplamiento de Desenfoque/Deriva del Sustituto β_s',
     'force_b_sub': 'Controla el suavizado MSE de k alto, la hiperdifusión y el desfase de velocidad de fase',
     'threshold_title': 'Guardia Dual de Energía + Enstropía (E/E₀ y Z/Z₀)',
     'threshold_pass': 'El núcleo híbrido con verificación física preserva tanto E/E₀ = 1.000 como Z/Z₀ = 1.000',
     'threshold_fail': 'El desenfoque sin restricciones (o el reescalado solo de energía) agota la enstropía Z/Z₀ y desplaza las crestas de la tormenta',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL P.13-A · EL DESENFOQUE DE DOBLE PENALIZACIÓN Y LA TRAMPA DEL REESCALADO SOLO DE ENERGÍA',
     'body': 'Cuando un pronóstico determinista entrenado con el error cuadrático medio se enfrenta a una trayectoria de tormenta incierta, predecir un ciclón nítido en la ciudad ligeramente equivocada incurre en dos penalizaciones: una falsa alarma donde se predijo y un fallo donde la tormenta aterrizó realmente. Promediar las posibilidades reduce el error cuadrático al difuminar el pico. Simplemente reescalar la energía global al 100% oculta ese desenfoque: en nuestro modelo de 10 días, E/E_0 regresa a 1.000 mientras que la enstropía potencial Z/Z_0 permanece estancada en 0.833.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL P.13-B · PEDAGOGÍA LINEAL 1D FRENTE A ATMÓSFERAS NO LINEALES 3D',
     'body': 'En este canal QG lineal de 1.5 capas, los modos de Fourier k = 1..8 evolucionan independientemente, por lo que cualquier paso unitario preserva cada |q_k|² individualmente. El clima tridimensional real implica cascadas de energía y enstropía de tríadas no lineales, inestabilidad baroclínica, topografía y convección húmeda. El modelo simplificado aísla la diferencia de registro contable entre E y Z; no es un reemplazo para la verificación atmosférica 3D.',
 },
}
