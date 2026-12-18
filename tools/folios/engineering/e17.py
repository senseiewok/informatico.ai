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
        'kernels': 'Fickian Semi-Infinite Error Function · Kirchhoff Time-Integral τ_int · Rannacher–Crank–Nicolson PDE Check',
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
    'reading_time': '21 MIN READ',
    'word_count': '4,650 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '21 MIN READ',
    'word_count': '4,650 WORDS',
    'parent_folios': ['E.01', 'E.09', 'E.15', 'E.16'],
    'lineage_mode': 'CONTINUATION · Continues E.01 Porous Transport, E.09 Crack Mineralization, E.15 Concrete Fracture & E.16 Bridge Substructures',
    'scite': dict(_SCITE),
    'act1_title': 'Act I — Salt in the Pore Water, Quiet Cover, and an Integral Easy to Miss',
    'act1_dropcap': (
        'Mario Collepardi and his colleagues in Rome published a study on chloride ion penetration into cement pastes '
        'and concretes in 1972, framing how dissolved salt creeps inward toward embedded steel bars. Sea spray leaves '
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
        'concrete age alone, ∂C/∂t = D(t) ∂²C/∂x² transforms via Kirchhoff\'s cumulative diffusion age '
        'τ_int(t) = ∫_{t_0}^t D(s) ds into the constant-coefficient heat equation ∂C/∂τ_int = ∂²C/∂x². Similarity '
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
}
