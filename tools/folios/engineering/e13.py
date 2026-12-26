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
        "Continuing Folio E.01's porous percolation and E.05's 1D Terzaghi consolidation: an illustrative "
        'geomechanical study coupling Biot\'s 3D effective-stress coefficient α = 1 − K_d/K_s, Rice–Cleary '
        'Skempton pore-pressure response B, and cohesionless Mohr–Coulomb fault slip tendency τ/σ\'_n across '
        'sedimentary storage basins and critically stressed crystalline basement.'
    ),
    'date_published': '2026-11-20',
    'date_redated': '2026-11-20',
    'current_edition': 'REV 1.0',
    'status_badge': 'POROELASTIC GEOMECHANICS · REV 1.0',
    'primary_kernel': 'skills/engineering/e13/verify_e13_biot_poroelasticity.py',
    'governing_law': "α = 1 − K_d / K_s · Δp_u = +B Δσ_mean · |τ| / (σ_n − α_fault(p_0 + Δp_inj)) < μ_f",
    'governing_law_latex': r"\alpha = 1 - \frac{K_d}{K_s}, \quad \Delta p_u = +B\,\Delta\sigma_{\mathrm{mean}}, \\ \frac{|\tau|}{\sigma_n - \alpha_{\mathrm{fault}}(p_0 + \Delta p_{\mathrm{inj}})} < \mu_f",
    'colophon': {
        'identifier': 'E.13 · Biot Poroelasticity & Fault Slip Margin · REV 1.0',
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
        'division': 'SUBSURFACE GEOMECHANICS / CSI 31 00 00 (FILING LABEL · DESIGN STUDY)',
        'title': 'Deep Saline Aquifer CO2 Storage Reservoir & Caprock Pressure-Management Envelope',
        'body': (
            'Illustrative geomechanical screening study, not a site-specific reservoir permit or injection design: '
            'tracks Biot matrix coupling (α = 0.667, passive lateral stress-path index η_poro = 0.444), cohesionless '
            'Mohr–Coulomb fault slip tendency (α_fault = 1.0, μ_f = 0.60, holding σ_h = k_0 σ_v uncoupled from '
            'Δp_inj), and minimum-principal-stress hydraulic fracture margin (min(σ_v, σ_h) − p_0 − Δp_inj = 11.50 MPa '
            'at defaults). Field characterization and coupled 3D multiphase flow-geomechanics modeling are required for '
            'any real injection project.'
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
            'surface, conservative Mohr–Coulomb screening uses α_fault = 1.0 consistently in both σ\'_n = σ_n − α_fault(p_0 + Δp_inj) '
            'and Δp_crit. In this reduced closed-form model, η_poro is reported passively while total horizontal stress '
            'remains uncoupled at σ_h = k_0 σ_v rather than adding η_poro Δp_inj.'
        ),
    },
    'skill': {
        'filename': 'biot-poroelasticity-fault-slip-SKILL.md',
        'name': 'biot-poroelasticity-fault-slip',
        'description': (
            'AI-agnostic civil geomechanics skill for Biot 3D poroelasticity (alpha = 1 - K_d/K_s), '
            'Rice-Cleary Skempton B coupling, and cohesionless Mohr-Coulomb fault slip margin under subsurface fluid injection.'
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
                'Frame injection stability as a site-dependent Tier T1-T2 hypothesis bounded by stress ratio k_0 and '
                'basement fault proximity; never extrapolate closed-form screening outputs into site-specific permit claims.'
            ),
        ],
    },
    'revisions': [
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
        'In plain words, deep underground rock is not a hollow tank; it is more like a hard, wet sandstone sponge '
        'pressed down by two kilometers of rock above it. When engineers pump compressed carbon dioxide or wastewater '
        'into the microscopic pores of that sponge, the rising fluid pressure pushes outward against the grains and '
        'slightly pries apart any crack or fault cutting through the rock. At the same time, the weight of the rock '
        'still presses those fault faces together through friction. If the rock is soft enough and the pressure is kept '
        'gentle, friction holds and the fault stays quiet. If the pressure reaches a nearby brittle fault that is already '
        'close to its breaking point, the drop in clamping force can let the fault slip and produce an earthquake. This '
        'folio walks through the exact balance between rock compressibility, fluid compressibility, and fault friction, '
        'using an illustrative closed-form model rather than a site measurement.'
    ),
    'act1_body': (
        'The sponge picture has a history. In 1925, Karl Terzaghi explained how a saturated clay settles by assuming '
        'that every mineral grain and every drop of pore water is completely rigid, so the fluid carries all of a '
        'sudden load before slowly draining away.\n\nIn 1941, the Belgian-American applied physicist Maurice Anthony '
        'Biot asked what happens in three dimensions when the porous rock skeleton itself is stiff, like deep '
        'sandstone, and both the solid grains and the pore fluid compress under stress. He wrote down a theory in '
        'which fluid pressure and the elastic strain of the solid are two halves of one coupled system. In 1954, '
        'Alec Skempton measured how much the pore pressure jumps when the confining stress on undrained soils and '
        "rocks rises.\n\nBiot's linear three-dimensional theory of consolidation appeared in the Journal of Applied "
        "Physics (1941, DOI 10.1063/1.1712886) and Skempton's measurements in Géotechnique (1954, DOI "
        '10.1680/geot.1954.4.4.143). In 1957, Biot and Willis identified the measurable elastic coefficients linking '
        'bulk rock stiffness K_d to solid grain stiffness K_s (Journal of Applied Mechanics, DOI 10.1115/1.4011606). '
        "Terzaghi's clay is the subject of Folio E.05.\n\nTwo decades after Biot and Willis (1957), James R. Rice and "
        'Michael P. Cleary reformulated linear poroelasticity in terms of drained and undrained Poisson ratios, '
        "fluid bulk modulus K_f, and Skempton's pore-pressure coefficient B (Reviews of Geophysics, 1976, DOI "
        '10.1029/RG014i002p00227). Their formulation clarifies why the phase of the pore fluid itself changes the '
        'mechanical coupling: in a sandstone with drained bulk modulus K_d = 12.0 GPa, solid quartz grain modulus '
        'K_s = 36.0 GPa, and porosity φ = 0.20, the Biot–Willis coefficient is α = 1 − K_d / K_s = 0.667. When the '
        "pores hold saline brine (K_f = 2.2 GPa), Skempton's coefficient is B = 0.394, meaning an undrained increase "
        'in mean compressive stress Δσ_mean raises pore pressure by Δp_u = +0.394 Δσ_mean. When compressible '
        'supercritical carbon dioxide (K_f = 0.20 GPa) displaces brine in the model, B drops to 0.053. Meanwhile, '
        'along an open or damaged fault cutting the reservoir or underlying crystalline rock, conservative '
        'Mohr–Coulomb stability screening sets the fault effective-stress coefficient to the Terzaghi limit α_fault '
        '= 1.0, distinct from the intact rock-matrix value α = 0.667.'
    ),
    'act1_stakes': (
        'The stakes of poroelastic fault mechanics span both industrial decarbonization and seismic hazard. In 2012, '
        'Mark D. Zoback and Steven M. Gorelick argued in PNAS (DOI 10.1073/pnas.1202473109) that large-volume CO2 '
        'injection into brittle continental interiors carries a high likelihood of triggering small-to-moderate '
        'earthquakes that could breach overlying caprock seals. In 2013, William L. Ellsworth documented in Science '
        '(DOI 10.1126/science.1225942) how deep wastewater disposal in Oklahoma and other midcontinent basins elevated '
        'pore pressure along critically stressed crystalline basement faults, shifting regional earthquake rates. In '
        '2015, Víctor Vilarrasa and Jesús Carrera countered in PNAS (DOI 10.1073/pnas.1413284112; reply DOI '
        '10.1073/pnas.1511302112) that sedimentary formations are softer than the crystalline basement and rarely critically stressed, '
        'while CO2 dissolving into brine and brine flowing across the caprock reduce overpressure.'
        ' Separating where those two regimes meet—in a quantitative, falsifiable screening model—is the goal '
        'of this folio.'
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
            'fluid compressibility constants, defining α = 1 − K_d / K_s (Journal of Applied Mechanics, DOI 10.1115/1.4011606).'
        ),
        (
            '1976',
            'James R. Rice and Michael P. Cleary publish exact stress-diffusion solutions and express Skempton B in terms of the bulk moduli K_d, K_s, and K_f (Reviews of Geophysics, DOI 10.1029/RG014i002p00227).'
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
        'Everyday analogy: Picture pressing down on two sponges locked inside a vise—one stiff ceramic-foam block '
        'filled with water and one filled with carbonated soda gas—while a slanted wooden joint inside the block is '
        'held shut only by friction. When you pump extra pressure into the pores, the fluid pushes outward on the '
        'slanted joint. If the vise squeezes tightly from the sides (high horizontal stress ratio k_0), the joint '
        'resists sliding even under several megapascals of injection pressure; if the side vise is slack (low k_0 in '
        'critically stressed basement), a tiny pressure rise lets the joint slip.'
    ),
    'act2_plain_primer': (
        'Our interactive geomechanics laboratory exposes two primary parameters from the screening model. The first '
        'slider is Injection Reservoir Overpressure (Δp_inj, from 0.0 to 20.0 MPa), which adds fluid pressure above '
        'the ambient 20.0 MPa hydrostatic baseline at roughly 2 km depth. Raising Δp_inj lowers the effective normal '
        'stress σ\'_n clamping a 60°-dipping cohesionless fault and reduces the tensile hydraulic fracture margin '
        'against the minimum principal stress min(σ_v, σ_h). The second slider is the Horizontal-to-Vertical Stress '
        'Ratio (k_0 = σ_h / σ_v, from 0.56 to 1.20), which sets how tightly the crust squeezes horizontally relative to '
        'the 50.0 MPa vertical overburden. Dragging k_0 down toward 0.60 models a critically stressed basement fault '
        'where critical overpressure Δp_crit collapses from 9.40 MPa to 0.57 MPa; dragging k_0 above 1.0 enters a '
        'reverse-faulting regime where vertical overburden σ_v becomes the minimum principal stress.'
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
        'Separating intact-matrix Biot coupling α from fault-plane Terzaghi effective stress α_fault = 1.0 prevents '
        'a subtle physical error. If an analyst mistakenly substitutes matrix α = 0.667 into the fault-plane normal '
        'stress σ\'_n = σ_n − α(p_0 + Δp_inj), the model artificially cushions the fault by 33% of pore pressure, '
        'inflating the predicted critical overpressure at k_0 = 0.72 from 9.40 MPa to 24.09 MPa and masking real slip '
        'risk in critically stressed basement (where k_0 = 0.60 actually fails at Δp_crit = 0.57 MPa, not 10.85 MPa). '
        'At the same time, omitting poroelastic total-stress buildup η_poro Δp_inj in σ_h makes this closed-form '
        'screening tool conservative on normal-faulting clamping during injection, while reminding practitioners that '
        'real reservoir design requires coupled 3D multiphase flow and geomechanics simulation. In reverse-faulting '
        'regimes (k_0 > 1.0), horizontal stress exceeds vertical overburden, so min(σ_v, σ_h) switches to σ_v = 50.0 MPa '
        'for hydraulic fracture screening and |τ| remains non-negative via the absolute value of ½(σ_v − σ_h)sin(2β).'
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
    'act4_title': 'Act IV — Imagining Humanity\'s Future: Falsifiable Subsurface Screening & Open Geomechanics',
    'act4_human_ai': (
        'Geologic carbon storage and geothermal reservoirs sit beneath the soil and cities where people live and draw '
        'groundwater. Making subsurface pressure-management math transparent—separating what intact rock grains carry '
        '(α = 0.667), how pore-fluid compressibility modulates undrained response (B = 0.394 for brine vs. 0.053 for '
        'supercritical CO2), and when a fault reaches friction μ_f—allows civil engineers, regulators, and AI '
        'verification scripts to inspect assumptions line by line before a borehole is drilled. This folio states an '
        'open, site-dependent Tier T1–T2 hypothesis rather than a blanket promise of safety.'
    ),
    'act4_deepening': (
        'In the Zoback & Gorelick (2012) versus Vilarrasa & Carrera (2015) exchange, both sides rely on the same Biot '
        'and Mohr–Coulomb physics; they disagree on which geological parameters dominate at continental scale. Under '
        'the Tier T1–T2 hypothesis stated here, stiff porous sedimentary reservoirs with moderate horizontal stress '
        'ratios (k_0 = 0.72) and modest injection overpressure (Δp_inj < Δp_crit = 9.40 MPa) remain below Mohr–Coulomb '
        'slip, aided by supercritical CO2\'s low Skempton coupling (B = 0.053). That hypothesis is explicitly falsified '
        'in any site where pore-pressure plumes migrate downward into critically stressed basement faults (k_0 ≤ 0.60, '
        'where Δp_crit ≤ 0.57 MPa or negative pre-injection), where total pore pressure breaches min(σ_v, σ_h) in '
        'tensile fracture, or where coupled poroelastic shear transfer drives |τ|/σ\'_n ≥ μ_f. Pairing open Python '
        'verifiers with explicit negative controls ensures that screening models never hide these failure boundaries.'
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
        'Exact geometry, specifications, and governing equations are kept strictly intact in deterministic Plate E.13-A '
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
        'Continuación de los Folios E.01 y E.05: estudio geomecánico ilustrativo que acopla el coeficiente de Biot '
        'α = 1 − K_d/K_s, la respuesta no drenada de Skempton B de Rice–Cleary y la tendencia de deslizamiento de Mohr–Coulomb '
        'entre cuencas sedimentarias y basamento cristalino.'
    ),
    'why_es': (
        'Si la presión de inyección alcanza una falla frágil que ya está cerca de su límite, la falla puede '
        'deslizarse y producir un sismo. Zoback y Gorelick argumentaron que esos sismos podrían romper los sellos de '
        'roca que cubren el dióxido de carbono almacenado.'
    ),
    'plain_es': (
        'En palabras sencillas, la roca profunda del subsuelo no es un tanque hueco, sino una esponja dura de arenisca '
        'aplastada por kilómetros de estratos encima. Cuando los ingenieros inyectan dióxido de carbono comprimido o agua '
        'en sus poros microscópicos, la presión del fluido empuja hacia afuera y reduce la fuerza que mantiene apretadas '
        'las fallas geológicas. Mientras la fricción lateral (razón de esfuerzos k_0) supere ese empuje, la falla '
        'permanece estable en el modelo; si la presión alcanza una falla frágil ya cercana a su límite, la fricción puede '
        'ceder y disparar microsismos.'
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
     'suponiendo que cada grano mineral y cada gota de agua de poro son completamente rígidos, de modo que el '
     'fluido carga todo el peso repentino antes de drenar poco a poco.\n\nEn 1941, el físico aplicado '
     'belga-estadounidense Maurice Anthony Biot se preguntó qué pasa en tres dimensiones cuando el propio '
     'esqueleto de la roca porosa es rígido, como en la arenisca profunda, y tanto los granos sólidos como el '
     'fluido de los poros se comprimen bajo esfuerzo. Escribió una teoría en la que la presión del fluido y la '
     'deformación elástica del sólido son dos mitades de un mismo sistema acoplado. En 1954, Alec Skempton midió '
     'cuánto salta la presión de poro cuando aumenta el esfuerzo de confinamiento sobre suelos y rocas sin '
     'drenaje.\n\nLa teoría lineal tridimensional de consolidación de Biot apareció en el Journal of Applied '
     'Physics (1941, DOI 10.1063/1.1712886) y las mediciones de Skempton en Géotechnique (1954, DOI '
     '10.1680/geot.1954.4.4.143). En 1957, Biot y Willis identificaron los coeficientes elásticos medibles que '
     'vinculan la rigidez global de la roca K_d con la rigidez del grano sólido K_s (Journal of Applied '
     'Mechanics, DOI 10.1115/1.4011606). La arcilla de Terzaghi es el tema del Folio E.05.\n\nDos décadas después '
     'de Biot y Willis (1957), James R. Rice y Michael P. Cleary reformularon la poroelasticidad lineal en '
     'términos de razones de Poisson drenadas y no drenadas, el módulo de compresibilidad del fluido K_f y el '
     'coeficiente de presión de poro de Skempton B (Reviews of Geophysics, 1976, DOI 10.1029/RG014i002p00227). Su '
     'formulación aclara por qué la fase del fluido de poro altera el acoplamiento mecánico: en una arenisca con '
     'un módulo de compresibilidad drenado K_d = 12.0 GPa, un módulo del grano de cuarzo sólido K_s = 36.0 GPa y '
     'una porosidad φ = 0.20, el coeficiente de Biot–Willis es α = 1 − K_d / K_s = 0.667. Cuando los poros '
     'contienen salmuera (K_f = 2.2 GPa), el coeficiente de Skempton es B = 0.394, lo que significa que un '
     'incremento no drenado en la tensión compresiva media Δσ_mean eleva la presión de poro en Δp_u = +0.394 '
     'Δσ_mean. Cuando el dióxido de carbono supercrítico compresible (K_f = 0.20 GPa) desplaza la salmuera en el '
     'modelo, B cae a 0.053. Mientras tanto, a lo largo de una falla abierta o dañada que atraviesa el reservorio '
     'o la roca cristalina subyacente, un análisis de estabilidad conservador de Mohr–Coulomb establece el '
     'coeficiente de tensión efectiva de la falla en el límite de Terzaghi α_fault = 1.0, distinto del valor de '
     'la matriz de roca intacta α = 0.667.'
 ),
 'act1_stakes_es': 'Lo que está en juego en la mecánica de fallas poroelásticas abarca tanto la descarbonización industrial como el peligro sísmico. En 2012, Mark D. Zoback y Steven M. Gorelick argumentaron en PNAS (DOI 10.1073/pnas.1202473109) que la inyección de grandes volúmenes de CO2 en interiores continentales frágiles conlleva una alta probabilidad de provocar sismos de magnitud pequeña a moderada que podrían perforar los sellos de la roca sello suprayacente. En 2013, William L. Ellsworth documentó en Science (DOI 10.1126/science.1225942) cómo la eliminación profunda de aguas residuales en Oklahoma y otras cuencas del centro del continente elevó la presión de poro a lo largo de fallas del basamento cristalino críticamente tensionadas, alterando las tasas regionales de sismicidad. En 2015, Víctor Vilarrasa y Jesús Carrera respondieron en PNAS (DOI 10.1073/pnas.1413284112; respuesta DOI 10.1073/pnas.1511302112) que las formaciones sedimentarias son más blandas que el basamento cristalino y rara vez están en estado crítico de esfuerzos, mientras que la disolución del CO2 en la salmuera y el paso de salmuera a través de la roca sello reducen la sobrepresión. Separar dónde se encuentran esos dos regímenes —en un modelo de análisis cuantitativo y falsable— es el objetivo de este folio.',
 'pullquote_es': (
     'En el modelo de esta página, la falla de la cuenca sedimentaria aguanta hasta 9.40 MPa de presión añadida; '
     'la falla del basamento en estado crítico se desliza con 0.57 MPa.'
 ),
 'act2_analogy_es': 'Imagina que presionas dos esponjas sujetas en una prensa: un bloque de espuma cerámica rígida lleno de agua y otro lleno de gas de refresco carbonatado, mientras que una unión de madera inclinada dentro del bloque se mantiene cerrada solo por fricción. Cuando bombees presión extra en los poros, el fluido empujará hacia afuera la unión inclinada. Si la prensa aprieta fuerte por los lados (una razón de tensión horizontal k_0 alta), la unión se resiste a deslizarse incluso bajo varios megapascales de presión de inyección; si la prensa lateral está floja (una k_0 baja en un basamento críticamente tensionado), un pequeño aumento de presión permite que la unión se deslice.',
 'act2_plain_primer_es': "Este banco interactivo de geomecánica muestra dos parámetros principales del modelo de análisis. El primer deslizador es la Sobrepresión del Reservorio de Inyección (Δp_inj, de 0.0 a 20.0 MPa), que añade presión de fluido por encima de la línea base hidrostática ambiental de 20.0 MPa a aproximadamente 2 km de profundidad. Al aumentar Δp_inj, reduces la tensión normal efectiva σ'_n que sujeta una falla sin cohesión con un buzamiento de 60° y reduces el margen de fractura hidráulica por tensión frente a la tensión principal mínima min(σ_v, σ_h). El segundo deslizador es la Razón de Tensión Horizontal a Vertical (k_0 = σ_h / σ_v, de 0.56 a 1.20), que define qué tan fuerte aprieta la corteza horizontalmente en relación con la sobrecarga vertical de 50.0 MPa. Si arrastras k_0 hacia abajo, hasta 0.60, estás modelando una falla del basamento críticamente tensionada donde la sobrepresión crítica Δp_crit cae de 9.40 MPa a 0.57 MPa; si arrastras k_0 por encima de 1.0, entras en un régimen de falla inversa donde la sobrecarga vertical σ_v se convierte en la tensión principal mínima.",
 'act2_intuition_es': "En la poroelasticidad 3D isotrópica de Biot, la matriz de arenisca intacta comparte el esfuerzo hidrostático entre los granos minerales y el fluido de poro mediante α = 1 − K_d / K_s = 1 − 12/36 = 0.667. Bajo una carga no drenada (Δp_u = +B Δσ_mean, con compresión positiva), Rice & Cleary (1976) expresan el coeficiente de Skempton como B = (1/K_d − 1/K_s) / [1/K_d − 1/K_s + φ(1/K_f − 1/K_s)], lo que resulta en B = 0.394 para salmuera (K_f = 2.2 GPa) y B = 0.053 para CO2 supercrítico (K_f = 0.20 GPa) con φ = 0.20. En una falla sin cohesión con un buzamiento de 60° (ángulo del plano de falla β = 30° respecto a la vertical σ_v = 50.0 MPa, p_0 = 20.0 MPa, fricción μ_f = 0.60), al resolver el tensor de esfuerzos 2D con un esfuerzo horizontal total desacoplado σ_h = k_0 σ_v, se obtiene σ_n = ½(σ_v + σ_h) − ½(σ_v − σ_h)cos(2β) y |τ| = |½(σ_v − σ_h)sin(2β)|. Al aplicar el esfuerzo efectivo de falla abierta de Terzaghi (α_fault = 1.0), se obtiene σ'_n = σ_n − α_fault(p_0 + Δp_inj) y la sobrepresión crítica Δp_crit = (σ_n − |τ|/μ_f)/α_fault − p_0. Fíjate en el límite del modelo: el índice de trayectoria de esfuerzo poroelástico lateral η_poro = α(1 − 2ν)/(1 − ν) = 0.444 se reporta de forma pasiva, mientras que σ_h = k_0 σ_v se mantiene desacoplado de Δp_inj.",
 'act2_deepening_es': "Separar el acoplamiento de Biot de la matriz intacta α del esfuerzo efectivo de Terzaghi en el plano de la falla α_fault = 1.0 evita un error físico sutil. Si un analista sustituye por error la α = 0.667 de la matriz en el esfuerzo normal del plano de la falla σ'_n = σ_n − α(p_0 + Δp_inj), el modelo amortigua artificialmente la falla en un 33% de la presión de poro, inflando la sobrepresión crítica predicha para k_0 = 0.72 de 9.40 MPa a 24.09 MPa y ocultando el riesgo real de deslizamiento en un basamento críticamente estresado (donde k_0 = 0.60 falla realmente a Δp_crit = 0.57 MPa, no a 10.85 MPa). Al mismo tiempo, omitir la acumulación de esfuerzo total poroelástico η_poro Δp_inj en σ_h hace que esta herramienta de cribado de forma cerrada sea conservadora respecto al cierre (clamping) de fallas normales durante la inyección, recordando a los especialistas que el diseño real de reservorios requiere una simulación de geomecánica y flujo multifásico 3D acoplado. En regímenes de falla inversa (k_0 > 1.0), el esfuerzo horizontal excede la sobrecarga vertical, por lo que min(σ_v, σ_h) cambia a σ_v = 50.0 MPa para el cribado de fractura hidráulica, y |τ| permanece no negativo mediante el valor absoluto de ½(σ_v − σ_h)sin(2β).",
 'act4_human_ai_es': 'El almacenamiento geológico de carbono y los reservorios geotérmicos se encuentran bajo el suelo y las ciudades donde la gente vive y extrae agua subterránea. Hacer que las matemáticas de gestión de presión del subsuelo sean transparentes —separando qué cargan los granos de roca intactos (α = 0.667), cómo la compresibilidad del fluido de poro modula la respuesta no drenada (B = 0.394 para salmuera frente a 0.053 para CO2 supercrítico) y cuándo una falla alcanza la fricción μ_f— permite que ingenieros civiles, reguladores y scripts de verificación de IA inspeccionen los supuestos línea por línea antes de que se perfore un pozo. Este folio plantea una hipótesis de Nivel T1–T2 abierta y dependiente del sitio, en lugar de una promesa generalizada de seguridad.',
 'act4_deepening_es': "En el debate entre Zoback & Gorelick (2012) y Vilarrasa & Carrera (2015), ambas partes se basan en la misma física de Biot y Mohr–Coulomb; difieren en qué parámetros geológicos dominan a escala continental. Bajo la hipótesis de Nivel T1–T2 aquí expuesta, los reservorios sedimentarios porosos rígidos con relaciones de esfuerzo horizontal moderadas (k_0 = 0.72) y una sobrepresión de inyección modesta (Δp_inj < Δp_crit = 9.40 MPa) permanecen por debajo del deslizamiento de Mohr–Coulomb, favorecidos por el bajo acoplamiento de Skempton del CO2 supercrítico (B = 0.053). Esa hipótesis se falsifica explícitamente en cualquier sitio donde las plumas de presión de poro migren hacia abajo hasta alcanzar fallas del basamento críticamente estresadas (k_0 ≤ 0.60, donde Δp_crit ≤ 0.57 MPa o es negativa antes de la inyección), donde la presión total de poro supere el min(σ_v, σ_h) en fractura tensil, o donde la transferencia de corte poroelástica acoplada impulse |τ|/σ'_n ≥ μ_f. El uso de verificadores de Python abiertos junto con controles negativos explícitos asegura que los modelos de cribado nunca oculten estos límites de falla.",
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
     'Plantea la estabilidad de la inyección como una hipótesis de Nivel T1-T2 dependiente del sitio, limitada por la relación de esfuerzo k_0 y la proximidad a fallas del basamento; nunca extrapoles los resultados de cribado de forma cerrada hacia declaraciones de permisos específicos del sitio.',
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
     'body': "La arenisca porosa intacta comparte la carga a través de los contactos de los granos minerales (α = 1 − K_d/K_s = 0.667), lo que da un índice de trayectoria de esfuerzo poroelástico lateral η_poro = α(1 − 2ν)/(1 − ν) = 0.444 para ν = 0.25. A lo largo de una superficie de falla dañada o abierta, el cribado conservador de Mohr–Coulomb utiliza α_fault = 1.0 de manera consistente tanto en σ'_n = σ_n − α_fault(p_0 + Δp_inj) como en Δp_crit. En este modelo reducido de forma cerrada, η_poro se reporta de forma pasiva mientras que el esfuerzo horizontal total permanece desacoplado en σ_h = k_0 σ_v en lugar de sumar η_poro Δp_inj.",
 },
}
