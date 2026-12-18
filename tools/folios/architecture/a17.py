#!/usr/bin/env python3
"""Folio A.17 (ARCHITECTURE): Bending-Active Elastic Timber Gridshells & Slip-Coupled Stiffening."""
from __future__ import annotations

SLUG = 'a17'

PILLAR = 'architecture'

_SCITE = {
    'doi': '10.1260/0266-3511.28.3-4.187',
    'fetched_on': '2026-12-01',
    'citing_publications': 182,
    'supporting': 0,
    'mentioning': 91,
    'contrasting': 0,
    'retracted': False,
    'summary': (
        'Scite index entry [observed: Scite ML citation classification, accessed 2026-12-01] for Lienhard, '
        'Alpermann, Gengnagel, and Knippers, "Active Bending, a Review on Structures where Bending is Used as a '
        'Self-Formation Process" (International Journal of Space Structures 28(3-4), 187–196, 2013, '
        'DOI 10.1260/0266-3511.28.3-4.187): 182 citing publications, with 0 supporting, 91 mentioning, and '
        '0 contrasting classified citation statements, and zero retraction notices. Counts describe that review '
        'paper, not this folio\'s idealized spherical gridshell model.'
    ),
}

FOLIO = {
    'folio_id': 'A.17',
    'slug': 'a17',
    'pillar': 'architecture',
    'category_code': 'A',
    'parent_folios': ['A.02', 'A.09', 'A.13', 'A.16'],
    'lineage_mode': (
        'CONTINUATION · Continues A.02 Reciprocal Timber Gridshells, A.09 Bending-Active Timber, '
        'A.13 Isler Shell Buckling & A.16 Dynamic Relaxation'
    ),
    'title': (
        'Bending-Active Elastic Timber Gridshells: Chebyshev Compass-Net Scissor Kinematics, '
        'Biaxial Forming Stress & Slip-Coupled Double-Layer Stiffening'
    ),
    'subtitle': (
        'Continuing A.02 timber gridshells, A.09 active bending, A.13 shell buckling, and A.16 dynamic '
        'relaxation with an explanation of how thin stacked wood laths bend onto a curved dome while sliding '
        'freely and stiffen after shear blocks clamp the layers together, checked against two independent '
        'solvers while real timber limits remain open.'
    ),
    'date_published': '2026-12-01',
    'date_redated': '2026-12-01',
    'current_edition': 'REV 1.0',
    'status_badge': 'ELASTIC GRIDSHELL · REV 1.0',
    'primary_kernel': 'skills/architecture/a17/verify_a17_elastic_gridshell.py',
    'governing_law': (
        '∂²γ/(∂u ∂v) = −(1/R²) sin γ · σ_biax,max = (E_0/2)(d/R + b |κ_g|_max) · '
        '(EI)_eff = 2 E_0 (I_1 + γ_eff A_1 a_sym²) · p_cr^act = γ_kd (4/R²) √(B_m D_eff)'
    ),
    'governing_law_latex': r"\frac{\partial^2 \gamma}{\partial u\,\partial v} = -\frac{1}{R^2}\sin\gamma, \\ \sigma_{\mathrm{biax,\max}} = \frac{E_0}{2}\left(\frac{d}{R} + b|\kappa_g|_{\max}\right), \\ (EI)_{\mathrm{eff}} = 2 E_0(I_1 + \gamma_{\mathrm{eff}} A_1 a_{\mathrm{sym}}^2), \\ p_{\mathrm{cr}}^{\mathrm{act}} = \gamma_{\mathrm{kd}}\frac{4}{R^2}\sqrt{B_m D_{\mathrm{eff}}}",
    'colophon': {
        'identifier': 'A.17 · Bending-Active Elastic Timber Gridshells & Slip-Coupled Stiffening · REV 1.0',
        'kernels': (
            '3D Sphere Compass Net & Chebyshev Sine-Gordon PDE · Grid-Wide Biaxial Forming Stress · '
            'Double-Layer Interlayer-Slip Stiffening'
        ),
        'benchmarks': (
            'Assumed model values (not measurements): R = 20.0 m · a = 0.50 m · 20 × 20 half-grid '
            '(19.18 m meridian span, 2.448 m crown rise) · 50 × 40 mm laths · γ_corner = 75.72° · '
            'σ_biax,max = 17.88 MPa ≤ 20.80 MPa (0.859 util; 17.80 MPa corner) · γ_eff = 0.8468 · '
            '(EI)_eff = 65.480 kN·m² (11.16× vs. 5.867 sliding) · SF = 5.30 vs. 1.59 unlocked'
        ),
        'bridge': (
            'Continues A.02/A.09/A.13/A.16 · An explanation of an idealized spherical model, not a structural '
            'design method'
        ),
    },
    'sliders': [
        {
            'label': 'Shear-Block Slip Stiffness',
            'min': 0.0,
            'max': 20.0,
            'step': 0.5,
            'value': 6.0,
            'unit': ' kN/mm',
        },
        {
            'label': 'Single Lath Depth',
            'min': 30.0,
            'max': 75.0,
            'step': 2.5,
            'value': 40.0,
            'unit': ' mm',
        },
    ],
    'steps': [
        (
            'Stage 1 (Chebyshev Compass-Net Scissor Kinematics): Continuous spliced timber laths pinned through '
            'circular center-bolt crossings at fixed spacing a = 0.50 m scissor in plane without axial stretching, '
            'while longitudinally slotted outer-ply holes let stacked parallel laths slide along their axes during '
            'erection (topic lineage: Liddell 2015, DOI 10.1016/j.csse.2015.08.001; Bouhaya, Baverel, and Caron '
            '2014, DOI 10.1007/s00158-014-1088-9; bibliographic records read). On an idealized R = 20.0 m spherical '
            'cap across a 20 × 20 quadrant (10.000 m lath chord sum, 10.0003 m spherical arc, 19.18 m meridian '
            'span, 2.448 m crown rise, 5.169 m corner drop), cancellation-free 3D Householder sphere-reflection '
            'compass geometry narrows the crossing angle from 90.0° at the crown to 75.72° at the corner (14.28° '
            'shear, above the assumed 45.0° collision floor), agreeing within 0.0012° with the intrinsic Chebyshev '
            'sine-Gordon equation ∂²γ/(∂u ∂v) = −(1/R²) sin γ.'
        ),
        (
            'Stage 2 (Grid-Wide Normal & Geodesic Biaxial Forming Stress Window): During erection, two stacked lath '
            'layers slide uncoupled through their longitudinal slots so normal bending stress scales with '
            'single-lath thickness d = 40.0 mm rather than full stack depth (topic lineage: Lienhard et al. 2013, '
            'DOI 10.1260/0266-3511.28.3-4.187; bibliographic record read). At assumed E_0 = 11.0 GPa and b = 50.0 '
            'mm, laths bend normal to the sphere at κ_n = 1/R = 0.05000 m⁻¹ (σ_crown = E_0 d / (2 R) = 11.00 MPa) '
            'and tangentially at geodesic curvature |κ_g| = |∂γ/∂u|. Because scissoring reduces sin γ < 1 toward '
            'the corner, |κ_g| peaks at the orthogonal perimeter mid-edge (u = 0, v = s_max) at |κ_g|_max = '
            '0.02500 m⁻¹ (+6.88 MPa lateral stress, peak biaxial fiber stress 17.88 MPa, utilization 0.859 ≤ 1.00 '
            'against the assumed short-term limit 0.65 f_mk = 20.80 MPa at f_mk = 32.0 MPa), slightly above the '
            'scissored corner (|κ_g|_corner = 0.02474 m⁻¹, +6.80 MPa lateral, 17.80 MPa biaxial).'
        ),
        (
            'Stage 3 (Post-Forming Shear-Block Slip Stiffening): In a four-ply [u_1, v_1, u_2, v_2] stack, the '
            'intervening 40.0 mm cross-lath holds the two parallel u-laths at center-to-center distance d_c = '
            '80.0 mm (symmetric normal half-arm a_sym = d = 40.0 mm, invariant under in-plane scissoring; topic '
            'lineage on partial-slip composite beams: Girhammar 2009, DOI 10.1016/j.ijmecsci.2009.05.003, '
            'bibliographic record read). Clamping timber shear-block assemblies with assumed net lath-to-lath slip '
            'modulus K_ser = 6.0 kN/mm at spacing s_b = 1.0 m over half-arch wavelength L_eff = 10.0 m yields '
            'single-ply reference slip factor γ_1 = 0.7343 and symmetric double-layer Steiner efficiency γ_eff = '
            '2 γ_1 / (1 + γ_1) = 0.8468 in this folio\'s stacked-ply derivation, lifting rib stiffness 11.16× from '
            '(EI)_0 = 5.867 kN·m² to (EI)_eff = 65.480 kN·m² (76.267 kN·m² rigid ceiling) and matching a '
            '600-interval h²-scaled tridiagonal interlayer-slip boundary-value solve to 3.2 × 10⁻⁷ relative '
            'difference.'
        ),
        (
            'Stage 4 (Equivalent Braced-Shell Buckling & Open Real-World Boundaries): Coupling crown-spacing '
            'membrane stiffness B_m = 2 E_0 A_1 / a = 88.00 MN/m with post-locked flexural rigidity D_eff = '
            '(EI)_eff / a = 130.96 kN·m in the continuum shell relation p_cr^cl = (4 / R²) √(B_m D_eff) = '
            '33.95 kN/m² (combining 1D beam slip with an idealized diagonally braced cap expression that reduces '
            'to Zoelly\'s ν = 0 formula when homogeneous) and applying assumed knockdown γ_kd = 0.25 gives '
            'p_cr^act = 8.49 kN/m² and modeled buckling ratio SF = 5.30 ≥ 3.00 at assumed service load q_serv = '
            '1.60 kN/m². Leaving shear blocks unlocked (K_ser = 0) drops p_cr^act to 2.54 kN/m² and SF to 1.59 < '
            '3.00; omitting diagonal cable shear compliance, hygromorphic wood creep, finger-joint splitting, and '
            'asymmetric snow drift restricts this model strictly to mathematical explanation.'
        ),
    ],
    'readouts': [
        {
            'label': 'Corner Scissor Angle (Fixed Grid)',
            'value': '75.72° (14.28° Shear · Floor 45.0° · Fixed Grid)',
        },
        {
            'label': 'Peak Mid-Edge Forming Stress',
            'value': '17.88 MPa ≤ 20.80 MPa (Util 0.859, model)',
        },
        {
            'label': 'Slip-Coupled Rib Stiffness',
            'value': '65.480 kN·m² (11.16× vs. 5.867 Sliding · γ_eff = 0.8468)',
        },
        {
            'label': 'Modeled Buckling & Forming Window',
            'value': 'SF = 5.30 ≥ 3.00 · Within Forming & Buckling Bounds',
        },
    ],
    'spec_plate': {
        'division': 'EXPLANATORY MODEL · TIMBER GRIDSHELL MECHANICS (NOT A DESIGN SPEC)',
        'title': 'Double-Layer Pinned-and-Slotted Elastic Timber Gridshell & Shear-Block Grid (20.0 m Radius Model)',
        'body': (
            'An explanation of a simplified two-stage structural model (not a design method; none of its assumed '
            'numbers may be used on a real structure) coupling Chebyshev compass-net kinematics on an idealized '
            'R = 20.0 m spherical cap with grid-wide uncoupled forming fiber stress and post-erection shear-block '
            'clamping across two parallel 50 × 40 mm timber lath plies per direction. Continuum buckling figures '
            'assume post-locking diagonal bracing and omit wood viscoelastic creep relaxation, finger-joint '
            'fracture, bolt-hole splitting, wind suction, eccentric snow drift, and support ring flexibility.'
        ),
        'meta': (
            'Topic-lineage bibliography (index records read only): Lienhard et al. 2013 '
            '(DOI 10.1260/0266-3511.28.3-4.187) · Liddell 2015 (DOI 10.1016/j.csse.2015.08.001) · '
            'Bouhaya, Baverel & Caron 2014 (DOI 10.1007/s00158-014-1088-9) · Girhammar 2009 '
            '(DOI 10.1016/j.ijmecsci.2009.05.003) · Grönquist et al. 2020 (DOI 10.1098/rsos.192210) · '
            'Golański et al. 2026 (DOI 10.3390/ma19020341) · Assumed model values, not measurements'
        ),
    },
    'sidenote_1': {
        'kicker': 'SIDENOTE A.17-A · PERIMETER MID-EDGE VS. SCISSORED CORNER GEODESIC CURVATURE',
        'body': (
            'On a spherical Chebyshev net satisfying ∂²γ/(∂u ∂v) = −(1/R²) sin γ with γ(u, 0) = γ(0, v) = π/2, '
            'tangential geodesic curvature along a u-lath equals |κ_g| = |∂γ/∂u| = (1/R²) ∫_0^v sin γ(u, η) dη. '
            'Along the central meridian u = 0, crossings stay orthogonal (sin γ = 1), so |κ_g| reaches its grid '
            'maximum s_max / R² = 0.02500 m⁻¹ at the perimeter mid-edge (u = 0, v = s_max), yielding 17.88 MPa '
            'biaxial stress—slightly above 17.80 MPa at the scissored corner (u = s_max, v = s_max) where sin γ < 1. '
            'Checking only crown normal bending (11.00 MPa) misses 6.88 MPa of lateral edge bending and fails our '
            'verifier\'s crown-only-forming defect gate.'
        ),
    },
    'sidenote_2': {
        'kicker': 'SIDENOTE A.17-B · STACKED-PLY NORMAL LEVER ARM AND TRIDIAGONAL BVP CHECK',
        'body': (
            'In a four-ply [u_1, v_1, u_2, v_2] crossing stack of thickness d each, layer v_1 separates u_1 and u_2 '
            'by center-to-center distance d_c = 2 d along the surface normal, so each u-ply sits at normal half-arm '
            'a_sym = d regardless of in-plane scissor angle γ. Under half-sine moment M(x) = M_0 sin(π x / L_eff) '
            'with smeared connector stiffness k = K_ser / s_b, solving the interlayer axial-force differential '
            'equation −N\'\'(x) + k (2 / [E_0 A_1] + d_c² / [EI]_0) N(x) = (k d_c / [EI]_0) M(x) on 600 intervals '
            'gives (EI)_bvp = 65.4801 kN·m², matching closed-form γ_eff = 2 γ_1 / (1 + γ_1) (65.4801 kN·m²) '
            'within 3.2 × 10⁻⁷ relative error.'
        ),
    },
    'skill': {
        'filename': 'bending-active-timber-gridshell-SKILL.md',
        'name': 'bending-active-timber-gridshell',
        'description': (
            'AI-agnostic architectural mechanics skill for bending-active elastic timber gridshells, combining '
            'Chebyshev compass-net scissor kinematics, grid-wide normal-plus-geodesic forming stress checks, and '
            'interlayer-slip double-layer stiffening cross-checked by finite differences. An explanation of a '
            'simplified model, not a structural design method.'
        ),
        'rules': [
            (
                'This is an explanation of an idealized mathematical model, not a structural design method; none '
                'of its assumed parameters or numbers may be used on a real structure.'
            ),
            (
                'Enforce 0 < a < 2 R, (n_half + 1) * 2 * asin(a / (2 R)) < pi, positive outward Jacobian '
                '(t_u x t_v) . n_hat > 0, and gamma_min <= gamma_{i,j} <= 180 - gamma_min across all nodes in '
                'crown-offset 3D coordinates, cross-checking corner gamma against d^2(gamma)/(du dv) = '
                '-(1 / R^2) sin(gamma) on geodesic arc length.'
            ),
            (
                'Evaluate uncoupled single-lath biaxial erection fiber stress across the entire grid—including '
                'the orthogonal perimeter mid-edge geodesic peak |kappa_g|_max as well as the scissored corner—via '
                'sigma_biax,max = 0.5 * E_0 * (d / R + b * |kappa_g|_max) <= forming_stress_ratio * f_mk.'
            ),
            (
                'Require s_b <= L_eff / 2 and even bvp_intervals >= 200; treating K_ser as the lumped lath-to-lath '
                'slip modulus of one shear-block assembly connecting u_1 and u_2, compute single-ply reference '
                'factor gamma_1 = K_ser * L_eff^2 / (K_ser * L_eff^2 + pi^2 * E_0 * A_1 * s_b) (safe at K_ser = 0) '
                'and symmetric two-layer Steiner efficiency gamma_eff = 2 * gamma_1 / (1 + gamma_1) with normal '
                'half-arm a_sym = d, cross-checked against an h^2-scaled tridiagonal interlayer-slip BVP solve.'
            ),
            (
                'Compare post-locked continuum critical pressure p_cr^act = gamma_kd * (4 / R^2) * sqrt(B_m * '
                'D_eff) against unlocked K_ser = 0 sliding failure, stating explicitly that post-locking diagonal '
                'shear bracing is assumed and wood creep, finger-joint fracture, bolt splitting, and snow drift '
                'are omitted.'
            ),
        ],
    },
    'revisions': [
        {
            'edition': 'REV 1.0',
            'date': '2026-12-01',
            'summary': (
                'REV 1.0 (Published 2026-12-01): Volume VII Architecture folio continuing A.02, A.09, A.13, and '
                'A.16 with Chebyshev compass-net scissoring on a sphere, grid-wide biaxial normal-plus-geodesic '
                'forming stress bounds, and post-locked interlayer-slip double-layer stiffening verified against '
                'an independent finite-difference boundary-value solver.'
            ),
            'opus': (
                'Independent verification: all seven cited DOIs resolved on Crossref, OpenAlex, and Scite on '
                '2026-12-01 with zero retraction notices; because only bibliographic index records were read in '
                'this run, each source is cited strictly for its bibliographic subject, while every equation, '
                'Chebyshev PDE cross-check, and 600-interval tridiagonal BVP solve is recomputed offline by '
                'skills/architecture/a17/verify_a17_elastic_gridshell.py (with --planted-defect).'
            ),
        },
    ],
    'volume': 7,
    'volume_code': 'VOL. 07',
    'reading_time': '22 MIN READ',
    'word_count': '4,900 WORDS',
    'scite': dict(_SCITE),
}

