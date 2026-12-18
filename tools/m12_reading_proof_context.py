#!/usr/bin/env python3
"""Folio M.12, "Reading a machine-checked proof": the sourced context behind the credits block, the timeline,
the four-criteria strip, the scale ruler, the trust card and the people constellation.

Every entry names the source it rests on (an id in SOURCES), and every source was re-opened on READ_ON: the page
itself (anthropic.com, xenaproject.wordpress.com, leanprover-community.github.io, math.mit.edu, lean-lang.org,
leodemoura.github.io, arxiv.org, alpo.ge, archive.org), a repository file through `gh api` at the commit shown, or
Crossref for a DOI. Quotations are copied from those pages and kept under fifteen words. Where a source is silent the
value is "not stated". Nothing here is a T0 lead (news, aggregators or search summaries): those were left out.

tools/build_m12_reading_proof_data.py --context writes this into the "context" key of
src/data/m12_reading_proof.json, beside the Lean runs; the page checks that file's SHA-256 before it draws anything.
"""
from __future__ import annotations

READ_ON = "2026-11-29"
AS_OF = "2026-11-29"
FLT_COMMIT = "6e837e75355538c7f80bab5b956861e86c4eacc2"
FM_COMMIT = "db8472ee0fe3ebea21765160a6e3a04f5eaba4c5"
FLT = f"https://github.com/anthropics/fermats-last-theorem/blob/{FLT_COMMIT}"
FM = f"https://github.com/anthropics/formal-math/tree/{FM_COMMIT}"


def b(en: str, es: str) -> dict:
    return {"en": en, "es": es}


def src(sid, title, url, owner, licence, published, kind, note=""):
    return {"id": sid, "title": title, "url": url, "owner": owner, "licence": licence, "published": published,
            "kind": kind, "read_on": READ_ON, "note": note}


SOURCES = [
    src("flt_repo", "Fermat's Last Theorem in Lean 4 (README, NOTICE, formalization.yaml, PROOF-PATH.md)",
        f"https://github.com/anthropics/fermats-last-theorem/tree/{FLT_COMMIT}", "Anthropic, PBC",
        "Apache-2.0 (with NOTICE)", "2026-09-04", "repository",
        b(f"commit {FLT_COMMIT[:12]}; repository created 2026-09-04",
          f"commit {FLT_COMMIT[:12]}; repositorio creado el 2026-09-04")),
    src("flt_post", "Formalizing Fermat's Last Theorem", "https://www.anthropic.com/research/formalizing-fermats-last-theorem",
        "Anthropic", b("not stated (short quotes with a link)", "no se indica (citas breves con enlace)"), "2026-09-04", "post"),
    src("xena_flt", "FLT: Anthropic has beaten me to it",
        "https://xenaproject.wordpress.com/2026/09/04/flt-anthropic-has-beaten-me-to-it/", "Xena Project blog",
        b("not stated (short quotes with a link)", "no se indica (citas breves con enlace)"), "2026-09-04", "post"),
    src("xena_check", "…and the proof is checked in Lean",
        "https://xenaproject.wordpress.com/2026/11/12/and-the-proof-is-checked-in-lean/", "Xena Project blog",
        b("not stated (short quotes with a link)", "no se indica (citas breves con enlace)"), "2026-11-12", "post"),
    src("rh_statement", "Lean verification of the Riemann Hypothesis (joint statement)",
        "https://leanprover-community.github.io/blog/posts/riemann-hypothesis/", "Lean FRO and Mathlib Initiative",
        b("not stated (short quotes with a link)", "no se indica (citas breves con enlace)"), "2026-11-21", "post",
        b("source read through gh api from leanprover-community/blog, branch deploy",
          "fuente leída con gh api desde leanprover-community/blog, rama deploy")),
    src("grh_checks", "RH Lean proof: verification files", "https://math.mit.edu/~drew/grh/",
        "Andrew Sutherland (MIT)", b("not stated (link and short quotes)", "no se indica (enlace y citas breves)"), "2026-11-27", "project page",
        b("the page says it was last updated 2026-11-27",
          "la página indica que su última actualización fue el 2026-11-27")),
    src("alpoge_note", "Announcement note (PDF)", "https://alpo.ge/remark.pdf", "Levent Alpöge",
        b("not stated (short quotes with a link)", "no se indica (citas breves con enlace)"), "2026-11-20", "note",
        b("undated in its text; 2026-11-20 is the date the Lean FRO statement gives",
          "sin fecha en su texto; 2026-11-20 es la fecha que da la declaración del Lean FRO")),
    src("alpoge_site", "Levent Alpöge (personal site)", "https://alpo.ge/", "Levent Alpöge",
        b("not stated (link only)", "no se indica (solo enlace)"), b("not stated", "no se indica"), "project page",
        b("the page names Anthropic", "la página nombra a Anthropic")),
    src("zeta_post", "Claude has improved on a longstanding lower bound for the fraction of zeros of the Riemann zeta function",
        "https://www.anthropic.com/research/riemann-zeta", "Anthropic",
        b("not stated (short quotes with a link)", "no se indica (citas breves con enlace)"),
        "2026-08-10", "post", b("updated 2026-08-13", "actualizado el 2026-08-13")),
    src("arxiv_zeta", "More than two thirds of the zeta zeros are simple and on the critical line (arXiv:2608.13637)",
        "https://arxiv.org/abs/2608.13637", "Levent Alpöge, Ralph Furman", "arXiv non-exclusive license 1.0",
        "2026-08-13", "paper", "v2 2026-08-19"),
    src("fm_repo", "formal-math (README)", f"{FM}", "Anthropic, PBC", "Apache-2.0 (per-project NOTICE)",
        "2026-08-06", "repository", f"commit {FM_COMMIT[:12]}"),
    src("fm_zeta23", "formal-math: zeta23/formalization.yaml", f"https://github.com/anthropics/formal-math/blob/{FM_COMMIT}/zeta23/formalization.yaml",
        "Anthropic, PBC", "Apache-2.0", "2026-08-07", "repository file",
        b("first commit cac1c55684ee, 2026-08-07", "primer commit cac1c55684ee, 2026-08-07")),
    src("fm_3sum", "formal-math: 3sum-apsp", f"{FM}/3sum-apsp", "Anthropic, PBC", "Apache-2.0", "2026-10-06",
        "repository folder", "commit e1a4e6508154, 2026-10-06"),
    src("fm_eth", "formal-math: eth (README and paper.pdf)", f"{FM}/eth", "Anthropic, PBC", "Apache-2.0", "2026-10-27",
        "repository folder", "commit 16a5ce41304f, 2026-10-27"),
    src("fm_vpvnp", "formal-math: vp-vnp (README)", f"{FM}/vp-vnp", "Anthropic, PBC", "Apache-2.0", "2026-11-23",
        "repository folder",
        b("merge commit 11b6c7e3c927, 2026-11-23", "commit de fusión 11b6c7e3c927, 2026-11-23")),
    src("arxiv_3sum", "Truly Subquadratic 3SUM and Truly Subcubic APSP via Triangles in Sparse Lopsided Graphs (arXiv:2610.06783)",
        "https://arxiv.org/abs/2610.06783", "Josh Alman, Virginia Vassilevska Williams", "CC BY 4.0", "2026-10-05",
        "paper",
        b("the Claude credit is in the paper's text: https://arxiv.org/html/2610.06783v1",
          "el crédito a Claude aparece en el texto del artículo: https://arxiv.org/html/2610.06783v1")),
    src("oai_history", "openai/math: history.md", "https://github.com/openai/math/blob/92b516ef8e2abf66c3db7aa31438d3010bc7956f/history.md",
        "OpenAI", "Apache-2.0", "2026-10-26", "repository file",
        b("ETH entry under October 26, 2026; VP ≠ VNP entry under November 23, 2026; commit 42907c9e",
          "entrada de ETH bajo el 26 de octubre de 2026; entrada de VP ≠ VNP bajo el 23 de noviembre de 2026; commit 42907c9e")),
    src("lean_4331", "Lean 4.33.1 release notes", "https://lean-lang.org/doc/reference/latest/releases/v4.33.1/",
        "Lean FRO", b("not stated (short quotes with a link)", "no se indica (citas breves con enlace)"), "2026-08-21", "release notes"),
    src("demoura_kernels", "Lean Now Ships with Verified Kernels",
        "https://leodemoura.github.io/blog/2026-10-15-lean-now-ships-with-verified-kernels", "Leonardo de Moura",
        b("not stated (short quotes with a link)", "no se indica (citas breves con enlace)"), "2026-10-15", "post"),
    src("lean_fro", "About the Lean FRO", "https://lean-lang.org/fro/about/", "Lean FRO",
        b("not stated (short quotes with a link)", "no se indica (citas breves con enlace)"),
        b("not stated", "no se indica"), "project page"),
    src("lean_licenses", "Lean 4: LICENSES", "https://github.com/leanprover/lean4/blob/master/LICENSES", "Lean FRO and contributors",
        "Apache-2.0", b("not stated", "no se indica"), "repository file"),
    src("mathlib_stats", "Mathlib statistics", "https://mathlib.org/mathlib_stats.html", "Mathlib community",
        b("not stated (counts quoted with a link)", "no se indica (conteos citados con enlace)"),
        b("not stated", "no se indica"), "project page",
        b("the page shows no as-of date", "la página no muestra fecha de corte")),
    src("mathlib_maint", "Mathlib maintainers", "https://leanprover-community.github.io/teams/maintainers.html",
        "Lean community", b("not stated (link)", "no se indica (enlace)"),
        b("not stated", "no se indica"), "project page"),
    src("imperial", "ImperialCollegeLondon/FLT (README)", "https://github.com/ImperialCollegeLondon/FLT",
        "Imperial College London FLT project", "Apache-2.0", b("not stated", "no se indica"), "repository"),
    src("flt_regular", "A complete formalization of Fermat's Last Theorem for regular primes in Lean (arXiv:2410.01466)",
        "https://arxiv.org/abs/2410.01466", "Alex Best, Christopher Birkbeck, Riccardo Brasca, Eric Rodriguez Boidi, Ruben Van de Velde, Andrew Yang",
        "arXiv non-exclusive license 1.0", "2024-10-02", "paper"),
    src("etp", "The Equational Theories Project: Advancing Collaborative Mathematical Research at Scale (arXiv:2512.07087)",
        "https://arxiv.org/abs/2512.07087", "Equational Theories Project contributors",
        b("CC BY 4.0 (paper); Apache-2.0 (repository)", "CC BY 4.0 (artículo); Apache-2.0 (repositorio)"),
        "2025-12-08", "paper",
        b("repository README: launched on Sep 25, 2024 (https://github.com/teorth/equational_theories)",
          "README del repositorio: iniciado el 25 de sep de 2024 (https://github.com/teorth/equational_theories)")),
    src("pfr", "teorth/pfr (README)", "https://github.com/teorth/pfr", "PFR formalization project", "Apache-2.0",
        b("not stated", "no se indica"), "repository"),
    src("pfr_paper", "Gowers, Green, Manners and Tao, On a conjecture of Marton (arXiv:2311.05762)",
        "https://arxiv.org/abs/2311.05762", "W. T. Gowers, Ben Green, Freddie Manners, Terence Tao",
        b("not stated (cited, not quoted)", "no se indica (citado, no citado textualmente)"),
        "2023-11-09", "paper"),
    src("comparator_contrib", "leanprover/comparator: contributors (GitHub)", "https://github.com/leanprover/comparator/graphs/contributors",
        "GitHub", b("not stated (counts read with gh api)", "no se indica (conteos leídos con gh api)"),
        b("not stated", "no se indica"), "repository page",
        b("gh api repos/leanprover/comparator/contributors: hargoniX (Henrik Böving) 70 commits, the next 23",
          "gh api repos/leanprover/comparator/contributors: hargoniX (Henrik Böving) 70 commits, el siguiente 23")),
    src("nanoda", "ammkrn/nanoda_lib", "https://github.com/ammkrn/nanoda_lib", "Chris Bailey (per Lean's LICENSES)",
        "Apache-2.0", b("not stated", "no se indica"), "repository"),
    src("comparator", "leanprover/comparator (archived)", "https://github.com/leanprover/comparator", "Lean FRO",
        "Apache-2.0", b("not stated", "no se indica"), "repository",
        b("README: merged into core as of Lean v4.35.0 as lake comparator",
          "README: integrado al núcleo desde Lean v4.35.0 como lake comparator")),
    src("lean4checker", "leanprover/lean4checker (archived)", "https://github.com/leanprover/lean4checker", "Kim Morrison",
        "Apache-2.0", b("not stated", "no se indica"), "repository",
        b("README: now distributed as leanchecker with every Lean toolchain from v4.28.0",
          "README: ahora se distribuye como leanchecker en cada cadena de herramientas de Lean desde la v4.28.0")),
    src("fermat_scan", "Diophanti Alexandrini Arithmeticorum libri sex (Toulouse, 1670), Internet Archive scan",
        "https://archive.org/details/bub_gb_yx9VIgeaCEYC", "National Central Library of Rome copy (Internet Archive)",
        b("public domain (1670 text)", "dominio público (texto de 1670)"), "1670", "scan"),
    src("doi_wiles", "Wiles, Modular Elliptic Curves and Fermat's Last Theorem, Annals of Mathematics (1995)",
        "https://doi.org/10.2307/2118559", "Andrew Wiles",
        b("publisher's terms (cited, not quoted)", "términos editoriales (citado, no citado textualmente)"), "1995-05", "paper"),
    src("doi_tw", "Taylor and Wiles, Ring-Theoretic Properties of Certain Hecke Algebras, Annals of Mathematics (1995)",
        "https://doi.org/10.2307/2118560", "Richard Taylor, Andrew Wiles",
        b("publisher's terms (cited, not quoted)", "términos editoriales (citado, no citado textualmente)"), "1995-05", "paper"),
    src("doi_ribet", "Ribet, On modular representations of Gal(Q̄/Q) arising from modular forms, Inventiones Mathematicae (1990)",
        "https://doi.org/10.1007/BF01231195", "Kenneth A. Ribet",
        b("publisher's terms (cited, not quoted)", "términos editoriales (citado, no citado textualmente)"), "1990-12", "paper",
        b("its Crossref reference list cites Frey 1986 (Ann. Univ. Sarav. 1, 1–40), which has no DOI",
          "su lista de referencias en Crossref cita a Frey 1986 (Ann. Univ. Sarav. 1, 1–40), que no tiene DOI")),
    src("doi_serre", "Serre, Sur les représentations modulaires de degré 2 de Gal(Q̄/Q), Duke Mathematical Journal (1987)",
        "https://doi.org/10.1215/S0012-7094-87-05413-5", "Jean-Pierre Serre",
        b("publisher's terms (cited, not quoted)", "términos editoriales (citado, no citado textualmente)"), "1987", "paper"),
    src("doi_ddt", "Darmon, Diamond and Taylor, Fermat's Last Theorem, Current Developments in Mathematics (1995)",
        "https://doi.org/10.4310/CDM.1995.v1995.n1.a1", "Henri Darmon, Fred Diamond, Richard Taylor",
        b("publisher's terms (cited, not quoted)", "términos editoriales (citado, no citado textualmente)"), "1995", "paper"),
    src("doi_bcdt", "Breuil, Conrad, Diamond and Taylor, On the modularity of elliptic curves over Q, J. Amer. Math. Soc. (2001)",
        "https://doi.org/10.1090/S0894-0347-01-00370-8", "Christophe Breuil, Brian Conrad, Fred Diamond, Richard Taylor",
        b("publisher's terms (cited, not quoted)", "términos editoriales (citado, no citado textualmente)"), "2001-05-15", "paper"),
    src("leanchecker_src", "Lean 4.36.0 toolchain: src/lean/LeanChecker.lean (read on this machine)",
        "https://github.com/leanprover/lean4/blob/master/src/lean/LeanChecker.lean", "Lean FRO and contributors",
        "Apache-2.0", b("not stated", "no se indica"), "repository file",
        b("the docstring quoted was read from the installed v4.36.0 toolchain",
          "la cadena de documentación citada se leyó de la cadena de herramientas v4.36.0 instalada")),
]

