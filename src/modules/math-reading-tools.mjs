/**
 * @module math-reading-tools
 * Interactive reading helpers for machine-checked (Lean 4) proofs:
 *   Tool A: Axiom-label maker
 *   Tool B: Natural-number arithmetic playground
 *   Tool C: Lean message plainer
 *
 * Zero-build native ES module. CSP-safe: no DOM HTML-string injection,
 * no inline style mutations, no dynamic code evaluation.
 *
 * Lean 4 rules cited in this module:
 * - Lean 4.36.0 #print axioms output verified directly with `lean`:
 *     `'X' does not depend on any axioms`
 *     `'X' depends on axioms: [a, b, c]`
 *   Standard axioms in Lean 4 core (`Init.Core` / `Init.Classical`):
 *     `propext`, `Classical.choice`, `Quot.sound`.
 *   Gap axiom: `sorryAx`.
 *   Native-evaluation axioms: Lean 4.36.0 `src/lean/Lean/Meta/Native.lean`
 *   (`nativeEqTrue`, "the basis for `native_decide` and `bv_decide`") names
 *   the axiom it adds with `mkAuxDeclName <| `_native ++ tacticName ++ `ax`,
 *   which `lean` prints as `<decl>._native.<tactic>.ax_<n>_<m>`; the recorded
 *   run prints `native_example._native.native_decide.ax_1_1`.
 *   `Lean.ofReduceBool` and `Lean.trustCompiler` are not defined in Lean
 *   4.36.0 (`#check` prints "Unknown identifier"; recorded in the data file
 *   under `reference_cases`), so this module has no rule for them.
 * - Long `depends on axioms` lists are wrapped by Lean: one name per line,
 *   continuation lines start with a space (recorded case `wrapped_list`).
 * - Lean 4 natural-number arithmetic (`Init.Prelude` and `Init.Data.Nat.Basic`,
 *   verified against 169 `#eval` outputs from Lean 4.36.0):
 *     `Nat.sub`: subtraction truncates at 0 (`a - b = 0` when `a < b`).
 *     `Nat.div`: division rounds down, and `a / 0 = 0`.
 *     `Nat.mod`: remainder satisfies `a % 0 = a`.
 *
 * MIT License (c) 2026 Informatico.ai
 */

const SVG_NS = "http://www.w3.org/2000/svg";
const STANDARD_AXIOMS = new Set(["propext", "Classical.choice", "Quot.sound"]);

/** Longest pasted text the tools read; the rest is left out with a visible note. */
export const MAX_INPUT_CHARS = 20000;
/** Text boxes re-render (and announce) once typing pauses for this long. */
export const INPUT_DEBOUNCE_MS = 250;

