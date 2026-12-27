/**
 * @module playgrounds-toolchain
 * Phenomenon-first interactive playgrounds for Informatico.ai Toolbox Folios X.01–X.08 (Law 24).
 * Pure HTML5 Canvas 2D + DOM button/range helpers via playground-host.mjs.
 * Zero innerHTML, zero inline styles, strict CSP & Trusted Types safe.
 */

function clamp(v, lo, hi) {
  return Math.max(lo, Math.min(hi, v));
}

function drawPanel(pg, x, y, w, h, title) {
  const pal = pg.pal;
  pg.roundRect(x, y, w, h, 10, pal.card, pal.ruleStrong, 1.3);
  if (title) {
    pg.text(title, x + 12, y + 20, { size: 11, weight: "700", color: pal.slate });
    pg.line(x + 10, y + 28, x + w - 10, y + 28, pal.rule, 1);
  }
}

// =========================================================================
// X.01: Watertight 2-Manifold & Euler Characteristic V - E + F = 2
// =========================================================================
function x01(pg) {
  let mode = "solid"; // "solid" | "hole" | "nonmanifold"

  const modes = {
    solid: { V: 8, E: 12, F: 6, ok: true, labelEn: "Closed Box", labelEs: "Caja Cerrada" },
    hole: { V: 8, E: 12, F: 5, ok: false, labelEn: "Missing Face (Hole)", labelEs: "Cara Abierta" },
    nonmanifold: { V: 8, E: 13, F: 6, ok: false, labelEn: "Extra Pinched Edge", labelEs: "Arista Duplicada" },
  };

  pg.addToggleGroup({
    options: [
      { id: "solid", labelEn: "Closed Box", labelEs: "Caja Cerrada" },
      { id: "hole", labelEn: "Drop 1 Face", labelEs: "Quitar 1 Cara" },
      { id: "nonmanifold", labelEn: "Extra Edge", labelEs: "Arista Extra" },
    ],
    value: mode,
    onChange: (v) => { mode = v; syncInsight(); },
  });

  function syncInsight() {
    const m = modes[mode];
    const chi = m.V - m.E + m.F;
    if (m.ok) {
      pg.setInsight(
        `Watertight 2-manifold shell! V − E + F = ${m.V} − ${m.E} + ${m.F} = ${chi}. Every edge touches exactly 2 faces.`,
        `¡Carcasa hermética! V − E + F = ${m.V} − ${m.E} + ${m.F} = ${chi}. Cada arista toca exactamente 2 caras.`
      );
    } else if (mode === "hole") {
      pg.setInsight(
        `Open boundary detected! Removing 1 face leaves 4 naked edges and drops Euler χ = ${chi} (≠ 2). Slicers reject open shells.`,
        `¡Frontera abierta! Quitar 1 cara deja 4 aristas sueltas y baja Euler a χ = ${chi} (≠ 2).`
      );
    } else {
      pg.setInsight(
        `Non-manifold defect! An extra diagonal strut breaks the 2-faces-per-edge rule and drops Euler χ = ${chi} (≠ 2).`,
        `¡Defecto no-múltiple! Una arista extra rompe la regla de 2 caras por arista y cambia Euler a χ = ${chi} (≠ 2).`
      );
    }
  }

  pg.onKey((ev) => {
    const keys = ["solid", "hole", "nonmanifold"];
    const i = keys.indexOf(mode);
    if (ev.key === "ArrowRight") { mode = keys[(i + 1) % keys.length]; syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { mode = keys[(i + keys.length - 1) % keys.length]; syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();
    const m = modes[mode];
    const chi = m.V - m.E + m.F;

    // Isometric wireframe box on left
    const pts = [
      [155, 255], [295, 295], [395, 225], [255, 185], // bottom 0..3
      [155, 130], [295, 170], [395, 100], [255, 60],  // top 4..7
    ];
    const edges = [
      [0, 1], [1, 2], [2, 3], [3, 0],
      [4, 5], [5, 6], [6, 7], [7, 4],
      [0, 4], [1, 5], [2, 6], [3, 7],
    ];

    // Shaded top face unless "hole"
    if (mode !== "hole") {
      c2d.save();
      c2d.beginPath();
      c2d.moveTo(pts[4][0], pts[4][1]);
      c2d.lineTo(pts[5][0], pts[5][1]);
      c2d.lineTo(pts[6][0], pts[6][1]);
      c2d.lineTo(pts[7][0], pts[7][1]);
      c2d.closePath();
      c2d.fillStyle = pal.wash || "rgba(22, 66, 91, 0.14)";
      c2d.fill();
      c2d.restore();
    } else {
      c2d.save();
      c2d.setLineDash([7, 5]);
      c2d.strokeStyle = pal.minium;
      c2d.lineWidth = 2.6;
      c2d.beginPath();
      c2d.moveTo(pts[4][0], pts[4][1]);
      c2d.lineTo(pts[5][0], pts[5][1]);
      c2d.lineTo(pts[6][0], pts[6][1]);
      c2d.lineTo(pts[7][0], pts[7][1]);
      c2d.closePath();
      c2d.stroke();
      c2d.restore();
      pg.text(pg.L("OPEN HOLE", "HUECO ABIERTO"), 275, 118, { align: "center", size: 12, weight: "700", color: pal.minium });
    }

    edges.forEach(([a, b]) => {
      const topEdge = a >= 4 && b >= 4;
      const col = mode === "hole" && topEdge ? pal.minium : pal.prussian;
      pg.line(pts[a][0], pts[a][1], pts[b][0], pts[b][1], col, 2.2);
    });

    if (mode === "nonmanifold") {
      pg.line(pts[0][0], pts[0][1], pts[6][0], pts[6][1], pal.minium, 3.2);
      pg.text(pg.L("EXTRA EDGE", "ARISTA EXTRA"), 290, 210, { align: "center", size: 11, weight: "700", color: pal.minium });
    }

    pts.forEach(([x, y]) => pg.circle(x, y, 5.5, pal.sienna, pal.card, 1.5));

    drawPanel(pg, 468, 60, 246, 270, pg.L("EULER CHARACTERISTIC", "CARACTERÍSTICA DE EULER"));
    pg.text(`V = ${m.V}   E = ${m.E}   F = ${m.F}`, 591, 116, { readout: true, align: "center", size: 13, font: "mono", color: pal.ink });
    pg.text(`χ = ${chi}`, 591, 178, { align: "center", size: 42, font: "mono", color: m.ok ? pal.verdigris : pal.minium });
    pg.text(pg.L("Target for closed shell: χ = 2", "Meta carcasa cerrada: χ = 2"), 591, 214, { align: "center", size: 11, color: pal.slate });
    pg.pill(
      m.ok ? pg.L("WATERTIGHT 2-MANIFOLD", "HERMÉTICA 2-MÚLTIPLE") : pg.L("DEFECT DETECTED", "DEFECTO DETECTADO"),
      591,
      276,
      { align: "center", fill: m.ok ? pal.verdigris : pal.minium, stroke: m.ok ? pal.verdigris : pal.minium, color: pal.card }
    );
  });
}

// =========================================================================
// X.02: Tessellation Facets N vs. Exact Circle
// =========================================================================
function x02(pg) {
  let N = 16;

  const nSlider = pg.addRange({
    labelEn: "Facets N",
    labelEs: "Facetas N",
    min: 6,
    max: 64,
    step: 2,
    value: N,
    formatValue: (v) => `${v}`,
    onInput: (v) => { N = v; syncInsight(); },
  });

  function calc() {
    const r = 100; // mm
    const sagitta = r * (1 - Math.cos(Math.PI / N));
    const areaRatio = (N / (2 * Math.PI)) * Math.sin((2 * Math.PI) / N);
    return { sagitta, areaPct: areaRatio * 100 };
  }

  function syncInsight() {
    const c = calc();
    pg.setInsight(
      `With N = ${N} facets, chord error drops to ${c.sagitta.toFixed(2)} mm (per 100 mm radius) and the polygon captures ${c.areaPct.toFixed(2)}% of the exact circle area.`,
      `Con N = ${N} facetas, el error de cuerda baja a ${c.sagitta.toFixed(2)} mm (por cada 100 mm) y el área cubre ${c.areaPct.toFixed(2)}% del círculo exacto.`
    );
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { N = clamp(N + 2, 6, 64); nSlider.setValue(N); syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { N = clamp(N - 2, 6, 64); nSlider.setValue(N); syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();
    const cx = 248;
    const cy = 200;
    const rad = 128;

    // Exact circle (dashed green)
    c2d.save();
    c2d.setLineDash([6, 4]);
    c2d.strokeStyle = pal.verdigris;
    c2d.lineWidth = 2.4;
    c2d.beginPath();
    c2d.arc(cx, cy, rad, 0, Math.PI * 2);
    c2d.stroke();
    c2d.restore();

    // Inscribed N-gon
    c2d.save();
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 2.4;
    c2d.fillStyle = "rgba(22, 66, 91, 0.08)";
    c2d.beginPath();
    for (let i = 0; i <= N; i++) {
      const a = (i / N) * Math.PI * 2 - Math.PI / 2;
      const x = cx + Math.cos(a) * rad;
      const y = cy + Math.sin(a) * rad;
      if (i === 0) c2d.moveTo(x, y);
      else c2d.lineTo(x, y);
    }
    c2d.closePath();
    c2d.fill();
    c2d.stroke();
    c2d.restore();

    pg.text(pg.L("GREEN: EXACT STEP CIRCLE · BLUE: TESSELLATED MESH", "VERDE: CÍRCULO EXACTO · AZUL: MALLA"), cx, 36, { align: "center", size: 11, color: pal.slate });

    const c = calc();
    drawPanel(pg, 468, 60, 246, 270, pg.L("ROUND-TRIP ACCURACY", "PRECISIÓN DE MALLA"));
    pg.text(`${c.sagitta.toFixed(2)} mm`, 591, 130, { align: "center", size: 30, font: "mono", color: c.sagitta < 0.5 ? pal.verdigris : pal.sienna });
    pg.text(pg.L("Chord error (R = 100 mm)", "Error de cuerda (R = 100 mm)"), 591, 158, { align: "center", size: 11, color: pal.slate });
    pg.text(`${c.areaPct.toFixed(2)}%`, 591, 214, { align: "center", size: 22, font: "mono", color: pal.prussian });
    pg.text(pg.L("Exact circle area captured", "Área del círculo capturada"), 591, 238, { align: "center", size: 11, color: pal.slate });
    pg.pill(
      c.sagitta < 0.5 ? pg.L("SMOOTH FOR PRINT", "SUAVE PARA IMPRIMIR") : pg.L("VISIBLE FACETS", "FACETAS VISIBLES"),
      591,
      284,
      { align: "center", fill: c.sagitta < 0.5 ? pal.verdigris : pal.sienna, stroke: c.sagitta < 0.5 ? pal.verdigris : pal.sienna, color: pal.card }
    );
  });
}

// =========================================================================
// X.03: Masonry Vault Middle-Third Rule (|e| <= t/6)
// =========================================================================
function x03(pg) {
  let eccMm = 28; // 0 .. 110 mm on thickness t = 400 mm (t/6 = 66.7 mm)
  const limit = 400 / 6;

  const eSlider = pg.addRange({
    labelEn: "Eccentricity |e|",
    labelEs: "Excentricidad |e|",
    min: 0,
    max: 110,
    step: 2,
    value: eccMm,
    formatValue: (v) => `${v} mm`,
    onInput: (v) => { eccMm = v; syncInsight(); },
  });

  function syncInsight() {
    if (eccMm <= limit) {
      pg.setInsight(
        `Safe compression! |e| = ${eccMm} mm stays inside the middle-third kern (≤ ${limit.toFixed(1)} mm). Zero tensile cracking in the masonry joint.`,
        `¡Compresión segura! |e| = ${eccMm} mm queda dentro del tercio central (≤ ${limit.toFixed(1)} mm). Sin grietas por tensión.`
      );
    } else {
      pg.setInsight(
        `Outside the middle third! |e| = ${eccMm} mm > ${limit.toFixed(1)} mm pulls the joint open into tension. Thicken the ring or center the load.`,
        `¡Fuera del tercio central! |e| = ${eccMm} mm > ${limit.toFixed(1)} mm abre la junta por tensión. Engrosa el arco o centra la carga.`
      );
    }
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { eccMm = clamp(eccMm + 4, 0, 110); eSlider.setValue(eccMm); syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { eccMm = clamp(eccMm - 4, 0, 110); eSlider.setValue(eccMm); syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const safe = eccMm <= limit;
    const x0 = 90;
    const w = 320;
    const y0 = 135;
    const h = 110;

    pg.text(pg.L("ARCH RING CROSS-SECTION (THICKNESS t = 400 mm)", "SECCIÓN DEL ARCO (ESPESOR t = 400 mm)"), x0 + w / 2, 46, { align: "center", size: 11, color: pal.slate });
    pg.roundRect(x0, y0, w, h, 8, pal.deep, pal.ruleStrong, 1.5);
    // Middle-third green band
    pg.roundRect(x0 + w / 3, y0 + 2, w / 3, h - 4, 4, "rgba(26, 94, 80, 0.18)", pal.verdigris, 1.5);
    pg.text(pg.L("MIDDLE THIRD (±66.7 mm)", "TERCIO CENTRAL (±66.7 mm)"), x0 + w / 2, y0 + h + 26, { align: "center", size: 11, weight: "700", color: pal.verdigris });

    // Thrust line position
    const tx = x0 + w / 2 + (eccMm / 200) * (w / 2);
    pg.arrow(tx, 76, tx, y0 + h / 2 - 4, safe ? pal.verdigris : pal.minium, 3.5, 10);
    pg.circle(tx, y0 + h / 2, 9, safe ? pal.verdigris : pal.minium, pal.card, 2);
    pg.line(x0 + w / 2, y0 - 12, x0 + w / 2, y0 + h + 10, pal.slate, 1, [4, 4]);

    drawPanel(pg, 468, 60, 246, 270, pg.L("JOINT STATUS", "ESTADO DE JUNTA"));
    pg.text(`${eccMm} mm`, 591, 134, { align: "center", size: 32, font: "mono", color: safe ? pal.verdigris : pal.minium });
    pg.text(pg.L("vs. t/6 = 66.7 mm kern", "vs. límite t/6 = 66.7 mm"), 591, 162, { align: "center", size: 11, color: pal.slate });
    pg.pill(
      safe ? pg.L("PURE COMPRESSION", "COMPRESIÓN PURA") : pg.L("JOINT TENSION RISK", "RIESGO DE TENSIÓN"),
      591,
      268,
      { align: "center", fill: safe ? pal.verdigris : pal.minium, stroke: safe ? pal.verdigris : pal.minium, color: pal.card }
    );
  });
}

// =========================================================================
// X.04: Miura-Ori Deployable Solar Screen
// =========================================================================
function x04(pg) {
  let deploy = 0.72; // 0.15 .. 1.0

  const dSlider = pg.addRange({
    labelEn: "Deployment",
    labelEs: "Despliegue",
    min: 0.15,
    max: 1.0,
    step: 0.05,
    value: deploy,
    formatValue: (v) => `${Math.round(v * 100)}%`,
    onInput: (v) => { deploy = v; syncInsight(); },
  });

  function syncInsight() {
    const areaPct = Math.round(deploy * deploy * 100);
    pg.setInsight(
      `At ${Math.round(deploy * 100)}% span expansion, the Miura-ori sheet opens ${areaPct}% of its full solar capture area using just 1 coordinated pull.`,
      `Al ${Math.round(deploy * 100)}% de expansión, la lámina Miura-ori abre ${areaPct}% de su área solar total con un solo tirón.`
    );
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { deploy = clamp(Number((deploy + 0.05).toFixed(2)), 0.15, 1.0); dSlider.setValue(deploy); syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { deploy = clamp(Number((deploy - 0.05).toFixed(2)), 0.15, 1.0); dSlider.setValue(deploy); syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    const cols = 4;
    const rows = 3;
    const cellW = 30 + deploy * 56;
    const cellH = 38 + deploy * 28;
    const skew = (1 - deploy) * 28 + 10;
    const startX = 240 - (cols * cellW) / 2;
    const startY = 198 - (rows * cellH) / 2;

    pg.text(pg.L("MIURA-ORI SINGLE-DOF CREASE ARRAY", "PATRÓN DE PLIEGUES MIURA-ORI"), 240, 38, { align: "center", size: 11, color: pal.slate });

    for (let r = 0; r < rows; r++) {
      for (let c = 0; c < cols; c++) {
        const dir = r % 2 === 0 ? 1 : -1;
        const x0 = startX + c * cellW;
        const y0 = startY + r * cellH;
        const shade = (r + c) % 2 === 0 ? pal.prussian : pal.verdigris;
        c2d.save();
        c2d.fillStyle = shade;
        c2d.globalAlpha = 0.72 + 0.25 * (c % 2);
        c2d.strokeStyle = pal.card;
        c2d.lineWidth = 1.6;
        c2d.beginPath();
        c2d.moveTo(x0, y0);
        c2d.lineTo(x0 + cellW, y0 - dir * skew * 0.35);
        c2d.lineTo(x0 + cellW + dir * 10, y0 + cellH - dir * skew * 0.35);
        c2d.lineTo(x0 + dir * 10, y0 + cellH);
        c2d.closePath();
        c2d.fill();
        c2d.stroke();
        c2d.restore();
      }
    }

    drawPanel(pg, 476, 60, 238, 270, pg.L("EXPANSION METRIC", "MÉTRICA DE APERTURA"));
    pg.text(`${Math.round(deploy * 100)}%`, 595, 134, { align: "center", size: 36, font: "mono", color: pal.prussian });
    pg.text(pg.L("Linear span open", "Apertura lineal"), 595, 160, { align: "center", size: 11, color: pal.slate });
    pg.text(`${Math.round(deploy * deploy * 100)}%`, 595, 214, { align: "center", size: 22, font: "mono", color: pal.verdigris });
    pg.text(pg.L("Solar capture area", "Área de captación solar"), 595, 238, { align: "center", size: 11, color: pal.slate });
    pg.pill(
      deploy < 0.4 ? pg.L("STOWED PACK", "COMPACTO") : pg.L("DEPLOYED ARRAY", "DESPLEGADO"),
      595,
      284,
      { align: "center", fill: deploy < 0.4 ? pal.sienna : pal.verdigris, stroke: deploy < 0.4 ? pal.sienna : pal.verdigris, color: pal.card }
    );
  });
}

// =========================================================================
// X.05: 3D Print Overhang Angle Sandbox (45-deg rule)
// =========================================================================
function x05(pg) {
  let tiltDeg = 38; // 15 .. 75 deg from vertical

  const tSlider = pg.addRange({
    labelEn: "Overhang θ",
    labelEs: "Voladizo θ",
    min: 15,
    max: 75,
    step: 1,
    value: tiltDeg,
    formatValue: (v) => `${v}°`,
    onInput: (v) => { tiltDeg = v; syncInsight(); },
  });

  function syncInsight() {
    if (tiltDeg <= 45) {
      pg.setInsight(
        `Support-free zone (${tiltDeg}° ≤ 45°)! Each printed layer overlaps the layer below cleanly with zero scaffolding needed.`,
        `¡Zona sin soportes (${tiltDeg}° ≤ 45°)! Cada capa impresa descansa sobre la anterior sin andamios.`
      );
    } else {
      pg.setInsight(
        `Steep overhang (${tiltDeg}° > 45°)! Molten filament droops into midair here — add breakaway supports or thicken the strut angle.`,
        `¡Voladizo pronunciado (${tiltDeg}° > 45°)! El filamento se descuelga en el aire; agrega soportes o reduce el ángulo.`
      );
    }
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { tiltDeg = clamp(tiltDeg + 2, 15, 75); tSlider.setValue(tiltDeg); syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { tiltDeg = clamp(tiltDeg - 2, 15, 75); tSlider.setValue(tiltDeg); syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const ok = tiltDeg <= 45;
    const baseX = 160;
    const baseY = 304;
    const len = 180;
    const rad = (tiltDeg * Math.PI) / 180;

    // Build plate
    pg.roundRect(70, baseY, 330, 18, 4, pal.graphite, pal.ink, 1.2);
    // 45° safe boundary guide
    pg.line(baseX, baseY, baseX + 150, baseY - 150, pal.verdigris, 1.6, [6, 5]);
    pg.text("45° max", baseX + 156, baseY - 152, { size: 11, font: "mono", color: pal.verdigris });

    // Layered printed strut steps
    const layers = 14;
    for (let i = 0; i < layers; i++) {
      const t = i / layers;
      const ly = baseY - t * len * Math.cos(rad);
      const lx = baseX + t * len * Math.sin(rad);
      pg.roundRect(lx, ly - 10, 42, 10, 2, ok ? pal.prussian : pal.minium, pal.card, 0.8);
    }

    drawPanel(pg, 468, 60, 246, 270, pg.L("OVERHANG AUDIT", "AUDITORÍA DE VOLADIZO"));
    pg.text(`${tiltDeg}°`, 591, 134, { align: "center", size: 38, font: "mono", color: ok ? pal.verdigris : pal.minium });
    pg.text(pg.L("vs. 45° no-support limit", "vs. límite 45° sin soportes"), 591, 162, { align: "center", size: 11, color: pal.slate });
    pg.pill(
      ok ? pg.L("SUPPORT-FREE PASS", "SIN SOPORTES") : pg.L("SUPPORTS REQUIRED", "REQUIERE SOPORTES"),
      591,
      268,
      { align: "center", fill: ok ? pal.verdigris : pal.minium, stroke: ok ? pal.verdigris : pal.minium, color: pal.card }
    );
  });
}

// =========================================================================
// X.06: Acoustic Metamaterial Notch Filter
// =========================================================================
function x06(pg) {
  let freqHz = 850; // 300 .. 2000 Hz target notch

  const fSlider = pg.addRange({
    labelEn: "Notch Freq f₀",
    labelEs: "Frecuencia f₀",
    min: 300,
    max: 2000,
    step: 25,
    value: freqHz,
    formatValue: (v) => `${v} Hz`,
    onInput: (v) => { freqHz = v; syncInsight(); },
  });

  function syncInsight() {
    const lambdaMm = (343000 / freqHz).toFixed(0);
    pg.setInsight(
      `Tuned stop-band blocks ${freqHz} Hz (wavelength λ ≈ ${lambdaMm} mm) using a compact sub-wavelength cavity while letting other pitches pass.`,
      `La banda detiene ${freqHz} Hz (longitud de onda λ ≈ ${lambdaMm} mm) con una celda compacta mientras deja pasar el resto.`
    );
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { freqHz = clamp(freqHz + 50, 300, 2000); fSlider.setValue(freqHz); syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { freqHz = clamp(freqHz - 50, 300, 2000); fSlider.setValue(freqHz); syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    pg.roundRect(44, 58, 412, 276, 10, pal.card, pal.ruleStrong, 1.4);
    pg.text(pg.L("SOUND TRANSMISSION vs. FREQUENCY", "TRANSMISIÓN SONORA vs. FRECUENCIA"), 250, 82, { align: "center", size: 11, color: pal.slate });

    c2d.save();
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 2.8;
    c2d.beginPath();
    for (let i = 0; i <= 100; i++) {
      const f = 200 + (i / 100) * 2000;
      const d = (f - freqHz) / 140;
      const trans = 1 - 0.88 * Math.exp(-d * d);
      const x = 68 + (i / 100) * 364;
      const y = 286 - trans * 165;
      if (i === 0) c2d.moveTo(x, y);
      else c2d.lineTo(x, y);
    }
    c2d.stroke();
    c2d.restore();

    const nx = 68 + ((freqHz - 200) / 2000) * 364;
    pg.line(nx, 114, nx, 292, pal.minium, 1.6, [4, 4]);
    pg.text(`${freqHz} Hz`, nx, 308, { align: "center", size: 11, font: "mono", color: pal.minium });

    drawPanel(pg, 476, 60, 238, 270, pg.L("RESONANCE", "RESONANCIA"));
    pg.text(`${freqHz} Hz`, 595, 134, { align: "center", size: 30, font: "mono", color: pal.minium });
    pg.text(`λ ≈ ${(343000 / freqHz).toFixed(0)} mm`, 595, 184, { align: "center", size: 16, font: "mono", color: pal.prussian });
    pg.pill(pg.L("STOP-BAND NOTCH", "BANDA ATENUADA"), 595, 268, { align: "center", fill: pal.verdigris, stroke: pal.verdigris, color: pal.card });
  });
}

// =========================================================================
// X.07: Discrete Gauss-Bonnet Curvature Comparator
// =========================================================================
function x07(pg) {
  let genus = 0;
  let stretch = 1.3; // 0.6 .. 2.0

  const sSlider = pg.addRange({
    labelEn: "Aspect Ratio",
    labelEs: "Proporción",
    min: 0.6,
    max: 2.0,
    step: 0.1,
    value: stretch,
    formatValue: (v) => `${v.toFixed(1)}×`,
    onInput: (v) => { stretch = v; syncInsight(); },
  });

  pg.addToggleGroup({
    options: [
      { id: "0", labelEn: "Genus 0 (Sphere)", labelEs: "Género 0 (Esfera)" },
      { id: "1", labelEn: "Genus 1 (Torus)", labelEs: "Género 1 (Toro)" },
    ],
    value: "0",
    onChange: (v) => { genus = Number(v); syncInsight(); },
  });

  function syncInsight() {
    const chi = 2 - 2 * genus;
    pg.setInsight(
      `Stretching by ${stretch.toFixed(1)}× moves curvature around, yet the total Gauss–Bonnet sum stays locked at ${chi} × 2π = ${chi === 0 ? "0" : "4π"}!`,
      `Estirar ${stretch.toFixed(1)}× redistribuye la curvatura, pero la suma total de Gauss–Bonnet sigue fija en ${chi === 0 ? "0" : "4π"}.`
    );
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { stretch = clamp(Number((stretch + 0.1).toFixed(1)), 0.6, 2.0); sSlider.setValue(stretch); syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { stretch = clamp(Number((stretch - 0.1).toFixed(1)), 0.6, 2.0); sSlider.setValue(stretch); syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();
    const cx = 248;
    const cy = 198;
    const rx = 86 * stretch;
    const ry = 86 / Math.sqrt(stretch);

    c2d.save();
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 3;
    c2d.fillStyle = "rgba(22, 66, 91, 0.12)";
    c2d.beginPath();
    c2d.ellipse(cx, cy, Math.min(180, rx), Math.min(120, ry), 0, 0, Math.PI * 2);
    c2d.fill();
    c2d.stroke();
    if (genus === 1) {
      c2d.fillStyle = pal.bg || "#f3f1eb";
      c2d.strokeStyle = pal.minium;
      c2d.beginPath();
      c2d.ellipse(cx, cy, Math.min(72, rx * 0.42), Math.min(44, ry * 0.36), 0, 0, Math.PI * 2);
      c2d.fill();
      c2d.stroke();
    }
    c2d.restore();

    const chi = 2 - 2 * genus;
    drawPanel(pg, 476, 60, 238, 270, pg.L("GAUSS–BONNET LOCK", "BLOQUEO GAUSS–BONNET"));
    pg.text(chi === 0 ? "0" : "4π", 595, 138, { align: "center", size: 42, font: "mono", color: pal.verdigris });
    pg.text(`χ = 2 − 2g = ${chi}`, 595, 186, { align: "center", size: 14, font: "mono", color: pal.ink });
    pg.pill(pg.L("TOPOLOGY INVARIANT", "INVARIANTE TOPOLÓGICO"), 595, 268, { align: "center", fill: pal.verdigris, stroke: pal.verdigris, color: pal.card });
  });
}

// =========================================================================
// X.08: Cantilever Center-of-Mass & Static Tip-Over Challenge
// =========================================================================
function x08(pg) {
  let reach = 42; // 10 .. 110 mm

  const rSlider = pg.addRange({
    labelEn: "Cantilever L_c",
    labelEs: "Voladizo L_c",
    min: 10,
    max: 110,
    step: 2,
    value: reach,
    formatValue: (v) => `${v} mm`,
    onInput: (v) => { reach = v; syncInsight(); },
  });

  function calc() {
    // Base footprint spans x in [0, 60]; combined CoM shifts right as reach grows
    const comX = 24 + reach * 0.52;
    const margin = 60 - comX;
    return { comX, margin, stable: margin >= 0 };
  }

  function syncInsight() {
    const c = calc();
    if (c.stable) {
      pg.setInsight(
        `Stable! Center of mass sits ${c.margin.toFixed(1)} mm inside the right foot edge. Keep pushing L_c to find the tipping point.`,
        `¡Estable! El centro de masa queda ${c.margin.toFixed(1)} mm dentro del borde derecho del apoyo.`
      );
    } else {
      pg.setInsight(
        `Tipped over! Center of mass passed the right foot edge by ${Math.abs(c.margin).toFixed(1)} mm. Pull L_c back or add counterweight.`,
        `¡Vuelco! El centro de masa rebasó el borde del apoyo por ${Math.abs(c.margin).toFixed(1)} mm. Acorta L_c o añade contrapeso.`
      );
    }
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { reach = clamp(reach + 4, 10, 110); rSlider.setValue(reach); syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { reach = clamp(reach - 4, 10, 110); rSlider.setValue(reach); syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const c = calc();
    const ox = 140;
    const oy = 276;
    const scale = 2.1;

    // Ground
    pg.line(70, oy, 420, oy, pal.graphite, 2);
    // Support column (0..60)
    pg.roundRect(ox, oy - 120, 60 * scale, 120, 4, pal.prussian, pal.card, 1.5);
    // Cantilever arm
    pg.roundRect(ox, oy - 156, (60 + reach) * scale, 36, 4, c.stable ? pal.verdigris : pal.minium, pal.card, 1.5);
    // Plumb line from CoM (light halo keeps semantic green/red crisp over dark column)
    const cx = ox + c.comX * scale;
    pg.line(cx, oy - 138, cx, oy + 14, pal.card, 4.2);
    pg.line(cx, oy - 138, cx, oy + 14, c.stable ? pal.verdigris : pal.minium, 2.2, [5, 4]);
    pg.circle(cx, oy - 138, 8, pal.sienna, pal.card, 2);
    pg.text("CoM", cx, oy - 166, { align: "center", size: 11, font: "mono", color: pal.ink });

    drawPanel(pg, 468, 60, 246, 270, pg.L("TIP-OVER MARGIN", "MARGEN DE VUELCO"));
    pg.text(`${c.margin >= 0 ? "+" : ""}${c.margin.toFixed(1)} mm`, 591, 134, { align: "center", size: 30, font: "mono", color: c.stable ? pal.verdigris : pal.minium });
    pg.text(pg.L("Distance inside base edge", "Distancia dentro de la base"), 591, 162, { align: "center", size: 11, color: pal.slate });
    pg.pill(
      c.stable ? pg.L("STATICALLY STABLE", "ESTABLE") : pg.L("TIPPING OVER!", "¡VUELCO!"),
      591,
      268,
      { align: "center", fill: c.stable ? pal.verdigris : pal.minium, stroke: c.stable ? pal.verdigris : pal.minium, color: pal.card }
    );
  });
}

// =========================================================================
// Guide: Lean 4 Proof Observatory Kernel Gate
// =========================================================================
function proofObservatory(pg) {
  let state = "clean"; // "clean" | "sorry" | "axiom"
  const cfg = {
    clean: { ok: true, labelEn: "0 sorryAx · Standard axioms only", labelEs: "0 sorryAx · Solo axiomas estándar" },
    sorry: { ok: false, labelEn: "sorryAx hole detected!", labelEs: "¡Hueco sorryAx detectado!" },
    axiom: { ok: false, labelEn: "Custom axiom unreviewed!", labelEs: "¡Axioma extra sin auditar!" },
  };
  pg.addToggleGroup({
    options: [
      { id: "clean", labelEn: "Clean Replay", labelEs: "Prueba Limpia" },
      { id: "sorry", labelEn: "Plant sorry", labelEs: "Plantar sorry" },
      { id: "axiom", labelEn: "Extra Axiom", labelEs: "Axioma Extra" },
    ],
    value: state,
    onChange: (v) => { state = v; sync(); },
  });
  function sync() {
    const c = cfg[state];
    pg.setInsight(
      c.ok ? "Kernel replay passed: zero sorryAx stubs and only standard axioms used across every lemma." : `${c.labelEn} Small kernel holds hard veto power — proof cannot pass until resolved.`,
      c.ok ? "Reproducción limpia: cero sorryAx y solo axiomas estándar en cada lema." : `${c.labelEs} El núcleo conserva el veto duro.`
    );
  }
  pg.onKey((ev) => {
    const keys = ["clean", "sorry", "axiom"];
    const i = keys.indexOf(state);
    if (ev.key === "ArrowRight") { state = keys[(i + 1) % keys.length]; sync(); return true; }
    if (ev.key === "ArrowLeft") { state = keys[(i + keys.length - 1) % keys.length]; sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const ok = cfg[state].ok;
    const steps = [
      { t: "01 Spec", c: pal.prussian },
      { t: "02 DAG", c: pal.prussian },
      { t: "03 Tactics", c: state === "sorry" ? pal.minium : pal.sienna },
      { t: "04 Kernel", c: ok ? pal.verdigris : pal.minium },
    ];
    steps.forEach((st, i) => {
      const x = 48 + i * 102;
      pg.roundRect(x, 148, 86, 98, 8, st.c, pal.card, 1.5);
      pg.text(st.t, x + 43, 197, { align: "center", baseline: "middle", size: 12, font: "mono", color: pal.card });
    });
    drawPanel(pg, 476, 60, 238, 270, pg.L("KERNEL VERDICT", "DICTAMEN"));
    pg.text(ok ? "PASS" : "BLOCKED", 595, 146, { align: "center", size: 32, font: "mono", color: ok ? pal.verdigris : pal.minium });
    pg.pill(ok ? pg.L("0 SORRY HOLES", "0 HUECOS") : pg.L("VETO TRIGGERED", "VETO ACTIVO"), 595, 268, { align: "center", fill: ok ? pal.verdigris : pal.minium, stroke: ok ? pal.verdigris : pal.minium, color: pal.card });
  });
}

// =========================================================================
// Guide: The AI Loop (Verifier + Blind Review Gate)
// =========================================================================
function aiLoop(pg) {
  let mode = "both"; // "none" | "review" | "both"
  const rates = { none: 38, review: 16, both: 3 };
  pg.addToggleGroup({
    options: [
      { id: "none", labelEn: "Draft Only", labelEs: "Solo Borrador" },
      { id: "review", labelEn: "+ Blind Review", labelEs: "+ Revisión Ciega" },
      { id: "both", labelEn: "+ Python Verifier", labelEs: "+ Verificador Python" },
    ],
    value: mode,
    onChange: (v) => { mode = v; sync(); },
  });
  function sync() {
    const r = rates[mode];
    pg.setInsight(
      mode === "both" ? `Both gates active: illustrative defect escape drops to ~${r}% — deterministic checks hold hard veto power.` : `Illustrative escape rate jumps to ~${r}% when skipping deterministic verification or blind review!`,
      mode === "both" ? `Ambas compuertas activas: la fuga ilustrativa baja a ~${r}%.` : `Sin verificador o revisión ciega, la fuga ilustrativa sube a ~${r}%.`
    );
  }
  pg.onKey((ev) => {
    const keys = ["none", "review", "both"];
    const i = keys.indexOf(mode);
    if (ev.key === "ArrowRight") { mode = keys[(i + 1) % keys.length]; sync(); return true; }
    if (ev.key === "ArrowLeft") { mode = keys[(i + keys.length - 1) % keys.length]; sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const r = rates[mode];
    pg.roundRect(46, 60, 404, 270, 10, pal.card, pal.ruleStrong, 1.3);
    pg.text(pg.L("ILLUSTRATIVE PLANTED-DEFECT ESCAPE RATE", "TASA ILUSTRATIVA DE FUGA DE DEFECTOS"), 248, 86, { align: "center", size: 11, color: pal.slate });
    const rows = [
      { id: "none", label: pg.L("Draft only", "Solo borrador"), y: 126, val: 38, col: pal.minium },
      { id: "review", label: pg.L("+ Blind review", "+ Revisión ciega"), y: 194, val: 16, col: pal.sienna },
      { id: "both", label: pg.L("+ Python verifier", "+ Verificador"), y: 262, val: 3, col: pal.verdigris },
    ];
    rows.forEach((rw) => {
      pg.text(rw.label, 68, rw.y - 8, { size: 12, color: pal.ink });
      pg.text(`${rw.val}%`, 422, rw.y - 8, { align: "right", size: 11, font: "mono", color: rw.id === mode ? rw.col : pal.slate });
      pg.roundRect(68, rw.y, 354, 24, 6, pal.deep);
      pg.roundRect(68, rw.y, Math.max(18, (rw.val / 40) * 354), 24, 6, rw.id === mode ? rw.col : pal.slate);
    });
    drawPanel(pg, 476, 60, 238, 270, pg.L("ESCAPE RISK", "RIESGO"));
    pg.text(`~${r}%`, 595, 146, { align: "center", size: 38, font: "mono", color: mode === "both" ? pal.verdigris : mode === "review" ? pal.sienna : pal.minium });
    pg.pill(mode === "both" ? pg.L("CLOSED LOOP", "CICLO CERRADO") : pg.L("OPEN RISK", "RIESGO ABIERTO"), 595, 268, { align: "center", fill: mode === "both" ? pal.verdigris : mode === "review" ? pal.sienna : pal.minium, stroke: mode === "both" ? pal.verdigris : mode === "review" ? pal.sienna : pal.minium, color: pal.card });
  });
}

export const PLAYGROUNDS = { x01, x02, x03, x04, x05, x06, x07, x08, "proof-observatory": proofObservatory, "ai-loop": aiLoop };
