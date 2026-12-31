#!/usr/bin/env python3
"""Folio E.13 (ENGINEERING): Biot 3D Poroelasticity, Skempton Undrained Coupling & Mohr–Coulomb Fault Slip Margin in Geologic CO2 Storage."""
from __future__ import annotations

SLUG = 'e13'

PILLAR = 'engineering'

_SCITE = {
    'doi': '10.1063/1.1712886',
    'fetched_on': '2026-11-20',
    'citing_publications': 4896,
    'supporting': 29,
    'mentioning': 4865,
    'contrasting': 2,
    'retracted': False,
    'summary': (
        'Scite Smart Citation Index entry for Biot 1941, "General Theory of Three-Dimensional Consolidation" '
        '(Journal of Applied Physics, DOI 10.1063/1.1712886), fetched 2026-11-20: 4,896 citing records '
        '(29 supporting, 4,865 mentioning, 2 contrasting) and no retraction notice. '
        'These counts describe that foundational paper, not this folio.'
    ),
}

FOLIO = {
    'folio_id': 'E.13',
    'slug': 'e13',
    'pillar': 'engineering',
    'category_code': 'E',
    'parent_folios': ['E.01', 'E.05'],
    'lineage_mode': 'CONTINUATION · Continues E.01 Porous Continuum & E.05 Terzaghi Effective Stress',
    'title': 'Biot 3D Poroelasticity, Skempton Undrained Coupling & Mohr–Coulomb Fault Slip Margin in Geologic CO2 Storage',
    'subtitle': (
        "Continuing Folio E.01's porous percolation and E.05's 1D Terzaghi consolidation: an explanatory "
        "model coupling Biot's 3D effective-stress coefficient α = 1 − K_d/K_s, Rice–Cleary "
        "Skempton pore-pressure response B, and cohesionless Mohr–Coulomb fault slip tendency τ/σ'_n across "
        'sedimentary basins and critically stressed crystalline basement. An explanation, not a design method.'
    ),
    'date_published': '2026-11-20',
    'date_redated': '2026-12-31',
    'current_edition': 'REV 1.1',
    'status_badge': 'POROELASTIC GEOMECHANICS · REV 1.1',
    'primary_kernel': 'skills/engineering/e13/verify_e13_biot_poroelasticity.py',
    'governing_law': "α = 1 − K_d / K_s · Δp_u = +B Δσ_mean · |τ| / (σ_n − α_fault(p_0 + Δp_inj)) < μ_f",
    'governing_law_latex': r"\alpha = 1 - \frac{K_d}{K_s}, \quad \Delta p_u = +B\,\Delta\sigma_{\mathrm{mean}}, \\ \frac{|\tau|}{\sigma_n - \alpha_{\mathrm{fault}}(p_0 + \Delta p_{\mathrm{inj}})} < \mu_f",
    'colophon': {
        'identifier': 'E.13 · Biot Poroelasticity & Fault Slip Margin · REV 1.1',
        'kernels': 'Biot 3D Consolidation (1941) · Rice–Cleary Skempton B (1976) · Mohr–Coulomb Fault Slip Margin',
        'benchmarks': (
            'Model values (sedimentary k_0 = 0.72, Δp_inj = 4.5 MPa): α = 0.667 · B = 0.394 (brine) / 0.053 (CO2) · '
            "τ/σ'_n = 0.404 < 0.60 · Δp_crit = 9.40 MPa"
        ),
        'bridge': 'Continues E.01/E.05',
    },
    'sliders': [
        {
            'label': 'Injection Reservoir Overpressure (Δp_inj)',
            'min': 0.0,
            'max': 20.0,
            'step': 0.5,
            'value': 4.5,
            'unit': ' MPa',
        },
        {
            'label': 'Horizontal-to-Vertical Stress Ratio (k_0 = σ_h / σ_v)',
            'min': 0.56,
            'max': 1.20,
            'step': 0.02,
            'value': 0.72,
            'unit': 'k_0 = ',
        },
    ],
    'steps': [
        (
            "Stage 1 (Biot–Willis 3D Effective Stress, Continuing E.05): Whereas Terzaghi's 1D soil limit treats "
            'solid grains as incompressible (α → 1), stiff porous sandstone with drained bulk modulus K_d = 12.0 GPa '
            'and solid mineral grain modulus K_s = 36.0 GPa carries part of the hydrostatic stress in its grain skeleton, '
            'yielding α = 1 − K_d / K_s = 0.667 (Biot 1941, DOI 10.1063/1.1712886; Biot & Willis 1957, DOI 10.1115/1.4011606).'
        ),
        (
            'Stage 2 (Skempton Undrained Pore-Pressure Response B): Under compression-positive geomechanics '
            '(Δp_u = +B Δσ_mean), Skempton (1954, DOI 10.1680/geot.1954.4.4.143) and Rice & Cleary (1976, '
            'DOI 10.1029/RG014i002p00227) write B = (1/K_d − 1/K_s) / [1/K_d − 1/K_s + φ(1/K_f − 1/K_s)]. '
            'For φ = 0.20 and brine bulk modulus K_f = 2.2 GPa, B = 0.394; replacing brine with compressible '
            'supercritical CO2 (K_f = 0.20 GPa) lowers B to 0.053 in the folio model.'
        ),
        (
            'Stage 3 (Mohr–Coulomb Fault Slip Margin & Stress-Regime Contrast): On a cohesionless fault dipping 60° '
            '(fault-plane angle β = 30° from vertical σ_v, normal 30° from σ_h; σ_v = 50.0 MPa, hydrostatic p_0 = 20.0 MPa, '
            'μ_f = 0.60, α_fault = 1.0, and uncoupled total stress σ_h = k_0 σ_v), a sedimentary stress ratio k_0 = 0.72 gives σ_n = 39.50 MPa, '
            'τ = 6.062 MPa, and Δp_crit = 9.40 MPa; at Δp_inj = 4.5 MPa, slip tendency τ/σ\'_n = 0.404 stays below 0.60. '
            'In a critically stressed crystalline basement (k_0 = 0.60), Δp_crit drops to 0.57 MPa and Δp_inj = 4.5 MPa '
            'raises τ/σ\'_n to 0.825 (> 0.60).'
        ),
        (
            'Stage 4 (Open Hypothesis, Tier T1–T2, and Falsification Condition): Hypothesis (Tier T1–T2): in stiff '
            'porous sedimentary storage reservoirs where stress ratio k_0 keeps Δp_inj < Δp_crit and overpressure '
            'stays moderate, fault slip tendency remains below μ_f. Vilarrasa & Carrera (2015, '
            'DOI 10.1073/pnas.1413284112) argue that CO2 dissolution and brine flow across the caprock help reduce '
            'overpressure; the lower undrained B of supercritical CO2 is a result of this page\'s model, not of their '
            'abstract. This hypothesis is falsified in any '
            'site where pore pressure reaches critically stressed basement faults (Zoback & Gorelick 2012, '
            'DOI 10.1073/pnas.1202473109; Ellsworth 2013, DOI 10.1126/science.1225942), drives σ\'_n ≤ 0, or where '
            'coupled poroelastic stress transfer pushes |τ|/σ\'_n ≥ μ_f.'
        ),
    ],
    'readouts': [
        {'label': 'Biot α & Skempton B (Brine / CO2)', 'value': 'α = 0.667 · B = 0.394 / 0.053 (model)'},
        {'label': "Fault Slip Tendency (|τ| / σ'_n)", 'value': '0.404 < 0.60 (Δp_crit = 9.40 MPa, model)'},
        {'label': 'Shear & Hydraulic Margins', 'value': 'Slip +4.90 MPa · Tensile +11.50 MPa (model)'},
        {'label': 'Mohr–Coulomb Fault Status', 'value': 'BELOW SLIP THRESHOLD (model, uncoupled σ_h)'},
    ],
    'spec_plate': {
        'division': 'SUBSURFACE GEOMECHANICS / CSI 31 00 00 (FILING LABEL · NOT A DESIGN METHOD)',
        'title': 'Deep Saline Aquifer CO2 Storage Reservoir & Caprock Pressure-Management Envelope',
        'body': (
            'Explanation, not a design method or site permit; none of these numbers may be used on a real '
            'injection well or storage site. Tracks Biot matrix coupling (α = 0.667, passive lateral stress-path '
            'index η_poro = 0.444), cohesionless Mohr–Coulomb fault slip tendency (α_fault = 1.0, μ_f = 0.60, '
            'holding σ_h = k_0 σ_v uncoupled from Δp_inj), and minimum-principal-stress hydraulic fracture margin '
            '(min(σ_v, σ_h) − p_0 − Δp_inj = 11.50 MPa at defaults). Real injection sites require field '
            'characterization and coupled 3D multiphase flow-geomechanics modeling.'
        ),
        'meta': (
            'Primary anchors: Biot 1941 (DOI 10.1063/1.1712886) · Rice & Cleary 1976 (DOI 10.1029/RG014i002p00227) · '
            'Zoback & Gorelick 2012 (DOI 10.1073/pnas.1202473109) · Vilarrasa & Carrera 2015 (DOI 10.1073/pnas.1413284112) · '
            'Model values, not field measurements'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE E.13-A · OPEN SCIENTIFIC DEBATE · SEDIMENTARY RESERVOIRS VS. BASEMENT FAULTS',
        'body': (
            'Zoback & Gorelick (2012, DOI 10.1073/pnas.1202473109) warned that large-scale geologic carbon dioxide '
            'injection into brittle continental-interior rocks carries a substantial probability of triggering small-to-moderate '
            'earthquakes that could threaten caprock seal integrity. Vilarrasa & Carrera (2015, DOI 10.1073/pnas.1413284112; '
            'reply DOI 10.1073/pnas.1511302112) countered that sedimentary formations, softer than the '
            'crystalline basement, are rarely critically stressed, while CO2 dissolution and brine flow across the caprock reduce overpressure. Ellsworth (2013, '
            'DOI 10.1126/science.1225942) documented how deep wastewater injection near basement faults drove midcontinent '
            'seismicity, showing why basal fault proximity governs operational risk.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE E.13-B · MATRIX α, FAULT α_fault & UNCOUPLED TOTAL-STRESS CAVEAT',
        'body': (
            'Intact porous sandstone shares load across mineral grain contacts (α = 1 − K_d/K_s = 0.667), giving a lateral '
            'poroelastic stress-path index η_poro = α(1 − 2ν)/(1 − ν) = 0.444 at ν = 0.25. Along a damaged or open fault '
            'surface, this closed-form Mohr–Coulomb model uses α_fault = 1.0 consistently in both '
            "σ'_n = σ_n − α_fault(p_0 + Δp_inj) and Δp_crit. Here η_poro is reported passively while total horizontal "
            'stress stays uncoupled at σ_h = k_0 σ_v rather than adding η_poro Δp_inj.'
        ),
    },
    'skill': {
        'filename': 'biot-poroelasticity-fault-slip-SKILL.md',
        'name': 'biot-poroelasticity-fault-slip',
        'description': (
            'AI-agnostic civil geomechanics skill for Biot 3D poroelasticity (alpha = 1 - K_d/K_s), '
            'Rice-Cleary Skempton B coupling, and cohesionless Mohr-Coulomb fault slip margin under subsurface fluid '
            'injection. Explanation, not a design method; none of its numbers may be used on a real injection well or '
            'storage site.'
        ),
        'rules': [
            (
                'Compute intact-matrix Biot-Willis coefficient alpha = 1 - K_d / K_s (requiring 0 < K_d < K_s) and '
                'Skempton undrained coefficient B = (1/K_d - 1/K_s) / [1/K_d - 1/K_s + phi*(1/K_f - 1/K_s)] under '
                'compression-positive sign convention delta_p_u = +B * delta_sigma_mean.'
            ),
            (
                'Keep fault-plane Terzaghi effective stress alpha_fault = 1.0 distinct from matrix alpha, and apply '
                'alpha_fault consistently in both sigma_n_eff = sigma_n - alpha_fault*(p_0 + delta_p_inj) and '
                'critical_delta_p = (sigma_n - |tau|/mu_f)/alpha_fault - p_0; state explicitly when total stress sigma_h '
                'is held uncoupled from eta_poro * delta_p_inj.'
            ),
            (
                'Check both shear slip tendency |tau| / sigma_n_eff < mu_f and tensile hydraulic margin '
                'min(sigma_v, sigma_h) - (p_0 + delta_p_inj) > 0; treat sigma_n_eff <= 0 explicitly as tensile failure '
                'with undefined shear slip tendency.'
            ),
            (
                'Explanation, not a design method: frame injection stability as a site-dependent Tier T1-T2 hypothesis '
                'bounded by stress ratio k_0 and basement fault proximity; do not use any closed-form number from this '
                'skill to design, permit, or operate a real injection well or storage site.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.1',
            'date': '2026-12-31',
            'summary': (
                'REV 1.1 (Redated 2026-12-31): Grounded clarity revision. Added the explicit non-design '
                'safety boundary across Act I, the Spanish summary, the specification plate, and the skill '
                'rules. Shortened the plain-words bridge sentences, kept equations after Plate E.13-D, added '
                'where the analogy stops, removed overstating qualifiers, and shortened both languages.'
            ),
            'opus': (
                'Offline verifier (skills/engineering/e13/verify_e13_biot_poroelasticity.py), citation cache, '
                'voice, claim-strength, and grounding checks ran after edits.'
            ),
        },
        {
            'edition': 'REV 1.0',
            'date': '2026-11-20',
            'summary': (
                'REV 1.0 (Published 2026-11-20): Volume VII Civil & Geomechanical Engineering monograph continuing '
                'Folios E.01 & E.05 via Biot 3D poroelasticity (1941), Skempton & Rice–Cleary undrained pore-pressure '
                'coupling (1954, 1976), and Mohr–Coulomb fault slip stability across the Zoback–Gorelick (2012) vs. '
                'Vilarrasa–Carrera (2015) geologic CO2 storage debate.'
            ),
            'opus': (
                'Verification note: all eight DOIs in this folio were checked against Crossref and the Scite index on '
                '2026-11-20 with zero retraction notices; all numerical outputs are recomputed offline by '
                'skills/engineering/e13/verify_e13_biot_poroelasticity.py and represent illustrative closed-form model '
                'outputs under uncoupled total horizontal stress rather than field measurements.'
            ),
        }
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '14 MIN READ',
    'word_count': '3,500 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'why_it_matters': (
        'If injection pressure reaches a brittle fault that is already close to its breaking point, the fault can '
        'slip and produce an earthquake. Zoback and Gorelick argued that such earthquakes could breach the caprock '
        'seals above the stored carbon dioxide.'
    ),
    'reading_time': '14 MIN READ',
    'word_count': '3,500 WORDS',
    'parent_folios': ['E.01', 'E.05'],
    'lineage_mode': 'CONTINUATION · Continues E.01 Porous Continuum & E.05 Terzaghi Effective Stress',
    'scite': dict(_SCITE),
    'act1_title': 'Act I — What pumping fluid underground does to a fault',
    'act1_dropcap': (
        'In Oklahoma and other midcontinent basins, wastewater pumped deep underground raised the fluid pressure '
        'along faults in the crystalline basement, and regional earthquake rates shifted. William L. Ellsworth '
        'documented the pattern in 2013. The same question is now asked of plans to inject compressed carbon dioxide '
        'two kilometers underground for decades: how much extra pressure can deep rock take before a fault slips? In '
        '2012, Mark D. Zoback and Steven M. Gorelick argued that injecting large volumes into brittle continental '
        'interiors carries a high likelihood of triggering small-to-moderate earthquakes. In 2015, Víctor Vilarrasa '
        'and Jesús Carrera countered that sedimentary formations are softer than the crystalline basement and rarely '
        'critically stressed. Both sides rely on the same physics. Rock that far down is not a hollow tank. It '
        'is closer to a hard, wet sandstone sponge, and the load on it is shared between the grains and the fluid in '
        'the pores.'
    ),
    'act1_plain_bridge': (
        'In plain words, deep sandstone stores fluid in tiny pores under two kilometers of rock. Pumping carbon '
        'dioxide or wastewater into those pores raises the internal pressure. That added pressure pushes outward on '
        'nearby cracks and faults. Meanwhile, the weight of surrounding rock still clamps each fault shut through '
        'friction. When rock is soft and added pressure stays low, friction holds in this model. If the pressure '
        'reaches a nearby brittle fault that is already close to its breaking point, the drop in clamping force can '
        'let the fault slip and produce an earthquake. This page walks through rock stiffness, fluid '
        'compressibility, and fault friction in a closed-form model. It is an explanation, not a design method, and '
        'none of its numbers may be used on a real injection well or storage site.'
    ),
    'act1_body': (
        'The sponge picture has a history. In 1925, Karl Terzaghi explained how saturated clay settles by treating '
        'both the mineral grains and the pore water as rigid, so the water carries a sudden load before slowly '
        'draining away (the subject of Folio E.05).\n\nIn 1941, Maurice Anthony Biot asked what happens in three '
        'dimensions when the rock skeleton itself is stiff, as in deep sandstone, and both solid grains and pore '
        'fluid compress under load (Journal of Applied Physics, DOI 10.1063/1.1712886). In 1954, Alec Skempton '
        'measured how sharply pore pressure jumps when an undrained soil or rock is squeezed (Géotechnique, DOI '
        '10.1680/geot.1954.4.4.143). Three years later, Biot and Willis linked the drained rock stiffness and solid '
        'grain stiffness directly to measurable laboratory constants (Journal of Applied Mechanics, 1957, DOI '
        '10.1115/1.4011606).\n\nIn 1976, James R. Rice and Michael P. Cleary recast linear poroelasticity in terms '
        'of bulk moduli and fluid compressibility (Reviews of Geophysics, DOI 10.1029/RG014i002p00227). In this '
        'page\'s model, salty brine resists compression far more than supercritical carbon dioxide, so squeezing '
        'brine-filled rock drives a much larger undrained pressure jump. Along an open or damaged fault, however, '
        'the closed-form stability check below treats the full pore pressure as acting directly against fault '
        'clamping rather than sharing it with intact rock grains.'
    ),
    'act1_stakes': (
        'Both industrial carbon storage and seismic hazard hinge on that balance. Zoback and Gorelick (2012, DOI '
        '10.1073/pnas.1202473109) warned that large-volume injection into brittle continental interiors could trigger '
        'small-to-moderate earthquakes and threaten caprock seals. Ellsworth (2013, DOI 10.1126/science.1225942) '
        'showed how wastewater disposal near crystalline basement faults shifted midcontinent earthquake rates. '
        'Vilarrasa and Carrera (2015, DOI 10.1073/pnas.1413284112; reply DOI 10.1073/pnas.1511302112) countered that '
        'softer sedimentary formations are rarely critically stressed, while dissolution and brine flow ease '
        'overpressure. Mapping where those two regimes separate in an illustrative, falsifiable model is this folio\'s focus.'
    ),
    'pullquote': (
        "In this page's model, the sedimentary-basin fault holds up to 9.40 MPa of added pressure; the critically "
        'stressed basement fault slips at 0.57 MPa.'
    ),
    'chronology': [
        (
            '1941',
            'Maurice A. Biot publishes the general three-dimensional theory of consolidation coupling elastic skeleton '
            'deformation and pore-fluid diffusion (Journal of Applied Physics, DOI 10.1063/1.1712886).'
        ),
        (
            '1954',
            'Alec W. Skempton introduces the pore-pressure coefficients A and B relating undrained pore-pressure '
            'increments to total stress changes (Géotechnique, DOI 10.1680/geot.1954.4.4.143).'
        ),
        (
            '1957',
            'Biot and D. G. Willis map the theoretical consolidation moduli onto measurable drained, unjacketed, and '
            'fluid compressibility constants, defining the Biot–Willis effective-stress coefficient (Journal of Applied Mechanics, DOI 10.1115/1.4011606).'
        ),
        (
            '1976',
            'James R. Rice and Michael P. Cleary publish analytical stress-diffusion solutions and express Skempton pore-pressure coupling in terms of rock, grain, and fluid bulk moduli (Reviews of Geophysics, DOI 10.1029/RG014i002p00227).'
        ),
        (
            '2012–2013',
            'Zoback & Gorelick (DOI 10.1073/pnas.1202473109) warn of injection-triggered fault slip in CO2 storage, '
            'while Ellsworth (DOI 10.1126/science.1225942) reviews wastewater-injection seismicity on basement faults.'
        ),
        (
            '2015',
            'Vilarrasa & Carrera (DOI 10.1073/pnas.1413284112; reply DOI 10.1073/pnas.1511302112) argue that sedimentary '
            'formations, softer than the crystalline basement, are rarely critically stressed, that the least stable moment comes at '
            'the start of injection, and that CO2 dissolution and brine flow through the caprock reduce overpressure.'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: Sandstone Sponges, Fluid Cushions & Fault Clamping',
    'act2_analogy': (
        'Press down on two sponges locked inside a vise—one stiff ceramic-foam block filled with water and one '
        'filled with carbonated soda gas—while a slanted wooden joint inside the block is held shut only by friction. '
        'Pumping extra pressure into the pores pushes outward on that joint. When the side vise squeezes tightly '
        '(a high horizontal stress ratio), the joint resists sliding even under several megapascals of pressure; '
        'when the side vise is slack (a low horizontal stress ratio in critically stressed basement), a small pressure '
        'rise lets it slip. Where the picture stops: a real reservoir involves three-dimensional rock deformation, '
        'multiphase fluid flow, and pressure diffusing outward over years, not a single rigid block under one clamp.'
    ),
    'act2_plain_primer': (
        'This model exposes two controls. Injection Reservoir Overpressure (0.0 to 20.0 MPa) adds fluid pressure '
        'above a 20.0 MPa hydrostatic baseline near 2 km depth, lowering the effective normal clamping stress on a '
        '60°-dipping cohesionless fault and shrinking the hydraulic fracture margin against the minimum principal '
        'stress. Horizontal-to-Vertical Stress Ratio (0.56 to 1.20) sets lateral clamping relative to the 50.0 MPa '
        'vertical overburden. Lowering that ratio to 0.60 models a critically stressed basement fault where critical '
        'overpressure drops from 9.40 MPa to 0.57 MPa; raising it above 1.0 enters a reverse-faulting regime where '
        'vertical overburden becomes the minimum principal stress.'
    ),
    'distill_diagram': {
        'analogy_title': 'Saturated Sandstone Sponge & Clamped Fault',
        'analogy_sub': 'Grain-skeleton stiffness shares total load while pore pressure reduces fault clamping',
        'force_a_title': 'Injection Overpressure (Δp_inj)',
        'force_a_sub': 'Raises pore pressure p = p_0 + Δp_inj, lowering effective normal stress σ\'_n on faults',
        'force_b_title': 'Horizontal Stress Ratio (k_0)',
        'force_b_sub': 'Sets lateral clamping σ_h = k_0 σ_v and ambient shear demand τ on dipping faults',
        'threshold_title': 'Mohr–Coulomb Slip & Tensile Boundaries',
        'threshold_pass': 'Model below slip: |τ|/σ\'_n < 0.60 and min(σ_v, σ_h) > p_0 + Δp_inj',
        'threshold_fail': 'Slip or tensile breach: |τ|/σ\'_n ≥ 0.60 or σ\'_n ≤ 0 (hydraulic opening)',
    },
    'act2_intuition': (
        'In Biot\'s isotropic 3D poroelasticity, the intact sandstone matrix shares hydrostatic stress between mineral '
        'grains and pore fluid via α = 1 − K_d / K_s = 1 − 12/36 = 0.667. Under undrained loading (Δp_u = +B Δσ_mean, '
        'compression-positive), Rice & Cleary (1976) express Skempton\'s coefficient as B = (1/K_d − 1/K_s) / '
        '[1/K_d − 1/K_s + φ(1/K_f − 1/K_s)], giving B = 0.394 for brine (K_f = 2.2 GPa) and B = 0.053 for supercritical '
        'CO2 (K_f = 0.20 GPa) at φ = 0.20. On a cohesionless fault dipping 60° (fault-plane angle β = 30° from vertical '
        'σ_v = 50.0 MPa, p_0 = 20.0 MPa, friction μ_f = 0.60), resolving the 2D stress tensor with uncoupled total '
        'horizontal stress σ_h = k_0 σ_v gives σ_n = ½(σ_v + σ_h) − ½(σ_v − σ_h)cos(2β) and |τ| = |½(σ_v − σ_h)sin(2β)|. '
        'Applying Terzaghi\'s open-fault effective stress (α_fault = 1.0) yields σ\'_n = σ_n − α_fault(p_0 + Δp_inj) '
        'and critical overpressure Δp_crit = (σ_n − |τ|/μ_f)/α_fault − p_0. Notice the modeling boundary: the lateral '
        'poroelastic stress-path index η_poro = α(1 − 2ν)/(1 − ν) = 0.444 is reported passively, while σ_h = k_0 σ_v '
        'is held uncoupled from Δp_inj.'
    ),
    'act2_deepening': (
        'Keeping intact-matrix Biot coupling α separate from fault-plane Terzaghi effective stress α_fault = 1.0 '
        "avoids a major error. Substituting matrix α = 0.667 into σ'_n = σ_n − α(p_0 + Δp_inj) cushions the fault by "
        '33% of pore pressure, inflating Δp_crit at k_0 = 0.72 from 9.40 MPa to 24.09 MPa and masking slip risk in '
        'critically stressed basement (where k_0 = 0.60 actually slips at Δp_crit = 0.57 MPa, not 10.85 MPa). '
        'Omitting poroelastic stress buildup η_poro Δp_inj in σ_h keeps this closed-form model conservative on '
        'normal-faulting clamping; real reservoir design requires coupled 3D multiphase flow and geomechanics '
        'simulation. In reverse-faulting regimes (k_0 > 1.0), horizontal stress exceeds overburden, so min(σ_v, σ_h) '
        'switches to σ_v = 50.0 MPa for hydraulic fracture checks and |τ| stays non-negative as |½(σ_v − σ_h)sin(2β)|.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Sedimentary Storage Margin vs. Overpressure Δp_inj): Keep k_0 = 0.72 and sweep Δp_inj from '
            '4.5 MPa upward past 9.40 MPa. Watch fault slip tendency |τ|/σ\'_n climb from 0.404 past the μ_f = 0.60 '
            'threshold at Δp_crit = 9.40 MPa, then cross into hydraulic tensile opening (σ\'_n ≤ 0) above 19.50 MPa '
            'or σ_h − p = 0 at Δp_inj = 16.0 MPa.'
        ),
        (
            'Experiment 2 (Critically Stressed Basement k_0 = 0.60): Return Δp_inj to 4.5 MPa and drag k_0 down from '
            '0.72 to 0.60. Observe how Δp_crit collapses from 9.40 MPa to 0.57 MPa and slip tendency jumps to 0.825 '
            '(above 0.60), reproducing the Zoback & Gorelick / Ellsworth sensitivity to critically stressed basement faults.'
        ),
        (
            'Experiment 3 (Reverse-Faulting Regime k_0 > 1.0): Drag k_0 above 1.00 toward 1.20 to inspect '
            'the thrust-faulting regime where σ_3 = min(σ_v, σ_h) switches to σ_v = 50.0 MPa.'
        ),
    ],
    'act4_title': 'Act IV — Falsifiable Subsurface Models & Open Geomechanics',
    'act4_human_ai': (
        'Carbon storage and geothermal reservoirs sit beneath cities and aquifers. Separating intact rock grain '
        'support (α = 0.667), pore-fluid undrained response (B = 0.394 for brine vs. 0.053 for supercritical CO2), '
        'and fault friction μ_f lets engineers, regulators, and verification scripts inspect each assumption line by '
        'line. This folio states an open, site-dependent Tier T1–T2 hypothesis, not a blanket safety claim.'
    ),
    'act4_deepening': (
        'Zoback & Gorelick (2012) and Vilarrasa & Carrera (2015) rely on the same Biot and Mohr–Coulomb physics; '
        'they disagree on which geological parameters dominate at continental scale. Under this Tier T1–T2 '
        'hypothesis, stiff sedimentary reservoirs with moderate stress ratio (k_0 = 0.72) and modest overpressure '
        '(Δp_inj < Δp_crit = 9.40 MPa) stay below Mohr–Coulomb slip, with low Skempton coupling for supercritical '
        'CO2 (B = 0.053). The hypothesis is falsified wherever pressure plumes reach critically stressed basement '
        'faults (k_0 ≤ 0.60, Δp_crit ≤ 0.57 MPa or negative pre-injection), total pressure exceeds min(σ_v, σ_h) in '
        "tensile fracture, or coupled poroelastic stress transfer drives |τ|/σ'_n ≥ μ_f. Open Python verifiers with "
        'explicit negative controls help expose these failure boundaries in closed-form models.'
    ),
    'cf_bridge': 'Continues E.01/E.05',
    'sources': [
        (
            'Biot, M. A. (1941). General Theory of Three-Dimensional Consolidation. Journal of Applied Physics, 12(2), '
            '155–164. DOI: 10.1063/1.1712886.'
        ),
        (
            'Skempton, A. W. (1954). The Pore-Pressure Coefficients A and B. Géotechnique, 4(4), 143–147. '
            'DOI: 10.1680/geot.1954.4.4.143.'
        ),
        (
            'Biot, M. A., & Willis, D. G. (1957). The Elastic Coefficients of the Theory of Consolidation. Journal of '
            'Applied Mechanics, 24(4), 594–601. DOI: 10.1115/1.4011606.'
        ),
        (
            'Rice, J. R., & Cleary, M. P. (1976). Some basic stress diffusion solutions for fluid-saturated elastic '
            'porous media with compressible constituents. Reviews of Geophysics, 14(2), 227–241. '
            'DOI: 10.1029/RG014i002p00227.'
        ),
        (
            'Zoback, M. D., & Gorelick, S. M. (2012). Earthquake triggering and large-scale geologic storage of carbon '
            'dioxide. Proceedings of the National Academy of Sciences, 109(26), 10164–10168. '
            'DOI: 10.1073/pnas.1202473109.'
        ),
        (
            'Ellsworth, W. L. (2013). Injection-Induced Earthquakes. Science, 341(6142), 1225942. '
            'DOI: 10.1126/science.1225942.'
        ),
        (
            'Vilarrasa, V., & Carrera, J. (2015). Geologic carbon storage is unlikely to trigger large earthquakes and '
            'reactivate faults through which CO2 could leak. Proceedings of the National Academy of Sciences, 112(19), '
            '5938–5943. DOI: 10.1073/pnas.1413284112.'
        ),
        (
            'Vilarrasa, V., & Carrera, J. (2015). Reply to Zoback and Gorelick: Geologic carbon storage remains a safe '
            'strategy to significantly reduce CO2 emissions. Proceedings of the National Academy of Sciences, 112(30), '
            'E3980. DOI: 10.1073/pnas.1511302112.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and '
            'classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), '
            '882–898. DOI: 10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Mohr-Coulomb fault slip envelope, '
        'Biot matrix coupling alpha = 0.667 vs fault alpha_fault = 1.0, and sedimentary vs crystalline basement critical overpressure">\n'
        '            <line x1="40" y1="184" x2="340" y2="184" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <line x1="40" y1="30" x2="40" y2="184" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <text x="46" y="22" font-size="10.5" font-weight="600" fill="currentColor">Mohr–Coulomb Failure Envelope (μ_f = 0.60)</text>\n'
        '            <line x1="40" y1="184" x2="213" y2="30" stroke="var(--tp-minium)" stroke-width="2" stroke-dasharray="5,3"/>\n'
        '            <path d="M 114 184 A 45 67 0 0 1 204 184" fill="var(--tp-verdigris)" fill-opacity="0.14" stroke="var(--tp-prussian)" stroke-width="2.4"/>\n'
        '            <circle id="tp-svg-eng-point" cx="136" cy="126" r="6" fill="var(--tp-verdigris)"/>\n'
        '            <text x="155" y="48" font-size="9" fill="var(--tp-minium)">|τ| = μ_f σ\'_n</text>\n'
        '            <text x="108" y="172" font-size="9" fill="var(--tp-prussian)">Sedimentary k_0 = 0.72 (Δp_crit = 9.40 MPa)</text>\n'
        '            <line x1="365" y1="24" x2="365" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="382" y="22" font-size="10.5" font-weight="600" fill="currentColor">Skempton B &amp; Regime Contrast</text>\n'
        '            <rect x="384" y="42" width="256" height="58" rx="6" fill="var(--tp-stone)" fill-opacity="0.28" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <text x="398" y="64" font-size="9.5" font-weight="600" fill="var(--tp-prussian)">Matrix α = 0.667 · Fault α_fault = 1.0</text>\n'
        '            <text x="398" y="84" font-size="9" fill="var(--tp-verdigris)">Skempton B: 0.394 (Brine) vs 0.053 (CO2)</text>\n'
        '            <rect x="384" y="114" width="256" height="56" rx="6" fill="var(--tp-verdigris)" fill-opacity="0.12" stroke="var(--tp-verdigris)" stroke-width="1.4"/>\n'
        '            <text x="398" y="136" font-size="9.5" font-weight="600" fill="var(--tp-prussian)">Basement k_0 = 0.60 → Δp_crit = 0.57 MPa</text>\n'
        '            <text x="398" y="156" font-size="9" fill="var(--tp-minium)">At Δp_inj = 4.5 MPa: τ/σ\'_n = 0.825 &gt; 0.60</text>\n'
        '            <text x="40" y="206" font-size="10" fill="var(--tp-verdigris)">Closed-form model (uncoupled σ_h = k_0 σ_v) · Recomputed by verify_e13_biot_poroelasticity.py</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Conceptual visualization imagining what a deep geological CO2 storage cross-section with stratified limestone '
        'overburden, an arching low-permeability caprock seal, a porous sandstone reservoir with diffusing fluid plume '
        'around a vertical wellbore, and a 60-degree dipping basement fault would look like (artistic impression, not '
        'a measured structure or specification)'
    ),
    'caption': (
        'Conceptual Vision Plate E.13-V (Imagining What It Would Look Like) · Artistic geological cutaway imagining '
        'an intact arching caprock over a porous sandstone storage reservoir and a dipping crystalline basement fault. '
        'Deterministic geometry, specifications, and governing equations are kept strictly intact in Plate E.13-A '
        'and Plate E.13-B below.'
    ),
}

DISPATCH = {
    'kicker': 'FRONTIER GEOMECHANICS DISPATCH · POROELASTICITY & INDUCED SEISMICITY',
    'headline': 'Biot 3D Poroelasticity, Skempton Fluid Contrast & the Sedimentary-vs-Basement Fault Debate',
    'body': (
        'Whether large-scale CO2 storage reactivates faults hinges on stress regime and fluid compressibility: '
        'Zoback & Gorelick (2012, DOI 10.1073/pnas.1202473109) and Ellsworth (2013, DOI 10.1126/science.1225942) '
        'highlight critically stressed basement faults (Δp_crit = 0.57 MPa at k_0 = 0.60 in this model), whereas '
        'Vilarrasa & Carrera (2015, DOI 10.1073/pnas.1413284112) argue that softer sedimentary formations are rarely '
        'critically stressed (Δp_crit = 9.40 MPa at k_0 = 0.72 in this model). The contrast between B = 0.053 for '
        'compressible CO2 and B = 0.394 for brine is this page\'s own calculation, not theirs.'
    ),
}

META_3D = (
    'Biot 3D Poroelasticity & Mohr–Coulomb Fault Slip Surface',
    'X: Overpressure Δp_inj (MPa) · Z: Stress Ratio k_0 · Y: Slip Margin Δp_crit − Δp_inj',
)

ES_TRANSLATION = {
    'act1_title_es': 'Acto I — Lo que le hace a una falla inyectar fluido bajo tierra',
    'title_es': 'Poroelasticidad 3D de Biot, Acoplamiento de Skempton y Margen de Deslizamiento de Fallas en Almacenamiento de CO2',
    'subtitle_es': (
        'Continuación de los Folios E.01 y E.05: modelo explicativo que acopla el coeficiente de Biot '
        'α = 1 − K_d/K_s, la respuesta no drenada de Skempton B de Rice–Cleary y la tendencia de deslizamiento de Mohr–Coulomb '
        'entre cuencas sedimentarias y basamento cristalino. Explicación, no método de diseño.'
    ),
    'why_es': (
        'Si la presión de inyección alcanza una falla frágil que ya está cerca de su límite, la falla puede '
        'deslizarse y producir un sismo. Zoback y Gorelick argumentaron que esos sismos podrían romper los sellos de '
        'roca que cubren el dióxido de carbono almacenado.'
    ),
    'plain_es': (
        'En palabras sencillas, la arenisca profunda guarda fluido en poros diminutos bajo dos kilómetros de roca. '
        'Inyectar dióxido de carbono o agua residual en esos poros eleva la presión interna. Esa presión añadida '
        'empuja hacia afuera cualquier grieta o falla cercana. Mientras tanto, el peso de la roca circundante sigue '
        'apretando la falla mediante fricción. Cuando la roca es blanda y la presión añadida es baja, la fricción '
        'sostiene la falla en este modelo. En cambio, si la presión alcanza una falla frágil ya cercana a su límite, '
        'la fricción puede ceder y disparar microsismos. Esta página recorre la rigidez de la roca, la '
        'compresibilidad del fluido y la fricción en un modelo cerrado. Es una explicación, no un método de diseño, y '
        'ninguno de sus números puede usarse en un pozo o sitio de inyección real.'
    ),
    'deep_es': (
        'En la poroelasticidad isotrópica de Biot (1941, DOI 10.1063/1.1712886; Biot y Willis 1957, DOI 10.1115/1.4011606), '
        'una arenisca porosa con módulo drenado K_d = 12.0 GPa y módulo mineral K_s = 36.0 GPa tiene coeficiente α = 0.667. '
        'Bajo la formulación de Rice y Cleary (1976, DOI 10.1029/RG014i002p00227) y Skempton (1954, DOI 10.1680/geot.1954.4.4.143) '
        'con convención positiva en compresión (Δp_u = +B Δσ_mean), la porosidad φ = 0.20 y salmuera (K_f = 2.2 GPa) '
        'dan B = 0.394, mientras que CO2 supercrítico (K_f = 0.20 GPa) reduce B a 0.053. En una falla sin cohesión con '
        'α_fault = 1.0 y fricción μ_f = 0.60, una cuenca sedimentaria (k_0 = 0.72) soporta Δp_crit = 9.40 MPa (τ/σ\'_n = 0.404 '
        'a Δp_inj = 4.5 MPa), en tanto que un basamento críticamente esforzado (k_0 = 0.60) cae a Δp_crit = 0.57 MPa '
        '(τ/σ\'_n = 0.825). El modelo reporta η_poro = 0.444 de forma pasiva y mantiene σ_h = k_0 σ_v desacoplado de Δp_inj. '
        'La hipótesis de nivel T1–T2 de estabilidad sedimentaria queda falsada si la sobrepresión alcanza fallas de basamento '
        '(Zoback y Gorelick 2012, DOI 10.1073/pnas.1202473109; Ellsworth 2013, DOI 10.1126/science.1225942), si σ\'_n ≤ 0 '
        'o si el acoplamiento poroelástico completo eleva |τ|/σ\'_n ≥ μ_f.'
    ),
    'bridge_es': (
        'El contraste entre el coeficiente de matriz intacta α = 0.667 y el límite de Terzaghi en falla abierta α_fault = 1.0 '
        'separa los márgenes de almacenamiento sedimentario del deslizamiento en basamento críticamente esforzado (modelo ilustrativo).'
    ),
 'act1_dropcap_es': (
     'En Oklahoma y otras cuencas del centro del continente, las aguas residuales inyectadas a gran profundidad '
     'elevaron la presión del fluido a lo largo de fallas del basamento cristalino, y las tasas regionales de '
     'sismos cambiaron. William L. Ellsworth documentó el patrón en 2013. Hoy se hace la misma pregunta a los '
     'planes de inyectar dióxido de carbono comprimido a dos kilómetros bajo tierra durante décadas: ¿cuánta '
     'presión de más aguanta la roca profunda antes de que una falla se deslice? En 2012, Mark D. Zoback y Steven '
     'M. Gorelick argumentaron que inyectar grandes volúmenes en interiores continentales frágiles conlleva una '
     'alta probabilidad de provocar sismos de pequeños a moderados. En 2015, Víctor Vilarrasa y Jesús Carrera '
     'respondieron que las formaciones sedimentarias son más blandas que el basamento cristalino y rara vez están '
     'en estado crítico de esfuerzos. Las dos partes se apoyan en la misma física. La roca a esa profundidad no es un tanque hueco. Se parece más a una esponja dura y mojada de arenisca, y la carga que soporta se '
     'reparte entre los granos y el fluido de los poros.'
 ),
 'act1_body_es': (
     'La imagen de la esponja tiene historia. En 1925, Karl Terzaghi explicó cómo se asienta una arcilla saturada '
     'al tratar tanto los granos minerales como el agua de poro como rígidos, de modo que el agua carga el peso '
     'repentino antes de drenar poco a poco (tema del Folio E.05).\n\nEn 1941, Maurice Anthony Biot se preguntó qué '
     'ocurre en tres dimensiones cuando el esqueleto de la roca es rígido, como en la arenisca profunda, y tanto los '
     'granos sólidos como el fluido de los poros se comprimen bajo carga (Journal of Applied Physics, DOI '
     '10.1063/1.1712886). En 1954, Alec Skempton midió cuánto sube la presión de poro al comprimir un suelo o una '
     'roca sin drenaje (Géotechnique, DOI 10.1680/geot.1954.4.4.143). Tres años después, Biot y Willis vincularon la '
     'rigidez de la roca drenada y la del grano sólido con constantes medibles en laboratorio (Journal of Applied '
     'Mechanics, 1957, DOI 10.1115/1.4011606).\n\nEn 1976, James R. Rice y Michael P. Cleary replantearon la '
     'poroelasticidad lineal en términos de módulos volumétricos y compresibilidad del fluido (Reviews of Geophysics, '
     'DOI 10.1029/RG014i002p00227). En el modelo de esta página, la salmuera resiste la compresión mucho más que el '
     'dióxido de carbono supercrítico, así que apretar roca llena de salmuera produce un salto de presión no drenado '
     'mucho mayor. En una falla abierta o dañada, sin embargo, el cálculo cerrado de estabilidad que sigue aplica '
     'toda la presión de poro contra el cierre de la falla en lugar de repartirla con los granos intactos.'
 ),
 'act1_stakes_es': 'Tanto el almacenamiento de carbono como el peligro sísmico dependen de ese equilibrio. Zoback y Gorelick (2012, DOI 10.1073/pnas.1202473109) advirtieron que inyectar grandes volúmenes en interiores continentales frágiles podría provocar sismos de pequeños a moderados y dañar los sellos de roca. Ellsworth (2013, DOI 10.1126/science.1225942) mostró cómo la inyección de aguas residuales cerca de fallas del basamento cristalino alteró las tasas de sismicidad en el centro del continente. Vilarrasa y Carrera (2015, DOI 10.1073/pnas.1413284112; respuesta DOI 10.1073/pnas.1511302112) respondieron que las formaciones sedimentarias, más blandas, rara vez están en estado crítico de esfuerzos, y que la disolución y el paso de salmuera reducen la sobrepresión. Trazar dónde se separan ambos regímenes en un modelo ilustrativo y falsable es el foco de este folio.',
 'pullquote_es': (
     'En el modelo de esta página, la falla de la cuenca sedimentaria aguanta hasta 9.40 MPa de presión añadida; '
     'la falla del basamento en estado crítico se desliza con 0.57 MPa.'
 ),
 'act2_analogy_es': 'Aprieta dos esponjas sujetas en una prensa: un bloque de espuma cerámica rígida lleno de agua y otro lleno de gas de refresco, mientras una unión inclinada de madera dentro del bloque se sostiene solo por fricción. Bombear presión extra en los poros empuja esa unión hacia afuera. Cuando la prensa aprieta fuerte por los lados (una razón de esfuerzo horizontal alta), la unión resiste varios megapascales; cuando está floja (una razón de esfuerzo horizontal baja en basamento en estado crítico de esfuerzos), un pequeño aumento de presión deja que se deslice. Dónde termina la analogía: un yacimiento real involucra deformación tridimensional de la roca, flujo multifásico y difusión de presión durante años, no un bloque rígido bajo una sola prensa.',
 'act2_plain_primer_es': 'Este modelo expone dos controles. La Sobrepresión del Reservorio de Inyección (0.0 a 20.0 MPa) suma presión de fluido sobre una base hidrostática de 20.0 MPa cerca de 2 km de profundidad, reduce el esfuerzo normal efectivo en una falla sin cohesión de 60° y acorta el margen de fractura hidráulica frente al esfuerzo principal mínimo. La Razón de Esfuerzo Horizontal a Vertical (0.56 a 1.20) fija el cierre lateral frente a los 50.0 MPa de sobrecarga vertical. Bajar esa razón a 0.60 modela una falla del basamento en estado crítico donde la sobrepresión crítica cae de 9.40 MPa a 0.57 MPa; subirla arriba de 1.0 entra en un régimen de falla inversa donde la sobrecarga vertical pasa a ser el esfuerzo principal mínimo.',
 'act2_intuition_es': "En la poroelasticidad 3D isotrópica de Biot, la matriz de arenisca intacta comparte el esfuerzo hidrostático entre los granos minerales y el fluido de poro mediante α = 1 − K_d / K_s = 1 − 12/36 = 0.667. Bajo una carga no drenada (Δp_u = +B Δσ_mean, con compresión positiva), Rice & Cleary (1976) expresan el coeficiente de Skempton como B = (1/K_d − 1/K_s) / [1/K_d − 1/K_s + φ(1/K_f − 1/K_s)], lo que resulta en B = 0.394 para salmuera (K_f = 2.2 GPa) y B = 0.053 para CO2 supercrítico (K_f = 0.20 GPa) con φ = 0.20. En una falla sin cohesión con un buzamiento de 60° (ángulo del plano de falla β = 30° respecto a la vertical σ_v = 50.0 MPa, p_0 = 20.0 MPa, fricción μ_f = 0.60), al resolver el tensor de esfuerzos 2D con un esfuerzo horizontal total desacoplado σ_h = k_0 σ_v, se obtiene σ_n = ½(σ_v + σ_h) − ½(σ_v − σ_h)cos(2β) y |τ| = |½(σ_v − σ_h)sin(2β)|. Al aplicar el esfuerzo efectivo de falla abierta de Terzaghi (α_fault = 1.0), se obtiene σ'_n = σ_n − α_fault(p_0 + Δp_inj) y la sobrepresión crítica Δp_crit = (σ_n − |τ|/μ_f)/α_fault − p_0. Fíjate en el límite del modelo: el índice de trayectoria de esfuerzo poroelástico lateral η_poro = α(1 − 2ν)/(1 − ν) = 0.444 se reporta de forma pasiva, mientras que σ_h = k_0 σ_v se mantiene desacoplado de Δp_inj.",
 'act2_deepening_es': "Mantener separado el acoplamiento de Biot de la matriz intacta α del esfuerzo efectivo de Terzaghi en el plano de la falla α_fault = 1.0 evita un error importante. Sustituir α = 0.667 en σ'_n = σ_n − α(p_0 + Δp_inj) amortigua la falla en 33% de la presión de poro, infla Δp_crit para k_0 = 0.72 de 9.40 MPa a 24.09 MPa y oculta el riesgo de deslizamiento en un basamento en estado crítico de esfuerzos (donde k_0 = 0.60 desliza en Δp_crit = 0.57 MPa, no en 10.85 MPa). Omitir la acumulación poroelástica η_poro Δp_inj en σ_h mantiene este modelo cerrado conservador sobre el cierre de fallas normales; el diseño real de yacimientos exige simulación 3D acoplada de flujo multifásico y geomecánica. En regímenes de falla inversa (k_0 > 1.0), el esfuerzo horizontal supera la sobrecarga vertical, así que min(σ_v, σ_h) cambia a σ_v = 50.0 MPa para el cálculo de fractura hidráulica y |τ| queda no negativo como |½(σ_v − σ_h)sin(2β)|.",
 'act4_human_ai_es': 'El almacenamiento de carbono y los yacimientos geotérmicos están bajo ciudades y acuíferos. Separar el soporte de los granos intactos (α = 0.667), la respuesta no drenada del fluido (B = 0.394 para salmuera frente a 0.053 para CO2 supercrítico) y la fricción de la falla μ_f permite a ingenieros, reguladores y scripts de verificación revisar cada supuesto línea por línea. Este folio plantea una hipótesis de Nivel T1–T2 abierta y dependiente del sitio, no una promesa general de seguridad.',
 'act4_deepening_es': "Zoback y Gorelick (2012) y Vilarrasa y Carrera (2015) parten de la misma física de Biot y Mohr–Coulomb; discrepan sobre qué parámetros geológicos dominan a escala continental. Bajo esta hipótesis de Nivel T1–T2, los yacimientos sedimentarios rígidos con relación de esfuerzo moderada (k_0 = 0.72) y sobrepresión baja (Δp_inj < Δp_crit = 9.40 MPa) quedan por debajo del deslizamiento de Mohr–Coulomb, con bajo acoplamiento de Skempton para CO2 supercrítico (B = 0.053). La hipótesis se falsifica en cualquier sitio donde las plumas de presión alcancen fallas del basamento en estado crítico de esfuerzos (k_0 ≤ 0.60, Δp_crit ≤ 0.57 MPa o negativa antes de inyectar), la presión total supere min(σ_v, σ_h) en fractura tensil, o la transferencia poroelástica acoplada eleve |τ|/σ'_n ≥ μ_f. Los verificadores abiertos en Python con controles negativos explícitos ayudan a dejar visibles estos límites de falla en modelos cerrados.",
 'disc_body_es': 'Que el almacenamiento de CO2 a gran escala reactive fallas depende del régimen de esfuerzos y la compresibilidad del fluido: Zoback & Gorelick (2012, DOI 10.1073/pnas.1202473109) y Ellsworth (2013, DOI 10.1126/science.1225942) destacan las fallas del basamento críticamente estresadas (Δp_crit = 0.57 MPa con k_0 = 0.60 en este modelo), mientras que Vilarrasa & Carrera (2015, DOI 10.1073/pnas.1413284112) argumentan que las formaciones sedimentarias, más blandas, rara vez están críticamente estresadas (Δp_crit = 9.40 MPa con k_0 = 0.72 en este modelo). El contraste entre B = 0.053 para el CO2 compresible y B = 0.394 para la salmuera es un cálculo de esta página, no de ellos.',
 'steps_es': [
     'Etapa 1 (Esfuerzo efectivo 3D de Biot–Willis, continuación de E.05): Mientras que el límite de suelo 1D de Terzaghi trata los granos sólidos como incompresibles (α → 1), la arenisca porosa rígida con un módulo volumétrico drenado K_d = 12.0 GPa y un módulo de grano mineral sólido K_s = 36.0 GPa soporta parte del esfuerzo hidrostático en su esqueleto de granos, resultando en α = 1 − K_d / K_s = 0.667 (Biot 1941, DOI 10.1063/1.1712886; Biot & Willis 1957, DOI 10.1115/1.4011606).',
     'Etapa 2 (Respuesta de presión de poro no drenada de Skempton B): Bajo una geomecánica de compresión positiva (Δp_u = +B Δσ_mean), Skempton (1954, DOI 10.1680/geot.1954.4.4.143) y Rice & Cleary (1976, DOI 10.1029/RG014i002p00227) definen B = (1/K_d − 1/K_s) / [1/K_d − 1/K_s + φ(1/K_f − 1/K_s)]. Para φ = 0.20 y un módulo volumétrico de salmuera K_f = 2.2 GPa, B = 0.394; al sustituir la salmuera por CO2 supercrítico compresible (K_f = 0.20 GPa), B baja a 0.053 en el modelo del folio.',
     "Etapa 3 (Margen de deslizamiento de falla de Mohr–Coulomb y contraste de régimen de esfuerzos): En una falla sin cohesión con un buzamiento de 60° (ángulo del plano de falla β = 30° respecto a la vertical σ_v, normal a 30° de σ_h; σ_v = 50.0 MPa, p_0 hidrostático = 20.0 MPa, μ_f = 0.60, α_fault = 1.0 y esfuerzo total desacoplado σ_h = k_0 σ_v), una relación de esfuerzo sedimentario k_0 = 0.72 da σ_n = 39.50 MPa, τ = 6.062 MPa y Δp_crit = 9.40 MPa; a Δp_inj = 4.5 MPa, la tendencia al deslizamiento τ/σ'_n = 0.404 se mantiene por debajo de 0.60. En un basamento cristalino críticamente estresado (k_0 = 0.60), Δp_crit cae a 0.57 MPa y Δp_inj = 4.5 MPa eleva τ/σ'_n a 0.825 (> 0.60).",
     "Etapa 4 (Hipótesis abierta, Nivel T1–T2 y condición de falsificación): Hipótesis (Nivel T1–T2): en reservorios de almacenamiento sedimentarios porosos rígidos donde la relación de esfuerzo k_0 mantiene Δp_inj < Δp_crit y la sobrepresión se mantiene moderada, la tendencia al deslizamiento de la falla permanece por debajo de μ_f. Vilarrasa & Carrera (2015, DOI 10.1073/pnas.1413284112) argumentan que la disolución del CO2 y el paso de salmuera a través de la roca sello ayudan a reducir la sobrepresión; la B no drenada más baja del CO2 supercrítico es un resultado del modelo de esta página, no de su resumen. Esta hipótesis se falsifica en cualquier sitio donde la presión de poro alcance fallas del basamento críticamente estresadas (Zoback & Gorelick 2012, DOI 10.1073/pnas.1202473109; Ellsworth 2013, DOI 10.1126/science.1225942), impulse σ'_n ≤ 0, o donde la transferencia de esfuerzo poroelástica acoplada empuje |τ|/σ'_n ≥ μ_f.",
 ],
 'rules_es': [
     'Calcula el coeficiente de Biot-Willis de la matriz intacta alpha = 1 - K_d / K_s (requiriendo 0 < K_d < K_s) y el coeficiente no drenado de Skempton B = (1/K_d - 1/K_s) / [1/K_d - 1/K_s + phi*(1/K_f - 1/K_s)] bajo la convención de signo de compresión positiva delta_p_u = +B * delta_sigma_mean.',
     'Mantén el esfuerzo efectivo de Terzaghi en el plano de la falla alpha_fault = 1.0 diferenciado de la alpha de la matriz, y aplica alpha_fault de manera consistente tanto en sigma_n_eff = sigma_n - alpha_fault*(p_0 + delta_p_inj) como en critical_delta_p = (sigma_n - |tau|/mu_f)/alpha_fault - p_0; indica explícitamente cuando el esfuerzo total sigma_h se mantiene desacoplado de eta_poro * delta_p_inj.',
     'Revisa tanto la tendencia al deslizamiento por corte |tau| / sigma_n_eff < mu_f como el margen hidráulico tensil min(sigma_v, sigma_h) - (p_0 + delta_p_inj) > 0; trata sigma_n_eff <= 0 explícitamente como falla tensil con tendencia al deslizamiento por corte no definida.',
     'Explicación, no método de diseño: plantea la estabilidad de la inyección como una hipótesis de Nivel T1-T2 dependiente del sitio, limitada por la relación de esfuerzo k_0 y la proximidad a fallas del basamento; no uses ningún número cerrado de esta guía para diseñar, autorizar u operar un pozo o sitio de inyección real.',
 ],
 'walkthrough_es': [
     "Experimento 1 (Margen de almacenamiento sedimentario vs. sobrepresión Δp_inj): Mantén k_0 = 0.72 y varía Δp_inj desde 4.5 MPa hacia arriba, superando los 9.40 MPa. Observa cómo la tendencia al deslizamiento de la falla |τ|/σ'_n sube de 0.404 hasta pasar el umbral de μ_f = 0.60 en Δp_crit = 9.40 MPa, y luego entra en apertura tensil hidráulica (σ'_n ≤ 0) por encima de 19.50 MPa o σ_h − p = 0 en Δp_inj = 16.0 MPa.",
     'Experimento 2 (Basamento críticamente estresado k_0 = 0.60): Regresa Δp_inj a 4.5 MPa y arrastra k_0 hacia abajo de 0.72 a 0.60. Observa cómo Δp_crit colapsa de 9.40 MPa a 0.57 MPa y la tendencia al deslizamiento salta a 0.825 (por encima de 0.60), reproduciendo la sensibilidad de Zoback & Gorelick / Ellsworth a las fallas del basamento críticamente estresadas.',
     'Experimento 3 (Régimen de falla inversa k_0 > 1.0): Arrastra k_0 por encima de 1.00 hacia 1.20 para inspeccionar el régimen de falla inversa donde σ_3 = min(σ_v, σ_h) cambia a σ_v = 50.0 MPa.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Esponja de arenisca saturada y falla cerrada',
     'analogy_sub': 'La rigidez del esqueleto de granos comparte la carga total mientras la presión de poro reduce el cierre de la falla',
     'force_a_title': 'Sobrepresión de inyección (Δp_inj)',
     'force_a_sub': "Eleva la presión de poro p = p_0 + Δp_inj, reduciendo el esfuerzo normal efectivo σ'_n en las fallas",
     'force_b_title': 'Relación de esfuerzo horizontal (k_0)',
     'force_b_sub': 'Establece el cierre lateral σ_h = k_0 σ_v y la demanda de corte ambiental τ en fallas inclinadas',
     'threshold_title': 'Límites de deslizamiento de Mohr–Coulomb y de tensión',
     'threshold_pass': "Modelo por debajo del deslizamiento: |τ|/σ'_n < 0.60 y min(σ_v, σ_h) > p_0 + Δp_inj",
     'threshold_fail': "Ruptura por deslizamiento o tensión: |τ|/σ'_n ≥ 0.60 o σ'_n ≤ 0 (apertura hidráulica)",
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL E.13-A · DEBATE CIENTÍFICO ABIERTO · RESERVORIOS SEDIMENTARIOS VS. FALLAS DEL BASAMENTO',
     'body': 'Zoback & Gorelick (2012, DOI 10.1073/pnas.1202473109) advirtieron que la inyección de dióxido de carbono geológico a gran escala en rocas frágiles del interior continental conlleva una probabilidad sustancial de provocar sismos de magnitud pequeña a moderada que podrían amenazar la integridad del sello de la roca sello. Vilarrasa & Carrera (2015, DOI 10.1073/pnas.1413284112; respuesta DOI 10.1073/pnas.1511302112) argumentaron que las formaciones sedimentarias, más blandas que el basamento cristalino, rara vez están en estado crítico de esfuerzos, mientras que la disolución del CO2 y el paso de salmuera a través de la roca sello reducen la sobrepresión. Ellsworth (2013, DOI 10.1126/science.1225942) documentó cómo la inyección profunda de aguas residuales cerca de fallas del basamento provocó sismicidad en el centro del continente, demostrando por qué la proximidad a la falla basal rige el riesgo operativo.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL E.13-B · α DE MATRIZ, α_fault DE FALLA Y ADVERTENCIA DE ESFUERZO TOTAL DESACOPLADO',
     'body': "La arenisca porosa intacta comparte la carga a través de los contactos de los granos minerales (α = 1 − K_d/K_s = 0.667), lo que da un índice de trayectoria de esfuerzo poroelástico lateral η_poro = α(1 − 2ν)/(1 − ν) = 0.444 para ν = 0.25. A lo largo de una superficie de falla dañada o abierta, este modelo cerrado de Mohr–Coulomb utiliza α_fault = 1.0 de manera consistente tanto en σ'_n = σ_n − α_fault(p_0 + Δp_inj) como en Δp_crit. Aquí η_poro se reporta de forma pasiva mientras el esfuerzo horizontal total permanece desacoplado en σ_h = k_0 σ_v en lugar de sumar η_poro Δp_inj.",
 },
}
