/**
 * @module m12-reading-proof
 * Folio M.12, "Reading a machine-checked proof": draws figure 1 (knockout map and ingredient labels) and
 * figure 2 (the misstated-statement strip) from src/data/m12_reading_proof.json. Figures 3 and 4 are quoted
 * cards written by the builder; this module re-checks the hashes of their quoted files.
 *
 * Before anything is drawn:
 *   1. the data file's bytes are hashed with crypto.subtle (SHA-256) and compared with data-sha256 on the
 *      section; a mismatch shows an error and draws nothing;
 *   2. recheck(data) re-parses Lean's printed output in the browser and compares it with every structured
 *      value the figures use (axioms, error lines, names, #eval values, quoted-file hashes); any difference
 *      shows an error and draws nothing. The status line says how many items were checked.
 *
 * Motion: three things move, each once, only after the reader acts: the knockout propagation (each affected edge
 * draws in 400 ms, cubic-bezier(.2,0,0,1), then its badge crossfades in 160 ms; the whole cascade is capped at 2 s),
 * the timeline's check-to-claim lines (drawn once), and the "what Lean read" row (one 150 ms fade). The credits,
 * criteria, second-checker lanes, scale ruler, trust card and people constellation are drawn still, from
 * data.context. Reduced motion shows the end state at once. No loops, nothing starts by itself.
 * Test hooks: ?state=none|stepA|stepB[,read][,links] applies a state on load; ?t=SECONDS freezes its animation there.
 *
 * Visual grammar (provenance figures: timeline, people, trust card, ruler): shape = who (circle person, circle with
 * a dot group, rounded square tool); fill = a claim by its owner, ring = a check by someone else; solid line =
 * recorded by a tool or stated in a file, dashed = absent or not established; red only for a gap or failure;
 * hatching = illustration. legendStrip() draws the marks one figure uses, with words, above its caption.
 * Dependency figures (the knockout chain) keep the Lean blueprint convention and carry no legend strip.
 *
 * SVG text is never smaller than 12 units (FS below); tests/test_m12_reading_proof.py scans for smaller sizes.
 *
 * CSP-safe: createElementNS / createElement / textContent / setAttribute / classList only; no innerHTML, no
 * inline styles, no eval. The pure functions are exported for tests (node runs them without a DOM).
 */

import { classifyAxiom as classifyToolAxiom, parseAxiomLines } from "./math-reading-tools.mjs";

const SVG_NS = "http://www.w3.org/2000/svg";
/** The data file, with the first 12 hex digits of its expected SHA-256 as a cache-busting query. */
const dataUrl = (sha) => new URL(`../data/m12_reading_proof.json?v=${String(sha).slice(0, 12)}`, import.meta.url);
export const STANDARD_AXIOMS = Object.freeze(["propext", "Classical.choice", "Quot.sound"]);
/** The three SVG type sizes (user units; matches --m12-fs-* in m12-reading-proof.css). Never below 13.5 so rendered text stays >= 11 px at 320 px without negative-margin card bleed. */
export const FS = Object.freeze({ small: 13.5, body: 14.5, title: 15.5 });
/** Radii (user units; --m12-r-*): boxes, pills (half the height: SVG would clamp a large rx per axis and draw
 * elliptical ends), cells. */