export const STRINGS = Object.freeze({
  en: Object.freeze({
    moduleLoading: "Loading recorded Lean 4.36.0 data...",
    loadErrorTitle: "Recorded Lean data check failed",
    loadErrorFetch: "Could not load the recorded Lean 4.36.0 data file. Nothing is drawn.",
    loadErrorHash:
      "The SHA-256 checksum of the recorded Lean 4.36.0 data file did not match. Nothing is drawn.",
    inputShortened: (max) =>
      `Input shortened: only the first ${max.toLocaleString("en-US")} characters were read.`,
    toolA: Object.freeze({
      heading: "Tool A: Axiom-label maker",
      subtitle:
        "Paste lines printed by Lean's #print axioms command to view each theorem's listed assumptions as pills.",
      inputLabel: "Paste #print axioms output from Lean",
      sampleButton: "Load recorded Lean 4.36.0 sample",
      clearButton: "Clear",
      emptyPrompt: "Paste #print axioms output or load the recorded Lean 4.36.0 sample.",
      noAxiomsPill: "no axioms",
      toneNeutralLabel: "standard axiom",
      toneSorryLabel: "unfinished: a gap",
      toneCompilerLabel: "trusts compiled code",
      toneCustomLabel: "an extra assumption declared by the author",
      categoryNeutral: "neutral: standard axiom",
      categorySorry: "red: unfinished",
      categoryCompiler: "red: trusts compiled code",
      categoryCustom: "amber: author-declared",
      categoryNone: "neutral: no axioms",
      unrecognizedHeading: "I could not read this line",
      unrecognizedNote:
        "Tool A reads only #print axioms lines and shows all other pasted lines verbatim.",
      caption:
        "This draws what you pasted. It does not run Lean and it does not check anything.",
      svgTitle: (name) => `Axiom label diagram for ${name}`,
      svgDesc: (name, summary) => `Listed assumptions for ${name}: ${summary}`,
      tableCaption: (name) => `Listed assumptions for ${name}`,
      colAxiom: "Axiom",
      colRole: "Label",
      colKind: "Category",
      announce: (count, unrecCount) =>
        `Updated axiom labels: ${count} ${count === 1 ? "theorem" : "theorems"} parsed, ${unrecCount} unrecognized ${unrecCount === 1 ? "line" : "lines"}.`,
    }),
    toolB: Object.freeze({
      heading: "Tool B: Natural-number arithmetic playground",
      subtitle:
        "Compare Lean's natural numbers (0, 1, 2, ...) against usual integer and fraction arithmetic.",
      labelA: "First natural number a (0 to 99)",
      labelB: "Second natural number b (0 to 99)",
      rangeLabelA: "First natural number a slider (0 to 99)",
      rangeLabelB: "Second natural number b slider (0 to 99)",
      rangeError: "Enter two integers from 0 to 99 for natural numbers (0, 1, 2, ...).",
      compTableCaption: (a, b) =>
        `Lean natural-number vs. usual arithmetic for a = ${a}, b = ${b}`,
      colOperation: "Expression",
      colLean: "Lean natural numbers (0, 1, 2, ...)",
      colUsual: "Usual integer or fraction",
      colNote: "Plain difference",
      comparisonTableLabel:
        "Comparison table: Lean natural numbers (0, 1, 2, ...) versus usual arithmetic",
      undefinedDiv: "undefined (cannot divide by 0)",
      undefinedMod: "undefined (remainder by 0 is not defined)",
      diffSubTrunc:
        "In Lean natural numbers (0, 1, 2, ...), subtraction stops at 0 instead of going below 0.",
      diffSubSame: (v) => `Both give ${v}.`,
      diffDivZero:
        "In Lean natural numbers (0, 1, 2, ...), division by 0 gives 0 instead of being undefined.",
      diffDivTrunc: (q, r) =>
        `In Lean natural numbers (0, 1, 2, ...), division rounds down to ${q} and drops remainder ${r}.`,
      diffDivSame: (q) => `Both give the integer ${q}.`,
      diffModZero:
        "In Lean natural numbers (0, 1, 2, ...), a % 0 gives a instead of being undefined.",
      diffModSame: (r) => `Both give ${r}.`,
      selfCheckOk: (n, total, ver) =>
        `Checked here: ${n} of ${total} cases agree with Lean ${ver} output.`,
      selfCheckFailTitle: "Self-check mismatch against recorded Lean output",
      selfCheckFailBody: (n, total, ver, list) =>
        `Only ${n} of ${total} cases agreed with Lean ${ver} output. First mismatches: ${list}`,
      mismatchItem: (a, b, exp, got) =>
        `(${a}, ${b}): Lean printed (${exp.sub}, ${exp.div}, ${exp.mod}), this page computed (${got.sub}, ${got.div}, ${got.mod})`,
      exampleHeading: "Recorded Lean 4.36.0 example: x - 5 = 0 with x not equal to 5",
      exampleStatement:
        "There is a natural number x with x - 5 = 0 and x not equal to 5 (witness: x = 3).",
      exampleMeta: (cmd, code) => `Command: ${cmd} (exit code ${code})`,
      stripSvgTitle: "Comparison strip for x - 5 from x = 0 to 10 in natural numbers (0, 1, 2, ...)",
      stripSvgDesc:
        "Horizontal bar comparison showing Lean natural numbers (0, 1, 2, ...) stopping at 0 for x = 0 to 5 while usual integers go from -5 to 0, then both match for x = 6 to 10 (giving 1 to 5). Solid bars are Lean natural numbers; outlined bars are usual integers.",
      stripCaption: "Recorded Lean 4.36.0 Nat values vs. usual integers for x - 5 (x = 0 to 10)",
      stripColHeader: "Nat / Int",
      colX: "x",
      colNatSub: "Lean Nat (x - 5)",
      colIntSub: "Usual integer (x - 5)",
      limit:
        "This compares Lean natural numbers (0, 1, 2, ...) for 0 to 99 using recorded rules and 169 recorded Lean 4.36.0 values. It does not run Lean or check proofs.",
      announce: (a, b, subV, divV, modV) =>
        `Updated comparison for a = ${a}, b = ${b}: Lean Nat gives ${subV}, ${divV}, ${modV}.`,
    }),
    toolC: Object.freeze({
      heading: "Tool C: Lean message plainer",
      subtitle:
        "Paste Lean output to read plain descriptions of supported diagnostics without guessing causes or fixes.",
      inputLabel: "Paste Lean output",
      sampleButton: "Load recorded Lean 4.36.0 messages",
      clearButton: "Clear",
      emptyPrompt: "Paste Lean output or load the recorded Lean 4.36.0 messages.",
      originalLabel: "Printed Lean text (verbatim)",
      plainLabel: "Plain reading",
      unrecognizedLine: "I do not explain this message yet.",
      unknownIdFollowup:
        "A missing name can also leave other results unfinished; #print axioms shows whether.",
      explainUnknownId: (name, loc) =>
        loc
          ? `Lean did not find an identifier called ${name} at ${loc}.`
          : `Lean did not find an identifier called ${name}.`,
      explainUnknownConst: (name, loc) =>
        loc
          ? `Lean did not find a theorem or constant called ${name} at ${loc}.`
          : `Lean did not find a theorem or constant called ${name}.`,
      explainUnsolvedGoals: (loc) =>
        loc
          ? `Lean reported unsolved goals at ${loc}.`
          : "Lean reported unsolved goals.",
      explainSorry: (loc) =>
        loc
          ? `Lean printed a warning that this declaration uses 'sorry' at ${loc}.`
          : "Lean printed a warning that this declaration uses 'sorry'.",
      limit:
        "This reads only four message classes (Unknown identifier, Unknown constant, unsolved goals, declaration uses 'sorry') from the text you paste. It does not run Lean, guess causes, or suggest fixes.",
      announce: (total, recognized) =>
        `Updated message reading: ${total} ${total === 1 ? "item" : "items"}, ${recognized} recognized.`,
    }),
  }),
  es: Object.freeze({
    moduleLoading: "Cargando los datos registrados de Lean 4.36.0...",
    loadErrorTitle: "Falló la comprobación de los datos registrados de Lean",
    loadErrorFetch:
      "No se pudo cargar el archivo de datos registrados de Lean 4.36.0. No se dibuja nada.",
    loadErrorHash:
      "La suma SHA-256 del archivo de datos registrados de Lean 4.36.0 no coincidió. No se dibuja nada.",
    inputShortened: (max) =>
      `Texto recortado: solo se leyeron los primeros ${max.toLocaleString("en-US")} caracteres.`,
    toolA: Object.freeze({
      heading: "Herramienta A: Etiqueta de axiomas",
      subtitle:
        "Pega líneas del comando #print axioms de Lean para ver como etiquetas las suposiciones listadas de cada teorema.",
      inputLabel: "Pega aquí la salida de #print axioms de Lean",
      sampleButton: "Cargar muestra registrada de Lean 4.36.0",
      clearButton: "Limpiar",
      emptyPrompt: "Pega la salida de #print axioms o carga la muestra registrada de Lean 4.36.0.",
      noAxiomsPill: "sin axiomas",
      toneNeutralLabel: "axioma estándar",
      toneSorryLabel: "sin terminar: un hueco",
      toneCompilerLabel: "confía en código compilado",
      toneCustomLabel: "una suposición adicional declarada por la persona autora",
      categoryNeutral: "neutral: axioma estándar",
      categorySorry: "rojo: sin terminar",
      categoryCompiler: "rojo: confía en código compilado",
      categoryCustom: "ámbar: declarado por la persona autora",
      categoryNone: "neutral: sin axiomas",
      unrecognizedHeading: "No pude leer esta línea",
      unrecognizedNote:
        "La herramienta A lee solo líneas de #print axioms y muestra tal cual el resto del texto pegado.",
      caption: "Esto dibuja lo que pegaste. No ejecuta Lean ni comprueba nada.",
      svgTitle: (name) => `Diagrama de etiqueta de axiomas para ${name}`,
      svgDesc: (name, summary) => `Suposiciones listadas para ${name}: ${summary}`,
      tableCaption: (name) => `Suposiciones listadas para ${name}`,
      colAxiom: "Axioma",
      colRole: "Etiqueta",
      colKind: "Categoría",
      announce: (count, unrecCount) =>
        `Etiquetas actualizadas: ${count} ${count === 1 ? "teorema leído" : "teoremas leídos"}, ${unrecCount} ${unrecCount === 1 ? "línea no reconocida" : "líneas no reconocidas"}.`,
    }),
    toolB: Object.freeze({
      heading: "Herramienta B: Zona de aritmética con números naturales (0, 1, 2, ...)",
      subtitle:
        "Compara los números naturales (0, 1, 2, ...) de Lean con la aritmética habitual de enteros y fracciones.",
      labelA: "Primer número natural a (0 a 99)",
      labelB: "Segundo número natural b (0 a 99)",
      rangeLabelA: "Control deslizante del primer número natural a (0 a 99)",
      rangeLabelB: "Control deslizante del segundo número natural b (0 a 99)",
      rangeError: "Escribe dos enteros de 0 a 99 para los números naturales (0, 1, 2, ...).",
      compTableCaption: (a, b) =>
        `Números naturales en Lean frente a aritmética habitual para a = ${a}, b = ${b}`,
      colOperation: "Expresión",
      colLean: "Números naturales (0, 1, 2, ...) de Lean",
      colUsual: "Entero o fracción habitual",
      colNote: "Diferencia en palabras simples",
      comparisonTableLabel:
        "Tabla comparativa: números naturales (0, 1, 2, ...) de Lean frente a la aritmética habitual",
      undefinedDiv: "indefinida (no se puede dividir entre 0)",
      undefinedMod: "indefinida (el residuo al dividir entre 0 no está definido)",
      diffSubTrunc:
        "En los números naturales (0, 1, 2, ...) de Lean, la resta se detiene en 0 en vez de bajar de 0.",
      diffSubSame: (v) => `Ambos dan ${v}.`,
      diffDivZero:
        "En los números naturales (0, 1, 2, ...) de Lean, dividir entre 0 da 0 en vez de quedar indefinido.",
      diffDivTrunc: (q, r) =>
        `En los números naturales (0, 1, 2, ...) de Lean, la división redondea hacia abajo a ${q} y descarta el residuo ${r}.`,
      diffDivSame: (q) => `Ambos dan el entero ${q}.`,
      diffModZero:
        "En los números naturales (0, 1, 2, ...) de Lean, a % 0 da a en vez de quedar indefinido.",
      diffModSame: (r) => `Ambos dan ${r}.`,
      selfCheckOk: (n, total, ver) =>
        `Comparado aquí: ${n} de ${total} casos coinciden con la salida de Lean ${ver}.`,
      selfCheckFailTitle: "Diferencia en la autocomprobación contra la salida de Lean",
      selfCheckFailBody: (n, total, ver, list) =>
        `Solo ${n} de ${total} casos coincidieron con Lean ${ver}. Primeras diferencias: ${list}`,
      mismatchItem: (a, b, exp, got) =>
        `(${a}, ${b}): Lean imprimió (${exp.sub}, ${exp.div}, ${exp.mod}), esta página calculó (${got.sub}, ${got.div}, ${got.mod})`,
      exampleHeading: "Ejemplo registrado en Lean 4.36.0: x - 5 = 0 con x distinto de 5",
      exampleStatement:
        "Existe un número natural x con x - 5 = 0 y x distinto de 5 (testigo: x = 3).",
      exampleMeta: (cmd, code) => `Comando: ${cmd} (código de salida ${code})`,
      stripSvgTitle:
        "Franja comparativa de x - 5 para x = 0 a 10 en números naturales (0, 1, 2, ...)",
      stripSvgDesc:
        "Barras horizontales que muestran los números naturales (0, 1, 2, ...) de Lean detenidos en 0 de x = 0 a 5 mientras los enteros habituales van de -5 a 0; luego ambos coinciden de x = 6 a 10 (dando de 1 a 5). Las barras rellenas son los naturales de Lean; las barras con contorno son los enteros habituales.",
      stripCaption:
        "Valores registrados de Nat en Lean 4.36.0 frente a enteros habituales para x - 5 (x = 0 a 10)",
      stripColHeader: "Nat / Ent",
      colX: "x",
      colNatSub: "Nat en Lean (x - 5)",
      colIntSub: "Entero habitual (x - 5)",
      limit:
        "Esto compara los números naturales (0, 1, 2, ...) de Lean de 0 a 99 usando reglas y 169 valores registrados de Lean 4.36.0. No ejecuta Lean ni actúa como verificador de demostraciones.",
      announce: (a, b, subV, divV, modV) =>
        `Comparación actualizada para a = ${a}, b = ${b}: Nat en Lean da ${subV}, ${divV}, ${modV}.`,
    }),
    toolC: Object.freeze({
      heading: "Herramienta C: Lectura clara de mensajes de Lean",
      subtitle:
        "Pega salida de Lean para leer en palabras simples las clases de mensajes admitidas, sin adivinar causas ni proponer cambios.",
      inputLabel: "Pega aquí la salida de Lean",
      sampleButton: "Cargar mensajes registrados de Lean 4.36.0",
      clearButton: "Limpiar",
      emptyPrompt: "Pega mensajes de Lean o carga los mensajes registrados de Lean 4.36.0.",
      originalLabel: "Texto impreso por Lean (tal cual)",
      plainLabel: "Lectura en palabras simples",
      unrecognizedLine: "Todavía no explico este mensaje.",
      unknownIdFollowup:
        "Un nombre faltante también puede dejar otros resultados sin terminar; #print axioms muestra si ocurre.",
      explainUnknownId: (name, loc) =>
        loc
          ? `Lean no encontró un identificador llamado ${name} en ${loc}.`
          : `Lean no encontró un identificador llamado ${name}.`,
      explainUnknownConst: (name, loc) =>
        loc
          ? `Lean no encontró un teorema o una constante con el nombre ${name} en ${loc}.`
          : `Lean no encontró un teorema o una constante con el nombre ${name}.`,
      explainUnsolvedGoals: (loc) =>
        loc
          ? `Lean reportó metas de demostración sin resolver en ${loc}.`
          : "Lean reportó metas de demostración sin resolver.",
      explainSorry: (loc) =>
        loc
          ? `Lean imprimió una advertencia de que esta declaración usa 'sorry' en ${loc}.`
          : "Lean imprimió una advertencia de que esta declaración usa 'sorry'.",
      limit:
        "Esto lee solo cuatro clases de mensajes (Unknown identifier, Unknown constant, unsolved goals, declaration uses 'sorry') a partir del texto que pegaste. No ejecuta Lean, no infiere causas ni sugiere correcciones.",
      announce: (total, recognized) =>
        `Lectura actualizada: ${total} ${total === 1 ? "mensaje" : "mensajes"}, ${recognized} ${recognized === 1 ? "reconocido" : "reconocidos"}.`,
    }),
  }),
});

