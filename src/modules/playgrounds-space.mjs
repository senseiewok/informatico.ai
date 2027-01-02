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

export function integrateOuterOde(irregularMix = 0.0, yEnd = 9.0, steps = 1600) {
  const eps = 1e-3;
  const y0 = 3.0 + eps;
  const z0 = 1.0 - y0 / 3.0;
  // 7-term regular Frobenius series H_reg(z0) for 2F1((5+i sqrt(47))/4, (5-i sqrt(47))/4; 2; z)
  let hReg = 1.0;
  let hpReg = 0.0;
  let term = 1.0;
  for (let n = 1; n <= 7; n++) {
    const num = (n - 1) * (n - 1) + 2.5 * (n - 1) + 4.5;
    term *= (num * z0) / (n * (n + 1));
    hReg += term;
    hpReg += (n / z0) * term;
  }
  let u = 2.0 * y0 * z0 * hReg;
  const duDz = 6.0 * ((1.0 - 2.0 * z0) * hReg + z0 * (1.0 - z0) * hpReg);
  let qq = (-u - ((3.0 - y0) / y0) * ((1.0 - z0) * duDz + 0.5 * u)) / 4.0;

  if (irregularMix !== 0.0) {
    // Second Frobenius solution at sonic horizon y = 3 (z = 0): z H_irr(z) = 1 + 3 z ln|z| H_reg(z),
    // which leaves (U(3), q(3)) nonzero with lim_{y->3+} U/q = -4 instead of the regular slope -2.
    const lnz = Math.log(Math.abs(z0));
    const zHirr = 1.0 + 3.0 * z0 * lnz * hReg;
    const dzHirr = 3.0 * ((lnz + 1.0) * hReg + z0 * lnz * hpReg);
    const uIrr = 2.0 * y0 * zHirr;
    const duIrrDz = 6.0 * (-zHirr + (1.0 - z0) * dzHirr);
    const qIrr = (-uIrr - ((3.0 - y0) / y0) * ((1.0 - z0) * duIrrDz + 0.5 * uIrr)) / 4.0;
    u += irregularMix * uIrr;
    qq += irregularMix * qIrr;
  }

  // Integrate in s = ln(y - 3), so dy/ds = y - 3 = exp(s) cancels the 1/(3 - y) sonic-pole stiffness.
  const rhsS = (s, uu, qv) => {
    const dy = Math.exp(s);
    const y = 3.0 + dy;
    const us = (0.5 * uu * dy - y * (4.0 * qv + uu)) / y;
    const qs = ((-15.0 * uu) / 8.0 + 2.0 * y * qv + (9.0 * y * uu) / 8.0) / y;
    return [us, qs];
  };

  const s0 = Math.log(eps);
  const s1 = Math.log(Math.max(eps * 2, yEnd - 3.0));
  const ds = (s1 - s0) / steps;
  let s = s0;
  const pts = [{ y: y0, u, q: qq, vOverQ: qq !== 0 ? u / (Math.sqrt(y0) * qq) : Number.NaN }];
  const sampleEvery = Math.max(1, Math.floor(steps / 160));

  for (let i = 1; i <= steps; i++) {
    const [k1u, k1q] = rhsS(s, u, qq);
    const [k2u, k2q] = rhsS(s + 0.5 * ds, u + 0.5 * ds * k1u, qq + 0.5 * ds * k1q);
    const [k3u, k3q] = rhsS(s + 0.5 * ds, u + 0.5 * ds * k2u, qq + 0.5 * ds * k2q);
    const [k4u, k4q] = rhsS(s + ds, u + ds * k3u, qq + ds * k3q);
    u += (ds / 6) * (k1u + 2 * k2u + 2 * k3u + k4u);
    qq += (ds / 6) * (k1q + 2 * k2q + 2 * k3q + k4q);
    s += ds;
    const y = 3.0 + Math.exp(s);
    if (!Number.isFinite(u) || !Number.isFinite(qq) || Math.abs(u) > 1e6 || Math.abs(qq) > 1e6) {
      pts.push({
        y,
        u: Math.max(-1e6, Math.min(1e6, u || 0)),
        q: Math.max(-1e6, Math.min(1e6, qq || 0)),
        vOverQ: Number.NaN,
        blewUp: true,
      });
      break;
    }
    if (i % sampleEvery === 0 || i === steps) {
      pts.push({ y, u, q: qq, vOverQ: qq !== 0 ? u / (Math.sqrt(y) * qq) : Number.NaN });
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
  const stageStack = document.createElement("div");
  stageStack.className = "tp-space-stage-stack tp-space-pg-stack";
  const svg = svgEl("svg", {
    class: "tp-space-svg-stage",
    viewBox: `0 0 ${VW} ${VH}`,
    role: "img",
    "aria-label": "Interactive radiation collapse spiral ladder figure",
  });
  const glWrap = document.createElement("div");
  glWrap.className = "tp-space-gl-wrap";
  glWrap.setAttribute("tabindex", "0");
  glWrap.setAttribute("role", "region");
  glWrap.setAttribute("aria-label", "Interactive 3D radiation collapse metric and sonic cone");
  glWrap.hidden = true;
  const glCanvas = document.createElement("canvas");
  glCanvas.className = "tp-space-gl-canvas";
  glCanvas.setAttribute("width", String(VW));
  glCanvas.setAttribute("height", String(VH));
  glWrap.appendChild(glCanvas);
  stageStack.appendChild(svg);
  stageStack.appendChild(glWrap);
  svgHost.replaceChildren(stageStack);

  let viewMode = "2d"; // "2d" | "3d"
  let glCtrl = null;
  let glLoading = false;
  let userPaused = false;
  let viewBtns = null;
  let pauseBtn = null;
  let resetBtn = null;

  let modeBtns = null;
  let rungBtns = null;
  let kRange = null;
  let defectBtn = null;

  function syncPauseResetBtns() {
    const show3d = viewMode === "3d";
    if (pauseBtn && pauseBtn.el) {
      pauseBtn.el.hidden = !show3d;
      pauseBtn.el.disabled = !show3d || Boolean(glCtrl && glCtrl.isFrozen && glCtrl.isFrozen());
      pauseBtn.setPressed(userPaused);
      pauseBtn.setLabels(userPaused ? "▶ Play" : "⏸ Pause", userPaused ? "▶ Reanudar" : "⏸ Pausar");
    }
    if (resetBtn && resetBtn.el) {
      resetBtn.el.hidden = !show3d;
      resetBtn.el.disabled = !show3d;
    }
  }

  function syncGlState() {
    if (glCtrl && glCtrl.ready) {
      glCtrl.setState({
        mode: 0,
        kVal,
        rungIdx,
        defectMix: defectOn ? 0.05 : 0.0,
      });
    }
  }

  function applyViewMode(next) {
    viewMode = next === "3d" ? "3d" : "2d";
    stageStack.setAttribute("data-space-view", viewMode);
    if (viewBtns) viewBtns.setValue(viewMode);
    const glAria = pg.L(
      "Interactive 3D radiation collapse metric and sonic cone. Drag or use arrow keys to orbit, plus or minus to zoom, R to reset, Space to pause.",
      "Métrica 3D interactiva del colapso de radiación y cono sónico. Arrastra o usa flechas para orbitar, más o menos para acercar, R para reiniciar, Espacio para pausar."
    );
    glWrap.setAttribute("aria-label", glAria);
    if (viewMode === "3d") {
      const prefersReduced =
        typeof window !== "undefined" &&
        window.matchMedia &&
        window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (prefersReduced && !glCtrl) userPaused = true;
      glWrap.hidden = false;
      svg.classList.add("is-stage-inactive");
      if (glCtrl && glCtrl.ready) {
        syncGlState();
        glCtrl.setPaused(userPaused || Boolean(glCtrl.isFrozen && glCtrl.isFrozen()));
      } else if (!glLoading) {
        glLoading = true;
        import("./space-observatory.mjs")
          .then((mod) => {
            glLoading = false;
            if (viewMode !== "3d" || !glWrap.isConnected) return;
            glCtrl = mod.mountSpaceObservatory(glWrap, {
              mode: 0,
              kVal,
              rungIdx,
              defectMix: defectOn ? 0.05 : 0.0,
              paused: userPaused,
              onPauseChange: (p) => {
                userPaused = Boolean(p);
                syncPauseResetBtns();
              },
              onFallback: () => {
                applyViewMode("2d");
              },
            });
            if (!glCtrl.ready) {
              applyViewMode("2d");
            } else {
              userPaused = Boolean(glCtrl.isPaused());
              syncPauseResetBtns();
            }
          })
          .catch(() => {
            glLoading = false;
            applyViewMode("2d");
          });
      }
    } else {
      glWrap.hidden = true;
      svg.classList.remove("is-stage-inactive");
      if (glCtrl && glCtrl.ready) glCtrl.setPaused(true);
    }
    syncPauseResetBtns();
  }

  function updateControlsVisibility() {
    const showStiffness = mode === "stiffness";
    if (kRange && kRange.input) {
      kRange.input.disabled = !showStiffness;
      if (kRange.input.parentElement) {
        kRange.input.parentElement.hidden = !showStiffness;
      }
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
      svg.appendChild(svgEl("text", { x: 34, y: 344, fill: pal.graphite, "font-size": 10, "font-family": pal.fontMono },
        es
          ? `Esquema · ${r.zeros} ${r.zeros === 1 ? "cero" : "ceros"} de velocidad (rojo)`
          : `Schematic · ${r.zeros} velocity ${r.zeros === 1 ? "zero" : "zeros"} (red)`));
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
    const irrMix = defectOn ? 0.05 : 0.0;
    const ptsGood = integrateOuterOde(0.0, 9.0, 1600);
    const ptsAct = defectOn ? integrateOuterOde(irrMix, 9.0, 1600) : ptsGood;

    buildPanel(svg, 20, 20, 720, 340,
      es ? "HORIZONTE SÓNICO y = 3 · RAMA REGULAR (δ = 0) VS. MODO IRREGULAR (δ = 0.05)" : "SONIC HORIZON y = 3 · REGULAR BRANCH (δ = 0) VS. IRREGULAR MODE (δ = 0.05)", pal);

    const px = 78;
    const py = 64;
    const pw = 626;
    const ph = 232;
    const mapX = (y) => px + ((y - 3.0) / 6.0) * pw;
    const yLo = -2.2;
    const yHi = 0.8;
    const mapY = (val) => {
      const cl = Math.max(yLo, Math.min(yHi, val));
      return py + ph - ((cl - yLo) / (yHi - yLo)) * ph;
    };

    [-2.0, -1.5, -1.0, -0.5, 0.0, 0.5].forEach((tick) => {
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
    const tanGood = lastGood && Number.isFinite(lastGood.vOverQ) ? lastGood.vOverQ : Number.NaN;
    const tanAct = lastAct && !lastAct.blewUp && Number.isFinite(lastAct.vOverQ) ? lastAct.vOverQ : Number.NaN;
    const startAct = ptsAct[0];
    const startRatio = startAct && startAct.q !== 0 ? startAct.u / startAct.q : Number.NaN;
    const tanGoodStr = Number.isFinite(tanGood) ? tanGood.toFixed(6) : (es ? "diverge" : "diverges");
    const tanGoodLong = Number.isFinite(tanGood) ? tanGood.toFixed(10) : (es ? "diverge" : "diverges");
    const tanActStr = Number.isFinite(tanAct) ? tanAct.toFixed(6) : (es ? "diverge" : "diverges");

    svg.appendChild(svgEl("circle", { cx: mapX(9), cy: mapY(lastGood.u), r: 5, fill: pal.verdigris, stroke: pal.card, "stroke-width": 1.5 }));
    svg.appendChild(svgEl("text", { x: mapX(9) - 10, y: mapY(lastGood.u) - 10, fill: pal.verdigris, "font-size": 10, "font-weight": 700, "text-anchor": "end", "font-family": pal.fontMono },
      `U(9)=${lastGood.u.toFixed(4)} · V/q=${tanGoodStr}`));
    if (defectOn && lastAct) {
      svg.appendChild(svgEl("circle", { cx: mapX(lastAct.y), cy: mapY(lastAct.u), r: 5, fill: pal.minium, stroke: pal.card, "stroke-width": 1.5 }));
      svg.appendChild(svgEl("text", { x: mapX(lastAct.y) - 10, y: mapY(lastAct.u) - 10, fill: pal.minium, "font-size": 10, "font-weight": 700, "text-anchor": "end", "font-family": pal.fontMono },
        `U(9)=${lastAct.u.toFixed(4)} · V/q=${tanActStr}`));
    }

    svg.appendChild(svgEl("text", { x: px, y: py + ph + 38, fill: defectOn ? pal.minium : pal.verdigris, "font-size": 11, "font-weight": 700, "font-family": pal.fontMono },
      defectOn
        ? (es ? `MODO IRREGULAR δ = 0.05 (U/q → −4): V/q en N = 3 = ${tanActStr}` : `IRREGULAR MODE δ = 0.05 (U/q → −4): V/q at N = 3 = ${tanActStr}`)
        : (es ? `RAMA REGULAR δ = 0 (U/q → −2): V/(w − 3/8) en N = 3 = ${tanGoodLong}` : `REGULAR BRANCH δ = 0 (U/q → −2): V/(w − 3/8) at N = 3 = ${tanGoodLong}`)));

    pg.setReadout([
      ["U/q at y=3.001", "U/q en y=3.001", Number.isFinite(startRatio) ? startRatio.toFixed(3) : (es ? "diverge" : "diverges"), defectOn ? "bad" : "good"],
      ["V/q at N=3", "V/q en N=3", tanActStr, defectOn ? "bad" : "good"],
      ["Regular target", "Objetivo regular", "-0.114981", ""],
    ]);
    pg.setInsight(
      defectOn
        ? `Mixing δ = 0.05 of the logarithmic Frobenius shock mode switches the sonic slope from U/q → −2 to U/q → −4 (starting at ${Number.isFinite(startRatio) ? startRatio.toFixed(3) : "divergence"}) and flips the N = 3 tangent to ${tanActStr}.`
        : `On the regular sonic branch (δ = 0, U/q → −2), the 1/(3 − y) pole cancels cleanly and log-step RK4 reaches V/(w − 3/8) = ${tanGoodStr} at N = 3 (hypergeometric value: -0.114981).`,
      defectOn
        ? `Mezclar δ = 0.05 del modo logarítmico de Frobenius cambia la pendiente sónica de U/q → −2 a U/q → −4 (inicio en ${Number.isFinite(startRatio) ? startRatio.toFixed(3) : "divergencia"}) e invierte la tangente en N = 3 a ${tanActStr}.`
        : `En la rama sónica regular (δ = 0, U/q → −2), el polo 1/(3 − y) se cancela y RK4 logarítmico llega a V/(w − 3/8) = ${tanGoodStr} en N = 3 (valor hipergeométrico: -0.114981).`
    );
  }

  function draw() {
    const pal = pg.pal;
    svg.replaceChildren();
    svg.appendChild(svgEl("rect", { x: 0, y: 0, width: VW, height: VH, fill: pal.bg }));
    const modeLabelEn = mode === "stiffness" ? "stiffness k" : mode === "rungs" ? "rungs 0–4" : "sonic horizon";
    const modeLabelEs = mode === "stiffness" ? "rigidez k" : mode === "rungs" ? "peldaños 0–4" : "horizonte sónico";
    svg.setAttribute(
      "aria-label",
      pg.L(
        `Radiation collapse interactive SVG chart, mode ${modeLabelEn}`,
        `Gráfica SVG interactiva de colapso de radiación, modo ${modeLabelEs}`
      )
    );
    if (mode === "stiffness") renderStiffness(pal);
    else if (mode === "rungs") renderRungs(pal);
    else renderSonic(pal);
    syncGlState();
  }

  pg.clearBar();
  viewBtns = pg.addToggleGroup({
    options: [
      { id: "2d", labelEn: "2D Exact Charts", labelEs: "Gráficas 2D Exactas" },
      { id: "3d", labelEn: "3D Metric & Sonic Cone", labelEs: "Métrica 3D y Cono Sónico" },
    ],
    value: viewMode,
    onChange: (next) => {
      applyViewMode(next);
    },
  });

  pauseBtn = pg.addButton({
    labelEn: "⏸ Pause",
    labelEs: "⏸ Pausar",
    pressed: false,
    onClick: () => {
      if (!glCtrl || (glCtrl.isFrozen && glCtrl.isFrozen())) return;
      userPaused = !glCtrl.isPaused();
      glCtrl.setPaused(userPaused);
      syncPauseResetBtns();
    },
  });

  resetBtn = pg.addButton({
    labelEn: "↺ Reset 3D",
    labelEs: "↺ Reiniciar 3D",
    onClick: () => {
      if (glCtrl && glCtrl.ready) glCtrl.resetCamera();
    },
  });
  pauseBtn.el.classList.add("tp-space-pill");
  resetBtn.el.classList.add("tp-space-pill");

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
    labelEn: "Regular sonic branch (δ = 0, U/q → −2)",
    labelEs: "Rama sónica regular (δ = 0, U/q → −2)",
    pressed: false,
    onClick: () => {
      defectOn = !defectOn;
      defectBtn.setPressed(defectOn);
      defectBtn.setLabels(
        defectOn ? "Irregular sonic mode (δ = 0.05, U/q → −4)" : "Regular sonic branch (δ = 0, U/q → −2)",
        defectOn ? "Modo sónico irregular (δ = 0.05, U/q → −4)" : "Rama sónica regular (δ = 0, U/q → −2)"
      );
      draw();
    },
  });

  pg.onLangChange(() => {
    const glAria = pg.L(
      "Interactive 3D radiation collapse metric and sonic cone. Drag or use arrow keys to orbit, plus or minus to zoom, R to reset, Space to pause.",
      "Métrica 3D interactiva del colapso de radiación y cono sónico. Arrastra o usa flechas para orbitar, más o menos para acercar, R para reiniciar, Espacio para pausar."
    );
    glWrap.setAttribute("aria-label", glAria);
    syncPauseResetBtns();
    draw();
  });
  pg.onThemeChange(() => {
    draw();
    if (glCtrl && glCtrl.ready) glCtrl.redraw();
  });
  updateControlsVisibility();
  draw();
  applyViewMode("2d");
}

// ---------- S.02: Lunar South Pole Base, Oxygen ISRU, Funicular Vaults & 1/6-g Mobility ----------

export const G_MOON = 1.625;
export const SIGMA_SB = 5.670374419e-8;
export const F_O_ILMENITE = 15.999 / (55.845 + 47.867 + 3 * 15.999);

export function computeLunarIsru({
  o2Target = 10.0,
  fIlm = 0.08,
  etaRed = 0.45,
  fOBulk = 0.43,
  etaMre = 0.65,
  etaIllum = 0.86,
  etaRt = 0.55,
} = {}) {
  const yH2 = F_O_ILMENITE * fIlm * etaRed;
  const yMre = fOBulk * etaMre;
  const eThermRegKwh = (1050.0 * 1600.0 + 4.2e5) / 3.6e6;
  const eMre = 12.8 + eThermRegKwh / Math.max(yMre, 1e-6);
  const eH2 = 16.5 + 0.08 / Math.max(yH2, 1e-6);
  const mRegH2 = o2Target / Math.max(yH2, 1e-6);
  const mRegMre = o2Target / Math.max(yMre, 1e-6);
  const pAvgMre = (o2Target * eMre) / 24.0;
  const pSolarMre = (pAvgMre * (1.0 + (1.0 - etaIllum) * (1.0 / etaRt - 1.0))) / etaIllum;
  return { fOIlmenite: F_O_ILMENITE, yH2, yMre, eThermRegKwh, eMre, eH2, mRegH2, mRegMre, pAvgMre, pSolarMre };
}

export function computeLunarVault({
  rhoReg = 1800.0,
  hReg = 2.5,
  spanM = 8.0,
  riseM = 3.2,
  thicknessM = 0.72,
  pHabKpa = 68.0,
  bladderDecoupled = true,
  asymEccRatio = 0.08,
} = {}) {
  const shieldGCm2 = (rhoReg * hReg) / 10.0;
  const qRegKpa = (rhoReg * G_MOON * hReg) / 1000.0;
  const h0KnM = (qRegKpa * spanM * spanM) / (8.0 * riseM);
  const netUpliftKpa = bladderDecoupled ? 0.0 : pHabKpa - qRegKpa;
  const eccM = asymEccRatio * thicknessM;
  const kernLimitM = thicknessM / 6.0;
  return { shieldGCm2, qRegKpa, h0KnM, netUpliftKpa, eccM, kernLimitM, middleThirdOk: Math.abs(eccM) <= kernLimitM + 1e-12 };
}

export function computeLunarFarming({
  crewN = 4,
  canopyM2 = 160.0,
  o2RateG = 21.0,
  kcalRate = 48.0,
  ledWm2 = 260.0,
  tRadK = 285.0,
  tSinkK = 95.0,
  fSpace = 0.72,
  epsRad = 0.90,
  etaFin = 0.85,
  bioEnthalpyW = 340.0,
} = {}) {
  const o2Closure = Math.min(1.0, ((canopyM2 * o2RateG) / 1000.0) / Math.max(crewN * 0.84, 1e-6));
  const kcalClosure = Math.min(1.0, (canopyM2 * kcalRate) / Math.max(crewN * 2400.0, 1e-6));
  const pLedW = canopyM2 * ledWm2;
  const qRejW = Math.max(0.0, pLedW + crewN * 120.0 - bioEnthalpyW);
  const fluxWm2 = etaFin * fSpace * epsRad * SIGMA_SB * (Math.pow(tRadK, 4) - Math.pow(tSinkK, 4));
  const aRadM2 = qRejW / Math.max(fluxWm2, 1e-6);
  return { o2Closure, kcalClosure, pLedKw: pLedW / 1000.0, qRejKw: qRejW / 1000.0, fluxWm2, aRadM2 };
}

export function computeLunarMobility({
  massKg = 1600.0,
  nWheels = 4,
  wheelBM = 0.40,
  wheelRM = 0.52,
  slopeDeg = 10.0,
  crestRM = 28.0,
  speedMs = 3.0,
  slip = 0.15,
  hopV0 = 6.0,
  hopDeg = 35.0,
} = {}) {
  const th = (slopeDeg * Math.PI) / 180.0;
  const phi = (32.0 * Math.PI) / 180.0;
  const kPhi = 8.2e5;
  const cPa = 650.0;
  const kShear = 0.025;
  const vCrit = Math.sqrt(Math.max(0.0, G_MOON * crestRM * Math.cos(th)));
  const nWheel = Math.max(0.0, (massKg / nWheels) * (G_MOON * Math.cos(th) - (speedMs * speedMs) / Math.max(crestRM, 1e-3)));
  // Bekker n = 1 parabolic contact-arc integral: N_w = (2/3) b k_phi sqrt(2 R) z_0^(3/2)
  const denom = Math.max(1.0, (2.0 / 3.0) * kPhi * wheelBM * Math.sqrt(2.0 * wheelRM));
  const z0M = nWheel > 0.0 ? Math.pow(nWheel / denom, 2.0 / 3.0) : 0.0;
  const rC = (wheelBM * kPhi * z0M * z0M) / 2.0;
  const contactL = Math.sqrt(Math.max(0.0, 2.0 * wheelRM * z0M));
  const aContact = wheelBM * contactL;
  const jh = contactL > 0.0 ? 1.0 - (kShear / Math.max(slip * contactL, 1e-6)) * (1.0 - Math.exp(-(slip * contactL) / kShear)) : 0.0;
  const thrust = (aContact * cPa + nWheel * Math.tan(phi)) * Math.max(0.0, jh);
  const dpTotalN = nWheels * (thrust - rC) - massKg * G_MOON * Math.sin(th);
  const dHopM = (hopV0 * hopV0 * Math.sin((2.0 * hopDeg * Math.PI) / 180.0)) / G_MOON;
  return { vCrit, nWheel, z0M, rC, dpTotalN, dHopM };
}

function mountLunarBase(pg) {
  let tab = "isru"; // "isru" | "vault" | "farm" | "mobility"
  let o2Target = 10.0;
  let hReg = 2.5;
  let pHabKpa = 68.0;
  let canopyM2 = 160.0;
  let speedMs = 3.0;
  let defectOn = false;
  let viewMode = "2d";
  let userPaused = false;
  let glCtrl = null;
  let glLoading = false;

  const stageStack = document.createElement("div");
  stageStack.className = "tp-space-stage-stack tp-space-pg-stack";
  const svg = svgEl("svg", {
    class: "tp-space-svg-stage",
    viewBox: `0 0 ${VW} ${VH}`,
    role: "img",
    "aria-label": "Interactive lunar base parametric engineering chart",
  });
  const glWrap = document.createElement("div");
  glWrap.className = "tp-space-gl-wrap";
  glWrap.setAttribute("tabindex", "0");
  glWrap.setAttribute("role", "region");
  glWrap.hidden = true;
  const glCanvas = document.createElement("canvas");
  glCanvas.className = "tp-space-gl-canvas";
  glCanvas.setAttribute("width", String(VW));
  glCanvas.setAttribute("height", String(VH));
  glWrap.appendChild(glCanvas);
  stageStack.appendChild(svg);
  stageStack.appendChild(glWrap);
  pg.svgHost.replaceChildren(stageStack);

  let viewBtns = null;
  let pauseBtn = null;
  let resetBtn = null;
  let tabBtns = null;
  let o2Range = null;
  let hRange = null;
  let canopyRange = null;
  let speedRange = null;
  let hopBtn = null;
  let hopOn = true;
  let defectBtn = null;

  function syncPauseResetBtns() {
    const show3d = viewMode === "3d";
    if (pauseBtn && pauseBtn.el) {
      pauseBtn.el.hidden = !show3d;
      pauseBtn.el.disabled = !show3d || Boolean(glCtrl && glCtrl.isFrozen && glCtrl.isFrozen());
      pauseBtn.setPressed(userPaused);
      pauseBtn.setLabels(userPaused ? "▶ Play" : "⏸ Pause", userPaused ? "▶ Reanudar" : "⏸ Pausar");
    }
    if (hopBtn && hopBtn.el) {
      hopBtn.el.hidden = !show3d;
      hopBtn.setPressed(hopOn);
    }
    if (resetBtn && resetBtn.el) {
      resetBtn.el.hidden = !show3d;
      resetBtn.el.disabled = !show3d;
    }
  }

  function syncGlState() {
    if (glCtrl && glCtrl.ready) {
      glCtrl.setState({
        mode: 3,
        kVal: Math.max(0.05, Math.min(1.0, canopyM2 / 260.0)),
        rungIdx: Math.round(speedMs),
        defectMix: defectOn ? 0.05 : 0.0,
      });
    }
  }

  function syncAriaLabels() {
    const tabLabelEn =
      tab === "isru" ? "oxygen ISRU" : tab === "vault" ? "funicular vault" : tab === "farm" ? "farming and radiators" : "1/6-g mobility";
    const tabLabelEs =
      tab === "isru" ? "oxígeno ISRU" : tab === "vault" ? "bóveda funicular" : tab === "farm" ? "cultivo y radiadores" : "movilidad 1/6 g";
    svg.setAttribute(
      "aria-label",
      pg.L(
        `Interactive lunar base parametric engineering chart, tab ${tabLabelEn}`,
        `Gráfica paramétrica interactiva de base lunar, pestaña ${tabLabelEs}`
      )
    );
    glWrap.setAttribute(
      "aria-label",
      pg.L(
        "Interactive 3D lunar base and 1/6-g rover concept. Drag or use arrow keys to orbit, plus or minus to zoom, R to reset, Space to pause.",
        "Concepto 3D interactivo de base lunar y vehículo 1/6 g. Arrastra o usa flechas para orbitar, más o menos para acercar, R para reiniciar, Espacio para pausar."
      )
    );
  }

  function applyViewMode(next) {
    viewMode = next === "3d" ? "3d" : "2d";
    stageStack.setAttribute("data-space-view", viewMode);
    if (viewBtns) viewBtns.setValue(viewMode);
    syncAriaLabels();
    if (viewMode === "3d") {
      const prefersReduced =
        typeof window !== "undefined" &&
        window.matchMedia &&
        window.matchMedia("(prefers-reduced-motion: reduce)").matches;
      if (prefersReduced && !glCtrl) userPaused = true;
      glWrap.hidden = false;
      svg.classList.add("is-stage-inactive");
      if (glCtrl && glCtrl.ready) {
        syncGlState();
        glCtrl.setPaused(userPaused || Boolean(glCtrl.isFrozen && glCtrl.isFrozen()));
      } else if (!glLoading) {
        glLoading = true;
        import("./space-observatory.mjs")
          .then((mod) => {
            glLoading = false;
            if (viewMode !== "3d" || !glWrap.isConnected) return;
            glCtrl = mod.mountSpaceObservatory(glWrap, {
              mode: 3,
              hop: hopOn,
              kVal: canopyM2 / 260.0,
              defectMix: defectOn ? 0.05 : 0.0,
              paused: userPaused,
              onPauseChange: (p) => {
                userPaused = Boolean(p);
                syncPauseResetBtns();
              },
              onFallback: () => applyViewMode("2d"),
            });
            if (!glCtrl.ready) applyViewMode("2d");
            else {
              userPaused = Boolean(glCtrl.isPaused());
              syncPauseResetBtns();
            }
          })
          .catch(() => {
            glLoading = false;
            applyViewMode("2d");
          });
      }
    } else {
      glWrap.hidden = true;
      svg.classList.remove("is-stage-inactive");
      if (glCtrl && glCtrl.ready) glCtrl.setPaused(true);
    }
    syncPauseResetBtns();
  }

  function updateVisibility() {
    if (o2Range?.input?.parentElement) o2Range.input.parentElement.hidden = tab !== "isru";
    if (hRange?.input?.parentElement) hRange.input.parentElement.hidden = tab !== "vault";
    if (defectBtn?.el) defectBtn.el.hidden = tab !== "vault";
    if (canopyRange?.input?.parentElement) canopyRange.input.parentElement.hidden = tab !== "farm";
    if (speedRange?.input?.parentElement) speedRange.input.parentElement.hidden = tab !== "mobility";
  }

  function draw() {
    const pal = pg.pal;
    const es = pg.isEs();
    svg.replaceChildren();
    svg.appendChild(svgEl("rect", { x: 0, y: 0, width: VW, height: VH, fill: pal.bg }));
    syncAriaLabels();

    if (tab === "isru") {
      const r = computeLunarIsru({ o2Target });
      buildPanel(svg, 20, 20, 440, 340, es ? "OXÍGENO ISRU · ENERGÍA Y EXCAVACIÓN DIARIA" : "OXYGEN ISRU · ENERGY & DAILY EXCAVATION", pal);
      const bars = [
        [es ? "MRE (silicatos)" : "MRE (silicates)", r.eMre, pal.prussian, `${r.eMre.toFixed(1)} kWh/kg`],
        [es ? "H₂ (ilmenita 8%)" : "H₂ (8% ilmenite)", r.eH2, pal.sienna, `${r.eH2.toFixed(1)} kWh/kg`],
      ];
      bars.forEach(([lbl, val, col, txt], i) => {
        const y = 104 + i * 94;
        const w = Math.min(310, (val / 45.0) * 310);
        svg.appendChild(svgEl("text", { x: 40, y: y - 10, fill: pal.ink, "font-size": 11, "font-weight": 700, "font-family": pal.fontMono }, lbl));
        svg.appendChild(svgEl("rect", { x: 40, y, width: 310, height: 28, fill: pal.deep }));
        svg.appendChild(svgEl("rect", { x: 40, y, width: w, height: 28, fill: col }));
        svg.appendChild(svgEl("text", { x: 360, y: y + 18, fill: pal.ink, "font-size": 10, "font-family": pal.fontMono }, txt));
      });
      svg.appendChild(svgEl("text", { x: 40, y: 292, fill: pal.slate, "font-size": 10, "font-family": pal.fontMono },
        `${es ? "Fracción O ilmenita" : "FeTiO₃ O fraction"}: ${(r.fOIlmenite * 100).toFixed(3)}% (15.999 / 151.709)`));
      svg.appendChild(svgEl("text", { x: 40, y: 316, fill: pal.verdigris, "font-size": 11, "font-weight": 700, "font-family": pal.fontMono },
        `${es ? "Arreglo solar polar (86% sol)" : "Polar solar array (86% sun)"}: ${r.pSolarMre.toFixed(2)} kW`));

      buildPanel(svg, 476, 20, 264, 340, es ? "MASA DE REGOLITO / DÍA" : "REGOLITH EXCAVATION / DAY", pal);
      const maxM = Math.max(200, r.mRegH2);
      const mh1 = Math.min(200, (r.mRegMre / maxM) * 200);
      const mh2 = Math.min(200, (r.mRegH2 / maxM) * 200);
      svg.appendChild(svgEl("rect", { x: 526, y: 276 - mh1, width: 58, height: Math.max(4, mh1), fill: pal.prussian }));
      svg.appendChild(svgEl("rect", { x: 626, y: 276 - mh2, width: 58, height: Math.max(4, mh2), fill: pal.sienna }));
      svg.appendChild(svgEl("text", { x: 555, y: 296, "text-anchor": "middle", fill: pal.ink, "font-size": 10, "font-family": pal.fontMono }, "MRE"));
      svg.appendChild(svgEl("text", { x: 655, y: 296, "text-anchor": "middle", fill: pal.ink, "font-size": 10, "font-family": pal.fontMono }, "H₂"));
      svg.appendChild(svgEl("text", { x: 555, y: 268 - mh1, "text-anchor": "middle", fill: pal.ink, "font-size": 9, "font-family": pal.fontMono }, `${r.mRegMre.toFixed(0)} kg`));
      svg.appendChild(svgEl("text", { x: 655, y: 268 - mh2, "text-anchor": "middle", fill: pal.ink, "font-size": 9, "font-family": pal.fontMono }, `${r.mRegH2.toFixed(0)} kg`));
      pg.setReadout([
        ["O₂ target", "Meta O₂", `${o2Target.toFixed(1)} kg/d`, ""],
        ["MRE regolith", "Regolito MRE", `${r.mRegMre.toFixed(1)} kg/d`, "good"],
        ["H₂ regolith", "Regolito H₂", `${r.mRegH2.toFixed(0)} kg/d`, ""],
        ["Polar solar", "Solar polar", `${r.pSolarMre.toFixed(2)} kW`, ""],
      ]);
      pg.setInsight(
        `For ${o2Target.toFixed(1)} kg O₂/day, bulk silicate MRE excavates ${r.mRegMre.toFixed(1)} kg/day (${r.eMre.toFixed(1)} kWh/kg O₂, ${r.pSolarMre.toFixed(2)} kW polar solar at 86% illumination) vs ${r.mRegH2.toFixed(0)} kg/day for 8% ilmenite H₂ reduction.`,
        `Para ${o2Target.toFixed(1)} kg O₂/día, MRE excava ${r.mRegMre.toFixed(1)} kg/día (${r.eMre.toFixed(1)} kWh/kg O₂, ${r.pSolarMre.toFixed(2)} kW solares al 86% de sol) frente a ${r.mRegH2.toFixed(0)} kg/día con reducción H₂ al 8% de ilmenita.`
      );
    } else if (tab === "vault") {
      const v = computeLunarVault({ hReg, pHabKpa, bladderDecoupled: !defectOn, asymEccRatio: defectOn ? 0.28 : 0.08 });
      buildPanel(svg, 20, 20, 720, 340, es ? "BÓVEDA FUNICULAR · PARADOJA DE LEVANTAMIENTO 1/6 g" : "FUNICULAR VAULT · 1/6-g UPLIFT PARADOX & SHIELD", pal);
      // Draw parabolic arch + inner bladder + thrust line
      let outerD = "", innerD = "", thrustD = "";
      for (let i = 0; i <= 40; i++) {
        const u = -1 + 2 * (i / 40);
        const ax = 260 + u * 185;
        const yIn = 278 - 140 * (1 - u * u);
        const yOut = yIn - (20 + hReg * 10);
        const yTh = yIn - (12 + hReg * 4.5 + (defectOn ? 24.0 * u * (1 - 0.15 * u * u) - 8.0 : 0.0));
        outerD += `${i === 0 ? "M" : "L"}${ax.toFixed(1)},${yOut.toFixed(1)} `;
        innerD += `${i === 0 ? "M" : "L"}${ax.toFixed(1)},${yIn.toFixed(1)} `;
        thrustD += `${i === 0 ? "M" : "L"}${ax.toFixed(1)},${yTh.toFixed(1)} `;
      }
      svg.appendChild(svgEl("path", { d: outerD, fill: "none", stroke: pal.slate, "stroke-width": 10 }));
      svg.appendChild(svgEl("path", { d: innerD, fill: "none", stroke: defectOn ? pal.minium : pal.prussian, "stroke-width": 3.5 }));
      svg.appendChild(svgEl("path", { d: thrustD, fill: "none", stroke: defectOn ? pal.minium : pal.verdigris, "stroke-width": 2.2, "stroke-dasharray": "6 4" }));
      svg.appendChild(svgEl("line", { x1: 42, y1: 278, x2: 478, y2: 278, stroke: pal.ruleStrong, "stroke-width": 1.6 }));

      // Pressure comparison bars on right
      const barBase = 278;
      const hRegPx = Math.min(180, (v.qRegKpa / 80.0) * 180);
      const hHabPx = Math.min(180, (pHabKpa / 80.0) * 180);
      svg.appendChild(svgEl("rect", { x: 525, y: barBase - hRegPx, width: 64, height: Math.max(4, hRegPx), fill: pal.verdigris }));
      svg.appendChild(svgEl("rect", { x: 618, y: barBase - hHabPx, width: 64, height: Math.max(4, hHabPx), fill: defectOn ? pal.minium : pal.sienna }));
      svg.appendChild(svgEl("text", { x: 557, y: barBase + 16, "text-anchor": "middle", fill: pal.ink, "font-size": 10, "font-family": pal.fontMono }, "q_reg"));
      svg.appendChild(svgEl("text", { x: 650, y: barBase + 16, "text-anchor": "middle", fill: pal.ink, "font-size": 10, "font-family": pal.fontMono }, "P_hab"));
      svg.appendChild(svgEl("text", { x: 557, y: barBase - hRegPx - 6, "text-anchor": "middle", fill: pal.ink, "font-size": 10, "font-family": pal.fontMono }, `${v.qRegKpa.toFixed(2)} kPa`));
      svg.appendChild(svgEl("text", { x: 650, y: barBase - hHabPx - 6, "text-anchor": "middle", fill: pal.ink, "font-size": 10, "font-family": pal.fontMono }, `${pHabKpa.toFixed(0)} kPa`));
      svg.appendChild(svgEl("text", { x: 42, y: 326, fill: defectOn ? pal.minium : pal.verdigris, "font-size": 11, "font-weight": 700, "font-family": pal.fontMono },
        defectOn
          ? (es ? `FALLA: empuje neto = +${v.netUpliftKpa.toFixed(2)} kPa · |e|=${v.eccM.toFixed(3)} m > t/6` : `BLOWOUT: net uplift = +${v.netUpliftKpa.toFixed(2)} kPa · |e|=${v.eccM.toFixed(3)} m > t/6`)
          : (es ? `DESACOPLADA: blindaje Σ = ${v.shieldGCm2.toFixed(0)} g/cm² · |e|=${v.eccM.toFixed(3)} m ≤ t/6` : `DECOUPLED: shield Σ = ${v.shieldGCm2.toFixed(0)} g/cm² · |e|=${v.eccM.toFixed(3)} m ≤ t/6`)));
      pg.setReadout([
        ["Shield Σ", "Blindaje Σ", `${v.shieldGCm2.toFixed(0)} g/cm²`, "good"],
        ["Overburden q", "Sobrecarga q", `${v.qRegKpa.toFixed(2)} kPa`, ""],
        ["Net uplift", "Empuje neto", `${v.netUpliftKpa.toFixed(2)} kPa`, defectOn ? "bad" : "good"],
        ["Kern |e| ≤ t/6", "Núcleo |e| ≤ t/6", v.middleThirdOk ? "OK" : "FAIL", defectOn ? "bad" : "good"],
      ]);
      pg.setInsight(
        defectOn
          ? `Without bladder decoupling, ${pHabKpa.toFixed(0)} kPa cabin pressure overwhelms ${v.qRegKpa.toFixed(2)} kPa regolith weight (+${v.netUpliftKpa.toFixed(2)} kPa net tensile uplift) while eccentricity breaches t/6.`
          : `At h = ${hReg.toFixed(1)} m (Σ = ${v.shieldGCm2.toFixed(0)} g/cm²), separating the inner tensile bladder keeps the outer funicular regolith arch purely compressive inside Heyman's middle-third kern.`,
        defectOn
          ? `Sin vejiga desacoplada, ${pHabKpa.toFixed(0)} kPa vencen los ${v.qRegKpa.toFixed(2)} kPa de regolito (+${v.netUpliftKpa.toFixed(2)} kPa de levantamiento neto) y la excentricidad rebasa t/6.`
          : `Con h = ${hReg.toFixed(1)} m (Σ = ${v.shieldGCm2.toFixed(0)} g/cm²), separar la vejiga interior mantiene la bóveda funicular en compresión pura dentro del tercio medio de Heyman.`
      );
    } else if (tab === "farm") {
      const f = computeLunarFarming({ canopyM2 });
      buildPanel(svg, 20, 20, 720, 340, es ? "INVERNADERO CERRADO · CIERRE Y RADIADOR EN VACÍO" : "BIOREGENERATIVE VAULT · CLOSURE & VACUUM RADIATORS", pal);
      const rows = [
        [es ? "Cierre O₂ (4 trip.)" : "O₂ closure (4 crew)", f.o2Closure, pal.verdigris, `${(f.o2Closure * 100).toFixed(0)}%`],
        [es ? "Cierre calórico" : "Caloric closure", f.kcalClosure, pal.prussian, `${(f.kcalClosure * 100).toFixed(0)}%`],
        [es ? "Área radiador (m²)" : "Radiator area (m²)", Math.min(1, f.aRadM2 / 360), pal.sienna, `${f.aRadM2.toFixed(1)} m²`],
      ];
      rows.forEach(([lbl, frac, col, valStr], i) => {
        const y = 98 + i * 74;
        svg.appendChild(svgEl("text", { x: 46, y: y - 10, fill: pal.ink, "font-size": 11, "font-weight": 700, "font-family": pal.fontMono }, lbl));
        svg.appendChild(svgEl("rect", { x: 46, y, width: 540, height: 28, fill: pal.deep }));
        svg.appendChild(svgEl("rect", { x: 46, y, width: Math.max(4, frac * 540), height: 28, fill: col }));
        svg.appendChild(svgEl("text", { x: 598, y: y + 19, fill: pal.ink, "font-size": 11, "font-family": pal.fontMono }, valStr));
      });
      svg.appendChild(svgEl("text", { x: 46, y: 318, fill: pal.slate, "font-size": 10, "font-family": pal.fontMono },
        `${es ? "Calor total a rechazar" : "Heat rejected"}: ${f.qRejKw.toFixed(2)} kW · LED: ${f.pLedKw.toFixed(2)} kW · ${es ? "Flujo radiador" : "Radiator flux"}: ${f.fluxWm2.toFixed(1)} W/m²`));
      pg.setReadout([
        ["Canopy", "Dosel", `${canopyM2.toFixed(0)} m²`, ""],
        ["O₂ closure", "Cierre O₂", `${(f.o2Closure * 100).toFixed(0)}%`, f.o2Closure >= 0.99 ? "good" : ""],
        ["Q rejected", "Calor Q", `${f.qRejKw.toFixed(1)} kW`, ""],
        ["Radiator area", "Área radiador", `${f.aRadM2.toFixed(1)} m²`, ""],
      ]);
      pg.setInsight(
        `Internal condensation traps transpiration latent heat inside the loop, so ${canopyM2.toFixed(0)} m² of LED canopy requires rejecting ${f.qRejKw.toFixed(1)} kW across ${f.aRadM2.toFixed(1)} m² of vacuum radiators (flux ${f.fluxWm2.toFixed(1)} W/m² at F_space = 0.72).`,
        `La condensación interna retiene el calor latente de transpiración, así que ${canopyM2.toFixed(0)} m² de cultivo requieren rechazar ${f.qRejKw.toFixed(1)} kW con ${f.aRadM2.toFixed(1)} m² de radiadores en vacío (flujo ${f.fluxWm2.toFixed(1)} W/m²).`
      );
    } else {
      const m = computeLunarMobility({ speedMs });
      buildPanel(svg, 20, 20, 720, 340, es ? "MOVILIDAD 1/6 g · DESCARGA EN CRESTA Y TRACCIÓN" : "1/6-g MOBILITY · CREST UNLOADING & LIFT-OFF SPEED", pal);
      const px = 76, py = 74, pw = 610, ph = 200;
      const vMax = 8.0;
      const mx = (v) => px + (v / vMax) * pw;
      const my = (n) => py + ph - Math.max(0, Math.min(1, n / 700.0)) * ph;
      let pathD = "";
      for (let i = 0; i <= 80; i++) {
        const vv = (i / 80) * vMax;
        const mm = computeLunarMobility({ speedMs: vv });
        pathD += `${i === 0 ? "M" : "L"}${mx(vv).toFixed(1)},${my(mm.nWheel).toFixed(1)} `;
      }
      svg.appendChild(svgEl("line", { x1: px, y1: py + ph, x2: px + pw, y2: py + ph, stroke: pal.ruleStrong, "stroke-width": 1.4 }));
      svg.appendChild(svgEl("line", { x1: px, y1: py, x2: px, y2: py + ph, stroke: pal.ruleStrong, "stroke-width": 1.4 }));
      svg.appendChild(svgEl("path", { d: pathD, fill: "none", stroke: pal.prussian, "stroke-width": 2.8 }));
      const xc = mx(m.vCrit);
      svg.appendChild(svgEl("line", { x1: xc, y1: py, x2: xc, y2: py + ph, stroke: pal.minium, "stroke-width": 1.6, "stroke-dasharray": "5 4" }));
      svg.appendChild(svgEl("text", { x: xc - 6, y: py + 16, "text-anchor": "end", fill: pal.minium, "font-size": 10, "font-weight": 700, "font-family": pal.fontMono }, `v_crit = ${m.vCrit.toFixed(2)} m/s`));
      svg.appendChild(svgEl("circle", { cx: mx(speedMs), cy: my(m.nWheel), r: 5.5, fill: m.nWheel <= 0 ? pal.minium : pal.verdigris, stroke: pal.card, "stroke-width": 1.5 }));
      svg.appendChild(svgEl("text", { x: px, y: 318, fill: pal.ink, "font-size": 11, "font-family": pal.fontMono },
        `${es ? "Carga/rueda" : "Normal/wheel"}: ${m.nWheel.toFixed(1)} N · ${es ? "Hundimiento" : "Sinkage"}: ${(m.z0M * 1000).toFixed(1)} mm · ${es ? "Salto balístico" : "Ballistic hop"}: ${m.dHopM.toFixed(1)} m`));
      pg.setReadout([
        ["Speed v", "Velocidad v", `${speedMs.toFixed(2)} m/s`, ""],
        ["Lift-off v_crit", "Despegue v_crit", `${m.vCrit.toFixed(2)} m/s`, ""],
        ["Wheel load", "Carga rueda", `${m.nWheel.toFixed(0)} N`, m.nWheel <= 0 ? "bad" : "good"],
        ["Hop range", "Alcance salto", `${m.dHopM.toFixed(1)} m`, ""],
      ]);
      pg.setInsight(
        m.nWheel <= 0
          ? `At ${speedMs.toFixed(2)} m/s (>= v_crit ${m.vCrit.toFixed(2)} m/s), the wheel lifts off the R = 28 m crest and rolling traction drops to zero.`
          : `At ${speedMs.toFixed(2)} m/s on a 10° crest, each wheel holds ${m.nWheel.toFixed(0)} N (sinkage ${(m.z0M * 1000).toFixed(1)} mm). Lift-off occurs at v_crit = ${m.vCrit.toFixed(2)} m/s; a 6 m/s hop covers ${m.dHopM.toFixed(1)} m.`,
        m.nWheel <= 0
          ? `A ${speedMs.toFixed(2)} m/s (>= v_crit ${m.vCrit.toFixed(2)} m/s), la rueda despega de la cresta R = 28 m y la tracción cae a cero.`
          : `A ${speedMs.toFixed(2)} m/s en pendiente de 10°, cada rueda carga ${m.nWheel.toFixed(0)} N (hundimiento ${(m.z0M * 1000).toFixed(1)} mm). Despega en v_crit = ${m.vCrit.toFixed(2)} m/s; un salto de 6 m/s cubre ${m.dHopM.toFixed(1)} m.`
      );
    }
    syncGlState();
  }

  pg.clearBar();
  viewBtns = pg.addToggleGroup({
    options: [
      { id: "2d", labelEn: "2D Engineering Charts", labelEs: "Gráficas 2D" },
      { id: "3d", labelEn: "3D Lunar Base & Rover CAD", labelEs: "Base Lunar y Vehículo 3D" },
    ],
    value: viewMode,
    onChange: (next) => applyViewMode(next),
  });
  pauseBtn = pg.addButton({
    labelEn: "⏸ Pause",
    labelEs: "⏸ Pausar",
    pressed: false,
    onClick: () => {
      if (!glCtrl || (glCtrl.isFrozen && glCtrl.isFrozen())) return;
      userPaused = !glCtrl.isPaused();
      glCtrl.setPaused(userPaused);
      syncPauseResetBtns();
    },
  });
  hopBtn = pg.addButton({
    labelEn: "Rover hop",
    labelEs: "Salto del vehículo",
    pressed: true,
    onClick: () => {
      hopOn = !hopOn;
      if (glCtrl && glCtrl.ready) glCtrl.setState({ hop: hopOn });
      syncPauseResetBtns();
    },
  });
  hopBtn.el.classList.add("tp-space-pill");
  resetBtn = pg.addButton({
    labelEn: "↺ Reset 3D",
    labelEs: "↺ Reiniciar 3D",
    onClick: () => {
      if (glCtrl && glCtrl.ready) glCtrl.resetCamera();
    },
  });
  pauseBtn.el.classList.add("tp-space-pill");
  resetBtn.el.classList.add("tp-space-pill");
  tabBtns = pg.addToggleGroup({
    options: [
      { id: "isru", labelEn: "1 · Oxygen ISRU", labelEs: "1 · Oxígeno ISRU" },
      { id: "vault", labelEn: "2 · Funicular Vault", labelEs: "2 · Bóveda Funicular" },
      { id: "farm", labelEn: "3 · Farming & Radiators", labelEs: "3 · Cultivo y Radiadores" },
      { id: "mobility", labelEn: "4 · 1/6-g Mobility", labelEs: "4 · Movilidad 1/6 g" },
    ],
    value: tab,
    onChange: (next) => {
      tab = next;
      updateVisibility();
      draw();
    },
  });
  o2Range = pg.addRange({
    labelEn: "O₂ target (kg/day)",
    labelEs: "Meta O₂ (kg/día)",
    min: 2,
    max: 40,
    step: 1,
    value: o2Target,
    formatValue: (v) => v.toFixed(0),
    onInput: (v) => { o2Target = v; draw(); },
  });
  hRange = pg.addRange({
    labelEn: "Regolith cover h (m)",
    labelEs: "Cobertura h (m)",
    min: 0.5,
    max: 5.0,
    step: 0.1,
    value: hReg,
    formatValue: (v) => v.toFixed(1),
    onInput: (v) => { hReg = v; draw(); },
  });
  defectBtn = pg.addButton({
    labelEn: "Decoupled inner pressure bladder",
    labelEs: "Vejiga interior desacoplada",
    pressed: false,
    onClick: () => {
      defectOn = !defectOn;
      defectBtn.setPressed(defectOn);
      defectBtn.setLabels(
        defectOn ? "Defect: undecoupled cabin uplift" : "Decoupled inner pressure bladder",
        defectOn ? "Defecto: levantamiento sin vejiga" : "Vejiga interior desacoplada"
      );
      draw();
    },
  });
  canopyRange = pg.addRange({
    labelEn: "Crop canopy (m²)",
    labelEs: "Área cultivo (m²)",
    min: 20,
    max: 260,
    step: 10,
    value: canopyM2,
    formatValue: (v) => v.toFixed(0),
    onInput: (v) => { canopyM2 = v; draw(); },
  });
  speedRange = pg.addRange({
    labelEn: "Crest speed (m/s)",
    labelEs: "Velocidad cresta (m/s)",
    min: 0.0,
    max: 7.5,
    step: 0.25,
    value: speedMs,
    formatValue: (v) => v.toFixed(2),
    onInput: (v) => { speedMs = v; draw(); },
  });

  pg.onLangChange(() => {
    syncAriaLabels();
    syncPauseResetBtns();
    draw();
  });
  pg.onThemeChange(() => {
    draw();
    if (glCtrl && glCtrl.ready) glCtrl.redraw();
  });
  updateVisibility();
  draw();
  applyViewMode("2d");
}

// ---------- S.03: the sky from a near-light ship, next to the sky inside a warp bubble on paper ----------
// Angles are measured from straight ahead: cosStar for someone at rest among the stars, cosShip for the ship.

export const STAR_BETA_MAX = 0.994;
const STAR_RAPIDITY_MAX = Math.atanh(STAR_BETA_MAX);
const HC_K_550NM = 26160; // h c / (k_B * 550 nm), kelvin

export function shipCos(cosStar, beta) {
  return (cosStar + beta) / (1 + beta * cosStar);
}

export function shipShift(cosStar, beta) {
  return (1 + beta * cosStar) / Math.sqrt(1 - beta * beta);
}

// Inside an ideal bubble with a very thin wall the stars stay where they were; only their light's energy changes.
export function bubbleShift(cosStar, beta) {
  return 1 + beta * cosStar;
}

// How much brighter a star of temperature tempK looks at 550 nm once its light is shifted by delta.
// imageShrink: the star's picture covers delta^2 times less sky for the ship, and the same sky in the bubble.
export function visibleGain(tempK, delta, imageShrink = true) {
  const num = Math.expm1(HC_K_550NM / tempK);
  const den = Math.expm1(Math.min(700, HC_K_550NM / (Math.max(delta, 1e-4) * tempK)));
  return num / den / (imageShrink ? delta * delta : 1);
}

export function betaFromSlider(u) {
  return Math.tanh((u / 100) * STAR_RAPIDITY_MAX);
}

function bodyColorCss(tempK) {
  const lum = [
    [23587, 0.3553],
    [26160, 0.5956],
    [30942, 1.3777],
  ].map(([x, a]) => a / Math.expm1(Math.min(60, x / tempK)));
  const top = Math.max(...lum);
  return `rgb(${lum.map((v) => Math.round(255 * Math.pow(v / top, 1 / 2.2))).join(",")})`;
}

const SUNLIKE_K = 5800;

function mountStarflight(pg) {
  let u = 100;
  let viewMode = "2d";
  let bubble = false;
  let userPaused = true; // the stars do not move on their own here, only with the speed
  let glCtrl = null;
  let glLoading = false;
  const narrow = window.matchMedia("(max-width: 720px)");

  const stageStack = document.createElement("div");
  stageStack.className = "tp-space-stage-stack tp-space-pg-stack tp-space-pg-sky";
  const svg = svgEl("svg", { class: "tp-space-svg-stage", role: "img" });
  const glWrap = document.createElement("div");
  glWrap.className = "tp-space-gl-wrap";
  glWrap.setAttribute("tabindex", "0");
  glWrap.setAttribute("role", "region");
  glWrap.hidden = true;
  const glCanvas = document.createElement("canvas");
  glCanvas.className = "tp-space-gl-canvas";
  glCanvas.setAttribute("width", String(VW));
  glCanvas.setAttribute("height", String(VH));
  glWrap.appendChild(glCanvas);
  stageStack.append(svg, glWrap);
  pg.svgHost.replaceChildren(stageStack);

  let viewBtns = null;
  let skyBtns = null;
  let aheadBtn = null;

  function skyDisc(cx, cy, R, beta, isBubble, fs) {
    const pal = pg.pal;
    const name = isBubble ? pg.L("Bubble, on paper", "Burbuja, en papel") : pg.L("Ship", "Nave");
    svg.appendChild(svgEl("text", { x: cx, y: cy - R - 1.9 * fs, "text-anchor": "middle", fill: pal.ink, "font-size": fs * 1.25, "font-weight": 600 }, name));
    svg.appendChild(svgEl("circle", { cx, cy, r: R, fill: "#0b101b" }));
    svg.appendChild(svgEl("circle", { cx, cy, r: R * 0.84, fill: "none", stroke: "#31405c", "stroke-width": 1 }));
    svg.appendChild(svgEl("text", { x: cx, y: cy - R - 0.45 * fs, "text-anchor": "middle", fill: pal.slate, "font-size": fs * 0.95 }, pg.L("ahead ↑", "al frente ↑")));
    const at = (deg, sgn) => {
      const c = Math.cos((deg * Math.PI) / 180);
      const seen = Math.acos(Math.max(-1, Math.min(1, isBubble ? c : shipCos(c, beta))));
      return [cx + sgn * R * 0.84 * Math.sin(seen), cy - R * 0.84 * Math.cos(seen), c, seen];
    };
    const [mx, my, , seen90] = at(90, 1);
    svg.appendChild(svgEl("line", { x1: cx, y1: cy, x2: mx, y2: my, stroke: "#ffb46b", "stroke-width": 1.6 }));
    for (let deg = 0; deg <= 180; deg += 10) {
      for (const sgn of deg % 180 === 0 ? [1] : [1, -1]) {
        const [x, y, c] = at(deg, sgn);
        const delta = isBubble ? bubbleShift(c, beta) : shipShift(c, beta);
        const gain = visibleGain(SUNLIKE_K, delta, !isBubble);
        if (gain < 0.02) svg.appendChild(svgEl("circle", { cx: x, cy: y, r: 2.2, fill: "none", stroke: "#8a97ad", "stroke-width": 0.9 }));
        else svg.appendChild(svgEl("circle", { cx: x, cy: y, r: Math.min(8, 2.9 * Math.pow(gain, 0.4)), fill: bodyColorCss(SUNLIKE_K * delta) }));
      }
    }
    svg.appendChild(svgEl("circle", { cx: mx, cy: my, r: 11, fill: "none", stroke: "#ffb46b", "stroke-width": 1.8 }));
    svg.appendChild(isBubble
      ? svgEl("circle", { cx, cy, r: 13, fill: "none", stroke: "#e8edf6", "stroke-width": 1.2, "stroke-dasharray": "3 3" })
      : svgEl("path", { d: `M${cx},${cy - 11} L${cx + 7},${cy + 9} L${cx},${cy + 5} L${cx - 7},${cy + 9} Z`, fill: "#e8edf6" }));
    const degs = (seen90 * 180) / Math.PI;
    svg.appendChild(svgEl("text", { x: cx, y: cy + R + 1.55 * fs, "text-anchor": "middle", fill: pal.ink, "font-size": fs },
      pg.L(`circled star: ${degs.toFixed(1)}° from ahead`, `estrella en círculo: a ${degs.toFixed(1)}° del frente`)));
    return degs;
  }

  function draw() {
    const beta = betaFromSlider(u);
    const stacked = narrow.matches;
    svg.setAttribute("viewBox", stacked ? "0 0 380 720" : `0 0 ${VW} ${VH}`);
    svg.replaceChildren(svgEl("rect", { x: 0, y: 0, width: stacked ? 380 : VW, height: stacked ? 720 : VH, fill: pg.pal.bg }));
    const fs = stacked ? 15 : 13;
    const shipDeg = stacked ? skyDisc(190, 192, 138, beta, false, fs) : skyDisc(196, 196, 142, beta, false, fs);
    if (stacked) skyDisc(190, 548, 138, beta, true, fs);
    else skyDisc(564, 196, 142, beta, true, fs);
    const pct = (beta * 100).toFixed(1);
    const label = pg.L(
      `Two skies at ${pct}% of light speed. From the ship, a star that was straight to the side is seen ${shipDeg.toFixed(1)} degrees from ahead. Inside the bubble it stays at 90 degrees.`,
      `Dos cielos al ${pct}% de la velocidad de la luz. Desde la nave, una estrella que estaba justo a un lado se ve a ${shipDeg.toFixed(1)} grados del frente. Dentro de la burbuja se queda a 90 grados.`
    );
    svg.setAttribute("aria-label", label);
    glWrap.setAttribute("aria-label", pg.L(
      "Live 3D view looking ahead. Drag or use the arrow keys to look around, plus or minus to zoom, R to look ahead.",
      "Vista 3D en vivo mirando al frente. Arrastra o usa las flechas para mirar alrededor, más o menos para acercar, R para mirar al frente."
    ));
    const gamma = 1 / Math.sqrt(1 - beta * beta);
    const ahead = shipShift(1, beta);
    pg.setReadout([
      ["Speed", "Velocidad", pg.L(`${pct}% of light speed`, `${pct}% de la luz`), ""],
      ["Ship clock runs slower by", "El reloj de la nave va más lento", `${gamma.toFixed(2)}×`, ""],
      ["Light from ahead, ship", "Luz del frente, nave", `${ahead.toFixed(2)}×`, ""],
      ["Light from ahead, bubble", "Luz del frente, burbuja", `${bubbleShift(1, beta).toFixed(2)}×`, ""],
    ]);
    if (beta < 0.005) pg.setInsight("Standing still, both skies are the same.", "Sin moverse, los dos cielos son iguales.");
    else
      pg.setInsight(
        "At the same speed, the ship's sky crowds ahead. The stars seen from the paper bubble barely move.",
        "A la misma velocidad, el cielo de la nave se junta al frente. Las estrellas vistas desde la burbuja de papel casi no se mueven."
      );
    if (glCtrl && glCtrl.ready) glCtrl.setState({ beta, bubble });
  }

  function applyViewMode(next) {
    viewMode = next === "3d" ? "3d" : "2d";
    stageStack.setAttribute("data-space-view", viewMode);
    if (viewBtns) viewBtns.setValue(viewMode);
    const show3d = viewMode === "3d";
    glWrap.hidden = !show3d;
    svg.classList.toggle("is-stage-inactive", show3d);
    if (skyBtns) skyBtns.buttons.forEach((b) => { b.hidden = !show3d; });
    if (aheadBtn) aheadBtn.el.hidden = !show3d;
    if (!show3d) return;
    if (glCtrl && glCtrl.ready) {
      draw();
      glCtrl.redraw();
      return;
    }
    if (glLoading) return;
    glLoading = true;
    import("./space-observatory.mjs")
      .then((mod) => {
        glLoading = false;
        if (viewMode !== "3d" || !glWrap.isConnected) return;
        glCtrl = mod.mountSpaceObservatory(glWrap, {
          mode: 5,
          beta: betaFromSlider(u),
          bubble,
          paused: userPaused,
          onPauseChange: (p) => { userPaused = Boolean(p); },
          onFallback: () => applyViewMode("2d"),
        });
        if (!glCtrl.ready) applyViewMode("2d");
      })
      .catch(() => {
        glLoading = false;
        applyViewMode("2d");
      });
  }

  pg.clearBar();
  const range = pg.addRange({
    labelEn: "Speed",
    labelEs: "Velocidad",
    min: 0,
    max: 100,
    step: 1,
    value: u,
    formatValue: (v, es) => `${(betaFromSlider(v) * 100).toFixed(1)}% ${es ? "de la velocidad de la luz" : "of light speed"}`,
    onInput: (v) => {
      u = v;
      syncSpeech();
      draw();
    },
  });
  function syncSpeech() {
    range.input.setAttribute("aria-valuetext", `${(betaFromSlider(u) * 100).toFixed(1)}% ${pg.L("of light speed", "de la velocidad de la luz")}`);
  }
  syncSpeech();
  viewBtns = pg.addToggleGroup({
    options: [
      { id: "2d", labelEn: "Diagram", labelEs: "Diagrama" },
      { id: "3d", labelEn: "3D", labelEs: "3D" },
    ],
    value: viewMode,
    onChange: applyViewMode,
  });
  skyBtns = pg.addToggleGroup({
    options: [
      { id: "ship", labelEn: "Ship", labelEs: "Nave" },
      { id: "bubble", labelEn: "Bubble, on paper", labelEs: "Burbuja, en papel" },
    ],
    value: "ship",
    onChange: (next) => {
      bubble = next === "bubble";
      draw();
    },
  });
  aheadBtn = pg.addButton({
    labelEn: "Look ahead",
    labelEs: "Mira al frente",
    onClick: () => {
      if (glCtrl && glCtrl.ready) glCtrl.resetCamera();
    },
  });
  for (const b of pg.svgHost.closest(".tp-playground").querySelectorAll(".tp-pg-bar button")) b.classList.add("tp-space-pill");
  skyBtns.buttons.forEach((b) => { b.hidden = true; });
  aheadBtn.el.hidden = true;

  narrow.addEventListener("change", draw);
  pg.onLangChange(() => {
    syncSpeech();
    draw();
  });
  pg.onThemeChange(draw);
  draw();
}

export const PLAYGROUNDS = {
  "radiation-collapse-spiral-ladder": mountRadiationCollapse,
  "lunar-base-oxygen-vaults-mobility": mountLunarBase,
  "relativistic-starflight-starbow-metric-shells": mountStarflight,
};