# Credit lines (licence ledger, 2026-11-29). The English text is the ledger's line; the Spanish keeps every name,
# the copyright string and the licence name unchanged.
CREDIT_LINES = {
    "flt": b("Proof data and Lean statement: Fermat's Last Theorem in Lean 4, Copyright 2026 Anthropic, PBC, Apache "
             "License 2.0 (github.com/anthropics/fermats-last-theorem); includes material from the Imperial College "
             "London FLT project, flt-regular and Mathlib (see its NOTICE).",
             "Datos de la demostración y enunciado en Lean: Fermat's Last Theorem in Lean 4, Copyright 2026 Anthropic, "
             "PBC, Apache License 2.0 (github.com/anthropics/fermats-last-theorem); incluye material del proyecto FLT de "
             "Imperial College London, de flt-regular y de Mathlib (ver su NOTICE)."),
    "formal_math": b("Lean formalization: anthropics/formal-math (zeta23, 3sum-apsp, eth, vp-vnp), Copyright 2026 "
                     "Anthropic, PBC, Apache License 2.0.",
                     "Formalización en Lean: anthropics/formal-math (zeta23, 3sum-apsp, eth, vp-vnp), Copyright 2026 "
                     "Anthropic, PBC, Apache License 2.0."),
    "lean": b("Lean 4 theorem prover (Lean FRO and contributors), Apache License 2.0.",
              "Demostrador de teoremas Lean 4 (Lean FRO y colaboradores), Apache License 2.0."),
    "leanchecker": b("lean4checker (Kim Morrison), Apache License 2.0; now leanchecker in Lean.",
                     "lean4checker (Kim Morrison), Apache License 2.0; ahora leanchecker dentro de Lean."),
    "nanoda": b("nanoda, an independent Lean 4 type checker by Chris Bailey (github.com/ammkrn/nanoda_lib), Apache License 2.0.",
                "nanoda, un verificador de tipos independiente para Lean 4, de Chris Bailey (github.com/ammkrn/nanoda_lib), "
                "Apache License 2.0."),
    "comparator": b("comparator (Lean FRO), Apache License 2.0; now lake comparator in Lean core.",
                    "comparator (Lean FRO), Apache License 2.0; ahora lake comparator en el núcleo de Lean."),
    "imperial": b("FLT project, Imperial College London, led by Kevin Buzzard; Apache License 2.0 "
                  "(github.com/ImperialCollegeLondon/FLT).",
                  "Proyecto FLT, Imperial College London, dirigido por Kevin Buzzard; Apache License 2.0 "
                  "(github.com/ImperialCollegeLondon/FLT)."),
    "mathlib": b("Mathlib, the Lean mathematical library (the Mathlib authors), Apache License 2.0.",
                 "Mathlib, la biblioteca matemática de Lean (los autores de Mathlib), Apache License 2.0."),
    "etp": b("Equational Theories Project (Contributors of the Equational Theories Project), data from "
             "github.com/teorth/equational_theories, Apache License 2.0; paper arXiv:2512.07087 (CC BY 4.0).",
             "Equational Theories Project (Contributors of the Equational Theories Project), datos de "
             "github.com/teorth/equational_theories, Apache License 2.0; artículo arXiv:2512.07087 (CC BY 4.0)."),
    "pfr": b("PFR formalization project (github.com/teorth/pfr), Apache License 2.0.",
             "Proyecto de formalización PFR (github.com/teorth/pfr), Apache License 2.0."),
    "site_lean": b("Toy files, Lean runs and drawing: informatico.ai, with Lean 4.36.0 (Lean FRO and contributors, "
                   "Apache License 2.0).",
                   "Archivos de juguete, corridas de Lean y dibujo: informatico.ai, con Lean 4.36.0 (Lean FRO y "
                   "colaboradores, Apache License 2.0)."),
}
NOTICE_NOTE = b("Its NOTICE credits the Imperial College London FLT project (Kevin Buzzard, Andrew Yang, Matthew Jasper, "
                "Salvatore Mercuri, Javier López-Contreras and the others it names), flt-regular and Mathlib.",
                "Su NOTICE da crédito al proyecto FLT de Imperial College London (Kevin Buzzard, Andrew Yang, Matthew "
                "Jasper, Salvatore Mercuri, Javier López-Contreras y las demás personas que nombra), a flt-regular y a "
                "Mathlib.")
