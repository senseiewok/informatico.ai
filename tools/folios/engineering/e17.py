#!/usr/bin/env python3
"""Folio E.17 (ENGINEERING): Chloride Diffusion in Marine Concrete, Time-Transformed Fickian Ingress & Aging-Exponent Trap."""
from __future__ import annotations

SLUG = 'e17'

PILLAR = 'engineering'

_SCITE = {
    'doi': '10.1016/j.cemconres.2007.01.006',
    'fetched_on': '2026-11-30',
    'citing_publications': 381,
    'supporting': 1,
    'mentioning': 86,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite Smart Citation Index entry for Tang Luping & Gulikers 2007, "On the mathematics of time-dependent '
        'apparent chloride diffusion coefficient in concrete" (Cement and Concrete Research, DOI '
        '10.1016/j.cemconres.2007.01.006), fetched 2026-11-30 [observed: Scite ML citation classification, accessed '
        '2026-11-30]: 381 citing publications, with 1 supporting, 86 mentioning, and 0 contrasting classified '
        'citation statements, and no retraction notice. Citing publications and classified citation statements are '
        'distinct counts, and describe that paper rather than this folio.'
    ),
}

FOLIO = {
    'folio_id': 'E.17',
    'slug': 'e17',
    'pillar': 'engineering',
    'category_code': 'E',
    'parent_folios': ['E.01', 'E.09', 'E.15', 'E.16'],
    'lineage_mode': 'CONTINUATION · Continues E.01 Porous Transport, E.09 Crack Mineralization, E.15 Concrete Fracture & E.16 Bridge Substructures',
    'title': 'Chloride Diffusion in Marine Concrete: Time-Transformed Fickian Ingress, the Aging-Exponent Trap & Open Threshold Dispersion',
    'subtitle': (
        'Continuing E.01 porous transport, E.09 crack healing, E.15 fracture scaling, and E.16 river substructures with '
        'an explanation of how time-integrated chloride diffusion differs from instantaneous aging shortcuts, checked '
        'against an independent finite-difference solver while keeping real durability limits open.'
    ),
    'date_published': '2026-11-30',
    'date_redated': '2026-11-30',
    'current_edition': 'REV 1.0',
    'status_badge': 'CHLORIDE DIFFUSION · REV 1.0',
    'primary_kernel': 'skills/engineering/e17/verify_e17_chloride_diffusion.py',
    'governing_law': (
        '∂C/∂t = D(t) ∂²C/∂x² · D(s) = D_0 (t_0 / s)^m · '
        'τ_int(t) = [D_0 t_0^m / (1 − m)] (t^(1−m) − t_0^(1−m)) · '
        'C(x, Δt) = C_0 + (C_s − C_0) erfc(x / [2 √τ_int(t)])'
    ),
    'governing_law_latex': r"\frac{\partial C}{\partial t} = D(t)\frac{\partial^2 C}{\partial x^2}, \quad D(s) = D_0\left(\frac{t_0}{s}\right)^m, \\ \tau_{\mathrm{int}}(t) = \frac{D_0 t_0^m}{1 - m}\left(t^{1-m} - t_0^{1-m}\right), \\ C(x, \Delta t) = C_0 + (C_s - C_0)\,\mathrm{erfc}\left(\frac{x}{2\sqrt{\tau_{\mathrm{int}}(t)}}\right)",
    'colophon': {
        'identifier': 'E.17 · Marine Concrete Chloride Diffusion & Aging Integral · REV 1.0',
        'kernels': 'Fickian Semi-Infinite Error Function · Rescaled-Time Integral τ_int · Rannacher–Crank–Nicolson PDE Check',
        'benchmarks': (
            'Model values (assumed x_c = 50.0 mm, t_0 = 28.0 d, D_0 = 10.0 × 10⁻¹² m²/s = 315.576 mm²/yr, C_0 = 0.05%, '
            'C_s = 0.80%, assumed marker C_ref = 0.40%, m = 0.30, Δt = 50.0 yr): C_int = 0.4487% (FD 0.4487%) vs. '
            'plug-in C_plug = 0.3926% · Δt_int* = 32.57 yr vs. plug-in 53.26 yr (1.635×) · 25-yr plateau C_plat = 0.4558%'
        ),
        'bridge': 'Continues E.01/E.09/E.15/E.16 · An explanation of a simplified model, not a design method',
    },
    'sliders': [
        {
            'label': 'Aging Exponent',
            'min': 0.00,
            'max': 0.65,
            'step': 0.05,
            'value': 0.30,
            'unit': 'm = ',
        },
        {
            'label': 'Marine Exposure Duration',
            'min': 5.0,
            'max': 100.0,
            'step': 5.0,
            'value': 50.0,
            'unit': ' yr',
        },
    ],
    'steps': [
        (
            'Stage 1 (Semi-Infinite Fickian Diffusion & Time-Scale Reduction): Collepardi, Marcialis, and Turriziani '
            '(1972, DOI 10.1111/j.1151-2916.1972.tb13424.x) framed chloride penetration into cement pastes and '
            'concretes, followed by long-term concentration modeling in Mangat and Molloy (1994, DOI 10.1007/BF02473426) '
            'and fly-ash and slag diffusion modeling in Thomas and Bamforth (1999, DOI 10.1016/S0008-8846(98)00192-6). '
            'In our folio\'s 1D semi-infinite formulation ∂C/∂t = D(t) ∂²C/∂x² on x ≥ 0 for concrete exposed at age '
            't_0 = 28.0 d (0.07666 yr, 1 yr = 365.25 d) with assumed D_0 = 10.0 × 10⁻¹² m²/s = 315.576 mm²/yr, '
            'defining cumulative diffusion age τ_int(t) = ∫_{t_0}^t D(s) ds reduces the equation to ∂C/∂τ = ∂²C/∂x² '
            'with closed-form profile C_int(x, Δt) = C_0 + (C_s − C_0) erfc(x / [2 √τ_int(t)]).'
        ),
        (
            'Stage 2 (Integrated Aging Law vs. the Instantaneous Plug-In Shortcut): Tang Luping and Gulikers (2007, '
            'DOI 10.1016/j.cemconres.2007.01.006) examined the mathematics of time-dependent apparent chloride '
            'diffusion coefficients in concrete. Integrating D(s) = D_0 (t_0 / s)^m from t_0 to t = t_0 + Δt gives '
            'τ_int(t) = [D_0 t_0^m / (1 − m)] (t^(1−m) − t_0^(1−m)) for 0 < m < 1, whereas substituting instantaneous '
            'D(t) into D(t) Δt gives τ_plug(t) = D_0 (t_0 / t)^m Δt, omitting 1 / (1 − m) so τ_plug / τ_int approaches '
            '1 − m at large t / t_0. At assumed cover x_c = 50.0 mm, C_0 = 0.05%, C_s = 0.80%, m = 0.30, and Δt = '
            '50.0 yr (t = 50.0767 yr), τ_int = 3,194.83 mm² yields C_int = 0.4487% (crossing assumed comparison marker '
            'C_ref = 0.40% at Δt_int* = 32.57 yr), while τ_plug = 2,257.12 mm² yields C_plug = 0.3926% (delaying the '
            'modeled 0.40% crossing to Δt_plug* = 53.26 yr, 1.635× longer).'
        ),
        (
            'Stage 3 (Independent Rannacher–Crank–Nicolson PDE Verification & Hydration Plateau): Without calling erfc '
            'or τ_int, skills/engineering/e17/verify_e17_chloride_diffusion.py integrates ∂C/∂t = D(t) ∂²C/∂x² directly '
            'on a 1.0 mm spatial grid out to L_max ≥ 11 √(D_0 Δt) using four backward-Euler Rannacher startup steps '
            'and 500 log-spaced Crank–Nicolson tridiagonal solves, matching C_int(50.0 mm, 50.0 yr) to 0.44873% vs. '
            '0.44873% (and 0.63377% at m = 0.00, 0.27879% at m = 0.50). Arresting hydration decay at concrete age '
            't_plat = 25.0 yr via piecewise τ_plat(t) = τ_int(t_plat) + D(t_plat)(t − t_plat) raises modeled 50-year '
            'cover chloride to 0.4558% (FD 0.45577%) and 100-year chloride from 0.5182% to 0.5386%.'
        ),
        (
            'Stage 4 (Open Durability Questions, Tier T1–T2 Hypothesis, and Falsification Conditions): Hypothesis '
            '(Tier T1–T2): in uncracked, isothermal, permanently saturated concrete governed by power-law diffusivity '
            'decay D(s) = D_0 (t_0 / s)^m, cumulative diffusive transport follows τ_int(t) rather than D(t) Δt, and '
            'omitting the 1 / (1 − m) integral factor overpredicts time to reach any fixed concentration marker by a '
            'factor exceeding (1 / (1 − m))^(1/(1−m)) − ε at long exposures. Three documented physical realities '
            'falsify using this 1D curve as a service-life predictor: (1) Szweda et al. (2023, DOI '
            '10.3390/ma16020637, open-access abstract) report 2.8-fold (ASTM C1202-97), 3.8-fold (NT BUILD 492), and '
            '3.5-fold (NT BUILD 443) test dispersion across twenty concrete mixes relative to a thermodynamic migration '
            'model; (2) Xu et al. (2024, DOI 10.3390/ma17133296, open-access abstract) summarize how crack width, '
            'dry-wet cycles, temperature, humidity, water-binder ratio, and additives alter chloride diffusion; and '
            '(3) critical chloride content in reinforced concrete (reviewed by Angst et al. 2009, DOI '
            '10.1016/j.cemconres.2009.08.006) resists any single fixed threshold.'
        ),
    ],
    'readouts': [
        {'label': 'Cover Chloride at x_c = 50 mm', 'value': 'C_int = 0.449% · Plug-In 0.393% (Plat. 0.456%, model)'},
        {'label': 'Time to Assumed 0.40% Marker', 'value': 'Δt_int* = 32.6 yr vs. Plug-In 53.3 yr (1.64×, model)'},
        {'label': 'Cumulative Diffusion τ Ratio', 'value': 'τ_int = 3,195 mm² · τ_plug / τ_int = 0.706 (model)'},
        {'label': 'Assumed 0.40% Marker Status', 'value': 'INTEGRATED ABOVE 0.40% · PLUG-IN BELOW (model)'},
    ],
    'spec_plate': {
        'division': 'CONCRETE TRANSPORT / ILLUSTRATIVE MODEL (FILING LABEL · NOT A DESIGN METHOD)',
        'title': '1D Semi-Infinite Time-Transformed Chloride Diffusion & Rannacher–Crank–Nicolson Parity Model',
        'body': (
            'An explanation of a simplified 1D diffusion equation, not a structural or durability design method (ACI '
            '318 / fib Model Code / EN 206) and not a condition assessment: evaluates illustrative mass-percent '
            'chloride profiles at assumed cover x_c = 50.0 mm for initial exposure age t_0 = 28.0 d (0.07666 yr), '
            'reference D_0 = 10.0 × 10⁻¹² m²/s (315.576 mm²/yr, 1 yr = 365.25 d), background C_0 = 0.05%, surface '
            'C_s = 0.80%, assumed comparison marker C_ref = 0.40%, and optional hydration arrest at age t_plat = '
            '25.0 yr. Flexural cracking, capillary wick sorption under splash and dry-wet cycles, nonlinear Friedel-salt '
            'binding, multi-ion Nernst–Planck migration, reinforcement pit propagation, and spalling fall outside this '
            '2-slider model. None of its numbers may be used on a real structure.'
        ),
        'meta': (
            'Bibliographic & OA anchors: Collepardi et al. 1972 (DOI 10.1111/j.1151-2916.1972.tb13424.x) · '
            'Mangat & Molloy 1994 (DOI 10.1007/BF02473426) · Thomas & Bamforth 1999 (DOI 10.1016/S0008-8846(98)00192-6) · '
            'Tang Luping & Gulikers 2007 (DOI 10.1016/j.cemconres.2007.01.006) · Angst et al. 2009 '
            '(DOI 10.1016/j.cemconres.2009.08.006) · Szweda et al. 2023 (DOI 10.3390/ma16020637) · '
            'Xu et al. 2024 (DOI 10.3390/ma17133296) · Assumed model values, not field core data'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE E.17-A · CONCRETE AGE t VS. EXPOSURE DURATION Δt AND PIECEWISE PLATEAU CONTINUITY',
        'body': (
            'In ∂C/∂t = D(t) ∂²C/∂x², s denotes concrete age measured from casting, so first wetting at t_0 = 28.0 d '
            '(0.07666 yr) followed by exposure Δt = 50.0 yr places inspection at concrete age t = t_0 + Δt = '
            '50.0767 yr (evaluating at t = 50.0 yr instead shifts C_int slightly from 0.4487% to 0.4486%). Likewise, '
            'when hydration aging is arrested at concrete age t_plat = 25.0 yr, cumulative diffusion must be integrated '
            'piecewise as τ_plat(t) = τ_int(t_plat) + D(t_plat)(t − t_plat); multiplying D(t_plat) by total exposure '
            'Δt drops the faster early-age integral and fails our verifier\'s bad-plateau check.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE E.17-B · RANNACHER STARTUP FOR STEP-BOUNDARY CRANK–NICOLSON CHECKS',
        'body': (
            'Imposing a step jump from C_0 = 0.05% inside x > 0 to C_s = 0.80% at x = 0 at t = t_0+ excites weakly '
            'damped high-wavenumber modes in pure Crank–Nicolson (θ = 0.5) when early diffusivity makes the Courant '
            'ratio D Δt / Δx² large. Preceding 500 log-spaced Crank–Nicolson steps with four backward-Euler Rannacher '
            'startup steps (θ = 1.0) and placing the far boundary past 11 √(D_0 Δt) preserves 0.05% ≤ C ≤ 0.80% '
            'everywhere and matches the closed-form erfc profile within 10⁻⁵ mass-percent.'
        ),
    },
    'skill': {
        'filename': 'marine-concrete-chloride-diffusion-SKILL.md',
        'name': 'marine-concrete-chloride-diffusion',
        'description': (
            'AI-agnostic civil engineering skill for time-transformed Fickian chloride diffusion in marine concrete, '
            'comparing integrated power-law diffusivity decay against instantaneous plug-in shortcuts and an '
            'independent Rannacher Crank-Nicolson finite-difference solver. An explanation of a simplified model, '
            'not a design method.'
        ),
        'rules': [
            (
                'This is an explanation of a simplified 1D mathematical diffusion model, not a structural or '
                'durability design method; none of its numbers may be used on a real structure.'
            ),
            (
                'Distinguish concrete age t = t_0 + Δt from exposure duration Δt, enforce 0 <= m < 1 and positive '
                't_0, D_0, x_c, and Δt, and convert D_0 from m^2/s to mm^2/yr explicitly using 31,557,600 s per '
                '365.25-day Julian year.'
            ),
            (
                'Integrate time-dependent diffusivity D(s) = D_0 (t_0 / s)^m across [t_0, t_0 + Δt] as τ_int(t) = '
                '[D_0 t_0^m / (1 - m)] (t^(1-m) - t_0^(1-m)) for m > 0 rather than substituting instantaneous '
                'D(t) * Δt, and integrate any hydration-arrest plateau t_plat piecewise.'
            ),
            (
                'Check closed-form erfc evaluations against an independent finite-difference PDE solver with '
                'Rannacher backward-Euler startup steps and far-field domain length L_max >= 10 sqrt(D_0 Δt).'
            ),
            (
                'Treat any comparison concentration C_ref as an illustrative curve marker rather than a fixed '
                'depassivation threshold, noting test-method dispersion (Szweda et al. 2023), cracking and dry-wet '
                'cycles (Xu et al. 2024), and threshold variability (Angst et al. 2009).'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-11-30',
            'summary': (
                'REV 1.0 (Published 2026-11-30): Volume VII Civil Engineering folio continuing E.01, E.09, E.15, and '
                'E.16 with time-transformed Fickian chloride diffusion, quantification of the instantaneous plug-in '
                'aging error, independent Rannacher–Crank–Nicolson PDE verification, and open test-dispersion and '
                'threshold boundaries.'
            ),
            'opus': (
                'Independent verification: all seven cited DOIs resolved on Crossref, OpenAlex, and Scite on '
                '2026-11-30 with zero retraction notices; the 1972–2009 papers are cited strictly for their '
                'bibliographic subjects, while Szweda et al. (2023) and Xu et al. (2024) are cited strictly for what '
                'their open-access Europe PMC abstracts state. All concentrations, times, and finite-difference PDE '
                'checks are recomputed offline by skills/engineering/e17/verify_e17_chloride_diffusion.py '
                '(with --planted-defect).'
            ),
        },
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '17 MIN READ',
    'word_count': '4,200 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '17 MIN READ',
    'word_count': '4,200 WORDS',
    'parent_folios': ['E.01', 'E.09', 'E.15', 'E.16'],
    'lineage_mode': 'CONTINUATION · Continues E.01 Porous Transport, E.09 Crack Mineralization, E.15 Concrete Fracture & E.16 Bridge Substructures',
    'scite': dict(_SCITE),
    'act1_title': 'Act I — Sea salt creeping toward the steel',
    'act1_dropcap': (
        'In 1972, Mario Collepardi and two colleagues published a study on chloride ion penetration into cement pastes '
        'and concretes, the process by which dissolved salt can creep inward toward embedded steel bars. Sea spray leaves '
        'no early scar on a coastal bridge pier while salt migrates across fifty millimeters of concrete cover. '
        'Meanwhile, cement paste keeps hydrating for years after casting, narrowing its capillary pores and slowing '
        'diffusion as the material matures. Writing down a multi-decade estimate creates a quiet mathematical trap '
        'whenever that diffusion rate falls over time. Multiplying a slow fifty-year rate by fifty years of exposure '
        'ignores the faster salt entry that occurred while the concrete was young. Integrating the changing rate '
        'across time removes that shortcut, yet cracks, test scatter, and variable corrosion onset still resist any '
        'single curve. This page is an explanation of a simplified model, not a design method, and none of its '
        'numbers may be used on a real structure.'
    ),
    'act1_plain_bridge': (
        'In plain words, fresh concrete lets dissolved sea salt move inward relatively quickly through open '
        'water-filled pores during early years. Salt from seawater wets the outer surface and drifts deeper toward '
        'the reinforcing steel bars. As cement continues reacting with water over decades, those microscopic pores '
        'tighten and the inward drift slows down. A tempting shortcut takes the slow rate at fifty years and '
        'multiplies it by fifty years of exposure. That shortcut forgets the extra salt that entered early. Summing '
        'the changing rate year by year shows noticeably more salt at the bar depth than the shortcut predicts. Even '
        'then, laboratory test methods scatter widely, cracks open fast paths, and steel corrosion begins at varying '
        'salt levels. This page is an explanation of a simplified model, not a design method, and none of its numbers '
        'may be used on a real structure.'
    ),
    'act1_body': (
        'Modeling dissolved chloride ingress into reinforced concrete grew along a clear bibliography over five '
        'decades: Mario Collepardi, Aldo Marcialis, and Renato Turriziani (1972, Journal of the American Ceramic '
        'Society, DOI 10.1111/j.1151-2916.1972.tb13424.x) examined penetration of chloride ions into cement pastes '
        'and concretes; Pritpal Mangat and B. T. Molloy (1994, Materials and Structures, DOI 10.1007/BF02473426) '
        'addressed prediction of long-term chloride concentration in concrete; Michael Thomas and Phil Bamforth '
        '(1999, Cement and Concrete Research, DOI 10.1016/S0008-8846(98)00192-6; Scite index checked 2026-11-30: '
        '692 citing publications, with 6 supporting, 239 mentioning, and 1 contrasting classified citation statement '
        '[observed: Scite ML citation classification, accessed 2026-11-30]) modeled chloride diffusion in concrete '
        'with fly ash and slag; Tang Luping and Joost Gulikers (2007, Cement and Concrete Research, DOI '
        '10.1016/j.cemconres.2007.01.006) analyzed the mathematics of time-dependent apparent chloride diffusion '
        'coefficients; and Ueli Angst, Bernhard Elsener, Claus Kenneth Larsen, and Øystein Vennesland (2009, Cement '
        'and Concrete Research, DOI 10.1016/j.cemconres.2009.08.006; Scite index checked 2026-11-30: 1,489 citing '
        'publications, with 7 supporting, 587 mentioning, and 2 contrasting classified statements [observed: Scite '
        'ML citation classification, accessed 2026-11-30]) reviewed critical chloride content in reinforced concrete. '
        'Because this run read the bibliographic records and Scite tallies for those 1972–2009 papers alongside the '
        'open-access Europe PMC abstracts of Zofia Szweda et al. (2023, DOI 10.3390/ma16020637) and Qiulang Xu et al. '
        '(2024, DOI 10.3390/ma17133296) rather than subscription full texts, each paper is cited strictly for its '
        'subject or for what its abstract states; the time-transformation derivation, the finite-difference solver, '
        'and every numerical benchmark below belong to this folio\'s own simplified model.'
    ),
    'act1_stakes': (
        'Confusing an instantaneous diffusion rate at inspection age with a time-averaged diffusion rate across the '
        'whole exposure window understates cumulative salt transport whenever diffusivity decays with age. In our '
        'illustrative reference configuration—initial wetting at twenty-eight days of concrete age (0.07666 yr), '
        'assumed twenty-eight-day diffusivity of 315.576 square millimeters per year, 50.0 mm bar cover, 0.05% '
        'background chloride, 0.80% surface chloride, 0.30 aging exponent, and 50.0 yr of marine exposure—integrating '
        'diffusivity across time gives 3,194.83 square millimeters of cumulative diffusion and 0.4487% cover chloride '
        '(matching our independent Crank–Nicolson finite-difference solve of 0.44873%), crossing an assumed 0.40% '
        'comparison marker at 32.57 yr. Multiplying the fifty-year instantaneous diffusivity directly by fifty years '
        'drops cumulative diffusion to 2,257.12 square millimeters, lowers predicted fifty-year cover concentration '
        'to 0.3926% (below 0.40%), and stretches the modeled crossing time to 53.26 yr—more than twenty years later '
        'from one skipped integral.'
    ),
    'pullquote': (
        '"Multiplying a fifty-year diffusion rate by fifty years forgets every ion that crossed while the concrete '
        'was young; integrating across time restores twenty missing years on the same model curve."'
    ),
    'chronology': [
        (
            '1972',
            'Collepardi, Marcialis, and Turriziani publish "Penetration of Chloride Ions into Cement Pastes and '
            'Concretes" in Journal of the American Ceramic Society (DOI 10.1111/j.1151-2916.1972.tb13424.x).'
        ),
        (
            '1994–1999',
            'Mangat and Molloy (1994, DOI 10.1007/BF02473426) study long-term chloride concentration prediction in '
            'concrete, and Thomas and Bamforth (1999, DOI 10.1016/S0008-8846(98)00192-6) model chloride diffusion '
            'with fly ash and slag.'
        ),
        (
            '2007',
            'Tang Luping and Gulikers publish "On the mathematics of time-dependent apparent chloride diffusion '
            'coefficient in concrete" in Cement and Concrete Research (DOI 10.1016/j.cemconres.2007.01.006).'
        ),
        (
            '2009',
            'Angst, Elsener, Larsen, and Vennesland publish "Critical chloride content in reinforced concrete — A '
            'review" in Cement and Concrete Research (DOI 10.1016/j.cemconres.2009.08.006).'
        ),
        (
            '2023–2024',
            'Szweda et al. (2023, DOI 10.3390/ma16020637) quantify multi-fold dispersion among standardized chloride '
            'diffusion tests across twenty mixes, and Xu et al. (2024, DOI 10.3390/ma17133296) review six material '
            'and environmental factors governing chloride transport.'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: A Tightening Pour-Over Filter, Early Salt, and Rescaled Time',
    'act2_analogy': (
        'Watch hot water drip through a paper coffee filter packed with fine grounds. During the opening ten seconds, '
        'liquid runs briskly into the carafe below because channels between fresh particles stand wide open. As fine '
        'silt settles into the paper weave, the drip slows to a hesitant trickle by the third minute. If someone '
        'measured only that slow third-minute trickle and multiplied by three minutes, they would guess the carafe '
        'stood half empty while hot coffee was already near the brim. Where this kitchen picture stops: coffee '
        'drips downward under gravity over minutes through cellulose fibers, whereas chloride ions wander inward '
        'by random thermal motion along concentration gradients through nanometer-scale cement pores over decades.'
    ),
    'act2_plain_primer': (
        'Try both sliders together below. They compare time-integrated diffusion against the instantaneous shortcut '
        'at a fifty-millimeter bar depth. Aging Exponent comes first, running from zero for unchanging concrete up '
        'to sixty-five hundredths when hydrating paste refines its pores steeply over time. Marine Exposure Duration '
        'follows, spanning five to one hundred years after a twenty-eight-day curing start. Readout one compares '
        'integrated chloride percentage at cover depth against the instantaneous shortcut and a twenty-five-year '
        'hydration plateau, while Readout two reports how many years each curve takes to cross an assumed four-tenths '
        'percent marker. Check Readouts three and four for the cumulative diffusion ratio and marker status.'
    ),
    'distill_diagram': {
        'analogy_title': 'Tightening Filter vs. Late-Rate Shortcut',
        'analogy_sub': 'Fast early pore transport accumulates salt before decades of hydration narrow the pathways',
        'force_a_title': 'Aging Exponent',
        'force_a_sub': 'Steeper pore refinement slows late transport yet widens the gap against plug-in shortcuts',
        'force_b_title': 'Marine Exposure Duration',
        'force_b_sub': 'Decades of coastal wetting push the diffusion front deeper toward the fifty-millimeter bar',
        'threshold_title': 'Assumed Reference Marker and Integral Gap',
        'threshold_pass': 'Time-integrated τ_int captures early ingress and matches the finite-difference PDE solve',
        'threshold_fail': 'Instantaneous D(t) Δt omits 1/(1 − m) and underpredicts cover salt for any positive m',
    },
    'act2_intuition': (
        'Step from physical intuition to the governing 1D partial differential equation on a semi-infinite half-space '
        'x ≥ 0. Let C(x, t) denote chloride concentration (expressed here as illustrative mass-percent of binder) at '
        'depth x and concrete age t measured from casting, with uniform initial background C(x, t_0) = C_0 = 0.05% at '
        'first wetting age t_0 = 28.0 d = 28.0 / 365.25 yr ≈ 0.07666 yr (using 1 yr = 365.25 d = 31,557,600 s) and '
        'held surface concentration C(0, t) = C_s = 0.80% for t > t_0. When spatially uniform diffusivity depends on '
        'concrete age alone, ∂C/∂t = D(t) ∂²C/∂x² transforms, with a rescaled time '
        'τ_int(t) = ∫_{t_0}^t D(s) ds, into the constant-coefficient heat equation ∂C/∂τ_int = ∂²C/∂x². Similarity '
        'variable η = x / (2 √τ_int(t)) then yields C_int(x, Δt) = C_0 + (C_s − C_0) erfc(x / [2 √τ_int(t)]) across '
        'exposure duration Δt = t − t_0. For power-law aging D(s) = D_0 (t_0 / s)^m with 0 < m < 1 and assumed '
        'reference diffusivity D_0 = 10.0 × 10⁻¹² m²/s = 315.576 mm²/yr, integrating over s ∈ [t_0, t_0 + Δt] gives '
        'τ_int(t) = [D_0 t_0^m / (1 − m)] (t^(1−m) − t_0^(1−m)), reducing smoothly to D_0 Δt as m → 0.'
    ),
    'act2_deepening': (
        'Contrast τ_int(t) with the instantaneous plug-in expression τ_plug(t) = D(t) Δt = D_0 (t_0 / t)^m (t − t_0), '
        'formed by inserting D(t) directly into the constant-diffusivity formula erfc(x / [2 √(D Δt)]). Dividing the '
        'two gives τ_plug(t) / τ_int(t) = (1 − m)(1 − t_0 / t) / (1 − (t_0 / t)^(1−m)), which converges toward 1 − m '
        'when t ≫ t_0. At our reference point (x_c = 50.0 mm, m = 0.30, Δt = 50.0 yr, t = 50.0767 yr), τ_int = '
        '3,194.83 mm² whereas τ_plug = 2,257.12 mm² (ratio 0.7065, close to 1 − m = 0.7000), yielding C_int = 0.4487% '
        'versus C_plug = 0.3926%. Inverting erfc(η*) = (C_ref − C_0) / (C_s − C_0) = 0.35 / 0.75 at assumed marker '
        'C_ref = 0.40% gives η* = 0.514712 and required cumulative diffusion τ* = (x_c / [2 η*])² = 2,359.12 mm². '
        'Because time enters τ as t^(1−m), omitting 1 / (1 − m) inflates the solved age asymptotically by '
        '(1 / (1 − m))^(1/(1−m)): at m = 0.30, Δt_int* = 32.57 yr versus Δt_plug* = 53.26 yr (1.635×); at m = 0.35, '
        '46.41 yr versus 88.08 yr (1.898×); and at m = 0.50, 189.72 yr versus 729.07 yr (3.843×). Furthermore, if '
        'cement hydration stops refining pores at concrete age t_plat = 25.0 yr so D(s) stays constant at D(t_plat) '
        'thereafter, piecewise integration τ_plat(t) = τ_int(t_plat) + D(t_plat)(t − t_plat) raises modeled cover '
        'chloride at m = 0.30 from 0.4487% to 0.4558% at 50.0 yr and from 0.5182% to 0.5386% at 100.0 yr.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Unaged Baseline vs. Reference Aging at Δt = 50.0 yr): Start at m = 0.30 and Δt = 50.0 yr, '
            'where integrated C_int = 0.449% sits above the assumed 0.40% marker (Δt_int* = 32.6 yr) while plug-in '
            'C_plug = 0.393% sits below it (Δt_plug* = 53.3 yr, 1.64×). Drag Aging Exponent down to m = 0.00: τ_plug '
            '/ τ_int becomes 1.000, both curves merge at 0.634%, and Δt_int* drops to 7.5 yr.'
        ),
        (
            'Experiment 2 (Steeper Fly-Ash/Slag-Like Decay Exponent m = 0.50): Drag Aging Exponent up to m = 0.50 at '
            'Δt = 50.0 yr. Cumulative diffusion τ_int drops to 1,188 mm² while τ_plug falls to 617 mm² (ratio 0.520): '
            'C_int = 0.279% versus C_plug = 0.166%, and the plug-in crossing time stretches to 729.1 yr against '
            'integrated 189.7 yr (3.84×).'
        ),
        (
            'Experiment 3 (Exposure Sweep from 20.0 yr to 100.0 yr & 25-Year Plateau): Return m to 0.30 and sweep '
            'Marine Exposure Duration from 20.0 yr (before the 25-year plateau, so C_int = C_plat = 0.340% vs. '
            'C_plug = 0.279%) up to 100.0 yr, watching C_int reach 0.518% while the 25-year plateau curve rises to '
            '0.539%.'
        ),
    ],
    'act4_title': 'Act IV — Independent PDE Verification and What Keeps Real Marine Durability Open',
    'act4_human_ai': (
        'Checking a closed-form transformation with a second, independent numerical method guards against hidden '
        'calculus slips. In skills/engineering/e17/verify_e17_chloride_diffusion.py, a pure standard-library '
        'finite-difference solver integrates ∂C/∂t = D(t) ∂²C/∂x² directly on a 1.0 mm grid extending past '
        '11 √(D_0 Δt) (up to 2,000 mm) with zero calls to erfc or τ_int. Four backward-Euler Rannacher startup steps '
        'damp initial boundary-step oscillations at x = 0 before 500 log-spaced Crank–Nicolson tridiagonal solves '
        'march to inspection age, agreeing with C_int(50.0 mm, 50.0 yr) to five decimal places (0.63377% at m = 0.00, '
        '0.44873% at m = 0.30, 0.27879% at m = 0.50, and 0.45577% with the 25.0-year plateau) while rejecting '
        'three planted defects (naive plug-in D(t) Δt, ignored aging m = 0, and unintegrated plateau).'
    ),
    'act4_deepening': (
        'Even with time integration verified, predicting chloride-induced corrosion in marine concrete remains an '
        'open multi-physics problem (Tier T1–T2 hypothesis falsified outside idealized saturated uncracked paste). '
        'First, input diffusivities depend strongly on test protocol: Szweda, Gołaszewski, Ghosh, Lehner, and '
        'Konečný (2023, Materials 16(2), 637, DOI 10.3390/ma16020637, open-access abstract) compared standardized '
        'chloride test methods (ASTM C1202, NT BUILD 443, NT BUILD 492, ASTM C1556) against a thermodynamic '
        'migration model across twenty concrete mixes with long-term natural diffusion verification, reporting '
        '2.8-fold dispersion for ASTM C1202-97, 3.8-fold for NT BUILD 492, and 3.5-fold for NT BUILD 443 relative '
        'to the thermodynamic migration model. Second, field transport violates 1D isothermal diffusion: Xu, Liu, '
        'Dai, Yao, and Pang (2024, Materials 17(13), 3296, DOI 10.3390/ma17133296, open-access abstract) summarize '
        'how higher water-binder ratio, wider cracks, higher temperature and relative humidity, and dry-wet cycles '
        'accelerate chloride diffusion while additives reduce it. Third, as framed by Angst et al. (2009, DOI '
        '10.1016/j.cemconres.2009.08.006), no single critical chloride threshold governs steel depassivation across '
        'varying interfaces. Consequently, this folio is an explanation of a simplified model, not a design method, '
        'and none of its numbers may be used on a real structure.'
    ),
    'cf_bridge': '',
    'sources': [
        (
            'Collepardi, M., Marcialis, A., & Turriziani, R. (1972). Penetration of Chloride Ions into Cement Pastes '
            'and Concretes. Journal of the American Ceramic Society, 55(10), 534–535. '
            'DOI: 10.1111/j.1151-2916.1972.tb13424.x.'
        ),
        (
            'Mangat, P. S., & Molloy, B. T. (1994). Prediction of long term chloride concentration in concrete. '
            'Materials and Structures, 27(6), 338–346. DOI: 10.1007/BF02473426.'
        ),
        (
            'Thomas, M. D. A., & Bamforth, P. B. (1999). Modeling chloride diffusion in concrete: Effect of fly ash '
            'and slag. Cement and Concrete Research, 29(4), 487–495. DOI: 10.1016/S0008-8846(98)00192-6.'
        ),
        (
            'Tang Luping, & Gulikers, J. (2007). On the mathematics of time-dependent apparent chloride diffusion '
            'coefficient in concrete. Cement and Concrete Research, 37(4), 589–595. '
            'DOI: 10.1016/j.cemconres.2007.01.006.'
        ),
        (
            'Angst, U., Elsener, B., Larsen, C. K., & Vennesland, Ø. (2009). Critical chloride content in reinforced '
            'concrete — A review. Cement and Concrete Research, 39(12), 1122–1138. '
            'DOI: 10.1016/j.cemconres.2009.08.006.'
        ),
        (
            'Szweda, Z., Gołaszewski, J., Ghosh, P., Lehner, P., & Konečný, P. (2023). Comparison of Standardized '
            'Methods for Determining the Diffusion Coefficient of Chloride in Concrete with Thermodynamic Model of '
            'Migration. Materials, 16(2), 637. DOI: 10.3390/ma16020637.'
        ),
        (
            'Xu, Q., Liu, B., Dai, L., Yao, M., & Pang, X. (2024). Factors Influencing Chloride Ion Diffusion in '
            'Reinforced Concrete Structures. Materials, 17(13), 3296. DOI: 10.3390/ma17133296.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations '
            'and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), '
            '882–898. DOI: 10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Time-integrated versus instantaneous '
        'plug-in chloride concentration profiles across concrete depth x (0 to 100 mm) beside cover-depth benchmarks">\n'
        '            <line x1="48" y1="180" x2="352" y2="180" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <line x1="48" y1="30" x2="48" y2="180" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <text x="52" y="21" font-size="10.2" font-weight="600" fill="currentColor">Chloride Profile C(x, Δt) Across Depth 0–100 mm</text>\n'
        '            <line x1="200" y1="30" x2="200" y2="180" stroke="currentColor" stroke-opacity="0.28" stroke-dasharray="3,3"/>\n'
        '            <text x="204" y="41" font-size="8.2" fill="currentColor">Cover x_c = 50 mm</text>\n'
        '            <line x1="48" y1="105.0" x2="352" y2="105.0" stroke="var(--tp-minium)" stroke-width="1.3" stroke-dasharray="5,3"/>\n'
        '            <text x="252" y="100" font-size="8.0" fill="var(--tp-minium)">Assumed marker 0.40%</text>\n'
        '            <path id="tp-e17-int-curve" data-custom-curve="1" d="M 48.0 30.0 L 78.4 44.0 L 108.8 57.8 L 139.2 71.1 L 169.6 83.9 L 200.0 95.9 L 230.4 106.9 L 260.8 117.0 L 291.2 126.1 L 321.6 134.0 L 352.0 141.0" fill="none" stroke="var(--tp-prussian)" stroke-width="2.5" vector-effect="non-scaling-stroke"/>\n'
        '            <path id="tp-e17-plug-curve" data-custom-curve="1" d="M 48.0 30.0 L 78.4 46.6 L 108.8 62.9 L 139.2 78.5 L 169.6 93.1 L 200.0 106.4 L 230.4 118.3 L 260.8 128.8 L 291.2 137.8 L 321.6 145.3 L 352.0 151.4" fill="none" stroke="var(--tp-sienna)" stroke-width="1.9" stroke-dasharray="4,3" vector-effect="non-scaling-stroke"/>\n'
        '            <circle id="tp-svg-eng-point" cx="200" cy="96" r="5.6" fill="var(--tp-verdigris)"/>\n'
        '            <circle id="tp-e17-plug-point" cx="200" cy="106" r="4.4" fill="var(--tp-sienna)"/>\n'
        '            <text x="54" y="193" font-size="8.2" fill="var(--tp-prussian)">Solid: Integrated τ_int(t) · Dashed: Plug-In D(t)Δt</text>\n'
        '            <line x1="372" y1="24" x2="372" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="386" y="21" font-size="10.2" font-weight="600" fill="currentColor">50 mm Cover Comparison (Model Values)</text>\n'
        '            <rect id="tp-e17-int-bar" x="404" y="100" width="54" height="76" rx="2" fill="var(--tp-prussian)" fill-opacity="0.30" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <rect id="tp-e17-plug-bar" x="492" y="109" width="54" height="67" rx="2" fill="var(--tp-sienna)" fill-opacity="0.28" stroke="var(--tp-sienna)" stroke-width="1.6"/>\n'
        '            <rect id="tp-e17-plat-bar" x="580" y="99" width="54" height="77" rx="2" fill="var(--tp-verdigris)" fill-opacity="0.26" stroke="var(--tp-verdigris)" stroke-width="1.6"/>\n'
        '            <text id="tp-e17-int-lbl" x="431" y="94" text-anchor="middle" font-size="8.8" fill="var(--tp-prussian)">0.449%</text>\n'
        '            <text id="tp-e17-plug-lbl" x="519" y="103" text-anchor="middle" font-size="8.8" fill="var(--tp-sienna)">0.393%</text>\n'
        '            <text id="tp-e17-plat-lbl" x="607" y="93" text-anchor="middle" font-size="8.8" fill="var(--tp-verdigris)">0.456%</text>\n'
        '            <text x="431" y="190" text-anchor="middle" font-size="8.3" fill="currentColor">C_int</text>\n'
        '            <text x="519" y="190" text-anchor="middle" font-size="8.3" fill="currentColor">C_plug</text>\n'
        '            <text x="607" y="190" text-anchor="middle" font-size="8.3" fill="currentColor">25y Plat.</text>\n'
        '            <text id="tp-e17-status-lbl" x="48" y="209" font-size="9.3" fill="var(--tp-verdigris)">m = 0.30 · Δt = 50.0 yr · C_int = 0.449% vs. Plug-In 0.393% · Not a design method</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Diagram-only folio: no photographic plate. Left panel plots time-integrated versus instantaneous plug-in '
        'chloride concentration profiles across 0 to 100 mm concrete depth; right panel compares 50 mm cover '
        'concentrations with a 25-year hydration plateau.'
    ),
    'caption': (
        'Folio E.17 has no studio plate. Its figure plots the time-integrated, instantaneous plug-in, and 25-year '
        'plateau chloride profiles recomputed from the offline verifier.'
    ),
}

DISPATCH = {
    'kicker': 'CONCRETE DURABILITY DISPATCH · TANG LUPING & GULIKERS 2007 · SZWEDA 2023 · XU 2024',
    'headline': 'Integrating Decaying Diffusivity Restores Early Chloride Ingress Missed by Instantaneous Shortcuts',
    'body': (
        'At assumed 50 mm cover, m = 0.30, and Δt = 50 yr, integrating D(s) gives C_int = 0.4487% (matching a '
        'Rannacher–Crank–Nicolson PDE solve of 0.44873% and crossing an assumed 0.40% marker at 32.57 yr), whereas '
        'plug-in D(t) Δt gives 0.3926% and 53.26 yr. An explanation of a simplified model, not a design method.'
    ),
}

META_3D = (
    'Time-Transformed Chloride Ingress & Aging Integral Surface',
    'X: Aging Exponent m · Z: Marine Exposure Duration Δt (yr) · Y: Cover Chloride C_int(x_c, Δt)',
)

ES_TRANSLATION = {
    'act1_title_es': 'Acto I — La sal del mar que avanza hacia el acero',
    'title_es': (
        'Difusión de cloruros en concreto marino: ingreso fickiano transformado en el tiempo, la trampa del exponente '
        'de envejecimiento y la dispersión de umbrales'
    ),
    'subtitle_es': (
        'Continuación de E.01, E.09, E.15 y E.16 con una explicación de cómo la difusión integrada en el tiempo '
        'difiere de los atajos instantáneos de envejecimiento, cotejada con diferencias finitas mientras los límites '
        'reales de durabilidad permanecen abiertos.'
    ),
    'why_es': (
        'Como el agua caliente que cruza un filtro de café recién puesto antes de que los finos cierren el papel, la '
        'sal marina penetra más rápido cuando el concreto es joven que décadas después.'
    ),
    'bridge_es': (
        'Continúa E.01, E.09, E.15 y E.16: una explicación de un modelo simplificado, no es un método de diseño.'
    ),
    'plain_es': (
        'En palabras sencillas, el concreto joven deja pasar la sal marina disuelta con relativa rapidez por sus '
        'poros llenos de agua en los primeros años. El agua salada humedece la superficie exterior y avanza hacia las '
        'varillas de acero. Con el paso de las décadas el cemento sigue hidratándose, estrecha esos poros y frena el '
        'avance. Un atajo común multiplica la baja velocidad a cincuenta años por todo el tiempo de exposición. Ese '
        'cálculo olvida la sal que entró temprano. Sumar la velocidad cambiante año tras año muestra más sal junto al '
        'acero que ese atajo. Aun así, las pruebas de laboratorio dispersan sus cifras, las grietas abren rutas '
        'rápidas y la corrosión inicia a distintos niveles. Esta página es una explicación de un modelo simplificado, '
        'no es un método de diseño, y ninguno de sus números debe usarse en una estructura real.'
    ),
    'deep_es': (
        'Los artículos de 1972 a 2009—Collepardi et al. (1972, DOI 10.1111/j.1151-2916.1972.tb13424.x), Mangat y '
        'Molloy (1994, DOI 10.1007/BF02473426), Thomas y Bamforth (1999, DOI 10.1016/S0008-8846(98)00192-6), Tang '
        'Luping y Gulikers (2007, DOI 10.1016/j.cemconres.2007.01.006) y Angst et al. (2009, DOI '
        '10.1016/j.cemconres.2009.08.006)—se citan aquí solo por su tema bibliográfico, mientras Szweda et al. (2023, '
        'DOI 10.3390/ma16020637) y Xu et al. (2024, DOI 10.3390/ma17133296) se citan por sus resúmenes abiertos en '
        'Europe PMC. En el modelo semi-infinito propio de este folio, ∂C/∂t = D(t) ∂²C/∂x² con t_0 = 28.0 d (0.07666 '
        'años, 1 año = 365.25 d), D_0 = 10.0 × 10⁻¹² m²/s = 315.576 mm²/año, recubrimiento x_c = 50.0 mm, C_0 = '
        '0.05% y C_s = 0.80%, la integral τ_int(t) = [D_0 t_0^m / (1 − m)] (t^(1−m) − t_0^(1−m)) con m = 0.30 y '
        'Δt = 50.0 años (t = 50.0767 años) entrega τ_int = 3,194.83 mm² y C_int = 0.4487% (cruzando el marcador '
        'supuesto de 0.40% en Δt_int* = 32.57 años y coincidiendo con diferencias finitas Rannacher–Crank–Nicolson en '
        '0.44873%). El atajo instantáneo τ_plug = D(t) Δt = 2,257.12 mm² subestima C_plug = 0.3926% y alarga el '
        'cruce a 53.26 años (1.635×; a m = 0.50, 729.07 frente a 189.72 años, 3.843×), mientras fijar una meseta de '
        'hidratación en t_plat = 25.0 años eleva la concentración a 0.4558% en 50 años y a 0.5386% en 100 años. '
        'Szweda et al. (2023) reportan dispersiones de 2.8, 3.8 y 3.5 veces en pruebas estándar (ASTM C1202-97, NT '
        'BUILD 492 y NT BUILD 443) en veinte mezclas, Xu et al. (2024) resumen el efecto de grietas y ciclos '
        'húmedo-seco, y esta página es una explicación, no es un método de diseño, por lo que ninguno de sus números '
        'debe usarse en una estructura real.'
    ),
 'act1_dropcap_es': 'En 1972, Mario Collepardi y dos colegas publicaron un estudio sobre la penetración de iones de cloruro en pastas de cemento y concretos, el proceso por el que la sal disuelta puede avanzar hacia las barras de acero embebidas. El rocío marino no deja huellas tempranas en la pila de un puente costero mientras la sal migra a través de cincuenta milímetros de recubrimiento de concreto. Mientras tanto, la pasta de cemento sigue hidratándose durante años después del colado, estrechando sus poros capilares y ralentizando la difusión a medida que el material madura. Plantear una estimación de varias décadas crea una trampa matemática silenciosa cada vez que esa tasa de difusión disminuye con el tiempo. Multiplicar una tasa lenta de cincuenta años por cincuenta años de exposición ignora la entrada de sal más rápida que ocurrió cuando el concreto era joven. Integrar la tasa cambiante a través del tiempo elimina ese atajo; sin embargo, las grietas, la dispersión de las pruebas y el inicio variable de la corrosión siguen resistiéndose a cualquier curva única. Esta página es la explicación de un modelo simplificado, no un método de diseño, y ninguno de sus números puede usarse en una estructura real.',
 'act1_body_es': 'El modelado del ingreso de cloruro disuelto en concreto reforzado creció a través de una bibliografía clara durante cinco décadas: Mario Collepardi, Aldo Marcialis y Renato Turriziani (1972, Journal of the American Ceramic Society, DOI 10.1111/j.1151-2916.1972.tb13424.x) examinaron la penetración de iones de cloruro en pastas de cemento y concretos; Pritpal Mangat y B. T. Molloy (1994, Materials and Structures, DOI 10.1007/BF02473426) abordaron la predicción de la concentración de cloruro a largo plazo en el concreto; Michael Thomas y Phil Bamforth (1999, Cement and Concrete Research, DOI 10.1016/S0008-8846(98)00192-6; Scite index checked 2026-11-30: 692 citing publications, with 6 supporting, 239 mentioning, and 1 contrasting classified citation statement [observed: Scite ML citation classification, accessed 2026-11-30]) modelaron la difusión de cloruro en concreto con ceniza volante y escoria; Tang Luping y Joost Gulikers (2007, Cement and Concrete Research, DOI 10.1016/j.cemconres.2007.01.006) analizaron las matemáticas de los coeficientes de difusión aparente de cloruro dependientes del tiempo; y Ueli Angst, Bernhard Elsener, Claus Kenneth Larsen y Øystein Vennesland (2009, Cement and Concrete Research, DOI 10.1016/j.cemconres.2009.08.006; Scite index checked 2026-11-30: 1,489 citing publications, with 7 supporting, 587 mentioning, and 2 contrasting classified statements [observed: Scite ML citation classification, accessed 2026-11-30]) revisaron el contenido crítico de cloruro en concreto reforzado. Debido a que esta ejecución leyó los registros bibliográficos y los recuentos de Scite para esos artículos de 1972–2009, junto con los resúmenes de acceso abierto de Europe PMC de Zofia Szweda et al. (2023, DOI 10.3390/ma16020637) y Qiulang Xu et al. (2024, DOI 10.3390/ma17133296) en lugar de los textos completos por suscripción, cada artículo se cita estrictamente por su tema o por lo que indica su resumen; la derivación de la transformación temporal, el resolvedor de diferencias finitas y cada punto de referencia numérico a continuación pertenecen al modelo simplificado de este folio.',
 'act1_stakes_es': 'Confundir una tasa de difusión instantánea a la edad de inspección con una tasa de difusión promedio en el tiempo a lo largo de toda la ventana de exposición subestima el transporte acumulado de sal cada vez que la difusividad decae con la edad. En nuestra configuración de referencia ilustrativa —humectación inicial a los veintiocho días de edad del concreto (0.07666 yr), difusividad asumida a los veintiocho días de 315.576 milímetros cuadrados por año, recubrimiento de barra de 50.0 mm, cloruro de fondo de 0.05%, cloruro superficial de 0.80%, exponente de envejecimiento de 0.30 y 50.0 años de exposición marina— integrar la difusividad a través del tiempo da 3,194.83 milímetros cuadrados de difusión acumulada y 0.4487% de cloruro en el recubrimiento (lo que coincide con nuestra resolución independiente de diferencias finitas de Crank–Nicolson de 0.44873%), cruzando un marcador de comparación asumido del 0.40% a los 32.57 años. Multiplicar la difusividad instantánea de cincuenta años directamente por cincuenta años reduce la difusión acumulada a 2,257.12 milímetros cuadrados, baja la concentración predicha del recubrimiento a los cincuenta años al 0.3926% (por debajo del 0.40%) y extiende el tiempo de cruce modelado a 53.26 años; más de veinte años después por omitir una sola integral.',
 'pullquote_es': '"Multiplicar una tasa de difusión de cincuenta años por cincuenta años olvida cada ion que cruzó mientras el concreto era joven; integrar a través del tiempo recupera veinte años perdidos en la misma curva del modelo"',
 'act2_analogy_es': 'Fíjate cómo el agua caliente gotea a través de un filtro de café de papel lleno de molienda fina. Durante los primeros diez segundos, el líquido corre rápidamente hacia la jarra de abajo porque los canales entre las partículas frescas están totalmente abiertos. A medida que el sedimento fino se asienta en el tejido del papel, el goteo se reduce a un hilo vacilante para el tercer minuto. Si alguien midiera solo ese goteo lento del tercer minuto y lo multiplicara por tres minutos, pensaría que la jarra está medio vacía cuando el café caliente ya estaría casi al borde. Aquí es donde termina esta analogía de cocina: el café gotea hacia abajo por gravedad durante minutos a través de fibras de celulosa, mientras que los iones de cloruro se desplazan hacia adentro mediante movimiento térmico aleatorio a lo largo de gradientes de concentración a través de poros de cemento a escala nanométrica durante décadas.',
 'act2_plain_primer_es': 'Prueba ambos deslizadores juntos aquí abajo. Comparan la difusión integrada en el tiempo frente al atajo instantáneo a una profundidad de barra de cincuenta milímetros. El Exponente de Envejecimiento va primero, y va desde cero para un concreto que no cambia hasta sesenta y cinco centésimas cuando la pasta en hidratación refina sus poros drásticamente con el tiempo. Le sigue la Duración de la Exposición Marina, que abarca de cinco a cien años después de un inicio de curado de veintiocho días. La Lectura uno compara el porcentaje de cloruro integrado a la profundidad del recubrimiento frente al atajo instantáneo y una meseta de hidratación de veinticinco años, mientras que la Lectura dos informa cuántos años tarda cada curva en cruzar un marcador asumido de cuatro décimas de porcentaje. Revisa las Lecturas tres y cuatro para ver la relación de difusión acumulada y el estado del marcador.',
 'act2_intuition_es': 'Pasa de la intuición física a la ecuación diferencial parcial 1D que rige el proceso en un semiespacio semiinfinito x ≥ 0. Sea C(x, t) la concentración de cloruros (expresada aquí como un porcentaje en masa ilustrativo del ligante) a una profundidad x y a una edad del concreto t medida desde el colado, con una concentración inicial uniforme de fondo C(x, t_0) = C_0 = 0.05% a la edad del primer humedecimiento t_0 = 28.0 d = 28.0 / 365.25 yr ≈ 0.07666 yr (usando 1 yr = 365.25 d = 31,557,600 s) y una concentración superficial mantenida C(0, t) = C_s = 0.80% para t > t_0. Cuando la difusividad espacialmente uniforme depende únicamente de la edad del concreto, ∂C/∂t = D(t) ∂²C/∂x² se transforma, con un tiempo reescalado τ_int(t) = ∫_{t_0}^t D(s) ds, en la ecuación de calor de coeficiente constante ∂C/∂τ_int = ∂²C/∂x². La variable de similitud η = x / (2 √τ_int(t)) produce entonces C_int(x, Δt) = C_0 + (C_s − C_0) erfc(x / [2 √τ_int(t)]) a lo largo de la duración de la exposición Δt = t − t_0. Para un envejecimiento según ley de potencia D(s) = D_0 (t_0 / s)^m con 0 < m < 1 y una difusividad de referencia asumida D_0 = 10.0 × 10⁻¹² m²/s = 315.576 mm²/yr, la integración sobre s ∈ [t_0, t_0 + Δt] da como resultado τ_int(t) = [D_0 t_0^m / (1 − m)] (t^(1−m) − t_0^(1−m)), lo que se reduce suavemente a D_0 Δt cuando m → 0.',
 'act2_deepening_es': 'Contrasta τ_int(t) con la expresión de sustitución instantánea τ_plug(t) = D(t) Δt = D_0 (t_0 / t)^m (t − t_0), formada al insertar D(t) directamente en la fórmula de difusividad constante erfc(x / [2 √(D Δt)]). Al dividir ambas, se obtiene τ_plug(t) / τ_int(t) = (1 − m)(1 − t_0 / t) / (1 − (t_0 / t)^(1−m)), la cual converge hacia 1 − m cuando t ≫ t_0. En nuestro punto de referencia (x_c = 50.0 mm, m = 0.30, Δt = 50.0 yr, t = 50.0767 yr), τ_int = 3,194.83 mm², mientras que τ_plug = 2,257.12 mm² (relación 0.7065, cercana a 1 − m = 0.7000), resultando en C_int = 0.4487% frente a C_plug = 0.3926%. Al invertir erfc(η*) = (C_ref − C_0) / (C_s − C_0) = 0.35 / 0.75 para un marcador asumido C_ref = 0.40%, se obtiene η* = 0.514712 y la difusión acumulada requerida τ* = (x_c / [2 η*])² = 2,359.12 mm². Debido a que el tiempo entra en τ como t^(1−m), omitir 1 / (1 − m) infla la edad resuelta asintóticamente por un factor de (1 / (1 − m))^(1/(1−m)): para m = 0.30, Δt_int* = 32.57 yr frente a Δt_plug* = 53.26 yr (1.635×); para m = 0.35, 46.41 yr frente a 88.08 yr (1.898×); y para m = 0.50, 189.72 yr frente a 729.07 yr (3.843×). Además, si la hidratación del cemento deja de refinar los poros a una edad del concreto t_plat = 25.0 yr, de modo que D(s) permanezca constante en D(t_plat) a partir de entonces, la integración por tramos τ_plat(t) = τ_int(t_plat) + D(t_plat)(t − t_plat) eleva el cloruro modelado en el recubrimiento para m = 0.30 de 0.4487% a 0.4558% a los 50.0 yr, y de 0.5182% a 0.5386% a los 100.0 yr.',
 'act4_human_ai_es': 'Verificar una transformación de forma cerrada con un segundo método numérico independiente evita errores de cálculo ocultos. En skills/engineering/e17/verify_e17_chloride_diffusion.py, un solucionador de diferencias finitas puro basado en la librería estándar integra ∂C/∂t = D(t) ∂²C/∂x² directamente en una malla de 1.0 mm que se extiende más allá de 11 √(D_0 Δt) (hasta 2,000 mm) sin realizar llamadas a erfc o τ_int. Cuatro pasos de inicio de Rannacher con Euler hacia atrás amortiguan las oscilaciones iniciales del paso de frontera en x = 0, antes de que 500 soluciones tridiagonales de Crank–Nicolson con espaciado logarítmico avancen hasta la edad de inspección, coincidiendo con C_int(50.0 mm, 50.0 yr) hasta el quinto decimal (0.63377% para m = 0.00, 0.44873% para m = 0.30, 0.27879% para m = 0.50, y 0.45577% con la meseta de 25.0 años), mientras rechaza tres defectos implantados (sustitución ingenua de D(t) Δt, omisión del envejecimiento m = 0 y meseta no integrada).',
 'act4_deepening_es': 'Incluso con la integración temporal verificada, predecir la corrosión inducida por cloruros en concreto marino sigue siendo un problema de multifísica abierto (la hipótesis de Nivel T1–T2 queda refutada fuera de una pasta saturada sin grietas idealizada). Primero, las difusividades de entrada dependen fuertemente del protocolo de prueba: Szweda, Gołaszewski, Ghosh, Lehner y Konečný (2023, Materials 16(2), 637, DOI 10.3390/ma16020637, resumen de acceso abierto) compararon métodos de prueba de cloruros estandarizados (ASTM C1202, NT BUILD 443, NT BUILD 492, ASTM C1556) frente a un modelo de migración termodinámica en veinte mezclas de concreto con verificación de difusión natural a largo plazo, reportando una dispersión de 2.8 veces para ASTM C1202-97, 3.8 veces para NT BUILD 492 y 3.5 veces para NT BUILD 443 en relación con el modelo de migración termodinámica. Segundo, el transporte en campo viola la difusión isotérmica 1D: Xu, Liu, Dai, Yao y Pang (2024, Materials 17(13), 3296, DOI 10.3390/ma17133296, resumen de acceso abierto) resumen cómo una mayor relación agua-ligante, grietas más anchas, mayor temperatura y humedad relativa, y los ciclos de secado y humedecimiento aceleran la difusión de cloruros, mientras que los aditivos la reducen. Tercero, como plantean Angst et al. (2009, DOI 10.1016/j.cemconres.2009.08.006), ningún umbral crítico de cloruro único rige la despasivación del acero a través de diversas interfaces. Por lo tanto, este documento es la explicación de un modelo simplificado, no un método de diseño, y ninguno de sus números puede utilizarse en una estructura real.',
 'disc_body_es': 'Para un recubrimiento asumido de 50 mm, m = 0.30 y Δt = 50 yr, la integración de D(s) da C_int = 0.4487% (coincidiendo con una solución de la PDE de Rannacher–Crank–Nicolson de 0.44873% y cruzando un marcador asumido del 0.40% a los 32.57 yr), mientras que la sustitución de D(t) Δt da 0.3926% y 53.26 yr. Esta es la explicación de un modelo simplificado, no un método de diseño.',
 'steps_es': [
     'Etapa 1 (Difusión Fickiana Semiinfinita y Reducción de Escala Temporal): Collepardi, Marcialis y Turriziani (1972, DOI 10.1111/j.1151-2916.1972.tb13424.x) plantearon la penetración de cloruros en pastas de cemento y concretos, seguido por el modelado de concentración a largo plazo en Mangat y Molloy (1994, DOI 10.1007/BF02473426) y el modelado de difusión de cenizas volantes y escoria en Thomas y Bamforth (1999, DOI 10.1016/S0008-8846(98)00192-6). En la formulación semiinfinita 1D de nuestro documento ∂C/∂t = D(t) ∂²C/∂x² para x ≥ 0, para concreto expuesto a una edad t_0 = 28.0 d (0.07666 yr, 1 yr = 365.25 d) con un D_0 asumido = 10.0 × 10⁻¹² m²/s = 315.576 mm²/yr, la definición de la edad de difusión acumulada τ_int(t) = ∫_{t_0}^t D(s) ds reduce la ecuación a ∂C/∂τ = ∂²C/∂x² con un perfil de forma cerrada C_int(x, Δt) = C_0 + (C_s − C_0) erfc(x / [2 √τ_int(t)]).',
     'Etapa 2 (Ley de Envejecimiento Integrada vs. el Atajo de Sustitución Instantánea): Tang Luping y Gulikers (2007, DOI 10.1016/j.cemconres.2007.01.006) examinaron las matemáticas de los coeficientes de difusión aparente de cloruros dependientes del tiempo en el concreto. Integrar D(s) = D_0 (t_0 / s)^m desde t_0 hasta t = t_0 + Δt da τ_int(t) = [D_0 t_0^m / (1 − m)] (t^(1−m) − t_0^(1−m)) para 0 < m < 1, mientras que sustituir el D(t) instantáneo en D(t) Δt da τ_plug(t) = D_0 (t_0 / t)^m Δt, omitiendo 1 / (1 − m), por lo que τ_plug / τ_int se aproxima a 1 − m para valores grandes de t / t_0. Para un recubrimiento asumido x_c = 50.0 mm, C_0 = 0.05%, C_s = 0.80%, m = 0.30 y Δt = 50.0 yr (t = 50.0767 yr), τ_int = 3,194.83 mm² produce C_int = 0.4487% (cruzando el marcador de comparación asumido C_ref = 0.40% a los Δt_int* = 32.57 yr), mientras que τ_plug = 2,257.12 mm² produce C_plug = 0.3926% (retrasando el cruce modelado del 0.40% a Δt_plug* = 53.26 yr, 1.635× más tiempo).',
     'Etapa 3 (Verificación Independiente de la PDE de Rannacher–Crank–Nicolson y Meseta de Hidratación): Sin llamar a erfc o τ_int, skills/engineering/e17/verify_e17_chloride_diffusion.py integra ∂C/∂t = D(t) ∂²C/∂x² directamente en una malla espacial de 1.0 mm hasta L_max ≥ 11 √(D_0 Δt) utilizando cuatro pasos de inicio de Rannacher con Euler hacia atrás y 500 soluciones tridiagonales de Crank–Nicolson con espaciado logarítmico, coincidiendo con C_int(50.0 mm, 50.0 yr) en 0.44873% vs. 0.44873% (y 0.63377% para m = 0.00, 0.27879% para m = 0.50). Detener el decaimiento de la hidratación a una edad del concreto t_plat = 25.0 yr mediante la τ_plat(t) por tramos = τ_int(t_plat) + D(t_plat)(t − t_plat) eleva el cloruro en el recubrimiento modelado a 50 años a 0.4558% (FD 0.45577%) y el cloruro a 100 años de 0.5182% a 0.5386%.',
     'Etapa 4 (Preguntas Abiertas de Durabilidad, Hipótesis de Nivel T1–T2 y Condiciones de Refutación): Hipótesis (Nivel T1–T2): en concreto sin grietas, isotérmico y permanentemente saturado, regido por un decaimiento de difusividad según ley de potencia D(s) = D_0 (t_0 / s)^m, el transporte difusivo acumulado sigue a τ_int(t) en lugar de D(t) Δt, y omitir el factor integral 1 / (1 − m) sobreestima el tiempo para alcanzar cualquier marcador de concentración fijo por un factor que excede (1 / (1 − m))^(1/(1−m)) − ε en exposiciones largas. Tres realidades físicas documentadas refutan el uso de esta curva 1D como predictor de vida útil: (1) Szweda et al. (2023, DOI 10.3390/ma16020637, resumen de acceso abierto) reportan una dispersión de las pruebas de 2.8 veces (ASTM C1202-97), 3.8 veces (NT BUILD 492) y 3.5 veces (NT BUILD 443) en veinte mezclas de concreto en relación con un modelo de migración termodinámica; (2) Xu et al. (2024, DOI 10.3390/ma17133296, resumen de acceso abierto) resumen cómo el ancho de la grieta, los ciclos de secado y humedecimiento, la temperatura, la humedad, la relación agua-ligante y los aditivos alteran la difusión de cloruros; y (3) el contenido crítico de cloruro en concreto armado (revisado por Angst et al. 2009, DOI 10.1016/j.cemconres.2009.08.006) se resiste a cualquier umbral fijo único.',
 ],
 'rules_es': [
     'Esta es una explicación de un modelo matemático de difusión 1D simplificado, no un método de diseño estructural o de durabilidad; ninguno de sus números puede utilizarse en una estructura real.',
     'Distingue la edad del concreto t = t_0 + Δt de la duración de la exposición Δt, impón 0 <= m < 1 y valores positivos para t_0, D_0, x_c y Δt, y convierte D_0 de m^2/s a mm^2/yr explícitamente usando 31,557,600 s por año juliano de 365.25 días.',
     'Integra la difusividad dependiente del tiempo D(s) = D_0 (t_0 / s)^m a lo largo de [t_0, t_0 + Δt] como τ_int(t) = [D_0 t_0^m / (1 - m)] (t^(1-m) - t_0^(1-m)) para m > 0, en lugar de sustituir el D(t) * Δt instantáneo, e integra cualquier meseta de detención de la hidratación t_plat por tramos.',
     'Verifica las evaluaciones de erfc de forma cerrada frente a un solucionador de PDE de diferencias finitas independiente con pasos de inicio de Rannacher con Euler hacia atrás y una longitud de dominio de campo lejano L_max >= 10 sqrt(D_0 Δt).',
     'Trata cualquier concentración de comparación C_ref como un marcador de curva ilustrativo en lugar de un umbral de despasivación fijo, considerando la dispersión del método de prueba (Szweda et al. 2023), el agrietamiento y los ciclos de secado y humedecimiento (Xu et al. 2024), y la variabilidad del umbral (Angst et al. 2009).',
 ],
 'walkthrough_es': [
     'Experimento 1 (Línea base sin envejecimiento vs. Envejecimiento de referencia a Δt = 50.0 yr): Empieza en m = 0.30 y Δt = 50.0 yr, donde el C_int integrado = 0.449% se sitúa por encima del marcador asumido del 0.40% (Δt_int* = 32.6 yr), mientras que el C_plug de sustitución = 0.393% se sitúa por debajo (Δt_plug* = 53.3 yr, 1.64×). Arrastra el Exponente de Envejecimiento hacia abajo hasta m = 0.00: τ_plug / τ_int se convierte en 1.000, ambas curvas se fusionan en 0.634% y Δt_int* cae a 7.5 yr.',
     'Experimento 2 (Exponente de decaimiento más pronunciado, similar a cenizas volantes/escoria m = 0.50): Arrastra el Exponente de Envejecimiento hacia arriba hasta m = 0.50 con Δt = 50.0 yr. La difusión acumulada τ_int cae a 1,188 mm², mientras que τ_plug baja a 617 mm² (relación 0.520): C_int = 0.279% frente a C_plug = 0.166%, y el tiempo de cruce por sustitución se extiende a 729.1 yr frente a los 189.7 yr integrados (3.84×).',
     'Experimento 3 (Barrido de exposición de 20.0 yr a 100.0 yr y meseta de 25 años): Regresa m a 0.30 y varía la Duración de Exposición Marina desde 20.0 yr (antes de la meseta de 25 años, por lo que C_int = C_plat = 0.340% vs. C_plug = 0.279%) hasta 100.0 yr, observando cómo C_int alcanza el 0.518% mientras que la curva de la meseta de 25 años sube al 0.539%.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Filtro que se cierra vs. Atajo de tasa tardía',
     'analogy_sub': 'El transporte rápido en los poros al inicio acumula sal antes de que décadas de hidratación estrechen las vías',
     'force_a_title': 'Exponente de Envejecimiento',
     'force_a_sub': 'Un refinamiento de poros más pronunciado ralentiza el transporte tardío, pero amplía la brecha frente a los atajos de sustitución',
     'force_b_title': 'Duración de la Exposición Marina',
     'force_b_sub': 'Décadas de humedecimiento costero empujan el frente de difusión más profundamente hacia la barra de cincuenta milímetros',
     'threshold_title': 'Marcador de Referencia Asumido y Brecha Integral',
     'threshold_pass': 'La τ_int integrada en el tiempo captura el ingreso temprano y coincide con la solución de la PDE por diferencias finitas',
     'threshold_fail': 'El D(t) Δt instantáneo omite 1/(1 − m) y subestima la sal en el recubrimiento para cualquier m positivo',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL E.17-A · EDAD DEL CONCRETO t VS. DURACIÓN DE LA EXPOSICIÓN Δt Y CONTINUIDAD DE LA MESETA POR TRAMOS',
     'body': 'En ∂C/∂t = D(t) ∂²C/∂x², s denota la edad del concreto medida desde el colado, por lo que el primer humedecimiento a t_0 = 28.0 d (0.07666 yr) seguido de una exposición Δt = 50.0 yr sitúa la inspección a una edad del concreto t = t_0 + Δt = 50.0767 yr (evaluar en t = 50.0 yr en su lugar desplaza ligeramente C_int de 0.4487% a 0.4486%). Asimismo, cuando el envejecimiento por hidratación se detiene a una edad del concreto t_plat = 25.0 yr, la difusión acumulada debe integrarse por tramos como τ_plat(t) = τ_int(t_plat) + D(t_plat)(t − t_plat); multiplicar D(t_plat) por la exposición total Δt elimina la integral más rápida de la edad temprana y falla en la verificación de meseta incorrecta de nuestro solucionador.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL E.17-B · INICIO DE RANNACHER PARA VERIFICACIONES DE CRANK–NICOLSON CON FRONTERA DE SALTO',
     'body': 'Imponer un salto escalonado de C_0 = 0.05% dentro de x > 0 a C_s = 0.80% en x = 0 a t = t_0+ excita modos de número de onda alto débilmente amortiguados en el método de Crank–Nicolson puro (θ = 0.5) cuando la difusividad temprana hace que la relación de Courant D Δt / Δx² sea grande. Preceder los 500 pasos de Crank–Nicolson con espaciado logarítmico con cuatro pasos de inicio de Rannacher con Euler hacia atrás (θ = 1.0) y colocar la frontera lejana más allá de 11 √(D_0 Δt) preserva 0.05% ≤ C ≤ 0.80% en todas partes y coincide con el perfil de erfc de forma cerrada con una precisión de 10⁻⁵ porcentaje en masa.',
 },
}