LONGFORM_DATA = {
    'reading_time': '22 MIN READ',
    'word_count': '4,900 WORDS',
    'parent_folios': ['A.02', 'A.09', 'A.13', 'A.16'],
    'lineage_mode': (
        'CONTINUATION · Continues A.02 Reciprocal Timber Gridshells, A.09 Bending-Active Timber, '
        'A.13 Isler Shell Buckling & A.16 Dynamic Relaxation'
    ),
    'why_it_matters': (
        'Just as two stacked paperback books bend effortlessly while their edges slide and stiffen sharply once '
        'binder clips clamp them together, a double-layer timber gridshell needs free sliding to survive erection '
        'and bolted shear blocks to resist winter buckling afterward.'
    ),
    'scite': dict(_SCITE),
    'act1_title': 'Act I — Supple Flat Lattice, Deep Clamped Ribs, and the Two-Stage Timber Trade-Off',
    'act1_dropcap': (
        'Carpenters raising a curved timber roof face an old physical contradiction. Thick beams resist winter snow '
        'once the shell stands, yet thick lumber snaps when crews bend straight boards into a dome. Thin strips bend '
        'without breaking. Left loose after lifting, however, those thin strips sag and buckle under modest roof '
        'loads. Ian Liddell recounted in 2015 how Frei Otto and collaborating engineers answered that dilemma with '
        'two stacked layers of slender laths. Bolted through slotted crossings on flat ground, the grid scissors '
        'into a dome while twin layers slide freely past one another. Timber shear blocks then clamp the curved '
        'layers into deep composite ribs, though wood creep, joint splitting, and uneven snow remain open hazards. '
        'This page is an explanation of a simplified model, not a design method, and none of its numbers may be '
        'used on a real structure.'
    ),
    'act1_plain_bridge': (
        'In plain words, start on flat ground with a square lattice of thin wooden strips. Two matching layers sit '
        'stacked on top of each other. Round bolts pin the crossings so square openings can tilt into diamonds like '
        'garden trellis scissors. Slotted outer holes let the upper strip slide lengthwise over the lower strip '
        'while crews lift the mat upward. Because each thin strip bends around its own center during lifting, '
        'bending stress stays gentle enough for clear timber. Thin wood strips bend into a smooth dome while '
        'sliding freely, then stiffen once wooden blocks clamp the stacked layers together. Clamping those blocks '
        'between crossings forces both layers to push and pull as one deeper rib. Real roofs still face long-term '
        'sag, knot defects, and drifting snow. Every figure here comes from an educational model rather than a '
        'structural design procedure, so none may be applied to real construction.'
    ),
    'act1_body': (
        'Structural mechanics literature approaches elastic timber gridshells across four linked problems whose '
        'bibliographic lineage anchors our scope: Ulf Arne Girhammar (2009, International Journal of Mechanical '
        'Sciences, DOI 10.1016/j.ijmecsci.2009.05.003; Scite index checked 2026-12-01: 118 citing publications, '
        'with 3 supporting, 73 mentioning, and 0 contrasting classified statements [observed: Scite ML citation '
        'classification, accessed 2026-12-01]) analyzed composite beams with partial interlayer slip; Julian '
        'Lienhard, Holger Alpermann, Christoph Gengnagel, and Jan Knippers (2013, International Journal of Space '
        'Structures, DOI 10.1260/0266-3511.28.3-4.187; 182 citing publications, 0 supporting, 91 mentioning, '
        '0 contrasting [observed: Scite ML citation classification, accessed 2026-12-01]) reviewed active bending '
        'as a self-formation process; Lamia Bouhaya, Olivier Baverel, and Jean-François Caron (2014, Structural '
        'and Multidisciplinary Optimization, DOI 10.1007/s00158-014-1088-9) studied gridshell bar orientation on '
        'compass nets; Ian Liddell (2015, Case Studies in Structural Engineering, DOI 10.1016/j.csse.2015.08.001) '
        'chronicled Frei Otto and the development of gridshells; Philippe Grönquist et al. (2020, Royal Society '
        'Open Science, DOI 10.1098/rsos.192210) examined hygromorphic self-shaping wood gridshells; and Mateusz '
        'Golański et al. (2026, Materials, DOI 10.3390/ma19020341) compared engineered timber thin-shell systems. '
        'Because this run read bibliographic index records and Scite tallies rather than full subscription texts, '
        'those six works are cited strictly for their subjects; all derivations, solvers, and model values below '
        'are this folio\'s own.'
    ),
    'act1_stakes': (
        'Two silent idealization traps ruin back-of-the-envelope gridshell estimates whenever either stage is '
        'oversimplified. During forming, checking only vertical arch curvature at the crown overlooks sideways '
        'geodesic bending along the outer perimeter, which adds nearly seven megapascals of edge fiber stress in '
        'our twenty-meter spherical reference dome and peaks at the orthogonal mid-edge rather than the scissored '
        'corner. After erection, assuming bolted wooden blocks fuse both plies into one solid monolith overstates '
        'composite rib stiffness, whereas forgetting to lock the slots leaves the two thin layers sliding '
        'independently so modeled shell buckling falls well below an illustrative three-fold margin.'
    ),
    'pullquote': (
        '"Thin laths survive erection only while twin layers slide apart; the dome survives winter loads only '
        'after shear blocks lock that sliding back together."'
    ),
    'chronology': [
        (
            '2009',
            'Girhammar publishes "A simplified analysis method for composite beams with interlayer slip" in '
            'International Journal of Mechanical Sciences (DOI 10.1016/j.ijmecsci.2009.05.003).'
        ),
        (
            '2013',
            'Lienhard, Alpermann, Gengnagel, and Knippers publish "Active Bending, a Review on Structures where '
            'Bending is Used as a Self-Formation Process" (DOI 10.1260/0266-3511.28.3-4.187).'
        ),
        (
            '2014–2015',
            'Bouhaya, Baverel, and Caron (2014, DOI 10.1007/s00158-014-1088-9) study gridshell bar orientation, '
            'and Liddell (2015, DOI 10.1016/j.csse.2015.08.001) reviews Frei Otto and gridshell development.'
        ),
        (
            '2020–2026',
            'Grönquist et al. (2020, DOI 10.1098/rsos.192210) model hygromorphic wood gridshells, and Golański '
            'et al. (2026, DOI 10.3390/ma19020341) compare timber gridshell, segmented, and hybrid thin shells.'
        ),
    ],
    'act2_title': 'Act II — Cross-Field Intuition: Two Clamped Paperbacks, Scissored Squares, and Slip Efficiency',
    'act2_analogy': (
        'Hold two thin paperback books loosely stacked in your hands and flex them upward into a gentle arch. '
        'Their covers and pages slide freely past one another at the ends, so bending the pair takes barely more '
        'effort than bending one book at a time. Now hold that curved shape, pinch heavy binder clips along both '
        'long edges so the covers can no longer slide, and press downward on the arch crown: the clipped stack '
        'suddenly pushes back like a thick board because top and bottom books must stretch and compress around the '
        'whole stack depth. Where this tabletop picture stops: paperback pages touch continuously across flat '
        'sheets, whereas a double-layer timber gridshell crosses four woven lath plies at discrete bolted nodes '
        'that scissor into diamonds across a doubly curved dome and still yield slightly at every wooden block.'
    ),
    'act2_plain_primer': (
        'Try both sliders together in the interactive workbench below. Shear-Block Slip Stiffness comes first, '
        'running from zero for unlocked slots that slide freely up to twenty kilonewtons per millimeter for stiff '
        'clamped blocks spaced one meter apart. Single Lath Depth follows, spanning thirty to seventy-five '
        'millimeters on the fixed twenty-meter radius dome. Readout one holds the fixed corner scissor angle of '
        'the compass net, while Readout two tracks peak biaxial forming stress during uncoupled lifting against '
        'an assumed short-term timber limit. Watch Readouts three and four as clamping stiffness lifts composite '
        'rib rigidity and crosses the illustrative buckling margin while overly thick laths overstress during '
        'forming.'
    ),
    'distill_diagram': {
        'analogy_title': 'Sliding Paperbacks Then Clamped Edges',
        'analogy_sub': 'Free interlayer slip keeps forming stress gentle before clamped blocks build composite depth',
        'force_a_title': 'Shear-Block Slip Stiffness',
        'force_a_sub': 'Tighter blocks arrest longitudinal sliding and couple twin plies across the cross-lath gap',
        'force_b_title': 'Single Lath Depth',
        'force_b_sub': 'Thicker laths stiffen the locked shell yet raise normal fiber stress linearly during forming',
        'threshold_title': 'Two-Stage Forming and Buckling Window',
        'threshold_pass': 'Thin laths stay under 20.80 MPa during lifting while locked ribs clear SF 3.00 in the model',
        'threshold_fail': 'Unlocked slots drop buckling SF to 1.59, whereas laths 52.5 mm or deeper overstress on lift',
    },
    'act2_intuition': (
        'Step from physical intuition to the four coupled equations on an idealized sphere of radius R = 20.0 m '
        'woven from continuous laths at crossing chord spacing a = 0.50 m across an n_half = 20 quadrant (meridian '
        'chord sum L_eff = 10.0 m, geodesic half-arc s_max = 20 R arcsin(a / [2 R]) = 10.00026 m, horizontal '
        'meridian span 19.18 m, crown rise 2.448 m, corner drop 5.169 m). Because center pins fix arc spacing '
        'along both lath families (u, v) ∈ [−s_max, s_max]², Gauss\'s intrinsic equation for a Chebyshev net on a '
        'surface of constant Gaussian curvature K = 1 / R² governs the crossing angle γ(u, v) via the hyperbolic '
        'sine-Gordon PDE ∂²γ/(∂u ∂v) = −(1 / R²) sin γ with orthogonal center meridians γ(u, 0) = γ(0, v) = π/2. '
        'Constructing the exact 3D equal-chord compass net by cancellation-free Householder sphere reflections '
        'narrows γ from 90.00° at the crown to γ_corner = 75.7237° at (s_max, s_max) (14.28° shear distortion, '
        'well above the assumed 45.0° collision floor), agreeing with a 200 × 200 predictor-corrector integration '
        'of ∂²γ/(∂u ∂v) = −(1 / R²) sin γ (75.7248°) to 0.0012°. During uncoupled erection of b × d = 50.0 × '
        '40.0 mm laths at assumed modulus E_0 = 11.0 GPa, normal curvature κ_n = 1 / R = 0.05000 m⁻¹ induces '
        'σ_crown = E_0 d / (2 R) = 11.00 MPa while tangential geodesic curvature |κ_g| = |∂γ/∂u| peaks at the '
        'orthogonal perimeter mid-edge (0, s_max) at |κ_g|_max = 0.025002 m⁻¹, adding σ_geod,max = E_0 b '
        '|κ_g|_max / 2 = 6.88 MPa so σ_biax,max = 17.88 MPa ≤ 0.65 f_mk = 20.80 MPa (assumed f_mk = 32.0 MPa, '
        'utilization 0.859; corner biaxial stress is 17.80 MPa).'
    ),
    'act2_deepening': (
        'Once the shell reaches its spherical profile, timber shear blocks are bolted between parallel plies at '
        'spacing s_b = 1.0 m across the [u_1, v_1, u_2, v_2] four-layer weave. Because cross-ply v_1 of thickness '
        'd sits sandwiched between u_1 and u_2, the two parallel u-laths have center-to-center normal separation '
        'd_c = 2 d = 80.0 mm, giving each ply a symmetric Steiner half-arm a_sym = d = 40.0 mm measured from the '
        'pair centroid. With single-ply area A_1 = b d = 2.00 × 10⁻³ m², second moment I_1 = b d³ / 12 = 2.667 × '
        '10⁻⁷ m⁴, and smeared net lath-to-lath block-assembly stiffness k = K_ser / s_b, balancing axial slip '
        'u_s\'\'(x) across half-sine buckling wavelength L_eff = 10.0 m yields single-ply reference factor γ_1 = '
        '(K_ser L_eff²) / (K_ser L_eff² + π² E_0 A_1 s_b) = 0.7343 at K_ser = 6.0 kN/mm and symmetric two-ply '
        'Steiner efficiency γ_eff = 2 γ_1 / (1 + γ_1) = 0.8468. Effective rib bending stiffness jumps 11.16× from '
        'uncoupled (EI)_0 = 2 E_0 I_1 = 5.867 kN·m² toward rigid monolith ceiling (EI)_rigid = 2 E_0 (I_1 + '
        'A_1 d²) = 76.267 kN·m², landing at (EI)_eff = 2 E_0 (I_1 + γ_eff A_1 d²) = 65.480 kN·m² and matching an '
        'independent 600-interval tridiagonal BVP solve (65.4801 kN·m²) to 3.2 × 10⁻⁷ relative error. Substituting '
        'membrane stiffness B_m = 2 E_0 A_1 / a = 88.00 MN/m and smeared flexural stiffness D_eff = (EI)_eff / a = '
        '130.96 kN·m into the idealized diagonally braced shell relation p_cr^act = γ_kd (4 / R²) √(B_m D_eff) '
        'with assumed imperfection knockdown γ_kd = 0.25 gives p_cr^act = 8.49 kN/m² and SF = p_cr^act / q_serv = '
        '5.30 ≥ 3.00 at assumed q_serv = 1.60 kN/m², whereas leaving K_ser = 0 collapses D_eff to 11.73 kN·m, '
        'p_cr^act to 2.54 kN/m², and SF to 1.59 < 3.00.'
    ),
    'walkthrough': [
        (
            'Experiment 1 (Unlocked Sliding Slots vs. Reference Clamping at d = 40.0 mm): Start at K_ser = 6.0 '
            'kN/mm and d = 40.0 mm, where σ_biax,max = 17.88 MPa ≤ 20.80 MPa, γ_eff = 0.8468, (EI)_eff = 65.480 '
            'kN·m² (11.16×), and SF = 5.30 ≥ 3.00. Drag Shear-Block Slip Stiffness all the way down to K_ser = '
            '0.0 kN/mm: γ_eff drops to 0.0000, (EI)_eff falls to sliding (EI)_0 = 5.867 kN·m² (1.00×), and '
            'buckling drops to SF = 1.59 < 3.00 (UNLOCKED SLIP BUCKLING DEFICIT).'
        ),
        (
            'Experiment 2 (Crossing the Forming Overstress Cliff at d ≥ 52.5 mm): Return K_ser to 6.0 kN/mm and '
            'raise Single Lath Depth from 40.0 mm to 50.0 mm (σ_biax,max = 20.63 MPa ≤ 20.80 MPa, Util 0.992, '
            'SF = 8.15), then step one notch further to d = 52.5 mm: normal bending pushes peak mid-edge stress '
            'to 21.31 MPa > 20.80 MPa (Util 1.025), triggering FORMING OVERSTRESS even though locked buckling '
            'reaches SF = 8.95.'
        ),
        (
            'Experiment 3 (Diminishing Returns Approaching Rigid Steiner Lock): Set d = 40.0 mm and sweep K_ser '
            'from 6.0 kN/mm up to 20.0 kN/mm. Efficiency γ_eff climbs from 0.8468 to 0.9485 and (EI)_eff rises '
            'from 65.480 to 72.642 kN·m² (12.38×, SF = 5.59), asymptotically approaching—yet never reaching—the '
            '76.267 kN·m² rigid-monolith ceiling.'
        ),
    ],
    'act4_title': 'Act IV — Dual Numerical Verification and Open Timber Gridshell Realities',
    'act4_human_ai': (
        'Every geometric and mechanical claim on this page is cross-checked by an independent numerical method in '
        'skills/architecture/a17/verify_a17_elastic_gridshell.py using only the Python 3.10+ standard library. '
        'First, 3D equal-chord sphere reflections written in crown-offset coordinates (avoiding catastrophic '
        'subtraction near z ≈ R) verify every chord length to 10⁻¹³ m and match a 200 × 200 finite-difference '
        'sine-Gordon PDE integration within 0.0012°. Second, closed-form Steiner slip efficiency γ_eff = 2 γ_1 / '
        '(1 + γ_1) is checked against an h²-scaled 600-interval Thomas tridiagonal boundary-value solver for '
        'interlayer axial force N(x), agreeing to 3.2 × 10⁻⁷ relative difference while deterministically '
        'rejecting three planted defects: crown-only forming stress, rigid γ_1 = 1 Steiner lock, and unlocked '
        'K_ser = 0 sliding.'
    ),
    'act4_deepening': (
        'This Tier T2 model remains strictly an educational idealization falsified wherever real timber shell '
        'physics dominates. First, Stage 4\'s continuum buckling expression (4 / R²) √(B_m D_eff) assumes dense '
        'post-locking diagonal cable or strut bracing that restores in-plane membrane shear rigidity; an unbraced '
        'diamond mesh deforms in Treloar-like trellis shear at far lower loads. Second, natural wood is '
        'hygroscopic and viscoelastic (topic context: Grönquist et al. 2020, DOI 10.1098/rsos.192210): moisture '
        'cycling relaxes initial forming stresses yet amplifies long-term creep deflections under sustained snow '
        'loads. Third, finger-joint tensile brittle fracture, bolt-slot splitting perpendicular to grain, wind '
        'suction uplift, asymmetric snow drift, and edge-ring flexibility govern real limit-state engineering '
        '(comparative thin-shell context: Golański et al. 2026, DOI 10.3390/ma19020341). None of this folio\'s '
        'assumed values may be used on a real structure.'
    ),
    'cf_bridge': '',
    'sources': [
        (
            'Lienhard, J., Alpermann, H., Gengnagel, C., & Knippers, J. (2013). Active Bending, a Review on '
            'Structures where Bending is Used as a Self-Formation Process. International Journal of Space '
            'Structures, 28(3-4), 187–196. DOI: 10.1260/0266-3511.28.3-4.187.'
        ),
        (
            'Liddell, I. (2015). Frei Otto and the development of gridshells. Case Studies in Structural '
            'Engineering. DOI: 10.1016/j.csse.2015.08.001.'
        ),
        (
            'Bouhaya, L., Baverel, O., & Caron, J.-F. (2014). Optimization of gridshell bar orientation using a '
            'simplified genetic approach. Structural and Multidisciplinary Optimization. '
            'DOI: 10.1007/s00158-014-1088-9.'
        ),
        (
            'Girhammar, U. A. (2009). A simplified analysis method for composite beams with interlayer slip. '
            'International Journal of Mechanical Sciences. DOI: 10.1016/j.ijmecsci.2009.05.003.'
        ),
        (
            'Grönquist, P., et al. (2020). Computational analysis of hygromorphic self-shaping wood gridshell '
            'structures. Royal Society Open Science, 192210. DOI: 10.1098/rsos.192210.'
        ),
        (
            'Golański, M., et al. (2026). Parametric Material Optimization and Structural Performance of '
            'Engineered Timber Thin-Shell Structures: Comparative Analysis of Gridshell, Segmented, and Hybrid '
            'Systems. Materials, 19(2), 341. DOI: 10.3390/ma19020341.'
        ),
        (
            'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the context of '
            'citations and classifies their intent using deep learning (https://scite.ai). Quantitative Science '
            'Studies, 2(3), 882–898. DOI: 10.1162/qss_a_00146.'
        ),
    ],
    'svg': (
        '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="Double-layer elastic timber '
        'gridshell meridian rib section with shear blocks beside forming stress, rib stiffness, and buckling bars">\n'
        '            <line x1="40" y1="168" x2="352" y2="168" stroke="currentColor" stroke-opacity="0.32"/>\n'
        '            <text x="44" y="21" font-size="10.2" font-weight="600" fill="currentColor">Double-Layer Rib Section &amp; Shear-Block Clamping</text>\n'
        '            <text x="44" y="36" font-size="8.2" fill="currentColor" fill-opacity="0.78">R = 20.0 m dome · 19.18 m span · [u₁, v₁, u₂, v₂] ply separation exaggerated</text>\n'
        '            <path id="tp-a17-arch-outer" data-custom-curve="1" d="M 48 160 Q 196 42 344 160" fill="none" stroke="var(--tp-prussian)" stroke-width="3.2" vector-effect="non-scaling-stroke"/>\n'
        '            <path id="tp-a17-arch-inner" data-custom-curve="1" d="M 54 166 Q 196 56 338 166" fill="none" stroke="var(--tp-verdigris)" stroke-width="3.2" vector-effect="non-scaling-stroke"/>\n'
        '            <g id="tp-a17-blocks" fill="var(--tp-sienna)" fill-opacity="0.72" stroke="var(--tp-sienna)" stroke-width="1.4">\n'
        '              <rect x="96" y="122" width="9" height="10" rx="1.5"/>\n'
        '              <rect x="143" y="96" width="9" height="10" rx="1.5"/>\n'
        '              <rect x="191.5" y="86" width="9" height="10" rx="1.5"/>\n'
        '              <rect x="240" y="96" width="9" height="10" rx="1.5"/>\n'
        '              <rect x="287" y="122" width="9" height="10" rx="1.5"/>\n'
        '            </g>\n'
        '            <circle cx="48" cy="164" r="4" fill="currentColor"/>\n'
        '            <circle cx="344" cy="164" r="4" fill="currentColor"/>\n'
        '            <text id="tp-a17-arch-lbl" x="196" y="186" text-anchor="middle" font-size="8.6" fill="currentColor">γ_corner = 75.72° · K_ser = 6.0 kN/mm · d = 40.0 mm · γ_eff = 0.8468</text>\n'
        '            <line x1="372" y1="24" x2="372" y2="192" stroke="currentColor" stroke-opacity="0.2"/>\n'
        '            <text x="386" y="21" font-size="10.2" font-weight="600" fill="currentColor">Forming, Stiffness &amp; Buckling (Model)</text>\n'
        '            <text x="386" y="36" font-size="8.0" fill="currentColor" fill-opacity="0.76">Limits: σ ≤ 20.80 MPa · Buckling SF ≥ 3.00</text>\n'
        '            <line x1="392" y1="104" x2="452" y2="104" stroke="var(--tp-minium)" stroke-width="1.2" stroke-dasharray="4,3"/>\n'
        '            <line x1="548" y1="149" x2="608" y2="149" stroke="var(--tp-minium)" stroke-width="1.2" stroke-dasharray="4,3"/>\n'
        '            <rect id="tp-a17-form-bar" x="398" y="114" width="48" height="62" rx="2" fill="var(--tp-sienna)" fill-opacity="0.30" stroke="var(--tp-sienna)" stroke-width="1.6"/>\n'
        '            <rect id="tp-a17-stiff-bar" x="476" y="107" width="48" height="69" rx="2" fill="var(--tp-prussian)" fill-opacity="0.30" stroke="var(--tp-prussian)" stroke-width="1.6"/>\n'
        '            <rect id="tp-a17-sf-bar" x="554" y="128" width="48" height="48" rx="2" fill="var(--tp-verdigris)" fill-opacity="0.28" stroke="var(--tp-verdigris)" stroke-width="1.6"/>\n'
        '            <text id="tp-a17-form-lbl" x="422" y="96" text-anchor="middle" font-size="8.5" fill="var(--tp-sienna)">17.88 MPa</text>\n'
        '            <text id="tp-a17-stiff-lbl" x="500" y="100" text-anchor="middle" font-size="8.5" fill="var(--tp-prussian)">65.5 kN·m²</text>\n'
        '            <text id="tp-a17-sf-lbl" x="578" y="121" text-anchor="middle" font-size="8.5" fill="var(--tp-verdigris)">SF 5.30</text>\n'
        '            <text x="422" y="190" text-anchor="middle" font-size="8.2" fill="currentColor">Forming σ</text>\n'
        '            <text x="500" y="190" text-anchor="middle" font-size="8.2" fill="currentColor">EI_eff</text>\n'
        '            <text x="578" y="190" text-anchor="middle" font-size="8.2" fill="currentColor">Buckling</text>\n'
        '            <text id="tp-a17-status-lbl" x="44" y="208" font-size="9.2" fill="var(--tp-verdigris)">11.16× Stiffness Gain · Within Forming &amp; Buckling Bounds · Model Only (Not a Design Method)</text>\n'
        '          </svg>'
    ),
}