CHANGED = b("Changed by informatico.ai: the numbers are redrawn on one scale; nothing in the files was altered.",
            "Cambios de informatico.ai: los números se redibujan en una sola escala; no se alteró nada de los archivos.")

# ------------------------------------------------------------------ "Who this page stands on"
# Each entry: group, name (as printed), one plain line, licence (or ""), sources.
CREDITS = [
    # The mathematics
    {"id": "fermat", "group": "math", "name": b("Pierre de Fermat (a note printed under his name)", "Pierre de Fermat (una nota impresa con su nombre)"),
     "line": b("A note printed in 1670 under his name says no cube splits into two cubes, nor any higher power into two "
               "like powers, and that the margin was too small for his proof. The note is usually dated around 1637; "
               "the printed note carries no date.",
               "Una nota impresa en 1670 con su nombre dice que ningún cubo se divide en dos cubos, ni ninguna potencia "
               "mayor en dos potencias del mismo grado, y que el margen era demasiado pequeño para su demostración. La nota suele "
               "fecharse hacia 1637; la nota impresa no trae fecha."),
     "licence": b("public domain (1670 text)", "dominio público (texto de 1670)"), "sources": ["fermat_scan", "flt_post"]},
    {"id": "frey", "group": "math", "name": "Gerhard Frey",
     "line": b("Proposed an elliptic curve linking Fermat's equation to modularity (1986, named in the Fermat repository).",
               "Propuso una curva elíptica que vincula la ecuación de Fermat con la modularidad (1986, nombrado en el repositorio de Fermat)."),
     "licence": "", "sources": ["flt_repo"]},
    {"id": "serre", "group": "math", "name": "Jean-Pierre Serre",
     "line": b("Stated conjectures on mod-p Galois representations that linked such curves to modular forms (1987).",
               "Planteó conjeturas sobre representaciones de Galois mod p que vincularon esas curvas con las formas modulares (1987)."),
     "licence": "", "sources": ["doi_serre", "flt_repo"]},
    {"id": "ribet", "group": "math", "name": "Kenneth A. Ribet",
     "line": b("Showed that, if the Frey curve were modular, its symmetries would come from forms at a level where none "
               "exist (1990). The result is conditional on modularity.",
               "Demostró que, si la curva de Frey fuera modular, sus simetrías vendrían de formas en un nivel donde no "
               "existe ninguna (1990). El resultado depende de la modularidad."),
     "licence": "", "sources": ["doi_ribet", "flt_repo"]},
    {"id": "wiles", "group": "math", "name": b("Andrew Wiles; Richard Taylor and Andrew Wiles", "Andrew Wiles; Richard Taylor y Andrew Wiles"),
     "line": b("Wiles showed that semistable elliptic curves over the rationals are modular, completing the argument; "
               "Taylor and Wiles supplied the Hecke-algebra step his paper needed (both 1995).",
               "Wiles demostró que las curvas elípticas semiestables sobre los racionales son modulares, lo que completó "
               "la demostración; Taylor y Wiles demostraron el paso del álgebra de Hecke que su artículo necesitaba "
               "(ambos de 1995)."),
     "licence": "", "sources": ["doi_wiles", "doi_tw"]},
    {"id": "ddt", "group": "math", "name": "Henri Darmon, Fred Diamond, Richard Taylor",
     "line": b("Wrote the long exposition that the Lean proof largely follows. The repository marks these authors "
               "\"not-contacted\": they did not review the formalization.",
               "Escribieron la exposición larga que la demostración en Lean sigue en gran parte. El repositorio marca a "
               "estos autores como \"not-contacted\": no revisaron la formalización."),
     "licence": "", "sources": ["doi_ddt", "flt_repo"]},
    {"id": "bcdt", "group": "math", "name": "Christophe Breuil, Brian Conrad, Fred Diamond, Richard Taylor",
     "line": b("Completed the proof that every elliptic curve over the rationals is modular (2001); Fermat's theorem "
               "needed only the semistable part.",
               "Completaron la demostración de que toda curva elíptica sobre los racionales es modular (2001); el teorema "
               "de Fermat solo necesitaba la parte semiestable."),
     "licence": "", "sources": ["doi_bcdt"]},
    # The formal library and its tools
    {"id": "lean", "group": "formal", "name": b("Lean and the Lean FRO (Leonardo de Moura, Sebastian Ullrich)", "Lean y el Lean FRO (Leonardo de Moura, Sebastian Ullrich)"),
     "line": b("De Moura created Lean in 2013. The Lean FRO, a non-profit formed in July 2023 and co-founded by de Moura "
               "and Ullrich, develops it.",
               "De Moura creó Lean en 2013. El Lean FRO, una organización sin fines de lucro formada en julio de 2023 y "
               "cofundada por de Moura y Ullrich, lo desarrolla."),
     "licence": "Apache-2.0", "sources": ["lean_fro", "lean_licenses"]},
    {"id": "mathlib", "group": "formal", "name": b("Mathlib, its contributors and its maintainers", "Mathlib, sus colaboradores y sus mantenedores"),
     "line": b("The shared library of mathematics in Lean that the Fermat proof is built on. Its stats page listed 772 "
               "contributors on 2026-11-29.",
               "La biblioteca compartida de matemáticas en Lean sobre la que se construye la demostración de Fermat. Su "
               "página de estadísticas mostraba 772 colaboradores el 2026-11-29."),
     "licence": "Apache-2.0", "sources": ["mathlib_stats", "mathlib_maint", "flt_repo"]},
    {"id": "imperial", "group": "formal", "name": b("The Imperial College London FLT project", "El proyecto FLT de Imperial College London"),
     "line": b("Kevin Buzzard leads it; Richard Taylor planned its route. Its README calls it ongoing. The Anthropic "
               "NOTICE credits Kevin Buzzard, Andrew Yang, Matthew Jasper, Salvatore Mercuri, Javier López-Contreras, "
               "Madison Crim, Yaël Dillies, David Ledvinka, Ruben Van de Velde, the other authors it names and the FLT "
               "project contributors.",
               "Lo dirige Kevin Buzzard; Richard Taylor planeó su ruta. Su README dice que sigue en curso. El NOTICE de "
               "Anthropic da crédito a Kevin Buzzard, Andrew Yang, Matthew Jasper, Salvatore Mercuri, Javier "
               "López-Contreras, Madison Crim, Yaël Dillies, David Ledvinka, Ruben Van de Velde, a las demás personas que "
               "nombra y a quienes colaboran en el proyecto FLT."),
     "licence": "Apache-2.0", "sources": ["imperial", "flt_repo"]},
    {"id": "flt_regular", "group": "formal", "name": "flt-regular (Alex Best, Christopher Birkbeck, Riccardo Brasca, "
                                                    "Eric Rodriguez Boidi, Ruben Van de Velde, Andrew Yang)",
     "line": b("Formalized Fermat's Last Theorem for regular primes, including Kummer's lemma; the Lean proof uses it for "
               "exponents 7, 11 and 13.",
               "Formalizaron el Último Teorema de Fermat para primos regulares, incluido el lema de Kummer; la "
               "demostración en Lean lo usa para los exponentes 7, 11 y 13."),
     "licence": "Apache-2.0", "sources": ["flt_regular", "flt_repo"]},
    {"id": "nanoda", "group": "formal", "name": "nanoda (Chris Bailey)",
     "line": b("An independent Lean kernel written in Rust; the Fermat README says it checked 1,052,234 declarations.",
               "Un núcleo de Lean independiente escrito en Rust; el README de Fermat dice que verificó 1,052,234 declaraciones."),
     "licence": "Apache-2.0", "sources": ["nanoda", "lean_licenses", "flt_repo"]},
    {"id": "comparator", "group": "formal", "name": "comparator (Lean FRO; Henrik Böving)",
     "line": b("Compares the checked statement with a sealed copy; it is now lake comparator in Lean itself. Its GitHub "
               "contributor list puts Henrik Böving first, with 70 commits (read 2026-11-29).",
               "Compara el enunciado demostrado con una copia sellada; ahora es lake comparator dentro de Lean. Su lista "
               "de colaboradores en GitHub pone primero a Henrik Böving, con 70 commits (leída el 2026-11-29)."),
     "licence": "Apache-2.0", "sources": ["comparator", "comparator_contrib"]},
    {"id": "leanchecker", "group": "formal", "name": b("lean4checker, now leanchecker (Kim Morrison)", "lean4checker, ahora leanchecker (Kim Morrison)"),
     "line": b("Replays a compiled module through Lean's kernel; this page ran it on its toy chain (figure 7).",
               "Vuelve a pasar un módulo compilado por el núcleo de Lean; esta página lo corrió sobre su cadena de "
               "juguete (figura 7)."),
     "licence": "Apache-2.0", "sources": ["lean4checker", "leanchecker_src"]},
    {"id": "etp_pfr", "group": "formal", "name": b("The Equational Theories Project and the PFR formalization", "El Equational Theories Project y la formalización de PFR"),
     "line": b("Two human-led projects on the same tools: the first determined all 22,028,942 implication questions it studied, "
               "\"all validated\" in Lean; the second formalized the proof of Katalin Marton's Polynomial "
               "Freiman-Ruzsa conjecture by W. T. Gowers, Ben Green, Freddie Manners and Terence Tao.",
               "Dos proyectos dirigidos por personas con las mismas herramientas: el primero determinó las 22,028,942 "
               "preguntas de implicación que estudió, todas validadas en Lean; el segundo formalizó la demostración de la conjetura "
               "polinomial de Freiman-Ruzsa de Katalin Marton, obra de W. T. Gowers, Ben Green, Freddie Manners y "
               "Terence Tao."),
     "licence": "Apache-2.0", "sources": ["etp", "pfr", "pfr_paper"]},
    # 2026
    {"id": "anthropic", "group": "now", "name": "Anthropic, PBC",
     "line": b("Copyright holder of the Fermat and formal-math repositories (\"Copyright 2026 Anthropic, PBC\"). This "
               "site has no affiliation with Anthropic; its work is described here from its own pages.",
               "Titular de los derechos de los repositorios de Fermat y formal-math (\"Copyright 2026 Anthropic, PBC\"). "
               "Este sitio no tiene relación con Anthropic; su trabajo se describe aquí a partir de sus propias páginas."),
     "licence": "Apache-2.0", "sources": ["flt_repo", "fm_repo"]},
    {"id": "claude", "group": "now", "name": b("Claude (an AI model by Anthropic)", "Claude (un modelo de IA de Anthropic)"),
     "line": b("The Fermat README says the Lean sources were produced by AI agents building on human-written "
               "open-source Lean. Anthropic's post says Tianyi Peng gave occasional high-level instructions.",
               "El README de Fermat dice que las fuentes de Lean las produjeron agentes de IA sobre Lean de código abierto "
               "escrito por personas. La publicación de Anthropic dice que Tianyi Peng dio instrucciones generales "
               "ocasionales."),
     "licence": "", "sources": ["flt_repo", "flt_post"]},
    {"id": "buzzard", "group": "now", "name": "Kevin Buzzard",
     "line": b("Anthropic's post thanks him \"for reviewing the proof\"; the Xena Project post of the same day says "
               "the code was compiled and comparator run, and that it checks out.",
               "La publicación de Anthropic le agradece haber revisado la demostración; la entrada del blog Xena Project "
               "del mismo día dice que se compiló el código y se corrió comparator, y que todo cuadra."),
     "licence": "", "sources": ["flt_post", "xena_flt"]},
    {"id": "rh_people", "group": "now", "name": b("Levent Alpöge; the Lean FRO and the Mathlib Initiative; Andrew Sutherland", "Levent Alpöge; el Lean FRO y la Mathlib Initiative; Andrew Sutherland"),
     "line": b("Alpöge released a Lean proof of the Riemann Hypothesis on his personal site, \"working with Claude\"; "
               "Anthropic's August post calls him one of \"Anthropic's own mathematicians\". A joint statement by the Lean "
               "FRO and the Mathlib Initiative says the Lean and Mathlib communities rallied to verify it; Sutherland's "
               "MIT page records every check.",
               "Alpöge publicó en su sitio personal una demostración en Lean de la hipótesis de Riemann, trabajando con "
               "Claude; la publicación de Anthropic de agosto lo llama uno de \"Anthropic's own mathematicians\". Una "
               "declaración conjunta del Lean FRO y la Mathlib Initiative dice que las comunidades de Lean y Mathlib se "
               "unieron para verificarla; la página del MIT de Sutherland registra cada verificación."),
     "licence": "", "sources": ["alpoge_note", "zeta_post", "rh_statement", "grh_checks"]},
    {"id": "breitner", "group": "now", "name": "Joachim Breitner (Lean FRO)",
     "line": b("Supervised the work, done by Claude, that built the con-leche kernel and formalized its consistency "
               "argument in Lean, per Leonardo de Moura's post.",
               "Supervisó el trabajo, hecho por Claude, que construyó el núcleo con-leche y formalizó su argumento de "
               "consistencia en Lean, según la publicación de Leonardo de Moura."),
     "licence": "", "sources": ["demoura_kernels"]},
    # Human authors of AI-credited papers (exact credit wording)
    {"id": "alpoge_furman", "group": "papers", "name": b("Levent Alpöge and Ralph Furman (arXiv:2608.13637)", "Levent Alpöge y Ralph Furman (arXiv:2608.13637)"),
     "line": b("Their arXiv listing says: \"Proof discovered autonomously by Claude (Anthropic); verified and "
               "communicated by the listed authors.\"",
               "Su ficha en arXiv dice (en inglés): \"Proof discovered autonomously by Claude (Anthropic); verified and "
               "communicated by the listed authors.\""),
     "licence": "arXiv non-exclusive license 1.0", "sources": ["arxiv_zeta"]},
    {"id": "alman_vw", "group": "papers", "name": b("Josh Alman and Virginia Vassilevska Williams (arXiv:2610.06783)", "Josh Alman y Virginia Vassilevska Williams (arXiv:2610.06783)"),
     "line": b("Their paper says \"Claude, an AI model developed by Anthropic, discovered the algorithm\" and \"The "
               "authors take full responsibility for this paper.\"",
               "Su artículo dice (en inglés) \"Claude, an AI model developed by Anthropic, discovered the algorithm\" y "
               "\"The authors take full responsibility for this paper.\""),
     "licence": "CC BY 4.0", "sources": ["arxiv_3sum"]},
    {"id": "eth_vpvnp", "group": "papers", "name": b("eth and vp-vnp: no human author", "eth y vp-vnp: sin autor humano"),
     "line": b("Both papers are credited to \"Claude (Anthropic)\"; each README says the result \"was discovered by an "
               "internal research Claude model\".",
               "Ambos artículos se atribuyen a \"Claude (Anthropic)\"; cada README dice que el resultado lo descubrió un "
               "modelo interno de investigación de Claude."),
     "licence": "Apache-2.0", "sources": ["fm_eth", "fm_vpvnp"]},
]
CREDIT_GROUPS = [
    ("math", b("The mathematics", "Las matemáticas")),
    ("formal", b("The formal library and the checkers", "La biblioteca formal y los verificadores")),
    ("now", b("The 2026 machine-checked proofs", "Las demostraciones verificadas por máquina de 2026")),
    ("papers", b("Human authors of the AI-credited papers, in their own credit lines",
                 "Autores humanos de los artículos atribuidos a IA, con sus propias líneas de crédito")),
]

