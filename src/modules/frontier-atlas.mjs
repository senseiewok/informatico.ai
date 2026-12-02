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
    edgeTypes: {
      FORMALIZES: "FORMALIZES",
      REDUCES_TO: "REDUCES TO",
      BOUNDS: "BOUNDS",
      TRANSFERS_METHOD: "TRANSFERS METHOD",
    },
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
    edgeTypes: {
      FORMALIZES: "FORMALIZA",
      REDUCES_TO: "SE REDUCE A",
      BOUNDS: "ACOTA",
      TRANSFERS_METHOD: "TRANSFIERE MÉTODO",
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

export function filterNodes(nodes, { origin = "all", state = "all", questNodeIds = null } = {}) {
  const questSet = questNodeIds ? new Set(questNodeIds) : null;
  const matched = new Set();
  for (const n of nodes) {
    if (origin !== "all" && n.origin !== origin) continue;
    if (state !== "all" && n.epistemic_state !== state) continue;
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

function appendAtlasDefs(defs, territories) {
  const marker = svgEl("marker", {
    id: "fa-arrow",
    viewBox: "0 0 10 10",
    refX: "8",
    refY: "5",
    markerWidth: "6",
    markerHeight: "6",
    orient: "auto-start-reverse",
  });
  marker.appendChild(svgEl("path", { d: "M 0 1 L 10 5 L 0 9 z", fill: "context-stroke" }));
  defs.appendChild(marker);

  const glow = svgEl("filter", {
    id: "fa-focal-glow",
    x: "-35%",
    y: "-35%",
    width: "170%",
    height: "170%",
  });
  glow.appendChild(svgEl("feGaussianBlur", { in: "SourceGraphic", stdDeviation: "2.3", result: "blur" }));
  const merge = svgEl("feMerge");
  merge.appendChild(svgEl("feMergeNode", { in: "blur" }));
  merge.appendChild(svgEl("feMergeNode", { in: "SourceGraphic" }));
  glow.appendChild(merge);
  defs.appendChild(glow);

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
  let viewMode = "territories";
  let lastViewMode = viewMode;
  let activeQuest = "all";
  let activeOrigin = "all";
  let activeState = "all";
  let selectedId = defaultId;
  let isPoked = false;
  let isPaused = false;
  let isFullWidth = false;

  const urlParams = typeof window !== "undefined" ? new URLSearchParams(window.location.search) : null;
  const frozenTimeParam = urlParams ? urlParams.get("t") : null;
  const isFrozenTime = frozenTimeParam !== null && frozenTimeParam !== "" && Number.isFinite(Number(frozenTimeParam));
  if (isFrozenTime && typeof document !== "undefined" && document.documentElement) {
    document.documentElement.classList.add("is-svg-frozen-time");
  }

  const reducedMotionQuery = typeof window !== "undefined" && window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;
  let prefersReduced = Boolean(reducedMotionQuery && reducedMotionQuery.matches);
  const canAnimate = () => !prefersReduced && !isPaused && !isFrozenTime;

  // Controls
  const controls = el("div", { class: "fa-controls" });
  const questRow = el("div", { class: "fa-control-row", role: "group", "aria-label": `${t.viewModeLabel} / ${t.questsLabel}` });
  questRow.appendChild(el("span", { class: "fa-control-label" }, t.viewModeLabel));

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
    questRow.appendChild(btn);
  }

  questRow.appendChild(el("span", { class: "fa-control-label" }, t.questsLabel));

  const questBtns = new Map();
  const makeQuestBtn = (id, label) => {
    const btn = el("button", { type: "button", class: "fa-btn", "data-quest-id": id, "aria-pressed": id === activeQuest ? "true" : "false" }, label);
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
  makeQuestBtn("all", t.allQuests);
  for (const q of data.quests) {
    makeQuestBtn(q.id, isEs ? q.title_es : q.title_en);
  }
  controls.appendChild(questRow);

  const filterRow = el("div", { class: "fa-control-row", role: "group", "aria-label": `${t.originLabel} / ${t.stateLabel}` });
  filterRow.appendChild(el("span", { class: "fa-control-label" }, t.originLabel));
  const originBtns = new Map();
  for (const [origKey, origLabel] of Object.entries(t.origins)) {
    const btn = el("button", { type: "button", class: "fa-btn", "data-origin": origKey, "aria-pressed": origKey === activeOrigin ? "true" : "false" }, origLabel);
    btn.addEventListener("click", () => {
      activeOrigin = origKey;
      render();
    });
    originBtns.set(origKey, btn);
    filterRow.appendChild(btn);
  }

  filterRow.appendChild(el("span", { class: "fa-control-label" }, t.stateLabel));
  const stateBtns = new Map();
  const makeStateBtn = (key, label) => {
    const btn = el("button", { type: "button", class: "fa-btn", "data-state": key, "aria-pressed": key === activeState ? "true" : "false" }, label);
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
    selectedId = defaultId;
    isPoked = false;
    render();
  });
  filterRow.appendChild(resetBtn);
  controls.appendChild(filterRow);

  const questSummaryEl = el("p", { class: "fa-quest-summary", hidden: "true" });
  controls.appendChild(questSummaryEl);
  rootMount.appendChild(controls);

  // Workbench Grid: Topographic Map + Inspector Drawer
  const workbench = el("div", { class: "fa-workbench" });
  const mapCard = el("div", { class: "fa-map-card" });
  const mapBar = el("div", { class: "fa-map-bar" });
  const countEl = el("span", { id: "fa-visible-count", role: "status", "aria-live": "polite" });
  const legendEl = el("div", { class: "fa-legend-pills" });
  for (const [cls, txt] of [
    ["fa-dot-proved", t.legend.proved],
    ["fa-dot-bound", t.legend.bound],
    ["fa-dot-lead", t.legend.lead],
    ["fa-dot-fog", t.legend.fog],
  ]) {
    const item = el("span", { class: "fa-legend-item" });
    item.appendChild(el("span", { class: `fa-dot ${cls}`, "aria-hidden": "true" }));
    item.appendChild(el("span", {}, txt));
    legendEl.appendChild(item);
  }
  mapBar.appendChild(countEl);
  mapBar.appendChild(legendEl);
  const actionsWrap = el("div", { class: "fa-map-actions" });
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
  actionsWrap.appendChild(expandBtn);
  actionsWrap.appendChild(motionBtn);
  mapBar.appendChild(actionsWrap);
  mapCard.appendChild(mapBar);

  // SVG Canvas
  const svg = svgEl("svg", {
    id: "fa-atlas-svg",
    class: "fa-svg",
    viewBox: "0 0 960 660",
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

  // Layer A: Clean-room MSC2020 / PhySH Field Territories
  const territoriesLayer = svgEl("g", { id: "fa-layer-territories", class: "fa-bg-layer is-layer-active" });
  for (const terr of data.territories) {
    const tg = svgEl("g", { class: `fa-territory-group fa-tone-${terr.tone}`, "data-territory-id": terr.id });
    tg.appendChild(svgEl("rect", {
      x: terr.x, y: terr.y, width: terr.w, height: terr.h, rx: 12,
      fill: `url(#fa-grad-${terr.tone})`,
      class: "fa-territory-card",
    }));
    tg.appendChild(svgEl("rect", {
      x: terr.x + 6, y: terr.y + 6, width: terr.w - 12, height: terr.h - 12, rx: 8,
      class: "fa-territory-inner",
    }));
    tg.appendChild(svgEl("text", { x: terr.x + 16, y: terr.y + 28, class: "fa-territory-title" }, isEs ? terr.title_es : terr.title_en));
    tg.appendChild(svgEl("text", { x: terr.x + 16, y: terr.y + 45, class: "fa-territory-msc" }, terr.msc_tag));
    const useEl = svgEl("use", {
      href: `#${terr.glyph}`,
      x: terr.x + terr.w - 58,
      y: terr.y + 8,
      width: 46,
      height: 46,
      class: "fa-territory-glyph",
      "aria-hidden": "true",
    });
    tg.appendChild(useEl);
    territoriesLayer.appendChild(tg);
  }
  svg.appendChild(territoriesLayer);

  // Layer B: Discovery x Applications Plane
  const quadrantLayer = svgEl("g", { id: "fa-layer-quadrant", class: "fa-bg-layer is-layer-hidden" });
  quadrantLayer.appendChild(svgEl("rect", { x: 46, y: 24, width: 442, height: 302, rx: 10, class: "fa-quad-card fa-quad-pure" }));
  quadrantLayer.appendChild(svgEl("rect", { x: 496, y: 24, width: 442, height: 302, rx: 10, class: "fa-quad-card fa-quad-frontier" }));
  quadrantLayer.appendChild(svgEl("rect", { x: 46, y: 334, width: 442, height: 292, rx: 10, class: "fa-quad-card fa-quad-formal" }));
  quadrantLayer.appendChild(svgEl("rect", { x: 496, y: 334, width: 442, height: 292, rx: 10, class: "fa-quad-card fa-quad-applied" }));

  quadrantLayer.appendChild(svgEl("path", { d: "M 492 20 V 630 M 42 330 H 942", class: "fa-quad-crosshair" }));
  quadrantLayer.appendChild(svgEl("text", { x: 60, y: 46, class: "fa-quad-title" }, t.quadrants.pure));
  quadrantLayer.appendChild(svgEl("text", { x: 510, y: 46, class: "fa-quad-title" }, t.quadrants.frontier));
  quadrantLayer.appendChild(svgEl("text", { x: 60, y: 356, class: "fa-quad-title" }, t.quadrants.formal));
  quadrantLayer.appendChild(svgEl("text", { x: 510, y: 356, class: "fa-quad-title" }, t.quadrants.applied));
  quadrantLayer.appendChild(svgEl("text", { x: 492, y: 648, "text-anchor": "middle", class: "fa-quad-axis-label" }, t.quadrants.axisX));
  quadrantLayer.appendChild(svgEl("text", { x: 24, y: 330, "text-anchor": "middle", transform: "rotate(-90 24 330)", class: "fa-quad-axis-label" }, t.quadrants.axisY));
  svg.appendChild(quadrantLayer);

  // Layer C: Elevation bands (Ridge y=18..212, Mid-Slope y=224..432, Fog y=444..648)
  const elevationLayer = svgEl("g", { id: "fa-layer-elevation", class: "fa-bg-layer is-layer-hidden" });
  elevationLayer.appendChild(svgEl("rect", { x: 16, y: 18, width: 928, height: 194, rx: 10, class: "fa-zone-proved" }));
  elevationLayer.appendChild(svgEl("rect", { x: 16, y: 224, width: 928, height: 208, rx: 10, class: "fa-zone-bound" }));
  elevationLayer.appendChild(svgEl("rect", { x: 16, y: 444, width: 928, height: 204, rx: 10, class: "fa-zone-fog" }));

  elevationLayer.appendChild(svgEl("path", { d: "M 16 218 Q 300 206 520 222 T 944 216", class: "fa-contour-line" }));
  elevationLayer.appendChild(svgEl("path", { d: "M 16 438 Q 260 450 540 432 T 944 438", class: "fa-contour-line" }));

  elevationLayer.appendChild(svgEl("text", { x: 30, y: 38, class: "fa-zone-label" }, t.zones.ridge));
  elevationLayer.appendChild(svgEl("text", { x: 30, y: 244, class: "fa-zone-label" }, t.zones.slope));
  elevationLayer.appendChild(svgEl("text", { x: 30, y: 464, class: "fa-zone-label" }, t.zones.fog));
  svg.appendChild(elevationLayer);

  const edgeLayer = svgEl("g", { class: "fa-edges-layer" });
  const nodeLayer = svgEl("g", { class: "fa-nodes-layer" });
  svg.appendChild(edgeLayer);
  svg.appendChild(nodeLayer);

  function edgePathD(srcPos, dstPos) {
    const mx = Math.round((srcPos.x + dstPos.x) / 2);
    const my = Math.round((srcPos.y + dstPos.y) / 2) - 18;
    return `M ${srcPos.x} ${srcPos.y} Q ${mx} ${my} ${dstPos.x} ${dstPos.y}`;
  }

  const edgeEls = new Map();
  for (const edge of data.edges) {
    const src = getNodePosition(nodeById.get(edge.from), viewMode);
    const dst = getNodePosition(nodeById.get(edge.to), viewMode);
    const p = svgEl("path", {
      d: edgePathD(src, dst),
      class: edgeClass(edge.edge_type),
      "vector-effect": "non-scaling-stroke",
      pathLength: "1",
      "data-edge-id": edge.id,
      "marker-end": "url(#fa-arrow)",
    });
    p.addEventListener("animationend", () => p.classList.remove("is-edge-draw"));
    edgeEls.set(edge.id, { el: p, edge });
    edgeLayer.appendChild(p);
  }

  const nodeEls = new Map();
  const nodePosCache = new Map();
  for (const node of data.nodes) {
    const initPos = getNodePosition(node, viewMode);
    nodePosCache.set(node.id, initPos);
    const labelText = `${node.code} · ${isEs ? node.short_es : node.short_en}`;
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
    g.appendChild(svgEl("circle", { cx: 0, cy: 0, r: 18, class: "fa-node-halo" }));
    g.appendChild(svgEl("circle", { cx: 0, cy: 0, r: 12, class: `fa-node-circle fa-node-ring ${stateDotClass(node.epistemic_state)}` }));

    const approxW = Math.max(76, labelText.length * 7.2 + 12);
    g.appendChild(svgEl("rect", {
      x: Math.round(-approxW / 2),
      y: 15,
      width: Math.round(approxW),
      height: 19,
      rx: 4,
      class: "fa-node-label-bg",
    }));
    g.appendChild(svgEl("text", {
      x: 0,
      y: 28,
      "text-anchor": "middle",
      class: "fa-node-badge",
    }, labelText));

    const selectNode = () => {
      selectedId = node.id;
      isPoked = false;
      render();
    };
    g.addEventListener("click", selectNode);
    g.addEventListener("keydown", (ev) => {
      if (ev.key === "Enter" || ev.key === " ") {
        ev.preventDefault();
        selectNode();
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
    badges.appendChild(el("span", { class: statePillClass(node.epistemic_state) }, stateLabel));
    if (originLabel) badges.appendChild(el("span", { class: "fa-pill" }, originLabel));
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

    // Verifier Gap Gauge
    const vgBox = el("div", { class: "fa-box" });
    vgBox.appendChild(el("h4", { class: "fa-box-title" }, t.verifierGapTitle));
    vgBox.appendChild(buildVerifierGaugeSvg(node, t));
    vgBox.appendChild(el("p", { class: "fa-box-note" }, isEs ? node.verifier_gap.note_es : node.verifier_gap.note_en));
    inspector.appendChild(vgBox);

    // Mini Squeeze Bar (if present)
    if (node.squeeze) {
      const sqBox = el("div", { class: "fa-box" });
      sqBox.appendChild(el("h4", { class: "fa-box-title" }, `${t.squeezeTitle} (${node.squeeze.unit})`));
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

    pokePanel.appendChild(el("p", { class: "fa-cli-hint" }, t.cliHint));
    const cliRow = el("div", { class: "fa-cli-row" });
    cliRow.appendChild(el("code", {}, pokeInfo.cliCommand));
    const copyBtn = el("button", { type: "button", class: "fa-btn" }, t.copyCli);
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
    cliRow.appendChild(copyBtn);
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
    failDetails.appendChild(el("summary", {}, t.failuresTitle));
    if (node.barrier_en || node.barrier_es) {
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

  function render(focusTargetId = null) {
    const qState = computeQuestState(data.quests, activeQuest);
    const matched = filterNodes(data.nodes, {
      origin: activeOrigin,
      state: activeState,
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

    if (qState.quest) {
      questSummaryEl.hidden = false;
      questSummaryEl.textContent = isEs ? qState.quest.summary_es : qState.quest.summary_en;
    } else {
      questSummaryEl.hidden = true;
      questSummaryEl.textContent = "";
    }

    countEl.textContent = t.visibleCount(matched.size, data.nodes.length);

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
    }

    for (const [eid, entry] of edgeEls.entries()) {
      const { el: p, edge } = entry;
      if (modeChanged) {
        const srcPos = nodePosCache.get(edge.from) || getNodePosition(nodeById.get(edge.from), viewMode);
        const dstPos = nodePosCache.get(edge.to) || getNodePosition(nodeById.get(edge.to), viewMode);
        p.setAttribute("d", edgePathD(srcPos, dstPos));
        if (canAnimate()) {
          p.classList.remove("is-edge-draw");
          p.classList.add("is-edge-draw");
        }
      }
      const inQuest = qState.edgeIds.has(eid);
      const touchesSel = edge.from === selectedId || edge.to === selectedId;
      const bothVisible = matched.has(edge.from) && matched.has(edge.to);
      p.classList.toggle("is-quest", inQuest);
      p.classList.toggle("is-connected", !qState.quest && touchesSel);
      p.classList.toggle("is-dimmed", qState.quest ? !inQuest : !bothVisible && !touchesSel);
    }

    const activeNode = nodeById.get(selectedId) || data.nodes[0];
    if (activeNode && (activeNode.id !== lastAnnouncedNode || isPoked !== lastAnnouncedPoke)) {
      lastAnnouncedNode = activeNode.id;
      lastAnnouncedPoke = isPoked;
      liveAnnouncerEl.textContent = t.selectedAnnouncement(activeNode.code, isEs ? activeNode.title_es : activeNode.title_en);
    }

    renderInspector(qState, focusTargetId);
  }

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
