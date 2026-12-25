#!/usr/bin/env python3
"""Law 25: Cognitive-Science Learning Architecture metadata for remaining Informatico.ai tracks:
  - Time & Gravity (T.01-T.13, 13 folios)
  - Cross-Scale Essays (16 essays)
  - Toolchain Methodology Guides (proof-observatory, ai-loop)

All Spanish (`*_es`) prompts strictly use natural Mexico City `tú`-form Spanish (`es-MX`).
"""
from __future__ import annotations


def _mk(
    slug: str,
    fid: str,
    q_en: str,
    q_es: str,
    c_wrong1: tuple[str, str],
    c_right: tuple[str, str],
    c_wrong2: tuple[str, str],
    ex_en: str,
    ex_es: str,
    gloss: list[tuple[str, str, str, str, str]],
    we_title: tuple[str, str],
    we_s1: tuple[str, str],
    we_s2: tuple[str, str],
    we_q: tuple[str, str],
    we_right: tuple[str, str],
    we_w1: tuple[str, str],
    we_w2: tuple[str, str],
    we_ex: tuple[str, str],
    mc1: tuple[str, str, str, str, str, str, str, str, str, str],
    mc2: tuple[str, str, str, str, str, str, str, str, str, str],
) -> dict:
    return {
        "slug": slug,
        "folio_id": fid,
        "poe": {
            "kicker_en": "Predict Before You Play · 1-Click Intuition Check",
            "kicker_es": "Predice Antes de Jugar · Prueba Tu Intuición",
            "question_en": q_en,
            "question_es": q_es,
            "choices": [
                {"id": "a", "label_en": c_wrong1[0], "label_es": c_wrong1[1], "correct": False},
                {"id": "b", "label_en": c_right[0], "label_es": c_right[1], "correct": True},
                {"id": "c", "label_en": c_wrong2[0], "label_es": c_wrong2[1], "correct": False},
            ],
            "explain_en": ex_en,
            "explain_es": ex_es,
            "try_cta_en": "Now test your prediction in the interactive playground right below.",
            "try_cta_es": "Ahora pon a prueba tu predicción en el simulador de abajo.",
        },
        "glossary": [
            {"id": f"{slug}-g{i+1}", "symbol": sym, "term_en": te, "term_es": ts, "plain_en": pe, "plain_es": ps}
            for i, (sym, te, ts, pe, ps) in enumerate(gloss)
        ],
        "worked_example": {
            "kicker_en": "Faded Worked Example · Full → Partial → Your Turn",
            "kicker_es": "Ejemplo Resuelto Progresivo · Completo → Parcial → Tu Turno",
            "title_en": we_title[0],
            "title_es": we_title[1],
            "intro_en": "Follow the concrete step, notice the pattern, then check your own judgment.",
            "intro_es": "Sigue el paso concreto, nota el patrón y luego prueba tu criterio.",
            "step1_label_en": "Step 1 · Full Example",
            "step1_label_es": "Paso 1 · Ejemplo Completo",
            "step1_body_en": we_s1[0],
            "step1_body_es": we_s1[1],
            "step2_label_en": "Step 2 · Partial Scaffold",
            "step2_label_es": "Paso 2 · Andamiaje Parcial",
            "step2_body_en": we_s2[0],
            "step2_body_es": we_s2[1],
            "step3_label_en": "Step 3 · Your Turn",
            "step3_label_es": "Paso 3 · Tu Turno",
            "step3_question_en": we_q[0],
            "step3_question_es": we_q[1],
            "step3_choices": [
                {"id": "a", "label_en": we_w1[0], "label_es": we_w1[1], "correct": False},
                {"id": "b", "label_en": we_right[0], "label_es": we_right[1], "correct": True},
                {"id": "c", "label_en": we_w2[0], "label_es": we_w2[1], "correct": False},
            ],
            "step3_explain_en": we_ex[0],
            "step3_explain_es": we_ex[1],
        },
        "micro_checks": [
            {
                "id": f"{slug}-c1",
                "kicker_en": "What Breaks If…? · Retrieval Check 1",
                "kicker_es": "¿Qué Se Rompe Si…? · Reto de Memoria 1",
                "question_en": mc1[0],
                "question_es": mc1[1],
                "choices": [
                    {"id": "a", "label_en": mc1[2], "label_es": mc1[3], "correct": True},
                    {"id": "b", "label_en": mc1[4], "label_es": mc1[5], "correct": False},
                    {"id": "c", "label_en": mc1[6], "label_es": mc1[7], "correct": False},
                ],
                "explain_en": mc1[8],
                "explain_es": mc1[9],
            },
            {
                "id": f"{slug}-c2",
                "kicker_en": "What Breaks If…? · Retrieval Check 2",
                "kicker_es": "¿Qué Se Rompe Si…? · Reto de Memoria 2",
                "question_en": mc2[0],
                "question_es": mc2[1],
                "choices": [
                    {"id": "a", "label_en": mc2[2], "label_es": mc2[3], "correct": False},
                    {"id": "b", "label_en": mc2[4], "label_es": mc2[5], "correct": True},
                    {"id": "c", "label_en": mc2[6], "label_es": mc2[7], "correct": False},
                ],
                "explain_en": mc2[8],
                "explain_es": mc2[9],
            },
        ],
    }