/** Recursively sort object keys to match Python json.dumps(..., sort_keys=True). */
export function canonicalizeValue(value) {
  if (Array.isArray(value)) {
    return value.map(canonicalizeValue);
  }
  if (value !== null && typeof value === "object") {
    const out = {};
    for (const key of Object.keys(value).sort()) {
      out[key] = canonicalizeValue(value[key]);
    }
    return out;
  }
  return value;
}

/** Produce canonical JSON string (sorted keys, compact separators, trailing LF). */
export function canonicalJsonString(payload) {
  return JSON.stringify(canonicalizeValue(payload)) + "\n";
}

/** Compute lowercase hex SHA-256 of UTF-8 text via Web Crypto API. */
export async function computeSha256Hex(text) {
  const bytes = new TextEncoder().encode(text);
  const digest = await globalThis.crypto.subtle.digest("SHA-256", bytes);
  const view = new Uint8Array(digest);
  let hex = "";
  for (let i = 0; i < view.length; i += 1) {
    hex += view[i].toString(16).padStart(2, "0");
  }
  return hex;
}

/** Verify data bundle schema and SHA-256 integrity against payload. */
export async function verifyDataBundle(bundle) {
  if (
    !bundle ||
    typeof bundle !== "object" ||
    Array.isArray(bundle) ||
    Object.keys(bundle).length !== 2 ||
    typeof bundle.sha256 !== "string" ||
    !/^[0-9a-f]{64}$/.test(bundle.sha256) ||
    !bundle.payload ||
    typeof bundle.payload !== "object" ||
    Array.isArray(bundle.payload)
  ) {
    return { ok: false, reason: "invalid_schema", expected: null, actual: null };
  }
  const actual = await computeSha256Hex(canonicalJsonString(bundle.payload));
  if (actual !== bundle.sha256) {
    return {
      ok: false,
      reason: "hash_mismatch",
      expected: bundle.sha256,
      actual,
    };
  }
  return { ok: true, reason: "ok", expected: bundle.sha256, actual };
}

const NATIVE_LAST_SEGMENT = /^ax_\d+(?:_\d+)*$/;
const NATIVE_TACTIC = new RegExp(
  "^[A-Za-z_][A-Za-z0-9_!?']*(?:\\.[A-Za-z_][A-Za-z0-9_!?']*)*$"
);

/**
 * True when `name` has the shape of the axiom Lean 4.36.0 adds for native
 * evaluation (`Lean/Meta/Native.lean`, `nativeEqTrue`):
 * `<decl>._native.<tactic>.ax_<n>[_<m>...]`, for example
 * `native_example._native.native_decide.ax_1_1`. An author axiom whose name
 * merely contains "native" (such as `alternative_choice`) does not match.
 * Linear in the length of `name` (string scans, anchored checks).
 */
export function isNativeAxiomName(name) {
  const s = String(name || "");
  const lastDot = s.lastIndexOf(".");
  if (lastDot < 0 || !NATIVE_LAST_SEGMENT.test(s.slice(lastDot + 1))) return false;
  const head = s.slice(0, lastDot);
  const marker = "._native.";
  const k = head.lastIndexOf(marker);
  let tactic;
  if (k >= 1) {
    tactic = head.slice(k + marker.length);
  } else if (head.startsWith("_native.")) {
    tactic = head.slice("_native.".length);
  } else {
    return false;
  }
  return NATIVE_TACTIC.test(tactic);
}

/**
 * Classify a single Lean axiom name. One visual rule, shared with the M.12
 * section: the three standard axioms are neutral; `sorryAx` is red
 * ("unfinished: a gap"); native-evaluation axioms (see `isNativeAxiomName`)
 * are red ("trusts compiled code"); any other axiom is amber ("an extra
 * assumption declared by the author").
 */
export function classifyAxiom(name) {
  const trimmed = String(name || "").trim();
  if (STANDARD_AXIOMS.has(trimmed)) {
    return { name: trimmed, tone: "neutral", roleKey: "toneNeutralLabel" };
  }
  if (trimmed === "sorryAx") {
    return { name: trimmed, tone: "red", roleKey: "toneSorryLabel" };
  }
  if (isNativeAxiomName(trimmed)) {
    return { name: trimmed, tone: "red", roleKey: "toneCompilerLabel" };
  }
  return { name: trimmed, tone: "amber", roleKey: "toneCustomLabel" };
}

/** True for one Lean name as `#print axioms` prints it (plain or «escaped» parts). */
function isAxiomName(tok) {
  if (!tok) return false;
  for (let i = 0; i < tok.length; i += 1) {
    const ch = tok[i];
    if (ch === "«") {
      const close = tok.indexOf("»", i + 1);
      if (close < 0 || close === i + 1) return false;
      i = close;
    } else if (ch === "»" || ch === "," || ch === "[" || ch === "]" || /\s/.test(ch)) {
      return false;
    }
  }
  return true;
}

/** Split "a, b, «c, d»" on commas outside «»; null when any piece is not a name. */
function splitAxiomNames(listText) {
  const out = [];
  let start = 0;
  let inGuillemets = false;
  for (let i = 0; i <= listText.length; i += 1) {
    const ch = listText[i];
    if (ch === "«") inGuillemets = true;
    else if (ch === "»") inGuillemets = false;
    else if ((ch === "," && !inGuillemets) || i === listText.length) {
      const tok = listText.slice(start, i).trim();
      if (!isAxiomName(tok)) return null;
      out.push(tok);
      start = i + 1;
    }
  }
  return out;
}

const NO_AXIOMS_SUFFIX = "' does not depend on any axioms";
const DEPENDS_MARK = "' depends on axioms: [";

/**
 * Parse text pasted from Lean 4.36.0 `#print axioms` (pure function, no DOM).
 *
 * Grammar accepted (each line trimmed; CRLF/CR read as LF; blank lines skipped):
 *   none     := "'" NAME "' does not depend on any axioms"
 *   depends  := "'" NAME "' depends on axioms: [" LIST "]"
 *   wrapped  := "'" NAME "' depends on axioms: [" LIST ","
 *               ( LIST "," )*          -- continuation lines
 *               LIST "]"               -- last continuation line
 *   LIST     := AX ( "," AX )*
 *   NAME     := any non-empty text (apostrophes allowed, e.g. 'h''' for h'')
 *   AX       := one or more characters other than space, comma, [ ] « »,
 *               or «...» escaped parts
 * Lean prints a wrapped list with one name per continuation line, each
 * starting with a space (recorded case `wrapped_list`).
 *
 * Returns { theorems: [{ theorem, axioms: [classifyAxiom(...)], raw }],
 *           unrecognized: [raw line, ...] }. Every non-blank line that does
 * not fit the grammar (including every line of an unfinished wrapped list)
 * is returned verbatim in `unrecognized`; nothing is guessed.
 * Runs in time linear in the input length.
 */
export function parseAxiomLines(text) {
  const lines = String(text || "").replace(/\r\n?/g, "\n").split("\n");
  const theorems = [];
  const unrecognized = [];
  let open = null; // { theorem, names, rawLines } while a wrapped list is open

  function closeOpenAsUnrecognized() {
    if (open) unrecognized.push(...open.rawLines);
    open = null;
  }

  for (const rawLine of lines) {
    const line = rawLine.trim();
    if (open) {
      if (!line) {
        closeOpenAsUnrecognized();
        continue;
      }
      const closes = line.endsWith("]");
      const body = closes ? line.slice(0, -1) : line.endsWith(",") ? line.slice(0, -1) : null;
      const names = body === null ? null : splitAxiomNames(body);
      if (!names) {
        closeOpenAsUnrecognized();
        // fall through: this line may start something new
      } else {
        open.names.push(...names);
        open.rawLines.push(rawLine);
        if (closes) {
          theorems.push({
            theorem: open.theorem,
            axioms: open.names.map((n) => classifyAxiom(n)),
            raw: open.rawLines.join("\n"),
          });
          open = null;
        }
        continue;
      }
    }
    if (!line) continue;
    if (line.startsWith("'") && line.endsWith(NO_AXIOMS_SUFFIX) && line.length > NO_AXIOMS_SUFFIX.length + 1) {
      theorems.push({ theorem: line.slice(1, -NO_AXIOMS_SUFFIX.length), axioms: [], raw: rawLine });
      continue;
    }
    const mark = line.startsWith("'") ? line.indexOf(DEPENDS_MARK) : -1;
    if (mark >= 2) {
      const theorem = line.slice(1, mark);
      const rest = line.slice(mark + DEPENDS_MARK.length);
      if (rest.endsWith("]")) {
        const names = splitAxiomNames(rest.slice(0, -1));
        if (names) {
          theorems.push({ theorem, axioms: names.map((n) => classifyAxiom(n)), raw: rawLine });
          continue;
        }
      } else if (rest.endsWith(",")) {
        const names = splitAxiomNames(rest.slice(0, -1));
        if (names) {
          open = { theorem, names, rawLines: [rawLine] };
          continue;
        }
      }
    }
    unrecognized.push(rawLine);
  }
  closeOpenAsUnrecognized();
  return { theorems, unrecognized };
}

