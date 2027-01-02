#!/usr/bin/env python3
"""Folio E.14 (ENGINEERING): Unsaturated Soil Suction Stress, van Genuchten-Mualem Water Retention & Rainfall-Induced Infinite-Slope Instability."""
from __future__ import annotations

SLUG = 'e14'

PILLAR = 'engineering'

FOLIO = {
    'folio_id': 'E.14',
    'slug': 'e14',
    'pillar': 'engineering',
    'category_code': 'E',
    'parent_folios': ['E.05', 'E.13'],
    'lineage_mode': 'CONTINUATION · Continues E.05 Terzaghi Effective Stress & E.13 Biot Poroelasticity',
    'title': 'Unsaturated Soil Suction Stress, van Genuchten–Mualem Water Retention & Rainfall-Induced Infinite-Slope Instability',
    'subtitle': (
        'Continuing Folios E.05 and E.13: an explanatory geotechnical model—not a slope or structural design method—'
        'coupling unsaturated water retention, closed-form capillary suction stress, and infinite-slope equilibrium '
        'across wetting hillslopes and dry sands.'
    ),
    'date_published': '2026-11-21',
    'date_redated': '2026-11-21',
    'current_edition': 'REV 1.0',
    'status_badge': 'VADOSE GEOMECHANICS · REV 1.0',
    'primary_kernel': 'skills/engineering/e14/verify_e14_unsaturated_suction.py',
    'kernel_verdict': 'Silty-loam readouts 1–4 recomputed; clean sand fixed reference',
    'kernel_verdict_es': 'Lecturas 1–4 recalculadas en franco limoso; arena limpia fija',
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
            'label': 'Matric Suction at Slip Plane',
            'min': 0.0,
            'max': 120.0,
            'step': 2.0,
            'value': 24.0,
            'unit': ' kPa',
        },
        {
            'label': 'Slope Inclination',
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
            'van Genuchten (1980, DOI 10.2136/sssaj1980.03615995004400050002x) sets S_e(ψ) = [1 + (α_vG ψ)^n]^(−m) with '
            'm = 1 − 1/n (n > 1), and Mualem (1976, DOI 10.1029/WR012i003p00513) gives K_r(S_e) = S_e^(1/2) '
            '[1 − (1 − S_e^(1/m))^m]^2. In silty loam (α_vG = 0.02 kPa^−1, n = 1.60, m = 0.375) at ψ = 24.0 kPa, '
            'S_e = 0.904 and K_r = 0.1662.'
        ),
        (
            'Stage 2 (Lu–Godt–Wu Suction Stress σ^s & Pore-Exponent Split): Lu, Godt & Wu (2010, DOI 10.1029/2009WR008646) '
            'write σ\' = (σ − u_a) − σ^s with closed-form σ^s(ψ) = −S_e(ψ) ψ ≤ 0 (compression-positive). For silty loam '
            '(1 < n ≤ 2), |σ^s| grows monotonically (−21.69 kPa at ψ = 24.0 kPa; −65.34 kPa at ψ = 120.0 kPa). For clean sand '
            '(n = 2.68 > 2, α_vG = 0.145 kPa^−1), |σ^s| peaks at ψ_peak = 7.964 kPa (−4.52 kPa) and drops to −2.08 kPa at '
            'ψ = 40.0 kPa (fixed offline reference).'
        ),
        (
            'Stage 3 (Infinite-Slope Wetting Collapse While Still Unsaturated): Under Lu & Godt (2008, '
            'DOI 10.1029/2008WR006976) with steady uniform suction at z = 2.0 m, γ = 19.0 kN/m^3, c\' = 2.0 kPa, and '
            'φ\' = 28.0°, a silty-loam slope at β = 34.0° (> φ\') gives FS = 1.557 at ψ = 24.0 kPa, drops below 1.0 near '
            'ψ = 3.27 kPa, reaches FS = 0.962 at ψ = 2.0 kPa, and hits FS = 0.902 at ψ = 0 kPa (not for real slopes).'
        ),
        (
            'Stage 4 (Open Hypothesis, Tier T1–T2, & Falsification Condition): Hypothesis (Tier T1–T2): in shallow '
            'unsaturated hillslopes with β > φ\', storm slip below FS = 1.0 tracks the loss of S_e ψ during wetting before '
            'u_w turns positive, whereas setting Bishop χ = 1.0 on dry clean sand (ψ = 40.0 kPa, γ = 18.0 kN/m^3, c\' = 0, '
            'φ\' = 32°, β = 36°) inflates FS from 0.936 to 2.320. Falsified where 3D convergence, macropores, '
            'hysteresis, or root cohesion governs field failure; it also omits the transient rain infiltration treated '
            'by Iverson (2000, DOI 10.1029/2000WR900090).'
        ),
    ],
    'readouts': [
        {'label': 'Effective Saturation & Conductivity', 'value': 'S_e = 0.904 · K_r = 0.1662 (model)'},
        {'label': 'Lu–Godt–Wu Suction Stress (σ^s)', 'value': '−21.69 kPa (σ\'_n = 47.81 kPa, model)'},
        {'label': 'Infinite-Slope Factor of Safety (FS)', 'value': 'FS = 1.557 (τ = 17.62 kPa, model)'},
        {'label': 'Mohr–Coulomb Suction Regime', 'value': 'ABOVE LIMIT EQUILIBRIUM (FS >= 1.2, model)'},
    ],
    'spec_plate': {
        'division': 'VADOSE GEOTECHNICS / CSI 31 32 00 (FILING LABEL · NOT A DESIGN METHOD)',
        'title': 'Unsaturated Silty-Loam & Clean-Sand Hillslope Suction-Stress Explanatory Model',
        'body': (
            'Explanatory closed-form model, not a site geotechnical investigation or slope-stability design method '
            '(none of these numbers may be used on a real slope or structure): prescribes steady uniform matric suction '
            'ψ ≥ 0 kPa at slip-plane depth z = 2.0 m with constant unit weight γ = 19.0 kN/m^3 (silty loam, live sliders) '
            'or 18.0 kN/m^3 (clean sand, fixed reference), α_vG in kPa^−1 (1 kPa ≈ 10.197 cm H2O), and u_a = 0. Below the '
            'water table (u_w > u_a, ψ < 0), behavior transitions to saturated Terzaghi effective stress.'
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
            'In fine silty loam (n = 1.60 ≤ 2), adsorptive films and broad pore sizes keep tensile suction stress growing '
            'monotonically across the modeled range. In clean sand (n = 2.68 > 2, α_vG = 0.145 kPa^−1), pendular bridges '
            'break past ψ_peak = 7.964 kPa (|σ^s| = 4.52 kPa), dropping |σ^s| to 2.08 kPa at ψ = 40.0 kPa (FS = 0.936 at '
            'β = 36° > φ\' = 32°).'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE E.14-B · STEADY PRESCRIBED ψ, CONSTANT γ & α_vG UNIT CONVENTION',
        'body': (
            'This reduced two-slider model omits transient Richards infiltration (Iverson 2000, DOI 10.1029/2000WR900090) '
            'and moisture-dependent unit weight γ(θ) (Lu & Godt 2008, DOI 10.1029/2008WR006976). Note parameter units: '
            'α_vG here uses kPa^−1 to match ψ in kPa, whereas water-head retention tables express α in cm^−1 '
            '(1 kPa ≈ 10.197 cm H2O).'
        ),
    },
    'skill': {
        'filename': 'unsaturated-suction-slope-SKILL.md',
        'name': 'unsaturated-suction-slope',
        'description': (
            'Explanatory civil geotechnical companion (not a slope or structural design method; none of its numbers '
            'apply to real slopes or structures) for van Genuchten-Mualem water retention, Lu-Godt-Wu closed-form '
            'suction stress, and infinite-slope limit equilibrium.'
        ),
        'rules': [
            (
                'Explanation, not a design method: none of these steady-suction, constant-gamma model numbers (silty-loam '
                'browser sliders or fixed clean-sand offline reference) may be used on a real structure or slope.'
            ),
            (
                'Enforce psi = u_a - u_w >= 0 kPa, alpha_vg > 0 kPa^-1, and n > 1.0 (m = 1 - 1/n in (0, 1)) '
                'for van Genuchten effective saturation S_e(psi) = [1 + (alpha_vg * psi)^n]^(-m) and Mualem relative '
                'hydraulic conductivity K_r(S_e).'
            ),
            (
                'Compute Lu-Godt-Wu closed-form suction stress as sigma_s(psi) = -S_e(psi) * psi <= 0 (sigma_s = 0 at '
                'psi = 0), keeping effective weighting chi = S_e rather than extrapolating Terzaghi chi = 1.0 into '
                'unsaturated soil.'
            ),
            (
                'Distinguish monotonic fine-grained retention (1 < n <= 2, silty loam) from non-monotonic coarse-grained '
                'retention (n > 2, clean sand peaking at psi_peak = [alpha_vg * (n - 2)^(1/n)]^(-1)), and note that 3D '
                'seepage, hysteresis, and root cohesion remain unmodeled.'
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
                'steady-suction model outputs rather than field measurements or design calculations.'
            ),
        }
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '13 MIN READ',
    'word_count': '3,180 WORDS',
    'scite': {
        'doi': '10.2136/sssaj1980.03615995004400050002x',
        'fetched_on': '2026-12-24',
        'citing_publications': 29192,
        'supporting': 106,
        'mentioning': 12825,
        'contrasting': 4,
        'unclassified': 541,
        'total_smart_citations': 13476,
        'retracted': False,
        'summary': (
            'Scite index entry [observed: Scite ML citation classification, accessed 2026-12-24] for van Genuchten 1980, '
            '"A Closed-form Equation for Predicting the Hydraulic Conductivity of Unsaturated Soils" '
            '(Soil Science Society of America Journal, DOI 10.2136/sssaj1980.03615995004400050002x): '
            '29,192 citing publications and 13,476 classified citation statements (106 supporting, 12,825 mentioning, '
            '4 contrasting, 541 unclassified) with no retraction notice. These counts describe that paper, not this folio.'
        ),
    },
}

LONGFORM_DATA = {
    'reading_time': '13 MIN READ',
    'word_count': '3,180 WORDS',
    'parent_folios': ['E.05', 'E.13'],
    'lineage_mode': 'CONTINUATION · Continues E.05 Terzaghi Effective Stress & E.13 Biot Poroelasticity',
    'scite': {
        'doi': '10.2136/sssaj1980.03615995004400050002x',
        'fetched_on': '2026-12-24',
        'citing_publications': 29192,
        'supporting': 106,
        'mentioning': 12825,
        'contrasting': 4,
        'unclassified': 541,
        'total_smart_citations': 13476,
        'retracted': False,
        'summary': (
            'Scite index entry [observed: Scite ML citation classification, accessed 2026-12-24] for van Genuchten 1980, '
            '"A Closed-form Equation for Predicting the Hydraulic Conductivity of Unsaturated Soils" '
            '(Soil Science Society of America Journal, DOI 10.2136/sssaj1980.03615995004400050002x): '
            '29,192 citing publications and 13,476 classified citation statements (106 supporting, 12,825 mentioning, '
            '4 contrasting, 541 unclassified) with no retraction notice. These counts describe that paper, not this folio.'
        ),
    },
    'act1_title': 'Act I — Why damp sand castles stand',
    'act1_dropcap': (
        'Anyone who shapes a damp sand castle at low tide sees an everyday puzzle of soil mechanics right on the beach. '
        'Dry beach sand pours out into a cone near 32 degrees. Under water it settles into much the same slope, and a sand castle\'s walls collapse. '
        'Yet damp sand stands in vertical walls. Capillary water held under tension between neighboring grains pulls them '
        'inward above the groundwater table. In 1976, Yechezkel Mualem linked pore-size distribution to unsaturated water '
        'flow, and in 1980 Martinus van Genuchten turned that integral into a smooth closed-form retention curve. '
        'Meanwhile, Delwyn Fredlund, Norbert Morgenstern, and R. A. Widger formalized shear strength in unsaturated soils '
        'in 1978 using net normal load and pore-water tension. Those three papers frame how capillary suction holds steep '
        'ground together and why storm rain erases it. This folio is an explanation, not a design method, and none of its '
        'numbers may be used on a real structure or slope.'
    ),
    'act1_plain_bridge': (
        'In plain words, soil above the groundwater table is neither bone-dry nor completely flooded. Tiny curved water '
        'bridges cling between soil grains and pull them inward, acting like millions of microscopic rubber bands. As '
        'long as the soil stays damp but not saturated, those capillary bridges supply extra clamping force—called '
        'suction stress—that can hold a hillside steeper than loose sand or silt could otherwise stand. During heavy '
        'rain, water soaking down from the surface fills the open air spaces and relaxes those curved films. That '
        'clamping force drops even before free groundwater pressure rises above zero. Once a slope steeper than its '
        'drained friction angle loses that suction, a shallow slide can start while pore water remains in tension. Very '
        'dry coarse sand loses its water bridges from the opposite side as films snap apart. Every figure here is an '
        'explanatory model, not a design method for real slopes or structures.'
    ),
    'act1_body': (
        'Building on Mualem (1976, DOI 10.1029/WR012i003p00513), Fredlund, Morgenstern, and Widger (1978, DOI '
        '10.1139/t78-029), and van Genuchten (1980, DOI 10.2136/sssaj1980.03615995004400050002x), in 2000 Richard M. '
        'Iverson coupled transient infiltration with infinite-slope stability (DOI 10.1029/2000WR900090). Eight years '
        'later, Ning Lu and Jonathan W. Godt (2008, DOI 10.1029/2008WR006976) and Lu, Godt, and Wu (2010, DOI '
        '10.1029/2009WR008646) linked Bishop\'s effective-stress weighting to van Genuchten retention via closed-form '
        'suction stress, multiplying effective saturation by matric suction. For silty loam (inverse scale 0.02 per kPa, '
        'pore exponent 1.60, unit weight 19.0 kN per cubic meter, cohesion 2.0 kPa, friction angle 28.0°, slip-plane '
        'depth 2.0 m) on a 34.0° slope, 24.0 kPa of matric suction gives effective saturation 0.904, suction stress '
        '−21.69 kPa, and FS 1.557; wetting to 2.0 kPa under negative pore-water pressure drops suction '
        'stress to −2.00 kPa and FS to 0.962 below equilibrium.'
    ),
    'act1_stakes': (
        'Separating saturation-weighted suction stress from naive linear Terzaghi extrapolation clarifies why unsaturated '
        'slopes fail at both wet and dry extremes, though this explanation is not a design method and none of its numbers '
        'may be used on a real slope or structure. In coarse clean sand (inverse scale 0.145 per kPa, pore exponent 2.68, '
        'unit weight 18.0 kN per cubic meter, cohesion 0 kPa, friction angle 32.0°, inclination 36.0°), capillary menisci '
        'break past the air-entry peak at 7.964 kPa (−4.52 kPa, FS 1.025). By 40.0 kPa of suction, effective saturation '
        'drops to 0.052, suction stress shrinks to −2.08 kPa, and modeled FS falls to 0.936 (below 1.0), whereas unit '
        'Bishop weighting 1.0 predicts −40.0 kPa and FS 2.320 on dry sand.'
    ),
    'pullquote': (
        '"Damp soil does not wait for positive floodwater pressure to fail: once rainwater softens effective saturation S_e, '
        'the capillary clamping term σ^s = −S_e ψ fades and a steep slope can slip while still unsaturated."'
    ),
    'chronology': [
        (
            '1976',
            'Yechezkel Mualem derives a predictive integral relation connecting the soil-water retention curve to unsaturated '
            'relative hydraulic conductivity (Water Resources Research, DOI 10.1029/WR012i003p00513).'
        ),
        (
            '1978',
            'Delwyn G. Fredlund, Norbert R. Morgenstern, and R. A. Widger formulate unsaturated soil shear strength in terms '
            'of net normal stress and matric suction (Canadian Geotechnical Journal, DOI 10.1139/t78-029).'
        ),
        (
            '1980',
            'Martinus Th. van Genuchten introduces a smooth closed-form water retention curve that pairs '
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
            'Lu, Godt, and D. T. Wu derive the closed-form suction stress characteristic equation and map its '
            'monotonic fine-grained versus non-monotonic coarse-grained soil regimes (Water Resources Research, DOI 10.1029/2009WR008646).'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: Sand-Castle Bridges, Exponent n & Suction Collapse',
    'act2_analogy': (
        'Damp glass marbles stacked on a tilted wooden tray show capillary clamping directly. When a thin water film coats '
        'each contact point, surface-tension necks pull adjacent marbles together so the pile resists sliding past its dry '
        'repose angle. Flood the tray with a hose, and those necks merge into bulk water without inward pull; bake the '
        'marbles dry, and the water necks snap apart. Where the analogy stops: natural hillside soils combine broad pore '
        'sizes, clay mineral films, layered seepage, and root networks that uniform glass marbles lack.'
    ),
    'act2_plain_primer': (
        'Two sliders drive the silty-loam browser solver while clean sand stays a fixed reference curve. Matric Suction at '
        'Slip Plane (from 0.0 to 120.0 kPa) sets capillary tension at depth 2.0 m: dragging it toward 0.0 kPa raises '
        'relative conductivity from 0.1662 toward 1.0000 while suction stress drops toward 0.00 kPa and Factor of Safety '
        'crosses below 1.0 near 3.27 kPa. Slope Inclination (from 20.0 to 45.0 degrees) shows angles gentler than 28.0 '
        'degrees staying above equilibrium even saturated, whereas steeper angles depend on capillary tension.'
    ),
    'distill_diagram': {
        'analogy_title': 'Capillary Menisci Between Unsaturated Grains',
        'analogy_sub': 'Water necks pull grains together via σ^s = −S_e ψ while open pores still drain air',
        'force_a_title': 'Matric Suction (ψ = u_a − u_w)',
        'force_a_sub': 'Rainfall wetting lowers ψ toward 0, raising K_r toward 1 and erasing capillary clamping',
        'force_b_title': 'Slope Inclination (β vs. φ\')',
        'force_b_sub': 'Slopes steeper than φ\' = 28° require c\' and −σ^s tan φ\' to hold FS ≥ 1.0',
        'threshold_title': 'Infinite-Slope Limit Equilibrium',
        'threshold_pass': 'Model above threshold: FS ≥ 1.0 under steady uniform ψ (not for real slopes)',
        'threshold_fail': 'Below equilibrium: FS < 1.0 before positive u_w (β > φ\' and ψ < 3.27 kPa at 34°)',
    },
    'act2_intuition': (
        'In van Genuchten (1980) with Mualem constraint m = 1 − 1/n (n > 1), effective saturation S_e(ψ) = '
        '[1 + (α_vG ψ)^n]^(−m) falls from 1 at ψ = 0 toward 0 at high suction. Multiplying S_e by ψ gives Lu–Godt–Wu '
        'suction stress σ^s(ψ) = −S_e(ψ) ψ ≤ 0, so effective normal stress at depth z is σ\'_n = γ z cos²β − σ^s = '
        'γ z cos²β + S_e ψ. Differentiating |σ^s(ψ)| sets a regime split at n = 2: for 1 < n ≤ 2 (silty loam, n = 1.60), '
        'd|σ^s|/dψ stays positive for all ψ ≥ 0; for n > 2 (clean sand, n = 2.68), d|σ^s|/dψ turns negative past '
        'ψ_peak = [α_vG (n − 2)^(1/n)]^(−1) = 7.964 kPa.'
    ),
    'act2_deepening': (
        'Setting Bishop\'s weighting to S_e rather than 1.0 across silty loam (α_vG = 0.02 kPa^−1, γ = 19.0 kN/m^3) and '
        'clean sand (α_vG = 0.145 kPa^−1, γ = 18.0 kN/m^3) captures both limits of unsaturated failure. At saturation '
        '(ψ = 0), S_e = 1 and σ^s = 0 recover Terzaghi\'s equation; below the water table (ψ < 0, u_w > u_a), positive '
        'pore pressure lowers σ\'_n = σ_n − u_w. Conversely, applying χ = 1.0 to dry sand at ψ = 40.0 kPa ignores that '
        'only 5.2% of effective pore space holds water (S_e = 0.052), turning an unstable 36° sand slope (FS = 0.936) '
        'into a misleading FS = 2.320. Note also that Mualem\'s K_r(S_e) has a steep derivative dK_r/dψ → −∞ as ψ → 0+ '
        'when 1 < n < 2, requiring numerical clamping near saturation.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Storm Wetting Collapse While Still Unsaturated): Keep Slope Inclination β = 34.0° and drag Matric '
            'Suction ψ downward from 24.0 kPa toward 2.0 kPa. Watch K_r surge from 0.1662 to 0.7308 while σ^s weakens from '
            '−21.69 kPa to −2.00 kPa and FS drops from 1.557 to 0.962 (< 1.0) while pore water is still in tension.'
        ),
        (
            'Experiment 2 (Full Saturation Limit ψ = 0 kPa & Drained Angle β ≤ 28°): Set ψ = 0.0 kPa to inspect the saturated '
            'limit (S_e = 1.000, K_r = 1.0000, σ^s = 0.00 kPa, FS = 0.902 at β = 34°). Drag β below φ\' = 28.0° to 24.0° '
            'and observe FS = 1.336 (> 1.2) even at zero suction.'
        ),
        (
            'Experiment 3 (Fixed Clean-Sand Reference n > 2): Compare live silty loam (n = 1.60, '
            'monotonic |σ^s|) against the static clean-sand reference curve on Plate E.14-A (n = 2.68, peak |σ^s| = 4.52 kPa '
            'at ψ = 7.964 kPa, dropping to 2.08 kPa at ψ = 40.0 kPa).'
        ),
    ],
    'act4_title': 'Act IV — Imagining Humanity\'s Future: Falsifiable Hillslope Mechanics & Open Geotechnics',
    'act4_human_ai': (
        'Shallow rainfall-induced landslides damage hillside roads, embankments, and mountain catchments. Making '
        'vadose-zone suction equations inspectable—separating retention shape (S_e), wetting permeability gain (K_r), '
        'and capillary clamping (σ^s = −S_e ψ)—lets engineers, hydrologists, and open verifiers check model limits line '
        'by line. This folio frames a bounded Tier T1–T2 explanatory hypothesis, not a site design tool.'
    ),
    'act4_deepening': (
        'Under this Tier T1–T2 hypothesis, shallow unsaturated slopes with β > φ\' rely on S_e ψ to stay above FS = 1.0 '
        'and lose equilibrium during wetting before positive pore pressure forms, while clean sands (n > 2) also lose '
        'capillary strength upon drying. This 1D steady-suction model is falsified where 3D topographic convergence, '
        'preferential macropore flow, wetting-drying hysteresis, bedrock '
        'exfiltration, or root cohesion governs slip timing, and it omits the transient rain infiltration treated by '
        'Iverson (2000, DOI 10.1029/2000WR900090). Pairing the Python verifier with its χ = 1.0 planted defect '
        'rejects dry-sand stability illusions automatically.'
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
        '            <text x="48" y="206" font-size="10" fill="var(--tp-verdigris)">Steady-suction explanatory model · Recomputed by verify_e14_unsaturated_suction.py</text>\n'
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
        'at ψ = 2 kPa) from non-monotonic clean sand (n = 2.68; FS = 0.936 at ψ = 40 kPa). Explanatory model, not for design.'
    ),
}

META_3D = (
    'Unsaturated Suction Stress & Infinite-Slope Stability Surface',
    'X: Matric Suction ψ (kPa) · Z: Slope Angle β (°) · Y: Factor of Safety Margin FS − 1',
)

ES_TRANSLATION = {
    'act1_title_es': 'Acto I — Por qué se sostienen los castillos de arena húmeda',
    'title_es': 'Esfuerzo de Succión en Suelos No Saturados, Retención de van Genuchten–Mualem e Inestabilidad de Laderas',
    'subtitle_es': (
        'Continuación de los Folios E.05 y E.13: modelo geotécnico explicativo —no un método de diseño de taludes ni de '
        'estructuras— que acopla retención de agua no saturada, esfuerzo de succión capilar cerrado y equilibrio límite '
        'en ladera infinita; ninguna cifra puede usarse en una obra real.'
    ),
    'why_es': (
        'Como los puentes de agua que sostienen un castillo de arena húmeda, la succión mátrica sujeta las partículas del suelo '
        'por encima del nivel freático; cuando la lluvia satura los poros, ese agarre capilar cae incluso antes de haber presión positiva.'
    ),
    'plain_es': (
        'En palabras sencillas, el suelo sobre el manto freático no está seco del todo ni inundado. Diminutos meniscos '
        'curvos de agua entre los granos vecinos tiran hacia adentro como ligas microscópicas. Ese tirón capilar aporta '
        'resistencia adicional que puede sostener una ladera más empinada que su ángulo de fricción drenado. Durante una '
        'tormenta intensa, el agua que se infiltra desde la superficie llena los huecos de aire y aplana esas películas '
        'curvas. La sujeción capilar cae incluso antes de que la presión del agua subterránea se vuelva positiva. Al '
        'perder ese agarre, una ladera pronunciada puede deslizarse cuando el agua de poro todavía sigue en tensión. En '
        'arena gruesa muy seca ocurre el extremo opuesto, porque los puentes de agua se rompen al secarse. Esta página es '
        'una explicación conceptual, no un método de diseño, y ninguna cifra puede usarse en un talud o estructura real.'
    ),
    'deep_es': (
        'En van Genuchten (1980, DOI 10.2136/sssaj1980.03615995004400050002x) y Mualem (1976, DOI 10.1029/WR012i003p00513), '
        'S_e(ψ) = [1 + (α_vG ψ)^n]^(−m) con m = 1 − 1/n (n > 1). Lu, Godt y Wu (2010, DOI 10.1029/2009WR008646) definen '
        'σ^s = −S_e ψ ≤ 0: en franco limoso (n = 1.60, α_vG = 0.02 kPa^−1, γ = 19.0 kN/m^3, c\' = 2.0 kPa, φ\' = 28.0°, '
        'z = 2.0 m, β = 34.0°), ψ = 24.0 kPa da S_e = 0.904, K_r = 0.1662, σ^s = −21.69 kPa y FS = 1.557, bajando a '
        'FS = 0.962 en ψ = 2.0 kPa (Lu y Godt 2008, DOI 10.1029/2008WR006976). En arena limpia fija (n = 2.68, '
        'α_vG = 0.145 kPa^−1, γ = 18.0 kN/m^3), |σ^s| alcanza 4.52 kPa en ψ = 7.964 kPa y cae a 2.08 kPa en ψ = 40.0 kPa '
        '(FS = 0.936 a β = 36°, frente a 2.320 con χ = 1.0). Hipótesis T1–T2 explicativa (no de diseño), falsada donde '
        'flujo 3D, macroporos, histéresis o raíces gobiernen la falla; además omite la infiltración transitoria de '
        'lluvia que trata Iverson (2000, DOI 10.1029/2000WR900090).'
    ),
    'bridge_es': (
        'Ponderar la succión mátrica con S_e (σ^s = −S_e ψ) separa la falla por humedecimiento en limos de la pérdida de puentes '
        'capilares al secarse una arena limpia (modelo explicativo de succión estacionaria, no apto para diseño).'
    ),
    'act1_dropcap_es': (
        'Quien moldea un castillo de arena húmeda en marea baja observa de cerca una paradoja cotidiana de la mecánica de '
        'suelos en la playa. La arena seca cae formando un cono de cerca de treinta y dos grados. Bajo el agua se asienta con una pendiente muy parecida, y los muros de un castillo de arena se desmoronan. '
        'En cambio, la arena húmeda se sostiene en paredes verticales. El agua capilar bajo '
        'tensión entre granos vecinos los atrae hacia adentro por encima del nivel freático. En 1976, Yechezkel Mualem '
        'vinculó la geometría de los poros con el flujo no saturado, y en 1980 Martinus van Genuchten expresó esa curva '
        'de retención en forma cerrada. A la par, Delwyn Fredlund, Norbert Morgenstern y R. A. Widger formularon en 1978 '
        'la resistencia al corte con carga normal neta y tensión capilar. Este folio es una explicación, no un método de '
        'diseño, y ninguna cifra puede usarse en una estructura o ladera real.'
    ),
    'act1_body_es': (
        'A partir de Mualem (1976, DOI 10.1029/WR012i003p00513), Fredlund, Morgenstern y Widger (1978, DOI 10.1139/t78-029) '
        'y van Genuchten (1980, DOI 10.2136/sssaj1980.03615995004400050002x), Richard M. Iverson acopló en 2000 la '
        'infiltración transitoria con el equilibrio de ladera infinita (DOI 10.1029/2000WR900090). Luego, Ning Lu y '
        'Jonathan W. Godt (2008, DOI 10.1029/2008WR006976) y Lu, Godt y Wu (2010, DOI 10.1029/2009WR008646) conectaron la '
        'ponderación χ de Bishop con la retención de van Genuchten mediante σ^s(ψ) = −S_e(ψ) ψ. En un franco limoso '
        '(α_vG = 0.02 kPa^−1, n = 1.60, γ = 19.0 kN/m^3, c\' = 2.0 kPa, φ\' = 28.0°, z = 2.0 m) a 34.0°, ψ = 24.0 kPa '
        'da S_e = 0.904, σ^s = −21.69 kPa y FS = 1.557; bajar ψ a 2.0 kPa reduce σ^s a −2.00 kPa y el FS a 0.962.'
    ),
    'act1_stakes_es': (
        'Separar el esfuerzo de succión efectivo −S_e ψ de la extrapolación lineal −ψ aclara por qué los taludes no '
        'saturados fallan al humedecerse o al secarse, aunque esta explicación no es un método de diseño y ninguna de sus '
        'cifras puede usarse en un talud o estructura real. En arena limpia gruesa (α_vG = 0.145 kPa^−1, n = 2.68, '
        'γ = 18.0 kN/m^3, c\' = 0 kPa, φ\' = 32.0°, β = 36.0°), los meniscos se rompen tras ψ_peak = 7.964 kPa '
        '(σ^s = −4.52 kPa, FS = 1.025). En ψ = 40.0 kPa, S_e baja a 0.052, σ^s cae a −2.08 kPa y el FS modelado llega a '
        '0.936 (< 1.0), mientras que χ = 1.0 predeciría −40.0 kPa y FS = 2.320.'
    ),
    'pullquote_es': (
        '"El suelo húmedo no espera a que haya una presión positiva de inundación para fallar: una vez que el agua de '
        'lluvia suaviza la saturación efectiva S_e, el término de sujeción capilar σ^s = −S_e ψ se desvanece y un talud '
        'pronunciado puede deslizarse aun estando no saturado."'
    ),
    'act2_analogy_es': (
        'Un montón de canicas de vidrio húmedas sobre una charola de madera inclinada muestra esa sujeción capilar de '
        'cerca. Una película delgada de agua en cada contacto forma cuellos curvos que atraen las canicas vecinas y '
        'sostienen la pila por encima de su ángulo seco de reposo. Inundar la charola funde esos cuellos en agua libre '
        'sin atracción interna, mientras que secarlas por completo rompe los puentes. Dónde termina la analogía: los '
        'suelos de ladera combinan tamaños amplios de poro, películas de arcilla, filtración estratificada y raíces que '
        'las canicas uniformes no tienen.'
    ),
    'act2_plain_primer_es': (
        'Dos deslizadores actualizan en vivo la curva de franco limoso mientras la arena limpia queda como referencia '
        'fija. La Succión Mátrica en el Plano de Deslizamiento (de 0.0 a 120.0 kPa) fija la tensión capilar a 2.0 m de '
        'profundidad: si la arrastras hacia 0.0 kPa, la permeabilidad relativa sube de 0.1662 hacia 1.0000 mientras el '
        'esfuerzo de succión cae hacia 0.00 kPa y el Factor de Seguridad cruza por debajo de 1.0 cerca de 3.27 kPa. La '
        'Inclinación del Talud (de 20.0 a 45.0 grados) muestra pendientes menores a 28.0 grados estables aun saturadas.'
    ),
    'act2_intuition_es': (
        'En van Genuchten (1980) con m = 1 − 1/n (n > 1), S_e(ψ) = [1 + (α_vG ψ)^n]^(−m) desciende desde 1 en ψ = 0 hacia '
        '0 a alta succión. Multiplicar S_e por ψ da el esfuerzo de succión de Lu–Godt–Wu σ^s(ψ) = −S_e(ψ) ψ ≤ 0, por lo '
        'que el esfuerzo normal efectivo a profundidad z es σ\'_n = γ z cos²β − σ^s = γ z cos²β + S_e ψ. Diferenciar '
        '|σ^s(ψ)| marca una transición en n = 2: para 1 < n ≤ 2 (franco limoso, n = 1.60), d|σ^s|/dψ sigue positivo para '
        'todo ψ ≥ 0; para n > 2 (arena limpia, n = 2.68), cambia de signo tras ψ_peak = [α_vG (n − 2)^(1/n)]^(−1) = '
        '7.964 kPa.'
    ),
    'act2_deepening_es': (
        'Igualar la ponderación de Bishop a S_e en vez de 1.0 en franco limoso (α_vG = 0.02 kPa^−1, γ = 19.0 kN/m^3) y '
        'arena limpia (α_vG = 0.145 kPa^−1, γ = 18.0 kN/m^3) captura ambos límites no saturados. En saturación (ψ = 0), '
        'S_e = 1 y σ^s = 0 recuperan la ecuación de Terzaghi; bajo el nivel freático (ψ < 0, u_w > u_a), la presión '
        'positiva reduce σ\'_n = σ_n − u_w. En cambio, usar χ = 1.0 en arena seca a ψ = 40.0 kPa ignora que solo 5.2% del '
        'espacio poroso efectivo retiene agua (S_e = 0.052), convirtiendo un talud inestable de arena de 36° (FS = 0.936) '
        'en un FS = 2.320 engañoso. Nota además que dK_r/dψ → −∞ cuando ψ → 0+ si 1 < n < 2, lo que exige acotar el '
        'cálculo cerca de la saturación.'
    ),
    'act4_human_ai_es': (
        'Los deslizamientos superficiales bajo lluvias intensas dañan caminos de ladera, terraplenes y cuencas de '
        'montaña. Hacer auditables las ecuaciones de la zona vadosa —separando retención (S_e), ganancia de conductividad '
        '(K_r) y sujeción capilar (σ^s = −S_e ψ)— permite que ingenieros, hidrólogos y verificadores abiertos revisen '
        'cada supuesto línea por línea. Este folio expone una hipótesis explicativa acotada de Nivel T1–T2, no una '
        'herramienta de diseño.'
    ),
    'act4_deepening_es': (
        'Bajo esta hipótesis de Nivel T1–T2, las laderas superficiales con β > φ\' dependen de S_e ψ para sostener FS > 1.0 '
        'y pierden equilibrio al humedecerse antes de surgir presión positiva, mientras las arenas limpias (n > 2) también '
        'pierden succión al secarse. Este modelo 1D de succión estacionaria queda refutado donde la convergencia topográfica 3D, el '
        'flujo preferencial por macroporos, la histéresis de humedecimiento y secado, la exfiltración del lecho rocoso o '
        'la cohesión de las raíces gobiernen el momento del deslizamiento, y omite la infiltración transitoria de lluvia '
        'que trata Iverson (2000, DOI 10.1029/2000WR900090). El defecto inducido χ = 1.0 en Python rechaza ilusiones de estabilidad en arena seca.'
    ),
    'disc_body_es': (
        '¿Por qué fallan las laderas empinadas no saturadas antes de que el agua en los poros se vuelva positiva, mientras '
        'que las arenas limpias y secas pierden cohesión capilar? Vincular la retención de van Genuchten–Mualem (1976, '
        '1980) con el esfuerzo de succión de Lu, Godt & Wu (2010, DOI 10.1029/2009WR008646) separa el franco limoso '
        'monotónico (n = 1.60; FS cae de 1.557 en ψ = 24 kPa a 0.962 en ψ = 2 kPa) de la arena limpia (n = 2.68; '
        'FS = 0.936 en ψ = 40 kPa). Modelo explicativo, no de diseño.'
    ),
    'steps_es': [
        (
            'Etapa 1 (Retención de van Genuchten–Mualem, continuación de E.05): Sobre el nivel freático (ψ = u_a − u_w ≥ '
            '0 kPa), van Genuchten (1980, DOI 10.2136/sssaj1980.03615995004400050002x) fija S_e(ψ) = [1 + (α_vG ψ)^n]^(−m) '
            'con m = 1 − 1/n (n > 1), y Mualem (1976, DOI 10.1029/WR012i003p00513) da K_r(S_e) = S_e^(1/2) '
            '[1 − (1 − S_e^(1/m))^m]^2. En franco limoso (α_vG = 0.02 kPa^−1, n = 1.60, m = 0.375) a ψ = 24.0 kPa, '
            'S_e = 0.904 y K_r = 0.1662.'
        ),
        (
            'Etapa 2 (Esfuerzo de Succión σ^s de Lu–Godt–Wu y Exponente n): Lu, Godt & Wu (2010, DOI 10.1029/2009WR008646) '
            'escriben σ\' = (σ − u_a) − σ^s con σ^s(ψ) = −S_e(ψ) ψ ≤ 0 (compresión positiva). En franco limoso (1 < n ≤ 2), '
            '|σ^s| crece monotónicamente (−21.69 kPa en ψ = 24.0 kPa; −65.34 kPa en ψ = 120.0 kPa). En arena limpia '
            '(n = 2.68 > 2, α_vG = 0.145 kPa^−1), |σ^s| alcanza su pico en ψ_peak = 7.964 kPa (−4.52 kPa) y baja a '
            '−2.08 kPa en ψ = 40.0 kPa (referencia fija).'
        ),
        (
            'Etapa 3 (Colapso por Humedecimiento en Ladera Infinita No Saturada): Según Lu & Godt (2008, DOI '
            '10.1029/2008WR006976) con succión uniforme en z = 2.0 m, γ = 19.0 kN/m^3, c\' = 2.0 kPa y φ\' = 28.0°, una '
            'pendiente de franco limoso a β = 34.0° (> φ\') da FS = 1.557 en ψ = 24.0 kPa, cruza 1.0 cerca de ψ = 3.27 kPa, '
            'baja a FS = 0.962 en ψ = 2.0 kPa y llega a FS = 0.902 en ψ = 0 kPa (no apto para obras reales).'
        ),
        (
            'Etapa 4 (Hipótesis Abierta, Nivel T1–T2 y Refutación): Hipótesis (Nivel T1–T2): en laderas superficiales con '
            'β > φ\', la caída bajo FS = 1.0 sigue la pérdida de S_e ψ antes de u_w positiva, mientras que fijar χ = 1.0 '
            'en arena limpia seca (ψ = 40.0 kPa, γ = 18.0 kN/m^3, c\' = 0, φ\' = 32°, β = 36°) infla el FS de 0.936 a '
            '2.320. Queda refutada donde flujo 3D, macroporos, histéresis o '
            'raíces gobiernen la falla; además omite la infiltración transitoria de lluvia que trata Iverson (2000, DOI '
            '10.1029/2000WR900090).'
        ),
    ],
    'rules_es': [
        (
            'Explicación, no un método de diseño: ninguna de estas cifras del modelo de succión constante y gamma '
            'constante (deslizadores de franco limoso o referencia fija de arena limpia) puede usarse en una estructura o '
            'talud real.'
        ),
        (
            'Aplica el dominio físico psi = u_a - u_w >= 0 kPa, alpha_vg > 0 kPa^-1 y n > 1.0 (m = 1 - 1/n en (0, 1)) '
            'para la saturación efectiva de van Genuchten S_e(psi) = [1 + (alpha_vg * psi)^n]^(-m) y la conductividad '
            'relativa de Mualem K_r(S_e).'
        ),
        (
            'Calcula el esfuerzo de succión cerrado de Lu-Godt-Wu como sigma_s(psi) = -S_e(psi) * psi <= 0 (sigma_s = 0 '
            'en psi = 0), manteniendo chi = S_e en vez de extrapolar chi = 1.0 de Terzaghi al suelo no saturado.'
        ),
        (
            'Diferencia la retención monotónica de grano fino (1 < n <= 2, franco limoso) de la no monotónica de grano '
            'grueso (n > 2, arena limpia con pico en psi_peak = [alpha_vg * (n - 2)^(1/n)]^(-1)), e indica que filtración '
            '3D, histéresis y cohesión de raíces no se modelan.'
        ),
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Colapso por Humedecimiento mientras sigue No Saturada): Mantén la Inclinación β = 34.0° y '
            'arrastra la Succión Mátrica ψ de 24.0 kPa a 2.0 kPa. Observa cómo K_r sube de 0.1662 a 0.7308 mientras σ^s '
            'pasa de −21.69 kPa a −2.00 kPa y el FS cae de 1.557 a 0.962 (< 1.0) con agua aún en tensión.'
        ),
        (
            'Experimento 2 (Límite Saturado ψ = 0 kPa y Ángulo Drenado β ≤ 28°): Fija ψ = 0.0 kPa para revisar el límite '
            'saturado (S_e = 1.000, K_r = 1.0000, σ^s = 0.00 kPa, FS = 0.902 en β = 34°). Arrastra β bajo φ\' = 28.0° '
            'hasta 24.0° y comprueba FS = 1.336 (> 1.2) con succión cero.'
        ),
        (
            'Experimento 3 (Referencia Fija de Arena Limpia n > 2): Compara el franco limoso '
            'interactivo (n = 1.60) con la curva fija de arena limpia en la Lámina E.14-A (n = 2.68, pico |σ^s| = 4.52 kPa '
            'en ψ = 7.964 kPa y 2.08 kPa en ψ = 40.0 kPa).'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Meniscos Capilares entre Granos No Saturados',
        'analogy_sub': 'Los cuellos de agua atraen los granos mediante σ^s = −S_e ψ mientras los poros abiertos aún drenan aire',
        'force_a_title': 'Succión Mátrica (ψ = u_a − u_w)',
        'force_a_sub': 'El humedecimiento por lluvia reduce ψ hacia 0, elevando K_r hacia 1 y eliminando el anclaje capilar',
        'force_b_title': "Inclinación de la Pendiente (β vs. φ')",
        'force_b_sub': "Las pendientes más empinadas que φ' = 28° requieren c' y −σ^s tan φ' para mantener FS ≥ 1.0",
        'threshold_title': 'Equilibrio Límite de Pendiente Infinita',
        'threshold_pass': 'Modelo sobre el umbral: FS ≥ 1.0 bajo ψ uniforme constante (no apto para obras reales)',
        'threshold_fail': "Por debajo del equilibrio: FS < 1.0 antes de u_w positiva (β > φ' y ψ < 3.27 kPa a 34°)",
    },
    'sidenote_1_es': {
        'kicker': 'NOTA E.14-A · PICO DE SUCCIÓN EN FRANCO LIMOSO FINO (n ≤ 2) VS. ARENA LIMPIA (n > 2)',
        'body': (
            'Diferenciar |σ^s(ψ)| = ψ [1 + (α_vG ψ)^n]^(−(n−1)/n) muestra que d|σ^s|/dψ cambia de signo solo si n > 2. '
            'En franco limoso (n = 1.60 ≤ 2), las películas adsorbentes sostienen una succión tensil monotónica. En arena '
            'limpia (n = 2.68 > 2, α_vG = 0.145 kPa^−1), los puentes pendulares se rompen tras ψ_peak = 7.964 kPa '
            '(|σ^s| = 4.52 kPa), bajando a 2.08 kPa en ψ = 40.0 kPa (FS = 0.936 si β = 36° > φ\' = 32°).'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA E.14-B · ψ PRESCRITA CONSTANTE, γ CONSTANTE Y CONVENCIÓN DE UNIDADES DE α_vG',
        'body': (
            'Este modelo reducido de dos deslizadores omite la infiltración transitoria de Richards (Iverson 2000, DOI '
            '10.1029/2000WR900090) y el peso unitario variable γ(θ) (Lu & Godt 2008, DOI 10.1029/2008WR006976). Revisa '
            'las unidades: aquí α_vG usa kPa^−1 para coincidir con ψ en kPa, mientras que tablas en carga de agua usan '
            'cm^−1 (1 kPa ≈ 10.197 cm H2O).'
        ),
    },
}
