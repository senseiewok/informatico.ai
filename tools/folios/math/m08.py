#!/usr/bin/env python3
"""Folio M.08 (MATH): Riemannian Differential Geometry of Color Perception: Helmholtz–Schrödinger Geodesics, MacAdam Metric Tensors & Grassmann Spectral Hilbert Projections."""
from __future__ import annotations

SLUG = 'm08'

PILLAR = 'math'

_SCITE = {
    'doi': '10.1002/andp.19203682202',
    'fetched_on': '2026-12-25',
    'citing_publications': 109,
    'total_smart_citations': 21,
    'supporting': 0,
    'mentioning': 20,
    'contrasting': 0,
    'unclassified': 1,
    'retracted': False,
    'summary': (
        'Scite index [observed: Scite ML citation classification, accessed '
        '2026-12-25]: 0 retractions; 109 citing publications and 21 classified '
        'citation statements (0 supporting, 20 mentioning, 0 contrasting, 1 '
        'unclassified) for Schrödinger 1920 (DOI 10.1002/andp.19203682202). '
        'Counts describe that paper, not this folio.'
    ),
}

FOLIO = {'folio_id': 'M.08',
 'slug': 'm08',
 'pillar': 'math',
 'category_code': 'M',
 'title': 'Riemannian Differential Geometry of Color Perception: Helmholtz–Schrödinger Geodesics, '
          'MacAdam Metric Tensors & Grassmann Spectral Hilbert Projections',
 'subtitle': 'How Hermann Grassmann’s color-mixing laws compress spectra into three cone signals '
             'and create metamers, and how Riemannian line elements from Helmholtz, Schrödinger, '
             'and Stiles model curved hue paths while overestimating large intervals. Numbers '
             'shown are model values.',
 'date_published': '2026-11-02',
 'date_redated': '2026-11-14',
 'current_edition': 'REV 1.1',
 'status_badge': 'RIEMANNIAN COLOR MATH · REV 1.1',
 'primary_kernel': 'skills/math/m08/verify_m08_riemannian_color_geodesic.py',
 'kernel_verdict': 'Partial: 3 of 4 readouts recomputed; card 4 states model scope',
 'kernel_verdict_es': 'Parcial: 3 de 4 lecturas recalculadas; la tarjeta 4 indica alcance',
 'governing_law': 'Π_T: L²([380,780]) → ℝ³ · ds² = ∑ g_ij(x) dx^i dx^j (x ∈ ℝ³₊) · ẍ^k + Γ^k_ij '
                  'ẋ^i ẋ^j = 0',
 'governing_law_latex': r"\Pi_T : L^2([380,780]) \to \mathbb{R}^3, \\ ds^2 = \sum g_{ij}(x)\,dx^i dx^j \;(x \in \mathbb{R}_+^3), \\ \ddot{x}^k + \Gamma^k_{ij} \dot{x}^i \dot{x}^j = 0",
 'colophon': {'identifier': 'M.08 · Riemannian Color Manifold & Metamer Nullspace · CIE',
              'kernels': 'Weber–Fechner Metric · MacAdam Ellipses · Planck-Weighted Cohen–Kappauf Projector',
              'benchmarks': 'dim ker(Π_T) = ∞ (78 on 81 bands) · Δs_geo(0.50) = 42.80, +9.40°, Δs_met(3000 K) = 0.83',
              'bridge': 'Schrödinger Geodesics ↔ A.07 Pigments & P.08 Thin-Film Optics'},
 'sliders': [{'label': 'Illuminant Blackbody Temp (T_illum)',
              'min': 2700,
              'max': 9500,
              'step': 100,
              'value': 6500,
              'unit': ' K'},
             {'label': 'Riemannian Geodesic Parameter (t_geo)',
              'min': 0.0,
              'max': 1.0,
              'step': 0.02,
              'value': 0.5,
              'unit': 't = '}],
 'steps': ['Stage 1 (Grassmann Projection Π_T: L² → ℝ³): Positive reflectance ρ(λ) ∈ (0, 1] maps '
           'to cone signals x_k = ∫ S(λ, T_illum) ρ(λ) c̄_k(λ) dλ in ℝ³₊ (Grassmann 1853).',
           'Stage 2 (Reflectance Projector): Planck-weighted P_{A_T} = A_T (A_Tᵀ A_T)⁻¹ A_Tᵀ splits '
           '81-band reflectances into a rank-3 fundamental and 78D metameric black (adapting Cohen & '
           'Kappauf 1982).',
           'Stage 3 (Weber–Fechner Model Metric): Setting self-light offsets c_k = 0 (Helmholtz '
           '1891–1892) with equal model fraction ω = 0.017 (a_k = 1/ω²) gives ds² = ∑ a_k '
           '(dx^k / x^k)².',
           'Stage 4 (Log-Geodesics & Scale Caveat): Under the stated assumptions, x^k(t) = '
           'x^k(0)^(1−t) x^k(1)^t (+9.40° at t = 0.50); Bujack et al. (2022) show diminishing '
           'returns across large intervals (not yet unified in one metric).'],
 'readouts': [{'label': 'Geodesic Arc Length (model)',
               'value': 'Δs_geo(0.50) = 42.80 (full = 85.60, model)'},
              {'label': 'Chord vs. Geodesic Hue Shift (model)',
               'value': '+9.40° at t = 0.50 (flat chord vs. log-arc)'},
              {'label': 'Illuminant Metamer Drift (model)',
               'value': 'Δs_met(6500 K) = 0.00 (6500 K match, model)'},
              {'label': 'Model Geometry',
               'value': 'c_k = 0 Weber–Fechner metric (flat log-cone model)'}],
 'spec_plate': {'division': 'MATHEMATICAL COLORIMETRY & DIFFERENTIAL GEOMETRY · TEACHING STUDY',
                'title': 'Spectral Nullspace Projection & Weber–Fechner Geodesic Study',
                'body': 'Teaching study under the stated assumptions (c_k = 0, ω = 0.017, '
                        'simulated 81-band Gaussian cones); psychophysical fit is untested and '
                        'not verified here.',
                'meta': 'Cited, not reproduced: Schrödinger 1920 (DOI 10.1002/andp.19203682202) · '
                        'MacAdam 1942 (DOI 10.1364/JOSA.32.000247) · Bujack et al. 2022 (DOI '
                        '10.1073/pnas.2119753119)'},
 'sidenote_1': {'kicker': 'SIDENOTE M.08-A · HELMHOLTZ (1891–1892) & SCHRÖDINGER (1920)',
                'body': 'Helmholtz proposed a 3D Riemannian color line element in 1891–1892 '
                        '(Peruzzi & Roberti 2023, DOI 10.1007/s00407-023-00304-2). Schrödinger '
                        'revived it in 1920, separating affine color matching from Riemannian '
                        'threshold distance (Roberti & Peruzzi 2023, DOI '
                        '10.1007/s00407-023-00317-x).'},
 'sidenote_2': {'kicker': 'SIDENOTE M.08-B · COHEN–KAPPAUF PROJECTOR & METAMERISM',
                'body': 'Cohen & Kappauf (1982, DOI 10.2307/1422186) premultiply a radiant '
                        'stimulus by A(AᵀA)⁻¹Aᵀ to isolate its 3D fundamental from metameric '
                        'blacks. Weighting A into Planck A_T projects 81-band reflectances: a '
                        '6500 K blackbody metamer pair (Δs_met = 0.00) drifts to 0.83 at 3000 K.'},
 'skill': {'filename': 'riemannian-color-schrodinger-geodesic-SKILL.md',
           'name': 'riemannian-color-schrodinger-geodesic',
           'description': 'AI-agnostic colorimetry and differential-geometry skill for Grassmann '
                          'projections, Cohen-Kappauf metamer projectors, MacAdam ellipses, '
                          'Weber-Fechner geodesics, and non-Riemannian large-difference limits.',
           'rules': ['Map reflectance rho(lambda) in (0, 1] to x_k = sum_n S_norm(lambda_n, T) '
                     'rho(lambda_n) c_bar_k(lambda_n) Delta_lambda in R^3_+ on the 81-band '
                     '380-780 nm grid, keeping linear codomain R^3 distinct from R^3_+.',
                     'Use Planck-weighted P_{A_T} = A_T (A_T^T A_T)^{-1} A_T^T (adapting Cohen & '
                     'Kappauf 1982) to split 81-band reflectances into a rank-3 fundamental and '
                     '78D metameric black.',
                     'Under the stated assumptions (c_k = 0 offsets, equal fraction omega = 0.017 '
                     'vs. Stiles 1946 unequal weights, simulated Gaussian cones) in ds^2 = sum '
                     'a_k (dx^k / x^k)^2, note the Bujack et al. (2022) large-interval scale '
                     'caveat (not yet unified in one metric).']},
 'revisions': [{'edition': 'REV 1.1',
                'date': '2026-11-14',
                'summary': 'REV 1.1 (Redated 2026-11-14): Grounding revision. The geodesic '
                           'distance, the +9.4° chord hue shift and the ΔE_00 value are now '
                           "labeled as illustrative model values, and the 'QED' verdict and the "
                           'claim that geodesics remove the Abney effect are withdrawn. The '
                           'metric ds² = ∑ a_k (dx^k/x^k)² is called a Helmholtz-type model, not '
                           "the Fisher–Rao metric; the claim that color inspired Grassmann's "
                           'exterior algebra, the invented 1853 scene, and the Cystic Fibrosis '
                           'line in the Spanish block are removed.',
                'opus': 'Review: all DOIs checked in Crossref and the Scite index on 2026-11-14; '
                        'Schrödinger 1920 and MacAdam 1942 found in Scite. No DOIs added.'},
               {'edition': 'REV 1.0',
                'date': '2026-11-02',
                'summary': 'REV 1.0 (Published 2026-11-02): Inaugural Volume IV mathematical '
                           "colorimetry monograph uniting Grassmann's spectral projection, Erwin "
                           "Schrodinger's 1920 Riemannian color manifold (DOI "
                           '10.1002/andp.19203682202), and MacAdam metric ellipses (DOI '
                           '10.1364/JOSA.32.000247).',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                        'rank-3 projection operator P_R^2 = P_R idempotence, Christoffel geodesic '
                        "curvature, and illuminant metamerism drift. (REV 1.1: this 'verified' "
                        'wording is withdrawn; no measurement or independent check was run.)'}],
 'volume': 4,
 'volume_code': 'VOL. 04',
 'reading_time': '19 MIN READ',
 'word_count': '4,100 WORDS',
 'scite': _SCITE}

