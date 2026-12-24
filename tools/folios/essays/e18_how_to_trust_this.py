# -*- coding: utf-8 -*-
"""Cross-Scale Essay ES.18 · How to Trust This: Math, Physics, Cryo-EM & Cinema Together.

Pure-Python stdlib deterministic kernels and provenance-gate verifier supporting Sensei Ewok Research Lab's
4K flagship science film ("The Space Between the Breath and the Gene") and its companion explorer:
  1. Exact rational compartmental mass balance & fractional penetration bound (Nat / Fraction);
  2. Exact rational Renkin steric numerator (pore - dp)^2 vs. smooth Amsden (1999) exponential obstruction
     and separate rigid-throat admissibility cutoff c_pore = xi - dp > 0;
  3. Exact pairwise two-objective Pareto dominance partial order & co-monotonic exclusion;
  4. Four-gate cinema provenance DAG & planted-defect fail-closed verifier (untagged mesh, dropped negation
     in Whisper word_gate, omitted coda layer, missing PDB 9DW9 Chain A isolation);
paired with a 9-theorem pure Lean 4 Prelude companion (HowToTrustThis.lean, 0 imports, 0 sorry, 0 axiom)
and bilingual (EN / es-MX tu-form) monograph data for Informatico.ai ES.18 (/essays/how-to-trust-this/).
"""
from __future__ import annotations

from decimal import Decimal, InvalidOperation
from fractions import Fraction
import math
from pathlib import Path
import re
import shutil
import subprocess
import time

CODE = "ES.18"
SLUG = "how-to-trust-this"
PLATE_SLUG = "essay18"

_SUB_SUP_DIGITS = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁻₀₁₂₃₄₅₆₇₈₉", "0123456789-0123456789")
_NUM_RE = re.compile(r"(?<![A-Za-z])[-−]?\d+(?:,\d{3})*(?:\.\d+)?(?:[eE][-−+]?\d+)?")
_ELAN_SHIM_WARN_RE = re.compile(
    r"^warning:\s+failed to query latest release,\s+using existing version\s+'[^']+'$",
)


def _filter_elan_shim_output(text: str) -> str:
    kept: list[str] = []
    for raw in text.splitlines():
        line = raw.strip()
        if not line or _ELAN_SHIM_WARN_RE.match(line):
            continue
        kept.append(raw)
    return "\n".join(kept).strip()


def extract_number_tokens(text: str) -> list[str]:
    """Extract normalized numeric tokens from prose or table cells for bilingual parity checks."""
    norm = text.translate(_SUB_SUP_DIGITS).replace("−", "-")
    tokens: list[str] = []
    for match in _NUM_RE.finditer(norm):
        raw = match.group(0).replace(",", "")
        try:
            tokens.append(format(Decimal(raw).normalize(), "f"))
        except InvalidOperation:
            tokens.append(raw)
    return sorted(tokens)


# ---------------------------------------------------------------------------
# 1. Exact Compartmental Conservation Kernel (Gate 1)
# ---------------------------------------------------------------------------

def evaluate_compartment_balance(
    generations: list[tuple[int, int, int, int]],
) -> dict[str, object]:
    """Verify exact integer conservation dep = clr + trp + pen per generation and across totals."""
    if not generations:
        raise ValueError("generations list must be non-empty")
    tot_dep = tot_clr = tot_trp = tot_pen = 0
    for idx, (dep, clr, trp, pen) in enumerate(generations):
        if min(dep, clr, trp, pen) < 0:
            raise ValueError(f"generation {idx} contains negative compartment count")
        if dep != clr + trp + pen:
            raise ValueError(f"generation {idx} violates dep = clr + trp + pen")
        tot_dep += dep
        tot_clr += clr
        tot_trp += trp
        tot_pen += pen
    frac = Fraction(tot_pen, tot_dep) if tot_dep > 0 else Fraction(0, 1)
    return {
        "generations": len(generations),
        "total_deposited": tot_dep,
        "total_cleared": tot_clr,
        "total_trapped": tot_trp,
        "total_penetrated": tot_pen,
        "conserved": tot_dep == tot_clr + tot_trp + tot_pen,
        "bounded": tot_pen <= tot_dep,
        "penetrated_fraction_exact": f"{frac.numerator}/{frac.denominator}",
        "penetrated_fraction": float(frac),
    }


# ---------------------------------------------------------------------------
# 2. Renkin Cutoff vs. Amsden Exponential Reconciliation Kernel (Gate 2)
# ---------------------------------------------------------------------------

def evaluate_renkin_vs_amsden(
    diameter_nm: int | Fraction,
    pore_nm: int | Fraction,
    fiber_radius_nm: float = 3.5,
) -> dict[str, object]:
    """Compare exact rational Renkin steric fraction ((pore - dp)/pore)^2 against Amsden (1999) exponential."""
    dp = Fraction(diameter_nm)
    xi = Fraction(pore_nm)
    if dp <= 0 or xi <= 0:
        raise ValueError("diameter_nm and pore_nm must be strictly positive")
    c_pore = xi - dp
    rigid_pass = c_pore > 0
    renkin_num = (xi - dp) * (xi - dp) if rigid_pass else Fraction(0, 1)
    renkin_ratio = renkin_num / (xi * xi)
    rp_f = float(dp) / 2.0
    xi_f = float(xi)
    amsden_ratio = math.exp(-math.pi * (((rp_f + fiber_radius_nm) / (xi_f + 2.0 * fiber_radius_nm)) ** 2))
    return {
        "diameter_nm": float(dp),
        "pore_nm": float(xi),
        "c_pore_nm": float(c_pore),
        "rigid_throat_pass": rigid_pass,
        "renkin_ratio_exact": f"{renkin_ratio.numerator}/{renkin_ratio.denominator}",
        "renkin_ratio": float(renkin_ratio),
        "amsden_ratio": round(amsden_ratio, 10),
        "amsden_positive_above_cutoff": (not rigid_pass) and (amsden_ratio > 0.0),
    }


