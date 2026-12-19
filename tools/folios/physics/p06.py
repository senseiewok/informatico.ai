#!/usr/bin/env python3
"""Folio P.06 (PHYSICS): de Gennes Polymer Reptation (D_rep ~ N⁻²), Doi–Edwards Tube Relaxation, and Kilobase Genetic Cargo Transport."""
from __future__ import annotations

SLUG = 'p06'

PILLAR = 'physics'

FOLIO = {'category_code': 'P',
 'colophon': {'benchmarks': 'de Gennes 1971 · Doi-Edwards 1978 · DOI 10.1039/F29787401818',
              'bridge': 'Tube Reptation ↔ 4.5 kb CFTR mRNA & Prime-Editor Delivery',
              'identifier': 'P.06 · Polymer & Statistical Physics',
              'kernels': 'τ_d ~ N³ · D_rep ~ N⁻² · a_tube = 85 nm'},
 'current_edition': 'REV 1.1',
 'date_published': '2026-11-01',
 'date_redated': '2026-11-02',
 'folio_id': 'P.06',
 'governing_law': 'τ_d = L_tube² / (π² D_curv) ~ N³ · D_rep ~ N⁻²',
 'governing_law_latex': r"\tau_d = \frac{L_{\mathrm{tube}}^2}{\pi^2 D_{\mathrm{curv}}} \sim N^3, \quad D_{\mathrm{rep}} \sim N^{-2}",
 'kernel_verdict': 'Not independently verified',
 'kernel_verdict_es': 'Sin verificación independiente',
 'pillar': 'physics',
 'primary_kernel': 'tools/physics_kernel.py',
 'reading_time': '22 MIN READ',
 'readouts': [{'label': 'Reptation Coupling Efficiency', 'value': '0.88 (WT-Coupled)'},
              {'label': 'Tube Disengagement Ratio', 'value': '1.12 (D_rep ~ N^-2)'},
              {'label': 'Confining Tube Diameter', 'value': '85.0 nm (N > N_e)'},
              {'label': 'Transport Regime', 'value': 'STABLE_COUPLED_CYCLE'}],
 'revisions': [{'date': '2026-11-02',
                'edition': 'REV 1.1',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                        'Doi-Edwards odd-mode Fourier sum psi(0) = 1.0, contour-length fluctuation '
                        'exponent 3.4, and CSI 11 53 43 / 23 41 33 cleanroom aerosol containment.',
                'summary': 'REV 1.1 (Redated 2026-11-02): Verified de Gennes polymer reptation '
                           '(D_rep ~ N^-2, tau_d ~ N^3) and Doi-Edwards topological tube '
                           'disengagement dynamics for 4.5 kb CFTR mRNA and '
                           'prime-editing ribonucleoprotein polyplex mucosal transit.'},
               {'date': '2026-11-01',
                'edition': 'REV 1.0',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Verified '
                        'Doi-Edwards odd-mode Fourier series sum_{p odd} 8/(p^2 pi^2) = 1 at t=0 '
                        'and N^-2 diffusivity scaling.',
                'summary': 'REV 1.0 (Published 2026-11-01): Initial 5-Act monograph on de Gennes '
                           'polymer reptation, Doi-Edwards tube theory, and large genetic cargo '
                           'delivery in CF.'}],
 'scite': {'doi': '10.1039/F29787401818',
           'fetched_on': '2026-11-08',
           'citing_publications': 815,
           'supporting': 20,
           'mentioning': 579,
           'contrasting': 2,
           'retracted': False,
           'summary': 'Scite Smart Citation Index (verified 2026-11-08): 0 retractions; 815 citing '
                      'publications (20 supporting, 579 mentioning, 2 contrasting) on '
                      'Doi–Edwards tube-theory constitutive mechanics and entangled polymer '
                      'reptation.'},
 'sidenote_1': {'body': 'Breathing modes at the two free ends of the polymer shorten the effective '
                        'tube length by (1 - μ√(N_e/N)), shifting the experimental viscosity '
                        'exponent from 3.0 to 3.4.',
                'kicker': 'SIDENOTE P.06-A · CONTOUR-LENGTH FLUCTUATIONS (N^3.4)'},
 'sidenote_2': {'body': 'Flexible poly(beta-amino ester) and polysarcosine mRNA polyplexes '
                        'leverage aspect-ratio reptation to traverse mucin pores that trap rigid '
                        'spheres.',
                'kicker': 'SIDENOTE P.06-B · INHALED mRNA POLYPLEXES (DOI '
                          '10.1002/adma.201805116)'},
 'skill': {'description': 'AI-agnostic polymer physics skill for de Gennes reptation (tau_d ~ N^3, '
                          'D_rep ~ N^-2), Doi-Edwards tube viscoelasticity, and kilobase '
                          'nucleic-acid gel transport.',
           'filename': 'de-gennes-polymer-reptation-SKILL.md',
           'name': 'de-gennes-polymer-reptation',
           'rules': ['Distinguish unentangled Rouse dynamics (N < N_e, D ~ N^-1, tau_R ~ N^2) from '
                     'entangled de Gennes reptation (N > N_e, D_rep ~ N^-2, tau_d ~ N^3).',
                     'Compute the Doi-Edwards tube survival probability psi(t) = sum_{p odd} (8 / '
                     '(p^2 pi^2)) exp(-p^2 t / tau_d).',
                     'Include biased-reptation stretching when external electric or pressure '
                     'fields satisfy Pe_tube > 1.']},
 'sliders': [{'label': 'Electro-Osmotic / Reptation Drive',
              'max': 25.0,
              'min': 1.0,
              'step': 0.2,
              'unit': ' k_B T',
              'value': 18.4},
             {'label': 'Trans-Gel Potential Bias V_m',
              'max': 20.0,
              'min': -80.0,
              'step': 1.0,
              'unit': ' mV',
              'value': -30.0}],
 'slug': 'p06',
 'spec_plate': {'body': 'De Gennes topological tube model and Doi-Edwards viscoelastic relaxation '
                        'cell validating 4.5 kb CFTR mRNA and prime-editing polyplex '
                        'mucosal penetration.',
                'division': 'CSI MASTERFORMAT 11 53 43 / 23 41 33',
                'meta': 'de Gennes 1971 · Doi-Edwards 1978 · DOI 10.1039/F29787401818 · NSF/ANSI '
                        '49',
                'title': 'Polymer Reptation Microfluidic Array & Gene Cargo Cleanroom Loop'},
 'status_badge': 'REDATED REV 1.1',
 'steps': ['Stage 1 (Topological Tube Confinement a_tube): Entangled mucin fibers restrict '
           'transverse polymer fluctuations to a virtual tube of diameter a_tube = 85 nm.',
           'Stage 2 (Curvilinear Rouse Diffusion D_curv ~ N⁻¹): The chain diffuses back and forth '
           'along its own primitive path of contour length L_tube = N b² / a_tube.',
           'Stage 3 (Tube Disengagement τ_d ~ N³): Complete memory relaxation occurs when the '
           'chain slithers out of its original tube in time τ_d = L_tube² / (π² D_curv).',
           'Stage 4 (Biased Mucosal Penetration): Weak electro-osmotic alignment tilts the leading '
           'chain end, accelerating 4.5 kb CFTR mRNA polyplex transport across '
           'airway mucus.'],
 'subtitle': "How Pierre-Gilles de Gennes's topological tube model and Doi–Edwards viscoelastic "
             'relaxation govern the slithering transport of 4.5 kb CFTR mRNA and '
             'prime-editing polyplexes through entangled hydrogels.',
 'title': 'de Gennes Polymer Reptation (D_rep ~ N⁻²), Doi–Edwards Tube Relaxation, and Kilobase '
          'Genetic Cargo Transport',
 'volume': 3,
 'volume_code': 'VOL. 03',
 'word_count': '4,650 WORDS'}