function gcdInt(x, y) {
  let a = Math.abs(x);
  let b = Math.abs(y);
  while (b !== 0) {
    const t = a % b;
    a = b;
    b = t;
  }
  return a || 1;
}

/**
 * Compute Lean Nat vs usual arithmetic for integers a, b in [0, 99].
 * Lean 4 Nat rules: subtraction floors at 0; div by 0 = 0; mod by 0 = a.
 */
export function computeNatComparison(a, b) {
  if (!Number.isInteger(a) || !Number.isInteger(b) || a < 0 || a > 99 || b < 0 || b > 99) {
    throw new RangeError("a and b must be integers between 0 and 99");
  }
  const leanSub = Math.max(0, a - b);
  const usualSub = a - b;

  const leanDiv = b === 0 ? 0 : Math.floor(a / b);
  let usualDivKind = "integer";
  let usualDivNumerator = 0;
  let usualDivDenominator = 1;
  if (b === 0) {
    usualDivKind = "undefined";
  } else if (a % b === 0) {
    usualDivKind = "integer";
    usualDivNumerator = a / b;
  } else {
    usualDivKind = "fraction";
    const g = gcdInt(a, b);
    usualDivNumerator = a / g;
    usualDivDenominator = b / g;
  }

  const leanMod = b === 0 ? a : a % b;
  const usualModKind = b === 0 ? "undefined" : "integer";
  const usualModValue = b === 0 ? null : a % b;

  return {
    a,
    b,
    sub: {
      lean: leanSub,
      usual: usualSub,
      differs: leanSub !== usualSub,
    },
    div: {
      lean: leanDiv,
      usualKind: usualDivKind,
      usualNumerator: usualDivNumerator,
      usualDenominator: usualDivDenominator,
      remainder: b === 0 ? 0 : a % b,
      differs: b === 0 || a % b !== 0,
    },
    mod: {
      lean: leanMod,
      usualKind: usualModKind,
      usualValue: usualModValue,
      differs: b === 0,
    },
  };
}

/** Recompute all recorded 0..12 pairs and return agreement summary + first mismatches. */
export function verifyNatGrid(pairs) {
  const mismatches = [];
  let agreed = 0;
  for (const row of pairs) {
    const calc = computeNatComparison(row.a, row.b);
    const ok =
      calc.sub.lean === row.sub &&
      calc.div.lean === row.div &&
      calc.mod.lean === row.mod;
    if (ok) {
      agreed += 1;
    } else {
      mismatches.push({
        a: row.a,
        b: row.b,
        expected: { sub: row.sub, div: row.div, mod: row.mod },
        computed: { sub: calc.sub.lean, div: calc.div.lean, mod: calc.mod.lean },
      });
    }
  }
  return { total: pairs.length, agreed, mismatches };
}

/**
 * Keep at most `max` characters of pasted text (without splitting a
 * surrogate pair). Returns { text, shortened }.
 */
export function limitInput(text, max = MAX_INPUT_CHARS) {
  const safeMax = Math.max(0, Math.floor(Number(max) || 0));
  const s = String(text || "");
  if (s.length <= safeMax) return { text: s, shortened: false };
  let end = safeMax;
  if (end > 0) {
    const code = s.charCodeAt(end - 1);
    if (code >= 0xd800 && code <= 0xdbff) end -= 1;
  }
  return { text: s.slice(0, end), shortened: true };
}

const SEVERITIES = ["error", "warning", "info"];

function isDigit(ch) {
  return ch >= "0" && ch <= "9";
}

/**
 * Read Lean's diagnostic header `<file>:<line>:<col>: <severity>[(<code>)]: <text>`
 * from one line, where severity is error, warning or info. Returns null when
 * the line has no such header. Linear: each ": " is checked with bounded,
 * anchored scans (digits backwards, at most 64 code characters forwards).
 */
export function parseDiagHeader(line) {
  const s = String(line || "");
  let i = s.indexOf(": ");
  while (i >= 0) {
    // backwards: ":<line>:<col>" right before ": "
    let j = i - 1;
    let colDigits = 0;
    while (j >= 0 && colDigits <= 9 && isDigit(s[j])) { j -= 1; colDigits += 1; }
    if (colDigits >= 1 && colDigits <= 9 && j >= 0 && s[j] === ":") {
      let k = j - 1;
      let lineDigits = 0;
      while (k >= 0 && lineDigits <= 9 && isDigit(s[k])) { k -= 1; lineDigits += 1; }
      if (lineDigits >= 1 && lineDigits <= 9 && k >= 1 && s[k] === ":") {
        // forwards: severity, optional (code), then ":" and a space or end
        const after = i + 2;
        for (const sev of SEVERITIES) {
          if (!s.startsWith(sev, after)) continue;
          let p = after + sev.length;
          let code = null;
          if (s[p] === "(") {
            const codeWindow = s.slice(p + 1, p + 66);
            const rel = codeWindow.indexOf(")");
            if (rel < 1 || rel > 64) continue;
            const close = p + 1 + rel;
            code = s.slice(p + 1, close);
            if (/[\s()]/.test(code)) continue;
            p = close + 1;
          }
          if (s[p] !== ":") continue;
          if (p + 1 < s.length && s[p + 1] !== " ") continue;
          return {
            file: s.slice(0, k),
            line: s.slice(k + 1, j),
            col: s.slice(j + 1, i),
            severity: sev,
            code,
            message: s.slice(p + 2),
          };
        }
      }
    }
    i = s.indexOf(": ", i + 1);
  }
  return null;
}

const UNKNOWN_ID_PREFIX = "Unknown identifier `";
const UNKNOWN_CONST_PREFIX = "Unknown constant `";

function backtickedName(message, prefix) {
  if (!message.startsWith(prefix) || !message.endsWith("`")) return null;
  const name = message.slice(prefix.length, -1);
  return name && !name.includes("`") ? name : null;
}

function classifyLeanMessageBlock(blockLines) {
  const verbatim = blockLines.join("\n");
  const hdr = parseDiagHeader(blockLines[0]);
  const base = {
    kind: "unrecognized",
    recognized: false,
    name: null,
    location: hdr ? `line ${hdr.line}, column ${hdr.col}` : null,
    locationEs: hdr ? `la línea ${hdr.line}, columna ${hdr.col}` : null,
    verbatim,
  };
  // A message class is recognized only after Lean's own header, with the
  // severity and exact wording Lean 4.36.0 printed in the recorded runs.
  if (!hdr) return base;
  const msg = hdr.message;
  if (hdr.severity === "error") {
    const idName = backtickedName(msg, UNKNOWN_ID_PREFIX);
    if (idName) return { ...base, kind: "unknown_identifier", recognized: true, name: idName };
    const constName = backtickedName(msg, UNKNOWN_CONST_PREFIX);
    if (constName) return { ...base, kind: "unknown_constant", recognized: true, name: constName };
    if (msg === "unsolved goals") return { ...base, kind: "unsolved_goals", recognized: true };
  }
  if (hdr.severity === "warning" && msg === "declaration uses `sorry`") {
    return { ...base, kind: "declaration_uses_sorry", recognized: true };
  }
  return base;
}

/**
 * Group pasted Lean output into blocks (a block starts at a line with Lean's
 * diagnostic header; text before the first header is one block) and classify
 * only the four supported message classes (`Unknown identifier`,
 * `Unknown constant`, `unsolved goals`, `declaration uses 'sorry'`).
 * Text without a header is never recognized. Never infers causes or fixes.
 * Runs in time linear in the input length.
 */
export function parseLeanMessages(text) {
  const normalized = String(text || "").replace(/\r\n?/g, "\n").trim();
  if (!normalized) return [];
  const blocks = [];
  let current = [];
  for (const line of normalized.split("\n")) {
    if (parseDiagHeader(line)) {
      if (current.length > 0) blocks.push(current);
      current = [line];
    } else {
      current.push(line);
    }
  }
  if (current.length > 0) blocks.push(current);
  return blocks.map(classifyLeanMessageBlock);
}

