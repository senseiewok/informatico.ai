#!/usr/bin/env python3
"""Folio P.08 (PHYSICS): Electromagnetic Color Wave Physics: Bragg Thin-Film Interference, Gonioapparent Automotive Pearlescence & Barragán Stucco Optics."""
from __future__ import annotations

SLUG = 'p08'

PILLAR = 'physics'

_SCITE = {
    'doi': '10.1145/357290.357293',
    'fetched_on': '2026-11-08',
    'citing_publications': 1524,
    'supporting': 4,
    'mentioning': 405,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index entry for Cook & Torrance 1982 (DOI 10.1145/357290.357293) '
        '[observed: Scite ML citation classification, accessed 2026-11-08]: 0 retractions and '
        '1,524 citing publications (distinct citing papers, not the sum of statement tallies: '
        '4 supporting, 405 mentioning, 0 contrasting). Counts describe that 1982 paper, not this folio.'
    ),
}

FOLIO = {'category_code': 'P',
 'colophon': {'benchmarks': 'n_f = 2.45 (TiO₂) · d = 240 nm, m = 2 ⇒ λ_peak = 588 nm · Flop Δλ = −10.9 nm at 28°',
              'bridge': 'Automotive Gonioapparent Flop ↔ A.07 Barragán Stucco & M.08 Color '
                        'Geodesics',
              'identifier': 'P.08 · Electromagnetic Color Waves & BRDF · Optics',
              'kernels': 'Bragg–Snell Thin-Film Interference · Cook–Torrance Microfacet BRDF'},
 'current_edition': 'REV 1.1',
 'date_published': '2026-11-02',
 'date_redated': '2026-11-14',
 'folio_id': 'P.08',
 'governing_law': 'Δ_OPD = 2 d √(n_f² − sin²θ_i) = m λ · f_r = k_d(ρ/π) + k_s(D F G) / '
                  '[4(n·l)(n·v)]',
 'governing_law_latex': r"\Delta_{\mathrm{OPD}} = 2 d \sqrt{n_f^2 - \sin^2\theta_i} = m\lambda, \\ f_r = k_d \frac{\rho}{\pi} + k_s \frac{D F G}{4(n\cdot l)(n\cdot v)}",
 'kernel_verdict': 'Checked against stdlib Bragg-Snell & GGX script',
 'kernel_verdict_es': 'Comprobado con el script stdlib de Bragg-Snell y GGX',
 'pillar': 'physics',
 'primary_kernel': 'skills/physics/p08/verify_p08_bragg_brdf.py',
 'reading_time': '11 MIN READ',
 'readouts': [{'label': 'Constructive Peak Wavelength',
               'label_es': 'Longitud de onda pico constructiva',
               'value': 'λ_peak = 588 nm at 0° (m = 2)',
               'value_es': 'λ_peak = 588 nm a 0° (m = 2)'},
              {'label': 'Angular Color-Flop Blue Shift',
               'label_es': 'Corrimiento al azul angular (flop)',
               'value': 'Δλ = −10.9 nm (at θ_i = 28°)',
               'value_es': 'Δλ = −10.9 nm (a θ_i = 28°)'},
              {'label': 'Fresnel–Cook Specular Gain',
               'label_es': 'Ganancia especular de Fresnel–Cook',
               'value': 'F ≈ 0.18 (fixed illustrative value) · GGX α_r = 0.04',
               'value_es': 'F ≈ 0.18 (valor ilustrativo fijo) · GGX α_r = 0.04'},
              {'label': 'Wave Interference Verdict',
               'label_es': 'Estado de banda visible (en θ_i)',
               'value': 'PEAK IN VISIBLE BAND (MODEL)',
               'value_es': 'PICO EN BANDA VISIBLE (MODELO)'}],
 'revisions': [{'date': '2026-11-14',
                'edition': 'REV 1.1',
                'opus': 'Review: numbers recomputed by hand from the stated law by an independent reviewer.',
                'summary': 'REV 1.1 (Redated 2026-11-14): Grounding revision. The numbers printed in REV 1.0 did '
                           'not follow from the folio law: 245 nm gives 600 nm, not 588 nm, and the shift at 28° is '
                           '−10.9 nm, not −24.2 nm. The film is now 240 nm read in second order, the color '
                           'descriptions match the computed wavelengths, and the page says that the law neglects '
                           'the half-wave phase shift on reflection. The interactive lab had its two sliders '
                           'swapped and is fixed.'},
               {'date': '2026-11-02',
                'edition': 'REV 1.0',
                'opus': 'Cross-model check: Checked Snell-Bragg cos(theta_t) = sqrt(1 - sin^2(theta_i)/n_f^2) '
                        'blue-shift trajectory across 0-75 deg.',
                'summary': 'REV 1.0 (Published 2026-11-02): Inaugural Volume IV electromagnetic '
                           'color wave monograph uniting Bragg thin-film interference, '
                           'Cook-Torrance microfacet BRDFs (DOI 10.1145/357290.357293), automotive '
                           'pearlescence, and Barragan matte stucco.'}],
 'scite': _SCITE,
 'sidenote_1': {'body': "A curved sports-car fender sweeps surface normals n(x) across "
                        "90° in one glance, turning sin²θ_i in the interference law into shifting wavelengths."
                        ' A flat 12-meter wall by Luis Barragán keeps one surface normal and '
                        'relies on Kubelka–Munk diffuse cavity bounces instead.',
                'kicker': 'SIDENOTE P.08-A · WHY CURVED CAR BODIES LOVE GONIOAPPARENT FLOP WHILE '
                          'WALLS LOVE MATTE'},
 'sidenote_2': {'body': 'The Bragg–Snell relation Δ_OPD = 2 d √(n² − sin²θ) used in pearlescent pigment models is the same optical path relation that thin-film interferometry uses to estimate the thickness of transparent layers such as the tear film.',
                'kicker': 'SIDENOTE P.08-B · SPECIFICATION PLATE · THIN-FILM INTERFEROMETRY IN '
                          'BIOPHYSICS'},
 'skill': {'description': 'AI-agnostic wave-optics and surface-physics skill for Bragg thin-film '
                          'interference, gonioapparent automotive pearlescent color flop, and '
                          'Cook-Torrance vs. Lambertian BRDF modeling.',
           'filename': 'color-wave-bragg-brdf-SKILL.md',
           'name': 'color-wave-bragg-brdf',
           'rules': ['Calculate thin-film optical path difference Delta_OPD = 2 * d_film * '
                     'sqrt(n_f^2 - sin^2(theta_i)) and second-order peak wavelength '
                     'lambda_peak(theta_i) = Delta_OPD / 2 (checked by skills/physics/p08/verify_p08_bragg_brdf.py).',
                     'Compute angular blue shift Delta_lambda(theta_i) = '
                     'lambda_peak(theta_i) - lambda_peak(0) and evaluate the [380, 780] nm visible-band status at lambda_peak(theta_i).',
                     'Decompose reflectance via Cook-Torrance BRDF f_r = k_d*(rho/pi) + '
                     'k_s*(D_GGX * F_Schlick * G_Smith) / (4*(n.l)*(n.v)), keeping normal-incidence air-to-TiO2 Fresnel F_0 ≈ 0.18 labeled as a fixed illustrative readout.']},
 'sliders': [{'label': 'Incident Viewing Angle (θ_i)',
              'label_es': 'Ángulo de visión incidente (θ_i)',
              'max': 75.0,
              'min': 0.0,
              'step': 1.0,
              'unit': '°',
              'value': 28.0},
             {'label': 'TiO₂ Nano-Oxide Film Thickness (d_film)',
              'label_es': 'Espesor de película de nano-óxido TiO₂ (d_film)',
              'max': 360.0,
              'min': 140.0,
              'step': 5.0,
              'unit': ' nm',
              'value': 240.0}],
 'slug': 'p08',
 'spec_plate': {'body': 'Illustrative three-stage basecoat-pearlescent-clearcoat model scenario (synthetic fluorophlogopite mica platelets coated with 240 nm rutile TiO2); ASTM E2539 specifies multiangle viewing geometries including 15°, 45°, and 110° aspecular angles.',
                'division': 'ASTM E2539 / AUTOMOTIVE & ARCHITECTURAL SPECTROPHOTOMETRY',
                'meta': 'Cook-Torrance BRDF (DOI 10.1145/357290.357293) · simplified thin-film condition (model)',
                'title': 'Multi-Angle (15° / 45° / 110°) Gonioapparent Pearlescent Clearcoat vs. '
                         'Mineral Matte Standard'},
 'status_badge': 'COLOR WAVE PHYSICS · REV 1.1',
 'steps': ['Stage 1 (Maxwell Transverse Electromagnetic Wave Packet): Incident white daylight '
           'carries continuous spectral modes λ ∈ [380, 780] nm across the clearcoat dielectric '
           'boundary.',
           'Stage 2 (Bragg–Snell Thin-Film Phase Addition): Inside a 240 nm TiO₂ nanolayer (n_f = 2.45) on mica platelets, Δ_OPD = 2 d √(n_f² − sin²θ_i) = m λ gives λ_peak = 588 nm at 0° in second order (m = 2).',
           'Stage 3 (Gonioapparent Automotive Blue-Shift Color Flop): Tilting θ_i '
           'from 0° to 65° shrinks √(n_f² − sin²θ_i), shifting λ_peak blueward by about −42 nm (−41.7 nm) for the 240 nm film.',
           'Stage 4 (Cook–Torrance Specular vs. Barragán Lambertian Limit): Low microfacet '
           "roughness (α_r = 0.04) concentrates metallic car highlights, while Barragán's calcite "
           'stucco (α_r = 0.88) scatters hue evenly.'],
 'subtitle': 'How transverse electromagnetic waves across visible wavelengths from 380 to 780 '
             'nanometers produce angle-dependent color flop in titanium dioxide and mica automotive '
             "pearlescent finishes via Bragg interference, contrasted with angle-invariant serenity in Luis Barragán's mineral lime walls.",
 'title': 'Electromagnetic Color Wave Physics: Bragg Thin-Film Interference, Gonioapparent '
          'Automotive Pearlescence & Barragán Stucco Optics',
 'volume': 4,
 'volume_code': 'VOL. 04',
 'word_count': '2,650 WORDS'}