PLATE_CAPTION = {
    'alt': (
        'Sunlit courtyard pavilion of twin-ply diamond timber laths with wood shear blocks on a steel ring beside calm water.'
    ),
    'caption': (
        'Conceptual Vision Plate A.17-V (Imagining What It Would Look Like) · AI-generated illustration of a '
        'double-layer diamond-mesh timber gridshell pavilion with solid wood shear blocks bolted onto a dark steel '
        'perimeter ring beside a limestone terrace and reflecting pool: a loose architectural picture of active '
        'bending and post-locked ribs. It is not a built pavilion, load test, or engineering specification.'
    ),
}

DISPATCH = {
    'kicker': 'ACTIVE-BENDING GRIDSHELL DISPATCH · LIENHARD ET AL. 2013 · LIDDELL 2015 · GIRHAMMAR 2009',
    'headline': 'Sliding Slots Let Slender Timber Laths Bend onto a Dome Before Clamped Shear Blocks Build Rib Depth',
    'body': (
        'On Folio A.17\'s idealized R = 20.0 m spherical compass net (a = 0.50 m, 20 × 20 quadrant, γ_corner = '
        '75.72°), uncoupled 50 × 40 mm laths keep peak perimeter mid-edge forming stress at 17.88 MPa ≤ 20.80 MPa '
        'before K_ser = 6.0 kN/mm shear blocks raise rib stiffness 11.16× (5.867 to 65.480 kN·m², BVP 65.4801 '
        'kN·m²) and lift modeled buckling SF from 1.59 to 5.30. An explanation of a simplified model, not a '
        'design method.'
    ),
}

