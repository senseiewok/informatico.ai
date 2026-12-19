#!/usr/bin/env python3
"""Folio E.14 (ENGINEERING): Unsaturated Soil Suction Stress, van Genuchten-Mualem Water Retention & Rainfall-Induced Infinite-Slope Instability."""
from __future__ import annotations

SLUG = 'e14'

PILLAR = 'engineering'

_SCITE = {
    'doi': '10.2136/sssaj1980.03615995004400050002x',
    'fetched_on': '2026-11-21',
    'citing_publications': 27857,
    'supporting': 105,
    'mentioning': 12669,
    'contrasting': 4,
    'retracted': False,
    'summary': (
        'Scite Smart Citation Index entry for van Genuchten 1980, "A Closed-form Equation for Predicting the Hydraulic '
        'Conductivity of Unsaturated Soils" (Soil Science Society of America Journal, DOI 10.2136/sssaj1980.03615995004400050002x), '
        'fetched 2026-11-21: 27,857 citing records (105 supporting, 12,669 mentioning, 4 contrasting) and no retraction notice. '
        'These counts describe that foundational paper, not this folio.'
    ),
}

FOLIO = {
    'folio_id': 'E.14',
    'slug': 'e14',
    'pillar': 'engineering',
    'category_code': 'E',
    'parent_folios': ['E.05', 'E.13'],
    'lineage_mode': 'CONTINUATION · Continues E.05 Terzaghi Effective Stress & E.13 Biot Poroelasticity',
    'title': 'Unsaturated Soil Suction Stress, van Genuchten–Mualem Water Retention & Rainfall-Induced Infinite-Slope Instability',
    'subtitle': (
        "Continuing Folio E.05's saturated Terzaghi effective stress and E.13's poroelastic fault margin: an illustrative "
        'geotechnical screening study coupling van Genuchten–Mualem retention S_e(ψ) and K_r(S_e), Lu–Godt–Wu closed-form '
        'suction stress σ^s = −S_e ψ, and infinite-slope limit equilibrium FS across wetting hillslopes and dry sands.'
    ),
    'date_published': '2026-11-21',
    'date_redated': '2026-11-21',
    'current_edition': 'REV 1.0',
    'status_badge': 'VADOSE GEOMECHANICS · REV 1.0',
    'primary_kernel': 'skills/engineering/e14/verify_e14_unsaturated_suction.py',
    'governing_law': "S_e = [1 + (α_vG ψ)^n]^(−m) · σ^s = −S_e ψ · FS = tan φ' / tan β + (c' − σ^s tan φ') / (γ z sin β cos β)",
    'governing_law_latex': r"S_e = \left[1 + (\alpha_{\mathrm{vG}}\psi)^n\right]^{-m}, \quad \sigma^s = -S_e \psi, \\ \mathrm{FS} = \frac{\tan\varphi'}{\tan\beta} + \frac{c' - \sigma^s \tan\varphi'}{\gamma z \sin\beta \cos\beta}",
    'colophon': {
        'identifier': 'E.14 · Unsaturated Suction Stress & Slope Margin · REV 1.0',
        'kernels': 'van Genuchten SWCC (1980) · Mualem K_r (1976) · Lu–Godt–Wu Suction Stress (2010)',
        'benchmarks': (
            'Model values (silty loam ψ = 24.0 kPa, β = 34.0°): S_e = 0.904 · K_r = 0.1662 · '
            "σ^s = −21.69 kPa · FS = 1.557 (collapses to 0.962 at ψ = 2.0 kPa)"
        ),
        'bridge': 'Continues E.05/E.13',
    },
    'sliders': [
        {
            'label': 'Matric Suction at Slip Plane (ψ = u_a − u_w)',
            'min': 0.0,
            'max': 120.0,
            'step': 2.0,
            'value': 24.0,
            'unit': ' kPa',
        },
        {
            'label': 'Slope Inclination (β)',
            'min': 20.0,
            'max': 45.0,
            'step': 0.5,
            'value': 34.0,
            'unit': '°',
        },
    ],
    'steps': [
        (
            'Stage 1 (van Genuchten–Mualem Water Retention, Continuing E.05): Above the water table (ψ = u_a − u_w ≥ 0 kPa), '
            'soil pores hold both air and capillary water. van Genuchten (1980, DOI 10.2136/sssaj1980.03615995004400050002x) '
            'parameterizes effective saturation as S_e(ψ) = [1 + (α_vG ψ)^n]^(−m) with m = 1 − 1/n (requiring n > 1), '
            'and Mualem (1976, DOI 10.1029/WR012i003p00513) gives K_r(S_e) = S_e^(1/2) [1 − (1 − S_e^(1/m))^m]^2. '
            'In silty loam (α_vG = 0.02 kPa^−1, n = 1.60, m = 0.375) at ψ = 24.0 kPa, S_e = 0.904 and K_r = 0.1662.'
        ),
        (
            'Stage 2 (Lu–Godt–Wu Suction Stress σ^s and Pore-Exponent Split): Lu, Godt & Wu (2010, DOI 10.1029/2009WR008646) '
            'unify Bishop effective stress σ\' = (σ − u_a) − σ^s via closed-form suction stress σ^s(ψ) = −S_e(ψ) ψ ≤ 0 '
            '(compression-positive convention, so negative σ^s pulls grains together). For silty loam (1 < n ≤ 2), |σ^s| rises '
            'monotonically (−21.69 kPa at ψ = 24.0 kPa; −65.34 kPa at ψ = 120.0 kPa). For clean sand (n = 2.68 > 2, '
            'α_vG = 0.145 kPa^−1), |σ^s| peaks at ψ_peak = 7.964 kPa (−4.52 kPa) and declines to −2.08 kPa by ψ = 40.0 kPa.'
        ),
        (
            'Stage 3 (Infinite-Slope Wetting Collapse While Still Unsaturated): Following Lu & Godt (2008, '
            'DOI 10.1029/2008WR006976) with steady uniform suction at z = 2.0 m, γ = 19.0 kN/m^3, c\' = 2.0 kPa, and '
            'φ\' = 28.0°, a steep silty-loam slope at β = 34.0° (> φ\') stands at FS = 1.557 when ψ = 24.0 kPa. '
            'Rain wetting to ψ = 2.0 kPa drops FS to 0.962 (< 1.0) even before pore-water pressure turns positive, '
            'and saturation (ψ = 0 kPa, K_r = 1.0) drops FS to 0.902.'
        ),
        (
            'Stage 4 (Open Hypothesis, Tier T1–T2, and Falsification Condition): Hypothesis (Tier T1–T2): in shallow '
            'unsaturated hillslopes steeper than their drained friction angle (β > φ\'), storm-triggered collapse below '
            'FS = 1.0 tracks the loss of S_e ψ during wetting rather than waiting for positive u_w, whereas setting Bishop '
            'χ = 1.0 on dry clean sand (ψ = 40.0 kPa, γ = 18.0 kN/m^3, c\' = 0, φ\' = 32°, β = 36°) falsely inflates FS '
            'from 0.936 to 2.320. This 1D steady-suction hypothesis is falsified where 3D topographic flow convergence, '
            'macropore bypass (Iverson 2000, DOI 10.1029/2000WR900090), wetting-branch hysteresis, or root cohesion '
            'governs field failure.'
        ),
    ],
    'readouts': [
        {'label': 'Effective Saturation & Conductivity', 'value': 'S_e = 0.904 · K_r = 0.1662 (model)'},
        {'label': 'Lu–Godt–Wu Suction Stress (σ^s)', 'value': '−21.69 kPa (σ\'_n = 47.81 kPa, model)'},
        {'label': 'Infinite-Slope Factor of Safety (FS)', 'value': 'FS = 1.557 (τ = 17.62 kPa, model)'},
        {'label': 'Mohr–Coulomb Suction Regime', 'value': 'ABOVE LIMIT EQUILIBRIUM (FS >= 1.2, model)'},
    ],
    'spec_plate': {
        'division': 'VADOSE GEOTECHNICS / CSI 31 32 00 (FILING LABEL · DESIGN STUDY)',
        'title': 'Unsaturated Silty-Loam & Clean-Sand Hillslope Suction-Stress Screening Envelope',
        'body': (
            'Illustrative closed-form screening study, not a site geotechnical investigation or slope-stability design: '
            'prescribes steady uniform matric suction ψ ≥ 0 kPa at slip-plane depth z = 2.0 m with constant unit weight '
            'γ = 19.0 kN/m^3 (silty loam) or 18.0 kN/m^3 (clean sand), α_vG expressed in kPa^−1 (1 kPa ≈ 10.194 cm H2O), '
            'and atmospheric pore-air pressure u_a = 0. Below the water table (u_w > u_a, ψ < 0), behavior transitions '
            'to saturated Terzaghi effective stress. Transient Richards infiltration, wetting-drying hysteresis, and '
            'field tensiometry are required for any real slope assessment.'
        ),
        'meta': (
            'Primary anchors: van Genuchten 1980 (DOI 10.2136/sssaj1980.03615995004400050002x) · '
            'Mualem 1976 (DOI 10.1029/WR012i003p00513) · Lu, Godt & Wu 2010 (DOI 10.1029/2009WR008646) · '
            'Iverson 2000 (DOI 10.1029/2000WR900090) · Model values, not field measurements'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE E.14-A · FINE SILTY LOAM (n ≤ 2) VS. CLEAN SAND (n > 2) SUCTION PEAK',
        'body': (
            'Differentiating |σ^s(ψ)| = ψ [1 + (α_vG ψ)^n]^(−(n−1)/n) shows that d|σ^s|/dψ flips sign only when n > 2. '
            'In fine silty loam (n = 1.60 ≤ 2), adsorptive films and broad pore-size distributions sustain a monotonically '
            'growing tensile suction stress across the modeled suction range. In uniform clean sand (n = 2.68 > 2, '
            'α_vG = 0.145 kPa^−1), pendular capillary bridges break down past ψ_peak = 7.964 kPa (|σ^s| = 4.52 kPa), '
            'reducing |σ^s| to 2.08 kPa at ψ = 40.0 kPa and leaving dry sand at FS = 0.936 when β = 36° > φ\' = 32°.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE E.14-B · STEADY PRESCRIBED ψ, CONSTANT γ & α_vG UNIT CONVENTION',
        'body': (
            'This reduced 2-slider model prescribes steady uniform ψ at z = 2.0 m and constant γ rather than integrating '
            'coupled transient Richards diffusion (Iverson 2000, DOI 10.1029/2000WR900090) or moisture-dependent unit '
            'weight γ(θ) (Lu & Godt 2008, DOI 10.1029/2008WR006976). Also check parameter units carefully: α_vG here '
            'uses kPa^−1 (matching ψ in kPa), whereas Carsel & Parrish soil tables report α in cm^−1 of water head '
            '(1 kPa ≈ 10.194 cm H2O). Below the water table (ψ < 0), saturated Terzaghi pore pressure applies.'
        ),
    },
    'skill': {
        'filename': 'unsaturated-suction-slope-SKILL.md',
        'name': 'unsaturated-suction-slope',
        'description': (
            'AI-agnostic civil geotechnical skill for van Genuchten-Mualem unsaturated soil water retention, '
            'Lu-Godt-Wu closed-form suction stress sigma_s = -S_e * psi, and rainfall-induced infinite-slope Factor of Safety.'
        ),
        'rules': [
            (
                'Enforce the physical domain psi = u_a - u_w >= 0 kPa, alpha_vg > 0 kPa^-1, and n > 1.0 (m = 1 - 1/n in (0, 1)) '
                'for van Genuchten effective saturation S_e(psi) = [1 + (alpha_vg * psi)^n]^(-m) and Mualem relative '
                'hydraulic conductivity K_r(S_e).'
            ),
            (
                'Compute Lu-Godt-Wu closed-form suction stress as sigma_s(psi) = -S_e(psi) * psi <= 0 (with sigma_s = 0 at '
                'psi = 0), keeping effective weighting chi = S_e rather than extrapolating Terzaghi chi = 1.0 into '
                'unsaturated soil.'
            ),
            (
                'Distinguish fine-grained monotonic retention (1 < n <= 2, silty loam where |sigma_s| grows monotonically '
                'with suction) from coarse-grained non-monotonic retention (n > 2, clean sand where |sigma_s| peaks near '
                'air-entry and declines toward zero upon drying).'
            ),
            (
                'Frame infinite-slope stability as a steady-suction, constant-gamma Tier T1-T2 screening hypothesis that '
                'requires 3D seepage, wetting-drying hysteresis, and field tensiometry before any site-level slope evaluation.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-11-21',
            'summary': (
                'REV 1.0 (Published 2026-11-21): Volume VII Civil & Geotechnical Engineering monograph continuing Folios '
                'E.05 & E.13 via Mualem relative permeability (1976), Fredlund–Morgenstern–Widger unsaturated shear '
                'strength (1978), van Genuchten retention (1980), Iverson infiltration triggers (2000), and Lu–Godt–Wu '
                'closed-form suction stress (2008, 2010).'
            ),
            'opus': (
                'Verification note: all six primary DOIs in this folio were checked against Crossref on 2026-11-21 with '
                'zero retraction notices; all numerical outputs are recomputed offline by '
                'skills/engineering/e14/verify_e14_unsaturated_suction.py and represent illustrative closed-form '
                'steady-suction model outputs rather than field measurements.'
            ),
        }
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '22 MIN READ',
    'word_count': '4,700 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '22 MIN READ',
    'word_count': '4,700 WORDS',
    'parent_folios': ['E.05', 'E.13'],
    'lineage_mode': 'CONTINUATION · Continues E.05 Terzaghi Effective Stress & E.13 Biot Poroelasticity',
    'scite': dict(_SCITE),
    'act1_title': 'Act I — Cool Fact & Human Story: Why Damp Sand Castles Stand and Steep Hills Slip Before Flooding',
    'act1_dropcap': (
        'Anyone who has built a sand castle at low tide has watched an apparent geotechnical paradox up close: dry sand '
        'pours out into a flat cone near 32°, completely submerged sand slumps flat under water, yet damp sand stands in '
        'vertical walls. The hidden clamp holding those grains together is capillary water under tension—negative gauge '
        'pore pressure above the water table, called matric suction ψ = u_a − u_w. In 1976, Yechezkel Mualem linked '
        'pore-size distribution to unsaturated hydraulic conductivity (Water Resources Research, DOI 10.1029/WR012i003p00513), '
        'and in 1980 Martinus van Genuchten turned that integral into a smooth closed-form Soil–Water Characteristic Curve '
        '(Soil Science Society of America Journal, DOI 10.2136/sssaj1980.03615995004400050002x). Meanwhile, Fredlund, '
        'Morgenstern, and Widger (1978, Canadian Geotechnical Journal, DOI 10.1139/t78-029) formalized shear strength in '
        'unsaturated soils using net normal stress and matric suction as two independent stress-state variables. Today, '
        'understanding when capillary suction holds a hillside above its friction angle—and how rapidly storm rainfall erases '
        'that suction—sits at the center of rainfall-induced landslide forecasting.'
    ),
    'act1_plain_bridge': (
        'In plain words, soil above the groundwater table is neither bone-dry nor completely flooded. Tiny curved water bridges '
        'cling between soil grains and pull them inward, acting like millions of microscopic rubber bands. As long as the '
        'soil stays damp but not saturated, those capillary bridges supply extra clamping force—called suction stress—that '
        'can hold a hillside steeper than loose sand or silt could otherwise stand. During heavy rain, water soaking down '
        'from the surface fills the air spaces, relaxes those curved menisci, and drops the clamping force even before free '
        'groundwater pressure rises above zero. If the slope is steeper than its drained friction angle, losing that suction '
        'can trigger a sudden shallow slide.'
    ),
    'act1_body': (
        'In 2000, Richard M. Iverson coupled transient infiltration physics with infinite-slope stability to show how storm '
        'intensity, hydraulic diffusivity, and antecedent moisture control the timing of shallow landslides (Water Resources '
        'Research, DOI 10.1029/2000WR900090). Eight years later, Ning Lu and Jonathan W. Godt (2008, DOI 10.1029/2008WR006976) '
        'and Lu, Godt, and Wu (2010, DOI 10.1029/2009WR008646) bridged Bishop\'s empirical effective-stress weighting χ with '
        'van Genuchten\'s retention parameters via a single closed-form suction stress: σ^s(ψ) = −S_e(ψ) ψ. In a silty-loam '
        'colluvium (α_vG = 0.02 kPa^−1, n = 1.60, γ = 19.0 kN/m^3, c\' = 2.0 kPa, φ\' = 28.0°, slip-plane depth z = 2.0 m) '
        'on a 34.0° slope, a moderate matric suction of ψ = 24.0 kPa maintains effective saturation S_e = 0.904, suction '
        'stress σ^s = −21.69 kPa, and an infinite-slope Factor of Safety FS = 1.557. Wetting the soil down to ψ = 2.0 kPa—still '
        'under negative pore-water pressure—drops σ^s to −2.00 kPa and sends FS down to 0.962, below limit equilibrium.'
    ),
    'act1_stakes': (
        'Distinguishing true effective suction stress −S_e ψ from naive linear Terzaghi extrapolation −ψ matters directly for '
        'hazard screening on roads, levees, and mountain catchments. In coarse clean sand (α_vG = 0.145 kPa^−1, n = 2.68, '
        'γ = 18.0 kN/m^3, c\' = 0 kPa, φ\' = 32.0°, β = 36.0°), capillary menisci break apart once suction exceeds the '
        'air-entry peak at ψ_peak = 7.964 kPa (σ^s = −4.52 kPa, FS = 1.025). By ψ = 40.0 kPa, effective saturation drops '
        'to S_e = 0.052, suction stress shrinks to −2.08 kPa, and real FS falls to 0.936 (< 1.0). Multiplying full ψ by '
        'χ = 1.0 instead of S_e would predict −40.0 kPa of fictitious clamping and FS = 2.320, masking why dry or overly '
        'coarse slopes fail above their friction angle.'
    ),
    'pullquote': (
        '"Damp soil does not wait for positive floodwater pressure to fail: once rainwater softens effective saturation S_e, '
        'the capillary clamping term σ^s = −S_e ψ fades and a steep slope can slip while still unsaturated."'
    ),
    'chronology': [
        (
            '1976',
            'Yechezkel Mualem derives a predictive integral relation connecting the soil-water retention curve to unsaturated '
            'relative hydraulic conductivity K_r(S_e) (Water Resources Research, DOI 10.1029/WR012i003p00513).'
        ),
        (
            '1978',
            'Delwyn G. Fredlund, Norbert R. Morgenstern, and R. A. Widger formulate unsaturated soil shear strength in terms '
            'of net normal stress (σ − u_a) and matric suction (u_a − u_w) (Canadian Geotechnical Journal, DOI 10.1139/t78-029).'
        ),
        (
            '1980',
            'Martinus Th. van Genuchten introduces the closed-form S_e(ψ) = [1 + (α_vG ψ)^n]^(−m) retention curve that pairs '
            'analytically with Mualem\'s conductivity model (Soil Sci. Soc. Am. J., DOI 10.2136/sssaj1980.03615995004400050002x).'
        ),
        (
            '2000',
            'Richard M. Iverson analyzes transient rainfall pore-pressure diffusion and infinite-slope landslide triggering '
            '(Water Resources Research, DOI 10.1029/2000WR900090).'
        ),
        (
            '2008',
            'Ning Lu and Jonathan W. Godt incorporate unsaturated suction stress profiles into steady infinite-slope stability '
            'analysis (Water Resources Research, DOI 10.1029/2008WR006976).'
        ),
        (
            '2010',
            'Lu, Godt, and D. T. Wu derive the closed-form suction stress characteristic equation σ^s = −S_e ψ and map its '
            'monotonic (1 < n ≤ 2) versus non-monotonic (n > 2) soil regimes (Water Resources Research, DOI 10.1029/2009WR008646).'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: Sand-Castle Bridges, Exponent n & Suction Collapse',
    'act2_analogy': (
        'Everyday analogy: Imagine stacking damp glass marbles on a tilted wooden tray. When just enough water coats each '
        'contact point, surface-tension necks pull adjacent marbles together so the pile resists sliding even tilted past '
        'its dry repose angle. Flood the tray with a hose, and the water necks merge into bulk water with zero inward pull, '
        'letting the marbles slide; bake the marbles bone-dry, and the water necks snap so they roll away again. Only in the '
        'intermediate unsaturated window—controlled by pore-size uniformity n—do the water bridges stay active.'
    ),
    'act2_plain_primer': (
        'Our interactive geotechnical laboratory exposes two primary parameters from the closed-form screening model. The '
        'first slider is Matric Suction at the Slip Plane (ψ = u_a − u_w, from 0.0 to 120.0 kPa), representing capillary '
        'tension at depth z = 2.0 m inside the silty-loam slope. Dragging ψ toward 0.0 kPa simulates storm wetting: relative '
        'permeability K_r surges from 0.1662 toward 1.0000 while suction stress |σ^s| collapses toward 0.00 kPa and FS crosses '
        'below 1.0 near ψ = 3.27 kPa. The second slider is Slope Inclination (β, from 20.0° to 45.0°), showing how slopes '
        'gentler than φ\' = 28.0° remain above limit equilibrium even saturated, whereas steeper slopes rely on suction.'
    ),
    'distill_diagram': {
        'analogy_title': 'Capillary Menisci Between Unsaturated Grains',
        'analogy_sub': 'Water necks pull grains together via σ^s = −S_e ψ while open pores still drain air',
        'force_a_title': 'Matric Suction (ψ = u_a − u_w)',
        'force_a_sub': 'Rainfall wetting lowers ψ toward 0, raising K_r toward 1 and erasing capillary clamping',
        'force_b_title': 'Slope Inclination (β vs. φ\')',
        'force_b_sub': 'Slopes steeper than φ\' = 28° require c\' and −σ^s tan φ\' to hold FS ≥ 1.0',
        'threshold_title': 'Infinite-Slope Limit Equilibrium',
        'threshold_pass': 'Model above threshold: FS ≥ 1.0 under steady uniform ψ (not transient flow)',
        'threshold_fail': 'Below equilibrium: FS < 1.0 before positive u_w (β > φ\' and ψ < 3.27 kPa at 34°)',
    },
    'act2_intuition': (
        'In van Genuchten (1980) with Mualem constraint m = 1 − 1/n (n > 1), effective saturation S_e(ψ) = '
        '[1 + (α_vG ψ)^n]^(−m) drops smoothly from 1 at ψ = 0 toward 0 at high suction. Multiplying S_e by ψ yields the '
        'Lu–Godt–Wu suction stress σ^s(ψ) = −S_e(ψ) ψ ≤ 0, so effective normal stress on a plane at depth z becomes '
        'σ\'_n = γ z cos²β − σ^s = γ z cos²β + S_e ψ. Differentiating |σ^s(ψ)| yields a critical exponent split at n = 2: '
        'for 1 < n ≤ 2 (silty loam, n = 1.60), d|σ^s|/dψ remains positive for all ψ ≥ 0; for n > 2 (clean sand, n = 2.68), '
        'd|σ^s|/dψ flips negative past ψ_peak = [α_vG (n − 2)^(1/n)]^(−1) = 7.964 kPa. Notice the modeling boundaries: α_vG is '
        'in kPa^−1, γ is held constant rather than varying as γ(θ), and ψ is prescribed uniformly at z = 2.0 m.'
    ),
    'act2_deepening': (
        'Keeping Bishop\'s effective-stress weighting equal to S_e rather than 1.0 resolves both ends of unsaturated failure. '
        'In saturated soil (ψ = 0), S_e = 1 and σ^s = 0 recover Terzaghi\'s equation directly; below the water table (ψ < 0, '
        'u_w > u_a), positive pore-water pressure reduces σ\'_n = σ_n − u_w. Conversely, applying χ = 1.0 across dry sand at '
        'ψ = 40.0 kPa ignores that only 5.2% of the effective pore space still holds water (S_e = 0.052), fabricating 40.0 kPa '
        'of tensile strength instead of 2.08 kPa and turning an unstable 36° sand slope (FS = 0.936) into a misleading '
        'FS = 2.320. Note also that Mualem\'s K_r(S_e) exhibits a steep slope dK_r/dψ → −∞ near ψ → 0+ when 1 < n < 2, '
        'requiring careful numerical clamping near saturation.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Storm Wetting Collapse While Still Unsaturated): Keep Slope Inclination β = 34.0° and drag Matric '
            'Suction ψ downward from 24.0 kPa toward 2.0 kPa. Watch K_r surge from 0.1662 to 0.7308 while σ^s weakens from '
            '−21.69 kPa to −2.00 kPa and FS drops from 1.557 to 0.962 (< 1.0) while pore water is still in tension.'
        ),
        (
            'Experiment 2 (Full Saturation Limit ψ = 0 kPa & Drained Angle β ≤ 28°): Set ψ = 0.0 kPa to verify the saturated '
            'limit (S_e = 1.000, K_r = 1.0000, σ^s = 0.00 kPa, FS = 0.902 at β = 34°). Now drag β down below φ\' = 28.0° '
            'toward 24.0° and watch FS stay above 1.2 even at zero suction.'
        ),
        (
            'Experiment 3 (Exponent n > 2 Non-Monotonic Sand & 4-Lens Observatory): Compare silty loam (n = 1.60, monotonic '
            '|σ^s|) with the clean-sand benchmark (n = 2.68, peak |σ^s| = 4.52 kPa at ψ = 7.964 kPa, dropping to 2.08 kPa at '
            'ψ = 40.0 kPa), and inspect the 4-Lens Observatory tabs (3D Surface, Phase Portraits, Kirchhoff Ribbon, Polar Radar).'
        ),
    ],
    'act4_title': 'Act IV — Imagining Humanity\'s Future: Falsifiable Hillslope Warning & Open Geotechnics',
    'act4_human_ai': (
        'Shallow landslides triggered by intense storms threaten hillside neighborhoods, mountain highways, and earthen '
        'embankments worldwide. Making vadose-zone suction math inspectable—separating pore-retention shape (S_e), '
        'hydraulic conductivity amplification during wetting (K_r), and capillary clamping (σ^s = −S_e ψ)—lets civil engineers, '
        'hydrologists, and automated verification scripts test boundary assumptions openly rather than treating hillslopes '
        'as black boxes. This folio states an explicit Tier T1–T2 screening hypothesis with clear physical limits.'
    ),
    'act4_deepening': (
        'Under the Tier T1–T2 hypothesis framed here, shallow unsaturated hillslopes with β > φ\' depend on S_e ψ to remain '
        'above FS = 1.0 and lose equilibrium as wetting raises S_e toward the air-entry zone before positive pore pressure '
        'develops, whereas clean sands (n > 2) lose capillary strength on drying as well. This 1D steady-suction hypothesis '
        'is explicitly falsified in any catchment where 3D topographic convergence, preferential macropore or root-pipe flow '
        '(Iverson 2000, DOI 10.1029/2000WR900090), wetting-versus-drying SWCC hysteresis, bedrock artesian exfiltration, or '
        'woody-root mechanical cohesion controls slip timing. Pairing deterministic Python verifiers with a χ = 1.0 planted '
        'defect keeps dry-soil stability illusions from passing automated checks.'
    ),
    'cf_bridge': 'Continues E.05/E.13',
    'sources': [
        (
            'Mualem, Y. (1976). A new model for predicting the hydraulic conductivity of unsaturated porous media. '
            'Water Resources Research, 12(3), 513–522. DOI: 10.1029/WR012i003p00513.'
        ),
        (
            'Fredlund, D. G., Morgenstern, N. R., & Widger, R. A. (1978). The shear strength of unsaturated soils. '
            'Canadian Geotechnical Journal, 15(3), 313–321. DOI: 10.1139/t78-029.'
        ),
        (
            'van Genuchten, M. Th. (1980). A Closed-form Equation for Predicting the Hydraulic Conductivity of Unsaturated Soils. '
            'Soil Science Society of America Journal, 44(5), 892–898. DOI: 10.2136/sssaj1980.03615995004400050002x.'
        ),
        (
            'Iverson, R. M. (2000). Landslide triggering by rain infiltration. Water Resources Research, 36(7), 1897–1910. '
            'DOI: 10.1029/2000WR900090.'
        ),
        (
            'Lu, N., & Godt, J. W. (2008). Infinite slope stability under steady unsaturated seepage conditions. '
            'Water Resources Research, 44(11), W11404. DOI: 10.1029/2008WR006976.'
        ),
        (
            'Lu, N., Godt, J. W., & Wu, D. T. (2010). A closed-form equation for effective stress in unsaturated soil. '
            'Water Resources Research, 46(5), W05515. DOI: 10.1029/2009WR008646.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and '
            'classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), '
            '882–898. DOI: 10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Lu-Godt-Wu suction stress curves comparing '
        'monotonic silty loam (n = 1.60) and non-monotonic clean sand (n = 2.68) with infinite-slope stability marker">\n'
        '            <line x1="48" y1="184" x2="352" y2="184" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <line x1="48" y1="30" x2="48" y2="184" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <text x="54" y="22" font-size="10.5" font-weight="600" fill="currentColor">Suction Stress |σ^s| vs. Matric Suction ψ</text>\n'
        '            <path d="M 48 184 Q 130 140 210 104 T 348 44" fill="none" stroke="var(--tp-prussian)" stroke-width="2.4"/>\n'
        '            <path d="M 48 184 Q 68 148 86 154 T 190 176 L 348 181" fill="none" stroke="var(--tp-minium)" stroke-width="2" stroke-dasharray="5,3"/>\n'
        '            <circle id="tp-svg-eng-point" cx="108" cy="139" r="6" fill="var(--tp-verdigris)"/>\n'
        '            <text x="190" y="64" font-size="9" fill="var(--tp-prussian)">Silty Loam (n = 1.60, monotonic)</text>\n'
        '            <text x="122" y="168" font-size="9" fill="var(--tp-minium)">Clean Sand (n = 2.68, peak 7.96 kPa)</text>\n'
        '            <line x1="372" y1="24" x2="372" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="388" y="22" font-size="10.5" font-weight="600" fill="currentColor">Wetting vs. Dry Sand Benchmarks</text>\n'
        '            <rect x="388" y="42" width="256" height="58" rx="6" fill="var(--tp-stone)" fill-opacity="0.28" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <text x="400" y="64" font-size="9.5" font-weight="600" fill="var(--tp-prussian)">Loam ψ = 24 kPa, β = 34° → FS = 1.557</text>\n'
        '            <text x="400" y="84" font-size="9" fill="var(--tp-verdigris)">Wetting ψ = 2 kPa → FS = 0.962 (&lt; 1.0)</text>\n'
        '            <rect x="388" y="114" width="256" height="56" rx="6" fill="var(--tp-verdigris)" fill-opacity="0.12" stroke="var(--tp-verdigris)" stroke-width="1.4"/>\n'
        '            <text x="400" y="136" font-size="9.5" font-weight="600" fill="var(--tp-prussian)">Sand ψ = 40 kPa → S_e = 0.052, FS = 0.936</text>\n'
        '            <text x="400" y="156" font-size="9" fill="var(--tp-minium)">Defect χ = 1.0 inflates FS to 2.320</text>\n'
        '            <text x="48" y="206" font-size="10" fill="var(--tp-verdigris)">Steady-suction infinite-slope model · Recomputed by verify_e14_unsaturated_suction.py</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining what a laboratory unsaturated silty-loam rainfall infiltration flume with '
        'overhead brass misting nozzles, a Prussian-slate wetting front, verdigris capillary sheen above a basal '
        'drainage screen, tensiometer probes, and a companion quartz-sand column would look like (artistic impression, '
        'not a measured field profile)'
    ),
    'caption': (
        'Conceptual Vision Plate E.14-V (Imagining What It Would Look Like) · Artistic laboratory view imagining a tilted '
        'silty-loam rainfall-infiltration flume and companion clean-sand column. Governing equations and factor-of-safety '
        'bounds are kept intact in deterministic Plate E.14-A and the offline verifier below.'
    ),
}

DISPATCH = {
    'kicker': 'FRONTIER GEOTECHNICAL DISPATCH · VADOSE SUCTION & RAINFALL LANDSLIDES',
    'headline': 'Lu–Godt–Wu Suction Stress, van Genuchten Exponent n & Unsaturated Slope Collapse',
    'body': (
        'Why do steep unsaturated hillslopes fail before pore water turns positive, while dry clean sands lose capillary '
        'cohesion? Coupling van Genuchten–Mualem retention (1976, 1980) with Lu, Godt & Wu suction stress (2010, '
        'DOI 10.1029/2009WR008646) separates monotonic silty loam (n = 1.60; FS drops from 1.557 at ψ = 24 kPa to 0.962 '
        'at ψ = 2 kPa) from non-monotonic clean sand (n = 2.68; FS = 0.936 at ψ = 40 kPa).'
    ),
}

META_3D = (
    'Unsaturated Suction Stress & Infinite-Slope Stability Surface',
    'X: Matric Suction ψ (kPa) · Z: Slope Angle β (°) · Y: Factor of Safety Margin FS − 1',
)

ES_TRANSLATION = {
    'title_es': 'Esfuerzo de Succión en Suelos No Saturados, Retención de van Genuchten–Mualem e Inestabilidad de Laderas',
    'subtitle_es': (
        'Continuación de los Folios E.05 y E.13: estudio geotécnico ilustrativo que acopla la retención de van Genuchten–Mualem '
        'S_e(ψ) y K_r(S_e), el esfuerzo de succión cerrado de Lu–Godt–Wu σ^s = −S_e ψ y el factor de seguridad FS en ladera infinita.'
    ),
    'why_es': (
        'Como los puentes de agua que sostienen un castillo de arena húmeda, la succión mátrica sujeta las partículas del suelo '
        'por encima del nivel freático; cuando la lluvia satura los poros, ese agarre capilar cae incluso antes de haber presión positiva.'
    ),
    'plain_es': (
        'En palabras sencillas, el suelo sobre el manto freático no está seco ni inundado: conserva diminutos meniscos de agua '
        'entre los granos que tiran hacia adentro como ligas microscópicas. Ese tirón capilar aporta resistencia adicional que '
        'puede sostener una ladera más empinada que su ángulo de fricción drenado. Al infiltrarse agua de lluvia intensa, los '
        'poros se llenan, los meniscos pierden curvatura y el factor de seguridad cae por debajo de 1.0 incluso cuando el agua '
        'de poro sigue en tensión.'
    ),
    'deep_es': (
        'En el modelo de van Genuchten (1980, DOI 10.2136/sssaj1980.03615995004400050002x) y Mualem (1976, '
        'DOI 10.1029/WR012i003p00513), la saturación efectiva es S_e(ψ) = [1 + (α_vG ψ)^n]^(−m) con m = 1 − 1/n (n > 1). '
        'Lu, Godt y Wu (2010, DOI 10.1029/2009WR008646) definen el esfuerzo de succión σ^s = −S_e ψ ≤ 0: en suelo franco limoso '
        '(n = 1.60 ≤ 2, α_vG = 0.02 kPa^−1, γ = 19.0 kN/m^3, c\' = 2.0 kPa, φ\' = 28.0°, z = 2.0 m, β = 34.0°), ψ = 24.0 kPa '
        'da S_e = 0.904, K_r = 0.1662, σ^s = −21.69 kPa y FS = 1.557, bajando a FS = 0.962 en ψ = 2.0 kPa (Lu y Godt 2008, '
        'DOI 10.1029/2008WR006976). En arena limpia (n = 2.68 > 2, α_vG = 0.145 kPa^−1, γ = 18.0 kN/m^3), |σ^s| alcanza un pico '
        'de 4.52 kPa en ψ = 7.964 kPa y cae a 2.08 kPa en ψ = 40.0 kPa (FS = 0.936 a β = 36°, frente a 2.320 con el defecto χ = 1.0). '
        'El modelo fija ψ uniforme y γ constante en el plano de falla. Esta hipótesis de nivel T1–T2 queda falsada donde el flujo '
        'topográfico 3D, macroporos (Iverson 2000, DOI 10.1029/2000WR900090), histéresis o cohesión de raíces controlen el deslizamiento.'
    ),
    'bridge_es': (
        'Ponderar la succión mátrica con S_e (σ^s = −S_e ψ) separa la falla por humedecimiento en limos de la pérdida de puentes '
        'capilares al secarse una arena limpia (modelo ilustrativo de succión estacionaria).'
    ),
 'act1_dropcap_es': 'Cualquiera que haya construido un castillo de arena durante la marea baja ha observado de cerca una paradoja geotécnica: la arena seca cae formando un cono plano a unos 32°, la arena completamente sumergida se desploma y queda plana bajo el agua, pero la arena húmeda se mantiene en paredes verticales. La sujeción oculta que mantiene unidos esos granos es el agua capilar bajo tensión —presión de poros manométrica negativa por encima del nivel freático, llamada succión mátrica ψ = u_a − u_w—. En 1976, Yechezkel Mualem vinculó la distribución del tamaño de los poros con la conductividad hidráulica no saturada (Water Resources Research, DOI 10.1029/WR012i003p00513), y en 1980 Martinus van Genuchten convirtió esa integral en una curva característica suelo-agua de forma cerrada y suavizada (Soil Science Society of America Journal, DOI 10.2136/sssaj1980.03615995004400050002x). Mientras tanto, Fredlund, Morgenstern y Widger (1978, Canadian Geotechnical Journal, DOI 10.1139/t78-029) formalizaron la resistencia al corte en suelos no saturados utilizando el esfuerzo normal neto y la succión mátrica como dos variables independientes del estado de esfuerzo. Hoy en día, comprender cuándo la succión capilar sostiene una ladera por encima de su ángulo de fricción —y con qué rapidez la lluvia de una tormenta elimina esa succión— es fundamental para el pronóstico de deslizamientos de tierra inducidos por lluvias.',
 'act1_body_es': "En el año 2000, Richard M. Iverson acopló la física de infiltración transitoria con la estabilidad de taludes infinitos para mostrar cómo la intensidad de la tormenta, la difusividad hidráulica y la humedad antecedente controlan el momento en que ocurren los deslizamientos superficiales (Water Resources Research, DOI 10.1029/2000WR900090). Ocho años después, Ning Lu y Jonathan W. Godt (2008, DOI 10.1029/2008WR006976) y Lu, Godt y Wu (2010, DOI 10.1029/2009WR008646) conectaron la ponderación empírica del esfuerzo efectivo χ de Bishop con los parámetros de retención de van Genuchten mediante un único esfuerzo de succión de forma cerrada: σ^s(ψ) = −S_e(ψ) ψ. En un coluvión franco-limoso (α_vG = 0.02 kPa^−1, n = 1.60, γ = 19.0 kN/m^3, c' = 2.0 kPa, φ' = 28.0°, profundidad del plano de deslizamiento z = 2.0 m) en un talud de 34.0°, una succión mátrica moderada de ψ = 24.0 kPa mantiene una saturación efectiva S_e = 0.904, un esfuerzo de succión σ^s = −21.69 kPa y un Factor de Seguridad de talud infinito FS = 1.557. Al humedecer el suelo hasta ψ = 2.0 kPa —estando aún bajo presión de agua de poros negativa— el σ^s cae a −2.00 kPa y el FS baja a 0.962, situándose por debajo del equilibrio límite.",
 'act1_stakes_es': "Distinguir el esfuerzo de succión efectivo real −S_e ψ de la extrapolación lineal ingenua de Terzaghi −ψ es crucial para la detección de riesgos en carreteras, diques y cuencas montañosas. En arena limpia gruesa (α_vG = 0.145 kPa^−1, n = 2.68, γ = 18.0 kN/m^3, c' = 0 kPa, φ' = 32.0°, β = 36.0°), los meniscos capilares se rompen una vez que la succión supera el pico de entrada de aire en ψ_peak = 7.964 kPa (σ^s = −4.52 kPa, FS = 1.025). Para ψ = 40.0 kPa, la saturación efectiva cae a S_e = 0.052, el esfuerzo de succión se reduce a −2.08 kPa y el FS real cae a 0.936 (< 1.0). Multiplicar la ψ total por χ = 1.0 en lugar de S_e predeciría −40.0 kPa de sujeción ficticia y un FS = 2.320, ocultando la razón por la cual los taludes secos o excesivamente gruesos fallan por encima de su ángulo de fricción.",
 'pullquote_es': '"El suelo húmedo no espera a que haya una presión positiva de inundación para fallar: una vez que el agua de lluvia suaviza la saturación efectiva S_e, el término de sujeción capilar σ^s = −S_e ψ se desvanece y un talud pronunciado puede deslizarse aun estando no saturado."',
 'act2_analogy_es': 'Imagina que apilas canicas de vidrio húmedas en una bandeja de madera inclinada. Cuando hay la cantidad justa de agua cubriendo cada punto de contacto, los cuellos de tensión superficial atraen a las canicas adyacentes, de modo que la pila resiste el deslizamiento incluso si se inclina más allá de su ángulo de reposo seco. Inunda la bandeja con una manguera y los cuellos de agua se fusionarán en agua volumétrica sin atracción interna, permitiendo que las canicas se deslicen; seca las canicas por completo y los cuellos de agua se romperán, haciendo que rueden nuevamente. Solo en la ventana intermedia no saturada —controlada por la uniformidad del tamaño de los poros n— permanecen activos los puentes de agua.',
 'act2_plain_primer_es': "Nuestro laboratorio geotécnico interactivo muestra dos parámetros principales del modelo de detección de forma cerrada. El primer deslizador es la Succión Mátrica en el Plano de Deslizamiento (ψ = u_a − u_w, de 0.0 a 120.0 kPa), que representa la tensión capilar a una profundidad z = 2.0 m dentro del talud franco-limoso. Si arrastras ψ hacia 0.0 kPa, simulas el humedecimiento por tormenta: la permeabilidad relativa K_r aumenta bruscamente de 0.1662 hacia 1.0000, mientras que el esfuerzo de succión |σ^s| colapsa hacia 0.00 kPa y el FS cae por debajo de 1.0 cerca de ψ = 3.27 kPa. El segundo deslizador es la Inclinación del Talud (β, de 20.0° a 45.0°), que muestra cómo los taludes con una pendiente menor a φ' = 28.0° se mantienen por encima del equilibrio límite incluso saturados, mientras que los taludes más pronunciados dependen de la succión.",
 'act2_intuition_es': "En van Genuchten (1980), con la restricción de Mualem m = 1 − 1/n (n > 1), la saturación efectiva S_e(ψ) = [1 + (α_vG ψ)^n]^(−m) disminuye gradualmente desde 1 en ψ = 0 hacia 0 ante una succión elevada. Multiplicar S_e por ψ produce el esfuerzo de succión de Lu–Godt–Wu σ^s(ψ) = −S_e(ψ) ψ ≤ 0, por lo que el esfuerzo normal efectivo en un plano a profundidad z se convierte en σ'_n = γ z cos²β − σ^s = γ z cos²β + S_e ψ. Al diferenciar |σ^s(ψ)|, se observa una división del exponente crítico en n = 2: para 1 < n ≤ 2 (franco limoso, n = 1.60), d|σ^s|/dψ se mantiene positivo para todo ψ ≥ 0; para n > 2 (arena limpia, n = 2.68), d|σ^s|/dψ cambia a negativo después de ψ_peak = [α_vG (n − 2)^(1/n)]^(−1) = 7.964 kPa. Fíjate en los límites del modelo: α_vG está en kPa^−1, γ se mantiene constante en lugar de variar como γ(θ), y ψ se prescribe de manera uniforme en z = 2.0 m.",
 'act2_deepening_es': "Mantener la ponderación del esfuerzo efectivo de Bishop igual a S_e en lugar de 1.0 resuelve ambos extremos de la falla no saturada. En suelo saturado (ψ = 0), S_e = 1 y σ^s = 0 recuperan directamente la ecuación de Terzaghi; por debajo del nivel freático (ψ < 0, u_w > u_a), la presión positiva del agua en los poros reduce σ'_n = σ_n − u_w. Por el contrario, aplicar χ = 1.0 en arena seca a ψ = 40.0 kPa ignora que solo el 5.2% del espacio poroso efectivo aún retiene agua (S_e = 0.052), creando artificialmente 40.0 kPa de resistencia a la tensión en lugar de 2.08 kPa y convirtiendo una pendiente de arena inestable de 36° (FS = 0.936) en un FS = 2.320 engañoso. Nota también que la K_r(S_e) de Mualem presenta una pendiente pronunciada dK_r/dψ → −∞ cuando ψ → 0+ si 1 < n < 2, lo que requiere un ajuste numérico cuidadoso cerca de la saturación.",
 'act4_human_ai_es': 'Los deslizamientos superficiales provocados por tormentas intensas amenazan vecindarios en laderas, carreteras de montaña y terraplenes en todo el mundo. Hacer que las matemáticas de la succión en la zona vadosa sean auditables —separando la forma de retención de poros (S_e), la amplificación de la conductividad hidráulica durante el humedecimiento (K_r) y el anclaje capilar (σ^s = −S_e ψ)— permite que ingenieros civiles, hidrólogos y scripts de verificación automatizada prueben los supuestos de frontera abiertamente, en lugar de tratar las laderas como cajas negras. Este folio establece una hipótesis de cribado explícita de Nivel T1–T2 con límites físicos claros.',
 'act4_deepening_es': "Bajo la hipótesis de Nivel T1–T2 planteada aquí, las laderas superficiales no saturadas con β > φ' dependen de S_e ψ para mantenerse por encima de FS = 1.0 y pierden el equilibrio a medida que el humedecimiento eleva S_e hacia la zona de entrada de aire antes de que se desarrolle una presión de poros positiva, mientras que las arenas limpias (n > 2) también pierden resistencia capilar al secarse. Esta hipótesis de succión constante en 1D queda explícitamente refutada en cualquier cuenca donde la convergencia topográfica 3D, el flujo preferencial por macroporos o raíces (Iverson 2000, DOI 10.1029/2000WR900090), la histéresis de la SWCC entre humedecimiento y secado, la exfiltración artesiana del lecho rocoso o la cohesión mecánica de raíces leñosas controlen el tiempo del deslizamiento. Vincular verificadores deterministas de Python con un defecto inducido de χ = 1.0 evita que las ilusiones de estabilidad en suelo seco pasen las revisiones automatizadas.",
 'disc_body_es': '¿Por qué fallan las laderas empinadas no saturadas antes de que el agua en los poros se vuelva positiva, mientras que las arenas limpias y secas pierden cohesión capilar? Vincular la retención de van Genuchten–Mualem (1976, 1980) con el esfuerzo de succión de Lu, Godt & Wu (2010, DOI 10.1029/2009WR008646) permite diferenciar el franco limoso monotónico (n = 1.60; el FS cae de 1.557 en ψ = 24 kPa a 0.962 en ψ = 2 kPa) de la arena limpia no monotónica (n = 2.68; FS = 0.936 en ψ = 40 kPa).',
 'steps_es': [
     'Etapa 1 (Retención de Agua de van Genuchten–Mualem, continuación de E.05): Por encima del nivel freático (ψ = u_a − u_w ≥ 0 kPa), los poros del suelo contienen tanto aire como agua capilar. van Genuchten (1980, DOI 10.2136/sssaj1980.03615995004400050002x) parametriza la saturación efectiva como S_e(ψ) = [1 + (α_vG ψ)^n]^(−m) con m = 1 − 1/n (requiriendo n > 1), y Mualem (1976, DOI 10.1029/WR012i003p00513) define K_r(S_e) = S_e^(1/2) [1 − (1 − S_e^(1/m))^m]^2. En un franco limoso (α_vG = 0.02 kPa^−1, n = 1.60, m = 0.375) a ψ = 24.0 kPa, S_e = 0.904 y K_r = 0.1662.',
     "Etapa 2 (Esfuerzo de Succión σ^s de Lu–Godt–Wu y División del Exponente de Poros): Lu, Godt & Wu (2010, DOI 10.1029/2009WR008646) unifican el esfuerzo efectivo de Bishop σ' = (σ − u_a) − σ^s mediante el esfuerzo de succión de forma cerrada σ^s(ψ) = −S_e(ψ) ψ ≤ 0 (convención de compresión positiva, por lo que un σ^s negativo atrae los granos). Para el franco limoso (1 < n ≤ 2), |σ^s| aumenta monotónicamente (−21.69 kPa en ψ = 24.0 kPa; −65.34 kPa en ψ = 120.0 kPa). Para la arena limpia (n = 2.68 > 2, α_vG = 0.145 kPa^−1), |σ^s| alcanza su punto máximo en ψ_peak = 7.964 kPa (−4.52 kPa) y disminuye hasta −2.08 kPa en ψ = 40.0 kPa.",
     "Etapa 3 (Colapso por Humedecimiento en Pendiente Infinita mientras sigue No Saturada): Siguiendo a Lu & Godt (2008, DOI 10.1029/2008WR006976) con succión uniforme constante en z = 2.0 m, γ = 19.0 kN/m^3, c' = 2.0 kPa y φ' = 28.0°, una pendiente empinada de franco limoso a β = 34.0° (> φ') se mantiene en FS = 1.557 cuando ψ = 24.0 kPa. El humedecimiento por lluvia hasta ψ = 2.0 kPa reduce el FS a 0.962 (< 1.0) incluso antes de que la presión del agua en los poros se vuelva positiva, y la saturación (ψ = 0 kPa, K_r = 1.0) reduce el FS a 0.902.",
     "Etapa 4 (Hipótesis Abierta, Nivel T1–T2 y Condición de Refutación): Hipótesis (Nivel T1–T2): en laderas superficiales no saturadas más empinadas que su ángulo de fricción drenada (β > φ'), el colapso provocado por tormentas por debajo de FS = 1.0 sigue la pérdida de S_e ψ durante el humedecimiento en lugar de esperar a una u_w positiva, mientras que establecer Bishop χ = 1.0 en arena limpia seca (ψ = 40.0 kPa, γ = 18.0 kN/m^3, c' = 0, φ' = 32°, β = 36°) infla falsamente el FS de 0.936 a 2.320. Esta hipótesis de succión constante en 1D queda refutada donde la convergencia del flujo topográfico 3D, el bypass por macroporos (Iverson 2000, DOI 10.1029/2000WR900090), la histéresis de la rama de humedecimiento o la cohesión de las raíces gobiernen la falla en campo.",
 ],
 'rules_es': [
     'Aplica el dominio físico psi = u_a - u_w >= 0 kPa, alpha_vg > 0 kPa^-1 y n > 1.0 (m = 1 - 1/n en (0, 1)) para la saturación efectiva de van Genuchten S_e(psi) = [1 + (alpha_vg * psi)^n]^(-m) y la conductividad hidráulica relativa de Mualem K_r(S_e).',
     'Calcula el esfuerzo de succión de forma cerrada de Lu-Godt-Wu como sigma_s(psi) = -S_e(psi) * psi <= 0 (con sigma_s = 0 en psi = 0), manteniendo la ponderación efectiva chi = S_e en lugar de extrapolar la chi = 1.0 de Terzaghi al suelo no saturado.',
     'Diferencia la retención monotónica de grano fino (1 < n <= 2, franco limoso donde |sigma_s| crece monotónicamente con la succión) de la retención no monotónica de grano grueso (n > 2, arena limpia donde |sigma_s| alcanza un pico cerca de la entrada de aire y disminuye hacia cero al secarse).',
     'Plantea la estabilidad de pendiente infinita como una hipótesis de cribado de Nivel T1-T2 de succión constante y gamma constante, que requiere filtración 3D, histéresis de humedecimiento-secado y tensiometría de campo antes de cualquier evaluación de pendiente a nivel de sitio.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Colapso por Humedecimiento de Tormenta mientras sigue No Saturada): Mantén la Inclinación de la Pendiente β = 34.0° y arrastra la Succión Matricial ψ hacia abajo desde 24.0 kPa hacia 2.0 kPa. Observa cómo K_r sube de 0.1662 a 0.7308 mientras σ^s se debilita de −21.69 kPa a −2.00 kPa y el FS cae de 1.557 a 0.962 (< 1.0) mientras el agua en los poros aún está en tensión.',
     "Experimento 2 (Límite de Saturación Total ψ = 0 kPa y Ángulo Drenado β ≤ 28°): Pon ψ = 0.0 kPa para verificar el límite saturado (S_e = 1.000, K_r = 1.0000, σ^s = 0.00 kPa, FS = 0.902 en β = 34°). Ahora arrastra β por debajo de φ' = 28.0° hacia 24.0° y observa cómo el FS se mantiene por encima de 1.2 incluso con succión cero.",
     'Experimento 3 (Exponente n > 2 Arena No Monotónica y Observatorio de 4 Lentes): Compara el franco limoso (n = 1.60, |σ^s| monotónico) con la referencia de arena limpia (n = 2.68, pico de |σ^s| = 4.52 kPa en ψ = 7.964 kPa, bajando a 2.08 kPa en ψ = 40.0 kPa), y revisa las pestañas del Observatorio de 4 Lentes (Superficie 3D, Retratos de Fase, Cinta de Kirchhoff, Radar Polar).',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Meniscos Capilares entre Granos No Saturados',
     'analogy_sub': 'Los cuellos de agua atraen los granos mediante σ^s = −S_e ψ mientras los poros abiertos aún drenan aire',
     'force_a_title': 'Succión Matricial (ψ = u_a − u_w)',
     'force_a_sub': 'El humedecimiento por lluvia reduce ψ hacia 0, elevando K_r hacia 1 y eliminando el anclaje capilar',
     'force_b_title': "Inclinación de la Pendiente (β vs. φ')",
     'force_b_sub': "Las pendientes más empinadas que φ' = 28° requieren c' y −σ^s tan φ' para mantener FS ≥ 1.0",
     'threshold_title': 'Equilibrio Límite de Pendiente Infinita',
     'threshold_pass': 'Modelo por encima del umbral: FS ≥ 1.0 bajo ψ uniforme constante (no flujo transitorio)',
     'threshold_fail': "Por debajo del equilibrio: FS < 1.0 antes de u_w positiva (β > φ' y ψ < 3.27 kPa a 34°)",
 },
 'sidenote_1_es': {
     'kicker': 'NOTA E.14-A · PICO DE SUCCIÓN EN FRANCO LIMOSO FINO (n ≤ 2) VS. ARENA LIMPIA (n > 2)',
     'body': "Diferenciar |σ^s(ψ)| = ψ [1 + (α_vG ψ)^n]^(−(n−1)/n) muestra que d|σ^s|/dψ cambia de signo solo cuando n > 2. En el franco limoso fino (n = 1.60 ≤ 2), las películas adsorbentes y las distribuciones amplias de tamaño de poro mantienen un esfuerzo de succión tensil que crece monotónicamente en el rango de succión modelado. En la arena limpia uniforme (n = 2.68 > 2, α_vG = 0.145 kPa^−1), los puentes capilares pendulares se rompen después de ψ_peak = 7.964 kPa (|σ^s| = 4.52 kPa), reduciendo |σ^s| a 2.08 kPa en ψ = 40.0 kPa y dejando la arena seca en FS = 0.936 cuando β = 36° > φ' = 32°.",
 },
 'sidenote_2_es': {
     'kicker': 'NOTA E.14-B · ψ PRESCRITA CONSTANTE, γ CONSTANTE Y CONVENCIÓN DE UNIDADES DE α_vG',
     'body': 'Este modelo simplificado de dos deslizadores prescribe una ψ uniforme constante en z = 2.0 m y una γ constante, en lugar de integrar la difusión transitoria acoplada de Richards (Iverson 2000, DOI 10.1029/2000WR900090) o el peso unitario dependiente de la humedad γ(θ) (Lu & Godt 2008, DOI 10.1029/2008WR006976). También revisa cuidadosamente las unidades de los parámetros: α_vG aquí usa kPa^−1 (coincidiendo con ψ en kPa), mientras que las tablas de suelos de Carsel & Parrish reportan α en cm^−1 de carga hidráulica (1 kPa ≈ 10.194 cm H2O). Por debajo del nivel freático (ψ < 0), se aplica la presión de poros saturada de Terzaghi.',
 },
}