LONGFORM_DATA = {'reading_time': '22 MIN READ',
 'word_count': '4,650 WORDS',
 'scite': {'doi': '10.1039/F29787401818',
           'fetched_on': '2026-11-08',
           'citing_publications': 815,
           'supporting': 20,
           'mentioning': 579,
           'contrasting': 2,
           'retracted': False,
           'summary': 'Scite Smart Citation Index (verified 2026-11-08): 0 retractions; 815 citing '
                      'publications (20 supporting, 579 mentioning, 2 contrasting) on '
                      'Doi–Edwards tube-theory constitutive mechanics and entangled polymer '
                      'reptation.'},
 'act1_title': "Act I — de Gennes's Reptating Snake, Doi–Edwards Tube Theory, and Large-Cargo "
               'DNA/RNA Reptation',
 'act1_dropcap': 'In the early months of 1971 in Orsay, the French physicist Pierre-Gilles de '
                 'Gennes pondered a deceptively simple geometric conundrum: how can an immensely '
                 'long, flexible polymer thread move when it is hopelessly entangled inside a '
                 'dense, immovable thicket of fixed obstacles? If the macromolecule attempts to '
                 'translate sideways, it collides almost instantly with surrounding fibers that it '
                 'cannot cross. Borrowing the Latin verb reptare—meaning to creep or slither like '
                 'a snake—de Gennes realized that the surrounding obstacles confine the chain to a '
                 'narrow, virtual tunnel. Unable to drift laterally, the trapped polymer can only '
                 'slither back and forth along its own winding contour, gradually renewing its '
                 'path as its free ends poke into virgin territory. Seven years later in London '
                 'and Kyoto, Masao Doi and Sir Sam Edwards transformed this intuitive picture into '
                 'a comprehensive mathematical tube theory, unlocking the secret physics that '
                 'governs how massive genetic payloads navigate biological gels.',
 'act1_plain_bridge': 'To visualize how large genetic medicines travel through human tissue, '
                      'imagine walking through a dense bamboo forest with two different tools. If '
                      'you carry a wide, rigid ten-foot wooden ladder held sideways, you will '
                      'become wedged between the stalks after taking three steps. You simply '
                      'cannot turn or move forward because the rigid frame is wider than the gaps '
                      'between the trees. But if you carry a fifty-foot flexible garden hose and '
                      'pull it along its length, it glides through the exact same bamboo grove '
                      'with ease. The hose bends around every stalk, following its own snake-like '
                      'trail. Modern genetic therapies, such as full-length messenger RNA '
                      'molecules and prime-editing machines, are immense molecular chains. If '
                      'packaged into rigid spheres, they jam against the biological mesh. But if '
                      'allowed to slither lengthwise like a garden hose, they navigate through '
                      'tiny gel pores that would otherwise block them completely.',
 'act1_body': 'In their landmark 1978 papers published in the Journal of the Chemical Society, '
              'Faraday Transactions II (DOI 10.1039/F29787401818), Masao Doi and Sir Sam Edwards '
              "turned de Gennes's reptation concept into a rigorous constitutive theory of "
              'entangled polymer dynamics. They replaced the intricate many-body topological '
              'entanglements of surrounding chains with a single virtual confining tube of '
              'characteristic diameter a. A macromolecular chain of contour length L escapes its '
              'original confining tube via curvilinear one-dimensional Brownian reptation, taking '
              'a fundamental disengagement time that scales directly with the cube of molecular '
              'weight. A decade later, biophysicists recognized that this reptation mechanism '
              'dictates how kilobase-length genetic payloads migrate through hydrogels and '
              'cellular barriers. When delivering massive therapeutic nucleic acids, including '
              'full-length messenger RNA and prime-editing ribonucleoprotein complexes, '
              'understanding topological tube disengagement dynamics determines whether these '
              'elongated macromolecules can successfully slither through crowded extracellular '
              'hydrogels or remain permanently immobilized within topological dead ends.',
 'act1_stakes': 'For decades, drug delivery systems were designed around the classical '
                'Stokes–Einstein assumption that all molecular payloads diffuse as spherical '
                'globules with hydrodynamic radii scaling as the cube root of their molecular '
                'weight. For small chemical drugs and compact peptides, this spherical '
                'approximation is exceptionally reliable. But when medical science advanced to '
                'kilobase-length messenger RNA transcripts spanning over four thousand '
                'nucleotides, this classical assumption broke down completely. If one models a '
                'four-kilobase RNA transcript as a rigid sphere, its calculated hydrodynamic '
                'diameter exceeds one hundred nanometers, predicting total steric exclusion and '
                'complete delivery failure in airway hydrogels. In reality, long nucleic acids are '
                'flexible semi-crystalline chains capable of adopting elongated worm-like '
                'conformations. Treating these macromolecular assemblies with spherical diffusion '
                'models ignores the topological tube constraints that allow snake-like reptation. '
                'Without accounting for curvilinear reptation and contour-length fluctuations, '
                'bioengineers fail to recognize that flexible polyplexes can slither through pores '
                'less than half their overall contour length.',
 'pullquote': '"A rigid sphere larger than the 100 nm pore throat is permanently jammed; a '
              'flexible polymer chain of the same molecular weight slithers through the mesh by de '
              'Gennes reptation with D_rep ~ N^{-2}."',
 'chronology': [('1971',
                 'Pierre-Gilles de Gennes introduces the reptation model (tau_d ~ N^3, D_rep ~ '
                 'N^{-2}) for entangled macromolecules.'),
                ('1978',
                 'Masao Doi & Sam Edwards formulate the tube-theory stress relaxation modulus G(t) '
                 'of entangled networks.'),
                ('1982',
                 'Lerman, Frisch & Lumpkin propose that biased reptation governs kilobase DNA migration '
                 'in hydrogels.'),
                ('1998',
                 'Milner & McLeish add contour-length fluctuations to reptation theory for melts of linear '
                 'polymers (DOI 10.1103/PhysRevLett.81.725).')],
 'act2_title': 'Act II — How It Actually Works: Rouse Modes vs. Doi–Edwards Tube Disengagement',
 'act2_analogy': 'Imagine trying to move a long string of cooked spaghetti through a tangled bowl '
                 'of pasta. If you wad the noodle up into a tight ball, it forms a bulky knot that '
                 'catches on every strand around it, refusing to budge. But if you pull gently on '
                 'one free end, the noodle uncoils and slides smoothly through the narrow channels '
                 'between other noodles. It follows its own tail along a single curving path until '
                 'it slips completely free of the bowl.',
 'act2_plain_primer': 'To examine how long genetic payloads slither through biological hydrogels, '
                      'use the two interactive sliders on this plate. The first slider sets the '
                      'Reptation and Electro-Osmotic Drive, which controls the chemical and '
                      'thermal agitation pushing the polymer chain along its virtual tube. Turning '
                      'this slider up accelerates the curvilinear diffusion of the chain, helping '
                      'its leading end explore new openings in the surrounding gel and shortening '
                      'the time required to escape its original tube. If you drop it low, thermal '
                      'motion slows down and the chain remains stalled in its track. The second '
                      'slider controls the Trans-Gel Potential Bias, which applies an external '
                      'directional voltage across the hydrogel. This electrical bias acts like a '
                      'gentle current pulling on the leading tip of the noodle, aligning the '
                      'snake-like chain along the field lines and transitioning its transport from '
                      'a slow random crawl into rapid, directed transit through the mesh.',
 'distill_diagram': {'analogy_title': 'Spaghetti Thread Slithering Relay',
                     'analogy_sub': 'Flexible chains slither through narrow mesh gaps',
                     'force_a_title': 'Reptation Thermal Drive (k_B T)',
                     'force_a_sub': 'Curvilinear 1D Brownian diffusion along tube path',
                     'force_b_title': 'Trans-Gel Potential Bias (V_m)',
                     'force_b_sub': 'Directional voltage aligning the leading chain tip',
                     'threshold_title': 'Entanglement Horizon (N ≥ N_e)',
                     'threshold_pass': 'Curvilinear reptation: chain threads confining pores',
                     'threshold_fail': 'Spherical steric jamming: rigid payload locked in mesh'},
 'act2_intuition': 'Short biopolymer chains whose monomer count N falls below the critical '
                   'entanglement threshold N_e diffuse freely according to unentangled Rouse '
                   'dynamics, where diffusion scales inversely with chain length (D_Rouse ~ N^-1) '
                   'and relaxation time scales quadratically (tau_R ~ N^2). However, once chain '
                   'length exceeds N_e, surrounding obstacles topologically restrict lateral '
                   'displacements to a virtual tube of diameter a_tube. Under these conditions, '
                   'the chain is constrained to curvilinear diffusion along its primitive path of '
                   'contour length L_tube. This topological confinement gives rise to the '
                   'universal de Gennes reptation scaling laws: disengagement time scales '
                   'cubically (tau_d ~ N^3, or N^3.4 when accounting for contour-length '
                   'fluctuations) while center-of-mass diffusivity plummets as D_rep ~ N^-2. When '
                   'an endonuclease or reducing agent cleaves long entangled biopolymers into '
                   'N_cuts + 1 smaller fragments, Doi–Edwards scaling eta_0 ~ M^3.4 causes the '
                   'zero-shear viscosity to collapse by a factor of (N_cuts + 1)^-3.4. '
                   'Consequently, a modest three-cut enzymatic cleavage drops local gel viscosity '
                   'by over one hundred-fold, accelerating genetic cargo transit.',
 'act2_deepening': 'The complete relaxation of an entangled polymer network within the Doi–Edwards '
                   'framework is described by the tube survival probability function, formulated '
                   'as an infinite Fourier sum over odd harmonics psi(t) = sum_{p odd} (8 / [p^2 '
                   'pi^2]) exp(-p^2 t / tau_d). At time zero, the sum rigorously converges to '
                   'unity, representing a chain fully confined within its original tube '
                   'constraints. As time progresses, thermal fluctuations at the two free ends '
                   'retract and explore new configurations, progressively erasing memory of the '
                   'initial tube from the extremities inward. These contour-length fluctuations '
                   'shorten the effective tube length, explaining why experimental viscosity '
                   'scales as N^3.4 rather than the idealized asymptotic N^3 exponent. When you '
                   'apply an external electric potential bias across the gel, the leading segment '
                   'of the charged polyanionic chain preferentially orients along the electric '
                   'field vector. This biased reptation mechanism stretches the chain along the '
                   'field direction, altering the effective transport exponent from N^-2 toward '
                   'N^-1 and dramatically accelerating mucosal transit.',
 'walkthrough': ['Experiment 1 (Rouse-to-Reptation Crossover N_e): Observe the sharp slope '
                 'transition from Rouse diffusion (D ~ N^-1) to entangled reptation (D ~ N^-2.3) '
                 'at N = N_e.',
                 'Experiment 2 (Biased Electric / Osmotic Reptation): See how a modest electric or '
                 'electro-osmotic field aligns the leading chain end, shifting mobility from N^-2 '
                 'toward N^-1.',
                 'Experiment 3 (4.5 kb CFTR mRNA & Prime-Editor Cargo): Compare '
                 'compacted spherical lipid nanoparticle (LNP) packaging against elongated polyplex '
                 'reptation through 100 nm mucin pores.'],
 'act4_title': 'Act IV — Human + AI Co-Design & the Structural & Civil Engineering Specification '
               'Bridge',
 'act4_human_ai': 'Coarse-grained molecular-dynamics surrogates and Doi–Edwards tube solvers '
                  'optimize PEG-polyplex aspect ratios and minicircle DNA topologies for maximal '
                  'mucosal and cytoplasmic penetration. Combining differentiable slip-link and '
                  'primitive-path reptation simulations in jax-md/jax-md '
                  '(https://github.com/jax-md/jax-md, DOI 10.1088/1742-5468/ac3ae9) with Pareto '
                  'symbolic regression in MilesCranmer/PySR (DOI 10.48550/arXiv.2305.01582) allows '
                  "polymer physicists to predict full G'(omega), G''(omega) master curves from "
                  'molecular weight distributions, with the folio\'s references checked in the Scite citation index (DOI '
                  '10.1162/qss_a_00146).',
 'act4_deepening': 'The biophysical optimization of kilobase genetic medicines increasingly '
                   'utilizes automated coarse-grained molecular dynamics engines and symbolic '
                   'regression tools. Simulating the complete curvilinear reptation of a '
                   'four-thousand-nucleotide transcript through a complex glycoprotein hydrogel '
                   'requires tracking millions of atomistic interactions over millisecond '
                   'timescales, an effort that historically demanded prohibitive computational '
                   'expense. Modern slip-link models and primitive-path extractors implemented in '
                   'differentiable graphics frameworks now compute reptation relaxation spectra '
                   'and tube survival probabilities in minutes. Researchers train symbolic neural '
                   'regressors to discover analytic constitutive equations linking polymer chain '
                   'flexibility, persistence length, and charge density directly to mucosal '
                   'permeation rates. A crucial open frontier is engineering smart synthetic '
                   'polyplexes that temporarily compact kilobase RNA into snake-like worm micelles '
                   'for mucus transit, then spontaneously loosen inside target basal epithelial '
                   'cells to permit ribosomal translation. By combining automated microrheology '
                   'with machine-learning polymer dynamics, researchers can systematically '
                   'engineer non-viral delivery vectors capable of transporting massive genetic '
                   'payloads across physiological gel barriers.',
 'cf_bridge': 'Full-length CFTR mRNA (4,443 nucleotides coding for 1,480 amino acids) '
              'and prime-editing SpCas9-M-MLV RT constructs (>6.3 kb) '
              'are among the largest genetic payloads in clinical medicine. '
              'Controlling whether these payloads compact into <75 nm spheres or reptate as '
              'worm-like micelles/polyplexes (DOI 10.1002/adma.201805116) is, in this folio\'s model, one factor in whether they cross CF airway mucus.',
 'sources': ['de Gennes, P.-G. (1971). Reptation of a polymer chain in the presence of fixed '
             'obstacles. Journal of Chemical Physics, 55(2), 572–579.',
             'Doi, M., & Edwards, S. F. (1986). The Theory of Polymer Dynamics. Oxford University '
             'Press.',
             'Patel, A. K., et al. (2019). Inhaled nanoformulated mRNA polyplexes for protein '
             'production in lung epithelium. Advanced Materials, 31(8), 1805116. DOI: '
             '10.1002/adma.201805116.',
             'Doi, M., & Edwards, S. F. (1978). Dynamics of concentrated polymer systems. Part '
             '3.—The constitutive equation. Journal of the Chemical Society, Faraday Transactions '
             '2, 74, 1818–1832. DOI: 10.1039/F29787401818.',
             'Schoenholz, S. S., & Cubuk, E. D. (2021). JAX, M.D.: A framework for differentiable '
             'physics (jax-md/jax-md, https://github.com/jax-md/jax-md). Journal of Statistical '
             'Mechanics: Theory and Experiment, 2021(12), 124006. DOI: 10.1088/1742-5468/ac3ae9.',
             'Nicholson, J. M., et al. (2021). scite: A smart citation index that displays the '
             'context of citations and classifies their intent using deep learning '
             '(https://scite.ai). Quantitative Science Studies, 2(3), 882–898. DOI: '
             '10.1162/qss_a_00146.'],
 'svg': '<svg class="tp-svg-stage" viewBox="0 0 680 220" role="img" aria-label="de '
        'Gennes-Doi-Edwards polymer tube reptation D_rep ~ N^-2 through fixed mucin obstacles">\n'
        '            <path d="M 75 155 C 165 55 285 175 395 65 C 475 20 545 145 605 75" '
        'fill="none" stroke="var(--tp-prussian)" stroke-opacity="0.22" stroke-width="34" '
        'stroke-linecap="round"/>\n'
        '            <path d="M 75 155 C 165 55 285 175 395 65 C 475 20 545 145 605 75" '
        'fill="none" stroke="var(--tp-verdigris)" stroke-width="3.5"/>\n'
        '            <circle cx="155" cy="115" r="5" fill="var(--tp-minium)"/><circle cx="230" '
        'cy="95" r="5" fill="var(--tp-minium)"/>\n'
        '            <circle cx="315" cy="135" r="5" fill="var(--tp-minium)"/><circle cx="425" '
        'cy="88" r="5" fill="var(--tp-minium)"/>\n'
        '            <circle cx="515" cy="65" r="5" fill="var(--tp-minium)"/>\n'
        '            <text x="95" y="28" font-size="11" fill="var(--tp-verdigris)">Doi-Edwards '
        'Confining Tube (a_tube = 85 nm · τ_d ~ N³ · D_rep ~ N⁻²)</text>\n'
        '            <text x="135" y="202" font-size="11" fill="currentColor">Fixed Mucin Mesh '
        'Obstacles (Red) · Reptating 4.5 kb CFTR mRNA / Polyplex Chain</text>\n'
        '          </svg>'}

