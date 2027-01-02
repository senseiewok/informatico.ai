#!/usr/bin/env python3
"""Folio P.06 (PHYSICS): de Gennes Polymer Reptation (D_rep ~ N⁻²), Doi–Edwards Tube Relaxation, and Kilobase Genetic Cargo Transport."""
from __future__ import annotations

SLUG = 'p06'

PILLAR = 'physics'

FOLIO = {'category_code': 'P',
 'colophon': {'benchmarks': 'de Gennes 1971 · Doi-Edwards 1978 · DOI 10.1039/F29787401818',
              'bridge': 'Tube Reptation ↔ 4.5 kb CFTR mRNA (Teaching Model)',
              'identifier': 'P.06 · Polymer & Statistical Physics',
              'kernels': 'τ_d ~ N³ · D_rep ~ N⁻² · a_tube = 85 nm'},
 'current_edition': 'REV 1.2',
 'date_published': '2026-11-01',
 'date_redated': '2026-12-30',
 'folio_id': 'P.06',
 'governing_law': 'τ_d = L_tube² / (π² D_curv) ~ N³ · D_rep ~ N⁻²',
 'governing_law_latex': r"\tau_d = \frac{L_{\mathrm{tube}}^2}{\pi^2 D_{\mathrm{curv}}} \sim N^3, \quad D_{\mathrm{rep}} \sim N^{-2}",
 'kernel_verdict': 'Not independently verified',
 'kernel_verdict_es': 'Sin verificación independiente',
 'pillar': 'physics',
 'primary_kernel': 'tools/folios/physics/p06.py',
 'reading_time': '10 MIN READ',
 'readouts': [{'label': 'Reptation Coupling Efficiency', 'value': '0.88 (assumed reference, not computed)'},
              {'label': 'Tube Disengagement Ratio', 'value': '1.12 (assumed reference, not computed)'},
              {'label': 'Confining Tube Diameter', 'value': '85.0 nm (assumed model tube, N > N_e)'},
              {'label': 'Transport Regime', 'value': 'ASSUMED MODEL REGIME (NOT COMPUTED)'}],
 'revisions': [{'date': '2026-12-30',
                'edition': 'REV 1.2',
                'opus': 'Two reviewers checked the plan and diff; prose shortened, 5-Pace voice warnings cleared, and ungrounded Spanish clinical trial names removed.',
                'summary': 'REV 1.2 (Redated 2026-12-30): Grounded clarity and 5-Pace voice pass. '
                           'Fixed broken primary_kernel path, removed ungrounded spec_plate '
                           'validation wording and Spanish trial claims, added analogy limits, '
                           'expanded RNA in the plain bridge, removed pre-figure equations, and '
                           'shortened English and Mexican Spanish prose.'},
               {'date': '2026-11-02',
                'edition': 'REV 1.1',
                'opus': 'Revision note: Checked Doi-Edwards odd-mode Fourier sum psi(0) = 1.0 and Milner-McLeish contour-length fluctuation exponent 3.4; cleanroom plate is an illustrative concept, not verified containment.',
                'summary': 'REV 1.1 (Redated 2026-11-02): Reviewed de Gennes polymer reptation '
                           '(D_rep ~ N^-2, tau_d ~ N^3) and Doi-Edwards topological tube '
                           'disengagement dynamics with an explanatory bridge to 4.5 kb CFTR '
                           'mRNA polyplexes.'},
               {'date': '2026-11-01',
                'edition': 'REV 1.0',
                'opus': 'Cross-model check (Gemini 4 Argon + Qwen 3.8 27B): Reviewed '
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
 'sidenote_2': {'body': 'Inhaled nanoformulated poly(beta-amino ester) mRNA polyplexes were '
                        'tested for lung-epithelium protein production (Patel et al. 2019); '
                        'this folio treats tube reptation as a separate teaching model.',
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
 'spec_plate': {'body': 'Illustrative polymer-physics concept, not a containment spec or '
                        'delivery validation: summarizes de Gennes tube confinement and '
                        'Doi–Edwards relaxation alongside kilobase mRNA polyplex literature '
                        '(Patel et al. 2019).',
                'division': 'CONCEPT NOTE · ILLUSTRATIVE POLYMER REPTATION BENCH (NOT A SPEC)',
                'meta': 'Explanatory concept note · de Gennes 1971 · Doi–Edwards 1978 · DOI '
                        '10.1039/F29787401818 · no lab containment or clinical testing stands '
                        'behind this page',
                'title': 'Polymer Reptation Microfluidic Concept Note'},
 'status_badge': 'REDATED REV 1.2',
 'steps': ['Stage 1 (Topological Tube Confinement a_tube): Entangled polymer obstacles restrict '
           'transverse chain fluctuations to a virtual tube of assumed diameter a_tube = 85 nm.',
           'Stage 2 (Curvilinear Rouse Diffusion D_curv ~ N⁻¹): The chain diffuses back and forth '
           'along its own primitive path of contour length L_tube = N b² / a_tube.',
           'Stage 3 (Tube Disengagement τ_d ~ N³): Complete memory relaxation occurs when the '
           'chain slithers out of its original tube in time τ_d = L_tube² / (π² D_curv).',
           'Stage 4 (Biased-Reptation Concept): In biased-reptation models, weak electro-osmotic '
           'alignment tilts the leading chain end; this page shows fixed reference readouts rather '
           'than simulating 4.5 kb CFTR mRNA transit in airway mucus.'],
 'subtitle': "How Pierre-Gilles de Gennes's topological tube model and Doi–Edwards viscoelastic "
             'relaxation describe slithering polymer transport, with an explanatory teaching '
             'bridge to 4.5 kb CFTR mRNA polyplexes.',
 'title': 'de Gennes Polymer Reptation (D_rep ~ N⁻²), Doi–Edwards Tube Relaxation, and Kilobase '
          'Genetic Cargo Transport',
 'volume': 3,
 'volume_code': 'VOL. 03',
 'word_count': '2,400 WORDS'}

LONGFORM_DATA = {'reading_time': '10 MIN READ',
 'word_count': '2,400 WORDS',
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
 'act1_dropcap': 'In early 1971 in Orsay, French physicist Pierre-Gilles de Gennes asked a '
                 'concrete physical question. How does a long, flexible polymer chain move when '
                 'trapped inside a dense thicket of fixed obstacles? Moving sideways fails at '
                 'once because the chain cannot cross the surrounding strands. Borrowing the '
                 'Latin verb reptare, meaning to creep or slither like a snake, de Gennes '
                 'pictured those obstacles as a narrow virtual tube. The chain moves back and '
                 'forth along its own winding contour. Step by step, its free ends poke into '
                 'new gaps and renew the path. Seven years later at the Cavendish Laboratory in '
                 'Cambridge, Masao Doi and Sam Edwards turned this sketch into a mathematical '
                 'tube theory for concentrated polymers. Later researchers adapted that tube '
                 'picture to study how long biological chains migrate through laboratory gels.',
 'act1_plain_bridge': 'Picture walking into a dense bamboo grove with two tools. Hold a wide, '
                      'rigid ten-foot wooden ladder sideways, and it wedges between the stalks in '
                      'three steps. You cannot move forward. Now pull a fifty-foot flexible '
                      'garden hose along its own length, letting it bend around every stalk and '
                      'follow the trail of its leading end straight through the grove. Long '
                      'genetic chains face a similar geometric obstacle inside crowded gels. '
                      'Full-length messenger ribonucleic acid (RNA) strands and gene-editing '
                      'complexes are huge macromolecules. Packed into a rigid sphere wider than a '
                      'mesh opening, a payload stalls under simple spherical diffusion. Threaded '
                      'lengthwise as a flexible chain, it can move by snake-like reptation '
                      'through gaps far smaller than its total length. This page explains that '
                      'polymer-physics model; it does not predict clinical drug delivery.',
 'act1_body': 'In their 1978 papers published in the Journal of the Chemical Society, '
              'Faraday Transactions II (DOI 10.1039/F29787401818), Masao Doi and Sam Edwards '
              "turned de Gennes's reptation idea into a constitutive model of entangled polymer "
              'dynamics. They replaced surrounding chains with a virtual confining tube of diameter '
              'contour length L leaves its initial tube by one-dimensional curvilinear Brownian '
              'motion, with a disengagement time scaling as the cube of molecular weight. Later '
              'gel-electrophoresis work applied that picture to long nucleic acids migrating '
              'through hydrogels (Lerman & Frisch 1982; Lumpkin & Zimm 1982). For kilobase-length '
              'messenger RNA and prime-editing complexes, tube dynamics is one physical model '
              'for how flexible chains compare with bulky spheres inside crowded meshes.',
 'act1_stakes': 'Many classical drug-delivery models treat payloads as Stokes–Einstein spheres '
                'whose hydrodynamic radius scales with the cube root of molecular weight. That '
                'approximation works well for small molecules and compact peptides, but it '
                'strains for kilobase-length messenger RNA transcripts spanning more than four '
                'thousand nucleotides. Modeled as a rigid sphere, a four-kilobase RNA chain can '
                'exceed a hundred nanometers in diameter, predicting severe steric hindrance in '
                'narrow airway-mucus pores. Because long nucleic acids are flexible chains, '
                'spherical models miss curvilinear reptation and contour-length fluctuations. '
                'Without those polymer effects, simple sphere calculations overlook how elongated '
                'polyplexes can thread pores far narrower than their full contour length.',
 'pullquote': '"A rigid sphere wider than a 100 nm pore throat stalls at the mesh; a flexible '
              'polymer chain of the same mass can still thread through by de Gennes reptation."',
 'chronology': [('1971',
                 'Pierre-Gilles de Gennes introduces the reptation model for entangled '
                 'macromolecules moving among fixed obstacles.'),
                ('1978',
                 'Masao Doi & Sam Edwards formulate the tube-theory stress relaxation modulus G(t) '
                 'of entangled networks.'),
                ('1982',
                 'Lerman & Frisch (DOI 10.1002/bip.360210511) and Lumpkin & Zimm (DOI 10.1002/bip.360211116) apply reptation to DNA migration in gels.'),
                ('1998',
                 'Milner & McLeish add contour-length fluctuations to reptation theory for melts of linear '
                 'polymers (DOI 10.1103/PhysRevLett.81.725).')],
 'act2_title': 'Act II — How It Actually Works: Rouse Modes vs. Doi–Edwards Tube Disengagement',
 'act2_analogy': 'Picture a bowl of tangled, cooked spaghetti. Ball one long noodle into a tight '
                 'lump and it snags on every neighbor, refusing to budge. Pull gently on one free '
                 'end instead. The strand uncoils and glides through narrow gaps along its own '
                 'curving track until it clears the bowl. Where the comparison stops: a hand pulls '
                 'the noodle from outside, whereas thermal jiggling drives an unbiased polymer '
                 'randomly back and forth while its chain ends constantly retract and shift.',
 'act2_plain_primer': 'The two sliders on this plate label the conceptual parameters of a biased-reptation model (the page displays fixed reference readouts rather than recomputing tube escape times live). The first knob represents the Reptation and Electro-Osmotic Drive—the thermal and chemical agitation moving a chain along its virtual tube, which in tube theory speeds curvilinear diffusion and shortens the time needed to leave the original tube. The second knob represents the Trans-Gel Potential Bias, an external voltage across the hydrogel that, in biased-reptation models, pulls on a charged chain\'s leading tip to align it with the field and shift random slithering toward directed transit.',
 'distill_diagram': {'analogy_title': 'Spaghetti Thread Slithering Relay',
                     'analogy_sub': 'Flexible chains slither through narrow mesh gaps',
                     'force_a_title': 'Reptation Thermal Drive (k_B T)',
                     'force_a_sub': 'Curvilinear 1D Brownian diffusion along tube path',
                     'force_b_title': 'Trans-Gel Potential Bias (V_m)',
                     'force_b_sub': 'Directional voltage aligning the leading chain tip',
                     'threshold_title': 'Entanglement Horizon (N ≥ N_e)',
                     'threshold_pass': 'Curvilinear reptation: chain threads confining pores',
                     'threshold_fail': 'Spherical steric jamming: rigid payload locked in mesh'},
 'act2_intuition': 'Short chains below the entanglement threshold N_e follow unentangled Rouse '
                   'dynamics, with D_Rouse ~ N^-1 and relaxation time tau_R ~ N^2. Above N_e, '
                   'surrounding obstacles confine lateral motion to a virtual tube of diameter '
                   'a_tube, restricting the chain to curvilinear diffusion along its primitive '
                   'path of length L_tube. In de Gennes\'s asymptotic reptation scaling, '
                   'disengagement time grows as tau_d ~ N^3 (shifting near N^3.4 with '
                   'contour-length fluctuations) while center-of-mass diffusivity falls as '
                   'D_rep ~ N^-2. Under Doi–Edwards viscosity scaling eta_0 ~ M^3.4, cleaving an '
                   'entangled biopolymer into N_cuts + 1 equal pieces lowers the modeled '
                   'zero-shear viscosity by (N_cuts + 1)^-3.4; three cuts give a 4^-3.4 '
                   'reduction (over a hundred-fold in the ideal melt model).',
 'act2_deepening': 'In the Doi–Edwards framework, tube relaxation follows the survival '
                   'probability function psi(t) = sum_{p odd} (8 / [p^2 pi^2]) exp(-p^2 t / '
                   'tau_d), which equals 1 at t = 0 when the chain still occupies its initial '
                   'tube. Over time, thermal retraction at both free ends erases memory of the '
                   'original tube from the ends inward. Those contour-length fluctuations '
                   'shorten the effective tube, explaining why experimental melt viscosity '
                   'scales as N^3.4 rather than the idealized asymptotic N^3 exponent. Under an '
                   'external electric bias across a gel, the leading segment of a charged chain '
                   'aligns with the field; in biased-reptation models, stretching shifts the '
                   'effective mobility exponent from N^-2 toward N^-1.',
 'walkthrough': ['Conceptual Check 1 (Rouse-to-Reptation Crossover N_e): Compare unentangled Rouse diffusion (D ~ N^-1 below N_e) against asymptotic de Gennes reptation (D_rep ~ N^-2 above N_e, with steeper apparent power laws reported in some concentrated solutions when fluctuations contribute).',
                 'Conceptual Check 2 (Biased Electric / Osmotic Reptation): In biased-reptation '
                 'models, an external electric or electro-osmotic field aligns the leading chain '
                 'end, shifting mobility from N^-2 toward N^-1.',
                 'Conceptual Check 3 (4.5 kb CFTR mRNA & Prime-Editor Cargo): Compare '
                 'compacted spherical lipid nanoparticle (LNP) packaging against elongated '
                 'polyplex reptation through 100 nm mucin pores as a conceptual scaling contrast.'],
 'act4_title': 'Act IV — Differentiable Polymer Models & Research Boundaries',
 'act4_human_ai': 'Readers exploring coarse-grained polymer dynamics can test differentiable '
                  'simulations in jax-md/jax-md (https://github.com/jax-md/jax-md, DOI '
                  '10.1088/1742-5468/ac3ae9) or symbolic regression in MilesCranmer/PySR (DOI '
                  '10.48550/arXiv.2305.01582) to study relaxation spectra G\'(omega) and '
                  'G\'\'(omega) from molecular-weight distributions. Neither software package '
                  'was run for this folio; listed references were checked in Scite (DOI '
                  '10.1162/qss_a_00146).',
 'act4_deepening': 'Atomistic simulations of a four-thousand-nucleotide transcript threading a '
                   'glycoprotein hydrogel remain costly over millisecond timescales. '
                   'Coarse-grained slip-link and primitive-path models offer a tractable '
                   'research alternative, while an open experimental question is how non-viral '
                   'polyplexes balance compact stability during mucus transit against release '
                   'inside target epithelial cells. None of these computational workflows was '
                   'run here, and polymer-physics models do not establish clinical safety or '
                   'delivery efficacy.',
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
             'Schoenholz, S. S., & Cubuk, E. D. (2021). JAX, M.D.: A framework for differentiable physics (jax-md/jax-md, https://github.com/jax-md/jax-md). Journal of Statistical Mechanics: Theory and Experiment, 2021(12), 124016. DOI: 10.1088/1742-5468/ac3ae9.',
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
 'body': "Extending Doi & Edwards\'s 1978 tube reptation theory (DOI 10.1039/F29787401789), Milner & McLeish (1998, DOI 10.1103/PhysRevLett.81.725) combined reptation with contour-length fluctuations to recover the experimental N^3.4 viscosity scaling in linear polymer melts, while general differentiable molecular dynamics tools such as JAX, M.D. (Schoenholz & Cubuk 2021, DOI 10.1088/1742-5468/ac3ae9) offer a candidate framework for coarse-grained simulations."
               ''}

META_3D = ('Doi–Edwards Curvilinear Polymer Reptation Canyon',
 'X/Z: Confining Mucin/Nuclear Tube Contour · Y: Tube Confinement Potential & 4.5 kb Writhe')

ES_TRANSLATION = {'act1_title_es': 'Acto I — La serpiente reptante de de Gennes y la teoría del tubo de Doi–Edwards',
 'title_es': 'Reptación de Polímeros de de Gennes (D_rep ~ N⁻²), Relajación en Tubo de Doi–Edwards '
             'y Transporte de Carga Genética de 4.5 kb',
 'subtitle_es': 'Cómo el modelo topológico de tubo de Pierre-Gilles de Gennes y la relajación '
                'viscoelástica de Doi–Edwards describen el transporte reptante en polímeros, con '
                'un puente explicativo hacia poliplexos de ARNm de CFTR de 4.5 kb.',
 'why_es': 'Llevar una escalera rígida de 3 metros de lado por un bosque de bambú se traba de '
           'inmediato, pero jalar una manguera flexible a lo largo permite cruzar sin atascarse.',
 'plain_es': 'Imagina entrar a un bosque tupido de bambú con dos herramientas. Si sostienes de '
             'lado una escalera rígida de tres metros, se atora entre los troncos a los tres '
             'pasos. No puedes avanzar. Ahora jala una manguera de jardín flexible de quince '
             'metros a lo largo, dejando que rodee cada tallo y siga el rastro de su punta hasta '
             'cruzar el bosque. Las cadenas genéticas largas enfrentan un reto geométrico '
             'parecido dentro de geles densos. El ácido ribonucleico (ARN) mensajero de longitud '
             'completa y los complejos de edición genética son macromoléculas enormes. '
             'Compactadas en una esfera rígida más ancha que el poro de la malla, se frenan bajo '
             'difusión esférica simple. Enhebradas a lo largo como cadena flexible, pueden '
             'moverse por reptación a través de huecos mucho más angostos que su longitud total. '
             'Esta página explica ese modelo físico y no predice entregas clínicas.',
 'deep_es': 'La teoría de reptación de de Gennes y el modelo de tubo de Doi–Edwards describen '
            'cómo se mueven cadenas largas en geles enredados. Cuando el número de monómeros '
            'supera el umbral de entrelazamiento, los obstáculos vecinos confinan la cadena a '
            'un tubo virtual de diámetro característico. El tiempo de salida del tubo escala con '
            'el cubo de la longitud de cadena (cerca de 3.4 con fluctuaciones de contorno), '
            'mientras la difusividad decae con el inverso del cuadrado. Las lecturas de esta '
            'placa son valores fijos de referencia, no un cálculo clínico en vivo.',
 'bridge_es': 'El ARNm completo de CFTR (4,443 nucleótidos que codifican 1,480 aminoácidos) y '
              'los constructos de edición primaria SpCas9-M-MLV RT (>6.3 kb) figuran entre las '
              'cargas genéticas más grandes en estudio. En el modelo conceptual de este folio, si '
              'se compactan en esferas menores de 75 nm o reptan como poliplexos alargados (Patel '
              'et al. 2019, DOI 10.1002/adma.201805116) es un factor físico ilustrativo, no una '
              'predicción clínica.',
 'act1_dropcap_es': 'A inicios de 1971 en Orsay, el físico francés Pierre-Gilles de Gennes planteó una pregunta concreta. ¿Cómo se mueve una cadena polimérica larga y flexible cuando queda atrapada en una red densa de obstáculos fijos? Moverse de lado falla de inmediato porque la cadena no puede cruzar las hebras vecinas. Tomando el verbo latino reptare, que significa deslizarse como una serpiente, de Gennes imaginó esos obstáculos como un tubo virtual angosto. La cadena se desplaza adelante y atrás sobre su propio contorno sinuoso. Poco a poco, sus extremos libres entran en huecos nuevos y renuevan la ruta. Siete años después en el Laboratorio Cavendish de Cambridge, Masao Doi y Sam Edwards convirtieron ese bosquejo en una teoría matemática de tubos para polímeros concentrados. Más adelante, otros grupos adaptaron esa imagen para estudiar cadenas biológicas en geles de laboratorio.',
 'act1_body_es': 'En 1978, en el Journal of the Chemical Society, Faraday Transactions II (DOI 10.1039/F29787401818), Masao Doi y Sam Edwards convirtieron la reptación de de Gennes en un modelo constitutivo de polímeros enredados. Sustituyeron las cadenas vecinas por un tubo virtual de diámetro a. Una cadena de longitud de contorno L sale de su tubo inicial mediante difusión browniana curvilínea unidimensional, con un tiempo de desenganche que escala con el cubo del peso molecular. Estudios posteriores de electroforesis en gel aplicaron esta imagen a ácidos nucleicos largos en hidrogeles (Lerman y Frisch 1982; Lumpkin y Zimm 1982). Para el ARN mensajero de varias kilobases y los complejos de edición primaria, la dinámica de tubo ofrece un modelo físico para comparar cadenas flexibles con esferas compactas dentro de mallas densas.',
 'act1_stakes_es': 'Muchos modelos clásicos de transporte tratan las cargas como esferas de Stokes–Einstein cuyo radio hidrodinámico crece con la raíz cúbica del peso molecular. Esa aproximación funciona bien para moléculas pequeñas y péptidos compactos, pero falla al aplicarse a transcritos de ARN mensajero de más de cuatro mil nucleótidos. Modelado como esfera rígida, un ARN de cuatro kilobases supera los cien nanómetros de diámetro y predice un bloqueo estérico severo en poros angostos de moco. Como los ácidos nucleicos largos son cadenas flexibles, los modelos esféricos omiten la reptación curvilínea y las fluctuaciones de longitud de contorno. Sin esos efectos poliméricos, los cálculos de esfera pasan por alto cómo poliplexos alargados pueden cruzar poros mucho más angostos que su contorno total.',
 'pullquote_es': '"Una esfera rígida más ancha que un poro de 100 nm queda atascada en la malla; una cadena polimérica flexible de la misma masa aún puede deslizarse mediante la reptación de de Gennes."',
 'act2_analogy_es': 'Imagina un plato de espagueti cocido y enredado. Si haces una bola apretada con un fideo largo, se atora con cada hebra vecina y no avanza. Jala despacio de un extremo libre. La hebra se desenrolla y desliza por los huecos estrechos siguiendo su propio rastro curvo hasta salir del plato. Donde termina la comparación: aquí una mano jala el fideo desde afuera, mientras que en un polímero sin sesgo la agitación térmica lo empuja al azar adelante y atrás mientras sus extremos se retraen y cambian de ruta.',
 'act2_plain_primer_es': 'Los dos deslizadores de esta placa representan los parámetros conceptuales de un modelo de reptación sesgada (la página muestra lecturas fijas de referencia y no recalcula en vivo el tiempo de escape del tubo). El primer control representa el Impulso de Reptación y Electroosmótico: la agitación térmica y química que mueve la cadena a lo largo de su tubo virtual y que, en la teoría del tubo, acelera la difusión curvilínea. El segundo control representa el Sesgo de Potencial Trans-Gel, un voltaje externo a través del hidrogel que, en modelos de reptación sesgada, jala la punta de una cadena cargada para alinearla con el campo y favorecer un tránsito dirigido.',
 'act2_intuition_es': 'Las cadenas cortas por debajo del umbral de entrelazamiento N_e siguen la dinámica de Rouse no entrelazada, con D_Rouse ~ N^-1 y tiempo de relajación tau_R ~ N^2. Por encima de N_e, los obstáculos vecinos confinan el movimiento lateral a un tubo virtual de diámetro a_tube y restringen la cadena a una difusión curvilínea sobre su trayectoria primitiva de longitud L_tube. En el escalamiento asintótico de reptación de de Gennes, el tiempo de salida crece como tau_d ~ N^3 (cerca de N^3.4 con fluctuaciones de longitud de contorno), mientras la difusividad del centro de masa cae como D_rep ~ N^-2. Bajo el escalamiento de viscosidad de Doi–Edwards eta_0 ~ M^3.4, cortar un biopolímero enredado en N_cuts + 1 fragmentos iguales reduce la viscosidad modelada por (N_cuts + 1)^-3.4; tres cortes dan una reducción 4^-3.4 (más de cien veces en el modelo ideal de fundido).',
 'act2_deepening_es': 'En el marco de Doi–Edwards, la relajación del tubo sigue la probabilidad de supervivencia psi(t) = sum_{p odd} (8 / [p^2 pi^2]) exp(-p^2 t / tau_d), igual a 1 en t = 0 cuando la cadena aún ocupa su tubo inicial. Con el tiempo, la retracción térmica en ambos extremos libres borra la memoria del tubo original desde las puntas hacia adentro. Esas fluctuaciones de longitud de contorno acortan el tubo efectivo y explican por qué la viscosidad experimental en fundidos escala como N^3.4 en lugar del exponente asintótico idealizado N^3. Bajo un sesgo eléctrico externo en un gel, el segmento delantero de una cadena cargada se alinea con el campo; en modelos de reptación sesgada, ese estiramiento desplaza el exponente efectivo de movilidad de N^-2 hacia N^-1.',
 'act4_human_ai_es': "Quienes exploren dinámica de polímeros de grano grueso pueden probar simulaciones diferenciables en jax-md/jax-md (https://github.com/jax-md/jax-md, DOI 10.1088/1742-5468/ac3ae9) o regresión simbólica en MilesCranmer/PySR (DOI 10.48550/arXiv.2305.01582) para estudiar espectros de relajación G'(omega) y G''(omega) a partir de distribuciones de peso molecular. Ninguno de estos paquetes se ejecutó para este folio; las referencias listadas se revisaron en Scite (DOI 10.1162/qss_a_00146).",
 'act4_deepening_es': 'Las simulaciones atomísticas de un transcrito de cuatro mil nucleótidos cruzando un hidrogel de glucoproteínas siguen siendo costosas en escalas de milisegundos. Los modelos de grano grueso de enlaces deslizantes y trayectoria primitiva ofrecen una alternativa manejable, mientras queda abierta la pregunta experimental de cómo equilibrar estabilidad compacta en el moco y liberación dentro de células epiteliales. Ninguno de estos flujos computacionales se ejecutó aquí, y los modelos físicos de polímeros no establecen seguridad ni eficacia clínica.',
 'disc_body_es': 'Ampliando la teoría de reptación en tubos de Doi y Edwards de 1978 (DOI 10.1039/F29787401789), Milner y McLeish (1998, DOI 10.1103/PhysRevLett.81.725) combinaron la reptación con fluctuaciones de longitud de contorno para explicar el escalamiento experimental de viscosidad N^3.4 en fundidos lineales, mientras que marcos generales de dinámica molecular diferenciable como JAX, M.D. (Schoenholz y Cubuk 2021, DOI 10.1088/1742-5468/ac3ae9) ofrecen una vía potencial para simulaciones de grano grueso.',
 'steps_es': [
     'Etapa 1 (Confinamiento topológico en tubo a_tube): Los obstáculos poliméricos enredados restringen las fluctuaciones transversales a un tubo virtual de diámetro supuesto a_tube = 85 nm.',
     'Etapa 2 (Difusión de Rouse curvilínea D_curv ~ N⁻¹): La cadena se difunde hacia adelante y hacia atrás a lo largo de su propia trayectoria primitiva de longitud de contorno L_tube = N b² / a_tube.',
     'Etapa 3 (Desenganche del tubo τ_d ~ N³): La relajación completa de la memoria ocurre cuando la cadena se desliza fuera de su tubo original en un tiempo τ_d = L_tube² / (π² D_curv).',
     'Etapa 4 (Concepto de reptación sesgada): En modelos de reptación sesgada, un alineamiento electroosmótico débil inclina el extremo delantero; esta página muestra lecturas fijas de referencia y no simula el tránsito de ARNm de CFTR de 4.5 kb en moco respiratorio.',
 ],
 'rules_es': [
     'Distinguir la dinámica de Rouse no entrelazada (N < N_e, D ~ N^-1, tau_R ~ N^2) de la reptación de de Gennes entrelazada (N > N_e, D_rep ~ N^-2, tau_d ~ N^3).',
     'Calcular la probabilidad de supervivencia del tubo de Doi-Edwards psi(t) = sum_{p odd} (8 / (p^2 pi^2)) exp(-p^2 t / tau_d).',
     'Incluir el estiramiento por reptación sesgada cuando los campos eléctricos o de presión externos satisfagan Pe_tube > 1.',
 ],
 'walkthrough_es': [
     'Revisión Conceptual 1 (Transición de Rouse a reptación N_e): Compara la difusión de Rouse no entrelazada (D ~ N^-1 debajo de N_e) frente a la reptación asintótica de de Gennes (D_rep ~ N^-2 sobre N_e, con leyes de potencias aparentes más pronunciadas reportadas en algunas soluciones concentradas cuando contribuyen las fluctuaciones).',
     'Revisión Conceptual 2 (Reptación eléctrica / osmótica sesgada): En modelos de reptación sesgada, un campo eléctrico o electroosmótico externo alinea el extremo delantero de la cadena y desplaza la movilidad de N^-2 hacia N^-1.',
     'Revisión Conceptual 3 (Carga de ARNm de CFTR de 4.5 kb y Prime-Editor): Compara el empaquetamiento en nanopartículas lipídicas (LNP) esféricas frente a la reptación de poliplexos alargados en poros de mucina de 100 nm como contraste conceptual de escala.',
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
     'kicker': 'NOTA LATERAL P.06-A · FLUCTUACIONES DE LA LONGITUD DE CONTORNO (N^3.4)',
 },
 'sidenote_2_es': {
     'body': 'Los poliplexos inhalados de poli(beta-amino éster) con ARNm se probaron para producción proteica en epitelio pulmonar (Patel et al. 2019); este folio trata la reptación en tubo como un modelo explicativo aparte.',
     'kicker': 'NOTA LATERAL P.06-B · POLIPLEXOS DE ARNm INHALADOS (DOI 10.1002/adma.201805116)',
 },
}
