#!/usr/bin/env python3
"""Folio E.02 (ENGINEERING): Herschel–Bulkley Yield-Stress Rheology: High-Performance Concrete Pumping & Tremie Placement."""
from __future__ import annotations

SLUG = 'e02'

PILLAR = 'engineering'

FOLIO = {'folio_id': 'E.02',
 'slug': 'e02',
 'pillar': 'engineering',
 'category_code': 'E',
 'title': 'Herschel–Bulkley Yield-Stress Rheology: High-Performance Concrete Pumping & Tremie '
          'Placement',
 'subtitle': "How Eugene Bingham's and Winslow Herschel and Ronald Bulkley's yield-stress rheology "
             'describes pipe pressure drops, central plug-flow cores, and the risk of line '
             'blockage when concrete is pumped. An explanation, not a design method.',
 'date_published': '2026-10-26',
 'date_redated': '2026-11-14',
 'current_edition': 'REV 1.4',
 'status_badge': 'CIVIL & CONSTRUCTION · REV 1.4',
 'primary_kernel': 'tools/folios/engineering/e02.py',
 'kernel_verdict': 'Not independently verified',
 'kernel_verdict_es': 'Sin verificación independiente',
 'governing_law': 'τ = τ_0 + K γ̇^n · r_p / R = τ_0 / τ_w · ΔP/L = 2τ_w/R',
 'governing_law_latex': r"\tau = \tau_0 + K \dot{\gamma}^n, \\ \frac{r_p}{R} = \frac{\tau_0}{\tau_w}, \quad \frac{\Delta P}{L} = \frac{2\tau_w}{R}",
 'colophon': {'identifier': 'E.02 · Concrete Yield Rheology · CSI 03 30 00',
              'kernels': 'τ = τ_0 + K γ̇^n · Herschel–Bulkley Plug Flow',
              'benchmarks': 'Model values: 125 mm pipe · τ_w = 75.0 Pa and r_p/R = 37.3% at '
                            'defaults',
              'bridge': 'Concrete Slickline ↔ Homogeneous Yield-Stress Pipe Flow'},
 'sliders': [{'label': 'Concrete Yield Stress (τ_0)',
              'min': 5.0,
              'max': 100.0,
              'step': 1.0,
              'value': 28.0,
              'unit': ' Pa'},
             {'label': 'Pumping Pressure Gradient (ΔP/L)',
              'min': 0.5,
              'max': 8.0,
              'step': 0.1,
              'value': 2.4,
              'unit': ' kPa/m'}],
 'steps': ['Stage 1 (Solid Arrest, τ_w ≤ τ_0): When wall shear stress stays at or below yield '
           'stress τ_0, the homogeneous pipe model remains at zero discharge.',
           'Stage 2 (Unsheared Plug Core, r ≤ r_p): For τ_w > τ_0, a central core of radius r_p / '
           'R = τ_0 / τ_w (23.3 mm at defaults) translates without internal shear.',
           'Stage 3 (Sheared Annulus, r_p < r ≤ R): Shear concentrates in the outer ring under '
           'assumed illustrative constants R = 62.5 mm, K = 8.5 Pa·sⁿ, and n = 0.65.',
           'Stage 4 (Superplasticizer & Wall-Layer Note): Polycarboxylate admixtures lower yield '
           'stress, and real pumped concrete forms a paste wall film not modeled here.'],
 'readouts': [{'label': 'Wall Shear Stress', 'value': '75.0 Pa'},
              {'label': 'Plug Core Radius Ratio', 'value': '37.3% (23.3 mm)'},
              {'label': 'Discharge Output',
               'value': '6.6 m³/hr (8.6 yd³/hr) · model, K = 8.5 Pa·sⁿ, n = 0.65'},
              {'label': 'Pumping State', 'value': 'MOBILIZED IN THE MODEL (τ_w > τ_0)'}],
 'spec_plate': {'division': 'CSI MASTERFORMAT 03 30 00 / ACI 304.2R',
                'title': 'High-Performance Concrete Slickline Pumping & Tremie Placement',
                'body': 'Illustration only, not a tested mix or design method: a '
                        'self-consolidating concrete example (650 mm ASTM C1611 slump-flow figure, '
                        '125 mm steel pipe, polycarboxylate dispersant). None of these numbers may '
                        'be used on a real structure.',
                'meta': 'Illustration · ACI 304.2R-17 named for context; no field data or '
                        'telemetry stand behind this plate'},
 'sidenote_1': {'kicker': 'SIDENOTE E.02-A · HERSCHEL–BULKLEY (n ≠ 1) VS. BUCKINGHAM–REINER (n = '
                          '1)',
                'body': 'Buckingham–Reiner pipe flow applies when n = 1 (Bingham plastic). At '
                        'assumed n = 0.65, this page evaluates the closed-form Herschel–Bulkley '
                        'integral (DOI 10.1061/(ASCE)0733-9429(1998)124:5(522)) and omits the '
                        'paste-rich wall layer.'},
 'sidenote_2': {'kicker': 'SIDENOTE E.02-B · SPECIFICATION PLATE · CSI 03 30 00 / ACI 304.2R',
                'body': 'Illustrative pumping inputs (650 mm slump-flow figure, 125 mm pipe), not '
                        'a mix specification or field pumping rule.'},
 'skill': {'filename': 'herschel-bulkley-yield-rheology-SKILL.md',
           'name': 'herschel-bulkley-yield-rheology',
           'description': 'AI-agnostic civil and non-Newtonian fluid mechanics guide for '
                          'Herschel-Bulkley and Bingham pipe rheology and plug-flow kinematics '
                          '(r_p/R = tau_0/tau_w). Explanation, not a design method; none of its '
                          'numbers may be used on a real structure.',
           'rules': ["Explanation, not a design method: none of this folio's assumed numbers (R = "
                     '62.5 mm, K = 8.5 Pa*s^n, n = 0.65, tau_0 = 28.0 Pa, DeltaP/L = 2.40 kPa/m, Q '
                     '= 6.6 m^3/hr, or 650 mm slump flow) may be used on a real structure.',
                     'Yield mobilization & plug core: flow in the homogeneous pipe model requires '
                     'tau_w = (DeltaP * R)/(2L) > tau_0 (lockup at DeltaP/L <= 0.896 kPa/m for '
                     'tau_0 = 28.0 Pa), with unsheared plug ratio r_p / R = tau_0 / tau_w.',
                     'Herschel-Bulkley vs. Buckingham-Reiner integral: integrate ((tau(r) - '
                     'tau_0)/K)^(1/n) across r_p < r <= R (Chilton & Stainsby 1998, DOI '
                     '10.1061/(ASCE)0733-9429(1998)124:5(522)), which reduces at n = 1 to '
                     'Q = (pi R^3 tau_w / (4 K)) [1 - (4/3)(r_p/R) + (1/3)(r_p/R)^4] and omits '
                     "concrete's wall lubrication layer."]},
 'revisions': [{'edition': 'REV 1.4',
                'date': '2026-11-14',
                'summary': 'REV 1.4 (Redated 2026-11-14): Grounding revision. Credited the 2016 '
                           'pumping paper to Feys, Khayat & Khatib, replaced the invented 1922 lab '
                           'scene with plain dates, and recomputed model discharge to 6.6 m³/hr '
                           'from the closed-form Herschel–Bulkley integral. Noted the omitted wall '
                           "lubrication layer, labeled the feedback argument as this folio's "
                           'inference, and softened outcome claims.',
                'opus': 'Review: every DOI in the folio was checked in Crossref and the Scite '
                        'index on 2026-11-14 (re-checked 2026-11-30), and the repository name with '
                        'the GitHub API. No simulation, telemetry, or field test stands behind '
                        'this folio; its numbers come from the closed-form model on the page.'},
               {'edition': 'REV 1.3',
                'date': '2026-11-02',
                'summary': 'REV 1.3 (Redated 2026-11-02): Verified Herschel-Bulkley yield-stress '
                           'concrete rheology (tau = tau_0 + K * gamma_dot^n), 125 mm steel '
                           'slickline plug core (r_p/R = tau_0/tau_w), Buckingham-Reiner velocity '
                           'profile, and PCE dispersion (ACI 304.2R, CSI 03 30 00).',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): checked that tau_w = '
                        '75.0 Pa and r_p/R = 37.3% follow from the page formulas. The word '
                        '"Verified" in this note and in the notes below, and the PCE-to-mucolytic '
                        'bridge, are withdrawn in REV 1.4.'},
               {'edition': 'REV 1.2',
                'date': '2026-11-01',
                'summary': 'REV 1.2 (Redated 2026-11-01): Unified 125 mm steel slickline '
                           'Herschel-Bulkley concrete pumping & tremie placement observatory with '
                           'PCE-to-mucolytic yield-stress bridge.',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified wall shear '
                        'stress τ_w = (ΔP·R)/(2L) = 75.0 Pa at ΔP/L = 2.40 kPa/m and plug ratio '
                        'r_p/R = 37.3%.'},
               {'edition': 'REV 1.1',
                'date': '2026-10-29',
                'summary': 'REV 1.1 (Redated 2026-10-29): Added Buckingham-Reiner fourth-order '
                           'plug-flow polynomial verification.',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified zero-flow '
                        'arrest when τ_w ≤ τ_0.'}],
 'volume': 1,
 'volume_code': 'VOL. 01',
 'reading_time': '10 MIN READ',
 'word_count': '2,500 WORDS',
 'scite': {'doi': '10.1016/j.cemconcomp.2015.11.002',
           'fetched_on': '2026-11-30',
           'citing_publications': 154,
           'supporting': 0,
           'mentioning': 46,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for Feys, Khayat & Khatib 2016 (DOI '
                      '10.1016/j.cemconcomp.2015.11.002), fetched 2026-11-30: 154 citing '
                      'publications (0 supporting, 46 mentioning, 0 contrasting) and no retraction '
                      'notice. These counts describe that one paper, not this folio.'}}

