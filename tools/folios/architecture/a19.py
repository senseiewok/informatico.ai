#!/usr/bin/env python3
"""Folio A.19 (ARCHITECTURE): Woven & Dowel-Yielding Bamboo-Timber Wind Frames vs. Brittle Culm Splitting."""
from __future__ import annotations

SLUG = 'a19'

PILLAR = 'architecture'

_SCITE = {
    'doi': '10.32604/jrm.2019.07647',
    'fetched_on': '2026-12-24',
    'citing_publications': 118,
    'supporting': 0,
    'mentioning': 61,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index entry [observed: Scite ML citation classification, accessed 2026-12-24] for Hong, Li, '
        'Lorenzo, Wu, Corbi, Corbi, Xiong, Yang, and Zhang, "Review on Connections for Original Bamboo Structures" '
        '(Journal of Renewable Materials 7(8), 713–730, 2019, DOI 10.32604/jrm.2019.07647): 118 citing '
        'publications, with 0 supporting, 61 mentioning, and 0 contrasting classified citation statements (63 total '
        'smart citations including 2 unclassified), and zero retraction notices. Citing publications and classified '
        'citation statements are distinct counts, and describe Hong et al. 2019 rather than this folio\'s idealized '
        'single-bay portal model.'
    ),
}

FOLIO = {
    'folio_id': 'A.19',
    'slug': 'a19',
    'pillar': 'architecture',
    'category_code': 'A',
    'parent_folios': ['A.02', 'A.17', 'E.06'],
    'lineage_mode': (
        'CONTINUATION · Continues A.02 Reciprocal Timber Joinery, A.17 Elastic Timber Gridshells '
        '& E.06 Hysteretic Energy Dissipation'
    ),
    'title': (
        'Woven & Dowel-Yielding Bamboo–Timber Wind Frames: Rotational Fuse Hierarchy, '
        'Hollow-Culm Split Guard & Cyclic Gust Hysteresis'
    ),
    'subtitle': (
        'Continuing A.02/A.17 timber joinery and E.06 hysteretic damping with an explanation of how woven '
        'lashings and slender pins yield below a hollow bamboo culm\'s splitting threshold during wind gusts, '
        'checked by two independent methods while 3D aeroelasticity, creep, and moisture stay open.'
    ),
    'date_published': '2026-12-24',
    'date_redated': '2026-12-24',
    'current_edition': 'REV 1.0',
    'status_badge': 'BAMBOO WIND JOINTS · REV 1.0',
    'primary_kernel': 'skills/architecture/a19/verify_a19_bamboo_timber_joints.py',
    'governing_law': (
        'F_w = ½ ρ_a C_p A_eave v_g² · '
        '4(K_f θ + M_j(θ)) = F_w H · '
        'M_j(θ) = M_y + α_h K_j(θ − θ_y) < M_split · '
        'ξ_eq = ξ_0 + E_D,bay / (4π E_S,bay)'
    ),
    'governing_law_latex': (
        r"F_w = \frac{1}{2}\rho_a C_p A_{\mathrm{eave}} v_g^2, \\ "
        r"4\bigl(K_f \theta + M_j(\theta)\bigr) = F_w H, \\ "
        r"M_j(\theta) = M_y + \alpha_h K_j(\theta - \theta_y) < M_{\mathrm{split}}, \\ "
        r"\xi_{\mathrm{eq}} = \xi_0 + \frac{E_{D,\mathrm{bay}}}{4\pi E_{S,\mathrm{bay}}}"
    ),
    'colophon': {
        'identifier': 'A.19 · Woven & Dowel-Yielding Bamboo–Timber Wind Frames · REV 1.0',
        'kernels': (
            '4-Corner Braced Portal Bilinear Equilibrium · Hollow-Culm Brittle Split Hierarchy · '
            '4,000-Step Kinematic-Hardening Return-Mapping Loop Integral'
        ),
        'benchmarks': (
            'Assumed model values (not field tests): H = 2.60 m · s = 2.00 m (A_eave = 2.60 m²) · '
            'v_g = 42 m/s (q_g = 1080 Pa, F_w = 3.23 kN, M_corner = 2.10 kN·m) · '
            'Woven fuse M_y = 1.15 kN·m → M_j = 1.31 ≤ 1.60 kN·m, θ = 31.64 ≤ 50.00 mrad (82.3 mm), '
            'E_D,bay = 381.5 J/cycle, ξ_eq = 24.8% · Rigid bolt M_y = 2.20 splits at v_g = 40.30 m/s (68.00 mrad)'
        ),
        'bridge': (
            'Continues A.02/A.17/E.06 · An explanation of a simplified single-bay frame model, '
            'not a structural, shelter, or wind design method'
        ),
    },
    'sliders': [
        {
            'label': 'Peak Wind Gust Speed',
            'min': 15,
            'max': 55,
            'step': 1,
            'value': 42,
            'unit': ' m/s',
        },
        {
            'label': 'Joint Yield Moment',
            'min': 0.50,
            'max': 2.40,
            'step': 0.05,
            'value': 1.15,
            'unit': ' kN·m',
        },
    ],
    'steps': [
        (
            'Stage 1 (Closed 4-Corner Braced Portal Demand & Virtual-Work Share): Applying assumed dynamic wind '
            'pressure q_g = ½ ρ_a v_g² (ρ_a = 1.225 kg/m³, lumped net drag factor C_p = 1.15) across the upper '
            'wall tributary strip A_eave = ½ H s = 2.60 m² of an H = 2.60 m, s = 2.00 m eave-and-sill braced '
            'portal bay delivers horizontal eave force F_w = C_p q_g A_eave and overturning moment M_tot = F_w H. '
            'By virtual work across four identical knee-braced corners, each corner resists M_corner = M_tot / 4 '
            '= K_f θ + M_j(θ) with assumed post backbone K_f = 25.0 kN·m/rad and initial joint stiffness '
            'K_j = 120.0 kN·m/rad. At v_g = 42 m/s, q_g = 1080.45 Pa, F_w = 3.23 kN, and M_corner = 2.10 kN·m.'
        ),
        (
            'Stage 2 (Rotational Fuse Yielding Below Hollow-Culm Splitting): Hollow thin-walled bamboo culms lose '
            'stiffness when tension perpendicular to the fibers initiates longitudinal splitting (abstract read: '
            'Mouka, Dimitrakopoulos, and Lorenzo 2022, DOI 10.1098/rsif.2021.0913), while dowel-type connections '
            'must distinguish ductile yielding from brittle fracture (abstract read: Yurrita and Cabrero 2021, '
            'DOI 10.1016/j.engstruct.2021.112496). In our composite explanatory model with assumed splitting '
            'threshold M_split = 1.60 kN·m and hardening α_h = 0.06, a tuned woven/dowel fuse (M_y = 1.15 kN·m) '
            'yields at θ_y = M_y / K_j = 9.58 mrad, capping peak joint moment at M_j = 1.31 kN·m ≤ 1.60 kN·m at '
            '42 m/s while holding bay drift to θ = 31.64 mrad (sway Δ = 82.3 mm ≤ 130.0 mm).'
        ),
        (
            'Stage 3 (Over-Stiff Rigid Bolt Reversal & Slack-Lashing Sway Floor): Replacing the yielding fuse with '
            'an over-strong unbanded rigid bolt (assumed M_y = 2.20 kN·m > M_split) prevents fastener slip, so '
            'elastic joint moment M_j = [K_j / (K_f + K_j)] M_corner hits M_split = 1.60 kN·m at v_g = 40.30 m/s '
            'before any ductile yield occurs. At 42 m/s, longitudinal splitting drops joint clamping to assumed '
            'residual friction M_res = 0.25 M_split = 0.40 kN·m (K_{j,split} = 0), jumping monotonic peak drift to '
            'θ = (M_corner − M_res) / K_f = 68.00 mrad (176.8 mm). Conversely, slack lashing (M_y = 0.50 kN·m) '
            'avoids splitting (M_j = 0.83 kN·m) but exceeds the 50.00 mrad sway bound at 50.62 mrad, bracketing the '
            '42 m/s half-open model window M_y ∈ [0.5211, 1.5490) kN·m.'
        ),
        (
            'Stage 4 (Stabilized Hysteresis Loop & Jacobsen Equivalent Damping Peak): Combining quasi-static '
            'pushover amplitude θ with Jacobsen\'s cyclic damping ratio (composite model disclosure: ξ_eq is a '
            'separate cyclic metric and does not reduce the static pushover θ) gives full-cycle bay dissipation '
            'E_D,bay = 16 M_y (1 − α_h)(θ − θ_y) = 381.5 J/cycle across four unsplit joints at 42 m/s and '
            'M_y = 1.15 kN·m, cross-checked within 0.01 J by a 4,000-step kinematic-hardening return-mapping '
            'path integral over the stabilized closed loop +θ → −θ → +θ. Divided by 4π E_S,bay with '
            'E_S,bay = ½ M_tot θ = 132.9 J (including parallel post energy 2 K_f θ²), ξ_eq reaches 24.8% over '
            'bare-frame ξ_0 = 2.0%, peaking near v_g = 41 m/s before quadratic post energy dilutes it at higher drift.'
        ),
    ],
    'readouts': [
        {
            'label': 'Gust Demand & Corner Share',
            'value': 'F_w = 3.23 kN · M_corner = 2.10 kN·m (q_g = 1080 Pa, model)',
        },
        {
            'label': 'Joint Moment vs. Culm Split',
            'value': 'M_j = 1.31 kN·m ≤ 1.60 kN·m (Fuse Yielded · Unsplit, model)',
        },
        {
            'label': 'Bay Drift & Eave Sway',
            'value': '31.64 mrad ≤ 50.00 mrad (Sway 82.3 mm, model)',
        },
        {
            'label': 'Cyclic Loop & Fuse Window',
            'value': '381.5 J/cycle · ξ_eq = 24.8% · Within Split & Sway Bounds',
        },
    ],
    'spec_plate': {
        'division': 'EXPLANATORY MODEL · DUCTILE BAMBOO–TIMBER JOINERY (NOT A DESIGN SPEC)',
        'title': 'Idealized 4-Corner Eave-and-Sill Braced Bamboo–Timber Portal Bay Under Gust Pushover (2.60 m Model)',
        'body': (
            'An explanation of a simplified 2D piecewise-bilinear mechanical model (not a structural, shelter, '
            'wind-engineering, or building-code design method; none of its assumed constants or numbers may be used '
            'on a real building, shelter, or structure) contrasting woven lashing and slender-pin rotational fuses '
            'against unbanded rigid bolts in hollow bamboo culms. Figures omit 3D turbulent vortex shedding, roof '
            'uplift suction, node-diaphragm spacing, lashing creep and moisture relaxation, cyclic pinching, P-Δ '
            'gravity buckling, and species-specific culm taper.'
        ),
        'meta': (
            'Read-abstract bibliography: Hong et al. 2019 (DOI 10.32604/jrm.2019.07647) · '
            'Yurrita & Cabrero 2021 (DOI 10.1016/j.engstruct.2021.112496) · '
            'Rebouças et al. 2022 (DOI 10.3390/buildings12020240) · '
            'Mouka, Dimitrakopoulos & Lorenzo 2022 (DOI 10.1098/rsif.2021.0913) · '
            'Aniñon & Garciano 2024 (DOI 10.3390/buildings14041126) · '
            'Assumed model values, not laboratory or code capacities'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE A.19-A · WHY BAY DAMPING PEAKS AND THEN DECLINES AS DRIFT GROWS',
        'body': (
            'Why does Jacobsen equivalent damping ξ_eq for M_y = 1.15 kN·m climb from 2.0% in the elastic regime to '
            '24.86% near v_g = 41 m/s (θ = 28.57 mrad), then ease down to 24.85% at 42 m/s and 20.29% at 52 m/s? '
            'In an isolated rigid-plastic joint (K_f = 0, α_h = 0), ξ_eq rises monotonically toward 2/π. Inside a '
            'braced frame with continuous elastic posts (K_f = 25.0 kN·m/rad) and post-yield hardening (α_h = 0.06), '
            'hysteretic loop area E_D,bay = 16 M_y (1 − α_h)(θ − θ_y) grows linearly with θ, whereas total secant '
            'strain energy E_S,bay = ½ M_tot θ includes quadratic elastic post storage 2 K_f θ². Once drift passes '
            'roughly 3.1 θ_y, elastic energy stored in the continuous posts grows faster than frictional dissipation '
            'in the four corner fuses.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.19-B · INDEPENDENT 4,000-STEP RETURN-MAPPING PATH INTEGRAL (METHOD B)',
        'body': (
            'To check that closed-form parallelogram hysteresis E_D,bay = 16 M_y (1 − α_h)(θ − θ_y) introduces no '
            'factor-of-two or hardening-factor slip, skills/architecture/a19/verify_a19_bamboo_timber_joints.py '
            'models each joint from scratch as an elastic spring K_1 = (1 − α_h) K_j in series with a Coulomb '
            'plastic slider of threshold (1 − α_h) M_y, placed in parallel with hardening spring K_2 = α_h K_j and '
            'post stiffness K_f. Method B first loads 0 → +θ to initialize plastic slip θ_p, then integrates '
            '∮ M_bay dθ across 4,000 trapezoidal increments around the stabilized closed loop +θ → −θ → +θ. At '
            'v_g = 42 m/s and M_y = 1.15 kN·m, Method B gives 381.52 J/cycle against Method A\'s 381.52 J/cycle, '
            'and rejects planted virgin-ramp, missing-(1 − α_h), and omitted-post-energy defects.'
        ),
    },
    'skill': {
        'filename': 'ductile-bamboo-timber-wind-joints-SKILL.md',
        'name': 'ductile-bamboo-timber-wind-joints',
        'description': (
            'AI-agnostic architectural mechanics skill for explaining ductile vs. brittle capacity hierarchy in '
            'idealized single-bay bamboo-timber wind frames, coupling bilinear parallel corner equilibrium, '
            'hollow-culm longitudinal split thresholds, sway bounds, and stabilized return-mapping hysteresis. '
            'An explanation of a simplified model, not a structural or wind design method.'
        ),
        'rules': [
            (
                'This is an explanation of an idealized 2D mathematical model with assumed constants, not a '
                'structural, shelter, or wind-engineering design method; none of its numbers may be used on a '
                'real building, shelter, or structure.'
            ),
            (
                'Enforce parallel corner equilibrium M_corner = F_w H / 4 = K_f theta + M_j(theta) across the '
                'closed 4-corner eave-and-sill braced portal bay, checking |4 (K_f theta + M_j) - F_w H| <= 1e-9 '
                'kN*m in elastic, ductile-yielding, and post-split monotonic states.'
            ),
            (
                'Keep the ductile fuse yield moment M_y strictly below the hollow-culm perpendicular-to-fiber '
                'splitting threshold M_split so M_j(theta) = M_y + alpha_h K_j (theta - theta_y) < M_split holds '
                'at target gust demand while bay drift satisfies theta <= theta_lim.'
            ),
            (
                'Include parallel post elastic storage 2 K_f theta^2 inside bay reference energy E_S,bay = 0.5 '
                'M_tot theta when reporting Jacobsen cyclic damping xi_eq = xi_0 + E_D,bay / (4 pi E_S,bay), and '
                'state explicitly that xi_eq is a cyclic damping metric that does not reduce static pushover theta.'
            ),
            (
                'Verify closed-form hysteresis energy E_D,bay = 16 M_y (1 - alpha_h) max(0, theta - theta_y) '
                'against an independent kinematic-hardening return-mapping path integral evaluated strictly over '
                'the stabilized closed cycle +theta -> -theta -> +theta after initial loading 0 -> +theta.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-12-24',
            'summary': (
                'REV 1.0 (Published 2026-12-24): Volume VII architecture folio continuing A.02, A.17, and E.06 with '
                'an idealized 4-corner bamboo-timber wind frame model, two-sided ductile fuse window against '
                'hollow-culm splitting and excessive sway, and stabilized return-mapping hysteresis verification.'
            ),
            'opus': (
                'Independent verification: all six cited DOIs resolved on Crossref and Scite on 2026-12-24 with '
                'zero retraction notices. Every domain paper is cited strictly for its read published abstract, '
                'all model constants are labeled assumed explanatory parameters, and every printed figure is '
                'recomputed offline by skills/architecture/a19/verify_a19_bamboo_timber_joints.py (--planted-defect).'
            ),
        },
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '19 MIN READ',
    'word_count': '4,750 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '19 MIN READ',
    'word_count': '4,750 WORDS',
    'parent_folios': ['A.02', 'A.17', 'E.06'],
    'lineage_mode': (
        'CONTINUATION · Continues A.02 Reciprocal Timber Joinery, A.17 Elastic Timber Gridshells '
        '& E.06 Hysteretic Energy Dissipation'
    ),
    'scite': dict(_SCITE),
    'why_it_matters': (
        'Like the load-limiting torsion bar inside a car seatbelt, a woven bamboo-and-pin joint yields a few '
        'milliradians early to dissipate a wind gust before a rigid bolt splits the hollow culm wall lengthwise.'
    ),
    'act1_title': 'Act I — Why hollow bamboo fails at its joints',
    'act1_dropcap': (
        'In 2019, Chaokun Hong and colleagues surveyed centuries of raw bamboo joinery alongside modern steel '
        'connectors, asking why a round hollow stalk resists heavy loads yet fails so easily at its joints. Along '
        'windy tropical coasts, light shelters combine round bamboo poles with sawn timber beams. Long bamboo fibers '
        'pull with impressive strength from end to end, yet the thin hollow wall splits along the grain when a rigid '
        'bolt pries sideways. Builders in bamboo regions answered that fragility with tight fiber lashings and '
        'slender wooden pins that slip slightly under a sudden squall. When a corner joint yields gently before the '
        'stalk cracks, the frame leans with the wind and recovers. Make the metal fastener stiffer than the hollow '
        'wall around it, however, and a storm gust can split the stalk lengthwise. Riding out the gust depends on '
        'letting the joint bend first.'
    ),
    'act1_plain_bridge': (
        'In plain words, a hollow bamboo stalk works like a bundle of strong straws glued side by side. Pull along '
        'the straws and they hold heavy loads. Pry them apart from the inside with a thick steel bolt and the wall '
        'splits lengthwise. That is why a stiffer fastener can make a bamboo and timber frame weaker in a '
        'windstorm. A woven fiber lashing paired with a slender pin acts as a mechanical fuse. Under gentle breezes '
        'the joint stays firm. When a fierce storm gust hits, the lashing gives slightly and the pin bends before '
        'the wall cracks. That controlled slip turns wind energy into friction heat while continuous posts keep the '
        'roof standing. Tie the lashing too loosely, though, and the shelter leans too far. Good joinery lives '
        'inside a middle window: yielding early enough to prevent splitting, yet firm enough to limit sway.'
    ),
    'act1_body': (
        'This page is an explanation of a simplified mathematical model, not a structural, shelter, or '
        'wind-engineering design method, and none of its assumed numbers may be used on a real building, shelter, '
        'or structure. The published papers behind this folio set the physical problem, and we cite each one solely '
        'for what its published abstract states. Chaokun Hong and colleagues (2019, DOI 10.32604/jrm.2019.07647, '
        'abstract read) note that raw bamboo has served in architecture since ancient times, yet its hollow, '
        'thin-walled geometry makes joint load transfer a central difficulty; their review surveys two traditional '
        'joinery approaches alongside bolted, steel-member, filler-reinforced, and other modern joint categories.'
        '\n\n'
        'Why does a hollow bamboo culm dislike concentrated prying at a connection? Theodora Mouka, Elias '
        'Dimitrakopoulos, and Rodolfo Lorenzo (2022, DOI 10.1098/rsif.2021.0913, abstract read) analyzed four '
        'bending failure mechanisms across Moso, Guadua, and Kao Jue bamboo culms: Brazier ovalization instability, '
        'longitudinal tension or compression, tension perpendicular to the fibers, and shear parallel to the '
        'fibers. Their abstract reports that tension perpendicular to the fibers and longitudinal compression are '
        'the critical failure mechanisms, depending on material properties and culm radius-to-thickness ratio, and '
        'that longitudinal splitting is the main cause of stiffness loss after the linear-elastic stage.'
        '\n\n'
        'In timber engineering, the same race between gentle fastener yielding and sudden wood fracture decides '
        'how a frame behaves under extreme lateral loads. Miguel Yurrita and José Manuel Cabrero (2021, DOI '
        '10.1016/j.engstruct.2021.112496, abstract read) examine dowel-type timber connections and point out that '
        'the European Yield Model assumes a ductile mechanism, yet certain multi-fastener details assumed ductile '
        'can fail in a brittle manner unless ductile and brittle modes are clearly separated. Arthur Rebouças, '
        'Zabih Mehdipour, Jorge Branco, and Paulo Lourenço (2022, DOI 10.3390/buildings12020240, abstract read) '
        'review semi-rigid moment-resisting timber frames and observe that connection ductility, rotation capacity, '
        'and energy dissipation under cyclic loading strongly govern global frame performance.'
        '\n\n'
        'Mary Joanne Aniñon and Lessandro Estelito Garciano (2024, DOI 10.3390/buildings14041126, abstract read) '
        'reviewed 62 papers published between 2003 and 2024 on raw bamboo connection techniques, emphasizing that '
        'hollow thin walls, dimensional variation, and anisotropy keep a single consensus connection out of reach '
        'while species, harvest age, treatment, node position, and failure modes remain active research questions. '
        'To make the core mechanism transparent on one page, our folio builds an idealized single-bay portal model '
        'with assumed constants where you can push wind speed and joint yield moment across both failure boundaries.'
    ),
    'act1_stakes': (
        'Why does capacity order matter so much to low-carbon shelter teams and structural learners? Intuition '
        'tempts builders to replace flexible fiber bindings or slender pins with thick, unyielding bolts in hopes '
        'of adding strength. In our assumed single-bay model at a 42 m/s storm gust, a corner joint tuned to yield '
        'at 1.15 kN·m caps its moment at 1.31 kN·m—safely below the assumed 1.60 kN·m culm-splitting threshold—while '
        'holding eave sway to 82.3 mm (31.64 mrad) and dissipating 381.5 J per full oscillation cycle. Swapping in '
        'an unbanded rigid bolt with a 2.20 kN·m yield threshold drives joint moment straight into the 1.60 kN·m '
        'wall-splitting limit at 40.30 m/s; the hollow culm splits before the bolt yields, joint resistance drops '
        'to 0.40 kN·m of residual friction, and eave sway jumps to 176.8 mm (68.00 mrad).'
    ),
    'pullquote': (
        '"In a hollow-culm frame, a joint that yields early enough protects the stalk around it; a fastener that '
        'refuses to bend hands the fracture to the bamboo wall."'
    ),
    'chronology': [
        (
            '2019',
            'Hong et al. review traditional and modern connection families for raw bamboo structures, highlighting '
            'load-transfer challenges in hollow, thin-walled culms (DOI 10.32604/jrm.2019.07647; abstract read).'
        ),
        (
            '2021',
            'Yurrita and Cabrero analyze why dowel-type timber connections require explicit discrimination between '
            'ductile fastener yielding and brittle wood failure modes (DOI 10.1016/j.engstruct.2021.112496; abstract read).'
        ),
        (
            '2022',
            'Mouka, Dimitrakopoulos, and Lorenzo model bamboo culm bending failure modes, identifying perpendicular '
            'fiber tension and longitudinal splitting as primary stiffness-loss drivers (DOI 10.1098/rsif.2021.0913; abstract read).'
        ),
        (
            '2022',
            'Rebouças et al. review semi-rigid moment-resisting timber connections, linking joint rotation capacity '
            'and cyclic energy dissipation to frame robustness (DOI 10.3390/buildings12020240; abstract read).'
        ),
        (
            '2024',
            'Aniñon and Garciano synthesize 62 raw-bamboo connection studies from 2003 to 2024, mapping failure-mode '
            'and standardization gaps (DOI 10.3390/buildings14041126; abstract read).'
        ),
    ],
    'act2_title': 'Act II — Seatbelt Spools, Fuse Hierarchy, and the Two-Sided Sway Window',
    'act2_analogy': (
        'Pull steadily on a modern car seatbelt and the webbing glides out; yank it hard and a lock catches, yet '
        'inside the reel sits a calibrated torsion bar called a load-limiter. During a severe jolt, that metal bar '
        'twists at a chosen force so the strap pays out a few controlled centimeters instead of snapping collarbones '
        'while the airbag cushions the torso. A woven lashing and slender hardwood pin play that same fuse role '
        'between a diagonal knee brace and a hollow bamboo post: they slip and bend at a bounded moment so radial '
        'prying stays below the stalk\'s splitting threshold while continuous posts carry the rest. Where this '
        'picture stops: a seatbelt torsion bar twists once in a single crash direction, whereas a shelter joint '
        'must rock back and forth through repeated wind gusts without losing its clamping grip.'
    ),
    'act2_plain_primer': (
        'Two sliders drive the technical observatory below. Peak Wind Gust Speed sets the lateral storm squall '
        'pushing against the eave, from a strong 15 m/s wind up to a severe 55 m/s gust. Joint Yield Moment sets '
        'the turning effort where each woven lashing and pin fuse begins to slip, from a loose 0.50 kN·m binding up '
        'to a rigid 2.40 kN·m bolt. Watch the second readout compare peak joint moment against the assumed 1.60 kN·m '
        'culm-splitting ceiling, while the third readout tracks frame drift against the 50.00 mrad sway limit.'
    ),
    'distill_diagram': {
        'analogy_title': 'Seatbelt Load-Limiter Fuse vs. Hollow Culm Wall',
        'analogy_sub': 'Controlled joint slip caps radial prying before tension across the bamboo fibers splits the wall',
        'force_a_title': 'Peak Wind Gust Speed',
        'force_a_sub': 'Lateral wind pressure grows with speed squared, driving overturning demand across all four corners',
        'force_b_title': 'Joint Yield Moment',
        'force_b_sub': 'Higher yield stiffens the bay against sway, yet setting it above 1.60 kN·m triggers brittle splitting',
        'threshold_title': 'Two-Sided Capacity & Sway Fuse Window',
        'threshold_pass': 'At 42 m/s, M_y between 0.52 and 1.55 kN·m prevents culm split (≤ 1.60) and limits drift (≤ 50 mrad)',
        'threshold_fail': 'Below 0.52 kN·m sways past 50 mrad; at or above 1.60 kN·m splits the culm and jumps to 68.00 mrad',
    },
    'act2_intuition': (
        'Start with how wind force enters the idealized frame. Consider a single rectangular bay of eave height '
        'H = 2.60 m, span B = 3.60 m, and frame spacing s = 2.00 m, closed at top and bottom by eave and sill beams '
        'with four identical knee-braced corners. Assigning the upper half of the windward wall panel '
        '(A_eave = ½ H s = 2.60 m²) to the eave level—while the lower half transfers directly into the sill '
        'foundation—gives dynamic gust pressure q_g = ½ ρ_a v_g² (assumed ρ_a = 1.225 kg/m³) and horizontal eave '
        'load F_w = C_p q_g A_eave under an assumed net pressure coefficient C_p = 1.15. At v_g = 42 m/s, '
        'q_g = 1080.45 Pa and F_w = 3.231 kN, producing total overturning demand M_tot = F_w H = 8.399 kN·m. '
        'Under a small virtual sway angle δθ, external work F_w (H δθ) balances internal work across the four '
        'symmetric corners, giving per-corner moment demand M_corner = M_tot / 4 = 2.100 kN·m.'
    ),
    'act2_deepening': (
        'At each corner, two load paths act in parallel: the continuous vertical post and beam bending backbone '
        'with assumed rotational stiffness K_f = 25.0 kN·m/rad, and the knee-brace connection with initial '
        'rotational stiffness K_j = 120.0 kN·m/rad, yield moment M_y, and post-yield kinematic hardening ratio '
        'α_h = 0.06. Below the yield rotation θ_y = M_y / K_j, both paths remain elastic, so bay drift is '
        'θ = M_corner / (K_f + K_j) and the joint carries 120 / 145 = 82.8% of the corner moment. In a 25 m/s gust (90 km/h; M_corner = 0.744 kN·m), well below the storm cases, a woven joint with M_y = 1.15 kN·m stays elastic at θ = 5.13 mrad '
        '(13.3 mm sway) and M_j = 0.616 kN·m.'
        '\n\n'
        'Once M_corner exceeds (K_f + K_j) θ_y, a ductile joint with M_y < M_split = 1.60 kN·m enters its '
        'plastic fuse plateau: M_j(θ) = M_y + α_h K_j (θ − θ_y). Solving parallel equilibrium '
        'K_f θ + M_j(θ) = M_corner gives θ = [M_corner − M_y (1 − α_h)] / (K_f + α_h K_j). Because the joint '
        'tangent stiffness drops from 120.0 to α_h K_j = 7.20 kN·m/rad after yielding, incremental storm demand '
        'shifts smoothly onto the continuous posts (K_f = 25.0 kN·m/rad) while radial prying inside the bamboo '
        'joint rises very slowly. At v_g = 42 m/s and M_y = 1.15 kN·m, drift settles at θ = 31.64 mrad (82.3 mm) '
        'and joint moment reaches only M_j = 1.309 kN·m, leaving a 0.291 kN·m margin below the assumed 1.60 kN·m '
        'hollow-culm splitting limit.'
        '\n\n'
        'What happens if a builder substitutes an unbanded rigid bolt whose yield moment M_y = 2.20 kN·m sits '
        'above M_split = 1.60 kN·m? The bolt refuses to yield, so M_j climbs along the steep elastic slope '
        '(120 / 145) M_corner until it strikes M_split = 1.60 kN·m at M_corner = 1.933 kN·m, corresponding to '
        'critical wind speed v_split = 40.30 m/s. Under our monotonic peak-split model, longitudinal cracking of '
        'the culm wall drops joint clamping to an assumed residual friction plateau M_res = 0.25 M_split = 0.40 '
        'kN·m with zero post-split rotational stiffness. At 42 m/s, the remaining 1.700 kN·m per corner dumps '
        'onto the bare posts alone, driving drift to θ = 1.700 / 25.0 = 68.00 mrad (176.8 mm)—more than double '
        'the woven fuse\'s 31.64 mrad sway.'
        '\n\n'
        'Beside static pushover equilibrium, our composite model evaluates cyclic hysteretic energy dissipation '
        'for an unsplit bay oscillating symmetrically between +θ and −θ. Each kinematic-hardening joint traces a '
        'parallelogram of area E_D,joint = 4 M_y (1 − α_h)(θ − θ_y), so four corners dissipate '
        'E_D,bay = 16 M_y (1 − α_h)(θ − θ_y) = 381.52 J per cycle at 42 m/s and M_y = 1.15 kN·m. Pairing that loop '
        'area with Jacobsen\'s equivalent viscous damping ratio ξ_eq = ξ_0 + E_D,bay / (4π E_S,bay)—where '
        'E_S,bay = ½ M_tot θ = 132.88 J is total bay secant energy and ξ_0 = 0.020 is assumed bare-frame '
        'damping—yields ξ_eq = 24.85% (as disclosed beside the governing equations, this combines static pushover '
        'amplitude with Jacobsen\'s cyclic ratio rather than integrating stochastic dynamic wind time-histories).'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Flip Woven Fuse to Rigid Bolt at 42 m/s): Start at the default 42 m/s storm gust and '
            'Joint Yield Moment M_y = 1.15 kN·m, where M_j = 1.31 kN·m ≤ 1.60 kN·m, bay drift is 31.64 mrad '
            '(82.3 mm ≤ 130.0 mm), and cyclic loop dissipation reaches 381.5 J/cycle (ξ_eq = 24.8%). Now drag '
            'Joint Yield Moment up to 1.60 kN·m or 2.20 kN·m: elastic joint prying hits the 1.60 kN·m hollow-culm '
            'splitting threshold before fastener yield, cyclic fuse dissipation drops to 0.0 J/cycle, and post-split '
            'drift jumps to 68.00 mrad (176.8 mm).'
        ),
        (
            'Experiment 2 (Test the Lower Slack-Lashing Sway Floor at 42 m/s): Keep Peak Wind Gust Speed at 42 m/s '
            'and lower Joint Yield Moment from 1.15 kN·m down to 0.55 kN·m (drift 49.16 mrad ≤ 50.00 mrad, still '
            'inside the model window), then step once more to 0.50 kN·m. The culm remains unsplit (M_j = 0.83 kN·m '
            '≤ 1.60 kN·m), yet early slip lets bay drift reach 50.62 mrad (131.6 mm), crossing the 50.00 mrad '
            'shelter sway ceiling and marking the lower edge of the 42 m/s half-open fuse window M_y ∈ [0.5211, 1.5490) kN·m.'
        ),
        (
            'Experiment 3 (Trace the Non-Monotonic Jacobsen Damping Peak Across Gust Speeds): Reset Joint Yield '
            'Moment to 1.15 kN·m and sweep Peak Wind Gust Speed upward from 25 m/s (elastic, drift 5.13 mrad, '
            'E_D,bay = 0.0 J/cycle, ξ_eq = 2.0%) to 36 m/s (ξ_eq = 16.8%), 41 m/s (interior peak ξ_eq = 24.9%), '
            'and 52 m/s (drift 66.39 mrad, M_j = 1.56 kN·m, ξ_eq = 20.3%), watching quadratic elastic post storage '
            '2 K_f θ² overtake linear joint hysteresis at extreme sway.'
        ),
    ],
    'act4_title': 'Act IV — 2024 Raw-Bamboo Connection Frontiers, Honest Omissions, and Open Questions',
    'act4_human_ai': (
        'During pre-build review of this folio, two independent pitfalls surfaced before a line of solver code '
        'shipped. First, an early parameter draft set the default gust at 38 m/s with an assumed 1.85 kN·m split '
        'limit; checking the parallel stiffness ratio 120 / (28 + 120) showed that even an unyielding bolt reached '
        'only 1.39 kN·m at 38 m/s, leaving the brittle-split comparison inactive on first load. Re-centering the '
        'illustrative benchmark at 42 m/s with K_f = 25.0 kN·m/rad and M_split = 1.60 kN·m makes all three regimes '
        '(slack sway at 0.50, ductile fuse at 1.15, and brittle split at 2.20 kN·m) directly testable at one wind '
        'speed. Second, integrating return-mapping work from zero rotation includes the virgin loading ramp on top '
        'of the closed cycle; our verifier skills/architecture/a19/verify_a19_bamboo_timber_joints.py loads '
        '0 → +θ first, integrates ∮ M_bay dθ strictly around the stabilized +θ → −θ → +θ loop, and fails '
        'deterministically when the virgin-ramp defect is planted.'
    ),
    'act4_deepening': (
        'Recent structural reviews underscore both why raw-bamboo joinery attracts low-carbon engineering attention '
        'and why simplified models cannot substitute for physical testing. In their 2024 synthesis of 62 studies '
        'spanning 2003 to 2024, Aniñon and Garciano (DOI 10.3390/buildings14041126, abstract read) emphasize that '
        'bamboo\'s hollow thin-walled cross-section, natural taper, and directional fiber anisotropy complicate '
        'connection design, leaving preferred joint detailing unsettled across species, harvest ages, preservation '
        'treatments, and node distances. Hong and colleagues (2019, DOI 10.32604/jrm.2019.07647, abstract read) '
        'likewise categorize filler-reinforced, steel-member, bolted, and traditional joints as complementary '
        'attempts to spread concentrated bearing forces without splitting the culm wall.'
        '\n\n'
        'Compare how related capacity-hierarchy ideas appear across adjacent folios in this archive. In Folio A.02 '
        'and Folio A.17, slender timber laths and shear blocks trade forming flexibility against post-locked '
        'composite stiffness so bending stresses stay below wood fracture bounds. In Folio E.06, seismic base '
        'isolators concentrate cyclic hysteretic energy dissipation inside dedicated lead-rubber cores so hospital '
        'superstructures above remain elastic. Across all three settings, placing a predictable, replaceable '
        'energy-dissipating fuse below the brittle fracture threshold of the primary member protects the global '
        'load path.'
        '\n\n'
        'Every omission in our two-slider portal calculation deserves plain naming. Real coastal windstorms exert '
        ' fluctuating roof-uplift suction, internal pressurization when an opening breaches, and 3D torsional '
        'buffeting rather than a single horizontal eave force. Real rattan, coir, or synthetic lashings experience '
        'hysteretic pinching—where slackened wraps lose stiffness near zero rotation until re-engaged—along with '
        'humidity-driven swelling, drying shrinkage, and long-term creep relaxation. In full-culm carpentry, '
        'placing a pin near an intact nodal diaphragm or wrapping an external circumferential clamping band around '
        'the bolt zone alters the perpendicular-to-fiber splitting threshold examined analytically by Mouka, '
        'Dimitrakopoulos, and Lorenzo (2022, DOI 10.1098/rsif.2021.0913, abstract read).'
        '\n\n'
        'Hypothesis (Tier T1–T2 explanatory model): in a parallel-backbone portal bay with brittle member-splitting '
        'ceiling M_split, bounding connection yield inside M_y ∈ [M_{y,min}(v_g), M_{y,max}(v_g)) preserves post '
        'load-carrying continuity while generating bounded cyclic damping that peaks at intermediate ductility '
        'before quadratic backbone strain energy dominates. This simplified model would be falsified for a real '
        'frame if (1) cyclic lashing pinching cuts loop area far below the kinematic-hardening parallelogram, '
        '(2) roof uplift or P-Δ gravity moments govern failure before lateral eave sway, or (3) low-cycle fatigue '
        'splits the culm below monotonic M_split. Physical cyclic testing under recognized bamboo and timber '
        'standards remains indispensable before any real construction.'
    ),
    'cf_bridge': '',
    'sources': [
        (
            'Hong, C., Li, H., Lorenzo, R., Wu, G., Corbi, I., Corbi, O., Xiong, Z., Yang, D., & Zhang, H. (2019). '
            'Review on Connections for Original Bamboo Structures. Journal of Renewable Materials, 7(8), 713–730. '
            'DOI: 10.32604/jrm.2019.07647.'
        ),
        (
            'Yurrita, M., & Cabrero, J. M. (2021). On the need of distinguishing ductile and brittle failure modes '
            'in timber connections with dowel-type fasteners. Engineering Structures, 242, 112496. '
            'DOI: 10.1016/j.engstruct.2021.112496.'
        ),
        (
            'Rebouças, A. S., Mehdipour, Z., Branco, J. M., & Lourenço, P. B. (2022). Ductile Moment-Resisting '
            'Timber Connections: A Review. Buildings, 12(2), 240. DOI: 10.3390/buildings12020240.'
        ),
        (
            'Mouka, T., Dimitrakopoulos, E. G., & Lorenzo, R. (2022). Insight into the behaviour of bamboo culms '
            'subjected to bending. Journal of The Royal Society Interface, 19(189), 20210913. '
            'DOI: 10.1098/rsif.2021.0913.'
        ),
        (
            'Aniñon, M. J. C., & Garciano, L. E. O. (2024). Advances in Connection Techniques for Raw Bamboo '
            'Structures—A Review. Buildings, 14(4), 1126. DOI: 10.3390/buildings14041126.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations '
            'and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, '
            '2(3), 882–898. DOI: 10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Single-bay bamboo and timber portal '
        'frame flexing under wind gust load beside joint moment, drift, and Jacobsen damping bars">\n'
        '            <text x="42" y="21" font-size="10.2" font-weight="600" fill="currentColor">4-Corner Braced Portal Bay (H = 2.60 m)</text>\n'
        '            <line x1="56" y1="172" x2="316" y2="172" stroke="currentColor" stroke-opacity="0.35" stroke-width="1.6"/>\n'
        '            <line x1="88.0" y1="170" x2="256.0" y2="170" stroke="var(--tp-sienna)" stroke-width="3.2"/>\n'
        '            <line id="tp-a19-post-l" x1="88.0" y1="170" x2="108.6" y2="54" stroke="var(--tp-sienna)" stroke-width="4.0"/>\n'
        '            <line id="tp-a19-post-r" x1="256.0" y1="170" x2="276.6" y2="54" stroke="var(--tp-sienna)" stroke-width="4.0"/>\n'
        '            <line id="tp-a19-eave" x1="108.6" y1="54" x2="276.6" y2="54" stroke="var(--tp-sienna)" stroke-width="3.6"/>\n'
        '            <line x1="42" y1="54" x2="96" y2="54" stroke="var(--tp-prussian)" stroke-width="2.2"/>\n'
        '            <circle cx="88.0" cy="170" r="4.8" fill="var(--tp-verdigris)"/>\n'
        '            <circle cx="256.0" cy="170" r="4.8" fill="var(--tp-verdigris)"/>\n'
        '            <circle id="tp-a19-node-tl" cx="108.6" cy="54" r="4.8" fill="var(--tp-verdigris)"/>\n'
        '            <circle id="tp-a19-node-tr" cx="276.6" cy="54" r="4.8" fill="var(--tp-verdigris)"/>\n'
        '            <text id="tp-a19-frame-lbl" x="42" y="191" font-size="8.6" fill="currentColor">v_g = 42 m/s · M_y = 1.15 kN·m · Sway 82.3 mm</text>\n'
        '            <line x1="352" y1="24" x2="352" y2="190" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="368" y="21" font-size="10.2" font-weight="600" fill="currentColor">Moment vs. 1.60 Split, Drift &amp; Damping</text>\n'
        '            <line x1="368" y1="176" x2="656" y2="176" stroke="currentColor" stroke-opacity="0.35"/>\n'
        '            <line x1="372" y1="80" x2="452" y2="80" stroke="var(--tp-minium)" stroke-width="1.4" stroke-dasharray="3,3"/>\n'
        '            <rect id="tp-a19-mj-bar" x="386" y="97" width="48" height="79" rx="2" fill="var(--tp-prussian)" fill-opacity="0.72"/>\n'
        '            <rect id="tp-a19-drift-bar" x="486" y="129" width="48" height="47" rx="2" fill="var(--tp-sienna)" fill-opacity="0.72"/>\n'
        '            <rect id="tp-a19-xi-bar" x="586" y="87" width="48" height="89" rx="2" fill="var(--tp-verdigris)" fill-opacity="0.72"/>\n'
        '            <text id="tp-a19-mj-lbl" x="410" y="90" text-anchor="middle" font-size="8.8" fill="var(--tp-prussian)">1.31 kN·m</text>\n'
        '            <text id="tp-a19-drift-lbl" x="510" y="122" text-anchor="middle" font-size="8.8" fill="var(--tp-sienna)">31.64 mrad</text>\n'
        '            <text id="tp-a19-xi-lbl" x="610" y="80" text-anchor="middle" font-size="8.8" fill="var(--tp-verdigris)">24.8%</text>\n'
        '            <text x="410" y="190" text-anchor="middle" font-size="8.5" fill="currentColor">Joint M_j</text>\n'
        '            <text x="510" y="190" text-anchor="middle" font-size="8.5" fill="currentColor">Drift θ</text>\n'
        '            <text x="610" y="190" text-anchor="middle" font-size="8.5" fill="currentColor">Damping ξ_eq</text>\n'
        '            <text id="tp-a19-status-lbl" x="42" y="209" font-size="9.2" fill="var(--tp-verdigris)">Ductile Fuse Active (≤ 1.60 kN·m &amp; ≤ 50.00 mrad) · Model Only (Not a Design Method)</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Bamboo post and teak beam lashed with woven rattan and a wood pin, with diagonal brace and mist streams at dusk.'
    ),
    'caption': (
        'Conceptual Vision Plate A.19-V (Imagining What It Would Look Like) · AI-generated illustration of a '
        'full-scale golden bamboo post and sawn teak beam bound with a diamond rattan cross-weave, hardwood pin, '
        'and diagonal bamboo knee brace inside a dusk wind-testing bay with mist streamlines: a loose architectural '
        'picture of flexible woven joinery. It is not a built shelter, wind-tunnel test, or structural design '
        'specification.'
    ),
}

DISPATCH = {
    'kicker': 'TECTONIC JOINERY DISPATCH · HONG 2019 · MOUKA 2022 · ANIÑON & GARCIANO 2024',
    'headline': 'A Softer Woven Joint Protects Hollow Bamboo Culms Where an Unyielding Bolt Splits the Wall',
    'body': (
        'In Folio A.19\'s idealized 4-corner portal bay at a 42 m/s gust, a woven/dowel fuse yielding at 1.15 kN·m '
        'caps joint moment at 1.31 ≤ 1.60 kN·m, holds drift to 31.64 mrad (82.3 mm), and dissipates 381.5 J/cycle '
        '(ξ_eq = 24.8%), whereas a rigid 2.20 kN·m bolt triggers longitudinal culm splitting at 40.30 m/s. '
        'An explanation of a simplified model, not a design method.'
    ),
}

META_3D = (
    'Bamboo–Timber Frame Drift & Hysteretic Damping Surface Across Gust Speed and Fuse Yield Moment',
    'X: Peak Wind Gust Speed v_g (m/s) · Z: Joint Yield Moment M_y (kN·m) · Y: Cyclic Damping & Split Cliff',
)

ES_TRANSLATION = {
    'title_es': (
        'Marcos de Bambú y Madera con Juntas Tejidas ante el Viento: Jerarquía de Fusible Rotacional, '
        'Resguardo contra Rajadura del Culmo e Histéresis Cíclica'
    ),
    'subtitle_es': (
        'Continuación de A.02/A.17 en uniones de madera y E.06 en disipación histerética con una explicación de '
        'cómo los amarres tejidos y pasadores esbeltos fluyen debajo del umbral de rajadura de una caña hueca de '
        'bambú ante ráfagas, revisada por dos métodos mientras la aeroelasticidad 3D y la humedad quedan abiertas.'
    ),
    'act1_title_es': 'Acto I — Por qué el bambú hueco falla en sus uniones',
    'why_es': (
        'Como el limitador de carga de un cinturón de seguridad, una junta tejida cede unos milirradianes a tiempo '
        'para disipar la ráfaga antes de que un herraje rígido raje a lo largo la pared hueca del bambú.'
    ),
    'bridge_es': (
        'Continúa A.02, A.17 y E.06: explicación de un modelo simplificado de marco de una crujía, no es un método '
        'de diseño estructural ni de viento.'
    ),
    'plain_es': (
        'En palabras sencillas, un culmo o caña hueca de bambú trabaja como un manojo de popotes resistentes '
        'pegados uno junto a otro. Si jalas a lo largo de las fibras, soportan cargas grandes. Si haces palanca '
        'desde adentro con un perno grueso de acero, la pared delgada se raja a lo largo. Por eso un conector más '
        'rígido puede volver más frágil un marco de bambú y madera durante una tormenta. Un amarre tejido con '
        'pasador esbelto funciona como fusible mecánico. Con brisa suave la esquina permanece firme. Cuando golpea '
        'una ráfaga fuerte, el amarre cede un poco y el pasador se dobla antes de rajar la pared. Ese giro '
        'controlado convierte energía del viento en calor por fricción mientras los postes continuos sostienen el '
        'techo. Si dejas el amarre muy flojo, el refugio se inclina demasiado. La buena unión vive en una ventana '
        'intermedia: cede a tiempo para evitar la rajadura y sujeta lo suficiente para limitar el vaivén.'
    ),
    'deep_es': (
        'En el pórtico cerrado de 4 esquinas arriostradas del Folio A.19 (H = 2.60 m, s = 2.00 m, A_eave = 2.60 m², '
        'K_f = 25.0 y K_j = 120.0 kN·m/rad, α_h = 0.06, límite asumido de rajadura M_split = 1.60 kN·m), una ráfaga '
        'v_g = 42 m/s aplica F_w = 3.23 kN y M_corner = 2.10 kN·m por esquina. Con fusible tejido M_y = 1.15 kN·m, '
        'la junta fluye en θ_y = 9.58 mrad, topa M_j = 1.31 ≤ 1.60 kN·m, contiene la deriva en 31.64 ≤ 50.00 mrad '
        '(82.3 mm) y disipa 381.5 J/ciclo (ξ_eq = 24.8%, cotejado por mapeo de retorno de 4,000 pasos). Un perno '
        'rígido M_y = 2.20 kN·m raja el culmo a 40.30 m/s y salta a 68.00 mrad. Esta página es una explicación de '
        'un modelo simplificado, no es un método de diseño, y ninguno de sus números supuestos puede usarse en una '
        'estructura, vivienda o refugio real.'
    ),
    'act1_dropcap_es': (
        'En 2019, Chaokun Hong y sus colegas revisaron siglos de carpintería en bambú natural junto a conectores '
        'modernos de acero, preguntándose por qué una caña hueca resiste grandes cargas pero falla con tanta '
        'facilidad en sus uniones. En litorales tropicales ventosos, las cubiertas ligeras combinan culmos redondos '
        'con vigas de madera aserrada. Las fibras largas del bambú soportan gran tracción de extremo a extremo, pero '
        'su pared delgada y hueca se raja a lo largo cuando un perno rígido hace palanca lateral. Quienes construyen '
        'con bambú respondieron a esa fragilidad mediante amarres tejidos tensos y pasadores esbeltos de madera dura '
        'que ceden ligeramente ante una turbonada. Cuando la unión fluye con suavidad antes de agrietar la caña, el '
        'marco acompaña la ráfaga y recupera su aplomo. Si vuelves el conector más rígido que la pared hueca, la '
        'tormenta abre el tallo a lo largo. Resistir el viento depende de dejar que la junta se doble primero.'
    ),
    'act1_body_es': (
        'Esta página es una explicación de un modelo matemático simplificado, no es un método de diseño '
        'estructural, de refugios ni de ingeniería de viento, y ninguno de sus números supuestos puede usarse en '
        'una estructura, vivienda o refugio real. Los artículos científicos detrás de este folio plantean el '
        'problema físico, y citamos cada uno únicamente por lo que expone su resumen publicado. Chaokun Hong y '
        'colegas (2019, DOI 10.32604/jrm.2019.07647, resumen leído) señalan que el bambú natural se usa en '
        'arquitectura desde tiempos antiguos, pero su pared hueca y delgada convierte la transferencia de carga en '
        'las uniones en una dificultad central; su revisión describe dos métodos tradicionales junto a cuatro '
        'categorías modernas con pernos, piezas de acero, relleno reforzado y otros conectores.'
        '\n\n'
        '¿Por qué una caña hueca de bambú resiente el apalancamiento concentrado en un nudo? Theodora Mouka, Elias '
        'Dimitrakopoulos y Rodolfo Lorenzo (2022, DOI 10.1098/rsif.2021.0913, resumen leído) analizaron cuatro '
        'mecanismos de falla por flexión en culmos de bambú Moso, Guadua y Kao Jue: ovalización de Brazier, '
        'tracción o compresión longitudinal, tracción perpendicular a las fibras y cortante paralelo a las fibras. '
        'Su resumen concluye que la tracción perpendicular a las fibras y la compresión longitudinal son los '
        'mecanismos críticos según las propiedades y la esbeltez radio-espesor, y que la rajadura longitudinal es '
        'la causa principal de pérdida de rigidez tras la etapa elástica.'
        '\n\n'
        'En estructuras de madera, esa misma competencia entre fluencia dúctil del pasador y fractura frágil decide '
        'la respuesta ante cargas laterales extremas. Miguel Yurrita y José Manuel Cabrero (2021, DOI '
        '10.1016/j.engstruct.2021.112496, resumen leído) estudian uniones de madera tipo clavija y advierten que '
        'el Modelo Europeo de Fluencia presupone un mecanismo dúctil, pero ciertos detalles con múltiples '
        'conectores pueden fallar de modo frágil si no se separan con claridad ambos regímenes. Arthur Rebouças, '
        'Zabih Mehdipour, Jorge Branco y Paulo Lourenço (2022, DOI 10.3390/buildings12020240, resumen leído) '
        'revisan marcos de madera resistentes a momento con uniones semirrígidas y destacan que la ductilidad, la '
        'capacidad de rotación y la disipación de energía bajo carga cíclica gobiernan el desempeño global.'
        '\n\n'
        'Mary Joanne Aniñon y Lessandro Estelito Garciano (2024, DOI 10.3390/buildings14041126, resumen leído) '
        'revisaron 62 artículos publicados entre 2003 y 2024 sobre uniones en bambú rollizo, subrayando que la '
        'geometría hueca de pared delgada, la variación dimensional y la anisotropía mantienen abierto el consenso '
        'sobre una conexión preferida mientras siguen investigándose especie, edad de corte, tratamiento, posición '
        'de nudos y modos de falla. Para explicar el mecanismo físico con transparencia, este folio construye un '
        'modelo idealizado de pórtico de una crujía con constantes supuestas donde puedes explorar ambos límites.'
    ),
    'act1_stakes_es': (
        '¿Por qué importa tanto el orden de resistencia para quienes estudian arquitectura ligera de bajo carbono? '
        'La intuición suele empujar a sustituir amarres flexibles o pasadores delgados por pernos gruesos e '
        'indeformables buscando mayor fuerza. En nuestro modelo idealizado bajo una ráfaga de 42 m/s, una esquina '
        'calibrada para fluir en 1.15 kN·m topa su momento en 1.31 kN·m —debajo del umbral supuesto de rajadura de '
        '1.60 kN·m—, mantiene el desplazamiento de alero en 82.3 mm (31.64 mrad) y disipa 381.5 J por ciclo '
        'completo. Cambiar esa junta por un perno rígido sin zuncho con fluencia en 2.20 kN·m lleva el momento '
        'directo al límite de rajadura de 1.60 kN·m desde los 40.30 m/s; la caña se abre antes de doblar el perno, '
        'el agarre cae a 0.40 kN·m de fricción residual y la deriva salta a 176.8 mm (68.00 mrad).'
    ),
    'pullquote_es': (
        '"En un marco de bambú hueco, una junta que cede a tiempo protege al tallo que la rodea; un herraje que se '
        'niega a doblarse le entrega la fractura a la pared del culmo."'
    ),
    'act2_analogy_es': (
        'Jala despacio el cinturón de seguridad de un auto moderno y la cinta sale con suavidad; da un tirón brusco '
        'y el trinquete traba, pero dentro del carrete hay una barra calibrada de torsión llamada limitador de '
        'carga. Ante una sacudida severa, esa barra gira a una fuerza elegida para soltar unos centímetros '
        'controlados de cinta en lugar de fracturar las costillas mientras la bolsa de aire recibe al torso. Un '
        'amarre tejido con pasador esbelto de madera dura cumple ese mismo papel de fusible entre el arriostramiento '
        'diagonal y el poste hueco de bambú: desliza y se curva a un momento acotado para que el apalancamiento '
        'radial quede debajo de la rajadura del tallo mientras los postes continuos toman el resto. Aquí termina '
        'la comparación: la barra del cinturón gira una sola vez en un choque, mientras que la junta del refugio '
        'debe mecerse de ida y vuelta ante decenas de ráfagas sin perder su apriete.'
    ),
    'act2_plain_primer_es': (
        'Dos deslizadores gobiernan el panel técnico inferior. Ráfaga Máxima de Viento ajusta el empuje lateral '
        'sobre el alero, desde un viento fuerte de 15 m/s hasta una tormenta severa de 55 m/s. Momento de Fluencia '
        'ajusta el giro donde cada amarre tejido y pasador empieza a ceder, desde un atado suelto de 0.50 kN·m '
        'hasta un perno rígido de 2.40 kN·m. Observa en la segunda lectura cómo se compara el momento de la junta '
        'contra el tope supuesto de rajadura de 1.60 kN·m, y en la tercera cómo responde el giro frente a 50.00 mrad.'
    ),
    'act2_intuition_es': (
        'Empieza por cómo entra el empuje del viento al marco idealizado. Toma una crujía rectangular de altura de '
        'alero H = 2.60 m, claro B = 3.60 m y separación entre marcos s = 2.00 m, cerrada arriba y abajo por vigas '
        'de alero y solera con cuatro esquinas idénticas arriostradas por tornapuntas. Al asignar la mitad superior '
        'del tablero de fachada (A_eave = ½ H s = 2.60 m²) al nivel del alero —mientras la mitad inferior descarga '
        'directo en la cimentación— obtenemos una presión dinámica de ráfaga q_g = ½ ρ_a v_g² (con ρ_a = 1.225 '
        'kg/m³ supuesto) y una fuerza horizontal en el alero F_w = C_p q_g A_eave bajo un factor neto supuesto '
        'C_p = 1.15. Con v_g = 42 m/s resultan q_g = 1080.45 Pa y F_w = 3.231 kN, generando un momento total de '
        'volteo M_tot = F_w H = 8.399 kN·m. Por trabajo virtual ante un giro pequeño δθ, las cuatro esquinas '
        'simétricas reparten M_corner = M_tot / 4 = 2.100 kN·m cada una.'
    ),
    'act2_deepening_es': (
        'En cada esquina trabajan dos trayectorias en paralelo: el esqueleto continuo de postes y vigas con rigidez '
        'rotacional supuesta K_f = 25.0 kN·m/rad, y la junta del tornapunta con rigidez inicial K_j = 120.0 '
        'kN·m/rad, momento de fluencia M_y y razón de endurecimiento cinemático posfluencia α_h = 0.06. Debajo del '
        'giro de fluencia θ_y = M_y / K_j, ambas ramas siguen elásticas, así que la deriva vale '
        'θ = M_corner / (K_f + K_j) y la junta toma 120 / 145 = 82.8% del momento de esquina. Con una ráfaga de 25 m/s (90 km/h; M_corner = 0.744 kN·m), muy por debajo de los casos de tormenta, una junta tejida con M_y = 1.15 kN·m permanece elástica en '
        'θ = 5.13 mrad (13.3 mm de desplazamiento) y M_j = 0.616 kN·m.'
        '\n\n'
        'Cuando M_corner rebasa (K_f + K_j) θ_y, una unión dúctil con M_y < M_split = 1.60 kN·m entra en su meseta '
        'de fusible plástico: M_j(θ) = M_y + α_h K_j (θ − θ_y). Al despejar el equilibrio paralelo '
        'K_f θ + M_j(θ) = M_corner resulta θ = [M_corner − M_y (1 − α_h)] / (K_f + α_h K_j). Como la rigidez '
        'tangente de la junta baja de 120.0 a α_h K_j = 7.20 kN·m/rad tras fluir, el incremento de tormenta pasa '
        'con suavidad a los postes continuos (K_f = 25.0 kN·m/rad) mientras el apalancamiento radial dentro del '
        'bambú sube muy despacio. Con v_g = 42 m/s y M_y = 1.15 kN·m, el giro queda en θ = 31.64 mrad (82.3 mm) y '
        'el momento de la junta llega apenas a M_j = 1.309 kN·m, conservando un margen de 0.291 kN·m debajo del '
        'umbral supuesto de rajadura de 1.60 kN·m.'
        '\n\n'
        '¿Qué ocurre si colocas un perno rígido sin zuncho cuyo momento de fluencia M_y = 2.20 kN·m supera '
        'M_split = 1.60 kN·m? El perno no cede, así que M_j sube por la pendiente elástica (120 / 145) M_corner '
        'hasta chocar contra M_split = 1.60 kN·m en M_corner = 1.933 kN·m, correspondiente a una velocidad crítica '
        'v_split = 40.30 m/s. En nuestro modelo monotónico de pico tras rajadura, la fisura longitudinal de la '
        'pared del culmo reduce el agarre de la junta a una fricción residual supuesta M_res = 0.25 M_split = 0.40 '
        'kN·m con rigidez rotacional nula posrajadura. A 42 m/s, los 1.700 kN·m restantes por esquina caen de '
        'golpe sobre los postes solos y elevan la deriva a θ = 1.700 / 25.0 = 68.00 mrad (176.8 mm), más del doble '
        'de los 31.64 mrad del fusible tejido.'
        '\n\n'
        'Junto al equilibrio estático de empuje, nuestro modelo compuesto calcula la energía histerética disipada '
        'en un ciclo simétrico entre +θ y −θ cuando el culmo no se raja. Cada junta con endurecimiento cinemático '
        'describe un paralelogramo de área E_D,joint = 4 M_y (1 − α_h)(θ − θ_y), por lo que las cuatro esquinas '
        'disipan E_D,bay = 16 M_y (1 − α_h)(θ − θ_y) = 381.52 J por ciclo a 42 m/s y M_y = 1.15 kN·m. Al combinar '
        'esa área con la razón de amortiguamiento viscoso equivalente de Jacobsen ξ_eq = ξ_0 + E_D,bay / (4π '
        'E_S,bay) —donde E_S,bay = ½ M_tot θ = 132.88 J es la energía secante total de la crujía y ξ_0 = 0.020 el '
        'amortiguamiento base supuesto— obtenemos ξ_eq = 24.85% (como se aclara junto a las ecuaciones, este '
        'indicador cíclico complementa el empuje estático sin sustituir historias dinámicas de viento).'
    ),
    'act4_human_ai_es': (
        'Durante la revisión previa a programar este folio aparecieron dos trampas mecánicas antes de publicar una '
        'sola línea de código. Primero, un borrador inicial fijaba la ráfaga base en 38 m/s con tope de rajadura '
        'de 1.85 kN·m; al revisar el reparto de rigidez paralela 120 / (28 + 120) vimos que hasta un perno sin '
        'fluencia llegaba solo a 1.39 kN·m a 38 m/s, dejando inactivo el fallo frágil al abrir la página. Ajustar '
        'el punto ilustrativo a 42 m/s con K_f = 25.0 kN·m/rad y M_split = 1.60 kN·m permite comparar de inmediato '
        'los tres regímenes (deriva floja en 0.50, fusible dúctil en 1.15 y rajadura frágil en 2.20 kN·m) a la '
        'misma velocidad. Segundo, integrar el trabajo desde giro cero suma la rampa virgen encima del ciclo '
        'cerrado; nuestro verificador skills/architecture/a19/verify_a19_bamboo_timber_joints.py carga primero '
        '0 → +θ, integra ∮ M_bay dθ sobre el lazo estabilizado +θ → −θ → +θ y falla ante el defecto plantado.'
    ),
    'act4_deepening_es': (
        'Las revisiones estructurales recientes muestran tanto el atractivo de las uniones en bambú natural para '
        'construcción de bajo carbono como la razón por la que un modelo sencillo no sustituye ensayos de '
        'laboratorio. En su síntesis de 2024 sobre 62 estudios publicados entre 2003 y 2024, Aniñon y Garciano '
        '(DOI 10.3390/buildings14041126, resumen leído) subrayan que la sección hueca de pared delgada, la '
        'conicidad natural y la anisotropía de fibras complican el diseño de conexiones, manteniendo abierta la '
        'elección de detalles según especie, edad de cosecha, preservación y cercanía a los nudos. Hong y colegas '
        '(2019, DOI 10.32604/jrm.2019.07647, resumen leído) agrupan de forma complementaria las uniones '
        'tradicionales, empernadas, con perfiles metálicos y con relleno reforzado como rutas para repartir '
        'esfuerzos de apoyo sin abrir la pared del culmo.'
        '\n\n'
        'Compara cómo reaparece esta jerarquía de capacidades en otros folios del archivo. En los Folios A.02 y '
        'A.17, los listones esbeltos de madera y los bloques de cortante equilibran flexibilidad durante el '
        'montaje con rigidez compuesta posterior para mantener la flexión debajo de la rotura de la fibra. En el '
        'Folio E.06, los aisladores sísmicos concentran la histéresis cíclica en núcleos de plomo y hule para que '
        'la estructura hospitalaria superior permanezca elástica. En los tres casos, colocar un fusible '
        'reemplazable debajo del umbral frágil de la pieza principal resguarda la trayectoria global de carga.'
        '\n\n'
        'Cada fenómeno que nuestro cálculo de dos deslizadores deja fuera merece nombrarse con claridad. Las '
        'tormentas costeras reales imponen succión fluctuante de levantamiento en el techo, presión interna si se '
        'abre una ventana y turbulencia tridimensional, no una sola fuerza horizontal fija en el alero. Los '
        'amarres reales de ratán, bonote o fibra sintética presentan estrechamiento histerético —donde las vueltas '
        'aflojadas pierden rigidez cerca del giro nulo hasta volver a tensarse—, además de hinchamiento por '
        'humedad, contracción al secar y relajación por fluencia lenta. En carpintería de bambú rollizo, ubicar el '
        'pasador junto a un diafragma nodal intacto o ceñir un zuncho exterior alrededor de la perforación cambia '
        'el umbral de tracción perpendicular a las fibras estudiado analíticamente por Mouka, Dimitrakopoulos y '
        'Lorenzo (2022, DOI 10.1098/rsif.2021.0913, resumen leído).'
        '\n\n'
        'Hipótesis (modelo explicativo Nivel T1–T2): en un pórtico con esqueleto elástico paralelo y techo frágil '
        'de rajadura M_split, acotar la fluencia de la junta dentro de M_y ∈ [M_{y,min}(v_g), M_{y,max}(v_g)) '
        'conserva la continuidad de los postes mientras produce un amortiguamiento cíclico acotado que alcanza un '
        'máximo intermedio antes de que domine la energía elástica cuadrática de los postes. Este modelo '
        'simplificado quedaría refutado en un marco real si (1) el estrechamiento del amarre reduce el área del '
        'lazo muy por debajo del paralelogramo cinemático, (2) la succión del techo o los efectos P-Δ gobiernan '
        'antes que el vaivén lateral, o (3) la fatiga de pocos ciclos raja el culmo debajo de M_split monotónico.'
    ),
    'disc_body_es': (
        'En el pórtico idealizado de 4 esquinas del Folio A.19 bajo una ráfaga de 42 m/s, un fusible tejido/clavija '
        'con fluencia en 1.15 kN·m topa el momento de la junta en 1.31 ≤ 1.60 kN·m, limita la deriva a 31.64 mrad '
        '(82.3 mm) y disipa 381.5 J/ciclo (ξ_eq = 24.8%), mientras un perno rígido de 2.20 kN·m provoca rajadura '
        'longitudinal del culmo a 40.30 m/s. Es una explicación de un modelo simplificado, no es un método de diseño.'
    ),
    'steps_es': [
        (
            'Etapa 1 (Demanda de viento en pórtico cerrado de 4 esquinas y reparto por trabajo virtual): Aplicar '
            'la presión dinámica supuesta q_g = ½ ρ_a v_g² (ρ_a = 1.225 kg/m³, coeficiente neto supuesto C_p = '
            '1.15) sobre la franja tributaria superior A_eave = ½ H s = 2.60 m² de una crujía arriostrada en alero '
            'y solera (H = 2.60 m, s = 2.00 m) produce la fuerza horizontal F_w = C_p q_g A_eave y el volteo '
            'M_tot = F_w H. Por trabajo virtual en cuatro esquinas idénticas, cada esquina resiste M_corner = '
            'M_tot / 4 = K_f θ + M_j(θ) con rigidez supuesta de postes K_f = 25.0 kN·m/rad y rigidez inicial de '
            'junta K_j = 120.0 kN·m/rad. A v_g = 42 m/s resultan q_g = 1080.45 Pa, F_w = 3.23 kN y M_corner = 2.10 kN·m.'
        ),
        (
            'Etapa 2 (Fluencia del fusible rotacional debajo de la rajadura del culmo hueco): Los culmos huecos de '
            'pared delgada pierden rigidez cuando la tracción perpendicular a las fibras inicia la rajadura '
            'longitudinal (resumen leído: Mouka, Dimitrakopoulos y Lorenzo 2022, DOI 10.1098/rsif.2021.0913), '
            'mientras las uniones tipo clavija requieren distinguir fluencia dúctil de rotura frágil (resumen '
            'leído: Yurrita y Cabrero 2021, DOI 10.1016/j.engstruct.2021.112496). En nuestro modelo compuesto con '
            'tope supuesto M_split = 1.60 kN·m y α_h = 0.06, un fusible tejido (M_y = 1.15 kN·m) fluye en θ_y = '
            '9.58 mrad, limita M_j a 1.31 ≤ 1.60 kN·m a 42 m/s y contiene el giro en θ = 31.64 mrad (82.3 mm ≤ 130.0 mm).'
        ),
        (
            'Etapa 3 (Inversión por perno rígido excesivo y piso de deriva por amarre flojo): Sustituir el fusible '
            'por un perno rígido sin zuncho (M_y = 2.20 kN·m > M_split) impide el deslizamiento dúctil, por lo que '
            'el momento elástico M_j = [K_j / (K_f + K_j)] M_corner alcanza M_split = 1.60 kN·m a v_g = 40.30 m/s '
            'antes de fluir. A 42 m/s, la rajadura longitudinal baja el agarre a la fricción residual supuesta '
            'M_res = 0.25 M_split = 0.40 kN·m (K_{j,split} = 0), disparando la deriva monotónica a θ = (M_corner − '
            'M_res) / K_f = 68.00 mrad (176.8 mm). En sentido opuesto, un amarre flojo (M_y = 0.50 kN·m) evita la '
            'rajadura (M_j = 0.83 kN·m) pero rebasa el tope de 50.00 mrad con 50.62 mrad, acotando la ventana '
            'semiabierta a 42 m/s en M_y ∈ [0.5211, 1.5490) kN·m.'
        ),
        (
            'Etapa 4 (Lazo histerético estabilizado y máximo intermedio de amortiguamiento de Jacobsen): Combinar '
            'la amplitud estática θ con la razón cíclica de Jacobsen (modelo compuesto: ξ_eq es una métrica cíclica '
            'aparte y no reduce el giro estático θ) entrega E_D,bay = 16 M_y (1 − α_h)(θ − θ_y) = 381.5 J/ciclo en '
            'cuatro juntas sin rajar a 42 m/s y M_y = 1.15 kN·m, cotejado a 0.01 J por integración de mapeo de '
            'retorno de 4,000 pasos sobre el ciclo cerrado estabilizado +θ → −θ → +θ. Al dividir entre 4π E_S,bay '
            'con E_S,bay = ½ M_tot θ = 132.9 J (incluyendo 2 K_f θ² de los postes), ξ_eq llega a 24.8% sobre '
            'ξ_0 = 2.0%, alcanzando un pico cerca de 41 m/s antes de que domine la energía cuadrática de los postes.'
        ),
    ],
    'rules_es': [
        (
            'Esta es la explicación de un modelo matemático 2D idealizado con constantes supuestas, no es un '
            'método de diseño estructural, de refugios ni de ingeniería de viento; ninguno de sus números puede '
            'usarse en un edificio, refugio o estructura real.'
        ),
        (
            'Impón el equilibrio paralelo por esquina M_corner = F_w H / 4 = K_f theta + M_j(theta) en el pórtico '
            'cerrado de 4 esquinas arriostradas, revisando |4 (K_f theta + M_j) - F_w H| <= 1e-9 kN*m en los '
            'estados elástico, de fluencia dúctil y monotónico posrajadura.'
        ),
        (
            'Mantén el momento de fluencia del fusible M_y por debajo del umbral de rajadura perpendicular a las '
            'fibras del culmo hueco M_split para que M_j(theta) = M_y + alpha_h K_j (theta - theta_y) < M_split '
            'se cumpla bajo la ráfaga objetivo mientras la deriva respete theta <= theta_lim.'
        ),
        (
            'Incluye la energía elástica de los postes paralelos 2 K_f theta^2 dentro de E_S,bay = 0.5 M_tot theta '
            'al reportar el amortiguamiento cíclico de Jacobsen xi_eq = xi_0 + E_D,bay / (4 pi E_S,bay), aclarando '
            'que xi_eq es un indicador cíclico que no reduce el giro estático theta.'
        ),
        (
            'Verifica la energía histerética cerrada E_D,bay = 16 M_y (1 - alpha_h) max(0, theta - theta_y) contra '
            'una integral independiente de mapeo de retorno con endurecimiento cinemático evaluada sobre el ciclo '
            'cerrado estabilizado +theta -> -theta -> +theta tras la carga inicial 0 -> +theta.'
        ),
    ],
    'walkthrough_es': [
        (
            'Experimento 1 (Cambia de Fusible Tejido a Perno Rígido a 42 m/s): Inicia en la ráfaga base de 42 m/s '
            'con Momento de Fluencia M_y = 1.15 kN·m, donde M_j = 1.31 ≤ 1.60 kN·m, la deriva es 31.64 mrad '
            '(82.3 mm ≤ 130.0 mm) y la disipación cíclica suma 381.5 J/ciclo (ξ_eq = 24.8%). Sube el Momento de '
            'Fluencia a 1.60 kN·m o 2.20 kN·m: el apalancamiento elástico golpea el tope de rajadura de 1.60 kN·m '
            'antes de que fluya el conector, la disipación dúctil cae a 0.0 J/ciclo y la deriva posrajadura salta '
            'a 68.00 mrad (176.8 mm).'
        ),
        (
            'Experimento 2 (Explora el Piso Inferior de Amarre Flojo a 42 m/s): Conserva la Ráfaga Máxima de Viento '
            'en 42 m/s y baja el Momento de Fluencia desde 1.15 kN·m hasta 0.55 kN·m (deriva 49.16 mrad ≤ 50.00 mrad, '
            'aún dentro de la ventana del modelo), y luego da un paso más a 0.50 kN·m. El culmo no se raja '
            '(M_j = 0.83 kN·m ≤ 1.60 kN·m), pero la fluencia temprana lleva el giro a 50.62 mrad (131.6 mm), rebasando '
            'el tope de 50.00 mrad y acotando la ventana semiabierta a 42 m/s en M_y ∈ [0.5211, 1.5490) kN·m.'
        ),
        (
            'Experimento 3 (Recorre el Pico Intermedio de Amortiguamiento de Jacobsen con la Velocidad): Regresa '
            'el Momento de Fluencia a 1.15 kN·m y barre la Ráfaga Máxima de Viento desde 25 m/s (elástico, giro '
            '5.13 mrad, E_D,bay = 0.0 J/ciclo, ξ_eq = 2.0%) hacia 36 m/s (ξ_eq = 16.8%), 41 m/s (pico interior '
            'ξ_eq = 24.9%) y 52 m/s (deriva 66.39 mrad, M_j = 1.56 kN·m, ξ_eq = 20.3%), observando cómo la energía '
            'elástica cuadrática 2 K_f θ² de los postes supera al crecimiento lineal del lazo en giros grandes.'
        ),
    ],
    'distill_diagram_es': {
        'analogy_title': 'Fusible limitador de cinturón frente a pared hueca del culmo',
        'analogy_sub': 'El deslizamiento controlado acota la palanca radial antes de abrir las fibras longitudinales',
        'force_a_title': 'Ráfaga Máxima de Viento',
        'force_a_sub': 'La presión lateral crece con el cuadrado de la velocidad y reparte volteo en cuatro esquinas',
        'force_b_title': 'Momento de Fluencia',
        'force_b_sub': 'Subir la fluencia frena la deriva, pero fijarla en o sobre 1.60 kN·m provoca rajadura frágil',
        'threshold_title': 'Ventana bilateral de resguardo del culmo y deriva del marco',
        'threshold_pass': 'A 42 m/s, M_y entre 0.52 y 1.55 kN·m evita la rajadura (≤ 1.60) y contiene el giro (≤ 50 mrad)',
        'threshold_fail': 'Debajo de 0.52 kN·m rebasa 50 mrad; desde 1.60 kN·m raja el culmo y salta a 68.00 mrad',
    },
    'sidenote_1_es': {
        'kicker': 'NOTA A.19-A · POR QUÉ EL AMORTIGUAMIENTO DE LA CRUJÍA ALCANZA UN PICO Y LUEGO BAJA',
        'body': (
            '¿Por qué el amortiguamiento equivalente de Jacobsen ξ_eq con M_y = 1.15 kN·m sube de 2.0% en el tramo '
            'elástico hasta 24.86% cerca de v_g = 41 m/s (θ = 28.57 mrad) y luego desciende a 24.85% en 42 m/s y a '
            '20.29% en 52 m/s? En una junta rígido-plástica aislada (K_f = 0, α_h = 0), ξ_eq crece de forma '
            'monótona hacia 2/π. Dentro de un marco arriostrado con postes elásticos continuos (K_f = 25.0 '
            'kN·m/rad) y endurecimiento posfluencia (α_h = 0.06), el área histerética E_D,bay = 16 M_y (1 − α_h)'
            '(θ − θ_y) crece linealmente con θ, mientras la energía secante E_S,bay = ½ M_tot θ suma el término '
            'cuadrático 2 K_f θ² de los postes. Pasado cerca de 3.1 θ_y, el almacenamiento elástico de los postes '
            'crece más rápido que la disipación friccional en las cuatro esquinas.'
        ),
    },
    'sidenote_2_es': {
        'kicker': 'NOTA A.19-B · INTEGRAL INDEPENDIENTE DE MAPEO DE RETORNO DE 4,000 PASOS (MÉTODO B)',
        'body': (
            'Para comprobar que el paralelogramo cerrado E_D,bay = 16 M_y (1 − α_h)(θ − θ_y) no esconda errores de '
            'factor dos ni de endurecimiento, skills/architecture/a19/verify_a19_bamboo_timber_joints.py modela '
            'cada junta desde cero como un resorte K_1 = (1 − α_h) K_j en serie con un deslizador plástico de '
            'Coulomb de umbral (1 − α_h) M_y, en paralelo con K_2 = α_h K_j y la rigidez de poste K_f. El Método B '
            'carga primero 0 → +θ para fijar el deslizamiento plástico θ_p y después integra ∮ M_bay dθ con 4,000 '
            'pasos trapezoidales sobre el ciclo cerrado estabilizado +θ → −θ → +θ. En v_g = 42 m/s y M_y = 1.15 '
            'kN·m entrega 381.52 J/ciclo frente a 381.52 J/ciclo del Método A, rechazando los cuatro defectos plantados.'
        ),
    },
}
