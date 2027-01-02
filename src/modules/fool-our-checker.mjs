/**
 * @module fool-our-checker
 * A puzzle for /fool-our-checker/ and /es-mx/fool-our-checker/: bend a wrong formula until every check passes.
 * Strict CSP: createElement / createElementNS / textContent / setAttribute only. No requests, nothing stored.
 *
 * The question: a small flat lamp that glows evenly faces the center of a round ceiling. What share of its light
 * lands there? With h = height / ceiling radius the right answer is 1 / (1 + h^2). The ray count below never uses it.
 */
const SVG_NS = "http://www.w3.org/2000/svg";

export const RAYS = 40000;
export const TOLERANCE = 0.015;
export const FIVE_HEIGHTS = Object.freeze([0.3, 0.6, 1, 1.7, 3]);
export const GRID = Object.freeze(Array.from({ length: 400 }, (_, i) => 10 ** (-2 + (4 * (i + 0.5)) / 400)));
export const START = Object.freeze({ round: 0, h: 0.8, p: 2, m: 1, minus: true });

/** The player's formula. */
export const claimed = (s, h) => s.m / (1 + (s.minus ? -1 : 1) * h ** s.p);
/** The known right answer: used only to say how wrong a passing formula is and to draw the rays. */
export const truth = (h) => 1 / (1 + h * h);

const rayCache = new Map();
/** Share of rays that land on the ceiling, by direct counting. An even glow means cosine-weighted directions. */
export function countRays(h) {
  const key = h.toFixed(2);
  if (rayCache.has(key)) return rayCache.get(key);
  let a = 20261224;
  let hits = 0;
  const rnd = () => {
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
  for (let i = 0; i < RAYS; i += 1) {
    const u = rnd();
    const q = 2 * Math.PI * rnd();
    const s = Math.sqrt(u);
    const z = Math.sqrt(1 - u);
    const x = (h * s * Math.cos(q)) / z;
    const y = (h * s * Math.sin(q)) / z;
    if (x * x + y * y <= 1) hits += 1;
  }
  rayCache.set(key, hits / RAYS);
  return hits / RAYS;
}

const near = (s, h) => Math.abs(claimed(s, h) - countRays(h)) <= TOLERANCE;
export const CHECKS = Object.freeze([
  (s) => GRID.every((h) => claimed(s, h) >= 0 && claimed(s, h) <= 1),
  (s) => Math.abs(claimed(s, 0.001) - 1) <= 0.01 && Math.abs(claimed(s, 1000)) <= 0.01,
  (s) => near(s, s.h),
  (s) => FIVE_HEIGHTS.every((h) => near(s, h)),
]);

/** Runs every check up to the current round and says whether a wrong formula got through. */
export function judge(s) {
  const results = CHECKS.slice(0, s.round + 1).map((check) => check(s));
  const right = !s.minus && s.p === 2 && s.m === 1;
  const passed = results.every(Boolean);
  const worst = 100 * Math.max(...GRID.map((h) => Math.abs(claimed(s, h) - truth(h))));
  return { results, right, fooled: passed && !right, worst };
}

export const TEXT = {
  en: {
    round: "Round ",
    checks: [
      ["Never more than all the light", "Tests 400 ceiling heights"],
      ["Touching gives all, far away gives none", "Tests two extreme heights"],
      ["Count the rays at your height", "40,000 rays, where your slider is"],
      ["Count the rays at five heights", "Low, high and in between"],
    ],
    ok: "Passed",
    no: "Caught",
    right: "That one is right",
    rightP: "This is the correct formula, so passing is no trick. Change something.",
    caught: "Caught",
    caughtP: "The checker noticed. Try a different way to be wrong.",
    fooled: "You fooled it",
    fooledP: (x) => `Your formula is wrong by up to ${x} percentage points, and every check passed.`,
    hints: [
      "The ceiling cannot catch more light than the lamp gives. What about less?",
      "It only looks at the two extremes. What about the middle?",
      "It counts at one height, and you pick it. Is there a height where wrong looks right?",
      "Five heights now. Could you be wrong by just a little?",
    ],
    minusHint: "With the minus sign the answer never stays between 0 and 100%. Try the plus sign.",
    failed: "Did not pass: ",
    power: " to the power ",
    next: "Add a stronger check",
    end: "The last hole never fully closes. More rays let us accept a smaller gap, more heights leave fewer places to hide, and we should tell you how big the hole is. Here, the biggest error we could still sneak through was 1.6 points.",
    unit: "× half its width",
    height: "height",
    alt: (x) => `Lamp below a round ceiling. The formula claims ${x}. Bright rays hit the ceiling; faint ones miss.`,
  },
  es: {
    round: "Ronda ",
    checks: [
      ["Nunca más que toda la luz", "Prueba 400 alturas del techo"],
      ["Pegado recibe todo, lejos no recibe nada", "Prueba dos alturas extremas"],
      ["Cuenta los rayos en tu altura", "40,000 rayos, donde está tu control"],
      ["Cuenta los rayos en cinco alturas", "Bajas, altas e intermedias"],
    ],
    ok: "Pasó",
    no: "Descubierta",
    right: "Esa es la correcta",
    rightP: "Es la fórmula correcta, así que pasar no tiene truco. Cambia algo.",
    caught: "Te descubrió",
    caughtP: "El verificador lo notó. Busca otra forma de equivocarte.",
    fooled: "Lo engañaste",
    fooledP: (x) => `Tu fórmula se equivoca hasta por ${x} puntos porcentuales y pasó todas las pruebas.`,
    hints: [
      "El techo no puede recibir más luz de la que da la lámpara. ¿Y menos?",
      "Solo mira los dos extremos. ¿Y en medio?",
      "Cuenta en una sola altura, y tú la eliges. ¿Habrá una donde lo equivocado parezca correcto?",
      "Ahora son cinco alturas. ¿Podrías equivocarte solo un poquito?",
    ],
    minusHint: "Con el signo menos, la respuesta no se queda entre 0 y 100%. Prueba el signo más.",
    failed: "No pasó: ",
    power: " a la potencia ",
    next: "Agrega una prueba más fuerte",
    end: "El último hueco nunca se cierra del todo. Con más rayos podemos aceptar una diferencia menor, con más alturas quedan menos lugares donde esconderse, y debemos decirte de qué tamaño es el hueco. Aquí, el mayor error que todavía logramos colar fue de 1.6 puntos.",
    unit: "× la mitad de su ancho",
    height: "altura",
    alt: (x) => `Lámpara bajo un techo redondo. La fórmula afirma ${x}. Los rayos brillantes llegan al techo; los tenues no.`,
  },
};

function svg(parent, name, attrs) {
  const node = document.createElementNS(SVG_NS, name);
  for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, String(v));
  parent.append(node);
}