# ------------------------------------------------------------------ timeline (oldest first, as the ledger recommends)
TIMELINE = [
    {"id": "zeta23", "date": "2026-08-10", "kind": "claim", "drawn": True,
     "title": b("Zeta zeros: critical-line lower bound raised to 67.2%", "Ceros de zeta: la cota en la línea crítica sube a 67.2%"),
     "where": "https://www.anthropic.com/research/riemann-zeta", "where_label": "anthropic.com/research/riemann-zeta",
     "line": b("Anthropic's post says Claude raised a lower bound on the share of zeta zeros on the critical line from "
               "41.6% to 67.2%; the paper (arXiv:2608.13637) says its two human authors verified the proof.",
               "La publicación de Anthropic dice que Claude subió una cota inferior de la proporción de ceros de zeta en "
               "la línea crítica de 41.6% a 67.2%; el artículo (arXiv:2608.13637) dice que sus dos autores humanos "
               "verificaron la demostración."),
     "careful": b("This is not a proof of the Riemann Hypothesis: the post says no one has yet proved or disproved it. "
                  "The Lean files record review as author-verified, with journal peer review pending.",
                  "Esto no es una demostración de la hipótesis de Riemann: la publicación dice que nadie la ha demostrado "
                  "ni refutado. Los archivos de Lean registran la revisión como verificada por los autores, con la "
                  "revisión por pares de una revista pendiente."),
     "sources": ["zeta_post", "arxiv_zeta", "fm_zeta23"]},
    {"id": "lean4331", "date": "2026-08-21", "kind": "toolfix", "drawn": True,
     "title": b("Lean 4.33.1 fixes kernel and runtime bugs", "Lean 4.33.1 corrige errores del núcleo y del runtime"),
     "where": "https://lean-lang.org/doc/reference/latest/releases/v4.33.1/", "where_label": "lean-lang.org release notes",
     "line": b("The release notes say one bug could have been extended into a proof of False, and that one bogus proof "
               "was also accepted by nanoda, a second kernel.",
               "Las notas de la versión dicen que un error podía extenderse hasta una demostración de False, y que una "
               "demostración falsa también la aceptó nanoda, un segundo núcleo."),
     "careful": b("A second kernel is not automatically independent: here two checkers shared one blind spot, which is "
                  "why the 2026 proofs were run through several.",
                  "Un segundo núcleo no es automáticamente independiente: aquí dos verificadores compartieron un punto "
                  "ciego, y por eso las demostraciones de 2026 pasaron por varios."),
     "sources": ["lean_4331"]},
    {"id": "flt", "date": "2026-09-04", "kind": "claim", "drawn": True,
     "title": b("Fermat's Last Theorem formalized in Lean", "El Último Teorema de Fermat, formalizado en Lean"),
     "where": "https://github.com/anthropics/fermats-last-theorem", "where_label": "github.com/anthropics/fermats-last-theorem",
     "line": b("Anthropic's repository says its Lean proof built in full and passed comparator and the nanoda kernel; "
               "its post (anthropic.com/research/formalizing-fermats-last-theorem) says Claude worked largely "
               "autonomously over 11 days.",
               "El repositorio de Anthropic dice que su demostración en Lean compiló completa y pasó comparator y el "
               "núcleo nanoda; su publicación (anthropic.com/research/formalizing-fermats-last-theorem) dice que Claude "
               "trabajó de forma en gran parte autónoma durante 11 días."),
     "careful": b("The post says the proof follows a simplified version of Wiles's proof; the mathematics is from the "
                  "1990s. The repository's metadata lists its review as self-assessed, with no reviewers.",
                  "La publicación dice que la demostración sigue una versión simplificada de la de Wiles; las matemáticas "
                  "son de los años noventa. Los metadatos del repositorio registran su revisión como autoevaluada, sin "
                  "revisores."),
     "sources": ["flt_repo", "flt_post"]},
    {"id": "xena_flt", "date": "2026-09-04", "kind": "check", "drawn": True, "checks": "flt",
     "title": b("The Xena Project blog re-runs the check", "El blog Xena Project vuelve a correr la verificación"),
     "where": "https://xenaproject.wordpress.com/2026/09/04/flt-anthropic-has-beaten-me-to-it/",
     "where_label": "xenaproject.wordpress.com",
     "quote": "I’ve compiled the code base and run comparator on it — it checks out.",
     "line": b("The post's author, who leads a human Fermat formalization, writes that the build was compiled and "
               "comparator run on it.",
               "El autor de la entrada, que dirige una formalización humana de Fermat, escribe que se compiló el código y "
               "se corrió comparator sobre él."),
     "careful": b("The same post also says that, mathematically, this work tells us essentially nothing; read the post "
                  "in full, with its reasons, before quoting either line.",
                  "La misma entrada también dice que, en lo matemático, este trabajo casi no nos dice nada; lee la entrada "
                  "completa, con sus razones, antes de citar cualquiera de las dos frases."),
     "sources": ["xena_flt"]},
    {"id": "apsp", "date": "2026-10-05", "kind": "claim", "drawn": False,
     "title": b("3SUM and APSP: faster than the old limits", "3SUM y APSP: más rápido que los límites de antes"),
     "where": "https://arxiv.org/abs/2610.06783", "where_label": "arxiv.org/abs/2610.06783",
     "line": b("Josh Alman and Virginia Vassilevska Williams posted a paper whose text says Claude discovered the "
               "algorithm; Anthropic's formal-math repository holds a Lean formalization of its main results.",
               "Josh Alman y Virginia Vassilevska Williams publicaron un artículo cuyo texto dice que Claude descubrió el "
               "algoritmo; el repositorio formal-math de Anthropic tiene una formalización en Lean de sus resultados "
               "principales."),
     "careful": b("Two exponents circulate: O(n^2.9995) in the arXiv abstract and O(n^2.99942) in the repository "
                  "README. No referee is recorded.",
                  "Circulan dos exponentes: O(n^2.9995) en el resumen de arXiv y O(n^2.99942) en el README del "
                  "repositorio. No hay registro de un árbitro."),
     "sources": ["arxiv_3sum", "fm_3sum", "fm_repo"]},
    {"id": "kernels", "date": "2026-10-15", "kind": "toolfix", "drawn": True,
     "title": b("Lean ships additional verified kernels", "Lean incluye núcleos verificados adicionales"),
     "where": "https://leodemoura.github.io/blog/2026-10-15-lean-now-ships-with-verified-kernels",
     "where_label": "leodemoura.github.io",
     "line": b("Leonardo de Moura writes that Lean v4.35.0 ships with lake check, and Lean now ships four additional "
               "kernels (nanoda, lean4lean, con-leche, con-ron); lake check --paranoid runs all four plus a hardened "
               "official kernel. De Moura reports that Claude implemented con-leche with a consistency argument relative "
               "to set theory, and con-ron is its Rust translation checked against it with Aeneas.",
               "Leonardo de Moura escribe que Lean v4.35.0 incluye lake check, y que Lean ya trae cuatro núcleos "
               "adicionales (nanoda, lean4lean, con-leche y con-ron); lake check --paranoid corre los cuatro más una "
               "compilación endurecida del núcleo oficial. Claude implementó y demostró consistente con-leche (respecto "
               "a teoría de conjuntos); con-ron es su traducción a Rust comprobada contra él con Aeneas."),
     "careful": b("He writes that con-leche \"is not bulletproof\": bugs in the compiler and runtime used to build it "
                  "remain possible.",
                  "Él escribe que con-leche no es infalible: siguen siendo posibles errores en el compilador y el runtime "
                  "con que se construye."),
     "sources": ["demoura_kernels"]},
    {"id": "eth_openai", "date": "2026-10-26", "kind": "claim", "drawn": True,
     "title": b("ETH claimed false (OpenAI)", "ETH, declarada falsa (OpenAI)"),
     "where": "https://github.com/openai/math/blob/main/history.md", "where_label": "github.com/openai/math, history.md",
     "line": b("OpenAI's math repository posted a paper claiming the Exponential Time Hypothesis is false, and says a "
               "working group led by Russell Impagliazzo, Ramamohan Paturi and Ryan Williams will examine it.",
               "El repositorio de matemáticas de OpenAI publicó un artículo que afirma que la hipótesis del tiempo "
               "exponencial es falsa, y dice que un grupo de trabajo encabezado por Russell Impagliazzo, Ramamohan Paturi "
               "y Ryan Williams lo va a examinar."),
     "careful": b("No report from that working group is recorded in history.md as of 2026-11-29. Two labs reaching the "
                  "same claim is not two human checks.",
                  "Al 2026-11-29 no figura ningún informe de ese grupo en history.md. Que dos laboratorios lleguen a "
                  "la misma afirmación no equivale a dos revisiones humanas."),
     "sources": ["oai_history"]},
    {"id": "eth_anthropic", "date": "2026-10-27", "kind": "claim", "drawn": True,
     "title": b("ETH claimed false (Anthropic)", "ETH, declarada falsa (Anthropic)"),
     "where": f"{FM}/eth", "where_label": "github.com/anthropics/formal-math, eth",
     "line": b("Anthropic's formal-math repository added a paper and a Lean proof of a 2^o(n) algorithm for 3-SAT, which "
               "refutes ETH; the README says an internal research Claude model discovered the result.",
               "El repositorio formal-math de Anthropic agregó un artículo y una demostración en Lean de un algoritmo "
               "2^o(n) para 3-SAT, que refuta ETH; el README dice que el resultado lo descubrió un modelo interno de "
               "investigación de Claude."),
     "careful": b("The README calls the result purely asymptotic: it says nothing about solving formulas in practice. "
                  "The paper says no person is known to have checked the Lean development.",
                  "El README dice que el resultado es puramente asintótico: no dice nada sobre resolver fórmulas en la "
                  "práctica. El artículo dice que no se sabe de ninguna persona que haya revisado el desarrollo en Lean."),
     "sources": ["fm_eth"]},
    {"id": "rh_claim", "date": "2026-11-20", "kind": "claim", "drawn": True,
     "title": b("A Lean proof of the Riemann Hypothesis is released", "Se publica una demostración en Lean de la hipótesis de Riemann"),
     "where": "https://alpo.ge/remark.pdf", "where_label": "alpo.ge/remark.pdf",
     "quote": "I believe I have, working with Claude, discovered a proof",
     "line": b("Levent Alpöge released a note on his own site, with a Lean library for the Riemann Hypothesis and GRH "
               "for Dirichlet L-functions.",
               "Levent Alpöge publicó una nota en su propio sitio, con una biblioteca de Lean para la hipótesis de "
               "Riemann y la GRH para funciones L de Dirichlet."),
     "careful": b("The note calls the argument incredibly long at the moment and presents only Lean. It was released on "
                  "his personal site. Anthropic's August post calls him one of \"Anthropic's own mathematicians\", and his "
                  "own site names Anthropic. General L-functions were not among the statements checked.",
                  "La nota dice que, por ahora, el argumento es larguísimo, y presenta solo Lean. Se publicó en su sitio "
                  "personal. La publicación de Anthropic de agosto lo llama uno de \"Anthropic's own mathematicians\", y su "
                  "propio sitio nombra a Anthropic. Las funciones L generales no estuvieron entre los enunciados "
                  "verificados."),
     "sources": ["alpoge_note", "grh_checks", "zeta_post", "alpoge_site"]},
    {"id": "rh_check", "date": "2026-11-21", "kind": "check", "drawn": True, "checks": "rh_claim",
     "title": b("Lean FRO and Mathlib: joint statement", "Lean FRO y Mathlib: declaración conjunta"),
     "where": "https://leanprover-community.github.io/blog/posts/riemann-hypothesis/",
     "where_label": "leanprover-community.github.io/blog",
     "quote": "We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct",
     "line": b("The statement says the four criteria of a Xena Project post are all satisfied: the statement, the "
               "build, the match of statements, and the proof checked by several independent checkers.",
               "La declaración dice que se cumplen los cuatro criterios de una entrada del blog Xena Project: el "
               "enunciado, la compilación, la coincidencia de enunciados y la demostración revisada por varios "
               "verificadores independientes."),
     "careful": b("It says the Lean and Mathlib communities rallied to verify the proof, and: \"We hereby certify that "
                  "both the statement and the proof … are correct.\" It looks forward to work that will help explain the "
                  "new ideas; no source read here says mathematicians already understand the argument.",
                  "Dice que las comunidades de Lean y Mathlib se unieron para verificar la demostración, y (en inglés): "
                  "\"We hereby certify that both the statement and the proof … are correct.\" Espera el trabajo que ayude "
                  "a explicar las ideas nuevas; ninguna fuente leída aquí dice que los matemáticos ya entiendan el "
                  "argumento."),
     "sources": ["rh_statement"]},
    {"id": "vpvnp", "date": "2026-11-23", "kind": "claim", "drawn": True,
     "title": b("VP ≠ VNP claimed", "Se afirma que VP ≠ VNP"),
     "where": f"{FM}/vp-vnp", "where_label": "github.com/anthropics/formal-math, vp-vnp",
     "line": b("Anthropic's formal-math repository added a paper and a Lean proof claiming VP ≠ VNP; the README says "
               "both were written by AI models.",
               "El repositorio formal-math de Anthropic agregó un artículo y una demostración en Lean que afirman VP ≠ "
               "VNP; el README dice que ambos los escribieron modelos de IA."),
     "careful": b("The README says no human mathematician has checked the proof, and that this does not settle P vs NP. "
                  "OpenAI's history.md also lists \"VP and VNP are different\" on November 23; two labs reaching the "
                  "same claim is not a human check.",
                  "El README dice que ningún matemático humano ha revisado la demostración, y que esto no resuelve P "
                  "contra NP. history.md de OpenAI también lista \"VP and VNP are different\" el 23 de noviembre; que "
                  "dos laboratorios lleguen a la misma afirmación no equivale a una revisión humana."),
     "sources": ["fm_vpvnp", "oai_history"]},
    {"id": "rh_mit", "date": "2026-11-27", "kind": "check", "drawn": True, "checks": "rh_claim",
     "title": b("MIT page lists every checker that accepted", "Una página del MIT enumera cada verificador que aceptó"),
     "where": "https://math.mit.edu/~drew/grh/", "where_label": "math.mit.edu/~drew/grh",
     "line": b("Andrew Sutherland's page (\"checks run with Claude Code\", last updated 2026-11-27) lists the checkers "
               "that accepted the export, among them leanchecker, nanoda, con-leche, con-ron and lake comparator.",
               "La página de Andrew Sutherland (\"checks run with Claude Code\", actualizada por última vez el "
               "2026-11-27) enumera los verificadores que aceptaron la exportación, entre ellos leanchecker, nanoda, "
               "con-leche, con-ron y lake comparator."),
     "careful": b("The page says the checks rely on those kernels and on Mathlib's definitions being what they are "
                  "intended to be.",
                  "La página dice que las verificaciones dependen de esos núcleos y de que las definiciones de Mathlib "
                  "sean lo que se pretende que sean."),
     "sources": ["grh_checks"]},
]
RH = {"quote": "We have full confidence that Alpöge's proof of the Riemann Hypothesis is correct",
      "url": "https://leanprover-community.github.io/blog/posts/riemann-hypothesis/", "as_of": AS_OF,
      "date": "2026-11-21", "by": "Lean FRO and Mathlib Initiative"}