LONGFORM_DATA = {'reading_time': '11 MIN READ',
 'word_count': '2,650 WORDS',
 'scite': _SCITE,
 'act1_title': 'Act I — Color Is an Electromagnetic Wave: From Thomas Young & Bragg Interference '
               'to Automotive Pearlescent Lacquers & Barragán Stucco',
 'act1_dropcap': 'In the first years of the nineteenth century, the English physician and polymath '
                 'Thomas Young argued before the Royal Society of London that light travels as a wave. '
                 'Isaac Newton had favored streams of tiny corpuscles. Young proposed instead that '
                 'color is a periodic vibration. Using measurements of the bright interference rings '
                 'seen in thin films and narrow air gaps, he estimated the wavelengths of visible '
                 'light. Violet was a rapid flutter scarcely four hundred nanometers from crest to '
                 'crest, while deep red stretched toward seven hundred nanometers. Six decades later, '
                 'James Clerk Maxwell showed that these luminous ripples are oscillating electric and '
                 'magnetic fields moving through space. That insight turned thin transparent layers '
                 'into optical instruments: alter the film thickness or tilt your gaze, and the '
                 'reflected color shifts without a drop of dye.',
 'act1_body': 'Compare two poles of human color craft: a pearlescent race-car fender and a '
              'sunlit Rosa Mexicano lime-stucco wall by Luis Barragán (Folio A.07). In a '
              'multi-layer automotive pearlescent coat, synthetic mica platelets coated '
              'with high-index titanium dioxide (refractive index 2.45, '
              'thickness about 180 to 320 nanometers) lie parallel to curved bodywork. '
              'Under the Young–Fresnel thin-film condition, the optical path difference between '
              'top and bottom reflections shrinks as the viewing angle tilts from straight-on '
              'toward grazing. Walking past a curved fender sweeps incidence from zero '
              'to seventy degrees. That tilt shifts the constructive peak toward shorter '
              "wavelengths ('blue-shift color flop') and couples with Cook & Torrance's "
              'microfacet Bidirectional Reflectance Distribution Function (BRDF, DOI '
              "10.1145/357290.357293). Barragán's coarse volcanic-lime plaster instead breaks "
              'specular coherence through Mie and Kubelka–Munk cavity scattering, keeping hue '
              'steady across viewing angles.',
 'pullquote': '"Walk around a pearlescent sports car and its curved bodywork shifts from yellow-gold toward green because oblique viewing shrinks the Bragg optical path '
              'difference; walk past a Luis Barragán stucco wall and its hue stands still like a '
              'monument."',
 'chronology': [('1801',
                 'Thomas Young presents his wave theory of light to the Royal Society and estimates visible wavelengths from thin-film interference; his double-slit experiment follows soon after.'),
                ('1865',
                 'James Clerk Maxwell shows light and color are transverse electromagnetic waves whose speed depends on the permittivity of the medium.'),
                ('1913',
                 'William Henry Bragg & William Lawrence Bragg relate crystal layer spacing and grazing angle to reflected wavelength; its refracted thin-film analogue governs the color shift modeled here.'),
                ('1982',
                 'Robert L. Cook & Kenneth E. Torrance formulate the physical microfacet BRDF (DOI '
                 '10.1145/357290.357293) governing metallic automotive and architectural '
                 'rendering.')],
 'act2_title': 'Act II — How It Actually Works: Bragg–Fresnel Thin-Film Wave Interference vs. '
               'Microfacet BRDF',
 'act2_intuition': 'For a dielectric TiO2-coated mica flake of thickness d_film and refractive '
                   'index n_f = 2.45 under planar clearcoat, this folio uses the simplified second-order relation '
                   'lambda_peak(theta_i) = (2 / m) * d_film * sqrt(n_f^2 - sin^2(theta_i)) with m = 2. '
                   'It omits the reflection phase jump; on low-index dielectric mica that jump replaces m by m - 1/2 '
                   '(giving 784 nm at 240 nm), so these wavelengths are simplified model values, not a pigment recipe. '
                   'Tilting external viewing angle theta_i from 0 deg to 65 deg shrinks cos(theta_t) and shifts lambda_peak '
                   "blueward by about 42 nm (−41.7 nm) for the 240 nm film ('gonioapparent flop'). "
                   'Meanwhile, a GGX/Smith variant of the Cook–Torrance microfacet BRDF, '
                   'f_r = k_d (rho / pi) + k_s (D_GGX * F_Fresnel * G_Smith) / (4 (n.l)(n.v)), '
                   "contrasts diffuse pigment scatter (Barragán's mineral stucco, illustrative alpha_r = 0.88) "
                   'with sharp specular lobes (automotive clearcoats, illustrative alpha_r = 0.04; '
                   'Readout 3 keeps air-to-TiO2 normal Fresnel F_0 ≈ 0.18 fixed). '
                   'Open spectral PDE solvers include DedalusProject/dedalus '
                   '(https://github.com/DedalusProject/dedalus, DOI 10.1103/PhysRevResearch.2.023068), '
                   'and references were checked in Scite (DOI 10.1162/qss_a_00146).',
 'act2_analogy': 'Everyday analogy: Think of a swirling soap bubble in sunlight or the '
                 'iridescent throat feathers of a hummingbird. Neither holds colorful ink. '
                 'Their shifting colors arise from light waves bouncing off the front and back '
                 'of a thin transparent skin. When the two reflections overlap crest to crest, '
                 'they amplify one vivid color and cancel others, shifting hue as you tilt your '
                 'head. The analogy stops at the refractive index and backing: a soap bubble is '
                 'water in air, whereas automotive pearlescent paint bonds high-index titanium '
                 'dioxide onto mica flakes beneath clearcoat.',
 'walkthrough': ['Experiment 1 (Automotive Gonioapparent Color Flop): Sweep Viewing Angle theta_i '
                 'from 0° to 68°. Watch tilted λ(θ_i) on Plate P.08-A and Δλ in Readout 2 shift blueward while Readout 1 holds the 0° baseline and Readout 3 keeps F ≈ 0.18 '
                 'fixed; Readout 4 checks whether λ(θ_i) stays in 380–780 nm.',
                 'Experiment 2 (TiO2 Nano-Coating Thickness Tuning): Drag Dielectric Oxide '
                 'Thickness d_film from 160 nm (0° model peak 392 nm, shifting into ultraviolet at steep tilt) to 310 nm '
                 '(0° model peak near 760 nm, deep red) and inspect the reflected wave.',
                 'Experiment 3 (Automotive Pearl vs. Barragán Stucco BRDF): Click Stages 1 to 4 to '
                 'compare Bragg thin-film phase addition, Cook–Torrance GGX microfacet lobes, '
                 "and Barragán's isotropic Lambertian scatter."],
 'act4_title': 'Act IV — Wave Optics in Design, AI Inverse Rendering & Upstream Discovery Threads',
 'act4_human_ai': 'Differentiable rendering pairs thin-film transfer-matrix models and Cook–Torrance microfacet BRDFs with neural scene representations so designers can preview gonioapparent paint and mineral facades under simulated daylight before mixing physical pigment.',
 'cf_bridge': 'Standalone Wave Physics Flagship & Cross-Pillar Thread: Folio P.08 bridges Folio '
              "A.07 (Barragán's pigment radiosity) and Folio M.08 (Riemannian color geometry). "
              'Upstream optical-physics thread: the Bragg–Snell path-difference relation '
              'Delta_OPD = 2 d sqrt(n^2 - sin^2 theta) behind pearlescent fender flop also '
              'underlies thin-film interferometry estimates of transparent layers such as the '
              'tear film. No measurement of that kind is made or cited in this folio.',
 'sources': ['Young, T. (1802). On the theory of light and colours (Bakerian Lecture). '
             'Philosophical Transactions of the Royal Society of London, 92, 12–48.',
             'Cook, R. L., & Torrance, K. E. (1982). A reflectance model for computer graphics. '
             'ACM Transactions on Graphics, 1(1), 7–24. DOI: 10.1145/357290.357293.',
             'Maile, F. J., Pfaff, G., & Reynders, P. (2005). Effect pigments—past, present and future. Progress in Organic Coatings, 54(3), 150–163.',
             'Born, M., & Wolf, E. (1999). Principles of Optics: Electromagnetic Theory of '
             'Propagation, Interference and Diffraction of Light (7th ed.). Cambridge University '
             'Press.',
             'Burns, K. J., Vasil, G. M., Oishi, J. S., Lecoanet, D., & Brown, B. P. (2020). '
             'Dedalus: A flexible framework for numerical simulations with spectral methods '
             '(DedalusProject/dedalus, https://github.com/DedalusProject/dedalus). Physical Review '
             'Research, 2(2), 023068. DOI: 10.1103/PhysRevResearch.2.023068.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Bragg thin-film '
        'wave interference on an automotive TiO2-mica pearlescent flake vs Cook-Torrance and '
        'Barragan Lambertian BRDF lobes" data-aria-en="Bragg thin-film wave interference on an automotive TiO2-mica pearlescent flake vs Cook-Torrance and Barragan Lambertian BRDF lobes" data-aria-es="Interferencia de Bragg en película delgada sobre '
        'una escama perlada de TiO2 y mica frente a lóbulos BRDF de Cook-Torrance y estuco mate de Barragán">\n'
        '            <rect x="45" y="95" width="295" height="32" fill="#2b50aa" '
        'fill-opacity="0.22" stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '            <rect x="45" y="127" width="295" height="22" fill="var(--tp-stone)" '
        'stroke="currentColor" stroke-width="1.5"/>\n'
        '            <line id="tp-p08-ray-in" x1="85" y1="32" x2="155" y2="95" stroke="#f59f00" '
        'stroke-width="2.5"/>\n'
        '            <line id="tp-p08-ray-ref1" x1="155" y1="95" x2="235" y2="32" '
        'stroke="var(--tp-verdigris)" stroke-width="2.5"/>\n'
        '            <line x1="155" y1="95" x2="188" y2="127" stroke="#f59f00" stroke-width="2" '
        'stroke-dasharray="3,2"/>\n'
        '            <line x1="188" y1="127" x2="221" y2="95" stroke="var(--tp-minium)" '
        'stroke-width="2" stroke-dasharray="3,2"/>\n'
        '            <line id="tp-p08-ray-ref2" x1="221" y1="95" x2="301" y2="32" '
        'stroke="var(--tp-minium)" stroke-width="2.5"/>\n'
        '            <text x="50" y="24" font-size="11" font-weight="600" '
        'fill="currentColor" data-en="Bragg Thin-Film Interference (Automotive TiO₂ Mica)" '
        'data-es="Interferencia de película delgada de Bragg (TiO₂-mica)">Bragg Thin-Film Interference (Automotive TiO₂ Mica)</text>\n'
        '            <text id="tp-p08-layer-text" x="55" y="115" font-size="10" fill="var(--tp-prussian)" '
        'data-en="TiO₂ Dielectric Layer (n_f = 2.45 · d_film = 240 nm)" '
        'data-es="Capa dieléctrica TiO₂ (n_f = 2.45 · d_film = 240 nm)">TiO₂ Dielectric '
        'Layer (n_f = 2.45 · d_film = 240 nm)</text>\n'
        '            <text x="55" y="142" font-size="9.5" fill="currentColor" '
        'data-en="Dielectric Mica Flake Substrate" data-es="Sustrato dieléctrico de mica">Dielectric Mica '
        'Flake Substrate</text>\n'
        '            <text id="tp-p08-lambda-text" x="50" y="176" font-size="10.0" '
        'font-weight="600" fill="var(--tp-verdigris)" '
        'data-en="Peak λ(0°) = 588 nm → λ(28°) = 577.1 nm (m = 2 · Δλ = −10.9 nm)" '
        'data-es="Pico λ(0°) = 588 nm → λ(28°) = 577.1 nm (m = 2 · Δλ = −10.9 nm)">'
        'Peak λ(0°) = 588 nm → λ(28°) = 577.1 nm (m = 2 · Δλ = −10.9 nm)</text>\n'
        '            <text x="50" y="196" font-size="9.5" fill="currentColor">Δ_OPD = 2 d √(n_f² − '
        'sin²θ_i) = m λ</text>\n'
        '            <line x1="365" y1="22" x2="365" y2="195" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="385" y="24" font-size="11" font-weight="600" '
        'fill="currentColor" data-en="BRDF Polar Lobes: Automotive vs. Barragán Stucco" '
        'data-es="Lóbulos polares BRDF: auto vs. estuco de Barragán">BRDF Polar Lobes: Automotive vs. Barragán Stucco</text>\n'
        '            <line x1="400" y1="168" x2="645" y2="168" stroke="currentColor" '
        'stroke-width="2"/>\n'
        '            <path d="M 435 168 A 85 85 0 0 1 605 168" fill="none" '
        'stroke="var(--tp-minium)" stroke-width="2.2" stroke-dasharray="4,3"/>\n'
        '            <path id="tp-p08-specular-lobe" d="M 520 168 Q 555 85 618 42 Q 585 125 520 '
        '168" fill="var(--tp-verdigris)" fill-opacity="0.24" stroke="var(--tp-verdigris)" '
        'stroke-width="2.5"/>\n'
        '            <text x="412" y="96" font-size="9.5" fill="var(--tp-minium)" '
        'data-en="Barragán Matte Lime (Lambertian)" data-es="Cal mate de Barragán (lambertiano)">Barragán Matte '
        'Lime (Lambertian)</text>\n'
        '            <text x="535" y="54" font-size="9.5" fill="var(--tp-verdigris)" '
        'data-en="Cook–Torrance Metallic Lobe" data-es="Lóbulo especular Cook–Torrance">Cook–Torrance '
        'Metallic Lobe</text>\n'
        '          </svg>',
 'act1_plain_bridge': 'Think of sunlight not as a rigid beam, but as ripples crossing a pond. White '
                      'daylight carries ripples of every visible color at once. Most everyday surfaces '
                      'rely on chemical dyes or pigments that soak up some colors and bounce back the '
                      'rest. Structural color works differently. It needs no dye at all. Coat a '
                      'microscopic mineral flake with an ultra-thin transparent film, and incoming '
                      'light waves bounce off both the front face and the back face. When those two '
                      'reflected ripples line up crest to crest, they reinforce one vivid hue while '
                      'canceling the others. Because the wave path inside the film depends on your '
                      'viewing angle, tilting your head changes which color survives. Walk past a '
                      'curved pearlescent sports-car fender in bright sunlight, and that shifting path '
                      'moves the sheen from warm gold toward green.',
 'act1_stakes': "From Newton's glass rings to dielectric mirrors, thin-film interference reshaped "
                'optics. At visible wavelengths, treating surfaces as flat mirrors fails. Uneven '
                'flake thickness or rough facets collapse phase coherence into a gray haze. '
                'Automotive paints and architectural coatings balance specular coherence against '
                'diffuse scattering. Drift the oxide thickness by fifteen nanometers, and the '
                "model's second-order peak shifts by about 37 nanometers, moving gold toward "
                'yellow-green. Ray models miss these shifts without phase addition across layered '
                'boundaries, making nanometer tolerances and microfacet distributions central to '
                'rendering and optical coatings.',
 'act2_plain_primer': 'Two sliders steer this wave behavior. The first is the Incident Viewing '
                      'Angle. Looking straight at the surface sends light steeply through the film '
                      'to produce a warm gold tone. Tilting toward a glancing angle along a fender '
                      'shortens the internal optical path, shifting the peak toward shorter green '
                      'wavelengths. The second slider is Nano-Oxide Film Thickness. Thickening the '
                      'oxide layer lengthens the round-trip path, moving the normal-incidence peak '
                      'from ultraviolet through visible light into the infrared, while the status '
                      'readout checks whether the tilted peak stays inside the visible band.',
 'distill_diagram': {'analogy_title': 'Sunlight on an Iridescent Soap Bubble',
                     'analogy_sub': 'Bouncing wave crests align into vivid color without any dye',
                     'force_a_title': 'Viewing Angle θ_i',
                     'force_a_sub': 'Shortens optical path and drives blue-shift color flop',
                     'force_b_title': 'Oxide Film Thickness d_film',
                     'force_b_sub': 'Sets baseline constructive resonance wavelength across film',
                     'threshold_title': 'Specular Wave Coherence vs. Diffuse Scattering',
                     'threshold_pass': 'Phase-matched constructive interference with sharp '
                                       'metallic flop',
                     'threshold_fail': 'Random microfacet phase cancellation yielding isotropic '
                                       'matte'},
 'act2_deepening': 'Across stratified dielectrics, reflection follows the Fresnel coefficients and '
                   'transfer matrices. At the boundary from clearcoat resin (n = 1.50) into '
                   'titanium dioxide (n = 2.45), the top reflection picks up a half-wave phase '
                   'jump, while the internal ray traverses the high-index layer twice. On a '
                   'lower-index dielectric mica flake, including that single jump replaces m with '
                   'm - 1/2 (shifting 240 nm in second order to 784 nm), whereas a metallic backing '
                   'adds a complex phase shift. The Deep Lab sliders omit boundary phase jumps for '
                   'simplicity, while the soap-film playground above (n = 1.38 in air) includes one. '
                   'Meanwhile, a microfacet normal distribution (Beckmann in Cook & Torrance 1982; '
                   'GGX, D_GGX) counts facets aligned with the half-vector, and Smith shadowing '
                   'limits grazing reflectance. Across a curved fender, sweeping surface normals turn '
                   'sqrt(n_f^2 - sin^2(theta_i)) into a continuous color gradient.',
 'act4_deepening': 'Trial and error alone is slow. In computer vision and materials science, '
                   'researchers pair differentiable wave-optics renderers with neural scene models '
                   'for inverse optical design. Inverse rendering fits microfacet BRDF and thin-film '
                   'transfer-matrix parameters to multi-angle photographs, estimating candidate '
                   'platelet thickness and tilt distributions under stated assumptions. An open '
                   'question in computational optics is whether multi-layer dielectric films may '
                   'produce multi-band color shifts without toxic heavy metals or dye fade. '
                   'Simulated wave-optics pipelines let designers test mineral finishes and '
                   'reflective coatings before mixing physical batches.'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what electromagnetic light waves interfering inside a '
        'gonioapparent pearlescent sports car fender beside a matte Rosa Mexicano and cobalt '
        'architectural stucco wall would look like (artistic impression, not a measured structure)',
 'caption': 'Conceptual Vision Plate P.08-V (Imagining What It Would Look Like) · Artistic '
            'wave-optics visualization imagining Bragg thin-film interference across a curved '
            "pearlescent automotive fender ('color flop') beside the isotropic "
            'Lambertian scatter of a Luis Barragán mineral lime wall.'}

DISPATCH = {'kicker': 'FRONTIER WAVE OPTICS DISPATCH · BRAGG THIN-FILM PEARLESCENCE VS. BARRAGÁN LAMBERTIAN '
           'STUCCO',
 'headline': 'Electromagnetic Interference & Cook–Torrance Microfacet BRDFs Unite Automotive Paint '
             'Flop and Architectural Pigments',
 'body': "Coupling Bragg–Snell thin-film interference with Cook & Torrance's physical "
         'microfacet BRDF (ACM Trans. Graph. DOI 10.1145/357290.357293) shows why TiO2-coated '
         "mica platelets on curved bodywork shift the model peak by about −42 nm between 0° and 65° ('color flop')"
         ", whereas Luis Barragán's porous calcite walls keep hue steady across viewing angles."}

META_3D = ('Bragg Thin-Film Interference & Pearlescent Goniochromism',
 'X: Viewing Angle θ_1 (0°–65°) · Z: Mica TiO₂ d_film · Y: Constructive Wavelength λ_max & Flip')

ES_TRANSLATION = {'title_es': 'Física de Ondas Electromagnéticas del Color: Interferencia de Bragg en Película '
             'Delgada, Perlado Automotriz y Óptica de Estuco de Barragán',
 'subtitle_es': 'Cómo las ondas electromagnéticas transversales en longitudes de onda visibles '
                'de 380 a 780 nanómetros producen cambio de color angular en acabados automotrices '
                'perlados de dióxido de titanio y mica mediante interferencia de Bragg, frente a la '
                'serenidad invariante de los muros de cal de Luis Barragán.',
 'why_es': 'Una pompa de jabón o la pluma de un colibrí no contienen tintes: sus colores '
           'iridiscentes nacen cuando las ondas de luz rebotan en las caras superior e inferior de '
           'una nanolámina transparente y suman sus crestas.',
 'bridge_es': 'La misma relación de diferencia de camino en película delgada es la que usa la interferometría para estimar el espesor de capas transparentes, como la película lagrimal. Este folio no realiza ni cita mediciones de ese tipo.',
 'plain_es': 'Piensa en la luz del sol no como un rayo rígido, sino como olas que cruzan un '
             'estanque. La luz blanca del día lleva olas de todos los colores visibles a la vez. '
             'La mayoría de las superficies cotidianas dependen de tintes o pigmentos químicos que '
             'absorben unos colores y reflejan el resto. El color estructural funciona de otra '
             'manera. No necesita ni una gota de tinte. Recubre una laminilla mineral microscópica '
             'con una película transparente ultrafina, y las ondas de luz rebotan tanto en la cara '
             'frontal como en la trasera. Cuando esas dos olas reflejadas coinciden cresta con '
             'cresta, refuerzan un matiz vivo y anulan los demás. Como el trayecto dentro de la '
             'película depende del ángulo desde donde miras, inclinar la cabeza cambia el color '
             'que sobrevive. Camina junto a la salpicadera curva de un auto deportivo perlado bajo '
             'el sol, y ese cambio de trayecto desplaza el brillo del dorado cálido hacia el verde.',
 'deep_es': 'El color electromagnético equilibra la interferencia constructiva en películas '
            'delgadas de Bragg con la dispersión difusa en microfacetas rugosas. El primer control '
            'ajusta el ángulo de visión: mirar de reojo una salpicadera curva acorta la trayectoria '
            'óptica y corre el pico hacia el azul. El segundo regula el espesor nanométrico de '
            'TiO2 que fija el tono base. El umbral crítico separa la coherencia especular perlada '
            'de la dispersión difusa del estuco de Luis Barragán: el esmalte concentra el brillo '
            'en un ángulo estrecho, mientras la rugosidad mineral desordena la fase y sostiene un '
            'tono sereno.',
 'act1_dropcap_es': 'A principios del siglo XIX, el médico y polímata inglés Thomas Young sostuvo ante la Royal Society de Londres que la luz viaja como una onda. Isaac Newton había favorecido corrientes de diminutos corpúsculos. Young propuso en cambio que el color es una vibración periódica. A partir de mediciones de los anillos brillantes de interferencia observados en películas delgadas y finas brechas de aire, estimó las longitudes de onda de la luz visible. El violeta era una oscilación rápida de apenas cuatrocientos nanómetros de cresta a cresta, mientras que el rojo profundo se extendía hacia los setecientos nanómetros. Seis décadas más tarde, James Clerk Maxwell mostró que estas ondulaciones luminosas son campos eléctricos y magnéticos oscilantes que se propagan por el espacio. Esa idea convirtió a las capas delgadas transparentes en instrumentos ópticos: cambia el espesor de la película o inclina la mirada, y el color reflejado vira sin una sola gota de tinte.',
 'act1_body_es': "Comparemos dos polos del arte del color: la salpicadera perlada de un auto de carreras y un muro de estuco en Rosa Mexicano de Luis Barragán (Folio A.07). En un recubrimiento automotriz perlado, plaquetas de mica sintética cubiertas con dióxido de titanio de alto índice (índice 2.45, espesor aproximado de 180 a 320 nanómetros) yacen paralelas a la carrocería curva. Bajo la condición de película delgada de Young y Fresnel, la diferencia de camino óptico entre las caras superior e inferior disminuye cuando la vista pasa de frontal a rasante. Al caminar junto a una salpicadera curva, la incidencia barre de cero a setenta grados, corriendo el pico constructivo hacia longitudes de onda más cortas ('blue-shift color flop') en conjunto con la BRDF de microfacetas de Cook y Torrance (DOI 10.1145/357290.357293). El estuco de cal volcánica de Barragán rompe esa coherencia especular mediante dispersión de cavidades de Mie y Kubelka–Munk, sosteniendo el matiz en todo ángulo.",
 'act1_stakes_es': 'Desde los anillos de vidrio de Newton hasta los espejos dieléctricos, la interferencia en película delgada transformó la óptica. En longitudes de onda visibles, tratar las superficies como espejos planos falla: un espesor irregular o facetas rugosas colapsan la coherencia de fase en una bruma gris. Las pinturas automotrices y los recubrimientos arquitectónicos equilibran coherencia especular y dispersión difusa. Variar quince nanómetros el espesor dieléctrico desplaza el pico de segundo orden del modelo unos 37 nanómetros, del dorado al amarillo verdoso. Ningún modelo de rayos captura estos giros sin sumar fases en fronteras apiladas, base del renderizado físico y de los recubrimientos ópticos.',
 'pullquote_es': '"Camina alrededor de un auto deportivo perlado y su carrocería curva cambiará de amarillo dorado hacia verde porque la visión oblicua reduce la diferencia de camino óptico de Bragg; pasa frente a un muro de estuco de Luis Barragán y su tono permanecerá inmóvil como un monumento."',
 'act2_analogy_es': 'Piensa en una pompa de jabón al sol o en las plumas iridiscentes de un colibrí. Ninguna contiene tinta de color. Sus tonos cambiantes nacen de ondas de luz que rebotan en las caras frontal y trasera de una película transparente. Cuando ambas reflexiones coinciden cresta con cresta, refuerzan un color vivo y anulan los demás, cambiando el matiz al inclinar la cabeza. La analogía termina en el índice de refracción y el soporte: una pompa de jabón es agua en aire, mientras que la pintura perlada deposita dióxido de titanio de alto índice sobre mica bajo barniz transparente.',
 'act2_plain_primer_es': 'Aquí el color depende del ángulo y del espesor. El primero es el Ángulo de Visión Incidente. Cuando observas la superficie recubierta de frente, la luz cruza la película con mayor recorrido y produce un tono dorado cálido. Al inclinar la vista hacia un ángulo rasante sobre la salpicadera, el camino interno se acorta y desplaza el pico hacia tonos verdes más cortos. El segundo control es el Espesor de la Película de Nano-Óxido: engrosar la capa alarga el viaje de ida y vuelta desde el ultravioleta hasta el infrarrojo, y el indicador comprueba si el pico inclinado sigue en la banda visible.',
 'act2_intuition_es': "Para una escama de mica recubierta de TiO2 de espesor d_film e índice n_f = 2.45 bajo barniz plano, este folio usa la relación simplificada de segundo orden lambda_peak(theta_i) = (2 / m) * d_film * sqrt(n_f^2 - sin^2(theta_i)) con m = 2. Omite el salto de fase por reflexión; sobre mica dieléctrica de menor índice ese salto cambia m por m - 1/2 (dando 784 nm a 240 nm), así que estas cifras son valores de modelo y no una receta de pigmento. Subir theta_i de 0° a 65° reduce cos(theta_t) y corre lambda_peak al azul unos 42 nm (−41.7 nm) en la película de 240 nm ('flop gonioaparente'). La variante GGX/Smith de la BRDF de Cook–Torrance, f_r = k_d (rho / pi) + k_s (D_GGX * F_Fresnel * G_Smith) / (4 (n.l)(n.v)), separa el lóbulo difuso del estuco de Barragán (alpha_r = 0.88 ilustrativo) del lóbulo especular automotriz (alpha_r = 0.04 ilustrativo; la lectura 3 mantiene fijo F_0 ≈ 0.18 aire-TiO2). Entre los resolvedores espectrales abiertos está DedalusProject/dedalus (https://github.com/DedalusProject/dedalus, DOI 10.1103/PhysRevResearch.2.023068), con citas verificadas en Scite (DOI 10.1162/qss_a_00146).",
 'act2_deepening_es': 'En medios dieléctricos estratificados, la reflexión sigue los coeficientes de Fresnel y matrices de transferencia. En la frontera entre barniz (n = 1.50) y dióxido de titanio (n = 2.45), el rayo externo sufre un salto de fase de media onda y el interno cruza dos veces la nanocapa. Sobre mica dieléctrica de menor índice, sumar ese salto cambia m por m - 1/2 (784 nm a 240 nm en segundo orden), mientras que un soporte metálico introduce fase compleja. Los deslizadores del laboratorio omiten ese salto por simplicidad, pero el juego de película de jabón (n = 1.38 en aire) sí lo incluye. Además, la distribución de microfacetas (Beckmann en Cook y Torrance 1982; GGX, D_GGX) y el sombreado de Smith acotan el brillo rasante, volviendo sqrt(n_f^2 - sin^2(theta_i)) un gradiente vivo sobre una salpicadera curva.',
 'act4_human_ai_es': 'El renderizado diferenciable combina matrices de transferencia de película delgada y BRDF de Cook–Torrance con escenas neuronales para previsualizar pinturas gonioaparentes y fachadas minerales bajo luz diurna simulada antes de mezclar pigmento físico.',
 'act4_deepening_es': 'En visión computacional y ciencia de materiales, los renderizadores ondulatorios diferenciables se combinan con modelos neuronales para el diseño óptico inverso. Estos métodos ajustan parámetros de BRDF de microfacetas y matrices de transferencia a fotografías multiángulo para estimar espesores y orientaciones de plaquetas. Una pregunta abierta en óptica computacional es diseñar películas dieléctricas multicapa que produzcan cambios de color multibanda sin metales pesados tóxicos ni degradación de tintes, probando acabados minerales y recubrimientos reflectantes antes de fabricar lotes físicos.',
 'disc_body_es': "Acoplar la interferencia de Bragg–Snell con la BRDF física de microfacetas de Cook y Torrance (ACM Trans. Graph. DOI 10.1145/357290.357293) muestra por qué las plaquetas de mica con TiO2 en carrocerías curvas desplazan el pico del modelo unos −42 nm entre 0° y 65° ('color flop'), mientras que los muros de cal de Luis Barragán mantienen el matiz estable en todo ángulo.",
 'steps_es': [
     'Etapa 1 (Paquete de onda electromagnética transversal de Maxwell): La luz blanca del día transporta modos continuos λ ∈ [380, 780] nm a través de la frontera dieléctrica del barniz.',
     'Etapa 2 (Suma de fase de película delgada de Bragg–Snell): En una nanocapa de TiO₂ de 240 nm (n_f = 2.45) sobre mica, Δ_OPD = 2 d √(n_f² − sin²θ_i) = m λ da λ_peak = 588 nm a 0° en segundo orden (m = 2).',
     'Etapa 3 (Flop de color hacia el azul gonioaparente): Inclinar θ_i de 0° a 65° reduce √(n_f² − sin²θ_i), corriendo λ_peak al azul unos −42 nm (−41.7 nm) en la película de 240 nm.',
     'Etapa 4 (Límite especular de Cook–Torrance vs. Lambertiano de Barragán): Baja rugosidad (α_r = 0.04) concentra brillos metálicos, mientras el estuco de calcita de Barragán (α_r = 0.88) dispersa el matiz de forma pareja.',
 ],
 'rules_es': [
     'Calcular la diferencia de camino óptico Delta_OPD = 2 * d_film * sqrt(n_f^2 - sin^2(theta_i)) y el pico de segundo orden lambda_peak(theta_i) = Delta_OPD / 2 (verificado por skills/physics/p08/verify_p08_bragg_brdf.py).',
     'Calcular el corrimiento al azul Delta_lambda(theta_i) = lambda_peak(theta_i) - lambda_peak(0) y evaluar la banda visible [380, 780] nm en lambda_peak(theta_i).',
     'Descomponer la reflectancia con la BRDF de Cook-Torrance f_r = k_d*(rho/pi) + k_s*(D_GGX * F_Schlick * G_Smith) / (4*(n.l)*(n.v)), manteniendo F_0 ≈ 0.18 aire-TiO2 como valor ilustrativo fijo.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Flop gonioaparente automotriz): Desplaza el ángulo theta_i de 0° a 68°. Observa cómo λ(θ_i) en la Lámina P.08-A y Δλ en la lectura 2 corren hacia el azul mientras la lectura 1 conserva la base a 0°, la lectura 3 mantiene F ≈ 0.18 fijo y la lectura 4 evalúa si λ(θ_i) sigue en 380–780 nm.',
     'Experimento 2 (Espesor de TiO2): Arrastra d_film de 160 nm (pico a 0° de 392 nm, que pasa al ultravioleta en inclinación rasante) a 310 nm (pico a 0° cercano a 760 nm, rojo profundo) e inspecciona la onda reflejada.',
     'Experimento 3 (Perla automotriz vs. estuco de Barragán): Recorre las etapas 1 a 4 para comparar la suma de fase de Bragg, los lóbulos GGX de Cook–Torrance y la dispersión lambertiana de Barragán.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Luz solar en una burbuja de jabón iridiscente',
     'analogy_sub': 'Las crestas de las ondas que rebotan se alinean en colores vívidos sin necesidad de colorantes',
     'force_a_title': 'Ángulo de visión θ_i',
     'force_a_sub': 'Acorta el camino óptico e impulsa el efecto flop de color hacia el azul',
     'force_b_title': 'Espesor de la película de óxido d_film',
     'force_b_sub': 'Establece la longitud de onda de resonancia constructiva base a través de la película',
     'threshold_title': 'Coherencia de onda especular vs. Dispersión difusa',
     'threshold_pass': 'Interferencia constructiva con fase coincidente y efecto flop metálico nítido',
     'threshold_fail': 'Cancelación de fase de microfacetas aleatorias que produce un acabado mate isotrópico',
 },
 'sidenote_1_es': {
     'body': 'La salpicadera curva de un auto deportivo barre las normales n(x) hasta 90° de un vistazo, volviendo sin²θ_i una escultura de tonos cambiantes. Un muro plano de 12 metros de Luis Barragán mantiene una sola normal y recurre a rebotes difusos de Kubelka–Munk.',
     'kicker': 'NOTA LATERAL P.08-A · POR QUÉ LAS CARROCERÍAS CURVAS AMAN EL EFECTO FLOP GONIOAPARENTE MIENTRAS QUE LOS MUROS AMAN EL ACABADO MATE',
 },
 'sidenote_2_es': {
     'body': 'La relación de Bragg–Snell Δ_OPD = 2 d √(n² − sin²θ) usada en modelos de pigmentos perlados es la misma relación de camino óptico que emplea la interferometría de película delgada para estimar el espesor de capas transparentes, como la película lagrimal.',
     'kicker': 'NOTA LATERAL P.08-B · PLACA DE ESPECIFICACIONES · INTERFEROMETRÍA DE PELÍCULA DELGADA EN BIOFÍSICA',
 },
}