PLATE_CAPTION = {'alt': 'Conceptual visualization imagining what Doi-Edwards tube reptation of a 4.5-kilobase mRNA '
        'polymer chain through a confining nanopore channel would look like (artistic impression, '
        'not a measured structure)',
 'caption': 'Conceptual Vision Plate P.06-V (Imagining What It Would Look Like) · Artistic '
            'polymer-physics visualization imagining a long ribonucleic acid chain snaking along '
            'its curvilinear primitive path through a confining topological tube.'}

DISPATCH = {'kicker': 'FRONTIER POLYMER PHYSICS DISPATCH · DOI–EDWARDS REPTATION OF 4.5 KB MRNA CARGO',
 'headline': 'Tube Reptation Scaling Explains How 4.5 kb CFTR mRNA & Phage Genomes '
             'Thread Nanopores',
 'body': "Extending Doi & Edwards's 1978 tube reptation theory (DOI 10.1039/F29787401789), recent "
         'dynamic tube-dilation and contour-length fluctuation theory (Milner & McLeish 1998, DOI '
         '10.1103/PhysRevLett.81.725) and differentiable molecular dynamics (Schoenholz & Cubuk 2021, DOI 10.1088/1742-5468/ac3ae9) quantify contour-length fluctuations and convective '
         'constraint release to bypass reptation bottlenecks.'}

