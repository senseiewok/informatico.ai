#!/usr/bin/env python3
"""Law 25: Cognitive-Science Learning Architecture metadata for Informatico.ai.

Backed by primary, Scite-verified cognitive psychology & education science:
- Narrative science communication: Dahlstrom 2014 PNAS (DOI 10.1073/pnas.1320645111)
- Concreteness fading: Fyfe, McNeil, Son & Goldstone 2014 (DOI 10.1007/s10648-014-9249-3)
- Pre-testing / POE prediction: Richland, Kornell & Kao 2009 (DOI 10.1037/a0016736)
- ICAP framework: Chi & Wylie 2014 (DOI 10.1080/00461520.2014.965823)
- Retrieval practice & self-explanation: Roediger & Karpicke 2006 (DOI 10.1111/j.1467-9280.2006.01693.x),
  Chi et al. 1994 (DOI 10.1207/s15516709cog1803_3), Dunlosky et al. 2013 (DOI 10.1177/1529100612453266)
- Anti-myth guardrail (debunking VARK learning styles): Pashler et al. 2009 (DOI 10.1111/j.1539-6053.2009.01038.x)

All Spanish (`es`) prompts strictly use natural Mexico City `tú`-form Spanish (`es-MX`).
"""
from __future__ import annotations

from .learning_tools_physics import LEARNING_TOOLS_PHYSICS
from .learning_tools_math import LEARNING_TOOLS_MATH
from .learning_tools_engineering import LEARNING_TOOLS_ENGINEERING
from .learning_tools_architecture import LEARNING_TOOLS_ARCHITECTURE
from .learning_tools_bounties_toolbox import LEARNING_TOOLS_BOUNTIES_TOOLBOX
from .learning_tools_remaining import LEARNING_TOOLS_REMAINING