def _simple_entry(slug: str, fid: str, title_en: str, title_es: str, core_en: str, core_es: str, key_sym: str) -> dict:
    return _mk(
        slug,
        fid,
        f"Before exploring {title_en}, what drives the main change when you drag the control?",
        f"Antes de explorar {title_es}, ¿qué impulsa el cambio principal cuando mueves el control?",
        ("Nothing changes until you reload the page.", "Nada cambia hasta que recargues la página."),
        (core_en, core_es),
        ("All variables stay frozen at zero.", "Todas las variables se quedan congeladas en cero."),
        f"In {fid}, adjusting the primary parameter shifts the balance directly according to {key_sym}.",
        f"En {fid}, ajustar el parámetro principal mueve el balance directamente según {key_sym}.",
        [
            (key_sym, "Core Quantity", "Cantidad Clave", f"The central quantity tracked in {fid}.", f"La cantidad central que rastreas en {fid}."),
            ("Δ", "Regime Shift", "Cambio de Régimen", "Threshold where qualitative behavior flips.", "Umbral donde cambia el comportamiento cualitativo."),
            ("T0/T1", "Evidence Tier", "Nivel de Evidencia", "Distinguishes measured facts from derived models.", "Distingue hechos medidos de modelos derivados."),
            ("FAIL", "Boundary Knockout", "Prueba de Límite", "Verifies that violating a key assumption triggers failure.", "Verifica que romper un supuesto clave dispare una falla."),
        ],
        (f"Reading {fid} Step by Step", f"Leyendo {fid} Paso a Paso"),
        (f"Start at the default operating point and note {key_sym}.", f"Empieza en el punto base y anota el valor de {key_sym}."),
        ("Push the slider across the regime boundary and compare both readouts.", "Mueve el deslizador al otro lado del umbral y compara ambos valores."),
        ("What should you check first when a model claim looks surprising?", "¿Qué conviene revisar primero cuando una afirmación del modelo sorprende?"),
        ("Whether the input sits inside the valid regime and passes its boundary test.", "Si la entrada cae dentro del régimen válido y pasa su prueba de límite."),
        ("Only the visual color of the button.", "Solo el color del botón."),
        ("Skip straight to the conclusion without testing.", "Saltar directo a la conclusión sin probar."),
        ("Checking the regime boundary and boundary knockout separates real signal from extrapolation.", "Revisar el umbral y la prueba de límite separa señal real de extrapolación."),
        (
            f"What happens if you ignore the validity boundary in {fid}?",
            f"¿Qué pasa si ignoras el límite de validez en {fid}?",
            "The approximation can fail or invert sign.",
            "La aproximación puede fallar o invertir su signo.",
            "The math stays identical everywhere.",
            "La matemática sigue idéntica en todas partes.",
            "Errors automatically cancel to zero.",
            "Los errores se cancelan solos a cero.",
            "Every model has an explicit regime where its assumptions hold.",
            "Todo modelo tiene un régimen explícito donde sus supuestos se cumplen.",
        ),
        (
            "Why compare a baseline case with a planted-defect case?",
            "¿Por qué comparar un caso base con un defecto plantado?",
            "To double the page length.",
            "Para duplicar el largo de la página.",
            "To confirm the checker can actually fail when an assumption breaks.",
            "Para confirmar que el verificador sí falla cuando se rompe un supuesto.",
            "Because baseline numbers never change.",
            "Porque los números base nunca cambian.",
            "A verifier that always passes cannot catch real errors.",
            "Un verificador que siempre pasa no puede detectar errores reales.",
        ),
    )


