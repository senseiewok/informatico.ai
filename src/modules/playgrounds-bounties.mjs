/**
 * @module playgrounds-bounties
 * Phenomenon-first interactive playgrounds for Informatico.ai Bounty Folios B.01–B.06 (Law 24).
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
// B.01: Sidon B2 / Golomb Ruler (12 ticks, 0..11)
// =========================================================================
function b01(pg) {
  const N = 12;
  let marks = new Set([0, 1, 4, 9, 11]); // Optimal 5-mark Golomb ruler of length 11
  let cursor = 0;

  function analyzeGaps() {
    const arr = [...marks].sort((a, b) => a - b);
    const byGap = new Map();
    for (let i = 0; i < arr.length; i++) {
      for (let j = i + 1; j < arr.length; j++) {
        const g = arr[j] - arr[i];
        if (!byGap.has(g)) byGap.set(g, []);
        byGap.get(g).push([arr[i], arr[j]]);
      }
    }
    const dups = [];
    byGap.forEach((pairs, g) => {
      if (pairs.length > 1) dups.push({ gap: g, pairs });
    });
    return { arr, totalPairs: (arr.length * (arr.length - 1)) / 2, uniqueGaps: byGap.size, dups };
  }

  function syncInsight() {
    const st = analyzeGaps();
    if (st.dups.length > 0) {
      const d = st.dups[0];
      pg.setInsight(
        `Duplicate gap of ${d.gap}! ${d.pairs.map(([a, b]) => `(${a},${b})`).join(" and ")} share length ${d.gap}. Remove or move one mark.`,
        `¡Distancia repetida de ${d.gap}! ${d.pairs.map(([a, b]) => `(${a},${b})`).join(" y ")} miden ${d.gap}. Mueve o quita una marca.`
      );
    } else if (st.arr.length >= 5) {
      pg.setInsight(
        `${st.arr.length} marks packed in 0–11 with all ${st.totalPairs} pairwise distances unique! {0, 1, 4, 9, 11} is an optimal 5-mark Golomb ruler.`,
        `¡${st.arr.length} marcas en 0–11 con las ${st.totalPairs} distancias únicas! {0, 1, 4, 9, 11} es una regla de Golomb óptima de 5 marcas.`
      );
    } else {
      pg.setInsight(
        `${st.arr.length} marks placed (${st.uniqueGaps} unique gaps). Try packing 5 marks inside 0–11 with zero repeated distances.`,
        `${st.arr.length} marcas colocadas (${st.uniqueGaps} distancias únicas). Intenta colocar 5 marcas en 0–11 sin repetir ninguna.`
      );
    }
  }

  pg.addButton({
    labelEn: "Clear Marks",
    labelEs: "Limpiar",
    onClick: () => { marks.clear(); syncInsight(); },
  });
  pg.addButton({
    labelEn: "Load Optimal 5",
    labelEs: "Cargar Óptima (5)",
    accent: true,
    onClick: () => { marks = new Set([0, 1, 4, 9, 11]); syncInsight(); },
  });

  const x0 = 60;
  const stepX = 58;
  const rulerY = 232;

  pg.onPointer({
    click: (pt) => {
      if (pt.y >= 170 && pt.y <= 290) {
        const idx = Math.round((pt.x - x0) / stepX);
        if (idx >= 0 && idx < N) {
          cursor = idx;
          if (marks.has(idx)) marks.delete(idx);
          else marks.add(idx);
          syncInsight();
        }
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { cursor = (cursor + 1) % N; return true; }
    if (ev.key === "ArrowLeft") { cursor = (cursor + N - 1) % N; return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      if (marks.has(cursor)) marks.delete(cursor);
      else marks.add(cursor);
      syncInsight();
      return true;
    }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    pg.clear();
    pg.text(pg.L("CLICK TICKS 0–11 TO BUILD A NO-DUPLICATE-GAP RULER", "HAZ CLIC EN 0–11 PARA ARMAR UNA REGLA SIN DISTANCIAS REPETIDAS"), pg.W / 2, 34, { align: "center", size: 11, color: pal.slate });

    const st = analyzeGaps();
    const dupSet = new Set(st.dups.map((d) => d.gap));

    // Pairwise gap arcs above ruler
    for (let i = 0; i < st.arr.length; i++) {
      for (let j = i + 1; j < st.arr.length; j++) {
        const a = st.arr[i];
        const b = st.arr[j];
        const g = b - a;
        const isDup = dupSet.has(g);
        const ax = x0 + a * stepX;
        const bx = x0 + b * stepX;
        const midX = (ax + bx) / 2;
        const h = 24 + g * 12.5;
        c2d.save();
        c2d.strokeStyle = isDup ? pal.minium : pal.verdigris;
        c2d.globalAlpha = isDup ? 0.95 : 0.35;
        c2d.lineWidth = isDup ? 2.8 : 1.5;
        c2d.beginPath();
        c2d.moveTo(ax, rulerY - 12);
        c2d.quadraticCurveTo(midX, rulerY - 12 - h, bx, rulerY - 12);
        c2d.stroke();
        c2d.restore();
      }
    }

    // Wooden ruler bar
    pg.roundRect(x0 - 24, rulerY - 8, (N - 1) * stepX + 48, 34, 8, pal.deep, pal.ruleStrong, 1.8);
    for (let i = 0; i < N; i++) {
      const tx = x0 + i * stepX;
      const on = marks.has(i);
      pg.line(tx, rulerY - 8, tx, rulerY + 8, on ? pal.minium : pal.slate, on ? 3 : 1.5);
      if (focused && cursor === i) {
        pg.circle(tx, rulerY + 12, 18, null, pal.ink, 2);
      }
      pg.circle(tx, rulerY + 12, on ? 12 : 7, on ? pal.minium : pal.card, on ? pal.card : pal.ruleStrong, 1.8);
      pg.text(String(i), tx, rulerY + 48, { align: "center", size: 12, font: "mono", color: on ? pal.minium : pal.ink });
    }

    pg.pill(
      st.dups.length
        ? pg.L(`${st.dups.length} COLLIDING GAP(S)`, `${st.dups.length} DISTANCIA(S) REPETIDA(S)`)
        : pg.L(`${st.arr.length} MARKS · ${st.uniqueGaps}/${st.totalPairs} UNIQUE GAPS`, `${st.arr.length} MARCAS · ${st.uniqueGaps}/${st.totalPairs} DISTANCIAS ÚNICAS`),
      pg.W / 2,
      344,
      { align: "center", fill: st.dups.length ? pal.minium : pal.verdigris, stroke: st.dups.length ? pal.minium : pal.verdigris, color: pal.card }
    );
  });
}

// =========================================================================
// B.02: Surface-Code Fault-Tolerance Threshold Comparator
// =========================================================================
function b02(pg) {
  let pPhysPct = 0.45; // 0.1% .. 2.5%
  const pThrPct = 1.0;

  function logicalErr(d, pPct) {
    // Canonical scaling p_L ~ 0.1 * (p / p_th)^((d + 1)/2) clamped to [1e-12, 0.5]
    const ratio = pPct / pThrPct;
    const exp = (d + 1) / 2;
    return clamp(0.1 * Math.pow(ratio, exp), 1e-12, 0.5);
  }

  const pSlider = pg.addRange({
    labelEn: "Gate Error p",
    labelEs: "Error Físico p",
    min: 0.1,
    max: 2.5,
    step: 0.05,
    value: pPhysPct,
    formatValue: (v) => `${v.toFixed(2)}%`,
    onInput: (v) => { pPhysPct = v; syncInsight(); },
  });

  pg.addButton({
    labelEn: "Below Threshold (0.3%)",
    labelEs: "Bajo Umbral (0.3%)",
    accent: true,
    onClick: () => { pPhysPct = 0.3; pSlider.setValue(0.3); syncInsight(); },
  });
  pg.addButton({
    labelEn: "Above Threshold (1.6%)",
    labelEs: "Sobre Umbral (1.6%)",
    onClick: () => { pPhysPct = 1.6; pSlider.setValue(1.6); syncInsight(); },
  });

  function syncInsight() {
    const e15 = logicalErr(15, pPhysPct);
    const e3 = logicalErr(3, pPhysPct);
    if (pPhysPct < pThrPct) {
      pg.setInsight(
        `Below the ~1% threshold (${pPhysPct.toFixed(2)}%): scaling from d=3 to d=15 slashes logical errors by ${(e3 / e15).toFixed(0)}×!`,
        `Debajo del umbral ~1% (${pPhysPct.toFixed(2)}%): pasar de d=3 a d=15 reduce los errores lógicos ${(e3 / e15).toFixed(0)}×.`
      );
    } else if (Math.abs(pPhysPct - pThrPct) < 0.05) {
      pg.setInsight(
        "Right at the 1.0% threshold — all grid sizes tie! Drop lower so error correction actually helps.",
        "Justo en el umbral de 1.0%: todas las mallas empatan. Baja más el error físico para que corregir funcione."
      );
    } else {
      pg.setInsight(
        `Above the ~1% threshold (${pPhysPct.toFixed(2)}%): adding more noisy qubits makes logical errors WORSE (d=15 fails more than d=3)!`,
        `Sobre el umbral ~1% (${pPhysPct.toFixed(2)}%): agregar más qubits ruidosos EMPEORA el error lógico (d=15 falla más que d=3).`
      );
    }
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") { pPhysPct = clamp(Number((pPhysPct - 0.1).toFixed(2)), 0.1, 2.5); pSlider.setValue(pPhysPct); syncInsight(); return true; }
    if (ev.key === "ArrowRight") { pPhysPct = clamp(Number((pPhysPct + 0.1).toFixed(2)), 0.1, 2.5); pSlider.setValue(pPhysPct); syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const below = pPhysPct < pThrPct;
    pg.text(pg.L("LOGICAL ERROR RATE (LOG SCALE) · BIGGER GRIDS WIN ONLY BELOW 1%", "TASA DE ERROR LÓGICO (ESCALA LOG) · MALLAS GRANDES GANAN SOLO BAJO 1%"), pg.W / 2, 32, { align: "center", size: 11, color: pal.slate });

    const distances = [3, 7, 15];
    const bx = 54;
    const bw = 468;
    const rowY = [100, 182, 264];

    distances.forEach((d, idx) => {
      const y = rowY[idx];
      const err = logicalErr(d, pPhysPct);
      const logSpan = (Math.log10(err) + 10) / 10; // map 1e-10 .. 1e0 -> 0..1
      const frac = clamp(logSpan, 0.04, 1);
      const fill = below ? (d === 15 ? pal.verdigris : pal.prussian) : (d === 15 ? pal.minium : pal.sienna);

      pg.text(`d = ${d} (${d * d} qubits)`, bx, y - 10, { size: 12, font: "mono", color: pal.ink });
      pg.roundRect(bx, y, bw, 30, 8, pal.deep, pal.ruleStrong, 1.2);
      pg.roundRect(bx, y, Math.max(12, frac * bw), 30, 8, fill);
      pg.text(err < 0.001 ? err.toExponential(1) : `${(err * 100).toFixed(2)}%`, bx + bw - 10, y + 15, {
        readout: [`Logical error, d = ${d}`, `Error lógico, d = ${d}`],
        align: "right",
        baseline: "middle",
        size: 11,
        font: "mono",
        color: frac > 0.88 ? pal.card : pal.ink,
      });
    });

    // Right status panel
    drawPanel(pg, 548, 66, 176, 262, pg.L("REGIME", "RÉGIMEN"));
    pg.text(`${pPhysPct.toFixed(2)}%`, 636, 134, { align: "center", size: 32, font: "mono", color: below ? pal.verdigris : pal.minium });
    pg.text(pg.L("vs. 1.00% threshold", "vs. umbral 1.00%"), 636, 160, { align: "center", size: 11, color: pal.slate });
    pg.pill(
      below ? pg.L("SUPPRESSION WORKS", "CORRECCIÓN ACTIVA") : pg.L("ERRORS AMPLIFY", "ERRORES CRECEN"),
      636,
      238,
      { align: "center", fill: below ? pal.verdigris : pal.minium, stroke: below ? pal.verdigris : pal.minium, color: pal.card }
    );
  });
}

// =========================================================================
// B.03: SIMP Mineralized Low-Carbon Concrete Slab Sandbox
// =========================================================================
function b03(pg) {
  const COLS = 12;
  const ROWS = 4;
  const solid = new Uint8Array(COLS * ROWS);
  let mineralized = true;
  let cursor = 0;

  function loadSolid() {
    solid.fill(1);
    mineralized = false;
  }
  function loadSimp(withCo2) {
    solid.fill(1);
    // Symmetric low-stress bottom-center arch cutout leaving top compression & diagonal struts
    [3, 4, 5, 6, 7, 8].forEach((c) => { solid[3 * COLS + c] = 0; });
    [4, 5, 6, 7].forEach((c) => { solid[2 * COLS + c] = 0; });
    [5, 6].forEach((c) => { solid[1 * COLS + c] = 0; });
    mineralized = withCo2;
  }
  loadSimp(true);

  function metrics() {
    let filled = 0;
    for (let i = 0; i < solid.length; i++) filled += solid[i];
    const frac = filled / solid.length;
    const baseCo2 = 72; // solid Portland slab kg CO2e/m2
    const co2Raw = baseCo2 * frac;
    const co2Net = Math.max(8, co2Raw - (mineralized ? 14 * frac : 0));
    const safeTop = solid[0] + solid[COLS - 1] === 2 && filled >= 26;
    return { filled, frac, co2Net, safeTop };
  }

  function syncInsight() {
    const m = metrics();
    if (!m.safeTop) {
      pg.setInsight(
        `Too hollow (${Math.round(m.frac * 100)}% material)! Keep corner supports and enough ribs so the slab stays stiff.`,
        `¡Demasiado hueca (${Math.round(m.frac * 100)}% material)! Mantén apoyos en esquinas y suficientes costillas.`
      );
    } else if (m.co2Net <= 45) {
      pg.setInsight(
        `Target met! ${m.co2Net.toFixed(1)} kg CO₂e/m² (≤ 45 goal) using ${Math.round(m.frac * 100)}% concrete volume with mineralized CO₂ lock-in.`,
        `¡Meta cumplida! ${m.co2Net.toFixed(1)} kg CO₂e/m² (≤ 45) con ${Math.round(m.frac * 100)}% de volumen y CO₂ mineralizado.`
      );
    } else {
      pg.setInsight(
        `Net carbon is ${m.co2Net.toFixed(1)} kg CO₂e/m² (above 45 goal). Click dead concrete cells away or turn on CO₂ mineralization.`,
        `Carbono neto: ${m.co2Net.toFixed(1)} kg CO₂e/m² (sobre 45). Quita celdas ociosas o activa mineralización de CO₂.`
      );
    }
  }

  pg.addButton({ labelEn: "Solid Slab", labelEs: "Losa Sólida", onClick: () => { loadSolid(); syncInsight(); } });
  pg.addButton({ labelEn: "SIMP Arch", labelEs: "Arco SIMP", onClick: () => { loadSimp(false); syncInsight(); } });
  pg.addButton({ labelEn: "SIMP + CO₂ Lock", labelEs: "SIMP + CO₂", accent: true, onClick: () => { loadSimp(true); syncInsight(); } });

  const gx = 52;
  const gy = 98;
  const cw = 36;
  const ch = 44;

  pg.onPointer({
    click: (pt) => {
      const c = Math.floor((pt.x - gx) / (cw + 2));
      const r = Math.floor((pt.y - gy) / (ch + 2));
      if (c >= 0 && c < COLS && r >= 0 && r < ROWS) {
        const idx = r * COLS + c;
        cursor = idx;
        solid[idx] = solid[idx] ? 0 : 1;
        syncInsight();
      }
    },
  });

  pg.onKey((ev) => {
    const c = cursor % COLS;
    const r = Math.floor(cursor / COLS);
    if (ev.key === "ArrowRight") { cursor = r * COLS + ((c + 1) % COLS); return true; }
    if (ev.key === "ArrowLeft") { cursor = r * COLS + ((c + COLS - 1) % COLS); return true; }
    if (ev.key === "ArrowDown") { cursor = ((r + 1) % ROWS) * COLS + c; return true; }
    if (ev.key === "ArrowUp") { cursor = ((r + ROWS - 1) % ROWS) * COLS + c; return true; }
    if (ev.key === "Enter" || ev.key === " ") { solid[cursor] = solid[cursor] ? 0 : 1; syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    pg.clear();
    pg.text(pg.L("CLICK BEAM CELLS TO CARVE OR FILL CONCRETE", "HAZ CLIC EN LA VIGA PARA QUITAR O PONER CONCRETO"), gx + 225, 42, { align: "center", size: 11, color: pal.slate });

    // Load arrow at top center
    pg.arrow(gx + (COLS * (cw + 2)) / 2, 54, gx + (COLS * (cw + 2)) / 2, 92, pal.sienna, 3, 8);

    for (let r = 0; r < ROWS; r++) {
      for (let c = 0; c < COLS; c++) {
        const idx = r * COLS + c;
        const x = gx + c * (cw + 2);
        const y = gy + r * (ch + 2);
        const on = solid[idx] === 1;
        pg.roundRect(x, y, cw, ch, 4, on ? (mineralized ? pal.verdigris : pal.prussian) : pal.deep, on ? pal.card : pal.rule, 1);
        if (focused && idx === cursor) pg.roundRect(x - 1, y - 1, cw + 2, ch + 2, 5, null, pal.ink, 2);
      }
    }

    // Corner supports
    pg.roundRect(gx - 6, gy + ROWS * (ch + 2), 42, 18, 4, pal.graphite, pal.ink, 1.2);
    pg.roundRect(gx + (COLS - 1) * (cw + 2), gy + ROWS * (ch + 2), 42, 18, 4, pal.graphite, pal.ink, 1.2);

    const m = metrics();
    drawPanel(pg, 536, 56, 190, 286, pg.L("CARBON & MASS", "CARBONO Y MASA"));
    pg.text(`${m.co2Net.toFixed(1)}`, 631, 128, { align: "center", size: 34, font: "mono", color: m.co2Net <= 45 && m.safeTop ? pal.verdigris : pal.minium });
    pg.text("kg CO₂e / m²", 631, 152, { align: "center", size: 11, color: pal.slate });
    pg.text(`${pg.L("Volume:", "Volumen:")} ${Math.round(m.frac * 100)}%`, 631, 196, { readout: true, align: "center", size: 12, font: "mono", color: pal.ink });
    pg.text(pg.L("Goal ≤ 45 kg/m²", "Meta ≤ 45 kg/m²"), 631, 222, { align: "center", size: 11, color: pal.slate });
    pg.pill(
      !m.safeTop ? pg.L("TOO HOLLOW", "MUY HUECA") : m.co2Net <= 45 ? pg.L("SUB-45 GOAL MET", "META CUMPLIDA") : pg.L("ABOVE 45 GOAL", "SOBRE META 45"),
      631,
      290,
      { align: "center", fill: m.safeTop && m.co2Net <= 45 ? pal.verdigris : pal.minium, stroke: m.safeTop && m.co2Net <= 45 ? pal.verdigris : pal.minium, color: pal.card }
    );
  });
}

// =========================================================================
// B.04: Zero-Rebar Vault & Sky-Cooling Roof Toy
// =========================================================================
function b04(pg) {
  let riseM = 3.5; // 1.5 .. 5.5 m on 16 m span
  let albedo = 0.86; // 0.25 .. 0.92

  const riseSlider = pg.addRange({
    labelEn: "Vault Rise f",
    labelEs: "Altura Bóveda f",
    min: 1.5,
    max: 5.5,
    step: 0.2,
    value: riseM,
    formatValue: (v) => `${v.toFixed(1)} m`,
    onInput: (v) => { riseM = v; syncInsight(); },
  });

  const albSlider = pg.addRange({
    labelEn: "Roof Reflectance",
    labelEs: "Reflectancia Techo",
    min: 0.25,
    max: 0.92,
    step: 0.01,
    value: albedo,
    formatValue: (v) => `${Math.round(v * 100)}%`,
    onInput: (v) => { albedo = v; syncInsight(); },
  });

  function calc() {
    // Simple parabolic arch thrust H = w L^2 / (8 f) with w=18 kN/m, L=16 m
    const thrustKn = (18 * 16 * 16) / (8 * riseM);
    const coolDropC = (albedo - 0.25) * 9.5;
    return { thrustKn, coolDropC };
  }

  function syncInsight() {
    const c = calc();
    pg.setInsight(
      `Crown rise ${riseM.toFixed(1)} m holds sideways thrust to ${c.thrustKn.toFixed(0)} kN with zero steel, while ${Math.round(albedo * 100)}% reflectance cools interior peaks by ~${c.coolDropC.toFixed(1)}°C!`,
      `Una altura de ${riseM.toFixed(1)} m reduce el empuje lateral a ${c.thrustKn.toFixed(0)} kN sin acero, y ${Math.round(albedo * 100)}% de reflectancia baja el pico interior ~${c.coolDropC.toFixed(1)}°C.`
    );
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowUp") { riseM = clamp(Number((riseM + 0.2).toFixed(1)), 1.5, 5.5); riseSlider.setValue(riseM); syncInsight(); return true; }
    if (ev.key === "ArrowDown") { riseM = clamp(Number((riseM - 0.2).toFixed(1)), 1.5, 5.5); riseSlider.setValue(riseM); syncInsight(); return true; }
    if (ev.key === "ArrowRight") { albedo = clamp(Number((albedo + 0.04).toFixed(2)), 0.25, 0.92); albSlider.setValue(albedo); syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { albedo = clamp(Number((albedo - 0.04).toFixed(2)), 0.25, 0.92); albSlider.setValue(albedo); syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();
    const { thrustKn, coolDropC } = calc();

    // Sun & reflected rays proportional to albedo
    const sunX = 110;
    const sunY = 58;
    pg.circle(sunX, sunY, 18, "#fde047", "#d97706", 2);
    const xL = 88;
    const xR = 472;
    const yBase = 294;
    const risePx = riseM * 26;
    const midX = (xL + xR) / 2;

    pg.arrow(sunX + 20, sunY + 12, midX - 18, yBase - risePx - 12, "#d97706", 2.2, 7);
    const refLen = 35 + albedo * 85;
    pg.arrow(midX - 10, yBase - risePx - 14, midX - 10 + refLen, yBase - risePx - 14 - refLen * 0.55, pal.verdigris, 2.6, 8);

    // Masonry arch colored toward crisp white/limestone as albedo increases
    const tone = Math.round(120 + albedo * 130);
    const roofCol = `rgb(${tone}, ${Math.min(255, tone + 4)}, ${Math.min(255, tone + 10)})`;
    c2d.save();
    c2d.strokeStyle = roofCol;
    c2d.lineWidth = 22;
    c2d.lineCap = "round";
    c2d.beginPath();
    c2d.moveTo(xL, yBase);
    c2d.quadraticCurveTo(midX, yBase - risePx * 2, xR, yBase);
    c2d.stroke();
    c2d.strokeStyle = pal.ink;
    c2d.lineWidth = 2;
    c2d.stroke();
    c2d.restore();

    // Sideways thrust arrows at abutments
    const tLen = clamp(thrustKn * 0.14, 18, 66);
    pg.arrow(xL, yBase + 6, xL - tLen, yBase + 6, pal.minium, 3, 8);
    pg.arrow(xR, yBase + 6, xR + tLen, yBase + 6, pal.minium, 3, 8);
    pg.text(`H = ${thrustKn.toFixed(0)} kN`, midX, yBase + 38, { align: "center", size: 12, font: "mono", color: pal.minium });

    drawPanel(pg, 536, 62, 188, 270, pg.L("VAULT + COOLING", "BÓVEDA + FRÍO"));
    pg.text(`${thrustKn.toFixed(0)} kN`, 630, 126, { align: "center", size: 28, font: "mono", color: pal.minium });
    pg.text(pg.L("Sideways Thrust H", "Empuje Lateral H"), 630, 148, { align: "center", size: 11, color: pal.slate });
    pg.text(`−${coolDropC.toFixed(1)} °C`, 630, 214, { align: "center", size: 28, font: "mono", color: pal.verdigris });
    pg.text(pg.L("Passive Cooling", "Enfriamiento Pasivo"), 630, 236, { align: "center", size: 11, color: pal.slate });
    pg.pill(pg.L("ZERO REBAR · 16 m SPAN", "SIN ACERO · 16 m"), 630, 294, { align: "center", fill: pal.prussian, stroke: pal.prussian, color: pal.card });
  });
}

// =========================================================================
// B.05: Sparse Equation Discovery Puzzle (Noise vs Sparsity Cutoff)
// =========================================================================
function b05(pg) {
  let noise = 0.25;
  let cutoff = 0.22;

  const terms = [
    { name: "1.0·x", trueTerm: true, w: 1.0 },
    { name: "−0.5·x³", trueTerm: true, w: 0.52 },
    { name: "0.28·x⁵", trueTerm: false, w: 0.28 },
    { name: "0.19·sin(4x)", trueTerm: false, w: 0.19 },
    { name: "0.11·x²", trueTerm: false, w: 0.11 },
  ];

  const nSlider = pg.addRange({
    labelEn: "Sensor Noise σ",
    labelEs: "Ruido σ",
    min: 0.05,
    max: 0.6,
    step: 0.05,
    value: noise,
    formatValue: (v) => v.toFixed(2),
    onInput: (v) => { noise = v; syncInsight(); },
  });

  const lSlider = pg.addRange({
    labelEn: "Sparsity Cutoff λ",
    labelEs: "Corte λ",
    min: 0.0,
    max: 0.7,
    step: 0.02,
    value: cutoff,
    formatValue: (v) => v.toFixed(2),
    onInput: (v) => { cutoff = v; syncInsight(); },
  });

  function activeTerms() {
    return terms.filter((t) => {
      const eff = t.trueTerm ? t.w : t.w * (0.65 + noise * 0.8);
      return eff >= cutoff;
    });
  }

  function syncInsight() {
    const act = activeTerms();
    const ok = act.length === 2 && act.every((t) => t.trueTerm);
    if (ok) {
      pg.setInsight(
        "Clean discovery! Cutoff λ pruned every noise wiggle while keeping the exact 2 true terms: x − 0.5·x³.",
        "¡Descubrimiento limpio! El corte λ podó el ruido y dejó solo los 2 términos reales: x − 0.5·x³."
      );
    } else if (act.length > 2) {
      pg.setInsight(
        `Overfitting (${act.length} terms active): noisy wiggle terms survived. Raise λ to sharpen the Pareto frontier!`,
        `Sobreajuste (${act.length} términos activos): sobrevivieron términos de ruido. Sube λ para limpiar la ecuación.`
      );
    } else {
      pg.setInsight(
        `Underfitting (${act.length} term left): λ is too aggressive and pruned real physics. Lower λ gently.`,
        `Subajuste (${act.length} término): λ está muy alto y borró física real. Bájalo un poco.`
      );
    }
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { cutoff = clamp(Number((cutoff + 0.04).toFixed(2)), 0, 0.7); lSlider.setValue(cutoff); syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { cutoff = clamp(Number((cutoff - 0.04).toFixed(2)), 0, 0.7); lSlider.setValue(cutoff); syncInsight(); return true; }
    if (ev.key === "ArrowUp") { noise = clamp(Number((noise + 0.05).toFixed(2)), 0.05, 0.6); nSlider.setValue(noise); syncInsight(); return true; }
    if (ev.key === "ArrowDown") { noise = clamp(Number((noise - 0.05).toFixed(2)), 0.05, 0.6); nSlider.setValue(noise); syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();
    pg.text(pg.L("PRUNE NOISE TERMS TO RECOVER THE TRUE GOVERNING LAW", "PODA TÉRMINOS DE RUIDO PARA RECUPERAR LA LEY REAL"), pg.W / 2, 32, { align: "center", size: 11, color: pal.slate });

    // Left: noisy points + true curve
    pg.roundRect(42, 54, 412, 290, 10, pal.card, pal.ruleStrong, 1.4);
    const ox = 248;
    const oy = 200;
    pg.line(60, oy, 438, oy, pal.rule, 1);
    pg.line(ox, 68, ox, 330, pal.rule, 1);

    // True curve f(x) = x - 0.5 x^3 for x in [-1.5, 1.5]
    c2d.save();
    c2d.strokeStyle = pal.verdigris;
    c2d.lineWidth = 2.6;
    c2d.beginPath();
    for (let i = 0; i <= 60; i++) {
      const x = -1.5 + (i / 60) * 3.0;
      const y = x - 0.5 * x * x * x;
      const px = ox + x * 116;
      const py = oy - y * 130;
      if (i === 0) c2d.moveTo(px, py);
      else c2d.lineTo(px, py);
    }
    c2d.stroke();
    c2d.restore();

    // Deterministic pseudo-noisy dots
    for (let i = 0; i < 24; i++) {
      const x = -1.42 + (i / 23) * 2.84;
      const jitter = Math.sin(i * 12.9898) * noise * 0.65;
      const y = x - 0.5 * x * x * x + jitter;
      pg.circle(ox + x * 116, oy - y * 130, 4, pal.sienna, pal.card, 1);
    }

    // Right: candidate terms bar checklist
    drawPanel(pg, 476, 54, 246, 290, pg.L("CANDIDATE TERMS (STLSQ)", "TÉRMINOS CANDIDATOS"));
    const act = new Set(activeTerms().map((t) => t.name));
    terms.forEach((t, idx) => {
      const kept = act.has(t.name);
      const y = 104 + idx * 44;
      const col = kept ? (t.trueTerm ? pal.verdigris : pal.minium) : pal.deep;
      pg.roundRect(494, y, 210, 32, 7, col, kept ? col : pal.rule, 1.2);
      pg.text(
        `${kept ? "✓" : "×"}  ${t.name}`,
        508,
        y + 16,
        { baseline: "middle", size: 12, font: "mono", color: kept ? pal.card : pal.slate }
      );
    });
  });
}

// =========================================================================
// B.06: Tensor-Network Bond Dimension & Gauge Anomaly Balance
// =========================================================================
function b06(pg) {
  let chi = 8; // 1..32
  let deltaY = 0.0; // 0.0 (balanced) vs 0.25 (broken anomaly)

  const chiSlider = pg.addRange({
    labelEn: "Bond Dim χ",
    labelEs: "Dimensión χ",
    min: 1,
    max: 32,
    step: 1,
    value: chi,
    formatValue: (v) => String(v),
    onInput: (v) => { chi = v; syncInsight(); },
  });

  pg.addToggleGroup({
    options: [
      { id: "0", labelEn: "Balanced δY = 0", labelEs: "Balanceado δY = 0" },
      { id: "0.25", labelEn: "Perturb δY = 0.25", labelEs: "Alterar δY = 0.25" },
    ],
    value: "0",
    onChange: (v) => { deltaY = parseFloat(v); syncInsight(); },
  });

  function calc() {
    // Entropy error decays cleanly as 1 / sqrt(chi)
    const errPct = clamp(32 / Math.pow(chi, 0.78), 0.8, 32);
    // Standard Model cubic hypercharge sum shifts away from 0 when deltaY != 0
    const anomalySum = Math.abs(Math.pow(1 + deltaY, 3) - 1) * 3.1;
    return { errPct, anomalySum };
  }

  function syncInsight() {
    const c = calc();
    if (c.anomalySum > 0.01) {
      pg.setInsight(
        `Gauge anomaly broken! ΣY³ drifted to ${c.anomalySum.toFixed(2)} (must equal 0). Reset δY = 0 to restore consistency.`,
        `¡Anomalía de norma rota! ΣY³ subió a ${c.anomalySum.toFixed(2)} (debe ser 0). Regresa δY = 0 para restaurar el balance.`
      );
    } else {
      pg.setInsight(
        `Balanced hypercharge (ΣY³ = 0) and bond dimension χ = ${chi}: entanglement approximation error drops to ${c.errPct.toFixed(1)}%!`,
        `Hipercarga balanceada (ΣY³ = 0) y dimensión χ = ${chi}: el error de aproximación baja a ${c.errPct.toFixed(1)}%.`
      );
    }
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { chi = clamp(chi + 2, 1, 32); chiSlider.setValue(chi); syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { chi = clamp(chi - 2, 1, 32); chiSlider.setValue(chi); syncInsight(); return true; }
    return false;
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();
    const { errPct, anomalySum } = calc();

    // Left: Exact vs MPS curve convergence
    pg.roundRect(42, 54, 424, 290, 10, pal.card, pal.ruleStrong, 1.4);
    pg.text(pg.L("EXACT STATE vs. MPS APPROXIMATION", "ESTADO EXACTO vs. APROXIMACIÓN MPS"), 254, 80, { align: "center", size: 11, color: pal.slate });

    const drawCurve = (dashed, col, ampErr) => {
      c2d.save();
      c2d.strokeStyle = col;
      c2d.lineWidth = dashed ? 2.4 : 2.8;
      if (dashed) c2d.setLineDash([7, 5]);
      c2d.beginPath();
      for (let i = 0; i <= 80; i++) {
        const u = i / 80;
        const x = 68 + u * 372;
        const exact = Math.sin(u * Math.PI * 3) * 0.65 + Math.cos(u * Math.PI * 5) * 0.25;
        const approx = exact - ampErr * Math.cos(u * Math.PI * 5) * 0.35;
        const y = 212 - approx * 92;
        if (i === 0) c2d.moveTo(x, y);
        else c2d.lineTo(x, y);
      }
      c2d.stroke();
      c2d.restore();
    };
    drawCurve(false, pal.verdigris, 0);
    drawCurve(true, pal.prussian, errPct / 10);

    // Right: Gauge Anomaly balance card
    drawPanel(pg, 488, 54, 232, 290, pg.L("ANOMALY BALANCE", "BALANCE DE ANOMALÍA"));
    const balanced = anomalySum < 0.01;
    pg.text(`ΣY³ = ${anomalySum.toFixed(2)}`, 604, 128, { readout: true, align: "center", size: 28, font: "mono", color: balanced ? pal.verdigris : pal.minium });
    pg.text(`${pg.L("MPS Error:", "Error MPS:")} ${errPct.toFixed(1)}%`, 604, 184, { readout: true, align: "center", size: 13, font: "mono", color: pal.prussian });
    pg.text(`χ = ${chi}`, 604, 214, { align: "center", size: 14, font: "mono", color: pal.ink });
    pg.pill(
      balanced ? pg.L("GAUGE CANCELLED (0)", "ANOMALÍA CANCELADA (0)") : pg.L("ANOMALY VIOLATION!", "¡VIOLACIÓN DE ANOMALÍA!"),
      604,
      290,
      { align: "center", fill: balanced ? pal.verdigris : pal.minium, stroke: balanced ? pal.verdigris : pal.minium, color: pal.card }
    );
  });
}

export const PLAYGROUNDS = { b01, b02, b03, b04, b05, b06 };