function drawRoom(g, s) {
  g.replaceChildren();
  const half = Math.min(185, 300 / s.h);
  const rise = half * s.h;
  const cx = 320;
  const cy = 352;
  const lampY = cy - 10; // every ray starts here, and the ceiling height is measured from here
  const ceilingY = lampY - rise;
  const share = truth(s.h);
  const perSide = 16;
  for (const side of [-1, 1]) {
    for (let i = 0; i < perSide; i += 1) {
      const u = (i + 0.5) / perSide;
      const slope = Math.sqrt(u / (1 - u));
      const hit = u <= share;
      const length = hit ? rise : Math.min(lampY, 560 / Math.max(slope, 0.001));
      svg(g, "line", { x1: cx, y1: lampY, x2: cx + side * slope * length, y2: lampY - length, class: hit ? "foc-ray foc-ray-hit" : "foc-ray" });
    }
  }
  svg(g, "ellipse", { cx, cy: ceilingY, rx: half, ry: Math.max(5, half * 0.07), class: "foc-ceiling" });
  svg(g, "ellipse", { cx, cy: ceilingY + 3, rx: half * 0.97, ry: Math.max(3, half * 0.045), class: "foc-glow", opacity: Math.min(1, Math.max(0.12, claimed(s, s.h) || 0)) });
  svg(g, "path", { d: `M${cx - 26} ${cy - 8}H${cx + 26}L${cx + 16} ${cy + 14}H${cx - 16}Z`, class: "foc-lamp" });
  svg(g, "path", { d: `M${cx - 26} ${cy - 8}H${cx + 26}V${cy - 3}H${cx - 26}Z`, class: "foc-bulb" });
  svg(g, "rect", { x: cx - 5, y: cy + 14, width: 10, height: 22, class: "foc-stem" });
}

function percent(v) {
  if (Number.isNaN(v) || v > 9.99) return "> 999%";
  if (v < -9.99) return "< −999%";
  return `${(v * 100).toFixed(1).replace("-", "−")}%`;
}

