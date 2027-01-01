/**
 * @module playgrounds-architecture
 * Phenomenon-first interactive playgrounds for Architecture Folios A.01–A.18 (Law 24).
 * Pure HTML5 Canvas 2D + DOM button/range helpers via playground-host.mjs.
 * Zero HTML string injection, zero inline style mutations, strict CSP & Trusted Types safe.
 */

function clamp(val, lo, hi) {
  return Math.max(lo, Math.min(hi, val));
}

function lerp(a, b, t) {
  return a + (b - a) * t;
}

function distPtSeg(px, py, x1, y1, x2, y2) {
  const dx = x2 - x1;
  const dy = y2 - y1;
  const len2 = dx * dx + dy * dy;
  if (len2 <= 1e-6) return Math.hypot(px - x1, py - y1);
  const t = clamp(((px - x1) * dx + (py - y1) * dy) / len2, 0, 1);
  return Math.hypot(px - (x1 + t * dx), py - (y1 + t * dy));
}

function pointInPoly(px, py, poly) {
  let inside = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const xi = poly[i][0];
    const yi = poly[i][1];
    const xj = poly[j][0];
    const yj = poly[j][1];
    const intersect = yi > py !== yj > py && px < ((xj - xi) * (py - yi)) / (yj - yi + 1e-9) + xi;
    if (intersect) inside = !inside;
  }
  return inside;
}

function fillPoly(c2d, pts, fill, stroke = null, lw = 1.5) {
  if (!pts.length) return;
  c2d.save();
  c2d.beginPath();
  c2d.moveTo(pts[0][0], pts[0][1]);
  for (let i = 1; i < pts.length; i++) c2d.lineTo(pts[i][0], pts[i][1]);
  c2d.closePath();
  if (fill) {
    c2d.fillStyle = fill;
    c2d.fill();
  }
  if (stroke) {
    c2d.strokeStyle = stroke;
    c2d.lineWidth = lw;
    c2d.stroke();
  }
  c2d.restore();
}

function hexToRgb(hex) {
  const clean = hex.replace("#", "");
  return [
    parseInt(clean.slice(0, 2), 16),
    parseInt(clean.slice(2, 4), 16),
    parseInt(clean.slice(4, 6), 16),
  ];
}

function rgba(rgb, a) {
  return `rgba(${Math.round(rgb[0])}, ${Math.round(rgb[1])}, ${Math.round(rgb[2])}, ${clamp(a, 0, 1).toFixed(3)})`;
}

