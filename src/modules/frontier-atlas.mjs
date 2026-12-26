/**
 * @module frontier-atlas
 * Zero-build, strict-CSP interactive Topographic Frontier Atlas for /atlas/ and /es-mx/atlas/.
 *
 * Security & Integrity:
 *   - Uses document.createElement / createElementNS / textContent / setAttribute / classList ONLY.
 *   - Zero .innerHTML, zero .style.* inline mutations, zero external requests.
 *   - Verifies SHA-256 of ../data/frontier_atlas.json against data-sha256 before mounting.
 */

const SVG_NS = "http://www.w3.org/2000/svg";

export const VALID_STATES = Object.freeze([
  "PROVED_MEASURED",
  "BOUND_CONSTRUCTED",
  "SINGLE_RESULT_LEAD",
  "CONJECTURE_PROPOSED",
  "OPEN_FRONTIER",
]);

export const VALID_WAITS = Object.freeze(["PROOF", "THEORY", "MODEL", "EXPERIMENT", "BUILD"]);

export const VALID_EDGE_TYPES = Object.freeze([
  "FORMALIZES",
  "REDUCES_TO",
  "BOUNDS",
  "TRANSFERS_METHOD",
]);

const I18N = {
  en: {
    viewModeLabel: "Map View",
    viewTerritories: "Field Territories",
    viewQuadrant: "Discovery × Applications",
    viewElevation: "Epistemic Elevation",
    pauseMotion: "Pause motion",
    resumeMotion: "Resume motion",
    expandMap: "Full-width map",
    splitView: "Split view",
    layoutChangedAnnouncement: (expanded) => (expanded ? "Map expanded to full screen width." : "Returned to split map and inspector view."),
    svgAriaTerritories: "MSC2020 and PhySH Field Territory Map of Mathematical and Physical Frontiers",
    svgAriaQuadrant: "Discovery versus Applications Two-Dimensional Map of Mathematical and Physical Frontiers",
    svgAriaElevation: "Epistemic Elevation Topographic Map of Mathematical and Physical Frontiers",
    quadrants: {
      pure: "Pure Fundamental Discovery",
      frontier: "Use-Inspired Frontier",
      formal: "Formal Kernels & Reductions",
      applied: "Applied Computing & Bridges",
      axisX: "Application & Systems Horizon → (Pure Theory → Computing → Physical & Living Systems)",
      axisY: "↑ Fundamental Discovery Depth",
    },
    viewChangedAnnouncement: (modeLabel) => `Map view switched to ${modeLabel}.`,
    questsLabel: "Quest Paths",
    allQuests: "All Frontiers",
    originLabel: "Origin",
    origins: {
      all: "All Origins",
      ai_verifier_frontier: "AI + Verifier",
      human_landmark: "Human Landmark",
      open_quest: "Open Quest",
    },
    stateLabel: "Standing",
    statesAll: "All Standings",
    states: {
      PROVED_MEASURED: "Machine-Checked / Measured",
      BOUND_CONSTRUCTED: "Bound / Constructed",
      SINGLE_RESULT_LEAD: "Single Result / Lead",
      CONJECTURE_PROPOSED: "Conjecture / Proposed",
      OPEN_FRONTIER: "Open Frontier",
    },
    waitsLabel: "Waits on",
    waitsAll: "All",
    waits: {
      PROOF: "A proof, a formal check or a search",
      THEORY: "A theory nobody has yet",
      MODEL: "A fuller model",
      EXPERIMENT: "An experiment or a detection still to come",
      BUILD: "Full-scale hardware or a real-world test",
    },
    waitsShort: { PROOF: "Proof or search", THEORY: "Theory", MODEL: "Model", EXPERIMENT: "Experiment or detection", BUILD: "Full-scale test" },
    failuresTitleShort: "Dead Ends & Scope Limits",
    waitsNote: "One main answer per entry, our own reading of its barrier. Many wait on more than one thing.",
    edgeTypes: {
      FORMALIZES: "FORMALIZES",
      REDUCES_TO: "REDUCES TO",
      BOUNDS: "BOUNDS",
      TRANSFERS_METHOD: "TRANSFERS METHOD",
    },
    edgeKeyShort: {
      FORMALIZES: "Formalizes",
      REDUCES_TO: "Reduces",
      BOUNDS: "Bounds",
      TRANSFERS_METHOD: "Transfers",
    },
    shapeKey: {
      ai_verifier_frontier: "AI+Verifier",
      human_landmark: "Human",
      open_quest: "Open",
    },
    questShort: {
      "search-vs-proof": "I · Search vs Proof",
      "formal-physics": "II · Physical Law",
      "equations-to-matter": "III · Matter & Life",
      "gravity-and-clocks": "IV · Gravity & Clocks",
      "physics-ai-carbon": "V · Guarded AI & Carbon",
    },
    prevStep: "← Prev",
    nextStep: "Next →",
    allQuestsShort: "All",
    stepPrefix: (i, n) => `Step ${i}/${n}`,
    finalStepNote: "Final stop on this path. Inspect the linked dependencies or failure drawer below.",
    squeezeUnits: {},
    zones: {
      ridge: "Ridge · Machine-Checked / Measured",
      slope: "Mid-Slope · Bounds & Leads",
      fog: "Fog of War · Conjectures & Open Frontiers",
    },
    legend: {
      proved: "Machine-Checked / Measured",
      bound: "Bound / Constructed",
      lead: "Single Result",
      fog: "Conjecture / Open",
    },
    reset: "Reset View",
    openFolio: "Open Folio →",
    verifierGapTitle: "Verifier Gap: Search Signal vs. Independent Checker",
    searchSignal: "AI / Search Signal",
    checkerCoverage: "Independent Checker",
    squeezeTitle: "Squeeze Bar: Lower vs. Upper Bracket",
    boundaryPokeTitle: "1-Click Boundary Poke (Planted-Defect Check)",
    pokeIdle: "Poke Boundary: Inject Defect",
    pokeActive: "Reset Defect (Caught by Verifier)",
    shallowLabel: "Shallow claim:",
    verifierCatchesLabel: "Independent check catches:",
    cliHint: "Run from repo root:",
    copyCli: "Copy CLI",
    copied: "Copied",
    copyLink: "Copy link",
    linkCopied: "Link copied",
    connectionsTitle: "Typed Dependencies & Downstream Effects",
    noConnections: "No direct edges on this node.",
    failuresTitle: "Barrier, Dead Ends & Scope Limits",
    checksTitle: "Recorded Checks",
    visibleCount: (n, total) => `${n} of ${total} nodes highlighted`,
    integrityError: "Integrity check stopped rendering: frontier_atlas.json hash mismatch or missing.",
    secureContextError: "Integrity verification requires a secure context (HTTPS or localhost) with Web Crypto enabled.",
    loadError: "Unable to load or validate frontier_atlas.json.",
    selectedAnnouncement: (code, title) => `Selected ${code}: ${title}`,
    pokedAnnouncement: (code, active) => (active ? `Planted defect injected on ${code}: verifier check triggered.` : `Defect reset on ${code}.`),
  },
  es: {
    viewModeLabel: "Vista del mapa",
    viewTerritories: "Territorios temáticos",
    viewQuadrant: "Descubrimiento × Aplicaciones",
    viewElevation: "Elevación epistémica",
    pauseMotion: "Pausar animación",
    resumeMotion: "Reanudar animación",
    expandMap: "Mapa ancho completo",
    splitView: "Vista dividida",
    layoutChangedAnnouncement: (expanded) => (expanded ? "Mapa expandido al ancho completo de pantalla." : "Vista dividida de mapa e inspector."),
    svgAriaTerritories: "Mapa de territorios temáticos MSC2020 y PhySH de fronteras matemáticas y físicas",
    svgAriaQuadrant: "Mapa bidimensional Descubrimiento contra Aplicaciones de fronteras matemáticas y físicas",
    svgAriaElevation: "Mapa topográfico por elevación epistémica de fronteras matemáticas y físicas",
    quadrants: {
      pure: "Descubrimiento fundamental puro",
      frontier: "Frontera inspirada en uso",
      formal: "Núcleos formales y reducciones",
      applied: "Cómputo aplicado y puentes",
      axisX: "Horizonte de aplicación → (Teoría pura → Cómputo → Sistemas físicos y vivos)",
      axisY: "↑ Profundidad de descubrimiento",
    },
    viewChangedAnnouncement: (modeLabel) => `Vista cambiada a ${modeLabel}.`,
    questsLabel: "Rutas de exploración",
    allQuests: "Todas las fronteras",
    originLabel: "Origen",
    origins: {
      all: "Todos los orígenes",
      ai_verifier_frontier: "IA + verificador",
      human_landmark: "Hito humano",
      open_quest: "Ruta abierta",
    },
    stateLabel: "Estado",
    statesAll: "Todos los estados",
    states: {
      PROVED_MEASURED: "Verificado en máquina / Medido",
      BOUND_CONSTRUCTED: "Cota / Construido",
      SINGLE_RESULT_LEAD: "Resultado único / Indicio",
      CONJECTURE_PROPOSED: "Conjetura / Propuesta",
      OPEN_FRONTIER: "Frontera abierta",
    },
    waitsLabel: "Depende de",
    waitsAll: "Todo",
    waits: {
      PROOF: "Una demostración, una revisión formal o una búsqueda",
      THEORY: "Una teoría que nadie tiene todavía",
      MODEL: "Un modelo más completo",
      EXPERIMENT: "Un experimento o una detección que falta",
      BUILD: "Equipo a escala completa o una prueba real",
    },
    waitsShort: { PROOF: "Demostración o búsqueda", THEORY: "Teoría", MODEL: "Modelo", EXPERIMENT: "Experimento o detección", BUILD: "Prueba a escala real" },
    failuresTitleShort: "Callejones sin salida y límites",
    waitsNote: "Una respuesta principal por entrada, nuestra propia lectura de su barrera. Muchas dependen de más de una cosa.",
    edgeTypes: {
      FORMALIZES: "FORMALIZA",
      REDUCES_TO: "SE REDUCE A",
      BOUNDS: "ACOTA",
      TRANSFERS_METHOD: "TRANSFIERE MÉTODO",
    },
    edgeKeyShort: {
      FORMALIZES: "Formaliza",
      REDUCES_TO: "Reduce",
      BOUNDS: "Acota",
      TRANSFERS_METHOD: "Transfiere",
    },
    shapeKey: {
      ai_verifier_frontier: "IA+Verif.",
      human_landmark: "Humano",
      open_quest: "Abierta",
    },
    questShort: {
      "search-vs-proof": "I · Búsqueda vs prueba",
      "formal-physics": "II · Ley física",
      "equations-to-matter": "III · Materia y vida",
      "gravity-and-clocks": "IV · Gravedad y relojes",
      "physics-ai-carbon": "V · IA física y carbono",
    },
    prevStep: "← Anterior",
    nextStep: "Siguiente →",
    allQuestsShort: "Todas",
    stepPrefix: (i, n) => `Paso ${i}/${n}`,
    finalStepNote: "Parada final de la ruta. Explora los enlaces o la tabla de límites abajo.",
    squeezeUnits: {
      "d=4 density Δ₄": "densidad d=4 Δ₄",
      "exponent β in exp(-c·log^β N)": "exponente β en exp(-c·log^β N)",
      "growth base c in c^n": "base de crecimiento c en c^n",
      "zero-density exponent A, uniform in σ": "exponente de densidad de ceros A, uniforme en σ",
      "zero-error capacity Θ(C₇)": "capacidad de error cero Θ(C₇)",
      "vertices for R(5, 5)": "vértices para R(5, 5)",
      "colors χ(ℝ²)": "colores χ(ℝ²)",
      "elements |A(500)|": "elementos |A(500)|",
    },
    zones: {
      ridge: "Cresta · Verificado en máquina / Medido",
      slope: "Ladera media · Cotas e indicios",
      fog: "Niebla de frontera · Conjeturas y retos abiertos",
    },
    legend: {
      proved: "Verificado / Medido",
      bound: "Cota / Construido",
      lead: "Resultado único",
      fog: "Conjetura / Abierta",
    },
    reset: "Reiniciar vista",
    openFolio: "Abrir folio →",
    verifierGapTitle: "Brecha del verificador: señal de búsqueda vs. revisor independiente",
    searchSignal: "Señal de IA / búsqueda",
    checkerCoverage: "Cobertura del verificador",
    squeezeTitle: "Barra de acotación: cota inferior vs. cota superior",
    boundaryPokeTitle: "Prueba de frontera en 1 clic (defecto plantado)",
    pokeIdle: "Picar frontera: inyectar defecto",
    pokeActive: "Quitar defecto (detectado por el verificador)",
    shallowLabel: "Afirmación superficial:",
    verifierCatchesLabel: "El verificador independiente detecta:",
    cliHint: "Ejecuta desde la raíz del repo:",
    copyCli: "Copiar CLI",
    copied: "Copiado",
    copyLink: "Copiar enlace",
    linkCopied: "Enlace copiado",
    connectionsTitle: "Dependencias tipadas y qué habilita",
    noConnections: "Sin aristas directas en este nodo.",
    failuresTitle: "Barrera, callejones sin salida y límites",
    checksTitle: "Comprobaciones registradas",
    visibleCount: (n, total) => `${n} de ${total} nodos resaltados`,
    integrityError: "La verificación de integridad detuvo el dibujo: falta el sello SHA-256 o no coincide.",
    secureContextError: "La verificación SHA-256 requiere un contexto seguro (HTTPS o localhost) con Web Crypto.",
    loadError: "No se pudo cargar o validar frontier_atlas.json.",
    selectedAnnouncement: (code, title) => `Seleccionado ${code}: ${title}`,
    pokedAnnouncement: (code, active) => (active ? `Defecto plantado activado en ${code}: detectado por el verificador.` : `Defecto reiniciado en ${code}.`),
  },
};