_SPECS: list[tuple[str, str, str, str, str, str, str]] = [
    # Time & Gravity (13)
    ("t01", "T.01", "clock-rate slope", "la pendiente del reloj", "Slower lower clocks bend free-fall trajectories downward at g.", "Los relojes más lentos abajo curvan la caída libre hacia abajo a g.", "g = 9.81 m/s²"),
    ("t02", "T.02", "GPS clock balance", "el balance GPS", "Height speeds satellite clocks up while orbital speed slows them down (net +38.6 μs/day).", "La altura adelanta el reloj satelital mientras la velocidad lo atrasa (neto +38.6 μs/día).", "+38.6 μs/d"),
    ("t03", "T.03", "Poisson potential well", "el pozo de Poisson", "More central mass deepens the 1/r potential well and steepens the time slope.", "Más masa central hunde el pozo 1/r y empina la pendiente del tiempo.", "∇²Φ = 4πGρ"),
    ("t04", "T.04", "clock interferometer", "el interferómetro de relojes", "Differential proper time across height Δh modulates fringe visibility.", "El desfase de tiempo propio por la altura Δh modula la visibilidad.", "V = |cos(Δφ/2)|"),
    ("t05", "T.05", "BMV entanglement phase", "la fase BMV", "Bringing superposed masses closer raises the gravitational phase φ.", "Acercar las masas en superposición eleva la fase gravitacional φ.", "Δφ = Gm²t/ħd"),
    ("t06", "T.06", "Diósi–Penrose collapse bound", "la cota Diósi–Penrose", "Smaller smearing radius R₀ raises predicted heating past underground bounds.", "Un radio R₀ más pequeño sube el calentamiento por encima de la cota.", "R₀"),
    ("t07", "T.07", "Page–Wootters clock", "el reloj Page–Wootters", "Conditioning on an internal clock hand slices a timeless state into evolution.", "Condicionar en una manecilla interna extrae una historia de un estado estático.", "Ĥ|Ψ⟩ = 0"),
    ("t08", "T.08", "Hawking temperature", "la temperatura de Hawking", "Growing black hole mass cools the horizon as T ∝ 1/M.", "Aumentar la masa enfría el horizonte según T ∝ 1/M.", "T_H ∝ 1/M"),
    ("t09", "T.09", "Kerr ringdown", "el eco de Kerr", "Higher spin a/M lowers damping so the ringdown chime lingers longer.", "Mayor giro a/M baja el amortiguamiento y prolonga el eco.", "a/M"),
    ("t10", "T.10", "Page curve", "la curva de Page", "Unitary entanglement entropy turns downward halfway through evaporation.", "La entropía unitaria gira hacia abajo a mitad de la evaporación.", "S(t)"),
    ("t11", "T.11", "einselection", "la einselección", "Environment coupling suppresses off-diagonal interference before pointer states.", "El entorno apaga la interferencia fuera de la diagonal antes que los estados clásicos.", "ρ_ij"),
    ("t12", "T.12", "two-clock correlation", "la correlación entre dos relojes", "A shared passing potential leaves a correlated drift across both clocks.", "Un potencial compartido deja una deriva correlacionada en ambos relojes.", "r(τ)"),
    ("t13", "T.13", "gravitational memory", "la memoria gravitacional", "A passing wave burst leaves a permanent tiny stretch offset behind.", "Un pulso de onda deja un pequeño estiramiento permanente atrás.", "Δh_mem"),
    # Cross-Scale Essays (16)
    ("barriers-pores-clocks", "ES.03", "barriers, pores & clocks", "barreras, poros y relojes", "Shrinking pore radius cuts Poiseuille flow as r⁴ while slowing diffusive transit.", "Reducir el radio del poro corta el flujo como r⁴ y frena el cruce.", "Q ∝ r⁴"),
    ("coupled-constraints-formal-proof", "ES.08", "coupled constraints", "restricciones acopladas", "Tightening two coupled bounds narrows the shared feasible window until empty.", "Apretar dos cotas acopladas estrecha la ventana compartida hasta cerrarla.", "A ∩ B"),
    ("cycle-affinity-tur-gates", "ES.12", "cycle affinity", "afinidad de ciclo", "Stronger thermodynamic drive buys directionality at higher dissipation cost.", "Mayor empuje termodinámico compra direccionalidad a mayor costo.", "A = Δμ/kT"),
    ("damping-paradox-resonance-sieve", "ES.15", "damping paradox", "paradoja del amortiguamiento", "Higher damping shrinks resonance but raises vibration above √2 frequency ratio.", "Más fricción baja la resonancia pero sube la vibración sobre √2.", "r = √2"),
    ("derived-not-measured", "ES.01", "derived vs. measured", "derivado vs. medido", "Machine-precision arithmetic still carries the full error bar of its input data.", "La aritmética exacta conserva intacta la barra de error del dato medido.", "σ_out"),
    ("diffusive-lag-penetration-sieve", "ES.14", "diffusive lag", "retardo difusivo", "Doubling slab thickness doubles resistance but quadruples arrival lag (∝ L²).", "Duplicar el espesor duplica la resistencia pero cuadruplica el retardo (∝ L²).", "τ ∝ L²/D"),
    ("embedding-winding-steric-sieve", "ES.13", "steric clearance", "holgura estérica", "A watertight mesh can still self-intersect without breaking Euler's count.", "Una malla hermética puede auto-intersecarse sin romper la cuenta de Euler.", "d_clear"),
    ("four-gate-operator-sieve", "ES.06", "four-gate sieve", "criba de cuatro compuertas", "Independent physical gates multiply down to a narrow surviving parameter band.", "Las compuertas independientes multiplican su filtro hacia una banda estrecha.", "∏ p_i"),
    ("islands-blinders-conditional-survival", "ES.04", "conditional survival", "supervivencia condicional", "Filtering rules bend entropy curves differently from unchecked growth.", "Las reglas de filtrado curvan la entropía de forma distinta al crecimiento libre.", "S_cond"),
    ("loophole-free-parallel-horizon", "ES.09", "parallel horizon", "horizonte paralelo", "Lowering bath noise opens a clear detection window below the signal threshold.", "Bajar el ruido térmico abre una ventana clara bajo el umbral de señal.", "SNR"),
    ("mesoscopic-floor", "ES.02", "mesoscopic floor", "piso mesoscópico", "Particle size tips the balance between thermal kicks and gravitational energy.", "El tamaño inclina la balanza entre agitación térmica y gravedad.", "k_B T"),
    ("multipartite-witnesses-active-clocks", "ES.10", "multipartite witnesses", "testigos multipartitos", "Witness fidelity must clear the classical separability ceiling to flag entanglement.", "La fidelidad debe superar el techo clásico para señalar entrelazamiento.", "W < 0"),
    ("porosity-throat-conductance-sieve", "ES.16", "bottleneck throats", "gargantas cuello de botella", "Pinching one series throat throttles total flow while average porosity stays high.", "Apretar una sola garganta frena el flujo aunque la porosidad media siga alta.", "G_net"),
    ("schur-complements-nuisance-identifiability", "ES.11", "nuisance identifiability", "identificabilidad", "Differencing eliminates shared baseline drift and recovers the true slope.", "Diferenciar cancela la deriva compartida y recupera la pendiente real.", "S/N"),
    ("seven-gate-crown-sieve", "ES.07", "seven-gate sieve", "criba de siete compuertas", "Stacking seven consistency gates shrinks the surviving fraction exponentially.", "Encadenar siete compuertas reduce la fracción viable exponencialmente.", "p⁷"),
    ("tensegrity-microcausality-zero-modes", "ES.05", "zero modes & rigidity", "modos cero y rigidez", "Adding struts removes floppy zero modes until the frame locks rigid.", "Añadir barras elimina modos libres hasta volver rígido el marco.", "N_0"),
    ("impedance-quarter-wave-bragg-sieve", "ES.17", "quarter-wave & Bragg sieve", "cuarto de onda y criba de Bragg", "Geometric-mean quarter-wave layers cancel reflection while periodic bilayers open a Bragg stop band.", "Una capa de cuarto de onda en media geométrica anula el reflejo y las bicapas periódicas abren una banda prohibida.", "Z_m = √(Z₁Z₂)"),
    ("how-to-trust-this", "ES.18", "provenance DAG & planted-defect gates", "grafo de procedencia y compuertas", "Separate pure Lean 4 kernel proofs from biophysical sweeps and verify every cinema layer with fail-closed planted defects.", "Separa pruebas puras en Lean 4 de barridos biofísicos y verifica cada capa fílmica con defectos sembrados.", "AND=0"),
    ("buckling-imperfection-snap-through-sieve", "ES.19", "buckling, Koiter knockdown & snap-through", "pandeo, abatimiento de Koiter y chasquido", "Doubling length quarters Euler load, tiny flaws slash subcritical shell capacity by fractional powers, and shallow arches snap with 3/4 energy release.", "Duplicar el largo reduce la carga de Euler a 1/4, fallas mínimas abaten cascarones subcríticos y los arcos someros saltan liberando 3/4 de energía.", "ΔΠ = 3/4"),
    ("fracture-size-effect-fatigue-sieve", "ES.20", "fracture size effect & Paris fatigue", "efecto de escala de fractura y fatiga", "A 4:1 notch multiplies uniaxial stress 9x, Bažant Type-2 scaling drops strength to 1/√2 at D = D₀, and +25% load cuts m = 4 fatigue life by 59%.", "Una muesca 4:1 multiplica el esfuerzo 9 veces, Bažant Tipo 2 baja la resistencia a 1/√2 en D = D₀ y +25% de carga quita 59% de vida en m = 4.", "1/√(1+β)"),
    # Toolchain Guides (2)
    ("proof-observatory", "G.01", "Lean 4 kernel gate", "compuerta del núcleo Lean 4", "Planting a sorryAx gap or custom axiom causes the tiny kernel to veto the proof.", "Plantar sorryAx o un axioma extra hace que el núcleo rechace la prueba.", "sorryAx"),
    ("ai-loop", "G.02", "AI loop gates", "compuertas del ciclo de IA", "Combining blind diff review with deterministic Python checks cuts defect escape sharply.", "Combinar revisión ciega con pruebas deterministas reduce la fuga de defectos.", "PASS/FAIL"),
]

LEARNING_TOOLS_REMAINING: dict[str, dict] = {
    slug: _simple_entry(slug, fid, ten, tes, cen, ces, sym)
    for slug, fid, ten, tes, cen, ces, sym in _SPECS
}
