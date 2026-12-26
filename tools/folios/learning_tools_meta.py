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
        "poe": {
            "kicker_en": "Predict Before You Play · 1-Click Intuition Check",
            "kicker_es": "Predice Antes de Jugar · Prueba Tu Intuición",
            "question_en": "Suppose 55% of the tiny pores in a 2D slice of porous stone are open (more than half!). Before touching the sandbox below, what happens when water tries to cross from top to bottom?",
            "question_es": "Imagina que el 55% de los poros en una rebanada 2D de piedra están abiertos (¡más de la mitad!). Antes de tocar el simulador, ¿qué pasa cuando el agua intenta cruzar de arriba a abajo?",
            "choices": [
                {
                    "id": "a",
                    "label_en": "Water flows steadily at about 55% of open-pipe speed.",
                    "label_es": "El agua fluye sin problema a casi el 55% de su velocidad libre.",
                    "correct": False,
                },
                {
                    "id": "b",
                    "label_en": "Water stalls completely — 55% is still below the 2D spanning threshold (59.3%).",
                    "label_es": "El agua se detiene por completo: 55% todavía queda debajo del umbral de conexión 2D (59.3%).",
                    "correct": True,
                },
                {
                    "id": "c",
                    "label_en": "Water flows only if you double the pore radius a_f.",
                    "label_es": "El agua solo cruza si duplicas el radio de poro a_f.",
                    "correct": False,
                },
            ],
            "explain_en": "Even when more than half the sites are open, isolated pockets trap the water until open porosity crosses the 2D square-lattice percolation threshold φ_c ≈ 0.5927 (59.3%). Test it right below: toggle pores around 59% and watch the connected path snap open.",
            "explain_es": "Aunque más de la mitad de los huecos estén abiertos, las bolsas aisladas atrapan el agua hasta que la porosidad cruza el umbral de percolación en malla cuadrada 2D φ_c ≈ 0.5927 (59.3%). Pruébalo justo abajo: abre y cierra poros cerca del 59% y mira cómo se enciende el camino continuo.",
            "try_cta_en": "Now test your prediction in the porous stone sandbox right below.",
            "try_cta_es": "Ahora pon a prueba tu predicción en la piedra porosa de abajo.",
        },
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
        "worked_example": {
            "kicker_en": "Faded Worked Example · Full → Partial → Your Turn",
            "kicker_es": "Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno",
            "title_en": "Compute the Brinkman Screening Length √κ Step by Step",
            "title_es": "Calcula Paso a Paso la Longitud de Brinkman √κ",
            "intro_en": "Using this model's illustrative formula √κ = a_f · φ^(3/2) / (2 · (1 − φ)) with assumed c_K = 1 and μ_eff = μ (educational model only, not for real construction).",
            "intro_es": "Usando la fórmula ilustrativa √κ = a_f · φ^(3/2) / (2 · (1 − φ)) con c_K = 1 y μ_eff = μ asumidos (modelo educativo, no apto para obra real).",
            "step1_label_en": "Step 1 · Full Example (Default φ = 0.720, a_f = 12.0 nm)",
            "step1_label_es": "Paso 1 · Ejemplo Completo (φ = 0.720, a_f = 12.0 nm)",
            "step1_body_en": "Compute φ^(3/2) = 0.720^1.5 ≈ 0.6109. Multiply by a_f = 12.0 nm → 7.331 nm. Divide by 2(1 − 0.720) = 0.560 → √κ = 7.331 / 0.560 = 13.09 nm.",
            "step1_body_es": "Calcula φ^(3/2) = 0.720^1.5 ≈ 0.6109. Multiplica por a_f = 12.0 nm → 7.331 nm. Divide entre 2(1 − 0.720) = 0.560 → √κ = 7.331 / 0.560 = 13.09 nm.",
            "step2_label_en": "Step 2 · Your Turn, With Help (Tighter Pore φ = 0.640, a_f = 12.0 nm)",
            "step2_label_es": "Paso 2 · Te Toca, con Ayuda (Porosidad Menor φ = 0.640, a_f = 12.0 nm)",
            "step2_body_en": "Now φ^(3/2) = 0.640^1.5 = 0.512 (exact, since √0.64 = 0.8 and 0.8³ = 0.512). Numerator = 12.0 × 0.512 = 6.144 nm. Denominator = 2(1 − 0.640) = 0.720 → √κ ≈ 8.53 nm (drag rises as pores close).",
            "step2_body_es": "Ahora φ^(3/2) = 0.640^1.5 = 0.512 (exacto, porque √0.64 = 0.8 y 0.8³ = 0.512). Numerador = 12.0 × 0.512 = 6.144 nm. Denominador = 2(1 − 0.640) = 0.720 → √κ ≈ 8.53 nm (el arrastre sube al cerrarse los poros).",
            "step3_label_en": "Step 3 · Your Turn (Double the grain radius a_f from 12.0 nm to 24.0 nm at φ = 0.720)",
            "step3_label_es": "Paso 3 · Tu Turno (Duplica el radio a_f de 12.0 nm a 24.0 nm con φ = 0.720)",
            "step3_question_en": "Since √κ is directly proportional to a_f, what does √κ become when a_f doubles to 24.0 nm at φ = 0.720?",
            "step3_question_es": "Como √κ es directamente proporcional a a_f, ¿cuánto vale √κ si a_f sube al doble (24.0 nm) manteniendo φ = 0.720?",
            "step3_choices": [
                {"id": "a", "label_en": "6.55 nm (halves)", "label_es": "6.55 nm (se reduce a la mitad)", "correct": False},
                {"id": "b", "label_en": "26.18 nm (doubles from 13.09 nm)", "label_es": "26.18 nm (se duplica desde 13.09 nm)", "correct": True},
                {"id": "c", "label_en": "13.09 nm (unchanged)", "label_es": "13.09 nm (no cambia)", "correct": False},
            ],
            "step3_explain_en": "√κ scales linearly with a_f, so doubling a_f from 12.0 nm to 24.0 nm doubles √κ from 13.09 nm to 26.18 nm — wider open channels let viscous shear reach twice as far.",
            "step3_explain_es": "√κ escala linealmente con a_f, así que duplicar a_f de 12.0 nm a 24.0 nm duplica √κ de 13.09 nm a 26.18 nm; canales más anchos dejan que el esfuerzo cortante alcance el doble de distancia.",
        },
        "micro_checks": [
            {
                "id": "e01-c1",
                "kicker_en": "What Breaks If…? · Retrieval Check 1",
                "kicker_es": "¿Qué Se Rompe Si…? · Reto de Memoria 1",
                "question_en": "What breaks if you apply this folio's 2D square-lattice threshold (φ_c = 0.5927) to a 3D limestone core?",
                "question_es": "¿Qué falla si aplicas el umbral 2D de malla cuadrada de este folio (φ_c = 0.5927) a un núcleo real de caliza en 3D?",
                "choices": [
                    {
                        "id": "a",
                        "label_en": "Nothing — 2D and 3D lattices disconnect at the exact same porosity.",
                        "label_es": "Nada: las mallas 2D y 3D se desconectan exactamente a la misma porosidad.",
                        "correct": False,
                    },
                    {
                        "id": "b",
                        "label_en": "You wildly overestimate blocking: in 3D, fluid can route around obstacles, so a 3D cubic lattice stays connected down to φ_c ≈ 0.3116.",
                        "label_es": "Sobrestimas el bloqueo por mucho: en 3D el fluido rodea obstáculos, así que una red cúbica 3D sigue conectada hasta φ_c ≈ 0.3116.",
                        "correct": True,
                    },
                    {
                        "id": "c",
                        "label_en": "3D stone requires at least 85% open porosity to leak.",
                        "label_es": "La piedra en 3D necesita al menos 85% de poros abiertos para filtrar.",
                        "correct": False,
                    },
                ],
                "explain_en": "Adding a third spatial dimension gives fluid extra detour paths around blocked grains, dropping the cubic site percolation threshold from 0.5927 (2D) down to 0.3116 (3D).",
                "explain_es": "Agregar una tercera dimensión le da al fluido rutas alternas para rodear granos bloqueados, bajando el umbral de percolación cúbica de 0.5927 (2D) hasta 0.3116 (3D).",
            },
            {
                "id": "e01-c2",
                "kicker_en": "What Breaks If…? · Retrieval Check 2",
                "kicker_es": "¿Qué Se Rompe Si…? · Reto de Memoria 2",
                "question_en": "In Stokes–Brinkman flow, why can't pure Darcy drag −(μ/κ)u alone describe what happens right against a solid wall?",
                "question_es": "En el flujo de Stokes–Brinkman, ¿por qué el arrastre de Darcy −(μ/κ)u por sí solo no alcanza para describir lo que pasa pegado a una pared sólida?",
                "choices": [
                    {
                        "id": "a",
                        "label_en": "Darcy's law drops the viscous shear term μ∇²u, so it cannot enforce the smooth no-slip boundary transition near solid walls.",
                        "label_es": "La ley de Darcy omite el esfuerzo cortante viscoso μ∇²u y no puede imponer la transición suave de no deslizamiento junto a las paredes.",
                        "correct": True,
                    },
                    {
                        "id": "b",
                        "label_en": "Darcy's law ignores pressure gradients ∇p.",
                        "label_es": "La ley de Darcy ignora los gradientes de presión ∇p.",
                        "correct": False,
                    },
                    {
                        "id": "c",
                        "label_en": "Darcy's law only works for gases, not water.",
                        "label_es": "La ley de Darcy solo funciona para gases, no para agua.",
                        "correct": False,
                    },
                ],
                "explain_en": "Brinkman added the viscous shear term μ∇²u back alongside Darcy drag −(μ/κ)u so the velocity profile smoothly slows to zero at solid boundaries over the screening distance √κ.",
                "explain_es": "Brinkman devolvió el término viscoso μ∇²u junto al arrastre de Darcy −(μ/κ)u para que el perfil de velocidad frene suavemente hasta cero contra las paredes sólidas en una distancia √κ.",
            },
        ],
    },
    "p13": {
        "slug": "p13",
        "folio_id": "P.13",
        "poe": {
            "kicker_en": "Predict Before You Play · AI Weather Intuition Check",
            "kicker_es": "Predice Antes de Jugar · Intuición Sobre Clima con IA",
            "question_en": "An AI weather model makes a 10-day forecast in under a minute, but its storm peaks blur out. Suppose you fix it by multiplying the whole map so global energy E/E_0 stays exactly 1.000. What happens to the sharp storm peaks?",
            "question_es": "Un modelo de clima con IA genera un pronóstico de 10 días en menos de un minuto, pero sus tormentas salen borrosas. Si multiplicas todo el mapa para que la energía global E/E_0 quede exacta en 1.000, ¿qué pasa con los picos finos de la tormenta?",
            "choices": [
                {
                    "id": "a",
                    "label_en": "Restoring global energy automatically snaps every sharp storm peak back into focus.",
                    "label_es": "Restaurar la energía global devuelve automáticamente la nitidez de cada pico de tormenta.",
                    "correct": False,
                },
                {
                    "id": "b",
                    "label_en": "Storm peaks STILL stay blurred — global energy hides a loss of fine-scale enstrophy (Z/Z_0 drops to 0.833).",
                    "label_es": "Los picos SIGUEN borrosos: conservar solo la energía global oculta que se perdió enstrofía de escala fina (Z/Z_0 cae a 0.833).",
                    "correct": True,
                },
                {
                    "id": "c",
                    "label_en": "The forecast stops advancing in time.",
                    "label_es": "El pronóstico deja de avanzar en el tiempo.",
                    "correct": False,
                },
            ],
            "explain_en": "Global energy weights broad planetary waves heavily, so rescaling energy back to 1.000 inflates the big waves while leaving small storm curls smeared out (Z/Z_0 = 0.833 in this 1D QG benchmark). You need BOTH energy E and enstrophy Z guarded — test the modes in the playground below!",
            "explain_es": "La energía global pesa mucho más las ondas planetarias grandes, así que reescalarla a 1.000 infla las ondas anchas mientras deja borrosos los giros pequeños de la tormenta (Z/Z_0 = 0.833 en este benchmark 1D QG). Necesitas cuidar TANTO energía E como enstrofía Z: pruébalo justo abajo.",
            "try_cta_en": "Now run the 10-day storm rollout below and compare the classical, neural, and hybrid curves.",
            "try_cta_es": "Ahora corre el pronóstico de 10 días abajo y compara las curvas clásica, neuronal e híbrida.",
        },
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
        "worked_example": {
            "kicker_en": "Faded Worked Example · Full → Partial → Your Turn",
            "kicker_es": "Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno",
            "title_en": "Diagnose Why Energy-Only Rescaling Fails the 10-Day Storm Test",
            "title_es": "Diagnostica Por Qué Reescalar Solo la Energía Falla a 10 Días",
            "intro_en": "Walk through the 1D quasigeostrophic channel benchmark at T = 10.0 days (40 × 6 h steps, β_s = 0.35; pedagogical model values separated from 3D operational weather models).",
            "intro_es": "Recorre el benchmark del canal cuasigeostrófico 1D a T = 10.0 días (40 pasos de 6 h, β_s = 0.35; valores pedagógicos separados de modelos globales 3D).",
            "step1_label_en": "Step 1 · Full Check (Unitary Classical & Hybrid Core)",
            "step1_label_es": "Paso 1 · Revisión Completa (Núcleo Clásico e Híbrido Unitario)",
            "step1_body_en": "Because the Crank–Nicolson Cayley factor satisfies |g_CN(k, Δt)| = |(1 − iω_kΔt/2)/(1 + iω_kΔt/2)| = 1 for every mode k, both E/E_0 = 1.000 and Z/Z_0 = 1.000 hold to < 10⁻¹² over all 40 steps.",
            "step1_body_es": "Como el factor de Cayley cumple |g_CN(k, Δt)| = |(1 − iω_kΔt/2)/(1 + iω_kΔt/2)| = 1 en cada modo k, tanto E/E_0 = 1.000 como Z/Z_0 = 1.000 se conservan a < 10⁻¹² tras los 40 pasos.",
            "step2_label_en": "Step 2 · Partial Check (Unconstrained Neural Surrogate After 10 Days)",
            "step2_label_es": "Paso 2 · Revisión Parcial (Sustituto Neuronal Sin Restricciones a 10 Días)",
            "step2_body_en": "Small per-step damping compounds over 40 steps: total energy falls to E/E_0 = 0.859, total enstrophy falls to Z/Z_0 = 0.715, fine-scale storm enstrophy (k = 4..8) collapses to 0.131 (87% erased!), and the storm crest lags 773 km behind.",
            "step2_body_es": "El amortiguamiento por paso se acumula en 40 pasos: la energía baja a E/E_0 = 0.859, la enstrofía total a Z/Z_0 = 0.715, la enstrofía fina de tormenta (k = 4..8) se desploma a 0.131 (¡87% borrada!) y la cresta se atrasa 773 km.",
            "step3_label_en": "Step 3 · Your Turn (Apply Naive Global Energy Rescaling: multiply q_k by √(1/0.859))",
            "step3_label_es": "Paso 3 · Tu Turno (Aplica un Reescalado Global de Energía: multiplica q_k por √(1/0.859))",
            "step3_question_en": "Rescaling every mode equally divides both E/E_0 and Z/Z_0 by 0.859. What does Z/Z_0 become (0.715 / 0.859)?",
            "step3_question_es": "Reescalar todos los modos por igual divide tanto E/E_0 como Z/Z_0 entre 0.859. ¿Cuánto vale Z/Z_0 (0.715 / 0.859)?",
            "step3_choices": [
                {"id": "a", "label_en": "1.000 (storms fully restored)", "label_es": "1.000 (tormentas restauradas por completo)", "correct": False},
                {"id": "b", "label_en": "0.833 (still missing ~17% of total enstrophy — sharp peaks remain blurred)", "label_es": "0.833 (sigue faltando ~17% de enstrofía: los picos siguen borrosos)", "correct": True},
                {"id": "c", "label_en": "0.131 (unchanged)", "label_es": "0.131 (sin cambio)", "correct": False},
            ],
            "step3_explain_en": "0.715 / 0.859 = 0.833. Energy is restored to 1.000 by over-boosting big planetary waves, while fine storm scales remain depleted — proving global energy conservation alone is necessary, not sufficient.",
            "step3_explain_es": "0.715 / 0.859 = 0.833. La energía vuelve a 1.000 inflando de más las ondas planetarias grandes mientras las escalas finas siguen hundidas: conservar solo la energía global es necesario, pero no suficiente.",
        },
        "micro_checks": [
            {
                "id": "p13-c1",
                "kicker_en": "What Breaks If…? · Retrieval Check 1",
                "kicker_es": "¿Qué Se Rompe Si…? · Reto de Memoria 1",
                "question_en": "Why does an AI weather model trained with standard mean-squared error (MSE) blur out sharp storms over 10-day rollouts?",
                "question_es": "¿Por qué un modelo de clima con IA entrenado con error cuadrático medio (MSE) difumina las tormentas agudas en despliegues de 10 días?",
                "choices": [
                    {
                        "id": "a",
                        "label_en": "Averaging over uncertain storm positions scores better on MSE than placing a sharp storm slightly off-target, systematically damping high-k modes.",
                        "label_es": "Promediar posiciones inciertas puntúa mejor en MSE que poner una tormenta nítida un poco desplazada, amortiguando los modos finos (k altos).",
                        "correct": True,
                    },
                    {
                        "id": "b",
                        "label_en": "TPUs cannot store floating-point numbers smaller than 0.1.",
                        "label_es": "Las TPU no pueden guardar decimales menores que 0.1.",
                        "correct": False,
                    },
                    {
                        "id": "c",
                        "label_en": "ERA5 reanalysis contains no wind data.",
                        "label_es": "El reanálisis ERA5 no tiene datos de viento.",
                        "correct": False,
                    },
                ],
                "explain_en": "Under MSE loss, predicting a slightly misplaced sharp peak is penalized twice (once where it wasn't, once where it was), so the model learns to hedge by smoothing sharp eddies.",
                "explain_es": "Bajo pérdida MSE, predecir un pico nítido un poco corrido castiga doble (donde no estuvo y donde sí), así que el modelo aprende a cubrirse suavizando los remolinos finos.",
            },
            {
                "id": "p13-c2",
                "kicker_en": "What Breaks If…? · Retrieval Check 2",
                "kicker_es": "¿Qué Se Rompe Si…? · Reto de Memoria 2",
                "question_en": "What epistemic boundary must you keep clear when reading this folio's 1D quasigeostrophic benchmark alongside GraphCast or NeuralGCM?",
                "question_es": "¿Qué frontera epistémica debes mantener clara al leer el benchmark 1D cuasigeostrófico de este folio junto con GraphCast o NeuralGCM?",
                "choices": [
                    {
                        "id": "a",
                        "label_en": "The 1D linear channel proves GraphCast cannot forecast tropical cyclones.",
                        "label_es": "El canal lineal 1D demuestra que GraphCast no puede pronosticar ciclones.",
                        "correct": False,
                    },
                    {
                        "id": "b",
                        "label_en": "The 1D channel is an idealized diagnostic omitting 3D nonlinear cascades and moist convection; its model numbers must stay separated from 3D operational benchmarks.",
                        "label_es": "El canal 1D es un diagnóstico idealizado sin cascadas no lineales 3D ni convección húmeda; sus cifras de modelo deben separarse de los benchmarks globales 3D.",
                        "correct": True,
                    },
                    {
                        "id": "c",
                        "label_en": "They are identical equations on the same 0.25-degree global grid.",
                        "label_es": "Son las mismas ecuaciones sobre la misma malla global de 0.25 grados.",
                        "correct": False,
                    },
                ],
                "explain_en": "Keeping toy-model diagnostics cleanly separated from published 3D global benchmarks lets you grasp the exact mathematical mechanism of conservation drift without overclaiming about operational weather systems.",
                "explain_es": "Separar limpiamente los diagnósticos de un modelo pedagógico de los benchmarks globales 3D publicados te deja entender el mecanismo exacto de la deriva de conservación sin exagerar sobre sistemas operativos reales.",
            },
        ],
    },
    "m12": {
        "slug": "m12",
        "folio_id": "M.12",
        "poe": {
            "kicker_en": "Predict Before You Play · AI Formal Proof Check",
            "kicker_es": "Predice Antes de Jugar · Prueba Sobre Demostraciones con IA",
            "question_en": "Suppose an AI writes a 1,000,000-line Lean 4 proof and #print axioms shows ZERO extra axioms, zero sorryAx, and zero compiler errors. Does that guarantee the AI proved the mathematical theorem you had in mind?",
            "question_es": "Imagina que una IA escribe una prueba en Lean 4 de un millón de líneas y #print axioms muestra CERO axiomas extra, cero sorryAx y cero errores de compilación. ¿Eso garantiza que la IA demostró el teorema matemático que tenías en mente?",
            "choices": [
                {
                    "id": "a",
                    "label_en": "Yes — if Lean's kernel compiles with zero extra axioms, the mathematical claim is 100% guaranteed.",
                    "label_es": "Sí: si el núcleo de Lean compila sin axiomas extra, el enunciado matemático está 100% garantizado.",
                    "correct": False,
                },
                {
                    "id": "b",
                    "label_en": "No — the kernel only checks that the proof matches the typed formal statement; a subtle wording bug (like Nat subtraction x − 5 = 0) can make a trivial statement pass.",
                    "label_es": "No: el núcleo solo revisa que la prueba coincida con el enunciado formal escrito; un bug sutil (como la resta en Nat x − 5 = 0) puede hacer pasar algo trivial.",
                    "correct": True,
                },
                {
                    "id": "c",
                    "label_en": "Only if the proof has fewer than 10,000 lemmas.",
                    "label_es": "Solo si la prueba tiene menos de 10,000 lemas.",
                    "correct": False,
                },
            ],
            "explain_en": "A zero-axiom proof only certifies that the derivation matches whatever was typed into the theorem statement. That is why humans still read the tiny 868-byte sealed Challenge.lean file and verify the match binder-for-binder with comparator — test it below!",
            "explain_es": "Una prueba sin axiomas extra solo certifica que la derivación coincide con lo que se tecleó en el enunciado. Por eso las personas siguen leyendo el pequeño archivo sellado Challenge.lean (868 bytes) y comparándolo variable por variable con comparator: pruébalo abajo.",
            "try_cta_en": "Now test knocking out lemmas and checking axioms in the interactive proof lab right below.",
            "try_cta_es": "Ahora prueba quitar lemas y revisar etiquetas de axiomas en el laboratorio de abajo.",
        },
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
        "worked_example": {
            "kicker_en": "Faded Worked Example · Full → Partial → Your Turn",
            "kicker_es": "Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno",
            "title_en": "Audit a Machine-Checked Proof Without Reading a Million Lines",
            "title_es": "Audita una Prueba Verificada por Máquina Sin Leer un Millón de Líneas",
            "intro_en": "Follow the 3-check audit chain used in this folio on the pinned repository snapshot (868-byte Challenge.lean, 60,475 modules, 29,511 theorems; note this site inspected the files without rebuilding the repo).",
            "intro_es": "Sigue la cadena de 3 revisiones de este folio sobre la captura fijada del repositorio (Challenge.lean de 868 bytes, 60,475 módulos, 29,511 teoremas; este sitio inspeccionó archivos sin recompilar el repositorio).",
            "step1_label_en": "Step 1 · Full Audit (Read the 868-Byte Sealed Statement First)",
            "step1_label_es": "Paso 1 · Auditoría Completa (Lee Primero el Enunciado Sellado de 868 Bytes)",
            "step1_body_en": "Instead of scanning 1,052,234 declarations, inspect the 868-byte Challenge.lean statement by eye to verify it actually expresses a^n + b^n = c^n with n ≥ 3 and nonzero integers — no Nat subtraction trap or weakened hypothesis.",
            "step1_body_es": "En lugar de leer 1,052,234 declaraciones, revisa a ojo los 868 bytes de Challenge.lean para confirmar que realmente expresa a^n + b^n = c^n con n ≥ 3 y enteros no nulos, sin trampas de resta en Nat ni hipótesis debilitadas.",
            "step2_label_en": "Step 2 · Partial Audit (Check the #print axioms Ingredient Label)",
            "step2_label_es": "Paso 2 · Auditoría Parcial (Revisa la Etiqueta de Ingredientes #print axioms)",
            "step2_body_en": "Lean's three standard axioms are {propext, Classical.choice, Quot.sound}. Any sorryAx or _native axiom flags an unfinished gap or unverified compiled code; any extra user axiom flags an unproved assumption.",
            "step2_body_es": "Los tres axiomas estándar de Lean son {propext, Classical.choice, Quot.sound}. Cualquier sorryAx o axioma _native delata un hueco sin terminar o código compilado no verificado; un axioma extra del autor marca un supuesto sin demostrar.",
            "step3_label_en": "Step 3 · Your Turn (A Toy Proof Knocks Out Upstream stepA)",
            "step3_label_es": "Paso 3 · Tu Turno (En una Prueba de Juguete Se Quita el Lema stepA)",
            "step3_question_en": "If stepA is removed in a chain stepA → stepB → stepC, stepB fails to compile while stepC shows no error on its own line. How do you catch that stepC is compromised?",
            "step3_question_es": "Si quitas stepA en la cadena stepA → stepB → stepC, stepB falla al compilar pero stepC no marca error en su propia línea. ¿Cómo descubres que stepC está comprometido?",
            "step3_choices": [
                {"id": "a", "label_en": "Run #print axioms stepC — Lean silently attaches the red gap axiom sorryAx to stepC.", "label_es": "Corre #print axioms stepC: Lean le pega en silencio el axioma rojo de hueco sorryAx a stepC.", "correct": True},
                {"id": "b", "label_en": "Count how many lines long stepC is.", "label_es": "Cuenta cuántas líneas de largo tiene stepC.", "correct": False},
                {"id": "c", "label_en": "You cannot catch it because stepC has no compiler error.", "label_es": "No se puede detectar porque stepC no muestra error de compilación.", "correct": False},
            ],
            "step3_explain_en": "Running #print axioms stepC exposes sorryAx immediately, catching upstream gaps even when the downstream theorem's own lines look clean.",
            "step3_explain_es": "Correr #print axioms stepC destapa sorryAx al instante, atrapando huecos aguas arriba aunque las líneas del teorema final parezcan limpias.",
        },
        "micro_checks": [
            {
                "id": "m12-c1",
                "kicker_en": "What Breaks If…? · Retrieval Check 1",
                "kicker_es": "¿Qué Se Rompe Si…? · Reto de Memoria 1",
                "question_en": "Why would a skeptic run independent checkers like nanoda or lean4lean on a proof that Lean 4 already accepted?",
                "question_es": "¿Por qué alguien escéptico correría verificadores independientes como nanoda o lean4lean sobre una prueba que Lean 4 ya aceptó?",
                "choices": [
                    {
                        "id": "a",
                        "label_en": "To make the proof text shorter for a journal.",
                        "label_es": "Para hacer más corto el texto de la prueba para una revista.",
                        "correct": False,
                    },
                    {
                        "id": "b",
                        "label_en": "Because any single kernel is software that could harbor a soundness bug; replaying declarations in separate checker code tests the checker itself.",
                        "label_es": "Porque cualquier núcleo es software que puede tener un error de solidez; repetir las declaraciones en otro verificador pone a prueba al verificador mismo.",
                        "correct": True,
                    },
                    {
                        "id": "c",
                        "label_en": "Because Lean 4 cannot check theorems longer than 868 bytes.",
                        "label_es": "Porque Lean 4 no puede revisar teoremas de más de 868 bytes.",
                        "correct": False,
                    },
                ],
                "explain_en": "Just like testing a kitchen scale with a second calibrated weight, independent kernels (nanoda, lean4lean, con-leche, con-ron) check the same declarations through unrelated codebases.",
                "explain_es": "Igual que comprobar una báscula con una segunda pesa calibrada, los núcleos independientes (nanoda, lean4lean, con-leche, con-ron) revisan las mismas declaraciones con código totalmente distinto.",
            },
            {
                "id": "m12-c2",
                "kicker_en": "What Breaks If…? · Retrieval Check 2",
                "kicker_es": "¿Qué Se Rompe Si…? · Reto de Memoria 2",
                "question_en": "On Lean's natural numbers Nat, why is ∃ x : Nat, x − 5 = 0 NOT a faithful formalization of 'there is a number equal to 5'?",
                "question_es": "En los naturales Nat de Lean, ¿por qué ∃ x : Nat, x − 5 = 0 NO formaliza fielmente 'existe un número igual a 5'?",
                "choices": [
                    {
                        "id": "a",
                        "label_en": "Because truncated Nat subtraction floors at 0, so x = 0, 1, 2, 3, or 4 all witness x − 5 = 0 without equaling 5.",
                        "label_es": "Porque la resta truncada en Nat se detiene en 0, así que x = 0, 1, 2, 3 o 4 cumplen x − 5 = 0 sin ser iguales a 5.",
                        "correct": True,
                    },
                    {
                        "id": "b",
                        "label_en": "Because Nat does not include the number 5.",
                        "label_es": "Porque Nat no incluye el número 5.",
                        "correct": False,
                    },
                    {
                        "id": "c",
                        "label_en": "Because ∃ is forbidden in Lean 4.",
                        "label_es": "Porque ∃ está prohibido en Lean 4.",
                        "correct": False,
                    },
                ],
                "explain_en": "In Nat, 3 − 5 evaluates to 0, so Lean happily accepts x = 3 as a valid witness. That's why reading the formal statement itself is irreplaceable.",
                "explain_es": "En Nat, 3 − 5 da 0, así que Lean acepta felizmente x = 3 como testigo válido. Por eso leer el enunciado formal mismo es irreemplazable.",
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