const VALID_DOI_RE = /^10\.\d{4,9}\/[^\s\x22<>]+$/;

function isPlainObject(val) {
  return Boolean(val) && typeof val === "object" && !Array.isArray(val);
}

function isFinitePct(val) {
  return typeof val === "number" && Number.isFinite(val) && val >= 0 && val <= 100;
}

export function parseAtlasUrlState(search, data) {
  const params = new URLSearchParams(String(search || ""));
  const validViews = new Set(["territories", "quadrant", "elevation"]);
  const nodeIds = new Set((data?.nodes || []).map((n) => n.id));
  const questIds = new Set((data?.quests || []).map((q) => q.id));
  const rawView = params.get("view");
  const rawQuest = params.get("quest");
  const rawNode = params.get("node");
  const rawEdge = params.get("edge");
  const rawWaits = params.get("waits");
  return {
    viewMode: rawView && validViews.has(rawView) ? rawView : "territories",
    activeQuest: rawQuest && questIds.has(rawQuest) ? rawQuest : "all",
    selectedId: rawNode && nodeIds.has(rawNode) ? rawNode : null,
    activeEdgeType: rawEdge && VALID_EDGE_TYPES.includes(rawEdge) ? rawEdge : null,
    activeWaits: rawWaits && VALID_WAITS.includes(rawWaits) ? rawWaits : "all",
  };
}

export function getNodePosition(node, viewMode = "territories") {
  if (!isPlainObject(node)) return { x: 0, y: 0 };
  if (viewMode === "territories" && typeof node.tx === "number" && Number.isFinite(node.tx) && typeof node.ty === "number" && Number.isFinite(node.ty)) {
    return { x: node.tx, y: node.ty };
  }
  if (viewMode === "quadrant" && typeof node.qx === "number" && Number.isFinite(node.qx) && typeof node.qy === "number" && Number.isFinite(node.qy)) {
    return { x: node.qx, y: node.qy };
  }
  return {
    x: typeof node.x === "number" && Number.isFinite(node.x) ? node.x : 0,
    y: typeof node.y === "number" && Number.isFinite(node.y) ? node.y : 0,
  };
}

export function validateAtlasData(data) {
  if (!isPlainObject(data) || !Array.isArray(data.territories) || !data.territories.length || !Array.isArray(data.nodes) || !data.nodes.length || !Array.isArray(data.edges) || !Array.isArray(data.quests) || !data.quests.length) {
    return false;
  }
  const terrIds = new Set();
  for (const t of data.territories) {
    if (!isPlainObject(t) || typeof t.id !== "string" || !t.id.trim() || terrIds.has(t.id)) return false;
    terrIds.add(t.id);
    if ([t.x, t.y, t.w, t.h].some((v) => typeof v !== "number" || !Number.isFinite(v))) return false;
  }
  const nodeIds = new Set();
  for (const n of data.nodes) {
    if (!isPlainObject(n) || typeof n.id !== "string" || !n.id.trim() || nodeIds.has(n.id)) return false;
    nodeIds.add(n.id);
    if (!VALID_STATES.includes(n.epistemic_state)) return false;
    if (n.waits_on !== null && !VALID_WAITS.includes(n.waits_on)) return false;
    if (typeof n.origin !== "string" || n.origin === "all" || !Object.hasOwn(I18N.en.origins, n.origin)) return false;
    if (typeof n.x !== "number" || !Number.isFinite(n.x) || typeof n.y !== "number" || !Number.isFinite(n.y)) return false;
    if (typeof n.territory !== "string" || !terrIds.has(n.territory) || typeof n.tx !== "number" || !Number.isFinite(n.tx) || typeof n.ty !== "number" || !Number.isFinite(n.ty)) return false;
    if (typeof n.qx !== "number" || !Number.isFinite(n.qx) || typeof n.qy !== "number" || !Number.isFinite(n.qy)) return false;
    if (!Array.isArray(n.representations) || !isPlainObject(n.verifier_gap) || !isPlainObject(n.boundary_poke)) return false;
    if (!isFinitePct(n.verifier_gap.search_signal) || !isFinitePct(n.verifier_gap.checker_coverage)) return false;
    if (!Array.isArray(n.checks) || !n.checks.length || n.checks.some((c) => !isPlainObject(c))) return false;
    if (!Array.isArray(n.failures) || n.failures.some((f) => !isPlainObject(f))) return false;
    if (n.squeeze !== null && n.squeeze !== undefined) {
      if (!isPlainObject(n.squeeze)) return false;
      const { scale_min: smin, floor_value: fl, ceiling_value: ce, scale_max: smax } = n.squeeze;
      if ([smin, fl, ce, smax].some((v) => typeof v !== "number" || !Number.isFinite(v))) return false;
      if (!(smin < smax && smin <= fl && fl <= ce && ce <= smax)) return false;
    }
  }
  const edgeIds = new Set();
  for (const e of data.edges) {
    if (!isPlainObject(e) || typeof e.id !== "string" || !e.id.trim() || edgeIds.has(e.id)) return false;
    edgeIds.add(e.id);
    if (!VALID_EDGE_TYPES.includes(e.edge_type)) return false;
    if (!nodeIds.has(e.from) || !nodeIds.has(e.to) || e.from === e.to) return false;
  }
  const questIds = new Set();
  for (const q of data.quests) {
    if (!isPlainObject(q) || typeof q.id !== "string" || !q.id.trim() || q.id === "all" || questIds.has(q.id)) return false;
    questIds.add(q.id);
    if (!Array.isArray(q.node_ids) || !q.node_ids.length || q.node_ids.some((nid) => !nodeIds.has(nid))) return false;
    if (!Array.isArray(q.edge_ids) || q.edge_ids.some((eid) => !edgeIds.has(eid))) return false;
  }
  return true;
}

export function filterNodes(nodes, { origin = "all", state = "all", waits = "all", questNodeIds = null } = {}) {
  const questSet = questNodeIds ? new Set(questNodeIds) : null;
  const matched = new Set();
  for (const n of nodes) {
    if (origin !== "all" && n.origin !== origin) continue;
    if (state !== "all" && n.epistemic_state !== state) continue;
    if (waits !== "all" && n.waits_on !== waits) continue;
    if (questSet && !questSet.has(n.id)) continue;
    matched.add(n.id);
  }
  return matched;
}

export function computeQuestState(quests, questId) {
  if (!questId || questId === "all") {
    return { quest: null, nodeIds: null, edgeIds: new Set() };
  }
  const q = quests.find((item) => item.id === questId) || null;
  if (!q) return { quest: null, nodeIds: null, edgeIds: new Set() };
  return {
    quest: q,
    nodeIds: new Set(q.node_ids || []),
    edgeIds: new Set(q.edge_ids || []),
  };
}

export function computeSqueezeGeometry(squeeze, trackX = 16, trackWidth = 248) {
  const min = Number(squeeze.scale_min);
  const max = Number(squeeze.scale_max);
  const span = max - min || 1;
  const floorPct = Math.max(0, Math.min(1, (Number(squeeze.floor_value) - min) / span));
  const ceilPct = Math.max(0, Math.min(1, (Number(squeeze.ceiling_value) - min) / span));
  const floorX = Math.round((trackX + floorPct * trackWidth) * 10) / 10;
  const ceilX = Math.round((trackX + ceilPct * trackWidth) * 10) / 10;
  return {
    floorX,
    ceilX,
    gapWidth: Math.max(2, Math.round((ceilX - floorX) * 10) / 10),
  };
}

export function evaluateBoundaryPoke(node, isPoked, lang = "en") {
  const bp = node.boundary_poke;
  const isEs = lang === "es";
  return {
    poked: Boolean(isPoked),
    defectKind: bp.defect_kind,
    title: isEs ? bp.title_es : bp.title_en,
    body: isPoked
      ? (isEs ? bp.verifier_catches_es : bp.verifier_catches_en)
      : (isEs ? bp.shallow_claim_es : bp.shallow_claim_en),
    cliCommand: bp.cli_command,
  };
}

function el(tag, attrs = {}, text = null) {
  const node = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v !== null && v !== undefined) node.setAttribute(k, String(v));
  }
  if (text !== null && text !== undefined) node.textContent = String(text);
  return node;
}

function svgEl(tag, attrs = {}, text = null) {
  const node = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs)) {
    if (v !== null && v !== undefined) node.setAttribute(k, String(v));
  }
  if (text !== null && text !== undefined) node.textContent = String(text);
  return node;
}

function clearNode(node) {
  while (node.firstChild) node.removeChild(node.firstChild);
}

function stateDotClass(state) {
  if (state === "PROVED_MEASURED") return "fa-state-proved";
  if (state === "BOUND_CONSTRUCTED") return "fa-state-bound";
  if (state === "SINGLE_RESULT_LEAD") return "fa-state-lead";
  if (state === "CONJECTURE_PROPOSED") return "fa-state-conjecture";
  return "fa-state-open";
}

function statePillClass(state) {
  if (state === "PROVED_MEASURED") return "fa-pill fa-pill-state-proved";
  if (state === "BOUND_CONSTRUCTED") return "fa-pill fa-pill-state-bound";
  if (state === "SINGLE_RESULT_LEAD") return "fa-pill fa-pill-state-lead";
  return "fa-pill fa-pill-state-open";
}

function edgeClass(edgeType) {
  if (edgeType === "FORMALIZES") return "fa-edge fa-edge-formalizes";
  if (edgeType === "REDUCES_TO") return "fa-edge fa-edge-reduces";
  if (edgeType === "BOUNDS") return "fa-edge fa-edge-bounds";
  return "fa-edge fa-edge-transfers";
}

export function safeHref(relRes, href) {
  const safeRel = /^(?:\.|(?:\.\.)(?:\/\.\.)*)$/.test(String(relRes || "").trim()) ? String(relRes).trim() : "..";
  const clean = String(href || "").trim().replace(/^\/+/, "");
  if (!/^[a-z0-9-]+(?:\/[a-z0-9-]+)*\/$/.test(clean)) return "#";
  const prefix = safeRel === "." ? "./" : `${safeRel}/`;
  return `${prefix}${clean}`;
}

async function sha256Hex(buffer) {
  const digest = await crypto.subtle.digest("SHA-256", buffer);
  return Array.from(new Uint8Array(digest), (b) => b.toString(16).padStart(2, "0")).join("");
}

function edgeMarkerUrl(edgeType) {
  if (edgeType === "BOUNDS") return "url(#fa-arrow-bound)";
  if (edgeType === "TRANSFERS_METHOD") return "url(#fa-arrow-transfer)";
  return "url(#fa-arrow)";
}

function trimmedEdgePathD(srcPos, dstPos, idx = 0, rStart = 17, rEnd = 19) {
  const dx = dstPos.x - srcPos.x;
  const dy = dstPos.y - srcPos.y;
  const len = Math.hypot(dx, dy) || 1;
  const ux = dx / len;
  const uy = dy / len;
  const nx = -uy;
  const ny = ux;
  const safeRStart = len > rStart + rEnd + 10 ? rStart : Math.min(rStart, len * 0.25);
  const safeREnd = len > rStart + rEnd + 10 ? rEnd : Math.min(rEnd, len * 0.25);
  const sx = srcPos.x + ux * safeRStart;
  const sy = srcPos.y + uy * safeRStart;
  const ex = dstPos.x - ux * safeREnd;
  const ey = dstPos.y - uy * safeREnd;
  const curve = Math.max(10, Math.min(30, len * 0.11)) * (idx % 2 === 0 ? 1 : -1);
  const cx = (sx + ex) / 2 + nx * curve;
  const cy = (sy + ey) / 2 + ny * curve;
  return `M ${sx.toFixed(1)} ${sy.toFixed(1)} Q ${cx.toFixed(1)} ${cy.toFixed(1)} ${ex.toFixed(1)} ${ey.toFixed(1)}`;
}