# ---------------------------------------------------------------------------
# 3. Pareto Dominance & Co-Monotonic Exclusion Kernel (Gate 3)
# ---------------------------------------------------------------------------

def pareto_dominates(a: tuple[int, int], b: tuple[int, int]) -> bool:
    """Strict two-objective maximization dominance on integer-scaled pairs."""
    return b[0] <= a[0] and b[1] <= a[1] and (b[0] < a[0] or b[1] < a[1])


def extract_pareto_frontier(points: list[tuple[int, int]]) -> list[tuple[int, int]]:
    """Return exact non-dominated subset under strict two-objective maximization."""
    frontier: list[tuple[int, int]] = []
    for i, pt in enumerate(points):
        dominated = any(i != j and pareto_dominates(other, pt) for j, other in enumerate(points))
        if not dominated:
            frontier.append(pt)
    return frontier


# ---------------------------------------------------------------------------
# 4. Four-Gate Cinema Provenance DAG & Planted-Defect Simulator (Gate 4)
# ---------------------------------------------------------------------------

def evaluate_provenance_dag_gates(
    *,
    all_meshes_tagged: bool = True,
    negations_preserved: bool = True,
    coda_covers_all_invented: bool = True,
    pdb_9dw9_chain_a_only: bool = True,
    planted_defect: str | None = None,
) -> dict[str, object]:
    """Evaluate the 4 deterministic film provenance gates, failing closed on any defect."""
    gates = {
        "grounding_guard_tags": bool(all_meshes_tagged),
        "whisper_negation_gate": bool(negations_preserved),
        "coda_element_coverage": bool(coda_covers_all_invented),
        "pdb_9dw9_chain_a_isolation": bool(pdb_9dw9_chain_a_only),
    }
    if planted_defect == "untagged_mesh":
        gates["grounding_guard_tags"] = False
    elif planted_defect == "dropped_negation":
        gates["whisper_negation_gate"] = False
    elif planted_defect == "omitted_coda_item":
        gates["coda_element_coverage"] = False
    elif planted_defect == "bovine_pka_leak":
        gates["pdb_9dw9_chain_a_isolation"] = False
    elif planted_defect is not None:
        raise ValueError(f"Unknown planted defect: {planted_defect!r}")

    failed = [k for k, ok in gates.items() if not ok]
    return {
        "gates": gates,
        "failed_gates": failed,
        "composite_pass": len(failed) == 0,
        "planted_defect": planted_defect,
    }


def audit_lean_companion(lean_path: Path | None = None) -> dict[str, object]:
    """Verify HowToTrustThis.lean has >= 9 theorems, zero sorry/axiom/Float, and compiles cleanly if lean is installed."""
    root = Path(__file__).resolve().parents[3]
    target = lean_path or (root / "skills" / "essays" / SLUG / "HowToTrustThis.lean")
    if not target.is_file():
        raise FileNotFoundError(f"Missing Lean 4 companion: {target}")
    src = target.read_text(encoding="utf-8")
    code = re.sub(r"/--?.*?-/", "", src, flags=re.S)
    code = re.sub(r"--.*?$", "", code, flags=re.M)
    for bad in ("sorry", "sorryAx", "admit", "axiom", "Float", "native_decide"):
        if re.search(rf"\b{bad}\b", code):
            raise AssertionError(f"Forbidden token {bad!r} in {target.name}")
    theorems = re.findall(r"\btheorem\s+(\w+)", code)
    if len(theorems) < 9:
        raise AssertionError(f"Expected >= 9 theorems in {target.name}, found {len(theorems)}")

    lean_bin = shutil.which("lean")
    compiled = False
    axioms_clean = False
    elapsed_s = 0.0
    if lean_bin:
        import tempfile
        t0 = time.monotonic()
        res = subprocess.run([lean_bin, str(target)], capture_output=True, text=True, encoding="utf-8", timeout=60)
        err = _filter_elan_shim_output((res.stdout or "") + "\n" + (res.stderr or ""))
        if res.returncode != 0 or err:
            raise AssertionError(f"Lean 4 check failed on {target.name}: exit={res.returncode} {err}")
        audit_lines = [src, "", "-- Automated axiom audit"] + [
            f"#print axioms HowToTrustThis.{name}" for name in theorems
        ]
        with tempfile.NamedTemporaryFile("w", suffix=".lean", encoding="utf-8", delete=False) as tf:
            tf.write("\n".join(audit_lines) + "\n")
            tmp_path = Path(tf.name)
        try:
            ax_res = subprocess.run([lean_bin, str(tmp_path)], capture_output=True, text=True, encoding="utf-8", timeout=60)
        finally:
            tmp_path.unlink(missing_ok=True)
        elapsed_s = round(time.monotonic() - t0, 2)
        ax_out = _filter_elan_shim_output((ax_res.stdout or "") + "\n" + (ax_res.stderr or ""))
        if ax_res.returncode != 0:
            raise AssertionError(f"Lean 4 axiom audit failed on {target.name}: {ax_out}")
        for bad_ax in ("Classical.choice", "sorryAx", "Lean.ofReduceBool", "Lean.trustCompiler"):
            if bad_ax in ax_out:
                raise AssertionError(f"Disallowed Lean 4 axiom {bad_ax!r} detected in {target.name}:\n{ax_out}")
        compiled = True
        axioms_clean = True
    return {
        "file": target.name,
        "theorems": len(theorems),
        "theorem_names": theorems,
        "compiled_with_lean": compiled,
        "axioms_clean": axioms_clean,
        "elapsed_s": elapsed_s,
    }