// =========================================================================
// A.01: Interactive Mortarless Stone Arch & Thrust Line
// =========================================================================
function a01(pg) {
  if (!pg.canvas.hasAttribute("tabindex")) pg.canvas.setAttribute("tabindex", "0");

  let loadU = -0.34;
  let loadWeight = 1.25;
  let dragging = false;

  const cx = 380;
  const thetaMax = (64 * Math.PI) / 180;
  const rIn = 266;
  const rOut = 320;
  const rMid = (rIn + rOut) * 0.5;
  const halfThick = (rOut - rIn) * 0.5;
  const kernHalf = halfThick / 3;
  const yCenter = 434;
  const halfSpan = rMid * Math.sin(thetaMax);
  const numBlocks = 15;

  function archPt(theta, r) {
    return { x: cx + r * Math.sin(theta), y: yCenter - r * Math.cos(theta) };
  }

  function solveThrust() {
    const samples = 61;
    const xs = [];
    const ms = [];
    for (let i = 0; i < samples; i++) {
      const u = -1 + (2 * i) / (samples - 1);
      const tri = u <= loadU
        ? ((1 - loadU) * (1 + u)) / 2
        : ((1 + loadU) * (1 - u)) / 2;
      const mSelf = 0.5 * (1 - u * u) + (3.0 * (1 - u * u * u * u)) / 12;
      const mLoad = loadWeight * 1.65 * tri;
      xs.push(u);
      ms.push(mSelf + mLoad);
    }

    const rSpring = rMid;
    const ySpring = yCenter - rSpring * Math.cos(thetaMax);

    let best = null;
    for (let hIdx = 0; hIdx <= 90; hIdx++) {
      const H = 0.35 + (hIdx / 90) * 6.0;
      for (let eIdx = -4; eIdx <= 4; eIdx++) {
        const yEndShift = (eIdx / 4) * (halfThick * 0.48);
        for (let tIdx = -4; tIdx <= 4; tIdx++) {
          const tilt = (tIdx / 4) * (halfThick * 0.48);
          let maxErr = 0;
          let sumErr2 = 0;
          const pts = [];
          for (let i = 0; i < samples; i++) {
            const u = xs[i];
            const px = cx + u * halfSpan;
            const py = ySpring + yEndShift + tilt * u - (ms[i] * 219) / H;
            const r = Math.hypot(px - cx, yCenter - py);
            const err = r - rMid;
            const absNorm = Math.abs(err) / halfThick;
            if (absNorm > maxErr) maxErr = absNorm;
            sumErr2 += absNorm * absNorm;
            pts.push({ x: px, y: py, u, r, err });
          }
          const score = maxErr * 10 + sumErr2 / samples;
          if (!best || score < best.score) {
            best = { score, H, maxNorm: maxErr, pts };
          }
        }
      }
    }
    return best;
  }

  const posSlider = pg.addRange({
    labelEn: "Load Position",
    labelEs: "Posición de Carga",
    min: -0.82,
    max: 0.82,
    step: 0.02,
    value: loadU,
    formatValue: (v) => `${Math.round(v * 100)}%`,
    onInput: (v) => {
      loadU = v;
      syncInsight();
    },
  });

  const weightSlider = pg.addRange({
    labelEn: "Load Weight",
    labelEs: "Peso de Carga",
    min: 0.2,
    max: 2.0,
    step: 0.05,
    value: loadWeight,
    formatValue: (v) => `${v.toFixed(2)}×`,
    onInput: (v) => {
      loadWeight = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Center Load",
    labelEs: "Centrar Carga",
    onClick: () => {
      loadU = 0;
      posSlider.setValue(0);
      syncInsight();
    },
  });

  function syncInsight() {
    const sol = solveThrust();
    const kernRatio = sol.maxNorm * 3;
    if (kernRatio <= 1.0) {
      pg.setInsight(
        "The orange thrust line stays inside the middle-third kern — every dry stone joint stays compressed.",
        "La línea de empuje naranja permanece dentro del tercio central: todas las juntas de piedra trabajan a compresión."
      );
    } else if (sol.maxNorm < 0.88) {
      pg.setInsight(
        "Thrust exited the middle third! Tension tries to open joints on the opposite face.",
        "¡El empuje salió del tercio central! La tensión comienza a abrir las juntas en la cara opuesta."
      );
    } else {
      pg.setInsight(
        "Hinge cracks open! Without mortar, alternating hinges form where the thrust line hits the stone boundary.",
        "¡Se abren grietas de articulación! Sin mortero, surgen bisagras alternadas donde el empuje toca el borde."
      );
    }
  }
  syncInsight();

  function setLoadFromX(x) {
    loadU = clamp((x - cx) / halfSpan, -0.82, 0.82);
    posSlider.setValue(loadU);
    syncInsight();
  }

  pg.onPointer({
    down: (pt) => {
      dragging = true;
      setLoadFromX(pt.x);
    },
    move: (pt, active) => {
      if (active && dragging) setLoadFromX(pt.x);
    },
    up: () => {
      dragging = false;
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") {
      loadU = clamp(loadU - 0.05, -0.82, 0.82);
      posSlider.setValue(loadU);
      syncInsight();
      return true;
    }
    if (ev.key === "ArrowRight") {
      loadU = clamp(loadU + 0.05, -0.82, 0.82);
      posSlider.setValue(loadU);
      syncInsight();
      return true;
    }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    const sol = solveThrust();
    const outsideKern = sol.maxNorm > 1 / 3;
    const hinged = sol.maxNorm >= 0.88;

    pg.text(
      pg.L(
        "DRAG WEIGHT OR USE ARROW KEYS · KEEP THRUST INSIDE THE MIDDLE THIRD",
        "ARRASTRA LA CARGA O USA FLECHAS · MANTÉN EL EMPUJE EN EL TERCIO CENTRAL"
      ),
      pg.W / 2,
      26,
      { align: "center", size: 11, color: pal.slate }
    );

    // Stone abutments
    const leftSpringIn = archPt(-thetaMax, rIn);
    const leftSpringOut = archPt(-thetaMax, rOut);
    const rightSpringIn = archPt(thetaMax, rIn);
    const rightSpringOut = archPt(thetaMax, rOut);
    pg.roundRect(42, leftSpringOut.y - 6, leftSpringIn.x - 42, 344 - leftSpringOut.y + 6, 4, pal.deep, pal.ruleStrong, 1.5);
    pg.roundRect(rightSpringIn.x, rightSpringOut.y - 6, pg.W - 42 - rightSpringIn.x, 344 - rightSpringOut.y + 6, 4, pal.deep, pal.ruleStrong, 1.5);
    pg.line(34, 344, pg.W - 34, 344, pal.ruleStrong, 2);

    // Draw voussoir blocks
    for (let i = 0; i < numBlocks; i++) {
      const t0 = -thetaMax + (2 * thetaMax * i) / numBlocks;
      const t1 = -thetaMax + (2 * thetaMax * (i + 1)) / numBlocks;
      const p1 = archPt(t0, rIn);
      const p2 = archPt(t0, rOut);
      const p3 = archPt(t1, rOut);
      const p4 = archPt(t1, rIn);
      const isKey = i === Math.floor(numBlocks / 2);
      const stoneFill = isKey ? pal.mortar : i % 2 === 0 ? pal.card : pal.deep;
      fillPoly(c2d, [p1, p2, p3, p4], stoneFill, pal.ruleStrong, 1.4);
    }

    // Middle-third kern band
    c2d.save();
    c2d.beginPath();
    c2d.arc(cx, yCenter, rMid + kernHalf, -Math.PI / 2 - thetaMax, -Math.PI / 2 + thetaMax);
    c2d.arc(cx, yCenter, rMid - kernHalf, -Math.PI / 2 + thetaMax, -Math.PI / 2 - thetaMax, true);
    c2d.closePath();
    c2d.fillStyle = pal.dark ? "rgba(99, 230, 190, 0.14)" : "rgba(24, 92, 75, 0.12)";
    c2d.fill();
    c2d.setLineDash([4, 4]);
    c2d.strokeStyle = pal.verdigris;
    c2d.lineWidth = 1.2;
    c2d.stroke();
    c2d.restore();

    // Glowing hinge cracks at joints where thrust approaches/exits stone face
    for (let j = 1; j < numBlocks; j++) {
      const tj = -thetaMax + (2 * thetaMax * j) / numBlocks;
      const xj = cx + rMid * Math.sin(tj);
      let nearest = sol.pts[0];
      let bestDx = 9999;
      for (const p of sol.pts) {
        const dx = Math.abs(p.x - xj);
        if (dx < bestDx) {
          bestDx = dx;
          nearest = p;
        }
      }
      const normE = Math.abs(nearest.err) / halfThick;
      if (normE > 0.72) {
        const crackSide = nearest.err > 0 ? rIn : rOut;
        const innerPt = archPt(tj, crackSide);
        const midPt = archPt(tj, lerp(crackSide, rMid, clamp((normE - 0.65) * 1.4, 0.25, 0.78)));
        c2d.save();
        c2d.shadowColor = pal.minium;
        c2d.shadowBlur = 10;
        c2d.strokeStyle = pal.minium;
        c2d.lineWidth = 3.2;
        c2d.beginPath();
        c2d.moveTo(innerPt.x, innerPt.y);
        c2d.lineTo(midPt.x, midPt.y);
        c2d.stroke();
        c2d.restore();
        pg.circle(innerPt.x, innerPt.y, 4.5, pal.minium, pal.card, 1.5);
      }
    }

    // Live thrust line curve
    c2d.save();
    c2d.beginPath();
    sol.pts.forEach((p, idx) => {
      if (idx === 0) c2d.moveTo(p.x, p.y);
      else c2d.lineTo(p.x, p.y);
    });
    c2d.strokeStyle = hinged ? pal.minium : outsideKern ? pal.sienna : "#f97316";
    c2d.lineWidth = 3.2;
    c2d.stroke();
    c2d.restore();

    // Abutment thrust arrows
    const firstP = sol.pts[0];
    const lastP = sol.pts[sol.pts.length - 1];
    pg.arrow(firstP.x + 10, firstP.y - 4, firstP.x - 38, firstP.y + 18, pal.sienna, 2.4, 8);
    pg.arrow(lastP.x - 10, lastP.y - 4, lastP.x + 38, lastP.y + 18, pal.sienna, 2.4, 8);

    // Movable heavy load block sitting atop extrados
    const loadTheta = Math.asin(loadU * Math.sin(thetaMax));
    const topPos = archPt(loadTheta, rOut);
    const boxW = 36 + loadWeight * 16;
    const boxH = 24 + loadWeight * 12;
    const boxY = topPos.y - boxH - 10;
    pg.arrow(topPos.x, boxY + boxH, topPos.x, topPos.y - 1, pal.minium, 2.6, 8);
    pg.roundRect(topPos.x - boxW / 2, boxY, boxW, boxH, 6, pal.minium, pal.ink, 1.6);
    pg.text(`${loadWeight.toFixed(1)}×`, topPos.x, boxY + boxH / 2 + 1, {
      align: "center",
      baseline: "middle",
      size: 11,
      color: pal.card,
    });
    pg.text("◄ ►", topPos.x, boxY - 9, { align: "center", size: 10, color: pal.slate });

    // Status pill & horizontal thrust readout
    const statusStr = hinged
      ? pg.L("OUTSIDE ARCH · HINGE CRACKS OPEN", "FUERA DEL ARCO · GRIETAS DE ARTICULACIÓN")
      : outsideKern
        ? pg.L("OUTSIDE MIDDLE THIRD · JOINT TENSION", "FUERA DEL TERCIO CENTRAL · TENSIÓN")
        : pg.L("INSIDE MIDDLE THIRD · PURE COMPRESSION", "DENTRO DEL TERCIO CENTRAL · COMPRESIÓN PURA");
    pg.pill(statusStr, pg.W / 2, 372, {
      align: "center",
      fill: hinged ? pal.minium : outsideKern ? pal.sienna : pal.verdigris,
      stroke: hinged ? pal.minium : outsideKern ? pal.sienna : pal.verdigris,
      color: pal.card,
    });
    pg.text(`H ≈ ${(sol.H * 42).toFixed(0)} kN`, 66, 375, { readout: ["Side thrust H", "Empuje lateral H"], size: 11, font: "mono", color: pal.slate });
  });
}

// =========================================================================
// A.02: Woven Reciprocal Timber Gridshell (Nexorade)
// =========================================================================
function a02(pg) {
  if (!pg.canvas.hasAttribute("tabindex")) pg.canvas.setAttribute("tabindex", "0");
  const N = 8;
  const totalBeams = 2 * N;
  const cx = 250;
  const cy = 204;
  const rOuter = 166;
  const rMid = 96;
  const rInner = 46;

  // 16 beams: 0..7 outer ring, 8..15 inner ring
  let overlap = 0.30;
  const removed = new Array(totalBeams).fill(false);

  const overlapSlider = pg.addRange({
    labelEn: "Overlap Ratio λ",
    labelEs: "Traslape λ",
    min: 0.15,
    max: 0.45,
    step: 0.01,
    value: overlap,
    formatValue: (v) => v.toFixed(2),
    onInput: (v) => {
      overlap = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Restore All Beams",
    labelEs: "Restaurar Vigas",
    onClick: () => {
      removed.fill(false);
      overlap = 0.30;
      overlapSlider.setValue(overlap);
      syncInsight();
    },
  });

  function buildBeams() {
    const beams = [];
    const swirlOuter = 0.56 + overlap * 0.42;
    const swirlInner = 0.64 + overlap * 0.45;
    for (let i = 0; i < N; i++) {
      const a0 = (i * Math.PI * 2) / N;
      const x0 = cx + rOuter * Math.cos(a0);
      const y0 = cy + rOuter * Math.sin(a0);
      const a1 = a0 + swirlOuter;
      const x1 = cx + (rMid - overlap * 26) * Math.cos(a1);
      const y1 = cy + (rMid - overlap * 26) * Math.sin(a1);
      beams.push({ id: i, ring: 0, x0, y0, x1, y1, support: i });
    }
    for (let i = 0; i < N; i++) {
      const ob = beams[i];
      const tJoin = 0.55 - overlap * 0.35;
      const x0 = lerp(ob.x0, ob.x1, tJoin);
      const y0 = lerp(ob.y0, ob.y1, tJoin);
      const aBase = Math.atan2(y0 - cy, x0 - cx);
      const a2 = aBase + swirlInner;
      const x1 = cx + (rInner - overlap * 28) * Math.cos(a2);
      const y1 = cy + (rInner - overlap * 28) * Math.sin(a2);
      beams.push({ id: N + i, ring: 1, x0, y0, x1, y1, parentOuter: i });
    }
    return beams;
  }

  function solveLoads() {
    const load = new Array(16).fill(0);
    const active = removed.map((r) => !r);
    const unsupported = new Array(16).fill(false);

    // Base self + roof tributary load
    for (let i = 0; i < 16; i++) {
      if (active[i]) load[i] = i < 8 ? 1.0 : 0.85;
    }

    // Redistribute load from missing beams onto surviving adjacent members
    for (let i = 0; i < 16; i++) {
      if (active[i]) continue;
      if (i < 8) {
        const prev = (i + 7) % 8;
        const next = (i + 1) % 8;
        if (active[prev]) {
          load[prev] += 0.52;
          unsupported[prev] = true;
        }
        if (active[next]) load[next] += 0.52;
        if (active[8 + i]) unsupported[8 + i] = true;
      } else {
        const k = i - 8;
        const prev = 8 + ((k + 7) % 8);
        const next = 8 + ((k + 1) % 8);
        if (active[prev]) load[prev] += 0.48;
        if (active[next]) load[next] += 0.48;
      }
    }

    // Reciprocal notch shear & bending amplification via overlap lever arm
    const leverFactor = (overlap * (1 - overlap)) / 0.21;
    for (let step = 0; step < 6; step++) {
      for (let i = 0; i < 8; i++) {
        if (!active[i]) continue;
        const innerChild = 8 + i;
        const outerNbr = (i + 1) % 8;
        if (active[innerChild]) {
          load[i] += 0.08 * load[innerChild];
        }
        if (!active[outerNbr]) {
          load[i] += 0.14;
        }
      }
      for (let i = 8; i < 16; i++) {
        if (!active[i]) continue;
        const k = i - 8;
        const nextInner = 8 + ((k + 1) % 8);
        if (!active[nextInner]) {
          load[i] += 0.12;
        }
      }
    }

    const util = load.map((v, i) => {
      if (!active[i]) return 0;
      const base = v * (0.26 + 0.22 * leverFactor);
      return unsupported[i] ? Math.max(1.25, base * 1.45) : base;
    });
    return { util, unsupported };
  }

  function syncInsight() {
    const removedCount = removed.filter(Boolean).length;
    const { util } = solveLoads();
    const maxU = Math.max(0, ...util);
    if (removedCount === totalBeams) {
      pg.setInsight(
        "All 16 beams removed: no reciprocal ring remains to carry roof load.",
        "Las 16 vigas retiradas: no queda anillo recíproco para sostener el techo."
      );
    } else if (removedCount === 0) {
      pg.setInsight(
        `All 16 timber sticks lock around an open oculus — overlap λ = ${overlap.toFixed(2)} controls lever-arm bending.`,
        `Las 16 vigas de madera se traban formando un óculo sin columna central — el traslape λ = ${overlap.toFixed(2)} controla la flexión.`
      );
    } else if (maxU > 1.05) {
      pg.setInsight(
        `${removedCount} beam(s) removed: neighboring timbers carry heavy redistributed load (red = high stress / lost support).`,
        `${removedCount} viga(s) retirada(s): las vigas vecinas absorben la carga extra (rojo = sobrecarga o pérdida de apoyo).`
      );
    } else {
      pg.setInsight(
        `${removedCount} beam(s) removed: adjacent reciprocal neighbors share the redistributed roof load.`,
        `${removedCount} viga(s) retirada(s): las vigas recíprocas vecinas reparten la carga del techo.`
      );
    }
  }
  syncInsight();

  let cursorBeam = 0;

  pg.onPointer({
    click: (pt) => {
      const beams = buildBeams();
      let bestId = -1;
      let bestDist = 15;
      for (const b of beams) {
        const d = distPtSeg(pt.x, pt.y, b.x0, b.y0, b.x1, b.y1);
        if (d < bestDist) {
          bestDist = d;
          bestId = b.id;
        }
      }
      if (bestId >= 0) {
        cursorBeam = bestId;
        removed[bestId] = !removed[bestId];
        syncInsight();
      }
    },
  });

  function announceFocusedBeam() {
    const ringEn = cursorBeam < N ? "outer ring" : "inner ring";
    const ringEs = cursorBeam < N ? "anillo exterior" : "anillo interior";
    const stateEn = removed[cursorBeam] ? "removed (press Space or Enter to restore)" : "active (press Space or Enter to remove)";
    const stateEs = removed[cursorBeam] ? "retirada (Espacio o Enter para restaurar)" : "activa (Espacio o Enter para retirar)";
    pg.setInsight(
      `Beam ${cursorBeam + 1} of ${totalBeams} (${ringEn}) — ${stateEn}.`,
      `Viga ${cursorBeam + 1} de ${totalBeams} (${ringEs}) — ${stateEs}.`
    );
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { cursorBeam = (cursorBeam + 1) % totalBeams; announceFocusedBeam(); return true; }
    if (ev.key === "ArrowLeft") { cursorBeam = (cursorBeam + totalBeams - 1) % totalBeams; announceFocusedBeam(); return true; }
    if (ev.key === "ArrowUp" || ev.key === "ArrowDown") { cursorBeam = (cursorBeam + N) % totalBeams; announceFocusedBeam(); return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      removed[cursorBeam] = !removed[cursorBeam];
      syncInsight();
      return true;
    }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    pg.clear();

    const beams = buildBeams();
    const { util, unsupported } = solveLoads();

    pg.text(
      pg.L(
        "CLICK OR USE ARROWS + SPACE ON ANY BEAM (16 BEAMS) · ZERO CENTRAL COLUMNS",
        "HAZ CLIC O USA FLECHAS + ESPACIO EN CUALQUIER VIGA (16 VIGAS) · CERO COLUMNAS CENTRALES"
      ),
      pg.W / 2,
      24,
      { align: "center", size: 11, color: pal.slate }
    );

    // Perimeter stone ring supports
    c2d.save();
    c2d.beginPath();
    c2d.arc(cx, cy, rOuter, 0, Math.PI * 2);
    c2d.strokeStyle = pal.rule;
    c2d.lineWidth = 1.5;
    c2d.setLineDash([5, 5]);
    c2d.stroke();
    c2d.restore();

    for (let i = 0; i < N; i++) {
      const a = (i * Math.PI * 2) / N;
      const sx = cx + rOuter * Math.cos(a);
      const sy = cy + rOuter * Math.sin(a);
      pg.circle(sx, sy, 6, pal.deep, pal.ruleStrong, 1.5);
    }

    // Draw beams in weave order: outer first, then inner with gap outlines for over/under clarity
    for (const b of beams) {
      if (removed[b.id]) {
        if (focused && b.id === cursorBeam) {
          pg.line(b.x0, b.y0, b.x1, b.y1, pal.ink, 6.5, [6, 4]);
        }
        pg.line(b.x0, b.y0, b.x1, b.y1, pal.ruleStrong, 2, [5, 5]);
        continue;
      }
      const u = util[b.id];
      const color = unsupported[b.id] || u > 1.0
        ? pal.minium
        : u > 0.72
          ? pal.sienna
          : pal.verdigris;

      // Halo gap creates woven over/under visual separation
      if (focused && b.id === cursorBeam) {
        pg.line(b.x0, b.y0, b.x1, b.y1, pal.ink, 13.5);
      }
      pg.line(b.x0, b.y0, b.x1, b.y1, pal.bg, 11.5);
      pg.line(b.x0, b.y0, b.x1, b.y1, color, 7.5);
      pg.circle(b.x0, b.y0, 3.2, pal.card, color, 1.4);
      pg.circle(b.x1, b.y1, 3.2, pal.card, color, 1.4);
    }

    // Central open oculus badge
    pg.circle(cx, cy, Math.max(12, rInner - overlap * 34), null, pal.ruleStrong, 1.2);
    pg.text(pg.L("OPEN", "VACÍO"), cx, cy + 4, { align: "center", size: 9, color: pal.slate });

    // Right legend & structural readout card
    pg.roundRect(475, 48, 254, 314, 10, pal.card, pal.ruleStrong, 1.4);
    pg.text(pg.L("LOAD REDISTRIBUTION", "REDISTRIBUCIÓN DE CARGA"), 602, 74, { align: "center", size: 12, color: pal.ink });

    const legend = [
      { c: pal.verdigris, en: "Normal share (≤ 0.72)", es: "Carga normal (≤ 0.72)" },
      { c: pal.sienna, en: "Elevated share (0.72–1.0)", es: "Carga elevada (0.72–1.0)" },
      { c: pal.minium, en: "Overloaded / Lost rest (> 1.0)", es: "Sobrecarga / Sin apoyo (> 1.0)" },
    ];
    legend.forEach((item, idx) => {
      const ly = 104 + idx * 30;
      pg.line(496, ly, 526, ly, item.c, 6);
      pg.text(pg.L(item.en, item.es), 536, ly + 4, { size: 11, color: pal.graphite });
    });

    const activeCount = totalBeams - removed.filter(Boolean).length;
    const maxUtil = Math.max(0, ...util);
    const noRing = activeCount === 0;
    const failedEquilibrium = noRing || maxUtil > 1.0;
    const effMomentArmM = 1.493 * overlap * (1 - overlap);
    pg.line(495, 198, 709, 198, pal.rule, 1);
    pg.text(pg.L(`Active Beams: ${activeCount} / ${totalBeams}`, `Vigas Activas: ${activeCount} / ${totalBeams}`), 498, 224, { size: 12, font: "mono", color: pal.ink });
    pg.text(pg.L(`Peak Utilization: ${maxUtil.toFixed(2)}`, `Uso Máximo: ${maxUtil.toFixed(2)}`), 498, 250, {
      readout: true,
      size: 12,
      font: "mono",
      color: failedEquilibrium ? pal.minium : pal.verdigris,
    });
    pg.text(pg.L(`Effective Arm: ${effMomentArmM.toFixed(3)} m`, `Brazo Efectivo: ${effMomentArmM.toFixed(3)} m`), 498, 276, {
      readout: true,
      size: 12,
      font: "mono",
      color: pal.slate,
    });

    pg.pill(
      noRing
        ? pg.L("NO ACTIVE ROOF RING", "SIN ANILLO ACTIVO")
        : maxUtil > 1.0
          ? pg.L("OVERLOAD ON NEIGHBORS", "SOBRECARGA EN VECINAS")
          : pg.L("RECIPROCAL EQUILIBRIUM", "EQUILIBRIO RECÍPROCO"),
      602,
      332,
      {
        align: "center",
        fill: failedEquilibrium ? pal.minium : pal.verdigris,
        stroke: failedEquilibrium ? pal.minium : pal.verdigris,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// A.03: Double-Skin Glass Solar Chimney Facade
// =========================================================================
function a03(pg) {
  const SUN_REF = 650;
  const DT_REF = 11.2;
  let sun = SUN_REF;
  let bottomOpen = true;
  let topOpen = true;

  const particles = Array.from({ length: 34 }, (_, i) => ({
    x: 110 + (i % 7) * 44,
    y: 120 + ((i * 37) % 210),
    phase: (i * 0.31) % 1,
    zone: i % 2 === 0 ? "room" : "chimney",
  }));

  const sunSlider = pg.addRange({
    labelEn: "Sun Brightness",
    labelEs: "Intensidad Solar",
    min: 50,
    max: 1000,
    step: 50,
    value: sun,
    formatValue: (v) => `${Math.round(v)} W/m²`,
    onInput: (v) => {
      sun = v;
      syncInsight();
    },
  });

  let topToggleBtn = null;
  let botToggleBtn = null;

  function syncVentButtons() {
    if (topToggleBtn) {
      topToggleBtn.setPressed(topOpen);
      topToggleBtn.setLabels(topOpen ? "Top Vent: Open" : "Top Vent: Shut", topOpen ? "Rejilla Sup.: Abierta" : "Rejilla Sup.: Cerrada");
    }
    if (botToggleBtn) {
      botToggleBtn.setPressed(bottomOpen);
      botToggleBtn.setLabels(bottomOpen ? "Bottom Vent: Open" : "Bottom Vent: Shut", bottomOpen ? "Rejilla Inf.: Abierta" : "Rejilla Inf.: Cerrada");
    }
  }

  topToggleBtn = pg.addButton({
    labelEn: "Top Vent: Open",
    labelEs: "Rejilla Sup.: Abierta",
    pressed: topOpen,
    onClick: () => {
      topOpen = !topOpen;
      syncVentButtons();
      syncInsight();
    },
  });

  botToggleBtn = pg.addButton({
    labelEn: "Bottom Vent: Open",
    labelEs: "Rejilla Inf.: Abierta",
    pressed: bottomOpen,
    onClick: () => {
      bottomOpen = !bottomOpen;
      syncVentButtons();
      syncInsight();
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "t" || ev.key === "T") { topOpen = !topOpen; syncVentButtons(); syncInsight(); return true; }
    if (ev.key === "b" || ev.key === "B") { bottomOpen = !bottomOpen; syncVentButtons(); syncInsight(); return true; }
    if (ev.key === "ArrowRight" || ev.key === "ArrowUp") { sun = clamp(sun + 50, 50, 1000); sunSlider.setValue(sun); syncInsight(); return true; }
    if (ev.key === "ArrowLeft" || ev.key === "ArrowDown") { sun = clamp(sun - 50, 50, 1000); sunSlider.setValue(sun); syncInsight(); return true; }
    return false;
  });

  function computeFlow() {
    const bothOpen = bottomOpen && topOpen;
    const baseDt = DT_REF * (sun / SUN_REF);
    const dT = bothOpen ? baseDt : baseDt * 1.65;
    const rho0 = 1.2;
    const g = 9.81;
    const hRef = 9.0;
    const tExt = 303.0;
    const zetaTot = 9.3;
    const dp = bothOpen ? rho0 * g * hRef * (dT / tExt) : 0;
    const vel = bothOpen && dp > 0 ? Math.sqrt((2.0 * dp) / (zetaTot * rho0)) : 0;
    const vRef = Math.sqrt((2.0 * g * hRef * DT_REF) / (zetaTot * tExt));
    const ach = bothOpen ? 24.21 * (vel / vRef) : 0;
    return { bothOpen, dT, dp, vel, ach };
  }

  function syncInsight() {
    const { bothOpen, dT, ach } = computeFlow();
    if (!bothOpen) {
      pg.setInsight(
        `Vent closed: trapped air heats up (+${dT.toFixed(1)} K) with zero upward draft — click both vents open!`,
        `Rejilla cerrada: el aire atrapado se calienta (+${dT.toFixed(1)} K) sin tiro natural — ¡haz clic para abrir ambas rejillas!`
      );
    } else {
      pg.setInsight(
        `Sunlight warms the cavity (+${dT.toFixed(1)} K), creating buoyant stack lift (${ach.toFixed(1)} ACH) with zero fans.`,
        `El sol calienta la cámara (+${dT.toFixed(1)} K) generando tiro ascendente (${ach.toFixed(1)} ren/h) sin ventiladores.`
      );
    }
  }
  syncInsight();

  const topVentBox = { x: 416, y: 36, w: 96, h: 26 };
  const botVentBox = { x: 482, y: 306, w: 54, h: 32 };

  pg.onPointer({
    down: (pt) => {
      if (pt.x >= topVentBox.x - 16 && pt.x <= topVentBox.x + topVentBox.w + 16 && pt.y >= topVentBox.y - 12 && pt.y <= topVentBox.y + topVentBox.h + 16) {
        topOpen = !topOpen;
        syncVentButtons();
        syncInsight();
        return;
      }
      if (pt.x >= botVentBox.x - 20 && pt.x <= botVentBox.x + botVentBox.w + 20 && pt.y >= botVentBox.y - 14 && pt.y <= botVentBox.y + botVentBox.h + 14) {
        bottomOpen = !bottomOpen;
        syncVentButtons();
        syncInsight();
        return;
      }
      if (pt.x > 540 && pt.y < 160) {
        const rawSun = ((pt.x - 540) / 190) * 950 + 50;
        sun = clamp(Math.round(rawSun / 50) * 50, 50, 1000);
        sunSlider.setValue(sun);
        syncInsight();
      }
    },
  });

  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    const { bothOpen, dT, dp, vel, ach } = computeFlow();
    const sunNorm = (sun - 50) / 950;

    pg.text(
      pg.L("CLICK TOP OR BOTTOM VENTS TO OPEN / SHUT · SOLAR BUOYANCY DRAFT", "HAZ CLIC EN LAS REJILLAS SUPERIOR O INFERIOR PARA ABRIR O CERRAR"),
      pg.W / 2,
      22,
      { align: "center", size: 11, color: pal.slate }
    );

    // Building 3-story interior section
    pg.roundRect(68, 88, 344, 260, 4, pal.card, pal.ruleStrong, 1.8);
    // Floor slabs
    pg.line(68, 174, 412, 174, pal.ruleStrong, 4);
    pg.line(68, 260, 412, 260, pal.ruleStrong, 4);
    // Cool left intake louver
    pg.roundRect(54, 286, 16, 44, 3, pal.prussian, pal.ink, 1.2);
    pg.text(pg.L("COOL AIR", "AIRE FRÍO"), 78, 340, { size: 10, color: pal.prussian });

    // Room-to-cavity transfer grilles
    [130, 216, 304].forEach((gy) => {
      pg.roundRect(408, gy - 12, 8, 24, 2, pal.verdigris, pal.ink, 1);
    });

    // Double-skin glass solar cavity (x=416..504, y=46..348)
    const cavityWarm = bothOpen ? 0.16 + sunNorm * 0.24 : 0.28 + sunNorm * 0.34;
    c2d.save();
    const grad = c2d.createLinearGradient(0, 348, 0, 46);
    grad.addColorStop(0, `rgba(138, 200, 255, ${(0.12 + sunNorm * 0.08).toFixed(2)})`);
    grad.addColorStop(1, `rgba(255, 130, 70, ${cavityWarm.toFixed(2)})`);
    c2d.fillStyle = grad;
    c2d.fillRect(416, 46, 88, 302);
    c2d.restore();

    // Outer glass skin & dark solar absorber blind
    pg.line(504, 46, 504, 306, pal.prussian, 3.2);
    pg.line(416, 46, 416, 348, pal.ruleStrong, 2);
    pg.line(460, 86, 460, 326, pal.sienna, 3, [8, 4]);

    // Top Exhaust Vent (clickable)
    pg.roundRect(topVentBox.x, topVentBox.y, topVentBox.w, topVentBox.h, 6, topOpen ? pal.verdigris : pal.minium, pal.ink, 1.5);
    pg.text(topOpen ? pg.L("TOP: OPEN", "SUP: ABIERTA") : pg.L("TOP: SHUT", "SUP: CERRADA"), topVentBox.x + topVentBox.w / 2, topVentBox.y + 14, {
      align: "center",
      baseline: "middle",
      size: 10,
      color: pal.card,
    });

    // Bottom Cavity Vent (clickable)
    pg.roundRect(botVentBox.x, botVentBox.y, botVentBox.w, botVentBox.h, 6, bottomOpen ? pal.verdigris : pal.minium, pal.ink, 1.5);
    pg.text(bottomOpen ? pg.L("OPEN", "ABIERTA") : pg.L("SHUT", "CERRADA"), botVentBox.x + botVentBox.w / 2, botVentBox.y + 16, {
      align: "center",
      baseline: "middle",
      size: 10,
      color: pal.card,
    });

    // Sun & rays hitting glazing
    const sunX = 560 + sunNorm * 140;
    const sunY = 76;
    pg.circle(sunX, sunY, 18 + sunNorm * 6, "#fbbf24", pal.sienna, 1.8);
    for (let r = 0; r < 4; r++) {
      const ry = 104 + r * 52;
      c2d.save();
      c2d.strokeStyle = `rgba(251, 191, 36, ${(0.25 + sunNorm * 0.55).toFixed(2)})`;
      c2d.lineWidth = 2.2;
      c2d.beginPath();
      c2d.moveTo(sunX - 18, sunY + 12);
      c2d.lineTo(464, ry);
      c2d.stroke();
      c2d.restore();
    }

    // Update and draw buoyant particles
    const speed = bothOpen ? 48 + vel * 145 : 0;
    particles.forEach((p, idx) => {
      if (dt > 0 && !pg.reducedMotion()) {
        if (bothOpen) {
          if (p.zone === "room") {
            p.x += speed * 0.85 * dt;
            if (p.x > 416) {
              p.zone = "chimney";
              p.x = 434 + ((idx * 19) % 54);
            }
          } else {
            p.y -= speed * dt;
            if (p.y < 58) {
              p.zone = idx % 2 === 0 ? "room" : "chimney";
              p.x = p.zone === "room" ? 74 : 434 + ((idx * 19) % 54);
              p.y = p.zone === "room" ? 115 + (idx % 3) * 86 : 334;
            }
          }
        } else {
          p.y += Math.sin(idx + elapsed * 2.0) * 4 * dt;
        }
      }
      const heatFrac = p.zone === "room" ? 0.08 : clamp((340 - p.y) / 280, 0.1, 1);
      const col = heatFrac < 0.42 ? pal.prussian : heatFrac < 0.75 ? pal.sienna : pal.minium;
      pg.circle(p.x, p.y, 4.2, col, null, 0);
      if (p.zone === "chimney" && bothOpen) {
        pg.line(p.x, p.y, p.x, p.y + 10, col, 1.5);
      }
    });

    if (bothOpen && vel > 0.05) {
      pg.arrow(460, 56, 460, 26, pal.minium, 2.5, 8);
    }

    // Right readout panel
    pg.roundRect(532, 166, 200, 182, 10, pal.card, pal.ruleStrong, 1.4);
    pg.text(pg.L("STACK DRAFT (MODEL)", "TIRO SOLAR (MODELO)"), 632, 192, { align: "center", size: 11, color: pal.ink });
    pg.text(`ΔT: +${dT.toFixed(1)} K`, 550, 222, { size: 12, font: "mono", color: pal.sienna });
    pg.text(`ΔP: ${dp.toFixed(2)} Pa`, 550, 246, { readout: ["Pressure difference ΔP", "Diferencia de presión ΔP"], size: 12, font: "mono", color: pal.ink });
    pg.text(`v: ${vel.toFixed(2)} m/s`, 550, 270, { readout: ["Air speed v", "Velocidad del aire v"], size: 12, font: "mono", color: pal.prussian });
    pg.text(`${ach.toFixed(1)} ${pg.L("ACH", "ren/h")}`, 550, 294, { readout: ["Air changes", "Renovaciones de aire"], size: 12, font: "mono", color: bothOpen ? pal.verdigris : pal.minium });

    pg.pill(
      bothOpen ? pg.L("SOLAR CHIMNEY ACTIVE", "CHIMENEA SOLAR ACTIVA") : pg.L("FLOW BLOCKED", "FLUJO BLOQUEADO"),
      632,
      328,
      {
        align: "center",
        fill: bothOpen ? pal.verdigris : pal.minium,
        stroke: bothOpen ? pal.verdigris : pal.minium,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// A.04: Pompidou-Style High-Tech Gerberette Cantilever
// =========================================================================
function a04(pg) {
  if (!pg.canvas.hasAttribute("tabindex")) {
    pg.canvas.setAttribute("tabindex", "0");
  }
  let loadDist = 0.45; // 0..1 along interior museum floor truss
  let loadKn = 1400;
  let dragging = false;

  const distSlider = pg.addRange({
    labelEn: "Floor Load Position",
    labelEs: "Posición en Losa",
    min: 0.08,
    max: 0.92,
    step: 0.02,
    value: loadDist,
    formatValue: (v) => `${(v * 48).toFixed(1)} m`,
    onInput: (v) => {
      loadDist = v;
      syncInsight();
    },
  });

  const weightSlider = pg.addRange({
    labelEn: "Floor Weight",
    labelEs: "Peso de Piso",
    min: 400,
    max: 2400,
    step: 50,
    value: loadKn,
    formatValue: (v) => `${v} kN`,
    onInput: (v) => {
      loadKn = v;
      syncInsight();
    },
  });

  function calcForces() {
    // Folio A.04 reference seesaw geometry: inner floor-truss arm a = 1.60 m, outer tie back-span c = 6.00 m
    // Pin reaction increases as load approaches the pin (1 - 0.55 * loadDist), plus self-weight
    const selfPin = 950;
    const vp = selfPin + loadKn * (1.0 - 0.55 * loadDist);
    const ratioAC = 1.60 / 6.00; // inner arm a / outer back-span c
    const tieT = vp * ratioAC;
    const colC = vp + tieT;
    return { vp, tieT, colC };
  }

  function syncInsight() {
    const { vp, tieT, colC } = calcForces();
    pg.setInsight(
      `Pin load ${Math.round(vp)} kN tilts the gerberette seesaw (a/c = 1.60/6.00): outer rod pulls down ${Math.round(tieT)} kN while column pushes up ${Math.round(colC)} kN.`,
      `La carga de ${Math.round(vp)} kN inclina la ménsula balancín (a/c = 1.60/6.00): el tirante exterior jala ${Math.round(tieT)} kN y la columna comprime ${Math.round(colC)} kN.`
    );
  }
  syncInsight();

  const xTie = 82;
  const xCol = 214;
  const xPin = 274;
  const xRightEnd = 682;

  function setDistFromX(px) {
    loadDist = clamp((px - xPin) / (xRightEnd - xPin), 0.08, 0.92);
    distSlider.setValue(loadDist);
    syncInsight();
  }

  pg.onPointer({
    down: (pt) => {
      if (pt.x >= xPin - 20) {
        dragging = true;
        setDistFromX(pt.x);
      }
    },
    move: (pt, active) => {
      if (active && dragging) setDistFromX(pt.x);
    },
    up: () => {
      dragging = false;
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") { loadDist = clamp(loadDist - 0.08, 0.08, 0.92); distSlider.setValue(loadDist); syncInsight(); return true; }
    if (ev.key === "ArrowRight") { loadDist = clamp(loadDist + 0.08, 0.08, 0.92); distSlider.setValue(loadDist); syncInsight(); return true; }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    const { vp, tieT, colC } = calcForces();
    const tiltRad = clamp((vp / 3200) * 0.085, 0.015, 0.095);
    const pivotY = 194;
    const tiePinY = pivotY - Math.sin(tiltRad) * (xCol - xTie);
    const innerPinY = pivotY + Math.sin(tiltRad) * (xPin - xCol);

    pg.text(
      pg.L("DRAG MUSEUM LOAD ALONG FLOOR TRUSS · EXTERIOR SEESAW CANTILEVER", "ARRASTRA LA CARGA SOBRE LA ARMADURA · MÉNSULA BALANCÍN EXTERIOR"),
      pg.W / 2,
      24,
      { align: "center", size: 11, color: pal.slate }
    );

    // Ground datum line
    pg.line(42, 344, 718, 344, pal.ruleStrong, 2.2);
    pg.roundRect(60, 344, 44, 14, 3, pal.deep, pal.ruleStrong, 1.2);
    pg.roundRect(190, 344, 48, 16, 3, pal.deep, pal.ruleStrong, 1.2);
    pg.roundRect(664, 344, 38, 16, 3, pal.deep, pal.ruleStrong, 1.2);

    // Exoskeleton vertical zone shading
    c2d.save();
    c2d.fillStyle = pal.dark ? "rgba(138, 200, 255, 0.06)" : "rgba(21, 53, 86, 0.05)";
    c2d.fillRect(54, 56, 202, 288);
    c2d.restore();
    pg.text(pg.L("EXOSKELETON", "EXOESQUELETO"), 155, 74, { align: "center", size: 10, color: pal.slate });

    // Outer tension tie rod (scales glow & arrow with tieT across [306, 865] kN range)
    const tieWidth = 3 + (tieT / 900) * 4;
    pg.line(xTie, 344, xTie, tiePinY, pal.minium, tieWidth);
    const arrowLenT = 22 + (tieT / 900) * 42;
    pg.arrow(xTie - 18, 270 - arrowLenT / 2, xTie - 18, 270 + arrowLenT / 2, pal.minium, 2.6, 8);
    pg.text(`T = ${Math.round(tieT)} kN`, xTie, 368, { align: "center", size: 11, font: "mono", color: pal.minium });

    // Main compression column (thick cast-steel cylinder across [1454, 4110] kN range)
    const colWidth = 10 + (colC / 4200) * 8;
    pg.line(xCol, 344, xCol, 92, pal.prussian, colWidth);
    const arrowLenC = 24 + (colC / 4200) * 46;
    pg.arrow(xCol + 22, 275 + arrowLenC / 2, xCol + 22, 275 - arrowLenC / 2, pal.prussian, 2.6, 8);
    pg.text(`C = ${Math.round(colC)} kN`, xCol, 368, { align: "center", size: 11, font: "mono", color: pal.prussian });

    // Right column support for 48m truss
    pg.line(xRightEnd, 344, xRightEnd, 186, pal.ruleStrong, 8);

    // Interior museum floor truss with subtle sag under movable load
    const loadX = lerp(xPin + 20, xRightEnd - 24, loadDist);
    const sagPx = 3 + (loadKn / 2400) * 10 * Math.sin(loadDist * Math.PI);
    const bays = 8;
    for (let i = 0; i < bays; i++) {
      const u0 = i / bays;
      const u1 = (i + 1) / bays;
      const bx0 = lerp(xPin, xRightEnd, u0);
      const bx1 = lerp(xPin, xRightEnd, u1);
      const yTop0 = lerp(innerPinY, 194, u0) + sagPx * Math.sin(u0 * Math.PI);
      const yTop1 = lerp(innerPinY, 194, u1) + sagPx * Math.sin(u1 * Math.PI);
      const yBot0 = yTop0 + 38;
      const yBot1 = yTop1 + 38;
      pg.line(bx0, yTop0, bx1, yTop1, pal.prussian, 3.2);
      pg.line(bx0, yBot0, bx1, yBot1, pal.minium, 2.8);
      pg.line(bx0, yTop0, bx0, yBot0, pal.ruleStrong, 1.5);
      pg.line(bx0, yTop0, bx1, yBot1, pal.ruleStrong, 1.5);
    }

    // Gerberette cast rocker arm (pivots on main column at xCol, pivotY)
    fillPoly(
      c2d,
      [
        [xTie - 8, tiePinY - 8],
        [xCol, pivotY - 16],
        [xPin + 10, innerPinY - 9],
        [xPin + 10, innerPinY + 11],
        [xCol, pivotY + 18],
        [xTie - 8, tiePinY + 8],
      ],
      pal.card,
      pal.ink,
      2.2
    );
    pg.circle(xTie, tiePinY, 5.5, pal.minium, pal.ink, 1.5);
    pg.circle(xCol, pivotY, 7.5, pal.prussian, pal.ink, 1.8);
    pg.circle(xPin, innerPinY, 5.5, pal.sienna, pal.ink, 1.5);
    pg.text(pg.L("GERBERETTE", "MÉNSULA"), xCol - 12, pivotY - 26, { align: "center", size: 10, color: pal.ink });

    // Draggable museum load block on floor slab
    const loadY = lerp(innerPinY, 194, loadDist) + sagPx * Math.sin(loadDist * Math.PI);
    const bW = 46;
    const bH = 26 + (loadKn / 2400) * 16;
    pg.roundRect(loadX - bW / 2, loadY - bH - 6, bW, bH, 6, pal.sienna, pal.ink, 1.6);
    pg.arrow(loadX, loadY - 6, loadX, loadY + 12, pal.sienna, 2.2, 7);
    pg.text(`${loadKn} kN`, loadX, loadY - bH / 2 - 5, { align: "center", baseline: "middle", size: 10, color: pal.card });
    pg.text("◄ ►", loadX, loadY - bH - 14, { align: "center", size: 10, color: pal.slate });

    // Readout box top-right
    pg.roundRect(450, 44, 270, 88, 8, pal.card, pal.ruleStrong, 1.2);
    pg.text(pg.L("CLEAR 48m MUSEUM FLOOR (COLUMN-FREE)", "PISO DE 48m LIBRE DE COLUMNAS"), 585, 65, { align: "center", size: 10, color: pal.slate });
    pg.text(pg.L(`Pin Reaction Vp: ${Math.round(vp)} kN`, `Reacción en Perno Vp: ${Math.round(vp)} kN`), 466, 90, { readout: true, size: 11, font: "mono", color: pal.ink });
    pg.text(pg.L(`Rocker Tilt: ${(tiltRad * 180 / Math.PI).toFixed(1)}° (exaggerated)`, `Inclinación Balancín: ${(tiltRad * 180 / Math.PI).toFixed(1)}°`), 466, 114, { readout: true, size: 11, font: "mono", color: pal.verdigris });
  });
}

// =========================================================================
// A.05: Sensory Concert Hall Clap Lab
// =========================================================================
function a05(pg) {
  function evalA05Room(alpha) {
    const t60 = (0.161 * 2400.0) / (-1075.0 * Math.log(1.0 - alpha));
    const sti = clamp(0.74 - 0.22 * (t60 - 0.62), 0.42, 0.88);
    return { t60, sti };
  }

  const materials = {
    concrete: {
      alpha: 0.18,
      scatter: 0.05,
      en: "Untreated Hall",
      es: "Sala sin Tratar",
      descEn: "Reflective room average (ᾱ = 0.18 → Eyring T_60 = 1.81 s, linear STI = 0.48) — lingering echo blurs syllables.",
      descEs: "Promedio reflectante (ᾱ = 0.18 → Eyring T_60 = 1.81 s, STI lineal = 0.48): el eco largo mezcla las sílabas.",
    },
    wood: {
      alpha: 0.44,
      scatter: 0.72,
      en: "Wood Diffusers",
      es: "Difusores de Madera",
      descEn: "Folio reference room (ᾱ = 0.44 → Eyring T_60 = 0.62 s, linear STI = 0.74) — perforated coffers absorb and scatter.",
      descEs: "Sala de referencia (ᾱ = 0.44 → Eyring T_60 = 0.62 s, STI lineal = 0.74): los casetones absorben y dispersan.",
    },
    velvet: {
      alpha: 0.64,
      scatter: 0.25,
      en: "Heavy Velvet",
      es: "Terciopelo Pesado",
      descEn: "High-absorption lining (ᾱ = 0.64 → Eyring T_60 = 0.35 s, linear STI = 0.80) — rapid decay (over-dead losses unmodeled).",
      descEs: "Alta absorción (ᾱ = 0.64 → Eyring T_60 = 0.35 s, STI lineal = 0.80): caída rápida (sin modelar sala sorda).",
    },
  };

  let finish = "wood";
  let clapX = 148;
  let clapY = 205;
  let clapAge = 0.32;
  let clapping = false;

  const rayAngles = Array.from({ length: 14 }, (_, i) => (i * Math.PI * 2) / 14 + 0.17);

  pg.addToggleGroup({
    options: [
      { id: "concrete", labelEn: "Untreated (ᾱ = 0.18)", labelEs: "Sin tratar (ᾱ = 0.18)" },
      { id: "wood", labelEn: "Wood Diffusers (ᾱ = 0.44)", labelEs: "Madera (ᾱ = 0.44)" },
      { id: "velvet", labelEn: "Velvet (ᾱ = 0.64)", labelEs: "Terciopelo (ᾱ = 0.64)" },
    ],
    value: finish,
    onChange: (next) => {
      finish = next;
      syncInsight();
    },
  });

  function triggerClap(playSound = true) {
    const m = materials[finish];
    const { t60 } = evalA05Room(m.alpha);
    if (playSound) {
      pg.audio.playClap({ rt60: t60 });
    }
    if (pg.reducedMotion()) {
      clapAge = Math.min(0.45, t60 * 0.25);
      clapping = false;
    } else {
      clapAge = 0;
      clapping = true;
    }
    pg.requestDraw();
  }

  pg.addButton({
    labelEn: "Clap in Room",
    labelEs: "Aplaudir en Sala",
    accent: true,
    onClick: () => triggerClap(true),
  });

  function syncInsight() {
    const m = materials[finish];
    pg.setInsight(m.descEn, m.descEs);
  }
  syncInsight();

  const room = { x: 42, y: 54, w: 424, h: 298 };

  pg.onPointer({
    click: (pt) => {
      if (pt.x >= room.x + 18 && pt.x <= room.x + room.w - 18 && pt.y >= room.y + 18 && pt.y <= room.y + room.h - 18) {
        clapX = pt.x;
        clapY = pt.y;
        triggerClap(true);
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") { clapX = clamp(clapX - 24, room.x + 24, room.x + room.w - 24); return true; }
    if (ev.key === "ArrowRight") { clapX = clamp(clapX + 24, room.x + 24, room.x + room.w - 24); return true; }
    if (ev.key === "ArrowUp") { clapY = clamp(clapY - 24, room.y + 24, room.y + room.h - 24); return true; }
    if (ev.key === "ArrowDown") { clapY = clamp(clapY + 24, room.y + 24, room.y + room.h - 24); return true; }
    if (ev.key === "Enter" || ev.key === " ") { triggerClap(true); return true; }
    return false;
  });

  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    const m = materials[finish];
    const { t60: rt60, sti } = evalA05Room(m.alpha);
    if (clapping && dt > 0 && !pg.reducedMotion()) {
      clapAge += dt;
      if (clapAge > rt60 + 0.3) clapping = false;
    }

    pg.text(
      pg.L("PRESS CLAP OR CLICK INSIDE HALL TO HEAR & TRACE REFLECTIONS", "PULSA APLAUDIR O HAZ CLIC EN LA SALA PARA OÍR Y VER LOS REBOTES"),
      pg.W / 2,
      24,
      { align: "center", size: 11, color: pal.slate }
    );

    // Room floor & walls
    pg.roundRect(room.x, room.y, room.w, room.h, 8, pal.card, pal.ruleStrong, 2);

    // Wall finish visual treatment
    if (finish === "concrete") {
      c2d.save();
      c2d.strokeStyle = pal.slate;
      c2d.lineWidth = 4;
      c2d.strokeRect(room.x + 2, room.y + 2, room.w - 4, room.h - 4);
      c2d.restore();
    } else if (finish === "wood") {
      for (let x = room.x + 14; x < room.x + room.w - 12; x += 22) {
        pg.roundRect(x, room.y + 2, 12, 10, 2, pal.sienna, pal.ink, 1);
        pg.roundRect(x, room.y + room.h - 12, 12, 10, 2, pal.sienna, pal.ink, 1);
      }
      for (let y = room.y + 18; y < room.y + room.h - 16; y += 22) {
        pg.roundRect(room.x + 2, y, 10, 12, 2, pal.sienna, pal.ink, 1);
        pg.roundRect(room.x + room.w - 12, y, 10, 12, 2, pal.sienna, pal.ink, 1);
      }
    } else {
      c2d.save();
      c2d.strokeStyle = pal.minium;
      c2d.lineWidth = 6;
      c2d.beginPath();
      for (let x = room.x + 8; x <= room.x + room.w - 8; x += 14) {
        c2d.arc(x, room.y + 6, 6, 0, Math.PI);
      }
      c2d.stroke();
      c2d.beginPath();
      for (let x = room.x + 8; x <= room.x + room.w - 8; x += 14) {
        c2d.arc(x, room.y + room.h - 6, 6, Math.PI, Math.PI * 2);
      }
      c2d.stroke();
      c2d.restore();
    }

    // Trace bouncing acoustic rays up to travel distance = speed * clapAge
    const maxDist = clapAge * 360;
    const bx0 = room.x + 12;
    const bx1 = room.x + room.w - 12;
    const by0 = room.y + 12;
    const by1 = room.y + room.h - 12;

    rayAngles.forEach((ang, rIdx) => {
      let x = clapX;
      let y = clapY;
      let vx = Math.cos(ang);
      let vy = Math.sin(ang);
      let remaining = maxDist;
      let amp = 1.0;

      for (let b = 0; b < 7 && remaining > 1 && amp > 0.06; b++) {
        const tx = vx > 0 ? (bx1 - x) / vx : vx < 0 ? (bx0 - x) / vx : 1e9;
        const ty = vy > 0 ? (by1 - y) / vy : vy < 0 ? (by0 - y) / vy : 1e9;
        const tHit = Math.min(tx, ty);
        const step = Math.min(tHit, remaining);
        const nx = x + vx * step;
        const ny = y + vy * step;

        const rayCol = finish === "concrete" ? pal.prussian : finish === "wood" ? pal.sienna : pal.minium;
        c2d.save();
        c2d.globalAlpha = clamp(amp * 0.85, 0.08, 0.9);
        pg.line(x, y, nx, ny, rayCol, 1.8);
        c2d.restore();

        remaining -= step;
        if (step < tHit - 1e-4) break;
        x = nx;
        y = ny;
        if (tx < ty) vx = -vx;
        else vy = -vy;

        // Diffuse scattering perturbation on wood QRD coffers
        if (m.scatter > 0.4) {
          const scatterAng = ((rIdx * 7 + b * 13) % 11 - 5) * 0.06 * m.scatter;
          const c = Math.cos(scatterAng);
          const s = Math.sin(scatterAng);
          const rvx = vx * c - vy * s;
          const rvy = vx * s + vy * c;
          vx = rvx;
          vy = rvy;
        }
        amp *= 1 - m.alpha;
      }
    });

    // Expanding primary spherical wavefront rings
    for (let k = 0; k < 2; k++) {
      const rWave = (clapAge * 340) - k * 42;
      if (rWave > 2 && rWave < 260) {
        c2d.save();
        c2d.globalAlpha = clamp((1 - rWave / 260) * (1 - m.alpha * 0.5), 0.05, 0.75);
        c2d.beginPath();
        c2d.arc(clapX, clapY, rWave, 0, Math.PI * 2);
        c2d.strokeStyle = pal.verdigris;
        c2d.lineWidth = 2;
        c2d.stroke();
        c2d.restore();
      }
    }

    // Source marker
    pg.circle(clapX, clapY, 8, pal.minium, pal.card, 2);
    pg.text(pg.L("CLAP", "APLAUSO"), clapX, clapY - 13, { align: "center", size: 9, color: pal.minium });

    // Right panel: Energy Decay Curve (0 dB down to -60 dB)
    const gx = 492;
    const gy = 54;
    const gw = 234;
    const gh = 298;
    pg.roundRect(gx, gy, gw, gh, 8, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("SOUND DECAY CURVE", "CURVA DE DECAIMIENTO"), gx + gw / 2, gy + 24, { align: "center", size: 11, color: pal.ink });

    const px0 = gx + 34;
    const px1 = gx + gw - 18;
    const py0 = gy + 48;
    const py1 = gy + 206;
    pg.line(px0, py0, px0, py1, pal.ruleStrong, 1.5);
    pg.line(px0, py1, px1, py1, pal.ruleStrong, 1.5);
    pg.line(px0, py1 - 14, px1, py1 - 14, pal.minium, 1, [4, 4]);
    pg.text("0 dB", px0 - 6, py0 + 5, { align: "right", size: 9, color: pal.slate });
    pg.text("-60 dB", px0 - 6, py1 - 10, { align: "right", size: 9, color: pal.minium });
    pg.text("0s", px0, py1 + 14, { align: "center", size: 9, color: pal.slate });
    pg.text("3.0s", px1, py1 + 14, { align: "right", size: 9, color: pal.slate });

    c2d.save();
    c2d.beginPath();
    for (let s = 0; s <= 60; s++) {
      const t = (s / 60) * 3.0;
      const db = Math.min(65, (60 * t) / rt60);
      const sx = lerp(px0, px1, t / 3.0);
      const sy = lerp(py0, py1, db / 65);
      if (s === 0) c2d.moveTo(sx, sy);
      else c2d.lineTo(sx, sy);
    }
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 2.6;
    c2d.stroke();
    c2d.restore();

    // Live time cursor on decay graph
    const tCur = clamp(clapAge, 0, 3.0);
    const curX = lerp(px0, px1, tCur / 3.0);
    pg.line(curX, py0, curX, py1, pal.verdigris, 1.5);

    pg.text(`T_60: ${rt60.toFixed(2)} s`, gx + 20, gy + 244, { readout: true, size: 12, font: "mono", color: pal.ink });
    pg.text(`ᾱ = ${m.alpha.toFixed(2)} · ${pg.L("STI (lin.)", "STI lineal")} = ${sti.toFixed(2)}`, gx + 20, gy + 266, { readout: true, size: 11, font: "mono", color: pal.slate });
    pg.pill(pg.L(m.en, m.es), gx + gw / 2, gy + 286, {
      align: "center",
      fill: finish === "concrete" ? pal.prussian : finish === "wood" ? pal.sienna : pal.verdigris,
      stroke: pal.ruleStrong,
      color: pal.card,
    });
  });
}

// =========================================================================
// A.06: Constructed Wetland Living Filter
// =========================================================================
function a06(pg) {
  let flowMode = "slow"; // slow (3.2 d, the default) or fast (0.8 d, the shortest stay the article covers)
  let pulseProgress = 0.88; // 0..1 across x
  let running = false;

  const droplets = Array.from({ length: 42 }, (_, i) => ({
    offset: (i * 0.023) % 0.24,
    yFrac: ((i * 37) % 100) / 100,
    size: 2.5 + (i % 3) * 1.1,
  }));

  pg.addToggleGroup({
    options: [
      { id: "slow", labelEn: "Slow Flow (3.2 days)", labelEs: "Flujo Lento (3.2 días)" },
      { id: "fast", labelEn: "Fast Flow (0.8 days)", labelEs: "Flujo Rápido (0.8 días)" },
    ],
    value: flowMode,
    onChange: (next) => {
      flowMode = next;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Send Water Pulse",
    labelEs: "Enviar Pulso de Agua",
    accent: true,
    onClick: () => {
      if (pg.reducedMotion()) {
        pulseProgress = 1.0;
        running = false;
      } else {
        pulseProgress = 0.02;
        running = true;
      }
      syncInsight();
    },
  });

  // Percent of the organic load removed after a fraction p of the stay, by the article's model:
  // C = C* + (C_in − C*)·e^(−k·τ), with C_in = 140 mg/L, C* = 3 mg/L and k = 1.12 per day (assumed values).
  function removed(p) {
    const days = (flowMode === "slow" ? 3.2 : 0.8) * clamp(p, 0, 1);
    return Math.round(100 * (1 - (3 + 137 * Math.exp(-1.12 * days)) / 140));
  }

  function syncInsight() {
    const now = removed(pulseProgress);
    const end = removed(1);
    const done = pulseProgress >= 1;
    if (flowMode === "slow") {
      pg.setInsight(
        `Slow flow (3.2 days) gives the microbes on gravel and roots time to eat the organic load. ${done ? "" : `${now}% is gone so far. `}At the outlet, ${end}% is gone (model).`,
        `El flujo lento (3.2 días) da tiempo a los microbios de la grava y las raíces de comerse la carga orgánica. ${done ? "" : `Hasta aquí ya desapareció ${now}%. `}A la salida, desapareció ${end}% (modelo).`
      );
    } else {
      pg.setInsight(
        `Fast flow (0.8 days) rushes past the microbes. ${done ? "" : `${now}% of the organic load is gone so far. `}At the outlet, only ${end}% of the load is gone (model).`,
        `El flujo rápido (0.8 días) casi no da tiempo a los microbios. ${done ? "" : `Hasta aquí ya desapareció ${now}% de la carga orgánica. `}A la salida, solo desapareció ${end}% (modelo).`
      );
    }
  }
  syncInsight();

  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    if (running && dt > 0 && !pg.reducedMotion()) {
      const rate = flowMode === "slow" ? 0.19 : 0.44;
      pulseProgress += rate * dt;
      if (pulseProgress >= 1.0) {
        pulseProgress = 1.0;
        running = false;
      }
      syncInsight();
    }

    pg.text(
      pg.L("ORGANIC LOAD REMOVED AT EACH STEP · MORE TIME, CLEANER WATER", "CARGA ORGÁNICA ELIMINADA EN CADA PASO · MÁS TIEMPO, AGUA MÁS LIMPIA"),
      pg.W / 2,
      22,
      { align: "center", size: 11, color: pal.slate }
    );

    const x0 = 56;
    const xEnd = 704;
    const wTot = xEnd - x0;
    const stages = [
      { x: x0, w: wTot * 0.25, en: "1. Gravel Bed", es: "1. Lecho de Grava" },
      { x: x0 + wTot * 0.25, w: wTot * 0.28, en: "2. Reed Roots", es: "2. Raíces de Carrizo" },
      { x: x0 + wTot * 0.53, w: wTot * 0.25, en: "3. Biofilm", es: "3. Biopelícula" },
      { x: x0 + wTot * 0.78, w: wTot * 0.22, en: "4. Outlet Gravel", es: "4. Grava de Salida" },
    ];

    // Trough bed & background gradient from muddy amber to clear teal
    const topY = 148;
    const botY = 308;
    pg.roundRect(x0 - 6, topY - 4, wTot + 12, botY - topY + 12, 8, pal.deep, pal.ruleStrong, 2);

    // Water gradient reflecting current mode
    c2d.save();
    const wGrad = c2d.createLinearGradient(x0, 0, xEnd, 0);
    wGrad.addColorStop(0, "rgba(146, 94, 46, 0.52)");
    wGrad.addColorStop(0.55, flowMode === "slow" ? "rgba(24, 92, 75, 0.34)" : "rgba(156, 118, 62, 0.44)");
    wGrad.addColorStop(1, flowMode === "slow" ? "rgba(138, 200, 255, 0.36)" : "rgba(140, 128, 92, 0.38)");
    c2d.fillStyle = wGrad;
    c2d.fillRect(x0, topY + 12, wTot, botY - topY - 12);
    c2d.restore();

    // Stage 1: Gravel stones
    for (let i = 0; i < 24; i++) {
      const gx = stages[0].x + 14 + (i % 6) * 24 + ((i * 7) % 9);
      const gy = topY + 34 + Math.floor(i / 6) * 30 + ((i * 5) % 8);
      pg.circle(gx, gy, 7 + (i % 3) * 2, pal.mortar, pal.ruleStrong, 1.2);
    }

    // Stage 2: Reeds above & root mesh below
    for (let r = 0; r < 7; r++) {
      const rx = stages[1].x + 18 + r * 24;
      const sway = Math.sin(r * 1.3) * 6;
      pg.line(rx, topY + 12, rx + sway, 58 + (r % 2) * 14, pal.verdigris, 2.8);
      pg.roundRect(rx + sway - 3, 52 + (r % 2) * 14, 6, 16, 3, pal.sienna, pal.ink, 1);
      // Roots extending into gravel water
      pg.line(rx, topY + 14, rx - 8, topY + 86, pal.sienna, 1.2);
      pg.line(rx, topY + 14, rx + 9, topY + 98, pal.sienna, 1.2);
      pg.line(rx, topY + 46, rx + 14, topY + 122, pal.sienna, 1);
    }

    // Stage 3: Biofilm colonized porous spheres
    for (let i = 0; i < 16; i++) {
      const bx = stages[2].x + 20 + (i % 4) * 36;
      const by = topY + 36 + Math.floor(i / 4) * 30;
      pg.circle(bx, by, 9, pal.verdigris, pal.ink, 1);
      pg.circle(bx - 3, by - 2, 2.5, pal.card, null, 0);
    }

    // Stage 4: Outlet gravel
    for (let i = 0; i < 16; i++) {
      const gx = stages[3].x + 20 + (i % 4) * 33 + ((i * 7) % 9);
      const gy = topY + 34 + Math.floor(i / 4) * 30 + ((i * 5) % 8);
      pg.circle(gx, gy, 7 + (i % 3) * 2, pal.mortar, pal.ruleStrong, 1.2);
    }

    // Stage dividers and the share removed by the end of each stage, once the pulse has passed it
    stages.forEach((st, idx) => {
      if (idx > 0) pg.line(st.x, topY, st.x, botY, pal.ruleStrong, 1.5, [4, 4]);
      const val = removed(Math.min(pulseProgress, (st.x + st.w - x0) / wTot));
      const entered = pulseProgress >= (st.x - x0) / wTot;
      const cxMid = st.x + st.w / 2;
      pg.text(pg.L(st.en, st.es), cxMid, botY + 24, { align: "center", size: 11, color: pal.ink });
      const ok = val >= 85;
      pg.pill(entered ? `${val}%` : "—", cxMid, botY + 48, {
        readout: [st.en, st.es],
        align: "center",
        fill: !entered ? pal.card : ok ? pal.verdigris : val >= 50 ? pal.sienna : pal.minium,
        stroke: pal.ruleStrong,
        color: entered ? pal.card : pal.ink,
      });
    });

    // Animated muddy-to-clear pulse front
    const frontX = x0 + pulseProgress * wTot;
    droplets.forEach((d) => {
      const px = clamp(frontX - d.offset * wTot, x0, xEnd);
      const localProg = (px - x0) / wTot;
      const py = topY + 26 + d.yFrac * (botY - topY - 46);
      const cleanFrac = removed(localProg) / 100;
      const col = cleanFrac < 0.32 ? "#92400e" : cleanFrac < 0.65 ? pal.sienna : pal.prussian;
      pg.circle(px, py, d.size * (1 - 0.35 * cleanFrac), col, null, 0);
    });

    pg.line(frontX, topY - 8, frontX, botY + 6, pal.ink, 2.2, [5, 3]);
    const gone = removed(pulseProgress);
    pg.pill(
      pg.L(`Removed so far: ${gone}%`, `Eliminado hasta aquí: ${gone}%`),
      clamp(frontX, 110, pg.W - 110),
      128,
      { align: "center", fill: pal.card, stroke: pal.ink, color: pal.ink }
    );
  });
}

// =========================================================================
// A.07: Luis Barragán Courtyard Light & Color Atelier
// =========================================================================
function a07(pg) {
  const pigments = [
    { id: "rosa", hex: "#d81b60", en: "Rosa Mexicano", es: "Rosa Mexicano", ks: 0.65, warmth: 1.0 },
    { id: "ochre", hex: "#d97706", en: "Ochre", es: "Ocre", ks: 0.45, warmth: 0.88 },
    { id: "cobalt", hex: "#1d4ed8", en: "Cobalt", es: "Cobalto", ks: 1.35, warmth: -0.65 },
    { id: "limestone", hex: "#e7dfd1", en: "Limestone", es: "Caliza", ks: 0.08, warmth: 0.18 },
  ];

  let wallIdx = [0, 1, 2]; // Left: Rosa Mexicano, Back: Ochre, Right: Cobalt
  let sunAz = -0.45; // -1 (left) to +1 (right)
  let sunElev = 42;  // 18..76 degrees
  let draggingSun = false;

  const leftPoly = [[66, 72], [218, 116], [218, 256], [66, 344]];
  const backPoly = [[218, 92], [542, 92], [542, 256], [218, 256]];
  const rightPoly = [[542, 134], [694, 116], [694, 344], [542, 256]];
  const floorPoly = [[66, 344], [218, 256], [542, 256], [694, 344]];
  const poolPoly = [[264, 276], [520, 276], [592, 330], [234, 330]];

  const wallPolys = [leftPoly, backPoly, rightPoly];
  // 2D horizontal-plane surface normal proxies (x, z_out)
  const wallNormals = [
    [0.86, 0.50],  // Left wall faces right & forward
    [0.0, 1.0],    // Back wall faces forward
    [-0.86, 0.50], // Right wall faces left & forward
  ];

  const elevSlider = pg.addRange({
    labelEn: "Sun Elevation",
    labelEs: "Altura del Sol",
    min: 18,
    max: 76,
    step: 1,
    value: sunElev,
    formatValue: (v) => `${Math.round(v)}°`,
    onInput: (v) => {
      sunElev = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Reset Barragán Palette",
    labelEs: "Paleta Original",
    onClick: () => {
      wallIdx = [0, 1, 2];
      sunAz = -0.45;
      sunElev = 42;
      elevSlider.setValue(sunElev);
      syncInsight();
    },
  });

  function kubelkaMunk(ks) {
    return Math.max(0.05, 1 + ks - Math.sqrt(ks * ks + 2 * ks));
  }

  function calcBounce() {
    const elRad = (sunElev * Math.PI) / 180;
    const sx = sunAz * Math.cos(elRad);
    const sz = Math.max(0.18, 0.55 * Math.cos(elRad));
    const sy = Math.sin(elRad);

    let rMix = 0;
    let gMix = 0;
    let bMix = 0;
    let weightSum = 0;
    let warmth = 0;

    const wallIrr = wallIdx.map((pIdx, w) => {
      const p = pigments[pIdx];
      const n = wallNormals[w];
      const direct = Math.max(0, n[0] * sx + n[1] * sz) * (0.45 + 0.55 * sy);
      const rInf = kubelkaMunk(p.ks);
      const bounce = (0.25 + direct) * rInf;
      const rgb = hexToRgb(p.hex);
      rMix += rgb[0] * bounce;
      gMix += rgb[1] * bounce;
      bMix += rgb[2] * bounce;
      weightSum += bounce;
      warmth += p.warmth * bounce;
      return { direct, rInf, bounce };
    });

    const avgRgb = weightSum > 0
      ? [rMix / weightSum, gMix / weightSum, bMix / weightSum]
      : [231, 223, 209];
    const meanRinf = wallIrr.reduce((a, b) => a + b.rInf, 0) / 3;
    const bounceGainPct = (1 / Math.max(0.2, 1 - meanRinf * 0.61) - 1) * 100;
    const warmthScore = weightSum > 0 ? warmth / weightSum : 0;

    return { wallIrr, avgRgb, meanRinf, bounceGainPct, warmthScore };
  }

  function syncInsight() {
    const { bounceGainPct, warmthScore } = calcBounce();
    const toneEn = warmthScore > 0.35 ? "warm glowing" : warmthScore < -0.15 ? "serene cool" : "luminous balanced";
    const toneEs = warmthScore > 0.35 ? "resplandor cálido" : warmthScore < -0.15 ? "sombra serena y fría" : "luz equilibrada";
    pg.setInsight(
      `Bounce interreflection adds +${bounceGainPct.toFixed(0)}% courtyard light (${toneEn}) — click any wall to repaint or drag the sun.`,
      `La interreflexión añade +${bounceGainPct.toFixed(0)}% de luz al patio (${toneEs}) — haz clic en cualquier muro o mueve el sol.`
    );
  }
  syncInsight();

  function setSunFromPt(pt) {
    sunAz = clamp((pt.x - pg.W / 2) / 300, -0.98, 0.98);
    sunElev = clamp(Math.round(78 - ((pt.y - 26) / 110) * 58), 18, 76);
    elevSlider.setValue(sunElev);
    syncInsight();
  }

  pg.onPointer({
    down: (pt) => {
      const sunX = pg.W / 2 + sunAz * 270;
      const sunY = 46 + ((76 - sunElev) / 58) * 52;
      const onSun = Math.hypot(pt.x - sunX, pt.y - sunY) < 34;
      const onAnyWall = wallPolys.some((p) => pointInPoly(pt.x, pt.y, p));
      if (onSun || (!onAnyWall && pt.y < 140)) {
        draggingSun = true;
        setSunFromPt(pt);
      }
    },
    move: (pt, active) => {
      if (active && draggingSun) setSunFromPt(pt);
    },
    up: () => {
      draggingSun = false;
    },
    click: (pt) => {
      if (draggingSun) return;
      for (let w = 0; w < 3; w++) {
        if (pointInPoly(pt.x, pt.y, wallPolys[w])) {
          wallIdx[w] = (wallIdx[w] + 1) % pigments.length;
          syncInsight();
          return;
        }
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "1" || ev.key === "2" || ev.key === "3") {
      const w = parseInt(ev.key, 10) - 1;
      wallIdx[w] = (wallIdx[w] + 1) % pigments.length;
      syncInsight();
      return true;
    }
    if (ev.key === "ArrowLeft") { sunAz = clamp(sunAz - 0.12, -0.98, 0.98); syncInsight(); return true; }
    if (ev.key === "ArrowRight") { sunAz = clamp(sunAz + 0.12, -0.98, 0.98); syncInsight(); return true; }
    if (ev.key === "ArrowUp") { sunElev = clamp(sunElev + 4, 18, 76); elevSlider.setValue(sunElev); syncInsight(); return true; }
    if (ev.key === "ArrowDown") { sunElev = clamp(sunElev - 4, 18, 76); elevSlider.setValue(sunElev); syncInsight(); return true; }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    const { wallIrr, avgRgb, meanRinf, bounceGainPct, warmthScore } = calcBounce();

    // Sky backdrop above walls
    c2d.save();
    const skyGrad = c2d.createLinearGradient(0, 0, 0, 256);
    skyGrad.addColorStop(0, pal.dark ? "#0e1d36" : "#bfdbfe");
    skyGrad.addColorStop(1, pal.dark ? "#1e293b" : "#fef3c7");
    c2d.fillStyle = skyGrad;
    c2d.fillRect(28, 34, pg.W - 56, 224);
    c2d.restore();

    pg.text(
      pg.L("CLICK ANY WALL TO REPAINT · DRAG SUN ACROSS SKY", "HAZ CLIC EN UN MURO PARA PINTARLO · ARRASTRA EL SOL POR EL CIELO"),
      pg.W / 2,
      22,
      { align: "center", size: 11, color: pal.slate }
    );

    // Draggable sun
    const sunX = pg.W / 2 + sunAz * 270;
    const sunY = 46 + ((76 - sunElev) / 58) * 52;
    pg.circle(sunX, sunY, 17, "#fde047", "#d97706", 2);
    pg.text("☀", sunX, sunY + 1, { align: "center", baseline: "middle", size: 14, color: "#92400e" });

    // Courtyard terrace stone floor + Kubelka-Munk bounce tint
    fillPoly(c2d, floorPoly, pal.dark ? "#2c251d" : "#e5dccb", pal.ruleStrong, 1.5);
    fillPoly(c2d, floorPoly, rgba(avgRgb, 0.24), null, 0);

    // Angled real-time wall shadows projected onto courtyard floor
    const shadowScale = clamp(1.35 - sunElev / 78, 0.22, 1.15);
    const sxShift = -sunAz * 170 * shadowScale;
    const syShift = 44 * shadowScale;
    c2d.save();
    c2d.beginPath();
    c2d.moveTo(floorPoly[0][0], floorPoly[0][1]);
    floorPoly.forEach((p) => c2d.lineTo(p[0], p[1]));
    c2d.closePath();
    c2d.clip();

    // Left wall cast shadow when sun is on the left
    if (sunAz < 0.2) {
      fillPoly(
        c2d,
        [[66, 344], [218, 256], [218 + Math.max(24, sxShift), 256 + syShift], [66 + Math.max(24, sxShift), 344]],
        "rgba(20, 17, 14, 0.24)",
        null,
        0
      );
    }
    // Right wall cast shadow when sun is on the right
    if (sunAz > -0.2) {
      fillPoly(
        c2d,
        [[542, 256], [694, 344], [694 + Math.min(-24, sxShift), 344], [542 + Math.min(-24, sxShift), 256 + syShift]],
        "rgba(20, 17, 14, 0.24)",
        null,
        0
      );
    }
    c2d.restore();

    // Reflecting pool (Espejo de Agua) with reflected back-wall + bounce tint
    fillPoly(c2d, poolPoly, pal.dark ? "#0f2d4c" : "#60a5fa", pal.ink, 1.4);
    fillPoly(c2d, poolPoly, rgba(avgRgb, 0.30), null, 0);
    // Subtle water ripples
    for (let r = 0; r < 3; r++) {
      const ry = 292 + r * 14;
      pg.line(288 + r * 10, ry, 495 - r * 8, ry, "rgba(255,255,255,0.45)", 1.3);
    }

    // Draw the 3 Barragán walls with direct-light shading
    wallPolys.forEach((poly, w) => {
      const pig = pigments[wallIdx[w]];
      const irr = wallIrr[w];
      fillPoly(c2d, poly, pig.hex, pal.ink, 1.8);
      // Shade poorly lit faces slightly
      if (irr.direct < 0.28) {
        fillPoly(c2d, poly, `rgba(18, 14, 12, ${(0.34 - irr.direct).toFixed(2)})`, null, 0);
      } else {
        fillPoly(c2d, poly, `rgba(255, 248, 225, ${(irr.direct * 0.16).toFixed(2)})`, null, 0);
      }
      // Label on each wall
      const cxW = poly.reduce((s, p) => s + p[0], 0) / 4;
      const cyW = poly.reduce((s, p) => s + p[1], 0) / 4;
      const txtCol = pig.id === "limestone" ? "#1c1814" : "#fbf8f1";
      pg.text(pg.L(pig.en, pig.es), cxW, cyW, { align: "center", size: 11, color: txtCol });
    });

    // Reflected bounce rays from sunlit wall onto floor/pool (halo for high contrast)
    wallPolys.forEach((poly, w) => {
      if (wallIrr[w].direct > 0.34) {
        const cxW = poly.reduce((s, p) => s + p[0], 0) / 4;
        const cyW = poly.reduce((s, p) => s + p[1], 0) / 4;
        pg.arrow(cxW, cyW + 26, 392, 304, pal.card, 4.4, 9);
        pg.arrow(cxW, cyW + 26, 392, 304, pigments[wallIdx[w]].hex, 2.4, 7);
      }
    });

    // Live Kubelka-Munk readout badge
    const warmStr = warmthScore > 0.35
      ? pg.L("Warm Radiance", "Resplandor Cálido")
      : warmthScore < -0.15
        ? pg.L("Cool Serenity", "Serenidad Fría")
        : pg.L("Balanced Glow", "Brillo Equilibrado");
    pg.pill(
      `K-M R∞ = ${meanRinf.toFixed(2)} · +${bounceGainPct.toFixed(0)}% ${pg.L("Bounce", "Rebote")} · ${warmStr}`,
      pg.W / 2,
      374,
      { align: "center", fill: pal.card, stroke: pal.ruleStrong, color: pal.ink }
    );
  });
}

// =========================================================================
// A.08: Daytime Radiative Sky-Cooling Roof
// =========================================================================
function a08(pg) {
  const skins = {
    asphalt: {
      rSol: 0.08,
      eps: 0.90,
      en: "Dark Asphalt",
      es: "Asfalto Oscuro",
      fill: "#262930",
      stroke: "#525866",
      text: "#f3ede2",
    },
    white: {
      rSol: 0.85,
      eps: 0.88,
      en: "White Paint",
      es: "Pintura Blanca",
      fill: "#f5f4ef",
      stroke: "#94a3b8",
      text: "#1c1814",
    },
    photonic: {
      rSol: 0.97,
      eps: 0.95,
      en: "8–13 μm Photonic",
      es: "Emisor Fotónico 8–13 μm",
      fill: "#e0f2fe",
      stroke: "#0284c7",
      text: "#0c4a6e",
    },
  };

  let skin = "photonic";

  pg.addToggleGroup({
    options: [
      { id: "asphalt", labelEn: "Dark Asphalt", labelEs: "Asfalto Oscuro" },
      { id: "white", labelEn: "White Paint", labelEs: "Pintura Blanca" },
      { id: "photonic", labelEn: "Photonic 8–13 μm", labelEs: "Fotónico 8–13 μm" },
    ],
    value: skin,
    onChange: (next) => {
      skin = next;
      syncInsight();
    },
  });

  function calcThermal() {
    const s = skins[skin];
    const pSun = (1 - s.rSol) * 1000;
    const pSky = 116.4 * (s.eps / 0.95);
    const pNet = pSky - pSun;
    const dT = clamp(-pNet / 20.0, -7.5, 46.0);
    const tAir = 32.0;
    const tRoof = tAir + dT;
    return { s, pSun, pSky, pNet, dT, tAir, tRoof };
  }

  function syncInsight() {
    const { dT, pNet } = calcThermal();
    if (dT < 0) {
      pg.setInsight(
        `Photonic film reflects 97% of noon sun while beaming ${pNet.toFixed(1)} W/m² net IR out the 8–13 μm window: ${Math.abs(dT).toFixed(1)} °C below air!`,
        `La película fotónica refleja 97% del sol y emite ${pNet.toFixed(1)} W/m² netos por la ventana 8–13 μm: ¡${Math.abs(dT).toFixed(1)} °C bajo el aire!`
      );
    } else {
      pg.setInsight(
        `Absorbed sunlight overwhelms infrared emission — roof sits +${dT.toFixed(1)} °C warmer than ambient air.`,
        `El sol absorbido supera la emisión infrarroja: el techo queda +${dT.toFixed(1)} °C más caliente que el aire ambiente.`
      );
    }
  }
  syncInsight();

  pg.startLoop((_, elapsed) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    const { s, pSun, pSky, pNet, dT, tAir, tRoof } = calcThermal();
    const phase = pg.reducedMotion() ? 0.35 : (elapsed * 0.9) % 1;

    // Deep space band (top)
    c2d.save();
    c2d.fillStyle = pal.dark ? "#090f1d" : "#0f172a";
    c2d.fillRect(34, 24, 444, 52);
    c2d.restore();
    pg.text(pg.L("DEEP SPACE HEAT SINK (3 K)", "ESPACIO PROFUNDO (3 K)"), 256, 54, { align: "center", size: 11, color: "#bae6fd" });

    // Atmospheric window layer (8-13 um clear corridor in center)
    c2d.save();
    c2d.fillStyle = pal.dark ? "rgba(148, 163, 184, 0.18)" : "rgba(148, 163, 184, 0.25)";
    c2d.fillRect(34, 78, 130, 44);
    c2d.fillRect(348, 78, 130, 44);
    c2d.fillStyle = pal.dark ? "rgba(56, 189, 248, 0.14)" : "rgba(56, 189, 248, 0.18)";
    c2d.fillRect(164, 78, 184, 44);
    c2d.restore();
    pg.text(pg.L("8–13 μm SKY WINDOW", "VENTANA ATMOSFÉRICA 8–13 μm"), 256, 104, {
      align: "center",
      size: 10,
      color: pal.prussian,
    });

    // Sun in upper left
    pg.circle(86, 148, 20, "#fde047", "#d97706", 2);
    pg.text("1000 W/m²", 86, 182, { align: "center", size: 10, color: pal.sienna });

    // Roof assembly
    pg.roundRect(74, 290, 364, 54, 6, pal.deep, pal.ruleStrong, 1.8);
    pg.roundRect(74, 274, 364, 20, 4, s.fill, s.stroke, 2);
    pg.text(pg.L(s.en, s.es), 256, 285, { align: "center", baseline: "middle", size: 11, color: s.text });
    pg.text(pg.L(`Ambient Air: ${tAir.toFixed(1)} °C`, `Aire Ambiente: ${tAir.toFixed(1)} °C`), 256, 364, {
      align: "center",
      size: 11,
      color: pal.slate,
    });

    // Animated incoming yellow solar rays & reflected solar rays
    for (let i = 0; i < 4; i++) {
      const rx = 128 + i * 44;
      const hitY = 274;
      const sx0 = 98 + i * 8;
      const sy0 = 160;
      const px = lerp(sx0, rx, phase);
      const py = lerp(sy0, hitY, phase);
      pg.line(sx0, sy0, rx, hitY, "rgba(250, 204, 21, 0.35)", 2);
      pg.circle(px, py, 3.8, "#facc15", null, 0);

      // Reflected ray scaled by solar reflectance R_sol
      if (s.rSol > 0.25) {
        const refX = rx + 58;
        const refY = hitY - 96 * s.rSol;
        c2d.save();
        c2d.globalAlpha = clamp(s.rSol, 0.2, 0.95);
        pg.arrow(rx, hitY, refX, refY, "#eab308", 2.2, 7);
        c2d.restore();
      }
    }

    // Animated upward cyan 8-13 um infrared rays beaming through sky window
    for (let j = 0; j < 5; j++) {
      const ix = 188 + j * 34;
      const waveOff = ((phase + j * 0.2) % 1);
      const yBeam = lerp(270, 56, waveOff);
      c2d.save();
      c2d.strokeStyle = "#22d3ee";
      c2d.lineWidth = 2.4;
      c2d.beginPath();
      for (let yy = 270; yy >= 68; yy -= 6) {
        const xx = ix + Math.sin((yy - yBeam) * 0.16) * 4;
        if (yy === 270) c2d.moveTo(xx, yy);
        else c2d.lineTo(xx, yy);
      }
      c2d.stroke();
      c2d.restore();
      pg.arrow(ix, 82, ix, 54, "#06b6d4", 2, 7);
    }

    // Right energy balance & ΔT panel
    pg.roundRect(502, 26, 224, 342, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("RADIATIVE BALANCE", "BALANCE RADIATIVO"), 614, 52, { align: "center", size: 12, color: pal.ink });
    pg.text(pg.L(`Solar Gain: ${pSun.toFixed(0)} W/m²`, `Calor Solar: ${pSun.toFixed(0)} W/m²`), 520, 88, { readout: true, size: 11, font: "mono", color: pal.sienna });
    pg.text(pg.L(`8–13 μm Out: ${pSky.toFixed(0)} W/m²`, `Emisión IR: ${pSky.toFixed(0)} W/m²`), 520, 114, { readout: true, size: 11, font: "mono", color: pal.prussian });
    const netSign = pNet > 0 ? "+" : "";
    pg.text(pg.L(`Net Cooling: ${netSign}${pNet.toFixed(1)} W/m²`, `Enfriam. Neto: ${netSign}${pNet.toFixed(1)} W/m²`), 520, 140, {
      readout: true,
      size: 11,
      font: "mono",
      color: pNet > 0 ? pal.verdigris : pal.minium,
    });

    // Roof temperature thermometer visual
    pg.line(520, 162, 706, 162, pal.rule, 1);
    const dtSign = dT > 0 ? "+" : "−";
    pg.text(pg.L(`Roof: ${tRoof.toFixed(1)} °C`, `Techo: ${tRoof.toFixed(1)} °C`), 614, 198, { readout: true, align: "center", size: 17, color: dT < 0 ? pal.verdigris : pal.minium });
    pg.text(`${dtSign}${Math.abs(dT).toFixed(1)} °C ${pg.L("vs Air", "vs Aire")}`, 614, 226, {
      align: "center",
      size: 13,
      font: "mono",
      color: dT < 0 ? pal.verdigris : pal.minium,
    });

    // Delta-T bar centered on ambient 0 line
    const barBaseY = 290;
    pg.line(542, barBaseY, 686, barBaseY, pal.ink, 1.5);
    const barH = clamp(Math.abs(dT) * 1.15, 6, 48);
    if (dT < 0) {
      pg.roundRect(592, barBaseY, 44, barH, 4, pal.verdigris, pal.ink, 1.2);
      pg.text(pg.L("BELOW AIR", "BAJO AIRE"), 614, barBaseY + barH + 16, { align: "center", size: 10, color: pal.verdigris });
    } else {
      pg.roundRect(592, barBaseY - barH, 44, barH, 4, pal.minium, pal.ink, 1.2);
      pg.text(pg.L("ABOVE AIR", "SOBRE AIRE"), 614, barBaseY - barH - 8, { align: "center", size: 10, color: pal.minium });
    }
  });
}

// =========================================================================
// A.09: Zero-Motor Hygroscopic Timber Skin
// =========================================================================
function a09(pg) {
  if (pg.canvas && typeof pg.canvas.hasAttribute === "function" && !pg.canvas.hasAttribute("tabindex")) {
    pg.canvas.setAttribute("tabindex", "0");
  }

  let targetRh = 30;
  let currentRh = 30;
  const geomF = 3180.0 / 6881.0; // exact f(m = 2, n = 10.6) from Timoshenko (1925)
  const deltaAlpha = 0.0032 - 0.00012; // assumed European beech (alpha_T - alpha_L) per %MC

  const drops = Array.from({ length: 24 }, (_, i) => ({
    x: 56 + ((i * 53) % 390),
    y: 44 + ((i * 61) % 280),
  }));

  function computeBilayer(rhVal) {
    const rh = clamp(rhVal, 25, 95);
    const wetFrac = (rh - 25) / 70; // 0 = 25% RH dry open, 1 = 95% RH wet flat
    const mcPct = 6.0 + 7.0 * wetFrac; // 6.0%..13.0% below fiber saturation (35% RH -> dMc = 6.0% -> kappa = 1.42 m^-1)
    const dMcDesorp = Math.max(0.0, 13.0 - mcPct);
    const kappa = (geomF * deltaAlpha * dMcDesorp) / 0.006;
    const openDeg = lerp(62, 5, wetFrac);
    const curlAmt = lerp(1.0, 0.08, wetFrac);
    return { rh, wetFrac, mcPct, dMcDesorp, kappa, openDeg, curlAmt };
  }

  const modeToggle = pg.addToggleGroup({
    options: [
      { id: "dry", labelEn: "Dry Sun (30% RH)", labelEs: "Sol Seco (30% HR)" },
      { id: "rain", labelEn: "Rainstorm (92% RH)", labelEs: "Lluvia (92% HR)" },
    ],
    value: "dry",
    onChange: (next) => {
      targetRh = next === "dry" ? 30 : 92;
      rhSlider.setValue(targetRh);
      if (pg.reducedMotion && pg.reducedMotion()) currentRh = targetRh;
      syncInsight();
    },
  });

  const rhSlider = pg.addRange({
    labelEn: "Humidity",
    labelEs: "Humedad",
    min: 25,
    max: 95,
    step: 1,
    value: targetRh,
    formatValue: (v, isEs) => `${Math.round(v)}% ${isEs ? "HR" : "RH"}`,
    onInput: (v) => {
      targetRh = clamp(Math.round(v), 25, 95);
      if (pg.reducedMotion && pg.reducedMotion()) currentRh = targetRh;
      modeToggle.setValue(targetRh >= 60 ? "rain" : "dry");
      syncInsight();
    },
  });

  function syncInsight() {
    const st = computeBilayer(targetRh);
    if (st.rh < 60) {
      pg.setInsight(
        `Low humidity (${Math.round(st.rh)}% RH, model ΔMC = ${st.dMcDesorp.toFixed(1)}%) dries the active beech ply, curling louvers open (κ = ${st.kappa.toFixed(2)} m⁻¹) with zero motors.`,
        `La baja humedad (${Math.round(st.rh)}% HR, ΔMC modelo = ${st.dMcDesorp.toFixed(1)}%) seca la capa activa de haya y abre las celosías (κ = ${st.kappa.toFixed(2)} m⁻¹) sin motores.`
      );
    } else {
      pg.setInsight(
        `High moisture (${Math.round(st.rh)}% RH, model ΔMC = ${st.dMcDesorp.toFixed(1)}%) swells the active beech ply toward its wet-bonded state (κ = ${st.kappa.toFixed(2)} m⁻¹), closing the fins.`,
        `La humedad alta (${Math.round(st.rh)}% HR, ΔMC modelo = ${st.dMcDesorp.toFixed(1)}%) hincha la capa activa de haya hacia su estado plano (κ = ${st.kappa.toFixed(2)} m⁻¹) y cierra las láminas.`
      );
    }
  }
  syncInsight();

  if (typeof pg.onKey === "function") {
    pg.onKey((ev) => {
      if (ev.key === "ArrowRight" || ev.key === "ArrowUp") {
        targetRh = clamp(targetRh + 5, 25, 95);
        rhSlider.setValue(targetRh);
        if (pg.reducedMotion && pg.reducedMotion()) currentRh = targetRh;
        modeToggle.setValue(targetRh >= 60 ? "rain" : "dry");
        syncInsight();
        return true;
      }
      if (ev.key === "ArrowLeft" || ev.key === "ArrowDown") {
        targetRh = clamp(targetRh - 5, 25, 95);
        rhSlider.setValue(targetRh);
        if (pg.reducedMotion && pg.reducedMotion()) currentRh = targetRh;
        modeToggle.setValue(targetRh >= 60 ? "rain" : "dry");
        syncInsight();
        return true;
      }
      if (ev.key === "d" || ev.key === "D") {
        targetRh = 30;
        rhSlider.setValue(targetRh);
        if (pg.reducedMotion && pg.reducedMotion()) currentRh = targetRh;
        modeToggle.setValue("dry");
        syncInsight();
        return true;
      }
      if (ev.key === "r" || ev.key === "R") {
        targetRh = 92;
        rhSlider.setValue(targetRh);
        if (pg.reducedMotion && pg.reducedMotion()) currentRh = targetRh;
        modeToggle.setValue("rain");
        syncInsight();
        return true;
      }
      return false;
    });
  }

  pg.startLoop((dt) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    if (dt > 0 && !(pg.reducedMotion && pg.reducedMotion())) {
      currentRh += (targetRh - currentRh) * Math.min(1, dt * 4.5);
    } else {
      currentRh = targetRh;
    }

    const { wetFrac, kappa, openDeg, curlAmt } = computeBilayer(currentRh);

    pg.text(
      pg.L("BILAYER BEECH LOUVERS · ZERO MOTORS · ZERO WIRES", "CELOSÍAS BICAPA DE HAYA · CERO MOTORES · CERO CABLES"),
      pg.W / 2,
      22,
      { align: "center", size: 11, color: pal.slate }
    );

    // Interior room backdrop on left
    pg.roundRect(38, 44, 158, 306, 6, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("INTERIOR", "INTERIOR"), 117, 70, { align: "center", size: 11, color: pal.slate });

    // Sunbeams passing through when open
    if (openDeg > 20) {
      c2d.save();
      c2d.fillStyle = `rgba(251, 191, 36, ${((openDeg - 15) / 140).toFixed(2)})`;
      for (let i = 0; i < 4; i++) {
        const yB = 96 + i * 62;
        c2d.beginPath();
        c2d.moveTo(222, yB - 14);
        c2d.lineTo(196, yB);
        c2d.lineTo(74, yB + 40);
        c2d.lineTo(74, yB + 22);
        c2d.closePath();
        c2d.fill();
      }
      c2d.restore();
    }

    // Timber louver frame at x = 210
    pg.line(210, 44, 210, 350, pal.ruleStrong, 3);

    // Draw 5 bilayer curved wooden fins
    for (let f = 0; f < 5; f++) {
      const anchorY = 76 + f * 58;
      const finLen = 58;
      const tipX = 210 + Math.sin((openDeg * Math.PI) / 180) * finLen;
      const tipY = anchorY + Math.cos((openDeg * Math.PI) / 180) * finLen;
      const ctrlX = 210 + Math.sin((openDeg * Math.PI) / 180) * finLen * 0.42 + curlAmt * 18;
      const ctrlY = anchorY + finLen * 0.46;

      c2d.save();
      c2d.beginPath();
      c2d.moveTo(210, anchorY);
      c2d.quadraticCurveTo(ctrlX + 3, ctrlY - 2, tipX + 3, tipY);
      c2d.strokeStyle = "#d99b52";
      c2d.lineWidth = 4.5;
      c2d.lineCap = "round";
      c2d.stroke();

      c2d.beginPath();
      c2d.moveTo(210, anchorY);
      c2d.quadraticCurveTo(ctrlX - 2, ctrlY + 1, tipX - 1, tipY + 1);
      c2d.strokeStyle = pal.dark ? "#a67449" : "#6b4423";
      c2d.lineWidth = 3.2;
      c2d.stroke();
      c2d.restore();

      pg.circle(210, anchorY, 4, pal.ink, pal.card, 1.2);
    }

    // Weather outside (x = 240..448)
    if (currentRh < 60) {
      pg.circle(394, 86, 20, "#fde047", "#d97706", 2);
      pg.text(pg.L("DRY SUN", "SOL SECO"), 394, 122, { align: "center", size: 10, color: pal.sienna });
    } else {
      drops.forEach((d) => {
        if (dt > 0 && !(pg.reducedMotion && pg.reducedMotion())) {
          d.y += 170 * dt;
          if (d.y > 346) d.y = 48;
        }
        if (d.x > 224 && d.x < 444) {
          pg.line(d.x, d.y, d.x - 4, d.y + 11, pal.prussian, 1.8);
        }
      });
      pg.text(pg.L("RAINSTORM", "LLUVIA"), 394, 70, { align: "center", size: 10, color: pal.prussian });
    }

    // Right Bilayer Cross-Section + Metrics Card
    pg.roundRect(472, 44, 256, 306, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("BEECH BILAYER (MODEL)", "BICAPA DE HAYA (MODELO)"), 600, 72, { align: "center", size: 12, color: pal.ink });

    const mx = 524;
    const my = 152;
    const mTipX = mx + 44 + curlAmt * 72;
    const mTipY = my + 24 - curlAmt * 64;
    c2d.save();
    c2d.beginPath();
    c2d.moveTo(mx, my);
    c2d.quadraticCurveTo(mx + 60, my - curlAmt * 18, mTipX, mTipY);
    c2d.strokeStyle = "#d99b52";
    c2d.lineWidth = 9;
    c2d.lineCap = "round";
    c2d.stroke();

    c2d.beginPath();
    c2d.moveTo(mx, my + 5);
    c2d.quadraticCurveTo(mx + 60, my + 5 - curlAmt * 18, mTipX, mTipY + 5);
    c2d.strokeStyle = pal.dark ? "#a67449" : "#6b4423";
    c2d.lineWidth = 6;
    c2d.stroke();
    c2d.restore();

    pg.text(pg.L("Active beech ply (swells)", "Capa activa de haya (se hincha)"), 600, 198, { align: "center", size: 10, color: pal.sienna });
    pg.text(pg.L("Passive lengthwise backing", "Base longitudinal pasiva"), 600, 214, { align: "center", size: 10, color: pal.slate });

    pg.line(492, 232, 708, 232, pal.rule, 1);
    pg.text(pg.L(`Humidity: ${Math.round(currentRh)}% RH`, `Humedad: ${Math.round(currentRh)}% HR`), 500, 256, { readout: true, size: 12, font: "mono", color: pal.ink });
    pg.text(
      pg.L(`κ = ${kappa.toFixed(2)} m⁻¹ · Fin: ${openDeg.toFixed(0)}°`, `κ = ${kappa.toFixed(2)} m⁻¹ · Apertura: ${openDeg.toFixed(0)}°`),
      500,
      280,
      { readout: true, size: 12, font: "mono", color: pal.verdigris }
    );
    pg.text(pg.L("Motor Power: 0 W", "Consumo Motor: 0 W"), 500, 304, { size: 12, font: "mono", color: pal.slate });

    pg.pill(
      currentRh < 60 ? pg.L("CURLED OPEN · DAYLIGHT", "ABIERTA · LUZ NATURAL") : pg.L("FLAT SHUT · SHADED (MODEL)", "PLANA Y CERRADA (MODELO)"),
      600,
      332,
      {
        align: "center",
        fill: currentRh < 60 ? pal.verdigris : pal.prussian,
        stroke: pal.ruleStrong,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// A.10: Direct-Pull Miura-Ori Auxetic Origami
// =========================================================================
function a10(pg) {
  const Nx = 6;
  const Ny = 4;
  const aLen = 52;
  const bLen = 58;
  const alpha = (62 * Math.PI) / 180;
  const lMin = 30.5;
  const lMax = 56.5;

  let lStep = 43.5; // horizontal pitch per cell
  let dragging = false;

  const pullSlider = pg.addRange({
    labelEn: "Pull Width",
    labelEs: "Estirar Ancho",
    min: 0,
    max: 1,
    step: 0.01,
    value: (lStep - lMin) / (lMax - lMin),
    formatValue: (v) => `${Math.round(v * 100)}%`,
    onInput: (v) => {
      lStep = lerp(lMin, lMax, v);
      syncInsight();
    },
  });

  function computeMiura() {
    const L = lStep;
    const Hz = Math.sqrt(Math.max(1, bLen * bLen - L * L));
    const Vx = (aLen * bLen * Math.cos(alpha)) / L;
    const S = Math.sqrt(Math.max(4, aLen * aLen - Vx * Vx));
    const nu = -(Vx * Vx) / (S * S);

    const verts = [];
    const totalW = Nx * L + Vx;
    const totalH = Ny * S;
    const originX = 48 + (380 - totalW) * 0.28;
    const originY = 205 - totalH * 0.5;

    for (let i = 0; i <= Nx; i++) {
      const col = [];
      for (let j = 0; j <= Ny; j++) {
        const px = originX + i * L + (j % 2) * Vx;
        const py = originY + j * S - (i % 2) * Hz * 0.28;
        col.push([px, py, (i % 2) * Hz]);
      }
      verts.push(col);
    }
    return { L, Hz, Vx, S, nu, totalW, totalH, verts, rightX: originX + totalW, originY };
  }

  function syncInsight() {
    const m = computeMiura();
    pg.setInsight(
      `Auxetic Poisson ν = ${m.nu.toFixed(2)}: pulling the right edge wider simultaneously stretches the origami height taller (${Math.round(m.totalH)} px)!`,
      `Poisson auxético ν = ${m.nu.toFixed(2)}: al estirar el borde derecho a lo ancho, ¡la hoja también crece a lo alto (${Math.round(m.totalH)} px)!`
    );
  }
  syncInsight();

  pg.onPointer({
    down: (pt) => {
      if (pt.x < 485) {
        dragging = true;
        const frac = clamp((pt.x - 190) / 215, 0, 1);
        lStep = lerp(lMin, lMax, frac);
        pullSlider.setValue(frac);
        syncInsight();
      }
    },
    move: (pt, active) => {
      if (active && dragging) {
        const frac = clamp((pt.x - 190) / 215, 0, 1);
        lStep = lerp(lMin, lMax, frac);
        pullSlider.setValue(frac);
        syncInsight();
      }
    },
    up: () => {
      dragging = false;
    },
  });

  pg.onKey((ev) => {
    const frac = clamp((lStep - lMin) / (lMax - lMin), 0, 1);
    if (ev.key === "ArrowLeft") {
      const n = Math.max(0, frac - 0.08);
      lStep = lerp(lMin, lMax, n);
      pullSlider.setValue(n);
      syncInsight();
      return true;
    }
    if (ev.key === "ArrowRight") {
      const n = Math.min(1, frac + 0.08);
      lStep = lerp(lMin, lMax, n);
      pullSlider.setValue(n);
      syncInsight();
      return true;
    }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    const m = computeMiura();
    const stretchFrac = (lStep - lMin) / (lMax - lMin);

    pg.text(
      pg.L("DRAG RIGHT EDGE OF ORIGAMI SHEET · AUXETIC (NEGATIVE POISSON)", "ARRASTRA EL BORDE DERECHO DEL ORIGAMI · EXPANSIÓN AUXÉTICA (POISSON NEGATIVO)"),
      pg.W / 2,
      22,
      { align: "center", size: 11, color: pal.slate }
    );

    // Draw parallelogram facets with 3D ridge shading
    for (let i = 0; i < Nx; i++) {
      for (let j = 0; j < Ny; j++) {
        const p00 = m.verts[i][j];
        const p10 = m.verts[i + 1][j];
        const p11 = m.verts[i + 1][j + 1];
        const p01 = m.verts[i][j + 1];
        const lit = i % 2 === 0;
        const fill = lit
          ? (pal.dark ? "#1e3a5f" : "#dbeafe")
          : (pal.dark ? "#2b241d" : "#ede6d6");
        fillPoly(c2d, [p00, p10, p11, p01], fill, pal.prussian, 1.3);
      }
    }

    // Highlight valley & mountain creases
    for (let i = 0; i <= Nx; i++) {
      const col = m.verts[i];
      const ridgeCol = i % 2 === 1 ? pal.minium : pal.prussian;
      for (let j = 0; j < Ny; j++) {
        pg.line(col[j][0], col[j][1], col[j + 1][0], col[j + 1][1], ridgeCol, 2, i % 2 === 0 ? [5, 3] : null);
      }
    }

    // Tactile drag handle on right edge
    const handleX = m.rightX + 8;
    const topY = m.originY;
    const botY = m.originY + m.totalH;
    pg.roundRect(handleX - 6, topY + 6, 16, Math.max(44, m.totalH - 12), 8, pal.minium, pal.ink, 1.5);
    pg.text("◄ ►", handleX + 2, (topY + botY) / 2, { align: "center", baseline: "middle", size: 9, color: pal.card });

    // Vertical & horizontal dimension arrows on Miura-ori
    pg.arrow(32, 205, 32, topY, pal.verdigris, 2, 7);
    pg.arrow(32, 205, 32, botY, pal.verdigris, 2, 7);
    pg.text(`H: ${Math.round(m.totalH)}`, 32, topY - 12, { align: "center", size: 10, font: "mono", color: pal.verdigris });

    // Right comparison inset: Ordinary Rubber Band (positive Poisson +0.48)
    pg.roundRect(496, 46, 234, 316, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("ORDINARY RUBBER (ν = +0.48)", "HULE ORDINARIO (ν = +0.48)"), 613, 72, { align: "center", size: 11, color: pal.ink });

    const rw = lerp(84, 156, stretchFrac);
    const rh = lerp(110, 62, stretchFrac);
    const rx = 613 - rw / 2;
    const ry = 166 - rh / 2;
    pg.roundRect(rx, ry, rw, rh, 6, pal.sienna, pal.ink, 1.6);
    pg.arrow(rx - 4, 166, rx - 18, 166, pal.sienna, 2, 6);
    pg.arrow(rx + rw + 4, 166, rx + rw + 18, 166, pal.sienna, 2, 6);
    pg.arrow(613, ry - 18, 613, ry - 2, pal.minium, 2, 6);
    pg.arrow(613, ry + rh + 18, 613, ry + rh + 2, pal.minium, 2, 6);
    pg.text(pg.L("Thins vertically when pulled!", "¡Se adelgaza al estirarlo!"), 613, 250, { align: "center", size: 10, color: pal.minium });

    pg.line(514, 272, 712, 272, pal.rule, 1);
    pg.text(`Miura-Ori ν = ${m.nu.toFixed(2)}`, 613, 298, { align: "center", size: 12, font: "mono", color: pal.verdigris });
    pg.pill(pg.L("BOTH WIDTH & HEIGHT GROW", "ANCHO Y ALTO CRECEN JUNTOS"), 613, 334, {
      align: "center",
      fill: pal.verdigris,
      stroke: pal.verdigris,
      color: pal.card,
    });
  });
}

// =========================================================================
// A.11: Unreinforced Guastavino Thin Tile Dome & Reciprocal Force Polygon
// =========================================================================
function a11(pg) {
  let loadIdx = 2; // 0..6 node along vault
  let pointWeight = 1.4;
  const nSeg = 8;

  const weightSlider = pg.addRange({
    labelEn: "Point Weight",
    labelEs: "Peso Aplicado",
    min: 0.2,
    max: 2.4,
    step: 0.1,
    value: pointWeight,
    formatValue: (v) => `${v.toFixed(1)}×`,
    onInput: (v) => {
      pointWeight = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Center Load",
    labelEs: "Centrar Carga",
    onClick: () => {
      loadIdx = 3;
      syncInsight();
    },
  });

  function solveVault() {
    // Self weight + concentrated weight at node (loadIdx + 1)
    const nodeLoads = [];
    for (let k = 1; k < nSeg; k++) {
      const w = 0.55 + (k === loadIdx + 1 ? pointWeight : 0);
      nodeLoads.push(w);
    }
    const totalW = nodeLoads.reduce((a, b) => a + b, 0);

    // Horizontal thrust H tuned so maximum rise matches vault crown
    const spanPx = 352;
    const xStart = 48;
    const ySpring = 298;
    const dx = spanPx / nSeg;

    // Simply supported shear forces from left support
    let momentSum = 0;
    for (let k = 0; k < nodeLoads.length; k++) {
      momentSum += nodeLoads[k] * (k + 1) * dx;
    }
    const rRight = momentSum / spanPx;
    const rLeft = totalW - rRight;

    const shears = [rLeft];
    for (let k = 0; k < nodeLoads.length; k++) {
      shears.push(shears[shears.length - 1] - nodeLoads[k]);
    }

    // Raw funicular y offsets before scaling by 1/H
    const rawY = [0];
    for (let i = 0; i < nSeg; i++) {
      rawY.push(rawY[i] + shears[i] * dx);
    }
    const maxRaw = Math.max(...rawY);
    const H = maxRaw / 158; // target ~158 px rise

    const pts = rawY.map((ry, i) => ({
      x: xStart + i * dx,
      y: ySpring - ry / H,
    }));

    return { pts, nodeLoads, shears, H, totalW, rLeft, rRight, xStart, ySpring, spanPx };
  }

  function syncInsight() {
    const sol = solveVault();
    const thrustRatio = sol.totalW > 0 ? sol.H / sol.totalW : 0;
    pg.setInsight(
      `Illustrative 2D polygon: the curve shifts with the reciprocal force diagram (dimensionless thrust ratio H/W = ${thrustRatio.toFixed(2)} for this one load case).`,
      `Polígono 2D ilustrativo: la curva se ajusta al diagrama recíproco de fuerzas (razón adimensional de empuje H/W = ${thrustRatio.toFixed(2)} para esta sola carga).`
    );
  }
  syncInsight();

  if (pg.canvas && typeof pg.canvas.setAttribute === "function") {
    pg.canvas.setAttribute("tabindex", "0");
  }

  pg.onPointer({
    down: (pt) => {
      if (pt.x >= 44 && pt.x <= 408) {
        loadIdx = clamp(Math.round(((pt.x - 48) / 352) * nSeg) - 1, 0, nSeg - 2);
        syncInsight();
      }
    },
    move: (pt, active) => {
      if (active && pt.x >= 44 && pt.x <= 408) {
        loadIdx = clamp(Math.round(((pt.x - 48) / 352) * nSeg) - 1, 0, nSeg - 2);
        syncInsight();
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") { loadIdx = Math.max(0, loadIdx - 1); syncInsight(); return true; }
    if (ev.key === "ArrowRight") { loadIdx = Math.min(nSeg - 2, loadIdx + 1); syncInsight(); return true; }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    const sol = solveVault();
    const rayPalette = pal.dark
      ? ["#ff9b8a", "#fbbf24", "#63e6be", "#8ac8ff", "#c4b5fd", "#f472b6", "#38bdf8", "#34d399"]
      : ["#b0301e", "#d97706", "#185c4b", "#153556", "#7c3aed", "#db2777", "#0284c7", "#059669"];

    pg.text(
      pg.L("CLICK ACROSS DOME TO MOVE WEIGHT · FORM & RECIPROCAL FORCE DUALITY", "HAZ CLIC EN LA CÚPULA PARA MOVER EL PESO · DUALIDAD FORMA-FUERZA"),
      pg.W / 2,
      22,
      { align: "center", size: 11, color: pal.slate }
    );

    // Left: Thin terracotta Guastavino vault shell + abutments
    pg.roundRect(32, sol.ySpring - 4, 24, 58, 3, pal.deep, pal.ruleStrong, 1.5);
    pg.roundRect(sol.xStart + sol.spanPx - 8, sol.ySpring - 4, 24, 58, 3, pal.deep, pal.ruleStrong, 1.5);

    // Reference thin clay tile shell arc
    c2d.save();
    c2d.beginPath();
    c2d.moveTo(sol.xStart, sol.ySpring);
    c2d.quadraticCurveTo(sol.xStart + sol.spanPx / 2, sol.ySpring - 316, sol.xStart + sol.spanPx, sol.ySpring);
    c2d.strokeStyle = pal.sienna;
    c2d.lineWidth = 14;
    c2d.stroke();
    c2d.strokeStyle = pal.card;
    c2d.lineWidth = 1.5;
    c2d.setLineDash([7, 4]);
    c2d.stroke();
    c2d.restore();

    // Active color-coded compression segments (matching right diagram rays!)
    for (let i = 0; i < nSeg; i++) {
      const p0 = sol.pts[i];
      const p1 = sol.pts[i + 1];
      pg.line(p0.x, p0.y, p1.x, p1.y, rayPalette[i], 3.4);
      pg.circle(p0.x, p0.y, 3.2, pal.card, rayPalette[i], 1.5);
    }
    pg.circle(sol.pts[nSeg].x, sol.pts[nSeg].y, 3.2, pal.card, rayPalette[nSeg - 1], 1.5);

    // Placed load arrow & crate on dome
    const lNode = sol.pts[loadIdx + 1];
    pg.roundRect(lNode.x - 16, lNode.y - 46, 32, 22, 5, pal.minium, pal.ink, 1.5);
    pg.text(`${pointWeight.toFixed(1)}×`, lNode.x, lNode.y - 34, { align: "center", baseline: "middle", size: 10, color: pal.card });
    pg.arrow(lNode.x, lNode.y - 24, lNode.x, lNode.y - 3, pal.minium, 2.2, 7);

    // Right: Reciprocal Force Polygon (Maxwell-Cremona diagram)
    const fx = 448;
    const fy = 52;
    const fw = 280;
    const fh = 304;
    pg.roundRect(fx, fy, fw, fh, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("RECIPROCAL FORCE POLYGON", "POLÍGONO RECÍPROCO DE FUERZAS"), fx + fw / 2, fy + 22, { align: "center", size: 11, color: pal.ink });

    // Vertical load line on the right edge of force polygon
    const loadX = fx + fw - 46;
    const yTop = fy + 48;
    const yBot = fy + 258;
    const scaleY = (yBot - yTop) / sol.totalW;

    let accY = yTop;
    const loadPtsY = [accY];
    for (let k = 0; k < sol.nodeLoads.length; k++) {
      const nextY = accY + sol.nodeLoads[k] * scaleY;
      const isHeavy = k === loadIdx;
      pg.line(loadX, accY, loadX, nextY, isHeavy ? pal.minium : pal.ink, isHeavy ? 5 : 2.5);
      pg.circle(loadX, accY, 2.5, pal.card, pal.ink, 1);
      accY = nextY;
      loadPtsY.push(accY);
    }
    pg.circle(loadX, accY, 2.5, pal.card, pal.ink, 1);

    // Force pole O: segment i slope dy/dx = -shears[i] / H matches force ray angle
    const poleY = yTop + sol.rLeft * scaleY;
    const poleX = clamp(loadX - sol.H * scaleY, fx + 34, loadX - 38);

    for (let i = 0; i < nSeg; i++) {
      pg.line(poleX, poleY, loadX, loadPtsY[i], rayPalette[i], 2.2);
    }
    pg.circle(poleX, poleY, 5.5, pal.verdigris, pal.ink, 1.6);
    pg.text("O", poleX - 12, poleY + 4, { align: "right", size: 11, font: "mono", color: pal.verdigris });
    pg.line(poleX, poleY, loadX, poleY, pal.slate, 1.2, [4, 4]);
    pg.text("H", (poleX + loadX) / 2, poleY - 6, { align: "center", size: 10, font: "mono", color: pal.slate });

    pg.pill(pg.L("IDEALIZED COMPRESSION ARCH · ONE LOAD CASE", "ARCO EN COMPRESIÓN IDEALIZADO · UNA CARGA"), pg.W / 2, 374, {
      align: "center",
      fill: pal.verdigris,
      stroke: pal.verdigris,
      color: pal.card,
    });
  });
}

// =========================================================================
// A.12: Snip-a-Cable Tensegrity Dome
// =========================================================================
function a12(pg) {
  if (pg.canvas && typeof pg.canvas.hasAttribute === "function" && !pg.canvas.hasAttribute("tabindex")) {
    pg.canvas.setAttribute("tabindex", "0");
  }
  let prestress = 75; // 15..120 kN
  const N = 6;
  // 18 clickable cables: 0..5 top ring, 6..11 outer suspension, 12..17 lower brace
  const snipped = new Array(18).fill(false);

  const prestressSlider = pg.addRange({
    labelEn: "Cable Prestress",
    labelEs: "Pretensado Cables",
    min: 15,
    max: 120,
    step: 5,
    value: prestress,
    formatValue: (v) => `${v} kN`,
    onInput: (v) => {
      prestress = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Repair All Cables",
    labelEs: "Reparar Todos los Cables",
    accent: true,
    onClick: () => {
      snipped.fill(false);
      prestress = 75;
      prestressSlider.setValue(prestress);
      syncInsight();
    },
  });

  function buildGeometry() {
    const cx = 290;
    const cy = 248;
    const rBase = 175;
    const rLow = 132;
    const rTop = 76;
    const stiffFrac = (prestress - 15) / 105;

    const anchors = [];
    const lowNodes = [];
    const topNodes = [];

    for (let k = 0; k < N; k++) {
      const a = (k * Math.PI * 2) / N + 0.18;
      anchors.push({
        x: cx + rBase * Math.cos(a),
        y: cy + rBase * Math.sin(a) * 0.44,
      });

      // Sag increases at node k if connected cables are snipped
      const snTopA = snipped[k] ? 1 : 0;
      const snTopB = snipped[(k + N - 1) % N] ? 1 : 0;
      const snSusp = snipped[N + k] ? 1 : 0;
      const snBrace = snipped[2 * N + k] ? 1 : 0;
      const sag = (snTopA * 22 + snTopB * 22 + snSusp * 38 + snBrace * 28);

      const zLow = Math.max(4, 34 + stiffFrac * 18 - sag * 0.45);
      const zTop = Math.max(26, 118 + stiffFrac * 54 - sag);

      const aLow = a + 0.14;
      const aTop = a + 0.72;
      lowNodes.push({
        x: cx + rLow * Math.cos(aLow),
        y: cy + rLow * Math.sin(aLow) * 0.44 - zLow,
      });
      topNodes.push({
        x: cx + (rTop + sag * 0.35) * Math.cos(aTop),
        y: cy + (rTop + sag * 0.35) * Math.sin(aTop) * 0.44 - zTop,
      });
    }

    const cables = [];
    for (let k = 0; k < N; k++) {
      cables.push({ id: k, p1: topNodes[k], p2: topNodes[(k + 1) % N], kind: "ring" });
    }
    for (let k = 0; k < N; k++) {
      cables.push({ id: N + k, p1: anchors[k], p2: topNodes[k], kind: "susp" });
    }
    for (let k = 0; k < N; k++) {
      cables.push({ id: 2 * N + k, p1: anchors[k], p2: lowNodes[k], kind: "brace" });
    }
    const struts = lowNodes.map((ln, k) => ({ p1: ln, p2: topNodes[k] }));
    return { anchors, lowNodes, topNodes, cables, struts };
  }

  function syncInsight() {
    const cutCount = snipped.filter(Boolean).length;
    if (cutCount === 0) {
      pg.setInsight(
        `No strut touches another strut! Prestress (${prestress} kN) holds them floating in mid-air — click any thin cable to snip it.`,
        `¡Ninguna barra toca a otra! El pretensado (${prestress} kN) las sostiene flotando — haz clic en cualquier cable para cortarlo.`
      );
    } else {
      pg.setInsight(
        `${cutCount} cable(s) snipped! Tension path breaks and the floating struts sag locally until repaired.`,
        `¡${cutCount} cable(s) cortado(s)! Se rompe la red de tensión y las barras pierden altura hasta repararlas.`
      );
    }
  }
  syncInsight();

  let cursorCable = 0;

  pg.onPointer({
    click: (pt) => {
      const g = buildGeometry();
      let bestId = -1;
      let bestDist = 11;
      for (const c of g.cables) {
        const d = distPtSeg(pt.x, pt.y, c.p1.x, c.p1.y, c.p2.x, c.p2.y);
        if (d < bestDist) {
          bestDist = d;
          bestId = c.id;
        }
      }
      if (bestId >= 0) {
        cursorCable = bestId;
        snipped[bestId] = !snipped[bestId];
        syncInsight();
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight" || ev.key === "ArrowDown") { cursorCable = (cursorCable + 1) % 18; return true; }
    if (ev.key === "ArrowLeft" || ev.key === "ArrowUp") { cursorCable = (cursorCable + 17) % 18; return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      snipped[cursorCable] = !snipped[cursorCable];
      syncInsight();
      return true;
    }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    pg.clear();

    const g = buildGeometry();
    const cutCount = snipped.filter(Boolean).length;
    const stiffnessPct = Math.max(8, Math.round(((prestress / 120) * 100) * Math.max(0.12, 1 - cutCount * 0.16)));

    pg.text(
      pg.L("CLICK ANY THIN WIRE TO SNIP / REPAIR · FLOATING STRUTS NEVER TOUCH", "HAZ CLIC EN UN CABLE PARA CORTARLO O REPARARLO · LAS BARRAS FLOTAN SIN TOCARSE"),
      pg.W / 2,
      22,
      { align: "center", size: 11, color: pal.slate }
    );

    // Base ring perimeter
    for (let k = 0; k < N; k++) {
      const a0 = g.anchors[k];
      const a1 = g.anchors[(k + 1) % N];
      pg.line(a0.x, a0.y, a1.x, a1.y, pal.rule, 1.5, [4, 4]);
      pg.circle(a0.x, a0.y, 4.5, pal.deep, pal.ruleStrong, 1.4);
    }

    // Draw cables first (behind/around floating struts)
    g.cables.forEach((c) => {
      const isCut = snipped[c.id];
      if (isCut) {
        const mx = (c.p1.x + c.p2.x) / 2;
        const my = (c.p1.y + c.p2.y) / 2 + 12;
        if (focused && c.id === cursorCable) pg.circle(mx, my, 10, "none", pal.ink, 2);
        pg.line(c.p1.x, c.p1.y, mx - 5, my, pal.minium, 1.6, [4, 4]);
        pg.line(c.p2.x, c.p2.y, mx + 5, my, pal.minium, 1.6, [4, 4]);
        pg.text("✂", mx, my + 2, { align: "center", baseline: "middle", size: 11, color: pal.minium });
      } else {
        const lw = 1.1 + (prestress / 120) * 1.4;
        if (focused && c.id === cursorCable) pg.line(c.p1.x, c.p1.y, c.p2.x, c.p2.y, pal.ink, lw + 4);
        pg.line(c.p1.x, c.p1.y, c.p2.x, c.p2.y, pal.prussian, lw);
      }
    });

    // Draw floating compression struts (thick timber/steel bars)
    g.struts.forEach((st) => {
      pg.line(st.p1.x, st.p1.y, st.p2.x, st.p2.y, pal.bg, 10);
      pg.line(st.p1.x, st.p1.y, st.p2.x, st.p2.y, pal.sienna, 6.2);
      pg.circle(st.p1.x, st.p1.y, 3.5, pal.card, pal.ink, 1.3);
      pg.circle(st.p2.x, st.p2.y, 3.5, pal.card, pal.ink, 1.3);
    });

    // Right status readout panel
    pg.roundRect(508, 60, 220, 270, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("TENSEGRITY STATE", "ESTADO DE TENSEGRIDAD"), 618, 86, { align: "center", size: 12, color: pal.ink });
    pg.line(528, 122, 566, 122, pal.sienna, 6);
    pg.text(pg.L("Compression Struts (6)", "Barras Compresión (6)"), 576, 126, { size: 11, color: pal.ink });
    pg.line(528, 152, 566, 152, pal.prussian, 2);
    pg.text(pg.L("Tension Wires (18)", "Cables Tensión (18)"), 576, 156, { size: 11, color: pal.ink });
    pg.line(528, 182, 566, 182, pal.minium, 2, [4, 4]);
    pg.text(pg.L("Snipped Wire", "Cable Cortado"), 576, 186, { size: 11, color: pal.minium });

    pg.line(524, 206, 710, 206, pal.rule, 1);
    pg.text(pg.L(`Intact Wires: ${18 - cutCount} / 18`, `Cables Sanos: ${18 - cutCount} / 18`), 526, 234, { readout: true, size: 12, font: "mono", color: pal.ink });
    pg.text(pg.L(`Dome Stiffness: ${stiffnessPct}%`, `Rigidez Domo: ${stiffnessPct}%`), 526, 260, {
      readout: true,
      size: 12,
      font: "mono",
      color: cutCount > 0 ? pal.minium : pal.verdigris,
    });

    pg.pill(
      cutCount === 0 ? pg.L("PRESTRESSED & RIGID", "PRETENSADA Y RÍGIDA") : pg.L("SLACKENING · REPAIR CABLES", "FLOJA · REPARA LOS CABLES"),
      618,
      302,
      {
        align: "center",
        fill: cutCount === 0 ? pal.verdigris : pal.minium,
        stroke: pal.ruleStrong,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// A.13: Heinz Isler Hang-and-Flip Shell
// =========================================================================
function a13(pg) {
  let sagM = 4.2;
  let targetFlip = 0; // 0 = hanging cloth (tension), 1 = frozen dome (compression)
  let currentFlip = 0;
  let dragging = false;

  const sagSlider = pg.addRange({
    labelEn: "Cloth Sag / Rise",
    labelEs: "Flecha / Altura",
    min: 1.5,
    max: 7.5,
    step: 0.1,
    value: sagM,
    formatValue: (v) => `${v.toFixed(1)} m`,
    onInput: (v) => {
      sagM = v;
      syncInsight();
    },
  });

  const flipBtn = pg.addButton({
    labelEn: "Freeze & Flip!",
    labelEs: "¡Congelar y Voltear!",
    accent: true,
    onClick: () => {
      targetFlip = targetFlip < 0.5 ? 1 : 0;
      if (pg.reducedMotion()) currentFlip = targetFlip;
      flipBtn.setLabels(
        targetFlip > 0.5 ? "Unfreeze & Hang" : "Freeze & Flip!",
        targetFlip > 0.5 ? "Colgar Tela de Nuevo" : "¡Congelar y Voltear!"
      );
      syncInsight();
    },
  });

  function syncInsight() {
    if (targetFlip < 0.5) {
      pg.setInsight(
        `Hanging wet cloth forms a natural catenary in pure tension (blue) with sag ${sagM.toFixed(1)} m — press Freeze & Flip!`,
        `La tela húmeda colgante adopta una catenaria natural en tensión pura (azul) con flecha ${sagM.toFixed(1)} m — ¡pulsa Congelar y Voltear!`
      );
    } else {
      pg.setInsight(
        `Frozen & inverted: every fiber switches smoothly from pure tension into an eggshell-thin compression dome (90 mm thick, 31.6 m span)!`,
        `Congelado e invertido: cada fibra pasa de tensión pura a un cascarón delgado en compresión pura (90 mm de espesor, 31.6 m de claro).`
      );
    }
  }
  syncInsight();

  pg.onPointer({
    down: (pt) => {
      if (pt.x > 70 && pt.x < 480) {
        dragging = true;
        const distFromMid = Math.abs(pt.y - 204);
        sagM = clamp(Number((distFromMid / 18).toFixed(1)), 1.5, 7.5);
        sagSlider.setValue(sagM);
        syncInsight();
      }
    },
    move: (pt, active) => {
      if (active && dragging) {
        const distFromMid = Math.abs(pt.y - 204);
        sagM = clamp(Number((distFromMid / 18).toFixed(1)), 1.5, 7.5);
        sagSlider.setValue(sagM);
        syncInsight();
      }
    },
    up: () => {
      dragging = false;
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowUp" || ev.key === "ArrowRight") { sagM = clamp(Number((sagM + 0.3).toFixed(1)), 1.5, 7.5); sagSlider.setValue(sagM); syncInsight(); return true; }
    if (ev.key === "ArrowDown" || ev.key === "ArrowLeft") { sagM = clamp(Number((sagM - 0.3).toFixed(1)), 1.5, 7.5); sagSlider.setValue(sagM); syncInsight(); return true; }
    return false;
  });

  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    if (dt > 0 && !pg.reducedMotion()) {
      currentFlip += (targetFlip - currentFlip) * Math.min(1, dt * 4.2);
    } else {
      currentFlip = targetFlip;
    }

    const sign = 1 - 2 * currentFlip; // +1 hanging down, -1 flipped up
    const sagPx = sagM * 18.5;
    const baseY = 204;

    pg.text(
      pg.L("DRAG CLOTH DEPTH OR PRESS FREEZE & FLIP · TENSION BECOMES COMPRESSION", "ARRASTRA LA TELA O PULSA CONGELAR Y VOLTEAR · LA TENSIÓN SE VUELVE COMPRESIÓN"),
      pg.W / 2,
      22,
      { align: "center", size: 11, color: pal.slate }
    );

    // Corner anchor stanchions
    const xL = 78;
    const xR = 456;
    pg.line(48, baseY, 486, baseY, pal.rule, 1.5, [6, 5]);
    pg.roundRect(xL - 8, baseY - 12, 16, 24, 3, pal.deep, pal.ink, 1.5);
    pg.roundRect(xR - 8, baseY - 12, 16, 24, 3, pal.deep, pal.ink, 1.5);

    // 3D shell / cloth mesh ribs (back rim, mid ribs, front arch)
    const ribs = 7;
    const isDome = currentFlip > 0.5;
    const shellColor = isDome ? (pal.dark ? "#f08a65" : "#c25934") : (pal.dark ? "#60a5fa" : "#2563eb");
    const fillShade = isDome
      ? `rgba(194, 89, 52, ${(0.22 + 0.16 * currentFlip).toFixed(2)})`
      : `rgba(37, 99, 235, ${(0.22 + 0.14 * (1 - currentFlip)).toFixed(2)})`;

    // Shaded canopy surface
    c2d.save();
    c2d.beginPath();
    for (let i = 0; i <= 40; i++) {
      const u = (i / 40) * 2 - 1;
      const sx = lerp(xL, xR, i / 40);
      const sy = baseY + sign * sagPx * (1 - u * u);
      if (i === 0) c2d.moveTo(sx, sy);
      else c2d.lineTo(sx, sy);
    }
    for (let i = 40; i >= 0; i--) {
      const u = (i / 40) * 2 - 1;
      const sx = lerp(xL + 36, xR - 36, i / 40);
      const sy = baseY - 26 + sign * sagPx * 0.72 * (1 - u * u);
      c2d.lineTo(sx, sy);
    }
    c2d.closePath();
    c2d.fillStyle = fillShade;
    c2d.fill();
    c2d.restore();

    // Rib curves across the depth
    for (let r = 0; r < ribs; r++) {
      const depth = r / (ribs - 1);
      const lx = lerp(xL, xL + 36, depth);
      const rx = lerp(xR, xR - 36, depth);
      const by = lerp(baseY, baseY - 26, depth);
      const amp = sagPx * lerp(1.0, 0.72, depth);

      c2d.save();
      c2d.beginPath();
      for (let i = 0; i <= 32; i++) {
        const u = (i / 32) * 2 - 1;
        const px = lerp(lx, rx, i / 32);
        const py = by + sign * amp * (1 - u * u);
        if (i === 0) c2d.moveTo(px, py);
        else c2d.lineTo(px, py);
      }
      c2d.strokeStyle = shellColor;
      c2d.lineWidth = r === 0 ? 3.2 : 1.4;
      c2d.globalAlpha = r === 0 ? 1 : 0.48;
      c2d.stroke();
      c2d.restore();
    }

    // Force arrows at corner anchors showing tension pull vs compression thrust
    if (isDome) {
      pg.arrow(xL + 26, baseY - 26, xL + 2, baseY - 2, pal.minium, 2.4, 7);
      pg.arrow(xR - 26, baseY - 26, xR - 2, baseY - 2, pal.minium, 2.4, 7);
    } else {
      pg.arrow(xL + 2, baseY + 2, xL + 26, baseY + 26, pal.prussian, 2.4, 7);
      pg.arrow(xR - 2, baseY + 2, xR - 26, baseY + 26, pal.prussian, 2.4, 7);
    }

    // Right readout panel (Zoelly thin-shell summary)
    const spanM = 31.6;
    const radM = (spanM * spanM + 4 * sagM * sagM) / (8 * sagM);
    pg.roundRect(504, 54, 224, 294, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("ISLER SHELL PHYSICS", "FÍSICA CASCARÓN ISLER"), 616, 82, { align: "center", size: 12, color: pal.ink });
    pg.text(pg.L(`Span L: ${spanM.toFixed(1)} m`, `Claro L: ${spanM.toFixed(1)} m`), 522, 118, { size: 12, font: "mono", color: pal.ink });
    pg.text(pg.L(`Rise / Sag: ${sagM.toFixed(1)} m`, `Flecha f: ${sagM.toFixed(1)} m`), 522, 144, { size: 12, font: "mono", color: pal.ink });
    pg.text(pg.L(`Curvature R: ${radM.toFixed(1)} m`, `Radio R: ${radM.toFixed(1)} m`), 522, 170, { readout: true, size: 12, font: "mono", color: pal.slate });
    pg.text(pg.L("Thickness t: 90 mm", "Espesor t: 90 mm"), 522, 196, { size: 12, font: "mono", color: pal.slate });
    pg.text(`R / t = ${Math.round((radM * 1000) / 90)}`, 522, 222, { readout: true, size: 12, font: "mono", color: pal.verdigris });

    pg.pill(
      isDome ? pg.L("PURE COMPRESSION SHELL", "CASCARÓN EN COMPRESIÓN") : pg.L("HANGING TENSION CLOTH", "TELA COLGANTE EN TENSIÓN"),
      616,
      308,
      {
        align: "center",
        fill: isDome ? pal.sienna : pal.prussian,
        stroke: pal.ruleStrong,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// A.14: Felix Candela Straight-Plank Hypar
// =========================================================================
function a14(pg) {
  let twist = 0.78; // -1..+1 corner elevation
  let dragging = false;

  const twistSlider = pg.addRange({
    labelEn: "Corner Twist",
    labelEs: "Altura Esquinas",
    min: -1.0,
    max: 1.0,
    step: 0.02,
    value: twist,
    formatValue: (v) => `${(v * 6.0).toFixed(1)} m`,
    onInput: (v) => {
      twist = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Flatten Frame (0 m)",
    labelEs: "Marco Plano (0 m)",
    onClick: () => {
      twist = 0;
      twistSlider.setValue(0);
      syncInsight();
    },
  });

  function syncInsight() {
    if (Math.abs(twist) < 0.08) {
      pg.setInsight(
        "At zero twist the planks sit flat — drag the corner handles up or down to weave a doubly curved saddle with arrow-straight planks!",
        "Sin torsión los listones quedan planos — sube o baja las esquinas para tejer una silla de montar curva usando solo tablas rectas."
      );
    } else {
      pg.setInsight(
        `Opposite corners sit at ${(twist * 6).toFixed(1)} m: EVERY single wooden plank remains 100% straight while weaving a hyperbolic paraboloid saddle!`,
        `Esquinas opuestas a ${(twist * 6).toFixed(1)} m: ¡CADA listón de madera sigue 100% recto mientras teje la superficie curva!`
      );
    }
  }
  syncInsight();

  function project(u, v) {
    // u, v in [0, 1]
    const uu = u * 2 - 1;
    const vv = v * 2 - 1;
    const z = twist * 72 * uu * vv;
    const sx = 305 + 150 * uu - 130 * vv;
    const sy = 210 + 58 * uu + 50 * vv - z;
    return [sx, sy, z];
  }

  function updateTwistFromPt(pt) {
    twist = clamp((210 - pt.y) / 90, -1.0, 1.0);
    twistSlider.setValue(twist);
    syncInsight();
  }

  pg.onPointer({
    down: (pt) => {
      if (pt.x < 520) {
        dragging = true;
        updateTwistFromPt(pt);
      }
    },
    move: (pt, active) => {
      if (active && dragging) updateTwistFromPt(pt);
    },
    up: () => {
      dragging = false;
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowUp" || ev.key === "ArrowRight") { twist = clamp(twist + 0.1, -1.0, 1.0); twistSlider.setValue(twist); syncInsight(); return true; }
    if (ev.key === "ArrowDown" || ev.key === "ArrowLeft") { twist = clamp(twist - 0.1, -1.0, 1.0); twistSlider.setValue(twist); syncInsight(); return true; }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    pg.text(
      pg.L("DRAG UP OR DOWN TO TWIST FRAME · EVERY TIMBER LINE STAYS ARROW-STRAIGHT", "ARRASTRA ARRIBA O ABAJO PARA TORCER EL MARCO · TODAS LAS TABLAS SON RECTAS"),
      pg.W / 2,
      22,
      { align: "center", size: 11, color: pal.slate }
    );

    const gridN = 16;

    // Ground plane shadow outline
    c2d.save();
    const g00 = [305 - 150 + 130, 210 - 58 - 50 + 82];
    const g10 = [305 + 150 + 130, 210 + 58 - 50 + 82];
    const g11 = [305 + 150 - 130, 210 + 58 + 50 + 82];
    const g01 = [305 - 150 - 130, 210 - 58 + 50 + 82];
    fillPoly(c2d, [g00, g10, g11, g01], pal.dark ? "rgba(255,255,255,0.03)" : "rgba(28,24,20,0.05)", pal.rule, 1);
    c2d.restore();

    // Subtle shaded saddle patches underneath the straight planks
    for (let i = 0; i < gridN; i++) {
      for (let j = 0; j < gridN; j++) {
        const p00 = project(i / gridN, j / gridN);
        const p10 = project((i + 1) / gridN, j / gridN);
        const p11 = project((i + 1) / gridN, (j + 1) / gridN);
        const p01 = project(i / gridN, (j + 1) / gridN);
        const zAvg = (p00[2] + p10[2] + p11[2] + p01[2]) * 0.25;
        const alpha = 0.08 + clamp((zAvg + 72) / 144, 0, 1) * 0.14;
        fillPoly(c2d, [p00, p10, p11, p01], `rgba(180, 114, 60, ${alpha.toFixed(2)})`, null, 0);
      }
    }

    // Draw all 16x16 straight ruled wooden planks (u-family and v-family)
    for (let i = 0; i <= gridN; i++) {
      const f = i / gridN;
      const a0 = project(f, 0);
      const a1 = project(f, 1);
      const isSpotlight = i === 6;
      pg.line(a0[0], a0[1], a1[0], a1[1], isSpotlight ? pal.minium : pal.sienna, isSpotlight ? 3.0 : 1.35);

      const b0 = project(0, f);
      const b1 = project(1, f);
      const isSpotlightV = i === 10;
      pg.line(b0[0], b0[1], b1[0], b1[1], isSpotlightV ? pal.prussian : (pal.dark ? "#c98e57" : "#9a6b3e"), isSpotlightV ? 3.0 : 1.25);
    }

    // Perimeter edge beams + interactive corner handles
    const c00 = project(0, 0);
    const c10 = project(1, 0);
    const c11 = project(1, 1);
    const c01 = project(0, 1);
    pg.line(c00[0], c00[1], c10[0], c10[1], pal.ink, 3);
    pg.line(c10[0], c10[1], c11[0], c11[1], pal.ink, 3);
    pg.line(c11[0], c11[1], c01[0], c01[1], pal.ink, 3);
    pg.line(c01[0], c01[1], c00[0], c00[1], pal.ink, 3);

    // Drag handles on the 4 corners
    [c00, c11].forEach((c) => {
      pg.circle(c[0], c[1], 7, pal.verdigris, pal.card, 2);
    });
    [c10, c01].forEach((c) => {
      pg.circle(c[0], c[1], 7, pal.minium, pal.card, 2);
    });

    // Right geometric proof card
    pg.roundRect(536, 54, 194, 286, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("RULED HYPAR GEOMETRY", "GEOMETRÍA REGLADA"), 633, 82, { align: "center", size: 11, color: pal.ink });
    pg.text("z = k · x · y", 633, 116, { align: "center", size: 14, font: "mono", color: pal.prussian });
    pg.text(pg.L("16 straight planks (red)", "16 tablas rectas (roja)"), 633, 152, { align: "center", size: 11, color: pal.minium });
    pg.text("×", 633, 170, { align: "center", size: 11, color: pal.slate });
    pg.text(pg.L("16 straight planks (blue)", "16 tablas rectas (azul)"), 633, 188, { align: "center", size: 11, color: pal.prussian });
    pg.line(554, 212, 712, 212, pal.rule, 1);
    pg.text(pg.L(`Corner Height: ${(twist * 6).toFixed(1)} m`, `Altura Esquina: ${(twist * 6).toFixed(1)} m`), 633, 240, { align: "center", size: 11, font: "mono", color: pal.ink });
    pg.text(pg.L(`Gauss Curvature K < 0`, `Curvatura Gauss K < 0`), 633, 264, { align: "center", size: 11, font: "mono", color: pal.verdigris });

    pg.pill(
      Math.abs(twist) > 0.1 ? pg.L("CURVED SADDLE · 0 CURVED PLANKS", "SILLA CURVA · 0 TABLAS CURVAS") : pg.L("FLAT SQUARE TIMBER", "MARCO PLANO"),
      633,
      308,
      {
        align: "center",
        fill: Math.abs(twist) > 0.1 ? pal.verdigris : pal.slate,
        stroke: pal.ruleStrong,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// A.15: Force-Density Cable Net
// =========================================================================
function a15(pg) {
  const N = 7; // 7x7 grid
  // 4 corners: [0,0], [6,0], [6,6], [0,6]
  let cornerH = [96, 18, 102, 22]; // high-low-high-low saddle tent!
  let cableMode = "loose"; // 'loose' vs 'ridge'
  let qBase = 10;
  let activeMast = -1;

  pg.addToggleGroup({
    options: [
      { id: "loose", labelEn: "Loose Edge Cables", labelEs: "Bordes Flexibles" },
      { id: "ridge", labelEn: "Tight Ridge Cables", labelEs: "Cumbrera Tensa" },
    ],
    value: cableMode,
    onChange: (next) => {
      cableMode = next;
      syncInsight();
    },
  });

  const qSlider = pg.addRange({
    labelEn: "Force Density q",
    labelEs: "Densidad Fuerza q",
    min: 4,
    max: 24,
    step: 1,
    value: qBase,
    formatValue: (v) => `${v} kN/m`,
    onInput: (v) => {
      qBase = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Reset Tent Peaks",
    labelEs: "Restaurar Mástiles",
    onClick: () => {
      cornerH = [96, 18, 102, 22];
      qBase = 10;
      qSlider.setValue(qBase);
      mastSlider.setValue(cornerH[cursorMast]);
      syncInsight();
    },
  });

  // The masts move up and down, and on a phone that finger scrolls the page: tap a mast, then use this slider.
  let cursorMast = 0;
  const mastSlider = pg.addRange({
    labelEn: "Mast height",
    labelEs: "Altura del mástil",
    min: 10,
    max: 132,
    step: 1,
    value: cornerH[cursorMast],
    formatValue: (v, es) => `${(v / 9).toFixed(1)} m (${es ? "mástil" : "mast"} ${cursorMast + 1})`,
    onInput: (v) => {
      cornerH[cursorMast] = v;
      syncInsight();
    },
  });

  function solveNet() {
    const z = Array.from({ length: N }, () => new Array(N).fill(0));
    const fixed = Array.from({ length: N }, () => new Array(N).fill(false));

    // Edge scallop factor when loose vs taut
    const edgeDip = cableMode === "loose" ? 16 * (10 / qBase) : 4 * (10 / qBase);

    for (let i = 0; i < N; i++) {
      for (let j = 0; j < N; j++) {
        const u = i / (N - 1);
        const v = j / (N - 1);
        // Bilinear base between 4 masts
        const zLin =
          cornerH[0] * (1 - u) * (1 - v) +
          cornerH[1] * u * (1 - v) +
          cornerH[2] * u * v +
          cornerH[3] * (1 - u) * v;

        if (i === 0 || i === N - 1 || j === 0 || j === N - 1) {
          fixed[i][j] = true;
          const edgeParam = (i === 0 || i === N - 1) ? 4 * v * (1 - v) : 4 * u * (1 - u);
          z[i][j] = Math.max(4, zLin - edgeDip * edgeParam);
        } else {
          z[i][j] = zLin;
        }
      }
    }

    // Solve Laplacian force-density equilibrium: sum q_ij (z_nbr - z_ij) - w = 0
    const wNode = 55 / qBase;
    for (let iter = 0; iter < 50; iter++) {
      for (let i = 1; i < N - 1; i++) {
        for (let j = 1; j < N - 1; j++) {
          const onMainDiag = i === j;
          const qDiag = cableMode === "ridge" && onMainDiag ? 3.4 : 1.0;
          const qOrtho = 1.0;
          let num = 0;
          let den = 0;

          num += qOrtho * (z[i - 1][j] + z[i + 1][j] + z[i][j - 1] + z[i][j + 1]);
          den += 4 * qOrtho;

          if (cableMode === "ridge" && onMainDiag) {
            num += qDiag * (z[i - 1][j - 1] + z[i + 1][j + 1]);
            den += 2 * qDiag;
          }

          z[i][j] = (num - wNode) / den;
        }
      }
    }
    return z;
  }

  function proj(i, j, zVal) {
    const u = (i / (N - 1)) * 2 - 1;
    const v = (j / (N - 1)) * 2 - 1;
    const sx = 286 + 122 * u - 106 * v;
    const sy = 252 + 52 * u + 44 * v - zVal;
    return [sx, sy];
  }

  function mastTargets(z) {
    const idx = [
      [0, 0, 0],
      [N - 1, 0, 1],
      [N - 1, N - 1, 2],
      [0, N - 1, 3],
    ];
    return idx.map(([i, j, m]) => {
      const top = proj(i, j, cornerH[m]);
      const bot = proj(i, j, 0);
      return { m, i, j, top, bot, h: cornerH[m], zVal: z[i][j] };
    });
  }

  function syncInsight() {
    const peak = Math.max(...cornerH);
    const peakM = (peak / 9).toFixed(1);
    const modeStrEn = cableMode === "ridge" ? "tight diagonal ridge cables pull crisp creases" : "loose perimeter cables form soft parabolic scallops";
    const modeStrEs = cableMode === "ridge" ? "los cables tensos de cumbrera marcan un pliegue firme" : "los bordes flexibles forman arcos parabólicos suaves";
    pg.setInsight(
      `Force-density equilibrium solved across 25 interior nodes (7×7 grid): ${modeStrEn} (peak mast ${peakM} m).`,
      `Equilibrio por densidad de fuerza resuelto en 25 nodos interiores (red 7×7): ${modeStrEs} (mástil máximo ${peakM} m).`
    );
  }
  syncInsight();


  pg.onPointer({
    down: (pt) => {
      const z = solveNet();
      const masts = mastTargets(z);
      let best = -1;
      let bestD = 26;
      masts.forEach((mt) => {
        const d = Math.hypot(pt.x - mt.top[0], pt.y - mt.top[1]);
        if (d < bestD) {
          bestD = d;
          best = mt.m;
        }
      });
      activeMast = best;
      if (best >= 0) {
        cursorMast = best;
        mastSlider.setValue(cornerH[best]);
      }
    },
    move: (pt, active) => {
      if (active && activeMast >= 0) {
        const base = proj(
          activeMast === 1 || activeMast === 2 ? N - 1 : 0,
          activeMast === 2 || activeMast === 3 ? N - 1 : 0,
          0
        );
        cornerH[activeMast] = clamp(Math.round(base[1] - pt.y), 10, 132);
        mastSlider.setValue(cornerH[activeMast]);
        syncInsight();
      }
    },
    up: () => {
      activeMast = -1;
    },
  });

  pg.onKey((ev) => {
    if (ev.key >= "1" && ev.key <= "4") { cursorMast = parseInt(ev.key, 10) - 1; mastSlider.setValue(cornerH[cursorMast]); return true; }
    if (ev.key === "ArrowLeft") { cursorMast = (cursorMast + 3) % 4; mastSlider.setValue(cornerH[cursorMast]); return true; }
    if (ev.key === "ArrowRight") { cursorMast = (cursorMast + 1) % 4; mastSlider.setValue(cornerH[cursorMast]); return true; }
    if (ev.key === "ArrowUp") { cornerH[cursorMast] = clamp(cornerH[cursorMast] + 10, 10, 132); mastSlider.setValue(cornerH[cursorMast]); syncInsight(); return true; }
    if (ev.key === "ArrowDown") { cornerH[cursorMast] = clamp(cornerH[cursorMast] - 10, 10, 132); mastSlider.setValue(cornerH[cursorMast]); syncInsight(); return true; }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    pg.clear();

    const z = solveNet();
    const masts = mastTargets(z);

    pg.text(
      pg.L("DRAG THE 4 CORNER MAST CAPS UP OR DOWN · FORCE-DENSITY EQUILIBRIUM NET", "ARRASTRA LAS 4 PUNTAS DE MÁSTIL ARRIBA O ABAJO · RED POR DENSIDAD DE FUERZA"),
      pg.W / 2,
      22,
      { align: "center", size: 11, color: pal.slate }
    );

    // Draw mast poles from ground up to canopy corners
    masts.forEach((mt) => {
      pg.line(mt.bot[0], mt.bot[1], mt.top[0], mt.top[1], pal.ruleStrong, 3.2);
      pg.circle(mt.bot[0], mt.bot[1], 4, pal.deep, pal.ruleStrong, 1.4);
    });

    // Translucent membrane quads
    for (let i = 0; i < N - 1; i++) {
      for (let j = 0; j < N - 1; j++) {
        const p00 = proj(i, j, z[i][j]);
        const p10 = proj(i + 1, j, z[i + 1][j]);
        const p11 = proj(i + 1, j + 1, z[i + 1][j + 1]);
        const p01 = proj(i, j + 1, z[i][j + 1]);
        const zAvg = (z[i][j] + z[i + 1][j] + z[i + 1][j + 1] + z[i][j + 1]) * 0.25;
        const a = 0.08 + clamp(zAvg / 120, 0, 1) * 0.24;
        fillPoly(c2d, [p00, p10, p11, p01], `rgba(138, 200, 255, ${a.toFixed(2)})`, null, 0);
      }
    }

    // 7x7 Cable grid lines
    for (let i = 0; i < N; i++) {
      for (let j = 0; j < N; j++) {
        const p = proj(i, j, z[i][j]);
        if (i + 1 < N) {
          const px = proj(i + 1, j, z[i + 1][j]);
          const isEdge = j === 0 || j === N - 1;
          pg.line(p[0], p[1], px[0], px[1], isEdge ? pal.sienna : pal.prussian, isEdge ? 2.4 : 1.4);
        }
        if (j + 1 < N) {
          const py = proj(i, j + 1, z[i][j + 1]);
          const isEdge = i === 0 || i === N - 1;
          pg.line(p[0], p[1], py[0], py[1], isEdge ? pal.sienna : pal.prussian, isEdge ? 2.4 : 1.4);
        }
      }
    }

    // Highlight diagonal ridge cable when Tight Ridge is selected
    if (cableMode === "ridge") {
      for (let k = 0; k < N - 1; k++) {
        const p0 = proj(k, k, z[k][k]);
        const p1 = proj(k + 1, k + 1, z[k + 1][k + 1]);
        pg.line(p0[0], p0[1], p1[0], p1[1], pal.minium, 3.2);
      }
    }

    // Draggable mast caps
    masts.forEach((mt) => {
      pg.circle(mt.top[0], mt.top[1], 7.5, pal.minium, pal.card, 2);
      if (focused && mt.m === cursorMast) pg.circle(mt.top[0], mt.top[1], 12, null, pal.ink, 2);
      pg.text(`${(mt.h / 9).toFixed(1)}m`, mt.top[0], Math.max(38, mt.top[1] - 12), { align: "center", size: 10, font: "mono", color: pal.ink });
    });

    // Right readout panel
    const centerZ = z[3][3];
    const maxZ = Math.max(...z.flat());
    const minZ = Math.min(...z.flat());
    pg.roundRect(536, 56, 194, 286, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("FORCE DENSITY SOLVE", "SOLUCIÓN DENSIDAD FUERZA"), 633, 84, { align: "center", size: 11, color: pal.ink });
    pg.text("D · z = p − D_f z_f", 633, 114, { align: "center", size: 13, font: "mono", color: pal.prussian });
    pg.line(554, 134, 712, 134, pal.rule, 1);
    pg.text(pg.L(`Grid: 7 × 7 (25 free)`, `Red: 7 × 7 (25 libres)`), 552, 160, { size: 11, font: "mono", color: pal.ink });
    pg.text(pg.L(`Center Height: ${(centerZ / 9).toFixed(1)} m`, `Altura Centro: ${(centerZ / 9).toFixed(1)} m`), 552, 186, { readout: true, size: 11, font: "mono", color: pal.verdigris });
    pg.text(pg.L(`Relief Span: ${((maxZ - minZ) / 9).toFixed(1)} m`, `Desnivel: ${((maxZ - minZ) / 9).toFixed(1)} m`), 552, 212, { readout: true, size: 11, font: "mono", color: pal.slate });
    pg.text(`q = ${qBase} kN/m`, 552, 238, { size: 11, font: "mono", color: pal.sienna });

    pg.pill(
      cableMode === "ridge" ? pg.L("RIDGE CREASE ACTIVE", "CUMBRERA TENSA ACTIVA") : pg.L("UNIFORM-Q SADDLE NET", "RED EN SILLA Q UNIFORME"),
      633,
      308,
      {
        align: "center",
        fill: cableMode === "ridge" ? pal.minium : pal.verdigris,
        stroke: pal.ruleStrong,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// A.16: Dynamic Relaxation Bounce & Time-Step Stability Toy
// =========================================================================
function a16(pg) {
  const N = 7;
  const z = Array.from({ length: N }, () => new Array(N).fill(0));
  const v = Array.from({ length: N }, () => new Array(N).fill(0));
  const history = [];
  const dtCrit = 0.14;

  let dtStep = 0.08; // 0.02..0.22 (past 0.14 triggers numerical oscillation)
  let loadI = 3;
  let loadJ = 3;

  function initNet() {
    for (let i = 0; i < N; i++) {
      for (let j = 0; j < N; j++) {
        z[i][j] = 0;
        v[i][j] = 0;
      }
    }
    history.length = 0;
  }

  function dropWeight(ci, cj, impulse = -46) {
    loadI = clamp(ci, 1, N - 2);
    loadJ = clamp(cj, 1, N - 2);
    v[loadI][loadJ] += impulse;
    z[loadI][loadJ] -= 10;
    if (pg.reducedMotion()) {
      // Populate representative settled vs unstable snapshot
      if (dtStep > dtCrit) {
        for (let i = 1; i < N - 1; i++) {
          for (let j = 1; j < N - 1; j++) {
            z[i][j] = ((i + j) % 2 === 0 ? 1 : -1) * 42;
          }
        }
      } else {
        for (let i = 1; i < N - 1; i++) {
          for (let j = 1; j < N - 1; j++) {
            const d = Math.hypot(i - loadI, j - loadJ);
            z[i][j] = -32 * Math.exp(-d * 0.7);
          }
        }
      }
    }
    syncInsight();
    pg.requestDraw();
  }

  initNet();
  dropWeight(3, 3, -38);

  const dtSlider = pg.addRange({
    labelEn: "Time Step Δt",
    labelEs: "Paso de Tiempo Δt",
    min: 0.02,
    max: 0.22,
    step: 0.005,
    value: dtStep,
    formatValue: (val) => `${val.toFixed(3)} s`,
    onInput: (val) => {
      dtStep = val;
      if (pg.reducedMotion()) dropWeight(loadI, loadJ, 0);
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Drop Center Weight",
    labelEs: "Soltar Peso Central",
    accent: true,
    onClick: () => dropWeight(3, 3, -54),
  });

  pg.addButton({
    labelEn: "Reset Net",
    labelEs: "Reiniciar Red",
    onClick: () => {
      dtStep = 0.08;
      dtSlider.setValue(dtStep);
      initNet();
      syncInsight();
    },
  });

  function syncInsight() {
    if (dtStep > dtCrit) {
      pg.setInsight(
        `Unstable time step! Δt = ${dtStep.toFixed(3)} s exceeds Δt_max = ${dtCrit.toFixed(2)} s — explicit integration overshoots and blows up!`,
        `¡Paso de tiempo inestable! Δt = ${dtStep.toFixed(3)} s rebasa el límite (${dtCrit.toFixed(2)} s) y la integración explícita oscila sin control.`
      );
    } else {
      pg.setInsight(
        `Click anywhere on the net to drop a weight: damped spring-mass bounce settles smoothly while Δt ≤ ${dtCrit.toFixed(2)} s.`,
        `Haz clic en cualquier punto de la red para soltar un peso: mientras Δt ≤ ${dtCrit.toFixed(2)} s, el rebote se amortigua con suavidad.`
      );
    }
  }
  syncInsight();

  function proj(i, j, zVal) {
    const u = (i / (N - 1)) * 2 - 1;
    const vCoord = (j / (N - 1)) * 2 - 1;
    const sx = 285 + 124 * u - 108 * vCoord;
    const sy = 196 + 48 * u + 42 * vCoord - zVal;
    return [sx, sy];
  }

  function stepPhysics() {
    // Explicit central-difference step scaled to critical stability dtCrit = 0.14
    // Normalize numerical stiffness so lambda_max * h^2 > 4 exactly when dtStep > dtCrit!
    const hRatio = dtStep / dtCrit;
    const kStiff = 0.505 * hRatio * hRatio; // at hRatio=1: lambda_max = 8 * 0.505 > 4
    const damp = dtStep > dtCrit ? 0.01 : 0.085;
    const a = Array.from({ length: N }, () => new Array(N).fill(0));

    for (let i = 1; i < N - 1; i++) {
      for (let j = 1; j < N - 1; j++) {
        const lap = z[i - 1][j] + z[i + 1][j] + z[i][j - 1] + z[i][j + 1] - 4 * z[i][j];
        const w = (i === loadI && j === loadJ ? -16 : -2.2) * hRatio * hRatio;
        a[i][j] = kStiff * lap + w - damp * v[i][j];
      }
    }
    for (let i = 1; i < N - 1; i++) {
      for (let j = 1; j < N - 1; j++) {
        v[i][j] = clamp(v[i][j] + a[i][j], -85, 85);
        z[i][j] = clamp(z[i][j] + v[i][j], -95, 95);
      }
    }
    history.push(z[loadI][loadJ]);
    if (history.length > 70) history.shift();
  }

  pg.onPointer({
    click: (pt) => {
      let bestI = 3;
      let bestJ = 3;
      let bestD = 9999;
      for (let i = 1; i < N - 1; i++) {
        for (let j = 1; j < N - 1; j++) {
          const p = proj(i, j, z[i][j]);
          const d = Math.hypot(pt.x - p[0], pt.y - p[1]);
          if (d < bestD) {
            bestD = d;
            bestI = i;
            bestJ = j;
          }
        }
      }
      if (bestD < 75) dropWeight(bestI, bestJ, -54);
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { dtStep = clamp(Number((dtStep + 0.01).toFixed(3)), 0.02, 0.22); dtSlider.setValue(dtStep); syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { dtStep = clamp(Number((dtStep - 0.01).toFixed(3)), 0.02, 0.22); dtSlider.setValue(dtStep); syncInsight(); return true; }
    if (ev.key === "Enter" || ev.key === " ") { dropWeight(loadI, loadJ, -54); return true; }
    return false;
  });

  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    if (dt > 0 && !pg.reducedMotion()) {
      stepPhysics();
    }

    const unstable = dtStep > dtCrit;

    pg.text(
      pg.L("CLICK THE NET TO DROP A WEIGHT · TEST CRITICAL TIME STEP Δt = 0.14 s", "HAZ CLIC EN LA RED PARA SOLTAR UN PESO · PRUEBA EL LÍMITE Δt = 0.14 s"),
      pg.W / 2,
      22,
      { align: "center", size: 11, color: pal.slate }
    );

    // Draw 7x7 bouncing net
    for (let i = 0; i < N; i++) {
      for (let j = 0; j < N; j++) {
        const p = proj(i, j, z[i][j]);
        if (i + 1 < N) {
          const px = proj(i + 1, j, z[i + 1][j]);
          pg.line(p[0], p[1], px[0], px[1], unstable ? pal.minium : pal.prussian, unstable ? 2.0 : 1.7);
        }
        if (j + 1 < N) {
          const py = proj(i, j + 1, z[i][j + 1]);
          pg.line(p[0], p[1], py[0], py[1], unstable ? pal.minium : pal.prussian, unstable ? 2.0 : 1.7);
        }
      }
    }

    // Perimeter anchors & dropped weight marker
    for (let i = 0; i < N; i++) {
      for (let j = 0; j < N; j++) {
        if (i === 0 || i === N - 1 || j === 0 || j === N - 1) {
          const p = proj(i, j, 0);
          pg.circle(p[0], p[1], 3.2, pal.deep, pal.ruleStrong, 1.2);
        }
      }
    }
    const wPos = proj(loadI, loadJ, z[loadI][loadJ]);
    pg.circle(wPos[0], wPos[1], 8.5, pal.sienna, pal.card, 2);

    // Right side: Time-History Oscillation Trace + Instability Warning
    const gx = 528;
    const gy = 54;
    const gw = 204;
    const gh = 290;
    pg.roundRect(gx, gy, gw, gh, 10, pal.card, unstable ? pal.minium : pal.ruleStrong, unstable ? 2.2 : 1.5);
    pg.text(pg.L("NODE BOUNCE TRACE", "TRAZA DE REBOTE"), gx + gw / 2, gy + 26, { align: "center", size: 11, color: pal.ink });

    const midY = gy + 115;
    pg.line(gx + 16, midY, gx + gw - 16, midY, pal.rule, 1, [4, 4]);
    if (history.length > 1) {
      c2d.save();
      c2d.beginPath();
      history.forEach((val, idx) => {
        const px = lerp(gx + 18, gx + gw - 18, idx / Math.max(1, history.length - 1));
        const py = clamp(midY - val * 0.72, gy + 48, gy + 184);
        if (idx === 0) c2d.moveTo(px, py);
        else c2d.lineTo(px, py);
      });
      c2d.strokeStyle = unstable ? pal.minium : pal.verdigris;
      c2d.lineWidth = 2.2;
      c2d.stroke();
      c2d.restore();
    }

    pg.line(gx + 16, gy + 200, gx + gw - 16, gy + 200, pal.rule, 1);
    pg.text(`Δt = ${dtStep.toFixed(3)} s`, gx + 20, gy + 224, { size: 12, font: "mono", color: unstable ? pal.minium : pal.ink });
    pg.text(`Δt_max = ${dtCrit.toFixed(2)} s`, gx + 20, gy + 246, { size: 11, font: "mono", color: pal.slate });

    pg.pill(
      unstable ? pg.L("Unstable time step!", "¡Paso de tiempo inestable!") : pg.L("Damped Stable Settling", "Amortiguamiento Estable"),
      gx + gw / 2,
      gy + 272,
      {
        align: "center",
        fill: unstable ? pal.minium : pal.verdigris,
        stroke: pal.ruleStrong,
        color: pal.card,
      }
    );
  });
}

// =========================================================================
// A.17: Bending-Active Timber Scissor Mat (Chebyshev Compass-Net)
// =========================================================================
function a17(pg) {
  let squeeze = 0.24; // 0 = flat mat, 0.42 = deeply bent arch dome
  let dragging = false;

  const squeezeSlider = pg.addRange({
    labelEn: "Support Squeeze",
    labelEs: "Compresión Lateral",
    min: 0.0,
    max: 0.42,
    step: 0.01,
    value: squeeze,
    formatValue: (v) => `${Math.round(v * 100)}%`,
    onInput: (v) => {
      squeeze = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Lay Mat Flat (0%)",
    labelEs: "Malla Plana (0%)",
    onClick: () => {
      squeeze = 0;
      squeezeSlider.setValue(0);
      syncInsight();
    },
  });

  function calcDomeMetrics() {
    // Arc length L_arch = 20 m fixed along each continuous timber lath
    // Support span narrows as squeeze increases, buckling center upward cleanly
    const spanRatio = 1 - squeeze;
    const archRise = squeeze <= 0.001 ? 0 : Math.sqrt(Math.max(0, 1 - spanRatio * spanRatio)) * 124;
    const shearAngleDeg = lerp(90, 52, squeeze / 0.42);
    const maxStressMpa = squeeze * 54.0; // reaches ~22.7 MPa past 20.8 MPa limit at extreme squeeze
    return { spanRatio, archRise, shearAngleDeg, maxStressMpa };
  }

  function syncInsight() {
    const { archRise, shearAngleDeg, maxStressMpa } = calcDomeMetrics();
    if (squeeze < 0.03) {
      pg.setInsight(
        "Flat Chebyshev diamond mat (90° scissor pins): push the side supports inward to buckle the straight laths into a springy dome!",
        "Malla plana de tijera (ángulos a 90°): empuja los apoyos laterales hacia adentro para curvar las tablas en un domo elástico."
      );
    } else if (maxStressMpa <= 20.8) {
      pg.setInsight(
        `Squeeze ${Math.round(squeeze * 100)}% shears pins to ${shearAngleDeg.toFixed(0)}° and bends laths upward (rise ${(archRise / 22).toFixed(1)} m, ${maxStressMpa.toFixed(1)} ≤ 20.8 MPa).`,
        `Compresión al ${Math.round(squeeze * 100)}%: los pernos giran a ${shearAngleDeg.toFixed(0)}° y elevan el domo (${(archRise / 22).toFixed(1)} m, ${maxStressMpa.toFixed(1)} ≤ 20.8 MPa).`
      );
    } else {
      pg.setInsight(
        `High bending curvature! Peak timber stress (${maxStressMpa.toFixed(1)} MPa) exceeds the 20.8 MPa forming bound near the crown.`,
        `¡Curvatura excesiva! El esfuerzo de flexión (${maxStressMpa.toFixed(1)} MPa) supera el límite de 20.8 MPa en la madera.`
      );
    }
  }
  syncInsight();

  pg.onPointer({
    down: (pt) => {
      if (pt.x < 530) {
        dragging = true;
        const distFromMid = Math.abs(pt.x - 276);
        squeeze = clamp(1 - distFromMid / 186, 0, 0.42);
        squeezeSlider.setValue(squeeze);
        syncInsight();
      }
    },
    move: (pt, active) => {
      if (active && dragging) {
        const distFromMid = Math.abs(pt.x - 276);
        squeeze = clamp(1 - distFromMid / 186, 0, 0.42);
        squeezeSlider.setValue(squeeze);
        syncInsight();
      }
    },
    up: () => {
      dragging = false;
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft" || ev.key === "ArrowDown") { squeeze = clamp(squeeze - 0.04, 0, 0.42); squeezeSlider.setValue(squeeze); syncInsight(); return true; }
    if (ev.key === "ArrowRight" || ev.key === "ArrowUp") { squeeze = clamp(squeeze + 0.04, 0, 0.42); squeezeSlider.setValue(squeeze); syncInsight(); return true; }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    const { spanRatio, archRise, shearAngleDeg, maxStressMpa } = calcDomeMetrics();
    const M = 8; // 8x8 diagonal Chebyshev scissor lattice
    const halfW = 186 * spanRatio;
    const halfD = 92 * (1 - 0.18 * squeeze);
    const cx = 276;
    const cy = 286;

    pg.text(
      pg.L("DRAG SIDE ROLLER SUPPORTS INWARD · SCISSOR MAT BENDS INTO ELASTIC DOME", "ARRASTRA LOS APOYOS HACIA ADENTRO · LA RETÍCULA SE CURVA EN DOMO ELÁSTICO"),
      pg.W / 2,
      22,
      { align: "center", size: 11, color: pal.slate }
    );

    // Base floor datum & roller guide track
    pg.line(48, cy + 18, 504, cy + 18, pal.ruleStrong, 1.8, [5, 4]);

    // Project Chebyshev diamond coordinates (u, v in [-1, 1]) rotated 45 deg for diamond scissor weave
    function nodePos(i, j) {
      const a = (i / M) * 2 - 1;
      const b = (j / M) * 2 - 1;
      const u = (a + b) * 0.5;
      const v = (a - b) * 0.5;
      const x = cx + u * halfW;
      const dome = Math.max(0, (1 - u * u) * (1 - v * v * 0.72));
      const z = archRise * dome;
      const y = cy + v * halfD - z;
      const localCurv = clamp((maxStressMpa / 20.8) * (0.35 + 0.65 * dome), 0, 1.3);
      return { x, y, z, localCurv };
    }

    const pts = [];
    for (let i = 0; i <= M; i++) {
      pts[i] = [];
      for (let j = 0; j <= M; j++) {
        pts[i][j] = nodePos(i, j);
      }
    }

    function curvColor(c) {
      if (c > 1.0) return pal.minium;
      if (c > 0.6) return pal.sienna;
      return pal.verdigris;
    }

    // Draw woven scissor laths colored by local bending curvature
    for (let i = 0; i <= M; i++) {
      for (let j = 0; j <= M; j++) {
        const p = pts[i][j];
        if (i + 1 <= M) {
          const pn = pts[i + 1][j];
          pg.line(p.x, p.y, pn.x, pn.y, curvColor((p.localCurv + pn.localCurv) * 0.5), 2.5);
        }
        if (j + 1 <= M) {
          const pn = pts[i][j + 1];
          pg.line(p.x, p.y, pn.x, pn.y, curvColor((p.localCurv + pn.localCurv) * 0.5), 2.5);
        }
      }
    }

    // Draw scissor-pin joints colored by bending curvature
    for (let i = 0; i <= M; i++) {
      for (let j = 0; j <= M; j++) {
        const p = pts[i][j];
        pg.circle(p.x, p.y, 3.2, curvColor(p.localCurv), pal.card, 0.9);
      }
    }

    // Draggable side roller supports on left & right edge nodes
    const leftEdge = pts[0][M];
    const rightEdge = pts[M][0];
    pg.roundRect(leftEdge.x - 16, leftEdge.y - 8, 20, 24, 5, pal.prussian, pal.card, 1.5);
    pg.roundRect(rightEdge.x - 4, rightEdge.y - 8, 20, 24, 5, pal.prussian, pal.card, 1.5);
    pg.arrow(leftEdge.x - 36, leftEdge.y + 4, leftEdge.x - 18, leftEdge.y + 4, pal.prussian, 2.2, 6);
    pg.arrow(rightEdge.x + 38, rightEdge.y + 4, rightEdge.x + 18, rightEdge.y + 4, pal.prussian, 2.2, 6);

    // Right panel: Overhead Scissor Cell Zoom + Curvature Stress Readout
    const rx = 532;
    const ry = 46;
    const rw = 198;
    const rh = 316;
    pg.roundRect(rx, ry, rw, rh, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("SCISSOR CELL & CURVATURE", "CELDA TIJERA Y CURVATURA"), rx + rw / 2, ry + 24, { align: "center", size: 11, color: pal.ink });

    // Overhead 4-bar scissor diamond cell demonstrating shear angle
    const cxCell = rx + rw / 2;
    const cyCell = ry + 96;
    const rad = 42;
    const halfAng = ((shearAngleDeg * 0.5) * Math.PI) / 180;
    const dxCell = rad * Math.sin(halfAng);
    const dyCell = rad * Math.cos(halfAng);
    const pN = [cxCell, cyCell - dyCell];
    const pS = [cxCell, cyCell + dyCell];
    const pE = [cxCell + dxCell, cyCell];
    const pW = [cxCell - dxCell, cyCell];
    fillPoly(c2d, [pN, pE, pS, pW], pal.deep, pal.sienna, 2.8);
    [pN, pE, pS, pW].forEach((q) => pg.circle(q[0], q[1], 4, pal.card, pal.ink, 1.3));
    pg.text(`γ = ${shearAngleDeg.toFixed(0)}°`, cxCell, cyCell + 4, { align: "center", baseline: "middle", size: 11, font: "mono", color: pal.ink });

    pg.line(rx + 18, ry + 162, rx + rw - 18, ry + 162, pal.rule, 1);
    pg.text(pg.L(`Squeeze: ${Math.round(squeeze * 100)}%`, `Compresión: ${Math.round(squeeze * 100)}%`), rx + 18, ry + 190, { size: 11, font: "mono", color: pal.ink });
    pg.text(pg.L(`Arch Rise: ${(archRise / 22).toFixed(1)} m`, `Flecha Domo: ${(archRise / 22).toFixed(1)} m`), rx + 18, ry + 214, { readout: true, size: 11, font: "mono", color: pal.verdigris });
    pg.text(
      `σ_max: ${maxStressMpa.toFixed(1)} MPa`,
      rx + 18,
      ry + 238,
      { readout: ["Peak stress σ_max", "Esfuerzo máximo σ_max"], size: 11, font: "mono", color: maxStressMpa > 20.8 ? pal.minium : pal.ink }
    );
    pg.text(pg.L("Timber Bound: 20.8 MPa", "Límite Madera: 20.8 MPa"), rx + 18, ry + 258, { size: 10, color: pal.slate });

    const ok = maxStressMpa <= 20.8;
    pg.pill(
      squeeze < 0.03 ? pg.L("FLAT LATTICE", "RETÍCULA PLANA") : ok ? pg.L("ELASTIC ARCH DOME", "DOMO ELÁSTICO") : pg.L("CURVATURE LIMIT EXCEEDED", "CURVATURA EXCEDIDA"),
      rx + rw / 2,
      ry + 292,
      {
        align: "center",
        fill: squeeze < 0.03 ? pal.slate : ok ? pal.verdigris : pal.minium,
        stroke: pal.ruleStrong,
        color: pal.card,
      }
    );
  });
}

// ============================================================================
// A.18 — SHADED COURTYARD STREET CANYON VS. SPECULAR GLASS AVENUE
// ============================================================================
function a18(pg) {
  let widthM = 8.0;
  let betaDeg = 60;
  let skin = "courtyard";
  let cycle = "day";
  let dragTarget = null;

  const H_WALL = 12.0;
  const SIGMA_SB = 5.670374419e-8;
  const I_BEAM = 880.0;
  const I_DIFF = 110.0;
  const EPS_LW = 0.92;
  const R_PED = 0.14;
  const H_PED = 1.70;
  const Z_PED = 1.10;
  const ALPHA_SW_P = 0.62;
  const EPS_LW_P = 0.97;

  const SKINS = {
    courtyard: {
      wSpec: 0.0,
      wDiff: 0.50,
      wAbs: 0.50,
      wU: 5.5,
      fDiff: 0.28,
      fAbs: 0.72,
      fU: 6.5,
    },
    glass: {
      wSpec: 0.42,
      wDiff: 0.06,
      wAbs: 0.30,
      wU: 1.8,
      fDiff: 0.08,
      fAbs: 0.92,
      fU: 3.8,
    },
  };

  function solveLinear36(mat, rhs) {
    const n = rhs.length;
    const a = mat.map((row, idx) => [...row, rhs[idx]]);
    for (let col = 0; col < n; col++) {
      let piv = col;
      for (let r = col + 1; r < n; r++) {
        if (Math.abs(a[r][col]) > Math.abs(a[piv][col])) piv = r;
      }
      if (piv !== col) {
        const tmp = a[col];
        a[col] = a[piv];
        a[piv] = tmp;
      }
      const div = a[col][col] || 1e-12;
      for (let c = col; c <= n; c++) a[col][c] /= div;
      for (let r = 0; r < n; r++) {
        if (r !== col && a[r][col] !== 0) {
          const fac = a[r][col];
          for (let c = col; c <= n; c++) a[r][c] -= fac * a[col][c];
        }
      }
    }
    return a.map((row) => row[n]);
  }

  function solveCanyonModel(wM, bDeg, skinKey) {
    const prof = SKINS[skinKey];
    const m = 12;
    const strips = [];
    const dz = H_WALL / m;
    for (let k = 0; k < m; k++) {
      const z1 = H_WALL - k * dz;
      const z2 = H_WALL - (k + 1) * dz;
      strips.push({ face: "L", p1: [0, z1], p2: [0, z2], len: dz, lo: z2, hi: z1 });
    }
    const dx = wM / m;
    for (let k = 0; k < m; k++) {
      const x1 = k * dx;
      const x2 = (k + 1) * dx;
      strips.push({ face: "F", p1: [x1, 0], p2: [x2, 0], len: dx, lo: x1, hi: x2 });
    }
    for (let k = 0; k < m; k++) {
      const z1 = k * dz;
      const z2 = (k + 1) * dz;
      strips.push({ face: "R", p1: [wM, z1], p2: [wM, z2], len: dz, lo: z1, hi: z2 });
    }
    const n = strips.length;
    const vf = Array.from({ length: n }, () => new Array(n).fill(0));
    const vfSky = new Array(n).fill(0);
    for (let i = 0; i < n; i++) {
      const si = strips[i];
      const [p1, p2] = [si.p1, si.p2];
      for (let j = 0; j < n; j++) {
        const sj = strips[j];
        if (si.face === sj.face) continue;
        const [q1, q2] = [sj.p1, sj.p2];
        const cr = Math.hypot(p1[0] - q1[0], p1[1] - q1[1]) + Math.hypot(p2[0] - q2[0], p2[1] - q2[1]);
        const un = Math.hypot(p2[0] - q1[0], p2[1] - q1[1]) + Math.hypot(p1[0] - q2[0], p1[1] - q2[1]);
        vf[i][j] = Math.max(0, (cr - un) / (2 * si.len));
      }
      const crS = Math.hypot(p1[0] - wM, p1[1] - H_WALL) + Math.hypot(p2[0], p2[1] - H_WALL);
      const unS = Math.hypot(p2[0] - wM, p2[1] - H_WALL) + Math.hypot(p1[0], p1[1] - H_WALL);
      vfSky[i] = Math.max(0, (crS - unS) / (2 * si.len));
    }

    const beta = (bDeg * Math.PI) / 180;
    const sinB = Math.sin(beta);
    const cosB = Math.cos(beta);
    const tanB = Math.tan(beta);
    const cotB = 1 / tanB;
    const xSh = H_WALL * cotB;
    const zSh = Math.max(0, H_WALL - wM * tanB);
    const ov = (a0, a1, b0, b1) => Math.max(0, Math.min(a1, b1) - Math.max(a0, b0));

    const eCol = new Array(n).fill(0);
    for (let i = 0; i < n; i++) {
      const s = strips[i];
      if (s.face === "F") eCol[i] += I_BEAM * sinB * (ov(s.lo, s.hi, xSh, wM) / s.len);
      else if (s.face === "R") eCol[i] += I_BEAM * cosB * (ov(s.lo, s.hi, zSh, H_WALL) / s.len);
    }

    const specRibbons = [];
    if (prof.wSpec > 0 && H_WALL > zSh) {
      let curFace = "R";
      let cLo = zSh;
      let cHi = H_WALL;
      let curI = I_BEAM * prof.wSpec;
      const dzDrop = wM * tanB;
      while (curI > 1e-12 && cHi > cLo + 1e-12) {
        specRibbons.push({ face: curFace, lo: cLo, hi: cHi, beamI: curI });
        const fHi = Math.min(cHi, dzDrop);
        if (fHi > cLo) {
          const xLo = curFace === "R" ? wM - fHi * cotB : cLo * cotB;
          const xHi = curFace === "R" ? wM - cLo * cotB : fHi * cotB;
          for (let i = m; i < 2 * m; i++) {
            const o = ov(strips[i].lo, strips[i].hi, xLo, xHi);
            if (o > 0) eCol[i] += curI * sinB * (o / strips[i].len);
          }
        }
        const wLoSrc = Math.max(cLo, dzDrop);
        if (cHi > wLoSrc) {
          const opp = curFace === "R" ? "L" : "R";
          const oLo = wLoSrc - dzDrop;
          const oHi = cHi - dzDrop;
          for (let i = 0; i < n; i++) {
            if (strips[i].face === opp) {
              const o = ov(strips[i].lo, strips[i].hi, oLo, oHi);
              if (o > 0) eCol[i] += curI * cosB * (o / strips[i].len);
            }
          }
          curFace = opp;
          cLo = oLo;
          cHi = oHi;
          curI *= prof.wSpec;
        } else {
          break;
        }
      }
    }

    const matSw = Array.from({ length: n }, () => new Array(n).fill(0));
    const rhsSw = new Array(n).fill(0);
    for (let i = 0; i < n; i++) {
      const isW = strips[i].face !== "F";
      const rD = isW ? prof.wDiff : prof.fDiff;
      const rH = rD + (isW ? prof.wSpec : 0);
      rhsSw[i] = rD * eCol[i] + rH * I_DIFF * vfSky[i];
      for (let j = 0; j < n; j++) matSw[i][j] = (i === j ? 1 : 0) - rH * vf[i][j];
    }
    const jSw = solveLinear36(matSw, rhsSw);
    const qSwAbs = strips.map((s, i) => {
      const aExt = s.face !== "F" ? prof.wAbs : prof.fAbs;
      let gD = I_DIFF * vfSky[i];
      for (let j = 0; j < n; j++) gD += vf[i][j] * jSw[j];
      return aExt * (eCol[i] + gD);
    });

    const tAirK = 34.0 + 273.15;
    const tCoreK = 27.0 + 273.15;
    const jSkyDay = 0.78 * SIGMA_SB * Math.pow(tAirK, 4);
    const tK = new Array(n).fill(tAirK + 4);
    let jLw = new Array(n).fill(SIGMA_SB * Math.pow(tAirK, 4));
    for (let it = 0; it < 40; it++) {
      let maxChg = 0;
      const jNext = new Array(n).fill(0);
      for (let i = 0; i < n; i++) {
        const uSub = strips[i].face !== "F" ? prof.wU : prof.fU;
        let gLw = vfSky[i] * jSkyDay;
        for (let j = 0; j < n; j++) gLw += vf[i][j] * jLw[j];
        const ti = tK[i];
        const fv = qSwAbs[i] + EPS_LW * (gLw - SIGMA_SB * Math.pow(ti, 4)) - 10.5 * (ti - tAirK) - uSub * (ti - tCoreK);
        const df = -4 * EPS_LW * SIGMA_SB * Math.pow(ti, 3) - 10.5 - uSub;
        const dt = -fv / df;
        const tn = ti + dt;
        tK[i] = tn;
        jNext[i] = EPS_LW * SIGMA_SB * Math.pow(tn, 4) + (1 - EPS_LW) * gLw;
        maxChg = Math.max(maxChg, Math.abs(dt), Math.abs(jNext[i] - jLw[i]));
      }
      jLw = jNext;
      if (maxChg < 1e-10) break;
    }

    const aTot = 2 * Math.PI * R_PED * H_PED + Math.PI * R_PED * R_PED;
    const fpBeam = (2 * R_PED * H_PED * cosB + Math.PI * R_PED * R_PED * sinB) / aTot;
    let tmrtSum = 0;
    for (let q = 0; q < 8; q++) {
      const xp = (0.35 + 0.30 * ((q + 0.5) / 8)) * wM;
      let swDiffP = 0;
      let lwP = 0;
      const angSpan = (ax, az, bx, bz) => {
        let da = (Math.atan2(bz - Z_PED, bx - xp) - Math.atan2(az - Z_PED, ax - xp)) % (2 * Math.PI);
        if (da < 0) da += 2 * Math.PI;
        if (da > Math.PI) da = 2 * Math.PI - da;
        return da / (2 * Math.PI);
      };
      const wSky = angSpan(wM, H_WALL, 0, H_WALL);
      swDiffP += wSky * I_DIFF;
      lwP += wSky * jSkyDay;
      for (let i = 0; i < n; i++) {
        const ws = angSpan(strips[i].p1[0], strips[i].p1[1], strips[i].p2[0], strips[i].p2[1]);
        swDiffP += ws * jSw[i];
        lwP += ws * jLw[i];
      }
      let swColP = Z_PED + xp * tanB > H_WALL ? fpBeam * I_BEAM : 0;
      for (const rib of specRibbons) {
        const zHit = rib.face === "R" ? Z_PED + (wM - xp) * tanB : Z_PED + xp * tanB;
        if (zHit >= rib.lo && zHit <= rib.hi) swColP += fpBeam * rib.beamI;
      }
      const sRad = ALPHA_SW_P * (swColP + swDiffP) + EPS_LW_P * lwP;
      tmrtSum += Math.pow(sRad / (EPS_LW_P * SIGMA_SB), 0.25) - 273.15;
    }
    const tmrtC = tmrtSum / 8;

    const tAirNK = 23.0 + 273.15;
    const tCoreNK = 29.5 + 273.15;
    const jSkyNight = 0.72 * SIGMA_SB * Math.pow(tAirNK, 4);
    const tnK = new Array(n).fill(0.5 * (tAirNK + tCoreNK));
    let jN = new Array(n).fill(SIGMA_SB * Math.pow(tnK[0], 4));
    for (let it = 0; it < 40; it++) {
      let maxChg = 0;
      const jNext = new Array(n).fill(0);
      for (let i = 0; i < n; i++) {
        const uSub = strips[i].face !== "F" ? prof.wU : prof.fU;
        let gN = vfSky[i] * jSkyNight;
        for (let j = 0; j < n; j++) gN += vf[i][j] * jN[j];
        const ti = tnK[i];
        const fv = EPS_LW * (gN - SIGMA_SB * Math.pow(ti, 4)) - 5.5 * (ti - tAirNK) - uSub * (ti - tCoreNK);
        const df = -4 * EPS_LW * SIGMA_SB * Math.pow(ti, 3) - 5.5 - uSub;
        const dt = -fv / df;
        const tn = ti + dt;
        tnK[i] = tn;
        jNext[i] = EPS_LW * SIGMA_SB * Math.pow(tn, 4) + (1 - EPS_LW) * gN;
        maxChg = Math.max(maxChg, Math.abs(dt), Math.abs(jNext[i] - jN[i]));
      }
      jN = jNext;
      if (maxChg < 1e-10) break;
    }

    let tFloorDay = 0;
    let tFloorNight = 0;
    let qNightSum = 0;
    for (let i = m; i < 2 * m; i++) {
      tFloorDay += tK[i] - 273.15;
      tFloorNight += tnK[i] - 273.15;
      let gN = vfSky[i] * jSkyNight;
      for (let j = 0; j < n; j++) gN += vf[i][j] * jN[j];
      qNightSum += strips[i].len * EPS_LW * (SIGMA_SB * Math.pow(tnK[i], 4) - gN);
    }

    const svfFloor = Math.sqrt(1 + Math.pow(H_WALL / wM, 2)) - H_WALL / wM;
    const shadePct = Math.min(100, (xSh / wM) * 100);
    return {
      tmrtC,
      tFloorDay: tFloorDay / m,
      tFloorNight: tFloorNight / m,
      qNight: qNightSum / wM,
      svfFloor,
      shadePct,
      xSh,
      zSh,
      specRibbons,
    };
  }

  let skinToggle = null;
  let cycleToggle = null;
  let widthSlider = null;
  let sunSlider = null;

  function syncInsight() {
    const res = solveCanyonModel(widthM, betaDeg, skin);
    const courtRef = skin === "courtyard" ? res : solveCanyonModel(widthM, betaDeg, "courtyard");
    if (cycle === "night") {
      if (res.qNight < 30.0) {
        pg.setInsight(
          `Narrow alley (W = ${widthM.toFixed(1)} m, SVF = ${res.svfFloor.toFixed(2)}): warm opposing walls trap infrared heat, cutting floor purge to ${res.qNight.toFixed(1)} < 30.0 W/m².`,
          `Callejón estrecho (W = ${widthM.toFixed(1)} m, SVF = ${res.svfFloor.toFixed(2)}): los muros tibios atrapan el infrarrojo y bajan la purga nocturna a ${res.qNight.toFixed(1)} < 30.0 W/m².`
        );
      } else {
        pg.setInsight(
          `Night sky view (SVF = ${res.svfFloor.toFixed(2)} at W = ${widthM.toFixed(1)} m): the floor radiates ${res.qNight.toFixed(1)} W/m² upward, cooling pavers to ${res.tFloorNight.toFixed(1)} °C.`,
          `Cielo nocturno abierto (SVF = ${res.svfFloor.toFixed(2)} con W = ${widthM.toFixed(1)} m): el piso purga ${res.qNight.toFixed(1)} W/m² al cielo y baja a ${res.tFloorNight.toFixed(1)} °C.`
        );
      }
      return;
    }
    if (skin === "glass") {
      const diff = res.tmrtC - courtRef.tmrtC;
      pg.setInsight(
        `Specular glass facade + dark asphalt (W = ${widthM.toFixed(1)} m, β = ${betaDeg}°): mirror down-bounce and ${res.tFloorDay.toFixed(1)} °C asphalt bring walkway T_mrt to ${res.tmrtC.toFixed(1)} °C (${diff >= 0 ? "+" : ""}${diff.toFixed(1)} °C vs. courtyard).`,
        `Fachada de cristal especular + asfalto oscuro (W = ${widthM.toFixed(1)} m, β = ${betaDeg}°): el rebote espejo y el asfalto a ${res.tFloorDay.toFixed(1)} °C llevan T_mrt a ${res.tmrtC.toFixed(1)} °C (${diff >= 0 ? "+" : ""}${diff.toFixed(1)} °C frente al patio).`
      );
    } else if (res.tmrtC <= 50.0 && res.qNight >= 30.0) {
      pg.setInsight(
        `Courtyard window (W = ${widthM.toFixed(1)} m, H/W = ${(H_WALL / widthM).toFixed(2)}): ${res.shadePct.toFixed(0)}% floor shade keeps walkway T_mrt at ${res.tmrtC.toFixed(1)} °C while preserving ${res.qNight.toFixed(1)} W/m² night purge.`,
        `Ventana de patio (W = ${widthM.toFixed(1)} m, H/W = ${(H_WALL / widthM).toFixed(2)}): ${res.shadePct.toFixed(0)}% de sombra mantiene T_mrt en ${res.tmrtC.toFixed(1)} °C y conserva ${res.qNight.toFixed(1)} W/m² de purga nocturna.`
      );
    } else {
      pg.setInsight(
        `At W = ${widthM.toFixed(1)} m and β = ${betaDeg}°, floor shade is ${res.shadePct.toFixed(0)}%, walkway T_mrt reaches ${res.tmrtC.toFixed(1)} °C, and night floor purge is ${res.qNight.toFixed(1)} W/m².`,
        `Con W = ${widthM.toFixed(1)} m y β = ${betaDeg}°, la sombra cubre ${res.shadePct.toFixed(0)}% del piso, T_mrt llega a ${res.tmrtC.toFixed(1)} °C y la purga nocturna es ${res.qNight.toFixed(1)} W/m².`
      );
    }
  }

  skinToggle = pg.addToggleGroup({
    options: [
      { id: "courtyard", labelEn: "Lime Courtyard", labelEs: "Patio Encalado" },
      { id: "glass", labelEn: "Glass Avenue", labelEs: "Avenida de Cristal" },
    ],
    value: skin,
    onChange: (v) => {
      skin = v;
      syncInsight();
    },
  });

  cycleToggle = pg.addToggleGroup({
    options: [
      { id: "day", labelEn: "Midday Sun", labelEs: "Sol Diurno" },
      { id: "night", labelEn: "Night Sky", labelEs: "Cielo Nocturno" },
    ],
    value: cycle,
    onChange: (v) => {
      cycle = v;
      syncInsight();
    },
  });

  widthSlider = pg.addRange({
    labelEn: "Street Width",
    labelEs: "Ancho de Calle",
    min: 4.0,
    max: 24.0,
    step: 0.5,
    value: widthM,
    formatValue: (v) => `${v.toFixed(1)} m`,
    onInput: (v) => {
      widthM = v;
      syncInsight();
    },
  });

  sunSlider = pg.addRange({
    labelEn: "Sun Altitude",
    labelEs: "Altura Solar",
    min: 25,
    max: 80,
    step: 1,
    value: betaDeg,
    formatValue: (v) => `${Math.round(v)}°`,
    onInput: (v) => {
      betaDeg = Math.round(v);
      syncInsight();
    },
  });

  syncInsight();

  const STAGE_CX = 264;
  const FLOOR_Y = 336;
  const PX_PER_M = 13.5;

  pg.onPointer({
    down: (pt) => {
      if (pt.x > 512) return;
      if (pt.y < 130) {
        dragTarget = "sun";
        betaDeg = clamp(Math.round(80 - ((pt.y - 36) / 86) * 55), 25, 80);
        sunSlider.setValue(betaDeg);
        syncInsight();
      } else {
        dragTarget = "width";
        const halfPx = Math.abs(pt.x - STAGE_CX);
        const rawW = Math.round(((halfPx * 2) / PX_PER_M) * 2) / 2;
        widthM = clamp(rawW, 4.0, 24.0);
        widthSlider.setValue(widthM);
        syncInsight();
      }
    },
    move: (pt, active) => {
      if (!active || !dragTarget) return;
      if (dragTarget === "sun") {
        betaDeg = clamp(Math.round(80 - ((pt.y - 36) / 86) * 55), 25, 80);
        sunSlider.setValue(betaDeg);
      } else {
        const halfPx = Math.abs(pt.x - STAGE_CX);
        const rawW = Math.round(((halfPx * 2) / PX_PER_M) * 2) / 2;
        widthM = clamp(rawW, 4.0, 24.0);
        widthSlider.setValue(widthM);
      }
      syncInsight();
    },
    up: () => {
      dragTarget = null;
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") {
      widthM = clamp(widthM - 0.5, 4.0, 24.0);
      widthSlider.setValue(widthM);
      syncInsight();
      return true;
    }
    if (ev.key === "ArrowRight") {
      widthM = clamp(widthM + 0.5, 4.0, 24.0);
      widthSlider.setValue(widthM);
      syncInsight();
      return true;
    }
    if (ev.key === "ArrowUp") {
      betaDeg = clamp(betaDeg + 2, 25, 80);
      sunSlider.setValue(betaDeg);
      syncInsight();
      return true;
    }
    if (ev.key === "ArrowDown") {
      betaDeg = clamp(betaDeg - 2, 25, 80);
      sunSlider.setValue(betaDeg);
      syncInsight();
      return true;
    }
    if (ev.key === "g" || ev.key === "G") {
      skin = skin === "courtyard" ? "glass" : "courtyard";
      skinToggle.setValue(skin);
      syncInsight();
      return true;
    }
    if (ev.key === "n" || ev.key === "N") {
      cycle = cycle === "day" ? "night" : "day";
      cycleToggle.setValue(cycle);
      syncInsight();
      return true;
    }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    const res = solveCanyonModel(widthM, betaDeg, skin);
    const wallHpx = H_WALL * PX_PER_M;
    const roofY = FLOOR_Y - wallHpx;
    const canyonPx = widthM * PX_PER_M;
    const leftX = STAGE_CX - canyonPx / 2;
    const rightX = STAGE_CX + canyonPx / 2;
    const bldgW = Math.max(32, Math.min(72, (486 - canyonPx) * 0.5));

    pg.text(
      pg.L(
        "DRAG SUN VERTICAL FOR ALTITUDE · DRAG FACADES HORIZONTAL FOR STREET WIDTH",
        "ARRASTRA EL SOL EN VERTICAL · ARRASTRA LAS FACHADAS PARA EL ANCHO DE CALLE"
      ),
      264,
      20,
      { align: "center", size: 11, color: pal.slate }
    );

    // Sky backdrop inside stage frame
    c2d.save();
    const skyGrad = c2d.createLinearGradient(0, 30, 0, FLOOR_Y);
    if (cycle === "night") {
      skyGrad.addColorStop(0, "#0b1528");
      skyGrad.addColorStop(1, "#1c2d4a");
    } else {
      skyGrad.addColorStop(0, pal.dark ? "#13294b" : "#93c5fd");
      skyGrad.addColorStop(1, pal.dark ? "#243b55" : "#fef3c7");
    }
    c2d.fillStyle = skyGrad;
    c2d.fillRect(22, 30, 484, FLOOR_Y - 30);
    c2d.restore();

    if (cycle === "day") {
      // Sun orb & cast shadow polygon from left roof cornice (leftX, roofY)
      const sunY = 38 + ((80 - betaDeg) / 55) * 84;
      const sunX = Math.max(46, leftX - 24);
      pg.circle(sunX, sunY, 15, "#fde047", "#d97706", 2);

      const xShPx = Math.min(canyonPx, res.xSh * PX_PER_M);
      const zShPx = res.zSh * PX_PER_M;
      const shPoly =
        res.xSh < widthM
          ? [
              [leftX, roofY],
              [leftX + xShPx, FLOOR_Y],
              [leftX, FLOOR_Y],
            ]
          : [
              [leftX, roofY],
              [rightX, FLOOR_Y - zShPx],
              [rightX, FLOOR_Y],
              [leftX, FLOOR_Y],
            ];
      fillPoly(c2d, shPoly, "rgba(15, 23, 42, 0.34)", null, 0);

      // Sunlit right wall highlight band
      const litTopY = roofY;
      const litBotY = FLOOR_Y - zShPx;
      if (litBotY > litTopY + 1) {
        pg.line(rightX - 2, litTopY, rightX - 2, litBotY, "#f59e0b", 4);
      }

      // Specular glass mirror down-bounce rays vs diffuse courtyard upward scatter
      if (skin === "glass" && litBotY > litTopY + 4) {
        const tanB = Math.tan((betaDeg * Math.PI) / 180);
        for (let frac = 0.22; frac <= 0.88; frac += 0.32) {
          const zSrc = res.zSh + frac * (H_WALL - res.zSh);
          const ySrc = FLOOR_Y - zSrc * PX_PER_M;
          const xHitM = widthM - zSrc / tanB;
          if (xHitM >= 0) {
            const xDst = leftX + xHitM * PX_PER_M;
            pg.arrow(rightX - 3, ySrc, xDst, FLOOR_Y - 4, pal.minium, 2.2, 7);
          } else {
            const zOpp = zSrc - widthM * tanB;
            pg.arrow(rightX - 3, ySrc, leftX + 3, FLOOR_Y - zOpp * PX_PER_M, pal.minium, 2.0, 7);
          }
        }
      } else if (skin === "courtyard" && litBotY > litTopY + 4) {
        const yMid = 0.5 * (litTopY + litBotY);
        pg.arrow(rightX - 4, yMid, STAGE_CX - 10, roofY - 16, pal.verdigris, 1.9, 6);
        pg.arrow(rightX - 4, yMid + 14, STAGE_CX + 18, roofY - 16, pal.verdigris, 1.9, 6);
      }
    } else {
      // Nocturnal Sky-View Factor wedge from street floor midpoint up to roof cornices
      fillPoly(
        c2d,
        [
          [STAGE_CX, FLOOR_Y - 2],
          [leftX, roofY],
          [rightX, roofY],
        ],
        "rgba(99, 230, 190, 0.18)",
        pal.verdigris,
        1.4
      );
      pg.arrow(STAGE_CX, FLOOR_Y - 12, STAGE_CX, roofY - 22, "#63e6be", 2.4, 8);
      if (res.qNight < 30.0) {
        pg.arrow(leftX + 6, FLOOR_Y - 64, rightX - 6, FLOOR_Y - 52, "#ff9b8a", 2.0, 6);
        pg.arrow(rightX - 6, FLOOR_Y - 96, leftX + 6, FLOOR_Y - 84, "#ff9b8a", 2.0, 6);
      }
    }

    // Left and right building masses
    const wallFill =
      skin === "courtyard"
        ? pal.dark ? "#d6cbb8" : "#efe7d6"
        : pal.dark ? "#334155" : "#64748b";
    pg.roundRect(leftX - bldgW, roofY, bldgW, wallHpx, 2, wallFill, pal.ink, 1.6);
    pg.roundRect(rightX, roofY, bldgW, wallHpx, 2, wallFill, pal.ink, 1.6);

    // Architectural window bays (recessed shutters vs curtain-wall mullions)
    for (let fl = 0; fl < 3; fl++) {
      const wy = roofY + 18 + fl * 50;
      if (skin === "courtyard") {
        pg.roundRect(leftX - bldgW * 0.62, wy, 12, 24, 2, pal.slate, pal.ink, 1);
        pg.roundRect(rightX + bldgW * 0.34, wy, 12, 24, 2, pal.slate, pal.ink, 1);
      } else {
        pg.line(leftX - bldgW + 4, wy + 26, leftX - 2, wy + 26, "#cbd5e1", 1.2);
        pg.line(rightX + 2, wy + 26, rightX + bldgW - 4, wy + 26, "#cbd5e1", 1.2);
      }
    }

    // Street floor slab
    const floorFill = skin === "courtyard" ? (pal.dark ? "#4a4236" : "#dfd3be") : "#1f2937";
    pg.roundRect(22, FLOOR_Y, 484, 24, 2, floorFill, pal.ruleStrong, 1.5);

    // Standing pedestrian in central walkway (z_p = 1.10 m)
    const hotPed = cycle === "day" && res.tmrtC > 50.0;
    const pedCol = cycle === "night" ? "#63e6be" : hotPed ? pal.minium : pal.verdigris;
    pg.line(STAGE_CX, FLOOR_Y - 1, STAGE_CX, FLOOR_Y - 18, pedCol, 3.2);
    pg.circle(STAGE_CX, FLOOR_Y - 23, 4.2, pedCol, pal.card, 1.1);

    pg.text(
      `H = 12.0 m · W = ${widthM.toFixed(1)} m (H/W = ${(H_WALL / widthM).toFixed(2)})`,
      STAGE_CX,
      FLOOR_Y + 16,
      { align: "center", size: 11, font: "mono", color: skin === "glass" ? "#f8fafc" : pal.ink }
    );

    // Right telemetry panel
    const rx = 520;
    const ry = 34;
    const rw = 218;
    const rh = 330;
    pg.roundRect(rx, ry, rw, rh, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(
      pg.L("RADIATIVE CANYON READOUT", "LECTURA RADIATIVA URBANA"),
      rx + rw / 2,
      ry + 24,
      { align: "center", size: 11, color: pal.ink }
    );
    pg.line(rx + 16, ry + 36, rx + rw - 16, ry + 36, pal.rule, 1);

    pg.text(
      pg.L(`Floor Shade: ${res.shadePct.toFixed(1)}%`, `Sombra en Piso: ${res.shadePct.toFixed(1)}%`),
      rx + 16,
      ry + 62,
      { readout: true, size: 11, font: "mono", color: pal.ink }
    );
    pg.text(
      `Floor SVF ψ_sky: ${res.svfFloor.toFixed(3)}`,
      rx + 16,
      ry + 88,
      { size: 11, font: "mono", color: pal.prussian }
    );
    pg.text(
      `Walkway T_mrt: ${res.tmrtC.toFixed(1)} °C`,
      rx + 16,
      ry + 118,
      { readout: ["Walkway T_mrt", "T_mrt en el pasillo"], size: 12, font: "mono", color: res.tmrtC > 50.0 ? pal.minium : pal.verdigris }
    );
    pg.text(
      pg.L("Day Model Bound: ≤ 50.0 °C", "Tope Diurno Modelo: ≤ 50.0 °C"),
      rx + 16,
      ry + 138,
      { size: 11, color: pal.slate }
    );
    pg.text(
      pg.L(
        `Floor Day: ${res.tFloorDay.toFixed(1)} °C`,
        `Piso Día: ${res.tFloorDay.toFixed(1)} °C`
      ),
      rx + 16,
      ry + 168,
      { readout: true, size: 11, font: "mono", color: pal.sienna }
    );
    pg.text(
      pg.L(
        `Night Purge: ${res.qNight.toFixed(1)} W/m²`,
        `Purga Noche: ${res.qNight.toFixed(1)} W/m²`
      ),
      rx + 16,
      ry + 198,
      { readout: true, size: 11, font: "mono", color: res.qNight < 30.0 ? pal.minium : pal.verdigris }
    );
    pg.text(
      pg.L("Night Model Bound: ≥ 30.0 W/m²", "Piso Nocturno Modelo: ≥ 30.0 W/m²"),
      rx + 16,
      ry + 218,
      { size: 11, color: pal.slate }
    );
    pg.text(
      pg.L(
        `Floor Night: ${res.tFloorNight.toFixed(1)} °C`,
        `Piso Noche: ${res.tFloorNight.toFixed(1)} °C`
      ),
      rx + 16,
      ry + 246,
      { readout: true, size: 11, font: "mono", color: pal.ink }
    );

    const dayOk = res.tmrtC <= 50.0;
    const nightOk = res.qNight >= 30.0;
    const statusLabel =
      dayOk && nightOk
        ? pg.L("SHADED & NIGHT-PURGED", "SOMBRA Y PURGA EN RANGO")
        : !dayOk && !nightOk
          ? pg.L("DAY OVERHEAT & NIGHT TRAP", "SOBRECALOR Y TRAMPA NOCTURNA")
          : !dayOk
            ? pg.L("DAYTIME RADIANT OVERHEAT", "SOBRECALOR RADIATIVO")
            : pg.L("NIGHT SKY-VIEW TRAP", "TRAMPA NOCTURNA DE CIELO");

    pg.pill(statusLabel, rx + rw / 2, ry + 292, {
      align: "center",
      fill: dayOk && nightOk ? pal.verdigris : pal.minium,
      stroke: pal.ruleStrong,
      color: pal.card,
    });
  });
}

// =========================================================================
// A.19: Woven & Dowel-Yielding Bamboo-Timber Wind Frame Comparator
// =========================================================================
function a19(pg) {
  const H_EAVE = 2.6;
  const A_EAVE = 2.6;
  const RHO_AIR = 1.225;
  const CP_NET = 1.15;
  const KF_CORNER = 25.0;
  const KJ_INIT = 120.0;
  const ALPHA_H = 0.06;
  const M_SPLIT = 1.6;
  const M_RES = 0.4;
  const THETA_LIM = 0.05;
  const XI_BASE = 0.02;

  let gustMps = 42;
  let yieldKnm = 1.15;
  let preset = "woven";
  let dragActive = false;

  function solveFrame(vg, my) {
    const qPa = 0.5 * RHO_AIR * vg * vg;
    const fKn = (CP_NET * qPa * A_EAVE) / 1000.0;
    const mTot = fKn * H_EAVE;
    const mCorner = mTot / 4.0;
    const thetaY = my / KJ_INIT;
    const thetaEl = mCorner / (KF_CORNER + KJ_INIT);
    const mjEl = KJ_INIT * thetaEl;

    let split = false;
    let splitMode = "none";
    let thSplitMrad = 0.0;
    let yielded = false;
    let theta = thetaEl;
    let mj = mjEl;

    if (my >= M_SPLIT && mjEl >= M_SPLIT) {
      split = true;
      splitMode = "pre_yield";
      thSplitMrad = (M_SPLIT / KJ_INIT) * 1000.0;
    } else if (mjEl > my) {
      yielded = true;
      const kPost = KF_CORNER + ALPHA_H * KJ_INIT;
      const thetaDuct = (mCorner - my * (1.0 - ALPHA_H)) / kPost;
      const mjDuct = my + ALPHA_H * KJ_INIT * (thetaDuct - thetaY);
      if (mjDuct >= M_SPLIT) {
        split = true;
        splitMode = "post_yield";
        thSplitMrad = (thetaY + (M_SPLIT - my) / (ALPHA_H * KJ_INIT)) * 1000.0;
      } else {
        theta = thetaDuct;
        mj = mjDuct;
      }
    }

    let edBayJ = 0.0;
    let xiEq = XI_BASE;
    if (split) {
      mj = M_RES;
      theta = Math.max(0.0, (mCorner - M_RES) / KF_CORNER);
      yielded = false;
    } else {
      const plasticRot = Math.max(0.0, theta - thetaY);
      edBayJ = 16.0 * my * (1.0 - ALPHA_H) * plasticRot * 1000.0;
      const esBayJ = 0.5 * mTot * theta * 1000.0;
      xiEq = XI_BASE + (esBayJ > 0.0 ? edBayJ / (4.0 * Math.PI * esBayJ) : 0.0);
    }

    return {
      qPa,
      fKn,
      mTot,
      mCorner,
      theta,
      thetaMrad: theta * 1000.0,
      thetaY,
      thetaYMrad: thetaY * 1000.0,
      swayMm: theta * H_EAVE * 1000.0,
      mj,
      split,
      splitMode,
      thSplitMrad,
      yielded,
      edBayJ,
      xiPct: xiEq * 100.0,
      withinDrift: theta <= THETA_LIM,
    };
  }

  let modeToggle = null;
  let gustSlider = null;
  let yieldSlider = null;

  function syncInsight() {
    const r = solveFrame(gustMps, yieldKnm);
    if (r.split) {
      pg.setInsight(
        `Brittle culm split! At ${gustMps} m/s, fastener M_y = ${yieldKnm.toFixed(2)} kN·m drives M_j past the 1.60 kN·m hollow-culm wall limit, snapping to 0.40 kN·m residual (${r.thetaMrad.toFixed(1)} mrad sway).`,
        `¡Rajadura frágil del culmo! A ${gustMps} m/s, M_y = ${yieldKnm.toFixed(2)} kN·m empuja M_j sobre el límite de 1.60 kN·m de la caña hueca y cae a 0.40 kN·m (${r.thetaMrad.toFixed(1)} mrad).`
      );
    } else if (!r.withinDrift) {
      pg.setInsight(
        `Unsplit, but too much sway: M_y = ${yieldKnm.toFixed(2)} kN·m yields too early, letting bay drift reach ${r.thetaMrad.toFixed(1)} mrad (> 50.0 mrad model ceiling).`,
        `Sin rajadura, pero con deriva excesiva: M_y = ${yieldKnm.toFixed(2)} kN·m cede muy pronto y lleva el giro a ${r.thetaMrad.toFixed(1)} mrad (> 50.0 mrad del modelo).`
      );
    } else if (r.yielded) {
      pg.setInsight(
        `Ductile fuse active: joint yields at ${yieldKnm.toFixed(2)} kN·m (capping M_j = ${r.mj.toFixed(2)} ≤ 1.60 kN·m), holding drift to ${r.thetaMrad.toFixed(1)} mrad and dissipating ${r.edBayJ.toFixed(0)} J/cycle (ξ_eq = ${r.xiPct.toFixed(1)}%).`,
        `Fusible dúctil activo: la junta fluye en ${yieldKnm.toFixed(2)} kN·m (topando M_j = ${r.mj.toFixed(2)} ≤ 1.60 kN·m), limita el giro a ${r.thetaMrad.toFixed(1)} mrad y disipa ${r.edBayJ.toFixed(0)} J/ciclo (ξ_eq = ${r.xiPct.toFixed(1)}%).`
      );
    } else {
      pg.setInsight(
        `Elastic range at ${gustMps} m/s: joint moment M_j = ${r.mj.toFixed(2)} kN·m stays below yield (${yieldKnm.toFixed(2)} kN·m) with ${r.thetaMrad.toFixed(1)} mrad sway.`,
        `Rango elástico a ${gustMps} m/s: el momento M_j = ${r.mj.toFixed(2)} kN·m sigue debajo de la fluencia (${yieldKnm.toFixed(2)} kN·m) con ${r.thetaMrad.toFixed(1)} mrad de giro.`
      );
    }
  }

  function applyPreset(id) {
    preset = id;
    yieldKnm = id === "slack" ? 0.5 : id === "rigid" ? 2.2 : 1.15;
    if (yieldSlider) yieldSlider.setValue(yieldKnm);
    if (modeToggle) modeToggle.setValue(id);
    syncInsight();
  }

  modeToggle = pg.addToggleGroup({
    options: [
      { id: "woven", labelEn: "Woven Fuse (1.15)", labelEs: "Fusible Tejido (1.15)" },
      { id: "rigid", labelEn: "Rigid Bolt (2.20)", labelEs: "Perno Rígido (2.20)" },
      { id: "slack", labelEn: "Slack Lashing (0.50)", labelEs: "Amarre Flojo (0.50)" },
    ],
    value: preset,
    onChange: (id) => applyPreset(id),
  });

  gustSlider = pg.addRange({
    labelEn: "Peak Wind Gust Speed",
    labelEs: "Ráfaga Máxima de Viento",
    min: 15,
    max: 55,
    step: 1,
    value: gustMps,
    formatValue: (v) => `${Math.round(v)} m/s`,
    onInput: (v) => {
      gustMps = Math.round(v);
      syncInsight();
    },
  });

  function syncPresetFromYield() {
    preset =
      Math.abs(yieldKnm - 1.15) < 0.01
        ? "woven"
        : Math.abs(yieldKnm - 2.2) < 0.01
          ? "rigid"
          : Math.abs(yieldKnm - 0.5) < 0.01
            ? "slack"
            : "custom";
    if (modeToggle) modeToggle.setValue(preset);
  }

  yieldSlider = pg.addRange({
    labelEn: "Joint Yield Moment",
    labelEs: "Momento de Fluencia",
    min: 0.5,
    max: 2.4,
    step: 0.05,
    value: yieldKnm,
    formatValue: (v) => `${v.toFixed(2)} kN·m`,
    onInput: (v) => {
      yieldKnm = Math.round(v * 20) / 20;
      syncPresetFromYield();
      syncInsight();
    },
  });

  syncInsight();

  pg.onPointer({
    down: (pt) => {
      if (pt.x > 390) return;
      dragActive = true;
      gustMps = clamp(Math.round(15 + ((pt.x - 40) / 300) * 40), 15, 55);
      gustSlider.setValue(gustMps);
      syncInsight();
    },
    move: (pt, active) => {
      if (!active || !dragActive) return;
      gustMps = clamp(Math.round(15 + ((pt.x - 40) / 300) * 40), 15, 55);
      gustSlider.setValue(gustMps);
      syncInsight();
    },
    up: () => {
      dragActive = false;
    },
  });

  pg.onKey((ev) => {
    if (ev.ctrlKey || ev.metaKey || ev.altKey) return false;
    if (ev.key === "ArrowRight") {
      gustMps = clamp(gustMps + 1, 15, 55);
      gustSlider.setValue(gustMps);
      syncInsight();
      return true;
    }
    if (ev.key === "ArrowLeft") {
      gustMps = clamp(gustMps - 1, 15, 55);
      gustSlider.setValue(gustMps);
      syncInsight();
      return true;
    }
    if (ev.key === "ArrowUp") {
      yieldKnm = clamp(Math.round((yieldKnm + 0.05) * 20) / 20, 0.5, 2.4);
      yieldSlider.setValue(yieldKnm);
      syncPresetFromYield();
      syncInsight();
      return true;
    }
    if (ev.key === "ArrowDown") {
      yieldKnm = clamp(Math.round((yieldKnm - 0.05) * 20) / 20, 0.5, 2.4);
      yieldSlider.setValue(yieldKnm);
      syncPresetFromYield();
      syncInsight();
      return true;
    }
    if (ev.key === "b" || ev.key === "B") {
      const next = preset === "woven" ? "rigid" : preset === "rigid" ? "slack" : "woven";
      applyPreset(next);
      return true;
    }
    return false;
  });

  pg.startLoop((_dt, elapsed) => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    const r = solveFrame(gustMps, yieldKnm);
    const pulse = pg.reducedMotion() ? 1.0 : 0.86 + 0.14 * Math.sin(elapsed * 2.6);
    const swayPx = Math.min(72, r.thetaMrad * 0.92 * pulse);

    pg.text(
      pg.L(
        "DRAG HORIZONTALLY FOR WIND GUST · FLIP WOVEN FUSE VS. RIGID BOLT (MODEL ONLY)",
        "ARRASTRA EN HORIZONTAL LA RÁFAGA · ALTERNA FUSIBLE TEJIDO Y PERNO RÍGIDO (MODELO)"
      ),
      pg.W / 2,
      20,
      { align: "center", size: 11, color: pal.slate }
    );

    // Wind-stream ribbons entering left
    const windAlpha = 0.22 + ((gustMps - 15) / 40) * 0.45;
    for (let w = 0; w < 4; w++) {
      const wy = 92 + w * 54;
      const shift = pg.reducedMotion() ? 0 : ((elapsed * (45 + gustMps * 1.5) + w * 28) % 52);
      pg.arrow(24 + shift * 0.35, wy, 96 + swayPx * 0.35, wy, pal.prussian, 2.0 + windAlpha, 7);
    }
    pg.text(`${gustMps} m/s`, 56, 72, { align: "center", size: 11, font: "mono", color: pal.prussian });

    // Closed 4-corner portal bay (sill beam + 2 posts + eave beam + 4 knee braces)
    const baseLx = 112;
    const baseRx = 312;
    const baseY = 322;
    const topY = 104;
    const topLx = baseLx + swayPx;
    const topRx = baseRx + swayPx;

    // Ground datum & pinned sill shoes
    pg.line(76, baseY + 12, 376, baseY + 12, pal.ruleStrong, 2);
    pg.roundRect(baseLx - 10, baseY + 2, 20, 10, 2, pal.slate, pal.ink, 1.2);
    pg.roundRect(baseRx - 10, baseY + 2, 20, 10, 2, pal.slate, pal.ink, 1.2);

    // Sill beam, posts, and eave beam (bamboo-gold / timber-sienna)
    const postCol = r.split ? pal.minium : pal.sienna;
    pg.line(baseLx, baseY, baseRx, baseY, pal.sienna, 6);
    pg.line(baseLx, baseY, topLx, topY, postCol, 7);
    pg.line(baseRx, baseY, topRx, topY, postCol, 7);
    pg.line(topLx, topY, topRx, topY, pal.sienna, 6.5);

    // 4 Diagonal knee braces
    const kb = 44;
    const braces = [
      [topLx + (baseLx - topLx) * 0.22, topY + 48, topLx + kb, topY],
      [topRx + (baseRx - topRx) * 0.22, topY + 48, topRx - kb, topY],
      [baseLx + (topLx - baseLx) * 0.22, baseY - 48, baseLx + kb, baseY],
      [baseRx + (topRx - baseRx) * 0.22, baseY - 48, baseRx - kb, baseY],
    ];
    braces.forEach(([x1, y1, x2, y2]) => {
      pg.line(x1, y1, x2, y2, r.split ? pal.minium : pal.verdigris, r.split ? 2.0 : 4.2, r.split ? [5, 4] : null);
    });

    // 4 Corner joint markers (shape + color coded for colorblind clarity)
    const corners = [
      [topLx, topY],
      [topRx, topY],
      [baseLx, baseY],
      [baseRx, baseY],
    ];
    corners.forEach(([cx, cy]) => {
      if (r.split) {
        // Jagged crack bolt-split glyph
        pg.circle(cx, cy, 11, pal.card, pal.minium, 2.4);
        c2d.save();
        c2d.strokeStyle = pal.minium;
        c2d.lineWidth = 2.4;
        c2d.beginPath();
        c2d.moveTo(cx - 6, cy - 8);
        c2d.lineTo(cx + 2, cy - 1);
        c2d.lineTo(cx - 3, cy + 2);
        c2d.lineTo(cx + 6, cy + 9);
        c2d.stroke();
        c2d.restore();
      } else if (r.yielded) {
        // Diamond woven lashing fuse collar (energy-absorbing state)
        c2d.save();
        c2d.translate(cx, cy);
        c2d.rotate(Math.PI / 4);
        c2d.fillStyle = r.withinDrift ? pal.verdigris : pal.sienna;
        c2d.strokeStyle = pal.ink;
        c2d.lineWidth = 1.5;
        c2d.fillRect(-8, -8, 16, 16);
        c2d.strokeRect(-8, -8, 16, 16);
        c2d.restore();
      } else {
        pg.circle(cx, cy, 8, pal.prussian, pal.card, 1.5);
      }
    });

    pg.text(
      pg.L(
        `Sway Δ = ${r.swayMm.toFixed(1)} mm (${r.thetaMrad.toFixed(1)} mrad)`,
        `Deriva Δ = ${r.swayMm.toFixed(1)} mm (${r.thetaMrad.toFixed(1)} mrad)`
      ),
      218,
      352,
      { readout: true, align: "center", size: 11, font: "mono", color: r.withinDrift && !r.split ? pal.ink : pal.minium }
    );

    // Right panel: (theta, M_j) Hysteresis Loop vs. Culm-Split Ceiling
    const px = 406;
    const py = 36;
    const pw = 330;
    const ph = 324;
    pg.roundRect(px, py, pw, ph, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(
      pg.L("JOINT HYSTERESIS LOOP (θ vs. M_j)", "LAZO HISTERÉTICO DE JUNTA (θ vs. M_j)"),
      px + pw / 2,
      py + 22,
      { align: "center", size: 11, color: pal.ink }
    );

    const gx0 = px + 44;
    const gx1 = px + pw - 22;
    const gyMid = py + 152;
    const gxMid = 0.5 * (gx0 + gx1);
    const halfW = 0.5 * (gx1 - gx0);
    const halfH = 88;
    const maxThScale = Math.max(70.0, Math.ceil(Math.max(r.thetaMrad, r.thSplitMrad || 0.0) / 10.0) * 10.0);
    const mapX = (thMrad) => gxMid + clamp(thMrad / maxThScale, -1.0, 1.0) * halfW;
    const mapY = (mVal) => gyMid - clamp(mVal / 2.0, -1.0, 1.0) * halfH;

    // Axes & M_split = 1.60 kN*m dashed limit
    pg.line(gx0, gyMid, gx1, gyMid, pal.rule, 1);
    pg.line(gxMid, gyMid - halfH - 8, gxMid, gyMid + halfH + 8, pal.rule, 1);
    const ySplitTop = mapY(M_SPLIT);
    pg.line(gx0, ySplitTop, gx1, ySplitTop, pal.minium, 1.6, [5, 4]);
    pg.text(pg.L("Culm Split 1.60 kN·m", "Rajadura 1.60 kN·m"), gx1 - 4, ySplitTop - 6, {
      align: "end",
      size: 10,
      font: "mono",
      color: pal.minium,
    });
    const xLimR = mapX(50.0);
    pg.line(xLimR, gyMid - halfH, xLimR, gyMid + halfH, pal.sienna, 1.3, [3, 4]);
    pg.text("50 mrad", xLimR - 3, gyMid + halfH + 13, { align: "end", size: 9.5, font: "mono", color: pal.sienna });

    // Draw hysteresis loop or brittle fracture cliff
    if (r.split) {
      c2d.save();
      c2d.strokeStyle = pal.minium;
      c2d.lineWidth = 2.6;
      c2d.beginPath();
      c2d.moveTo(mapX(0), mapY(0));
      if (r.splitMode === "post_yield") {
        c2d.lineTo(mapX(r.thetaYMrad), mapY(yieldKnm));
      }
      c2d.lineTo(mapX(r.thSplitMrad), mapY(M_SPLIT));
      c2d.lineTo(mapX(r.thSplitMrad), mapY(M_RES));
      c2d.lineTo(mapX(r.thetaMrad), mapY(M_RES));
      c2d.stroke();
      c2d.restore();
    } else if (r.yielded) {
      const thM = r.thetaMrad;
      const thY = r.thetaYMrad;
      const mPeak = r.mj;
      const mDrop = 2.0 * yieldKnm * (1.0 - ALPHA_H);
      const pts = [
        [mapX(thM), mapY(mPeak)],
        [mapX(thM - 2.0 * thY * (1.0 - ALPHA_H)), mapY(mPeak - mDrop)],
        [mapX(-thM), mapY(-mPeak)],
        [mapX(-thM + 2.0 * thY * (1.0 - ALPHA_H)), mapY(-mPeak + mDrop)],
      ];
      fillPoly(c2d, pts, r.withinDrift ? "rgba(99, 230, 190, 0.24)" : "rgba(255, 180, 107, 0.24)", r.withinDrift ? pal.verdigris : pal.sienna, 2.3);
    } else {
      pg.line(mapX(-r.thetaMrad), mapY(-r.mj), mapX(r.thetaMrad), mapY(r.mj), pal.prussian, 2.4);
    }

    // Telemetry lines below chart
    pg.text(
      `M_j = ${r.mj.toFixed(2)} kN·m · E_D = ${r.edBayJ.toFixed(0)} J/cycle · ξ_eq = ${r.xiPct.toFixed(1)}%`,
      px + pw / 2,
      py + 274,
      { align: "center", size: 11, font: "mono", color: pal.ink }
    );

    const ok = !r.split && r.withinDrift;
    const pillTxt = r.split
      ? pg.L("BRITTLE CULM SPLIT", "RAJADURA FRÁGIL DEL CULMO")
      : !r.withinDrift
        ? pg.L("EXCESSIVE BAY SWAY", "DERIVA EXCESIVA DEL MARCO")
        : r.yielded
          ? pg.L("DUCTILE FUSE ABSORBING GUST", "FUSIBLE DÚCTIL DISIPANDO")
          : pg.L("ELASTIC · UNYIELDED", "ELÁSTICO · SIN FLUENCIA");

    pg.pill(pillTxt, px + pw / 2, py + 302, {
      align: "center",
      fill: ok ? pal.verdigris : pal.minium,
      stroke: pal.ruleStrong,
      color: pal.card,
    });
  });
}

export const PLAYGROUNDS = {
  a01,
  a02,
  a03,
  a04,
  a05,
  a06,
  a07,
  a08,
  a09,
  a10,
  a11,
  a12,
  a13,
  a14,
  a15,
  a16,
  a17,
  a18,
  a19,
};