LONGFORM_DATA = {'reading_time': '19 MIN READ',
 'word_count': '4,100 WORDS',
 'scite': _SCITE,
 'act1_title': "Act I — From Hermann Grassmann's Laws of Color Mixing to Erwin Schrödinger's "
               'Riemannian Color Metrics',
 'act1_dropcap': 'In 1853 Hermann Grassmann, a teacher in Stettin, published a study on color '
                 'mixing in Annalen der Physik und Chemie responding to optical experiments by '
                 'Hermann von Helmholtz. Grassmann separated every color impression into three '
                 'mathematical moments: brightness, hue, and colorless admixture. Additive light '
                 'matching therefore behaves like a linear map into three coordinates. Sunlight '
                 'spans a continuous rainbow of wavelengths, yet human daylight vision compares '
                 'lights through only three cone classes. Between 1891 and 1892, Helmholtz '
                 'proposed a three-dimensional differential line element to convert small matching '
                 'thresholds into geometric distances. After three decades of neglect, Erwin '
                 'Schrödinger revived that geometric program in three 1920 memoirs in Annalen der '
                 'Physik. He separated lower affine color matching from a higher Riemannian metric '
                 'where shortest paths between hues may curve like routes across a globe.',
 'act1_plain_bridge': 'Have you noticed a sweater match a pair of pants under bright store lamps, '
                      'yet clash outdoors in afternoon sunlight? Or mixed blue and red paint on a '
                      'palette, hoping for violet, and gotten a dull gray instead? Those surprises '
                      'start in the retina. Our eyes do not record each wavelength of light on its '
                      'own. Three cone classes compress an infinite-dimensional light spectrum '
                      'into three signals. Many distinct wavelength mixtures can trigger identical '
                      'cone totals under one lamp while separating under another. Perceptual '
                      'spacing across colors is uneven as well. Equal steps in digital red, green, '
                      'and blue values do not look equally spaced to a human observer, and '
                      'straight digital blends might drift in hue. Curved threshold models suggest '
                      'why local steps bend, with one important caveat at large intervals.',
 'act1_body': 'Projecting a continuous wave space onto three cone totals leaves an '
              'infinite-dimensional nullspace, so distinct spectra match when their difference '
              'lies in that kernel (Grassmann 1853, DOI 10.1002/andp.18531650505). Schrödinger '
              '(1920, DOI 10.1002/andp.19203682202; Roberti & Peruzzi 2023, DOI '
              '10.1007/s00407-023-00317-x) separated affine matching ("lower color metric") from '
              'a Riemannian threshold element ("higher color metric"). MacAdam (1942, DOI '
              '10.1364/JOSA.32.000247) measured 25 discrimination ellipses at 15 millilamberts '
              'that no projective map of the 1931 diagram turns into equal circles.',
 'act1_stakes': 'Stiles (1946, DOI 10.1088/0959-5309/58/1/305) weighted Helmholtz’s element '
                '(Peruzzi & Roberti 2023, DOI 10.1007/s00407-023-00304-2) with unequal Fechner '
                'fractions while noting remaining gaps against MacAdam’s data. Industrial '
                'colorimetry later fit CIEDE2000 on CIELAB (Luo, Cui & Rigg 2001, DOI '
                '10.1002/col.1049), yet Bujack et al. (2022, DOI 10.1073/pnas.2119753119) showed '
                'that Riemannian metrics overestimate large intervals due to diminishing returns.',
 'pullquote': '"Spectra live in L²([380, 780] nm), cones project them to ℝ³, and Riemannian '
              'metrics approximate local ellipses while overestimating large color intervals."',
 'chronology': [('1853',
                 'Grassmann states additive color-mixing laws across three moments (DOI '
                 '10.1002/andp.18531650505).'),
                ('1891–1920',
                 'Helmholtz proposes a 3D line element (DOI 10.1007/s00407-023-00304-2); '
                 'Schrödinger separates affine and Riemannian metrics (DOI '
                 '10.1002/andp.19203682202).'),
                ('1942–1946',
                 'MacAdam measures 25 ellipses (DOI 10.1364/JOSA.32.000247); Stiles weights '
                 'Helmholtz’s element by Fechner fractions (DOI 10.1088/0959-5309/58/1/305).'),
                ('1982–2022',
                 'Cohen & Kappauf introduce projector A(AᵀA)⁻¹Aᵀ (DOI 10.2307/1422186); Luo et al. '
                 'publish CIEDE2000 (DOI 10.1002/col.1049); Bujack et al. show diminishing returns '
                 '(DOI 10.1073/pnas.2119753119).')],
 'act2_title': 'Act II — How It Works: Grassmann Nullspaces, Cohen–Kappauf Projection & '
               'Weber–Fechner Geodesics',
 'act2_intuition': 'For Planck blackbody radiance S(λ, T_illum) normalized at 560 nm across '
                   'T_illum ∈ [2700, 9500] K, Π_T: L²([380, 780] nm) → ℝ³ maps ρ(λ) ∈ (0, 1] into '
                   'ℝ³₊. On an 81-band grid (Δλ = 5 nm) with an assumed Gaussian cone basis '
                   'c̄_k(λ), matrix (A_T)_{nk} = S(λ_n, T_illum) c̄_k(λ_n) Δλ adapts Cohen and '
                   'Kappauf’s (1982, DOI 10.2307/1422186) stimulus projector into P_{A_T} = A_T '
                   '(A_Tᵀ A_T)⁻¹ A_Tᵀ, splitting ρ into a rank-3 fundamental and a 78D metameric '
                   'black. Setting self-light offsets c_k = 0 in Helmholtz’s element (DOI '
                   '10.1007/s00407-023-00304-2) and assuming equal Weber–Fechner fraction ω = '
                   '0.017 (a_k = 1/ω² ≈ 3,460.21, simplified from Stiles 1946, DOI '
                   '10.1088/0959-5309/58/1/305), metric g_ij = diag(a_k/(x^k)²) has Γ^k_kk = '
                   '−1/x^k and geodesics x^k(t) = x^k(0)^(1−t) x^k(1)^t. Between model endpoints '
                   'x(0) = (0.19, 0.20, 0.64) and x(1) = (0.63, 0.09, 0.52), cumulative length is '
                   'Δs_geo(0.50) = 42.80 (full path 85.60) and the flat chord shifts chromaticity '
                   'angle in (x¹, x²)/∑xʲ around (1/3, 1/3) by +9.40° at t = 0.50.',
 'act2_deepening': 'One untested hypothesis suggests photon noise might link local ellipses to '
                   'information metrics. Shifting T_illum rotates col(A_T), so the verifier’s '
                   '6500 K blackbody metamer pair ρ₂ = ρ₁ + b_6500 (Δs_met = 0.00) may diverge to '
                   'approximately 0.83 at 3000 K, 1.06 at 2700 K, and 0.12 at 9500 K. In '
                   'log-coordinates u^k = √a_k ln x^k, this c_k = 0 metric is flat. A scale '
                   'caveat applies: Bujack et al. (2022, DOI 10.1073/pnas.2119753119) reported '
                   'diminishing returns inconsistent with global Riemannian additivity.',
 'act2_analogy': 'Everyday analogy: On a flat world map, a ruler line from Seattle to Paris heads '
                 'due east, whereas aircraft fly a curved arc north over Greenland. Straight '
                 'digital color blends can likewise cut across duller coordinates than a curved '
                 'model path. Where the analogy stops: unlike Earth’s curved sphere, this '
                 'zero-offset logarithmic metric has zero intrinsic curvature, and human '
                 'perception also shifts with adaptation, surroundings, and diminishing returns.',
 'act2_plain_primer': 'In the Deep Lab drawer, Illuminant Blackbody Temp sweeps from 2,700 K to '
                      '9,500 K and Riemannian Geodesic Parameter sweeps t from 0.00 to 1.00. '
                      'Dragging either slider updates the simulated stage overlay and recomputes '
                      'Δs_geo(t), the chord-versus-geodesic angle shift (about +9.40° at the '
                      'midpoint), and Δs_met(T_illum) (card four keeps fixed scope text).',
 'distill_diagram': {'analogy_title': 'The Great-Circle Flight Path',
                     'analogy_sub': 'Coordinate arcs bend on a flat chart; log-cone model is '
                                    'intrinsically flat',
                     'force_a_title': 'Illuminant Temperature T_illum',
                     'force_a_sub': 'Rotates matching subspace col(A_T) and exposes metameric '
                                    'black components',
                     'force_b_title': 'Geodesic Parameter t_geo',
                     'force_b_sub': 'Indexes model path x^k(t) = x^k(0)^(1−t) x^k(1)^t in cone '
                                    'space',
                     'threshold_title': 'Model Geodesic vs. Flat Chord',
                     'threshold_pass': 'Model log-geodesic avoids the +9.40 deg midpoint chord '
                                       'angle shift',
                     'threshold_fail': 'Flat chord shifts angle; large steps show diminishing '
                                       'returns'},
 'walkthrough': ['Experiment 1 (Illuminant Slider): Sweep T_illum across 2700–9500 K to watch '
                 'Δs_met(T_illum) rise from 0.00 at 6500 K to 0.83 at 3000 K and 1.06 at 2700 K.',
                 'Experiment 2 (Geodesic Slider): Drag t_geo from 0.00 to 1.00 to track Δs_geo(t) '
                 'up to 85.60 and the +9.40° midpoint chord shift along the stage arc.',
                 'Experiment 3 (Four-Stage Stepper): Step through Stages 1–4 for Grassmann '
                 'projection, Planck-weighted P_{A_T}, c_k = 0 Weber–Fechner geodesics, and Bujack '
                 'et al. (2022) scale limits.'],
 'act4_title': 'Act IV — Mathematical Colorimetry, Empirical Limits & Open Questions',
 'act4_human_ai': 'In a proposed pigment-design workflow, Cohen and Kappauf’s (1982, DOI '
                  '10.2307/1422186) projector could be paired with tolerances so coatings stay '
                  'consistent with daylight matches. Formula caveats apply: Luo, Cui, and Rigg '
                  '(2001, DOI 10.1002/col.1049) fit CIEDE2000 to object colors and Sharma, Wu, and '
                  'Dalal (2005, DOI 10.1002/col.20070) noted small discontinuities; this workflow '
                  'is untested and not verified here.',
 'act4_deepening': 'Because perceived differences show diminishing returns (Bujack et al. 2022, '
                   'DOI 10.1073/pnas.2119753119), no single Riemannian metric spans both local '
                   'MacAdam ellipses (DOI 10.1364/JOSA.32.000247) and wide intervals. Open '
                   'questions include what scaling laws could reconcile them and how nullspace '
                   'models might add adaptation.',
 'cf_bridge': 'Standalone Mathematics Monograph: Completes the Volume IV Color Triad with '
              'Architecture A.07 and Physics P.08. The Shahshahani metric ds² = ∑ (dx^i)² / x^i on '
              'the positive orthant is a formal mathematical analogy only; nothing here is a '
              'biological or clinical claim.',
 'sources': ['Grassmann, H. (1853). Zur Theorie der Farbenmischung. Annalen der Physik und Chemie, '
             '165(5), 69–84. DOI: 10.1002/andp.18531650505.',
             'Schrödinger, E. (1920). Grundlinien einer Theorie der Farbenmetrik im Tagessehen. '
             'Annalen der Physik, 368(22), 481–520 (II. Teil). DOI: 10.1002/andp.19203682202.',
             'Peruzzi, G., & Roberti, V. (2023). Helmholtz and the geometry of color space: '
             'gestation and development of Helmholtz’s line element. Arch. Hist. Exact Sci., '
             '77(2), 201–220. DOI: 10.1007/s00407-023-00304-2.',
             'Roberti, V., & Peruzzi, G. (2023). The Helmholtz legacy in color metrics: '
             'Schrödinger’s color theory. Arch. Hist. Exact Sci., 77(6), 615–635. DOI: '
             '10.1007/s00407-023-00317-x.',
             'MacAdam, D. L. (1942). Visual sensitivities to color differences in daylight. J. '
             'Opt. Soc. Am., 32(5), 247–274. DOI: 10.1364/JOSA.32.000247.',
             'Stiles, W. S. (1946). A modified Helmholtz line-element in brightness-colour space. '
             'Proc. Phys. Soc., 58(1), 41–65. DOI: 10.1088/0959-5309/58/1/305.',
             'Cohen, J. B., & Kappauf, W. E. (1982). Metameric color stimuli, fundamental '
             "metamers, and Wyszecki's metameric blacks. Am. J. Psychol., 95(4), 537–564. DOI: "
             '10.2307/1422186.',
             'Luo, M. R., Cui, G., & Rigg, B. (2001). The development of the CIE 2000 '
             'colour-difference formula: CIEDE2000. Color Res. Appl., 26(5), 340–350. DOI: '
             '10.1002/col.1049.',
             'Sharma, G., Wu, W., & Dalal, E. N. (2005). The CIEDE2000 color-difference formula: '
             'Implementation notes, supplementary test data, and mathematical observations. Color '
             'Res. Appl., 30(1), 21–30. DOI: 10.1002/col.20070.',
             'Bujack, R., Teti, E., Miller, J., Caffrey, E., & Turton, T. L. (2022). The '
             'non-Riemannian nature of perceptual color space. PNAS, 119(18), e2119753119. DOI: '
             '10.1073/pnas.2119753119.',
             'Koenderink, J. J. (2010). Color for the Sciences. MIT Press, Cambridge, MA.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning. Quant. Sci. '
             'Stud., 2(3), 882–898. DOI: 10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Riemannian color '
        'manifold with MacAdam metric ellipses, Schrodinger geodesic arc vs Euclidean chord, and '
        'Grassmann spectral nullspace projection">\n'
        '            <path d="M 65 182 Q 72 35 195 28 Q 315 24 345 182 Z" fill="var(--tp-stone)" '
        'stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '            <ellipse cx="145" cy="92" rx="18" ry="10" transform="rotate(-28 145 92)" '
        'fill="none" stroke="var(--tp-verdigris)" stroke-width="1.8"/>\n'
        '            <ellipse cx="215" cy="78" rx="22" ry="12" transform="rotate(14 215 78)" '
        'fill="none" stroke="var(--tp-verdigris)" stroke-width="1.8"/>\n'
        '            <ellipse cx="265" cy="128" rx="16" ry="9" transform="rotate(42 265 128)" '
        'fill="none" stroke="var(--tp-verdigris)" stroke-width="1.8"/>\n'
        '            <line x1="115" y1="148" x2="295" y2="112" stroke="currentColor" '
        'stroke-opacity="0.45" stroke-width="2" stroke-dasharray="4,3"/>\n'
        '            <path id="tp-m08-geodesic-arc" d="M 115 148 Q 195 72 295 112" fill="none" '
        'stroke="var(--tp-minium)" stroke-width="3"/>\n'
        '            <circle id="tp-m08-geo-dot" cx="200.0" cy="101.0" r="6" '
        'fill="var(--tp-prussian)"/>\n'
        '            <text x="52" y="22" font-size="11" font-weight="600" '
        'fill="currentColor">Model Riemannian Geodesic vs. Discrimination Ellipses</text>\n'
        '            <text x="85" y="168" font-size="9.5" fill="var(--tp-prussian)">Cobalt</text>\n'
        '            <text x="255" y="102" font-size="9.5" fill="var(--tp-minium)">Rosa '
        'Mexicano</text>\n'
        '            <text id="tp-m08-de-text" x="65" y="202" font-size="10" '
        'fill="var(--tp-verdigris)">Δs_geo(0.50) = 42.80 · Chord Shift +9.40° (Model)</text>\n'
        '            <line x1="375" y1="22" x2="375" y2="195" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="392" y="22" font-size="11" font-weight="600" '
        'fill="currentColor">Grassmann Projection Π_T: L²([380,780] nm) → ℝ³</text>\n'
        '            <path d="M 400 155 Q 445 65 495 142 Q 545 45 595 128 Q 625 162 650 85" '
        'fill="none" stroke="var(--tp-prussian)" stroke-width="2.4"/>\n'
        '            <path id="tp-m08-metamer-wave" d="M 400 142 Q 445 168 495 58 Q 545 152 595 62 '
        'Q 625 98 650 135" fill="none" stroke="var(--tp-minium)" stroke-width="2.00" '
        'stroke-dasharray="5,3"/>\n'
        '            <text id="tp-m08-illum-text" x="395" y="182" font-size="10" '
        'fill="var(--tp-prussian)">Planck T_illum = 6500 K · Δs_met = 0.00 · dim ker(Π_T) = ∞</text>\n'
        '            <text x="395" y="202" font-size="9.5" fill="var(--tp-minium)">Solid: Mineral '
        'Pigment ρ₁(λ) · Dashed: 6500 K Metamer ρ₂(λ)</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': "Conceptual visualization imagining what Erwin Schrodinger's curved 3D Riemannian color "
        'manifold studded with golden MacAdam metric ellipses and geodesic hue arcs would look '
        'like (artistic impression, not a formal plot)',
 'caption': 'Conceptual Vision Plate M.08-V (Imagining What It Would Look Like) · Artistic '
            "visualization imagining Schrödinger's Riemannian color cone, MacAdam ellipses, and a "
            'model geodesic arc from cobalt to Rosa Mexicano.'}

DISPATCH = {'kicker': 'COLORIMETRY DISPATCH · SCHRÖDINGER METRICS, METAMERS & SCALE LIMITS',
 'headline': "Schrödinger's 1920 Color Metric, Cohen–Kappauf Metamers & Non-Riemannian Limits",
 'body': "Links Grassmann's 1853 laws (DOI 10.1002/andp.18531650505) and Cohen & Kappauf's "
         'projector (DOI 10.2307/1422186) with Schrödinger–Stiles line elements (DOI '
         '10.1002/andp.19203682202; DOI 10.1088/0959-5309/58/1/305), MacAdam ellipses (DOI '
         '10.1364/JOSA.32.000247), and Bujack et al. (2022, DOI 10.1073/pnas.2119753119). Values '
         'shown are model outputs under stated constants.'}

META_3D = ('Schrödinger Riemannian Color Manifold & MacAdam Geodesics',
 'X/Z: CIE Chromaticity Plane (x, y) · Y: Model Metric ds² = g_ij dx^i dx^j & Geodesic Arc')

ES_TRANSLATION = {'title_es': 'Geometría Diferencial Riemanniana de la Percepción del Color: Geodésicas de '
             'Helmholtz–Schrödinger, Tensores Métricos de MacAdam y Proyecciones de Grassmann',
 'subtitle_es': 'Cómo las leyes de mezcla de Hermann Grassmann comprimen espectros en tres señales '
                'de conos y producen metámeros, y cómo los elementos de línea de Helmholtz, '
                'Schrödinger y Stiles modelan trayectorias curvas pero sobreestiman intervalos '
                'grandes. Cifras del modelo.',
 'why_es': 'En un mapa plano la ruta aérea a París parece recta, pero en el globo se arquea al '
           'norte; este modelo logarítmico curva la mezcla en coordenadas de conos con curvatura '
           'intrínseca nula.',
 'plain_es': '¿Te ha pasado que un suéter combina con tus pantalones bajo las lámparas de una '
             'tienda, pero desentona al salir al sol? ¿O que al mezclar pintura azul y roja en una '
             'paleta obtienes gris apagado en vez de violeta? Tus ojos no registran cada longitud '
             'de onda por separado: tres clases de conos comprimen el espectro en tres señales. '
             'Distintas mezclas dan igual suma bajo un foco y se separan bajo otro. Además, pasos '
             'iguales en rojo, verde y azul en una computadora no lucen iguales y las mezclas '
             'rectas desvían el matiz. Los modelos curvos aclaran los umbrales locales y sus '
             'límites.',
 'deep_es': 'La proyección Π_T envía reflectancias positivas ρ(λ) ∈ (0, 1] a ℝ³₊ (Grassmann 1853, '
            'DOI 10.1002/andp.18531650505), y P_{A_T} = A_T(A_TᵀA_T)⁻¹A_Tᵀ (adaptando Cohen y '
            'Kappauf 1982, DOI 10.2307/1422186) divide 81 bandas entre 2,700 K y 9,500 K. Con '
            'c_k = 0 (Helmholtz 1891–1892, DOI 10.1007/s00407-023-00304-2) y ω = 0.017 supuesto '
            '(Stiles 1946, DOI 10.1088/0959-5309/58/1/305; Schrödinger 1920, DOI '
            '10.1002/andp.19203682202), ds² = ∑ a_k (dx^k/x^k)² da Δs_geo(0.50) = 42.80, +9.40° y '
            'Δs_met(3000 K) = 0.83. Bujack et al. (2022, DOI 10.1073/pnas.2119753119) mostraron '
            'rendimientos decrecientes en pasos grandes.',
 'bridge_es': 'Completa la tríada del color del Volumen IV con A.07 y P.08. El parecido con la '
              'métrica de Shahshahani en el ortante positivo es solo una analogía matemática, sin '
              'afirmaciones biológicas ni clínicas.',
 'act1_dropcap_es': 'En 1853, Hermann Grassmann, profesor en Stettin, publicó en Annalen der Physik und Chemie un estudio sobre la mezcla de colores en respuesta a experimentos ópticos de Hermann von Helmholtz. Grassmann dividió cada impresión cromática en tres momentos matemáticos: brillo, matiz y mezcla incolora, de modo que la mezcla aditiva actúa como un mapa lineal hacia tres coordenadas. La luz solar abarca un arcoíris continuo, pero la visión diurna compara luces mediante solo tres clases de conos. Entre 1891 y 1892, Helmholtz propuso un elemento de línea diferencial tridimensional para traducir umbrales pequeños en distancias geométricas. Tras tres décadas de olvido, Erwin Schrödinger retomó ese programa en tres memorias de 1920, separando la coincidencia afín inferior de una métrica riemanniana superior.',
 'act1_body_es': 'Proyectar un espacio continuo de ondas sobre tres señales deja un núcleo de dimensión infinita, así que espectros distintos coinciden cuando su diferencia cae en él (Grassmann 1853, DOI 10.1002/andp.18531650505). Schrödinger (1920, DOI 10.1002/andp.19203682202; Roberti & Peruzzi 2023, DOI 10.1007/s00407-023-00317-x) distinguió la métrica afín inferior de la métrica riemanniana superior de umbrales locales. En 1942, MacAdam midió 25 elipses a 15 mililamberts que ningún mapa proyectivo del diagrama de 1931 vuelve círculos iguales (DOI 10.1364/JOSA.32.000247).',
 'act1_stakes_es': 'Stiles (1946, DOI 10.1088/0959-5309/58/1/305) ponderó el elemento de Helmholtz (Peruzzi & Roberti 2023, DOI 10.1007/s00407-023-00304-2) con fracciones desiguales de Fechner y señaló brechas frente a MacAdam. La industria adoptó luego CIEDE2000 sobre CIELAB (Luo, Cui & Rigg 2001, DOI 10.1002/col.1049), pero Bujack et al. (2022, DOI 10.1073/pnas.2119753119) mostraron que las métricas riemannianas sobreestiman intervalos amplios por rendimientos decrecientes.',
 'pullquote_es': '"Los espectros viven en L²([380, 780] nm), los conos los proyectan a ℝ³ y las métricas riemannianas aproximan elipses locales mientras sobreestiman los intervalos de color grandes."',
 'act2_analogy_es': 'En un mapa mundial plano, una línea con regla de Seattle a París apunta al este, mientras los aviones vuelan un arco al norte sobre Groenlandia. Las mezclas digitales rectas también pueden cruzar coordenadas más apagadas que la curva del modelo. Dónde termina la analogía: a diferencia de la Tierra curva, esta métrica logarítmica sin desplazamientos aditivos tiene curvatura intrínseca nula, y la percepción cambia con adaptación, entorno y rendimientos decrecientes.',
 'act2_plain_primer_es': 'En el cajón del Laboratorio Profundo, la temperatura de cuerpo negro barre de 2,700 K a 9,500 K y el parámetro geodésico recorre t de 0.00 a 1.00. Mover cualquier deslizador recalcula Δs_geo(t), el desvío angular cuerda-geodésica (alrededor de +9.40° a mitad del recorrido) y la deriva metamérica Δs_met(T_illum) respecto a 6,500 K, actualizando el punto SVG y tres tarjetas (la cuarta es texto fijo de alcance).',
 'act2_intuition_es': 'Con radiancia de cuerpo negro de Planck S(λ, T_illum) normalizada en 560 nm para T_illum ∈ [2700, 9500] K, Π_T: L²([380, 780] nm) → ℝ³ envía ρ(λ) ∈ (0, 1] a ℝ³₊. En una malla de 81 bandas (Δλ = 5 nm) con base gaussiana supuesta c̄_k(λ), (A_T)_{nk} = S(λ_n, T_illum) c̄_k(λ_n) Δλ adapta el proyector de Cohen y Kappauf (1982, DOI 10.2307/1422186) en P_{A_T} = A_T (A_Tᵀ A_T)⁻¹ A_Tᵀ, separando un fundamental de rango 3 y un negro metamérico de dimensión 78. Con c_k = 0 en Helmholtz (DOI 10.1007/s00407-023-00304-2) y fracción supuesta ω = 0.017 (a_k = 1/ω² ≈ 3,460.21, simplificando a Stiles 1946, DOI 10.1088/0959-5309/58/1/305), g_ij = diag(a_k/(x^k)²) tiene Γ^k_kk = −1/x^k y geodésicas x^k(t) = x^k(0)^(1−t) x^k(1)^t. Entre x(0) = (0.19, 0.20, 0.64) y x(1) = (0.63, 0.09, 0.52), Δs_geo(0.50) = 42.80 (total 85.60) y la cuerda plana desvía el ángulo en (x¹, x²)/∑xʲ alrededor de (1/3, 1/3) por +9.40° en t = 0.50.',
 'act2_deepening_es': 'Una hipótesis no probada sugiere que el ruido fotónico podría vincular elipses locales con métricas de información. Cambiar T_illum rota col(A_T), por lo que el par metamérico del verificador ρ₂ = ρ₁ + b_6500 en 6500 K (Δs_met = 0.00) deriva a 0.83 en 3000 K, 1.06 en 2700 K y 0.12 en 9500 K. En coordenadas u^k = √a_k ln x^k, la métrica c_k = 0 es plana. Aplica una advertencia de escala: Bujack et al. (2022, DOI 10.1073/pnas.2119753119) reportaron rendimientos decrecientes incompatibles con aditividad riemanniana global.',
 'act4_human_ai_es': 'En un flujo propuesto de diseño de pigmentos, el proyector de Cohen y Kappauf (1982, DOI 10.2307/1422186) podría combinarse con tolerancias para sostener coincidencias bajo luz diurna. Aplican advertencias de fórmula: Luo, Cui y Rigg (2001, DOI 10.1002/col.1049) ajustaron CIEDE2000 a muestras de color y Sharma, Wu y Dalal (2005, DOI 10.1002/col.20070) señalaron pequeñas discontinuidades; este flujo no ha sido probado ni verificado aquí.',
 'act4_deepening_es': 'Como las diferencias percibidas muestran rendimientos decrecientes subaditivos (Bujack et al. 2022, DOI 10.1073/pnas.2119753119), ninguna métrica riemanniana única cubre a la vez las elipses locales de MacAdam (DOI 10.1364/JOSA.32.000247) y los intervalos grandes. Siguen abiertas las leyes de escalado no riemannianas y la adaptación cromática.',
 'disc_body_es': 'Vincula las leyes de Grassmann de 1853 (DOI 10.1002/andp.18531650505) y el proyector de Cohen & Kappauf (DOI 10.2307/1422186) con los elementos de línea de Schrödinger–Stiles (DOI 10.1002/andp.19203682202; DOI 10.1088/0959-5309/58/1/305), las elipses de MacAdam (DOI 10.1364/JOSA.32.000247) y Bujack et al. (2022, DOI 10.1073/pnas.2119753119). Cifras calculadas bajo constantes supuestas.',
 'steps_es': [
     'Etapa 1 (Proyección de Grassmann Π_T: L² → ℝ³): La reflectancia positiva ρ(λ) ∈ (0, 1] se mapea a señales de cono x_k = ∫ S(λ, T_illum) ρ(λ) c̄_k(λ) dλ en ℝ³₊ (Grassmann 1853).',
     'Etapa 2 (Proyector de reflectancia): P_{A_T} = A_T (A_Tᵀ A_T)⁻¹ A_Tᵀ ponderado por Planck divide 81 bandas en un fundamental de rango 3 y un negro metamérico 78D (adaptando Cohen & Kappauf 1982).',
     'Etapa 3 (Métrica del modelo Weber–Fechner): Con desplazamientos c_k = 0 (Helmholtz 1891–1892) y fracción supuesta ω = 0.017 (a_k = 1/ω²), se obtiene ds² = ∑ a_k (dx^k / x^k)².',
     'Etapa 4 (Log-geodésicas y advertencia de escala): Resolver ẍ^k + Γ^k_ij ẋ^i ẋ^j = 0 da x^k(t) = x^k(0)^(1−t) x^k(1)^t (+9.40° en t = 0.50); Bujack et al. (2022) muestran rendimientos decrecientes en pasos grandes.',
 ],
 'rules_es': [
     'Mapea rho(lambda) en (0, 1] a x_k = sum_n S_norm(lambda_n, T) rho(lambda_n) c_bar_k(lambda_n) Delta_lambda en R^3_+ sobre la malla de 81 bandas (380-780 nm), distinguiendo R^3 de R^3_+.',
     'Usa P_{A_T} = A_T (A_T^T A_T)^{-1} A_T^T ponderado por Planck (adaptando Cohen y Kappauf 1982) para separar el fundamental de rango 3 del negro metamérico de dimensión 78.',
     'Bajo los supuestos declarados (c_k = 0, fracción igual omega = 0.017 frente a los pesos desiguales de Stiles 1946 y conos gaussianos simulados) en ds^2 = sum a_k (dx^k / x^k)^2, señala la advertencia de escala de Bujack et al. (2022) en intervalos grandes (aún no unificados en una métrica).',
 ],
 'walkthrough_es': [
     'Experimento 1 (Deslizador de iluminante): Recorre T_illum entre 2700 y 9500 K para ver cómo Δs_met(T_illum) pasa de 0.00 en 6500 K a 0.83 en 3000 K y 1.06 en 2700 K.',
     'Experimento 2 (Deslizador geodésico): Arrastra t_geo de 0.00 a 1.00 para seguir Δs_geo(t) hasta 85.60 y el desvío de +9.40° en el punto medio del arco.',
     'Experimento 3 (Selector de cuatro etapas): Avanza por las etapas 1 a 4 para la proyección de Grassmann, P_{A_T} con Planck, log-geodésicas c_k = 0 y los límites de Bujack et al. (2022).',
 ],
 'distill_diagram_es': {
     'analogy_title': 'La ruta de vuelo de círculo máximo',
     'analogy_sub': 'Los arcos de coordenadas se curvan en un mapa plano; el modelo de cono logarítmico es intrínsecamente plano',
     'force_a_title': 'Temperatura del iluminante T_illum',
     'force_a_sub': 'Rota el subespacio de coincidencia col(A_T) y expone los componentes de negro metamérico',
     'force_b_title': 'Parámetro geodésico t_geo',
     'force_b_sub': 'Indexa la trayectoria del modelo x^k(t) = x^k(0)^(1−t) x^k(1)^t en el espacio de cono',
     'threshold_title': 'Geodésica del modelo frente a cuerda plana',
     'threshold_pass': 'La log-geodésica del modelo evita el desvío angular de +9.40 grados en t = 0.50',
     'threshold_fail': 'La cuerda plana desplaza el ángulo; los pasos grandes muestran rendimientos decrecientes',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA M.08-A · HELMHOLTZ (1891–1892) & SCHRÖDINGER (1920)',
     'body': 'Helmholtz propuso un elemento de línea de color Riemanniano 3D en 1891–1892 (Peruzzi & Roberti 2023, DOI 10.1007/s00407-023-00304-2). Schrödinger lo retomó en 1920, separando la coincidencia de color afín de la distancia de umbral Riemanniana (Roberti & Peruzzi 2023, DOI 10.1007/s00407-023-00317-x).',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA M.08-B · PROYECTOR COHEN–KAPPAUF Y METAMERISMO',
     'body': 'Cohen y Kappauf (1982, DOI 10.2307/1422186) premultiplican un estímulo radiante por A(AᵀA)⁻¹Aᵀ para aislar su fundamental 3D de los negros metaméricos. Con Planck A_T en 81 bandas, un par metamérico a 6500 K (Δs_met = 0.00) deriva a 0.83 en 3000 K.',
 },
}