# ------------------------------------------------------------------ four criteria and the six moves
# Numbered in the order the page presents them (figure 3 first). "figure" is the figure whose heading or card
# carries the move's label; "also" lists a figure that tries the same move again (figure 7 runs a second checker on
# the toy chain). tests/test_m12_reading_proof.py fails if a label on the page disagrees with this list.
MOVES = [
    {"n": 1, "name": b("Knock out a lemma", "Quita un lema"), "figure": 3},
    {"n": 2, "name": b("Read the ingredient label", "Lee la etiqueta de ingredientes"), "figure": 3},
    {"n": 3, "name": b("Ask: is it what you meant?", "Pregunta: ¿es lo que querías?"), "figure": 4},
    {"n": 4, "name": b("Read the statement", "Lee el enunciado"), "figure": 5},
    {"n": 5, "name": b("Ask a second checker", "Pide un segundo verificador"), "figure": 6, "also": [7]},
    {"n": 6, "name": b("Seal the statement", "Sella el enunciado"), "figure": 6},
]
# Criterion 2 (the library compiles) has no move of its own on this page: it is drawn with no connector.
CRITERIA = [
    {"n": 1, "short": b("Right statement", "Enunciado correcto"), "statement": "The statement of the Riemann Hypothesis is correct.",
     "xena": "Does the Lean statement match the informal statement?", "moves": [3, 4],
     "plain": b("Is the Lean statement the theorem people mean?", "¿El enunciado en Lean es el teorema que se quiere decir?")},
    {"n": 2, "short": b("Library compiles", "La biblioteca compila"), "statement": "Alpöge’s library compiles correctly.",
     "xena": "does the code compile?", "moves": [],
     "plain": b("Does the whole library build without errors?", "¿Toda la biblioteca compila sin errores?")},
    {"n": 3, "short": b("Same statement checked", "Mismo enunciado revisado"), "statement": "The code proves the correct statement.",
     "xena": "does the code prove the theorem as stated?", "moves": [6],
     "plain": b("Does the compiled theorem match the sealed statement?", "¿Coincide el teorema compilado con el enunciado sellado?")},
    {"n": 4, "short": b("Proof object valid", "Objeto de demostración válido"), "statement": "The Lean proof is valid.",
     "xena": "does the code exploit a bug in Lean’s official kernel?", "moves": [2, 5],
     "plain": b("Do independent checkers accept the proof object?", "¿Verificadores independientes aceptan el objeto de demostración?")},
]

