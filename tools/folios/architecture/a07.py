#!/usr/bin/env python3
"""Folio A.07 (ARCHITECTURE): Luis Barragán's Chromatic Tectonics, Kubelka–Munk Pigment Radiosity & Emotional Spatial Wavefields."""
from __future__ import annotations

SLUG = 'a07'

PILLAR = 'architecture'

_SCITE_RECORD = {
    'doi': '10.1364/JOSA.38.000448',
    'fetched_on': '2026-12-26',
    'citing_publications': 2962,
    'total_smart_citations': 1237,
    'supporting': 15,
    'mentioning': 1211,
    'contrasting': 0,
    'unclassified': 11,
    'retracted': False,
    'summary': (
        'Scite index entry [observed: Scite ML citation classification, accessed 2026-12-26; '
        'Nicholson et al. 2021, DOI 10.1162/qss_a_00146] for Kubelka, New Contributions to the '
        'Optics of Intensely Light-Scattering Materials Part I (DOI 10.1364/JOSA.38.000448): '
        '2,962 citing publications (distinct from 1,237 indexed citation statements: 15 supporting, '
        '1,211 mentioning, 0 contrasting, 11 unclassified) and no retraction notice. Counts describe '
        "that 1948 optics paper, not architecture or this folio's model numbers."
    ),
}