LONGFORM_DATA = {'reading_time': '10 MIN READ',
 'word_count': '2,500 WORDS',
 'scite': {'doi': '10.1016/j.cemconcomp.2015.11.002',
           'fetched_on': '2026-11-30',
           'citing_publications': 154,
           'supporting': 0,
           'mentioning': 46,
           'contrasting': 0,
           'retracted': False,
           'summary': 'Scite index entry for Feys, Khayat & Khatib 2016 (DOI '
                      '10.1016/j.cemconcomp.2015.11.002), fetched 2026-11-30: 154 citing '
                      'publications (0 supporting, 46 mentioning, 0 contrasting) and no retraction '
                      'notice. These counts describe that one paper, not this folio.'},
 'act1_title': 'Act I — Paint and wet clay that stand until pushed hard',
 'act1_dropcap': "Eugene Bingham's 1922 book Fluidity and Plasticity examined a familiar puzzle "
                 'in house paints and wet clay suspensions. Under a light push they stand like '
                 'solids; past a critical stress, they yield and flow. Bingham called that '
                 'threshold the yield value, later termed yield stress. His simplest rule paired '
                 'it with constant plastic viscosity once motion begins. Four years later, Winslow '
                 'Herschel and Ronald Bulkley measured rubber dissolved in benzene and showed that '
                 'extra resistance above the threshold may grow as a fractional power of how fast '
                 'adjacent layers slide past one another. Crews pumping wet concrete up tall '
                 'building frames or down deep foundation pipes meet that same balance on every '
                 'pour. Push hard enough through the circular steel pipe and the fresh concrete '
                 'column glides forward; push too softly and the line stalls.',
 'act1_plain_bridge': 'On tall building frames and deep bridge foundations, hydraulic pumps push '
                      'wet concrete through long steel pipes. Fresh concrete is a thick mix of '
                      'stone, sand, cement, and water, not plain water. At rest, internal particle '
                      'friction lets the wet mix stand firm under light force. Once pump pressure '
                      'raises shear at the pipe wall past that resting strength, an outer ring '
                      'shears and flows. Inside that sheared ring, a stiff central cylinder of '
                      'concrete rides forward without deforming. In real pipes, fine cement paste '
                      'also gathers along the steel wall and eases the push. But if the pump '
                      'pressure drops too low, or if the mix becomes too stiff during a pause, the '
                      'concrete can lock into a solid plug. Comparing pump push against mix '
                      "stiffness explains when this page's idealized pipe model flows or arrests.",
 'act1_body': 'Pumping concrete up tall buildings or down tremie pipes depends on yield-stress '
              'rheology. In the homogeneous pipe model on this page, flow starts once the pressure '
              'gradient raises wall shear stress above the yield stress, splitting the column into '
              'an unsheared central plug and a sheared outer ring. Real pumped concrete adds '
              'particle migration: cement paste and fines gather at the pipe wall into a '
              'lubrication layer that strongly shapes pumping pressure (De Schutter & Feys 2016, '
              'DOI 10.21809/rilemtechlett.2016.15; Feys, Khayat & Khatib 2016, DOI '
              '10.1016/j.cemconcomp.2015.11.002). Fresh concrete is also thixotropic, rebuilding '
              'resting yield stress during pauses as modeled by Nicolas Roussel (2006, DOI '
              '10.1016/j.cemconres.2006.05.025). This folio is an explanation, not a design '
              'method, and none of its numbers may be used on a real structure.',
 'act1_stakes': 'Newtonian formulas miss both resting yield stress and structural build-up at '
                'rest. Clearing a stalled slickline delays placement and may expose crews to '
                'trapped hydraulic line pressure, though this page estimates no field blockage '
                'rate. Excess dispersing admixture pulls the opposite way and might segregate '
                'coarse aggregate from paste. Actual pours rely on mix trials, not this untested '
                'model.',
 'pullquote': '"In the homogeneous pipe model on this page, a 125 mm column of yield-stress fluid '
              'moves as a rigid central plug riding inside a sheared outer annulus."',
 'chronology': [('1922',
                 "Eugene Bingham's book Fluidity and Plasticity sets out the two-parameter "
                 'yield-stress plastic model with constant plastic viscosity above yield.'),
                ('1926',
                 'Winslow Herschel & Ronald Bulkley generalize yield-stress rheology with a '
                 'power-law shear exponent on rubber-benzene solutions (DOI 10.1007/BF01432034).'),
                ('1998',
                 'Chilton & Stainsby present closed-form laminar pipe pressure-loss equations for '
                 'Herschel–Bulkley fluids (DOI 10.1061/(ASCE)0733-9429(1998)124:5(522)).'),
                ('2016–2017',
                 'Feys, Khayat & Khatib analyze concrete rheology, tribology, and pumping pressure '
                 '(DOI 10.1016/j.cemconcomp.2015.11.002); ACI 304.2R-17 summarizes pumping '
                 'practice.')],
 'act2_title': 'Act II — How It Works: Wall Shear Stress, Plug Core, and Closed-Form Discharge',
 'act2_analogy': 'Squeezing toothpaste through a round tube nozzle does not deform the paste '
                 'evenly across the opening. Near the center of the stream, a firm cylinder slides '
                 'forward intact while a thin outer rim takes the shear. That central core stays '
                 "unbent because internal stress near the middle stays below the paste's resting "
                 'yield strength. The analogy stops at the pipe wall: toothpaste stays uniform '
                 'across the nozzle, whereas coarse stones in real concrete leave a paste-rich '
                 'wall film omitted here.',
 'act2_plain_primer': 'Two sliders drive the closed-form pipe model below. Concrete Yield Stress '
                      'sets resting shear strength from five to one hundred pascals under the '
                      'stated assumptions. Raise it, and the plug widens. Pumping Pressure '
                      'Gradient sets pressure drop per meter of pipe and fixes inner-wall shear '
                      'stress. While wall shear exceeds yield stress, the outer ring shears and '
                      'the plug glides; below that cutoff, model flow stops.',
 'distill_diagram': {'analogy_title': 'Toothpaste Tube & Central Plug Flow',
                     'analogy_sub': 'In the model, a solid core glides inside a sheared outer '
                                    'ring.',
                     'force_a_title': 'Concrete Yield Stress (τ_0)',
                     'force_a_sub': 'Internal resting strength resisting initial shear '
                                    'deformation.',
                     'force_b_title': 'Pressure Gradient (ΔP/L)',
                     'force_b_sub': 'Hydraulic driving force generating wall shear stress τ_w.',
                     'threshold_title': 'Plug Yield Criterion (τ_w vs τ_0)',
                     'threshold_pass': 'Mobilized Flow: Wall shear τ_w exceeds τ_0, plug glides.',
                     'threshold_fail': 'Locked Slickline: Wall shear τ_w drops below τ_0, pipe '
                                       'jams.'},
 'act2_intuition': 'In a straight cylindrical pipe of assumed inner radius R = 62.5 mm (125 mm '
                   'diameter), steady axial force balance makes shear stress grow linearly from '
                   'zero on the centerline to tau_w = (DeltaP * R) / (2 L) at the wall. Wherever '
                   'tau(r) stays at or below yield stress tau_0, a Herschel–Bulkley fluid (1926, '
                   'DOI 10.1007/BF01432034) does not shear, leaving a solid plug of radius ratio '
                   'phi = r_p / R = tau_0 / tau_w and confining shear to r_p < r <= R. Integrating '
                   '((tau(r) - tau_0) / K)^(1/n) with no wall slip gives the closed-form '
                   'Herschel–Bulkley discharge Q = pi R^3 (tau_w / K)^(1/n) [(1 - phi)^(1/n + 3) / '
                   '(1/n + 3) + 2 phi (1 - phi)^(1/n + 2) / (1/n + 2) + phi^2 (1 - phi)^(1/n + 1) '
                   '/ (1/n + 1)] (Chilton & Stainsby 1998, DOI '
                   '10.1061/(ASCE)0733-9429(1998)124:5(522)), which reduces at n = 1 to the '
                   'Buckingham–Reiner law Q = (pi R^3 tau_w / (4 K)) [1 - (4/3) phi + (1/3) phi^4]. '
                   'With assumed constants K = 8.5 Pa·s^n and n = 0.65 at defaults tau_0 = 28.0 Pa '
                   'and DeltaP/L = 2.40 kPa/m, the solver gives tau_w = 75.0 Pa, r_p = 23.3 mm '
                   '(37.3%), and Q = 6.6 m³/hr (8.6 yd³/hr), locking at DeltaP/L <= 2 tau_0 / R = '
                   '0.896 kPa/m.',
 'act2_deepening': 'Real concrete pumping departs from a single-fluid velocity profile through '
                   'shear-induced particle migration: coarse aggregate shifts slightly inward '
                   'while cement paste and fines form a thin lubrication layer at the wall (De '
                   'Schutter & Feys 2016, DOI 10.21809/rilemtechlett.2016.15; Feys, Khayat & '
                   'Khatib 2016, DOI 10.1016/j.cemconcomp.2015.11.002). Omitting that '
                   'lower-viscosity wall film makes this homogeneous integral understate real pump '
                   'output. The rest of this paragraph is our inference, with no simulation run '
                   'here: if pressure drops, phi = tau_0 / tau_w widens, discharge Q falls, and '
                   'lower wall shear rates could let thixotropic flocculation (Roussel 2006, DOI '
                   '10.1016/j.cemconres.2006.05.025) raise tau_0 further.',
 'walkthrough': ['Experiment 1 (Crossing the Lockup Cutoff): Hold τ_0 = 28.0 Pa and drag Pumping '
                 'Pressure Gradient ΔP/L down from 2.40 kPa/m. At 0.90 kPa/m, τ_w = 28.1 Pa stays '
                 'just above 28.0 Pa (plug 99.6%, < 0.1 m³/hr, above the 0.896 kPa/m cutoff); step '
                 'to 0.80 kPa/m (τ_w = 25.0 Pa) to reach 0.0 m³/hr and NOT MOBILIZED IN THE MODEL.',
                 'Experiment 2 (Yield-Stress Reduction): Hold ΔP/L = 2.40 kPa/m (τ_w = 75.0 Pa) '
                 'and lower Concrete Yield Stress τ_0 from 68.0 Pa to 20.0 Pa. The plug shrinks '
                 'from 90.7% (56.7 mm, 0.1 m³/hr) to 26.7% (16.7 mm, 9.2 m³/hr), while τ_0 ≥ 75.0 '
                 'Pa locks the model pipe.',
                 'Experiment 3 (Equation-to-Diagram Highlight & Stepper): Hover or focus the '
                 'governing-law chip in Act II to highlight the plug-and-velocity diagram '
                 '(#tp-svg-stage-1) in Plate E.02-A, and step Stages 1 to 4.'],
 'act4_title': 'Act IV — Pumping Tribology & Open Continuum Tools',
 'act4_human_ai': 'What follows is an untested proposal naming open software a reader could '
                  'explore, not work run for this folio. Measured pressure-flow curves might be '
                  'fitted with sparse identification (Brunton, Proctor & Kutz 2016, DOI '
                  '10.1073/pnas.1517384113; https://github.com/dynamicslab/pysindy), or '
                  'discretized on pipe meshes with FEniCS/dolfinx (Scroggs et al. 2022, DOI '
                  '10.1145/3524456). ACI 304.2R-17 is named for pumping context and does not '
                  'supply the constants on this page. Citation tallies come from Scite (Nicholson '
                  'et al. 2021, DOI 10.1162/qss_a_00146).',
 'act4_deepening': 'Active research examines pipe-wall tribometers, bend losses, and low-clinker '
                   'binders where thixotropic build-up (Roussel 2006, DOI '
                   '10.1016/j.cemconres.2006.05.025) and wall lubrication layers (De Schutter & '
                   'Feys 2016, DOI 10.21809/rilemtechlett.2016.15) might shift with mix '
                   'composition and temperature. Data-driven line monitors remain not yet verified '
                   'for general site control; placement caveats require physical testing and human '
                   'engineering judgment.',
 'sources': ['Bingham, E. C. (1922). Fluidity and Plasticity. McGraw-Hill, New York.',
             'Herschel, W. H., & Bulkley, R. (1926). Konsistenzmessungen von Gummi-Benzollösungen. '
             'Kolloid-Zeitschrift, 39(4), 291–300. DOI: 10.1007/BF01432034.',
             'Chilton, R. A., & Stainsby, R. (1998). Pressure Loss Equations for Laminar and '
             'Turbulent Non-Newtonian Pipe Flow. J. Hydraul. Eng., 124(5), 522–529. DOI: '
             '10.1061/(ASCE)0733-9429(1998)124:5(522).',
             'Roussel, N. (2006). A thixotropy model for fresh fluid concretes: Theory, validation '
             'and applications. Cement and Concrete Research, 36(10), 1797–1806. DOI: '
             '10.1016/j.cemconres.2006.05.025.',
             'Feys, D., Khayat, K. H., & Khatib, R. (2016). How do concrete rheology, tribology, '
             'flow rate and pipe radius influence pumping pressure? Cement and Concrete '
             'Composites, 66, 38–46. DOI: 10.1016/j.cemconcomp.2015.11.002.',
             'De Schutter, G., & Feys, D. (2016). Pumping of Fresh Concrete: Insights and '
             'Challenges. RILEM Technical Letters, 1, 76–80. DOI: 10.21809/rilemtechlett.2016.15.',
             'Brunton, S. L., Proctor, J. L., & Kutz, J. N. (2016). Discovering governing '
             'equations from data by sparse identification of nonlinear dynamical systems. PNAS, '
             '113(15), 3932–3937. DOI: 10.1073/pnas.1517384113.',
             'ACI Committee 304 (2017). Guide to Placing Concrete by Pumping Methods (ACI '
             '304.2R-17). American Concrete Institute.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning. Quant. Sci. '
             'Stud., 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
             'Scroggs, M. W., Dokken, J. S., Richardson, C. N., & Wells, G. N. (2022). '
             'Construction of Arbitrary Order Finite Element Degree-of-Freedom Maps on Polygonal '
             'and Polyhedral Cell Meshes. ACM Trans. Math. Softw., 48(2), 18:1–18:23. DOI: '
             '10.1145/3524456.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" '
        'aria-labelledby="tp-e02-svg-title">\n'
        '            <title id="tp-e02-svg-title">Homogeneous 125 mm pipe cross-section and '
        'Herschel-Bulkley plug-flow velocity profile at default settings</title>\n'
        '            <circle cx="160" cy="110" r="64" fill="var(--tp-stone)" stroke="currentColor" '
        'stroke-width="3"/>\n'
        '            <text x="72" y="24" font-size="11" font-weight="600" fill="currentColor">125 '
        'mm Pipe Cross-Section (r_p vs R)</text>\n'
        '            <text id="tp-e02-svg-plug-text" x="72" y="198" font-size="10" '
        'fill="var(--tp-prussian)">Plug Core: r_p = 23.3 mm (37.3% R)</text>\n'
        '            <line x1="310" y1="20" x2="310" y2="200" stroke="currentColor" '
        'stroke-opacity="0.2"/>\n'
        '            <text x="345" y="24" font-size="11" font-weight="600" '
        'fill="currentColor">Herschel–Bulkley Velocity Profile u(r)</text>\n'
        '            <line x1="480" y1="40" x2="480" y2="180" stroke="currentColor" '
        'stroke-width="2"/>\n'
        '            <text x="415" y="55" font-size="9.5" fill="var(--tp-slate)">Wall r = '
        '+R</text>\n'
        '            <text x="415" y="114" font-size="9.5" fill="var(--tp-slate)">Center r = '
        '0</text>\n'
        '            <text x="415" y="175" font-size="9.5" fill="var(--tp-slate)">Wall r = '
        '-R</text>\n'
        '            <g id="tp-svg-stage-1">\n'
        '              <circle id="tp-e02-svg-plug-circle" cx="160" cy="110" r="24" '
        'fill="var(--tp-prussian)" opacity="0.85"/>\n'
        '              <line id="tp-e02-svg-velocity-plug" x1="526" y1="88" x2="526" y2="132" '
        'stroke="var(--tp-minium)" stroke-width="3.5"/>\n'
        '              <path id="tp-e02-svg-velocity-path" data-custom-curve="1" d="M 480 50 Q 526 '
        '69 526 88 L 526 132 Q 526 151 480 170" fill="var(--tp-minium-soft)" '
        'stroke="var(--tp-minium)" stroke-width="2.5"/>\n'
        '            </g>\n'
        '            <text x="668" text-anchor="end" y="198" font-size="10" fill="var(--tp-minium)">Velocity '
        'Profile: Flat Plug + Sheared Annulus</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': 'Cutaway brushed steel pipe on a white concrete block holding a gray concrete core crossed '
        'by a fine teal line.',
 'caption': 'Conceptual Vision Plate E.02-V (Imagining What It Would Look Like) · AI-generated '
            'illustration of a cutaway steel pipe holding a stiff gray concrete core with a '
            'sheared rim layer: a loose, futuristic picture of plug-flow pipe rheology. It is not '
            'a pump test or a rheological measurement.'}

DISPATCH = {'kicker': 'DISPATCH · CONCRETE PUMPING TRIBOLOGY',
 'headline': 'The Paste Layer at the Pipe Wall Shapes Concrete Pumping Pressure',
 'body': 'Bingham (1922) and Herschel–Bulkley (1926, DOI 10.1007/BF01432034) model a uniform '
         'yield-stress fluid. In real concrete pipes, migrating cement paste forms a wall '
         'lubrication layer studied by Feys, Khayat & Khatib (2016, DOI '
         '10.1016/j.cemconcomp.2015.11.002) and reviewed by De Schutter & Feys (2016, DOI '
         '10.21809/rilemtechlett.2016.15).'}

META_3D = ('Herschel–Bulkley Cylindrical Plug-Core Dome',
 'X/Z: Pipe Cross-Section Radius r/R · Y: Axial Plug & Annular Shear Velocity u(r)')

ES_TRANSLATION = {'act1_title_es': 'Acto I — Pinturas y arcillas que no fluyen hasta que las empujas con fuerza',
                  'title_es': 'Reología de Esfuerzo de Fluencia de Herschel–Bulkley: Bombeo de Concreto de Alto '
             'Desempeño y Colocación Tremie',
 'subtitle_es': 'Cómo la reología de esfuerzo de fluencia de Bingham y de Herschel y Bulkley '
                'describe las caídas de presión en tuberías, los núcleos de flujo tapón y el '
                'riesgo de bloqueo al bombear concreto. Explicación física, no un método de '
                'diseño.',
 'why_es': 'Al presionar pasta dental por una boquilla redonda, un cilindro central avanza sin '
           'deformarse mientras el borde exterior recibe el corte; a diferencia de esa pasta '
           'uniforme, el concreto real forma una película lubricante en la pared no incluida aquí.',
 'plain_es': 'En edificios altos y cimentaciones profundas, las bombas hidráulicas impulsan '
             'concreto fresco por largas tuberías de acero. En reposo, la fricción interna '
             'sostiene la mezcla bajo empujes pequeños; cuando la presión eleva el esfuerzo en la '
             'pared por encima del umbral de fluencia, un anillo exterior se deforma y un cilindro '
             'central avanza como tapón. En obra, la pasta fina también lubrica el tubo, pero si '
             'la presión cae demasiado o la mezcla se endurece en una pausa, la línea puede '
             'bloquearse. Este folio es una explicación física, no es un método de diseño, y '
             'ninguno de sus números puede usarse en una estructura real.',
 'deep_es': 'En una tubería de radio supuesto R = 62.5 mm con K = 8.5 Pa·sⁿ y n = 0.65, la '
            'integral cerrada de Herschel–Bulkley (Chilton & Stainsby 1998, DOI '
            '10.1061/(ASCE)0733-9429(1998)124:5(522)) reduce en n = 1 a Q = (π R³ τ_w / (4 K)) [1 '
            '- (4/3) φ + (1/3) φ⁴] y da τ_w = 75.0 Pa, r_p = 23.3 mm (37.3%) y Q = 6.6 m³/hr (8.6 '
            'yd³/hr) en τ_0 = 28.0 Pa y ΔP/L = 2.40 kPa/m, con bloqueo en ΔP/L ≤ 0.896 kPa/m. El '
            'modelo omite la capa lubricante de pared (DOI 10.1016/j.cemconcomp.2015.11.002) y la '
            'tixotropía (DOI 10.1016/j.cemconres.2006.05.025). Este folio no es un método de '
            'diseño.',
 'act1_dropcap_es': 'En *Fluidity and Plasticity* (1922), Eugene Bingham analizó un enigma de las pinturas y suspensiones de arcilla: bajo un empuje ligero actúan como sólidos, pero fluyen al superar un esfuerzo crítico. Bingham llamó a este umbral valor de fluencia, hoy conocido como esfuerzo de fluencia, vinculándolo a una viscosidad plástica constante. Cuatro años después, Winslow Herschel y Ronald Bulkley midieron caucho en benceno y hallaron que la resistencia sobre el umbral crece como una potencia fraccionaria de la velocidad de deslizamiento entre capas. Quienes bombean concreto en edificios altos o cimentaciones profundas enfrentan este equilibrio en cada colado. Si empujas con fuerza suficiente por la tubería de acero, el concreto avanza; si lo haces muy suavemente, la línea se detiene.',
 'act1_body_es': 'El bombeo de concreto en edificios altos o tuberías tremie depende de la reología del esfuerzo de fluencia. En este modelo de tubería homogénea, el flujo inicia cuando el gradiente de presión eleva el esfuerzo cortante en la pared sobre el esfuerzo de fluencia, creando un tapón central rígido y un anillo exterior cizallado. En la realidad, la migración de partículas (pasta y finos) crea una capa de lubricación en la pared que afecta la presión de bombeo (De Schutter & Feys 2016, DOI 10.21809/rilemtechlett.2016.15; Feys, Khayat & Khatib 2016, DOI 10.1016/j.cemconcomp.2015.11.002). Además, el concreto es tixotrópico y recupera su esfuerzo de fluencia en reposo (Roussel 2006, DOI 10.1016/j.cemconres.2006.05.025). Esta página es educativa, no un método de diseño; no uses sus valores en estructuras reales.',
 'act1_stakes_es': 'Las fórmulas newtonianas ignoran el esfuerzo de fluencia y la reconstrucción estructural en reposo. Desbloquear una línea detenida retrasa la obra y puede exponer al personal a la presión atrapada, aunque aquí no se estima la tasa de obstrucción. El exceso de dispersante podría segregar el agregado grueso de la pasta. Los colados reales requieren pruebas de mezcla, no este modelo no probado.',
 'pullquote_es': '"En este modelo de tubería homogénea, una columna de 125 mm de fluido con esfuerzo de fluencia se mueve como un tapón central rígido que desliza dentro de un anillo exterior cizallado".',
 'act2_analogy_es': 'Al exprimir pasta de dientes, el flujo no es uniforme. Cerca del centro, un cilindro firme avanza intacto, mientras un borde exterior delgado absorbe el cizallamiento. El núcleo no se deforma porque el esfuerzo interno es menor a la resistencia de fluencia de la pasta. La analogía termina en la pared: la pasta es uniforme, pero el concreto real deja una película de pasta rica en la pared que aquí omitimos.',
 'act2_plain_primer_es': 'Usa los dos deslizadores para controlar el modelo. El Esfuerzo de Fluencia del Concreto ajusta la resistencia al cizallamiento en reposo (5 a 100 Pa); si lo subes, el tapón se ensancha. El Gradiente de Presión de Bombeo fija la caída de presión por metro y el esfuerzo cortante en la pared. Si el esfuerzo cortante supera el de fluencia, el anillo exterior se cizalla y el tapón desliza; de lo contrario, el flujo se detiene.',
 'act2_intuition_es': 'En una tubería recta con radio R = 62.5 mm (125 mm de diámetro), el balance de fuerzas hace que el esfuerzo cortante crezca linealmente desde cero hasta tau_w = (DeltaP * R) / (2 L) en la pared. Si tau(r) es menor o igual al esfuerzo de fluencia tau_0, un fluido de Herschel–Bulkley (1926, DOI 10.1007/BF01432034) no sufre cortante, creando un tapón sólido con relación de radio phi = r_p / R = tau_0 / tau_w y cortante en r_p < r <= R. Integrando ((tau(r) - tau_0) / K)^(1/n) sin deslizamiento, el caudal de Herschel–Bulkley es Q = pi R^3 (tau_w / K)^(1/n) [(1 - phi)^(1/n + 3) / (1/n + 3) + 2 phi (1 - phi)^(1/n + 2) / (1/n + 2) + phi^2 (1 - phi)^(1/n + 1) / (1/n + 1)] (Chilton & Stainsby 1998, DOI 10.1061/(ASCE)0733-9429(1998)124:5(522)), que para n = 1 es la ley de Buckingham–Reiner Q = (pi R^3 tau_w / (4 K)) [1 - (4/3) phi + (1/3) phi^4]. Con K = 8.5 Pa·s^n, n = 0.65, tau_0 = 28.0 Pa y DeltaP/L = 2.40 kPa/m, el resultado es tau_w = 75.0 Pa, r_p = 23.3 mm (37.3%) y Q = 6.6 m³/hr (8.6 yd³/hr), bloqueándose si DeltaP/L <= 2 tau_0 / R = 0.896 kPa/m.',
 'act2_deepening_es': 'El bombeo real difiere de un perfil único por la migración de partículas: el agregado grueso se desplaza al centro y la pasta con los finos crean una capa de lubricación en la pared (De Schutter & Feys 2016, DOI 10.21809/rilemtechlett.2016.15; Feys, Khayat & Khatib 2016, DOI 10.1016/j.cemconcomp.2015.11.002). Omitir esta película hace que la integral homogénea subestime la producción real. Inferimos (sin simulación) que si la presión cae, phi = tau_0 / tau_w aumenta, el caudal Q baja y el menor cortante en la pared podría permitir que la floculación tixotrópica (Roussel 2006, DOI 10.1016/j.cemconres.2006.05.025) eleve tau_0.',
 'act4_human_ai_es': 'Esta propuesta no probada menciona software abierto que puedes explorar; no es un trabajo ejecutado para este folio. Las curvas de presión-flujo podrían ajustarse mediante identificación dispersa (Brunton, Proctor & Kutz 2016, DOI 10.1073/pnas.1517384113; https://github.com/dynamicslab/pysindy) o discretizarse en mallas con FEniCS/dolfinx (Scroggs et al. 2022, DOI 10.1145/3524456). La norma ACI 304.2R-17 se cita por contexto, pero no provee las constantes usadas aquí. El conteo de citas es de Scite (Nicholson et al. 2021, DOI 10.1162/qss_a_00146).',
 'act4_deepening_es': 'Investigaciones actuales analizan tribómetros de pared, pérdidas en codos y ligantes con bajo clínker, donde la acumulación tixotrópica (Roussel 2006, DOI 10.1016/j.cemconres.2006.05.025) y la lubricación de pared (De Schutter & Feys 2016, DOI 10.21809/rilemtechlett.2016.15) varían según la mezcla y temperatura. Los monitores de línea basados en datos no han sido verificados para control de obra; las alertas de colocación requieren pruebas físicas y juicio humano de ingeniería.',
 'disc_body_es': 'Bingham (1922) y Herschel–Bulkley (1926, DOI 10.1007/BF01432034) modelan fluidos con esfuerzo de fluencia uniforme. En tuberías de concreto reales, la pasta de cemento migratoria crea una capa de lubricación de pared, analizada por Feys, Khayat & Khatib (2016, DOI 10.1016/j.cemconcomp.2015.11.002) y revisada por De Schutter & Feys (2016, DOI 10.21809/rilemtechlett.2016.15).',
 'steps_es': [
     'Etapa 1 (Detención sólida, τ_w ≤ τ_0): Si el esfuerzo cortante de pared es igual o menor al esfuerzo de fluencia τ_0, el modelo de tubería homogénea mantiene caudal cero.',
     'Etapa 2 (Núcleo de tapón sin cortante, r ≤ r_p): Con τ_w > τ_0, un núcleo central de radio r_p / R = τ_0 / τ_w (23.3 mm por defecto) se desplaza sin cortante interno.',
     'Etapa 3 (Anillo cortado, r_p < r ≤ R): El cortante se concentra en el anillo exterior usando los valores ilustrativos R = 62.5 mm, K = 8.5 Pa·sⁿ y n = 0.65.',
     'Etapa 4 (Superplastificantes y capa de pared): Los aditivos de policarboxilato bajan el esfuerzo de fluencia; el concreto real forma una película de pasta en la pared que aquí no se modela.',
 ],
 'rules_es': [
     'Explicación, no método de diseño: no uses los valores de este folio (R = 62.5 mm, K = 8.5 Pa*s^n, n = 0.65, tau_0 = 28.0 Pa, DeltaP/L = 2.40 kPa/m, Q = 6.6 m^3/hr, o revenimiento de 650 mm) en estructuras reales.',
     'Movilización y núcleo de tapón: el flujo requiere tau_w = (DeltaP * R)/(2L) > tau_0 (bloqueo si DeltaP/L <= 0.896 kPa/m para tau_0 = 28.0 Pa), con relación de tapón r_p / R = tau_0 / tau_w.',
     'Integral de Herschel-Bulkley vs. Buckingham-Reiner: integra ((tau(r) - tau_0)/K)^(1/n) en r_p < r <= R (Chilton & Stainsby 1998, DOI 10.1061/(ASCE)0733-9429(1998)124:5(522)); si n = 1, se reduce a Q = (pi R^3 tau_w / (4 K)) [1 - (4/3)(r_p/R) + (1/3)(r_p/R)^4] y omite la capa de lubricación de pared.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Límite de bloqueo): Mantén τ_0 = 28.0 Pa y baja el Gradiente de Presión ΔP/L desde 2.40 kPa/m. A 0.90 kPa/m, τ_w = 28.1 Pa está justo sobre 28.0 Pa (tapón 99.6%, < 0.1 m³/hr, sobre el límite de 0.896 kPa/m); baja a 0.80 kPa/m (τ_w = 25.0 Pa) para llegar a 0.0 m³/hr; el modelo NO SE MOVILIZA.',
     'Experimento 2 (Bajar el esfuerzo de fluencia): Mantén ΔP/L = 2.40 kPa/m (τ_w = 75.0 Pa) y reduce τ_0 de 68.0 Pa a 20.0 Pa. El tapón se encoge del 90.7% (56.7 mm, 0.1 m³/hr) al 26.7% (16.7 mm, 9.2 m³/hr); si τ_0 ≥ 75.0 Pa, la tubería se bloquea.',
     'Experimento 3 (Ecuación a diagrama): Pasa el cursor o enfoca la ley gobernante en la Act II para resaltar el diagrama de tapón y velocidad (#tp-svg-stage-1) en la Placa E.02-A, y avanza por las Etapas 1 a 4.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Tubo de pasta de dientes y flujo de tapón',
     'analogy_sub': 'Un núcleo sólido se desliza dentro de un anillo exterior cortado.',
     'force_a_title': 'Esfuerzo de fluencia (τ_0)',
     'force_a_sub': 'Resistencia interna en reposo contra la deformación inicial por cortante.',
     'force_b_title': 'Gradiente de presión (ΔP/L)',
     'force_b_sub': 'Fuerza hidráulica que genera el esfuerzo cortante de pared τ_w.',
     'threshold_title': 'Criterio de fluencia (τ_w vs τ_0)',
     'threshold_pass': 'Flujo movilizado: τ_w excede τ_0 y el tapón se desliza.',
     'threshold_fail': 'Línea bloqueada: τ_w cae bajo τ_0 y la tubería se atasca.',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA LATERAL E.02-A · HERSCHEL–BULKLEY (n ≠ 1) VS. BUCKINGHAM–REINER (n = 1)',
     'body': 'El flujo de Buckingham–Reiner aplica si n = 1 (plástico de Bingham). Con n = 0.65, evaluamos la integral de Herschel–Bulkley en forma cerrada (DOI 10.1061/(ASCE)0733-9429(1998)124:5(522)) omitiendo la capa de pared rica en pasta.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA LATERAL E.02-B · PLACA DE ESPECIFICACIONES · CSI 03 30 00 / ACI 304.2R',
     'body': 'Datos de bombeo ilustrativos (flujo de revenimiento de 650 mm, tubería de 125 mm); no es una especificación de mezcla ni regla de campo.',
 },
}