# ------------------------------------------------------------------ scale ruler (numbers only from files and posts)
SCALE = [
    {"id": "challenge", "value": 868, "unit": b("bytes", "bytes"),
     "label": b("the statement a reader checks (Challenge.lean)", "el enunciado que revisa una persona (Challenge.lean)"),
     "check": {"kind": "file_size", "file": "challenge"}, "source": "flt_repo"},
    {"id": "intree", "value": 218187, "unit": b("bytes", "bytes"),
     "label": b("the statement file inside the proof tree", "el archivo del enunciado dentro del árbol de la demostración"),
     "check": {"kind": "file_size", "file": "intree"}, "source": "flt_repo"},
    {"id": "theorems", "value": 29511, "unit": b("theorems", "teoremas"),
     "label": b("theorem pages in the documentation (README)", "páginas de teoremas en la documentación (README)"),
     "check": {"kind": "readme", "excerpt": "theorems", "text": "29,511"}, "source": "flt_repo"},
    {"id": "modules", "value": 60475, "unit": b("modules", "módulos"),
     "label": b("modules built (README)", "módulos compilados (README)"),
     "check": {"kind": "readme", "excerpt": "modules", "text": "60,475"}, "source": "flt_repo"},
    {"id": "declarations", "value": 1052234, "unit": b("declarations", "declaraciones"),
     "label": b("declarations checked by nanoda (README)", "declaraciones verificadas por nanoda (README)"),
     "check": {"kind": "readme", "excerpt": "nanoda", "text": "1052234"}, "source": "flt_repo"},
    {"id": "flt_lines", "value": 13000000, "display": b("13 million", "13 millones"), "unit": b("lines", "líneas"),
     "label": b("lines of Lean, as Anthropic's post states it (2026-09-04): \"13 million lines of Lean\"",
                "líneas de Lean, como lo dice la publicación de Anthropic (2026-09-04): \"13 million lines of Lean\""),
     "short": b("lines of Lean, as Anthropic's post states it", "líneas de Lean, como lo dice la publicación de Anthropic"),
     "check": {"kind": "cited", "quote": "13 million lines of Lean"}, "source": "flt_post"},
    {"id": "rh_lines", "value": 17374215, "unit": b("lines", "líneas"),
     "label": b("lines in all in the RH library, as Sutherland's page counts them (updated 2026-11-27), of which "
                "15,531,759 are code; the Lean FRO statement (2026-11-21) says \"17 million lines of code\"",
                "líneas en total de la biblioteca de RH, según el conteo de la página de Sutherland (actualizada el "
                "2026-11-27), de las cuales 15,531,759 son código; la declaración del Lean FRO (2026-11-21) dice "
                "\"17 million lines of code\""),
     "short": b("lines in all in the RH library, as Sutherland's page counts them",
                "líneas en total de la biblioteca de RH, según la página de Sutherland"),
     "check": {"kind": "cited", "quote": "17 million lines of code"}, "source": "grh_checks"},
]

# ------------------------------------------------------------------ trust card
TRUST_COLUMNS = [
    ("who", b("Who found it (the source's own words)", "Quién lo encontró (palabras de la fuente)")),
    ("lean", b("Lean-checked", "Verificado en Lean")),
    ("second", b("Second kernel", "Segundo núcleo")),
    ("compared", b("Statement compared", "Enunciado comparado")),
    ("human", b("Read by a human mathematician", "Leído por un matemático humano")),
    ("refereed", b("Refereed", "Arbitrado")),
]


def cell(value, en, es, source, also=None):
    """value: yes / no / not stated / partial. en/es: the quote or paraphrase of the primary page. also: more
    source ids the cell's text cites (each gets its own link)."""
    out = {"value": value, "text": b(en, es), "source": source}
    if also:
        out["also"] = list(also)
    return out