function el(tag, attrs = {}, ...children) {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v === null || v === undefined || v === false) continue;
    if (k === "className") {
      node.className = String(v);
    } else {
      node.setAttribute(k, String(v));
    }
  }
  for (const child of children.flat()) {
    if (child === null || child === undefined || child === false) continue;
    node.appendChild(
      typeof child === "string" ? document.createTextNode(child) : child
    );
  }
  return node;
}

function svgEl(tag, attrs = {}, ...children) {
  const node = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v === null || v === undefined || v === false) continue;
    node.setAttribute(k, String(v));
  }
  for (const child of children.flat()) {
    if (child === null || child === undefined || child === false) continue;
    node.appendChild(
      typeof child === "string" ? document.createTextNode(child) : child
    );
  }
  return node;
}

function resolveLang(raw) {
  return String(raw || "en").toLowerCase().startsWith("es") ? "es" : "en";
}

function formatUsualDiv(divInfo, dict) {
  if (divInfo.usualKind === "undefined") return dict.undefinedDiv;
  if (divInfo.usualKind === "integer") return String(divInfo.usualNumerator);
  return `${divInfo.usualNumerator}/${divInfo.usualDenominator}`;
}

function truncateForSvg(text, maxChars) {
  const s = String(text || "");
  if (s.length <= maxChars) return s;
  return `${s.slice(0, Math.max(1, maxChars - 3))}...`;
}

function wrapSvgText(text, maxChars) {
  const words = String(text || "").split(/\s+/).filter(Boolean);
  if (words.length === 0) return [];
  const lines = [];
  let line = "";
  for (const w of words) {
    if (!line) {
      line = w;
    } else if (line.length + 1 + w.length <= maxChars) {
      line = `${line} ${w}`;
    } else {
      lines.push(line);
      line = w;
    }
  }
  if (line) lines.push(line);
  return lines;
}

/*
 * SVG text sizes, in viewBox units. Every SVG here has a 300-unit-wide
 * viewBox and is drawn at the width of its container, so the rendered size
 * is units * (container width / 300). At a 320 px viewport the narrowest
 * container is about 240 px (scale 0.8), so 15 units render at about 12 px,
 * above the 11 px floor. tests/test_math_reading_tools.py checks this.
 */
export const SVG_VIEWBOX_WIDTH = 300;
export const SVG_TEXT_UNITS = 15;
export const SVG_HEADING_UNITS = 16;

function buildAxiomSvg(theoremEntry, dict, idPrefix) {
  const items =
    theoremEntry.axioms.length > 0
      ? theoremEntry.axioms.map((ax) => {
          const roleLines = wrapSvgText(dict[ax.roleKey], 30);
          return {
            name: ax.name,
            role: dict[ax.roleKey],
            roleLines,
            tone: ax.tone,
            height: 34 + roleLines.length * 20,
          };
        })
      : [{ name: dict.noAxiomsPill, role: "", roleLines: [], tone: "neutral", height: 34 }];

  const headerHeight = 36;
  const itemsHeight = items.reduce((acc, it) => acc + it.height + 8, 0);
  const totalHeight = headerHeight + 12 + itemsHeight + 6;
  const titleId = `${idPrefix}-title`;
  const descId = `${idPrefix}-desc`;
  const summaryText = items.map((it) => (it.role ? `${it.name} (${it.role})` : it.name)).join("; ");

  const svg = svgEl("svg", {
    class: "mrt-svg",
    viewBox: `0 0 ${SVG_VIEWBOX_WIDTH} ${totalHeight}`,
    role: "img",
    "aria-labelledby": titleId,
    "aria-describedby": descId,
  });

  svg.appendChild(svgEl("title", { id: titleId }, dict.svgTitle(theoremEntry.theorem)));
  svg.appendChild(svgEl("desc", { id: descId }, dict.svgDesc(theoremEntry.theorem, summaryText)));

  svg.appendChild(
    svgEl("rect", {
      x: "0",
      y: "0",
      width: "300",
      height: String(totalHeight),
      class: "mrt-svg-bg",
    })
  );
  svg.appendChild(
    svgEl("rect", {
      x: "0",
      y: "0",
      width: "300",
      height: String(headerHeight),
      class: "mrt-svg-header",
    })
  );
  svg.appendChild(
    svgEl("line", {
      x1: "0",
      y1: String(headerHeight),
      x2: "300",
      y2: String(headerHeight),
      class: "mrt-svg-rule",
    })
  );
  svg.appendChild(
    svgEl(
      "text",
      {
        x: "12",
        y: "23",
        class: "mrt-svg-mono",
        "font-size": String(SVG_HEADING_UNITS),
        "font-weight": "700",
      },
      truncateForSvg(theoremEntry.theorem, 26)
    )
  );

  let y = headerHeight + 10;
  items.forEach((item) => {
    const badgeClass =
      item.tone === "red"
        ? "mrt-svg-badge-red"
        : item.tone === "amber"
          ? "mrt-svg-badge-amber"
          : "mrt-svg-badge-neutral";
    svg.appendChild(
      svgEl("rect", {
        x: "10",
        y: String(y),
        width: "280",
        height: String(item.height),
        rx: "4",
        class: badgeClass,
      })
    );
    svg.appendChild(
      svgEl(
        "text",
        {
          x: "20",
          y: String(y + 22),
          class: "mrt-svg-mono",
          "font-size": String(SVG_TEXT_UNITS),
          "font-weight": "600",
        },
        truncateForSvg(item.name, 28)
      )
    );
    item.roleLines.forEach((rLine, lineIdx) => {
      svg.appendChild(
        svgEl(
          "text",
          {
            x: "20",
            y: String(y + 44 + lineIdx * 20),
            class: "mrt-svg-text",
            "font-size": String(SVG_TEXT_UNITS),
          },
          rLine
        )
      );
    });
    y += item.height + 8;
  });

  return svg;
}

function buildStripSvg(strip, dict, idPrefix) {
  const rowH = 28;
  const headerH = 36;
  const legendH = 54;
  const topPad = headerH + legendH;
  const totalH = topPad + strip.length * rowH + 14;
  const zeroX = 148;
  const unitPx = 15;
  const titleId = `${idPrefix}-title`;
  const descId = `${idPrefix}-desc`;

  const svg = svgEl("svg", {
    class: "mrt-svg",
    viewBox: `0 0 ${SVG_VIEWBOX_WIDTH} ${totalH}`,
    role: "img",
    "aria-labelledby": titleId,
    "aria-describedby": descId,
  });

  svg.appendChild(svgEl("title", { id: titleId }, dict.stripSvgTitle));
  svg.appendChild(svgEl("desc", { id: descId }, dict.stripSvgDesc));

  svg.appendChild(
    svgEl("rect", {
      x: "0",
      y: "0",
      width: "300",
      height: String(totalH),
      class: "mrt-svg-bg",
    })
  );
  svg.appendChild(
    svgEl("rect", {
      x: "0",
      y: "0",
      width: "300",
      height: String(headerH),
      class: "mrt-svg-header",
    })
  );
  // Visible legend: solid bar = Lean Nat, outlined bar = usual integer, so
  // the two bars differ by fill style and by label, not by colour alone.
  svg.appendChild(
    svgEl("rect", { x: "12", y: String(headerH + 10), width: "24", height: "9", class: "mrt-svg-bar-nat" })
  );
  svg.appendChild(
    svgEl(
      "text",
      { x: "44", y: String(headerH + 20), class: "mrt-svg-text", "font-size": String(SVG_TEXT_UNITS) },
      dict.colNatSub
    )
  );
  svg.appendChild(
    svgEl("rect", { x: "12", y: String(headerH + 34), width: "24", height: "9", class: "mrt-svg-bar-int" })
  );
  svg.appendChild(
    svgEl(
      "text",
      { x: "44", y: String(headerH + 44), class: "mrt-svg-text", "font-size": String(SVG_TEXT_UNITS) },
      dict.colIntSub
    )
  );
  svg.appendChild(
    svgEl("line", {
      x1: "0",
      y1: String(topPad),
      x2: String(SVG_VIEWBOX_WIDTH),
      y2: String(topPad),
      class: "mrt-svg-rule",
    })
  );
  svg.appendChild(
    svgEl(
      "text",
      { x: "10", y: "23", class: "mrt-svg-mono", "font-size": String(SVG_TEXT_UNITS), "font-weight": "700" },
      "x"
    )
  );
  svg.appendChild(
    svgEl(
      "text",
      {
        x: String(zeroX),
        y: "23",
        "text-anchor": "middle",
        class: "mrt-svg-text",
        "font-size": String(SVG_TEXT_UNITS),
        "font-weight": "700",
      },
      "0"
    )
  );
  svg.appendChild(
    svgEl(
      "text",
      {
        x: "290",
        y: "23",
        "text-anchor": "end",
        class: "mrt-svg-mono",
        "font-size": String(SVG_TEXT_UNITS),
        "font-weight": "700",
      },
      dict.stripColHeader || "Nat / Int"
    )
  );
  svg.appendChild(
    svgEl("line", {
      x1: String(zeroX),
      y1: String(topPad),
      x2: String(zeroX),
      y2: String(totalH - 6),
      class: "mrt-svg-rule",
    })
  );

  strip.forEach((row, idx) => {
    const y = topPad + 4 + idx * rowH;
    const isWitness = row.x === 3;
    if (isWitness) {
      svg.appendChild(
        svgEl("rect", {
          x: "4",
          y: String(y),
          width: "292",
          height: String(rowH - 2),
          rx: "3",
          class: "mrt-svg-bar-mark",
        })
      );
    }
    svg.appendChild(
      svgEl(
        "text",
        {
          x: "12",
          y: String(y + 19),
          class: "mrt-svg-mono",
          "font-size": String(SVG_TEXT_UNITS),
          "font-weight": isWitness ? "700" : "400",
        },
        String(row.x)
      )
    );
    if (row.int_sub_5 < 0) {
      const w = Math.abs(row.int_sub_5) * unitPx;
      svg.appendChild(
        svgEl("rect", {
          x: String(zeroX - w),
          y: String(y + 4),
          width: String(w),
          height: "8",
          class: "mrt-svg-bar-int",
        })
      );
      svg.appendChild(
        svgEl("rect", {
          x: String(zeroX - 2),
          y: String(y + 15),
          width: "4",
          height: "8",
          class: "mrt-svg-bar-nat",
        })
      );
    } else if (row.int_sub_5 > 0) {
      const w = row.int_sub_5 * unitPx;
      svg.appendChild(
        svgEl("rect", {
          x: String(zeroX),
          y: String(y + 4),
          width: String(w),
          height: "8",
          class: "mrt-svg-bar-int",
        })
      );
      svg.appendChild(
        svgEl("rect", {
          x: String(zeroX),
          y: String(y + 15),
          width: String(w),
          height: "8",
          class: "mrt-svg-bar-nat",
        })
      );
    } else {
      svg.appendChild(
        svgEl("rect", {
          x: String(zeroX - 2),
          y: String(y + 4),
          width: "4",
          height: "8",
          class: "mrt-svg-bar-int",
        })
      );
      svg.appendChild(
        svgEl("rect", {
          x: String(zeroX - 2),
          y: String(y + 15),
          width: "4",
          height: "8",
          class: "mrt-svg-bar-nat",
        })
      );
    }
    svg.appendChild(
      svgEl(
        "text",
        {
          x: "290",
          y: String(y + 19),
          "text-anchor": "end",
          class: "mrt-svg-mono",
          "font-size": String(SVG_TEXT_UNITS),
        },
        `${row.nat_sub_5} / ${row.int_sub_5}`
      )
    );
  });

  return svg;
}