FOLIO = {
    'folio_id': 'A.07',
    'slug': 'a07',
    'pillar': 'architecture',
    'category_code': 'A',
    'title': "Luis Barragán's Chromatic Tectonics, Kubelka–Munk Pigment Radiosity & Emotional Spatial Wavefields",
    'subtitle': (
        "An architectural-optics explanation, not a specification or lighting design method: how Luis Barragán, "
        "Jesús 'Chucho' Reyes Ferreira (Zanco 2001), and Josef Albers (1963) connect to Kubelka–Munk scattering "
        '(DOI 10.1364/JOSA.38.000448) and diffuse radiosity (DOI 10.1145/800031.808601).'
    ),
    'date_published': '2026-11-02',
    'date_redated': '2026-11-14',
    'current_edition': 'REV 1.1',
    'status_badge': 'CHROMATIC ARCHITECTURE · REV 1.1',
    'primary_kernel': 'skills/architecture/a07/verify_a07_kubelka_munk_radiosity.py',
    'kernel_verdict': 'Checked against stdlib Kubelka–Munk & radiosity script',
    'kernel_verdict_es': 'Comprobado con el script stdlib de Kubelka–Munk y radiosidad',
    'governing_law': 'K/S = (1 − R_∞)² / (2 R_∞) · B(x,λ) = E(x,λ) + ρ(x,λ) ∫ B(y,λ) F(x,y) dA_y · CSI 09 24 00',
    'governing_law_latex': (
        r"\frac{K}{S} = \frac{(1 - R_\infty)^2}{2 R_\infty}, \\ B(x,\lambda) = E(x,\lambda) \\ "
        r"+ \rho(x,\lambda)\int B(y,\lambda) F(x,y)\,dA_y, \\ \mathrm{CSI\;09\;24\;00}"
    ),
    'colophon': {
        'identifier': 'A.07 · Barragán Chromatic Tectonics & Radiosity · Teaching Model',
        'kernels': 'Kubelka–Munk Two-Flux Reflectance · Collapsed Diffuse Radiosity Series',
        'benchmarks': 'Model values: R_∞ = 0.389 at K/S = 0.48 · +31.1% gain at F_12 = 0.61 · cot 42.0° = 1.11',
        'bridge': 'Mineral Stucco Radiosity ↔ P.08 Thin-Film Optics & M.08 Color Geodesics',
    },
    'sliders': [
        {
            'label': 'Incident Solar Elevation (θ_sun)',
            'min': 15.0,
            'max': 75.0,
            'step': 1.0,
            'value': 42.0,
            'unit': '°',
        },
        {
            'label': 'Kubelka–Munk Pigment Ratio (K/S)',
            'min': 0.05,
            'max': 2.5,
            'step': 0.01,
            'value': 0.48,
            'unit': 'K/S = ',
        },
    ],
    'steps': [
        'Stage 1 (Corridor Filtering, Coelho 2015, DOI 10.4000/ambiances.606): In Casa Gilardi (1976), '
        'yellow corridor glass filters short-wave blue daylight; 582 nm is an unmeasured model choice.',
        'Stage 2 (Kubelka–Munk Reflectance, DOI 10.1364/JOSA.38.000448): At K/S = 0.48, thick matte '
        'reflectance R_∞ = 1 / (1 + K/S + √((K/S)² + 2 K/S)) = 0.3889 (0.389 rounded).',
        'Stage 3 (Collapsed Radiosity Series, cf. Goral et al. 1984, DOI 10.1145/800031.808601): With '
        'assumed return F_12 = 0.61, 1 / (1 − R_∞ F_12) − 1 gives +31.1% (illustrative model).',
        'Stage 4 (Direct Beam Tilt & Parallax): Collimated rays at θ_sun = 42.0° give vertical-to-horizontal '
        'irradiance ratio cot θ_sun = 1.11; Torres de Satélite rise to ~52 m (DOI 10.1111/j.1531-314X.2008.00234.x).',
    ],
    'readouts': [
        {'label': 'Kubelka–Munk Reflectance (R_∞, Model)', 'value': '0.389 (at K/S = 0.48, model)'},
        {'label': 'Inter-Reflection Gain (Illustrative)', 'value': '+31.1% (assumed F_12 = 0.61, model)'},
        {'label': 'Direct Wall / Pool Ratio (cot θ_sun, Model)', 'value': 'cot 42.0° = 1.11 (615 · 465 nm fixed)'},
        {'label': 'Surface & Scope Boundary (Fixed Text)', 'value': 'LAMBERTIAN MODEL · NOT A DESIGN SPEC (FIXED TEXT)'},
    ],
    'spec_plate': {
        'division': 'EXPLANATORY OPTICS MODEL · CSI 09 24 00 / 09 91 00 (NOT A DESIGN SPEC)',
        'title': 'Illustrative Concept: Carbonated Lime Plaster & Mineral Pigment Scattering',
        'body': (
            'Explanatory note, not a plaster or coating specification: slaked lime carbonates to porous calcite '
            '(Cultrone et al. 2005, DOI 10.1016/j.cemconres.2004.12.012) with vapor permeability (Isebaert et al. '
            '2016, DOI 10.1617/s11527-016-0829-1; Parra-Fernández & Varas-Muriel 2025, DOI 10.3989/mc.2025.379124). '
            'None of these model numbers may be used on a real building.'
        ),
        'meta': 'Explanatory model, not a specification · K/S = 0.48 and 85° gloss < 2 GU are unmeasured assumptions',
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE A.07-A · BARRAGÁN, CHUCHO REYES & TORRES DE SATÉLITE',
        'body': (
            "Painter Jesús 'Chucho' Reyes Ferreira shaped Luis Barragán's palette (Zanco 2001). Torres de "
            'Satélite (1957–58), with Mathias Goeritz, rises to about 52 m beside a highway (Pelletier 2008, '
            'DOI 10.1111/j.1531-314X.2008.00234.x).'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.07-B · CARBONATED LIME CONCEPT (NOT A SPEC)',
        'body': (
            'Carbonated lime plaster forms porous calcite (Cultrone et al. 2005, DOI '
            '10.1016/j.cemconres.2004.12.012) that transmits water vapor (Parra-Fernández & Varas-Muriel 2025, '
            'DOI 10.3989/mc.2025.379124) and scatters light diffusely (Kubelka 1948, DOI 10.1364/JOSA.38.000448).'
        ),
    },
    'skill': {
        'filename': 'barragan-kubelka-munk-radiosity-SKILL.md',
        'name': 'barragan-kubelka-munk-radiosity',
        'description': (
            'Explanatory architectural-optics companion for Kubelka-Munk two-flux pigment reflectance and '
            'simplified diffuse enclosure radiosity. Explanation only, not a building specification or design method.'
        ),
        'rules': [
            'Scope boundary — explanation only, not an architectural, plaster, or daylighting design method; '
            'none of its assumed numbers (K/S = 0.48, F_12 = 0.61, 615/465/582 nm) may be used on a real building.',
            'Kubelka-Munk reflectance — compute thick-layer diffuse reflectance R_inf = 1 / (1 + x + sqrt(x^2 + 2x)) '
            'for x = K/S > 0 (Kubelka 1948, DOI 10.1364/JOSA.38.000448), giving 0.389 at K/S = 0.48.',
            'Collapsed radiosity & fixed text — 1 / (1 - R_inf * F_12) - 1 (+31.1% at F_12 = 0.61) idealizes '
            'matte surfaces (cf. Goral et al. 1984, DOI 10.1145/800031.808601); cot(theta_sun) tilts the beam '
            'while 615/465 nm and Readout 4 stay fixed text.',
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.1',
            'date': '2026-11-14',
            'summary': (
                'REV 1.1 (Redated 2026-11-14): Grounding revision. The Kubelka–Munk reflectance at K/S = 0.48 '
                'is corrected from 0.391 to 0.389 (and 0.21 to 0.22 at K/S = 1.40), and the chroma gain (+31.1% '
                'at F_12 = 0.61) is now labeled an illustrative value with its assumed view factor. Claims that '
                'tuned color regulates melanopsin pathways and calms patients, the PASS verdict, unsourced '
                'anecdotes (gouache tests, 80 km/h) and an invented-looking quotation are withdrawn; two uncited '
                'sources were removed.'
            ),
            'opus': (
                'Review: references checked by DOI in Crossref and the Scite index; Scite found no paper '
                'supporting a saturation gain from inter-reflection, so it is labeled the folio\'s own model.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-02',
            'summary': (
                'REV 1.0 (Published 2026-11-02): Inaugural Volume IV architectural color monograph uniting Luis '
                "Barragan's Casa Gilardi & Torres de Satelite, Josef Albers's Interaction of Color, and Paul "
                "Kubelka's radiative scattering law (DOI 10.1364/JOSA.38.000448)."
            ),
            'opus': (
                'Initial model review (2026-11-02; Gemini 4 Argon + Qwen 3.8 27B). Its earlier \'verified\' '
                'wording is withdrawn in REV 1.1: R_inf at K/S = 0.48 is 0.389, not 0.3912, and the cavity '
                'amplification was not computed.'
            ),
        },
    ],
    'volume': 4,
    'volume_code': 'VOL. 04',
    'reading_time': '19 MIN READ',
    'word_count': '4,280 WORDS',
    'scite': dict(_SCITE_RECORD),
}

LONGFORM_DATA = {
    'reading_time': '19 MIN READ',
    'word_count': '4,280 WORDS',
    'scite': dict(_SCITE_RECORD),
    'why_it_matters': (
        'Sunlight hitting a matte colored courtyard wall does not stop at one surface: porous lime grains scatter '
        'filtered light across neighboring planes, while calm water actually reflects like a mirror.'
    ),
    'act1_title': "Act I — Luis Barragán's Courtyard Walls, Chucho Reyes, Josef Albers & Diffuse Light",
    'act1_dropcap': (
        'In Casa Gilardi in the Tacubaya neighborhood of Mexico City, completed in 1976, a narrow corridor with '
        'yellow glass leads into a quiet indoor dining room and pool. Inside that room, a freestanding red wall '
        'rises straight out of blue water while a shaft of Mexican daylight cuts across the surface. Luis Barragán '
        'trained as an engineer in Guadalajara and spent decades shaping enclosed gardens, rough plastered walls, '
        'and fountains saturated with mineral color. When he accepted the Pritzker Architecture Prize in 1980, he '
        'spoke of beauty, silence, solitude, and serenity in architecture. Two close friends helped form that '
        'visual language: the Guadalajara painter Jesús Reyes Ferreira and the sculptor Mathias Goeritz, who wrote '
        'a 1953 manifesto calling for emotional architecture. This folio offers an optical explanation of how '
        'matte colored walls exchange daylight, not an architectural specification or lighting design method.'
    ),
    'act1_plain_bridge': (
        'In plain words: shiny plastic paint behaves like a shallow mirror and throws harsh white glare off a '
        'smooth surface film. Traditional slaked lime plaster behaves differently as it dries in air. It hardens '
        'into a microscopic porous network of pale calcite crystals (Cultrone et al. 2005). Sunlight enters that '
        'rough mineral skin, bounces among crystal grains, and scatters back into the room in all directions '
        '(Kubelka 1948). Mineral oxide pigments mixed into the wet plaster soak up part of the spectrum and send '
        'the remaining hues outward. When two matte colored walls face each other across a courtyard or pool '
        '(Zanco 2001; Coelho 2015), mutual diffuse reflection could transfer color between surfaces (Goral et al. '
        '1984). Still water actually reflects like a mirror, yet this simplified teaching page treats every '
        'surface as evenly matte. None of its illustrative figures may be used to specify plaster or lighting in '
        'a real building.'
    ),
    'act1_body': (
        'Across Casa Estudio (1948), Torres de Satélite (1957–58, with Goeritz; Pelletier 2008, DOI '
        '10.1111/j.1531-314X.2008.00234.x), Cuadra San Cristóbal (1966–68), and Casa Gilardi (1976; Coelho 2015, '
        'DOI 10.4000/ambiances.606), Barragán juxtaposed Rosa Mexicano, cobalt, and ochre walls (Zanco 2001). '
        'At Black Mountain College and Yale, Josef Albers (1963) showed through paper studies that perceived hue '
        'shifts with neighboring planes. Optical physics models matte coatings by two-flux pigment scattering '
        '(Kubelka 1948, DOI 10.1364/JOSA.38.000448; Kubelka 1954, DOI 10.1364/JOSA.44.000330) and room color bleed '
        'by diffuse radiosity (Goral et al. 1984, DOI 10.1145/800031.808601; Cohen & Greenberg 1985, DOI '
        '10.1145/325165.325171).'
    ),
    'act1_stakes': (
        'Carbonated aerial and hydraulic lime mortars form porous calcite (Cultrone et al. 2005, DOI '
        '10.1016/j.cemconres.2004.12.012) with water-vapor permeability that lets masonry dry (Isebaert et al. '
        '2016, DOI 10.1617/s11527-016-0829-1; Parra-Fernández & Varas-Muriel 2025, DOI 10.3989/mc.2025.379124). '
        'Film-forming coatings impede vapor flow and add glare, while three-channel color rendering omits '
        'wavelength-dependent inter-reflection (Ruppertsberg & Bloj 2008, DOI 10.3758/BRM.40.1.304).'
    ),
    'pullquote': (
        'Editorial note: in Casa Gilardi, light exchanged between the freestanding red wall and blue pool '
        'illustrates diffuse radiosity ideas (Coelho 2015, DOI 10.4000/ambiances.606; Goral et al. 1984, '
        'DOI 10.1145/800031.808601).'
    ),
    'chronology': [
        (
            '1931 / 1948',
            'Paul Kubelka and Franz Munk (1931) and Kubelka (1948, DOI 10.1364/JOSA.38.000448) derive two-flux '
            'scattering reflectance, extended to nonhomogeneous layers in 1954 (DOI 10.1364/JOSA.44.000330).',
        ),
        (
            '1957–58',
            'Luis Barragán and Mathias Goeritz build Torres de Satélite near Mexico City, with the tallest '
            'concrete tower reaching about 52 meters (Pelletier 2008, DOI 10.1111/j.1531-314X.2008.00234.x).',
        ),
        (
            '1963',
            'Josef Albers publishes Interaction of Color at Yale University Press on simultaneous chromatic '
            'contrast (Albers 1963).',
        ),
        (
            '1976 / 1984',
            'Barragán completes Casa Gilardi (Coelho 2015, DOI 10.4000/ambiances.606); Goral et al. (1984, '
            'DOI 10.1145/800031.808601) formulate diffuse radiosity for color bleed.',
        ),
    ],
    'act2_title': 'Act II — Two-Flux Pigment Scattering & Simplified Enclosure Radiosity',
    'act2_analogy': (
        'Hold a buttercup flower beneath your chin in sunlight and bounced yellow light warms your skin: the '
        'petals absorb short-wave blue light and scatter longer wavelengths nearby. This folio models matte lime '
        'walls with two-flux pigment scattering (Kubelka 1948, DOI 10.1364/JOSA.38.000448) and enclosure color '
        'exchange with diffuse radiosity (Goral et al. 1984, DOI 10.1145/800031.808601). Where the analogy stops: '
        'still pool water reflects specularly rather than diffusely, real plaster weathers unevenly, and no '
        'photometry was measured in Casa Gilardi.'
    ),
    'act2_plain_primer': (
        'Incident Solar Elevation sweeps from 15 to 75 degrees around 42 degrees, tilting the SVG sun shaft across '
        'the pier and updating the direct vertical-wall to horizontal-pool irradiance ratio while keeping the '
        'wavelength pair fixed. Kubelka–Munk Pigment Ratio runs from 0.05 to 2.50 around 0.48, balancing pigment '
        'absorption against crystal scattering to update diffuse reflectance, the five-point red curve, and '
        'enclosure bounce gain while Readout 4 stays fixed text.'
    ),
    'distill_diagram': {
        'analogy_title': 'Buttercup Bounce & Matte Courtyard',
        'analogy_sub': 'Porous calcite scatters unabsorbed bands toward neighboring planes',
        'force_a_title': 'Incident Solar Elevation (θ_sun)',
        'force_a_sub': 'Tilts beam shaft (15°–75°) and sets direct wall/pool ratio cot θ_sun',
        'force_b_title': 'Kubelka–Munk Pigment Ratio (K/S)',
        'force_b_sub': 'Trades pigment absorption K against calcite scattering S (0.05–2.50)',
        'threshold_title': 'Assumed Reference Ratio (K/S = 0.48, Model Choice)',
        'threshold_pass': 'Model R_∞ = 0.389 and +31.1% bounce gain at assumed F_12 = 0.61',
        'threshold_fail': 'Chalky wash below K/S = 0.10 (R_∞ > 0.64) or dark sink above 2.0 (R_∞ < 0.172)',
    },
    'act2_intuition': (
        'In carbonated lime plaster (Cultrone et al. 2005, DOI 10.1016/j.cemconres.2004.12.012), calcite crystals '
        'scatter light with coefficient S while pigments absorb with coefficient K. For an optically thick matte '
        'layer, Kubelka (1948, DOI 10.1364/JOSA.38.000448) gives R_∞ = 1 + K/S − √((K/S)² + 2 K/S) = 1 / (1 + K/S '
        '+ √((K/S)² + 2 K/S)), yielding R_∞ = 0.3889 (0.389 rounded) at K/S = 0.48. In diffuse radiosity '
        'B(x, λ) = E(x, λ) + ρ(x, λ) ∫ B(y, λ) F(x, y) dA_y (Goral et al. 1984, DOI 10.1145/800031.808601), '
        'two-surface round-trip attenuation scales as ρ_1 ρ_2 F_12 F_21; collapsing the partner return into one '
        'assumed scalar F_12 = 0.61 (idealizing water as Lambertian) yields 1 / (1 − R_∞ F_12) = 1.3111 (+31.1%). '
        'For collimated rays aligned with the wall normal, vertical-to-horizontal direct irradiance equals '
        'cot θ_sun (1.11 at 42.0°), while 615/465/582 nm and Readout 4 are fixed model text.'
    ),
    'act2_deepening': (
        'Across 380–780 nm (Ruppertsberg & Bloj 2008, DOI 10.3758/BRM.40.1.304), lowering θ_sun raises cot θ_sun '
        'so vertical stucco intercepts more direct beam relative to horizontal water, whereas raising K/S lowers '
        'R_∞(λ) across all five plotted spectral stations. Because higher-reflectance red bands retain a larger '
        'fraction per bounce in 1 / (1 − R_∞ F_12), modeled inter-reflection shifts spectral balance even as total '
        'reflected flux drops—an untested reading of the equation, not a building measurement.'
    ),
    'walkthrough': [
        'Experiment 1 (Solar Elevation θ_sun): Sweep θ_sun from 18.0° (cot θ_sun = 3.08) to 68.0° (cot θ_sun = 0.40) '
        'to tilt the SVG sun shaft across the Rosa Mexicano pier and cobalt pool.',
        'Experiment 2 (Kubelka–Munk Ratio K/S): Vary K/S from 0.12 (R_∞ = 0.616, gain +60.1%) to 1.40 '
        '(R_∞ = 0.218, gain +15.4%) using Kubelka (1948, DOI 10.1364/JOSA.38.000448).',
        'Experiment 3 (Fixed Text & Specular Limit): Verify that 615/465 nm and Readout 4 stay fixed text; real '
        'pool water is specular, unlike Lambertian radiosity (Goral et al. 1984, DOI 10.1145/800031.808601).',
    ],
    'act4_title': 'Act IV — Spectral Rendering, Lime Carbonation & Cross-Pillar Color Threads',
    'act4_human_ai': (
        'Spectral renderers such as RADIANCE sample 380–780 nm bands instead of three RGB channels (Ruppertsberg '
        '& Bloj 2008, DOI 10.3758/BRM.40.1.304), alongside hemi-cube form-factor solvers (Cohen & Greenberg 1985, '
        'DOI 10.1145/325165.325171). Neither simulation ran here.'
    ),
    'act4_deepening': (
        'Future studies could couple diffuse and specular daylight solvers (Goral et al. 1984, DOI '
        '10.1145/800031.808601; Ruppertsberg & Bloj 2008, DOI 10.3758/BRM.40.1.304) with measured spectra of '
        'vapor-permeable carbonated lime mortars (Cultrone et al. 2005, DOI 10.1016/j.cemconres.2004.12.012; '
        'Parra-Fernández & Varas-Muriel 2025, DOI 10.3989/mc.2025.379124). This explanatory folio specifies no '
        'mortar mix and makes no claim about health or clinical outcomes.'
    ),
    'cf_bridge': (
        'Cross-pillar optics thread linking architectural diffuse scattering (Barragán 1980; Albers 1963; Coelho '
        '2015, DOI 10.4000/ambiances.606) with Folio P.08 thin-film interference and Folio M.08 MacAdam color-matching '
        'ellipses (DOI 10.1364/JOSA.32.000247; Scite index, Nicholson et al. 2021, DOI 10.1162/qss_a_00146). '
        'It makes no health claim.'
    ),
    'sources': [
        'Barragán, L. (1980). Pritzker Architecture Prize acceptance speech. The Pritzker Architecture Prize.',
        'Kubelka, P., & Munk, F. (1931). Ein Beitrag zur Optik der Farbanstriche. Zeitschrift für Technische '
        'Physik, 12, 593–601.',
        'Kubelka, P. (1948). New Contributions to the Optics of Intensely Light-Scattering Materials Part I. '
        'Journal of the Optical Society of America, 38(5), 448–457. DOI: 10.1364/JOSA.38.000448.',
        'Kubelka, P. (1954). New Contributions to the Optics of Intensely Light-Scattering Materials Part II: '
        'Nonhomogeneous Layers. Journal of the Optical Society of America. DOI: 10.1364/JOSA.44.000330.',
        'Albers, J. (1963). Interaction of Color. Yale University Press, New Haven.',
        'Zanco, F. (Ed.). (2001). Luis Barragán: The Quiet Revolution. Barragan Foundation / Vitra Design Museum.',
        'Goral, C. M., Torrance, K. E., Greenberg, D. P., & Battaile, B. (1984). Modeling the interaction of light '
        'between diffuse surfaces. Proc. SIGGRAPH 84. DOI: 10.1145/800031.808601.',
        'Cohen, M. F., & Greenberg, D. P. (1985). The hemi-cube. ACM SIGGRAPH Computer Graphics. '
        'DOI: 10.1145/325165.325171.',
        'Cultrone, G., Sebastián, E., & Ortega Huertas, M. (2005). Forced and natural carbonation of lime-based '
        'mortars with and without additives: Mineralogical and textural changes. Cement and Concrete Research. '
        'DOI: 10.1016/j.cemconres.2004.12.012.',
        'Ruppertsberg, A. I., & Bloj, M. (2008). Creating physically accurate visual stimuli for free: Spectral '
        'rendering with RADIANCE. Behavior Research Methods. DOI: 10.3758/BRM.40.1.304.',
        'Pelletier, L. (2008). Modeling the Void. Journal of Architectural Education. '
        'DOI: 10.1111/j.1531-314X.2008.00234.x.',
        'Coelho, A. (2015). The Living Experience as a design content: from concept to appropriation. Ambiances. '
        'DOI: 10.4000/ambiances.606.',
        'Isebaert, A., De Boever, W., & Cnudde, V. (2016). An empirical method for the estimation of permeability '
        'in natural hydraulic lime mortars. Materials and Structures. DOI: 10.1617/s11527-016-0829-1.',
        'Parra-Fernández, S., & Varas-Muriel, M. J. (2025). Petrographic and petrophysical characterization of the '
        'main aerial and hydraulic mortars used in the construction and rehabilitation sectors. Materiales de '
        'Construcción. DOI: 10.3989/mc.2025.379124.',
        'MacAdam, D. L. (1942). Visual Sensitivities to Color Differences in Daylight. Journal of the Optical '
        'Society of America, 32(5), 247–274. DOI: 10.1364/JOSA.32.000247.',
        'Nicholson, J. M., Mordaunt, M., Lopez, P., et al. (2021). scite: A smart citation index that displays '
        'the context of citations and classifies their intent using deep learning. Quantitative Science Studies, '
        '2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Luis Barragan Casa '
        'Gilardi chromatic radiosity section showing golden corridor light, Rosa Mexicano wall, '
        'and cobalt pool">\n'
        '            <rect x="45" y="24" width="110" height="162" fill="#f3c64d" '
        'fill-opacity="0.28" stroke="currentColor" stroke-width="1.5"/>\n'
        '            <rect x="155" y="24" width="245" height="118" fill="var(--tp-stone)" '
        'stroke="currentColor" stroke-width="1.5"/>\n'
        '            <rect x="155" y="142" width="245" height="44" fill="#1b4d89" '
        'fill-opacity="0.82" stroke="var(--tp-prussian)" stroke-width="1.5"/>\n'
        '            <rect id="tp-a07-rosa-wall" x="285" y="42" width="26" height="128" '
        'fill="#d6336c" stroke="var(--tp-prussian)" stroke-width="2"/>\n'
        '            <polygon id="tp-a07-sun-shaft" points="185,24 235,24 305,142 255,142" '
        'fill="#ffd43b" fill-opacity="0.38" stroke="#f59f00" stroke-width="1.5" '
        'stroke-dasharray="4,3"/>\n'
        '            <path id="tp-a07-radiosity-arc" data-custom-curve="1" d="M 285 105 Q 225 118 210 142" '
        'fill="none" stroke="#d6336c" stroke-width="2.2" stroke-dasharray="3,3"/>\n'
        '            <text x="54" y="44" font-size="10" font-weight="600" '
        'fill="currentColor">Ochre Hall (582 nm)</text>\n'
        '            <text x="168" y="44" font-size="10" font-weight="600" '
        'fill="currentColor">Casa Gilardi Pool Court</text>\n'
        '            <text x="168" y="168" font-size="10" fill="#ffffff">Cobalt Water Plane (465 nm)</text>\n'
        '            <text id="tp-a07-wall-label" x="168" y="204" font-size="10.5" '
        'fill="var(--tp-prussian)">θ_sun = 42.0° · R_∞ = 0.389 · Gain +31.1% (model)</text>\n'
        '            <line x1="420" y1="24" x2="420" y2="195" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="432" y="34" font-size="9.5" font-weight="600" '
        'fill="currentColor">Model Reflectance R_∞(K_λ/S) · 5 Stations</text>\n'
        '            <path data-custom-curve="1" d="M 435 165 Q 485 62 535 152 Q 585 168 635 72" fill="none" '
        'stroke="var(--tp-prussian)" stroke-width="2.2" stroke-dasharray="4,3"/>\n'
        '            <path id="tp-a07-km-curve" data-custom-curve="1" '
        'd="M 435 147.4 L 488 143.7 L 540 132.8 L 592 120.2 L 645 113.9" '
        'fill="none" stroke="var(--tp-minium)" stroke-width="2.8"/>\n'
        '            <text x="438" y="184" font-size="9.5" fill="var(--tp-prussian)">465 nm Ref (fixed)</text>\n'
        '            <text x="538" y="184" font-size="9.5" fill="var(--tp-minium)">615 nm K–M Curve</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': 'Smooth pink and ochre walls meeting beside a still cobalt pool with a sharp diagonal blade of sunlight across them.',
    'caption': (
        'Conceptual Vision Plate A.07-V (Imagining What It Would Look Like) · AI-generated illustration of pink '
        'and ochre planes beside a cobalt reflecting pool crossed by a blade of daylight: a loose, futuristic '
        'picture of chromatic radiosity. It is not a real building or a light measurement.'
    ),
}

DISPATCH = {
    'kicker': 'ARCHITECTURAL OPTICS TEACHING DISPATCH · BARRAGÁN, ALBERS & KUBELKA–MUNK',
    'headline': "A Kubelka–Munk and Radiosity Reading of Luis Barragán's Architecture of Color",
    'body': (
        "Pairing Paul Kubelka's two-flux scattering law (1948, DOI 10.1364/JOSA.38.000448) with diffuse radiosity "
        "(Goral et al. 1984, DOI 10.1145/800031.808601) and Josef Albers's Interaction of Color (1963), this "
        'explanatory folio models matte walls inspired by Casa Gilardi (Coelho 2015, DOI 10.4000/ambiances.606): '
        'R_∞ = 0.389 at K/S = 0.48 and +31.1% gain at assumed F_12 = 0.61. No building was measured.'
    ),
}

META_3D = (
    'Schematic Kubelka–Munk & Radiosity Surface (Model, Not Measured)',
    'X: Pigment Ratio K/S · Z: Solar Tilt θ_sun · Y: Model Reflectance & Bounce Gain',
)

ES_TRANSLATION = {
    'title_es': (
        'Tectónica Cromática de Luis Barragán, Radiosidad de Pigmentos de Kubelka–Munk y Campos de Onda Espaciales'
    ),
    'subtitle_es': (
        'Explicación de óptica arquitectónica, no especificación ni método de diseño: Luis Barragán, Chucho Reyes '
        'Ferreira (Zanco 2001) y Josef Albers (1963) modelados con Kubelka–Munk (DOI 10.1364/JOSA.38.000448) y '
        'radiosidad difusa (DOI 10.1145/800031.808601).'
    ),
    'why_es': (
        'La luz solar sobre un muro mate de cal no termina en un solo plano: los granos porosos dispersan luz '
        'filtrada hacia muros vecinos, aunque el agua quieta refleja en realidad como espejo.'
    ),
    'plain_es': (
        'En palabras sencillas: la pintura plástica brillante actúa como un espejo superficial y arroja '
        'deslumbramiento blanco. Un aplanado tradicional de cal apagada responde distinto al secarse al aire. '
        'Carbonata en una red porosa de cristales de calcita (Cultrone et al. 2005) que dispersa la luz solar '
        'en todas direcciones (Kubelka 1948). Los pigmentos minerales mezclados en la pasta absorben parte del '
        'espectro y devuelven los tonos restantes al recinto. Cuando dos muros mate se enfrentan en un patio o '
        'alberca como la Casa Gilardi (Zanco 2001; Coelho 2015), la reflexión difusa mutua podría transferir '
        'color entre superficies (Goral et al. 1984). El agua quieta refleja en realidad como espejo, pero este '
        'modelo didáctico idealiza cada plano como mate. Es una explicación óptica, no una especificación de '
        'obra ni un método de diseño arquitectónico.'
    ),
    'deep_es': '',
    'act1_dropcap_es': (
        'En la Casa Gilardi, terminada en 1976 en Tacubaya, Ciudad de México, un pasillo estrecho con vidrios '
        'amarillos desemboca en un comedor interior con alberca. Dentro de ese recinto, un muro rojo exento '
        'emerge del agua azul mientras un haz de sol atraviesa la superficie. Luis Barragán se formó como '
        'ingeniero en Guadalajara y dedicó décadas a proyectar jardines cerrados, muros de aplanado rústico y '
        'fuentes teñidas con color mineral. Al recibir el Premio Pritzker en 1980, habló de belleza, silencio, '
        'soledad y serenidad. Dos amigos cercanos marcaron esa búsqueda visual: el pintor tapatío Jesús Reyes '
        'Ferreira y el escultor Mathias Goeritz, autor en 1953 del manifiesto de la arquitectura emocional. '
        'Este folio ofrece una explicación óptica del intercambio de luz entre muros mate, no una especificación '
        'constructiva ni un método de diseño lumínico.'
    ),
    'act1_body_es': (
        'En la Casa Estudio (1948), las Torres de Satélite (1957–58, con Goeritz; Pelletier 2008, DOI '
        '10.1111/j.1531-314X.2008.00234.x), la Cuadra San Cristóbal (1966–68) y la Casa Gilardi (1976; Coelho '
        '2015, DOI 10.4000/ambiances.606), Barragán contrapuso planos en Rosa Mexicano, cobalto y ocre (Zanco '
        '2001). En Black Mountain College y Yale, Josef Albers (1963) mostró que el tono percibido cambia con el '
        'entorno. La óptica modela recubrimientos mate mediante dispersión de dos flujos (Kubelka 1948, DOI '
        '10.1364/JOSA.38.000448; Kubelka 1954, DOI 10.1364/JOSA.44.000330) y el rebote entre planos mediante '
        'radiosidad difusa (Goral et al. 1984, DOI 10.1145/800031.808601; Cohen & Greenberg 1985, DOI '
        '10.1145/325165.325171).'
    ),
    'act1_stakes_es': (
        'Los morteros de cal aérea e hidráulica carbonatan en calcita porosa (Cultrone et al. 2005, DOI '
        '10.1016/j.cemconres.2004.12.012) permeable al vapor de agua (Isebaert et al. 2016, DOI '
        '10.1617/s11527-016-0829-1; Parra-Fernández & Varas-Muriel 2025, DOI 10.3989/mc.2025.379124). Las '
        'películas plásticas frenan el vapor y generan brillo, mientras el renderizado de tres canales omite '
        'la interreflexión espectral (Ruppertsberg & Bloj 2008, DOI 10.3758/BRM.40.1.304).'
    ),
    'pullquote_es': (
        'Nota editorial: en la Casa Gilardi, la luz intercambiada entre el muro rojo exento y la alberca azul '
        'ilustra la radiosidad difusa (Coelho 2015, DOI 10.4000/ambiances.606; Goral et al. 1984, '
        'DOI 10.1145/800031.808601).'
    ),
    'act2_analogy_es': (
        'Acerca una flor amarilla bajo tu barbilla al sol y verás cómo la luz rebotada tiñe tu piel: los pétalos '
        'absorben luz azul y dispersan amarillo hacia la piel cercana. Este folio modela muros de cal mate con dispersión '
        'de dos flujos (Kubelka 1948, DOI 10.1364/JOSA.38.000448) e intercambio cromático con radiosidad difusa '
        '(Goral et al. 1984, DOI 10.1145/800031.808601). Dónde termina la analogía: el agua quieta refleja de '
        'forma especular, el estuco real envejece de modo irregular y no se midió fotometría en la Casa Gilardi.'
    ),
    'act2_plain_primer_es': (
        'La Elevación Solar Incidente recorre de 15 a 75 grados alrededor de 42 grados, inclinando el haz solar '
        'en el esquema SVG y actualizando la razón directa entre muro vertical y agua horizontal mientras las '
        'longitudes de onda quedan fijas. La Relación de Pigmento Kubelka–Munk va de 0.05 a 2.50 desde 0.48, '
        'actualizando reflectancia difusa, curva roja de cinco estaciones y ganancia de rebote mientras la '
        'Lectura 4 permanece fija.'
    ),
    'act2_intuition_es': (
        'En un aplanado de cal carbonatada (Cultrone et al. 2005, DOI 10.1016/j.cemconres.2004.12.012), la '
        'calcita dispersa luz con coeficiente S y el pigmento absorbe con coeficiente K. Para una capa mate '
        'ópticamente gruesa, Kubelka (1948, DOI 10.1364/JOSA.38.000448) da R_∞ = 1 / (1 + K/S + √((K/S)² + 2 K/S)), '
        'es decir 0.3889 (0.389 redondeado) en K/S = 0.48. En radiosidad difusa B(x, λ) = E(x, λ) + ρ(x, λ) ∫ '
        'B(y, λ) F(x, y) dA_y (Goral et al. 1984, DOI 10.1145/800031.808601), al concentrar el retorno en '
        'F_12 = 0.61 supuesto se obtiene 1 / (1 − R_∞ F_12) = 1.3111 (+31.1%). Para rayos colimados frente al '
        'muro, la razón directa muro/alberca vale cot θ_sun (1.11 a 42.0°), y 615/465/582 nm con la Lectura 4 son fijos.'
    ),
    'act2_deepening_es': (
        'Entre 380 y 780 nm (Ruppertsberg & Bloj 2008, DOI 10.3758/BRM.40.1.304), bajar θ_sun eleva cot θ_sun '
        'sobre el muro vertical frente al plano horizontal, mientras subir K/S reduce R_∞(λ) en las cinco '
        'estaciones trazadas. Como las bandas rojas de mayor reflectancia conservan más fracción por rebote en '
        '1 / (1 − R_∞ F_12), la serie desplaza el balance espectral aunque baje el flujo total; es lectura del '
        'modelo, no medición en obra.'
    ),
    'act4_human_ai_es': (
        'Motores espectrales como RADIANCE muestrean bandas de 380–780 nm en vez de tres canales RGB '
        '(Ruppertsberg & Bloj 2008, DOI 10.3758/BRM.40.1.304) junto a factores de forma por hemicubo (Cohen & '
        'Greenberg 1985, DOI 10.1145/325165.325171). Ninguna simulación corrió aquí.'
    ),
    'act4_deepening_es': (
        'Estudios futuros podrían acoplar radiosidad difusa y reflexión especular (Goral et al. 1984, DOI '
        '10.1145/800031.808601; Ruppertsberg & Bloj 2008, DOI 10.3758/BRM.40.1.304) con espectros medidos de '
        'morteros de cal permeables al vapor (Cultrone et al. 2005, DOI 10.1016/j.cemconres.2004.12.012; '
        'Parra-Fernández & Varas-Muriel 2025, DOI 10.3989/mc.2025.379124). Este folio explicativo no especifica '
        'mezclas de obra ni afirma efectos clínicos o de salud.'
    ),
    'disc_body_es': (
        'Combinando la ley de dos flujos de Kubelka (1948, DOI 10.1364/JOSA.38.000448), la radiosidad difusa '
        '(Goral et al. 1984, DOI 10.1145/800031.808601) e Interaction of Color de Albers (1963), este folio '
        'explicativo modela muros mate inspirados en la Casa Gilardi (Coelho 2015, DOI 10.4000/ambiances.606): '
        'R_∞ = 0.389 en K/S = 0.48 y +31.1% con F_12 = 0.61 supuesto. Nada fue medido en obra.'
    ),
    'steps_es': [
        'Etapa 1 (Filtrado del pasillo, Coelho 2015, DOI 10.4000/ambiances.606): En la Casa Gilardi (1976), '
        'el vidrio amarillo atenúa el azul; 582 nm es un valor ilustrativo.',
        'Etapa 2 (Reflectancia Kubelka–Munk, DOI 10.1364/JOSA.38.000448): En K/S = 0.48, la capa mate gruesa da '
        'R_∞ = 1 / (1 + K/S + √((K/S)² + 2 K/S)) = 0.3889 (0.389 redondeado).',
        'Etapa 3 (Serie de radiosidad, cf. Goral et al. 1984, DOI 10.1145/800031.808601): Con F_12 = 0.61 '
        'supuesto, 1 / (1 − R_∞ F_12) − 1 da +31.1% (modelo ilustrativo).',
        'Etapa 4 (Inclinación solar y paralaje): A θ_sun = 42.0°, la razón directa muro/alberca vale cot θ_sun '
        '= 1.11; Torres de Satélite alcanza ~52 m (DOI 10.1111/j.1531-314X.2008.00234.x).',
    ],
    'rules_es': [
        'Alcance explicativo — explicación óptica, no especificación de estuco ni método de diseño arquitectónico; '
        'ninguna cifra supuesta (K/S = 0.48, F_12 = 0.61, 615/465/582 nm) puede usarse en un edificio real.',
        'Reflectancia Kubelka–Munk — calcula R_inf = 1 / (1 + x + sqrt(x^2 + 2x)) para x = K/S > 0 (Kubelka '
        '1948, DOI 10.1364/JOSA.38.000448), dando 0.389 en K/S = 0.48.',
        'Radiosidad simplificada y texto fijo — 1 / (1 - R_inf * F_12) - 1 (+31.1% en F_12 = 0.61) idealiza '
        'planos mate (cf. Goral et al. 1984, DOI 10.1145/800031.808601); cot(theta_sun) inclina el haz y la '
        'Lectura 4 es texto fijo.',
    ],
    'walkthrough_es': [
        'Experimento 1 (Elevación solar θ_sun): Recorre θ_sun de 18.0° (cot θ_sun = 3.08) a 68.0° (cot θ_sun = '
        '0.40) para inclinar el haz SVG sobre el muro Rosa Mexicano y la alberca.',
        'Experimento 2 (Relación Kubelka–Munk K/S): Cambia K/S de 0.12 (R_∞ = 0.616, rebote +60.1%) a 1.40 '
        '(R_∞ = 0.218, rebote +15.4%) según Kubelka (1948, DOI 10.1364/JOSA.38.000448).',
        'Experimento 3 (Texto fijo y límite especular): Comprueba que 615/465 nm y la Lectura 4 quedan fijos; '
        'el agua real es especular, no lambertiana (Goral et al. 1984, DOI 10.1145/800031.808601).',
    ],
    'distill_diagram_es': {
        'analogy_title': 'Flor Amarilla y Patio Mate',
        'analogy_sub': 'La calcita porosa dispersa bandas no absorbidas hacia planos vecinos',
        'force_a_title': 'Elevación Solar Incidente (θ_sun)',
        'force_a_sub': 'Inclina el haz (15°–75°) y fija la razón directa muro/agua cot θ_sun',
        'force_b_title': 'Relación de Pigmento Kubelka–Munk (K/S)',
        'force_b_sub': 'Compensa absorción K frente a dispersión S de la cal (0.05–2.50)',
        'threshold_title': 'Relación de Referencia (K/S = 0.48, Elección del Modelo)',
        'threshold_pass': 'Modelo R_∞ = 0.389 y rebote +31.1% con F_12 = 0.61 supuesto',
        'threshold_fail': 'Lavado tiza bajo K/S = 0.10 (R_∞ > 0.64) o absorción oscura sobre 2.0 (R_∞ < 0.172)',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA A.07-A · BARRAGÁN, CHUCHO REYES Y TORRES DE SATÉLITE',
        'body': (
            "Jesús 'Chucho' Reyes Ferreira influyó en la paleta de Luis Barragán (Zanco 2001). Las Torres de "
            'Satélite (1957–58), con Mathias Goeritz, alcanzan unos 52 m junto a una vía rápida (Pelletier 2008, '
            'DOI 10.1111/j.1531-314X.2008.00234.x).'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA A.07-B · CONCEPTO DE CAL CARBONATADA (NO ES ESPECIFICACIÓN)',
        'body': (
            'El estuco de cal carbonatada forma calcita porosa (Cultrone et al. 2005, DOI '
            '10.1016/j.cemconres.2004.12.012) permeable al vapor (Parra-Fernández & Varas-Muriel 2025, DOI '
            '10.3989/mc.2025.379124) que dispersa luz difusa (Kubelka 1948, DOI 10.1364/JOSA.38.000448).'
        ),
    },
}
