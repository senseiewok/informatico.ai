/**
 * @module playgrounds-space
 * Zero-build interactive SVG observatory for Informatico.ai Space & Cosmos folios.
 * Pure declarative SVG (document.createElementNS). Strict CSP & Trusted Types compliant:
 * declarative DOM nodes only, no HTML string injection, no inline style mutations, no dynamic code execution.
 */

const SVG_NS = "http://www.w3.org/2000/svg";
const VW = 760;
const VH = 380;

const SQRT47 = Math.sqrt(47);
export const HALF_TURN = Math.exp((4 * Math.PI) / SQRT47);
export const FULL_TURN = Math.exp((8 * Math.PI) / SQRT47);
export const K_MIN_EXACT = 7 / 11;

export function spiralDiscriminant(k) {
  return Math.sqrt(7 + 42 * k - k * k);
}

export function zoomStep(k) {
  return Math.exp((4 * Math.PI * (1 + k)) / spiralDiscriminant(k));
}

export function densityRatio(k) {
  return Math.exp((8 * Math.PI * (1 - k)) / spiralDiscriminant(k));
}

export function integrateOuterOde(sonicRatio = -2.0, yEnd = 9.0, steps = 1200) {
  const eps = 1e-3;
  const y0 = 3.0 + eps;
  const z0 = 1.0 - y0 / 3.0;
  const ab = 4.5; // (5/4)^2 + (sqrt(47)/4)^2 = 72/16
  const hLoc = 1.0 + (ab / 2.0) * z0;
  const hpLoc = ab / 2.0;
  let u = 2.0 * y0 * z0 * hLoc;
  const duDz = 6.0 * ((1.0 - 2.0 * z0) * hLoc + z0 * (1.0 - z0) * hpLoc);
  let qq = (-u - ((3.0 - y0) / y0) * ((1.0 - z0) * duDz + 0.5 * u)) / 4.0;
  // Break the sonic-horizon cancellation 4q + U = 0 by (sonicRatio / -2 - 1) = 0.02 when defect is ON.
  u = u + (sonicRatio / -2.0 - 1.0);

  const rhs = (y, uu, qv) => {
    const denom = 3.0 - y;
    const uy = (0.5 * uu + (y * (4.0 * qv + uu)) / denom) / y;
    const qy = -((-15.0 * uu) / 8.0 + 2.0 * y * qv + (9.0 * y * uu) / 8.0) / (y * denom);
    return [uy, qy];
  };

  const h = (yEnd - y0) / steps;
  let y = y0;
  const pts = [{ y, u, q: qq, vOverQ: qq !== 0 ? u / (Math.sqrt(y) * qq) : 0 }];
  const sampleEvery = Math.max(1, Math.floor(steps / 120));

  for (let i = 1; i <= steps; i++) {
    const [k1u, k1q] = rhs(y, u, qq);
    const [k2u, k2q] = rhs(y + 0.5 * h, u + 0.5 * h * k1u, qq + 0.5 * h * k1q);
    const [k3u, k3q] = rhs(y + 0.5 * h, u + 0.5 * h * k2u, qq + 0.5 * h * k2q);
    const [k4u, k4q] = rhs(y + h, u + h * k3u, qq + h * k3q);
    u += (h / 6) * (k1u + 2 * k2u + 2 * k3u + k4u);
    qq += (h / 6) * (k1q + 2 * k2q + 2 * k3q + k4q);
    y += h;
    if (!Number.isFinite(u) || !Number.isFinite(qq) || Math.abs(u) > 1e6 || Math.abs(qq) > 1e6) {
      pts.push({ y, u: Math.max(-1e6, Math.min(1e6, u || 0)), q: Math.max(-1e6, Math.min(1e6, qq || 0)), blewUp: true });
      break;
    }
    if (i % sampleEvery === 0 || i === steps) {
      pts.push({ y, u, q: qq, vOverQ: qq !== 0 ? u / (Math.sqrt(y) * qq) : 0 });
    }
  }
  return pts;
}