NS = ("not stated", "not stated in the sources read", "no se indica en las fuentes leídas")
TRUST = [
    {"id": "flt", "short": "Fermat", "label": b("Fermat's Last Theorem, Lean formalization (2026)", "Último Teorema de Fermat, formalización en Lean (2026)"),
     "cells": {
         "who": cell("quoted", "\"produced by AI agents building on human-written open-source Lean\" (README)",
                     "\"produced by AI agents building on human-written open-source Lean\" (README)", "flt_repo"),
         "lean": cell("yes", "README: all 60,475 modules built; axioms exactly the three standard ones",
                      "README: compilaron los 60,475 módulos; axiomas: exactamente los tres estándar", "flt_repo"),
         "second": cell("yes", "nanoda: \"Checked 1052234 declarations with no errors\" (README, built \"with four small patches of our own\", speed/progress only)",
                        "nanoda: \"Checked 1052234 declarations with no errors\" (README, compilado \"with four small patches of our own\", solo velocidad y progreso)", "flt_repo"),
         "compared": cell("yes", "comparator: \"Your solution is okay!\" (README)",
                          "comparator: \"Your solution is okay!\" (README)", "flt_repo"),
         "human": cell("partial", "Anthropic's post thanks Kevin Buzzard \"for reviewing the proof\"; his own post says he "
                       "compiled the code and ran comparator; formalization.yaml: review \"self-assessed\", reviewers []",
                       "La publicación de Anthropic agradece a Kevin Buzzard \"for reviewing the proof\"; su propia entrada "
                       "dice que compiló el código y corrió comparator; formalization.yaml: revisión \"self-assessed\", "
                       "sin revisores", "flt_post", also=["xena_flt"]),
         "refereed": cell("not stated", "not stated for the formalization; the mathematics appeared in the Annals of "
                          "Mathematics in 1995",
                          "no se indica para la formalización; las matemáticas se publicaron en Annals of Mathematics en 1995",
                          "doi_wiles"),
     }},
    {"id": "rh", "short": "RH", "label": b("Riemann Hypothesis and GRH for Dirichlet L-functions (2026)",
                            "Hipótesis de Riemann y GRH para funciones L de Dirichlet (2026)"),
     "cells": {
         "who": cell("quoted", "\"I believe I have, working with Claude, discovered a proof\" (Alpöge's note)",
                     "\"I believe I have, working with Claude, discovered a proof\" (nota de Alpöge)", "alpoge_note"),
         "lean": cell("yes", "checked by \"Lean's official kernel\" (joint statement)",
                      "revisada por el núcleo oficial de Lean (declaración conjunta)", "rh_statement"),
         "second": cell("yes", "con-leche, con-ron and third-party checkers (joint statement); nanoda and others "
                        "(Sutherland's page)",
                        "con-leche, con-ron y verificadores de terceros (declaración conjunta); nanoda y otros (página de "
                        "Sutherland)", "rh_statement"),
         "compared": cell("yes", "comparator and con-leche --compare matched Mathlib's statement (joint statement)",
                          "comparator y con-leche --compare coincidieron con el enunciado de Mathlib (declaración conjunta)",
                          "rh_statement"),
         "human": cell("not stated", "not stated: the statement looks forward to work that will \"help explain the new "
                       "ideas in this proof\"",
                       "no se indica: la declaración espera trabajo que ayude a explicar las ideas nuevas de esta "
                       "demostración", "rh_statement"),
         "refereed": cell("not stated", NS[1], NS[2], "rh_statement"),
     }},
    {"id": "zeta23", "short": "zeta23", "label": b("Two thirds of zeta zeros on the line (zeta23, 2026)",
                                "Dos tercios de los ceros de zeta en la línea (zeta23, 2026)"),
     "cells": {
         "who": cell("quoted", "\"Proof discovered autonomously by Claude (Anthropic)\" (arXiv listing)",
                     "\"Proof discovered autonomously by Claude (Anthropic)\" (ficha de arXiv)", "arxiv_zeta"),
         "lean": cell("yes", "passes \"the standard validation tool comparator\" (Anthropic post)",
                      "pasa \"the standard validation tool comparator\" (publicación de Anthropic)", "zeta_post"),
         "second": cell("yes", "\"Comparator + NanoDa kernel runs\" recorded (formalization.yaml)",
                        "\"Comparator + NanoDa kernel runs\" registradas (formalization.yaml)", "fm_zeta23"),
         "compared": cell("yes", "comparator (Anthropic post; formalization.yaml)",
                          "comparator (publicación de Anthropic; formalization.yaml)", "fm_zeta23"),
         "human": cell("yes", "\"verified and communicated by the listed authors\" (arXiv); the post says Brian Conrey "
                       "and Dan Goldston examined the paper",
                       "\"verified and communicated by the listed authors\" (arXiv); la publicación dice que Brian Conrey "
                       "y Dan Goldston examinaron el artículo", "arxiv_zeta"),
         "refereed": cell("no", "\"journal peer review is pending\" (formalization.yaml)",
                          "\"journal peer review is pending\" (formalization.yaml)", "fm_zeta23"),
     }},
    {"id": "apsp", "short": "3SUM", "label": b("Faster 3SUM and APSP (3sum-apsp, 2026)", "3SUM y APSP más rápidos (3sum-apsp, 2026)"),
     "cells": {
         "who": cell("quoted", "\"Claude, an AI model developed by Anthropic, discovered the algorithm\" (paper)",
                     "\"Claude, an AI model developed by Anthropic, discovered the algorithm\" (artículo)", "arxiv_3sum"),
         "lean": cell("yes", "\"Claude also verified this paper's main results using the Lean 4 proof assistant\" (paper)",
                      "\"Claude also verified this paper's main results using the Lean 4 proof assistant\" (artículo)",
                      "arxiv_3sum"),
         "second": cell("partial", "per the root README's CI rule (nanoda); the project README records no run",
                        "según la regla de CI del README raíz (nanoda); el README del proyecto no registra ninguna corrida",
                        "fm_repo"),
         "compared": cell("partial", "per the root README's CI rule (comparator); not run by the project's own script",
                          "según la regla de CI del README raíz (comparator); el script del propio proyecto no lo corre",
                          "fm_3sum"),
         "human": cell("yes", "\"The authors take full responsibility for this paper.\" (paper)",
                       "\"The authors take full responsibility for this paper.\" (artículo)", "arxiv_3sum"),
         "refereed": cell("not stated", "not stated (no journal reference on arXiv)",
                          "no se indica (sin referencia de revista en arXiv)", "arxiv_3sum"),
     }},
    {"id": "eth", "short": "eth", "label": b("ETH refuted (eth, 2026)", "ETH refutada (eth, 2026)"),
     "cells": {
         "who": cell("quoted", "\"discovered by an internal research Claude model\" (README)",
                     "\"discovered by an internal research Claude model\" (README)", "fm_eth"),
         "lean": cell("yes", "the README gives the build and the axiom check", "el README da la compilación y la revisión de axiomas",
                      "fm_eth"),
         "second": cell("yes", "accepted \"through Comparator, by the independently implemented kernel nanoda\" (paper.pdf)",
                        "aceptadas \"through Comparator, by the independently implemented kernel nanoda\" (paper.pdf)",
                        "fm_eth"),
         "compared": cell("yes", "accepted \"through Comparator\" (paper.pdf); the README adds that \"no machine checks that "
                          "this file says what the paper says\"",
                          "aceptadas \"through Comparator\" (paper.pdf); el README agrega que ninguna máquina revisa que "
                          "ese archivo diga lo que dice el artículo", "fm_eth"),
         "human": cell("not stated", "not stated for the paper; its \"no person is known to have checked it\" is about the "
                       "Lean development",
                       "no se indica para el artículo; su \"no person is known to have checked it\" se refiere al "
                       "desarrollo en Lean", "fm_eth"),
         "refereed": cell("not stated", "not stated; a Hexagon link is \"to appear\" (README)",
                          "no se indica; un enlace a Hexagon aparecerá después (README)", "fm_eth"),
     }},
    {"id": "vpvnp", "short": "vp-vnp", "label": b("VP ≠ VNP (vp-vnp, 2026)", "VP ≠ VNP (vp-vnp, 2026)"),
     "cells": {
         "who": cell("quoted", "\"discovered by an internal research Claude model\" (README)",
                     "\"discovered by an internal research Claude model\" (README)", "fm_vpvnp"),
         "lean": cell("yes", "the README gives the build and the axiom check", "el README da la compilación y la revisión de axiomas",
                      "fm_vpvnp"),
         "second": cell("partial", "the CI check re-checks the proofs with nanoda (README)",
                        "la revisión de CI vuelve a verificar las demostraciones con nanoda (README)", "fm_vpvnp"),
         "compared": cell("partial", "comparator compares with Challenge.lean; \"no machine checks that this file says what is "
                          "claimed\"",
                          "comparator compara con Challenge.lean; ninguna máquina revisa que ese archivo diga lo que se "
                          "afirma", "fm_vpvnp"),
         "human": cell("no", "\"no human mathematician has checked the proof\" (README)",
                       "\"no human mathematician has checked the proof\" (README)", "fm_vpvnp"),
         "refereed": cell("not stated", NS[1], NS[2], "fm_vpvnp"),
     }},
]

# ------------------------------------------------------------------ people constellation
BANDS = [
    {"id": "record", "years": "1670", "title": b("The record", "El registro")},
    {"id": "proof", "years": "1986–2001", "title": b("The proof", "La demostración")},
    {"id": "library", "years": "2013–2026", "title": b("The formal library", "La biblioteca formal")},
    {"id": "machine", "years": "2026", "title": b("The machine-checked proof", "La demostración verificada por máquina")},
]


def node(nid, band, shape, label, name, role_en, role_es, year, source, members=None, note=None, label_es=None):
    out = {"id": nid, "band": band, "shape": shape, "label": label, "name": name, "role": b(role_en, role_es),
           "year": year, "source": source}
    if label_es:
        out["label_es"] = label_es
    if members:
        out["members"] = members
    if note:
        out["note"] = note
    return out