META_3D = (
    'Slip-Coupled Timber Gridshell Stiffness & Forming Window Surface',
    'X: Shear-Block Slip Stiffness K_ser · Z: Single Lath Depth d (mm) · Y: Effective Rib Rigidity (EI)_eff',
)

ES_TRANSLATION = {
    'title_es': (
        'Retículas elásticas de madera por flexión activa: cinemática en tijera de red de Chebyshev, '
        'esfuerzo biaxial de formado y rigidización de doble capa con deslizamiento parcial'
    ),
    'subtitle_es': (
        'Continuación de A.02, A.09, A.13 y A.16 con una explicación de cómo listones delgados apilados se '
        'curvan sobre un domo mientras deslizan libremente y se rigidizan al trabar bloques de cortante, cotejada '
        'con dos solucionadores independientes mientras los límites reales de la madera siguen abiertos.'
    ),
    'why_es': (
        'Como dos libros de bolsillo apilados que se doblan con facilidad mientras sus hojas deslizan y se vuelven '
        'rígidos al sujetar sus bordes con broches, una retícula de madera de doble capa necesita deslizar al '
        'elevarse y trabarse después.'
    ),
    'bridge_es': (
        'Continúa A.02, A.09, A.13 y A.16: una explicación de un modelo esférico idealizado, no es un método de '
        'diseño estructural.'
    ),
    'plain_es': (
        'En palabras sencillas, imaginen tender sobre suelo plano una malla cuadrada de tiras delgadas de madera '
        'con dos capas apiladas. Pernos redondos articulan los cruces para que los cuadros giren como tijeras y se '
        'vuelvan rombos, mientras ranuras alargadas dejan deslizar una capa sobre la otra al empujar la malla '
        'hacia arriba. Como cada tira delgada se flexiona alrededor de su propio eje durante el izaje, el esfuerzo '
        'en la fibra se mantiene moderado. Las tiras delgadas de madera se curvan en un domo suave mientras '
        'deslizan libremente y luego se rigidizan cuando los bloques de madera traban las capas apiladas. Aun así, '
        'la fluencia lenta por humedad, los nudos y la nieve asimétrica siguen abiertos. Esta página explica un '
        'modelo educativo simplificado, no es un método de diseño, y ninguno de sus números debe usarse en una '
        'estructura real.'
    ),
    'deep_es': (
        'Los seis referentes bibliográficos—Girhammar (2009, DOI 10.1016/j.ijmecsci.2009.05.003), Lienhard et al. '
        '(2013, DOI 10.1260/0266-3511.28.3-4.187), Bouhaya, Baverel y Caron (2014, DOI '
        '10.1007/s00158-014-1088-9), Liddell (2015, DOI 10.1016/j.csse.2015.08.001), Grönquist et al. (2020, DOI '
        '10.1098/rsos.192210) y Golański et al. (2026, DOI 10.3390/ma19020341)—se citan aquí estrictamente por su '
        'tema bibliográfico tras consultar sus registros de índice y Scite sin retracciones el 2026-12-01. En el '
        'cascarón esférico idealizado propio de este folio (R = 20.0 m, paso a = 0.50 m, cuadrante de 20 × 20 '
        'tramos, claro meridional de 19.18 m y flecha central de 2.448 m), la red de compás en 3D estrecha el '
        'ángulo de cruce a γ_corner = 75.72° en la esquina (14.28° de distorsión angular), coincidiendo en '
        '0.0012° con la ecuación intrínseca de Chebyshev ∂²γ/(∂u ∂v) = −(1/R²) sin γ. Durante el formado sin '
        'acoplar (listones de 50 × 40 mm, E_0 = 11.0 GPa, f_mk = 32.0 MPa), la curvatura normal 1/R aporta '
        '11.00 MPa y la curvatura geodésica alcanza su máximo en la mitad del borde ortogonal (|κ_g|_max = '
        '0.02500 m⁻¹, +6.88 MPa, total biaxial 17.88 MPa ≤ 20.80 MPa; 17.80 MPa en la esquina). Al fijar bloques '
        'de cortante con K_ser = 6.0 kN/mm cada s_b = 1.0 m en el apilamiento [u_1, v_1, u_2, v_2] (semibrazo '
        'normal a_sym = d = 40.0 mm), se obtiene γ_1 = 0.7343 y γ_eff = 2 γ_1 / (1 + γ_1) = 0.8468, elevando '
        '(EI)_eff 11.16 veces de 5.867 a 65.480 kN·m² (a 3.2 × 10⁻⁷ del problema de valores en la frontera '
        'tridiagonal de 600 intervalos) y llevando el margen de pandeo arriostrado con γ_kd = 0.25 y q_serv = '
        '1.60 kN/m² de 1.59 (ranuras sueltas, K_ser = 0) a 5.30 ≥ 3.00. Esta página es una explicación, no un '
        'método de diseño, y ninguno de sus números debe usarse en una estructura real.'
    ),
}