LEARNING_TOOLS_META: dict[str, dict] = {
    "e01": {
        "slug": "e01",
        "folio_id": "E.01",
        "glossary": [
            {
                "id": "percolation",
                "symbol": "φ_c = 0.5927",
                "term_en": "Percolation Threshold",
                "term_es": "Umbral de Percolación",
                "plain_en": "The sharp fraction of open pores where isolated puddles suddenly merge into one continuous path across the whole material (59.27% on a 2D square grid; 31.16% on a 3D cubic grid).",
                "plain_es": "La fracción exacta de poros abiertos donde los charcos aislados se conectan de golpe en un camino continuo de extremo a extremo (59.27% en malla cuadrada 2D; 31.16% en red cúbica 3D).",
            },
            {
                "id": "brinkman",
                "symbol": "√κ",
                "term_en": "Brinkman Screening Length",
                "term_es": "Longitud de Apantallamiento de Brinkman",
                "plain_en": "The distance fluid momentum can coast past a solid pore wall before grain drag smothers it — roughly the square root of permeability κ (13.09 nm at this model's default settings).",
                "plain_es": "La distancia que el impulso del fluido logra recorrer junto a una pared porosa antes de que el arrastre de los granos lo frene; equivale a la raíz cuadrada de la permeabilidad κ (13.09 nm en el valor base de este modelo).",
            },
            {
                "id": "darcy",
                "symbol": "−(μ/κ)u",
                "term_en": "Darcy Grain Drag",
                "term_es": "Arrastre de Darcy",
                "plain_en": "The friction penalty imposed by millions of tiny packed grains resisting flow, proportional to fluid viscosity μ and inversely proportional to permeability κ.",
                "plain_es": "La fricción que imponen millones de granos compactados contra el paso del fluido; crece con la viscosidad μ y disminuye cuando sube la permeabilidad κ.",
            },
            {
                "id": "helmholtz",
                "symbol": "u = −∇Φ + ∇×Ψ",
                "term_en": "Helmholtz–Hodge Split",
                "term_es": "Descomposición de Helmholtz–Hodge",
                "plain_en": "A mathematical way to split any smooth flow field into two orthogonal motions: pressure-driven straight push (−∇Φ) plus swirling eddies (∇×Ψ). Stated by definition in this folio.",
                "plain_es": "Una forma matemática de separar cualquier flujo en dos movimientos ortogonales: el empuje directo por presión (−∇Φ) más los remolinos giratorios (∇×Ψ). En este folio se enuncia por definición.",
            },
        ],
    },
    "p13": {
        "slug": "p13",
        "folio_id": "P.13",
        "glossary": [
            {
                "id": "autoregressive",
                "symbol": "40 × 6 h",
                "term_en": "Autoregressive Rollout",
                "term_es": "Despliegue Autorregresivo",
                "plain_en": "Feeding a model's 6-hour prediction back in as the input for the next 6 hours (40 steps for 10 days). Tiny per-step errors compound like photocopies of photocopies.",
                "plain_es": "Meter el pronóstico de 6 horas de un modelo como entrada para las siguientes 6 horas (40 pasos en 10 días). Los errores diminutos se acumulan como fotocopias de fotocopias.",
            },
            {
                "id": "spectral-blur",
                "symbol": "k = 4..8",
                "term_en": "Spectral Blurring",
                "term_es": "Desenfoque Espectral",
                "plain_en": "When a neural network trained with average squared error hedges its bets by smoothing out sharp, uncertain storm fronts (high wavenumbers k = 4..8) into a bland fog.",
                "plain_es": "Cuando una red neuronal entrenada con error cuadrático medio se va a lo seguro y suaviza los frentes de tormenta agudos (números de onda altos k = 4..8) hasta volverlos una neblina plana.",
            },
            {
                "id": "enstrophy",
                "symbol": "Z = Σ |q_k|²",
                "term_en": "Potential Enstrophy (Z)",
                "term_es": "Enstrofía Potencial (Z)",
                "plain_en": "A fluid-dynamics sharpness meter that measures total squared spin across scales. Unlike global energy E, enstrophy Z immediately flags when small storm eddies are being erased.",
                "plain_es": "Un medidor de nitidez en fluidos que suma el giro al cuadrado en todas las escalas. A diferencia de la energía global E, la enstrofía Z delata de inmediato cuándo se borran los remolinos chicos.",
            },
            {
                "id": "hybrid-core",
                "symbol": "|g_CN| = 1",
                "term_en": "Unitary Dynamical-Core Hybrid",
                "term_es": "Híbrido con Núcleo Dinámico Unitario",
                "plain_en": "Pairing an exact physics solver for resolved waves (like NeuralGCM's spectral core, where unitary steps preserve E and Z) with neural networks reserved for unresolved subgrid clouds and radiation.",
                "plain_es": "Combinar un solucionador físico exacto para las ondas resueltas (como el núcleo espectral de NeuralGCM, cuyos pasos unitarios conservan E y Z) con redes neuronales solo para nubes y radiación sub-malla.",
            },
        ],
    },
    "m12": {
        "slug": "m12",
        "folio_id": "M.12",
        "glossary": [
            {
                "id": "kernel",
                "symbol": "Γ ⊢ t : P",
                "term_en": "Proof Kernel",
                "term_es": "Núcleo Verificador (Kernel)",
                "plain_en": "A tiny trusted program that checks every single logical step of a proof term t against its claimed statement P — ignoring how an AI or human searched for it.",
                "plain_es": "Un programa diminuto y confiable que revisa cada paso lógico de una prueba t contra su enunciado P, sin importar cómo la buscó una IA o una persona.",
            },
            {
                "id": "sorryax",
                "symbol": "sorryAx",
                "term_en": "Silent Gap Axiom (sorryAx)",
                "term_es": "Axioma de Hueco Silencioso (sorryAx)",
                "plain_en": "A red-flag placeholder Lean quietly attaches to any downstream theorem whose upstream dependency had an unfinished gap — even if the downstream file itself shows no compiler error.",
                "plain_es": "Una bandera roja que Lean pega en silencio a cualquier teorema que dependa de un hueco sin terminar aguas arriba, aunque el archivo final no muestre error de compilación.",
            },
            {
                "id": "nat-sub",
                "symbol": "3 − 5 = 0 (Nat)",
                "term_en": "Truncated Nat Subtraction",
                "term_es": "Resta Truncada en Naturales (Nat)",
                "plain_en": "On Lean's natural numbers (0, 1, 2, …), subtraction floors at zero instead of going negative, so x − 5 = 0 is true for x = 0, 1, 2, 3, 4, and 5 — a classic statement-spec trap.",
                "plain_es": "En los naturales de Lean (0, 1, 2, …), la resta se detiene en cero en vez de volverse negativa, así que x − 5 = 0 se cumple para x = 0, 1, 2, 3, 4 y 5: una trampa clásica al escribir enunciados.",
            },
            {
                "id": "comparator",
                "symbol": "868 bytes",
                "term_en": "Sealed Statement Comparator",
                "term_es": "Comparador de Enunciado Sellado",
                "plain_en": "A checker (lake comparator) that matches the final proved theorem binder-for-binder against an 868-byte sealed Challenge.lean file so a huge 60,475-module tree cannot quietly swap the goal.",
                "plain_es": "Una herramienta (lake comparator) que coteja el teorema probado variable por variable contra un archivo sellado Challenge.lean de 868 bytes, evitando que un árbol de 60,475 módulos cambie la meta en silencio.",
            },
        ],
    },
}

LEARNING_TOOLS_META.update(LEARNING_TOOLS_PHYSICS)
LEARNING_TOOLS_META.update(LEARNING_TOOLS_MATH)
LEARNING_TOOLS_META.update(LEARNING_TOOLS_ENGINEERING)
LEARNING_TOOLS_META.update(LEARNING_TOOLS_ARCHITECTURE)
LEARNING_TOOLS_META.update(LEARNING_TOOLS_BOUNTIES_TOOLBOX)
LEARNING_TOOLS_META.update(LEARNING_TOOLS_REMAINING)

LAW25_PILOT_SLUGS: frozenset[str] = frozenset(LEARNING_TOOLS_META.keys())


def has_cards(slug: str) -> bool:
    """True when the page has a prediction card, glossary, checks and worked example written for it."""
    return "poe" in LEARNING_TOOLS_META.get(slug, {})