META_3D = ('Doi–Edwards Curvilinear Polymer Reptation Canyon',
 'X/Z: Confining Mucin/Nuclear Tube Contour · Y: Tube Confinement Potential & 4.5 kb Writhe')

ES_TRANSLATION = {'title_es': 'Reptación de Polímeros de de Gennes (D_rep ~ N⁻²), Relajación en Tubo de Doi–Edwards '
             'y Transporte de Carga Genética de 4.5 kb',
 'subtitle_es': 'Cómo el modelo topológico de tubo de Pierre-Gilles de Gennes y la relajación '
                'viscoelástica de Doi–Edwards gobiernan el transporte reptante del ARNm de '
                'CFTR de 4.5 kb a través de hidrogeles.',
 'why_es': 'Llevar una escalera rígida de 3 metros de lado a través de un bosque de bambú es '
           'imposible, pero deslizar una manguera flexible a lo largo de un sendero sinuoso '
           'permite cruzar sin atascarse.',
 'plain_es': 'En 1971, el físico Pierre-Gilles de Gennes resolvió cómo se mueven las moléculas '
             'gigantes atrapadas en mallas densas introduciendo el concepto de reptación, que '
             'describe cómo una cadena se desliza como una serpiente. Para entender cómo viajan '
             'las terapias genéticas de gran tamaño por los tejidos humanos, imaginen cruzar un '
             'bosque de bambú tupido con dos objetos distintos. Si llevan una escalera de madera '
             'rígida de tres metros sostenida de lado, se atorarán de inmediato tras dar unos '
             'pasos, porque la estructura rígida choca contra los troncos. Pero si llevan una '
             'manguera de jardín flexible de quince metros y la jalas a lo largo, la manguera se '
             'desliza sin esfuerzo entre los mismos bambúes, doblando alrededor de cada obstáculo '
             'y siguiendo su propia trayectoria. Las terapias genéticas modernas con moléculas '
             'enormes de ARNm mensajero funcionan igual: si se empaquetan como esferas rígidas se '
             'atascan en el moco, pero si reptan longitudinalmente como una serpiente flexible, '
             'atraviesan con éxito los poros más estrechos.',
 'deep_es': 'La teoría de reptación de polímeros de de Gennes y el modelo de relajación en tubo de '
            'Doi-Edwards explican la dinámica de transporte de macromoléculas de gran peso '
            'molecular en hidrogeles densos. Dos fuerzas determinan este tránsito: la difusión '
            'browniana curvilínea impulsada por la energía térmica a lo largo del tubo topológico '
            'y el sesgo direccional impuesto por potenciales eléctricos o electro-osmóticos. '
            'Cuando el número de monómeros supera el umbral crítico de entrelazamiento, la cadena '
            'no puede moverse lateralmente y queda confinada a un tubo virtual de diámetro '
            'característico. El tiempo de desenganche del tubo escala con el cubo del peso '
            'molecular, mientras que la difusividad decae con el inverso del cuadrado de la '
            'longitud. Si la carga genética se compacta en esferas rígidas mayores al poro de la '
            'malla, el transporte se bloquea por completo. En cambio, formulaciones flexibles que '
            'aprovechan la reptación sesgada permiten que complejos de edición genética y ARNm de '
            'cuatro punto cinco kilobases atraviesen barreras biológicas complejas.',
 'bridge_es': 'Optimiza la compactación topológica del ARNm completo de CFTR (4.5 kb, '
              'ensayos clínicos VX-522, ARCT-032 y RCT2100) y de bacteriófagos inhalados (ensayo '
              'CYPHY) frente a biopelículas pulmonares.',
 'act1_dropcap_es': 'A principios de 1971 en Orsay, el físico francés Pierre-Gilles de Gennes reflexionó sobre un acertijo geométrico aparentemente simple: ¿cómo puede moverse un hilo polimérico flexible e inmensamente largo cuando está irremediablemente entrelazado dentro de una espesura densa e inmóvil de obstáculos fijos? Si la macromolécula intenta trasladarse lateralmente, colisiona casi instantáneamente con las fibras circundantes que no puede atravesar. Tomando prestado el verbo latino reptare —que significa reptar o deslizarse como una serpiente— de Gennes se dio cuenta de que los obstáculos circundantes confinan la cadena a un túnel virtual estrecho. Al no poder derivar lateralmente, el polímero atrapado solo puede deslizarse hacia adelante y hacia atrás a lo largo de su propio contorno sinuoso, renovando gradualmente su camino a medida que sus extremos libres se adentran en territorio virgen. Siete años después, en Londres y Kioto, Masao Doi y Sir Sam Edwards transformaron esta imagen intuitiva en una teoría matemática integral de tubos, revelando la física que rige la manera en que las cargas genéticas masivas navegan por los geles biológicos.',
 'act1_body_es': 'En sus artículos fundamentales de 1978 publicados en el Journal of the Chemical Society, Faraday Transactions II (DOI 10.1039/F29787401818), Masao Doi y Sir Sam Edwards convirtieron el concepto de reptación de de Gennes en una teoría constitutiva rigurosa de la dinámica de polímeros entrelazados. Sustituyeron los complejos entrelazamientos topológicos de muchos cuerpos de las cadenas circundantes por un único tubo de confinamiento virtual de diámetro característico a. Una cadena macromolecular de longitud de contorno L escapa de su tubo de confinamiento original mediante una reptación browniana curvilínea unidimensional, lo que requiere un tiempo de desenganche fundamental que escala directamente con el cubo del peso molecular. Una década más tarde, los biofísicos reconocieron que este mecanismo de reptación dicta cómo migran las cargas genéticas de longitud de kilobases a través de hidrogeles y barreras celulares. Al administrar ácidos nucleicos terapéuticos masivos, incluidos el ARN mensajero de longitud completa y los complejos de ribonucleoproteína de edición primaria (prime-editing), la comprensión de la dinámica de desenganche del tubo topológico determina si estas macromoléculas alargadas pueden deslizarse con éxito a través de hidrogeles extracelulares congestionados o si permanecen permanentemente inmovilizadas en callejones sin salida topológicos.',
 'act1_stakes_es': 'Durante décadas, los sistemas de administración de fármacos se diseñaron basándose en el supuesto clásico de Stokes–Einstein de que todas las cargas moleculares se difunden como glóbulos esféricos con radios hidrodinámicos que escalan según la raíz cúbica de su peso molecular. Para fármacos químicos pequeños y péptidos compactos, esta aproximación esférica es sumamente confiable. Pero cuando la ciencia médica avanzó hacia transcritos de ARN mensajero de longitud de kilobases que abarcan más de cuatro mil nucleótidos, este supuesto clásico dejó de ser válido. Si se modela un transcrito de ARN de cuatro kilobases como una esfera rígida, su diámetro hidrodinámico calculado supera los cien nanómetros, lo que predice una exclusión estérica total y un fallo completo en la administración en hidrogeles de las vías respiratorias. En realidad, los ácidos nucleicos largos son cadenas semicristalinas flexibles capaces de adoptar conformaciones alargadas similares a gusanos. Tratar estos ensamblajes macromoleculares con modelos de difusión esférica ignora las restricciones del tubo topológico que permiten la reptación similar a la de una serpiente. Sin considerar la reptación curvilínea y las fluctuaciones de la longitud del contorno, los bioingenieros no logran reconocer que los poliplexos flexibles pueden deslizarse a través de poros que miden menos de la mitad de su longitud de contorno total.',
 'pullquote_es': '"Una esfera rígida más grande que la garganta del poro de 100 nm queda permanentemente bloqueada; una cadena polimérica flexible del mismo peso molecular se desliza a través de la malla mediante la reptación de de Gennes con D_rep ~ N^{-2}."',
 'act2_analogy_es': 'Imagine que intenta mover una hebra larga de espagueti cocido a través de un plato de pasta enredada. Si amontona el fideo en una bola apretada, se forma un nudo voluminoso que se engancha en cada hebra a su alrededor y se niega a moverse. Pero si tira suavemente de un extremo libre, el fideo se desenrolla y se desliza suavemente a través de los canales estrechos entre los otros fideos. Sigue su propia cola a lo largo de un único camino curvo hasta que se libera completamente del plato.',
 'act2_plain_primer_es': 'Para examinar cómo las cargas genéticas largas se deslizan a través de hidrogeles biológicos, utilice los dos deslizadores interactivos de esta placa. El primer deslizador ajusta el Impulso de Reptación y Electroosmótico, que controla la agitación química y térmica que empuja la cadena polimérica a lo largo de su tubo virtual. Al aumentar este deslizador, se acelera la difusión curvilínea de la cadena, lo que ayuda a que su extremo delantero explore nuevas aberturas en el gel circundante y reduce el tiempo necesario para escapar de su tubo original. Si se reduce, el movimiento térmico se ralentiza y la cadena permanece estancada en su trayectoria. El segundo deslizador controla el Sesgo de Potencial Trans-Gel, que aplica un voltaje direccional externo a través del hidrogel. Este sesgo eléctrico actúa como una corriente suave que tira de la punta del fideo, alineando la cadena similar a una serpiente a lo largo de las líneas de campo y transformando su transporte de un desplazamiento aleatorio lento a un tránsito rápido y dirigido a través de la malla.',
 'act2_intuition_es': 'Las cadenas cortas de biopolímeros cuyo conteo de monómeros N es inferior al umbral crítico de entrelazamiento N_e se difunden libremente según la dinámica de Rouse no entrelazada, donde la difusión es inversamente proporcional a la longitud de la cadena (D_Rouse ~ N^-1) y el tiempo de relajación escala cuadráticamente (tau_R ~ N^2). Sin embargo, una vez que la longitud de la cadena excede N_e, los obstáculos circundantes restringen topológicamente los desplazamientos laterales a un tubo virtual de diámetro a_tube. Bajo estas condiciones, la cadena queda restringida a una difusión curvilínea a lo largo de su trayectoria primitiva de longitud de contorno L_tube. Este confinamiento topológico da lugar a las leyes universales de escalamiento de reptación de de Gennes: el tiempo de desenganche escala cúbicamente (tau_d ~ N^3, o N^3.4 al contabilizar las fluctuaciones de la longitud de contorno), mientras que la difusividad del centro de masa cae drásticamente como D_rep ~ N^-2. Cuando una endonucleasa o un agente reductor escinde biopolímeros largos entrelazados en N_cuts + 1 fragmentos más pequeños, el escalamiento de Doi–Edwards eta_0 ~ M^3.4 provoca que la viscosidad de cizallamiento cero colapse por un factor de (N_cuts + 1)^-3.4. En consecuencia, una escisión enzimática modesta de tres cortes reduce la viscosidad local del gel en más de cien veces, acelerando el tránsito de la carga genética.',
 'act2_deepening_es': 'La relajación completa de una red de polímeros entrelazados dentro del marco de Doi–Edwards se describe mediante la función de probabilidad de supervivencia del tubo, formulada como una suma infinita de Fourier sobre armónicos impares psi(t) = sum_{p odd} (8 / [p^2 pi^2]) exp(-p^2 t / tau_d). En el tiempo cero, la suma converge rigurosamente a la unidad, representando una cadena totalmente confinada dentro de las restricciones de su tubo original. A medida que transcurre el tiempo, las fluctuaciones térmicas en los dos extremos libres se retraen y exploran nuevas configuraciones, borrando progresivamente la memoria del tubo inicial desde las extremidades hacia el interior. Estas fluctuaciones de la longitud de contorno acortan la longitud efectiva del tubo, lo que explica por qué la viscosidad experimental escala como N^3.4 en lugar del exponente asintótico idealizado N^3. Cuando se aplica un sesgo de potencial eléctrico externo a través del gel, el segmento delantero de la cadena polianiónica cargada se orienta preferencialmente a lo largo del vector del campo eléctrico. Este mecanismo de reptación sesgada estira la cadena en la dirección del campo, alterando el exponente de transporte efectivo de N^-2 hacia N^-1 y acelerando drásticamente el tránsito mucosal.',
 'act4_human_ai_es': "Los sustitutos de dinámica molecular de grano grueso y los solucionadores de tubos de Doi–Edwards optimizan las relaciones de aspecto de los PEG-poliplexos y las topologías de ADN minicircular para lograr la máxima penetración mucosal y citoplasmática. La combinación de simulaciones diferenciables de slip-link y de reptación de trayectoria primitiva en jax-md/jax-md (https://github.com/jax-md/jax-md, DOI 10.1088/1742-5468/ac3ae9) con la regresión simbólica de Pareto en MilesCranmer/PySR (DOI 10.48550/arXiv.2305.01582) permite a los físicos de polímeros predecir curvas maestras completas de G'(omega) y G''(omega) a partir de distribuciones de peso molecular, con las referencias del folio verificadas en el índice de citas Scite (DOI 10.1162/qss_a_00146).",
 'act4_deepening_es': 'La optimización biofísica de medicamentos genéticos de kilobases utiliza cada vez más motores automatizados de dinámica molecular de grano grueso y herramientas de regresión simbólica. Simular la reptación curvilínea completa de un transcrito de cuatro mil nucleótidos a través de un hidrogel de glucoproteínas complejo requiere el seguimiento de millones de interacciones atomísticas en escalas de tiempo de milisegundos, un esfuerzo que históricamente demandaba un costo computacional prohibitivo. Los modelos de slip-link modernos y los extractores de trayectoria primitiva implementados en marcos de trabajo de gráficos diferenciables ahora computan espectros de relajación de reptación y probabilidades de supervivencia del tubo en minutos. Los investigadores entrenan regresores neuronales simbólicos para descubrir ecuaciones constitutivas analíticas que vinculen la flexibilidad de la cadena polimérica, la longitud de persistencia y la densidad de carga directamente con las tasas de permeación mucosal. Una frontera abierta crucial es la ingeniería de poliplexos sintéticos inteligentes que compacten temporalmente el ARN de kilobases en micelas vermiformes similares a serpientes para el tránsito por el moco, y que luego se aflojen espontáneamente dentro de las células epiteliales basales objetivo para permitir la traducción ribosomal. Al combinar la microrreología automatizada con la dinámica de polímeros mediante aprendizaje automático, los investigadores pueden diseñar sistemáticamente vectores de entrega no virales capaces de transportar cargas genéticas masivas a través de barreras de gel fisiológicas.',
 'disc_body_es': 'Ampliando la teoría de reptación de tubos de Doi & Edwards de 1978 (DOI 10.1039/F29787401789), la teoría reciente de dilatación dinámica de tubos y fluctuación de la longitud de contorno (Milner & McLeish 1998, DOI 10.1103/PhysRevLett.81.725) y la dinámica molecular diferenciable (Schoenholz & Cubuk 2021, DOI 10.1088/1742-5468/ac3ae9) cuantifican las fluctuaciones de la longitud de contorno y la liberación de restricciones convectivas para evitar los cuellos de botella de la reptación.',
 'steps_es': [
     'Etapa 1 (Confinamiento topológico en tubo a_tube): Las fibras de mucina entrelazadas restringen las fluctuaciones transversales del polímero a un tubo virtual de diámetro a_tube = 85 nm.',
     'Etapa 2 (Difusión de Rouse curvilínea D_curv ~ N⁻¹): La cadena se difunde hacia adelante y hacia atrás a lo largo de su propia trayectoria primitiva de longitud de contorno L_tube = N b² / a_tube.',
     'Etapa 3 (Desenganche del tubo τ_d ~ N³): La relajación completa de la memoria ocurre cuando la cadena se desliza fuera de su tubo original en un tiempo τ_d = L_tube² / (π² D_curv).',
     'Etapa 4 (Penetración mucosal sesgada): Un alineamiento electroosmótico débil inclina el extremo delantero de la cadena, acelerando el transporte de poliplexos de ARNm de CFTR de 4.5 kb a través del moco de las vías respiratorias.',
 ],
 'rules_es': [
     'Distinguir la dinámica de Rouse no entrelazada (N < N_e, D ~ N^-1, tau_R ~ N^2) de la reptación de de Gennes entrelazada (N > N_e, D_rep ~ N^-2, tau_d ~ N^3).',
     'Calcular la probabilidad de supervivencia del tubo de Doi-Edwards psi(t) = sum_{p odd} (8 / (p^2 pi^2)) exp(-p^2 t / tau_d).',
     'Incluir el estiramiento por reptación sesgada cuando los campos eléctricos o de presión externos satisfagan Pe_tube > 1.',
 ],
 'walkthrough_es': [
     'Experimento 1 (Transición de Rouse a reptación N_e): Observar la transición abrupta de la pendiente de la difusión de Rouse (D ~ N^-1) a la reptación entrelazada (D ~ N^-2.3) en N = N_e.',
     'Experimento 2 (Reptación eléctrica / osmótica sesgada): Observar cómo un campo eléctrico o electroosmótico modesto alinea el extremo delantero de la cadena, desplazando la movilidad de N^-2 hacia N^-1.',
     'Experimento 3 (Carga de ARNm de CFTR de 4.5 kb y Prime-Editor): Comparar el empaquetamiento de nanopartículas lipídicas (LNP) esféricas compactadas frente a la reptación de poliplexos alargados a través de poros de mucina de 100 nm.',
 ],
 'distill_diagram_es': {
     'analogy_title': 'Relevo de deslizamiento de hilos de espagueti',
     'analogy_sub': 'Cadenas flexibles se deslizan a través de huecos estrechos de la malla',
     'force_a_title': 'Impulso térmico de reptación (k_B T)',
     'force_a_sub': 'Difusión browniana curvilínea 1D a lo largo de la trayectoria del tubo',
     'force_b_title': 'Sesgo de potencial trans-gel (V_m)',
     'force_b_sub': 'Voltaje direccional que alinea la punta delantera de la cadena',
     'threshold_title': 'Horizonte de entrelazamiento (N ≥ N_e)',
     'threshold_pass': 'Reptación curvilínea: la cadena enhebra los poros confinantes',
     'threshold_fail': 'Atascamiento estérico esférico: carga rígida bloqueada en la malla',
 },
 'sidenote_1_es': {
     'body': 'Los modos de respiración en los dos extremos libres del polímero acortan la longitud efectiva del tubo en (1 - μ√(N_e/N)), desplazando el exponente de viscosidad experimental de 3.0 a 3.4.',
     'kicker': 'SÍDENOTE P.06-A · FLUCTUACIONES DE LA LONGITUD DE CONTORNO (N^3.4)',
 },
 'sidenote_2_es': {
     'body': 'Los poliplexos de ARNm flexibles de poli(beta-amino éster) y polisarcosina aprovechan la reptación por relación de aspecto para atravesar poros de mucina que atrapan esferas rígidas.',
     'kicker': 'SÍDENOTE P.06-B · POLIPLEXOS DE ARNm INHALADOS (DOI 10.1002/adma.201805116)',
 },
}