function coverageArcPath(cx, cy, r, pct) {
  const clamped = Math.max(0, Math.min(100, Number(pct) || 0));
  if (clamped <= 0) return "";
  if (clamped >= 99.5) {
    return `M ${cx} ${(cy - r).toFixed(1)} A ${r} ${r} 0 1 1 ${cx} ${(cy + r).toFixed(1)} A ${r} ${r} 0 1 1 ${cx} ${(cy - r).toFixed(1)}`;
  }
  const startA = -Math.PI / 2;
  const endA = startA + (clamped / 100) * Math.PI * 2;
  const x0 = cx + r * Math.cos(startA);
  const y0 = cy + r * Math.sin(startA);
  const x1 = cx + r * Math.cos(endA);
  const y1 = cy + r * Math.sin(endA);
  const large = clamped > 50 ? 1 : 0;
  return `M ${x0.toFixed(1)} ${y0.toFixed(1)} A ${r} ${r} 0 ${large} 1 ${x1.toFixed(1)} ${y1.toFixed(1)}`;
}

function wrapSvgText(text, maxChars = 34, maxLines = 2) {
  const words = String(text || "").trim().split(/\s+/).filter(Boolean);
  if (!words.length) return [];
  const lines = [];
  let current = "";
  for (const w of words) {
    const next = current ? `${current} ${w}` : w;
    if (!current || next.length <= maxChars) {
      current = next;
    } else if (lines.length + 1 < maxLines) {
      lines.push(current);
      current = w;
    } else {
      const clipped = `${current} ${w}`.slice(0, Math.max(4, maxChars - 1)).trimEnd();
      lines.push(`${clipped}…`);
      return lines;
    }
  }
  if (current) lines.push(current);
  return lines.slice(0, maxLines);
}

function hexPoints(r) {
  const pts = [];
  for (let k = 0; k < 6; k++) {
    const a = -Math.PI / 2 + (k * Math.PI) / 3;
    pts.push(`${(r * Math.cos(a)).toFixed(1)},${(r * Math.sin(a)).toFixed(1)}`);
  }
  return pts.join(" ");
}

function buildOriginShapeEl(origin, cls, radius = 11.5) {
  if (origin === "ai_verifier_frontier") {
    return svgEl("polygon", { points: hexPoints(radius + 0.8), class: cls });
  }
  if (origin === "open_quest") {
    const d = radius + 1.2;
    return svgEl("polygon", { points: `0,${(-d).toFixed(1)} ${d.toFixed(1)},0 0,${d.toFixed(1)} ${(-d).toFixed(1)},0`, class: cls });
  }
  return svgEl("circle", { cx: 0, cy: 0, r: radius.toFixed(1), class: cls });
}

function buildShapeSwatchSvg(origin, extraClass = "fa-swatch-svg") {
  const s = svgEl("svg", { viewBox: "0 0 14 14", class: extraClass, "aria-hidden": "true" });
  if (origin === "ai_verifier_frontier") {
    s.appendChild(svgEl("polygon", { points: "7,1.4 11.8,4.2 11.8,9.8 7,12.6 2.2,9.8 2.2,4.2", class: "fa-swatch-shape" }));
  } else if (origin === "open_quest") {
    s.appendChild(svgEl("polygon", { points: "7,1.2 12.8,7 7,12.8 1.2,7", class: "fa-swatch-shape" }));
  } else {
    s.appendChild(svgEl("circle", { cx: 7, cy: 7, r: 5, class: "fa-swatch-shape" }));
  }
  return s;
}

function buildStateSwatchSvg(state) {
  const s = svgEl("svg", { viewBox: "0 0 14 14", class: "fa-swatch-svg", "aria-hidden": "true" });
  if (state === "PROVED_MEASURED") {
    s.appendChild(svgEl("circle", { cx: 7, cy: 7, r: 5, class: "fa-swatch-solid-proved" }));
  } else if (state === "BOUND_CONSTRUCTED") {
    s.appendChild(svgEl("circle", { cx: 7, cy: 7, r: 5, class: "fa-swatch-solid-bound" }));
  } else if (state === "SINGLE_RESULT_LEAD") {
    s.appendChild(svgEl("circle", { cx: 7, cy: 7, r: 4.6, class: "fa-swatch-ring-conj fa-state-lead-swatch" }));
    s.appendChild(svgEl("line", { x1: 3.6, y1: 10.2, x2: 10.2, y2: 3.6, class: "fa-hatch-stroke" }));
    s.appendChild(svgEl("line", { x1: 6.2, y1: 11.2, x2: 11.2, y2: 6.2, class: "fa-hatch-stroke" }));
  } else if (state === "CONJECTURE_PROPOSED") {
    s.appendChild(svgEl("circle", { cx: 7, cy: 7, r: 4.4, class: "fa-swatch-ring-conj" }));
    s.appendChild(svgEl("circle", { cx: 7, cy: 7, r: 1.7, class: "fa-node-inner-dot" }));
  } else {
    s.appendChild(svgEl("circle", { cx: 7, cy: 7, r: 4.6, class: "fa-swatch-ring-open" }));
  }
  return s;
}

function buildEdgeKeySwatchSvg(edgeType) {
  const s = svgEl("svg", { viewBox: "0 0 26 10", class: "fa-key-line-svg", "aria-hidden": "true" });
  const cls =
    edgeType === "FORMALIZES" ? "fa-key-line fa-key-formalizes" :
    edgeType === "REDUCES_TO" ? "fa-key-line fa-key-reduces" :
    edgeType === "BOUNDS" ? "fa-key-line fa-key-bounds" :
    "fa-key-line fa-key-transfers";
  s.appendChild(svgEl("line", { x1: 1, y1: 5, x2: 24, y2: 5, class: cls }));
  return s;
}

function buildPlateChrome() {
  const g = svgEl("g", { id: "fa-layer-plate-chrome", "aria-hidden": "true" });
  // Subtle vector stipple background
  g.appendChild(svgEl("rect", { x: 8, y: 8, width: 944, height: 704, class: "fa-plate-stipple" }));
  // Double Swiss folio neatline
  g.appendChild(svgEl("rect", { x: 3, y: 3, width: 954, height: 714, rx: 2, class: "fa-neatline-outer" }));
  g.appendChild(svgEl("rect", { x: 8, y: 8, width: 944, height: 704, rx: 1, class: "fa-neatline-inner" }));
  // Corner registration crosshairs
  for (const [cx, cy] of [[10, 10], [950, 10], [10, 710], [950, 710]]) {
    g.appendChild(svgEl("path", { d: `M ${cx - 5} ${cy} H ${cx + 5} M ${cx} ${cy - 5} V ${cy + 5}`, class: "fa-reg-mark" }));
  }
  // Margin coordinate ticks & labels (A..F horizontal, 1..5 vertical)
  const cols = ["A", "B", "C", "D", "E", "F"];
  for (let i = 0; i < cols.length; i++) {
    const x = Math.round(80 + i * 160);
    g.appendChild(svgEl("line", { x1: x, y1: 3, x2: x, y2: 8, class: "fa-margin-tick" }));
    g.appendChild(svgEl("line", { x1: x, y1: 712, x2: x, y2: 717, class: "fa-margin-tick" }));
    g.appendChild(svgEl("text", { x: x + 4, y: 15, class: "fa-margin-coord" }, cols[i]));
  }
  const rows = ["1", "2", "3", "4", "5"];
  for (let i = 0; i < rows.length; i++) {
    const y = Math.round(90 + i * 145);
    g.appendChild(svgEl("line", { x1: 3, y1: y, x2: 8, y2: y, class: "fa-margin-tick" }));
    g.appendChild(svgEl("line", { x1: 952, y1: y, x2: 957, y2: y, class: "fa-margin-tick" }));
    g.appendChild(svgEl("text", { x: 11, y: y - 3, class: "fa-margin-coord" }, rows[i]));
  }
  // Minimal clean-room compass rose in bottom-right gutter
  const rose = svgEl("g", { class: "fa-compass", transform: "translate(932, 686)" });
  rose.appendChild(svgEl("circle", { cx: 0, cy: 0, r: 10, class: "fa-compass-ring" }));
  rose.appendChild(svgEl("polygon", { points: "0,-9 2.4,-2 0,0 -2.4,-2", class: "fa-compass-needle" }));
  rose.appendChild(svgEl("line", { x1: 0, y1: 0, x2: 0, y2: 8, class: "fa-compass-ring" }));
  rose.appendChild(svgEl("line", { x1: -8, y1: 0, x2: 8, y2: 0, class: "fa-compass-ring" }));
  rose.appendChild(svgEl("text", { x: 0, y: -12, "text-anchor": "middle", class: "fa-compass-label" }, "N"));
  g.appendChild(rose);
  // Whisper-quiet dynamic colophon stamp in bottom-left margin (compact, zero overlap across all 3 views)
  g.appendChild(svgEl("text", { id: "fa-plate-colophon", x: 16, y: 709, class: "fa-plate-colophon" }, ""));
  return g;
}