# ---------------------------------------------------------------------------
# Bilingual Monograph Specification (EN / es-MX tu-form, numeric-parity exact)
# ---------------------------------------------------------------------------

ESSAY: dict = {
    "code": CODE,
    "slug": SLUG,
    "skill_dir": SLUG,
    "verifier": "verify_essay_how_to_trust_this.py",
    "plate": PLATE_SLUG,
    "plate_slug": PLATE_SLUG,
    "date": "2026-12-22",
    "published": "2026-12-22",
    "instrument": {"kind": "trust_provenance_dag"},
    "instrument_kind": "trust_provenance_dag",
    "kicker_en": "Cross-Scale Essay · ES.18 · Movement VI · Formal Proofs, Biophysics & Grounded Cinema",
    "kicker_es": "Ensayo entre Escalas · ES.18 · Movimiento VI · Pruebas Formales, Biofísica y Cine Verificable",
    "reading_time_en": "13 min read",
    "reading_time_es": "13 min de lectura",
    "seo": (
        "How to Trust This: Math, Physics, Cryo-EM & Film",
        "How formal Lean proofs, mucus transport equations, cryo-EM coordinates, and planted-defect cinema gates separate measured data from drawn layers.",
        "Cómo Confiar en Esto: Matemática, Física y Cine",
        "Cómo pruebas en Lean, ecuaciones de transporte en moco, coordenadas crio-ME y compuertas con defectos sembrados separan datos reales de dibujos.",
    ),
    "title_en": "How to Trust This: Bringing Formal Proofs, Transport Physics, Cryo-EM, and Cinema Into One Verifiable Chain",
    "title_es": "Cómo Confiar en Esto: Reunir Pruebas Formales, Física de Transporte, Crio-ME y Cine en Una Cadena Verificable",
    "standfirst_en": (
        "A science film can move a viewer in 150 seconds and still mislead them in 1 second if imagined color poses as "
        "measured data or a theorem about arithmetic poses as clinical proof. Here we trace the complete 4-gate chain "
        "behind our 4K airway-barrier film: 9 pure Lean 4 theorems, 2268 deterministic transport evaluations, 3 frozen "
        "cryo-EM structures, and 4 planted-defect checks that refuse to pass whenever one link breaks."
    ),
    "standfirst_es": (
        "Una película científica puede conmover en 150 segundos y aun así confundir en 1 segundo si un color imaginado "
        "finge ser dato medido o un teorema aritmético finge ser prueba clínica. Aquí trazamos la cadena completa de "
        "4 compuertas detrás de nuestra película 4K sobre la barrera aérea: 9 teoremas puros en Lean 4, 2268 "
        "evaluaciones deterministas de transporte, 3 estructuras crio-ME congeladas y 4 pruebas con defectos sembrados "
        "que fallan de inmediato si se rompe un solo eslabón."
    ),
    "card_dek_en": (
        "Two-column split between 9 pure Lean 4 invariants and 2268 mucus-diffusion sweeps, Renkin vs. Amsden "
        "reconciliation, cryo-EM Chain A isolation, and a 4-gate planted-defect cinema provenance sandbox."
    ),
    "card_dek_es": (
        "Separación en dos columnas entre 9 invariantes puros en Lean 4 y 2268 barridos en moco, conciliación Renkin "
        "frente a Amsden, aislamiento de Cadena A en crio-ME y un simulador de 4 compuertas con defectos sembrados."
    ),
    "plate_caption_en": (
        "Plate ES.18 (zero-text 5-color studio palette triptych). Left: 4-node provenance DAG linking cryo-EM files, "
        "Lean 4 kernel proofs, Whisper negation checks, and Coda Drain coverage. Center: Renkin hard cutoff vs. "
        "Amsden smooth obstruction across particle diameter. Right: Pareto dominance boundary separating passing "
        "from stalled scale-comparison beads."
    ),
    "plate_caption_es": (
        "Lámina ES.18 (tríptico sin texto con paleta de 5 colores de estudio). Izquierda: grafo de procedencia de "
        "4 nodos que une archivos crio-ME, pruebas del núcleo Lean 4, revisión de negaciones en Whisper y cobertura "
        "del drenaje coda. Centro: corte rígido de Renkin frente a obstrucción suave de Amsden según el diámetro. "
        "Derecha: frontera de Pareto que separa esferas de comparación que pasan de las que se detienen."
    ),
    "predict": {
        "question_en": (
            "Before scrolling: suppose a 120 nm neutral bead approaches an assumed 110 nm mucus mesh pore. Under "
            "Amsden's smooth exponential obstruction formula, D_steric / D_0 is still positive (~0.40), whereas a "
            "rigid-throat cutoff gives exactly 0. What happens if a visualization hides that distinction?"
        ),
        "question_es": (
            "Antes de bajar: supón que una esfera neutra de 120 nm llega a un poro supuesto de moco de 110 nm. Bajo "
            "la exponencial suave de Amsden, D_steric / D_0 sigue siendo positivo (~0.40), mientras un corte de "
            "garganta rígida da exactamente 0. ¿Qué ocurre si una visualización oculta esa diferencia?"
        ),
        "answer": "b",
        "choices": [
            {
                "id": "a",
                "en": "Both formulas predict identical arrest, so the choice of formula never matters.",
                "es": "Ambas fórmulas predicen la misma detención, así que elegir una u otra no cambia nada.",
            },
            {
                "id": "b",
                "en": "A smooth exponential tail alone can make a pore-caged bead look mobile unless a separate rigid-throat gate is disclosed.",
                "es": "Una cola exponencial suave sola puede hacer parecer móvil una esfera atrapada si no declaras aparte la compuerta de garganta rígida.",
            },
            {
                "id": "c",
                "en": "Lean 4 decides which formula matches human cystic fibrosis sputum in vivo.",
                "es": "Lean 4 decide qué fórmula coincide in vivo con el esputo humano en fibrosis quística.",
            },
        ],
        "explain_en": (
            "Choice B is right. Amsden's exponential stays strictly positive for every diameter, whereas Renkin's "
            "(pore - d)^2 factor hits 0 at d = pore. Lean 4 checks the algebra of the Renkin cutoff and conservation "
            "laws; it never decides which hydrogel model describes real patient sputum."
        ),
        "explain_es": (
            "La opción B es correcta. La exponencial de Amsden sigue siendo positiva para todo diámetro, mientras el "
            "factor (poro - d)^2 de Renkin llega a 0 en d = poro. Lean 4 comprueba el álgebra del corte de Renkin y "
            "la conservación; nunca decide qué modelo de hidrogel describe el esputo real de una persona."
        ),
    },
    "sections": [
        {
            "id": "sec-intuition",
            "short_en": "I · Why Trust Breaks",
            "short_es": "I · Por Qué Se Rompe",
            "h2_en": "I. Everyday Intuition: Why One Hidden Layer Can Flip the Whole Story",
            "h2_es": "I. Intuición Cotidiana: Por Qué Una Capa Oculta Cambia Toda la Historia",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Imagine a friend hands you a 4K film about the microscopic space between a breath of air and "
                        "a single salt channel inside a lung cell. Every frame looks crystalline. Glowing strands drift "
                        "in deep slate navy; copper beads glide or halt; a pale protein turns slowly in raking light. "
                        "Your first question should not be whether it looks beautiful. Your first question should be: "
                        "which pixels came from measured coordinates, which trajectories came from a checked equation, "
                        "and which parts were drawn so a human eye could read the scene?"
                    ),
                    "es": (
                        "Imagina que alguien te muestra una película 4K sobre el espacio microscópico entre una "
                        "respiración y un canal de sal en una célula pulmonar. Cada cuadro luce nítido. Hebras "
                        "translúcidas flotan en azul marino; esferas cobrizas avanzan o se detienen; una proteína "
                        "pálida gira bajo luz rasante. Tu primera pregunta no debería ser si se ve bonita, sino qué "
                        "píxeles vienen de coordenadas medidas, qué trayectorias salen de una ecuación comprobada y "
                        "qué elementos se dibujaron para que el ojo humano entienda la escena."
                    ),
                },
                {
                    "type": "bridge",
                    "kicker_en": "Plain-Language Core · The Five-Step Trust Ladder",
                    "kicker_es": "Núcleo en Lenguaje Claro · La Escalera de Confianza de Cinco Pasos",
                    "paras": [
                        (
                            "Step 1 (Intuition): Separate what was measured from what was drawn, using 5 exclusive colors so no hue carries two meanings. Step 2 (Exact algebra): Verify conservation, hard steric cutoffs, and Pareto dominance in a small Lean 4 kernel with 0 sorry placeholders. Step 3 (Physics model): Run a fixed 2268-point transport sweep and audit it with a zero-shared-import script. Step 4 (Cinema gates): Refuse to render untagged meshes, reject any spoken take that drops a negation like cannot, and peel away every invented layer on screen in the closing coda. Step 5 (Limits): Print in plain words what neither the proof nor the model covers.",
                            "Paso 1 (Intuición): Separa lo medido de lo dibujado usando 5 colores exclusivos para que ningún tono tenga dos significados. Paso 2 (Álgebra exacta): Verifica conservación, cortes estéricos y dominancia de Pareto en un núcleo pequeño de Lean 4 con 0 huecos sorry. Paso 3 (Modelo físico): Ejecuta un barrido fijo de 2268 puntos y audítalo con un script sin importaciones compartidas. Paso 4 (Compuertas de cine): Rechaza mallas sin etiqueta, descarta cualquier toma hablada que pierda una negación como cannot y retira cada capa inventada en la coda final. Paso 5 (Límites): Declara con claridad qué no cubre ni la prueba ni el modelo.",
                        ),
                    ],
                },
            ],
        },
        {
            "id": "sec-two-column",
            "short_en": "II · Two Columns",
            "short_es": "II · Dos Columnas",
            "h2_en": "II. The Two-Column Split: What Lean 4 Verifies vs. What Transport Physics Estimates",
            "h2_es": "II. La Separación en Dos Columnas: Qué Verifica Lean 4 Frente a Qué Estima la Física",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Bringing pure mathematics and biology onto the same page creates one tempting trap: borrowing "
                        "the certainty of a formal proof to bless an empirical approximation. We prevent that slip "
                        "structurally. Column A contains 9 pure Lean 4 Prelude theorems compiled with zero external "
                        "libraries, zero Float arithmetic, and zero Classical.choice. Column B contains deterministic "
                        "model_value transport sweeps and cryo-EM experimental coordinates that carry physical "
                        "assumptions and resolution limits."
                    ),
                    "es": (
                        "Reunir matemática pura y biología en la misma página crea una trampa tentadora: pedir "
                        "prestada la certeza de una prueba formal para bendecir una aproximación empírica. Evitamos "
                        "ese desliz de raíz. La Columna A contiene 9 teoremas puros en Lean 4 Prelude compilados sin "
                        "bibliotecas externas, sin aritmética Float y sin Classical.choice. La Columna B contiene "
                        "barridos deterministas model_value y coordenadas experimentales crio-ME con supuestos físicos "
                        "y límites de resolución."
                    ),
                },
                {
                    "type": "table",
                    "caption_en": "Table 1 · Strict Two-Column Epistemic Boundary (Formal Kernel vs. Empirical & Model Layers)",
                    "caption_es": "Tabla 1 · Frontera Epistémica Estricta en Dos Columnas (Núcleo Formal frente a Capas Empíricas)",
                    "headers_en": ["Layer", "Column A · Lean 4 Kernel (Constructive)", "Column B · Biophysics & Cryo-EM (Model / Measured)"],
                    "headers_es": ["Capa", "Columna A · Núcleo Lean 4 (Constructivo)", "Columna B · Biofísica y Crio-ME (Modelo / Medido)"],
                    "rows": [
                        [
                            ("Compartment balance", "Balance compartimental"),
                            ("dep = clr + trp + pen across all airway generations implies total penetrated <= total deposited.", "dep = clr + trp + pen en todas las generaciones aéreas implica penetrado total <= depositado total."),
                            ("Illustrative 3-generation split (1000 deposited -> 220 penetrated = 11/50) does not predict individual lung deposition.", "Reparto ilustrativo en 3 generaciones (1000 depositados -> 220 penetrados = 11/50) no predice depósito pulmonar individual."),
                        ],
                        [
                            ("Steric obstruction", "Obstrucción estérica"),
                            ("renkinNum(dp, pore) = (pore - dp)^2 hits 0 at dp >= pore, decreases with dp, and stays <= pore^2.", "renkinNum(dp, pore) = (pore - dp)^2 vale 0 para dp >= pore, decrece con dp y cumple <= pore^2."),
                            ("Amsden (1999) exponential stays positive at 120 nm in a 110 nm pore (~0.40), so a separate rigid-throat gate c_pore = xi - dp > 0 marks hard caging.", "La exponencial de Amsden (1999) sigue positiva en 120 nm dentro de un poro de 110 nm (~0.40), así que una compuerta aparte c_pore = xi - dp > 0 marca el bloqueo rígido."),
                        ],
                        [
                            ("Pareto exclusion", "Exclusión de Pareto"),
                            ("Strict two-objective dominance is irreflexive, transitive, and excludes any larger-parameter point with a strict drop under antitone objectives.", "La dominancia estricta de dos objetivos es irreflexiva, transitiva y excluye todo punto mayor con caída estricta bajo objetivos antítonos."),
                            ("2268 Amsden-regime evaluations (sha256: 625b5aaa) and 924 Renkin-shear evaluations remain kind: model_value, never clinical recommendations.", "2268 evaluaciones en régimen Amsden (sha256: 625b5aaa) y 924 en Renkin-corte siguen siendo kind: model_value, nunca recomendaciones clínicas."),
                        ],
                        [
                            ("Provenance & cryo-EM", "Procedencia y crio-ME"),
                            ("4-gate AND receipt is veto-monotone: any single false gate forces composite_pass = false.", "El recibo AND de 4 compuertas es monótono al veto: una sola compuerta falsa fuerza composite_pass = false."),
                            ("PDB 5UAK (3.87 A), 8EIQ (3.00 A, E1371Q disclosed), and 9DW9 (2.81 A, Chain A isolated excluding bovine PKA-C) are separate frozen snapshots.", "PDB 5UAK (3.87 A), 8EIQ (3.00 A, E1371Q declarado) y 9DW9 (2.81 A, solo Cadena A sin PKA-C bovina) son instantáneas congeladas separadas."),
                        ],
                    ],
                },
            ],
        },
        {
            "id": "sec-reconciliation",
            "short_en": "III · Renkin vs Amsden",
            "short_es": "III · Renkin y Amsden",
            "h2_en": "III. Reconciling Renkin's Hard Throat With Amsden's Smooth Hydrogel",
            "h2_es": "III. Conciliar la Garganta Rígida de Renkin Con el Hidrogel Suave de Amsden",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Why do two valid physics papers disagree right at the pore edge? In a rigid cylindrical pore "
                        "of diameter xi, steric partitioning scales as (1 - dp / xi)^2 and drops cleanly to 0 the "
                        "moment dp reaches xi. In a random polymer mesh modeled by Amsden (1999) with fiber radius "
                        "r_f = 3.5 nm, local spacing fluctuates around mean xi, so the obstruction factor "
                        "exp(-pi * ((dp / 2 + r_f) / (xi + 2 * r_f))^2) decays smoothly without vanishing at dp = xi. "
                        "For dp = 40 nm in xi = 110 nm, Renkin gives 49/121 (~0.4050) and Amsden gives ~0.8810. For "
                        "dp = 120 nm in xi = 110 nm, Renkin gives exactly 0/1 while Amsden still gives ~0.3964."
                    ),
                    "es": (
                        "¿Por qué dos artículos sólidos de física discrepan justo en el borde del poro? En un poro "
                        "cilíndrico rígido de diámetro xi, el particionamiento estérico escala como (1 - dp / xi)^2 y "
                        "cae a 0 justo cuando dp alcanza xi. En una malla polimérica aleatoria modelada por Amsden "
                        "(1999) con radio de fibra r_f = 3.5 nm, el espaciado local fluctúa alrededor de la media xi, "
                        "así que exp(-pi * ((dp / 2 + r_f) / (xi + 2 * r_f))^2) decae suavemente sin anularse en "
                        "dp = xi. Para dp = 40 nm en xi = 110 nm, Renkin da 49/121 (~0.4050) y Amsden ~0.8810. Para "
                        "dp = 120 nm en xi = 110 nm, Renkin da exactamente 0/1 mientras Amsden aún da ~0.3964."
                    ),
                },
                {
                    "type": "analogy",
                    "kicker_en": "Structural Analogy · Rigid Sieve vs. Woven Net",
                    "kicker_es": "Analogía Estructural · Tamiz Rígido frente a Red Tejida",
                    "paras": [
                        (
                            "Think of comparing a drilled brass plate (Renkin) against a flexible fishing net (Amsden). A marble wider than a drilled hole stops dead at 0 passage. In a flexible net, a bead slightly larger than the average opening still has a non-zero chance of finding a wider gap—unless you also enforce a separate hard-throat admissibility gate. Showing both numbers side by side keeps the Honest Stall beat in Shot 4 honest about which physical assumption produced the halt.",
                            "Piensa en comparar una placa metálica perforada (Renkin) con una red tejida flexible (Amsden). Una canica más ancha que un agujero rígido se detiene en 0 paso. En una red flexible, una esfera apenas mayor que el hueco promedio aún puede hallar una abertura más amplia, salvo que añadas aparte una compuerta rígida. Mostrar ambos números lado a lado mantiene honesta la detención de la Toma 4.",
                        ),
                    ],
                },
            ],
        },
        {
            "id": "sec-cinema-gates",
            "short_en": "IV · Cinema Gates",
            "short_es": "IV · Compuertas de Cine",
            "h2_en": "IV. Four Planted-Defect Gates That Keep Cinema Honest",
            "h2_es": "IV. Cuatro Compuertas Con Defectos Sembrados Que Mantienen Honesto al Cine",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "A verifier that has only ever printed PASS reveals nothing about its own teeth. Every script "
                        "in our film chain is tested with a planted-defect control that MUST fail closed (exit 1): "
                        "(1) grounding_guard refuses to render a Blender frame if even 1 visible object lacks a "
                        "sourced(...) or invented(...) tag; (2) Whisper word_gate fails any spoken take whose word "
                        "error rate exceeds 0.10 or that drops or adds a negation such as turning cannot into can; "
                        "(3) studio_check coda fails if any invented object on screen is left unnamed in the closing "
                        "honest note; and (4) the structural loader aborts if PDB 9DW9 includes bovine PKA-C chain G "
                        "beside human CFTR Chain A."
                    ),
                    "es": (
                        "Un verificador que solo ha impreso PASS no revela si tiene dientes. Cada script de nuestra "
                        "cadena fílmica se prueba con un defecto sembrado que DEBE fallar cerrado (salida 1): "
                        "(1) grounding_guard rechaza renderizar un cuadro en Blender si 1 solo objeto visible carece "
                        "de etiqueta sourced(...) o invented(...); (2) word_gate con Whisper rechaza cualquier toma "
                        "con tasa de error mayor a 0.10 o que pierda o agregue una negación como volver cannot en "
                        "can; (3) studio_check coda falla si algún elemento inventado en pantalla queda sin nombrar "
                        "en la nota honesta final; y (4) el cargador estructural aborta si PDB 9DW9 incluye la cadena "
                        "G de PKA-C bovina junto a la Cadena A humana de CFTR."
                    ),
                },
            ],
        },
        {
            "id": "sec-limits",
            "short_en": "V · Explicit Limits",
            "short_es": "V · Límites Explícitos",
            "h2_en": "V. What This Chain Does Not Cover — and Why Saying So Is the Point",
            "h2_es": "V. Qué No Cubre Esta Cadena — y Por Qué Decirlo Es el Punto",
            "blocks": [
                {
                    "type": "p",
                    "en": (
                        "Explicit does_not_cover list: neither our 9 Lean 4 theorems nor our 2268-point transport "
                        "sweep models person-to-person sputum heterogeneity, extracellular DNA and actin bundles, "
                        "charge heterogeneity across mucin chains, apical tight-junction or endosomal crossing, "
                        "immune tolerability, or clinical efficacy. Public registry entries NCT05668741 (VX-522, "
                        "COMPLETED, enrollment 26) and NCT06515002 (BI 3720931, TERMINATED due to sponsor decision, "
                        "enrollment 5) appear strictly as non-coordinate context notes because particle diameter and "
                        "zeta potential are not stated in public trial records."
                    ),
                    "es": (
                        "Lista explícita does_not_cover: ni nuestros 9 teoremas en Lean 4 ni el barrido de 2268 "
                        "puntos modelan la heterogeneidad del esputo entre personas, haces de ADN extracelular y "
                        "actina, variación de carga en mucinas, cruce de uniones estrechas o endosomas, tolerabilidad "
                        "inmune ni eficacia clínica. Los registros públicos NCT05668741 (VX-522, COMPLETED, 26 "
                        "participantes) y NCT06515002 (BI 3720931, TERMINATED por decisión del patrocinador, 5 "
                        "participantes) aparecen solo como notas de contexto sin coordenadas porque el diámetro y el "
                        "potencial zeta no figuran en los registros públicos."
                    ),
                },
            ],
        },
    ],
    "sidenotes": [
        {
            "label_en": "Sidenote 1 · Lean 4 Kernel Axioms & Zero-Sorry Audit",
            "label_es": "Nota al Margen 1 · Axiomas del Núcleo Lean 4 y Cero Sorry",
            "en": (
                "HowToTrustThis.lean (9 constructive theorems, audited via #print axioms) and the delivery-barrier "
                "invariants in senseiewok/math (25 theorems verified in CI) compile under Lean 4 using strictly "
                "['Quot.sound', 'propext']—zero Classical.choice, zero Float, zero native_decide, and zero sorry."
            ),
            "es": (
                "HowToTrustThis.lean (9 teoremas constructivos, auditados con #print axioms) y los invariantes de "
                "barrera de entrega en senseiewok/math (25 teoremas verificados en CI) compilan en Lean 4 usando "
                "solo ['Quot.sound', 'propext']: cero Classical.choice, cero Float, cero native_decide y cero sorry."
            ),
        },
        {
            "label_en": "Sidenote 2 · Cryo-EM Structural Caveats (5UAK, 8EIQ, 9DW9)",
            "label_es": "Nota al Margen 2 · Aclaraciones Estructurales Crio-ME (5UAK, 8EIQ, 9DW9)",
            "en": (
                "PDB 5UAK is dephosphorylated ATP-free wild-type CFTR (3.87 A). PDB 8EIQ is F508del CFTR bound to "
                "elexacaftor, tezacaftor, ivacaftor, and ATP carrying the engineered E1371Q substitution (3.00 A). "
                "PDB 9DW9 (2.81 A) co-resolves human E1371Q CFTR (Chain A) with bovine PKA-C (Chain G); film "
                "renders isolate Chain A only and cut between entries with zero morphing."
            ),
            "es": (
                "PDB 5UAK es CFTR silvestre desfosforilado sin ATP (3.87 A). PDB 8EIQ es CFTR F508del unido a "
                "elexacaftor, tezacaftor, ivacaftor y ATP con la sustitución diseñada E1371Q (3.00 A). PDB 9DW9 "
                "(2.81 A) co-resuelve CFTR humano E1371Q (Cadena A) con PKA-C bovina (Cadena G); los cuadros "
                "aíslan solo la Cadena A y cortan entre entradas sin transformación."
            ),
        },
        {
            "label_en": "Sidenote 3 · ClinicalTrials.gov NLM Attribution & Non-Clinical Boundary",
            "label_es": "Nota al Margen 3 · Atribución NLM de ClinicalTrials.gov y Límite No Clínico",
            "en": (
                "ClinicalTrials.gov does not evaluate safety or efficacy; listing on the registry does not denote "
                "government endorsement. Research and verification education only."
            ),
            "es": (
                "ClinicalTrials.gov no evalúa la seguridad ni la eficacia; figurar en el registro no implica "
                "respaldo gubernamental. Solo investigación y educación en verificación."
            ),
        },
    ],
    "sources": [
        {
            "id": "ES18-MOURA2021",
            "citation": "Moura, L. de, & Ullrich, S. — The Lean 4 Theorem Prover and Programming Language, Automated Deduction – CADE 28, Lecture Notes in Computer Science 12699, 625–635",
            "doi": "10.1007/978-3-030-79876-5_37",
            "year": 2021,
            "role_en": "Primary reference for the Lean 4 dependent-type proof assistant and small trusted kernel.",
            "role_es": "Referencia primaria del asistente de pruebas Lean 4 y su pequeño núcleo verificador.",
        },
        {
            "id": "ES18-TOOBYSMITH2025",
            "citation": "Tooby-Smith, J. — HepLean: Digitalising high energy physics, Computer Physics Communications 308, 109457",
            "doi": "10.1016/j.cpc.2024.109457",
            "year": 2025,
            "role_en": "Precedent for machine-checked physics formalizations in Lean 4.",
            "role_es": "Precedente de formalizaciones físicas verificadas por máquina en Lean 4.",
        },
        {
            "id": "ES18-LIU2017",
            "citation": "Liu, F., Zhang, Z., Csanády, L., Gadsby, D. C., & Chen, J. — Molecular Structure of the Human CFTR Ion Channel, Cell 169(1), 85–95",
            "doi": "10.1016/j.cell.2017.02.024",
            "year": 2017,
            "role_en": "Cryo-EM coordinates for dephosphorylated ATP-free human CFTR (PDB 5UAK).",
            "role_es": "Coordenadas crio-ME de CFTR humano desfosforilado sin ATP (PDB 5UAK).",
        },
        {
            "id": "ES18-ZHANG2018",
            "citation": "Zhang, Z., Liu, F., & Chen, J. — Molecular structure of the ATP-bound, phosphorylated human CFTR, Proceedings of the National Academy of Sciences 115(50), 12757–12762",
            "doi": "10.1073/pnas.1815287115",
            "year": 2018,
            "role_en": "Cryo-EM structure of phosphorylated ATP-bound human CFTR (PDB 6MSM, E1371Q context).",
            "role_es": "Estructura crio-ME de CFTR humano fosforilado con ATP (PDB 6MSM, contexto E1371Q).",
        },
        {
            "id": "ES18-FIEDORCZUK2022",
            "citation": "Fiedorczuk, K., & Chen, J. — Molecular structures reveal synergistic rescue of Δ508 CFTR by Trikafta modulators, Science 378(6617), 284–290",
            "doi": "10.1126/science.ade2216",
            "year": 2022,
            "role_en": "Cryo-EM coordinates for triple-modulator-bound F508del/E1371Q CFTR (PDB 8EIQ).",
            "role_es": "Coordenadas crio-ME de CFTR F508del/E1371Q con moduladores triples (PDB 8EIQ).",
        },
        {
            "id": "ES18-BUTTON2012",
            "citation": "Button, B., Cai, L.-H., Ehre, C., Kesimer, M., Hill, D. B., Sheehan, J. K., Boucher, R. C., & Rubinstein, M. — A Periciliary Brush Promotes the Lung Health by Separating the Mucus Layer from Airway Epithelia, Science 337(6097), 937–941",
            "doi": "10.1126/science.1223012",
            "year": 2012,
            "role_en": "Gel-on-brush periciliary clearance mechanics and mucus compression over flattened cilia.",
            "role_es": "Mecánica gel-sobre-cepillo del líquido periciliar y compresión de moco sobre cilios aplanados.",
        },
        {
            "id": "ES18-AMSDEN1999",
            "citation": "Amsden, B. — An Obstruction-Scaling Model for Diffusion in Homogeneous Hydrogels, Macromolecules 32(3), 874–879",
            "doi": "10.1021/ma980922a",
            "year": 1999,
            "role_en": "Smooth exponential steric obstruction scaling used across the 2268-point hydrogel sweep.",
            "role_es": "Escalamiento exponencial suave de obstrucción estérica usado en el barrido de 2268 puntos.",
        },
        {
            "id": "ES18-LAI2009",
            "citation": "Lai, S. K., Wang, Y.-Y., & Hanes, J. — Mucus-penetrating nanoparticles for drug and gene delivery to mucosal tissues, Advanced Drug Delivery Reviews 61(2), 158–171",
            "doi": "10.1016/j.addr.2008.11.002",
            "year": 2009,
            "role_en": "Review of steric and electrostatic shielding constraints on mucus-penetrating particles.",
            "role_es": "Revisión de restricciones estéricas y electrostáticas en partículas que atraviesan moco.",
        },
        {
            "id": "ES18-MONTORO2018",
            "citation": "Montoro, D. T., Haber, A. L., Biton, M., Vinarsky, V., Lin, B., Birket, S. E., et al. — A revised airway epithelial hierarchy includes CFTR-expressing ionocytes, Nature 560(7718), 319–324",
            "doi": "10.1038/s41586-018-0393-7",
            "year": 2018,
            "role_en": "Airway basal stem cell hierarchy beneath apical tight junctions and differentiated surface cells.",
            "role_es": "Jerarquía de células madre basales bajo las uniones estrechas apicales del epitelio aéreo.",
        },
        {
            "id": "ES18-PATEL2019",
            "citation": "Patel, A. K., Kaczmarek, J. C., Bose, S., Kauffman, K. J., Mir, F., Heartlein, M. W., DeRosa, F., Langer, R., & Anderson, D. G. — Inhaled Nanoformulated mRNA Polyplexes for Protein Production in Lung Epithelium, Advanced Materials 31(8), 1805116",
            "doi": "10.1002/adma.201805116",
            "year": 2019,
            "role_en": "Context on inhaled nucleic-acid carrier delivery across pulmonary barriers.",
            "role_es": "Contexto sobre entrega inhalada de ácidos nucleicos a través de barreras pulmonares.",
        },
        {
            "id": "ES18-BRUNTON2016",
            "citation": "Brunton, S. L., Proctor, J. L., & Kutz, J. N. — Discovering governing equations from data by sparse identification of nonlinear dynamical systems, Proceedings of the National Academy of Sciences 113(15), 3932–3937",
            "doi": "10.1073/pnas.1517384113",
            "year": 2016,
            "role_en": "Reference on transparent symbolic model discovery vs. opaque black-box approximations.",
            "role_es": "Referencia sobre descubrimiento simbólico transparente frente a cajas negras opacas.",
        },
    ],
    "skill_path": f"skills/essays/{SLUG}/SKILL.md",
    "verifier_path": f"skills/essays/{SLUG}/verify_essay_how_to_trust_this.py",
    "ai_line_en": (
        "AI contribution to cited primary literature: none. Essay prose, bilingual es-MX twin, compartmental "
        "conservation, Renkin vs. Amsden reconciliation, Pareto exclusion, 4-gate provenance DAG kernels, "
        "9-theorem Lean 4 Prelude companion, and Python verifier were drafted with AI assistance and checked "
        "against cached DOIs."
    ),
    "ai_line_es": (
        "Contribución de IA a la literatura primaria citada: ninguna. El ensayo, su gemelo es-MX, los núcleos de "
        "conservación compartimental, conciliación Renkin frente a Amsden, exclusión de Pareto, grafo de 4 "
        "compuertas, los 9 teoremas en Lean 4 Prelude y el verificador en Python se redactaron con apoyo de IA y "
        "DOIs en caché."
    ),
}