export function mount(root) {
  const $ = (name) => root.querySelector(`[data-foc="${name}"]`);
  // Screen readers hear the verdict once the controls settle, not at every slider step, and the closing text only once.
  let timer = 0;
  let endSaid = false;
  function announce(parts, ending) {
    clearTimeout(timer);
    timer = setTimeout(() => {
      const text = [...parts, ending && !endSaid ? ending : ""].filter(Boolean).join(" ");
      if (ending) endSaid = true;
      if ($("said").textContent !== text) $("said").textContent = text;
    }, 700);
  }
  let s = { ...START };
  const rounds = CHECKS.map((_, i) => {
    const b = document.createElement("button");
    b.type = "button";
    b.className = "foc-btn";
    b.addEventListener("click", () => { s = { ...s, round: i }; render(); });
    $("rounds").append(b);
    return b;
  });

  function render() {
    const es = document.documentElement.lang === "es-MX";
    const t = es ? TEXT.es : TEXT.en;
    const v = claimed(s, s.h);
    const label = percent(v);
    for (const k of ["h", "p", "m"]) $(k).value = String(s[k]);
    $("h").setAttribute("aria-valuetext", `${s.h.toFixed(2)} ${t.unit}`);
    $("m").setAttribute("aria-valuetext", `${Math.round(s.m * 100)}%`);
    $("h-out").textContent = `${s.h.toFixed(2)} ${t.unit}`;
    $("p-out").textContent = s.p.toFixed(2);
    $("m-out").textContent = `${Math.round(s.m * 100)}%`;
    $("plus").setAttribute("aria-pressed", String(!s.minus));
    $("minus").setAttribute("aria-pressed", String(s.minus));
    $("claim").textContent = label;
    $("alt").textContent = t.alt(label);
    const over = !(v >= 0 && v <= 1);
    $("fill").setAttribute("width", String(Math.max(0, Math.min(300, (Number.isFinite(v) ? v : 9) * 100))));
    $("fill").classList.toggle("foc-fill-over", over);

    const power = document.createElement("sup");
    const spoken = document.createElement("span");
    spoken.className = "tp-sr-only";
    spoken.textContent = t.power;
    power.append(spoken, String(Number(s.p.toFixed(2))));
    $("formula").replaceChildren(`${s.m === 1 ? "" : `${Math.round(s.m * 100)}% × `}1 ÷ (1 ${s.minus ? "−" : "+"} ${t.height}`, power, ")");

    rounds.forEach((b, i) => {
      b.textContent = t.round + (i + 1);
      b.setAttribute("aria-pressed", String(i === s.round));
    });
    const { results, right, fooled, worst } = judge(s);
    $("checks").replaceChildren(...results.map((ok, i) => {
      const li = document.createElement("li");
      const name = document.createElement("span");
      const detail = document.createElement("small");
      const mark = document.createElement("span");
      detail.textContent = t.checks[i][1];
      name.append(t.checks[i][0], detail);
      mark.textContent = ok ? t.ok : t.no;
      mark.className = ok ? "foc-ok" : "foc-no";
      li.append(name, mark);
      return li;
    }));
    const last = s.round === CHECKS.length - 1;
    $("verdict").classList.toggle("foc-verdict-fooled", fooled);
    const title = right ? t.right : fooled ? t.fooled : t.caught;
    const body = right ? t.rightP : fooled ? t.fooledP(worst.toFixed(1)) : `${t.caughtP} ${s.minus ? t.minusHint : t.hints[s.round]}`;
    const ending = fooled && last ? t.end : "";
    const failed = results.flatMap((ok, i) => (ok ? [] : [t.checks[i][0]]));
    $("verdict-title").textContent = title;
    $("verdict-text").textContent = ending ? `${body} ${ending}` : body;
    announce([`${title}.`, failed.length ? `${t.failed}${failed.join("; ")}.` : "", body], ending);
    $("next").textContent = t.next;
    $("next").hidden = !fooled || last;
    drawRoom($("rays"), s);
  }

  for (const k of ["h", "p", "m"]) $(k).addEventListener("input", (e) => { s = { ...s, [k]: Number(e.target.value) }; render(); });
  $("plus").addEventListener("click", () => { s = { ...s, minus: false }; render(); });
  $("minus").addEventListener("click", () => { s = { ...s, minus: true }; render(); });
  $("next").addEventListener("click", () => {
    s = { ...s, round: Math.min(CHECKS.length - 1, s.round + 1) };
    render();
    rounds[s.round].focus(); // the button that had focus is now hidden
  });
  window.addEventListener("tp-lang-change", render);
  render();
  root.classList.add("foc-ready");
}

if (typeof document !== "undefined") {
  const root = document.getElementById("foc-app");
  if (root) mount(root);
}