let mountCounter = 0;

const CATEGORY_KEY = Object.freeze({
  toneNeutralLabel: "categoryNeutral",
  toneSorryLabel: "categorySorry",
  toneCompilerLabel: "categoryCompiler",
  toneCustomLabel: "categoryCustom",
});

/**
 * A polite live region that speaks once per settled result: `say(text)`
 * waits INPUT_DEBOUNCE_MS (restarting on each call) and then writes the text
 * only if it differs from what the region already holds.
 */
function makeAnnouncer(liveEl, signal) {
  let timer = null;
  signal.addEventListener("abort", () => clearTimeout(timer));
  return {
    say(text) {
      clearTimeout(timer);
      timer = setTimeout(() => {
        if (liveEl.textContent !== text) liveEl.textContent = text;
      }, INPUT_DEBOUNCE_MS);
    },
  };
}

/** Run `fn` once typing pauses for INPUT_DEBOUNCE_MS; `now()` runs it at once. */
function makeDebounced(fn, signal) {
  let timer = null;
  signal.addEventListener("abort", () => clearTimeout(timer));
  return {
    schedule() {
      clearTimeout(timer);
      timer = setTimeout(fn, INPUT_DEBOUNCE_MS);
    },
    now() {
      clearTimeout(timer);
      fn();
    },
  };
}

/**
 * Parse a decimal natural-number input from 0 to 99 strictly (rejecting empty
 * strings, decimals like "3.0", scientific notation like "1e1", negative zero,
 * and partial/malformed browser <input type="number"> values). Returns null if
 * invalid.
 */
function parseStrictNatInput(inputEl) {
  if (inputEl.validity && inputEl.validity.badInput) return null;
  const raw = String(inputEl.value ?? "").trim();
  if (!/^\d+$/.test(raw)) return null;
  const n = Number(raw);
  if (!Number.isInteger(n) || n < 0 || n > 99) return null;
  return n === 0 ? 0 : n;
}

/**
 * Mount Tools A, B, and C inside `root`.
 * Fetches `math_reading_tools.json`, verifies its SHA-256 with crypto.subtle,
 * and draws nothing (showing a visible alert) if fetch or checksum fails.
 */