NOT_CONTACTED = b("The repository marks these authors \"not-contacted\".", "El repositorio marca a estos autores como \"not-contacted\".")
NOT_CONTACTED_ONE = b("The repository marks this author \"not-contacted\".", "El repositorio marca a este autor como \"not-contacted\".")
PEOPLE_NODES = [
    node("fermat", "record", "person", "Fermat's note",
         b("Pierre de Fermat (a note printed under his name)", "Pierre de Fermat (nota impresa bajo su nombre)"),
         "wrote the note; usually dated around 1637, printed 1670", "escribió la nota; suele fecharse hacia 1637, impresa en 1670",
         b("printed 1670", "impresa en 1670"), "fermat_scan", label_es="Nota de Fermat"),
    node("frey", "proof", "person", "Frey", "Gerhard Frey", "proposed the elliptic curve linking FLT to modularity",
         "propuso la curva elíptica que vincula el UTF con la modularidad", "1986", "flt_repo"),
    node("serre", "proof", "person", "Serre", "Jean-Pierre Serre", "stated mod-p Galois conjectures behind the link",
         "planteó conjeturas sobre representaciones mod p detrás del vínculo", "1987", "doi_serre"),
    node("ribet", "proof", "person", "Ribet", "Kenneth A. Ribet", "derived level lowering (conditional on modularity)",
         "demostró la reducción de nivel (depende de la modularidad)", "1990", "doi_ribet"),
    node("wiles", "proof", "person", "Wiles", "Andrew Wiles", "derived modularity of semistable curves",
         "demostró la modularidad de las curvas semiestables", "1995", "doi_wiles", note=NOT_CONTACTED_ONE),
    node("taylor_wiles", "proof", "person", "Taylor–Wiles",
         b("Richard Taylor and Andrew Wiles", "Richard Taylor y Andrew Wiles"), "supplied the Hecke-algebra step",
         "demostraron el paso del álgebra de Hecke", "1995", "doi_tw", note=NOT_CONTACTED),
    node("ddt", "proof", "person", "Darmon–Diamond–Taylor", "Henri Darmon, Fred Diamond, Richard Taylor",
         "wrote the exposition the Lean route largely follows", "escribieron la exposición que la ruta en Lean sigue en gran parte",
         "1995", "doi_ddt", note=NOT_CONTACTED),
    node("bcdt", "proof", "person", "Breuil–Conrad–Diamond–Taylor", "Christophe Breuil, Brian Conrad, Fred Diamond, Richard Taylor",
         "completed modularity for every elliptic curve over Q", "completaron la modularidad de toda curva elíptica sobre Q",
         "2001", "doi_bcdt"),
    node("inputs", "proof", "group", "Named inputs",
         b("Inputs named at steps of PROOF-PATH.md (surnames only in source; first names added here)",
           "Entradas nombradas en pasos de PROOF-PATH.md (solo apellidos en la fuente; nombres propios agregados aquí)"),
         "results the Lean proof uses at named steps", "resultados que la demostración en Lean usa en pasos con nombre",
         b("dates not stated in PROOF-PATH.md", "fechas no indicadas en PROOF-PATH.md"), "flt_repo",
         label_es="Entradas nombradas",
         members=[b("Mazur (irreducibility; Barry Mazur)", "Mazur (irreducibilidad; Barry Mazur)"),
                  b("Langlands-Tunnell (Robert Langlands, Jerrold Tunnell)", "Langlands-Tunnell (Robert Langlands, Jerrold Tunnell)"),
                  b("Diamond (R = T; Fred Diamond)", "Diamond (R = T; Fred Diamond)"),
                  b("Deligne-Serre (lifting lemma; Pierre Deligne, Jean-Pierre Serre)", "Deligne-Serre (lema de elevación; Pierre Deligne, Jean-Pierre Serre)"),
                  b("Kummer (regular primes; Ernst Kummer, via flt-regular)", "Kummer (primos regulares; Ernst Kummer, vía flt-regular)")]),
    node("lean_fro", "library", "group", "Lean & Lean FRO",
         b("Lean and the Lean FRO", "Lean y el Lean FRO"), "created and maintain Lean",
         "crearon y mantienen Lean", "2013–2026", "lean_fro", label_es="Lean y el Lean FRO",
         members=["Leonardo de Moura", "Sebastian Ullrich", b("the Lean FRO", "el Lean FRO")]),
    node("mathlib", "library", "group", "Mathlib",
         b("Mathlib and its contributors", "Mathlib y sus colaboradores"), "wrote the shared library (772 contributors on 2026-11-29)",
         "escribieron la biblioteca compartida (772 colaboradores el 2026-11-29)",
         b("date range not stated on stats page", "rango de fechas no indicado en la página de estadísticas"), "mathlib_stats",
         members=[b("772 contributors (mathlib.org, 2026-11-29)", "772 colaboradores (mathlib.org, 2026-11-29)"),
                  b("the maintainers listed at leanprover-community.github.io/teams/maintainers.html",
                    "quienes mantienen Mathlib en leanprover-community.github.io/teams/maintainers.html")]),
    node("imperial", "library", "group", "Imperial FLT",
         b("The Imperial College London FLT project", "El proyecto FLT de Imperial College London"),
         "led by Kevin Buzzard; route planned by Richard Taylor", "dirigido por Kevin Buzzard; ruta planeada por Richard Taylor",
         b("repository created 2023-11-19 (GitHub)", "repositorio creado el 2023-11-19 (GitHub)"), "imperial",
         members=["Kevin Buzzard", "Andrew Yang", "Matthew Jasper", "Salvatore Mercuri", "Javier López-Contreras", "Madison Crim",
                  "Yaël Dillies", "David Ledvinka", "Ruben Van de Velde", "Anatole Dedecker", "Bhavik Mehta",
                  "Bryan Wang Peng Jun", "David Renshaw", "James Sundstrom", "Michael Rothgang", "Pietro Monticone",
                  "William Coram", b("and the FLT project contributors (NOTICE)", "y quienes colaboran en el proyecto FLT (NOTICE)")]),
    node("flt_regular", "library", "group", "flt-regular", "flt-regular", "formalized Kummer's case (exponents 7, 11, 13)",
         "formalizaron el caso de Kummer (exponentes 7, 11, 13)",
         b("repo created 2021-10-25; arXiv 2024", "repo creado el 2021-10-25; arXiv 2024"), "flt_regular",
         members=["Alex Best", "Christopher Birkbeck", "Riccardo Brasca", "Eric Rodriguez Boidi", "Ruben Van de Velde", "Andrew Yang"]),
    node("claude", "machine", "tool", "AI agents",
         b("AI agents (the README's words)", "AI agents (palabras del README)"), "produced the Lean sources (README)",
         "produjeron las fuentes de Lean (README)", "2026", "flt_repo", label_es="Agentes de IA",
         note=b("Anthropic's post names the model as Claude; the README says only \"AI agents\".",
                "La publicación de Anthropic nombra el modelo como Claude; el README dice solo \"AI agents\".")),
    node("peng", "machine", "person", "Tianyi Peng", "Tianyi Peng", "gave occasional high-level instructions (Anthropic post)",
         "dio instrucciones generales ocasionales (publicación de Anthropic)", "2026", "flt_post"),
    node("prove2me", "machine", "tool", "Prove2Me", "Prove2Me", "coordinated the agents (Anthropic post)",
         "coordinó a los agentes (publicación de Anthropic)", "2026", "flt_post",
         note=b("The post says it was designed by Tianyi Peng and his collaborators at Columbia University; its "
                "reference list gives the Prove2Me paper's authors as S. Chen, K. Marwaha, X. Lu, H. Yuen and T. Peng (2026).",
                "La publicación dice que lo diseñaron Tianyi Peng y sus colaboradores de la Universidad de Columbia; su "
                "lista de referencias da como autores del artículo de Prove2Me a S. Chen, K. Marwaha, X. Lu, H. Yuen y "
                "T. Peng (2026).")),
    {"id": "proof", "band": "machine", "shape": "tool", "label": "The Lean proof",
     "label_es": "La demostración en Lean",
     "name": b("Fermat's Last Theorem in Lean 4 (anthropics/fermats-last-theorem)",
               "Último Teorema de Fermat en Lean 4 (anthropics/fermats-last-theorem)"),
     "role": b("the checked artifact", "el artefacto verificado"), "year": "2026", "source": "flt_repo"},
    node("kernel", "machine", "tool", "Lean kernel",
         b("Lean kernel (Lean 4.33.1)", "Núcleo de Lean (Lean 4.33.1)"), "checked every declaration (README)",
         "verificó cada declaración (README)", "2026", "flt_repo", label_es="Núcleo de Lean"),
    node("comparator", "machine", "tool", "comparator", "comparator v4.33.0", "matched the sealed statement (README)",
         "coincidió con el enunciado sellado (README)", "2026", "flt_repo"),
    node("nanoda", "machine", "tool", "nanoda", "nanoda 0.4.13", "a second kernel accepted it (README)",
         "un segundo núcleo la aceptó (README)", "2026", "flt_repo"),
    node("buzzard", "machine", "person", "Kevin Buzzard", "Kevin Buzzard", "reviewed it (per Anthropic's post)",
         "la revisó (según la publicación de Anthropic)", "2026", "flt_post"),
]


def edge(a, z, en, es, source):
    return {"from": a, "to": z, "verb": b(en, es), "source": source}


PEOPLE_EDGES = [
    edge("frey", "proof", "argument of (formalization.yaml)", "argumento de (formalization.yaml)", "flt_repo"),
    edge("serre", "proof", "argument of (formalization.yaml)", "argumento de (formalization.yaml)", "flt_repo"),
    edge("ribet", "proof", "argument of (formalization.yaml)", "argumento de (formalization.yaml)", "flt_repo"),
    edge("wiles", "proof", "adapts (formalization.yaml)", "adapta (formalization.yaml)", "flt_repo"),
    edge("taylor_wiles", "proof", "adapts (formalization.yaml)", "adapta (formalization.yaml)", "flt_repo"),
    edge("ddt", "proof", "adapts (formalization.yaml)", "adapta (formalization.yaml)", "flt_repo"),
    edge("inputs", "proof", "named at a step (PROOF-PATH.md)", "nombrado en un paso (PROOF-PATH.md)", "flt_repo"),
    edge("imperial", "proof", "builds on (formalization.yaml)", "se basa en (formalization.yaml)", "flt_repo"),
    edge("flt_regular", "proof", "builds on (formalization.yaml)", "se basa en (formalization.yaml)", "flt_repo"),
    edge("mathlib", "proof", "derived from (NOTICE)", "deriva de (NOTICE)", "flt_repo"),
    edge("claude", "proof", "produced (README)", "produjo (README)", "flt_repo"),
    edge("proof", "kernel", "checked by (README)", "verificada por (README)", "flt_repo"),
    edge("proof", "comparator", "checked by (README)", "verificada por (README)", "flt_repo"),
    edge("proof", "nanoda", "checked by (README)", "verificada por (README)", "flt_repo"),
]

SERIES = [
    {"id": "M.12", "slug": "m12", "hub": True, "title": b("Reading a machine-checked proof", "Cómo leer una demostración verificada por máquina")},
    {"id": "M.01", "slug": "m01", "title": b("Fermat's Last Theorem and its chain of ideas", "El Último Teorema de Fermat y su cadena de ideas")},
    {"id": "M.02", "slug": "m02", "title": b("Zeros of the zeta function", "Los ceros de la función zeta")},
    {"id": "M.06", "slug": "m06", "title": b("Speed limits for computation", "Límites de velocidad para el cómputo")},
]


def context(leanchecker: dict) -> dict:
    return {
        "schema": "m12-context/1",
        "read_on": READ_ON,
        "as_of": AS_OF,
        "sources": SOURCES,
        "credit_lines": CREDIT_LINES,
        "notice_note": NOTICE_NOTE,
        "changed": CHANGED,
        "credit_groups": [{"id": g, "title": t} for g, t in CREDIT_GROUPS],
        "credits": CREDITS,
        "timeline": TIMELINE,
        "rh": RH,
        "moves": MOVES,
        "criteria": CRITERIA,
        "scale": SCALE,
        "trust": {"columns": [{"id": c, "title": t} for c, t in TRUST_COLUMNS], "rows": TRUST},
        "people": {"bands": BANDS, "nodes": PEOPLE_NODES, "edges": PEOPLE_EDGES},
        "series": SERIES,
        "leanchecker": leanchecker,
    }