function appendAtlasDefs(defs, territories) {
  // Slim filled dart for FORMALIZES / REDUCES_TO
  const marker = svgEl("marker", {
    id: "fa-arrow",
    viewBox: "0 0 10 10",
    refX: "8.5",
    refY: "5",
    markerWidth: "5.8",
    markerHeight: "5.8",
    orient: "auto-start-reverse",
  });
  marker.appendChild(svgEl("path", { d: "M 0 1.4 L 9.4 5 L 0 8.6 L 2.2 5 z", fill: "context-stroke" }));
  defs.appendChild(marker);

  // Perpendicular stop bar for BOUNDS
  const boundMarker = svgEl("marker", {
    id: "fa-arrow-bound",
    viewBox: "0 0 10 10",
    refX: "7",
    refY: "5",
    markerWidth: "6",
    markerHeight: "6",
    orient: "auto-start-reverse",
  });
  boundMarker.appendChild(svgEl("line", { x1: "7", y1: "1.2", x2: "7", y2: "8.8", stroke: "context-stroke", "stroke-width": "2" }));
  defs.appendChild(boundMarker);

  // Open chevron for TRANSFERS_METHOD
  const transMarker = svgEl("marker", {
    id: "fa-arrow-transfer",
    viewBox: "0 0 10 10",
    refX: "8",
    refY: "5",
    markerWidth: "6",
    markerHeight: "6",
    orient: "auto-start-reverse",
  });
  transMarker.appendChild(svgEl("path", { d: "M 1.5 1.6 L 8.2 5 L 1.5 8.4", fill: "none", stroke: "context-stroke", "stroke-width": "1.6", "stroke-linecap": "round", "stroke-linejoin": "round" }));
  defs.appendChild(transMarker);

  // Vector drafting stipple grid (zero feTurbulence, theme-adaptive)
  const draftGrid = svgEl("pattern", { id: "fa-draft-grid", width: "24", height: "24", patternUnits: "userSpaceOnUse" });
  draftGrid.appendChild(svgEl("path", { d: "M 12 10.5 V 13.5 M 10.5 12 H 13.5", class: "fa-draft-grid-line" }));
  defs.appendChild(draftGrid);

  // 45° diagonal engraving hatch for SINGLE_RESULT_LEAD (fixes Sienna vs. Minium & grayscale readability)
  const siennaHatch = svgEl("pattern", { id: "fa-hatch-sienna", width: "6", height: "6", patternUnits: "userSpaceOnUse", patternTransform: "rotate(45)" });
  siennaHatch.appendChild(svgEl("rect", { x: 0, y: 0, width: 6, height: 6, class: "fa-hatch-bg" }));
  siennaHatch.appendChild(svgEl("line", { x1: 0, y1: 0, x2: 0, y2: 6, class: "fa-hatch-stroke" }));
  defs.appendChild(siennaHatch);

  const seenTones = new Set();
  for (const terr of territories) {
    if (seenTones.has(terr.tone)) continue;
    seenTones.add(terr.tone);
    const grad = svgEl("linearGradient", { id: `fa-grad-${terr.tone}`, x1: "0", y1: "0", x2: "1", y2: "1" });
    grad.appendChild(svgEl("stop", { offset: "0%", class: `fa-stop-${terr.tone}-a` }));
    grad.appendChild(svgEl("stop", { offset: "100%", class: `fa-stop-${terr.tone}-b` }));
    defs.appendChild(grad);
  }

  // Original clean-room minimalist territory glyphs (viewBox 0..64)
  const addSym = (id, builder) => {
    const sym = svgEl("symbol", { id, viewBox: "0 0 64 64" });
    builder(sym);
    defs.appendChild(sym);
  };

  // Foundations: proof turnstile + lattice dots
  addSym("fa-glyph-foundations", (sym) => {
    sym.appendChild(svgEl("path", { d: "M 14 16 V 48 M 14 32 H 36", fill: "none", stroke: "currentColor", "stroke-width": "2.4", "stroke-linecap": "round" }));
    sym.appendChild(svgEl("circle", { cx: 46, cy: 20, r: 3.2, fill: "currentColor" }));
    sym.appendChild(svgEl("circle", { cx: 52, cy: 32, r: 3.2, fill: "currentColor" }));
    sym.appendChild(svgEl("circle", { cx: 44, cy: 44, r: 3.2, fill: "currentColor" }));
  });

  // Combinatorics: 7-cycle C7 + diagonal chord
  addSym("fa-glyph-combinatorics", (sym) => {
    const pts = [];
    for (let k = 0; k < 7; k++) {
      const a = -Math.PI / 2 + (k * Math.PI * 2) / 7;
      pts.push([32 + 20 * Math.cos(a), 32 + 20 * Math.sin(a)]);
    }
    sym.appendChild(svgEl("polygon", {
      points: pts.map((p) => `${p[0].toFixed(1)},${p[1].toFixed(1)}`).join(" "),
      fill: "none",
      stroke: "currentColor",
      "stroke-width": "1.8",
    }));
    sym.appendChild(svgEl("line", {
      x1: pts[0][0].toFixed(1), y1: pts[0][1].toFixed(1),
      x2: pts[3][0].toFixed(1), y2: pts[3][1].toFixed(1),
      stroke: "currentColor", "stroke-width": "1.4", "stroke-dasharray": "3 2",
    }));
    for (const p of pts) {
      sym.appendChild(svgEl("circle", { cx: p[0].toFixed(1), cy: p[1].toFixed(1), r: 2.5, fill: "currentColor" }));
    }
  });

  // Quantum & Crypto: modular lattice + rotated stabilizer plaquette
  addSym("fa-glyph-quantum", (sym) => {
    sym.appendChild(svgEl("polygon", { points: "32,10 52,32 32,54 12,32", fill: "none", stroke: "currentColor", "stroke-width": "1.9" }));
    sym.appendChild(svgEl("line", { x1: 12, y1: 32, x2: 52, y2: 32, stroke: "currentColor", "stroke-width": "1.3", "stroke-dasharray": "2 2" }));
    sym.appendChild(svgEl("line", { x1: 32, y1: 10, x2: 32, y2: 54, stroke: "currentColor", "stroke-width": "1.3", "stroke-dasharray": "2 2" }));
    sym.appendChild(svgEl("circle", { cx: 32, cy: 32, r: 4, fill: "currentColor" }));
  });

  // Geometry & Topology: hexagonal 7-circle packing
  addSym("fa-glyph-geometry", (sym) => {
    sym.appendChild(svgEl("circle", { cx: 32, cy: 32, r: 7.5, fill: "none", stroke: "currentColor", "stroke-width": "1.8" }));
    for (let k = 0; k < 6; k++) {
      const a = (k * Math.PI) / 3;
      const cx = (32 + 15 * Math.cos(a)).toFixed(1);
      const cy = (32 + 15 * Math.sin(a)).toFixed(1);
      sym.appendChild(svgEl("circle", { cx, cy, r: 7.5, fill: "none", stroke: "currentColor", "stroke-width": "1.6" }));
    }
  });

  // Analysis & Transport: smooth Bezier gradient streamlines
  addSym("fa-glyph-analysis", (sym) => {
    sym.appendChild(svgEl("path", { d: "M 10 22 C 24 10, 40 34, 54 18", fill: "none", stroke: "currentColor", "stroke-width": "2" }));
    sym.appendChild(svgEl("path", { d: "M 10 34 C 24 22, 40 46, 54 30", fill: "none", stroke: "currentColor", "stroke-width": "1.7" }));
    sym.appendChild(svgEl("path", { d: "M 10 46 C 24 34, 40 58, 54 42", fill: "none", stroke: "currentColor", "stroke-width": "1.4", "stroke-dasharray": "3 2" }));
  });

  // Spacetime & Gravity: light cone + proper-time hyperbola
  addSym("fa-glyph-gravity", (sym) => {
    sym.appendChild(svgEl("line", { x1: 14, y1: 14, x2: 50, y2: 50, stroke: "currentColor", "stroke-width": "1.8" }));
    sym.appendChild(svgEl("line", { x1: 50, y1: 14, x2: 14, y2: 50, stroke: "currentColor", "stroke-width": "1.8" }));
    sym.appendChild(svgEl("path", { d: "M 20 14 Q 32 28 44 14", fill: "none", stroke: "currentColor", "stroke-width": "1.6" }));
    sym.appendChild(svgEl("path", { d: "M 20 50 Q 32 36 44 50", fill: "none", stroke: "currentColor", "stroke-width": "1.6" }));
    sym.appendChild(svgEl("circle", { cx: 32, cy: 32, r: 3, fill: "currentColor" }));
  });
}

function buildVerifierGaugeSvg(node, t) {
  const svg = svgEl("svg", {
    class: "fa-gauge-svg",
    viewBox: "0 0 300 84",
    role: "img",
    "aria-label": `${t.searchSignal}: ${node.verifier_gap.search_signal}%, ${t.checkerCoverage}: ${node.verifier_gap.checker_coverage}%`,
  });
  const trackW = 300;
  const sW = Math.max(4, Math.round((node.verifier_gap.search_signal / 100) * trackW));
  const cW = Math.max(4, Math.round((node.verifier_gap.checker_coverage / 100) * trackW));

  svg.appendChild(svgEl("text", { x: 0, y: 14, class: "fa-gauge-text" }, t.searchSignal));
  svg.appendChild(svgEl("text", { x: 300, y: 14, "text-anchor": "end", class: "fa-gauge-text" }, `${node.verifier_gap.search_signal}%`));
  svg.appendChild(svgEl("rect", { x: 0, y: 21, width: trackW, height: 11, rx: 4, class: "fa-gauge-track" }));
  svg.appendChild(svgEl("rect", { x: 0, y: 21, width: sW, height: 11, rx: 4, class: "fa-gauge-search" }));

  svg.appendChild(svgEl("text", { x: 0, y: 54, class: "fa-gauge-text" }, t.checkerCoverage));
  svg.appendChild(svgEl("text", { x: 300, y: 54, "text-anchor": "end", class: "fa-gauge-text" }, `${node.verifier_gap.checker_coverage}%`));
  svg.appendChild(svgEl("rect", { x: 0, y: 61, width: trackW, height: 11, rx: 4, class: "fa-gauge-track" }));
  svg.appendChild(svgEl("rect", { x: 0, y: 61, width: cW, height: 11, rx: 4, class: "fa-gauge-checker" }));
  return svg;
}

function buildSqueezeSvg(sq, isEs) {
  const geom = computeSqueezeGeometry(sq, 16, 268);
  const svg = svgEl("svg", {
    class: "fa-squeeze-svg",
    viewBox: "0 0 300 66",
    role: "img",
    "aria-label": `${sq.floor_value} to ${sq.ceiling_value} ${sq.unit}`,
  });
  svg.appendChild(svgEl("rect", { x: 16, y: 24, width: 268, height: 10, rx: 5, class: "fa-gauge-track" }));
  svg.appendChild(svgEl("rect", { x: geom.floorX, y: 21, width: geom.gapWidth, height: 16, rx: 3, class: "fa-squeeze-range" }));
  svg.appendChild(svgEl("circle", { cx: geom.floorX, cy: 29, r: 6, class: "fa-squeeze-floor" }));
  svg.appendChild(svgEl("circle", { cx: geom.ceilX, cy: 29, r: 6, class: "fa-squeeze-ceiling" }));

  const flLabel = `${isEs ? sq.floor_label_es : sq.floor_label_en}: ${sq.floor_value}`;
  const ceLabel = `${isEs ? sq.ceiling_label_es : sq.ceiling_label_en}: ${sq.ceiling_value}`;
  svg.appendChild(svgEl("text", { x: 16, y: 14, class: "fa-gauge-text" }, flLabel));
  svg.appendChild(svgEl("text", { x: 284, y: 56, "text-anchor": "end", class: "fa-gauge-text" }, ceLabel));
  return svg;
}