export async function mount(root, options = {}) {
  if (!root) throw new Error("mount(root) requires a root element");
  mountCounter += 1;
  const instanceId = `mrt-${mountCounter}`;
  const controller = new AbortController();
  const { signal } = controller;
  let buildController = null;
  function abortAll() {
    if (buildController) {
      buildController.abort();
      buildController = null;
    }
    controller.abort();
  }

  let lang = resolveLang(
    options.lang || root.getAttribute("data-lang") || document.documentElement.getAttribute("lang")
  );
  const dataUrl =
    options.dataUrl || new URL("../data/math_reading_tools.json", import.meta.url);

  root.classList.add("mrt-root");
  root.replaceChildren(el("p", { className: "mrt-plain" }, STRINGS[lang].moduleLoading));

  let payload = null;
  let loadErrorKind = null;

  try {
    const res = await fetch(dataUrl, { credentials: "same-origin", signal });
    if (!res.ok) {
      loadErrorKind = "fetch";
    } else {
      const bundle = await res.json();
      const check = await verifyDataBundle(bundle);
      if (!check.ok) {
        loadErrorKind = "hash";
      } else {
        payload = bundle.payload;
      }
    }
  } catch (err) {
    if (err && err.name === "AbortError") {
      return { destroy: () => controller.abort(), setLang: () => {}, getState: () => ({ lang }) };
    }
    loadErrorKind = "fetch";
  }

  function renderErrorState() {
    const t = STRINGS[lang];
    root.setAttribute("lang", lang === "es" ? "es-MX" : "en");
    const msg = loadErrorKind === "hash" ? t.loadErrorHash : t.loadErrorFetch;
    root.replaceChildren(
      el(
        "div",
        { className: "mrt-alert", role: "alert" },
        el("p", { className: "mrt-alert-title" }, t.loadErrorTitle),
        el("p", { className: "mrt-plain" }, msg)
      )
    );
  }

  if (loadErrorKind || !payload) {
    renderErrorState();
    return {
      destroy: () => {
        abortAll();
        root.replaceChildren();
      },
      setLang: (nextLang) => {
        if (signal.aborted) return;
        lang = resolveLang(nextLang);
        renderErrorState();
      },
      getState: () => ({ lang, ok: false, error: loadErrorKind }),
    };
  }

  const preloadSamples = options.preloadSamples !== false;
  const gridCheck = verifyNatGrid(payload.nat_arithmetic.pairs);
  const sampleAxiomText =
    (payload.axiom_cases.find((c) => c.id === "multi_sample") || payload.axiom_cases[0]).output;
  const sampleMsgText = payload.message_cases.map((c) => c.output).join("\n");

  const state = {
    axiomText: preloadSamples ? sampleAxiomText : "",
    rawA: "3",
    rawB: "5",
    rangeA: "3",
    rangeB: "5",
    msgText: preloadSamples ? sampleMsgText : "",
  };

  function buildAllTools() {
    if (buildController) buildController.abort();
    buildController = new AbortController();
    const buildSignal = buildController.signal;
    const t = STRINGS[lang];
    root.setAttribute("lang", lang === "es" ? "es-MX" : "en");

    // --- Tool A ---
    const taId = `${instanceId}-tool-a-input`;
    const textareaA = el("textarea", {
      id: taId,
      className: "mrt-textarea",
      rows: "6",
    });
    textareaA.value = state.axiomText;
    const liveA = el("p", {
      className: "mrt-live-status",
      "aria-live": "polite",
      "aria-atomic": "true",
    });
    const resultsA = el("div", { className: "mrt-results" });

    function renderToolA(announceChange) {
      const ta = STRINGS[lang].toolA;
      const limited = limitInput(state.axiomText);
      const parsed = parseAxiomLines(limited.text);
      const nodes = [];
      const shortenedNote = limited.shortened ? STRINGS[lang].inputShortened(MAX_INPUT_CHARS) : null;
      if (shortenedNote) nodes.push(el("p", { className: "mrt-note" }, shortenedNote));

      if (parsed.theorems.length === 0 && parsed.unrecognized.length === 0) {
        nodes.push(el("p", { className: "mrt-plain" }, ta.emptyPrompt));
        nodes.push(el("p", { className: "mrt-caption" }, ta.caption));
      } else {
        parsed.theorems.forEach((entry, idx) => {
          const pillItems =
            entry.axioms.length > 0
              ? entry.axioms.map((ax) =>
                  el(
                    "li",
                    { className: "mrt-pill", "data-tone": ax.tone },
                    el("span", { className: "mrt-pill-name" }, ax.name),
                    el("span", { className: "mrt-pill-role" }, `— ${ta[ax.roleKey]}`)
                  )
                )
              : [
                  el(
                    "li",
                    { className: "mrt-pill", "data-tone": "neutral" },
                    el("span", { className: "mrt-pill-name" }, ta.noAxiomsPill)
                  ),
                ];

          const tableRows =
            entry.axioms.length > 0
              ? entry.axioms.map((ax) =>
                  el(
                    "tr",
                    {},
                    el("td", {}, el("code", {}, ax.name)),
                    el("td", {}, ta[ax.roleKey]),
                    el("td", {}, ta[CATEGORY_KEY[ax.roleKey]])
                  )
                )
              : [
                  el(
                    "tr",
                    {},
                    el("td", {}, ta.noAxiomsPill),
                    el("td", {}, "—"),
                    el("td", {}, ta.categoryNone)
                  ),
                ];

          nodes.push(
            el(
              "div",
              { className: "mrt-theorem-box" },
              el("h3", { className: "mrt-theorem-name" }, entry.theorem),
              el("ul", { className: "mrt-pill-list" }, pillItems),
              el(
                "div",
                { className: "mrt-svg-wrap" },
                buildAxiomSvg(entry, ta, `${instanceId}-ax-${idx}`)
              ),
              el(
                "div",
                {
                  className: "mrt-table-wrap",
                  role: "region",
                  tabindex: "0",
                  "aria-label": ta.tableCaption(entry.theorem),
                },
                el(
                  "table",
                  { className: "mrt-table" },
                  el("caption", {}, ta.tableCaption(entry.theorem)),
                  el(
                    "thead",
                    {},
                    el(
                      "tr",
                      {},
                      el("th", { scope: "col" }, ta.colAxiom),
                      el("th", { scope: "col" }, ta.colRole),
                      el("th", { scope: "col" }, ta.colKind)
                    )
                  ),
                  el("tbody", {}, tableRows)
                )
              ),
              el("p", { className: "mrt-caption" }, ta.caption)
            )
          );
        });

        if (parsed.unrecognized.length > 0) {
          nodes.push(
            el(
              "div",
              { className: "mrt-unrecognized-box" },
              el("p", { className: "mrt-label" }, ta.unrecognizedHeading),
              el("p", { className: "mrt-plain" }, ta.unrecognizedNote),
              el("pre", { className: "mrt-pre" }, parsed.unrecognized.join("\n")),
              el("p", { className: "mrt-caption" }, ta.caption)
            )
          );
        }
      }

      resultsA.replaceChildren(...nodes);
      if (announceChange) {
        resultsA.classList.remove("mrt-result-updated");
        void resultsA.offsetWidth;
        resultsA.classList.add("mrt-result-updated");
        const msg = ta.announce(parsed.theorems.length, parsed.unrecognized.length);
        liveA.textContent = shortenedNote ? `${msg} ${shortenedNote}` : msg;
      }
    }
    const debouncedA = makeDebounced(() => renderToolA(true), buildSignal);

    textareaA.addEventListener(
      "input",
      () => {
        state.axiomText = textareaA.value;
        debouncedA.schedule();
      },
      { signal: buildSignal }
    );

    const sampleBtnA = el(
      "button",
      { type: "button", className: "mrt-btn" },
      t.toolA.sampleButton
    );
    sampleBtnA.addEventListener(
      "click",
      () => {
        state.axiomText = sampleAxiomText;
        textareaA.value = state.axiomText;
        debouncedA.now();
      },
      { signal: buildSignal }
    );

    const clearBtnA = el(
      "button",
      { type: "button", className: "mrt-btn mrt-btn-secondary" },
      t.toolA.clearButton
    );
    clearBtnA.addEventListener(
      "click",
      () => {
        state.axiomText = "";
        textareaA.value = "";
        debouncedA.now();
      },
      { signal: buildSignal }
    );

    const sectionA = el(
      "section",
      { className: "mrt-card", "aria-labelledby": `${instanceId}-a-h` },
      el(
        "div",
        { className: "mrt-card-header" },
        el("h2", { id: `${instanceId}-a-h`, className: "mrt-title" }, t.toolA.heading),
        el("p", { className: "mrt-subtitle" }, t.toolA.subtitle)
      ),
      el(
        "div",
        {},
        el("label", { for: taId, className: "mrt-label" }, t.toolA.inputLabel),
        textareaA
      ),
      el("div", { className: "mrt-actions" }, sampleBtnA, clearBtnA),
      liveA,
      resultsA
    );

    // --- Tool B ---
    const tb = t.toolB;
    const idNumA = `${instanceId}-num-a`;
    const idRangeA = `${instanceId}-range-a`;
    const idNumB = `${instanceId}-num-b`;
    const idRangeB = `${instanceId}-range-b`;

    const inputNumA = el("input", {
      id: idNumA,
      type: "number",
      min: "0",
      max: "99",
      step: "1",
      className: "mrt-number-input",
      value: state.rawA,
    });
    inputNumA.value = state.rawA;
    const inputRangeA = el("input", {
      id: idRangeA,
      type: "range",
      min: "0",
      max: "99",
      step: "1",
      className: "mrt-range-input",
      value: state.rangeA,
      "aria-label": tb.rangeLabelA,
    });
    inputRangeA.value = state.rangeA;

    const inputNumB = el("input", {
      id: idNumB,
      type: "number",
      min: "0",
      max: "99",
      step: "1",
      className: "mrt-number-input",
      value: state.rawB,
    });
    inputNumB.value = state.rawB;
    const inputRangeB = el("input", {
      id: idRangeB,
      type: "range",
      min: "0",
      max: "99",
      step: "1",
      className: "mrt-range-input",
      value: state.rangeB,
      "aria-label": tb.rangeLabelB,
    });
    inputRangeB.value = state.rangeB;

    const liveB = el("p", {
      className: "mrt-live-status",
      "aria-live": "polite",
      "aria-atomic": "true",
    });
    const resultsB = el("div", { className: "mrt-results" });
    const announcerB = makeAnnouncer(liveB, buildSignal);

    function renderToolB(announceChange) {
      const bStr = STRINGS[lang].toolB;
      state.rawA = String(inputNumA.value ?? "");
      state.rawB = String(inputNumB.value ?? "");
      const numA = parseStrictNatInput(inputNumA);
      const numB = parseStrictNatInput(inputNumB);
      if (numA === null || numB === null) {
        // Shown in the box and spoken once, through liveB only (no role=alert here).
        resultsB.replaceChildren(
          el("div", { className: "mrt-alert" }, el("p", { className: "mrt-plain" }, bStr.rangeError))
        );
        if (announceChange) announcerB.say(bStr.rangeError);
        return;
      }

      const cmp = computeNatComparison(numA, numB);

      const subNote = cmp.sub.differs
        ? bStr.diffSubTrunc
        : bStr.diffSubSame(cmp.sub.lean);
      const divNote =
        cmp.div.usualKind === "undefined"
          ? bStr.diffDivZero
          : cmp.div.differs
            ? bStr.diffDivTrunc(cmp.div.lean, cmp.div.remainder)
            : bStr.diffDivSame(cmp.div.lean);
      const modNote = cmp.mod.differs
        ? bStr.diffModZero
        : bStr.diffModSame(cmp.mod.lean);

      const rows = [
        {
          op: `${numA} - ${numB}`,
          lean: String(cmp.sub.lean),
          usual: String(cmp.sub.usual),
          note: subNote,
          differs: cmp.sub.differs,
        },
        {
          op: `${numA} / ${numB}`,
          lean: String(cmp.div.lean),
          usual: formatUsualDiv(cmp.div, bStr),
          note: divNote,
          differs: cmp.div.differs,
        },
        {
          op: `${numA} % ${numB}`,
          lean: String(cmp.mod.lean),
          usual:
            cmp.mod.usualKind === "undefined"
              ? bStr.undefinedMod
              : String(cmp.mod.usualValue),
          note: modNote,
          differs: cmp.mod.differs,
        },
      ];

      const compTable = el(
        "div",
        {
          className: "mrt-table-wrap",
          role: "region",
          tabindex: "0",
          "aria-label": bStr.comparisonTableLabel,
        },
        el(
          "table",
          { className: "mrt-table" },
          el("caption", {}, bStr.compTableCaption(numA, numB)),
          el(
            "thead",
            {},
            el(
              "tr",
              {},
              el("th", { scope: "col" }, bStr.colOperation),
              el("th", { scope: "col" }, bStr.colLean),
              el("th", { scope: "col" }, bStr.colUsual),
              el("th", { scope: "col" }, bStr.colNote)
            )
          ),
          el(
            "tbody",
            {},
            rows.map((r) =>
              el(
                "tr",
                { className: r.differs ? "mrt-row-diff" : "" },
                el("td", { className: "mrt-cell-nowrap" }, el("code", {}, r.op)),
                el("td", { className: "mrt-cell-nowrap" }, el("code", {}, r.lean)),
                el("td", { className: "mrt-cell-nowrap" }, r.usual),
                el("td", { className: "mrt-cell-note" }, r.note)
              )
            )
          )
        )
      );

      resultsB.replaceChildren(compTable);
      if (announceChange) {
        resultsB.classList.remove("mrt-result-updated");
        void resultsB.offsetWidth;
        resultsB.classList.add("mrt-result-updated");
        announcerB.say(bStr.announce(numA, numB, cmp.sub.lean, cmp.div.lean, cmp.mod.lean));
      }
    }

    function bindPair(numEl, rangeEl, stateKey) {
      numEl.addEventListener(
        "input",
        () => {
          const val = parseStrictNatInput(numEl);
          if (val !== null) {
            rangeEl.value = String(val);
            state[stateKey] = rangeEl.value;
          }
          renderToolB(true);
        },
        { signal: buildSignal }
      );
      rangeEl.addEventListener(
        "input",
        () => {
          numEl.value = rangeEl.value;
          state[stateKey] = rangeEl.value;
          renderToolB(true);
        },
        { signal: buildSignal }
      );
    }
    bindPair(inputNumA, inputRangeA, "rangeA");
    bindPair(inputNumB, inputRangeB, "rangeB");

    const selfCheckNode =
      gridCheck.mismatches.length === 0
        ? el(
            "p",
            { className: "mrt-selfcheck" },
            tb.selfCheckOk(gridCheck.agreed, gridCheck.total, payload.lean_short_version)
          )
        : el(
            "div",
            { className: "mrt-alert", role: "alert" },
            el("p", { className: "mrt-alert-title" }, tb.selfCheckFailTitle),
            el(
              "p",
              { className: "mrt-plain" },
              tb.selfCheckFailBody(
                gridCheck.agreed,
                gridCheck.total,
                payload.lean_short_version,
                gridCheck.mismatches
                  .slice(0, 3)
                  .map((m) => tb.mismatchItem(m.a, m.b, m.expected, m.computed))
                  .join("; ")
              )
            )
          );

    const cxRun = payload.nat_arithmetic.counterexample_run;
    const strip = payload.nat_arithmetic.counterexample_strip;
    const stripTable = el(
      "div",
      {
        className: "mrt-table-wrap",
        role: "region",
        tabindex: "0",
        "aria-label": tb.stripCaption,
      },
      el(
        "table",
        { className: "mrt-table" },
        el("caption", {}, tb.stripCaption),
        el(
          "thead",
          {},
          el(
            "tr",
            {},
            el("th", { scope: "col" }, tb.colX),
            el("th", { scope: "col" }, tb.colNatSub),
            el("th", { scope: "col" }, tb.colIntSub)
          )
        ),
        el(
          "tbody",
          {},
          strip.map((row) =>
            el(
              "tr",
              { className: row.nat_sub_5 !== row.int_sub_5 ? "mrt-row-diff" : "" },
              el("td", {}, String(row.x)),
              el("td", {}, String(row.nat_sub_5)),
              el("td", {}, String(row.int_sub_5))
            )
          )
        )
      )
    );

    const exampleBox = el(
      "div",
      { className: "mrt-example-box" },
      el("h3", { className: "mrt-theorem-name" }, tb.exampleHeading),
      el("p", { className: "mrt-plain" }, tb.exampleStatement),
      el(
        "p",
        { className: "mrt-meta" },
        tb.exampleMeta(cxRun.command.join(" "), cxRun.exit_code)
      ),
      el("pre", { className: "mrt-pre" }, `${cxRun.source.trim()}\n\n${cxRun.output}`),
      el("div", { className: "mrt-svg-wrap" }, buildStripSvg(strip, tb, `${instanceId}-strip`)),
      stripTable
    );

    const sectionB = el(
      "section",
      { className: "mrt-card", "aria-labelledby": `${instanceId}-b-h` },
      el(
        "div",
        { className: "mrt-card-header" },
        el("h2", { id: `${instanceId}-b-h`, className: "mrt-title" }, tb.heading),
        el("p", { className: "mrt-subtitle" }, tb.subtitle)
      ),
      selfCheckNode,
      el(
        "div",
        { className: "mrt-controls" },
        el(
          "div",
          { className: "mrt-number-pair" },
          el("label", { for: idNumA, className: "mrt-label" }, tb.labelA),
          el("div", { className: "mrt-number-row" }, inputNumA, inputRangeA)
        ),
        el(
          "div",
          { className: "mrt-number-pair" },
          el("label", { for: idNumB, className: "mrt-label" }, tb.labelB),
          el("div", { className: "mrt-number-row" }, inputNumB, inputRangeB)
        )
      ),
      liveB,
      resultsB,
      exampleBox,
      el("p", { className: "mrt-limit" }, tb.limit)
    );

    // --- Tool C ---
    const tcId = `${instanceId}-tool-c-input`;
    const textareaC = el("textarea", {
      id: tcId,
      className: "mrt-textarea",
      rows: "7",
    });
    textareaC.value = state.msgText;
    const liveC = el("p", {
      className: "mrt-live-status",
      "aria-live": "polite",
      "aria-atomic": "true",
    });
    const resultsC = el("div", { className: "mrt-results" });

    function renderToolC(announceChange) {
      const tc = STRINGS[lang].toolC;
      const limited = limitInput(state.msgText);
      const items = parseLeanMessages(limited.text);
      const nodes = [];
      const shortenedNote = limited.shortened ? STRINGS[lang].inputShortened(MAX_INPUT_CHARS) : null;
      if (shortenedNote) nodes.push(el("p", { className: "mrt-note" }, shortenedNote));

      if (items.length === 0) {
        nodes.push(el("p", { className: "mrt-plain" }, tc.emptyPrompt));
      } else {
        let recognizedCount = 0;
        for (const item of items) {
          if (item.recognized) recognizedCount += 1;
          const loc = lang === "es" ? item.locationEs : item.location;
          let plainText = tc.unrecognizedLine;
          let extraNode = null;

          if (item.kind === "unknown_identifier") {
            plainText = tc.explainUnknownId(item.name, loc);
            extraNode = el("p", { className: "mrt-plain" }, tc.unknownIdFollowup);
          } else if (item.kind === "unknown_constant") {
            plainText = tc.explainUnknownConst(item.name, loc);
            extraNode = el("p", { className: "mrt-plain" }, tc.unknownIdFollowup);
          } else if (item.kind === "unsolved_goals") {
            plainText = tc.explainUnsolvedGoals(loc);
          } else if (item.kind === "declaration_uses_sorry") {
            plainText = tc.explainSorry(loc);
          }

          nodes.push(
            el(
              "div",
              { className: "mrt-message-box" },
              el("p", { className: "mrt-label" }, tc.originalLabel),
              el("pre", { className: "mrt-pre" }, item.verbatim),
              el("p", { className: "mrt-label" }, tc.plainLabel),
              el("p", { className: "mrt-plain" }, plainText),
              extraNode
            )
          );
        }
        if (announceChange) {
          const msg = tc.announce(items.length, recognizedCount);
          liveC.textContent = shortenedNote ? `${msg} ${shortenedNote}` : msg;
        }
      }

      if (items.length === 0 && announceChange) {
        const msg = tc.announce(0, 0);
        liveC.textContent = shortenedNote ? `${msg} ${shortenedNote}` : msg;
      }

      resultsC.replaceChildren(...nodes);
      if (announceChange) {
        resultsC.classList.remove("mrt-result-updated");
        void resultsC.offsetWidth;
        resultsC.classList.add("mrt-result-updated");
      }
    }
    const debouncedC = makeDebounced(() => renderToolC(true), buildSignal);

    textareaC.addEventListener(
      "input",
      () => {
        state.msgText = textareaC.value;
        debouncedC.schedule();
      },
      { signal: buildSignal }
    );

    const sampleBtnC = el(
      "button",
      { type: "button", className: "mrt-btn" },
      t.toolC.sampleButton
    );
    sampleBtnC.addEventListener(
      "click",
      () => {
        state.msgText = sampleMsgText;
        textareaC.value = state.msgText;
        debouncedC.now();
      },
      { signal: buildSignal }
    );

    const clearBtnC = el(
      "button",
      { type: "button", className: "mrt-btn mrt-btn-secondary" },
      t.toolC.clearButton
    );
    clearBtnC.addEventListener(
      "click",
      () => {
        state.msgText = "";
        textareaC.value = "";
        debouncedC.now();
      },
      { signal: buildSignal }
    );

    const sectionC = el(
      "section",
      { className: "mrt-card", "aria-labelledby": `${instanceId}-c-h` },
      el(
        "div",
        { className: "mrt-card-header" },
        el("h2", { id: `${instanceId}-c-h`, className: "mrt-title" }, t.toolC.heading),
        el("p", { className: "mrt-subtitle" }, t.toolC.subtitle)
      ),
      el(
        "div",
        {},
        el("label", { for: tcId, className: "mrt-label" }, t.toolC.inputLabel),
        textareaC
      ),
      el("div", { className: "mrt-actions" }, sampleBtnC, clearBtnC),
      liveC,
      resultsC,
      el("p", { className: "mrt-limit" }, t.toolC.limit)
    );

    root.replaceChildren(el("div", { className: "mrt-stack" }, sectionA, sectionB, sectionC));
    renderToolA(false);
    renderToolB(false);
    renderToolC(false);
  }

  buildAllTools();

  return {
    destroy: () => {
      abortAll();
      root.replaceChildren();
    },
    setLang: (nextLang) => {
      if (signal.aborted) return;
      lang = resolveLang(nextLang);
      buildAllTools();
    },
    getState: () => ({
      lang,
      ok: true,
      gridAgreed: gridCheck.agreed,
      gridTotal: gridCheck.total,
    }),
  };
}
