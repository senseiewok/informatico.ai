/**
 * @module playgrounds-engineering
 * Phenomenon-first interactive playgrounds for Engineering Folios E.01–E.18 (Law 24).
 * Pure HTML5 Canvas 2D + DOM button/range helpers via playground-host.mjs.
 * Zero innerHTML, zero inline styles, strict CSP & Trusted Types safe.
 */

function clamp(v, lo, hi) {
  return Math.max(lo, Math.min(hi, v));
}

function lerp(a, b, t) {
  return a + (b - a) * t;
}

function withAlpha(c2d, alpha, fn) {
  c2d.save();
  c2d.globalAlpha *= alpha;
  try {
    fn();
  } finally {
    c2d.restore();
  }
}

function drawPanel(pg, x, y, w, h, title) {
  const pal = pg.pal;
  pg.roundRect(x, y, w, h, 10, pal.card, pal.ruleStrong, 1.3);
  if (title) {
    pg.text(title, x + 12, y + 20, { size: 11, weight: "700", color: pal.slate, maxWidth: Math.max(40, w - 24) });
    pg.line(x + 10, y + 28, x + w - 10, y + 28, pal.rule, 1);
  }
}

function erfcPos(z) {
  if (z <= 0) return 1;
  if (z > 8.5) return 0;
  const t = 1 / (1 + 0.3275911 * z);
  const poly =
    (((((1.061405429 * t - 1.453152027) * t + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t);
  return poly * Math.exp(-z * z);
}

// =========================================================================
// E.01: 16x10 Click-to-Open-Pores Percolation Grid
// =========================================================================
function e01(pg) {
  const COLS = 16;
  const ROWS = 10;
  const TOTAL = COLS * ROWS;
  let targetP = 0.593;
  let open = new Uint8Array(TOTAL);
  let wet = new Uint8Array(TOTAL);
  let pathSet = new Set();
  let maxDepth = 0;
  let wetCount = 0;
  let reachedBottom = false;

  // Seeded PRNG so initial threshold pattern is reproducible and crisp
  let seed = 4219;
  function nextRand() {
    seed = (seed * 1664525 + 1013904223) >>> 0;
    return seed / 4294967296;
  }

  function populateGrid(p) {
    targetP = p;
    const targetOpen = Math.round(TOTAL * p);
    const idxs = Array.from({ length: TOTAL }, (_, i) => i);
    for (let i = TOTAL - 1; i > 0; i--) {
      const j = Math.floor(nextRand() * (i + 1));
      const tmp = idxs[i];
      idxs[i] = idxs[j];
      idxs[j] = tmp;
    }
    open.fill(0);
    for (let k = 0; k < targetOpen; k++) {
      open[idxs[k]] = 1;
    }
    recomputeBfs();
  }

  function recomputeBfs() {
    wet.fill(0);
    pathSet.clear();
    const parent = new Int16Array(TOTAL).fill(-1);
    const queue = [];
    for (let c = 0; c < COLS; c++) {
      if (open[c]) {
        wet[c] = 1;
        queue.push(c);
      }
    }
    let head = 0;
    let firstBottom = -1;
    maxDepth = 0;
    wetCount = 0;
    const dirs = [
      [1, 0],
      [-1, 0],
      [0, 1],
      [0, -1],
    ];
    while (head < queue.length) {
      const idx = queue[head++];
      wetCount += 1;
      const r = Math.floor(idx / COLS);
      const c = idx % COLS;
      if (r + 1 > maxDepth) maxDepth = r + 1;
      if (r === ROWS - 1 && firstBottom < 0) {
        firstBottom = idx;
      }
      for (const [dc, dr] of dirs) {
        const nc = c + dc;
        const nr = r + dr;
        if (nc >= 0 && nc < COLS && nr >= 0 && nr < ROWS) {
          const nIdx = nr * COLS + nc;
          if (open[nIdx] && !wet[nIdx]) {
            wet[nIdx] = 1;
            parent[nIdx] = idx;
            queue.push(nIdx);
          }
        }
      }
    }
    reachedBottom = firstBottom >= 0;
    if (reachedBottom) {
      let cur = firstBottom;
      while (cur >= 0) {
        pathSet.add(cur);
        cur = parent[cur];
      }
    }
    syncInsight();
  }

  function countOpen() {
    let n = 0;
    for (let i = 0; i < TOTAL; i++) n += open[i];
    return n;
  }

  function syncInsight() {
    const nOpen = countOpen();
    const pct = ((nOpen / TOTAL) * 100).toFixed(1);
    if (reachedBottom) {
      pg.setInsight(
        `Breakthrough! ${pct}% pores open (${nOpen}/${TOTAL}): a connected blue stream crosses from top to bottom. Click any cell to block or open it.`,
        `¡Cruce completo! ${pct}% de poros abiertos (${nOpen}/${TOTAL}): una ruta azul continua cruza de arriba a abajo. Haz clic en cualquier celda para editar.`
      );
    } else {
      pg.setInsight(
        `Blocked at ${pct}% open (${nOpen}/${TOTAL}): water stalls at row ${maxDepth} of ${ROWS}. Cross the 59.3% threshold or click stone pores to bridge the gap.`,
        `Atrapada con ${pct}% abierto (${nOpen}/${TOTAL}): el agua se detiene en la fila ${maxDepth} de ${ROWS}. Supera el umbral de 59.3% o abre poros con clic.`
      );
    }
  }

  pg.addButton({
    labelEn: "35% Blocked",
    labelEs: "35% Bloqueado",
    onClick: () => populateGrid(0.35),
  });
  pg.addButton({
    labelEn: "59.3% Threshold",
    labelEs: "Umbral 59.3%",
    accent: true,
    onClick: () => populateGrid(0.593),
  });
  pg.addButton({
    labelEn: "75% Open",
    labelEs: "75% Abierto",
    onClick: () => populateGrid(0.75),
  });
  pg.addButton({
    labelEn: "Shuffle",
    labelEs: "Mezclar",
    onClick: () => populateGrid(targetP),
  });

  const GX = 42;
  const GY = 64;
  const CELL_W = 31;
  const CELL_H = 27;
  const GAP = 2;
  let cursorIdx = 0;

  pg.onPointer({
    click: (pt) => {
      const c = Math.floor((pt.x - GX) / (CELL_W + GAP));
      const r = Math.floor((pt.y - GY) / (CELL_H + GAP));
      if (c >= 0 && c < COLS && r >= 0 && r < ROWS) {
        const idx = r * COLS + c;
        cursorIdx = idx;
        open[idx] = open[idx] ? 0 : 1;
        recomputeBfs();
      }
    },
  });

  pg.onKey((ev) => {
    const c = cursorIdx % COLS;
    const r = Math.floor(cursorIdx / COLS);
    if (ev.key === "ArrowRight") { cursorIdx = r * COLS + ((c + 1) % COLS); return true; }
    if (ev.key === "ArrowLeft") { cursorIdx = r * COLS + ((c + COLS - 1) % COLS); return true; }
    if (ev.key === "ArrowDown") { cursorIdx = ((r + 1) % ROWS) * COLS + c; return true; }
    if (ev.key === "ArrowUp") { cursorIdx = ((r + ROWS - 1) % ROWS) * COLS + c; return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      open[cursorIdx] = open[cursorIdx] ? 0 : 1;
      recomputeBfs();
      return true;
    }
    return false;
  });

  populateGrid(0.593);
  if (!reachedBottom) {
    // Nudge initial state right at threshold so first impression can show either near-miss or clean path
    seed = 7731;
    populateGrid(0.61);
    targetP = 0.593;
  }

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    pg.clear();

    pg.text(
      pg.L("POROUS ROCK · CLICK ANY CELL TO OPEN OR BLOCK", "ROCA POROSA · HAZ CLIC EN CUALQUIER CELDA PARA ABRIR O TAPAR"),
      GX,
      30,
      { size: 11, weight: "700", color: pal.slate }
    );

    // Top water reservoir bar
    pg.roundRect(GX, 40, COLS * (CELL_W + GAP) - GAP, 16, 6, pal.prussian, pal.prussian, 1);
    pg.text(
      pg.L("WATER INLET (TOP ROW)", "ENTRADA DE AGUA (FILA SUPERIOR)"),
      GX + (COLS * (CELL_W + GAP)) / 2,
      48,
      { align: "center", baseline: "middle", size: 10, weight: "700", color: pal.card }
    );

    // Grid cells
    for (let r = 0; r < ROWS; r++) {
      for (let c = 0; c < COLS; c++) {
        const idx = r * COLS + c;
        const x = GX + c * (CELL_W + GAP);
        const y = GY + r * (CELL_H + GAP);
        const isOpen = open[idx] === 1;
        const isWet = wet[idx] === 1;
        const onPath = pathSet.has(idx);

        if (!isOpen) {
          pg.roundRect(x, y, CELL_W, CELL_H, 4, pal.deep, pal.ruleStrong, 1);
          withAlpha(c2d, 0.35, () => {
            pg.line(x + 6, y + 6, x + CELL_W - 6, y + CELL_H - 6, pal.slate, 1);
          });
        } else if (isWet) {
          const fillCol = onPath ? pal.verdigris : pal.prussian;
          pg.roundRect(x, y, CELL_W, CELL_H, 4, fillCol, fillCol, 1);
          pg.circle(x + CELL_W / 2, y + CELL_H / 2, onPath ? 5.5 : 4, pal.card);
        } else {
          pg.roundRect(x, y, CELL_W, CELL_H, 4, pal.card, pal.ruleStrong, 1.2);
          pg.circle(x + CELL_W / 2, y + CELL_H / 2, 3.5, pal.mortar);
        }
        if (focused && idx === cursorIdx) {
          pg.roundRect(x - 1, y - 1, CELL_W + 2, CELL_H + 2, 5, null, pal.ink, 2);
        }
      }
    }

    // Draw connected shortest path overlay if breakthrough
    if (reachedBottom) {
      for (let r = 0; r < ROWS; r++) {
        for (let c = 0; c < COLS; c++) {
          const idx = r * COLS + c;
          if (!pathSet.has(idx)) continue;
          const x1 = GX + c * (CELL_W + GAP) + CELL_W / 2;
          const y1 = GY + r * (CELL_H + GAP) + CELL_H / 2;
          if (c + 1 < COLS && pathSet.has(idx + 1)) {
            pg.line(x1, y1, x1 + CELL_W + GAP, y1, pal.card, 2.5);
          }
          if (r + 1 < ROWS && pathSet.has(idx + COLS)) {
            pg.line(x1, y1, x1, y1 + CELL_H + GAP, pal.card, 2.5);
          }
        }
      }
    }

    // Bottom drainage tray
    const botY = GY + ROWS * (CELL_H + GAP) + 6;
    const gridW = COLS * (CELL_W + GAP) - GAP;
    pg.roundRect(
      GX,
      botY,
      gridW,
      22,
      6,
      reachedBottom ? pal.verdigris : pal.card,
      reachedBottom ? pal.verdigris : pal.ruleStrong,
      1.3
    );
    pg.text(
      reachedBottom
        ? pg.L("OUTLET: CONTINUOUS WATER PATH REACHES BOTTOM", "SALIDA: RUTA CONTINUA DE AGUA ALCANZA EL FONDO")
        : pg.L("OUTLET: DRY — NO CONNECTED CHANNEL YET", "SALIDA: SECO — SIN CANAL CONECTADO AÚN"),
      GX + gridW / 2,
      botY + 11,
      {
        align: "center",
        baseline: "middle",
        size: 11,
        weight: "700",
        color: reachedBottom ? pal.card : pal.slate,
      }
    );

    // Right status panel
    const px = 584;
    const py = 40;
    const pw = 148;
    const ph = 338;
    drawPanel(pg, px, py, pw, ph, pg.L("PERCOLATION", "PERCOLACIÓN"));

    const nOpen = countOpen();
    const frac = nOpen / TOTAL;
    pg.text(`${(frac * 100).toFixed(1)}%`, px + pw / 2, py + 62, {
      align: "center",
      size: 24,
      weight: "700",
      font: "mono",
      color: frac >= 0.593 ? pal.verdigris : pal.sienna,
    });
    pg.text(pg.L("OPEN PORES", "POROS ABIERTOS"), px + pw / 2, py + 82, {
      align: "center",
      size: 10,
      color: pal.slate,
    });

    // Vertical threshold gauge
    const gx = px + 26;
    const gy = py + 102;
    const gh = 132;
    pg.roundRect(gx, gy, 24, gh, 6, pal.deep, pal.ruleStrong, 1);
    const fillH = Math.max(4, gh * frac);
    pg.roundRect(gx, gy + gh - fillH, 24, fillH, 6, frac >= 0.593 ? pal.prussian : pal.sienna);
    const threshY = gy + gh * (1 - 0.593);
    pg.line(gx - 8, threshY, gx + 42, threshY, pal.minium, 2, [4, 3]);
    pg.text("59.3%", gx + 46, threshY + 4, { size: 11, weight: "700", font: "mono", color: pal.minium });
    pg.text(pg.L("pc threshold", "umbral pc"), gx + 46, threshY + 17, { size: 10, color: pal.slate });

    pg.text(pg.L(`Wet pores: ${wetCount}`, `Poros mojados: ${wetCount}`), px + 14, py + 264, {
      readout: true,
      size: 12,
      font: "mono",
      color: pal.prussian,
    });
    pg.text(pg.L(`Reach: row ${maxDepth}/10`, `Alcance: fila ${maxDepth}/10`), px + 14, py + 284, {
      readout: true,
      size: 12,
      font: "mono",
      color: pal.graphite,
    });

    pg.pill(
      reachedBottom ? pg.L("FLOWING", "FLUYE") : pg.L("BLOCKED", "BLOQUEADO"),
      px + pw / 2,
      py + 314,
      {
        align: "center",
        fill: reachedBottom ? pal.verdigris : pal.minium,
        stroke: reachedBottom ? pal.verdigris : pal.minium,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// E.02: Pipe-Flow Comparator (Water, Honey, Wet Concrete)
// =========================================================================
function e02(pg) {
  let fluid = "concrete"; // "water" | "honey" | "concrete"
  let pressure = 2.4; // kPa/m
  let phase = 0;

  const FLUIDS = {
    water: { en: "Water", es: "Agua", tau0: 0, muScale: 1.0, nExp: 1.0 },
    honey: { en: "Honey", es: "Miel", tau0: 0, muScale: 0.28, nExp: 1.0 },
    concrete: { en: "Wet Concrete", es: "Concreto Fresco", tau0: 42, muScale: 0.42, nExp: 0.65 },
  };

  function computeMetrics() {
    const f = FLUIDS[fluid];
    const R = 0.0625;
    const tauWall = (pressure * 1000 * R) / 2; // 12.5..156 Pa
    const jammed = f.tau0 > 0 && tauWall <= f.tau0;
    const plugRatio = f.tau0 <= 0 ? 0 : jammed ? 1 : clamp(f.tau0 / tauWall, 0, 1);
    const maxSpeed = jammed ? 0 : (pressure / 5.0) * f.muScale * (1 - Math.pow(plugRatio, 1.5)) + (f.tau0 > 0 && !jammed ? (1 - plugRatio) * 0.45 : 0);
    return { f, tauWall, jammed, plugRatio, maxSpeed };
  }

  function velAtNormR(rAbs, m) {
    if (m.jammed) return 0;
    if (rAbs <= m.plugRatio) return 1.0;
    const denom = Math.max(1e-4, 1 - m.plugRatio);
    const s = (rAbs - m.plugRatio) / denom;
    return Math.max(0, 1 - Math.pow(s, 1 + 1 / m.f.nExp));
  }

  function syncInsight() {
    const m = computeMetrics();
    if (fluid === "concrete") {
      if (m.jammed) {
        pg.setInsight(
          `Wet concrete jammed! Wall shear (${m.tauWall.toFixed(0)} Pa) is below yield stress (${m.f.tau0} Pa), so the whole pipe sits frozen. Raise pump pressure above 1.35 kPa/m.`,
          `¡Concreto atascado! El corte en pared (${m.tauWall.toFixed(0)} Pa) no supera el esfuerzo de fluencia (${m.f.tau0} Pa). Sube la presión sobre 1.35 kPa/m.`
        );
      } else {
        pg.setInsight(
          `Wet concrete rides as a ${(m.plugRatio * 100).toFixed(0)}% un-sheared solid plug core: only a thin paste layer near the pipe wall shears while the center glides together.`,
          `El concreto fresco viaja con un tapón sólido central del ${(m.plugRatio * 100).toFixed(0)}%: solo la capa pegada a la pared se deforma mientras el centro avanza en bloque.`
        );
      }
    } else if (fluid === "water") {
      pg.setInsight(
        `Water has zero yield stress: even tiny pump pressure creates a smooth, fast parabolic profile peaking sharply at the pipe center.`,
        `El agua tiene esfuerzo de fluencia cero: cualquier presión genera un perfil parabólico rápido con pico agudo en el centro.`
      );
    } else {
      pg.setInsight(
        `Honey is thick and viscous, yet still Newtonian (zero yield stress): no solid plug forms — it flows slowly with a smooth parabolic curve.`,
        `La miel es muy viscosa pero newtoniana (sin fluencia límite): no forma tapón sólido, sino una parábola lenta y suave.`
      );
    }
  }

  pg.addToggleGroup({
    value: fluid,
    options: [
      { id: "water", labelEn: "Water", labelEs: "Agua" },
      { id: "honey", labelEn: "Honey", labelEs: "Miel" },
      { id: "concrete", labelEn: "Wet Concrete", labelEs: "Concreto Fresco" },
    ],
    onChange: (v) => {
      fluid = v;
      syncInsight();
    },
  });

  pg.addRange({
    labelEn: "Pump Pressure",
    labelEs: "Presión de Bombeo",
    min: 0.4,
    max: 5.0,
    step: 0.1,
    value: pressure,
    formatValue: (v) => `${v.toFixed(1)} kPa/m`,
    onInput: (v) => {
      pressure = v;
      syncInsight();
    },
  });

  syncInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const m = computeMetrics();
    if (dt > 0) {
      phase = (phase + dt * m.maxSpeed * 140) % 72;
    } else if (pg.reducedMotion()) {
      phase = 24;
    }

    pg.clear();
    pg.text(
      pg.L("CUTAWAY PIPE · VELOCITY PROFILE & PLUG CORE", "TUBERÍA EN CORTE · PERFIL DE VELOCIDAD Y TAPÓN"),
      42,
      32,
      { size: 11, weight: "700", color: pal.slate }
    );

    const pipeX = 42;
    const pipeW = 500;
    const pipeCy = 198;
    const pipeR = 76;
    const topY = pipeCy - pipeR;
    const botY = pipeCy + pipeR;

    // Outer pipe walls
    pg.roundRect(pipeX, topY - 16, pipeW, 16, 4, pal.deep, pal.ruleStrong, 1.5);
    pg.roundRect(pipeX, botY, pipeW, 16, 4, pal.deep, pal.ruleStrong, 1.5);

    // Fluid interior
    const interiorCol = fluid === "water" ? pal.prussian : fluid === "honey" ? pal.sienna : pal.slate;
    withAlpha(c2d, fluid === "water" ? 0.18 : fluid === "honey" ? 0.24 : 0.22, () => {
      c2d.fillStyle = interiorCol;
      c2d.fillRect(pipeX, topY, pipeW, pipeR * 2);
    });

    // Concrete un-sheared solid plug core band
    if (fluid === "concrete" && m.plugRatio > 0.02) {
      const plugPx = pipeR * m.plugRatio;
      withAlpha(c2d, m.jammed ? 0.34 : 0.24, () => {
        c2d.fillStyle = m.jammed ? pal.minium : pal.graphite;
        c2d.fillRect(pipeX, pipeCy - plugPx, pipeW, plugPx * 2);
      });
      if (!m.jammed) {
        pg.line(pipeX, pipeCy - plugPx, pipeX + pipeW, pipeCy - plugPx, pal.minium, 1.8, [6, 4]);
        pg.line(pipeX, pipeCy + plugPx, pipeX + pipeW, pipeCy + plugPx, pal.minium, 1.8, [6, 4]);
      }
      // Aggregate stones moving uniformly inside the plug core
      const stoneCount = 14;
      for (let i = 0; i < stoneCount; i++) {
        const sxBase = ((i * 39 + phase * 0.9) % (pipeW - 24)) + pipeX + 12;
        const ryFrac = (((i * 73) % 19) / 19 - 0.5) * 1.65;
        const sy = pipeCy + clamp(ryFrac, -0.88, 0.88) * plugPx;
        pg.circle(sxBase, sy, 3.2, pal.card, pal.graphite, 1);
      }
    }

    // Centerline
    pg.line(pipeX, pipeCy, pipeX + pipeW, pipeCy, pal.rule, 1, [4, 4]);

    // Flowing tracer arrows across 7 radial tracks
    const radialFracs = [-0.82, -0.58, -0.32, 0, 0.32, 0.58, 0.82];
    const arrowCol = fluid === "water" ? pal.prussian : fluid === "honey" ? pal.sienna : pal.ink;
    for (const rf of radialFracs) {
      const y = pipeCy + rf * pipeR;
      const uNorm = velAtNormR(Math.abs(rf), m);
      const len = 14 + uNorm * 34;
      const offset = (phase * uNorm) % 72;
      for (let x0 = pipeX + 14 + offset; x0 < pipeX + pipeW - 56; x0 += 72) {
        if (m.jammed) {
          pg.circle(x0 + 10, y, 3, pal.minium);
        } else if (uNorm > 0.04) {
          pg.arrow(x0, y, x0 + len, y, arrowCol, 2, 7);
        }
      }
    }

    // Superimposed live velocity profile curve at x = 415
    const profX = 395;
    const profMaxW = m.jammed ? 0 : 35 + m.maxSpeed * 65;
    pg.line(profX, topY, profX, botY, pal.ruleStrong, 1.5);
    c2d.save();
    c2d.strokeStyle = pal.minium;
    c2d.lineWidth = 3;
    c2d.beginPath();
    for (let i = 0; i <= 40; i++) {
      const rf = -1 + (2 * i) / 40;
      const vx = profX + velAtNormR(Math.abs(rf), m) * profMaxW;
      const vy = pipeCy + rf * pipeR;
      if (i === 0) c2d.moveTo(vx, vy);
      else c2d.lineTo(vx, vy);
    }
    c2d.stroke();
    c2d.restore();
    pg.text(pg.L("VELOCITY PROFILE", "PERFIL u(r)"), profX + 6, topY - 24, {
      size: 10,
      weight: "700",
      color: pal.minium,
    });

    // Plug annotation
    if (fluid === "concrete") {
      pg.pill(
        m.jammed
          ? pg.L("PLUG FILLING 100% · JAMMED", "TAPÓN AL 100% · ATASCADO")
          : pg.L(`SOLID PLUG CORE: ${(m.plugRatio * 100).toFixed(0)}% OF PIPE`, `TAPÓN SÓLIDO: ${(m.plugRatio * 100).toFixed(0)}% DEL TUBO`),
        pipeX + pipeW / 2,
        botY + 38,
        {
          align: "center",
          fill: m.jammed ? pal.minium : pal.card,
          stroke: m.jammed ? pal.minium : pal.minium,
          color: m.jammed ? pal.card : pal.minium,
        }
      );
    } else {
      pg.pill(
        pg.L("ZERO YIELD STRESS · FULL PARABOLA", "SIN FLUENCIA LÍMITE · PARÁBOLA COMPLETA"),
        pipeX + pipeW / 2,
        botY + 38,
        { align: "center", fill: pal.card, stroke: pal.prussian, color: pal.prussian }
      );
    }

    // Right inspector panel
    const px = 564;
    const py = 54;
    const pw = 166;
    const ph = 304;
    drawPanel(pg, px, py, pw, ph, pg.L("PUMP METRICS", "MÉTRICAS"));

    pg.text(pg.L("Fluid", "Fluido"), px + 14, py + 52, { size: 10, color: pal.slate });
    pg.text(pg.L(m.f.en, m.f.es), px + 14, py + 70, { size: 15, weight: "700", color: pal.ink });

    pg.text(pg.L("Wall Shear τw", "Corte en pared τw"), px + 14, py + 104, { size: 10, color: pal.slate });
    pg.text(`${m.tauWall.toFixed(1)} Pa`, px + 14, py + 122, { readout: ["Wall shear τw", "Corte en pared τw"], size: 15, font: "mono", color: pal.prussian });

    pg.text(pg.L("Yield Stress τ0", "Fluencia límite τ0"), px + 14, py + 156, { size: 10, color: pal.slate });
    pg.text(`${m.f.tau0.toFixed(0)} Pa`, px + 14, py + 174, {
      readout: ["Yield stress τ0", "Fluencia límite τ0"],
      size: 15,
      font: "mono",
      color: m.f.tau0 > 0 ? pal.minium : pal.verdigris,
    });

    // Shear bar vs threshold
    const barX = px + 14;
    const barY = py + 198;
    const barW = pw - 28;
    pg.roundRect(barX, barY, barW, 14, 5, pal.deep, pal.ruleStrong, 1);
    const fillFrac = clamp(m.tauWall / 160, 0, 1);
    pg.roundRect(barX, barY, Math.max(4, barW * fillFrac), 14, 5, m.jammed ? pal.minium : pal.verdigris);
    if (m.f.tau0 > 0) {
      const tx = barX + (m.f.tau0 / 160) * barW;
      pg.line(tx, barY - 4, tx, barY + 18, pal.minium, 2);
    }

    const statusText = m.jammed
      ? pg.L("NO FLOW", "SIN FLUJO")
      : m.plugRatio > 0.05
      ? pg.L("PLUG FLOW", "FLUJO TAPÓN")
      : pg.L("PARABOLIC", "PARABÓLICO");
    pg.pill(statusText, px + pw / 2, py + 266, {
      align: "center",
      fill: m.jammed ? pal.minium : pal.verdigris,
      stroke: m.jammed ? pal.minium : pal.verdigris,
      color: pal.card,
    });
  });
}

// =========================================================================
// E.03: Sensory Sound Lab (Flat Wall vs Coiled Helmholtz Wall)
// =========================================================================
function e03(pg) {
  let wallType = "coiled"; // "flat" | "coiled"
  let freq = 140; // 90 | 140 | 240 Hz
  let wavePhase = 0;
  let playingUntil = 0;
  let simClock = 0;

  function acousticStats() {
    if (wallType === "flat") {
      const trans = freq === 90 ? 0.88 : freq === 140 ? 0.84 : 0.78;
      return { trans, abs: 1 - trans, trapped: 0.04 };
    }
    // Coiled Helmholtz labyrinth tuned near 140 Hz
    if (freq === 140) return { trans: 0.08, abs: 0.92, trapped: 0.95 };
    if (freq === 90) return { trans: 0.56, abs: 0.44, trapped: 0.36 };
    return { trans: 0.46, abs: 0.54, trapped: 0.44 };
  }

  function syncInsight() {
    const st = acousticStats();
    const pct = Math.round(st.trans * 100);
    if (wallType === "flat") {
      pg.setInsight(
        `At ${freq} Hz, the thin flat wall lets ${pct}% of low-bass wave energy pass straight through. Press Play Low Hum, then swap in the Coiled Helmholtz Wall.`,
        `A ${freq} Hz, el muro plano delgado deja pasar el ${pct}% de la onda grave. Pulsa Reproducir Zumbido y luego prueba el Muro Espiral Helmholtz.`
      );
    } else if (freq === 140) {
      pg.setInsight(
        `Resonance match at 140 Hz! The spiral coils trap 92% of incoming bass energy inside folded air tunnels, leaving only ${pct}% behind the wall.`,
        `¡Resonancia a 140 Hz! Las espirales atrapan el 92% de la energía grave dentro de canales plegados, dejando pasar solo el ${pct}% detrás del muro.`
      );
    } else {
      pg.setInsight(
        `At ${freq} Hz (off the 140 Hz coil resonance), the spiral wall still damps part of the wave (${pct}% transmitted). Try 140 Hz for peak quiet.`,
        `A ${freq} Hz (fuera de la resonancia de 140 Hz), el muro espiral amortigua parcialmente (${pct}% transmitido). Prueba 140 Hz para silencio máximo.`
      );
    }
  }

  pg.addToggleGroup({
    value: wallType,
    options: [
      { id: "flat", labelEn: "Flat Wall", labelEs: "Muro Plano" },
      { id: "coiled", labelEn: "Coiled Helmholtz Wall", labelEs: "Muro Espiral Helmholtz" },
    ],
    onChange: (v) => {
      wallType = v;
      syncInsight();
    },
  });

  pg.addToggleGroup({
    value: String(freq),
    options: [
      { id: "90", labelEn: "90 Hz", labelEs: "90 Hz" },
      { id: "140", labelEn: "140 Hz", labelEs: "140 Hz" },
      { id: "240", labelEn: "240 Hz", labelEs: "240 Hz" },
    ],
    onChange: (v) => {
      freq = parseInt(v, 10);
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Play Low Hum",
    labelEs: "Reproducir Zumbido",
    accent: true,
    onClick: () => {
      const st = acousticStats();
      pg.audio.playTone({ freq, duration: 1.5, attenuation: Math.sqrt(Math.max(0, st.trans)) });
      playingUntil = Date.now() + 1500;
      if (typeof window !== "undefined") {
        window.setTimeout(() => pg.requestDraw(), 1550);
      }
    },
  });

  syncInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    if (dt > 0) {
      simClock += dt;
      wavePhase += dt * (freq / 45);
    } else if (pg.reducedMotion()) {
      wavePhase = 0.8;
    }

    const st = acousticStats();
    const isPlaying = Date.now() < playingUntil;

    pg.clear();
    pg.text(
      pg.L("ACOUSTIC LAB · MUTED UNTIL YOU CLICK PLAY LOW HUM", "LABORATORIO SONORO · EN SILENCIO HASTA PULSAR REPRODUCIR"),
      42,
      30,
      { size: 11, weight: "700", color: pal.slate }
    );

    // Speaker source at left
    const spkX = 64;
    const spkY = 198;
    const pulse = isPlaying ? Math.sin(wavePhase * 12) * 3 : 0;
    pg.roundRect(spkX - 24, spkY - 46, 26, 92, 6, pal.deep, pal.ruleStrong, 1.5);
    c2d.save();
    c2d.fillStyle = isPlaying ? pal.minium : pal.prussian;
    c2d.beginPath();
    c2d.moveTo(spkX + 2, spkY - 22);
    c2d.lineTo(spkX + 22 + pulse, spkY - 44);
    c2d.lineTo(spkX + 22 + pulse, spkY + 44);
    c2d.lineTo(spkX + 2, spkY + 22);
    c2d.closePath();
    c2d.fill();
    c2d.restore();
    pg.text(`${freq} Hz`, spkX, spkY + 72, { align: "center", size: 12, font: "mono", color: pal.ink });

    // Incoming wavefront arcs (x: 105 -> 305)
    const waveN = freq === 90 ? 4 : freq === 140 ? 6 : 9;
    const spanIn = 200;
    for (let i = 0; i < waveN; i++) {
      const frac = ((i / waveN + (wavePhase * 0.22) % 1) % 1);
      const wx = 104 + frac * spanIn;
      const amp = Math.sin(frac * Math.PI);
      withAlpha(c2d, 0.25 + 0.65 * amp, () => {
        c2d.strokeStyle = pal.prussian;
        c2d.lineWidth = 2.6;
        c2d.beginPath();
        c2d.arc(wx - 40, spkY, 92, -0.62, 0.62);
        c2d.stroke();
      });
    }

    // Center wall (x: 320..388, y: 66..330)
    const wallX = 320;
    const wallW = 68;
    const wallY = 66;
    const wallH = 264;
    if (wallType === "flat") {
      pg.roundRect(wallX + 24, wallY, 20, wallH, 4, pal.deep, pal.ruleStrong, 2);
      pg.text(pg.L("FLAT", "PLANO"), wallX + 34, wallY + wallH + 18, { align: "center", size: 11, color: pal.slate });
    } else {
      pg.roundRect(wallX, wallY, wallW, wallH, 6, pal.card, pal.ruleStrong, 1.8);
      // 3 stacked Helmholtz spiral coils trapping sound energy
      for (let k = 0; k < 3; k++) {
        const cy = wallY + 44 + k * 88;
        const cx = wallX + wallW / 2;
        withAlpha(c2d, 0.2 + 0.65 * st.trapped, () => {
          pg.circle(cx, cy, 26, st.trapped > 0.7 ? pal.verdigris : pal.sienna);
        });
        c2d.save();
        c2d.strokeStyle = pal.ink;
        c2d.lineWidth = 2.2;
        c2d.beginPath();
        for (let a = 0; a <= Math.PI * 5.2; a += 0.18) {
          const rad = 28 - a * 1.45;
          const px = cx + Math.cos(a) * rad;
          const py = cy + Math.sin(a) * rad;
          if (a === 0) c2d.moveTo(px, py);
          else c2d.lineTo(px, py);
        }
        c2d.stroke();
        c2d.restore();
        // Rotating energy bead inside spiral when trapped
        const ang = (wavePhase * 3 + k * 2.1) % (Math.PI * 5);
        const rad = Math.max(4, 26 - ang * 1.45);
        pg.circle(cx + Math.cos(ang) * rad, cy + Math.sin(ang) * rad, 4, pal.minium);
      }
      pg.text(pg.L("COILED", "ESPIRAL"), wallX + wallW / 2, wallY + wallH + 18, {
        align: "center",
        size: 11,
        color: pal.verdigris,
      });
    }

    // Transmitted sine wave behind wall (amplitude ~ sqrt(energy transmission))
    const tx0 = 404;
    const tx1 = 566;
    const ampPx = 56 * Math.sqrt(Math.max(0, st.trans));
    c2d.save();
    c2d.strokeStyle = st.trans < 0.2 ? pal.verdigris : pal.minium;
    c2d.lineWidth = 3;
    c2d.beginPath();
    for (let x = tx0; x <= tx1; x += 4) {
      const k = (freq / 90) * 0.08;
      const y = spkY + Math.sin((x - tx0) * k - wavePhase * 4.5) * ampPx;
      if (x === tx0) c2d.moveTo(x, y);
      else c2d.lineTo(x, y);
    }
    c2d.stroke();
    c2d.restore();

    pg.text(
      st.trans < 0.2 ? pg.L("QUIET ZONE", "ZONA SILENCIOSA") : pg.L("LOUD TRANSMISSION", "TRANSMISIÓN ALTA"),
      (tx0 + tx1) / 2,
      spkY - 76,
      { align: "center", size: 12, weight: "700", color: st.trans < 0.2 ? pal.verdigris : pal.minium }
    );

    // Right gauge card
    const px = 584;
    const py = 54;
    const pw = 148;
    const ph = 300;
    drawPanel(pg, px, py, pw, ph, pg.L("TRANSMISSION", "TRANSMISIÓN"));

    pg.text(`${Math.round(st.trans * 100)}%`, px + pw / 2, py + 70, {
      readout: ["Passes through", "Atraviesa el muro"],
      align: "center",
      size: 26,
      weight: "700",
      font: "mono",
      color: st.trans < 0.2 ? pal.verdigris : pal.minium,
    });
    pg.text(pg.L("PASSES THROUGH", "ATRAVIESA MURO"), px + pw / 2, py + 92, {
      align: "center",
      size: 10,
      color: pal.slate,
    });

    pg.text(`${Math.round(st.abs * 100)}%`, px + pw / 2, py + 150, {
      readout: ["Trapped", "Atrapada"],
      align: "center",
      size: 22,
      weight: "700",
      font: "mono",
      color: pal.prussian,
    });
    pg.text(pg.L("TRAPPED / DAMPED", "ATRAPADA"), px + pw / 2, py + 170, {
      align: "center",
      size: 10,
      color: pal.slate,
    });

    const dbDrop = -10 * Math.log10(Math.max(0.01, st.trans));
    pg.text(`-${dbDrop.toFixed(1)} dB`, px + pw / 2, py + 216, {
      readout: ["Level change", "Cambio de nivel"],
      align: "center",
      size: 15,
      weight: "700",
      font: "mono",
      color: pal.ink,
    });

    pg.pill(
      isPlaying ? pg.L("PLAYING TONE", "SONANDO") : pg.L("AUDIO MUTED", "SILENCIO"),
      px + pw / 2,
      py + 266,
      {
        align: "center",
        fill: isPlaying ? pal.minium : pal.deep,
        stroke: isPlaying ? pal.minium : pal.ruleStrong,
        color: isPlaying ? pal.card : pal.ink,
      }
    );
  });
}

// =========================================================================
// E.04: Parallel vs Counter-Current Heat Exchanger
// =========================================================================
function e04(pg) {
  let mode = "counter"; // "parallel" | "counter"
  let plates = 5;
  let flowPhase = 0;

  const TH_IN = 80;
  const TC_IN = 15;

  function computeTemps() {
    const ntu = 1.15 * plates;
    const eps = mode === "parallel" ? (1 - Math.exp(-2 * ntu)) / 2 : ntu / (1 + ntu);
    const thOut = TH_IN - eps * (TH_IN - TC_IN);
    const tcOut = TC_IN + eps * (TH_IN - TC_IN);
    return { ntu, eps, thOut, tcOut };
  }

  function hotTempAt(u, st) {
    if (mode === "parallel") {
      return TH_IN - (TH_IN - TC_IN) * 0.5 * (1 - Math.exp(-2 * st.ntu * u));
    }
    return TH_IN - st.eps * (TH_IN - TC_IN) * u;
  }

  function coldTempAt(u, st) {
    if (mode === "parallel") {
      return TC_IN + (TH_IN - TC_IN) * 0.5 * (1 - Math.exp(-2 * st.ntu * u));
    }
    // Cold flows right-to-left: enters at u=1 (15 C), exits at u=0 (tcOut)
    return st.tcOut - st.eps * (TH_IN - TC_IN) * u;
  }

  function syncInsight() {
    const st = computeTemps();
    const effPct = (st.eps * 100).toFixed(0);
    if (mode === "parallel") {
      pg.setInsight(
        `Parallel flow hits a 50% ceiling (${effPct}% recovered): hot exhaust (${st.thOut.toFixed(1)} °C) and fresh air (${st.tcOut.toFixed(1)} °C) equalize halfway and never cross.`,
        `El flujo paralelo topa al 50% (${effPct}% recuperado): escape (${st.thOut.toFixed(1)} °C) y aire fresco (${st.tcOut.toFixed(1)} °C) se igualan sin cruzarse.`
      );
    } else {
      pg.setInsight(
        `Counter-flow recovers ${effPct}% of heat! Cold intake warms to ${st.tcOut.toFixed(1)} °C — exceeding the ${st.thOut.toFixed(1)} °C exhaust exit because streams cross in opposite directions.`,
        `¡El contraflujo recupera ${effPct}% del calor! El aire frío sale a ${st.tcOut.toFixed(1)} °C — más caliente que el escape (${st.thOut.toFixed(1)} °C) al cruzarse en sentidos opuestos.`
      );
    }
  }

  pg.addToggleGroup({
    value: mode,
    options: [
      { id: "parallel", labelEn: "Parallel Flow", labelEs: "Flujo Paralelo" },
      { id: "counter", labelEn: "Counter-Flow", labelEs: "Contraflujo" },
    ],
    onChange: (v) => {
      mode = v;
      syncInsight();
    },
  });

  pg.addRange({
    labelEn: "Divider Plates",
    labelEs: "Placas Divisoras",
    min: 1,
    max: 6,
    step: 1,
    value: plates,
    formatValue: (v) => `${v}`,
    onInput: (v) => {
      plates = Math.round(v);
      syncInsight();
    },
  });

  syncInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const st = computeTemps();
    if (dt > 0) flowPhase = (flowPhase + dt * 55) % 44;
    else if (pg.reducedMotion()) flowPhase = 14;

    pg.clear();
    pg.text(
      pg.L("STACKED HEAT-EXCHANGER CHANNELS", "CANALES APILADOS DE INTERCAMBIO TÉRMICO"),
      40,
      30,
      { size: 11, weight: "700", color: pal.slate }
    );

    const chX = 40;
    const chY = 44;
    const chW = 472;
    const chH = 164;
    const nChannels = plates + 1;
    const laneH = chH / nChannels;

    // Draw channels
    pg.roundRect(chX, chY, chW, chH, 8, pal.card, pal.ruleStrong, 1.5);
    for (let i = 0; i < nChannels; i++) {
      const isHot = i % 2 === 0;
      const ly = chY + i * laneH;
      const laneCol = isHot ? pal.sienna : pal.prussian;
      withAlpha(c2d, 0.22, () => {
        c2d.fillStyle = laneCol;
        c2d.fillRect(chX + 2, ly + 2, chW - 4, laneH - 4);
      });
      if (i > 0) {
        pg.line(chX + 4, ly, chX + chW - 4, ly, pal.ink, 2);
      }
      // Flowing thermal droplets
      const goRight = isHot || mode === "parallel";
      const cy = ly + laneH / 2;
      for (let x0 = chX + 22; x0 < chX + chW - 22; x0 += 44) {
        const px = goRight
          ? chX + 12 + ((x0 - chX + flowPhase) % (chW - 24))
          : chX + chW - 12 - ((x0 - chX + flowPhase) % (chW - 24));
        const u = (px - chX) / chW;
        const tLocal = isHot ? hotTempAt(u, st) : coldTempAt(u, st);
        const hotness = clamp((tLocal - TC_IN) / (TH_IN - TC_IN), 0, 1);
        const dotCol = hotness > 0.55 ? pal.minium : hotness > 0.3 ? pal.sienna : pal.prussian;
        pg.arrow(
          px - (goRight ? 8 : -8),
          cy,
          px + (goRight ? 8 : -8),
          cy,
          dotCol,
          2,
          6
        );
      }
    }

    // Temperature crossing chart below channels (y: 224..364)
    const gx = 40;
    const gy = 228;
    const gw = 472;
    const gh = 136;
    drawPanel(pg, gx, gy, gw, gh, pg.L("TEMPERATURE ALONG CHANNEL (15 °C – 80 °C)", "TEMPERATURA A LO LARGO DEL CANAL (15 °C – 80 °C)"));

    const mapTy = (deg) => gy + gh - 16 - ((deg - 10) / 78) * (gh - 54);
    const drawCurve = (fn, color) => {
      c2d.save();
      c2d.strokeStyle = color;
      c2d.lineWidth = 3;
      c2d.beginPath();
      for (let i = 0; i <= 32; i++) {
        const u = i / 32;
        const x = gx + 18 + u * (gw - 36);
        const y = mapTy(fn(u, st));
        if (i === 0) c2d.moveTo(x, y);
        else c2d.lineTo(x, y);
      }
      c2d.stroke();
      c2d.restore();
    };
    drawCurve(hotTempAt, pal.minium);
    drawCurve(coldTempAt, pal.prussian);

    pg.text(`${pg.L("Hot", "Cal.")} ${TH_IN}°C`, gx + 20, mapTy(TH_IN) - 5, { size: 10, font: "mono", color: pal.minium });
    pg.text(`${st.thOut.toFixed(0)}°C`, gx + gw - 20, mapTy(st.thOut) - 6, { align: "right", size: 10, font: "mono", color: pal.minium });
    if (mode === "parallel") {
      pg.text(`${pg.L("Cold", "Frío")} ${TC_IN}°C`, gx + 20, mapTy(TC_IN) - 4, { size: 10, font: "mono", color: pal.prussian });
      pg.text(`${st.tcOut.toFixed(0)}°C`, gx + gw - 20, mapTy(st.tcOut) + 12, { align: "right", size: 10, font: "mono", color: pal.prussian });
    } else {
      pg.text(`${pg.L("Cold Out", "Sal. Fría")} ${st.tcOut.toFixed(0)}°C`, gx + 20, mapTy(st.tcOut) + 26, { size: 10, font: "mono", color: pal.prussian });
      pg.text(`${pg.L("In", "Ent.")} ${TC_IN}°C`, gx + gw - 20, mapTy(TC_IN) + 14, { align: "right", size: 10, font: "mono", color: pal.prussian });
    }

    // Right thermometer panel (x: 530..726)
    const px = 530;
    const py = 44;
    const pw = 198;
    const ph = 320;
    drawPanel(pg, px, py, pw, ph, pg.L("THERMOMETERS", "TERMÓMETROS"));

    const bars = [
      { lblEn: "Hot In", lblEs: "Cal. Ent", val: TH_IN, col: pal.minium },
      { lblEn: "Hot Out", lblEs: "Cal. Sal", val: st.thOut, col: pal.sienna },
      { lblEn: "Cold In", lblEs: "Frío Ent", val: TC_IN, col: pal.slate },
      { lblEn: "Cold Out", lblEs: "Frío Sal", val: st.tcOut, col: pal.prussian },
    ];
    bars.forEach((b, idx) => {
      const bx = px + 18 + idx * 44;
      const by = py + 62;
      const bh = 152;
      pg.roundRect(bx, by, 24, bh, 6, pal.deep, pal.ruleStrong, 1);
      const fh = Math.max(6, ((b.val - 5) / 85) * bh);
      pg.roundRect(bx, by + bh - fh, 24, fh, 6, b.col);
      pg.text(`${b.val.toFixed(0)}°`, bx + 12, by - 8, { readout: [null, ["Hot side out", "Salida caliente"], null, ["Cold side out", "Salida fría"]][idx], align: "center", size: 11, font: "mono", color: b.col });
      pg.text(pg.L(b.lblEn, b.lblEs), bx + 12, by + bh + 15, { align: "center", size: 9, color: pal.slate });
    });

    const crossed = st.tcOut > st.thOut;
    pg.pill(
      crossed
        ? pg.L(`RECOVERY ${(st.eps * 100).toFixed(0)}% · CROSSED!`, `RECUPERA ${(st.eps * 100).toFixed(0)}% · ¡CRUCE!`)
        : pg.L(`RECOVERY ${(st.eps * 100).toFixed(0)}% · 50% CAP`, `RECUPERA ${(st.eps * 100).toFixed(0)}% · TOPE 50%`),
      px + pw / 2,
      py + 286,
      {
        align: "center",
        fill: crossed ? pal.verdigris : pal.sienna,
        stroke: crossed ? pal.verdigris : pal.sienna,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// E.05: Build-a-Tower on Wet Clay vs Deep Piles
// =========================================================================
function e05(pg) {
  const STORY_STEPS = [2, 3, 5];
  const TIME_STEPS_YR = [0.45, 3.6, 10.8];
  let foundation = "shallow"; // "shallow" | "piles"
  let storyIdx = 1; // 3 stories -> 120 kPa default
  let timeIdx = 0; // starts early (0.45 yr) so Advance Time reaches 3.6 yr default
  let timeYr = TIME_STEPS_YR[0];
  let targetYr = TIME_STEPS_YR[0];
  let advancing = false;

  function evalE05Model(storiesCount, tYr) {
    const dq = storiesCount * 40.0;
    const cv = 3.2;
    const hDr = 6.0;
    const tv = (cv * tYr) / (hDr * hDr);
    const uRaw = tv <= 0.286
      ? Math.sqrt((4.0 * tv) / Math.PI)
      : 1.0 - (8.0 / (Math.PI * Math.PI)) * Math.exp((-Math.PI * Math.PI * tv) / 4.0);
    const uAvg = Math.max(0.05, Math.min(0.995, uRaw));
    const clayScMm = (dq / 120.0) * 66.7 * uAvg;
    const poreKpa = dq * (1.0 - uAvg);
    const ru = Math.min(0.98, poreKpa / 200.0);
    const qUltKn = Math.max(650.0, 2380.0 * (1.0 - 0.65 * ru) + 1980.0 * (1.0 - 0.35 * ru));
    const pDesignKn = 1400.0 + 1.25 * dq;
    const fs = qUltKn / pDesignKn;
    return {
      stories: storiesCount,
      loadKpa: dq,
      tYr,
      uAvg,
      clayScMm,
      poreKpa,
      ru,
      qUltKn: Math.round(qUltKn),
      fs,
    };
  }

  function stats() {
    return evalE05Model(STORY_STEPS[storyIdx], timeYr);
  }

  function syncInsight() {
    const st = stats();
    const uPct = (st.uAvg * 100).toFixed(1);
    const tStr = st.tYr.toFixed(st.tYr < 1 ? 2 : 1);
    if (foundation === "piles") {
      pg.setInsight(
        `Illustrative bored CFA model (${st.stories} stories, ${st.loadKpa} kPa, t = ${tStr} yr): clay still holds Δu = ${st.poreKpa.toFixed(1)} kPa (r_u = ${st.ru.toFixed(2)}), giving Q_ult = ${st.qUltKn.toLocaleString("en-US")} kN (FS = ${st.fs.toFixed(2)}; teaching model, not a site design).`,
        `Modelo CFA perforado ilustrativo (${st.stories} pisos, ${st.loadKpa} kPa, t = ${tStr} años): la arcilla aún retiene Δu = ${st.poreKpa.toFixed(1)} kPa (r_u = ${st.ru.toFixed(2)}), dando Q_ult = ${st.qUltKn.toLocaleString("en-US")} kN (FS = ${st.fs.toFixed(2)}; no es diseño de sitio).`
      );
    } else if (st.uAvg < 0.35) {
      pg.setInsight(
        `At t = ${tStr} yr (${st.stories} stories, ${st.loadKpa} kPa): trapped pore water still carries Δu = ${st.poreKpa.toFixed(1)} kPa (${uPct}% drained, S_c = ${st.clayScMm.toFixed(1)} mm). Press Advance Time to reach the 3.6-year snapshot.`,
        `En t = ${tStr} años (${st.stories} pisos, ${st.loadKpa} kPa): el agua de poros aún soporta Δu = ${st.poreKpa.toFixed(1)} kPa (${uPct}% drenado, S_c = ${st.clayScMm.toFixed(1)} mm). Pulsa Avanzar Tiempo para llegar a 3.6 años.`
      );
    } else {
      pg.setInsight(
        `At t = ${tStr} yr (${uPct}% consolidated): clay settlement reaches S_c = ${st.clayScMm.toFixed(1)} mm with Δu = ${st.poreKpa.toFixed(1)} kPa remaining (illustrative Terzaghi model, not a site design).`,
        `En t = ${tStr} años (${uPct}% consolidado): el asentamiento en arcilla llega a S_c = ${st.clayScMm.toFixed(1)} mm con Δu = ${st.poreKpa.toFixed(1)} kPa residual (modelo ilustrativo de Terzaghi, no diseño de sitio).`
      );
    }
  }

  pg.addToggleGroup({
    value: foundation,
    options: [
      { id: "shallow", labelEn: "Shallow Mat on Clay", labelEs: "Losa sobre Arcilla" },
      { id: "piles", labelEn: "Bored CFA Piles (Model)", labelEs: "Pilotes CFA (Modelo)" },
    ],
    onChange: (v) => {
      foundation = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Load Building",
    labelEs: "Cargar Edificio",
    accent: true,
    onClick: () => {
      storyIdx = (storyIdx + 1) % STORY_STEPS.length;
      timeIdx = 0;
      timeYr = TIME_STEPS_YR[0];
      targetYr = TIME_STEPS_YR[0];
      advancing = false;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Advance Time",
    labelEs: "Avanzar Tiempo",
    onClick: () => {
      timeIdx = (timeIdx + 1) % TIME_STEPS_YR.length;
      targetYr = TIME_STEPS_YR[timeIdx];
      if (pg.reducedMotion() || targetYr <= timeYr) {
        timeYr = targetYr;
        advancing = false;
      } else {
        advancing = true;
      }
      syncInsight();
    },
  });

  syncInsight();

  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    if (advancing && dt > 0) {
      const span = Math.max(1.0, targetYr - timeYr);
      timeYr = Math.min(targetYr, timeYr + dt * Math.max(3.2, span * 2.2));
      if (timeYr >= targetYr - 0.02) {
        timeYr = targetYr;
        advancing = false;
        syncInsight();
      }
    }

    const st = stats();
    const stories = st.stories;
    const sinkPx = foundation === "piles" ? 2 : clamp(st.clayScMm * 0.42, 0, 52);

    pg.clear();
    pg.text(
      pg.L("SOIL CROSS-SECTION · TERZAGHI CONSOLIDATION & CFA MODEL", "CORTE DE SUELO · CONSOLIDACIÓN DE TERZAGHI Y MODELO CFA"),
      42,
      30,
      { size: 11, weight: "700", color: pal.slate, maxWidth: 486 }
    );

    const sx = 42;
    const sw = 486;
    const groundY = 178;
    const clayBotY = 304;
    const sandBotY = 368;

    // Soft clay layer (6–18 m compressible stratum in schematic)
    withAlpha(c2d, 0.26, () => {
      c2d.fillStyle = pal.prussian;
      c2d.fillRect(sx, groundY, sw, clayBotY - groundY);
    });
    pg.line(sx, groundY, sx + sw, groundY, pal.verdigris, 2);

    // Depression dip at surface if shallow mat settled
    const cx = sx + sw * 0.5;
    if (foundation === "shallow" && sinkPx > 2) {
      c2d.save();
      c2d.fillStyle = pal.bg;
      c2d.beginPath();
      c2d.moveTo(cx - 110, groundY - 2);
      c2d.quadraticCurveTo(cx, groundY + sinkPx * 1.4, cx + 110, groundY - 2);
      c2d.closePath();
      c2d.fill();
      c2d.restore();
    }

    // Assumed dense bearing sand stratum (18–24 m, matching Plate E.05-A & Gavin et al. 2009)
    pg.roundRect(sx, clayBotY, sw, sandBotY - clayBotY, 4, pal.deep, pal.ruleStrong, 1.5);
    for (let rx = sx + 22; rx < sx + sw - 16; rx += 32) {
      pg.line(rx, clayBotY + 12, rx + 12, clayBotY + 42, pal.ruleStrong, 1.5);
    }
    pg.text(
      pg.L("ASSUMED BEARING SAND (18–24 m)", "ARENA PORTANTE ASUMIDA (18–24 m)"),
      sx + 16,
      clayBotY + 38,
      { size: 11, weight: "700", color: pal.slate, maxWidth: sw - 32 }
    );
    pg.text(pg.L("SATURATED CLAY (H_dr = 6 m)", "ARCILLA SATURADA (H_dr = 6 m)"), sx + 16, clayBotY - 14, {
      size: 11,
      weight: "700",
      color: pal.prussian,
      maxWidth: sw - 32,
    });

    // Pore-water drainage arrows stay active in clay while excess Δu dissipates
    if (st.poreKpa > 3.0) {
      const flowActivity = advancing ? 1 : 0.6;
      for (let i = -2; i <= 2; i++) {
        if (i === 0) continue;
        const wx = cx + i * 42;
        const bob = pg.reducedMotion() ? 0 : ((elapsed * 32 + Math.abs(i) * 14) % 28);
        const wy1 = groundY + 70 - bob * flowActivity;
        const wy2 = wy1 - 24;
        withAlpha(c2d, 0.75, () => {
          pg.arrow(wx, wy1, wx, wy2, pal.prussian, 2.2, 7);
        });
      }
    }

    // Foundation (Shallow Mat vs Bored Grouted CFA Piles)
    const footY = groundY + sinkPx;
    if (foundation === "piles") {
      pg.roundRect(cx - 54, footY + 12, 16, clayBotY - footY + 18, 3, pal.graphite, pal.ink, 1.4);
      pg.roundRect(cx + 38, footY + 12, 16, clayBotY - footY + 18, 3, pal.graphite, pal.ink, 1.4);
    }
    // Concrete footing pad
    pg.roundRect(cx - 72, footY - 4, 144, 18, 3, pal.card, pal.ink, 2);

    // Building tower stories rising from footing
    const storyH = 21;
    const bldgW = 112;
    const bx = cx - bldgW / 2;
    for (let s = 0; s < stories; s++) {
      const sy = footY - 4 - (s + 1) * storyH;
      pg.roundRect(bx, sy, bldgW, storyH - 1, 2, pal.card, pal.ink, 1.6);
      for (let w = 0; w < 4; w++) {
        pg.roundRect(bx + 12 + w * 24, sy + 5, 14, 9, 2, pal.prussian);
      }
    }
    // Original ground reference line
    pg.line(cx - 95, groundY, cx + 95, groundY, pal.minium, 1.5, [5, 4]);

    // Right readout panel (pw = 182 -> maxWidth = 154)
    const px = 548;
    const py = 46;
    const pw = 182;
    const ph = 322;
    const innerW = pw - 28;
    drawPanel(pg, px, py, pw, ph, pg.L("TERZAGHI MODEL", "MODELO TERZAGHI"));

    pg.text(pg.L("Floors / Surcharge", "Pisos / Sobrecarga"), px + 14, py + 52, { size: 10, color: pal.slate, maxWidth: innerW });
    pg.text(`${stories} (${st.loadKpa.toFixed(0)} kPa)`, px + 14, py + 70, { size: 13, font: "mono", color: pal.ink, maxWidth: innerW });

    pg.text(pg.L("Time · U_avg", "Tiempo · U_avg"), px + 14, py + 102, { size: 10, color: pal.slate, maxWidth: innerW });
    pg.text(
      `${st.tYr.toFixed(st.tYr < 1 ? 2 : 1)} ${pg.L("yr", "a")} · ${(st.uAvg * 100).toFixed(1)}%`,
      px + 14,
      py + 120,
      { size: 13, font: "mono", color: pal.prussian, maxWidth: innerW }
    );

    pg.text(pg.L("Excess Δu (r_u)", "Exceso Δu (r_u)"), px + 14, py + 152, { size: 10, color: pal.slate, maxWidth: innerW });
    pg.text(`${st.poreKpa.toFixed(1)} kPa (${st.ru.toFixed(2)})`, px + 14, py + 170, {
      readout: ["Pore pressure u", "Presión de poro u"],
      size: 13,
      font: "mono",
      color: pal.sienna,
      maxWidth: innerW,
    });

    if (foundation === "piles") {
      pg.text(pg.L("CFA Q_ult (Model FS)", "CFA Q_ult (FS mod.)"), px + 14, py + 204, { size: 10, color: pal.slate, maxWidth: innerW });
      pg.text(`${st.qUltKn.toLocaleString("en-US")} kN (${st.fs.toFixed(2)})`, px + 14, py + 224, {
        readout: ["CFA capacity", "Capacidad CFA"],
        size: 14,
        weight: "700",
        font: "mono",
        color: st.fs < 2.0 || st.ru >= 0.7 ? pal.minium : pal.verdigris,
        maxWidth: innerW,
      });
    } else {
      pg.text(pg.L("Clay Settlement S_c", "Asentamiento S_c"), px + 14, py + 204, { size: 10, color: pal.slate, maxWidth: innerW });
      pg.text(`${st.clayScMm.toFixed(1)} mm`, px + 14, py + 224, {
        readout: ["Settlement", "Asentamiento"],
        size: 16,
        weight: "700",
        font: "mono",
        color: st.clayScMm > 45 ? pal.minium : pal.verdigris,
        maxWidth: innerW,
      });
    }

    const alertActive = st.fs < 2.0 || st.ru >= 0.7;
    const drainedPctInt = Math.round(st.uAvg * 100);
    pg.pill(
      foundation === "piles"
        ? (alertActive ? pg.L("MODEL FS < 2.0", "FS MOD. < 2.0") : pg.L("BORED CFA MODEL", "MODELO CFA"))
        : st.uAvg > 0.85
        ? `${drainedPctInt}% ${pg.L("DRAINED", "DRENADO")}`
        : pg.L("DRAINING CLAY", "DRENANDO"),
      px + pw / 2,
      py + 286,
      {
        align: "center",
        fill: foundation === "piles" ? (alertActive ? pal.minium : pal.verdigris) : st.clayScMm > 45 ? pal.minium : pal.sienna,
        stroke: foundation === "piles" ? (alertActive ? pal.minium : pal.verdigris) : st.clayScMm > 45 ? pal.minium : pal.sienna,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// E.06: Dual-Hospital Earthquake Shake Table
// =========================================================================
function e06(pg) {
  const INTENSITIES = {
    mild: { g: 0.25, labelEn: "Mild 0.25g", labelEs: "Leve 0.25g" },
    strong: { g: 0.65, labelEn: "Strong 0.65g", labelEs: "Fuerte 0.65g" },
    severe: { g: 1.0, labelEn: "Severe 1.00g", labelEs: "Severo 1.00g" },
  };
  let level = "strong";
  let quakeTime = 0.01; // starts with active demonstration
  const QUAKE_DUR = 5.5;
  let quakeActive = true;
  const traceGround = [];
  const traceFixed = [];
  const traceIso = [];

  function triggerQuake() {
    quakeTime = 0;
    quakeActive = true;
    traceGround.length = 0;
    traceFixed.length = 0;
    traceIso.length = 0;
    if (pg.reducedMotion()) {
      quakeTime = 1.65;
    }
    syncInsight();
  }

  function evalE06Model(sds) {
    const tFixed = 0.65;
    const tM = 2.85;
    const bM = 1.54; // piecewise-linear table value at beta_eff = 22%
    const sd1 = 0.60 * sds;
    const saFixed = sd1 / tFixed;
    const csIso = sd1 / (tM * bM);
    const dmMm = (9810.0 * sd1 * tM) / (4.0 * Math.PI * Math.PI * bM);
    return { saFixed, csIso, dmMm };
  }

  function syncInsight() {
    const g = INTENSITIES[level].g;
    const m = evalE06Model(g);
    pg.setInsight(
      `Model at S_DS = ${g.toFixed(2)} g (β_eff = 22%, B_M = 1.54): fixed-base S_a = ${m.saFixed.toFixed(2)} g vs isolated base shear C_s = ${m.csIso.toFixed(3)} with isolator shift D_M = ${m.dmMm.toFixed(0)} mm (assumed 400 mm moat; explanation, not a design method or code check).`,
      `Modelo a S_DS = ${g.toFixed(2)} g (β_eff = 22%, B_M = 1.54): S_a base fija = ${m.saFixed.toFixed(2)} g frente a cortante aislado C_s = ${m.csIso.toFixed(3)} y desplazamiento D_M = ${m.dmMm.toFixed(0)} mm (fosa asumida de 400 mm; explicación, no es un método de diseño ni verificación normativa).`
    );
  }

  pg.addToggleGroup({
    value: level,
    options: [
      { id: "mild", labelEn: "Mild 0.25g", labelEs: "Leve 0.25g" },
      { id: "strong", labelEn: "Strong 0.65g", labelEs: "Fuerte 0.65g" },
      { id: "severe", labelEn: "Severe 1.00g", labelEs: "Severo 1.00g" },
    ],
    onChange: (v) => {
      level = v;
      triggerQuake();
    },
  });

  pg.addButton({
    labelEn: "Trigger Quake",
    labelEs: "Activar Sismo",
    accent: true,
    onClick: triggerQuake,
  });

  syncInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const g = INTENSITIES[level].g;

    if (quakeActive && dt > 0) {
      quakeTime += dt;
      if (quakeTime >= QUAKE_DUR) {
        quakeActive = false;
        quakeTime = QUAKE_DUR;
      }
    } else if (pg.reducedMotion() && quakeTime === 0) {
      quakeTime = 1.65;
    }

    const env = quakeTime < QUAKE_DUR ? Math.sin((Math.PI * quakeTime) / QUAKE_DUR) : 0;
    const envPeak = Math.max(env, pg.reducedMotion() ? 0.85 : 0);
    const xg = env * g * 18 * (Math.sin(quakeTime * 11.5) + 0.45 * Math.sin(quakeTime * 19.2));
    // Fixed-base hospital whips violently at higher frequency (~1.9 Hz)
    const fixedWhip =
      (pg.reducedMotion() ? 1 : env) * g * 34 * Math.sin(quakeTime * 12.0 - 0.6);
    // Base-isolated slides over LRB bearings at long period (~0.35 Hz) with almost zero story bending
    const bearingDisp =
      (pg.reducedMotion() ? 0.8 : env) * g * 24 * Math.sin(quakeTime * 3.1 - 1.1);
    const isoBend =
      (pg.reducedMotion() ? 0.4 : env) * g * 4.5 * Math.sin(quakeTime * 3.1 - 1.1);

    if (dt > 0 && quakeActive) {
      traceGround.push(xg);
      traceFixed.push(fixedWhip);
      traceIso.push(isoBend * 1.4);
      if (traceGround.length > 140) {
        traceGround.shift();
        traceFixed.shift();
        traceIso.shift();
      }
    }

    pg.clear();
    pg.text(
      pg.L("EARTHQUAKE SHAKE TABLE · SAME GROUND MOTION", "MESA SÍSMICA · MISMO MOVIMIENTO DEL SUELO"),
      pg.W / 2,
      28,
      { align: "center", size: 11, weight: "700", color: pal.slate }
    );

    const tableY = 304;
    // Shake table moving slab
    pg.roundRect(48 + xg * 0.5, tableY, 664, 18, 5, pal.deep, pal.ruleStrong, 1.8);
    pg.text(pg.L("HYDRAULIC SHAKE TABLE", "MESA VIBRADORA HIDRÁULICA"), pg.W / 2 + xg * 0.5, tableY + 9, {
      align: "center",
      baseline: "middle",
      size: 10,
      weight: "700",
      color: pal.slate,
    });

    function drawHospital(cx, baseDisp, topDrift, isolated) {
      const stories = 4;
      const sh = 40;
      const bw = 156;
      const baseTopY = isolated ? tableY - 22 : tableY;

      // Bearings or anchor bolts
      if (isolated) {
        [-54, 0, 54].forEach((ox) => {
          const bx = cx + xg * 0.5 + ox;
          const topX = cx + baseDisp + ox;
          c2d.save();
          c2d.fillStyle = pal.graphite;
          c2d.beginPath();
          c2d.moveTo(bx - 13, tableY);
          c2d.lineTo(bx + 13, tableY);
          c2d.lineTo(topX + 13, baseTopY);
          c2d.lineTo(topX - 13, baseTopY);
          c2d.closePath();
          c2d.fill();
          c2d.strokeStyle = pal.sienna;
          c2d.lineWidth = 1.5;
          c2d.stroke();
          c2d.restore();
        });
      } else {
        [-58, 58].forEach((ox) => {
          pg.roundRect(cx + baseDisp + ox - 5, tableY - 7, 10, 8, 2, pal.minium);
        });
      }

      // Draw 4 bending stories
      const driftRatio = Math.abs(topDrift) / 36;
      const accentCol = isolated ? pal.verdigris : driftRatio > 0.35 ? pal.minium : pal.prussian;
      for (let s = 0; s < stories; s++) {
        const f0 = s / stories;
        const f1 = (s + 1) / stories;
        const x0 = cx + baseDisp + topDrift * Math.pow(f0, 1.35);
        const x1 = cx + baseDisp + topDrift * Math.pow(f1, 1.35);
        const y0 = baseTopY - s * sh;
        const y1 = baseTopY - (s + 1) * sh;

        c2d.save();
        c2d.fillStyle = pal.card;
        c2d.strokeStyle = accentCol;
        c2d.lineWidth = 2;
        c2d.beginPath();
        c2d.moveTo(x0 - bw / 2, y0);
        c2d.lineTo(x0 + bw / 2, y0);
        c2d.lineTo(x1 + bw / 2, y1);
        c2d.lineTo(x1 - bw / 2, y1);
        c2d.closePath();
        c2d.fill();
        c2d.stroke();
        c2d.restore();

        // Windows + Red Cross badge on top story
        const xm = (x0 + x1) / 2;
        const ym = (y0 + y1) / 2;
        if (s === stories - 1) {
          pg.roundRect(xm - 10, ym - 4, 20, 8, 2, pal.minium);
          pg.roundRect(xm - 4, ym - 10, 8, 20, 2, pal.minium);
        } else {
          [-46, -15, 16, 47].forEach((wx) => {
            pg.roundRect(xm + wx - 8, ym - 8, 16, 16, 2, pal.deep, pal.ruleStrong, 1);
          });
        }
      }

      // Vertical reference & drift meter at roof
      const roofY = baseTopY - stories * sh - 16;
      pg.line(cx, baseTopY, cx, roofY, pal.rule, 1, [4, 4]);
      const roofX = cx + baseDisp + topDrift;
      if (Math.abs(topDrift) > 4) {
        pg.arrow(cx + baseDisp, roofY + 6, roofX, roofY + 6, accentCol, 2.2, 7);
      }

      pg.text(
        isolated ? pg.L("BASE-ISOLATED HOSPITAL", "HOSPITAL AISLADO") : pg.L("FIXED-BASE HOSPITAL", "HOSPITAL BASE FIJA"),
        cx,
        54,
        { align: "center", size: 13, weight: "700", color: pal.ink }
      );
      const modelVals = evalE06Model(g);
      pg.pill(
        isolated
          ? pg.L(
              `C_s = ${modelVals.csIso.toFixed(3)} · D_M = ${modelVals.dmMm.toFixed(0)} mm (model)`,
              `C_s = ${modelVals.csIso.toFixed(3)} · D_M = ${modelVals.dmMm.toFixed(0)} mm (modelo)`
            )
          : pg.L(
              `S_a = ${modelVals.saFixed.toFixed(2)} g · T = 0.65 s (model)`,
              `S_a = ${modelVals.saFixed.toFixed(2)} g · T = 0.65 s (modelo)`
            ),
        cx,
        78,
        {
          readout: [
            isolated ? "Isolated model base shear & shift" : "Fixed-base model spectral acceleration",
            isolated ? "Cortante y desplazamiento del modelo aislado" : "Aceleración espectral del modelo de base fija",
          ],
          align: "center",
          fill: accentCol,
          stroke: accentCol,
          color: pal.card,
        }
      );
    }

    drawHospital(196, xg * 0.5, fixedWhip, false);
    drawHospital(556, bearingDisp, isoBend, true);

    // Bottom dual trace strip
    const ty = 356;
    pg.line(56, ty, 704, ty, pal.rule, 1);
    const drawTrace = (arr, col) => {
      if (arr.length < 2) return;
      c2d.save();
      c2d.strokeStyle = col;
      c2d.lineWidth = 2;
      c2d.beginPath();
      for (let i = 0; i < arr.length; i++) {
        const x = 56 + (i / 140) * 648;
        const y = ty + clamp(-arr[i] * 0.65, -24, 24);
        if (i === 0) c2d.moveTo(x, y);
        else c2d.lineTo(x, y);
      }
      c2d.stroke();
      c2d.restore();
    };
    drawTrace(traceFixed, pal.minium);
    drawTrace(traceIso, pal.verdigris);
    pg.text(pg.L("Roof Displacement Trace — Red: Fixed-Base · Green: Isolated", "Desplazamiento en Azotea — Rojo: Fijo · Verde: Aislado"), pg.W / 2, 388, {
      align: "center",
      size: 10,
      color: pal.slate,
    });
  });
}

// =========================================================================
// E.07: Suspension Bridge Wind-Tunnel Flutter
// =========================================================================
function e07(pg) {
  let deck = "flat"; // "flat" | "twin"
  let wind = 40; // m/s, steady for the flat deck, as in the article's opening case
  let tPhase = 0;

  function stats() {
    const uCrit = deck === "flat" ? 46 : 86;
    const flutter = wind >= uCrit;
    const severity = flutter ? clamp((wind - uCrit) / 28 + 0.35, 0.35, 1.35) : 0;
    return { uCrit, flutter, severity };
  }

  function syncInsight() {
    const st = stats();
    if (st.flutter) {
      pg.setInsight(
        `Flutter onset! At ${wind} m/s (above this toy's ${st.uCrit} m/s limit; the article's model deck uses 76.4 m/s), each twist of the ${deck === "flat" ? "flat deck" : "twin-box deck"} changes the wind's push in a way that feeds the next twist. The deck drives itself; no outside rhythm is needed.`,
        `¡Flameo aerodinámico! A ${wind} m/s (sobre el límite de ${st.uCrit} m/s de este juguete; el tablero modelo del artículo usa 76.4 m/s), cada giro del ${deck === "flat" ? "tablero plano" : "tablero de cajones gemelos"} cambia el empuje del viento y alimenta el siguiente giro. El tablero se impulsa solo, sin un ritmo externo.`
      );
    } else {
      pg.setInsight(
        `Steady crossing at ${wind} m/s (this toy's limit: ${st.uCrit} m/s). ${deck === "twin" ? "The center gap bleeds wind pressure between the two streamlined boxes." : "Raise wind past 46 m/s to trigger flat-deck flutter."}`,
        `Cruce estable a ${wind} m/s (límite de este juguete: ${st.uCrit} m/s). ${deck === "twin" ? "La ranura central deja escapar la presión entre los cajones gemelos." : "Sube el viento sobre 46 m/s para detonar el flameo."}`
      );
    }
  }

  pg.addToggleGroup({
    value: deck,
    options: [
      { id: "flat", labelEn: "Flat Deck", labelEs: "Tablero Plano" },
      { id: "twin", labelEn: "Twin-Box Aerodynamic", labelEs: "Cajón Doble Aerodinámico" },
    ],
    onChange: (v) => {
      deck = v;
      syncInsight();
    },
  });

  pg.addRange({
    labelEn: "Wind Speed",
    labelEs: "Velocidad del Viento",
    min: 15,
    max: 95,
    step: 1,
    value: wind,
    formatValue: (v) => `${v} m/s`,
    onInput: (v) => {
      wind = v;
      syncInsight();
    },
  });

  syncInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const st = stats();

    if (dt > 0) {
      tPhase += dt * (1.8 + wind * 0.055);
    } else if (pg.reducedMotion()) {
      tPhase = 1.1;
    }

    const heave = st.flutter ? Math.sin(tPhase * 2.2) * 26 * st.severity : Math.sin(tPhase) * 2.5;
    const twist = st.flutter
      ? Math.cos(tPhase * 2.2) * 0.34 * st.severity
      : Math.cos(tPhase) * 0.015;

    pg.clear();
    pg.text(
      pg.L("WIND TUNNEL CROSS-SECTION · BRIDGE DECK", "TÚNEL DE VIENTO · SECCIÓN DEL TABLERO"),
      42,
      30,
      { size: 11, weight: "700", color: pal.slate }
    );

    const cx = 310;
    const cy = 202 + heave;

    // Airflow streamlines
    for (let i = -3; i <= 3; i++) {
      const yBase = 202 + i * 34;
      c2d.save();
      c2d.strokeStyle = st.flutter && Math.abs(i) <= 1 ? pal.minium : pal.prussian;
      c2d.lineWidth = Math.abs(i) <= 1 ? 2 : 1.3;
      withAlpha(c2d, 0.55, () => {
        c2d.beginPath();
        for (let x = 42; x <= 548; x += 12) {
          const dx = x - cx;
          let dy = 0;
          if (Math.abs(dx) < 120) {
            const bell = Math.exp(-(dx * dx) / 4200);
            const sign = i === 0 ? (deck === "twin" ? 0 : 1) : Math.sign(i);
            dy = sign * bell * (deck === "flat" ? 26 : 14) + Math.sin(twist) * dx * 0.16 * bell;
          } else if (dx >= 120 && st.flutter && Math.abs(i) <= 2) {
            // Wake Karman oscillation downstream
            dy = Math.sin(dx * 0.045 - tPhase * 2.4 + i) * 18 * st.severity;
          } else {
            dy = Math.sin(x * 0.03 - tPhase * 1.8 + i) * 2.5;
          }
          if (x === 42) c2d.moveTo(x, yBase + dy);
          else c2d.lineTo(x, yBase + dy);
        }
        c2d.stroke();
      });
      c2d.restore();
    }

    // Swirling wake vortices when fluttering
    if (st.flutter) {
      for (let v = 0; v < 4; v++) {
        const vx = 420 + ((v * 34 + tPhase * 28) % 130);
        const vy = 202 + Math.sin(vx * 0.05 - tPhase * 2) * 24 * (v % 2 === 0 ? 1 : -1);
        pg.circle(vx, vy, 9, null, pal.minium, 1.8);
      }
    }

    // Suspension hanger cables attached to rotated deck edges
    const spanHalf = 92;
    const lx = cx - spanHalf * Math.cos(twist);
    const ly = cy - spanHalf * Math.sin(twist);
    const rx = cx + spanHalf * Math.cos(twist);
    const ry = cy + spanHalf * Math.sin(twist);
    pg.line(cx - spanHalf, 54, lx, ly, pal.slate, 2);
    pg.line(cx + spanHalf, 54, rx, ry, pal.slate, 2);
    pg.circle(cx - spanHalf, 54, 4, pal.ink);
    pg.circle(cx + spanHalf, 54, 4, pal.ink);

    // Draw bridge cross-section rotated by twist
    c2d.save();
    c2d.translate(cx, cy);
    c2d.rotate(twist);
    if (deck === "flat") {
      // Classic H-girder bluff flat deck
      pg.roundRect(-94, -12, 188, 24, 3, pal.card, st.flutter ? pal.minium : pal.ink, 2.2);
      pg.roundRect(-94, -22, 12, 44, 2, pal.deep, pal.ink, 1.6);
      pg.roundRect(82, -22, 12, 44, 2, pal.deep, pal.ink, 1.6);
      pg.text(pg.L("BLUFF H-DECK", "TABLERO H PLANO"), 0, 2, { align: "center", baseline: "middle", size: 10, color: pal.ink });
    } else {
      // Slotted aerodynamic twin-box wing pair
      [-52, 52].forEach((ox) => {
        c2d.save();
        c2d.translate(ox, 0);
        c2d.fillStyle = pal.card;
        c2d.strokeStyle = st.flutter ? pal.minium : pal.verdigris;
        c2d.lineWidth = 2.2;
        c2d.beginPath();
        c2d.moveTo(-42, 0);
        c2d.lineTo(-22, -13);
        c2d.lineTo(22, -13);
        c2d.lineTo(42, 0);
        c2d.lineTo(22, 13);
        c2d.lineTo(-22, 13);
        c2d.closePath();
        c2d.fill();
        c2d.stroke();
        c2d.restore();
      });
      // Crossbeam connecting twin boxes over air slot
      pg.line(-12, -4, 12, -4, pal.ink, 3);
      pg.line(-12, 4, 12, 4, pal.ink, 3);
      pg.text(pg.L("AIR SLOT", "RANURA"), 0, 24, { align: "center", size: 10, color: pal.verdigris });
    }
    c2d.restore();

    // Wind direction arrows on left
    pg.arrow(46, 132, 92, 132, pal.prussian, 2.5, 8);
    pg.arrow(46, 272, 92, 272, pal.prussian, 2.5, 8);
    pg.text(`${wind} m/s`, 69, 118, { align: "center", size: 12, font: "mono", color: pal.prussian });

    // Right status panel
    const px = 562;
    const py = 46;
    const pw = 168;
    const ph = 316;
    drawPanel(pg, px, py, pw, ph, pg.L("AERODYNAMICS", "AERODINÁMICA"));

    pg.text(pg.L("Wind Speed", "Viento"), px + 14, py + 52, { size: 10, color: pal.slate });
    pg.text(`${wind} m/s`, px + 14, py + 72, { size: 17, font: "mono", color: pal.ink });

    pg.text(pg.L("Flutter Speed", "Umbral Flameo"), px + 14, py + 108, { size: 10, color: pal.slate });
    pg.text(`${st.uCrit} m/s`, px + 14, py + 128, { size: 17, font: "mono", color: pal.prussian });

    pg.text(pg.L("Deck Twist", "Giro Torsional"), px + 14, py + 164, { size: 10, color: pal.slate });
    pg.text(`${Math.abs((twist * 180) / Math.PI).toFixed(1)}°`, px + 14, py + 184, {
      readout: ["Deck twist", "Giro del tablero"],
      size: 16,
      font: "mono",
      color: st.flutter ? pal.minium : pal.verdigris,
    });

    const barX = px + 14;
    const barY = py + 214;
    const barW = pw - 28;
    pg.roundRect(barX, barY, barW, 14, 5, pal.deep, pal.ruleStrong, 1);
    pg.roundRect(barX, barY, Math.max(4, barW * (wind / 95)), 14, 5, st.flutter ? pal.minium : pal.verdigris);
    const critX = barX + (st.uCrit / 95) * barW;
    pg.line(critX, barY - 4, critX, barY + 18, pal.minium, 2);

    pg.pill(
      st.flutter ? pg.L("FLUTTER!", "¡FLAMEO!") : pg.L("STABLE", "ESTABLE"),
      px + pw / 2,
      py + 280,
      {
        align: "center",
        fill: st.flutter ? pal.minium : pal.verdigris,
        stroke: st.flutter ? pal.minium : pal.verdigris,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// E.08: EPB Tunnel Boring Machine Under a City Street
// =========================================================================
function e08(pg) {
  let faceMode = "balanced"; // "balanced" | "low"
  let advance = 55; // 0..100 %
  let spin = 0;

  function stats() {
    const vl = faceMode === "balanced" ? 0.75 : 2.00;
    const dTun = 9.8;
    const iTrough = 12.0;
    const vs = (vl / 100.0) * (Math.PI * dTun * dTun) / 4.0;
    const sMaxM = vs / (Math.sqrt(2.0 * Math.PI) * iTrough);
    const sMaxMm = sMaxM * 1000.0; // 18.8 mm at 0.75% vs 50.2 mm at 2.00%
    const sMaxPx = vl * 11.5; // exaggerated longitudinal centerline elevation dip
    const invBeta = iTrough / (Math.exp(-0.5) * sMaxM);
    const slopeInv = Math.round(invBeta / 10.0) * 10; // 1,050 vs 390
    return { vl, sMaxMm, sMaxPx, slopeInv };
  }

  function syncInsight() {
    const st = stats();
    const slopeTxt = st.slopeInv.toLocaleString("en-US");
    if (faceMode === "balanced") {
      pg.setInsight(
        `Assumed balanced pressure (V_L = ${st.vl.toFixed(2)}%): schematic trailing dip reaches ${st.sMaxMm.toFixed(1)} mm behind the shield (transverse Peck–Mair slope 1/${slopeTxt} ≤ 1/500 model limit).`,
        `Presión equilibrada supuesta (V_L = ${st.vl.toFixed(2)}%): el descenso esquemático llega a ${st.sMaxMm.toFixed(1)} mm tras el escudo (pendiente transversal 1/${slopeTxt} ≤ 1/500 del modelo).`
      );
    } else {
      pg.setInsight(
        `Low face pressure (V_L = ${st.vl.toFixed(2)}%): schematic trailing dip reaches ${st.sMaxMm.toFixed(1)} mm behind the shield and transverse Peck–Mair slope steepens to 1/${slopeTxt} (> 1/500 model limit).`,
        `Presión baja (V_L = ${st.vl.toFixed(2)}%): el descenso esquemático llega a ${st.sMaxMm.toFixed(1)} mm tras el escudo y la pendiente transversal sube a 1/${slopeTxt} (> 1/500 del modelo).`
      );
    }
  }

  pg.addToggleGroup({
    value: faceMode,
    options: [
      { id: "balanced", labelEn: "Balanced Pressure", labelEs: "Presión Equilibrada" },
      { id: "low", labelEn: "Too Low Pressure", labelEs: "Presión Muy Baja" },
    ],
    onChange: (v) => {
      faceMode = v;
      syncInsight();
    },
  });

  const advRange = pg.addRange({
    labelEn: "Tunnel Advance",
    labelEs: "Avance del Túnel",
    min: 5,
    max: 95,
    step: 1,
    value: advance,
    formatValue: (v) => `${v}%`,
    onInput: (v) => {
      advance = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Advance Tunnel",
    labelEs: "Avanzar Tuneladora",
    accent: true,
    onClick: () => {
      advance = advance >= 90 ? 15 : advance + 15;
      advRange.setValue(advance);
      syncInsight();
    },
  });

  syncInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const st = stats();
    if (dt > 0) spin += dt * 3.2;

    pg.clear();
    pg.text(
      pg.L("EPB TUNNELING · GAUSSIAN SURFACE SETTLEMENT TROUGH", "TUNELADORA EPB · CUBETA GAUSSIANA EN SUPERFICIE"),
      42,
      28,
      { size: 11, weight: "700", color: pal.slate }
    );

    const groundY = 148;
    const tunY = 278;
    const tunH = 54;
    const faceX = 95 + (advance / 100) * 510;
    const iWidth = 68;

    function dipAt(x) {
      // Smooth cumulative-Gaussian (sigmoid) longitudinal surface settlement profile (0 ahead -> 0.5 at face -> 1.0 behind shield)
      const u = (x - faceX) / (iWidth * 0.65);
      const trail = 0.5 * (1 - Math.tanh(u));
      return st.sMaxPx * trail;
    }

    // Subsurface soil block
    withAlpha(c2d, 0.22, () => {
      c2d.fillStyle = pal.sienna;
      c2d.fillRect(36, groundY, 688, 210);
    });

    // Draw street surface with Peck-Mair Gaussian dip
    c2d.save();
    c2d.fillStyle = pal.bg;
    c2d.beginPath();
    c2d.moveTo(36, groundY - 60);
    c2d.lineTo(724, groundY - 60);
    for (let x = 724; x >= 36; x -= 8) {
      c2d.lineTo(x, groundY + dipAt(x));
    }
    c2d.closePath();
    c2d.fill();
    c2d.restore();

    // Highlight street curve
    c2d.save();
    c2d.strokeStyle = faceMode === "balanced" ? pal.verdigris : pal.minium;
    c2d.lineWidth = 3;
    c2d.beginPath();
    for (let x = 36; x <= 724; x += 6) {
      const y = groundY + dipAt(x);
      if (x === 36) c2d.moveTo(x, y);
      else c2d.lineTo(x, y);
    }
    c2d.stroke();
    c2d.restore();

    // Dashed original horizontal street reference
    pg.line(36, groundY, 724, groundY, pal.ruleStrong, 1.2, [5, 4]);

    // 5 City buildings along the street
    const houses = [108, 226, 354, 482, 608];
    houses.forEach((hx, idx) => {
      const dL = dipAt(hx - 24);
      const dR = dipAt(hx + 24);
      const dC = (dL + dR) / 2;
      const tilt = Math.atan2(dR - dL, 48);
      const hHeight = idx % 2 === 0 ? 52 : 66;

      c2d.save();
      c2d.translate(hx, groundY + dC);
      c2d.rotate(tilt);
      pg.roundRect(-24, -hHeight, 48, hHeight, 3, pal.card, Math.abs(tilt) > 0.04 ? pal.minium : pal.ink, 1.8);
      // Roof triangle
      c2d.fillStyle = Math.abs(tilt) > 0.04 ? pal.minium : pal.sienna;
      c2d.beginPath();
      c2d.moveTo(-28, -hHeight);
      c2d.lineTo(0, -hHeight - 16);
      c2d.lineTo(28, -hHeight);
      c2d.closePath();
      c2d.fill();
      pg.roundRect(-14, -hHeight + 12, 10, 12, 2, pal.prussian);
      pg.roundRect(4, -hHeight + 12, 10, 12, 2, pal.prussian);
      c2d.restore();
    });

    // Excavated lined concrete tunnel behind shield
    const tStartX = 48;
    const shieldW = 76;
    const linedEnd = Math.max(tStartX, faceX - shieldW);
    pg.roundRect(tStartX, tunY - tunH / 2, linedEnd - tStartX, tunH, 4, pal.deep, pal.prussian, 2);
    for (let rx = tStartX + 22; rx < linedEnd; rx += 22) {
      pg.line(rx, tunY - tunH / 2, rx, tunY + tunH / 2, pal.ruleStrong, 1.2);
    }

    // TBM steel shield + spinning cutterhead at faceX
    pg.roundRect(linedEnd, tunY - tunH / 2 - 2, shieldW, tunH + 4, 6, pal.card, pal.ink, 2.2);
    pg.text("EPB TBM", linedEnd + shieldW / 2 - 4, tunY, {
      align: "center",
      baseline: "middle",
      size: 10,
      weight: "700",
      color: pal.ink,
    });
    // Spinning cutterhead disc
    const headX = faceX;
    pg.roundRect(headX - 4, tunY - tunH / 2 - 3, 9, tunH + 6, 3, pal.minium, pal.ink, 1.5);
    for (let k = -2; k <= 2; k++) {
      const toothOff = Math.sin(spin + k * 1.1) * 18;
      pg.circle(headX + 4, tunY + toothOff, 3.5, pal.sienna);
    }

    // Face pressure arrows
    if (faceMode === "balanced") {
      pg.arrow(headX - 2, tunY - 12, headX + 20, tunY - 12, pal.verdigris, 2.5, 7);
      pg.arrow(headX - 2, tunY + 12, headX + 20, tunY + 12, pal.verdigris, 2.5, 7);
    } else {
      pg.arrow(headX + 28, tunY - 12, headX + 6, tunY - 12, pal.minium, 2.5, 7);
      pg.arrow(headX + 28, tunY + 12, headX + 6, tunY + 12, pal.minium, 2.5, 7);
    }

    // Footer status strip
    const slopeLabel = st.slopeInv.toLocaleString("en-US");
    pg.pill(
      pg.L(`PEAK DIP: ${st.sMaxMm.toFixed(1)} mm (SLOPE 1/${slopeLabel})`, `DESCENSO MÁX: ${st.sMaxMm.toFixed(1)} mm (PEND. 1/${slopeLabel})`),
      220,
      374,
      {
        readout: ["Peak dip", "Hundimiento máximo"],
        align: "center",
        fill: faceMode === "balanced" ? pal.verdigris : pal.minium,
        stroke: faceMode === "balanced" ? pal.verdigris : pal.minium,
        color: pal.card,
      }
    );
    pg.pill(
      faceMode === "balanced"
        ? pg.L("WITHIN MODEL (β ≤ 1/500)", "DENTRO DEL MODELO (β ≤ 1/500)")
        : pg.L("OUTSIDE MODEL (β > 1/500)", "FUERA DEL MODELO (β > 1/500)"),
      560,
      374,
      {
        align: "center",
        fill: pal.card,
        stroke: faceMode === "balanced" ? pal.verdigris : pal.minium,
        color: faceMode === "balanced" ? pal.verdigris : pal.minium,
      }
    );
  });
}

// =========================================================================
// E.09: Self-Healing Concrete Beam
// =========================================================================
function e09(pg) {
  let moisture = "rain"; // "dry" | "rain"
  const cracks = [{ x: 320, heal: 0.25 }];

  function avgHeal() {
    if (cracks.length === 0) return 1;
    return cracks.reduce((s, c) => s + c.heal, 0) / cracks.length;
  }

  function syncInsight() {
    if (cracks.length === 0) {
      pg.setInsight(
        "Click anywhere along the concrete beam (or press Add Crack) to open a hairline fracture.",
        "Haz clic en cualquier punto de la viga de concreto (o pulsa Abrir Grieta) para crear una fisura."
      );
      return;
    }
    const pct = Math.round(avgHeal() * 100);
    if (moisture === "dry") {
      pg.setInsight(
        `${cracks.length} open crack(s) (${pct}% sealed). Spores and calcium lactate lie dormant while dry — switch to Rainwater Moisture to wake them!`,
        `${cracks.length} grieta(s) abierta(s) (${pct}% sellada). Las esporas duermen en seco: activa Humedad / Lluvia para despertarlas.`
      );
    } else if (pct >= 98) {
      pg.setInsight(
        `Sealed! Rainwater activated the embedded spores, growing white calcite mineral bridges that filled ${pct}% of every crack and shielded the rebar.`,
        `¡Sellada! El agua despertó a las esporas y formó puentes de calcita blanca que cerraron el ${pct}% de cada grieta, protegiendo el acero.`
      );
    } else {
      pg.setInsight(
        `Rainwater seeping into ${cracks.length} crack(s) activates microbes that precipitate crystalline calcite bridges across the gap (${pct}% sealed)...`,
        `El agua entra en ${cracks.length} grieta(s) y activa microbios que precipitan puentes de calcita para cerrar la fisura (${pct}% sellado)...`
      );
    }
  }

  pg.addToggleGroup({
    value: moisture,
    options: [
      { id: "dry", labelEn: "Dry", labelEs: "Seco" },
      { id: "rain", labelEn: "Rainwater Moisture", labelEs: "Humedad / Lluvia" },
    ],
    onChange: (v) => {
      moisture = v;
      if (moisture === "rain" && pg.reducedMotion()) {
        cracks.forEach((c) => {
          c.heal = Math.min(1, c.heal + 0.5);
        });
      }
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Add Crack",
    labelEs: "Abrir Grieta",
    accent: true,
    onClick: () => {
      if (cracks.length >= 5) cracks.shift();
      const candidates = [180, 250, 390, 455, 130, 320];
      const nextX = candidates.find((cx) => cracks.every((c) => Math.abs(c.x - cx) > 36)) || 140 + ((cracks.length * 73) % 340);
      cracks.push({ x: nextX, heal: moisture === "rain" && pg.reducedMotion() ? 0.5 : 0 });
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Reset Beam",
    labelEs: "Reiniciar Viga",
    onClick: () => {
      cracks.length = 0;
      cracks.push({ x: 320, heal: 0 });
      syncInsight();
    },
  });

  const bx = 66;
  const by = 166;
  const bw = 468;
  const bh = 96;

  let cursorX = 320;

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") { cursorX = Math.max(bx + 28, cursorX - 24); return true; }
    if (ev.key === "ArrowRight") { cursorX = Math.min(bx + bw - 28, cursorX + 24); return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      if (cracks.length >= 5) cracks.shift();
      cracks.push({ x: cursorX, heal: moisture === "rain" && pg.reducedMotion() ? 0.5 : 0 });
      syncInsight();
      return true;
    }
    return false;
  });

  pg.onPointer({
    click: (pt) => {
      if (pt.x >= bx + 20 && pt.x <= bx + bw - 20 && pt.y >= by - 10 && pt.y <= by + bh + 10) {
        cursorX = clamp(pt.x, bx + 28, bx + bw - 28);
        if (cracks.length >= 5) cracks.shift();
        cracks.push({ x: cursorX, heal: moisture === "rain" && pg.reducedMotion() ? 0.5 : 0 });
        syncInsight();
      }
    },
  });

  syncInsight();

  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    const c2d = pg.c2d;

    if (moisture === "rain" && dt > 0) {
      let changed = false;
      let finishedNow = false;
      for (const c of cracks) {
        if (c.heal < 1) {
          c.heal = Math.min(1, c.heal + dt * 0.22);
          changed = true;
          if (c.heal >= 1) finishedNow = true;
        }
      }
      if (finishedNow || (changed && Math.floor(elapsed * 4) !== Math.floor((elapsed - dt) * 4))) {
        syncInsight();
      }
    }

    pg.clear();
    pg.text(
      pg.L("CLICK ANYWHERE ON THE BEAM TO CRACK IT", "HAZ CLIC EN LA VIGA PARA ABRIR UNA GRIETA"),
      bx + bw / 2,
      30,
      { align: "center", size: 11, weight: "700", color: pal.slate }
    );

    // Raindrops if moisture is rain
    if (moisture === "rain") {
      for (let i = 0; i < 16; i++) {
        const rx = bx + 16 + ((i * 31) % (bw - 32));
        const ry = 48 + (((elapsed * 130 + i * 29) % 112));
        pg.line(rx, ry, rx - 3, ry + 12, pal.prussian, 1.8);
      }
    }

    // Beam supports
    c2d.save();
    c2d.fillStyle = pal.deep;
    c2d.strokeStyle = pal.ink;
    c2d.lineWidth = 1.6;
    [bx + 26, bx + bw - 26].forEach((sx) => {
      c2d.beginPath();
      c2d.moveTo(sx, by + bh);
      c2d.lineTo(sx - 16, by + bh + 26);
      c2d.lineTo(sx + 16, by + bh + 26);
      c2d.closePath();
      c2d.fill();
      c2d.stroke();
    });
    c2d.restore();

    // Main concrete beam
    pg.roundRect(bx, by, bw, bh, 6, pal.deep, pal.ruleStrong, 2);
    // Internal embedded steel rebar near bottom
    pg.roundRect(bx + 14, by + bh - 22, bw - 28, 8, 3, pal.slate, pal.ink, 1);

    // Dormant spore capsules inside concrete
    for (let i = 0; i < 18; i++) {
      const sx = bx + 24 + ((i * 53) % (bw - 48));
      const sy = by + 18 + ((i * 37) % (bh - 42));
      pg.circle(sx, sy, 2.5, moisture === "rain" ? pal.verdigris : pal.sienna);
    }

    // Cracks & calcite crystal bridges
    for (const c of cracks) {
      const x = c.x;
      // Jagged crack path from top down toward rebar
      const pts = [
        [x, by],
        [x - 5, by + 22],
        [x + 4, by + 46],
        [x - 4, by + 68],
        [x + 2, by + bh - 18],
      ];
      c2d.save();
      c2d.strokeStyle = pal.minium;
      c2d.lineWidth = Math.max(1.5, 4.5 * (1 - c.heal * 0.65));
      c2d.beginPath();
      pts.forEach(([px, py], i) => {
        if (i === 0) c2d.moveTo(px, py);
        else c2d.lineTo(px, py);
      });
      c2d.stroke();
      c2d.restore();

      // Moisture water film + growing calcite crystals
      if (moisture === "rain" || c.heal > 0) {
        if (moisture === "rain") {
          withAlpha(c2d, 0.45, () => {
            c2d.strokeStyle = pal.prussian;
            c2d.lineWidth = 7;
            c2d.beginPath();
            pts.forEach(([px, py], i) => {
              if (i === 0) c2d.moveTo(px, py);
              else c2d.lineTo(px, py);
            });
            c2d.stroke();
          });
        }
        const nBridges = Math.floor(c.heal * 6);
        for (let b = 0; b < nBridges; b++) {
          const [px, py] = pts[Math.min(pts.length - 1, Math.floor((b / 6) * pts.length))];
          const w = 10 * c.heal;
          pg.roundRect(px - w / 2, py + (b % 2) * 8 - 4, w, 6, 2, pal.card, pal.verdigris, 1.4);
        }
      }
    }

    // Right Zoom Lens + Sealing Meter
    const px = 556;
    const py = 46;
    const pw = 172;
    const ph = 320;
    drawPanel(pg, px, py, pw, ph, pg.L("CRACK ZOOM", "LUPA DE FISURA"));

    const lcx = px + pw / 2;
    const lcy = py + 114;
    const lr = 56;
    pg.circle(lcx, lcy, lr, pal.deep, pal.ink, 2);
    // Two concrete crack walls inside lens
    pg.roundRect(lcx - 42, lcy - 34, 30, 68, 4, pal.mortar, pal.ruleStrong, 1);
    pg.roundRect(lcx + 12, lcy - 34, 30, 68, 4, pal.mortar, pal.ruleStrong, 1);
    const hAvg = avgHeal();
    if (moisture === "rain") {
      withAlpha(c2d, 0.35, () => {
        c2d.fillStyle = pal.prussian;
        c2d.fillRect(lcx - 12, lcy - 32, 24, 64);
      });
    }
    // Mineral crystal bridges spanning gap
    for (let k = -2; k <= 2; k++) {
      const span = 24 * hAvg;
      if (span > 2) {
        pg.roundRect(lcx - span / 2, lcy + k * 12 - 3, span, 6, 2, pal.card, pal.verdigris, 1.5);
      }
    }
    pg.text(
      moisture === "rain" ? pg.L("CALCITE GROWING", "CALCITA CRECIENDO") : pg.L("SPORES DORMANT", "ESPORAS DORMIDAS"),
      lcx,
      lcy + 76,
      { align: "center", size: 10, weight: "700", color: moisture === "rain" ? pal.verdigris : pal.sienna }
    );

    const pct = Math.round(hAvg * 100);
    pg.text(`${pct}%`, lcx, py + 232, {
      align: "center",
      size: 24,
      weight: "700",
      font: "mono",
      color: pct >= 90 ? pal.verdigris : pal.prussian,
    });
    pg.text(pg.L("CRACK SEALED", "GRIETA SELLADA"), lcx, py + 250, { align: "center", size: 10, color: pal.slate });

    pg.pill(
      pct >= 98 ? pg.L("SEALED", "SELLADA") : moisture === "rain" ? pg.L("HEALING...", "SELLANDO...") : pg.L("OPEN CRACK", "ABIERTA"),
      lcx,
      py + 288,
      {
        align: "center",
        fill: pct >= 98 ? pal.verdigris : moisture === "rain" ? pal.prussian : pal.minium,
        stroke: pct >= 98 ? pal.verdigris : moisture === "rain" ? pal.prussian : pal.minium,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// E.10: 3D Concrete Printing Robot
// =========================================================================
function e10(pg) {
  let pace = "steady"; // "steady" | "fast"
  let layers = 5;
  let autoPrint = false;
  let nozzleU = 0.2;
  let nozzleDir = 1;
  let layerAccum = 0;

  function stats() {
    // Steady builds strength faster than load; fast exceeds early plastic/buckling limit near layer 7-8
    const critLayer = pace === "steady" ? 16 : 7;
    const slumped = pace === "fast" && layers >= critLayer;
    const stiffRatio = pace === "steady" ? clamp(0.45 + layers * 0.05, 0, 1) : clamp(0.28 - (layers - 4) * 0.05, 0.08, 0.45);
    return { critLayer, slumped, stiffRatio };
  }

  function syncInsight() {
    const st = stats();
    if (st.slumped) {
      pg.setInsight(
        `Wall buckled at ${layers} layers! Printing too fast stacked wet weight before the bottom beads stiffened enough to carry it.`,
        `¡Pandeo en la capa ${layers}! Imprimir demasiado rápido apiló peso antes de que las capas inferiores endurecieran lo suficiente.`
      );
    } else if (pace === "steady") {
      pg.setInsight(
        `Steady pace (${layers}/12 layers): bottom beads stiffen in time (thixotropy wins over gravity), holding the printed concrete wall straight and plumb.`,
        `Ritmo constante (${layers}/12 capas): las primeras hileras ganan rigidez a tiempo y sostienen la pared recta.`
      );
    } else {
      pg.setInsight(
        `Too fast (${layers}/12 layers): bottom mortar is still soft! Add a few more layers to watch the lower wall bulge and buckle sideways.`,
        `Demasiado rápido (${layers}/12 capas): el mortero inferior sigue blando. Sigue imprimiendo para ver cómo se pandea.`
      );
    }
  }

  pg.addToggleGroup({
    value: pace,
    options: [
      { id: "steady", labelEn: "Steady Pace", labelEs: "Ritmo Constante" },
      { id: "fast", labelEn: "Too Fast", labelEs: "Demasiado Rápido" },
    ],
    onChange: (v) => {
      pace = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Print Next Layer",
    labelEs: "Imprimir Capa",
    accent: true,
    onClick: () => {
      if (layers >= 12) layers = 1;
      else layers += 1;
      syncInsight();
    },
  });

  const autoBtn = pg.addButton({
    labelEn: "Auto Print",
    labelEs: "Impresión Auto",
    pressed: autoPrint,
    onClick: () => {
      if (pg.reducedMotion()) {
        layers = layers >= 11 ? 3 : Math.min(12, layers + 3);
        autoPrint = false;
      } else {
        autoPrint = !autoPrint;
        if (layers >= 12) layers = 1;
      }
      autoBtn.setPressed(autoPrint);
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Clear Bed",
    labelEs: "Limpiar Base",
    onClick: () => {
      layers = 1;
      autoPrint = false;
      autoBtn.setPressed(false);
      syncInsight();
    },
  });

  syncInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const speed = pace === "steady" ? 0.55 : 1.45;
    if (dt > 0) {
      nozzleU += nozzleDir * dt * speed;
      if (nozzleU >= 1) {
        nozzleU = 1;
        nozzleDir = -1;
      } else if (nozzleU <= 0) {
        nozzleU = 0;
        nozzleDir = 1;
      }
      if (autoPrint) {
        layerAccum += dt * (pace === "steady" ? 1.15 : 2.3);
        if (layerAccum >= 1) {
          layerAccum = 0;
          if (layers < 12) {
            layers += 1;
            syncInsight();
          } else {
            autoPrint = false;
            autoBtn.setPressed(false);
          }
        }
      }
    }

    const st = stats();
    pg.clear();
    pg.text(
      pg.L("ROBOTIC 3D CONCRETE GANTRY · BUILDABILITY RACE", "IMPRESORA 3D DE CONCRETO · CARRERA DE RIGIDEZ"),
      42,
      30,
      { size: 11, weight: "700", color: pal.slate }
    );

    const bedX = 92;
    const bedW = 410;
    const bedY = 336;
    const wallX = 196;
    const wallW = 200;
    const beadH = 18;

    // Print bed
    pg.roundRect(bedX, bedY, bedW, 18, 4, pal.deep, pal.ruleStrong, 1.8);
    // Gantry top rail
    pg.roundRect(bedX, 54, bedW, 14, 4, pal.deep, pal.ruleStrong, 1.5);

    // Draw stacked concrete layers bottom to top
    for (let k = 0; k < layers; k++) {
      const ly = bedY - (k + 1) * beadH;
      const ageNorm = pace === "steady" ? clamp((layers - k) / 8, 0.25, 1) : clamp((layers - k) / 14, 0.08, 0.5);
      // Buckling sideways offset if fast & tall
      let sway = 0;
      let squish = 0;
      if (st.slumped) {
        const hFrac = k / Math.max(1, layers - 1);
        sway = Math.sin(hFrac * Math.PI) * 34 + hFrac * 18;
        squish = k < 3 ? 3 : 0;
      } else if (pace === "fast" && layers >= 5) {
        sway = Math.sin((k / layers) * Math.PI) * 6;
      }

      const beadCol = ageNorm > 0.65 ? pal.slate : ageNorm > 0.35 ? pal.sienna : pal.prussian;
      const strokeCol = st.slumped && k < 4 ? pal.minium : pal.ink;
      pg.roundRect(wallX + sway, ly + squish, wallW, beadH - 1 - squish * 0.4, 8, beadCol, strokeCol, 1.5);
    }

    // Moving gantry nozzle above top layer
    const topLayerY = bedY - layers * beadH;
    const topSway = st.slumped ? 18 : 0;
    const nozX = wallX + topSway + 16 + nozzleU * (wallW - 32);
    const nozY = Math.max(92, topLayerY - 22);
    pg.line(nozX, 68, nozX, nozY - 12, pal.ink, 4);
    c2d.save();
    c2d.fillStyle = pal.minium;
    c2d.strokeStyle = pal.ink;
    c2d.lineWidth = 1.6;
    c2d.beginPath();
    c2d.moveTo(nozX - 10, nozY - 14);
    c2d.lineTo(nozX + 10, nozY - 14);
    c2d.lineTo(nozX + 3, nozY);
    c2d.lineTo(nozX - 3, nozY);
    c2d.closePath();
    c2d.fill();
    c2d.stroke();
    c2d.restore();
    pg.line(nozX, nozY, nozX, topLayerY + 2, pal.prussian, 4);

    // Right panel
    const px = 532;
    const py = 46;
    const pw = 196;
    const ph = 316;
    drawPanel(pg, px, py, pw, ph, pg.L("STIFFNESS vs LOAD", "RIGIDEZ vs PESO"));

    pg.text(pg.L("Printed Layers", "Capas impresas"), px + 14, py + 54, { size: 10, color: pal.slate });
    pg.text(`${layers} / 12`, px + 14, py + 74, { size: 18, font: "mono", color: pal.ink });

    // Dual bar comparison
    const bx = px + 26;
    const by = py + 104;
    const bh = 128;
    const stiffH = bh * st.stiffRatio;
    const loadH = bh * clamp(layers / 11, 0.08, 1);

    pg.roundRect(bx, by, 44, bh, 5, pal.deep, pal.ruleStrong, 1);
    pg.roundRect(bx, by + bh - stiffH, 44, stiffH, 5, pal.verdigris);
    pg.text(pg.L("Stiffness", "Rigidez"), bx + 22, by + bh + 16, { align: "center", size: 10, color: pal.verdigris });

    pg.roundRect(bx + 76, by, 44, bh, 5, pal.deep, pal.ruleStrong, 1);
    pg.roundRect(bx + 76, by + bh - loadH, 44, loadH, 5, st.slumped ? pal.minium : pal.sienna);
    pg.text(pg.L("Weight", "Peso"), bx + 98, by + bh + 16, { align: "center", size: 10, color: pal.sienna });

    pg.pill(
      st.slumped ? pg.L("BUCKLED!", "¡PANDEADO!") : pg.L("HOLDING FORM", "FIRME"),
      px + pw / 2,
      py + 282,
      {
        align: "center",
        fill: st.slumped ? pal.minium : pal.verdigris,
        stroke: st.slumped ? pal.minium : pal.verdigris,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// E.11: Bone-Like Bridge Topology Carver (Stages 0..4)
// =========================================================================
function e11(pg) {
  let stage = 0; // 0..4

  const STAGES = [
    { vol: 100, en: "Solid Block", es: "Bloque Sólido", descEn: "Full concrete block: corners carry almost zero load.", descEs: "Bloque sólido: las esquinas casi no cargan peso." },
    { vol: 74, en: "Trim Corners", es: "Recortar Esquinas", descEn: "Lazy dead material trims away from top outer corners.", descEs: "El material inactivo de las esquinas superiores se retira." },
    { vol: 52, en: "Carve Arch Void", es: "Tallar Bóveda", descEn: "Low-stress concrete beneath the arch hollows out cleanly.", descEs: "Se vacía el concreto sin esfuerzo debajo del arco." },
    { vol: 36, en: "Web Struts", es: "Diagonales Óseas", descEn: "Diagonal trabecular struts lock arch to bottom tension tie.", descEs: "Diagonales tipo hueso unen el arco al tirante inferior." },
    { vol: 26, en: "Michell Arch Truss", es: "Arco Puro Michell", descEn: "Only active load paths remain: 74% lighter, high stiffness!", descEs: "Solo quedan las rutas activas: 74% menos material y gran rigidez." },
  ];

  // 28x11 grid density map approximating Michell bridge optimization
  const GX = 28;
  const GY = 11;
  function cellStress(ix, iy) {
    // Normalized coordinates u in [-1, 1], v in [0 (top), 1 (bottom)]
    const u = (ix / (GX - 1)) * 2 - 1;
    const v = iy / (GY - 1);
    const au = Math.abs(u);
    // Arch curve from supports (au=1, v=1) to crown (au=0, v=0.08)
    const archV = 0.08 + 0.92 * au * au;
    const dArch = Math.abs(v - archV);
    const onArch = Math.exp(-(dArch * dArch) / 0.026);
    // Bottom tension tie along v = 0.94
    const onTie = Math.exp(-Math.pow(v - 0.94, 2) / 0.012);
    // Diagonal web truss struts & vertical crown hanger
    const web1 = Math.exp(-Math.pow(Math.abs(au - 0.45) + (1 - v) * 0.25 - 0.25, 2) / 0.015);
    const crownHanger = au < 0.14 ? 0.68 : 0;
    const supportPad = au > 0.85 && v > 0.72 ? 0.95 : 0;
    const topLoadPad = au < 0.16 && v < 0.22 ? 0.95 : 0;
    return clamp(Math.max(onArch, onTie * 0.92, web1 * 0.66, crownHanger, supportPad, topLoadPad), 0.02, 1.0);
  }

  function syncInsight() {
    const s = STAGES[stage];
    pg.setInsight(
      `Stage ${stage}/4 (${s.en}, ${s.vol}% material): ${s.descEn}`,
      `Etapa ${stage}/4 (${s.es}, ${s.vol}% material): ${s.descEs}`
    );
  }

  pg.addButton({
    labelEn: "Trim Low-Stress Material",
    labelEs: "Recortar Material Inactivo",
    accent: true,
    onClick: () => {
      stage = stage >= 4 ? 0 : stage + 1;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Reset Block",
    labelEs: "Reiniciar Bloque",
    onClick: () => {
      stage = 0;
      syncInsight();
    },
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const st = STAGES[stage];

    pg.clear();
    pg.text(
      pg.L("TOPOLOGY OPTIMIZATION · STEP THROUGH STAGES 0–4", "OPTIMIZACIÓN TOPOLÓGICA · AVANZA ETAPAS 0–4"),
      42,
      28,
      { size: 11, weight: "700", color: pal.slate }
    );

    const bx = 54;
    const by = 92;
    const cw = 16;
    const ch = 16;
    const thresholds = [0.0, 0.24, 0.42, 0.58, 0.70];
    const cutoff = thresholds[stage];

    // Central point load arrow
    const midX = bx + (GX * cw) / 2;
    pg.arrow(midX, 42, midX, by - 6, pal.minium, 3.2, 10);
    pg.text(pg.L("LOAD F", "CARGA F"), midX + 12, 62, { size: 12, weight: "700", color: pal.minium });

    // Supports
    c2d.save();
    c2d.fillStyle = pal.deep;
    c2d.strokeStyle = pal.ink;
    c2d.lineWidth = 1.8;
    [bx + 14, bx + GX * cw - 14].forEach((sx) => {
      c2d.beginPath();
      c2d.moveTo(sx, by + GY * ch);
      c2d.lineTo(sx - 14, by + GY * ch + 22);
      c2d.lineTo(sx + 14, by + GY * ch + 22);
      c2d.closePath();
      c2d.fill();
      c2d.stroke();
    });
    c2d.restore();

    // Draw stress cells
    for (let iy = 0; iy < GY; iy++) {
      for (let ix = 0; ix < GX; ix++) {
        const sVal = cellStress(ix, iy);
        const x = bx + ix * cw;
        const y = by + iy * ch;
        if (sVal >= cutoff) {
          const isTension = iy >= GY - 2 && ix > 2 && ix < GX - 3;
          const col = isTension ? pal.prussian : sVal > 0.72 ? pal.minium : pal.graphite;
          withAlpha(c2d, 0.3 + 0.7 * sVal, () => {
            pg.roundRect(x + 0.5, y + 0.5, cw - 1, ch - 1, 2, col);
          });
        } else {
          withAlpha(c2d, 0.14, () => {
            pg.roundRect(x + 1, y + 1, cw - 2, ch - 2, 2, null, pal.rule, 1);
          });
        }
      }
    }

    // Glowing principal load path splines
    if (stage >= 2) {
      c2d.save();
      c2d.strokeStyle = pal.minium;
      c2d.lineWidth = 3.2;
      c2d.beginPath();
      c2d.moveTo(bx + 12, by + GY * ch - 8);
      c2d.quadraticCurveTo(midX, by - 14, bx + GX * cw - 12, by + GY * ch - 8);
      c2d.stroke();
      c2d.restore();
      pg.line(bx + 18, by + GY * ch - 8, bx + GX * cw - 18, by + GY * ch - 8, pal.prussian, 3);
    }

    // Stage indicator dots along bottom
    for (let i = 0; i < 5; i++) {
      const dx = 140 + i * 74;
      const active = i === stage;
      pg.pill(`${i}`, dx, 338, {
        align: "center",
        fill: active ? pal.minium : pal.card,
        stroke: active ? pal.minium : pal.ruleStrong,
        color: active ? pal.card : pal.slate,
      });
    }
    pg.text(pg.L("COMPRESSION ARCH (RED) · TENSION TIE (BLUE)", "ARCO A COMPRESIÓN (ROJO) · TIRANTE A TENSIÓN (AZUL)"), 284, 372, {
      align: "center",
      size: 10,
      color: pal.slate,
    });

    // Right summary card
    const px = 534;
    const py = 46;
    const pw = 194;
    const ph = 318;
    drawPanel(pg, px, py, pw, ph, pg.L("BONE EFFICIENCY", "EFICIENCIA ÓSEA"));

    pg.text(`${st.vol}%`, px + pw / 2, py + 76, {
      readout: ["Concrete remaining", "Material restante"],
      align: "center",
      size: 28,
      weight: "700",
      font: "mono",
      color: st.vol <= 40 ? pal.verdigris : pal.ink,
    });
    pg.text(pg.L("CONCRETE REMAINING", "MATERIAL RESTANTE"), px + pw / 2, py + 98, { align: "center", size: 10, color: pal.slate });

    pg.text(`-${100 - st.vol}%`, px + pw / 2, py + 154, {
      readout: ["Mass and carbon", "Masa y CO2"],
      align: "center",
      size: 22,
      weight: "700",
      font: "mono",
      color: pal.verdigris,
    });
    pg.text(pg.L("MASS & CARBON SAVED", "MASA Y CO2 AHORRADO"), px + pw / 2, py + 174, { align: "center", size: 10, color: pal.slate });

    pg.pill(pg.L(st.en, st.es), px + pw / 2, py + 258, {
      align: "center",
      fill: stage === 4 ? pal.verdigris : pal.prussian,
      stroke: stage === 4 ? pal.verdigris : pal.prussian,
      color: pal.card,
    });
  });
}

// =========================================================================
// E.12: Firefly Power-Grid Safety Relay
// =========================================================================
function e12(pg) {
  let relayOn = true;
  let cloudTimer = 0; // active countdown when cloud hits
  let freq = 60.0;
  let dfdt = 0;
  const rotAngles = [0, 0.1, 0.05, -0.06, 0.08];
  const trace = new Array(130).fill(60.0);

  function dropCloud() {
    cloudTimer = 4.6;
    if (pg.reducedMotion()) {
      freq = relayOn ? 59.34 : 58.62;
      cloudTimer = 2.0;
      const nadir = freq;
      for (let i = 0; i < trace.length; i++) {
        const u = i / (trace.length - 1);
        const dip = u > 0.35 ? Math.sin(clamp((u - 0.35) / 0.55, 0, 1) * Math.PI) : 0;
        trace[i] = 60.0 - (60.0 - nadir) * dip;
      }
    }
    syncInsight();
  }

  function syncInsight() {
    if (cloudTimer <= 0.1) {
      pg.setInsight(
        `All 5 grid rotors beat in firefly synchrony at ${freq.toFixed(2)} Hz. Drop a Solar Cloud to test how the Control Barrier Relay protects the 59.1 Hz floor.`,
        `Los 5 rotores laten sincronizados a ${freq.toFixed(2)} Hz. Lanza una Nube Solar para probar cómo el Relé Barrera protege el límite de 59.1 Hz.`
      );
    } else if (relayOn) {
      pg.setInsight(
        `Relay ON! As the cloud cuts solar power, the Control Barrier filter injects synthetic inertia before 59.1 Hz, keeping nadir at ${freq.toFixed(2)} Hz and preventing trips.`,
        `¡Relé ACTIVO! Al caer el sol, la barrera de control inyecta reserva rápida antes de 59.1 Hz, sosteniendo la red arriba (${freq.toFixed(2)} Hz).`
      );
    } else {
      pg.setInsight(
        `Relay OFF! Frequency drops past 59.1 Hz (${freq.toFixed(2)} Hz) and generators lose synchrony — turn Control Barrier Relay ON to bound the swing.`,
        `¡Relé APAGADO! La frecuencia cae bajo 59.1 Hz (${freq.toFixed(2)} Hz) y los generadores pierden sincronía. Activa el Relé Barrera.`
      );
    }
  }

  pg.addToggleGroup({
    value: "on",
    options: [
      { id: "on", labelEn: "Control Barrier Relay: ON", labelEs: "Relé Barrera: ACTIVO" },
      { id: "off", labelEn: "Control Barrier Relay: OFF", labelEs: "Relé Barrera: APAGADO" },
    ],
    onChange: (v) => {
      relayOn = v === "on";
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Drop Solar Cloud",
    labelEs: "Lanzar Nube Solar",
    accent: true,
    onClick: dropCloud,
  });

  syncInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    const c2d = pg.c2d;

    if (dt > 0) {
      let disturbance = 0;
      if (cloudTimer > 0) {
        cloudTimer = Math.max(0, cloudTimer - dt);
        disturbance = Math.sin((cloudTimer / 4.6) * Math.PI) * 1.45;
      }
      const targetRestoring = 2.6 * (60.0 - freq) - 0.8 * dfdt;
      let accel = targetRestoring - disturbance * 2.2;
      dfdt = clamp(dfdt + accel * dt, -3.2, 3.2);
      let nextF = freq + dfdt * dt;
      // Control Barrier Function enforces df/dt >= -alpha * (f - 59.1)
      if (relayOn) {
        const minSlope = -2.4 * (freq - 59.14);
        if (dfdt < minSlope) {
          dfdt = minSlope;
          nextF = Math.max(59.22, freq + dfdt * dt);
        }
      } else if (disturbance > 0.3 && freq < 59.25) {
        nextF = Math.max(58.45, nextF - 0.15 * dt);
      }
      freq = clamp(nextF, 58.4, 60.4);
      trace.push(freq);
      if (trace.length > 130) trace.shift();

      for (let i = 0; i < 5; i++) {
        const desync = !relayOn && freq < 59.1 ? (i - 2) * 1.9 : 0;
        rotAngles[i] = (rotAngles[i] + dt * (3.8 + (freq - 60) * 1.5 + desync)) % (Math.PI * 2);
      }
      if (cloudTimer > 0 && Math.floor(cloudTimer * 2) !== Math.floor((cloudTimer + dt) * 2)) {
        syncInsight();
      }
    }

    const tripped = freq < 59.1;

    pg.clear();
    pg.text(
      pg.L("FIVE SYNCHRONIZED GENERATORS · 60.0 Hz BUS", "CINCO GENERADORES SINCRONIZADOS · BUS DE 60.0 Hz"),
      42,
      28,
      { size: 11, weight: "700", color: pal.slate }
    );

    // Cloud shadow over generators 2 and 3
    if (cloudTimer > 0) {
      withAlpha(c2d, 0.35, () => {
        pg.roundRect(218, 42, 238, 128, 32, pal.slate);
      });
      pg.text(pg.L("SOLAR CLOUD (-1.2 GW)", "NUBE SOLAR (-1.2 GW)"), 337, 56, {
        align: "center",
        size: 11,
        weight: "700",
        color: pal.ink,
      });
    }

    // Power bus line connecting 5 rotors
    pg.line(96, 122, 664, 122, tripped ? pal.minium : pal.verdigris, 3);

    // 5 Generator Rotors
    for (let i = 0; i < 5; i++) {
      const rx = 104 + i * 138;
      const ry = 122;
      const rCol = tripped ? pal.minium : relayOn && cloudTimer > 0 ? pal.sienna : pal.verdigris;
      pg.circle(rx, ry, 34, pal.card, rCol, 3);
      const ax = rx + Math.cos(rotAngles[i]) * 26;
      const ay = ry + Math.sin(rotAngles[i]) * 26;
      pg.line(rx, ry, ax, ay, pal.ink, 3);
      pg.circle(ax, ay, 5.5, rCol);
      pg.text(`G${i + 1}`, rx, ry + 50, { align: "center", size: 11, font: "mono", color: pal.slate });
    }

    // Live Frequency Plot (y: 204..364)
    const gx = 42;
    const gy = 202;
    const gw = 492;
    const gh = 166;
    drawPanel(pg, gx, gy, gw, gh, pg.L("GRID FREQUENCY (Hz)", "FRECUENCIA DE RED (Hz)"));

    const mapFy = (fVal) => gy + 38 + ((60.4 - clamp(fVal, 58.3, 60.4)) / 2.1) * (gh - 52);
    const y60 = mapFy(60.0);
    const yTrip = mapFy(59.1);
    pg.line(gx + 16, y60, gx + gw - 16, y60, pal.rule, 1, [4, 4]);
    pg.line(gx + 16, yTrip, gx + gw - 16, yTrip, pal.minium, 2, [6, 4]);
    pg.text("60.0 Hz", gx + 20, y60 - 5, { size: 10, font: "mono", color: pal.slate });
    pg.text(pg.L("59.1 Hz TRIP FLOOR", "59.1 Hz DISPARO"), gx + 20, yTrip - 6, { size: 10, font: "mono", color: pal.minium });

    c2d.save();
    c2d.strokeStyle = tripped ? pal.minium : pal.prussian;
    c2d.lineWidth = 3;
    c2d.beginPath();
    for (let i = 0; i < trace.length; i++) {
      const tx = gx + 18 + (i / (trace.length - 1)) * (gw - 36);
      const ty = mapFy(trace[i]);
      if (i === 0) c2d.moveTo(tx, ty);
      else c2d.lineTo(tx, ty);
    }
    c2d.stroke();
    c2d.restore();

    // Right status panel
    const px = 552;
    const py = 202;
    const pw = 176;
    const ph = 166;
    drawPanel(pg, px, py, pw, ph, pg.L("RELAY STATUS", "ESTADO RELÉ"));

    pg.text(`${freq.toFixed(2)} Hz`, px + pw / 2, py + 68, {
      align: "center",
      size: 24,
      weight: "700",
      font: "mono",
      color: tripped ? pal.minium : pal.verdigris,
    });
    pg.text(
      relayOn ? pg.L("CBF SAFETY: ON", "BARRERA: ACTIVA") : pg.L("CBF SAFETY: OFF", "BARRERA: APAGADA"),
      px + pw / 2,
      py + 96,
      { align: "center", size: 11, color: pal.slate }
    );
    pg.pill(
      tripped ? pg.L("TRIPPED (<59.1)", "DISPARO (<59.1)") : pg.L("BOUNDED SAFE", "ACOTADA"),
      px + pw / 2,
      py + 134,
      {
        align: "center",
        fill: tripped ? pal.minium : pal.verdigris,
        stroke: tripped ? pal.minium : pal.verdigris,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// E.13: Subsurface CO2 Injection & Fault Slip (Mohr Circle)
// =========================================================================
function e13(pg) {
  let dpInj = 4.5; // MPa (0..22)

  function stats() {
    // Matches solvers.mjs E.13 parameters
    const sigmaV = 50.0;
    const sigmaH = 0.72 * sigmaV; // 36.0
    const p0 = 20.0;
    const pTotal = p0 + dpInj;
    const sig1Eff = sigmaV - pTotal;
    const sig3Eff = sigmaH - pTotal;
    const betaRad = (30 * Math.PI) / 180;
    const sigN = 0.5 * (sigmaV + sigmaH) - 0.5 * (sigmaV - sigmaH) * Math.cos(2 * betaRad);
    const tau = 0.5 * (sigmaV - sigmaH) * Math.sin(2 * betaRad); // ~6.06 MPa
    const sigNEff = sigN - pTotal;
    const dpCrit = sigN - tau / 0.6 - p0; // ~9.40 MPa
    const slip = sigNEff * 0.6 <= tau;
    const tensile = sig3Eff <= 0;
    return { sig1Eff, sig3Eff, sigNEff, tau, dpCrit, slip, tensile };
  }

  function syncInsight() {
    const st = stats();
    if (st.tensile) {
      pg.setInsight(
        `Tensile hydraulic breach at +${dpInj.toFixed(1)} MPa! Fluid pressure exceeds minimum rock stress, pulling open fractures.`,
        `¡Fractura hidráulica a +${dpInj.toFixed(1)} MPa! La presión del fluido supera el esfuerzo mínimo de la roca.`
      );
    } else if (st.slip) {
      pg.setInsight(
        `Fault slip threshold crossed (+${dpInj.toFixed(1)} MPa ≥ ${st.dpCrit.toFixed(1)} MPa)! Pushing pore pressure slid the Mohr circle left onto the red slip line.`,
        `¡Umbral de deslizamiento superado (+${dpInj.toFixed(1)} ≥ ${st.dpCrit.toFixed(1)} MPa)! El círculo de Mohr tocó la línea roja de falla.`
      );
    } else {
      const margin = st.dpCrit - dpInj;
      pg.setInsight(
        `Safe injection margin (+${margin.toFixed(1)} MPa remaining). Watch the Mohr circle slide left toward the red fault-slip line as pressure rises.`,
        `Margen seguro de inyección (+${margin.toFixed(1)} MPa libres). Observa cómo el círculo de Mohr se acerca hacia la izquierda al subir la presión.`
      );
    }
  }

  pg.addRange({
    labelEn: "Injection Pressure Δp",
    labelEs: "Presión de Inyección Δp",
    min: 0,
    max: 18,
    step: 0.5,
    value: dpInj,
    formatValue: (v) => `${v.toFixed(1)} MPa`,
    onInput: (v) => {
      dpInj = v;
      syncInsight();
    },
  });

  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const st = stats();

    pg.clear();

    // Left: Underground reservoir & angled fault (x: 34..352)
    drawPanel(pg, 34, 34, 318, 336, pg.L("SUBSURFACE CAPROCK & FAULT", "ROCA SELLO Y FALLA SUBTERRÁNEA"));

    const gx = 48;
    const gw = 290;
    // Caprock band
    pg.roundRect(gx, 96, gw, 44, 4, pal.deep, pal.ruleStrong, 1.2);
    pg.text(pg.L("IMPERMEABLE CAPROCK", "ROCA SELLO IMPERMEABLE"), gx + gw / 2, 118, {
      align: "center",
      baseline: "middle",
      size: 10,
      weight: "700",
      color: pal.slate,
    });

    // Porous reservoir
    withAlpha(c2d, 0.16, () => {
      c2d.fillStyle = pal.sienna;
      c2d.fillRect(gx, 144, gw, 168);
    });

    // CO2 injection plume expanding with pressure
    const wellX = gx + 92;
    pg.line(wellX, 68, wellX, 240, pal.ink, 4);
    const plumeR = 16 + dpInj * 4.2;
    withAlpha(c2d, 0.35, () => {
      pg.circle(wellX, 224, plumeR, pal.prussian, pal.prussian, 1.5);
    });
    pg.text("CO2", wellX, 226, { align: "center", baseline: "middle", size: 12, weight: "700", color: pal.prussian });

    // Angled 30-deg fault line
    const fCol = st.slip ? pal.minium : pal.ink;
    const shift = st.slip ? 7 : 0;
    pg.line(gx + 218, 92, gx + 148, 318, fCol, st.slip ? 4 : 2.5);
    if (st.slip) {
      pg.arrow(gx + 195, 195, gx + 178, 232, pal.minium, 2.5, 8);
      pg.circle(gx + 186 - shift, 204, 18, null, pal.minium, 1.8);
      pg.circle(gx + 186 - shift, 204, 30, null, pal.minium, 1.2);
    }
    pg.text(pg.L("ANCIENT FAULT (30°)", "FALLA ANTIGUA (30°)"), gx + 206, 336, {
      align: "center",
      size: 10,
      weight: "700",
      color: fCol,
    });

    // Right: Live Mohr Circle & Coulomb Slip Line (x: 370..726)
    drawPanel(pg, 370, 34, 356, 336, pg.L("MOHR-COULOMB STRESS CIRCLE", "CÍRCULO DE MOHR-COULOMB"));

    const ox = 414;
    const oy = 310;
    const scaleX = 8.4; // MPa -> px
    const scaleY = 12.0;

    // Axes
    pg.arrow(ox - 16, oy, 704, oy, pal.ink, 1.8, 7);
    pg.arrow(ox, oy + 18, ox, 86, pal.ink, 1.8, 7);
    pg.text("σ' (MPa)", 698, oy + 16, { align: "right", size: 10, font: "mono", color: pal.slate });
    pg.text("τ (MPa)", ox + 8, 94, { size: 10, font: "mono", color: pal.slate });

    // Failure envelope τ = 0.60 * σ'
    const envMaxS = 32;
    pg.line(ox, oy, ox + envMaxS * scaleX, oy - 0.6 * envMaxS * scaleY, pal.minium, 2.5);
    pg.text(pg.L("SLIP LIMIT (μ = 0.60)", "LÍMITE FALLA (μ = 0.60)"), ox + 175, oy - 0.6 * 22 * scaleY - 10, {
      size: 10,
      weight: "700",
      color: pal.minium,
    });

    // Mohr circle
    const centerS = 0.5 * (st.sig1Eff + st.sig3Eff);
    const radS = 0.5 * (st.sig1Eff - st.sig3Eff); // 7 MPa
    const cx = ox + centerS * scaleX;
    const rx = radS * scaleX;
    const ry = radS * scaleY;

    c2d.save();
    c2d.strokeStyle = st.slip ? pal.minium : pal.prussian;
    c2d.lineWidth = 2.8;
    withAlpha(c2d, 0.16, () => {
      c2d.fillStyle = st.slip ? pal.minium : pal.prussian;
      c2d.beginPath();
      c2d.ellipse(cx, oy, rx, ry, 0, Math.PI, 0);
      c2d.closePath();
      c2d.fill();
    });
    c2d.beginPath();
    c2d.ellipse(cx, oy, rx, ry, 0, Math.PI, 0);
    c2d.stroke();
    c2d.restore();

    // Fault state point (σ'_n, τ)
    const fx = ox + st.sigNEff * scaleX;
    const fy = oy - st.tau * scaleY;
    pg.circle(fx, fy, 6.5, st.slip ? pal.minium : pal.verdigris, pal.card, 2);

    pg.pill(
      st.slip ? pg.L("SLIP THRESHOLD CROSSED!", "¡FALLA REACTIVADA!") : pg.L(`SAFE MARGIN: ${(st.dpCrit - dpInj).toFixed(1)} MPa`, `MARGEN SEGURO: ${(st.dpCrit - dpInj).toFixed(1)} MPa`),
      548,
      344,
      {
        align: "center",
        fill: st.slip ? pal.minium : pal.verdigris,
        stroke: st.slip ? pal.minium : pal.verdigris,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// E.14: Rainfall Hillside Landslide
// =========================================================================
function e14(pg) {
  let weather = "damp"; // "dry" | "damp" | "monsoon"
  let slideOffset = 0;

  // Closed-form E.14 model presets matching verify_e14_unsaturated_suction.py (z = 2.0 m):
  // dry: clean sand (psi = 40.0 kPa, beta = 36.0 deg, alpha_vG = 0.145, n = 2.68, gamma = 18.0, c' = 0.0, phi' = 32.0 deg) -> S_e = 0.052, sigma^s = -2.08 kPa, FS = 0.936
  // damp: silty loam (psi = 24.0 kPa, beta = 34.0 deg, alpha_vG = 0.02, n = 1.60, gamma = 19.0, c' = 2.0, phi' = 28.0 deg) -> S_e = 0.904, sigma^s = -21.69 kPa, FS = 1.557
  // monsoon: silty loam storm wetting (psi = 2.0 kPa, beta = 34.0 deg, same silty-loam parameters) -> S_e = 0.998, sigma^s = -2.00 kPa, FS = 0.962
  function evalPreset(cfg) {
    const m = 1.0 - 1.0 / cfg.n;
    const se = cfg.psi <= 0.0 ? 1.0 : Math.pow(1.0 + Math.pow(cfg.alpha * cfg.psi, cfg.n), -m);
    const sigmaS = cfg.psi <= 0.0 ? 0.0 : -se * cfg.psi;
    const bRad = (cfg.beta * Math.PI) / 180.0;
    const pRad = (cfg.phi * Math.PI) / 180.0;
    const denom = cfg.gamma * 2.0 * Math.sin(bRad) * Math.cos(bRad);
    const fs = Math.tan(pRad) / Math.tan(bRad) + (cfg.c - sigmaS * Math.tan(pRad)) / denom;
    return {
      ...cfg,
      se,
      sigmaS,
      sigmaText: Math.abs(sigmaS) < 0.005 ? "0.00" : sigmaS.toFixed(2).replace("-", "−"),
      fs,
    };
  }

  const PRESETS = {
    dry: evalPreset({ psi: 40.0, beta: 36.0, alpha: 0.145, n: 2.68, gamma: 18.0, c: 0.0, phi: 32.0, labelEn: "DRY RAVELING", labelEs: "DESGRANADO" }),
    damp: evalPreset({ psi: 24.0, beta: 34.0, alpha: 0.02, n: 1.60, gamma: 19.0, c: 2.0, phi: 28.0, labelEn: "CAPILLARY HOLD", labelEs: "SUCCIÓN CAPILAR" }),
    monsoon: evalPreset({ psi: 2.0, beta: 34.0, alpha: 0.02, n: 1.60, gamma: 19.0, c: 2.0, phi: 28.0, labelEn: "SLOPE SLIP", labelEs: "DESLIZAMIENTO" }),
  };

  function stats() {
    return PRESETS[weather];
  }

  function syncInsight() {
    const st = stats();
    if (weather === "dry") {
      pg.setInsight(
        `Dry clean sand (ψ = ${st.psi.toFixed(1)} kPa at 36°): water bridges snap (S_e = ${st.se.toFixed(3)}, σ^s = ${st.sigmaText} kPa), leaving model FS = ${st.fs.toFixed(3)} (< 1.0).`,
        `Arena limpia seca (ψ = ${st.psi.toFixed(1)} kPa a 36°): los puentes se rompen (S_e = ${st.se.toFixed(3)}, σ^s = ${st.sigmaText} kPa) y el FS del modelo cae a ${st.fs.toFixed(3)} (< 1.0).`
      );
    } else if (weather === "damp") {
      pg.setInsight(
        `Damp silty loam (ψ = ${st.psi.toFixed(1)} kPa at 34°): concave menisci hold S_e = ${st.se.toFixed(3)} and σ^s = ${st.sigmaText} kPa, giving model FS = ${st.fs.toFixed(3)} (explanatory, not for design).`,
        `Franco limoso húmedo (ψ = ${st.psi.toFixed(1)} kPa a 34°): los meniscos sostienen S_e = ${st.se.toFixed(3)} y σ^s = ${st.sigmaText} kPa, con FS = ${st.fs.toFixed(3)} (modelo explicativo).`
      );
    } else {
      pg.setInsight(
        `Storm wetting in silty loam (ψ = ${st.psi.toFixed(1)} kPa at 34°): σ^s weakens to ${st.sigmaText} kPa and model FS drops to ${st.fs.toFixed(3)} (< 1.0) while pores remain unsaturated.`,
        `Humedecimiento por lluvia en franco limoso (ψ = ${st.psi.toFixed(1)} kPa a 34°): σ^s baja a ${st.sigmaText} kPa y el FS cae a ${st.fs.toFixed(3)} (< 1.0) aún sin saturarse.`
      );
    }
  }

  pg.addToggleGroup({
    value: weather,
    options: [
      { id: "dry", labelEn: "Dry Sand", labelEs: "Arena Seca" },
      { id: "damp", labelEn: "Gentle Damp", labelEs: "Humedad Suave" },
      { id: "monsoon", labelEn: "Monsoon Rain", labelEs: "Lluvia Monzónica" },
    ],
    onChange: (v) => {
      weather = v;
      slideOffset = v === "monsoon" && pg.reducedMotion() ? 22 : 0;
      syncInsight();
    },
  });

  syncInsight();

  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const st = stats();

    if (dt > 0) {
      if (weather === "monsoon") slideOffset = Math.min(28, slideOffset + dt * 16);
      else slideOffset = Math.max(0, slideOffset - dt * 28);
    }

    pg.clear();
    pg.text(
      pg.L("UNSATURATED HILLSIDE · CAPILLARY SUCTION vs SATURATION", "LADERA NO SATURADA · SUCCIÓN CAPILAR vs SATURACIÓN"),
      40,
      28,
      { size: 11, weight: "700", color: pal.slate }
    );

    // Rain streaks
    if (weather === "monsoon") {
      for (let i = 0; i < 18; i++) {
        const rx = 52 + ((i * 27) % 420);
        const ry = 44 + (((elapsed * 160 + i * 31) % 240));
        pg.line(rx, ry, rx - 6, ry + 16, pal.prussian, 1.8);
      }
    } else if (weather === "damp") {
      for (let i = 0; i < 6; i++) {
        const rx = 74 + i * 68;
        const ry = 54 + (((elapsed * 45 + i * 37) % 130));
        pg.circle(rx, ry, 2.5, pal.prussian);
      }
    }

    // Hillside polygon
    c2d.save();
    c2d.fillStyle = pal.deep;
    c2d.strokeStyle = pal.ink;
    c2d.lineWidth = 2;
    c2d.beginPath();
    c2d.moveTo(42, 108);
    c2d.lineTo(156, 108);
    c2d.lineTo(430, 322);
    c2d.lineTo(486, 322);
    c2d.lineTo(486, 356);
    c2d.lineTo(42, 356);
    c2d.closePath();
    c2d.fill();
    c2d.stroke();
    c2d.restore();

    // Water saturation shading inside hillside
    if (weather === "monsoon") {
      withAlpha(c2d, 0.3, () => {
        c2d.fillStyle = pal.prussian;
        c2d.beginPath();
        c2d.moveTo(42, 146);
        c2d.lineTo(175, 146);
        c2d.lineTo(430, 322);
        c2d.lineTo(486, 322);
        c2d.lineTo(486, 356);
        c2d.lineTo(42, 356);
        c2d.closePath();
        c2d.fill();
      });
    }

    // Sliding wedge block
    const sx = slideOffset * 0.85;
    const sy = slideOffset * 0.65;
    c2d.save();
    c2d.translate(sx, sy);
    c2d.fillStyle = weather === "monsoon" ? pal.minium : weather === "damp" ? pal.verdigris : pal.sienna;
    withAlpha(c2d, 0.25, () => {
      c2d.beginPath();
      c2d.moveTo(156, 108);
      c2d.lineTo(395, 294);
      c2d.quadraticCurveTo(232, 275, 156, 108);
      c2d.fill();
    });
    c2d.restore();

    // Failure arc line
    c2d.save();
    c2d.strokeStyle = st.fs < 1 ? pal.minium : pal.verdigris;
    c2d.lineWidth = 2.6;
    c2d.setLineDash([6, 4]);
    c2d.beginPath();
    c2d.moveTo(156, 108);
    c2d.quadraticCurveTo(232, 275, 395, 294);
    c2d.stroke();
    c2d.restore();

    // Right top: Grain Zoom Lens (x: 512..726, y: 42..216)
    drawPanel(pg, 512, 42, 214, 174, pg.L("GRAIN ZOOM (PORES)", "LUPA DE GRANOS (POROS)"));
    const gx0 = 619;
    const gy0 = 134;
    if (weather === "monsoon") {
      pg.circle(gx0, gy0, 56, pal.prussian);
    } else if (weather === "damp") {
      // Meniscus water bridges between 3 sand grains
      pg.roundRect(gx0 - 30, gy0 - 10, 60, 20, 6, pal.prussian);
      pg.roundRect(gx0 - 10, gy0 - 38, 20, 48, 6, pal.prussian);
    }
    const grains = [
      [gx0 - 30, gy0 + 14],
      [gx0 + 30, gy0 + 14],
      [gx0, gy0 - 32],
    ];
    grains.forEach(([x, y]) => {
      pg.circle(x, y, 20, pal.sienna, pal.ink, 1.6);
    });
    if (weather === "damp") {
      pg.arrow(gx0 - 30, gy0 + 14, gx0 - 12, gy0 + 4, pal.card, 2, 6);
      pg.arrow(gx0 + 30, gy0 + 14, gx0 + 12, gy0 + 4, pal.card, 2, 6);
    }

    // Right bottom: Stability FS panel (y: 226..370)
    drawPanel(pg, 512, 226, 214, 144, pg.L("SLOPE STABILITY (MODEL)", "ESTABILIDAD (MODELO)"));
    pg.text(`FS = ${st.fs.toFixed(3)}`, 619, 286, {
      readout: true,
      align: "center",
      size: 24,
      weight: "700",
      font: "mono",
      color: st.fs >= 1 ? pal.verdigris : pal.minium,
    });
    pg.text(pg.L(`ψ = ${st.psi.toFixed(0)} kPa · σ^s = ${st.sigmaText} kPa`, `ψ = ${st.psi.toFixed(0)} kPa · σ^s = ${st.sigmaText} kPa`), 619, 308, {
      readout: true,
      align: "center",
      size: 10.5,
      font: "mono",
      color: pal.slate,
    });
    pg.pill(pg.L(st.labelEn, st.labelEs), 619, 342, {
      align: "center",
      fill: st.fs >= 1 ? pal.verdigris : pal.minium,
      stroke: st.fs >= 1 ? pal.verdigris : pal.minium,
      color: pal.card,
    });
  });
}

// =========================================================================
// E.15: Bažant Concrete Size-Effect Snap Test
// =========================================================================
function e15(pg) {
  let stress = 1.45; // MPa (0.5..4.2)
  let autoLoad = false;

  // Exact Bazant Type II Size-Effect Law matching solvers.mjs (B*f'_t = 4.20, D_0 = 220 mm)
  const BEAMS = [
    { key: "small", en: "Small", es: "Chica", dMm: 60, wPx: 86, hPx: 32, cx: 122 },
    { key: "medium", en: "Medium", es: "Mediana", dMm: 240, wPx: 146, hPx: 58, cx: 294 },
    { key: "giant", en: "Giant", es: "Gigante", dMm: 1200, wPx: 224, hPx: 94, cx: 550 },
  ].map((b) => ({
    ...b,
    failMpa: 4.2 / Math.sqrt(1 + b.dMm / 220), // Small: 3.73, Medium: 2.91, Giant: 1.65 MPa
  }));

  function syncInsight() {
    const snapped = BEAMS.filter((b) => stress >= b.failMpa).map((b) => b.en);
    const snappedEs = BEAMS.filter((b) => stress >= b.failMpa).map((b) => b.es);
    if (snapped.length === 0) {
      pg.setInsight(
        `At ${stress.toFixed(2)} MPa, all three beams carry the load. Push past 1.65 MPa to see the Giant beam snap first!`,
        `A ${stress.toFixed(2)} MPa, las tres vigas resisten. Sube de 1.65 MPa para ver fracturarse primero a la viga Gigante.`
      );
    } else if (snapped.length === 1) {
      pg.setInsight(
        `At ${stress.toFixed(2)} MPa, the Giant beam snapped (1.65 MPa limit) while Medium (2.91 MPa) and Small (3.73 MPa) still hold — its fracture zone is tiny relative to its bulk!`,
        `A ${stress.toFixed(2)} MPa, la viga Gigante falló (límite 1.65 MPa) mientras la Mediana (2.91 MPa) y la Chica (3.73 MPa) siguen enteras.`
      );
    } else {
      pg.setInsight(
        `At ${stress.toFixed(2)} MPa: ${snapped.join(" & ")} snapped! Same concrete mix, yet nominal failure stress drops sharply as size D grows.`,
        `A ${stress.toFixed(2)} MPa: ${snappedEs.join(" y ")} fallaron. Mismo concreto, pero la resistencia nominal cae conforme crece el tamaño D.`
      );
    }
  }

  const loadSlider = pg.addRange({
    labelEn: "Nominal Stress σN",
    labelEs: "Esfuerzo Nominal σN",
    min: 0.5,
    max: 4.2,
    step: 0.05,
    value: stress,
    formatValue: (v) => `${v.toFixed(2)} MPa`,
    onInput: (v) => {
      autoLoad = false;
      stress = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Load All Three Beams",
    labelEs: "Cargar las Tres Vigas",
    accent: true,
    onClick: () => {
      if (pg.reducedMotion()) {
        stress = stress >= 3.2 ? 1.2 : stress < 1.8 ? 2.15 : 3.25;
        loadSlider.setValue(stress);
      } else {
        stress = 0.6;
        loadSlider.setValue(stress);
        autoLoad = true;
      }
      syncInsight();
    },
  });

  syncInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    const c2d = pg.c2d;

    if (autoLoad && dt > 0) {
      stress = Math.min(4.0, stress + dt * 0.72);
      loadSlider.setValue(stress);
      syncInsight();
      if (stress >= 4.0) autoLoad = false;
    }

    pg.clear();
    pg.text(
      pg.L("SAME CONCRETE MIX · CONSTANT FRACTURE PROCESS ZONE (FPZ)", "MISMO CONCRETO · ZONA DE FRACTURA (FPZ) DE TAMAÑO FIJO"),
      pg.W / 2,
      28,
      { align: "center", size: 11, weight: "700", color: pal.slate }
    );

    const baseLineY = 278;

    BEAMS.forEach((b) => {
      const broken = stress >= b.failMpa;
      const ratio = clamp(stress / b.failMpa, 0, 1);
      const topY = baseLineY - b.hPx;

      // Hydraulic ram arrow above beam
      pg.arrow(b.cx, topY - 44, b.cx, topY - 4, broken ? pal.minium : pal.prussian, 3, 9);
      pg.text(`${stress.toFixed(1)} MPa`, b.cx, topY - 52, {
        align: "center",
        size: 11,
        font: "mono",
        color: broken ? pal.minium : pal.ink,
      });

      // Supports
      const sSpan = b.wPx * 0.42;
      pg.circle(b.cx - sSpan, baseLineY + 7, 5, pal.deep, pal.ink, 1.5);
      pg.circle(b.cx + sSpan, baseLineY + 7, 5, pal.deep, pal.ink, 1.5);

      if (!broken) {
        pg.roundRect(b.cx - b.wPx / 2, topY, b.wPx, b.hPx, 4, pal.deep, pal.ink, 2);
        // Bottom starter notch
        pg.line(b.cx, baseLineY, b.cx, baseLineY - Math.min(12, b.hPx * 0.25), pal.ink, 2.5);
        // Constant physical FPZ glow (16px fixed radius across all 3 sizes!)
        withAlpha(c2d, 0.35 + 0.5 * ratio, () => {
          pg.circle(b.cx, baseLineY - Math.min(14, b.hPx * 0.28), 16, pal.sienna);
        });
      } else {
        // Snapped halves tilting inward
        [-1, 1].forEach((side) => {
          c2d.save();
          c2d.translate(b.cx + side * (b.wPx * 0.26), baseLineY - b.hPx / 2 + 5);
          c2d.rotate(-side * 0.14);
          pg.roundRect(-b.wPx * 0.24, -b.hPx / 2, b.wPx * 0.48, b.hPx, 3, pal.deep, pal.minium, 2);
          c2d.restore();
        });
      }

      pg.text(`${pg.L(b.en, b.es)} (${b.dMm} mm)`, b.cx, baseLineY + 34, {
        align: "center",
        size: 12,
        weight: "700",
        color: pal.ink,
      });
      pg.pill(
        broken
          ? pg.L(`SNAPPED @ ${b.failMpa.toFixed(2)}`, `ROTA @ ${b.failMpa.toFixed(2)}`)
          : pg.L(`LIMIT ${b.failMpa.toFixed(2)} MPa`, `LÍMITE ${b.failMpa.toFixed(2)} MPa`),
        b.cx,
        baseLineY + 62,
        {
          readout: [b.en, b.es],
          align: "center",
          fill: broken ? pal.minium : pal.verdigris,
          stroke: broken ? pal.minium : pal.verdigris,
          color: pal.card,
        }
      );
    });

    pg.text(
      pg.L("Orange halo = fixed micro-crack process zone (FPZ)", "Halo naranja = zona microfisurada de tamaño físico fijo"),
      pg.W / 2,
      384,
      { align: "center", size: 11, color: pal.sienna }
    );
  });
}

// =========================================================================
// E.16: Bridge Pier Flood Scour
// =========================================================================
function e16(pg) {
  let shape = "round"; // "round" | "square"
  let velocity = 1.4; // m/s (0.4..2.8)
  let flowClock = 0;

  function stats() {
    const vc = 0.85; // threshold motion velocity
    const shapeMult = shape === "round" ? 1.0 : 1.32;
    const active = velocity > vc;
    const scourM = active ? clamp(shapeMult * 1.45 * Math.pow(velocity - vc, 0.72), 0.1, 2.75) : 0.08;
    const undermined = scourM >= 2.05;
    return { vc, shapeMult, active, scourM, undermined };
  }

  function syncInsight() {
    const st = stats();
    if (!st.active) {
      pg.setInsight(
        `Gentle river (${velocity.toFixed(1)} m/s < 0.85 m/s threshold): sand stays put beneath the ${shape === "round" ? "round" : "square"} bridge pier.`,
        `Corriente suave (${velocity.toFixed(1)} m/s < 0.85 m/s): la arena permanece quieta bajo la pila ${shape === "round" ? "redonda" : "cuadrada"}.`
      );
    } else if (st.undermined) {
      pg.setInsight(
        `Warning! At ${velocity.toFixed(1)} m/s, horseshoe vortices scoop a ${st.scourM.toFixed(2)} m scour pit right down to the footing! ${shape === "square" ? "Switching to a Round Pier cuts vortex scour sharply." : ""}`,
        `¡Alerta! A ${velocity.toFixed(1)} m/s, los vórtices de herradura excavan ${st.scourM.toFixed(2)} m hasta descalzar la zapata. ${shape === "square" ? "Una pila redonda reduce la socavación." : ""}`
      );
    } else {
      pg.setInsight(
        `Flood scour depth ${st.scourM.toFixed(2)} m around ${shape === "round" ? "Round Pier (streamlined nose)" : "Square Pier (blunt corners shed stronger vortices)"}.`,
        `Socavación de ${st.scourM.toFixed(2)} m alrededor de la pila ${shape === "round" ? "redonda (flujo suave)" : "cuadrada (esquinas generan vórtices intensos)"}.`
      );
    }
  }

  pg.addToggleGroup({
    value: shape,
    options: [
      { id: "round", labelEn: "Round Pier", labelEs: "Pila Redonda" },
      { id: "square", labelEn: "Square Pier", labelEs: "Pila Cuadrada" },
    ],
    onChange: (v) => {
      shape = v;
      syncInsight();
    },
  });

  pg.addRange({
    labelEn: "River Velocity",
    labelEs: "Velocidad del Río",
    min: 0.4,
    max: 2.8,
    step: 0.1,
    value: velocity,
    formatValue: (v) => `${v.toFixed(1)} m/s`,
    onInput: (v) => {
      velocity = v;
      syncInsight();
    },
  });

  syncInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const st = stats();
    if (dt > 0) flowClock += dt * velocity * 28;
    else if (pg.reducedMotion()) flowClock = 12;

    pg.clear();

    // Top Plan View Strip (y: 36..126)
    drawPanel(pg, 38, 36, 514, 92, pg.L("PLAN VIEW · RIVER STREAMLINES", "VISTA EN PLANTA · LÍNEAS DE FLUJO"));
    const pcx = 265;
    const pcy = 92;
    for (let i = -2; i <= 2; i++) {
      const sy = pcy + i * 11;
      c2d.save();
      c2d.strokeStyle = shape === "square" && Math.abs(i) <= 1 ? pal.minium : pal.prussian;
      c2d.lineWidth = 1.6;
      c2d.beginPath();
      for (let x = 52; x <= 536; x += 8) {
        const dx = x - pcx;
        let dy = 0;
        if (Math.abs(dx) < 70) {
          const bell = Math.exp(-(dx * dx) / 900);
          dy = (i === 0 ? 1 : Math.sign(i)) * bell * (shape === "square" ? 22 : 14);
        } else if (dx > 0 && shape === "square" && Math.abs(i) <= 1) {
          dy = Math.sin(dx * 0.09 - flowClock * 0.1) * 7;
        }
        if (x === 52) c2d.moveTo(x, sy + dy);
        else c2d.lineTo(x, sy + dy);
      }
      c2d.stroke();
      c2d.restore();
    }
    if (shape === "round") {
      pg.circle(pcx, pcy, 15, pal.deep, pal.ink, 2);
    } else {
      pg.roundRect(pcx - 15, pcy - 15, 30, 30, 2, pal.deep, pal.ink, 2);
    }

    // Side Elevation Cutaway (y: 142..366)
    const cx = 265;
    const waterTopY = 178;
    const sandTopY = 268;
    const footingTopY = 316;
    const pitPx = st.scourM * 25;

    // River water body
    withAlpha(c2d, 0.18, () => {
      c2d.fillStyle = pal.prussian;
      c2d.fillRect(38, waterTopY, 514, sandTopY + pitPx - waterTopY + 12);
    });
    // Animated water surface ripples
    c2d.save();
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 2.5;
    c2d.beginPath();
    for (let x = 38; x <= 552; x += 10) {
      const y = waterTopY + Math.sin(x * 0.05 - flowClock * 0.15) * 3.5;
      if (x === 38) c2d.moveTo(x, y);
      else c2d.lineTo(x, y);
    }
    c2d.stroke();
    c2d.restore();

    // Sand riverbed with horseshoe scour pit carved around pier
    c2d.save();
    c2d.fillStyle = pal.sienna;
    withAlpha(c2d, 0.32, () => {
      c2d.beginPath();
      c2d.moveTo(38, sandTopY);
      c2d.lineTo(cx - 88, sandTopY);
      c2d.quadraticCurveTo(cx - 24, sandTopY + pitPx * 1.25, cx, sandTopY + pitPx);
      c2d.quadraticCurveTo(cx + 38, sandTopY + pitPx * 1.15, cx + 116, sandTopY);
      c2d.lineTo(552, sandTopY);
      c2d.lineTo(552, 366);
      c2d.lineTo(38, 366);
      c2d.closePath();
      c2d.fill();
    });
    c2d.strokeStyle = pal.sienna;
    c2d.lineWidth = 2.5;
    c2d.beginPath();
    c2d.moveTo(38, sandTopY);
    c2d.lineTo(cx - 88, sandTopY);
    c2d.quadraticCurveTo(cx - 24, sandTopY + pitPx * 1.25, cx, sandTopY + pitPx);
    c2d.quadraticCurveTo(cx + 38, sandTopY + pitPx * 1.15, cx + 116, sandTopY);
    c2d.lineTo(552, sandTopY);
    c2d.stroke();
    c2d.restore();

    // Pier column + buried concrete footing
    const pierW = shape === "round" ? 36 : 42;
    pg.roundRect(cx - pierW / 2, 152, pierW, footingTopY - 152, 4, pal.card, pal.ink, 2);
    pg.roundRect(cx - 46, footingTopY, 92, 22, 4, pal.deep, st.undermined ? pal.minium : pal.ink, 2);
    // Bridge deck beam at top
    pg.roundRect(54, 140, 482, 16, 4, pal.deep, pal.ink, 2);

    // Horseshoe vortex swirls at upstream nose
    if (st.active) {
      const vx = cx - pierW / 2 - 16;
      const vy = sandTopY + pitPx * 0.55;
      const rV = 10 + (flowClock % 10) * 0.5;
      pg.circle(vx, vy, rV, null, pal.minium, 2);
      pg.arrow(vx - 12, vy - 18, vx + 4, vy - 2, pal.minium, 2, 6);
    }

    // Flowing water arrows
    pg.arrow(56, 222, 128, 222, pal.prussian, 2.5, 8);
    pg.text(`${velocity.toFixed(1)} m/s`, 92, 210, { align: "center", size: 11, font: "mono", color: pal.prussian });

    // Right readout panel
    const px = 568;
    const py = 36;
    const pw = 160;
    const ph = 330;
    drawPanel(pg, px, py, pw, ph, pg.L("SCOUR DEPTH", "SOCAVACIÓN"));

    pg.text(`${st.scourM.toFixed(2)} m`, px + pw / 2, py + 76, {
      align: "center",
      size: 24,
      weight: "700",
      font: "mono",
      color: st.undermined ? pal.minium : pal.prussian,
    });
    pg.text(pg.L("PIT DEPTH", "PROFUNDIDAD"), px + pw / 2, py + 98, { align: "center", size: 10, color: pal.slate });

    pg.text(pg.L(`Shape factor: ${st.shapeMult.toFixed(2)}×`, `Factor forma: ${st.shapeMult.toFixed(2)}×`), px + 14, py + 150, {
      readout: true,
      size: 11,
      font: "mono",
      color: pal.graphite,
    });
    pg.text(pg.L(`Footing depth: 2.05 m`, `Cimiento a: 2.05 m`), px + 14, py + 174, {
      size: 11,
      font: "mono",
      color: pal.slate,
    });

    pg.pill(
      st.undermined ? pg.L("UNDERMINED!", "¡SOCAVADA!") : st.active ? pg.L("SCOURING", "EXCAVANDO") : pg.L("BED INTACT", "LECHO FIRME"),
      px + pw / 2,
      py + 280,
      {
        align: "center",
        fill: st.undermined ? pal.minium : st.active ? pal.sienna : pal.verdigris,
        stroke: st.undermined ? pal.minium : st.active ? pal.sienna : pal.verdigris,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// E.17: 50-Year Marine Concrete Salt Ingress
// =========================================================================
function e17(pg) {
  let mix = "standard"; // "standard" | "dense"
  let year = 25; // 0..50 yr

  const T0 = 28 / 365.25;
  const C0 = 0.05;
  const CS = 0.80;
  const CREF = 0.40;
  const REBAR_MM = 50;

  function mixParams() {
    // Standard OPC vs Dense Pozzolan concrete (age-factor m slows diffusion dramatically over decades)
    return mix === "standard"
      ? { d0: 420, m: 0.12, en: "Standard Concrete", es: "Concreto Estándar" }
      : { d0: 240, m: 0.48, en: "Dense Pozzolan Mix", es: "Mezcla Puzolánica Densa" };
  }

  function tauAt(yr) {
    if (yr <= 0) return 0.01;
    const mp = mixParams();
    const tAge = T0 + yr;
    return ((mp.d0 * Math.pow(T0, mp.m)) / (1 - mp.m)) * (Math.pow(tAge, 1 - mp.m) - Math.pow(T0, 1 - mp.m));
  }

  function concAt(xMm, tau) {
    return C0 + (CS - C0) * erfcPos(xMm / (2 * Math.sqrt(Math.max(0.01, tau))));
  }

  function syncInsight() {
    const tau = tauAt(year);
    const cRebar = concAt(REBAR_MM, tau);
    const rusted = cRebar >= CREF;
    if (rusted) {
      pg.setInsight(
        `Year ${year} (${mixParams().en}): chloride at the 50 mm steel rebar hit ${cRebar.toFixed(2)}% (≥ 0.40% corrosion threshold) — rust begins expanding inside the seawall!`,
        `Año ${year} (${mixParams().es}): la sal llegó al acero (50 mm) con ${cRebar.toFixed(2)}% (≥ 0.40%), iniciando la corrosión.`
      );
    } else {
      pg.setInsight(
        `Year ${year} (${mixParams().en}): salt at the 50 mm steel rebar is ${cRebar.toFixed(2)}% — still below the 0.40% corrosion limit! ${mix === "dense" ? "Pozzolans keep sealing pores over time." : "Drag toward Year 50 to see salt reach steel."}`,
        `Año ${year} (${mixParams().es}): la sal en el acero está en ${cRebar.toFixed(2)}% (bajo el límite de 0.40%). ${mix === "dense" ? "Las puzolanas densifican los poros con los años." : "Avanza hacia el Año 50 para ver llegar la sal."}`
      );
    }
  }

  pg.addToggleGroup({
    value: mix,
    options: [
      { id: "standard", labelEn: "Standard Concrete", labelEs: "Concreto Estándar" },
      { id: "dense", labelEn: "Dense Pozzolan Mix", labelEs: "Mezcla Puzolánica Densa" },
    ],
    onChange: (v) => {
      mix = v;
      syncInsight();
    },
  });

  pg.addRange({
    labelEn: "Exposure Age",
    labelEs: "Edad de Exposición",
    min: 0,
    max: 50,
    step: 1,
    value: year,
    formatValue: (v, es) => (es ? `Año ${v}` : `Year ${v}`),
    onInput: (v) => {
      year = v;
      syncInsight();
    },
  });

  syncInsight();

  pg.startLoop((_dt, elapsed) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const tau = tauAt(year);
    const cRebar = concAt(REBAR_MM, tau);
    const rusted = cRebar >= CREF;

    pg.clear();
    pg.text(
      pg.L("SEAWALL CROSS-SECTION · CHLORIDE DIFFUSION TOWARD STEEL REBAR", "CORTE DE MURO MARINO · DIFUSIÓN DE CLORUROS HACIA EL ACERO"),
      40,
      28,
      { size: 11, weight: "700", color: pal.slate }
    );

    const seaX = 40;
    const wallX = 148;
    const wallW = 368; // maps 0..100 mm depth
    const wallY = 54;
    const wallH = 192;

    // Seawater waves on left
    c2d.save();
    c2d.fillStyle = pal.prussian;
    withAlpha(c2d, 0.25, () => {
      c2d.beginPath();
      c2d.moveTo(seaX, wallY + wallH);
      c2d.lineTo(seaX, wallY + 26);
      for (let x = seaX; x <= wallX; x += 12) {
        const wy = wallY + 24 + Math.sin(x * 0.08 - (pg.reducedMotion() ? 0 : elapsed * 3)) * 5;
        c2d.lineTo(x, wy);
      }
      c2d.lineTo(wallX, wallY + wallH);
      c2d.closePath();
      c2d.fill();
    });
    c2d.restore();
    pg.text(pg.L("OCEAN", "OCÉANO"), seaX + 54, wallY + 116, {
      align: "center",
      size: 12,
      weight: "700",
      color: pal.prussian,
    });

    // Concrete seawall block
    pg.roundRect(wallX, wallY, wallW, wallH, 4, pal.deep, pal.ruleStrong, 1.8);

    // Salt ion dots diffusing according to C(x, tau)
    const cols = 20;
    const rows = 9;
    for (let ix = 0; ix < cols; ix++) {
      const depthMm = ((ix + 0.5) / cols) * 100;
      const cVal = concAt(depthMm, tau);
      const prob = clamp((cVal - C0) / (CS - C0), 0, 1);
      const px = wallX + (depthMm / 100) * wallW;
      for (let iy = 0; iy < rows; iy++) {
        const hash = ((ix * 73 + iy * 37) % 100) / 100;
        if (hash < prob * 0.92) {
          const py = wallY + 14 + iy * 20 + ((ix % 2) * 5 - 2);
          pg.circle(px, py, 3.2, cVal >= CREF ? pal.minium : pal.prussian);
        }
      }
    }

    // Steel rebar bars at 50 mm cover depth
    const rebarX = wallX + (REBAR_MM / 100) * wallW;
    if (rusted) {
      withAlpha(c2d, 0.35, () => {
        pg.roundRect(rebarX - 18, wallY + 6, 36, wallH - 12, 10, pal.minium);
      });
    }
    pg.roundRect(rebarX - 8, wallY + 8, 16, wallH - 16, 6, rusted ? pal.minium : pal.slate, pal.ink, 1.8);
    pg.text(pg.L("STEEL REBAR (50 mm)", "ACERO (50 mm)"), rebarX, wallY - 10, {
      align: "center",
      size: 10,
      weight: "700",
      color: rusted ? pal.minium : pal.ink,
    });

    // Bottom chloride depth profile curve (y: 262..372)
    const gx = 148;
    const gy = 262;
    const gw = 368;
    const gh = 108;
    drawPanel(pg, gx, gy, gw, gh, pg.L("SALT PROFILE C(x) · 0.40% CORROSION LINE", "PERFIL DE SAL C(x) · LÍMITE 0.40%"));

    const mapCy = (cPct) => gy + gh - 12 - (clamp(cPct, 0, 0.85) / 0.85) * (gh - 42);
    const yCrit = mapCy(CREF);
    pg.line(gx + 10, yCrit, gx + gw - 10, yCrit, pal.minium, 1.5, [5, 4]);
    pg.line(rebarX, gy + 30, rebarX, gy + gh - 10, pal.ruleStrong, 1.2, [4, 4]);

    c2d.save();
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 2.6;
    c2d.beginPath();
    for (let i = 0; i <= 25; i++) {
      const dMm = i * 4;
      const x = gx + (dMm / 100) * gw;
      const y = mapCy(concAt(dMm, tau));
      if (i === 0) c2d.moveTo(x, y);
      else c2d.lineTo(x, y);
    }
    c2d.stroke();
    c2d.restore();
    pg.circle(rebarX, mapCy(cRebar), 5, rusted ? pal.minium : pal.verdigris, pal.card, 1.8);

    // Right status panel
    const px = 534;
    const py = 54;
    const pw = 194;
    const ph = 316;
    drawPanel(pg, px, py, pw, ph, pg.L("REBAR EXPOSURE", "EXPOSICIÓN ACERO"));

    pg.text(pg.L(`Year ${year} / 50`, `Año ${year} / 50`), px + pw / 2, py + 62, {
      align: "center",
      size: 16,
      weight: "700",
      font: "mono",
      color: pal.ink,
    });

    pg.text(`${cRebar.toFixed(2)}%`, px + pw / 2, py + 124, {
      align: "center",
      size: 28,
      weight: "700",
      font: "mono",
      color: rusted ? pal.minium : pal.verdigris,
    });
    pg.text(pg.L("SALT AT REBAR (50 mm)", "SAL EN ACERO (50 mm)"), px + pw / 2, py + 146, {
      align: "center",
      size: 10,
      color: pal.slate,
    });

    pg.text(pg.L("Threshold: 0.40%", "Umbral: 0.40%"), px + pw / 2, py + 186, {
      align: "center",
      size: 11,
      font: "mono",
      color: pal.minium,
    });

    pg.pill(
      rusted ? pg.L("CORROSION ALERT", "ALERTA CORROSIÓN") : pg.L("STEEL PROTECTED", "ACERO PROTEGIDO"),
      px + pw / 2,
      py + 266,
      {
        align: "center",
        fill: rusted ? pal.minium : pal.verdigris,
        stroke: rusted ? pal.minium : pal.verdigris,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// E.18: Stretch the radiator; the water cools and the electricity falls toward a fixed floor
// =========================================================================
/** Electricity for 10 units of heat (room 20 °C, air 5 °C) with the losses still present: "water" (45 °C), "machine" (half of ideal), "gaps" (2 K and 6 K). */
export function heatPumpUnits(present) {
  const hot = (present.includes("water") ? 45 : 20) + 273.15 + (present.includes("gaps") ? 2 : 0);
  const cold = 278.15 - (present.includes("gaps") ? 6 : 0);
  return (10 * (hot - cold)) / hot / (present.includes("machine") ? 0.5 : 1);
}

function e18(pg) {
  const OUTDOOR = 5;
  const ROOM = 20;
  let size = 1;
  let machine = "typical"; // "typical" | "perfect"

  // Same steady heat from a radiator `s` times larger, starting from 45 °C water (1.3-power radiator rule).
  const waterAt = (s) => ROOM + 25 * Math.pow(s, -1 / 1.3);
  const unitsAt = (s, kind = machine) => {
    const tw = waterAt(s);
    return (10 * (tw - OUTDOOR + 8)) / (tw + 275.15) / (kind === "typical" ? 0.5 : 1);
  };
  const FLOOR = (10 * (ROOM - OUTDOOR)) / (ROOM + 273.15);

  function syncInsight() {
    const w = unitsAt(size);
    const saved = unitsAt(1) - w;
    if (size === 1) {
      pg.setInsight(
        `This radiator needs 45 °C water, and the pump uses ${w.toFixed(2)} units of electricity for 10 units of heat. Now make the radiator bigger.`,
        `Este radiador necesita agua a 45 °C y la bomba usa ${w.toFixed(2)} unidades de electricidad por 10 de calor. Ahora agranda el radiador.`
      );
    } else if (machine === "typical") {
      pg.setInsight(
        `At ${size}× the size, ${waterAt(size).toFixed(0)} °C water gives the same heat and saves ${saved.toFixed(2)} units. The floor has not moved. Would this radiator save as much on a perfect machine?`,
        `Con ${size}× el tamaño, agua a ${waterAt(size).toFixed(0)} °C da el mismo calor y ahorra ${saved.toFixed(2)} unidades. El piso no se movió. ¿Ahorraría lo mismo con una máquina perfecta?`
      );
    } else {
      pg.setInsight(
        `On a perfect machine the same radiator saves only ${saved.toFixed(2)} units, half of the ${(2 * saved).toFixed(2)} it saves on a typical one. What a fix is worth depends on what you fixed before.`,
        `Con una máquina perfecta el mismo radiador ahorra solo ${saved.toFixed(2)} unidades, la mitad de las ${(2 * saved).toFixed(2)} que ahorra con una típica. Lo que vale un arreglo depende de lo que arreglaste antes.`
      );
    }
  }

  const machineToggle = pg.addToggleGroup({
    value: machine,
    options: [
      { id: "typical", labelEn: "Typical Machine", labelEs: "Máquina Típica" },
      { id: "perfect", labelEn: "Perfect Machine (Imaginary)", labelEs: "Máquina Perfecta (Imaginaria)" },
    ],
    onChange: (v) => {
      machine = v;
      ordering = false;
      syncInsight();
    },
  });
  const sizeRange = pg.addRange({
    labelEn: "Radiator Size",
    labelEs: "Tamaño del Radiador",
    min: 1,
    max: 8,
    step: 0.5,
    value: size,
    formatValue: (v) => `${v}×`,
    onInput: (v) => {
      size = Number(v);
      ordering = false;
      syncInsight();
    },
  });

  // Second view: remove the three losses in any order and see what each fix saves.
  const LOSSES = {
    water: ["Water", "Agua", "Fix the Water", "Arregla el Agua"],
    machine: ["Machine", "Máquina", "Fix the Machine", "Arregla la Máquina"],
    gaps: ["Gaps", "Saltos", "Fix the Gaps", "Arregla los Saltos"],
  };
  const steps = (list) => list.map((id, i) => {
    const left = Object.keys(LOSSES).filter((k) => !list.slice(0, i).includes(k));
    const from = heatPumpUnits(left);
    const to = heatPumpUnits(left.filter((k) => k !== id));
    return { id, from, to, saved: from - to };
  });
  let ordering = false;
  let order = [];
  let lastOrder = null;

  function syncOrder() {
    const done = steps(order);
    const now = done[done.length - 1];
    const [en, es] = now ? LOSSES[now.id] : ["", ""];
    if (!now) {
      pg.setInsight("Three losses are waiting. Which one would you fix first?", "Hay tres pérdidas esperando. ¿Cuál arreglarías primero?");
    } else if (order.length < 3) {
      pg.setInsight(
        `${en}: fixing it here saves ${now.saved.toFixed(2)} units and leaves ${now.to.toFixed(2)}. Pick the next one.`,
        `${es}: arreglar esto aquí ahorra ${now.saved.toFixed(2)} unidades y deja ${now.to.toFixed(2)}. Elige la siguiente.`
      );
    } else {
      const saved = (list, id) => steps(list).find((s) => s.id === id).saved.toFixed(2);
      if (lastOrder && lastOrder.join() !== order.join()) {
        pg.setInsight(
          `Both orders end at the floor, 0.51. The credit moved: water saved ${saved(order, "water")} this time and ${saved(lastOrder, "water")} last time; the machine, ${saved(order, "machine")} and ${saved(lastOrder, "machine")}.`,
          `Los dos órdenes terminan en el piso, 0.51. Cambió el mérito: el agua ahorró ${saved(order, "water")} esta vez y ${saved(lastOrder, "water")} la anterior; la máquina, ${saved(order, "machine")} y ${saved(lastOrder, "machine")}.`
        );
      } else {
        pg.setInsight(
          `All three are fixed and you are at the floor, 0.51. Water saved ${saved(order, "water")} and the machine ${saved(order, "machine")}. Now try another order.`,
          `Las tres ya están arregladas y llegaste al piso, 0.51. El agua ahorró ${saved(order, "water")} y la máquina ${saved(order, "machine")}. Ahora prueba otro orden.`
        );
      }
    }
    pg.requestDraw();
  }
  /** Repair orders start from a typical machine and the ordinary radiator, so the other two controls go back there. */
  function startOrdering() {
    ordering = true;
    size = 1;
    sizeRange.setValue(1);
    machine = "typical";
    machineToggle.setValue("typical");
  }
  function restart() {
    if (order.length === 3) lastOrder = order;
    order = [];
  }
  Object.keys(LOSSES).forEach((id) => pg.addButton({
    labelEn: LOSSES[id][2],
    labelEs: LOSSES[id][3],
    onClick: () => {
      startOrdering();
      if (order.length === 3) restart();
      if (!order.includes(id)) order = [...order, id];
      syncOrder();
    },
  }));
  pg.addButton({
    labelEn: "Start Over",
    labelEs: "Empezar de Nuevo",
    onClick: () => {
      startOrdering();
      restart();
      syncOrder();
    },
  });
  pg.addButton({
    labelEn: "Show the Radiator",
    labelEs: "Ver el Radiador",
    onClick: () => {
      ordering = false;
      syncInsight();
    },
  });
  syncInsight();

  /** One order as a staircase down to the floor: solid is what is left, outlined is what the fix saved. */
  function drawStairs(list, x0, title) {
    const pal = pg.pal;
    const base = 338;
    const scale = 78;
    const y = (v) => base - v * scale;
    pg.text(title, x0, 38, { size: 17, weight: "700", color: pal.ink });
    const bar = (i, left, label, saved) => {
      const x = x0 + i * 82;
      pg.roundRect(x, y(left), 58, left * scale, 3, pal.prussian);
      if (saved) {
        pg.roundRect(x, y(left + saved), 58, saved * scale, 3, null, pal.verdigris, 2);
        pg.text(`−${saved.toFixed(2)}`, x + 29, y(left + saved) - 8, { align: "center", size: 17, weight: "700", font: "mono", color: pal.verdigris });
      } else {
        pg.text(left.toFixed(2), x + 29, y(left) - 8, { align: "center", size: 17, weight: "700", font: "mono", color: pal.ink });
      }
      pg.text(label, x + 29, base + 22, { align: "center", size: 15, color: pal.ink });
    };
    bar(0, heatPumpUnits(Object.keys(LOSSES)), pg.L("Today", "Hoy"), 0);
    steps(list).forEach((s, i) => bar(i + 1, s.to, pg.L(LOSSES[s.id][0], LOSSES[s.id][1]), s.saved));
    pg.line(x0 - 8, y(FLOOR), x0 + 314, y(FLOOR), pal.sienna, 2.4, [5, 4]);
  }

  let shownSize = size;
  let shownUnits = unitsAt(size);
  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const still = pg.reducedMotion();
    const ease = still ? 1 : clamp((dt || 0.016) * 9, 0, 1);
    shownSize = lerp(shownSize, size, ease);
    shownUnits = lerp(shownUnits, unitsAt(size), ease);
    const water = waterAt(shownSize);
    const warmth = clamp((water - ROOM) / 25, 0, 1);
    pg.clear();
    if (ordering) {
      pg.setReadout(steps(order).map((s) => [`${LOSSES[s.id][0]} saved`, `${LOSSES[s.id][1]}: ahorro`, s.saved.toFixed(2), "good"]));
      drawStairs(order, 30, pg.L("This order", "Este orden"));
      if (lastOrder) drawStairs(lastOrder, 420, pg.L("Your last order", "Tu orden anterior"));
      else pg.text(pg.L("Your next try will show up here", "Tu siguiente intento saldrá aquí"), 560, 200, { align: "center", size: 15, color: pal.slate });
      pg.text(pg.L("Dashed line: the least physics allows, 0.51", "Línea punteada: lo mínimo que permite la física, 0.51"), 30, 388, { size: 14, color: pal.slate });
      return;
    }
    pg.setReadout([
      ["Electricity used", "Electricidad usada", shownUnits.toFixed(2), ""],
      ["Least physics allows", "Mínimo que permite la física", "0.51", "good"],
      ["Water", "Agua", `${water.toFixed(0)} °C`, ""],
    ]);

    // Outdoors: the machine and the air it draws on
    pg.text(pg.L("OUTDOORS 5 °C", "AFUERA 5 °C"), 98, 44, { align: "center", size: 12, weight: "700", color: pal.prussian });
    pg.roundRect(48, 150, 100, 92, 8, pal.card, pal.ruleStrong, 1.8);
    pg.circle(98, 196, 33, pal.deep, pal.slate, 1.4);
    const spin = still ? 0.4 : elapsed * (1.2 + shownUnits);
    for (let i = 0; i < 3; i += 1) {
      const a = spin + (i * Math.PI * 2) / 3;
      pg.line(98, 196, 98 + Math.cos(a) * 27, 196 + Math.sin(a) * 27, pal.slate, 5);
    }
    pg.text(pg.L("HEAT PUMP", "BOMBA DE CALOR"), 98, 262, { align: "center", size: 10.5, weight: "700", color: pal.slate });

    // The room
    pg.roundRect(188, 62, 348, 258, 6, pal.deep, pal.ruleStrong, 2);
    pg.text(pg.L("ROOM STAYS AT 20 °C", "EL CUARTO SIGUE A 20 °C"), 362, 44, { align: "center", size: 12, weight: "700", color: pal.ink });

    // Pipe carrying warm water, with moving dots
    pg.line(148, 228, 204, 228, pal.ruleStrong, 9);
    pg.line(148, 228, 204, 228, pal.prussian, 5);
    withAlpha(c2d, 0.25 + 0.75 * warmth, () => pg.line(148, 228, 204, 228, pal.minium, 5));

    // Radiator grows with size
    const rw = 38 + ((shownSize - 1) / 7) * 278;
    const rx = 204;
    const ry = 216;
    const rh = 84;
    pg.roundRect(rx, ry, rw, rh, 5, pal.card, pal.ruleStrong, 1.6);
    withAlpha(c2d, 0.16 + 0.7 * warmth, () => pg.roundRect(rx, ry, rw, rh, 5, pal.minium));
    for (let x = rx + 9; x < rx + rw - 4; x += 10) pg.line(x, ry + 7, x, ry + rh - 7, pal.card, 2);

    // Warm air: the same total heat, spread thinner over a wider radiator
    const plumes = Math.max(2, Math.round(rw / 26));
    withAlpha(c2d, 0.22 + 0.5 * warmth, () => {
      for (let i = 0; i < plumes; i += 1) {
        const x0 = rx + ((i + 0.5) / plumes) * rw;
        c2d.strokeStyle = pal.sienna;
        c2d.lineWidth = 2;
        c2d.beginPath();
        for (let k = 0; k <= 12; k += 1) {
          const y = ry - 10 - k * 6;
          const x = x0 + Math.sin(k * 0.8 - (still ? 0 : elapsed * 2.2) + i) * 4;
          if (k === 0) c2d.moveTo(x, y);
          else c2d.lineTo(x, y);
        }
        c2d.stroke();
      }
    });
    pg.text(pg.L(`Water ${water.toFixed(0)} °C`, `Agua a ${water.toFixed(0)} °C`), 362, 100, {
      align: "center", size: 21, weight: "700", font: "mono", color: pal.ink,
    });
    pg.text(pg.L("same heat every time: 10 units", "siempre el mismo calor: 10 unidades"), 362, 346, { align: "center", size: 11.5, color: pal.slate });

    // Electricity meter
    drawPanel(pg, 560, 54, 168, 304, pg.L("ELECTRICITY USED", "ELECTRICIDAD USADA"));
    const base = 340;
    const scale = 62;
    const barH = shownUnits * scale;
    pg.roundRect(590, base - 3.1 * scale, 44, 3.1 * scale, 4, pal.deep, pal.rule, 1);
    pg.roundRect(590, base - barH, 44, barH, 4, pal.prussian);
    const yFloor = base - FLOOR * scale;
    pg.line(578, yFloor, 718, yFloor, pal.verdigris, 2.4, [4, 4]);
    pg.text(pg.L("floor 0.51", "piso 0.51"), 644, yFloor - 8, { size: 11, weight: "700", color: pal.verdigris });
    pg.text(shownUnits.toFixed(2), 612, 118, { align: "center", size: 24, weight: "700", font: "mono", color: pal.ink });
    pg.text(pg.L("units", "unidades"), 646, 117, { size: 11.5, color: pal.slate });
  });
}

export const PLAYGROUNDS = {
  e01, e02, e03, e04, e05, e06, e07, e08, e09, e10,
  e11, e12, e13, e14, e15, e16, e17, e18,
};