export const R = Object.freeze({ box: 6, pill: (h) => h / 2, cell: 2 });
/** Knockout propagation timing (ms). */
export const KO_MOTION = Object.freeze({ edge: 400, badge: 160, cap: 2000, easing: "cubic-bezier(.2,0,0,1)" });
const NUM_WORDS = {
  en: ["no", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten"],
  es: ["ninguna", "una", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez"],
};
const numWord = (n, l) => (NUM_WORDS[l] && NUM_WORDS[l][n]) || String(n);

const LABELS = {
  en: {
    status: { removed: "removed", breaks: "breaks", gap: "no error, gap", stands: "stands" },
    noAxioms: "no axioms",
    notInFile: "not in the file",
    namedBy: "named by",
    yes: "yes",
    no: "no",
    checked: (n) =>
      `Checked in this browser: data file hash matches; ${n} items re-checked for shape and internal agreement ` +
      "(Lean's printed text parsed again, quoted-file hashes, sources, numbers and runs).",
    hashBad: (want, got) =>
      `The data file did not match its recorded SHA-256 checksum (expected ${String(want).slice(0, 12)}…, got ${String(got).slice(0, 12)}…), so the figures are not drawn. ` +
      "The tables below were written when the page was built.",
    recheckBad: (bad, n) =>
      `The data file hash matches, but ${bad} of ${n} items failed the re-check for shape and internal agreement, so the figures are not drawn.`,
    recheckCrash: "The data file hash matches, but the re-check stopped with an error, so the figures are not drawn. The tables below hold the same values.",
    loadBad: "The data file could not be loaded, so the figures are not drawn. The tables below hold the same values.",
    live: {
      none: "Nothing removed. Lean accepts all three theorems, and each label reads no axioms.",
      removed: (r) => `${r} removed.`,
      breaks: (names) => `Lean prints an error at ${names}, the line that names a missing theorem.`,
      breaksGap: "Lean records it anyway, and its label reads sorryAx.",
      gap: (names) => `${names} gets no error of its own, yet its label now reads sorryAx: the gap reached it through the chain.`,
      clean: (names) => `${names} keeps no axioms.`,
    },
    rowMeant: "What you meant: x = 5",
    rowRead: "What Lean read: x − 5 = 0",
    rowValue: "x − 5, as Lean computes it",
    witness: (w) => `x = ${w}: the witness Lean accepted`,
    readOn: "Lean's row is shown: x − 5 = 0 is true for every x from 0 to 5.",
    readOff: "Lean's row is hidden.",
    glosses: {
      "addComm'": "a + b = b + a",
      lem: "p or not p (classical logic)",
      broken: "a * b = b * a, proof left as sorry",
      nd: "2 + 2 = 4, by native_decide",
      looks_like_x_is_five: "there is an x with x − 5 = 0 and x ≠ 5",
    },
    misNote: "no axioms, and still not the statement you meant",
    axiomWords: { gap: "unfinished: a gap", native: "trusts compiled code", author: "an extra assumption declared by the author" },
    unreadTitle: "I could not read this line",
    stepGloss: { stepA: "n + 0 = n", stepB: "0 + n = n", stepC: "0 + (0 + n) = n" },
    kind: { claim: "claim", check: "check by someone else", toolfix: "tool fix" },
    linksOn: (checks, claims) =>
      `Each line on the left joins a check to the claim it checked: ${numWord(checks, "en")} ${checks === 1 ? "check" : "checks"}, ` +
      `on ${numWord(claims, "en")} ${claims === 1 ? "claim" : "claims"}.`,
    linksOff: "The check-to-claim lines are hidden.",
    laneLean: "Lean",
    laneChecker: "leanchecker",
    lcRun: { default: "replay", paranoid: "paranoid", fresh: "--fresh", control: "control" },
    laneBand: "Both lanes run Lean's own kernel, so both trust Lean's logic; this is not an independent kernel.",
    decade: { 2: "100", 3: "1,000", 4: "10,000", 5: "100,000", 6: "1 million", 7: "10 million", 8: "100 million" },
    logNote: "Each step down is ten times more.",
    trustWords: { yes: "yes", partial: ["in", "part"], no: "no", "not stated": ["not", "stated"], quoted: "quoted" },
    trustHeads: { lean: ["Lean"], second: ["2nd", "kernel"], compared: ["compared"], human: ["human"], refereed: ["refereed"] },
    criteriaHeadLeft: "Questions",
    criteriaHeadRight: "Moves",
    criteriaMovePrefix: "M",
    trustLegend: "Each cell says its answer in words; the fill repeats it: solid for yes, light for in part, an outline for no, a dashed outline for not stated.",
    legend: {
      person: "person",
      group: "group",
      tool: "tool, program or AI model",
      claim: "claim, by its owner",
      check: "check by someone else",
      toolfix: "fix to a checking tool",
      stated: "solid line: a repository file states the link",
      checklink: "line: a check joined to its claim",
      measured: "filled: read from a file at the pinned commit",
      cited: "open: as a cited page states it",
      dashed: "dashed: absent or not established",
      gap: "red: a gap or a failure",
      hatch: "hatching: illustration, not data",
      cellYes: "yes",
      cellPart: "in part",
      cellNo: "no",
      cellNot: "not stated",
      title: "Marks in this figure",
    },
  },
  es: {
    status: { removed: "quitado", breaks: "falla", gap: "sin error, hueco", stands: "se sostiene" },
    noAxioms: "sin axiomas",
    notInFile: "no está en el archivo",
    namedBy: "nombrado por",
    yes: "sí",
    no: "no",
    checked: (n) =>
      `Revisado en este navegador: el hash del archivo de datos coincide; ${n} elementos revisados de nuevo en su ` +
      "forma y su concordancia interna (el texto que imprimió Lean, analizado otra vez, hashes de archivos citados, " +
      "fuentes, números y corridas).",
    hashBad: (want, got) =>
      `El archivo de datos no coincidió con su suma SHA-256 guardada (se esperaba ${String(want).slice(0, 12)}… y se obtuvo ${String(got).slice(0, 12)}…), así que las figuras no se dibujan. ` +
      "Las tablas de abajo se escribieron al construir la página.",
    recheckBad: (bad, n) =>
      `El hash del archivo de datos coincide, pero ${bad} de ${n} elementos no pasaron la revisión de forma y concordancia interna, así que las figuras no se dibujan.`,
    recheckCrash: "El hash del archivo de datos coincide, pero la revisión se detuvo con un error, así que las figuras no se dibujan. Las tablas de abajo tienen los mismos valores.",
    loadBad: "No se pudo cargar el archivo de datos, así que las figuras no se dibujan. Las tablas de abajo tienen los mismos valores.",
    live: {
      none: "Nada quitado. Lean acepta los tres teoremas, y cada etiqueta dice sin axiomas.",
      removed: (r) => `${r} quitado.`,
      breaks: (names) => `Lean imprime un error en ${names}, la línea que nombra un teorema que falta.`,
      breaksGap: "Lean lo registra de todos modos, y su etiqueta dice sorryAx.",
      gap: (names) => `${names} no recibe ningún error propio, pero su etiqueta ahora dice sorryAx: el hueco le llegó a través de la cadena.`,
      clean: (names) => `${names} se queda sin axiomas.`,
    },
    rowMeant: "Lo que querías: x = 5",
    rowRead: "Lo que Lean leyó: x − 5 = 0",
    rowValue: "x − 5, como lo calcula Lean",
    witness: (w) => `x = ${w}: el testigo que Lean aceptó`,
    readOn: "Se muestra la fila de Lean: x − 5 = 0 es verdadero para todo x de 0 a 5.",
    readOff: "La fila de Lean está oculta.",
    glosses: {
      "addComm'": "a + b = b + a",
      lem: "p o no p (lógica clásica)",
      broken: "a * b = b * a, demostración dejada como sorry",
      nd: "2 + 2 = 4, con native_decide",
      looks_like_x_is_five: "existe un x con x − 5 = 0 y x ≠ 5",
    },
    misNote: "sin axiomas, y aun así no es el enunciado que querías",
    axiomWords: { gap: "sin terminar: un hueco", native: "confía en código compilado", author: "una suposición extra declarada por la persona autora" },
    unreadTitle: "No pude leer esta línea",
    stepGloss: { stepA: "n + 0 = n", stepB: "0 + n = n", stepC: "0 + (0 + n) = n" },
    kind: { claim: "afirmación", check: "revisión de alguien más", toolfix: "arreglo de herramienta" },
    linksOn: (checks, claims) =>
      `Cada línea a la izquierda une una revisión con la afirmación que revisó: ${numWord(checks, "es")} ${checks === 1 ? "revisión" : "revisiones"}, ` +
      `sobre ${numWord(claims, "es")} ${claims === 1 ? "afirmación" : "afirmaciones"}.`,
    linksOff: "Las líneas entre revisiones y afirmaciones están ocultas.",
    laneLean: "Lean",
    laneChecker: "leanchecker",
    lcRun: { default: "repaso", paranoid: "paranoico", fresh: "--fresh", control: "control" },
    laneBand: "Ambos carriles usan el propio núcleo de Lean, así que ambos confían en su lógica; no es un núcleo independiente.",
    decade: { 2: "100", 3: "1,000", 4: "10,000", 5: "100,000", 6: "1 millón", 7: "10 millones", 8: "100 millones" },
    logNote: "Cada paso hacia abajo vale diez veces más.",
    trustWords: { yes: "sí", partial: ["en", "parte"], no: "no", "not stated": ["no se", "indica"], quoted: "cita" },
    trustHeads: { lean: ["Lean"], second: ["2.º", "núcleo"], compared: ["cotejado"], human: ["humano"], refereed: ["arbitrado"] },
    criteriaHeadLeft: "Preguntas",
    criteriaHeadRight: "Pasos",
    criteriaMovePrefix: "P",
    trustLegend: "Cada celda dice su respuesta con palabras; el relleno la repite: sólido para sí, claro para en parte, solo contorno para no, contorno punteado para no se indica.",
    legend: {
      person: "persona",
      group: "grupo",
      tool: "herramienta, programa o modelo de IA",
      claim: "afirmación, de quien la hace",
      check: "revisión de alguien más",
      toolfix: "arreglo de una herramienta de verificación",
      stated: "línea continua: un archivo del repositorio dice el vínculo",
      checklink: "línea: une una revisión con su afirmación",
      measured: "relleno: leído de un archivo en el commit fijado",
      cited: "hueco: como lo dice una página citada",
      dashed: "punteado: ausente o no establecido",
      gap: "rojo: un hueco o una falla",
      hatch: "rayado: ilustración, no datos",
      cellYes: "sí",
      cellPart: "en parte",
      cellNo: "no",
      cellNot: "no se indica",
      title: "Marcas de esta figura",
    },
  },
};

/* ------------------------------------------------------------------ pure logic (no DOM) */

const ROLE_TO_KIND = Object.freeze({
  toneNeutralLabel: "standard",
  toneSorryLabel: "gap",
  toneCompilerLabel: "native",
  toneCustomLabel: "author",
});

/**
 * Axiom kinds (delegated to math-reading-tools.mjs so one parser & classifier govern every page):
 *   standard (propext, Classical.choice, Quot.sound): neutral;
 *   gap (sorryAx): red, "unfinished: a gap";
 *   native (<decl>._native.<tactic>.ax_*): red, "trusts compiled code";
 *   author (any other axiom): amber, "an extra assumption declared by the author".
 */
export function classifyAxiom(name) {
  return ROLE_TO_KIND[classifyToolAxiom(name).roleKey] || "author";
}

/** Red is only for sorryAx and native axioms. */
export function isRed(name) {
  const k = classifyAxiom(name);
  return k === "gap" || k === "native";
}

/** Amber: an axiom the author declared (not standard, not sorryAx, not native). */
export function isAmber(name) {
  return classifyAxiom(name) === "author";
}

/** A Lean message with a position (file:line:col: severity: ...) is a known kind of line, not an axiom line. */
const MESSAGE_RE = /^[\w./-]+\.lean:\d+:\d+: /;

/**
 * Lean's `#print axioms` lines -> { found: { theorem: [axioms] }, unread: [lines] }.
 * Delegates parsing to parseAxiomLines in math-reading-tools.mjs so wrapped lists, escaped names («...»),
 * and apostrophes behave identically everywhere; any unreadable line that looks like an axiom report (starts
 * with a quote or mentions axioms, excluding known Lean file:line:col diagnostics) is returned verbatim in `unread`.
 */
export function parseAxiomsDetailed(output) {
  const { theorems, unrecognized } = parseAxiomLines(output);
  const found = {};
  for (const entry of theorems) {
    found[entry.theorem] = entry.axioms.map((a) => a.name);
  }
  const unread = [];
  let inBrokenWrap = false;
  for (const line of unrecognized) {
    if (!line.trim() || MESSAGE_RE.test(line)) {
      inBrokenWrap = false;
      continue;
    }
    if (inBrokenWrap && /^\s+\S/.test(line)) {
      unread.push(line);
      continue;
    }
    inBrokenWrap = false;
    if (/^'/.test(line) || /axiom/i.test(line)) {
      unread.push(line);
      if (/^'.+' depends on axioms: \[/.test(line)) inBrokenWrap = true;
    }
  }
  return { found, unread };
}

/** Lean's `#print axioms` lines -> { theorem: [axioms] } (see parseAxiomsDetailed for the lines it cannot read). */
export function parseAxioms(output) {
  return parseAxiomsDetailed(output).found;
}

/** The metaprogram's "uses X: [..]" lines -> { theorem: [names its proof term mentions] }. */
export function parseUses(output) {
  const found = {};
  for (const line of String(output).split("\n")) {
    const m = /^uses (\S+): \[(.*)\]$/.exec(line);
    if (m) found[m[1]] = m[2].trim() ? m[2].split(",").map((s) => s.trim()) : [];
  }
  return found;
}

/** Errors keyed by the theorem declared on the error's line (Lean prints file:line:col). */
export function parseErrors(output, source) {
  const byLine = {};
  String(source)
    .split("\n")
    .forEach((line, i) => {
      const m = /^theorem (\S+) /.exec(line);
      if (m) byLine[i + 1] = m[1];
    });
  const found = {};
  for (const line of String(output).split("\n")) {
    const m = /^([\w.]+\.lean):(\d+):(\d+): error(?:\([^)]*\))?: (.*)$/.exec(line);
    if (m) {
      const name = byLine[Number(m[2])] || "(other)";
      (found[name] = found[name] || []).push(m[4]);
    }
  }
  return found;
}

export function nodeStatus(t) {
  if (!t.present) return "removed";
  if (t.errors.length) return "breaks";
  if ((t.axioms || []).some(isRed)) return "gap";
  return "stands";
}

const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);

function utf8(text) {
  return new TextEncoder().encode(text);
}

export async function sha256Hex(bytes) {
  const digest = await globalThis.crypto.subtle.digest("SHA-256", bytes);
  return Array.from(new Uint8Array(digest), (b) => b.toString(16).padStart(2, "0")).join("");
}

/** Compare the data file's bytes with the SHA-256 the page was built with. */
export async function verifyBytes(bytes, expectedHex) {
  const got = await sha256Hex(bytes);
  return { ok: got === String(expectedHex).toLowerCase(), got };
}

/**
 * Re-derive every structured value the figures draw from the raw text recorded in the data file.
 * Returns { checked, failures } where failures lists what did not match.
 */
export async function recheck(data) {
  let checked = 0;
  const failures = [];
  const expect = (ok, what) => {
    checked += 1;
    if (!ok) failures.push(what);
  };

  const chainRuns = Object.entries(data.chain.runs).concat([["omega", data.chain.omega_variant]]);
  for (const [key, run] of chainRuns) {
    const ax = parseAxioms(run.output);
    const errs = parseErrors(run.output, run.source);
    const uses = parseUses(run.output);
    for (const name of data.chain.theorems) {
      const t = run.theorems[name];
      const inSource = new RegExp(`^theorem ${name} `, "m").test(run.source);
      expect(t.present === inSource, `${key}/${name}: present`);
      if (t.present) {
        expect(same(t.axioms, ax[name]), `${key}/${name}: axioms`);
        expect(same(t.errors, errs[name] || []), `${key}/${name}: errors`);
        expect(same(t.uses, uses[name]), `${key}/${name}: uses`);
      } else {
        expect(!(name in ax) && t.axioms === null, `${key}/${name}: absent`);
      }
    }
  }

  const labelAx = parseAxioms(data.labels.output);
  for (const row of data.labels.rows) expect(same(row.axioms, labelAx[row.name]), `labels/${row.name}`);

  const st = data.misstated.statement;
  expect(same(st.axioms, parseAxioms(st.output).looks_like_x_is_five), "misstated: axioms");
  const w = /⟨(\d+),/.exec(st.source);
  expect(Boolean(w) && Number(w[1]) === st.witness, "misstated: witness");

  const v = data.misstated.values;
  const line = (label) => {
    const m = new RegExp(`^${label}: (.*)$`, "m").exec(v.output);
    return m ? m[1] : "";
  };
  const pairs = Array.from(line("x-5").matchAll(/\((\d+), (\d+)\)/g), (m) => [Number(m[1]), Number(m[2])]);
  expect(pairs.length === v.pairs.length, "values: count");
  v.pairs.forEach((p, i) => expect(same(p, pairs[i]), `values: x = ${p[0]}`));
  const nums = (s) => Array.from(s.matchAll(/\d+/g), (m) => Number(m[0]));
  expect(same(v.read, nums(line("read"))), "values: read");
  expect(same(v.meant, nums(line("meant"))), "values: meant");

  for (const [key, f] of Object.entries(data.repository.files)) {
    if (typeof f.text !== "string") continue;
    const bytes = utf8(f.text);
    expect(bytes.length === f.size_bytes, `${key}: size`);
    expect((await sha256Hex(bytes)) === f.sha256, `${key}: sha256`);
  }
  if (data.context) contextChecks(data, expect);
  return { checked, failures };
}

const bilingual = (v) => Boolean(v && typeof v.en === "string" && v.en.trim() && typeof v.es === "string" && v.es.trim());

/**
 * The context (credits, timeline, criteria, scale, trust card, people, leanchecker runs) re-checked against itself
 * and against the repository reads: every credit and cell names a source that exists, every timeline item has a
 * date, a link and a "careful" line, every scale number equals the file size or README line it came from, every
 * people edge joins two listed nodes, and the recorded leanchecker runs say what the page says they say.
 */
export function contextChecks(data, expect) {
  const ctx = data.context;
  const ids = new Set(ctx.sources.map((s) => s.id));
  expect(ids.size === ctx.sources.length, "sources: unique ids");
  for (const s of ctx.sources) expect(/^https:\/\//.test(s.url) && Boolean(s.licence) && /^\d{4}-\d{2}-\d{2}$/.test(s.read_on), `source ${s.id}: url, licence, date read`);
  for (const c of ctx.credits) expect(c.sources.length > 0 && c.sources.every((i) => ids.has(i)) && bilingual(c.line), `credit ${c.id}: sources`);
  expect(/Copyright 2026 Anthropic, PBC/.test(ctx.credit_lines.flt.en) && /Copyright 2026 Anthropic, PBC/.test(ctx.credit_lines.flt.es), "credit line: copyright");
  for (const t of ctx.timeline) {
    expect(/^2026-\d{2}-\d{2}$/.test(t.date) && /^https:\/\//.test(t.where), `timeline ${t.id}: date and link`);
    expect(bilingual(t.careful) && bilingual(t.line) && bilingual(t.title), `timeline ${t.id}: careful line`);
    expect(["claim", "check", "toolfix"].includes(t.kind) && t.sources.every((i) => ids.has(i)), `timeline ${t.id}: kind and sources`);
    if (t.checks) expect(ctx.timeline.some((x) => x.id === t.checks && x.kind === "claim"), `timeline ${t.id}: checks a claim`);
  }
  const dates = ctx.timeline.map((t) => t.date);
  expect(dates.every((d, i) => i === 0 || dates[i - 1] <= d), "timeline: oldest first");
  expect(ctx.timeline.some((t) => t.quote === ctx.rh.quote), "timeline: RH quote");
  const files = data.repository.files;
  for (const s of ctx.scale) {
    const c = s.check;
    if (c.kind === "file_size") expect(files[c.file] && files[c.file].size_bytes === s.value, `scale ${s.id}: file size`);
    else if (c.kind === "readme") {
      const ex = files.readme.excerpts[c.excerpt];
      expect(Boolean(ex) && ex.text.includes(c.text) && Number(c.text.replace(/,/g, "")) === s.value, `scale ${s.id}: README line`);
    } else expect(s.label.en.includes(c.quote) && ids.has(s.source), `scale ${s.id}: cited`);
  }
  const nodeIds = new Set(ctx.people.nodes.map((n) => n.id));
  const bands = new Set(ctx.people.bands.map((b) => b.id));
  for (const n of ctx.people.nodes) expect(bands.has(n.band) && ids.has(n.source) && ["person", "group", "tool"].includes(n.shape), `people ${n.id}`);
  for (const e of ctx.people.edges) expect(nodeIds.has(e.from) && nodeIds.has(e.to) && ids.has(e.source), `edge ${e.from}->${e.to}`);
  for (const r of ctx.trust.rows) {
    for (const c of ctx.trust.columns) {
      const v = r.cells[c.id];
      expect(Boolean(v) && ["yes", "no", "partial", "not stated", "quoted"].includes(v.value) && ids.has(v.source) && bilingual(v.text)
        && (v.also || []).every((i) => ids.has(i)), `trust ${r.id}/${c.id}`);
    }
  }
  const moveNs = ctx.moves.map((m) => m.n);
  expect(moveNs.every((n, i) => n === i + 1), "moves: numbered 1..n in page order");
  expect(ctx.moves.every((m, i) => i === 0 || ctx.moves[i - 1].figure <= m.figure), "moves: in the order of their figures");
  for (const c of ctx.criteria) expect(c.moves.every((n) => moveNs.includes(n)), `criterion ${c.n}: moves exist`);
  const runs = Object.fromEntries(ctx.leanchecker.runs.map((r) => [r.label, r]));
  for (const k of ["default", "paranoid", "fresh"]) expect(Boolean(runs[k]) && runs[k].exit === 0 && /^replaying Chain/.test(runs[k].output), `leanchecker ${k}`);
  expect(Boolean(runs.control) && runs.control.exit !== 0 && /NoSuchModule/.test(runs.control.output), "leanchecker control");
}

/** ?state=none|stepA|stepB[,read][,links] and ?t=SECONDS. */
export function parseState(search) {
  const params = new URLSearchParams(search || "");
  const tokens = (params.get("state") || "").split(",").map((s) => s.trim()).filter(Boolean);
  const ko = tokens.find((s) => s === "none" || s === "stepA" || s === "stepB") || null;
  const tRaw = params.get("t");
  const t = tRaw !== null && tRaw !== "" && Number.isFinite(Number(tRaw)) ? Math.max(0, Number(tRaw)) : null;
  return { ko, read: tokens.includes("read"), links: tokens.includes("links"), t };
}

/** Plain-language summary of one knockout run (built from the data, so it cannot drift from it). */
export function liveText(run, theorems, lang = "en") {
  const L = LABELS[lang] || LABELS.en;
  if (!run.removed) return L.live.none;
  const by = (s) => theorems.filter((n) => nodeStatus(run.theorems[n]) === s);
  const parts = [L.live.removed(run.removed)];
  const join = (names) => names.join(lang === "es" ? " y " : " and ");
  const breaks = by("breaks");
  if (breaks.length) {
    parts.push(L.live.breaks(join(breaks)));
    if (breaks.every((n) => (run.theorems[n].axioms || []).includes("sorryAx"))) parts.push(L.live.breaksGap);
  }
  if (by("gap").length) parts.push(L.live.gap(join(by("gap"))));
  if (by("stands").length) parts.push(L.live.clean(join(by("stands"))));
  return parts.join(" ");
}

/* ------------------------------------------------------------------ DOM helpers */

function svg(tag, attrs = {}, kids = []) {
  const el = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs)) if (v !== null && v !== undefined && v !== false) el.setAttribute(k, String(v));
  for (const kid of kids) if (kid != null) el.append(typeof kid === "string" ? document.createTextNode(kid) : kid);
  return el;
}

function lang() {
  return /^es(?:-|$)/i.test(document.documentElement.lang || "") ? "es" : "en";
}

function reducedMotion() {
  return Boolean(window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches);
}

const pillWidth = (text) => Math.round(text.length * 7.3 + 18);

/** A new svg with an accessible name and description from the stage's data-title-* / data-desc-*. */
function figureSvg(stage, viewBox, idBase) {
  const l = lang();
  const titleId = `${idBase}-t`;
  const descId = `${idBase}-d`;
  // The short title names the figure; the long description goes in aria-describedby.
  return svg("svg", { class: "m12p-svg", viewBox, role: "img", "aria-labelledby": titleId, "aria-describedby": descId }, [
    svg("title", { id: titleId }, [stage.getAttribute(`data-title-${l}`) || stage.getAttribute("data-title-en") || ""]),
    svg("desc", { id: descId }, [stage.getAttribute(`data-desc-${l}`) || stage.getAttribute("data-desc-en") || ""]),
  ]);
}

/** "red" (sorryAx, native), "amber" (declared by the author) or "" (standard, or a word such as "no axioms"). */
export const toneOf = (axiom) => (isRed(axiom) ? "red" : isAmber(axiom) ? "amber" : "");

function badge(x, y, text, tone) {
  const w = pillWidth(text);
  return {
    width: w,
    el: svg("g", { class: tone ? `m12p-badge is-${tone}` : "m12p-badge" }, [
      svg("rect", { x, y, width: w, height: 22, rx: R.pill(22) }),
      svg("text", { class: "m12p-mono", x: x + w / 2, y: y + 15, "text-anchor": "middle", "font-size": FS.small }, [text]),
    ]),
  };
}

/* ------------------------------------------------------------------ figure 1a: knockout map */

const NODE = { x: 20, w: 300, h: 86, gap: 32, top: 10 };
const nodeY = (i) => NODE.top + i * (NODE.h + NODE.gap);

export function drawChain(stage, data, state, animate) {
  const l = lang();
  const L = LABELS[l];
  const names = data.chain.theorems;
  const run = data.chain.runs[state.ko || "none"];
  const height = nodeY(names.length - 1) + NODE.h + 10;
  const root = figureSvg(stage, `0 0 340 ${height}`, "m12p-chain-svg");
  root.append(
    svg("defs", {}, [
      svg("marker", { id: "m12p-arrow", viewBox: "0 0 10 10", refX: 8, refY: 5, markerWidth: 7, markerHeight: 7, orient: "auto-start-reverse" }, [
        svg("path", { class: "m12p-arrowhead", d: "M1 1.5 L8.5 5 L1 8.5z" }),
      ]),
    ]),
  );

  const edges = svg("g", { "data-layer": "edges" });
  const edgeInto = {};
  for (const user of names) {
    const t = run.theorems[user];
    for (const used of t.uses || []) {
      const a = names.indexOf(used);
      const b = names.indexOf(user);
      if (a < 0 || b < 0) continue;
      const x = 170;
      const y1 = nodeY(a) + NODE.h;
      const y2 = nodeY(b);
      const d = b === a + 1 ? `M${x} ${y1} L${x} ${y2 - 3}` : `M${NODE.x + NODE.w} ${y1 - 43} C 338 ${y1}, 338 ${y2}, ${NODE.x + NODE.w} ${y2 + 43}`;
      const path = svg("path", { class: "m12p-edge", d, "marker-end": "url(#m12p-arrow)", "data-edge": `${used}->${user}`, pathLength: 100 });
      edgeInto[user] = path;
      edges.append(
        path,
        svg("text", { class: "m12p-muted", x: x + 8, y: (y1 + y2) / 2 + 4, "font-size": FS.small }, [`${L.namedBy} ${user}`]),
      );
    }
  }
  root.append(edges);

  const nodes = svg("g", { "data-layer": "nodes" });
  const prev = stage.m12Prev || {};
  const changed = [];
  names.forEach((name, i) => {
    const t = run.theorems[name];
    const st = nodeStatus(t);
    const y = nodeY(i);
    const g = svg("g", { class: `m12p-node is-${st}`, "data-node": name, "data-status": st });
    g.append(
      svg("rect", { class: "m12p-node-box", x: NODE.x, y, width: NODE.w, height: NODE.h, rx: R.box }),
      svg("text", { class: "m12p-mono", x: NODE.x + 14, y: y + 24, "font-size": FS.title, "font-weight": 700 }, [name]),
      svg("text", { class: "m12p-muted m12p-mono", x: NODE.x + 14, y: y + 42, "font-size": FS.small }, [L.stepGloss[name] || ""]),
    );
    const status = svg("g", { "data-part": "status" }, [
      svg("text", { class: "m12p-status-word", x: NODE.x + NODE.w - 14, y: y + 24, "text-anchor": "end", "font-size": FS.body }, [L.status[st]]),
    ]);
    let bx = NODE.x + 14;
    const pills = t.axioms === null ? [[L.notInFile, ""]] : t.axioms.length ? t.axioms.map((a) => [a, toneOf(a)]) : [[L.noAxioms, ""]];
    for (const [text, red] of pills) {
      const b = badge(bx, y + 54, text, red);
      b.el.setAttribute("data-badge", text);
      status.append(b.el);
      bx += b.width + 6;
    }
    g.append(status);
    nodes.append(g);
    const key = `${st}|${(t.axioms || []).join(",")}`;
    if (prev[name] !== undefined && prev[name] !== key) changed.push([name, status]);
    prev[name] = key;
  });
  root.append(nodes);
  stage.m12Prev = prev;
  stage.replaceChildren(root);

  // Propagation, once per press, top to bottom: for each node whose badge changed, the edge into it (if Lean
  // printed one in this run) draws in, then the badge crossfades in. Nothing else moves.
  return animate ? propagate(changed.map(([name, el]) => ({ edge: edgeInto[name] || null, badge: el }))) : [];
}

/** Schedule the knockout cascade: steps of {edge, badge}; returns the Web Animations it started (total <= cap). */
export function propagate(steps, motion = KO_MOTION) {
  const plan = koSchedule(steps.map((s) => Boolean(s.edge)), motion);
  const anims = [];
  steps.forEach((s, k) => {
    const p = plan[k];
    if (s.edge) {
      anims.push(s.edge.animate([{ strokeDashoffset: 100 }, { strokeDashoffset: 0 }], { duration: p.edgeDur, delay: p.edgeAt, easing: motion.easing, fill: "backwards" }));
    }
    anims.push(s.badge.animate([{ opacity: 0 }, { opacity: 1 }], { duration: p.badgeDur, delay: p.badgeAt, easing: motion.easing, fill: "backwards" }));
  });
  return anims;
}

/** Pure timing of the cascade: each step = optional edge draw, then a badge crossfade; scaled to fit the cap. */
export function koSchedule(hasEdge, motion = KO_MOTION) {
  const total = hasEdge.reduce((sum, e) => sum + (e ? motion.edge : 0) + motion.badge, 0);
  const f = total > motion.cap ? motion.cap / total : 1;
  let t = 0;
  return hasEdge.map((e) => {
    const step = { edgeAt: t, edgeDur: e ? motion.edge * f : 0 };
    t += step.edgeDur;
    step.badgeAt = t;
    step.badgeDur = motion.badge * f;
    t += step.badgeDur;
    step.end = t;
    return step;
  });
}

/* ------------------------------------------------------------------ figure 1b: ingredient labels */

export function drawLabels(stage, data) {
  const L = LABELS[lang()];
  const rows = data.labels.rows.concat([{ name: "looks_like_x_is_five", axioms: data.misstated.statement.axioms, note: true }]);
  const g = svg("g");
  let y = 8;
  for (const row of rows) {
    g.append(
      svg("text", { class: "m12p-mono", x: 10, y: y + 14, "font-size": FS.title, "font-weight": 700 }, [row.name]),
      svg("text", { class: "m12p-muted", x: 10, y: y + 31, "font-size": FS.small }, [L.glosses[row.name] || ""]),
    );
    let x = 10;
    let py = y + 40;
    const pills = row.axioms.length ? row.axioms.map((a) => [a, toneOf(a)]) : [[L.noAxioms, ""]];
    for (const [text, red] of pills) {
      const w = pillWidth(text);
      if (x > 10 && x + w > 330) {
        x = 10;
        py += 28;
      }
      const b = badge(x, py, text, red);
      b.el.setAttribute("data-badge", text);
      b.el.setAttribute("data-row", row.name);
      g.append(b.el);
      x += w + 6;
    }
    y = py + 28;
    // Every colored badge is also said in words: red for a gap or compiled code, amber for an author's axiom.
    const kinds = [...new Set(row.axioms.map(classifyAxiom).filter((k) => k !== "standard"))];
    for (const k of kinds) {
      const words = wrap(L.axiomWords[k], 44);
      g.append(textLines(10, y + 8, words, { class: `m12p-axiom-word is-${k === "author" ? "amber" : "red"}`, "font-size": FS.small, "data-axiom-word": k }, 15));
      y += 16 + (words.length - 1) * 15;
    }
    if (row.note) {
      const note = wrap(L.misNote, 44);
      g.append(textLines(10, y + 8, note, { class: "m12p-muted", "font-size": FS.small, "font-style": "italic" }, 15));
      y += 16 + (note.length - 1) * 15;
    }
    y += 10;
  }
  // Lines of Lean's output that look like axiom lines but could not be read are shown verbatim, never dropped.
  const unread = parseAxiomsDetailed(data.labels.output).unread.concat(parseAxiomsDetailed(data.misstated.statement.output).unread);
  if (unread.length) {
    g.append(svg("text", { x: 10, y: y + 12, "font-size": FS.small, "font-weight": 700, "data-part": "unread-title" }, [L.unreadTitle]));
    y += 20;
    for (const line of unread) {
      const parts = splitPath(line, 40).flatMap((p) => (p.length > 44 ? p.match(/.{1,44}/g) : [p]));
      g.append(textLines(10, y + 8, parts, { class: "m12p-mono m12p-muted", "font-size": FS.small, "data-unread": line }, 15));
      y += 16 + (parts.length - 1) * 15;
    }
    y += 10;
  }
  const root = figureSvg(stage, `0 0 340 ${Math.ceil(y)}`, "m12p-labels-svg");
  root.append(g);
  stage.replaceChildren(root);
}

/* ------------------------------------------------------------------ figure 2: the strip */

export function drawStrip(stage, data, read, animate) {
  const L = LABELS[lang()];
  const v = data.misstated.values;
  const witness = data.misstated.statement.witness;
  const cx = (i) => 30 + i * 30;
  const base = 96;
  const root = figureSvg(stage, "0 0 340 272", "m12p-strip-svg");
  root.append(
    svg("text", { x: 10, y: 16, "font-size": FS.small, "font-weight": 700 }, [L.rowValue]),
    svg("line", { class: "m12p-baseline", x1: 12, x2: 328, y1: base, y2: base }),
  );
  for (const [x, val] of v.pairs) {
    const i = x - v.pairs[0][0];
    if (val > 0) {
      const h = val * 12;
      root.append(svg("rect", { class: "m12p-bar", x: cx(i) - 9, y: base - h, width: 18, height: h, "data-value": val }));
      root.append(svg("text", { x: cx(i), y: base - h - 4, "text-anchor": "middle", "font-size": FS.small }, [String(val)]));
    } else {
      // Zero is a tick on the baseline, never a bar.
      root.append(svg("line", { class: "m12p-tick", x1: cx(i) - 7, x2: cx(i) + 7, y1: base, y2: base, "data-value": 0 }));
      root.append(svg("text", { x: cx(i), y: base - 6, "text-anchor": "middle", "font-size": FS.small }, ["0"]));
    }
    root.append(svg("text", { class: "m12p-muted", x: cx(i), y: base + 16, "text-anchor": "middle", "font-size": FS.small }, [String(x)]));
  }
  root.append(svg("text", { class: "m12p-muted", x: 4, y: base + 16, "font-size": FS.small, "font-style": "italic" }, ["x"]));

  const wi = witness - v.pairs[0][0];
  // The row label sits 14 units above its cells; the witness is marked per row (4 units around its cell), so no
  // dashed line runs through a label.
  const row = (label, y, set, pending) => {
    root.append(svg("text", { x: 10, y: y - 14, "font-size": FS.small, "font-weight": 700 }, [label]));
    const g = svg("g", { "data-row": pending ? "pending" : "drawn" });
    for (const [x] of v.pairs) {
      const i = x - v.pairs[0][0];
      const on = !pending && set.includes(x);
      const cls = pending ? "m12p-cell is-pending" : on ? "m12p-cell is-on" : "m12p-cell";
      g.append(svg("g", { class: cls, "data-x": x, "data-on": pending ? "pending" : String(on) }, [
        svg("rect", { x: cx(i) - 13, y, width: 26, height: 26, rx: R.cell }),
        svg("text", { x: cx(i), y: y + 17, "text-anchor": "middle", "font-size": FS.small }, [pending ? "" : on ? L.yes : L.no]),
      ]));
    }
    root.append(g, svg("rect", { class: "m12p-witness", x: cx(wi) - 16, y: y - 4, width: 32, height: 34, rx: R.cell }));
    return g;
  };
  row(L.rowMeant, 146, v.meant, false);
  const readRow = row(L.rowRead, 206, v.read, !read);
  root.append(svg("text", { x: cx(wi), y: 260, "text-anchor": "middle", "font-size": FS.small }, [L.witness(witness)]));
  stage.replaceChildren(root);

  // One 150 ms fade of the whole row Lean read, once, when the reader asks for it.
  return read && animate ? [readRow.animate([{ opacity: 0 }, { opacity: 1 }], { duration: 150, easing: "ease-out", fill: "backwards" })] : [];
}

/* ------------------------------------------------------------------ context figures */

const MONTHS = {
  en: ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
  es: ["ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic"],
};
const MONTH_NAMES = {
  en: ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"],
  es: ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"],
};

/** Greedy word wrap for SVG text (an estimate of glyph width; tested only for the strings drawn here). */
export function wrap(text, maxChars) {
  const lines = [];
  let line = "";
  for (const word of String(text).split(/\s+/)) {
    if (line && (line + " " + word).length > maxChars) {
      lines.push(line);
      line = word;
    } else line = line ? `${line} ${word}` : word;
  }
  if (line) lines.push(line);
  return lines;
}

/** A long link label split at its last "/" or "," before maxChars (labels have few spaces to wrap at). */
export function splitPath(text, maxChars) {
  const out = [];
  let rest = String(text);
  while (rest.length > maxChars) {
    const cut = Math.max(rest.lastIndexOf("/", maxChars), rest.lastIndexOf(", ", maxChars));
    if (cut <= 0) break;
    out.push(rest.slice(0, cut + 1).trim());
    rest = rest.slice(cut + 1).trim();
  }
  out.push(rest);
  return out;
}

function textLines(x, y, lines, attrs = {}, step = 14) {
  return svg("text", { x, y, ...attrs }, lines.map((l, i) => svg("tspan", { x, dy: i === 0 ? 0 : step }, [l])));
}

/** A mark of one kind: filled circle (claim), ring (check by someone else), rounded square (tool fix). */
function kindMark(kind, cx, cy) {
  if (kind === "toolfix") return svg("rect", { class: "m12p-mark is-toolfix", x: cx - 6, y: cy - 6, width: 12, height: 12, rx: R.cell, "data-kind": kind });
  return svg("circle", { class: `m12p-mark is-${kind}`, cx, cy, r: 7, "data-kind": kind });
}

/* ------------------------------------------------------------------ shared marks and legend (visual grammar) */

/** Which grammar entries each provenance figure draws (the legend shows only these). */
export const LEGENDS = Object.freeze({
  timeline: ["claim", "check", "toolfix", "checklink"],
  people: ["person", "group", "tool", "stated"],
  trust: ["cellYes", "cellPart", "cellNo", "cellNot"],
  scale: ["measured", "cited"],
});

/** The 16x16 swatch of one grammar entry (same classes as the figures, so every theme follows). */
export function legendMark(key) {
  const c = 8;
  switch (key) {
    case "person": return svg("circle", { class: "m12p-pmark is-person", cx: c, cy: c, r: 6 });
    case "group": return svg("g", {}, [svg("circle", { class: "m12p-pmark is-group", cx: c, cy: c, r: 6 }), svg("circle", { class: "m12p-pmark-dot", cx: c, cy: c, r: 2 })]);
    case "tool": return svg("rect", { class: "m12p-pmark is-tool", x: 2, y: 2, width: 12, height: 12, rx: R.cell });
    case "claim": return svg("circle", { class: "m12p-mark is-claim", cx: c, cy: c, r: 5 });
    case "check": return svg("circle", { class: "m12p-mark is-check", cx: c, cy: c, r: 5 });
    case "toolfix": return svg("rect", { class: "m12p-mark is-toolfix", x: 3, y: 3, width: 10, height: 10, rx: R.cell });
    case "stated": return svg("line", { class: "m12p-people-edge", x1: 1, x2: 15, y1: c, y2: c });
    case "checklink": return svg("line", { class: "m12p-checklink is-legend", x1: 1, x2: 15, y1: c, y2: c });
    case "measured": return svg("rect", { class: "m12p-scale-mark", x: 4, y: 4, width: 8, height: 8, transform: `rotate(45 ${c} ${c})` });
    case "cited": return svg("rect", { class: "m12p-scale-mark is-cited", x: 4, y: 4, width: 8, height: 8, transform: `rotate(45 ${c} ${c})` });
    case "dashed": return svg("line", { class: "m12p-legend-dashed", x1: 1, x2: 15, y1: c, y2: c });
    case "gap": return svg("rect", { class: "m12p-legend-gap", x: 2, y: 2, width: 12, height: 12, rx: R.cell });
    case "hatch": return svg("rect", { class: "m12p-legend-hatch", x: 2, y: 2, width: 12, height: 12, rx: R.cell });
    case "cellYes": return svg("rect", { class: "m12p-tcell is-yes", x: 1, y: 3, width: 14, height: 10, rx: R.cell });
    case "cellPart": return svg("rect", { class: "m12p-tcell is-partial", x: 1, y: 3, width: 14, height: 10, rx: R.cell });
    case "cellNo": return svg("rect", { class: "m12p-tcell is-no", x: 1, y: 3, width: 14, height: 10, rx: R.cell });
    case "cellNot": return svg("rect", { class: "m12p-tcell is-not-stated", x: 1, y: 3, width: 14, height: 10, rx: R.cell });
    default: return null;
  }
}

/**
 * The legend strip above a provenance figure's caption: one swatch and one word per mark the figure draws.
 * HTML (a list), not an SVG, so the words wrap with the page text; the swatches are aria-hidden (the words carry
 * the meaning).
 */
export function legendStrip(el, figure, lang = "en") {
  const L = (LABELS[lang] || LABELS.en).legend;
  const keys = LEGENDS[figure] || [];
  const list = document.createElement("ul");
  list.setAttribute("class", "m12p-legend-list");
  list.setAttribute("aria-label", L.title);
  for (const key of keys) {
    const item = document.createElement("li");
    item.setAttribute("data-legend", key);
    const sw = svg("svg", { class: "m12p-svg m12p-swatch", viewBox: "0 0 16 16", width: 16, height: 16, "aria-hidden": "true", focusable: "false" }, [legendMark(key)]);
    const word = document.createElement("span");
    word.textContent = L[key];
    item.append(sw, word);
    list.append(item);
  }
  el.replaceChildren(list);
  return keys;
}

/** Vertical rail, oldest at the top; month headers on the rail. One action draws the check-to-claim links, once. */
export function drawTimeline(stage, data, showLinks, animate) {
  const l = lang();
  const L = LABELS[l];
  const items = data.context.timeline.filter((t) => t.drawn);
  const railX = 32;
  const textX = 52;
  let y = 14;
  const pos = {};
  const body = svg("g");
  let month = "";
  for (const t of items) {
    const m = t.date.slice(0, 7);
    if (m !== month) {
      month = m;
      y += 8;
      body.append(svg("text", { class: "m12p-month", x: textX, y: y + 4, "font-size": FS.small, "font-weight": 700 }, [`${MONTH_NAMES[l][Number(m.slice(5)) - 1]} 2026`]));
      y += 20;
    }
    const day = `${Number(t.date.slice(8))} ${MONTHS[l][Number(t.date.slice(5, 7)) - 1]}`;
    const title = wrap(t.title[l], 38);
    const where = splitPath(t.where_label, 38);
    const g = svg("g", { "data-event": t.id, "data-kind": t.kind });
    g.append(
      kindMark(t.kind, railX, y + 5),
      svg("text", { class: "m12p-mono", x: textX, y: y + 9, "font-size": FS.small, "font-weight": 700 }, [`${day} · ${L.kind[t.kind]}`]),
      textLines(textX, y + 26, title, { "font-size": FS.body }, 16),
      textLines(textX, y + 26 + title.length * 16, where, { class: "m12p-muted", "font-size": FS.small }, 15),
    );
    body.append(g);
    pos[t.id] = y + 5;
    y += 26 + title.length * 16 + where.length * 15 + 6;
  }
  const height = y + 6;
  const root = figureSvg(stage, `0 0 340 ${height}`, "m12p-timeline-svg");
  root.append(svg("line", { class: "m12p-rail", x1: railX, x2: railX, y1: 8, y2: height - 8 }));
  const links = svg("g", { "data-layer": "links" });
  const anims = [];
  if (showLinks) {
    const arcs = items.filter((x) => x.checks && pos[x.checks] !== undefined);
    const seenTargets = {};
    for (const t of arcs) {
      const y1 = pos[t.checks];
      const y2 = pos[t.id];
      const lane = seenTargets[t.checks] || 0;
      seenTargets[t.checks] = lane + 1;
      const ctrlX = Math.max(4, railX - 18 - lane * 9);
      const d = `M${railX - 9} ${y2} C ${ctrlX} ${y2}, ${ctrlX} ${y1}, ${railX - 9} ${y1}`;
      const path = svg("path", { class: "m12p-checklink", d, "data-link": `${t.id}->${t.checks}`, pathLength: 100 });
      links.append(path);
      if (animate) anims.push(path.animate([{ strokeDashoffset: 100 }, { strokeDashoffset: 0 }], { duration: KO_MOTION.edge, easing: KO_MOTION.easing, fill: "backwards" }));
    }
  }
  root.append(links, body);
  stage.replaceChildren(root);
  return anims;
}

/** How many check-to-claim lines the timeline draws, and on how many distinct claims (for the live text). */
export function linkCounts(data) {
  const items = data.context.timeline.filter((t) => t.drawn);
  const ids = new Set(items.map((t) => t.id));
  const checks = items.filter((t) => t.checks && ids.has(t.checks));
  return { checks: checks.length, claims: new Set(checks.map((t) => t.checks)).size };
}

/** Offsets that fan n line ends `gap` units apart around a centre (0 for one line). */
export function fan(n, gap = 8) {
  return Array.from({ length: n }, (_, k) => (k - (n - 1) / 2) * gap);
}

/** Four criteria (Questions A–D, left) joined to the six reading moves (M1–M6, right). Question B has no line. */
export function drawCriteria(stage, data) {
  const l = lang();
  const L = LABELS[l];
  const ctx = data.context;
  const topY = 28;
  const rowH = 48;
  const height = topY + ctx.moves.length * rowH + 10;
  const root = figureSvg(stage, `0 0 340 ${height}`, "m12p-criteria-svg");
  root.append(
    svg("text", { class: "m12p-muted", x: 6, y: 17, "font-size": FS.small, "font-weight": 700 }, [L.criteriaHeadLeft]),
    svg("text", { class: "m12p-muted", x: 190, y: 17, "font-size": FS.small, "font-weight": 700 }, [L.criteriaHeadRight]),
  );
  const cY = (i) => topY + (i + 0.5) * ((height - topY - 10) / ctx.criteria.length);
  const mY = (i) => topY + (i + 0.5) * rowH;
  // Line ends fan out 8 units apart at both ends, so no two curves meet in one point.
  const into = {};
  ctx.criteria.forEach((c) => c.moves.forEach((m) => (into[m] = (into[m] || 0) + 1)));
  const seen = {};
  const lines = svg("g", { "data-layer": "links" });
  ctx.criteria.forEach((c, i) => {
    const out = fan(c.moves.length);
    c.moves.forEach((m, k) => {
      const j = ctx.moves.findIndex((x) => x.n === m);
      const inOff = fan(into[m])[(seen[m] = (seen[m] || 0) + 1) - 1];
      const y1 = cY(i) + out[k];
      const y2 = mY(j) + inOff;
      lines.append(svg("path", { class: "m12p-edge", d: `M146 ${y1} C 168 ${y1}, 168 ${y2}, 190 ${y2}`, "data-link": `${c.n}->${m}` }));
    });
  });
  root.append(lines);
  ctx.criteria.forEach((c, i) => {
    const t = wrap(c.short[l], 15);
    const letter = String.fromCharCode(64 + c.n);
    root.append(
      svg("g", { "data-criterion": c.n, class: c.moves.length ? null : "is-unlinked" }, [
        svg("rect", { class: c.moves.length ? "m12p-node-box" : "m12p-node-box is-dashed", x: 4, y: cY(i) - 21, width: 142, height: 42, rx: R.box }),
        svg("text", { class: "m12p-mono", x: 18, y: cY(i), "dominant-baseline": "middle", "text-anchor": "middle", "font-size": FS.title, "font-weight": 700 }, [letter]),
        textLines(31, cY(i) + 4 - (t.length - 1) * 7, t, { "font-size": FS.small }, 14),
      ]),
    );
  });
  ctx.moves.forEach((m, j) => {
    const t = wrap(m.name[l], 15);
    const pillText = `${L.criteriaMovePrefix}${m.n}`;
    root.append(
      svg("g", { "data-move": m.n }, [
        svg("rect", { class: "m12p-move", x: 190, y: mY(j) - 12, width: 28, height: 24, rx: R.pill(24) }),
        svg("text", { class: "m12p-mono", x: 204, y: mY(j) + 1, "dominant-baseline": "middle", "text-anchor": "middle", "font-size": FS.small, "font-weight": 700 }, [pillText]),
        textLines(224, mY(j) + 4 - (t.length - 1) * 7, t, { "font-size": FS.small }, 14),
      ]),
    );
  });
  stage.replaceChildren(root);
}

/** Lean's lane beside leanchecker's lane, on a shared band that says both trust Lean's logic. */
export function drawLanes(stage, data) {
  const L = LABELS[lang()];
  const lc = data.context.leanchecker;
  const run = data.chain.runs.none;
  // Run pitch 58; every printed line is drawn whole (wrapped, never cut). The lanes grow with the longest output.
  const pitch = 58;
  const outLines = lc.runs.map((r) => wrap(r.output, 16));
  const runY = [];
  let next = 70;
  outLines.forEach((lines) => {
    runY.push(next);
    next = Math.max(next + pitch, next + 29 + lines.length * 15 + 8);
  });
  let laneEnd = next - 8;
  data.chain.theorems.forEach((n, i) => (laneEnd = Math.max(laneEnd, 84 + i * pitch)));
  const laneH = Math.max(250, laneEnd + 10 - 6);
  const bandY = 6 + laneH + 4;
  const band = wrap(L.laneBand, 44);
  const height = bandY + 14 + band.length * 15 + 10;
  const root = figureSvg(stage, `0 0 340 ${height}`, "m12p-lanes-svg");
  const lane = (x, title, cmd) => [
    svg("rect", { class: "m12p-node-box", x, y: 6, width: 160, height: laneH, rx: R.box }),
    svg("text", { class: "m12p-mono", x: x + 10, y: 26, "font-size": FS.body, "font-weight": 700 }, [title]),
    svg("text", { class: "m12p-muted m12p-mono", x: x + 10, y: 44, "font-size": FS.small }, [cmd]),
  ];
  root.append(...lane(4, L.laneLean, "lean Chain.lean"), ...lane(176, L.laneChecker, "leanchecker Chain"));
  data.chain.theorems.forEach((n, i) => {
    const ax = run.theorems[n].axioms;
    root.append(
      svg("text", { class: "m12p-mono", x: 14, y: 70 + i * pitch, "font-size": FS.small, "font-weight": 700, "data-lane": "lean" }, [n]),
      svg("text", { class: "m12p-muted", x: 14, y: 85 + i * pitch, "font-size": FS.small }, [ax && ax.length ? ax.join(", ") : L.noAxioms]),
    );
  });
  lc.runs.forEach((r, i) => {
    const ok = r.exit === 0;
    root.append(
      svg("g", { "data-lc": r.label, class: ok ? "m12p-lc" : "m12p-lc is-control" }, [
        svg("text", { class: "m12p-mono", x: 186, y: runY[i], "font-size": FS.small, "font-weight": 700 }, [`${L.lcRun[r.label] || r.label}: exit ${r.exit}`]),
        svg("text", { class: "m12p-muted m12p-mono", x: 186, y: runY[i] + 14, "font-size": FS.small }, [`(${r.seconds} s)`]),
        textLines(186, runY[i] + 29, outLines[i], { class: "m12p-muted m12p-mono", "font-size": FS.small }, 15),
      ]),
    );
  });
  root.append(
    svg("rect", { class: "m12p-band-rect", x: 4, y: bandY, width: 332, height: height - bandY - 4, rx: R.box }),
    textLines(14, bandY + 18, band, { "font-size": FS.small }, 15),
  );
  stage.replaceChildren(root);
}

/** log10 position on the ruler; exported for tests. */
export function logY(value, top, perDecade, minExp = 2) {
  return top + (Math.log10(value) - minExp) * perDecade;
}

/**
 * Labels in order, each at least the previous label's height (plus a gap) below it (1-D collision solver).
 * heights may be one number for every label or one number per label.
 */
export function spreadLabels(ys, heights, gap = 0) {
  const h = (i) => (Array.isArray(heights) ? heights[i] : heights);
  const out = ys.slice();
  for (let i = 1; i < out.length; i += 1) out[i] = Math.max(out[i], out[i - 1] + h(i - 1) + gap);
  return out;
}

/** A vertical logarithmic ruler from 10^2 to 10^8 with one mark per number; every label drawn whole. */
export function drawScale(stage, data) {
  const l = lang();
  const L = LABELS[l];
  const items = data.context.scale.slice().sort((a, b) => a.value - b.value);
  const top = 44;
  const per = 70;
  const axisX = 104;
  const marksY = items.map((s) => logY(s.value, top, per));
  // Stagger closely spaced diamonds horizontally so adjacent marks (e.g. 13M vs 17.37M) never overlap each other or tick text.
  const markX = items.map((_, i) => {
    const closePrev = i > 0 && Math.abs(marksY[i] - marksY[i - 1]) < 14;
    const closeNext = i + 1 < marksY.length && Math.abs(marksY[i + 1] - marksY[i]) < 14;
    if (closePrev) return axisX + 6;
    if (closeNext) return axisX - 6;
    return axisX;
  });
  // The value line sits at ly + 4; the description starts at ly + 20, 15 units per line; 12 units between labels.
  const lines = items.map((s) => wrap((s.short || s.label)[l], 25));
  const heights = lines.map((ls) => 20 + ls.length * 15);
  const labelY = spreadLabels(marksY, heights, 12);
  const last = labelY.length - 1;
  const bottom = Math.max(top + 6 * per, labelY[last] + heights[last]);
  const root = figureSvg(stage, `0 0 340 ${Math.ceil(bottom + 12)}`, "m12p-scale-svg");
  root.append(svg("line", { class: "m12p-rail", x1: axisX, x2: axisX, y1: top, y2: top + 6 * per }));
  for (let e = 2; e <= 8; e += 1) {
    const y = top + (e - 2) * per;
    root.append(
      svg("line", { class: "m12p-baseline", x1: axisX - 6, x2: axisX + 6, y1: y, y2: y }),
      svg("text", { class: "m12p-muted", x: axisX - 15, y: y + 4, "text-anchor": "end", "font-size": FS.small }, [L.decade[e]]),
    );
  }
  items.forEach((s, i) => {
    const my = marksY[i];
    const mx = markX[i];
    const ly = labelY[i];
    root.append(
      svg("g", { "data-scale": s.id, "data-value": s.value }, [
        svg("path", { class: "m12p-leader", d: `M${mx + 8} ${my} L${axisX + 20} ${my} L${axisX + 28} ${ly}` }),
        svg("rect", { class: s.check.kind === "cited" ? "m12p-scale-mark is-cited" : "m12p-scale-mark", x: mx - 5, y: my - 5, width: 10, height: 10, transform: `rotate(45 ${mx} ${my})` }),
        svg("text", { class: "m12p-mono", x: axisX + 32, y: ly + 4, "font-size": FS.small, "font-weight": 700 }, [`${s.display ? s.display[l] : s.value.toLocaleString("en-US")} ${s.unit[l]}`]),
        textLines(axisX + 32, ly + 20, lines[i], { class: "m12p-muted", "font-size": FS.small }, 15),
      ]),
    );
  });
  // The note sits above the ruler, clear of the "100" tick.
  root.append(svg("text", { class: "m12p-muted", x: 6, y: 16, "font-size": FS.small, "font-style": "italic" }, [L.logNote]));
  stage.replaceChildren(root);
}

/**
 * Trust card grid: rows are results, columns are the five verification questions (the full six-column table below adds
 * who found each result). Column heads alternate vertically on even/odd columns so wide labels never collide.
 */
export const TRUST_LAYOUT = Object.freeze({ x0: 66, cw: 54, y0: 84, rh: 36, keyStep: 17, headYEven: 18, headYOdd: 36, numY: 70 });

export function trustLayout(rowCount, keyLineCount, _unused = 0, T = TRUST_LAYOUT) {
  const gridEnd = T.y0 + rowCount * T.rh;
  const keyY = gridEnd + 22;
  const height = keyY + Math.max(0, keyLineCount - 1) * T.keyStep + 14;
  return { gridEnd, keyY, height };
}

export function drawTrust(stage, data) {
  const l = lang();
  const L = LABELS[l];
  const T = TRUST_LAYOUT;
  const { rows, columns } = data.context.trust;
  const svgCols = columns.filter((c) => c.id !== "who");
  const keyLines = svgCols.map((c, j) => wrap(`${j + 1} · ${c.title[l]}`, 42));
  const lay = trustLayout(rows.length, keyLines.reduce((n, ls) => n + ls.length, 0));
  const root = figureSvg(stage, `0 0 340 ${lay.height}`, "m12p-trust-svg");
  svgCols.forEach((c, j) => {
    const cx = T.x0 + j * T.cw + T.cw / 2;
    const headLines = L.trustHeads[c.id] || [c.id];
    const baseHeadY = j % 2 === 0 ? T.headYEven : T.headYOdd;
    root.append(
      textLines(cx, baseHeadY, headLines, { "text-anchor": "middle", "font-size": FS.small, "font-weight": 700, "data-part": "trust-head" }, 14),
      svg("text", { class: "m12p-muted m12p-mono", x: cx, y: T.numY, "text-anchor": "middle", "font-size": FS.small, "data-part": "trust-num" }, [String(j + 1)]),
    );
  });
  rows.forEach((r, i) => {
    const y = T.y0 + i * T.rh;
    const cy = y + T.rh / 2;
    root.append(svg("text", { x: 4, y: cy + 4, "font-size": FS.small, "font-weight": 700 }, [r.short]));
    svgCols.forEach((c, j) => {
      const v = r.cells[c.id].value;
      const cx = T.x0 + j * T.cw + T.cw / 2;
      const word = L.trustWords[v];
      const ws = Array.isArray(word) ? word : [word];
      const g = svg("g", { "data-trust": `${r.id}/${c.id}`, "data-value": v, class: `m12p-tv is-${v.replace(" ", "-")}` });
      if (v !== "quoted") g.append(svg("rect", { class: `m12p-tcell is-${v.replace(" ", "-")}`, x: cx - T.cw / 2 + 2, y: y + 2, width: T.cw - 4, height: T.rh - 4, rx: R.cell }));
      g.append(textLines(cx, cy + 4 - (ws.length - 1) * 7, ws, { "text-anchor": "middle", "font-size": FS.small, class: v === "quoted" ? "m12p-muted" : null, "font-style": v === "quoted" ? "italic" : null }, 14));
      root.append(g);
    });
  });
  let ky = lay.keyY;
  keyLines.forEach((ls, idx) => {
    const attrs = { class: "m12p-muted", "font-size": FS.small };
    if (idx === keyLines.length - 1) attrs["data-part"] = "trust-note";
    root.append(textLines(4, ky, ls, attrs, T.keyStep));
    ky += ls.length * T.keyStep;
  });
  stage.replaceChildren(root);
  return lay;
}

/** People constellation: four bands as columns, equal-size marks, edges only where a repository file says so. */
export function drawPeople(stage, data) {
  const l = lang();
  const { bands, nodes, edges } = data.context.people;
  const colW = 176;
  const rowH = 42;
  const bandTitles = bands.map((b) => wrap(b.title[l], 19));
  const maxBandLines = Math.max(1, ...bandTitles.map((t) => t.length));
  const top = 38 + maxBandLines * 16 + 18;
  const pos = {};
  let maxRows = 0;
  bands.forEach((b, i) => {
    const inBand = nodes.filter((n) => n.band === b.id);
    maxRows = Math.max(maxRows, inBand.length);
    inBand.forEach((n, k) => {
      pos[n.id] = { x: 8 + i * colW + 10, y: top + k * rowH + 10 };
    });
  });
  const height = top + maxRows * rowH + 10;
  const root = figureSvg(stage, `0 0 720 ${height}`, "m12p-people-svg");
  const describedBy = stage.getAttribute("data-describedby");
  if (describedBy) root.setAttribute("aria-describedby", `${root.getAttribute("aria-describedby")} ${describedBy}`);
  bands.forEach((b, i) => {
    const title = bandTitles[i];
    root.append(
      textLines(8 + i * colW, 18, title, { "font-size": FS.title, "font-weight": 700 }, 16),
      svg("text", { class: "m12p-muted", x: 8 + i * colW, y: 38 + (title.length - 1) * 16, "font-size": FS.body }, [b.years]),
    );
  });
  const eg = svg("g", { "data-layer": "edges" });
  for (const e of edges) {
    const a = pos[e.from];
    const z = pos[e.to];
    // Edges leave from the mark itself (its lower edge), drop into the gap below its row and run along that gap, so
    // every line starts and ends at a mark and no line crosses a name.
    const gy = a.y + rowH / 2;
    const d = a.x === z.x
      ? `M${a.x - 9} ${a.y} C ${a.x - 22} ${a.y}, ${z.x - 22} ${z.y}, ${z.x - 9} ${z.y}`
      : `M${a.x} ${a.y + 9} L ${a.x} ${gy - 6} Q ${a.x} ${gy}, ${a.x + 6} ${gy} L ${z.x - 26} ${gy} ` +
        `C ${z.x - 16} ${gy}, ${z.x - 16} ${z.y}, ${z.x - 9} ${z.y}`;
    eg.append(svg("path", { class: "m12p-people-edge", d, "data-edge": `${e.from}->${e.to}` }));
  }
  root.append(eg);
  for (const n of nodes) {
    const { x, y } = pos[n.id];
    const mark = n.shape === "tool"
      ? svg("rect", { class: "m12p-pmark is-tool", x: x - 8, y: y - 8, width: 16, height: 16, rx: R.cell })
      : svg("circle", { class: `m12p-pmark is-${n.shape}`, cx: x, cy: y, r: 8 });
    // Joined names (Darmon–Diamond–Taylor) may break after a dash; the dash stays on the first line.
    const labelText = (l === "es" && n.label_es) ? n.label_es : n.label;
    const label = wrap(labelText.replace(/–/g, "– "), 20).map((x) => x.replace(/– /g, "–"));
    root.append(
      svg("g", { "data-person": n.id, "data-shape": n.shape }, [
        mark,
        n.shape === "group" ? svg("circle", { class: "m12p-pmark-dot", cx: x, cy: y, r: 2.5 }) : null,
        textLines(x + 14, y + 4 - (label.length - 1) * 7, label, { "font-size": FS.body }, 14),
      ]),
    );
  }
  stage.replaceChildren(root);
}

/* ------------------------------------------------------------------ table twins: roving tabindex */

export function enhanceTable(table) {
  if (!table || table.hasAttribute("data-m12-roving")) return;
  table.setAttribute("data-m12-roving", "true");
  const rows = Array.from(table.querySelectorAll("tr"));
  const grid = rows.map((r) => Array.from(r.children));
  grid.flat().forEach((c) => c.setAttribute("tabindex", "-1"));
  if (grid[0] && grid[0][0]) grid[0][0].setAttribute("tabindex", "0");
  table.addEventListener("keydown", (ev) => {
    const cell = ev.target instanceof Element ? ev.target.closest("td, th") : null;
    if (!cell) return;
    const r = grid.findIndex((row) => row.includes(cell));
    const c = grid[r].indexOf(cell);
    let nr = r;
    let nc = c;
    if (ev.key === "ArrowRight") nc += 1;
    else if (ev.key === "ArrowLeft") nc -= 1;
    else if (ev.key === "ArrowDown") nr += 1;
    else if (ev.key === "ArrowUp") nr -= 1;
    else if (ev.key === "Home") nc = 0;
    else if (ev.key === "End") nc = grid[r].length - 1;
    else return;
    nr = Math.max(0, Math.min(grid.length - 1, nr));
    nc = Math.max(0, Math.min(grid[nr].length - 1, nc));
    const next = grid[nr][nc];
    if (!next || next === cell) return;
    ev.preventDefault();
    cell.setAttribute("tabindex", "-1");
    next.setAttribute("tabindex", "0");
    next.focus();
  });
}

/* ------------------------------------------------------------------ wiring */

function setStatus(root, text, isError) {
  const el = root.querySelector("[data-m12-status]");
  if (!el) return;
  const span = el.querySelector("[data-m12-status-text]");
  // The message is now written by the script: drop the static bilingual attributes so the language switch
  // does not put the pre-script text back.
  if (span) {
    span.removeAttribute("data-en");
    span.removeAttribute("data-es");
    span.textContent = text;
  } else {
    el.textContent = text;
  }
  el.classList.toggle("is-error", Boolean(isError));
  if (isError) el.setAttribute("role", "alert");
  else el.removeAttribute("role");
}

function freezeAt(anims, t) {
  for (const a of anims) {
    try {
      a.currentTime = t * 1000;
      a.pause();
    } catch {
      /* not scrubbable */
    }
  }
}

/**
 * Draw every figure and wire the buttons. Exported so node can run it on a fake DOM (tests check that under
 * reduced motion nothing animates and the end states are drawn).
 *
 * Announcements: the status line (role=status) speaks once on load; each figure's polite live region stays empty
 * until the reader acts, then says what that one action changed.
 */
export function mountFigures(root, data, checked) {
  const state = parseState(window.location.search);
  const view = { ko: state.ko || "none", read: state.read || reducedMotion() };
  const chainStage = root.querySelector('[data-m12-fig="chain"]');
  const labelStage = root.querySelector('[data-m12-fig="labels"]');
  const stripStage = root.querySelector('[data-m12-fig="strip"]');
  const live = (k) => root.querySelector(`[data-m12-live="${k}"]`);
  const say = (k, text) => {
    const el = live(k);
    if (el) el.textContent = text;
  };
  const consoleEl = root.querySelector('[data-m12-console="chain"] code');
  const koButtons = Array.from(root.querySelectorAll("[data-m12-ko]"));
  const readBtn = root.querySelector("[data-m12-read]");
  const peopleDetails = root.querySelector("#m12p-people-details");
  if (
    peopleDetails &&
    typeof window !== "undefined" &&
    typeof window.matchMedia === "function" &&
    window.matchMedia("(min-width: 720px)").matches
  ) {
    peopleDetails.open = false;
  }

  const renderChain = (animate) => {
    const run = data.chain.runs[view.ko];
    const anims = drawChain(chainStage, data, view, animate && !reducedMotion());
    koButtons.forEach((b) => b.setAttribute("aria-pressed", String(b.getAttribute("data-m12-ko") === view.ko)));
    if (consoleEl) consoleEl.textContent = `${run.output.trimStart()}\n\n(exit code ${run.exit})`;
    root.querySelectorAll("#m12p-table-chain tbody tr").forEach((tr) => {
      const cur = tr.getAttribute("data-m12-run") === view.ko;
      tr.classList.toggle("is-current", cur);
      if (cur) tr.setAttribute("aria-current", "true");
      else tr.removeAttribute("aria-current");
    });
    return anims;
  };
  const renderStrip = (animate) => {
    const anims = drawStrip(stripStage, data, view.read, animate && !reducedMotion());
    if (readBtn) readBtn.setAttribute("aria-pressed", String(view.read));
    return anims;
  };

  const stageOf = (k) => root.querySelector(`[data-m12-fig="${k}"]`);
  const ringsBtn = root.querySelector("[data-m12-rings]");
  // Reduced motion shows the end state of the one timeline action (the check-to-claim lines) at once.
  view.links = reducedMotion();
  const counts = data.context ? linkCounts(data) : { checks: 0, claims: 0 };
  const renderTimeline = (animate) => {
    const st = stageOf("timeline");
    if (!st) return [];
    const anims = drawTimeline(st, data, view.links, animate && !reducedMotion());
    if (ringsBtn) ringsBtn.setAttribute("aria-pressed", String(view.links));
    return anims;
  };
  const renderStatic = () => {
    for (const [k, fn] of [["criteria", drawCriteria], ["lanes", drawLanes], ["scale", drawScale], ["trust", drawTrust], ["people", drawPeople]]) {
      const st = stageOf(k);
      if (st) fn(st, data);
    }
    root.querySelectorAll("[data-m12-legend]").forEach((el) => legendStrip(el, el.getAttribute("data-m12-legend"), lang()));
  };
  const drawAll = () => {
    renderChain(false);
    if (labelStage) drawLabels(labelStage, data);
    renderStrip(false);
    if (data.context) {
      renderTimeline(false);
      renderStatic();
    }
  };

  if (chainStage) chainStage.m12Prev = undefined;
  drawAll();

  // ?state= replays the change from the default view, so ?t= can freeze the one animation at a given time.
  let anims = [];
  if (state.ko && state.ko !== "none") {
    const target = state.ko;
    view.ko = "none";
    renderChain(false);
    view.ko = target;
    anims = anims.concat(renderChain(true));
  }
  if (state.read && !reducedMotion()) {
    view.read = true;
    anims = anims.concat(renderStrip(true));
  }
  if (state.links && data.context && !reducedMotion()) {
    view.links = true;
    anims = anims.concat(renderTimeline(true));
  }
  if (state.t !== null) {
    document.documentElement.classList.add("is-svg-frozen-time");
    freezeAt(anims, state.t);
  }

  koButtons.forEach((b) =>
    b.addEventListener("click", () => {
      const k = b.getAttribute("data-m12-ko");
      if (k === view.ko) return;
      view.ko = k;
      renderChain(true);
      say("chain", liveText(data.chain.runs[view.ko], data.chain.theorems, lang()));
    }),
  );
  if (readBtn) {
    readBtn.addEventListener("click", () => {
      view.read = !view.read;
      renderStrip(view.read);
      say("strip", view.read ? LABELS[lang()].readOn : LABELS[lang()].readOff);
    });
  }
  if (ringsBtn) {
    ringsBtn.addEventListener("click", () => {
      view.links = !view.links;
      renderTimeline(view.links);
      say("timeline", view.links ? LABELS[lang()].linksOn(counts.checks, counts.claims) : LABELS[lang()].linksOff);
    });
  }
  root.querySelectorAll("[data-m12-controls]").forEach((c) => c.removeAttribute("hidden"));
  root.querySelectorAll("table[data-m12-twin]").forEach(enhanceTable);
  bindTourNav(root);

  window.addEventListener("tp-lang-change", () => {
    drawAll();
    setStatus(root, LABELS[lang()].checked(checked), false);
  });
  setStatus(root, LABELS[lang()].checked(checked), false);
  root.setAttribute("data-m12-ready", "true");
  root.setAttribute("data-m12-checked", String(checked));
  root.setAttribute("data-m12-view", `${view.ko}${view.read ? ",read" : ""}`);
  return view;
}

const TOUR_PART_OF = Object.freeze({
  "m12p-fig-timeline": "m12p-fig-timeline",
  "m12p-fig-criteria": "m12p-fig-timeline",
  "m12p-fig-knockout": "m12p-fig-knockout",
  "m12p-fig-misstated": "m12p-fig-misstated",
  "m12p-fig-statement": "m12p-fig-misstated",
  "m12p-fig-checkers": "m12p-fig-checkers",
  "m12p-fig-lanes": "m12p-fig-checkers",
  "m12p-fig-scale": "m12p-fig-checkers",
  "m12p-fig-trust": "m12p-fig-checkers",
  "m12p-fig-people": "m12p-fig-checkers",
});

export function bindTourNav(root) {
  const links = Array.from(root.querySelectorAll("[data-m12-tour-link]"));
  if (!links.length) return null;
  const known = new Set(links.map((a) => a.getAttribute("data-m12-tour-link")));
  const setActive = (id) => {
    const resolved = known.has(id) ? id : (TOUR_PART_OF[id] && known.has(TOUR_PART_OF[id]) ? TOUR_PART_OF[id] : links[0].getAttribute("data-m12-tour-link"));
    for (const a of links) {
      const match = a.getAttribute("data-m12-tour-link") === resolved;
      a.classList.toggle("is-active", match);
      if (match) a.setAttribute("aria-current", "location");
      else a.removeAttribute("aria-current");
    }
    return resolved;
  };
  const hashId = typeof globalThis.location === "object" && globalThis.location && typeof globalThis.location.hash === "string"
    ? globalThis.location.hash.replace(/^#/, "")
    : "";
  setActive(hashId || links[0].getAttribute("data-m12-tour-link"));
  links.forEach((a) => a.addEventListener("click", () => setActive(a.getAttribute("data-m12-tour-link"))));
  if (typeof globalThis.IntersectionObserver === "function" && typeof document.getElementById === "function") {
    const targets = Object.keys(TOUR_PART_OF).map((id) => document.getElementById(id)).filter(Boolean);
    if (targets.length) {
      const obs = new globalThis.IntersectionObserver(
        (entries) => {
          const visible = entries.filter((e) => e.isIntersecting).sort((a, b) => a.boundingClientRect.top - b.boundingClientRect.top);
          if (visible.length) setActive(visible[0].target.id);
        },
        { rootMargin: "-20% 0px -65% 0px", threshold: 0 },
      );
      targets.forEach((t) => obs.observe(t));
    }
  }
  return { setActive };
}

export async function initReadingProof(scope = document) {
  const root = scope.querySelector("[data-m12-proof]");
  if (!root || root.hasAttribute("data-m12-bound")) return;
  root.setAttribute("data-m12-bound", "true");
  const L = () => LABELS[lang()];
  const want = root.getAttribute("data-sha256") || "";
  let bytes;
  try {
    const res = await fetch(dataUrl(want), { credentials: "same-origin" });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    bytes = await res.arrayBuffer();
  } catch {
    setStatus(root, L().loadBad, true);
    root.setAttribute("data-m12-error", "load");
    return;
  }
  const v = await verifyAndCheck(bytes, want);
  if (v.error === "hash") setStatus(root, L().hashBad(want, v.got), true);
  else if (v.error === "crash") setStatus(root, L().recheckCrash, true);
  else if (v.error === "recheck") setStatus(root, L().recheckBad(v.failures.length, v.checked), true);
  if (v.error) {
    root.setAttribute("data-m12-error", v.error === "crash" ? "recheck" : v.error);
    return;
  }
  mountFigures(root, v.data, v.checked);
}

/**
 * Hash check, then re-check. Returns { error: null | "hash" | "recheck" | "crash", ... }. A file whose hash matches
 * but whose shape is wrong (recheck() throws) fails visibly as "crash", never leaves the page half drawn.
 */
export async function verifyAndCheck(bytes, want) {
  const hash = await verifyBytes(bytes, want);
  if (!hash.ok) return { error: "hash", got: hash.got };
  try {
    const data = JSON.parse(new TextDecoder().decode(bytes));
    const result = await recheck(data);
    if (result.failures.length) return { error: "recheck", failures: result.failures, checked: result.checked };
    return { error: null, data, checked: result.checked };
  } catch (err) {
    return { error: "crash", message: String(err && err.message ? err.message : err) };
  }
}

if (typeof document !== "undefined" && typeof document.querySelector === "function") {
  initReadingProof(document);
}
