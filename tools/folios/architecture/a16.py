#!/usr/bin/env python3
"""Folio A.16 (ARCHITECTURE): Dynamic Relaxation with Kinetic Damping on a Cable Net."""
from __future__ import annotations

SLUG = 'a16'

PILLAR = 'architecture'

FOLIO = {
    'folio_id': 'A.16',
    'slug': 'a16',
    'pillar': 'architecture',
    'category_code': 'A',
    'parent_folios': ['A.15', 'A.01'],
    'lineage_mode': 'CONTINUATION · Continues A.15 Cable Nets & the Force Density Method and A.01 Funicular Thrust Surfaces',
    'title': 'Dynamic Relaxation: Letting a Cable Net Settle by Itself, and the Time-Step Limit That Keeps It Honest',
    'subtitle': (
        'Continuing A.15: the same 30 m model net is found a second way, by giving every knot a fictitious mass, letting the '
        'net swing and removing its energy until it stops. The result matches the direct solve (center sag 1.974 m), and a '
        'closed-form limit, 0.2264 s at q = 10 kN/m and m = 1 t, says how large the time step may be.'
    ),
    'date_published': '2026-11-29',
    'date_redated': '2026-11-29',
    'current_edition': 'REV 1.0',
    'status_badge': 'DYNAMIC RELAXATION · REV 1.0',
    'primary_kernel': 'skills/architecture/a16/verify_a16_dynamic_relaxation.py',
    'governing_law': 'm dv/dt = R(z) = w a² − D z · Δt < Δt_max = 2 √(m / λ_max) · λ_max = 4 q (1 + cos(π / N)) (z = sag measured downward)',
    'governing_law_latex': r"m\frac{dv}{dt} = R(z) = w a^2 - D z, \\ \Delta t < \Delta t_{\max} = 2\sqrt{\frac{m}{\lambda_{\max}}}, \\ \lambda_{\max} = 4 q\left(1 + \cos\frac{\pi}{N}\right)",
    'colophon': {
        'identifier': 'A.16 · Dynamic Relaxation & Kinetic Damping · REV 1.0',
        'kernels': 'Residual R = w a² − D z · Explicit Velocity–Position Update · Kinetic-Energy Peak Restore · Eigenvalue Time-Step Limit',
        'benchmarks': (
            'Model values (not measurements): L = 30.0 m · 10 × 10 bays (a = 3.0 m) · q = 10 kN/m · w = 0.30 kN/m² · '
            'm = 1 t per knot · Δt = 0.10 s · limit 0.2264 s · center sag 1.974 m · 231 steps with 30 restores · '
            'best viscous factor 0.22 needs 187 steps'
        ),
        'bridge': 'Continues A.15 · A solution method for the same linear model, not a design method',
    },
    'sliders': [
        {
            'label': 'Force Density in Every Bar (q)',
            'min': 5.0,
            'max': 30.0,
            'step': 1.0,
            'value': 10.0,
            'unit': ' kN/m',
        },
        {
            'label': 'Fictitious Mass at Each Knot (m)',
            'min': 0.25,
            'max': 4.0,
            'step': 0.25,
            'value': 1.0,
            'unit': ' t',
        },
    ],
    'steps': [
        (
            'Stage 1 (Settling Instead of Solving): Folio A.15 found the net\'s shape by solving linear equations. Dynamic '
            'relaxation finds the same shape by letting an imagined dynamic system move: each knot gets a fictitious mass, the '
            'out-of-balance force accelerates it, and energy is removed until nothing moves. Barnes (1999, DOI '
            '10.1260/0266351991494722) describes numerical procedures based on dynamic relaxation with kinetic damping for the '
            'form finding and analysis of cable nets and grid shells; Veenendaal and Block (2012, DOI 10.1016/j.ijsolstr.2012.08.008) '
            'compare form-finding methods for general networks.'
        ),
        (
            'Stage 2 (The Update and Its Speed Limit): For the sag z of each free knot, the out-of-balance force is '
            'R = w a² − q (4 z − sum of the four neighbors). The folio\'s own explicit update is v ← v + (Δt / m) R, then z ← z + Δt v. '
            'The matrix D = q (4 I − neighbor sum) has largest eigenvalue λ_max = 4 q (1 + cos(π / 10)) = 78.042 kN/m for the model net, '
            'and the undamped update stays bounded only below Δt_max = 2 √(m / λ_max) = 0.2264 s for m = 1 t. The verifier finds λ_max '
            'by power iteration, matches the closed form, and shows growth at 1.02 times the limit.'
        ),
        (
            'Stage 3 (Stopping the Swing): With no energy removed, the net keeps swinging: the undamped run in the verifier had not settled after 3,000 steps. Kinetic damping '
            'watches the total kinetic energy; when it passes a peak, the folio\'s version goes back to the position where the fastest step began, sets every velocity to zero and lets go again. At Δt = 0.10 s this reaches a largest residual under 1e-9 kN in 231 steps '
            'with 30 restores, and the sag matches the A.15 solve to better than 1e-6 m (1.974 m at the center).'
        ),
        (
            'Stage 4 (What the Model Does Not Say): A viscous factor scanned in steps of 0.01 does better here: 0.22 needs 187 steps, '
            'but only because the scan was run; kinetic damping needed no tuning. Some larger kinetic steps fail in this implementation: Δt = 0.12 s still converges in 196 steps, but at 0.15 s and 0.20 s it did not reach the tolerance in 5,000 steps. The model is linear, '
            'so the direct solve is cheaper at this size. It leaves out cable stretch, wind, snow, ponding, connections and supports.'
        ),
    ],
    'readouts': [
        {
            'label': 'Time-Step Limit (Δt_max)',
            'value': '0.2264 s (Δt_max = 2 √(m / λ_max))',
        },
        {
            'label': 'Reference Step Δt = 0.10 s',
            'value': '0.44 × the Limit · Stable',
        },
        {
            'label': 'Converged Center Sag (Same as A.15)',
            'value': '1.974 m (Sag / Span 1/15.2)',
        },
        {
            'label': 'Kinetic-Damping Steps (Fixed Text)',
            'value': '231 steps (30 Restores · q = 10 kN/m · m = 1 t · Δt = 0.10 s)',
        },
    ],
    'spec_plate': {
        'division': 'MODEL PLATE · DYNAMIC RELAXATION OF A SAGGING NET',
        'title': 'Square Cable Net, 10 × 10 Bays, Edge Nodes Fixed (Model Net)',
        'body': (
            'An explanation of dynamic relaxation on the idealized 30.0 m square net of Folio A.15: one force density q = 10 kN/m in '
            'every bar, a uniform vertical load w = 0.30 kN/m² lumped at the nodes, a fictitious mass m = 1 t at each free node. It '
            'finds the same shape in equilibrium as the direct solve. It is not a design method, and none of its numbers may be '
            'used on a real structure.'
        ),
        'meta': (
            'References: Barnes 1999 (DOI 10.1260/0266351991494722) · Veenendaal & Block 2012 (DOI 10.1016/j.ijsolstr.2012.08.008) · '
            'Schek 1974 (DOI 10.1016/0045-7825(74)90045-0) · Model values, not measurements'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE A.16-A · WHAT THE MASS IS FOR',
        'body': (
            'The fictitious mass has no physical meaning: no real knot weighs 1 t in this model. It only sets how fast the imagined '
            'net responds. Doubling m raises the time-step limit by √2 (0.2264 s to 0.3202 s) and leaves the final shape untouched, '
            'because at rest the motion terms vanish and only w a² − D z = 0 is left.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.16-B · WHERE THE METHOD IS PUBLISHED',
        'body': (
            'Barnes\'s 1999 paper in the International Journal of Space Structures is titled Form finding and analysis of tension '
            'structures by dynamic relaxation (DOI 10.1260/0266351991494722); its abstract describes procedures based on dynamic '
            'relaxation with kinetic damping for cable nets and grid shells. This folio cites it for that subject only: the update '
            'rule, the restore-to-peak detail and every number on this page are the folio\'s own and are recomputed by its verifier.'
        ),
    },
    'skill': {
        'filename': 'dynamic-relaxation-cable-net-SKILL.md',
        'name': 'dynamic-relaxation-cable-net',
        'description': (
            'AI-agnostic skill for dynamic relaxation with kinetic damping on a cable net: fictitious masses, an explicit update, '
            'a closed-form time-step limit from the largest eigenvalue, and a check against a direct solve. An explanation, not a '
            'design method.'
        ),
        'rules': [
            'This is an explanation of a solution method, not a design method; none of its numbers may be used on a real structure.',
            'Compute the out-of-balance force R at every free node, update v ← v + (Δt / m) R and z ← z + Δt v, and keep Δt below 2 √(m / λ_max) where λ_max is the largest eigenvalue of the force density matrix.',
            'Remove energy with kinetic damping (go back to the position where the fastest step began and zero the velocities) or a tuned viscous factor, and say which was used and how many steps it needed.',
            'Check the relaxed shape against a direct solve of the same equations, check the residual at every free node, and state any time step at which the method failed to converge.',
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-11-29',
            'summary': (
                'REV 1.0 (Published 2026-11-29): Volume VII Architecture folio continuing A.15 with dynamic relaxation and kinetic '
                'damping on the same 10 × 10 bay model net, a closed-form time-step limit, and a comparison with tuned viscous damping.'
            ),
            'opus': (
                'Independent verification: the cited DOI 10.1260/0266351991494722 was matched to its title, author, journal and year through '
                'the Scite index on 2026-11-29 (no retraction notices; the abstract was read, the full text was not available to this '
                'run, so it is cited for its subject only), and every number on the page is recomputed offline by '
                'skills/architecture/a16/verify_a16_dynamic_relaxation.py (with --planted-defect).'
            ),
        },
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    # Counted from the built page on 2026-11-29: 5,635 words in 71 <p> paragraphs; 24 minutes at about 230 words a minute.
    'reading_time': '14 MIN READ',
    'word_count': '3,590 WORDS',
    'scite': {
        'doi': '10.1260/0266351991494722',
        'fetched_on': '2026-11-29',
        'citing_publications': 485,
        'supporting': 0,
        'mentioning': 212,
        'contrasting': 0,
        'retracted': False,
        'summary': (
            'Scite index entry for Barnes, Form finding and analysis of tension structures by dynamic relaxation (International '
            'Journal of Space Structures 14(2), 89–104, 1999, DOI 10.1260/0266351991494722), checked 2026-11-29: 485 citing '
            'publications; 220 citation statements in the index, 212 of them classified as mentioning, none as supporting or '
            'contrasting; no retraction notice. Counts describe that paper, not this folio\'s model.'
        ),
    },
}

LONGFORM_DATA = {
    'reading_time': '14 MIN READ',
    'word_count': '3,590 WORDS',
    'parent_folios': ['A.15', 'A.01'],
    'lineage_mode': 'CONTINUATION · Continues A.15 Cable Nets & the Force Density Method and A.01 Funicular Thrust Surfaces',
    'scite': FOLIO['scite'],
    'act1_title': 'Act I — A Net That Is Let Go Will Find Its Own Shape',
    'act1_dropcap': (
        'Hold a fishing net by its edges, put a weight on every knot and let go. The net swings, overshoots, swings back, and '
        'if there is any friction in the air it slowly comes to rest in the one shape where every knot is in balance. Nobody '
        'solved anything: the net simply kept moving until nothing pushed it any more. Dynamic relaxation uses that picture to find the shape of a cable net on a computer. This folio works it through on the model net of Folio A.15, where the answer is '
        'already known from one set of linear equations, so every step can be checked. It is an explanation of a method, not a '
        'design method, and none of its numbers may be used on a real structure.'
    ),
    'act1_plain_bridge': (
        'Picture the same square frame strung with rubber bands and a marble on every crossing, but now imagine the marbles are '
        'all let go at once. Let the net swing, and each time it is moving fastest, stop it dead and let it go again. Each stop '
        'takes away the energy that would keep it swinging, and after a few dozen stops the net hangs still. The shape it '
        'hangs in is the shape the straight-line equations of Folio A.15 gave. There is one rule of thumb to respect: if you '
        'let go in steps that are too big, the picture falls apart and the net flies off the page.'
    ),
    'act1_body': (
        'Barnes (1999, DOI 10.1260/0266351991494722) describes numerical procedures based on the method of dynamic relaxation with '
        'kinetic damping for the form finding, analysis and fabrication patterning of cable nets and grid shells; the abstract '
        'also says the historical development of the method is reviewed. Veenendaal and Block (2012, DOI 10.1016/j.ijsolstr.2012.08.008) '
        'give an overview and comparison of structural form-finding methods for general networks, and Schek (1974, DOI '
        '10.1016/0045-7825(74)90045-0) is the force density method that Folio A.15 used. This run could read the index record '
        'and, for Barnes, the abstract, but not the full texts, so the folio cites these papers for their subject only. '
        'The update rule, the way the peak is restored, the time-step limit and every number below are the folio\'s own, '
        'written out from first principles and recomputed by its verifier.'
    ),
    'act1_stakes': (
        'The model on this page is linear, so one direct solve is cheaper than any relaxation at this size, and the page says '
        'so. Its steps need no matrix inverse, and the abstract of Barnes (1999) says the procedures allow for gross geometrical and '
        'material non-linearities. This folio shows only the linear case, because that is where the answer can be checked. It says nothing '
        'about whether real cables, clamps, masts or foundations could carry the forces, how cables stretch, or how wind, '
        'snow or ponding water would move a net. Those questions belong to engineers working with codes and tested materials.'
    ),
    'pullquote': (
        '"A net that is let go, and stopped each time it moves fastest, settles into the same shape the equations give."'
    ),
    'chronology': [
        (
            '1974',
            'Schek publishes The force density method for form finding and computation of general networks in Computer Methods in Applied Mechanics and Engineering 3 (DOI 10.1016/0045-7825(74)90045-0).'
        ),
        (
            '1999',
            'Barnes publishes Form finding and analysis of tension structures by dynamic relaxation in the International Journal of Space Structures 14(2) (DOI 10.1260/0266351991494722).'
        ),
        (
            '2012',
            'Veenendaal and Block publish an overview and comparison of structural form-finding methods for general networks in the International Journal of Solids and Structures 49 (DOI 10.1016/j.ijsolstr.2012.08.008).'
        ),
        (
            '2026',
            'This folio relaxes the A.15 model net two ways and checks both against the direct solve (skills/architecture/a16/verify_a16_dynamic_relaxation.py).'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: A Ball Rolling Into a Bowl, With Friction Added by Hand',
    'act2_analogy': (
        'Relaxing the net is like rolling a ball down into a bowl: the ball overshoots and rocks from side to side until friction '
        'wins. Here the bowl is the net\'s stored energy, and because waiting for friction to stop the swing can take many steps, the method '
        'adds its own, stopping the ball each time it reaches its top speed.'
    ),
    'act2_plain_primer': (
        'Use the two sliders to change the model net. The first sets the force density q from 5 to 30 kN/m. The second sets the '
        'fictitious mass m at each knot from 0.25 to 4 t. Watch the first readout, the time-step limit. A stiffer net (larger q) '
        'lowers the limit, and a heavier fictitious mass raises it. The second readout compares a fixed step of 0.10 s with that '
        'limit and says Stable or Unstable. The third readout is the converged sag, the same as the A.15 answer for that q, so it '
        'does not move when you change m. The fourth readout, the step count, is fixed text: it was measured at the reference '
        'values only. All values are model values, not measurements.'
    ),
    'distill_diagram': {
        'analogy_title': 'A Ball Stopped at Its Top Speed',
        'analogy_sub': 'Removing the swing\'s energy by hand lets the net settle after about 30 stops (231 steps)',
        'force_a_title': 'Force Density (q)',
        'force_a_sub': 'A stiffer net has a faster highest mode and so a smaller safe time step',
        'force_b_title': 'Fictitious Mass (m)',
        'force_b_sub': 'Heavier imagined knots move more slowly and allow a larger step; the final shape does not change',
        'threshold_title': 'Time-Step Limit',
        'threshold_pass': 'Δt below 2 √(m / λ_max): the undamped update stays bounded',
        'threshold_fail': 'Δt above the limit: the update grows without bound and the net flies apart',
    },
    'act2_intuition': (
        'Take the sag z of the free knots, measured downward. Its out-of-balance force at one knot is R = w a² − q (4 z − sum of the '
        'four neighbors), the load minus what the four bars hold up. Collect the bar terms in the matrix D, so R = w a² − D z; '
        'the shape in equilibrium has R = 0, which is the A.15 equation. Now give every knot a fictitious mass m and let the '
        'knots move: m dv/dt = R. The folio updates the velocity first, v ← v + (Δt / m) R, then the position, z ← z + Δt v. '
        'Each mode of the net then oscillates at its own frequency, and the highest one has λ_max = 4 q (1 + cos(π / N)) for an '
        'N × N bay net, which is 78.042 kN/m at q = 10 kN/m and N = 10. The update is stable for the undamped net only while '
        'Δt < 2 √(m / λ_max), which is 0.2264 s at m = 1 t. The slowest mode has λ_min = 4 q (1 − cos(π / N)) = 1.958 kN/m, so the '
        'ratio of the two, 39.9, is the condition number of D.'
    ),
    'act2_deepening': (
        'On this net the verifier relaxes from a flat start with m = 1 t and Δt = 0.10 s, which is 0.44 of the limit. With no damping '
        'the net had not settled after 3,000 steps. Kinetic damping tracks the total kinetic energy; when it has passed a peak, '
        'the folio\'s version goes back to the position it had when the fastest step began, sets all velocities to zero and starts again. It reached a '
        'largest residual under 1e-9 kN in 231 steps with 30 restores, and its sag field differs from the dense direct solve by '
        'less than 1e-6 m, a center sag of 1.974 m (1/15.2 of the span). A constant viscous factor, scanned from 0.01 to 0.99 in '
        'steps of 0.01, did better at this step: 0.22 reached the same tolerance in 187 steps. The scan needs the answer in hand to '
        'pick the factor, while kinetic damping needed no tuning, and at Δt = 0.05 s the order flips (357 steps for kinetic damping, '
        '364 for the best viscous factor). Kinetic damping also has a weakness in this implementation: at Δt = 0.12 s it took 196 steps, '
        'but at 0.15 s and 0.20 s, both below the 0.2264 s limit, it did not reach the tolerance in 5,000 steps, going back to the saved position more than a thousand times. The limit above is for the undamped update; it does not promise that every damping rule converges below it.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (A Stiffer Net Needs a Smaller Step): Leave m at 1 t and raise q from 10 to 20 kN/m. The first readout falls '
            'from 0.2264 s to 0.1601 s, a factor of √2. The reference step of 0.10 s is now 0.62 of the limit, still stable.'
        ),
        (
            'Experiment 2 (A Heavier Mass Allows a Bigger Step): Return q to 10 kN/m and raise m to 4 t. The limit rises to 0.4528 s, '
            'twice the m = 1 t value, because it grows with √m. The converged sag stays at 1.974 m.'
        ),
        (
            'Experiment 3 (Cross the Limit): Set q = 30 kN/m and m = 0.25 t. The limit drops to 0.0654 s, and the 0.10 s step is 1.53 times '
            'the limit, so the second readout says Unstable. The converged sag falls to 0.658 m, the A.15 value for q = 30 kN/m, '
            'but that step is above the limit, where the undamped update grows instead of settling.'
        ),
    ],
    'act4_title': 'Act IV — From a Settling Net to the Questions It Leaves Open',
    'act4_human_ai': (
        'A relaxation is easy to hand to software and easy to check against something else. The verifier for this folio uses '
        'only the Python standard library: it relaxes the net twice with two damping rules, solves the same equations directly by '
        'dense elimination, finds the largest eigenvalue by power iteration and compares it with the closed form, and shows that the '
        'undamped update grows just above the limit. Its planted-defect modes take a step 5 percent above the limit, or skip the '
        'restore at the energy peak, and must fail, so a passing run means the checks can catch both errors.'
    ),
    'act4_deepening': (
        'The answer to "which damping is better" is not one word: tuned viscous damping was faster at the reference step, '
        'kinetic damping needed no tuning, and the order changed with the step. What this page cannot say is how either behaves '
        'on a net whose forces depend on its shape or whose cables stretch, the non-linear cases the abstract of Barnes (1999) says its procedures allow for. It also leaves out wind, snow, ponding water, edge cables, masts and connections. Those are the '
        'open questions this folio points to, and they need engineering analysis well beyond a page like this one.'
    ),
    'cf_bridge': '',
    'sources': [
        'Barnes, M. R. (1999). Form finding and analysis of tension structures by dynamic relaxation. International Journal of Space Structures, 14(2), 89–104. DOI: 10.1260/0266351991494722.',
        'Veenendaal, D., & Block, P. (2012). An overview and comparison of structural form finding methods for general networks. International Journal of Solids and Structures, 49, 3741–3753. DOI: 10.1016/j.ijsolstr.2012.08.008.',
        'Schek, H.-J. (1974). The force density method for form finding and computation of general networks. Computer Methods in Applied Mechanics and Engineering, 3, 115–134. DOI: 10.1016/0045-7825(74)90045-0.',
        'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.',
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Section through the center of the model cable net, and the time-step limit">\n'
        '            <text x="44" y="24" font-size="10.5" font-weight="600" fill="currentColor">Center-Line Section of the Relaxed Model Net</text>\n'
        '            <line x1="40" y1="60" x2="340" y2="60" stroke="currentColor" stroke-opacity="0.3"/>\n'
        '            <g id="tp-a16-net" data-base-y="60">\n'
        '              <polyline id="tp-a16-profile" points="40,60 70,83.3 100,99.9 130,110.9 160,117.2 190,119.2 220,117.2 250,110.9 280,99.9 310,83.3 340,60" fill="none" stroke="var(--tp-prussian)" stroke-width="2" vector-effect="non-scaling-stroke"/>\n'
        '            </g>\n'
        '            <circle cx="40" cy="60" r="4" fill="currentColor"/>\n'
        '            <circle cx="340" cy="60" r="4" fill="currentColor"/>\n'
        '            <text id="tp-a16-span-lbl" x="190" y="186" text-anchor="middle" font-size="9" fill="currentColor">L = 30.0 m · q = 10 kN/m · m = 1.00 t · sag 1.974 m</text>\n'
        '            <line x1="376" y1="24" x2="376" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="394" y="24" font-size="10.5" font-weight="600" fill="currentColor">Time-Step Limit and Center Sag</text>\n'
        '            <rect id="tp-a16-lim-bar" x="420" y="120" width="52" height="48" rx="2" fill="var(--tp-minium)" fill-opacity="0.3" stroke="var(--tp-minium)" stroke-width="1.6"/>\n'
        '            <rect id="tp-a16-sag-bar" x="520" y="120" width="52" height="48" rx="2" fill="var(--tp-prussian)" fill-opacity="0.3" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <line x1="404" y1="146.8" x2="488" y2="146.8" stroke="currentColor" stroke-dasharray="4 3" stroke-opacity="0.7"/>\n'
        '            <text x="404" y="141" font-size="8" fill="currentColor">Δt = 0.10 s</text>\n'
        '            <text id="tp-a16-lim-lbl" x="446" y="112" text-anchor="middle" font-size="9" fill="var(--tp-minium)">0.2264 s</text>\n'
        '            <text id="tp-a16-sag-lbl" x="546" y="112" text-anchor="middle" font-size="9" fill="var(--tp-prussian)">1.974 m</text>\n'
        '            <text x="446" y="182" text-anchor="middle" font-size="8.5" fill="currentColor">Δt_max</text>\n'
        '            <text x="546" y="182" text-anchor="middle" font-size="8.5" fill="currentColor">Center sag</text>\n'
        '            <text x="44" y="40" font-size="8.5" fill="currentColor">Vertical scale ×3 (drawing capped at twice the reference sag)</text>\n'
        '            <text x="44" y="206" font-size="10" fill="var(--tp-verdigris)">Dynamic Relaxation Model · An Explanation, Not a Design Method</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Diagram-only folio: no photographic plate. The section drawing on this page shows the center line of the model '
        'cable net after relaxation, beside the time-step limit.'
    ),
    'caption': (
        'Folio A.16 has no studio plate. Its figure is the computed center-line section of the model net, redrawn from the '
        'verifier\'s solve.'
    ),
}

DISPATCH = {
    'kicker': 'FORM-FINDING DISPATCH · BARNES 1999 · VEENENDAAL & BLOCK 2012 · SCHEK 1974',
    'headline': 'Let the Net Go, Stop It at Its Fastest, and It Settles Where the Equations Say',
    'body': (
        'On the 30 m square model net of Folio A.16, kinetic damping reaches the direct solve (center sag 1.974 m) in 231 steps at '
        'Δt = 0.10 s, below the closed-form limit of 0.2264 s. A tuned viscous factor needed 187 steps. Model values only, '
        'not measurements, and not a design method.'
    ),
}

META_3D = (
    'Dynamic Relaxation Time-Step Limit & Settled Net',
    'X: Force Density q · Z: Fictitious Mass m · Y: Time-Step Limit & Center Sag',
)

ES_TRANSLATION = {
    'title_es': (
        'Relajación dinámica: dejar que una red de cables se acomode sola, y el límite del paso de tiempo que la mantiene honesta'
    ),
    'subtitle_es': (
        'Continuación de A.15: la misma red modelo de 30 m se encuentra de otra manera, dándole a cada nudo una masa ficticia, '
        'dejando que la red oscile y quitándole energía hasta que se detiene. El resultado coincide con la solución directa '
        '(flecha central de 1.974 m), y un límite en forma cerrada, 0.2264 s con q = 10 kN/m y m = 1 t, dice qué tan grande puede ser el paso de tiempo.'
    ),
    'act1_title_es': 'Acto I — Una red que se suelta encuentra su propia forma',
    'why_es': (
        'Relajar la red se parece a dejar rodar una bola hacia el fondo de un tazón: la bola se pasa, se mece de un lado a otro hasta '
        'que la fricción gana. Aquí el tazón es la energía almacenada de la red, y como la fricción real tardaría demasiados pasos, '
        'el método agrega la suya: detiene la bola cada vez que alcanza su máxima velocidad.'
    ),
    'bridge_es': (
        'Continúa A.15: un método de solución para el mismo modelo lineal, no un método de diseño.'
    ),
    'plain_es': (
        'Imagina el mismo marco cuadrado con ligas y una canica en cada cruce, pero ahora todas las canicas se sueltan a la vez. '
        'Se suelta la red, y cada vez que va más rápido, se detiene en seco y se vuelve a soltar. Cada alto quita la energía que la '
        'mantendría oscilando, y después de unas decenas de altos la red queda quieta. La forma en que queda es la que dieron las '
        'ecuaciones lineales del Folio A.15. Hay una regla que respetar: si se suelta en pasos demasiado grandes, la imagen se '
        'desmorona y la red sale volando. Este folio es una explicación de un método, no un método de diseño, y ninguno de sus números debe usarse en una estructura real.'
    ),
    'deep_es': (
        'La relajación dinámica con amortiguamiento cinético es el tema de Barnes (1999), citado aquí solo por su tema; la '
        'regla de actualización, el regreso a la posición donde empezó el paso más rápido y todas las cifras son propias de este folio. Con la fuerza '
        'desbalanceada R = w a² − D z y una masa ficticia m en cada nudo, la actualización explícita v ← v + (Δt / m) R, '
        'z ← z + Δt v es estable sin amortiguamiento solo si Δt < 2 √(m / λ_max), con λ_max = 4 q (1 + cos(π / N)) = 78.042 kN/m: '
        '0.2264 s con m = 1 t. Con Δt = 0.10 s (0.44 del límite), el amortiguamiento cinético llega a un residuo menor que '
        '1e-9 kN en 231 pasos con 30 regresos a la posición guardada, y la flecha coincide con la solución directa de A.15 (1.974 m en el centro, 1/15.2 del claro). '
        'Un factor viscoso constante, buscado de 0.01 a 0.99 en pasos de 0.01, necesitó 187 pasos con 0.22, elegido con un barrido que necesita la respuesta de antemano (el amortiguamiento cinético no necesitó ajuste); con Δt = 0.15 s y 0.20 s '
        'ambos por debajo del límite, el amortiguamiento cinético no llegó a la tolerancia en 5,000 pasos en esta implementación. El modelo es lineal, así que la solución directa es más '
        'barata; no incluye el estiramiento de los cables, viento, nieve, encharcamiento, conexiones ni apoyos: es una explicación, '
        'no un método de diseño, y sus números no deben usarse en una estructura real.'
    ),
 'act1_dropcap_es': 'Sujeta una red de pesca por los bordes, pon un peso en cada nudo y suéltala. La red oscila, se pasa del punto de equilibrio, regresa y, si hay fricción en el aire, se detiene lentamente en la única forma donde cada nudo está en equilibrio. Nadie resolvió nada: la red simplemente siguió moviéndose hasta que ya nada la empujó. La relajación dinámica usa esa imagen para encontrar la forma de una red de cables en una computadora. Este folio lo analiza usando la red modelo del Folio A.15, donde la respuesta ya se conoce a partir de un conjunto de ecuaciones lineales, por lo que se puede verificar cada paso. Es la explicación de un método, no un método de diseño, y ninguno de sus números debe usarse en una estructura real.',
 'act1_body_es': 'Barnes (1999, DOI 10.1260/0266351991494722) describe procedimientos numéricos basados en el método de relajación dinámica con amortiguamiento cinético para la búsqueda de forma, el análisis y el patrón de fabricación de redes de cables y mallas espaciales; el resumen también menciona que se revisa el desarrollo histórico del método. Veenendaal y Block (2012, DOI 10.1016/j.ijsolstr.2012.08.008) ofrecen una visión general y una comparación de los métodos de búsqueda de forma estructural para redes generales, y Schek (1974, DOI 10.1016/0045-7825(74)90045-0) es el método de densidad de fuerza que utilizó el Folio A.15. Esta ejecución pudo leer el registro del índice y, en el caso de Barnes, el resumen, pero no los textos completos, por lo que el folio cita estos artículos únicamente por su tema. La regla de actualización, la forma en que se restaura el pico, el límite del paso de tiempo y cada número a continuación son propios del folio, redactados desde principios básicos y recalculados por su verificador.',
 'act1_stakes_es': 'El modelo en esta página es lineal, por lo que una resolución directa es más económica que cualquier relajación a este tamaño, y la página así lo indica. Sus pasos no requieren la inversa de una matriz, y el resumen de Barnes (1999) menciona que los procedimientos permiten no linealidades geométricas y materiales considerables. Este folio muestra solo el caso lineal, porque ahí es donde se puede verificar la respuesta. No dice nada sobre si cables, abrazaderas, mástiles o cimentaciones reales podrían soportar las fuerzas, cómo se estiran los cables o cómo el viento, la nieve o el agua acumulada moverían una red. Esas preguntas corresponden a ingenieros que trabajan con normativas y materiales probados.',
 'pullquote_es': '"Una red que se suelta, y que se detiene cada vez que alcanza su máxima velocidad, se asienta en la misma forma que dan las ecuaciones."',
 'act2_analogy_es': 'Relajar la red es como lanzar una pelota al fondo de un tazón: la pelota se pasa del centro y oscila de lado a lado hasta que la fricción gana. Aquí, el tazón es la energía almacenada de la red y, como esperar a que la fricción detenga la oscilación puede requerir muchos pasos, el método añade los suyos, deteniendo la pelota cada vez que alcanza su velocidad máxima.',
 'act2_plain_primer_es': 'Usa los dos deslizadores para cambiar la red del modelo. El primero ajusta la densidad de fuerza q de 5 a 30 kN/m. El segundo ajusta la masa ficticia m en cada nudo de 0.25 a 4 t. Fíjate en la primera lectura, el límite del paso de tiempo. Una red más rígida (q más grande) reduce el límite, y una masa ficticia más pesada lo aumenta. La segunda lectura compara un paso fijo de 0.10 s con ese límite e indica Estable o Inestable. La tercera lectura es la flecha convergente, la misma que la respuesta de A.15 para esa q, por lo que no cambia cuando modificas m. La cuarta lectura, el conteo de pasos, es texto fijo: se midió únicamente con los valores de referencia. Todos los valores son valores del modelo, no mediciones.',
 'act2_intuition_es': 'Toma la flecha z de los nodos libres, medida hacia abajo. Su fuerza desequilibrada en un nodo es R = w a² − q (4 z − suma de los cuatro vecinos), es decir, la carga menos lo que sostienen las cuatro barras. Agrupa los términos de las barras en la matriz D, de modo que R = w a² − D z; la forma en equilibrio ocurre cuando R = 0, que es la ecuación A.15. Ahora, asigna a cada nodo una masa ficticia m y deja que los nodos se muevan: m dv/dt = R. El folio actualiza primero la velocidad, v ← v + (Δt / m) R, y luego la posición, z ← z + Δt v. Cada modo de la red oscila entonces a su propia frecuencia, y el más alto tiene λ_max = 4 q (1 + cos(π / N)) para una red de bahías de N × N, lo cual es 78.042 kN/m cuando q = 10 kN/m y N = 10. La actualización es estable para la red sin amortiguamiento solo mientras Δt < 2 √(m / λ_max), que es 0.2264 s para m = 1 t. El modo más lento tiene λ_min = 4 q (1 − cos(π / N)) = 1.958 kN/m, por lo que la relación entre los dos, 39.9, es el número de condición de D.',
 'act2_deepening_es': 'En esta red, el verificador relaja desde un inicio plano con m = 1 t y Δt = 0.10 s, que es 0.44 del límite. Sin amortiguamiento, la red no se había estabilizado después de 3,000 pasos. El amortiguamiento cinético rastrea la energía cinética total; cuando esta ha pasado un pico, la versión del folio regresa a la posición que tenía cuando comenzó el paso más rápido, establece todas las velocidades en cero y comienza de nuevo. Alcanzó un residuo máximo inferior a 1e-9 kN en 231 pasos con 30 restauraciones, y su campo de flecha difiere de la solución directa densa por menos de 1e-6 m, con una flecha central de 1.974 m (1/15.2 del claro). Un factor viscoso constante, analizado de 0.01 a 0.99 en pasos de 0.01, funcionó mejor en este paso: 0.22 alcanzó la misma tolerancia en 187 pasos. El análisis requiere tener la respuesta a la mano para elegir el factor, mientras que el amortiguamiento cinético no necesitó sintonización, y con Δt = 0.05 s el orden se invierte (357 pasos para el amortiguamiento cinético, 364 para el mejor factor viscoso). El amortiguamiento cinético también tiene una debilidad en esta implementación: con Δt = 0.12 s tomó 196 pasos, pero con 0.15 s y 0.20 s, ambos por debajo del límite de 0.2264 s, no alcanzó la tolerancia en 5,000 pasos, regresando a la posición guardada más de mil veces. El límite anterior es para la actualización sin amortiguamiento; no garantiza que cada regla de amortiguamiento converja por debajo de él.',
 'act4_human_ai_es': 'Una relajación es fácil de implementar en software y fácil de contrastar con otros métodos. El verificador de este folio usa solo la biblioteca estándar de Python: relaja la red dos veces con dos reglas de amortiguamiento, resuelve las mismas ecuaciones directamente mediante eliminación densa, encuentra el autovalor más grande mediante iteración de potencia y lo compara con la forma cerrada, y muestra que la actualización sin amortiguamiento crece justo por encima del límite. Sus modos de defecto implantado dan un paso un 5 por ciento por encima del límite, o saltan la restauración en el pico de energía, y deben fallar, por lo que una ejecución exitosa significa que las comprobaciones pueden detectar ambos errores.',
 'act4_deepening_es': 'La respuesta a "qué amortiguamiento es mejor" no es una sola palabra: el amortiguamiento viscoso sintonizado fue más rápido en el paso de referencia, el amortiguamiento cinético no necesitó sintonización y el orden cambió según el paso. Lo que esta página no puede decir es cómo se comporta cualquiera de los dos en una red cuyas fuerzas dependan de su forma o cuyos cables se estiren, que son los casos no lineales que el resumen de Barnes (1999) indica que sus procedimientos permiten. También omite el viento, la nieve, la acumulación de agua, los cables perimetrales, los mástiles y las conexiones. Esas son las preguntas abiertas a las que apunta este folio, y requieren un análisis de ingeniería que va mucho más allá de una página como esta.',
 'disc_body_es': 'En la red modelo cuadrada de 30 m del Folio A.16, el amortiguamiento cinético alcanza la solución directa (flecha central 1.974 m) en 231 pasos con Δt = 0.10 s, por debajo del límite de forma cerrada de 0.2264 s. Un factor viscoso sintonizado necesitó 187 pasos. Solo valores del modelo, no mediciones, y no es un método de diseño.',
 'steps_es': [
     'Etapa 1 (Estabilizar en lugar de resolver): El Folio A.15 encontró la forma de la red resolviendo ecuaciones lineales. La relajación dinámica encuentra la misma forma permitiendo que un sistema dinámico imaginario se mueva: cada nodo recibe una masa ficticia, la fuerza desequilibrada lo acelera y se elimina energía hasta que nada se mueve. Barnes (1999, DOI 10.1260/0266351991494722) describe procedimientos numéricos basados en la relajación dinámica con amortiguamiento cinético para la búsqueda de forma y el análisis de redes de cables y cascarones de rejilla; Veenendaal y Block (2012, DOI 10.1016/j.ijsolstr.2012.08.008) comparan métodos de búsqueda de forma para redes generales.',
     'Etapa 2 (La actualización y su límite de velocidad): Para la flecha z de cada nodo libre, la fuerza desequilibrada es R = w a² − q (4 z − suma de los cuatro vecinos). La actualización explícita del folio es v ← v + (Δt / m) R, y luego z ← z + Δt v. La matriz D = q (4 I − suma de vecinos) tiene el autovalor más grande λ_max = 4 q (1 + cos(π / 10)) = 78.042 kN/m para la red modelo, y la actualización sin amortiguamiento se mantiene acotada solo por debajo de Δt_max = 2 √(m / λ_max) = 0.2264 s para m = 1 t. El verificador encuentra λ_max mediante iteración de potencia, coincide con la forma cerrada y muestra crecimiento a 1.02 veces el límite.',
     'Etapa 3 (Detener el balanceo): Sin eliminación de energía, la red sigue balanceándose: la ejecución sin amortiguamiento en el verificador no se había estabilizado después de 3,000 pasos. El amortiguamiento cinético monitorea la energía cinética total; cuando pasa un pico, la versión del folio regresa a la posición donde comenzó el paso más rápido, establece cada velocidad en cero y suelta la red de nuevo. Con Δt = 0.10 s, esto alcanza un residuo máximo inferior a 1e-9 kN en 231 pasos con 30 restauraciones, y la flecha coincide con la solución de A.15 con una precisión mejor que 1e-6 m (1.974 m en el centro).',
     'Etapa 4 (Lo que el modelo no dice): Un factor viscoso analizado en pasos de 0.01 funciona mejor aquí: 0.22 necesita 187 pasos, pero solo porque se realizó el análisis; el amortiguamiento cinético no necesitó sintonización. Algunos pasos cinéticos más grandes fallan en esta implementación: Δt = 0.12 s aún converge en 196 pasos, pero con 0.15 s y 0.20 s no alcanzó la tolerancia en 5,000 pasos. El modelo es lineal, por lo que la solución directa es más económica a este tamaño. Omite el estiramiento de los cables, el viento, la nieve, la acumulación de agua, las conexiones y los soportes.',
 ],
 'rules_es': [
     'Esta es una explicación de un método de solución, no un método de diseño; ninguno de sus números puede usarse en una estructura real.',
     'Calcula la fuerza desequilibrada R en cada nodo libre, actualiza v ← v + (Δt / m) R y z ← z + Δt v, y mantén Δt por debajo de 2 √(m / λ_max), donde λ_max es el autovalor más grande de la matriz de densidad de fuerza.',
     'Elimina la energía con amortiguamiento cinético (regresa a la posición donde comenzó el paso más rápido y pon las velocidades en cero) o con un factor viscoso sintonizado, e indica cuál usaste y cuántos pasos necesitó.',
     'Verifica la forma relajada contra una solución directa de las mismas ecuaciones, verifica el residuo en cada nodo libre y menciona cualquier paso de tiempo en el que el método no haya convergido.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Una red más rígida necesita un paso más pequeño): Deja m en 1 t y aumenta q de 10 a 20 kN/m. La primera lectura cae de 0.2264 s a 0.1601 s, un factor de √2. El paso de referencia de 0.10 s es ahora 0.62 del límite, por lo que sigue siendo estable.',
     'Experimento 2 (Una masa más pesada permite un paso más grande): Regresa q a 10 kN/m y aumenta m a 4 t. El límite sube a 0.4528 s, el doble del valor para m = 1 t, porque crece con √m. La flecha convergida se mantiene en 1.974 m.',
     'Experimento 3 (Cruzar el límite): Establece q = 30 kN/m y m = 0.25 t. El límite cae a 0.0654 s, y el paso de 0.10 s es 1.53 veces el límite, por lo que la segunda lectura indica "Inestable". La flecha convergida cae a 0.658 m, el valor de A.15 para q = 30 kN/m, pero ese paso está por encima del límite, donde la actualización sin amortiguamiento crece en lugar de estabilizarse.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Una pelota detenida en su velocidad máxima',
     'analogy_sub': 'Eliminar la energía del balanceo manualmente permite que la red se estabilice después de unos 30 paros (231 pasos)',
     'force_a_title': 'Densidad de fuerza (q)',
     'force_a_sub': 'Una red más rígida tiene un modo más alto más rápido y, por lo tanto, un paso de tiempo seguro más pequeño',
     'force_b_title': 'Masa ficticia (m)',
     'force_b_sub': 'Los nodos imaginarios más pesados se mueven más lentamente y permiten un paso más grande; la forma final no cambia',
     'threshold_title': 'Límite del paso de tiempo',
     'threshold_pass': 'Δt por debajo de 2 √(m / λ_max): la actualización sin amortiguamiento se mantiene acotada',
     'threshold_fail': 'Δt por encima del límite: la actualización crece sin límite y la red se desintegra',
 },
 'sidenote_1_es': {
     'kicker': 'NOTA A.16-A · PARA QUÉ SIRVE LA MASA',
     'body': 'La masa ficticia no tiene significado físico: ningún nodo real pesa 1 t en este modelo. Solo establece qué tan rápido responde la red imaginaria. Duplicar m aumenta el límite del paso de tiempo por √2 (de 0.2264 s a 0.3202 s) y deja la forma final intacta, porque en reposo los términos de movimiento desaparecen y solo queda w a² − D z = 0.',
 },
 'sidenote_2_es': {
     'kicker': 'NOTA A.16-B · DÓNDE ESTÁ PUBLICADO EL MÉTODO',
     'body': 'El artículo de Barnes de 1999 en el International Journal of Space Structures se titula Form finding and analysis of tension structures by dynamic relaxation (DOI 10.1260/0266351991494722); su resumen describe procedimientos basados en la relajación dinámica con amortiguamiento cinético para redes de cables y cascarones de rejilla. Este folio lo cita solo para ese tema: la regla de actualización, el detalle de la restauración al pico y cada número en esta página son propios del folio y son recalculados por su verificador.',
 },
}