const RUNGS = [
  { id: "0", nameEn: "FRW", nameEs: "FRW", q: 0.375, zeros: 0, modes: [] },
  { id: "1", nameEn: "Rung 1", nameEs: "Peldaño 1", q: 8.9013232778, zeros: 1, modes: [2.810552549] },
  { id: "2", nameEn: "Rung 2", nameEs: "Peldaño 2", q: 102.78426105, zeros: 3, modes: [8.45591, 3.46349, 1.66543] },
  { id: "3", nameEn: "Rung 3", nameEs: "Peldaño 3", q: 3234.5032892, zeros: 5, modes: [43.5154, 15.7974, 7.0133, 3.2179, 1.5134] },
  { id: "4", nameEn: "Rung 4", nameEs: "Peldaño 4", q: 124185.72742, zeros: 7, modes: [264.575, 92.884, 38.771, 15.951, 6.921, 3.197, 1.501] },
];

function svgEl(tag, attrs = {}, textContent = null) {
  const el = document.createElementNS(SVG_NS, tag);
  for (const [k, v] of Object.entries(attrs)) {
    el.setAttribute(k, String(v));
  }
  if (textContent !== null) {
    el.textContent = String(textContent);
  }
  return el;
}

function buildPanel(svg, x, y, w, h, title, pal) {
  svg.appendChild(svgEl("rect", { x, y, width: w, height: h, fill: pal.card, stroke: pal.ruleStrong, "stroke-width": 1.2 }));
  if (title) {
    svg.appendChild(svgEl("text", { x: x + 12, y: y + 20, fill: pal.slate, "font-size": 11, "font-weight": 700, "font-family": pal.fontMono }, title));
    svg.appendChild(svgEl("line", { x1: x + 10, y1: y + 28, x2: x + w - 10, y2: y + 28, stroke: pal.rule, "stroke-width": 1 }));
  }
}