export async function initFrontierAtlas(scope = document) {
  const stage = scope.querySelector("#tp-frontier-atlas");
  if (!stage || stage.dataset.mounted === "true") return;
  stage.dataset.mounted = "true";

  const rootMount = stage.querySelector("#fa-app-root");
  if (!rootMount) return;

  const lang = stage.dataset.lang === "es" || document.documentElement.lang.startsWith("es") ? "es" : "en";
  const isEs = lang === "es";
  const t = I18N[lang];
  const expectedSha = (stage.dataset.sha256 || "").trim().toLowerCase();
  const relRes = stage.dataset.relRes || "..";

  if (!/^[0-9a-f]{64}$/.test(expectedSha)) {
    clearNode(rootMount);
    rootMount.appendChild(el("p", { class: "fa-error" }, t.integrityError));
    return;
  }
  if (!globalThis.crypto || !globalThis.crypto.subtle) {
    clearNode(rootMount);
    rootMount.appendChild(el("p", { class: "fa-error" }, t.secureContextError));
    return;
  }

  let data;
  try {
    const url = new URL(`../data/frontier_atlas.json?v=${expectedSha.slice(0, 12)}`, import.meta.url);
    const resp = await fetch(url);
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    const buf = await resp.arrayBuffer();
    const actualSha = await sha256Hex(buf);
    if (actualSha !== expectedSha) {
      clearNode(rootMount);
      rootMount.appendChild(el("p", { class: "fa-error" }, t.integrityError));
      return;
    }
    data = JSON.parse(new TextDecoder("utf-8").decode(buf));
    if (!validateAtlasData(data)) throw new Error("Schema validation failed");
  } catch {
    clearNode(rootMount);
    rootMount.appendChild(el("p", { class: "fa-error" }, t.loadError));
    return;
  }

  clearNode(rootMount);

  const nodeById = new Map(data.nodes.map((n) => [n.id, n]));
  const defaultId = nodeById.has("m03") ? "m03" : data.nodes[0].id;
  const urlParams = typeof window !== "undefined" ? new URLSearchParams(window.location.search) : null;
  const urlState = parseAtlasUrlState(typeof window !== "undefined" ? window.location.search : "", data);
  let viewMode = urlState.viewMode;
  let lastViewMode = viewMode;
  let activeQuest = urlState.activeQuest;
  let activeOrigin = "all";
  let activeState = "all";
  let activeWaits = urlState.activeWaits;
  let selectedId = urlState.selectedId || defaultId;
  let isPoked = false;
  let isPaused = false;
  let isFullWidth = false;
  let activeEdgeType = urlState.activeEdgeType;
  let hasMounted = false;
  if (!urlState.selectedId && activeWaits !== "all") {
    const first = [...filterNodes(data.nodes, { waits: activeWaits, questNodeIds: computeQuestState(data.quests, activeQuest).nodeIds })][0];
    if (first) selectedId = first;
  }

  const frozenTimeParam = urlParams ? urlParams.get("t") : null;
  const isFrozenTime = frozenTimeParam !== null && frozenTimeParam !== "" && Number.isFinite(Number(frozenTimeParam));
  if (isFrozenTime && typeof document !== "undefined" && document.documentElement) {
    document.documentElement.classList.add("is-svg-frozen-time");
  }

  const reducedMotionQuery = typeof window !== "undefined" && window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;
  let prefersReduced = Boolean(reducedMotionQuery && reducedMotionQuery.matches);
  const canAnimate = () => !prefersReduced && !isPaused && !isFrozenTime;

  // Controls — Compact 2-row Swiss Control Deck
  const controls = el("div", { class: "fa-controls" });
  const questRow = el("div", { class: "fa-control-row", role: "group", "aria-label": `${t.viewModeLabel} / ${t.questsLabel}` });
  questRow.appendChild(el("span", { class: "fa-control-label" }, t.viewModeLabel));

  const segGroup = el("div", { class: "fa-segmented", role: "group", "aria-label": t.viewModeLabel });
  const viewBtns = new Map();
  for (const [modeKey, modeLabel] of [
    ["territories", t.viewTerritories],
    ["quadrant", t.viewQuadrant],
    ["elevation", t.viewElevation],
  ]) {
    const btn = el("button", {
      type: "button",
      class: "fa-btn",
      "data-view-mode": modeKey,
      "aria-pressed": modeKey === viewMode ? "true" : "false",
    }, modeLabel);
    btn.addEventListener("click", () => {
      if (viewMode === modeKey) return;
      viewMode = modeKey;
      liveAnnouncerEl.textContent = t.viewChangedAnnouncement(modeLabel);
      render();
    });
    viewBtns.set(modeKey, btn);
    segGroup.appendChild(btn);
  }
  questRow.appendChild(segGroup);
  questRow.appendChild(el("span", { class: "fa-control-sep", "aria-hidden": "true" }));
  questRow.appendChild(el("span", { class: "fa-control-label" }, t.questsLabel));

  const questBtns = new Map();
  const makeQuestBtn = (id, label, fullTitle) => {
    const btn = el("button", {
      type: "button",
      class: id === "all" ? "fa-btn" : "fa-btn fa-btn-quest",
      "data-quest-id": id,
      "aria-pressed": id === activeQuest ? "true" : "false",
      title: fullTitle || label,
    }, label);
    btn.addEventListener("click", () => {
      activeQuest = id;
      const qState = computeQuestState(data.quests, activeQuest);
      if (qState.quest && qState.quest.node_ids.length) {
        selectedId = qState.quest.node_ids[0];
        isPoked = false;
      }
      render();
    });
    questBtns.set(id, btn);
    questRow.appendChild(btn);
  };
  makeQuestBtn("all", t.allQuestsShort, t.allQuests);
  for (const q of data.quests) {
    const fullTitle = isEs ? q.title_es : q.title_en;
    const shortTitle = Object.hasOwn(t.questShort, q.id) ? t.questShort[q.id] : fullTitle;
    makeQuestBtn(q.id, shortTitle, fullTitle);
  }
  controls.appendChild(questRow);

  const filterRow = el("div", { class: "fa-control-row", role: "group", "aria-label": `${t.originLabel} / ${t.stateLabel}` });
  filterRow.appendChild(el("span", { class: "fa-control-label" }, t.originLabel));
  const originBtns = new Map();
  for (const [origKey, origLabel] of Object.entries(t.origins)) {
    const btn = el("button", { type: "button", class: "fa-btn", "data-origin": origKey, "aria-pressed": origKey === activeOrigin ? "true" : "false" });
    if (origKey !== "all") btn.appendChild(buildShapeSwatchSvg(origKey));
    btn.appendChild(el("span", {}, origLabel));
    btn.addEventListener("click", () => {
      activeOrigin = origKey;
      render();
    });
    originBtns.set(origKey, btn);
    filterRow.appendChild(btn);
  }

  filterRow.appendChild(el("span", { class: "fa-control-sep", "aria-hidden": "true" }));
  filterRow.appendChild(el("span", { class: "fa-control-label" }, t.stateLabel));
  const stateBtns = new Map();
  const makeStateBtn = (key, label) => {
    const btn = el("button", { type: "button", class: "fa-btn", "data-state": key, "aria-pressed": key === activeState ? "true" : "false" });
    if (key !== "all") btn.appendChild(buildStateSwatchSvg(key));
    btn.appendChild(el("span", {}, label));
    btn.addEventListener("click", () => {
      activeState = key;
      render();
    });
    stateBtns.set(key, btn);
    filterRow.appendChild(btn);
  };
  makeStateBtn("all", t.statesAll);
  for (const sKey of VALID_STATES) {
    makeStateBtn(sKey, t.states[sKey]);
  }

  const resetBtn = el("button", { type: "button", class: "fa-btn fa-reset-btn" }, t.reset);
  resetBtn.addEventListener("click", () => {
    activeQuest = "all";
    activeOrigin = "all";
    activeState = "all";
    activeWaits = "all";
    activeEdgeType = null;
    selectedId = defaultId;
    isPoked = false;
    render();
  });
  filterRow.appendChild(resetBtn);
  controls.appendChild(filterRow);

  const waitsRow = el("div", { class: "fa-control-row", role: "group", "aria-label": t.waitsLabel, "aria-describedby": "fa-waits-note" });
  waitsRow.appendChild(el("span", { class: "fa-control-label" }, t.waitsLabel));
  const waitsBtns = new Map();
  for (const key of ["all", ...VALID_WAITS]) {
    const count = data.nodes.filter((n) => n.waits_on === key).length;
    const label = key === "all" ? t.waitsAll : `${t.waitsShort[key]} (${count})`;
    const btn = el("button", { type: "button", class: "fa-btn", "data-waits": key, title: key === "all" ? t.waitsAll : t.waits[key], "aria-pressed": key === activeWaits ? "true" : "false" }, label);
    btn.addEventListener("click", () => {
      activeWaits = key;
      const hits = filterNodes(data.nodes, { origin: activeOrigin, state: activeState, waits: activeWaits, questNodeIds: computeQuestState(data.quests, activeQuest).nodeIds });
      if (hits.size && !hits.has(selectedId)) {
        selectedId = [...hits][0];
        isPoked = false;
      }
      render();
    });
    waitsBtns.set(key, btn);
    waitsRow.appendChild(btn);
  }
  waitsRow.appendChild(el("p", { id: "fa-waits-note", class: "fa-waits-note" }, t.waitsNote));
  controls.appendChild(waitsRow);

  const questSummaryEl = el("div", { class: "fa-quest-summary", hidden: "true" });
  const questTextEl = el("p", { class: "fa-quest-text" });
  const questStepperEl = el("div", { class: "fa-quest-stepper" });
  const questBridgeEl = el("p", { class: "fa-quest-bridge", hidden: "true" });
  questSummaryEl.appendChild(questTextEl);
  questSummaryEl.appendChild(questStepperEl);
  questSummaryEl.appendChild(questBridgeEl);
  controls.appendChild(questSummaryEl);
  rootMount.appendChild(controls);

  // Workbench Grid: Topographic Map + Inspector Drawer
  const workbench = el("div", { class: "fa-workbench" });
  const mapCard = el("div", { class: "fa-map-card" });
  const mapBar = el("div", { class: "fa-map-bar" });
  const countEl = el("span", { id: "fa-visible-count", role: "status", "aria-live": "polite" });
  const legendEl = el("div", { class: "fa-legend-pills" });
  const edgeKeyBtns = new Map();
  for (const eType of VALID_EDGE_TYPES) {
    const keyBtn = el("button", {
      type: "button",
      class: "fa-key-btn",
      "data-edge-filter": eType,
      "aria-pressed": "false",
    });
    keyBtn.appendChild(buildEdgeKeySwatchSvg(eType));
    keyBtn.appendChild(el("span", {}, t.edgeKeyShort[eType]));
    keyBtn.addEventListener("click", () => {
      activeEdgeType = activeEdgeType === eType ? null : eType;
      render();
    });
    edgeKeyBtns.set(eType, keyBtn);
    legendEl.appendChild(keyBtn);
  }
  legendEl.appendChild(el("span", { class: "fa-legend-sep", "aria-hidden": "true" }));
  for (const origKey of ["ai_verifier_frontier", "human_landmark", "open_quest"]) {
    const item = el("span", { class: "fa-legend-item" });
    item.appendChild(buildShapeSwatchSvg(origKey, "fa-key-shape-svg"));
    item.appendChild(el("span", {}, t.shapeKey[origKey]));
    legendEl.appendChild(item);
  }
  mapBar.appendChild(countEl);
  mapBar.appendChild(legendEl);
  const actionsWrap = el("div", { class: "fa-map-actions" });
  const copyLinkBtn = el("button", {
    type: "button",
    id: "fa-copy-link",
    class: "fa-btn fa-btn-compact",
  }, t.copyLink);
  copyLinkBtn.addEventListener("click", async () => {
    try {
      if (navigator.clipboard && navigator.clipboard.writeText) {
        await navigator.clipboard.writeText(window.location.href);
        copyLinkBtn.textContent = t.linkCopied;
        setTimeout(() => { copyLinkBtn.textContent = t.copyLink; }, 1400);
      }
    } catch {
      // Ignore clipboard errors in restricted frames
    }
  });
  const expandBtn = el("button", {
    type: "button",
    id: "fa-expand-toggle",
    class: "fa-btn fa-btn-compact fa-expand-btn",
    "aria-pressed": "false",
  }, t.expandMap);
  const motionBtn = el("button", {
    type: "button",
    id: "fa-motion-toggle",
    class: "fa-btn fa-btn-compact",
    "data-svg-target": "fa-atlas-svg",
    "aria-pressed": "false",
  }, t.pauseMotion);
  expandBtn.addEventListener("click", () => {
    isFullWidth = !isFullWidth;
    workbench.classList.toggle("is-map-fullwidth", isFullWidth);
    expandBtn.setAttribute("aria-pressed", isFullWidth ? "true" : "false");
    expandBtn.textContent = isFullWidth ? t.splitView : t.expandMap;
    liveAnnouncerEl.textContent = t.layoutChangedAnnouncement(isFullWidth);
  });
  actionsWrap.appendChild(copyLinkBtn);
  actionsWrap.appendChild(expandBtn);
  actionsWrap.appendChild(motionBtn);
  mapBar.appendChild(actionsWrap);
  mapCard.appendChild(mapBar);

  // SVG Canvas
  const svg = svgEl("svg", {
    id: "fa-atlas-svg",
    class: "fa-svg",
    viewBox: "0 0 960 880",
    role: "region",
    "aria-label": t.svgAriaTerritories,
  });

  if (isFrozenTime) {
    svg.classList.add("is-svg-paused");
  }

  motionBtn.addEventListener("click", () => {
    isPaused = !isPaused;
    svg.classList.toggle("is-svg-paused", isPaused);
    motionBtn.setAttribute("aria-pressed", isPaused ? "true" : "false");
    motionBtn.textContent = isPaused ? t.resumeMotion : t.pauseMotion;
    if (isPaused && typeof document.getAnimations === "function") {
      for (const anim of document.getAnimations()) {
        if (anim.effect && anim.effect.target && svg.contains(anim.effect.target)) {
          try { anim.cancel(); } catch { /* ignore */ }
        }
      }
    }
  });

  if (reducedMotionQuery && typeof reducedMotionQuery.addEventListener === "function") {
    reducedMotionQuery.addEventListener("change", (ev) => {
      prefersReduced = ev.matches;
      if (prefersReduced && typeof document.getAnimations === "function") {
        for (const anim of document.getAnimations()) {
          if (anim.effect && anim.effect.target && svg.contains(anim.effect.target)) {
            try { anim.cancel(); } catch { /* ignore */ }
          }
        }
      }
    });
  }

  const defs = svgEl("defs");
  appendAtlasDefs(defs, data.territories);
  svg.appendChild(defs);

  // Engraved Swiss Folio Plate Chrome (neatline, stipple grid, coordinates, compass rose)
  svg.appendChild(buildPlateChrome());

  // Layer A: Clean-room MSC2020 / PhySH Field Territories
  const territoriesLayer = svgEl("g", { id: "fa-layer-territories", class: "fa-bg-layer is-layer-active" });
  for (const terr of data.territories) {
    const tg = svgEl("g", { class: `fa-territory-group fa-tone-${terr.tone}`, "data-territory-id": terr.id });
    tg.appendChild(svgEl("rect", {
      x: terr.x, y: terr.y, width: terr.w, height: terr.h, rx: 3,
      fill: `url(#fa-grad-${terr.tone})`,
      class: "fa-territory-card",
    }));
    // Delicate L-bracket inner corner marks
    const bx0 = terr.x + 6;
    const by0 = terr.y + 6;
    const bx1 = terr.x + terr.w - 6;
    const by1 = terr.y + terr.h - 6;
    tg.appendChild(svgEl("path", {
      d: `M ${bx0} ${by0 + 10} V ${by0} H ${bx0 + 10} M ${bx1 - 10} ${by0} H ${bx1} V ${by0 + 10} M ${bx0} ${by1 - 10} V ${by1} H ${bx0 + 10} M ${bx1 - 10} ${by1} H ${bx1} V ${by1 - 10}`,
      class: "fa-territory-bracket",
    }));
    // Header divider hairline
    tg.appendChild(svgEl("line", {
      x1: terr.x + 14, y1: terr.y + 52,
      x2: terr.x + terr.w - 14, y2: terr.y + 52,
      class: "fa-territory-rule",
    }));
    tg.appendChild(svgEl("text", { x: terr.x + 15, y: terr.y + 27, class: "fa-territory-title" }, isEs ? terr.title_es : terr.title_en));
    tg.appendChild(svgEl("text", { x: terr.x + 15, y: terr.y + 43, class: "fa-territory-msc" }, terr.msc_tag));
    const useEl = svgEl("use", {
      href: `#${terr.glyph}`,
      x: terr.x + terr.w - 54,
      y: terr.y + 7,
      width: 42,
      height: 42,
      class: "fa-territory-glyph",
      "aria-hidden": "true",
    });
    tg.appendChild(useEl);
    territoriesLayer.appendChild(tg);
  }
  svg.appendChild(territoriesLayer);

  // Layer B: Discovery x Applications Plane
  const quadrantLayer = svgEl("g", { id: "fa-layer-quadrant", class: "fa-bg-layer is-layer-hidden" });
  quadrantLayer.appendChild(svgEl("rect", { x: 46, y: 24, width: 442, height: 302, rx: 3, class: "fa-quad-card fa-quad-pure" }));
  quadrantLayer.appendChild(svgEl("rect", { x: 496, y: 24, width: 442, height: 302, rx: 3, class: "fa-quad-card fa-quad-frontier" }));
  quadrantLayer.appendChild(svgEl("rect", { x: 46, y: 334, width: 442, height: 352, rx: 3, class: "fa-quad-card fa-quad-formal" }));
  quadrantLayer.appendChild(svgEl("rect", { x: 496, y: 334, width: 442, height: 352, rx: 3, class: "fa-quad-card fa-quad-applied" }));

  quadrantLayer.appendChild(svgEl("path", { d: "M 492 20 V 690 M 42 330 H 942", class: "fa-quad-crosshair" }));
  quadrantLayer.appendChild(svgEl("circle", { cx: 492, cy: 330, r: 16, class: "fa-quad-reticle" }));
  quadrantLayer.appendChild(svgEl("circle", { cx: 492, cy: 330, r: 34, class: "fa-quad-reticle" }));
  for (let tx = 132; tx <= 852; tx += 90) {
    quadrantLayer.appendChild(svgEl("line", { x1: tx, y1: 326, x2: tx, y2: 334, class: "fa-quad-tick" }));
  }
  for (let ty = 90; ty <= 650; ty += 80) {
    quadrantLayer.appendChild(svgEl("line", { x1: 488, y1: ty, x2: 496, y2: ty, class: "fa-quad-tick" }));
  }
  quadrantLayer.appendChild(svgEl("text", { x: 60, y: 46, class: "fa-quad-title" }, t.quadrants.pure));
  quadrantLayer.appendChild(svgEl("text", { x: 510, y: 46, class: "fa-quad-title" }, t.quadrants.frontier));
  quadrantLayer.appendChild(svgEl("text", { x: 60, y: 356, class: "fa-quad-title" }, t.quadrants.formal));
  quadrantLayer.appendChild(svgEl("text", { x: 510, y: 356, class: "fa-quad-title" }, t.quadrants.applied));
  quadrantLayer.appendChild(svgEl("text", { x: 492, y: 706, "text-anchor": "middle", class: "fa-quad-axis-label" }, t.quadrants.axisX));
  quadrantLayer.appendChild(svgEl("text", { x: 26, y: 330, "text-anchor": "middle", transform: "rotate(-90 26 330)", class: "fa-quad-axis-label" }, t.quadrants.axisY));
  svg.appendChild(quadrantLayer);

  // Layer C: Elevation bands (Ridge y=18..212, Mid-Slope y=224..432, Fog y=444..708) with nested hypsometric contours
  const elevationLayer = svgEl("g", { id: "fa-layer-elevation", class: "fa-bg-layer is-layer-hidden" });
  elevationLayer.appendChild(svgEl("rect", { x: 22, y: 18, width: 918, height: 194, rx: 3, class: "fa-zone-proved" }));
  elevationLayer.appendChild(svgEl("rect", { x: 22, y: 224, width: 918, height: 208, rx: 3, class: "fa-zone-bound" }));
  elevationLayer.appendChild(svgEl("rect", { x: 22, y: 444, width: 918, height: 264, rx: 3, class: "fa-zone-fog" }));

  // Nested organic contour isolines (pure framing, explicitly non-metric)
  const contourPaths = [
    ["M 22 184 Q 210 156 420 182 T 940 168", "fa-topo-contour"],
    ["M 22 198 Q 270 176 490 202 T 940 192", "fa-topo-contour fa-topo-contour-strong"],
    ["M 22 218 Q 300 206 520 222 T 940 216", "fa-contour-line"],
    ["M 22 246 Q 230 268 480 244 T 940 258", "fa-topo-contour"],
    ["M 22 396 Q 280 422 510 398 T 940 412", "fa-topo-contour"],
    ["M 22 418 Q 250 434 520 414 T 940 426", "fa-topo-contour fa-topo-contour-strong"],
    ["M 22 438 Q 260 450 540 432 T 940 438", "fa-contour-line"],
    ["M 22 478 Q 290 462 560 486 T 940 470", "fa-topo-contour"],
    ["M 22 572 Q 310 598 590 568 T 940 584", "fa-topo-contour"],
    ["M 22 642 Q 260 666 520 638 T 940 656", "fa-topo-contour"],
  ];
  for (const [d, cls] of contourPaths) {
    elevationLayer.appendChild(svgEl("path", { d, class: cls }));
  }
  // Left-edge vertical survey ruler with benchmark triangles (▲)
  elevationLayer.appendChild(svgEl("line", { x1: 15, y1: 28, x2: 15, y2: 698, class: "fa-elev-ruler" }));
  for (const ty of [112, 326, 572]) {
    elevationLayer.appendChild(svgEl("polygon", { points: `15,${ty - 4} 19,${ty + 3} 11,${ty + 3}`, class: "fa-elev-tri" }));
  }
  elevationLayer.appendChild(svgEl("text", { x: 34, y: 38, class: "fa-zone-label" }, t.zones.ridge));
  elevationLayer.appendChild(svgEl("text", { x: 34, y: 244, class: "fa-zone-label" }, t.zones.slope));
  elevationLayer.appendChild(svgEl("text", { x: 34, y: 464, class: "fa-zone-label" }, t.zones.fog));
  svg.appendChild(elevationLayer);

  const edgeLayer = svgEl("g", { class: "fa-edges-layer" });
  const nodeLayer = svgEl("g", { class: "fa-nodes-layer" });
  svg.appendChild(edgeLayer);
  svg.appendChild(nodeLayer);

  // Single reused SVG edge tooltip (zero .style.*, positioned via transform)
  const tooltipEl = svgEl("g", { id: "fa-edge-tooltip", class: "fa-tooltip is-hidden", "pointer-events": "none" });
  const tooltipBg = svgEl("rect", { x: 0, y: 0, width: 224, height: 50, rx: 3, class: "fa-tooltip-bg" });
  const tooltipHead = svgEl("text", { x: 9, y: 15, class: "fa-tooltip-head" });
  const tooltipLine1 = svgEl("text", { x: 9, y: 30, class: "fa-tooltip-body" });
  const tooltipLine2 = svgEl("text", { x: 9, y: 42, class: "fa-tooltip-body" });
  tooltipEl.appendChild(tooltipBg);
  tooltipEl.appendChild(tooltipHead);
  tooltipEl.appendChild(tooltipLine1);
  tooltipEl.appendChild(tooltipLine2);
  svg.appendChild(tooltipEl);

  const showEdgeTooltip = (edge, srcPos, dstPos) => {
    const srcNode = nodeById.get(edge.from);
    const dstNode = nodeById.get(edge.to);
    if (!srcNode || !dstNode) return;
    tooltipHead.textContent = `${srcNode.code} → ${dstNode.code} · ${t.edgeTypes[edge.edge_type]}`;
    const note = isEs ? edge.note_es : edge.note_en;
    const lines = wrapSvgText(note, 38, 2);
    tooltipLine1.textContent = lines[0] || "";
    tooltipLine2.textContent = lines[1] || "";
    const boxH = lines.length > 1 ? 50 : 37;
    tooltipBg.setAttribute("height", String(boxH));
    const mx = (srcPos.x + dstPos.x) / 2;
    const my = (srcPos.y + dstPos.y) / 2;
    const tx = Math.max(16, Math.min(944 - 224, Math.round(mx - 112)));
    const ty = my > 90 ? Math.max(16, Math.round(my - boxH - 12)) : Math.min(704 - boxH, Math.round(my + 16));
    tooltipEl.setAttribute("transform", `translate(${tx}, ${ty})`);
    tooltipEl.classList.remove("is-hidden");
  };
  const hideEdgeTooltip = () => tooltipEl.classList.add("is-hidden");

  // Precompute 1-hop adjacency for instant neighborhood hover preview
  const neighborsByNode = new Map();
  for (const n of data.nodes) neighborsByNode.set(n.id, new Set());
  for (const e of data.edges) {
    neighborsByNode.get(e.from)?.add(e.to);
    neighborsByNode.get(e.to)?.add(e.from);
  }

  let hoveredNodeId = null;
  const applyHoverPreview = (nid) => {
    hoveredNodeId = nid;
    if (!nid) {
      svg.classList.remove("is-hover-dim");
      for (const g of nodeEls.values()) {
        g.classList.remove("is-hover-focus");
        g.classList.remove("is-neighbor");
      }
      for (const entry of edgeEls.values()) {
        entry.el.classList.remove("is-hover-edge");
      }
      return;
    }
    const nbrs = neighborsByNode.get(nid) || new Set();
    svg.classList.add("is-hover-dim");
    for (const [id, g] of nodeEls.entries()) {
      g.classList.toggle("is-hover-focus", id === nid);
      g.classList.toggle("is-neighbor", nbrs.has(id));
    }
    for (const entry of edgeEls.values()) {
      const touches = entry.edge.from === nid || entry.edge.to === nid;
      entry.el.classList.toggle("is-hover-edge", touches);
    }
  };

  const edgeEls = new Map();
  data.edges.forEach((edge, idx) => {
    const src = getNodePosition(nodeById.get(edge.from), viewMode);
    const dst = getNodePosition(nodeById.get(edge.to), viewMode);
    const dStr = trimmedEdgePathD(src, dst, idx);
    const srcNode = nodeById.get(edge.from);
    const dstNode = nodeById.get(edge.to);
    const edgeAria = srcNode && dstNode ? `${srcNode.code} ${t.edgeTypes[edge.edge_type]} ${dstNode.code}` : edge.id;
    const hit = svgEl("path", {
      d: dStr,
      class: "fa-edge-hit",
      tabindex: "0",
      role: "button",
      "aria-label": edgeAria,
      "data-edge-hit": edge.id,
    });
    const p = svgEl("path", {
      d: dStr,
      class: edgeClass(edge.edge_type),
      "vector-effect": "non-scaling-stroke",
      "data-edge-id": edge.id,
      "marker-end": edgeMarkerUrl(edge.edge_type),
    });
    const flow = svgEl("path", {
      d: dStr,
      class: "fa-quest-flow",
      "vector-effect": "non-scaling-stroke",
    });
    const onEdgeShow = () => {
      const curSrc = nodePosCache.get(edge.from) || getNodePosition(nodeById.get(edge.from), viewMode);
      const curDst = nodePosCache.get(edge.to) || getNodePosition(nodeById.get(edge.to), viewMode);
      p.classList.add("is-hover-edge");
      showEdgeTooltip(edge, curSrc, curDst);
    };
    const onEdgeHide = () => {
      p.classList.remove("is-hover-edge");
      hideEdgeTooltip();
    };
    const onEdgeJump = (focusTitle = false) => {
      selectedId = edge.to;
      isPoked = false;
      hideEdgeTooltip();
      render(focusTitle ? "fa-insp-title" : null);
    };
    hit.addEventListener("pointerenter", onEdgeShow);
    hit.addEventListener("pointerleave", onEdgeHide);
    hit.addEventListener("focus", onEdgeShow);
    hit.addEventListener("blur", onEdgeHide);
    hit.addEventListener("click", () => onEdgeJump(false));
    hit.addEventListener("keydown", (ev) => {
      if (ev.key === "Enter" || ev.key === " ") {
        ev.preventDefault();
        onEdgeJump(true);
      } else if (ev.key === "Escape") {
        ev.preventDefault();
        onEdgeHide();
        hit.blur();
      }
    });
    edgeEls.set(edge.id, { el: p, hit, flow, edge, idx });
    edgeLayer.appendChild(hit);
    edgeLayer.appendChild(p);
    edgeLayer.appendChild(flow);
  });

  const nodeEls = new Map();
  const nodeBadges = new Map();
  const nodePosCache = new Map();
  for (const node of data.nodes) {
    const initPos = getNodePosition(node, viewMode);
    nodePosCache.set(node.id, initPos);
    const shortLabel = isEs ? node.short_es : node.short_en;
    const labelText = `${node.code} · ${shortLabel}`;
    const fullTitle = isEs ? node.title_es : node.title_en;
    const g = svgEl("g", {
      class: "fa-node",
      tabindex: "0",
      role: "button",
      "aria-pressed": node.id === selectedId ? "true" : "false",
      "data-node-id": node.id,
      "data-key": node.id,
      transform: `translate(${initPos.x}, ${initPos.y})`,
      "aria-label": `${labelText} — ${fullTitle}`,
    });
    g.appendChild(svgEl("circle", { cx: 0, cy: 0, r: 35, class: "fa-node-hit" }));

    // Razor-sharp double surveyor's reticle for active selection / hover
    const reticle = svgEl("g", { class: "fa-node-reticle", "aria-hidden": "true" });
    reticle.appendChild(svgEl("circle", { cx: 0, cy: 0, r: 19, class: "fa-reticle-ring" }));
    reticle.appendChild(svgEl("path", { d: "M 0 -22.5 V -16 M 0 16 V 22.5 M -22.5 0 H -16 M 16 0 H 22.5", class: "fa-reticle-tick" }));
    g.appendChild(reticle);

    // Checker coverage outer progress arc (r=15.5)
    g.appendChild(svgEl("circle", { cx: 0, cy: 0, r: 15.5, class: "fa-node-cov-track", "aria-hidden": "true" }));
    const covD = coverageArcPath(0, 0, 15.5, node.verifier_gap.checker_coverage);
    if (covD) {
      g.appendChild(svgEl("path", { d: covD, class: "fa-node-cov-arc", "aria-hidden": "true" }));
    }

    // Squeeze caliper ticks ([ ]) on nodes carrying a Squeeze Bar
    if (node.squeeze) {
      g.appendChild(svgEl("path", { d: "M -18 -5 H -21 V 5 H -18 M 18 -5 H 21 V 5 H 18", class: "fa-squeeze-tick", "aria-hidden": "true" }));
    }

    // Origin silhouette + Standing engraving treatment
    g.appendChild(buildOriginShapeEl(node.origin, `fa-node-shape ${stateDotClass(node.epistemic_state)}`, 11.2));
    if (node.epistemic_state === "CONJECTURE_PROPOSED") {
      g.appendChild(svgEl("circle", { cx: 0, cy: 0, r: 2.6, class: "fa-node-inner-dot", "aria-hidden": "true" }));
    } else if (node.epistemic_state === "OPEN_FRONTIER") {
      g.appendChild(svgEl("path", { d: "M -4 0 H 4 M 0 -4 V 4", class: "fa-node-inner-cross", "aria-hidden": "true" }));
    }

    // Quest expedition numbered waypoint badge (hidden until quest active)
    const qBadge = svgEl("g", { class: "fa-quest-badge", transform: "translate(-15, -14)", "aria-hidden": "true" });
    qBadge.appendChild(svgEl("circle", { cx: 0, cy: 0, r: 7.2, class: "fa-quest-badge-bg" }));
    const qNum = svgEl("text", { x: 0, y: 3, "text-anchor": "middle", class: "fa-quest-badge-num" }, "");
    qBadge.appendChild(qNum);
    g.appendChild(qBadge);
    nodeBadges.set(node.id, { el: qBadge, num: qNum });

    // Museum callout plaque with bold mono code + medium short name
    const approxW = Math.max(76, labelText.length * 6.5 + 14);
    g.appendChild(svgEl("rect", {
      x: Math.round(-approxW / 2),
      y: 16,
      width: Math.round(approxW),
      height: 18,
      rx: 2,
      class: "fa-node-label-bg",
    }));
    const textEl = svgEl("text", {
      x: 0,
      y: 28.5,
      "text-anchor": "middle",
      class: "fa-node-badge",
    });
    textEl.appendChild(svgEl("tspan", { class: "fa-node-code" }, node.code));
    textEl.appendChild(svgEl("tspan", { class: "fa-node-sep" }, " · "));
    textEl.appendChild(svgEl("tspan", { class: "fa-node-name" }, shortLabel));
    g.appendChild(textEl);

    const selectNode = () => {
      selectedId = node.id;
      isPoked = false;
      render();
    };
    g.addEventListener("pointerenter", () => applyHoverPreview(node.id));
    g.addEventListener("pointerleave", () => applyHoverPreview(null));
    g.addEventListener("focus", () => applyHoverPreview(node.id));
    g.addEventListener("blur", () => { if (hoveredNodeId === node.id) applyHoverPreview(null); });
    g.addEventListener("click", selectNode);
    g.addEventListener("keydown", (ev) => {
      if (ev.key === "Enter" || ev.key === " ") {
        ev.preventDefault();
        selectNode();
        return;
      }
      if (ev.key === "Home") {
        ev.preventDefault();
        selectedId = defaultId;
        isPoked = false;
        render();
        nodeEls.get(defaultId)?.focus();
        return;
      }
      if (ev.key === "Escape") {
        ev.preventDefault();
        activeEdgeType = null;
        applyHoverPreview(null);
        hideEdgeTooltip();
        render();
        return;
      }
      const dirVec =
        ev.key === "ArrowRight" ? [1, 0] :
        ev.key === "ArrowLeft" ? [-1, 0] :
        ev.key === "ArrowDown" ? [0, 1] :
        ev.key === "ArrowUp" ? [0, -1] : null;
      if (!dirVec) return;
      ev.preventDefault();
      const curPos = nodePosCache.get(node.id) || getNodePosition(node, viewMode);
      let bestId = null;
      let bestScore = Infinity;
      for (const [candId, candPos] of nodePosCache.entries()) {
        if (candId === node.id) continue;
        const dx = candPos.x - curPos.x;
        const dy = candPos.y - curPos.y;
        const proj = dx * dirVec[0] + dy * dirVec[1];
        if (proj <= 8) continue;
        const perp = Math.abs(-dx * dirVec[1] + dy * dirVec[0]);
        const score = proj + perp * 2.2;
        if (score < bestScore) {
          bestScore = score;
          bestId = candId;
        }
      }
      if (bestId) {
        selectedId = bestId;
        isPoked = false;
        render();
        nodeEls.get(bestId)?.focus();
      }
    });
    nodeEls.set(node.id, g);
    nodeLayer.appendChild(g);
  }

  mapCard.appendChild(svg);
  workbench.appendChild(mapCard);

  // Inspector Drawer
  const liveAnnouncerEl = el("p", {
    id: "fa-live-announcer",
    class: "fa-sr-only",
    role: "status",
    "aria-live": "polite",
    "aria-atomic": "true",
  });
  let lastAnnouncedNode = selectedId;
  let lastAnnouncedPoke = isPoked;

  const inspector = el("aside", { class: "fa-inspector", id: "fa-inspector" });
  workbench.appendChild(inspector);
  rootMount.appendChild(liveAnnouncerEl);
  rootMount.appendChild(workbench);

  function renderInspector(qState, focusTargetId = null) {
    clearNode(inspector);
    const node = nodeById.get(selectedId) || data.nodes[0];

    const badges = el("div", { class: "fa-insp-badges" });
    const stateLabel = Object.hasOwn(t.states, node.epistemic_state) ? t.states[node.epistemic_state] : node.epistemic_state;
    const originLabel = Object.hasOwn(t.origins, node.origin) ? t.origins[node.origin] : "";
    const terrObj = data.territories.find((tr) => tr.id === node.territory);
    badges.appendChild(el("span", { class: statePillClass(node.epistemic_state) }, stateLabel));
    if (originLabel) badges.appendChild(el("span", { class: "fa-pill" }, originLabel));
    if (terrObj) badges.appendChild(el("span", { class: "fa-pill fa-pill-terr", title: isEs ? terrObj.title_es : terrObj.title_en }, terrObj.msc_tag));
    for (const rep of node.representations) {
      badges.appendChild(el("span", { class: "fa-pill" }, rep));
    }
    inspector.appendChild(badges);

    inspector.appendChild(el("h3", { id: "fa-insp-title", class: "fa-insp-title", tabindex: "-1" }, `${node.code} · ${isEs ? node.title_es : node.title_en}`));
    inspector.appendChild(el("p", { class: "fa-insp-summary" }, isEs ? node.summary_es : node.summary_en));

    const linksRow = el("div", { class: "fa-insp-links" });
    linksRow.appendChild(el("a", { class: "fa-primary-link", href: safeHref(relRes, node.href) }, t.openFolio));
    if (node.primary_doi && VALID_DOI_RE.test(String(node.primary_doi))) {
      linksRow.appendChild(el("a", {
        class: "tp-cite-link",
        href: `https://doi.org/${node.primary_doi}`,
        target: "_blank",
        rel: "noopener noreferrer",
      }, `DOI ${node.primary_doi}`));
    } else if (node.source_ref) {
      linksRow.appendChild(el("span", { class: "fa-receipt-stamp" }, node.source_ref));
    }
    inspector.appendChild(linksRow);

    if (node.waits_on) {
      const waitBox = el("div", { class: "fa-box fa-waits-box" });
      waitBox.appendChild(el("h4", { class: "fa-box-title" }, `${t.waitsLabel}: ${t.waits[node.waits_on]}`));
      waitBox.appendChild(el("p", { class: "fa-box-note" }, isEs ? node.barrier_es : node.barrier_en));
      inspector.appendChild(waitBox);
    }

    // Verifier Gap Gauge
    const vgBox = el("div", { class: "fa-box" });
    vgBox.appendChild(el("h4", { class: "fa-box-title" }, t.verifierGapTitle));
    vgBox.appendChild(buildVerifierGaugeSvg(node, t));
    vgBox.appendChild(el("p", { class: "fa-box-note" }, isEs ? node.verifier_gap.note_es : node.verifier_gap.note_en));
    inspector.appendChild(vgBox);

    // Mini Squeeze Bar (if present)
    if (node.squeeze) {
      const sqBox = el("div", { class: "fa-box" });
      const sqUnit = isEs && Object.hasOwn(t.squeezeUnits, node.squeeze.unit) ? t.squeezeUnits[node.squeeze.unit] : node.squeeze.unit;
      sqBox.appendChild(el("h4", { class: "fa-box-title" }, `${t.squeezeTitle} (${sqUnit})`));
      sqBox.appendChild(buildSqueezeSvg(node.squeeze, isEs));
      sqBox.appendChild(el("p", { class: "fa-box-note" }, isEs ? node.squeeze.note_es : node.squeeze.note_en));
      inspector.appendChild(sqBox);
    }

    // 1-Click Boundary Poke
    const pokeBox = el("div", { class: "fa-box" });
    pokeBox.appendChild(el("h4", { class: "fa-box-title" }, t.boundaryPokeTitle));
    const pokeBtn = el("button", {
      type: "button",
      id: "fa-poke-toggle",
      class: "fa-btn fa-poke-btn",
      "aria-pressed": isPoked ? "true" : "false",
    });
    const pokeInfo = evaluateBoundaryPoke(node, isPoked, lang);
    pokeBtn.appendChild(el("span", {}, `${isPoked ? t.pokeActive : t.pokeIdle}: ${pokeInfo.title}`));
    pokeBtn.appendChild(el("span", {}, isPoked ? "!" : "→"));
    pokeBtn.addEventListener("click", () => {
      isPoked = !isPoked;
      lastAnnouncedNode = node.id;
      lastAnnouncedPoke = isPoked;
      liveAnnouncerEl.textContent = t.pokedAnnouncement(node.code, isPoked);
      renderInspector(qState, "fa-poke-toggle");
    });
    pokeBox.appendChild(pokeBtn);

    const pokePanel = el("div", { class: isPoked ? "fa-poke-panel is-caught" : "fa-poke-panel" });
    const pokeLead = el("strong", {}, isPoked ? `${t.verifierCatchesLabel} ` : `${t.shallowLabel} `);
    pokePanel.appendChild(pokeLead);
    pokePanel.appendChild(el("span", {}, pokeInfo.body));

    const cliHead = el("div", { class: "fa-cli-head" });
    cliHead.appendChild(el("p", { class: "fa-cli-hint" }, t.cliHint));
    const copyBtn = el("button", { type: "button", class: "fa-btn fa-btn-compact" }, t.copyCli);
    copyBtn.addEventListener("click", async () => {
      try {
        if (navigator.clipboard && navigator.clipboard.writeText) {
          await navigator.clipboard.writeText(pokeInfo.cliCommand);
          copyBtn.textContent = t.copied;
          setTimeout(() => { copyBtn.textContent = t.copyCli; }, 1400);
        }
      } catch {
        // Ignore clipboard errors in restricted frames
      }
    });
    cliHead.appendChild(copyBtn);
    pokePanel.appendChild(cliHead);
    const cliRow = el("div", { class: "fa-cli-row" });
    cliRow.appendChild(el("code", {}, pokeInfo.cliCommand));
    pokePanel.appendChild(cliRow);
    pokeBox.appendChild(pokePanel);
    inspector.appendChild(pokeBox);

    // Connected Typed Edges
    const connBox = el("div", { class: "fa-box" });
    connBox.appendChild(el("h4", { class: "fa-box-title" }, t.connectionsTitle));
    const connected = data.edges.filter((e) => e.from === node.id || e.to === node.id);
    if (!connected.length) {
      connBox.appendChild(el("p", { class: "fa-box-note" }, t.noConnections));
    } else {
      const ul = el("ul", { class: "fa-edge-list" });
      for (const edge of connected) {
        const otherId = edge.from === node.id ? edge.to : edge.from;
        const other = nodeById.get(otherId);
        const dir = edge.from === node.id ? "→" : "←";
        const li = el("li");
        const btn = el("button", { type: "button", class: "fa-edge-jump" });
        btn.appendChild(el("strong", {}, `${t.edgeTypes[edge.edge_type]} ${dir} ${other.code} `));
        btn.appendChild(el("span", {}, `(${isEs ? other.short_es : other.short_en}): ${isEs ? edge.note_es : edge.note_en}`));
        btn.addEventListener("click", () => {
          selectedId = other.id;
          isPoked = false;
          render("fa-insp-title");
        });
        li.appendChild(btn);
        ul.appendChild(li);
      }
      connBox.appendChild(ul);
    }
    inspector.appendChild(connBox);

    // Dead-End / Failure Drawer + Checks
    const failDetails = el("details", { class: "fa-failures-details" });
    failDetails.appendChild(el("summary", {}, node.waits_on ? t.failuresTitleShort : t.failuresTitle));
    if (!node.waits_on && (node.barrier_en || node.barrier_es)) {
      failDetails.appendChild(el("p", { class: "fa-box-note" }, isEs ? node.barrier_es : node.barrier_en));
    }
    const fList = el("ul", { class: "fa-failures-list" });
    for (const f of node.failures || []) {
      const li = el("li");
      li.appendChild(el("strong", {}, `${isEs ? f.label_es : f.label_en}: `));
      li.appendChild(el("span", {}, isEs ? f.detail_es : f.detail_en));
      fList.appendChild(li);
    }
    failDetails.appendChild(fList);

    const cTitle = el("p", { class: "fa-box-title" }, t.checksTitle);
    failDetails.appendChild(cTitle);
    const cList = el("ul", { class: "fa-failures-list" });
    for (const c of node.checks || []) {
      cList.appendChild(el("li", {}, `${c.type}: ${c.ref}`));
    }
    failDetails.appendChild(cList);
    inspector.appendChild(failDetails);
    if (focusTargetId) {
      const targetEl = inspector.querySelector(`#${focusTargetId}`);
      if (targetEl && typeof targetEl.focus === "function") targetEl.focus();
    }
  }

  function syncUrlState() {
    if (typeof window === "undefined" || !window.history || typeof window.history.replaceState !== "function") return;
    const params = new URLSearchParams(window.location.search);
    if (viewMode === "territories") params.delete("view");
    else params.set("view", viewMode);
    if (activeQuest === "all") params.delete("quest");
    else params.set("quest", activeQuest);
    if (selectedId === defaultId) params.delete("node");
    else params.set("node", selectedId);
    if (!activeEdgeType) params.delete("edge");
    else params.set("edge", activeEdgeType);
    if (activeWaits === "all") params.delete("waits");
    else params.set("waits", activeWaits);
    const qs = params.toString();
    const target = `${window.location.pathname}${qs ? `?${qs}` : ""}${window.location.hash}`;
    const current = `${window.location.pathname}${window.location.search}${window.location.hash}`;
    if (target !== current) {
      try { window.history.replaceState(null, "", target); } catch { /* ignore in sandboxed frames */ }
    }
  }

  function render(focusTargetId = null) {
    const qState = computeQuestState(data.quests, activeQuest);
    const matched = filterNodes(data.nodes, {
      origin: activeOrigin,
      state: activeState,
      waits: activeWaits,
      questNodeIds: qState.nodeIds,
    });

    for (const [modeKey, btn] of viewBtns.entries()) {
      btn.setAttribute("aria-pressed", modeKey === viewMode ? "true" : "false");
    }
    const modeChanged = viewMode !== lastViewMode;
    lastViewMode = viewMode;
    const isTerr = viewMode === "territories";
    const isQuad = viewMode === "quadrant";
    const isElev = viewMode === "elevation";
    territoriesLayer.classList.toggle("is-layer-active", isTerr);
    territoriesLayer.classList.toggle("is-layer-hidden", !isTerr);
    quadrantLayer.classList.toggle("is-layer-active", isQuad);
    quadrantLayer.classList.toggle("is-layer-hidden", !isQuad);
    elevationLayer.classList.toggle("is-layer-active", isElev);
    elevationLayer.classList.toggle("is-layer-hidden", !isElev);
    svg.setAttribute("aria-label", isTerr ? t.svgAriaTerritories : (isQuad ? t.svgAriaQuadrant : t.svgAriaElevation));

    for (const [id, btn] of questBtns.entries()) {
      btn.setAttribute("aria-pressed", id === activeQuest ? "true" : "false");
    }
    for (const [key, btn] of originBtns.entries()) {
      btn.setAttribute("aria-pressed", key === activeOrigin ? "true" : "false");
    }
    for (const [key, btn] of stateBtns.entries()) {
      btn.setAttribute("aria-pressed", key === activeState ? "true" : "false");
    }
    for (const [key, btn] of waitsBtns.entries()) {
      btn.setAttribute("aria-pressed", key === activeWaits ? "true" : "false");
    }
    for (const [eType, btn] of edgeKeyBtns.entries()) {
      btn.setAttribute("aria-pressed", eType === activeEdgeType ? "true" : "false");
    }

    const colophonEl = svg.querySelector("#fa-plate-colophon");
    if (colophonEl) {
      const modeTag = isTerr
        ? (isEs ? "TERRITORIOS" : "TERRITORIES")
        : (isQuad ? (isEs ? "CUADRANTE" : "QUADRANT") : (isEs ? "ELEVACIÓN" : "ELEVATION"));
      const edgeTag = activeEdgeType ? ` · ${t.edgeKeyShort[activeEdgeType].toUpperCase()}` : "";
      colophonEl.textContent = `${modeTag} · ${matched.size}/${data.nodes.length}${edgeTag}`;
    }

    if (qState.quest) {
      questSummaryEl.hidden = false;
      questTextEl.textContent = isEs ? qState.quest.summary_es : qState.quest.summary_en;
      clearNode(questStepperEl);
      const steps = qState.quest.node_ids || [];
      const curIdx = Math.max(0, steps.indexOf(selectedId));
      const prevBtn = el("button", { type: "button", class: "fa-btn fa-btn-compact", "aria-label": t.prevStep }, t.prevStep);
      prevBtn.addEventListener("click", () => {
        if (!steps.length) return;
        selectedId = steps[(curIdx - 1 + steps.length) % steps.length];
        isPoked = false;
        render();
      });
      questStepperEl.appendChild(prevBtn);
      steps.forEach((stepNid, sIdx) => {
        const stepNode = nodeById.get(stepNid);
        const pip = el("button", {
          type: "button",
          class: "fa-btn fa-step-pip",
          "aria-pressed": stepNid === selectedId ? "true" : "false",
          "aria-label": stepNode ? `${sIdx + 1}: ${stepNode.code}` : String(sIdx + 1),
          title: stepNode ? `${stepNode.code} · ${isEs ? stepNode.short_es : stepNode.short_en}` : String(sIdx + 1),
        }, String(sIdx + 1));
        pip.addEventListener("click", () => {
          selectedId = stepNid;
          isPoked = false;
          render();
        });
        questStepperEl.appendChild(pip);
      });
      const nextBtn = el("button", { type: "button", class: "fa-btn fa-btn-compact", "aria-label": t.nextStep }, t.nextStep);
      nextBtn.addEventListener("click", () => {
        if (!steps.length) return;
        selectedId = steps[(curIdx + 1) % steps.length];
        isPoked = false;
        render();
      });
      questStepperEl.appendChild(nextBtn);
      // Guided Quest Narrative: show typed link connecting current step to next stop
      const curStepId = steps[curIdx];
      const nextStepId = curIdx + 1 < steps.length ? steps[curIdx + 1] : null;
      clearNode(questBridgeEl);
      questBridgeEl.hidden = false;
      if (nextStepId) {
        const bridgeEdge = data.edges.find((e) => (e.from === curStepId && e.to === nextStepId) || (e.from === nextStepId && e.to === curStepId));
        const curNode = nodeById.get(curStepId);
        const nextNode = nodeById.get(nextStepId);
        if (bridgeEdge && curNode && nextNode) {
          questBridgeEl.appendChild(el("strong", {}, `${t.stepPrefix(curIdx + 1, steps.length)} · ${curNode.code} → ${nextNode.code} · ${t.edgeTypes[bridgeEdge.edge_type]}: `));
          questBridgeEl.appendChild(el("span", {}, isEs ? bridgeEdge.note_es : bridgeEdge.note_en));
        } else if (curNode && nextNode) {
          questBridgeEl.appendChild(el("strong", {}, `${t.stepPrefix(curIdx + 1, steps.length)} · ${curNode.code} → ${nextNode.code}: `));
          questBridgeEl.appendChild(el("span", {}, isEs ? nextNode.title_es : nextNode.title_en));
        }
      } else {
        questBridgeEl.appendChild(el("strong", {}, `${t.stepPrefix(curIdx + 1, steps.length)}: `));
        questBridgeEl.appendChild(el("span", {}, t.finalStepNote));
      }
    } else {
      questSummaryEl.hidden = true;
      questTextEl.textContent = "";
      clearNode(questStepperEl);
      clearNode(questBridgeEl);
      questBridgeEl.hidden = true;
    }

    countEl.textContent = t.visibleCount(matched.size, data.nodes.length);

    const questOrderMap = new Map();
    if (qState.quest) {
      (qState.quest.node_ids || []).forEach((nid, i) => questOrderMap.set(nid, i + 1));
    }

    for (const [nid, g] of nodeEls.entries()) {
      const node = nodeById.get(nid);
      const nextPos = getNodePosition(node, viewMode);
      const prevPos = nodePosCache.get(nid) || nextPos;
      if (modeChanged && (prevPos.x !== nextPos.x || prevPos.y !== nextPos.y)) {
        g.setAttribute("transform", `translate(${nextPos.x}, ${nextPos.y})`);
        if (canAnimate() && typeof g.animate === "function") {
          try {
            g.animate(
              [
                { transform: `translate(${prevPos.x}px, ${prevPos.y}px)` },
                { transform: `translate(${nextPos.x}px, ${nextPos.y}px)` },
              ],
              { duration: 420, easing: "cubic-bezier(0.22, 1, 0.36, 1)" },
            );
          } catch { /* ignore in non-WAAPI engines */ }
        }
        nodePosCache.set(nid, nextPos);
      }
      const isSel = nid === selectedId;
      g.setAttribute("aria-pressed", isSel ? "true" : "false");
      g.classList.toggle("is-selected", isSel);
      g.classList.toggle("is-dimmed", !matched.has(nid));
      g.classList.toggle("is-quest-node", Boolean(qState.nodeIds && qState.nodeIds.has(nid)));
      const badgeEntry = nodeBadges.get(nid);
      if (badgeEntry) {
        const stepNum = questOrderMap.get(nid);
        badgeEntry.el.classList.toggle("is-visible", Boolean(stepNum));
        badgeEntry.num.textContent = stepNum ? String(stepNum) : "";
      }
    }

    for (const [eid, entry] of edgeEls.entries()) {
      const { el: p, hit, flow, edge, idx } = entry;
      if (modeChanged) {
        const srcPos = nodePosCache.get(edge.from) || getNodePosition(nodeById.get(edge.from), viewMode);
        const dstPos = nodePosCache.get(edge.to) || getNodePosition(nodeById.get(edge.to), viewMode);
        const dStr = trimmedEdgePathD(srcPos, dstPos, idx);
        p.setAttribute("d", dStr);
        hit.setAttribute("d", dStr);
        flow.setAttribute("d", dStr);
        hideEdgeTooltip();
      }
      const inQuest = qState.edgeIds.has(eid);
      const matchesEdgeFilter = !activeEdgeType || edge.edge_type === activeEdgeType;
      const touchesSel = edge.from === selectedId || edge.to === selectedId;
      const bothVisible = matched.has(edge.from) && matched.has(edge.to);
      p.classList.toggle("is-quest", inQuest && matchesEdgeFilter);
      p.classList.toggle("is-connected", Boolean(activeEdgeType ? (edge.edge_type === activeEdgeType && bothVisible) : (!qState.quest && touchesSel)));
      p.classList.toggle("is-dimmed", activeEdgeType ? !matchesEdgeFilter : (qState.quest ? !inQuest : !bothVisible && !touchesSel));
      flow.classList.toggle("is-quest-active", inQuest && matchesEdgeFilter);
    }

    const activeNode = nodeById.get(selectedId) || data.nodes[0];
    if (activeNode && (activeNode.id !== lastAnnouncedNode || isPoked !== lastAnnouncedPoke)) {
      lastAnnouncedNode = activeNode.id;
      lastAnnouncedPoke = isPoked;
      liveAnnouncerEl.textContent = t.selectedAnnouncement(activeNode.code, isEs ? activeNode.title_es : activeNode.title_en);
    }

    if (hasMounted) syncUrlState();
    hasMounted = true;
    renderInspector(qState, focusTargetId);
  }

  stage.addEventListener("keydown", (ev) => {
    if (ev.key !== "Escape") return;
    const hadState = Boolean(activeEdgeType || hoveredNodeId);
    activeEdgeType = null;
    applyHoverPreview(null);
    hideEdgeTooltip();
    if (hadState) render();
  });

  render();
}

function handleBootFailure(doc) {
  const rootMount = doc?.querySelector?.("#fa-app-root");
  if (!rootMount) return;
  const isEs = doc.documentElement?.lang?.startsWith("es");
  clearNode(rootMount);
  rootMount.appendChild(el("p", { class: "fa-error" }, isEs ? I18N.es.loadError : I18N.en.loadError));
}

if (typeof document !== "undefined") {
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", () => {
      initFrontierAtlas(document).catch(() => handleBootFailure(document));
    });
  } else {
    initFrontierAtlas(document).catch(() => handleBootFailure(document));
  }
}