function mountRadiationCollapse(pg) {
  let mode = "stiffness"; // "stiffness" | "rungs" | "sonic"
  let kVal = 1 / 3;
  let rungIdx = 1;
  let defectOn = false;

  const svgHost = pg.svgHost;
  const svg = svgEl("svg", {
    class: "tp-space-svg-stage",
    viewBox: `0 0 ${VW} ${VH}`,
    role: "img",
    "aria-label": "Interactive radiation collapse spiral ladder figure",
  });
  svgHost.replaceChildren(svg);

  let modeBtns = null;
  let rungBtns = null;
  let kRange = null;
  let defectBtn = null;

  function updateControlsVisibility() {
    if (kRange && kRange.input && kRange.input.parentElement) {
      kRange.input.parentElement.hidden = mode !== "stiffness";
    }
    if (rungBtns && rungBtns.buttons) {
      rungBtns.buttons.forEach((b) => {
        b.hidden = mode !== "rungs";
      });
    }
    if (defectBtn && defectBtn.el) {
      defectBtn.el.hidden = mode !== "sonic";
    }
  }

  function renderStiffness(pal) {
    const es = pg.isEs();
    const sVal = spiralDiscriminant(kVal);
    const zVal = zoomStep(kVal);
    const dVal = densityRatio(kVal);
    const zMin = zoomStep(K_MIN_EXACT);

    buildPanel(svg, 20, 20, 466, 340, es ? "RIGIDEZ p = kρ · PASO DE ESCALA Y DENSIDAD" : "STIFFNESS p = kρ · ZOOM & DENSITY FACTORS", pal);
    const px = 70;
    const py = 64;
    const pw = 392;
    const ph = 248;
    const mapX = (k) => px + ((k - 0.02) / (0.88 - 0.02)) * pw;
    // Log scale from 2 to 220 so both zoom (35..95) and density ratio fit cleanly
    const logMin = Math.log(2);
    const logMax = Math.log(240);
    const mapY = (v) => {
      const clamped = Math.max(2, Math.min(240, v));
      return py + ph - ((Math.log(clamped) - logMin) / (logMax - logMin)) * ph;
    };

    // Gridlines
    [3, 10, 35, 100, 200].forEach((tick) => {
      const gy = mapY(tick);
      svg.appendChild(svgEl("line", { x1: px, y1: gy, x2: px + pw, y2: gy, stroke: pal.rule, "stroke-width": 1, "stroke-dasharray": "3 4" }));
      svg.appendChild(svgEl("text", { x: px - 8, y: gy + 4, fill: pal.slate, "font-size": 10, "text-anchor": "end", "font-family": pal.fontMono }, String(tick)));
    });
    [0.1, 1 / 3, 7 / 11, 0.8].forEach((kt) => {
      const gx = mapX(kt);
      const lbl = Math.abs(kt - 1 / 3) < 1e-3 ? "1/3" : Math.abs(kt - 7 / 11) < 1e-3 ? "7/11" : kt.toFixed(1);
      svg.appendChild(svgEl("line", { x1: gx, y1: py, x2: gx, y2: py + ph, stroke: pal.rule, "stroke-width": 1 }));
      svg.appendChild(svgEl("text", { x: gx, y: py + ph + 16, fill: pal.slate, "font-size": 10, "text-anchor": "middle", "font-family": pal.fontMono }, lbl));
    });
    svg.appendChild(svgEl("line", { x1: px, y1: py + ph, x2: px + pw, y2: py + ph, stroke: pal.ruleStrong, "stroke-width": 1.4 }));
    svg.appendChild(svgEl("line", { x1: px, y1: py, x2: px, y2: py + ph, stroke: pal.ruleStrong, "stroke-width": 1.4 }));

    // Curves
    let dZoom = "";
    let dDens = "";
    for (let i = 0; i <= 140; i++) {
      const kk = 0.02 + (i / 140) * (0.88 - 0.02);
      const xx = mapX(kk).toFixed(1);
      dZoom += `${i === 0 ? "M" : "L"}${xx},${mapY(zoomStep(kk)).toFixed(1)} `;
      dDens += `${i === 0 ? "M" : "L"}${xx},${mapY(densityRatio(kk)).toFixed(1)} `;
    }
    svg.appendChild(svgEl("path", { d: dDens, fill: "none", stroke: pal.verdigris, "stroke-width": 2.2, "stroke-dasharray": "6 4" }));
    svg.appendChild(svgEl("path", { d: dZoom, fill: "none", stroke: pal.prussian, "stroke-width": 2.8 }));

    // Highlight k = 7/11 minimum & k = 1/3 radiation crossing
    const xMin = mapX(K_MIN_EXACT);
    const yMin = mapY(zMin);
    svg.appendChild(svgEl("circle", { cx: xMin, cy: yMin, r: 4.5, fill: pal.sienna, stroke: pal.card, "stroke-width": 1.5 }));
    svg.appendChild(svgEl("text", { x: xMin, y: yMin + 17, fill: pal.sienna, "font-size": 10, "font-weight": 700, "text-anchor": "middle", "font-family": pal.fontMono }, "min 35.24"));

    const xRad = mapX(1 / 3);
    const yRad = mapY(FULL_TURN);
    svg.appendChild(svgEl("circle", { cx: xRad, cy: yRad, r: 4.5, fill: pal.minium, stroke: pal.card, "stroke-width": 1.5 }));
    svg.appendChild(svgEl("text", { x: xRad, y: yRad - 10, fill: pal.minium, "font-size": 10, "font-weight": 700, "text-anchor": "middle", "font-family": pal.fontMono }, "k=1/3: 39.09"));

    // Current slider marker
    const xc = mapX(kVal);
    svg.appendChild(svgEl("line", { x1: xc, y1: py, x2: xc, y2: py + ph, stroke: pal.ink, "stroke-width": 1.2, "stroke-dasharray": "2 3" }));
    svg.appendChild(svgEl("circle", { cx: xc, cy: mapY(zVal), r: 5.5, fill: pal.prussian, stroke: pal.card, "stroke-width": 1.5 }));
    svg.appendChild(svgEl("circle", { cx: xc, cy: mapY(dVal), r: 5.0, fill: pal.verdigris, stroke: pal.card, "stroke-width": 1.5 }));

    // Legend
    svg.appendChild(svgEl("line", { x1: px + 6, y1: py + ph + 33, x2: px + 26, y2: py + ph + 33, stroke: pal.prussian, "stroke-width": 2.8 }));
    svg.appendChild(svgEl("text", { x: px + 32, y: py + ph + 37, fill: pal.graphite, "font-size": 10, "font-family": pal.fontMono }, es ? "Zoom exp(4π(1+k)/s)" : "Zoom exp(4π(1+k)/s)"));
    svg.appendChild(svgEl("line", { x1: px + 185, y1: py + ph + 33, x2: px + 205, y2: py + ph + 33, stroke: pal.verdigris, "stroke-width": 2.2, "stroke-dasharray": "6 4" }));
    svg.appendChild(svgEl("text", { x: px + 211, y: py + ph + 37, fill: pal.graphite, "font-size": 10, "font-family": pal.fontMono }, es ? "Densidad exp(8π(1−k)/s)" : "Density exp(8π(1−k)/s)"));

    // Right panel: live static-core spiral preview
    buildPanel(svg, 502, 20, 238, 340, es ? "ESPIRAL DEL NÚCLEO" : "CORE LOG-SPIRAL", pal);
    const cx = 621;
    const cy = 178;
    const decay = (1 + kVal) * 0.14;
    const freq = sVal / (2 * (1 + kVal));
    let sp = "";
    for (let i = 0; i <= 220; i++) {
      const t = (i / 220) * 14.0;
      const rad = 92 * Math.exp(-decay * t);
      const sx = cx + rad * Math.cos(freq * t);
      const sy = cy + rad * Math.sin(freq * t);
      sp += `${i === 0 ? "M" : "L"}${sx.toFixed(1)},${sy.toFixed(1)} `;
    }
    svg.appendChild(svgEl("line", { x1: 522, y1: cy, x2: 720, y2: cy, stroke: pal.rule, "stroke-width": 1 }));
    svg.appendChild(svgEl("line", { x1: cx, y1: 68, x2: cx, y2: 288, stroke: pal.rule, "stroke-width": 1 }));
    svg.appendChild(svgEl("path", { d: sp, fill: "none", stroke: Math.abs(kVal - 1 / 3) < 0.01 ? pal.minium : pal.prussian, "stroke-width": 2.2 }));
    svg.appendChild(svgEl("circle", { cx, cy, r: 4, fill: pal.minium }));

    svg.appendChild(svgEl("text", { x: 520, y: 312, fill: pal.ink, "font-size": 11, "font-weight": 700, "font-family": pal.fontMono }, `k = ${kVal.toFixed(3)}   s(k) = ${sVal.toFixed(3)}`));
    svg.appendChild(svgEl("text", { x: 520, y: 332, fill: pal.prussian, "font-size": 11, "font-family": pal.fontMono }, `${es ? "Zoom" : "Zoom"}: ${zVal.toFixed(4)}`));
    svg.appendChild(svgEl("text", { x: 520, y: 348, fill: pal.verdigris, "font-size": 11, "font-family": pal.fontMono }, `${es ? "Dens." : "Dens."}: ${dVal.toFixed(4)}`));

    pg.setReadout([
      ["k = p/ρ", "k = p/ρ", kVal.toFixed(3), ""],
      ["s(k)", "s(k)", sVal.toFixed(4), ""],
      ["Zoom step", "Salto de zoom", zVal.toFixed(4), Math.abs(kVal - K_MIN_EXACT) < 0.01 ? "good" : ""],
      ["Density factor", "Factor densidad", dVal.toFixed(4), Math.abs(kVal - 1 / 3) < 0.01 ? "good" : ""],
    ]);
    const isRad = Math.abs(kVal - 1 / 3) < 0.01;
    const isMin = Math.abs(kVal - K_MIN_EXACT) < 0.01;
    pg.setInsight(
      isRad
        ? `At radiation stiffness k = 1/3, both curves cross at exp(8π/√47) ≈ ${FULL_TURN.toFixed(4)} (half-turn factor ${HALF_TURN.toFixed(4)}).`
        : isMin
          ? `At k = 7/11 ≈ 0.636, the scale zoom factor reaches its minimum of ${zMin.toFixed(4)} while the density curve drops to ${dVal.toFixed(2)}.`
          : `At k = ${kVal.toFixed(3)}, spiral discriminant s(k) = ${sVal.toFixed(3)}, zoom step = ${zVal.toFixed(2)}, and density ratio = ${dVal.toFixed(2)}.`,
      isRad
        ? `Con rigidez de radiación k = 1/3, ambas curvas cruzan en exp(8π/√47) ≈ ${FULL_TURN.toFixed(4)} (factor de media vuelta ${HALF_TURN.toFixed(4)}).`
        : isMin
          ? `En k = 7/11 ≈ 0.636, el salto de escala alcanza su mínimo de ${zMin.toFixed(4)} mientras la curva de densidad baja a ${dVal.toFixed(2)}.`
          : `Con k = ${kVal.toFixed(3)}, el discriminante s(k) = ${sVal.toFixed(3)}, salto de zoom = ${zVal.toFixed(2)} y razón de densidad = ${dVal.toFixed(2)}.`
    );
  }

  function renderRungs(pal) {
    const es = pg.isEs();
    const r = RUNGS[rungIdx];
    const n = Number(r.id);

    buildPanel(svg, 20, 20, 366, 340, es ? `ESPIRAL (U, w − 3/8) · ${r.nameEs.toUpperCase()}` : `PHASE SPIRAL (U, w − 3/8) · ${r.nameEn.toUpperCase()}`, pal);
    const cx = 203;
    const cy = 198;
    svg.appendChild(svgEl("line", { x1: 42, y1: cy, x2: 364, y2: cy, stroke: pal.ruleStrong, "stroke-width": 1.1 }));
    svg.appendChild(svgEl("line", { x1: cx, y1: 64, x2: cx, y2: 332, stroke: pal.ruleStrong, "stroke-width": 1.1 }));
    svg.appendChild(svgEl("text", { x: 356, y: cy - 6, fill: pal.slate, "font-size": 10, "text-anchor": "end", "font-family": pal.fontMono }, "U = NV"));
    svg.appendChild(svgEl("text", { x: cx + 6, y: 74, fill: pal.slate, "font-size": 10, "font-family": pal.fontMono }, "w − 3/8"));

    if (n === 0) {
      svg.appendChild(svgEl("circle", { cx, cy, r: 9, fill: pal.verdigris, stroke: pal.card, "stroke-width": 2 }));
      svg.appendChild(svgEl("text", { x: cx, y: cy + 32, fill: pal.ink, "font-size": 11, "text-anchor": "middle", "font-family": pal.fontMono }, "Q₀ = 3/8 = 0.375"));
    } else {
      const targetAngle = r.zeros * Math.PI + 0.35;
      const steps = 220;
      let pathD = "";
      const zeroPts = [];
      for (let i = 0; i <= steps; i++) {
        const u = i / steps;
        const th = u * targetAngle;
        const amp = 128 * Math.exp(-0.26 * th);
        const sx = cx + amp * Math.cos(th);
        const sy = cy - amp * Math.sin(th);
        pathD += `${i === 0 ? "M" : "L"}${sx.toFixed(1)},${sy.toFixed(1)} `;
      }
      for (let z = 0; z < r.zeros; z++) {
        const th = (z + 0.5) * Math.PI;
        const amp = 128 * Math.exp(-0.26 * th);
        zeroPts.push({ x: cx + amp * Math.cos(th), y: cy });
      }
      svg.appendChild(svgEl("path", { d: pathD, fill: "none", stroke: pal.prussian, "stroke-width": 2.4 }));
      zeroPts.forEach((zp) => {
        svg.appendChild(svgEl("circle", { cx: zp.x, cy: zp.y, r: 4.5, fill: pal.minium, stroke: pal.card, "stroke-width": 1.2 }));
      });
      svg.appendChild(svgEl("circle", { cx, cy, r: 4, fill: pal.sienna }));
      svg.appendChild(svgEl("text", { x: 42, y: 344, fill: pal.graphite, "font-size": 10, "font-family": pal.fontMono },
        es ? `Esquema cualitativo · ${r.zeros} cruce(s) de velocidad (rojo)` : `Qualitative schematic · ${r.zeros} velocity zero crossing(s) (red)`));
    }

    // Right panel: Growing-mode spectrum (log scale)
    buildPanel(svg, 402, 20, 338, 340, es ? "MODOS CRECIENTES κ (ESCALA LOG)" : "GROWING MODES κ (LOG SCALE)", pal);
    const sx = 446;
    const syTop = 74;
    const sh = 216;
    const sw = 272;
    const logMax = Math.log10(350);
    [1, 3, 10, 30, 100, 300].forEach((mk) => {
      const gy = syTop + sh - (Math.log10(mk) / logMax) * sh;
      svg.appendChild(svgEl("line", { x1: sx, y1: gy, x2: sx + sw, y2: gy, stroke: pal.rule, "stroke-width": 1, "stroke-dasharray": "3 4" }));
      svg.appendChild(svgEl("text", { x: sx - 6, y: gy + 4, fill: pal.slate, "font-size": 10, "text-anchor": "end", "font-family": pal.fontMono }, String(mk)));
    });
    svg.appendChild(svgEl("line", { x1: sx, y1: syTop + sh, x2: sx + sw, y2: syTop + sh, stroke: pal.ruleStrong, "stroke-width": 1.4 }));

    if (r.modes.length === 0) {
      svg.appendChild(svgEl("text", { x: sx + sw / 2, y: syTop + sh / 2, fill: pal.slate, "font-size": 12, "text-anchor": "middle", "font-family": pal.fontMono },
        es ? "0 modos esféricos crecientes" : "0 spherical growing modes"));
    } else {
      const bw = Math.min(34, (sw - 20) / r.modes.length - 8);
      const gap = (sw - bw * r.modes.length) / (r.modes.length + 1);
      r.modes.forEach((mv, idx) => {
        const bh = Math.max(4, (Math.log10(mv) / logMax) * sh);
        const bx = sx + gap + idx * (bw + gap);
        const by = syTop + sh - bh;
        svg.appendChild(svgEl("rect", { x: bx, y: by, width: bw, height: bh, fill: idx === 0 ? pal.minium : pal.prussian }));
        svg.appendChild(svgEl("text", { x: bx + bw / 2, y: by - 5, fill: pal.ink, "font-size": 9, "text-anchor": "middle", "font-family": pal.fontMono }, mv >= 10 ? mv.toFixed(1) : mv.toFixed(2)));
        svg.appendChild(svgEl("text", { x: bx + bw / 2, y: syTop + sh + 14, fill: pal.slate, "font-size": 9, "text-anchor": "middle", "font-family": pal.fontMono }, `κ${idx + 1}`));
      });
    }
    svg.appendChild(svgEl("text", { x: 420, y: 332, fill: pal.ink, "font-size": 11, "font-weight": 700, "font-family": pal.fontMono }, `Q_${n} = ${r.q}`));
    svg.appendChild(svgEl("text", { x: 420, y: 348, fill: pal.slate, "font-size": 10, "font-family": pal.fontMono },
      n === 1
        ? `γ = 1/κ₁ ≈ ${(1 / r.modes[0]).toFixed(5)} · J exp 2.5/κ₁ ≈ ${(2.5 / r.modes[0]).toFixed(5)}`
        : n === 4
          ? `Q₄/Q₃ ≈ ${(RUNGS[4].q / RUNGS[3].q).toFixed(4)} → ${FULL_TURN.toFixed(4)}`
          : (es ? "Estimaciones numéricas sin revisión por pares" : "Unreviewed numerical estimates (2n−1 modes)")));

    pg.setReadout([
      ["Rung", "Peldaño", es ? r.nameEs : r.nameEn, ""],
      ["Q_n", "Q_n", String(r.q), ""],
      ["Velocity zeros", "Ceros de velocidad", String(r.zeros), ""],
      ["Top mode κ₁", "Modo principal κ₁", r.modes.length ? r.modes[0].toFixed(4) : "0", n === 1 ? "good" : ""],
    ]);
    pg.setInsight(
      n === 0
        ? "Flat radiation Friedmann sits at the fixed point Q₀ = 3/8 = 0.375 with 0 velocity zeros and 0 growing modes."
        : n === 1
          ? `Rung 1 (Evans–Coleman) has 1 velocity zero and 1 growing mode κ₁ ≈ 2.81055, giving mass-scaling exponent γ = 1/κ₁ ≈ 0.35580.`
          : `${r.nameEn} has ${r.zeros} velocity zeros and ${r.modes.length} growing modes (top mode κ₁ ≈ ${r.modes[0]}). Each step lifts Q_n toward the asymptotic factor ${FULL_TURN.toFixed(2)}.`,
      n === 0
        ? "La solución plana de Friedmann de radiación está en el punto fijo Q₀ = 3/8 = 0.375, con 0 ceros y 0 modos crecientes."
        : n === 1
          ? `El peldaño 1 (Evans–Coleman) tiene 1 cero de velocidad y 1 modo creciente κ₁ ≈ 2.81055, lo que da γ = 1/κ₁ ≈ 0.35580.`
          : `${r.nameEs} tiene ${r.zeros} ceros de velocidad y ${r.modes.length} modos crecientes (modo principal κ₁ ≈ ${r.modes[0]}). Cada paso acerca la razón Q_n al límite ${FULL_TURN.toFixed(2)}.`
    );
  }

  function renderSonic(pal) {
    const es = pg.isEs();
    const ratio = defectOn ? -2.04 : -2.0;
    const ptsGood = integrateOuterOde(-2.0, 9.0, 1200);
    const ptsAct = defectOn ? integrateOuterOde(ratio, 9.0, 1200) : ptsGood;

    buildPanel(svg, 20, 20, 720, 340,
      es ? "HORIZONTE SÓNICO y = 3 · SOLUCIÓN REGULAR VS. DEFECTO DE +2%" : "SONIC HORIZON y = 3 · REGULAR SOLUTION VS. +2% DEFECT", pal);

    const px = 78;
    const py = 64;
    const pw = 626;
    const ph = 232;
    const mapX = (y) => px + ((y - 3.0) / 6.0) * pw;
    const yLo = -1.8;
    const yHi = 0.8;
    const mapY = (val) => {
      const cl = Math.max(yLo, Math.min(yHi, val));
      return py + ph - ((cl - yLo) / (yHi - yLo)) * ph;
    };

    [-1.5, -1.0, -0.5, 0.0, 0.5].forEach((tick) => {
      const gy = mapY(tick);
      svg.appendChild(svgEl("line", { x1: px, y1: gy, x2: px + pw, y2: gy, stroke: pal.rule, "stroke-width": 1, "stroke-dasharray": "3 4" }));
      svg.appendChild(svgEl("text", { x: px - 8, y: gy + 4, fill: pal.slate, "font-size": 10, "text-anchor": "end", "font-family": pal.fontMono }, tick.toFixed(1)));
    });
    [3, 4, 5, 6, 7, 8, 9].forEach((yt) => {
      const gx = mapX(yt);
      svg.appendChild(svgEl("line", { x1: gx, y1: py, x2: gx, y2: py + ph, stroke: yt === 3 ? pal.sienna : pal.rule, "stroke-width": yt === 3 ? 2 : 1 }));
      svg.appendChild(svgEl("text", { x: gx, y: py + ph + 16, fill: pal.slate, "font-size": 10, "text-anchor": "middle", "font-family": pal.fontMono }, yt === 3 ? "y=3" : yt === 9 ? "y=9 (N=3)" : String(yt)));
    });
    svg.appendChild(svgEl("line", { x1: px, y1: py + ph, x2: px + pw, y2: py + ph, stroke: pal.ruleStrong, "stroke-width": 1.4 }));

    const toPath = (arr, field) =>
      arr
        .map((pt, i) => `${i === 0 ? "M" : "L"}${mapX(pt.y).toFixed(1)},${mapY(pt[field]).toFixed(1)}`)
        .join(" ");

    svg.appendChild(svgEl("path", { d: toPath(ptsGood, "u"), fill: "none", stroke: pal.prussian, "stroke-width": 2.4, "stroke-dasharray": defectOn ? "5 4" : "none" }));
    if (defectOn) {
      svg.appendChild(svgEl("path", { d: toPath(ptsAct, "u"), fill: "none", stroke: pal.minium, "stroke-width": 2.8 }));
    }

    const lastGood = ptsGood[ptsGood.length - 1];
    const lastAct = ptsAct[ptsAct.length - 1];
    const tanGood = lastGood.vOverQ;
    const tanAct = lastAct.blewUp ? NaN : lastAct.vOverQ;

    svg.appendChild(svgEl("circle", { cx: mapX(9), cy: mapY(lastGood.u), r: 5, fill: pal.verdigris, stroke: pal.card, "stroke-width": 1.5 }));
    svg.appendChild(svgEl("text", { x: mapX(9) - 10, y: mapY(lastGood.u) - 10, fill: pal.verdigris, "font-size": 10, "font-weight": 700, "text-anchor": "end", "font-family": pal.fontMono },
      `U(9)=${lastGood.u.toFixed(4)} · V/q=${tanGood.toFixed(6)}`));

    svg.appendChild(svgEl("text", { x: px, y: py + ph + 38, fill: defectOn ? pal.minium : pal.verdigris, "font-size": 11, "font-weight": 700, "font-family": pal.fontMono },
      defectOn
        ? (es ? `DEFECTO U/q = −2.04: la solución diverge respecto a la rama regular` : `DEFECT U/q = −2.04: ODE trajectory departs from regular sonic branch`)
        : (es ? `REGULAR U/q = −2.00: V/(w − 3/8) en N = 3 = ${tanGood.toFixed(10)}` : `REGULAR U/q = −2.00: V/(w − 3/8) at N = 3 = ${tanGood.toFixed(10)}`)));

    pg.setReadout([
      ["U/q at y=3", "U/q en y=3", ratio.toFixed(2), defectOn ? "bad" : "good"],
      ["V/q at N=3", "V/q en N=3", Number.isFinite(tanAct) ? tanAct.toFixed(6) : "diverges", defectOn ? "bad" : "good"],
      ["Regular target", "Objetivo regular", "-0.114981", ""],
    ]);
    pg.setInsight(
      defectOn
        ? `Perturbing U/q from -2.00 to -2.04 breaks the cancellation in 1/(3 − y), sending the RK4 curve off the regular branch (N = 3 tangent shifts to ${Number.isFinite(tanAct) ? tanAct.toFixed(4) : "divergence"}).`
        : `At the exact sonic condition U/q = -2.00, the 1/(3 − y) pole cancels cleanly and live RK4 reaches V/(w − 3/8) = ${tanGood.toFixed(6)} at N = 3 (hypergeometric value: -0.114981).`,
      defectOn
        ? `Alterar U/q de -2.00 a -2.04 rompe la cancelación en 1/(3 − y) y desvía la curva RK4 de la rama regular (la tangente en N = 3 pasa a ${Number.isFinite(tanAct) ? tanAct.toFixed(4) : "divergencia"}).`
        : `Con la condición sónica exacta U/q = -2.00, el polo 1/(3 − y) se cancela y el integrador RK4 llega a V/(w − 3/8) = ${tanGood.toFixed(6)} en N = 3 (valor hipergeométrico: -0.114981).`
    );
  }

  function draw() {
    const pal = pg.pal;
    svg.replaceChildren();
    svg.appendChild(svgEl("rect", { x: 0, y: 0, width: VW, height: VH, fill: pal.bg }));
    svg.setAttribute(
      "aria-label",
      pg.L(
        `Radiation collapse interactive SVG chart, mode ${mode}`,
        `Gráfica SVG interactiva de colapso de radiación, modo ${mode}`
      )
    );
    if (mode === "stiffness") renderStiffness(pal);
    else if (mode === "rungs") renderRungs(pal);
    else renderSonic(pal);
  }

  pg.clearBar();
  modeBtns = pg.addToggleGroup({
    options: [
      { id: "stiffness", labelEn: "1 · Stiffness k", labelEs: "1 · Rigidez k" },
      { id: "rungs", labelEn: "2 · Rungs 0–4", labelEs: "2 · Peldaños 0–4" },
      { id: "sonic", labelEn: "3 · Sonic Horizon", labelEs: "3 · Horizonte sónico" },
    ],
    value: mode,
    onChange: (next) => {
      mode = next;
      updateControlsVisibility();
      draw();
    },
  });

  kRange = pg.addRange({
    labelEn: "k = p/ρ",
    labelEs: "k = p/ρ",
    min: 0.02,
    max: 0.88,
    step: 0.005,
    value: kVal,
    formatValue: (v) => v.toFixed(3),
    onInput: (v) => {
      kVal = v;
      draw();
    },
  });

  rungBtns = pg.addToggleGroup({
    options: RUNGS.map((r) => ({ id: r.id, labelEn: r.nameEn, labelEs: r.nameEs })),
    value: String(rungIdx),
    onChange: (next) => {
      rungIdx = Number(next);
      draw();
    },
  });

  defectBtn = pg.addButton({
    labelEn: "Planted defect: OFF (+2%)",
    labelEs: "Defecto plantado: NO (+2%)",
    pressed: false,
    onClick: () => {
      defectOn = !defectOn;
      defectBtn.setPressed(defectOn);
      defectBtn.setLabels(
        defectOn ? "Planted defect: ON (+2%)" : "Planted defect: OFF (+2%)",
        defectOn ? "Defecto plantado: SÍ (+2%)" : "Defecto plantado: NO (+2%)"
      );
      draw();
    },
  });

  pg.onLangChange(() => draw());
  pg.onThemeChange(() => draw());
  updateControlsVisibility();
  draw();
}

export const PLAYGROUNDS = {
  "radiation-collapse-spiral-ladder": mountRadiationCollapse,
};
