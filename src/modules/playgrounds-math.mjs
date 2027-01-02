/**
 * @module playgrounds-math
 * Phenomenon-first interactive playgrounds for Mathematics Folios M.01–M.19 (Law 24).
 * Pure HTML5 Canvas 2D + DOM button/range helpers via playground-host.mjs.
 * Zero innerHTML, zero inline styles, strict CSP & Trusted Types safe.
 */

function dist2(ax, ay, bx, by) {
  const dx = ax - bx;
  const dy = ay - by;
  return dx * dx + dy * dy;
}

// =========================================================================
// M.01: Modularity Proof-Chain Knockout (5-Stone Arch)
// =========================================================================
function m01(pg) {
  const stones = [
    { id: 0, en: "Frey Curve", es: "Curva de Frey", descEn: "Turns a counterexample a^p + b^p = c^p into an impossible elliptic curve.", descEs: "Convierte un contraejemplo a^p + b^p = c^p en una curva elíptica imposible." },
    { id: 1, en: "Galois Rep", es: "Rep. de Galois", descEn: "Extracts a finite mod-p symmetry fingerprint from the curve.", descEs: "Extrae una huella de simetría módulo p de la curva." },
    { id: 2, en: "Ribet Lowering", es: "Bajada de Ribet", descEn: "Strips away all large primes down to level 2.", descEs: "Elimina todos los primos grandes hasta llegar al nivel 2." },
    { id: 3, en: "Taylor-Wiles", es: "Taylor-Wiles", descEn: "Locks every deformation ring R to modular forms T (R = T).", descEs: "Empareja los anillos de deformación R con formas modulares T." },
    { id: 4, en: "Level-2 Empty", es: "Nivel 2 Vacío", descEn: "There are zero cusp forms at level 2, closing the trap.", descEs: "No existen formas cuspidadas de nivel 2, cerrando el argumento." },
  ];
  let knocked = -1;
  let cursorStone = 0;

  pg.addButton({
    labelEn: "Restore All 5 Stones",
    labelEs: "Restaurar 5 Piedras",
    onClick: () => {
      knocked = -1;
      syncInsight();
    },
  });

  function stoneCenters() {
    const cx = pg.W / 2;
    return stones.map((s, i) => {
      const t = (i - 2) / 2;
      const x = cx + t * 134;
      const y = 148 + t * t * 44;
      return { x, y, s };
    });
  }

  function syncInsight() {
    if (knocked < 0) {
      pg.setInsight(
        "All 5 stones lock in compression — click any stone to knock it out and watch why every link is needed.",
        "Las 5 piedras cierran el arco — haz clic en cualquiera para retirarla y ver por qué cada eslabón importa."
      );
    } else {
      const st = stones[knocked];
      pg.setInsight(
        `Without "${st.en}": ${st.descEn} The bridge collapses.`,
        `Sin "${st.es}": ${st.descEs} El puente colapsa.`
      );
    }
  }
  syncInsight();

  pg.onPointer({
    click: (pt) => {
      const pts = stoneCenters();
      for (const p of pts) {
        const isOut = knocked === p.s.id;
        const isBlocked = knocked >= 0 && p.s.id > knocked;
        const dy = isOut ? 115 : isBlocked ? 20 : 0;
        if (Math.abs(pt.x - p.x) < 58 && (Math.abs(pt.y - (p.y + dy)) < 34 || Math.abs(pt.y - p.y) < 34)) {
          cursorStone = p.s.id;
          knocked = knocked === p.s.id ? -1 : p.s.id;
          syncInsight();
          return;
        }
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { cursorStone = (cursorStone + 1) % 5; return true; }
    if (ev.key === "ArrowLeft") { cursorStone = (cursorStone + 4) % 5; return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      knocked = knocked === cursorStone ? -1 : cursorStone;
      syncInsight();
      return true;
    }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    const pts = stoneCenters();
    pg.line(70, 325, pg.W - 70, 325, pal.ruleStrong, 2);
    pg.text(pg.L("MODULARITY PROOF ARCH · CLICK A STONE TO TEST NECESSITY", "ARCO MODULAR · HAZ CLIC EN UNA PIEDRA PARA PROBAR SU NECESIDAD"), pg.W / 2, 42, { align: "center", size: 12, color: pal.slate });

    // Support piers
    pg.roundRect(75, 222, 48, 103, 6, pal.deep, pal.ruleStrong, 1.5);
    pg.roundRect(pg.W - 123, 222, 48, 103, 6, pal.deep, pal.ruleStrong, 1.5);

    // Compression / broken chain line
    for (let i = 0; i < pts.length - 1; i++) {
      const broken = knocked === i || knocked === i + 1 || (knocked >= 0 && i >= knocked);
      pg.line(pts[i].x, pts[i].y, pts[i + 1].x, pts[i + 1].y, broken ? pal.minium : pal.verdigris, 3, broken ? [6, 5] : null);
    }

    pts.forEach((p) => {
      const isOut = knocked === p.s.id;
      const isBlocked = knocked >= 0 && p.s.id > knocked;
      const dy = isOut ? 115 : isBlocked ? 20 : 0;
      const fill = isOut ? pal.bg : isBlocked ? pal.deep : pal.card;
      const stroke = isOut ? pal.minium : isBlocked ? pal.sienna : pal.prussian;
      pg.roundRect(p.x - 56, p.y - 30 + dy, 112, 60, 10, fill, stroke, 2);
      if (focused && cursorStone === p.s.id) {
        pg.roundRect(p.x - 60, p.y - 34 + dy, 120, 68, 12, null, pal.ink, 2);
      }
      pg.text(`${p.s.id + 1}. ${pg.L(p.s.en, p.s.es)}`, p.x, p.y - 2 + dy, {
        align: "center",
        baseline: "middle",
        size: 12,
        color: isOut ? pal.minium : pal.ink,
      });
      if (isOut) {
        pg.text(pg.L("KNOCKED OUT", "RETIRADA"), p.x, p.y + 16 + dy, { align: "center", size: 10, color: pal.minium });
      }
    });

    const ok = knocked < 0;
    pg.pill(
      ok ? pg.L("ARCH LOCKED · NO COUNTEREXAMPLE SURVIVES", "ARCO CERRADO · SIN CONTRAEJEMPLO") : pg.L("GAP IN CHAIN · PROOF STALLS", "BRECHA EN LA CADENA · SIN CIERRE"),
      pg.W / 2,
      362,
      { align: "center", fill: ok ? pal.verdigris : pal.minium, stroke: ok ? pal.verdigris : pal.minium, color: pal.card }
    );
  });
}

// =========================================================================
// M.02: Riemann Critical-Strip Spiral Explorer
// =========================================================================
function m02(pg) {
  let sigma = 0.5;
  let tVal = 14.1347;
  const knownZeros = [14.1347, 21.022, 25.0109, 30.4249];

  const tSlider = pg.addRange({
    labelEn: "Height t",
    labelEs: "Altura t",
    min: 4,
    max: 35,
    step: 0.01,
    value: tVal,
    formatValue: (v) => v.toFixed(2),
    onInput: (v) => {
      tVal = v;
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Snap to First Zero (t = 14.13)",
    labelEs: "Ir al Primer Cero (t = 14.13)",
    accent: true,
    onClick: () => {
      sigma = 0.5;
      tVal = 14.1347;
      tSlider.setValue(tVal);
      syncInsight();
    },
  });

  pg.addButton({
    labelEn: "Move Off Critical Line (σ = 0.72)",
    labelEs: "Salir de la Línea (σ = 0.72)",
    onClick: () => {
      sigma = 0.72;
      syncInsight();
    },
  });

  function dirichletPartialSums(sig, t, nMax = 65) {
    // Alternating eta partial sums relate cleanly to zeta(s) / (1 - 2^(1-s)) inside critical strip
    let rx = 0;
    let ry = 0;
    const pts = [{ x: 0, y: 0 }];
    for (let n = 1; n <= nMax; n++) {
      const sign = n % 2 === 1 ? 1 : -1;
      const mag = sign * Math.pow(n, -sig);
      const ang = -t * Math.log(n);
      rx += mag * Math.cos(ang);
      ry += mag * Math.sin(ang);
      pts.push({ x: rx, y: ry });
    }
    const fac = 1 - Math.pow(2, 1 - sig) * Math.cos(-t * Math.LN2);
    const facI = -Math.pow(2, 1 - sig) * Math.sin(-t * Math.LN2);
    const den = fac * fac + facI * facI || 1;
    const zx = (rx * fac + ry * facI) / den;
    const zy = (ry * fac - rx * facI) / den;
    return { pts, end: { x: rx, y: ry }, zetaMag: Math.hypot(zx, zy) };
  }

  function syncInsight() {
    const res = dirichletPartialSums(sigma, tVal);
    const onLine = Math.abs(sigma - 0.5) < 0.025;
    const nearZero = res.zetaMag < 0.25;
    if (onLine && nearZero) {
      pg.setInsight(
        `At σ = ${sigma.toFixed(2)}, t = ${tVal.toFixed(2)}: the spiral winds straight onto the origin (|ζ| ≈ ${res.zetaMag.toFixed(2)}).`,
        `En σ = ${sigma.toFixed(2)}, t = ${tVal.toFixed(2)}: la espiral se enrolla justo sobre el origen (|ζ| ≈ ${res.zetaMag.toFixed(2)}).`
      );
    } else if (!onLine) {
      pg.setInsight(
        `Off the critical line (σ = ${sigma.toFixed(2)}): steps shrink too fast or too slow, missing the origin (|ζ| ≈ ${res.zetaMag.toFixed(2)}).`,
        `Fuera de la línea crítica (σ = ${sigma.toFixed(2)}): los pasos se encogen distinto y no tocan el origen (|ζ| ≈ ${res.zetaMag.toFixed(2)}).`
      );
    } else {
      pg.setInsight(
        `Walking σ = 0.50 at t = ${tVal.toFixed(2)}: drag vertically across the strip to pass through the critical-line zeros.`,
        `Caminando σ = 0.50 en t = ${tVal.toFixed(2)}: arrastra verticalmente para cruzar los ceros de la línea crítica.`
      );
    }
  }
  syncInsight();

  pg.onPointer({
    down: updateFromPt,
    move: (pt, dragging) => {
      if (dragging) updateFromPt(pt);
    },
  });

  function updateFromPt(pt) {
    if (pt.x >= 45 && pt.x <= 245 && pt.y >= 50 && pt.y <= 350) {
      sigma = Math.max(0.1, Math.min(0.9, (pt.x - 45) / 200));
      tVal = Math.max(4, Math.min(35, 35 - ((pt.y - 50) / 300) * 31));
      tSlider.setValue(tVal.toFixed(2));
      syncInsight();
    }
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") { sigma = Math.max(0.1, +(sigma - 0.02).toFixed(2)); syncInsight(); return true; }
    if (ev.key === "ArrowRight") { sigma = Math.min(0.9, +(sigma + 0.02).toFixed(2)); syncInsight(); return true; }
    if (ev.key === "ArrowUp") { tVal = Math.min(35, +(tVal + 0.25).toFixed(2)); tSlider.setValue(tVal.toFixed(2)); syncInsight(); return true; }
    if (ev.key === "ArrowDown") { tVal = Math.max(4, +(tVal - 0.25).toFixed(2)); tSlider.setValue(tVal.toFixed(2)); syncInsight(); return true; }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();

    // Left: critical strip
    pg.roundRect(45, 50, 200, 300, 8, pal.card, pal.ruleStrong, 1.5);
    const critX = 45 + 0.5 * 200;
    pg.line(critX, 50, critX, 350, pal.verdigris, 2, [5, 4]);
    knownZeros.forEach((z) => {
      const zy = 50 + ((35 - z) / 31) * 300;
      pg.circle(critX, zy, 5, pal.verdigris, pal.card, 1.5);
    });
    const px = 45 + sigma * 200;
    const py = 50 + ((35 - tVal) / 31) * 300;
    pg.circle(px, py, 8, pal.minium, pal.card, 2);
    pg.text(pg.L("DRAG IN STRIP", "ARRASTRA AQUÍ"), 145, 36, { align: "center", size: 11, color: pal.slate });
    pg.text(`σ = ${sigma.toFixed(2)}`, 145, 372, { align: "center", size: 12, color: pal.ink });

    // Right: complex spiral (clipped strictly inside card)
    const cx = 505;
    const cy = 205;
    const scale = 125;
    pg.roundRect(285, 50, 430, 300, 10, pal.card, pal.ruleStrong, 1.5);
    pg.line(305, cy, 695, cy, pal.rule, 1);
    pg.line(cx, 68, cx, 332, pal.rule, 1);
    pg.circle(cx, cy, 5, pal.verdigris, pal.card, 1.5);
    pg.text("0 + 0i", cx + 8, cy - 8, { size: 11, color: pal.verdigris });

    const { pts, end } = dirichletPartialSums(sigma, tVal);
    pg.c2d.save();
    pg.c2d.beginPath();
    pg.c2d.rect(287, 52, 426, 296);
    pg.c2d.clip();
    pg.c2d.beginPath();
    pts.forEach((p, idx) => {
      const sx = cx + p.x * scale;
      const sy = cy - p.y * scale;
      if (idx === 0) pg.c2d.moveTo(sx, sy);
      else pg.c2d.lineTo(sx, sy);
    });
    pg.c2d.strokeStyle = pal.prussian;
    pg.c2d.lineWidth = 2;
    pg.c2d.stroke();
    pg.circle(cx + end.x * scale, cy - end.y * scale, 6, pal.minium, pal.card, 2);
    pg.c2d.restore();
    pg.text(pg.L("PARTIAL-SUM SPIRAL (65 TERMS)", "ESPIRAL DE SUMAS PARCIALES"), 500, 36, { align: "center", size: 11, color: pal.slate });
  });
}

// =========================================================================
// M.03: 3x3 Cap-Set Board (No 3-in-a-Line in F_3^2)
// =========================================================================
function m03(pg) {
  let sel = new Set([0, 1, 3, 4]); // 4-cap: (0,0),(1,0),(0,1),(1,1)

  function findLines() {
    const lines = [];
    const arr = [...sel].sort((a, b) => a - b);
    for (let i = 0; i < arr.length; i++) {
      for (let j = i + 1; j < arr.length; j++) {
        const ax = arr[i] % 3;
        const ay = Math.floor(arr[i] / 3);
        const bx = arr[j] % 3;
        const by = Math.floor(arr[j] / 3);
        const cx = (2 * bx - ax + 30) % 3; // -(ax+bx) mod 3
        const cy = (2 * by - ay + 30) % 3;
        const third = cy * 3 + cx;
        if (third > arr[j] && sel.has(third)) {
          lines.push([arr[i], arr[j], third]);
        }
      }
    }
    return lines;
  }

  function syncInsight() {
    const bad = findLines();
    if (bad.length > 0) {
      pg.setInsight(
        `${sel.size} tiles selected — red glow shows ${bad.length} forbidden line of 3 in F_3^2! Remove one tile.`,
        `${sel.size} casillas marcadas — la línea roja marca ${bad.length} trío colineal en F_3^2. Quita una.`
      );
    } else if (sel.size === 4) {
      pg.setInsight(
        "4 tiles with zero lines of 3! In 2D (3×3), 4 is the exact maximum possible cap set.",
        "¡4 casillas sin ninguna línea de 3! En 2D (3×3), 4 es exactamente el máximo posible."
      );
    } else {
      pg.setInsight(
        `${sel.size} safe tiles selected — try reaching 4 tiles without completing any line of 3.`,
        `${sel.size} casillas seguras — intenta llegar a 4 sin formar ninguna línea de 3.`
      );
    }
  }
  syncInsight();

  pg.addButton({
    labelEn: "Clear Board",
    labelEs: "Limpiar Tablero",
    onClick: () => {
      sel.clear();
      syncInsight();
    },
  });
  pg.addButton({
    labelEn: "Show Max 4-Cap",
    labelEs: "Ver Máximo de 4",
    accent: true,
    onClick: () => {
      sel = new Set([0, 1, 3, 4]);
      syncInsight();
    },
  });

  const gx = 160;
  const gy = 62;
  const cell = 92;
  let cursorCell = 0;

  pg.onPointer({
    click: (pt) => {
      const c = Math.floor((pt.x - gx) / cell);
      const r = Math.floor((pt.y - gy) / cell);
      if (c >= 0 && c < 3 && r >= 0 && r < 3) {
        const idx = r * 3 + c;
        cursorCell = idx;
        if (sel.has(idx)) sel.delete(idx);
        else sel.add(idx);
        syncInsight();
      }
    },
  });

  pg.onKey((ev) => {
    const col = cursorCell % 3;
    const row = Math.floor(cursorCell / 3);
    if (ev.key === "ArrowRight") { cursorCell = row * 3 + ((col + 1) % 3); return true; }
    if (ev.key === "ArrowLeft") { cursorCell = row * 3 + ((col + 2) % 3); return true; }
    if (ev.key === "ArrowDown") { cursorCell = ((row + 1) % 3) * 3 + col; return true; }
    if (ev.key === "ArrowUp") { cursorCell = ((row + 2) % 3) * 3 + col; return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      if (sel.has(cursorCell)) sel.delete(cursorCell);
      else sel.add(cursorCell);
      syncInsight();
      return true;
    }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    const bad = findLines();
    const badCells = new Set(bad.flat());

    pg.text(pg.L("CLICK TILES IN THE 3×3 MODULAR TORUS", "HAZ CLIC EN EL TABLERO MODULAR 3×3"), gx + 138, 38, { align: "center", size: 12, color: pal.slate });

    for (let r = 0; r < 3; r++) {
      for (let c = 0; c < 3; c++) {
        const idx = r * 3 + c;
        const x = gx + c * cell;
        const y = gy + r * cell;
        const on = sel.has(idx);
        const isBad = badCells.has(idx);
        const fill = !on ? pal.card : isBad ? pal.minium : pal.verdigris;
        pg.roundRect(x + 6, y + 6, cell - 12, cell - 12, 12, fill, on ? fill : pal.ruleStrong, 2);
        if (focused && cursorCell === idx) {
          pg.roundRect(x + 2, y + 2, cell - 4, cell - 4, 14, null, pal.ink, 2.5);
        }
        pg.text(`(${c},${r})`, x + cell / 2, y + cell / 2, {
          align: "center",
          baseline: "middle",
          size: 16,
          color: on ? pal.card : pal.ink,
        });
      }
    }

    bad.forEach((tri) => {
      for (let k = 0; k < 2; k++) {
        const a = tri[k];
        const b = tri[k + 1];
        pg.line(
          gx + (a % 3) * cell + cell / 2,
          gy + Math.floor(a / 3) * cell + cell / 2,
          gx + (b % 3) * cell + cell / 2,
          gy + Math.floor(b / 3) * cell + cell / 2,
          pal.ink,
          3,
          [6, 4]
        );
      }
    });

    // Right summary card
    pg.roundRect(495, 76, 215, 240, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("CAP SCORE", "PUNTUACIÓN"), 602, 114, { align: "center", size: 12, color: pal.slate });
    pg.text(`${sel.size} / 9`, 602, 162, { align: "center", size: 34, color: bad.length ? pal.minium : pal.verdigris });
    pg.text(
      bad.length ? pg.L("Collinear trio found!", "¡Hay un trío colineal!") : pg.L("Zero lines of 3", "Cero líneas de 3"),
      602,
      206,
      { align: "center", size: 14, color: bad.length ? pal.minium : pal.ink }
    );
    pg.text(pg.L("Max in 2D = 4", "Máx. en 2D = 4"), 602, 248, { align: "center", size: 12, color: pal.slate });
    pg.text(pg.L("Max in 3D = 9 · 4D = 20", "Máx. 3D = 9 · 4D = 20"), 602, 272, { align: "center", size: 12, color: pal.slate });
  });
}

// =========================================================================
// M.04: Sumset Doubling Explorer (|A + A| / |A|)
// =========================================================================
function m04(pg) {
  let setA = new Set([1, 2, 3, 4]);

  function computeSums() {
    const arr = [...setA].sort((a, b) => a - b);
    const sums = new Set();
    for (const a of arr) for (const b of arr) sums.add(a + b);
    return { arr, sums: [...sums].sort((a, b) => a - b) };
  }

  function syncInsight() {
    const { arr, sums } = computeSums();
    if (!arr.length) {
      pg.setInsight("Click numbers 0–11 to add elements to set A.", "Haz clic en números del 0 al 11 para formar el conjunto A.");
      return;
    }
    const ratio = sums.length / arr.length;
    pg.setInsight(
      `|A| = ${arr.length} yields |A + A| = ${sums.length} distinct sums (doubling ratio ${ratio.toFixed(2)}×). Tight progressions barely grow!`,
      `|A| = ${arr.length} produce |A + A| = ${sums.length} sumas distintas (razón ${ratio.toFixed(2)}×). Bloques ordenados casi no crecen.`
    );
  }
  syncInsight();

  pg.addButton({
    labelEn: "Compact Block {1,2,3,4}",
    labelEs: "Bloque {1,2,3,4}",
    onClick: () => {
      setA = new Set([1, 2, 3, 4]);
      syncInsight();
    },
  });
  pg.addButton({
    labelEn: "Scattered {0,1,4,9}",
    labelEs: "Disperso {0,1,4,9}",
    onClick: () => {
      setA = new Set([0, 1, 4, 9]);
      syncInsight();
    },
  });

  let cursorNum = 0;

  pg.onPointer({
    click: (pt) => {
      if (pt.y >= 70 && pt.y <= 135) {
        const idx = Math.floor((pt.x - 44) / 56);
        if (idx >= 0 && idx < 12) {
          cursorNum = idx;
          if (setA.has(idx)) setA.delete(idx);
          else setA.add(idx);
          syncInsight();
        }
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { cursorNum = (cursorNum + 1) % 12; return true; }
    if (ev.key === "ArrowLeft") { cursorNum = (cursorNum + 11) % 12; return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      if (setA.has(cursorNum)) setA.delete(cursorNum);
      else setA.add(cursorNum);
      syncInsight();
      return true;
    }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    const { arr, sums } = computeSums();
    pg.text(pg.L("1. PICK NUMBERS IN SET A (CLICK TILES 0–11)", "1. ELIGE NÚMEROS EN A (HAZ CLIC 0–11)"), 44, 52, { size: 12, color: pal.slate });
    for (let i = 0; i < 12; i++) {
      const x = 44 + i * 56;
      const on = setA.has(i);
      pg.roundRect(x, 70, 48, 54, 8, on ? pal.prussian : pal.card, on ? pal.prussian : pal.ruleStrong, 1.5);
      if (focused && cursorNum === i) {
        pg.roundRect(x - 3, 67, 54, 60, 10, null, pal.ink, 2);
      }
      pg.text(String(i), x + 24, 98, { align: "center", baseline: "middle", size: 18, color: on ? pal.card : pal.ink });
    }

    pg.text(pg.L("2. ALL PAIRWISE SUMS A + A (0–22)", "2. TODAS LAS SUMAS POR PARES A + A (0–22)"), 44, 178, { size: 12, color: pal.slate });
    const sumSet = new Set(sums);
    for (let s = 0; s <= 22; s++) {
      const x = 44 + s * 29.5;
      const hit = sumSet.has(s);
      pg.roundRect(x, 196, 25, 42, 6, hit ? pal.minium : pal.deep, hit ? pal.minium : pal.rule, 1);
      pg.text(String(s), x + 12.5, 218, { align: "center", baseline: "middle", size: 11, color: hit ? pal.card : pal.slate });
    }

    const ratio = arr.length ? (sums.length / arr.length).toFixed(2) : "0.00";
    pg.roundRect(44, 272, 672, 82, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(`|A| = ${arr.length}`, 150, 314, { align: "center", baseline: "middle", size: 22, color: pal.prussian });
    pg.text(`|A + A| = ${sums.length}`, 375, 314, { align: "center", baseline: "middle", size: 22, color: pal.minium });
    pg.text(`${pg.L("Doubling", "Razón")} = ${ratio}×`, 600, 314, { align: "center", baseline: "middle", size: 22, color: pal.verdigris });
  });
}

// =========================================================================
// M.05: Auxiliary Geometry Helper-Line Puzzle
// =========================================================================
function m05(pg) {
  let mode = "none";

  pg.addToggleGroup({
    options: [
      { id: "none", labelEn: "No Helper", labelEs: "Sin Auxiliar" },
      { id: "wrong", labelEn: "Random Chord", labelEs: "Cuerda al Azar" },
      { id: "midpoint", labelEn: "Midpoint Segment", labelEs: "Punto Medio M" },
      { id: "circle", labelEn: "Circumcircle + Pt D", labelEs: "Circuncírculo + D" },
    ],
    value: mode,
    onChange: (v) => {
      mode = v;
      syncInsight();
    },
  });

  function syncInsight() {
    if (mode === "none") {
      pg.setInsight(
        "Goal: prove ∠P = ∠Q on AP = AQ. Without a helper line, the two corners sit apart in one undivided triangle.",
        "Meta: probar ∠P = ∠Q con AP = AQ. Sin trazo auxiliar, las dos esquinas quedan aisladas."
      );
    } else if (mode === "wrong") {
      pg.setInsight(
        "A random chord adds clutter without linking any equal angles — blind search explodes without sharp constructions.",
        "Una cuerda cualquiera añade ruido sin conectar ángulos iguales; la búsqueda ciega se pierde."
      );
    } else if (mode === "midpoint") {
      pg.setInsight(
        "Aha! Dropping median AM to midpoint M creates mirror triangles △AMP ≅ △AMQ (SSS/SAS), directly locking ∠P = ∠Q!",
        "¡Listo! La mediana AM al punto medio M forma triángulos espejo △AMP ≅ △AMQ, forzando ∠P = ∠Q."
      );
    } else {
      pg.setInsight(
        "Adding point D on the circumcircle shares arc PQ with vertex A — both inscribed angles ∠PAQ and ∠PDQ measure half of arc PQ!",
        "El punto D sobre el circuncírculo comparte el arco PQ con A: ambos ángulos inscritos ∠PAQ y ∠PDQ miden la mitad del arco PQ."
      );
    }
  }
  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const A = { x: 380, y: 74 };
    const B = { x: 205, y: 315 };
    const C = { x: 555, y: 315 };
    const M = { x: 380, y: 315 };
    const ccx = 380;
    const ccy = 258.04;
    const ccr = 184.04;

    if (mode === "midpoint") {
      pg.line(A.x, A.y, M.x, M.y, pal.verdigris, 2.5, [6, 4]);
      pg.circle(M.x, M.y, 6, pal.verdigris, pal.card, 2);
      pg.text("M", M.x + 12, M.y + 18, { size: 13, color: pal.verdigris });
      pg.circle(236, 294, 14, null, pal.minium, 2.5);
      pg.circle(524, 294, 14, null, pal.minium, 2.5);
    } else if (mode === "circle") {
      pg.circle(ccx, ccy, ccr, null, pal.verdigris, 2);
      const D = { x: ccx + ccr * Math.cos(-0.68), y: ccy + ccr * Math.sin(-0.68) };
      pg.line(D.x, D.y, B.x, B.y, pal.verdigris, 2, [6, 4]);
      pg.line(D.x, D.y, C.x, C.y, pal.verdigris, 2, [6, 4]);
      pg.circle(D.x, D.y, 7, pal.verdigris, pal.card, 2);
      pg.text("D", D.x + 14, D.y - 6, { size: 14, color: pal.verdigris });
      pg.circle(380, 108, 14, null, pal.minium, 2.2);
      pg.circle(D.x - 16, D.y + 18, 14, null, pal.minium, 2.2);
    } else if (mode === "wrong") {
      pg.line(258, 242, 480, 212, pal.minium, 2, [4, 4]);
      pg.text("?", 372, 214, { size: 18, color: pal.minium });
    }

    pg.line(A.x, A.y, B.x, B.y, pal.ink, 2.8);
    pg.line(B.x, B.y, C.x, C.y, pal.ink, 2.8);
    pg.line(C.x, C.y, A.x, A.y, pal.ink, 2.8);

    [
      [A, "A"],
      [B, "P"],
      [C, "Q"],
    ].forEach(([p, lbl]) => {
      pg.circle(p.x, p.y, 7, pal.prussian, pal.card, 2);
      pg.text(lbl, p.x, p.y - 16, { align: "center", size: 14, color: pal.ink });
    });
  });
}

// =========================================================================
// M.06: 5-City Min-Plus Detour Explorer
// =========================================================================
function m06(pg) {
  const cities = [
    { id: 0, name: "A", x: 140, y: 185 },
    { id: 1, name: "B", x: 310, y: 85 },
    { id: 2, name: "C", x: 310, y: 295 },
    { id: 3, name: "D", x: 505, y: 110 },
    { id: 4, name: "E", x: 615, y: 225 },
  ];
  const edges = [
    { a: 0, b: 1, w: 4 },
    { a: 0, b: 2, w: 3 },
    { a: 1, b: 2, w: 2 },
    { a: 1, b: 3, w: 5 },
    { a: 2, b: 3, w: 3 },
    { a: 0, b: 4, w: 15 }, // long direct highway!
    { a: 3, b: 4, w: 2 },
  ];

  function shortestPath(src, dst) {
    const dist = Array(5).fill(999);
    const prev = Array(5).fill(-1);
    dist[src] = 0;
    for (let k = 0; k < 4; k++) {
      for (const e of edges) {
        if (dist[e.a] + e.w < dist[e.b]) {
          dist[e.b] = dist[e.a] + e.w;
          prev[e.b] = e.a;
        }
        if (dist[e.b] + e.w < dist[e.a]) {
          dist[e.a] = dist[e.b] + e.w;
          prev[e.a] = e.b;
        }
      }
    }
    const path = [];
    let cur = dst;
    while (cur !== -1) {
      path.unshift(cur);
      cur = prev[cur];
    }
    return { cost: dist[dst], path };
  }

  let srcCity = 0;
  let dstCity = 4;
  let pickingNext = "src";

  function syncInsight() {
    const res = shortestPath(srcCity, dstCity);
    const directEdge = edges.find((e) => (e.a === srcCity && e.b === dstCity) || (e.a === dstCity && e.b === srcCity));
    const directEn = directEdge ? `${directEdge.w} min` : "no direct road";
    const directEs = directEdge ? `${directEdge.w} min` : "sin ruta directa";
    const sName = cities[srcCity].name;
    const dName = cities[dstCity].name;
    const names = res.path.map((i) => cities[i].name).join(" → ");
    pg.setInsight(
      `Pair ${sName} → ${dName} (direct: ${directEn}): best path ${names} takes ${res.cost} min! Click any two towns or any road weight.`,
      `Par ${sName} → ${dName} (directo: ${directEs}): mejor ruta ${names} en ${res.cost} min. Haz clic en dos ciudades o en un peso.`
    );
  }
  syncInsight();

  pg.addButton({
    labelEn: "Reset Road Times",
    labelEs: "Reiniciar Tiempos",
    onClick: () => {
      [4, 3, 2, 5, 3, 15, 2].forEach((w, i) => {
        edges[i].w = w;
      });
      srcCity = 0;
      dstCity = 4;
      pickingNext = "src";
      syncInsight();
    },
  });

  pg.onPointer({
    click: (pt) => {
      for (const c of cities) {
        if (dist2(pt.x, pt.y, c.x, c.y) < 24 * 24) {
          if (pickingNext === "src") {
            srcCity = c.id;
            if (dstCity === srcCity) dstCity = (srcCity + 1) % 5;
            pickingNext = "dst";
          } else {
            if (c.id !== srcCity) dstCity = c.id;
            pickingNext = "src";
          }
          syncInsight();
          return;
        }
      }
      for (const e of edges) {
        const ca = cities[e.a];
        const cb = cities[e.b];
        const yOff = e.a === 0 && e.b === 4 ? 22 : e.a === 2 && e.b === 3 ? -14 : 0;
        const mx = (ca.x + cb.x) / 2;
        const my = (ca.y + cb.y) / 2 + yOff;
        if (dist2(pt.x, pt.y, mx, my) < 28 * 28) {
          e.w = e.w >= 15 ? 2 : e.w + 3;
          syncInsight();
          return;
        }
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { dstCity = (dstCity + 1) % 5; if (dstCity === srcCity) dstCity = (dstCity + 1) % 5; syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { srcCity = (srcCity + 4) % 5; if (srcCity === dstCity) srcCity = (srcCity + 4) % 5; syncInsight(); return true; }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const best = shortestPath(srcCity, dstCity);
    const pathPairs = new Set();
    for (let i = 0; i < best.path.length - 1; i++) {
      const u = best.path[i];
      const v = best.path[i + 1];
      pathPairs.add(`${Math.min(u, v)}-${Math.max(u, v)}`);
    }

    pg.text(pg.L("CLICK TOWNS TO PICK ROUTE · CLICK WEIGHTS TO EDIT", "ELIGE DOS CIUDADES · HAZ CLIC EN PESOS PARA EDITAR"), pg.W / 2, 34, { align: "center", size: 11, color: pal.slate });

    edges.forEach((e) => {
      const ca = cities[e.a];
      const cb = cities[e.b];
      const key = `${Math.min(e.a, e.b)}-${Math.max(e.a, e.b)}`;
      const onPath = pathPairs.has(key);
      pg.line(ca.x, ca.y, cb.x, cb.y, onPath ? pal.verdigris : pal.ruleStrong, onPath ? 4.5 : 2.2);
      const yOff = e.a === 0 && e.b === 4 ? 22 : e.a === 2 && e.b === 3 ? -14 : 0;
      const mx = (ca.x + cb.x) / 2;
      const my = (ca.y + cb.y) / 2 + yOff;
      pg.pill(`${e.w} min`, mx, my, {
        align: "center",
        fill: onPath ? pal.verdigris : pal.card,
        stroke: onPath ? pal.verdigris : pal.ruleStrong,
        color: onPath ? pal.card : pal.ink,
      });
    });

    cities.forEach((c) => {
      const isEnd = c.id === srcCity || c.id === dstCity;
      pg.circle(c.x, c.y, 18, isEnd ? pal.minium : pal.prussian, pal.card, 2.5);
      pg.text(c.name, c.x, c.y, { align: "center", baseline: "middle", size: 15, color: pal.card });
    });
  });
}

// =========================================================================
// M.07: F1 350 kW MGU-K Lap Battery Strategy
// =========================================================================
function m07(pg) {
  const sectors = [
    { nameEn: "Main Straight", nameEs: "Recta Principal", mode: "deploy", x: 150, y: 100 },
    { nameEn: "Turn 1 Braking", nameEs: "Frenada Curva 1", mode: "harvest", x: 370, y: 92 },
    { nameEn: "Back Straight", nameEs: "Recta Trasera", mode: "deploy", x: 585, y: 125 },
    { nameEn: "Hairpin Entry", nameEs: "Entrada Horquilla", mode: "harvest", x: 560, y: 270 },
    { nameEn: "Exit Acceleration", nameEs: "Salida en Tracción", mode: "coast", x: 340, y: 300 },
    { nameEn: "Chicane Recovery", nameEs: "Recup. Chicana", mode: "harvest", x: 155, y: 255 },
  ];

  function evalLap() {
    let soc = 2.4;
    let minSoc = soc;
    let timeDelta = 0;
    for (const s of sectors) {
      if (s.mode === "deploy") {
        soc -= 0.9;
        timeDelta -= 0.34;
      } else if (s.mode === "harvest") {
        soc = Math.min(4.0, soc + 0.75);
        timeDelta += 0.08;
      }
      minSoc = Math.min(minSoc, soc);
    }
    return { endSoc: soc, empty: minSoc < 0, timeDelta };
  }

  function syncInsight() {
    const r = evalLap();
    if (r.empty) {
      pg.setInsight(
        "Battery drained below 0 MJ mid-lap! Switch a sector to Harvest or Coast so boost lasts to the finish line.",
        "¡La batería cayó bajo 0 MJ a mitad de vuelta! Cambia un sector a Carga o Inercia."
      );
    } else {
      pg.setInsight(
        `Lap time delta: ${r.timeDelta >= 0 ? "+" : ""}${r.timeDelta.toFixed(2)}s · Battery remaining: ${r.endSoc.toFixed(2)} / 4.00 MJ.`,
        `Cambio de vuelta: ${r.timeDelta >= 0 ? "+" : ""}${r.timeDelta.toFixed(2)}s · Energía final: ${r.endSoc.toFixed(2)} / 4.00 MJ.`
      );
    }
  }
  syncInsight();

  pg.addButton({
    labelEn: "Reset Optimal Strategy",
    labelEs: "Estrategia Óptima",
    onClick: () => {
      ["deploy", "deploy", "harvest", "deploy", "harvest", "deploy"].forEach((m, i) => {
        sectors[i].mode = m;
      });
      syncInsight();
    },
  });

  let cursorSec = 0;

  pg.onPointer({
    click: (pt) => {
      for (let idx = 0; idx < sectors.length; idx++) {
        const s = sectors[idx];
        if (Math.abs(pt.x - s.x) < 75 && Math.abs(pt.y - s.y) < 30) {
          cursorSec = idx;
          s.mode = s.mode === "deploy" ? "harvest" : s.mode === "harvest" ? "coast" : "deploy";
          syncInsight();
          return;
        }
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { cursorSec = (cursorSec + 1) % sectors.length; return true; }
    if (ev.key === "ArrowLeft") { cursorSec = (cursorSec + sectors.length - 1) % sectors.length; return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      const s = sectors[cursorSec];
      s.mode = s.mode === "deploy" ? "harvest" : s.mode === "harvest" ? "coast" : "deploy";
      syncInsight();
      return true;
    }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    pg.text(pg.L("CLICK TRACK SECTORS TO CYCLE: DEPLOY → HARVEST → COAST", "HAZ CLIC EN SECTORES: IMPULSO → CARGA → INERCIA"), pg.W / 2, 34, { align: "center", size: 11, color: pal.slate });

    pg.c2d.save();
    pg.c2d.beginPath();
    pg.c2d.roundRect(120, 96, 510, 206, 95);
    pg.c2d.strokeStyle = pal.ruleStrong;
    pg.c2d.lineWidth = 22;
    pg.c2d.stroke();
    pg.c2d.restore();

    sectors.forEach((s, idx) => {
      const col = s.mode === "deploy" ? pal.minium : s.mode === "harvest" ? pal.verdigris : pal.prussian;
      const modeLbl = s.mode === "deploy" ? pg.L("DEPLOY", "IMPULSO") : s.mode === "harvest" ? pg.L("HARVEST", "CARGA") : pg.L("COAST", "INERCIA");
      pg.roundRect(s.x - 66, s.y - 24, 132, 48, 12, pal.card, col, 2.2);
      if (focused && idx === cursorSec) {
        pg.roundRect(s.x - 70, s.y - 28, 140, 56, 14, null, pal.ink, 2);
      }
      pg.text(pg.L(s.nameEn, s.nameEs), s.x, s.y - 5, { align: "center", size: 11, color: pal.ink });
      pg.text(modeLbl, s.x, s.y + 13, { align: "center", size: 11, color: col });
    });

    const r = evalLap();
    pg.pill(
      `${pg.L("Finish Battery", "Batería Final")}: ${r.endSoc.toFixed(2)} MJ · Δt = ${r.timeDelta >= 0 ? "+" : ""}${r.timeDelta.toFixed(2)}s`,
      pg.W / 2,
      362,
      { align: "center", fill: r.empty ? pal.minium : pal.verdigris, stroke: r.empty ? pal.minium : pal.verdigris, color: pal.card }
    );
  });
}

// =========================================================================
// M.08: MacAdam Color Discrimination Eye-Test
// =========================================================================
function m08(pg) {
  const targets = {
    green: { r: 78, g: 168, b: 92, rx: 46, ry: 26, en: "Green", es: "Verde" },
    red: { r: 196, g: 76, b: 68, rx: 28, ry: 18, en: "Red", es: "Rojo" },
    blue: { r: 64, g: 108, b: 204, rx: 16, ry: 12, en: "Blue", es: "Azul" },
  };
  let key = "green";
  let dx = 18;
  let dy = -6;

  pg.addToggleGroup({
    options: [
      { id: "green", labelEn: "Green Region", labelEs: "Zona Verde" },
      { id: "red", labelEn: "Red Region", labelEs: "Zona Roja" },
      { id: "blue", labelEn: "Blue Region", labelEs: "Zona Azul" },
    ],
    value: key,
    onChange: (v) => {
      key = v;
      syncInsight();
    },
  });

  function jndNorm() {
    const t = targets[key];
    const ang = -0.35;
    const ca = Math.cos(ang);
    const sa = Math.sin(ang);
    const lx = dx * ca + dy * sa;
    const ly = -dx * sa + dy * ca;
    return Math.hypot(lx / (t.rx * 1.4), ly / (t.ry * 1.4));
  }

  function syncInsight() {
    const jnd = jndNorm();
    const t = targets[key];
    if (jnd <= 1.0) {
      pg.setInsight(
        `Inside ${t.en}'s MacAdam ellipse (${jnd.toFixed(2)} JND): most human observers still see these two swatches as identical.`,
        `Dentro de la elipse de MacAdam del ${t.es} (${jnd.toFixed(2)} JND): la mayoría de ojos ven ambas muestras iguales.`
      );
    } else {
      pg.setInsight(
        `Outside ${t.en}'s MacAdam ellipse (${jnd.toFixed(2)} JND): your eye now spots a clear color mismatch!`,
        `Fuera de la elipse del ${t.es} (${jnd.toFixed(2)} JND): tu ojo ya distingue la diferencia cromática.`
      );
    }
  }
  syncInsight();

  pg.onPointer({
    down: drag,
    move: (pt, down) => {
      if (down) drag(pt);
    },
  });

  function drag(pt) {
    if (pt.x >= 45 && pt.x <= 345 && pt.y >= 65 && pt.y <= 335) {
      dx = Math.max(-68, Math.min(68, pt.x - 195));
      dy = Math.max(-68, Math.min(68, pt.y - 200));
      syncInsight();
    } else if (pt.x >= 555 && pt.x <= 715 && pt.y >= 76 && pt.y <= 286) {
      dx = Math.max(-68, Math.min(68, ((pt.x - 635) / 80) * 68));
      dy = Math.max(-68, Math.min(68, ((pt.y - 181) / 105) * 68));
      syncInsight();
    }
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") { dx = Math.max(-68, dx - 6); syncInsight(); return true; }
    if (ev.key === "ArrowRight") { dx = Math.min(68, dx + 6); syncInsight(); return true; }
    if (ev.key === "ArrowUp") { dy = Math.max(-68, dy - 6); syncInsight(); return true; }
    if (ev.key === "ArrowDown") { dy = Math.min(68, dy + 6); syncInsight(); return true; }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const t = targets[key];
    const jnd = jndNorm();

    // Left: MacAdam ellipse map
    pg.roundRect(45, 65, 300, 270, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("DRAG POINT INSIDE OR OUTSIDE ELLIPSE", "ARRASTRA EL PUNTO DENTRO O FUERA"), 195, 48, { align: "center", size: 11, color: pal.slate });

    pg.c2d.save();
    pg.c2d.beginPath();
    pg.c2d.ellipse(195, 200, t.rx * 1.4, t.ry * 1.4, -0.35, 0, Math.PI * 2);
    pg.c2d.fillStyle = pal.dark
      ? (jnd <= 1 ? "rgba(99,230,190,0.22)" : "rgba(255,155,138,0.22)")
      : (jnd <= 1 ? "rgba(24,92,75,0.16)" : "rgba(176,48,30,0.14)");
    pg.c2d.fill();
    pg.c2d.strokeStyle = jnd <= 1 ? pal.verdigris : pal.minium;
    pg.c2d.lineWidth = 2.5;
    pg.c2d.stroke();
    pg.c2d.restore();

    pg.circle(195, 200, 5, pal.ink);
    pg.circle(195 + dx, 200 + dy, 8, pal.minium, pal.card, 2);

    // Right: two live color comparison swatches side by side!
    const clamp255 = (n) => Math.max(0, Math.min(255, Math.round(n)));
    const cBase = `rgb(${t.r}, ${t.g}, ${t.b})`;
    const cTest = `rgb(${clamp255(t.r + dx * 0.9)}, ${clamp255(t.g - dy * 0.9)}, ${clamp255(t.b + (dx - dy) * 0.45)})`;

    pg.roundRect(385, 76, 160, 210, 12, cBase, pal.ruleStrong, 2);
    pg.roundRect(555, 76, 160, 210, 12, cTest, pal.ruleStrong, 2);
    pg.text(pg.L("REFERENCE", "REFERENCIA"), 465, 308, { align: "center", size: 12, color: pal.ink });
    pg.text(pg.L("YOUR TEST SWATCH", "MUESTRA MÓVIL"), 635, 308, { align: "center", size: 12, color: pal.ink });
    pg.pill(`${jnd.toFixed(2)} JND`, 550, 355, {
      align: "center",
      fill: jnd <= 1 ? pal.verdigris : pal.minium,
      stroke: jnd <= 1 ? pal.verdigris : pal.minium,
      color: pal.card,
    });
  });
}

// =========================================================================
// M.09: Optimal Transport Sand-Mover Sandbox
// =========================================================================
function m09(pg) {
  let sources = [
    { x: 145, y: 120 },
    { x: 175, y: 215 },
    { x: 135, y: 300 },
  ];
  let targets = [
    { x: 590, y: 105 },
    { x: 560, y: 205 },
    { x: 615, y: 305 },
  ];
  let blur = 0.0;
  let dragObj = null;
  let picked = null;

  pg.addRange({
    labelEn: "Entropic Blur",
    labelEs: "Difusión",
    min: 0,
    max: 1,
    step: 0.05,
    value: blur,
    formatValue: (v) => v.toFixed(2),
    onInput: (v) => {
      blur = v;
      syncInsight();
    },
  });
  pg.addButton({
    labelEn: "Reset Piles",
    labelEs: "Reiniciar Montículos",
    onClick: () => {
      sources = [{ x: 145, y: 120 }, { x: 175, y: 215 }, { x: 135, y: 300 }];
      targets = [{ x: 590, y: 105 }, { x: 560, y: 205 }, { x: 615, y: 305 }];
      syncInsight();
    },
  });

  function bestPerm() {
    const perms = [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]];
    let best = perms[0];
    let bestCost = 1e9;
    for (const p of perms) {
      let c = 0;
      for (let i = 0; i < 3; i++) c += Math.hypot(sources[i].x - targets[p[i]].x, sources[i].y - targets[p[i]].y);
      if (c < bestCost) {
        bestCost = c;
        best = p;
      }
    }
    return { best, bestCost };
  }

  function syncInsight() {
    const { bestCost } = bestPerm();
    pg.setInsight(
      blur < 0.08
        ? `Sharp optimal transport finds the minimum-effort matching (total path = ${Math.round(bestCost)} px). Drag any pile or pit!`
        : `Entropic regularization (${blur.toFixed(2)}) spreads mass smoothly across neighboring paths instead of crisp 1-to-1 lines.`,
      blur < 0.08
        ? `El transporte óptimo nítido halla el emparejamiento de mínimo costo (${Math.round(bestCost)} px). ¡Arrastra montículos o pozos!`
        : `La regularización entrópica (${blur.toFixed(2)}) suaviza el flujo repartiendo masa entre rutas vecinas.`
    );
  }
  syncInsight();

  let cursorSlot = 0;

  pg.onPointer({
    down: (pt) => {
      for (let i = 0; i < sources.length; i++) {
        if (dist2(pt.x, pt.y, sources[i].x, sources[i].y) < 625) { dragObj = sources[i]; cursorSlot = i; return; }
      }
      for (let i = 0; i < targets.length; i++) {
        if (dist2(pt.x, pt.y, targets[i].x, targets[i].y) < 625) { dragObj = targets[i]; cursorSlot = 3 + i; return; }
      }
    },
    move: (pt, isDown) => {
      if (isDown && dragObj) {
        dragObj.x = Math.max(55, Math.min(pg.W - 55, pt.x));
        dragObj.y = Math.max(60, Math.min(pg.H - 50, pt.y));
        syncInsight();
      }
    },
    up: () => { dragObj = null; },
    // On a phone an up-and-down finger scrolls the page: tap a pile or pit, then tap its new place.
    click: (pt) => {
      const hit = [...sources, ...targets].find((o) => dist2(pt.x, pt.y, o.x, o.y) < 625);
      if (!hit && picked) {
        picked.x = Math.max(55, Math.min(pg.W - 55, pt.x));
        picked.y = Math.max(60, Math.min(pg.H - 50, pt.y));
        syncInsight();
      }
      picked = hit || null;
    },
  });

  pg.onKey((ev) => {
    if (ev.key >= "1" && ev.key <= "6") { cursorSlot = parseInt(ev.key, 10) - 1; return true; }
    if (ev.key === "n" || ev.key === "N") { cursorSlot = (cursorSlot + 1) % 6; return true; }
    if (ev.key === "p" || ev.key === "P") { cursorSlot = (cursorSlot + 5) % 6; return true; }
    const obj = cursorSlot < 3 ? sources[cursorSlot] : targets[cursorSlot - 3];
    if (ev.key === "ArrowLeft") { obj.x = Math.max(55, obj.x - 14); syncInsight(); return true; }
    if (ev.key === "ArrowRight") { obj.x = Math.min(pg.W - 55, obj.x + 14); syncInsight(); return true; }
    if (ev.key === "ArrowUp") { obj.y = Math.max(60, obj.y - 14); syncInsight(); return true; }
    if (ev.key === "ArrowDown") { obj.y = Math.min(pg.H - 50, obj.y + 14); syncInsight(); return true; }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    pg.text(pg.L("DRAG SAND PILES (TERRACOTTA) OR PITS (BLUE)", "ARRASTRA MONTÍCULOS (TERRACOTA) O POZOS (AZUL)"), pg.W / 2, 34, { align: "center", size: 11, color: pal.slate });
    const { best } = bestPerm();

    if (blur > 0.02) {
      sources.forEach((s) => {
        targets.forEach((t) => {
          const alpha = (0.12 + 0.45 * blur).toFixed(2);
          const col = pal.dark ? `rgba(99,230,190,${alpha})` : `rgba(24,92,75,${alpha})`;
          pg.line(s.x, s.y, t.x, t.y, col, 1.5 + blur * 4);
        });
      });
    }
    for (let i = 0; i < 3; i++) {
      const s = sources[i];
      const t = targets[best[i]];
      pg.arrow(s.x, s.y, t.x, t.y, pal.verdigris, 3.2 - blur * 1.4, 10);
    }

    sources.forEach((s, i) => {
      pg.circle(s.x, s.y, 20, pal.minium, pal.card, 2.5);
      if (focused && cursorSlot === i) pg.circle(s.x, s.y, 24, null, pal.ink, 2);
      pg.text(`S${i + 1}`, s.x, s.y, { align: "center", baseline: "middle", size: 12, color: pal.card });
    });
    targets.forEach((t, i) => {
      pg.circle(t.x, t.y, 20, pal.prussian, pal.card, 2.5);
      if (focused && cursorSlot === 3 + i) pg.circle(t.x, t.y, 24, null, pal.ink, 2);
      pg.text(`T${i + 1}`, t.x, t.y, { align: "center", baseline: "middle", size: 12, color: pal.card });
    });
  });
}

// =========================================================================
// M.10: Persistent Homology Bubble-Grower
// =========================================================================
function m10(pg) {
  let pts = [];
  let radius = 48;

  function loadRing() {
    pts = [];
    for (let i = 0; i < 10; i++) {
      const a = (i / 10) * Math.PI * 2;
      pts.push({ x: 205 + 115 * Math.cos(a), y: 205 + 115 * Math.sin(a) });
    }
  }
  function loadFig8() {
    pts = [];
    for (let i = 0; i < 8; i++) {
      const a = (i / 8) * Math.PI * 2;
      pts.push({ x: 145 + 68 * Math.cos(a), y: 205 + 75 * Math.sin(a) });
    }
    for (let i = 1; i < 8; i++) {
      const a = (i / 8) * Math.PI * 2 + Math.PI;
      pts.push({ x: 270 + 68 * Math.cos(a), y: 205 + 75 * Math.sin(a) });
    }
  }
  loadRing();

  function topologyStats(r) {
    const n = pts.length;
    const parent = Array.from({ length: n }, (_, i) => i);
    const find = (x) => (parent[x] === x ? x : (parent[x] = find(parent[x])));
    let edges = 0;
    const edgeIdx = new Map();
    const adj = Array.from({ length: n }, () => new Set());
    for (let i = 0; i < n; i++) {
      for (let j = i + 1; j < n; j++) {
        if (Math.hypot(pts[i].x - pts[j].x, pts[i].y - pts[j].y) <= 2 * r) {
          edgeIdx.set(i * n + j, edges++);
          adj[i].add(j);
          adj[j].add(i);
          const ri = find(i);
          const rj = find(j);
          if (ri !== rj) parent[ri] = rj;
        }
      }
    }
    const comps = new Set(Array.from({ length: n }, (_, i) => find(i))).size;
    // Exact F_2 rank of triangle boundary operator d_2 => beta_1 = (E - V + beta_0) - rank(d_2)
    const basis = new Map();
    const topBit = (x) => (x > 0n ? x.toString(2).length - 1 : -1);
    let tris = 0;
    for (let i = 0; i < n; i++) {
      for (let j = i + 1; j < n; j++) {
        if (!adj[i].has(j)) continue;
        const eij = BigInt(edgeIdx.get(i * n + j));
        for (let k = j + 1; k < n; k++) {
          if (adj[i].has(k) && adj[j].has(k)) {
            tris++;
            const eik = BigInt(edgeIdx.get(i * n + k));
            const ejk = BigInt(edgeIdx.get(j * n + k));
            let row = (1n << eij) | (1n << eik) | (1n << ejk);
            while (row !== 0n) {
              const piv = topBit(row);
              const existing = basis.get(piv);
              if (existing !== undefined) {
                row ^= existing;
              } else {
                basis.set(piv, row);
                break;
              }
            }
          }
        }
      }
    }
    const loops = Math.max(0, edges - n + comps - basis.size);
    return { comps, loops, edges, tris };
  }

  let sweepCacheKey = "";
  let sweepBars = [];
  function getSweepBars() {
    const key = pts.map((p) => `${Math.round(p.x)},${Math.round(p.y)}`).join(";");
    if (key === sweepCacheKey) return sweepBars;
    sweepCacheKey = key;
    const rows = [];
    for (let rv = 10; rv <= 140; rv += 5) {
      const s = topologyStats(rv);
      rows.push({ r: rv, comps: s.comps, loops: s.loops });
    }
    sweepBars = rows;
    return rows;
  }

  function syncInsight() {
    const st = topologyStats(radius);
    pg.setInsight(
      `Bubble radius r = ${radius} px → ${st.comps} connected island(s) and ${st.loops} open loop(s). Grow bubbles to merge islands and fill rings!`,
      `Radio r = ${radius} px → ${st.comps} isla(s) conectada(s) y ${st.loops} bucle(s) abierto(s). ¡Agranda las burbujas!`
    );
  }
  syncInsight();

  const rSlider = pg.addRange({
    labelEn: "Bubble Radius",
    labelEs: "Radio",
    min: 10,
    max: 140,
    step: 2,
    value: radius,
    formatValue: (v) => `${v} px`,
    onInput: (v) => {
      radius = v;
      syncInsight();
    },
  });
  pg.addButton({
    labelEn: "Ring",
    labelEs: "Anillo",
    onClick: () => { loadRing(); syncInsight(); },
  });
  pg.addButton({
    labelEn: "Figure-8",
    labelEs: "Ocho",
    onClick: () => { loadFig8(); syncInsight(); },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") { radius = Math.max(10, radius - 4); rSlider.setValue(radius); syncInsight(); return true; }
    if (ev.key === "ArrowRight") { radius = Math.min(140, radius + 4); rSlider.setValue(radius); syncInsight(); return true; }
    return false;
  });

  pg.onPointer({
    click: (pt) => {
      if (pt.x >= 35 && pt.x <= 385 && pt.y >= 55 && pt.y <= 355 && pts.length < 28) {
        pts.push({ x: pt.x, y: pt.y });
        syncInsight();
      }
    },
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    pg.roundRect(35, 55, 350, 300, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("CLICK TO ADD DOTS", "HAZ CLIC PARA AGREGAR PUNTOS"), 210, 40, { align: "center", size: 11, color: pal.slate });

    const bubbleFill = pal.dark ? "rgba(138,200,255,0.14)" : "rgba(21,53,86,0.12)";
    const bubbleStroke = pal.dark ? "rgba(138,200,255,0.38)" : "rgba(21,53,86,0.28)";
    pts.forEach((p) => {
      pg.circle(p.x, p.y, radius, bubbleFill, bubbleStroke, 1);
    });
    for (let i = 0; i < pts.length; i++) {
      for (let j = i + 1; j < pts.length; j++) {
        if (Math.hypot(pts[i].x - pts[j].x, pts[i].y - pts[j].y) <= 2 * radius) {
          pg.line(pts[i].x, pts[i].y, pts[j].x, pts[j].y, pal.verdigris, 2);
        }
      }
    }
    pts.forEach((p) => pg.circle(p.x, p.y, 5, pal.minium, pal.card, 1.5));

    // Right: radius-indexed Betti persistence barcode
    const st = topologyStats(radius);
    const sweep = getSweepBars();
    pg.roundRect(415, 55, 305, 300, 10, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("LIVE PERSISTENCE BARCODE", "CÓDIGO DE BARRAS EN VIVO"), 568, 86, { align: "center", size: 12, color: pal.slate });

    const bx0 = 440;
    const bw = 255;
    const stepW = bw / sweep.length + 1;
    pg.text(pg.L("Islands (β₀)", "Islas (β₀)"), bx0, 122, { size: 12, color: pal.prussian });
    pg.roundRect(bx0, 130, bw, 16, 4, pal.deep);
    sweep.forEach((row, idx) => {
      if (row.comps > 1) {
        const sx = bx0 + ((row.r - 10) / 130) * (bw - stepW);
        pg.roundRect(sx, 132, stepW, 12, 3, pal.prussian);
      }
    });
    pg.roundRect(bx0, 152, bw, 5, 2, pal.prussian);

    pg.text(pg.L("Open Loops (β₁)", "Bucles (β₁)"), bx0, 190, { size: 12, color: pal.verdigris });
    pg.roundRect(bx0, 198, bw, 16, 4, pal.deep);
    sweep.forEach((row) => {
      if (row.loops > 0) {
        const sx = bx0 + ((row.r - 10) / 130) * (bw - stepW);
        pg.roundRect(sx, 200, stepW, 12, 3, pal.verdigris);
      }
    });

    const curX = bx0 + ((radius - 10) / 130) * bw;
    pg.line(curX, 104, curX, 240, pal.minium, 2.5, [4, 3]);
    pg.text("r = 10", bx0, 256, { size: 10, color: pal.slate });
    pg.text("r = 140 px", bx0 + bw, 256, { align: "right", size: 10, color: pal.slate });

    pg.text(`β₀ = ${st.comps} · β₁ = ${st.loops}`, 568, 305, { align: "center", size: 22, color: pal.ink });
  });
}

// =========================================================================
// M.11: Kakeya Needle Turner
// =========================================================================
function m11(pg) {
  let shape = "deltoid";
  let angle = (24 * Math.PI) / 180;
  let trails = [];

  pg.addToggleGroup({
    options: [
      { id: "disk", labelEn: "Disk (Area = π/4)", labelEs: "Disco (Área = π/4)" },
      { id: "triangle", labelEn: "Triangle", labelEs: "Triángulo" },
      { id: "deltoid", labelEn: "3-Cusp Deltoid (π/8)", labelEs: "Deltoide 3 cúspides (π/8)" },
    ],
    value: shape,
    onChange: (v) => {
      shape = v;
      trails = [];
      syncInsight();
    },
  });

  const aSlider = pg.addRange({
    labelEn: "Angle",
    labelEs: "Ángulo",
    min: 0,
    max: 360,
    step: 1,
    value: 24,
    formatValue: (v) => `${v}°`,
    onInput: (deg) => {
      angle = (deg * Math.PI) / 180;
      trails.push(angle);
      if (trails.length > 120) trails.shift();
      syncInsight();
    },
  });

  const SQRT3_HALF = Math.sqrt(3) * 0.5;
  const TRI_NORMALS = [
    [0, 1],
    [-SQRT3_HALF, -0.5],
    [SQRT3_HALF, -0.5],
  ];

  function needleEndpoints(th) {
    const cx = 310;
    const cy = 205;
    const half = 95;
    const ux = Math.cos(th);
    const uy = Math.sin(th);
    if (shape === "disk") {
      return [cx - half * ux, cy - half * uy, cx + half * ux, cy + half * uy];
    }
    if (shape === "triangle") {
      // Continuous Chebyshev-center rotation inside Pal's (1921) height-2*half equilateral triangle
      let mx = cx;
      let my = cy;
      for (const [vx, vy] of TRI_NORMALS) {
        const proj = Math.abs(ux * vx + uy * vy);
        mx -= (2 / 3) * half * proj * vx;
        my -= (2 / 3) * half * proj * vy;
      }
      return [mx - half * ux, my - half * uy, mx + half * ux, my + half * uy];
    }
    // 3-cusp Steiner deltoid: tangent chords P_+ = D(-th), P_- = D(pi - th) have exact length 4a = 2*half
    const a = half * 0.5;
    const mx = cx + a * Math.cos(2 * th);
    const my = cy - a * Math.sin(2 * th);
    return [mx - half * ux, my - half * uy, mx + half * ux, my + half * uy];
  }

  function syncInsight() {
    const areaMap = { disk: "0.785", triangle: "0.577", deltoid: "0.393 (half the disk!)" };
    const areaEs = { disk: "0.785", triangle: "0.577", deltoid: "0.393 (¡la mitad del disco!)" };
    pg.setInsight(
      `Angle ${Math.round((angle * 180) / Math.PI)}° · Shape area ≈ ${areaMap[shape]}. Drag around the needle!`,
      `Ángulo ${Math.round((angle * 180) / Math.PI)}° · Área de la figura ≈ ${areaEs[shape]}. ¡Gira la aguja con el cursor!`
    );
  }
  syncInsight();

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft" || ev.key === "ArrowRight") {
      const snappedDeg = (Math.round(((angle * 180) / Math.PI) / 3) * 3 + 360) % 360;
      const nextDeg = (snappedDeg + (ev.key === "ArrowRight" ? 6 : 354)) % 360;
      angle = (nextDeg * Math.PI) / 180;
      trails.push(angle);
      if (trails.length > 120) trails.shift();
      aSlider.setValue(nextDeg);
      syncInsight();
      return true;
    }
    return false;
  });

  pg.onPointer({
    down: rotateTo,
    move: (pt, d) => { if (d) rotateTo(pt); },
  });
  function rotateTo(pt) {
    angle = Math.atan2(pt.y - 205, pt.x - 310);
    if (angle < 0) angle += Math.PI * 2;
    trails.push(angle);
    if (trails.length > 120) trails.shift();
    aSlider.setValue(Math.round((angle * 180) / Math.PI));
    syncInsight();
  }

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    pg.text(pg.L("DRAG TO ROTATE NEEDLE 360° INSIDE SHAPE", "ARRASTRA PARA GIRAR LA AGUJA 360°"), 310, 34, { align: "center", size: 11, color: pal.slate });

    // Outer shape boundary matching current Kakeya domain
    const cx = 310;
    const cy = 205;
    const half = 95;
    pg.c2d.save();
    pg.c2d.strokeStyle = pal.ruleStrong;
    pg.c2d.lineWidth = 2;
    pg.c2d.setLineDash([6, 4]);
    pg.c2d.beginPath();
    if (shape === "disk") {
      pg.c2d.arc(cx, cy, half, 0, Math.PI * 2);
    } else if (shape === "triangle") {
      // Exact equilateral triangle of altitude H = 2*half centered at centroid (cx, cy)
      const halfBase = (2 * half) / Math.sqrt(3);
      pg.c2d.moveTo(cx, cy - (4 / 3) * half);
      pg.c2d.lineTo(cx + halfBase, cy + (2 / 3) * half);
      pg.c2d.lineTo(cx - halfBase, cy + (2 / 3) * half);
      pg.c2d.closePath();
    } else {
      // 3-cusp deltoid hypocycloid envelope for unit segment (a = half/2 = 47.5)
      const a = 47.5;
      for (let i = 0; i <= 120; i++) {
        const phi = (i / 120) * Math.PI * 2;
        const px = cx + a * (2 * Math.cos(phi) + Math.cos(2 * phi));
        const py = cy - a * (2 * Math.sin(phi) - Math.sin(2 * phi));
        if (i === 0) pg.c2d.moveTo(px, py);
        else pg.c2d.lineTo(px, py);
      }
      pg.c2d.closePath();
    }
    pg.c2d.stroke();
    pg.c2d.restore();

    const trailCol = pal.dark ? "rgba(138,200,255,0.24)" : "rgba(21,53,86,0.16)";
    trails.forEach((th) => {
      const [x1, y1, x2, y2] = needleEndpoints(th);
      pg.line(x1, y1, x2, y2, trailCol, 2);
    });
    const [x1, y1, x2, y2] = needleEndpoints(angle);
    pg.line(x1, y1, x2, y2, pal.minium, 4.5);
    pg.circle(x1, y1, 5, pal.minium);
    pg.circle(x2, y2, 5, pal.minium);

    pg.roundRect(535, 90, 185, 220, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("SHAPE AREA", "ÁREA DE FIGURA"), 628, 130, { align: "center", size: 12, color: pal.slate });
    const val = shape === "disk" ? "0.785" : shape === "triangle" ? "0.577" : "0.393";
    pg.text(val, 628, 182, { align: "center", size: 34, color: shape === "deltoid" ? pal.verdigris : pal.prussian });
    pg.text(pg.L("Besicovitch: -> 0!", "Besicovitch: -> 0"), 628, 232, { align: "center", size: 12, color: pal.slate });
    pg.text(pg.L("3D Kakeya dim = 3", "Kakeya 3D: dim = 3"), 628, 258, { align: "center", size: 12, color: pal.ink });
  });
}

// =========================================================================
// M.12: Proof-Audit Inspector (4 Snippet Cards)
// =========================================================================
function m12(pg) {
  const cards = [
    { id: 0, ok: true, title: "CleanLemma.lean", line: "theorem ok (a b : Nat) : a + b = b + a", noteEn: "Sound: uses only standard axioms [propext, Quot.sound].", noteEs: "Sano: usa solo axiomas estándar [propext, Quot.sound]." },
    { id: 1, ok: false, title: "HiddenSorry.lean", line: "lemma helper := by sorry", noteEn: "Flagged! 'sorryAx' injected an unproven assumption.", noteEs: "¡Alerta! 'sorryAx' introdujo un supuesto sin demostrar." },
    { id: 2, ok: false, title: "ExtraAxiom.lean", line: "axiom magic_shortcut : P = NP", noteEn: "Flagged! Custom axiom bypasses deduction.", noteEs: "¡Alerta! Un axioma personalizado salta la deducción." },
    { id: 3, ok: false, title: "NatTrap.lean", line: "theorem bad : 3 - 5 = 0 -- Nat truncates!", noteEn: "Flagged! Natural subtraction floors negatives to 0 — check the statement!", noteEs: "¡Alerta! La resta en naturales trunca negativos a 0." },
  ];
  let active = 0;

  function syncInsight() {
    const c = cards[active];
    pg.setInsight(c.noteEn, c.noteEs);
  }
  const cardToggle = pg.addToggleGroup({
    options: [
      { id: "0", labelEn: "1. CleanLemma", labelEs: "1. Lema Limpio" },
      { id: "1", labelEn: "2. HiddenSorry", labelEs: "2. Sorry Oculto" },
      { id: "2", labelEn: "3. ExtraAxiom", labelEs: "3. Axioma Extra" },
      { id: "3", labelEn: "4. NatTrap", labelEs: "4. Trampa Nat" },
    ],
    value: "0",
    onChange: (v) => {
      active = parseInt(v, 10);
      syncInsight();
    },
  });
  syncInsight();

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight" || ev.key === "ArrowDown") {
      active = (active + 1) % cards.length;
      cardToggle.setValue(String(active));
      syncInsight();
      return true;
    }
    if (ev.key === "ArrowLeft" || ev.key === "ArrowUp") {
      active = (active + cards.length - 1) % cards.length;
      cardToggle.setValue(String(active));
      syncInsight();
      return true;
    }
    return false;
  });

  pg.onPointer({
    click: (pt) => {
      cards.forEach((c, idx) => {
        const col = idx % 2;
        const row = Math.floor(idx / 2);
        const x = 45 + col * 340;
        const y = 62 + row * 155;
        if (pt.x >= x && pt.x <= x + 325 && pt.y >= y && pt.y <= y + 138) {
          active = idx;
          cardToggle.setValue(String(active));
          syncInsight();
        }
      });
    },
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    pg.text(pg.L("CLICK A PROOF FILE TO RUN INDEPENDENT KERNEL INSPECTION", "HAZ CLIC EN CADA ARCHIVO PARA AUDITARLO"), pg.W / 2, 38, { align: "center", size: 11, color: pal.slate });

    cards.forEach((c, idx) => {
      const col = idx % 2;
      const row = Math.floor(idx / 2);
      const x = 45 + col * 340;
      const y = 62 + row * 155;
      const sel = idx === active;
      const accent = c.ok ? pal.verdigris : pal.minium;
      pg.roundRect(x, y, 325, 138, 12, pal.card, sel ? accent : pal.ruleStrong, sel ? 3 : 1.5);
      pg.text(c.title, x + 18, y + 32, { size: 15, color: pal.ink });
      pg.text(c.line, x + 18, y + 66, { size: 11, font: "mono", color: pal.slate });
      pg.pill(c.ok ? pg.L("PASS · STANDARD AXIOMS", "PASA · AXIOMAS ESTÁNDAR") : pg.L("FLAGGED BY AUDITOR", "OBSERVADO POR AUDITOR"), x + 18, y + 106, {
        fill: accent,
        stroke: accent,
        color: pal.card,
        size: 11,
      });
    });
  });
}

// =========================================================================
// M.13: Shannon Zero-Error C5 / 5x5 Pair Packing
// =========================================================================
function m13(pg) {
  let mode = "2d";
  let picked1D = new Set([0, 2]);
  let picked2D = new Set([0, 7, 14, 16, 23]); // (0,0),(1,2),(2,4),(3,1),(4,3) -> 5 safe pairs!

  function isConfusable1D(a, b) {
    const d = Math.abs(a - b);
    return a === b || d === 1 || d === 4;
  }
  function isConfusable2D(idxA, idxB) {
    if (idxA === idxB) return false;
    const ax = idxA % 5;
    const ay = Math.floor(idxA / 5);
    const bx = idxB % 5;
    const by = Math.floor(idxB / 5);
    return isConfusable1D(ax, bx) && isConfusable1D(ay, by);
  }
  function conflicts() {
    const arr = mode === "1d" ? [...picked1D] : [...picked2D];
    const bad = new Set();
    for (let i = 0; i < arr.length; i++) {
      for (let j = i + 1; j < arr.length; j++) {
        const hit = mode === "1d" ? isConfusable1D(arr[i], arr[j]) : isConfusable2D(arr[i], arr[j]);
        if (hit) { bad.add(arr[i]); bad.add(arr[j]); }
      }
    }
    return bad;
  }

  function syncInsight() {
    const bad = conflicts();
    if (mode === "1d") {
      pg.setInsight(
        `1-symbol pentagon: ${picked1D.size} chosen (${bad.size ? "confusable neighbors!" : "safe"}). Maximum zero-error messages = 2.`,
        `Pentágono de 1 símbolo: ${picked1D.size} elegidos (${bad.size ? "¡vecinos confusos!" : "seguros"}). Máximo sin error = 2.`
      );
    } else {
      pg.setInsight(
        `2-symbol 5×5 pairs: ${picked2D.size} chosen (${bad.size ? "collision detected!" : "zero overlap!"}). Packing pairs jumps capacity to 5 (√5 per symbol)!`,
        `Pares 5×5: ${picked2D.size} elegidos (${bad.size ? "¡colisión!" : "cero traslape"}). ¡Empacar pares sube la capacidad a 5 (√5 por símbolo)!`
      );
    }
  }
  syncInsight();

  const modeToggle = pg.addToggleGroup({
    options: [
      { id: "1d", labelEn: "1-Symbol Dial (Max 2)", labelEs: "1 Símbolo (Máx 2)" },
      { id: "2d", labelEn: "2-Symbol 5×5 Grid (Max 5)", labelEs: "Pares 5×5 (Máx 5)" },
    ],
    value: mode,
    onChange: (m) => { mode = m; syncInsight(); },
  });
  pg.addButton({
    labelEn: "Show Optimal 5",
    labelEs: "Ver 5 Óptimos",
    accent: true,
    onClick: () => {
      mode = "2d";
      modeToggle.setValue("2d");
      picked2D = new Set([0, 7, 14, 16, 23]);
      syncInsight();
    },
  });

  let cursor1D = 0;
  let cursor2D = 0;

  pg.onKey((ev) => {
    if (mode === "1d") {
      if (ev.key === "ArrowRight") { cursor1D = (cursor1D + 1) % 5; return true; }
      if (ev.key === "ArrowLeft") { cursor1D = (cursor1D + 4) % 5; return true; }
      if (ev.key === "Enter" || ev.key === " ") {
        if (picked1D.has(cursor1D)) picked1D.delete(cursor1D);
        else picked1D.add(cursor1D);
        syncInsight();
        return true;
      }
    } else {
      const col = cursor2D % 5;
      const row = Math.floor(cursor2D / 5);
      if (ev.key === "ArrowRight") { cursor2D = row * 5 + ((col + 1) % 5); return true; }
      if (ev.key === "ArrowLeft") { cursor2D = row * 5 + ((col + 4) % 5); return true; }
      if (ev.key === "ArrowDown") { cursor2D = ((row + 1) % 5) * 5 + col; return true; }
      if (ev.key === "ArrowUp") { cursor2D = ((row + 4) % 5) * 5 + col; return true; }
      if (ev.key === "Enter" || ev.key === " ") {
        if (picked2D.has(cursor2D)) picked2D.delete(cursor2D);
        else picked2D.add(cursor2D);
        syncInsight();
        return true;
      }
    }
    return false;
  });

  pg.onPointer({
    click: (pt) => {
      if (mode === "1d") {
        for (let i = 0; i < 5; i++) {
          const a = (i / 5) * Math.PI * 2 - Math.PI / 2;
          const x = 310 + 120 * Math.cos(a);
          const y = 210 + 120 * Math.sin(a);
          if (dist2(pt.x, pt.y, x, y) < 30 * 30) {
            cursor1D = i;
            if (picked1D.has(i)) picked1D.delete(i);
            else picked1D.add(i);
            syncInsight();
            return;
          }
        }
      } else {
        const gx = 165;
        const gy = 65;
        const s = 56;
        const c = Math.floor((pt.x - gx) / s);
        const r = Math.floor((pt.y - gy) / s);
        if (c >= 0 && c < 5 && r >= 0 && r < 5) {
          const idx = r * 5 + c;
          cursor2D = idx;
          if (picked2D.has(idx)) picked2D.delete(idx);
          else picked2D.add(idx);
          syncInsight();
        }
      }
    },
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    const bad = conflicts();

    if (mode === "1d") {
      const pts = Array.from({ length: 5 }, (_, i) => {
        const a = (i / 5) * Math.PI * 2 - Math.PI / 2;
        return { x: 310 + 120 * Math.cos(a), y: 210 + 120 * Math.sin(a) };
      });
      for (let i = 0; i < 5; i++) {
        const nxt = (i + 1) % 5;
        pg.line(pts[i].x, pts[i].y, pts[nxt].x, pts[nxt].y, pal.ruleStrong, 2.5);
      }
      pts.forEach((p, i) => {
        const on = picked1D.has(i);
        const isBad = bad.has(i);
        const fill = !on ? pal.card : isBad ? pal.minium : pal.verdigris;
        pg.circle(p.x, p.y, 24, fill, on ? fill : pal.ruleStrong, 2);
        if (focused && cursor1D === i) pg.circle(p.x, p.y, 28, null, pal.ink, 2);
        pg.text(String(i), p.x, p.y, { align: "center", baseline: "middle", size: 16, color: on ? pal.card : pal.ink });
      });
    } else {
      const gx = 165;
      const gy = 65;
      const s = 56;
      for (let r = 0; r < 5; r++) {
        for (let c = 0; c < 5; c++) {
          const idx = r * 5 + c;
          const on = picked2D.has(idx);
          const isBad = bad.has(idx);
          const fill = !on ? pal.card : isBad ? pal.minium : pal.verdigris;
          pg.roundRect(gx + c * s + 3, gy + r * s + 3, s - 6, s - 6, 8, fill, on ? fill : pal.ruleStrong, 1.5);
          if (focused && cursor2D === idx) {
            pg.roundRect(gx + c * s, gy + r * s, s, s, 10, null, pal.ink, 2);
          }
          pg.text(`${c}${r}`, gx + c * s + s / 2, gy + r * s + s / 2, { align: "center", baseline: "middle", size: 13, color: on ? pal.card : pal.ink });
        }
      }
    }

    const cnt = mode === "1d" ? picked1D.size : picked2D.size;
    pg.roundRect(500, 88, 210, 220, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("SAFE CODES", "CÓDIGOS SEGUROS"), 605, 130, { align: "center", size: 12, color: pal.slate });
    pg.text(String(cnt), 605, 185, { align: "center", size: 42, color: bad.size ? pal.minium : pal.verdigris });
    pg.text(bad.size ? pg.L("Overlap!", "¡Traslape!") : pg.L("Zero error", "Cero error"), 605, 232, { align: "center", size: 14, color: bad.size ? pal.minium : pal.ink });
  });
}

// =========================================================================
// M.14: Coin Packing Tray & Higher Dimensions
// =========================================================================
function m14(pg) {
  let layout = "hex";
  pg.addToggleGroup({
    options: [
      { id: "square", labelEn: "Square Grid (78.5%)", labelEs: "Cuadrícula (78.5%)" },
      { id: "hex", labelEn: "Honeycomb Hex (90.7%)", labelEs: "Panal Hexagonal (90.7%)" },
    ],
    value: layout,
    onChange: (v) => { layout = v; syncInsight(); },
  });

  function syncInsight() {
    pg.setInsight(
      layout === "hex"
        ? "Staggering rows into a honeycomb fills 90.7% of the tray — every coin kisses 6 neighbors instead of 4!"
        : "Square rows leave diamond-shaped dead gaps, packing only 78.5% of the tray.",
      layout === "hex"
        ? "Acomodar en panal ocupa el 90.7% de la bandeja: ¡cada moneda toca 6 vecinas en lugar de 4!"
        : "Las filas cuadradas dejan huecos en rombo y solo llenan el 78.5%."
    );
  }
  syncInsight();

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    pg.roundRect(44, 58, 360, 286, 12, pal.card, pal.ruleStrong, 2);
    const r = 24;
    const dx = r * 2;
    const dy = layout === "hex" ? r * Math.sqrt(3) : r * 2;
    for (let row = 0; row < 6; row++) {
      const y = 88 + row * dy;
      if (y + r > 338) break;
      const offset = layout === "hex" && row % 2 === 1 ? r : 0;
      for (let col = 0; col < 7; col++) {
        const x = 76 + col * dx + offset;
        if (x + r > 398) break;
        pg.circle(x, y, r - 1.5, layout === "hex" ? pal.verdigris : pal.prussian, pal.card, 1.5);
      }
    }

    // Right: Dimension density comparison
    const dims = [
      { d: "2D Hex", p: 0.9069 },
      { d: "3D FCC", p: 0.7405 },
      { d: "8D E8", p: 0.2537 },
      { d: "24D Leech", p: 0.0019 },
    ];
    pg.roundRect(430, 58, 286, 286, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("OPTIMAL PACKING ACROSS DIMENSIONS", "EMPAQUE ÓPTIMO POR DIMENSIÓN"), 573, 88, { align: "center", size: 11, color: pal.slate });
    dims.forEach((it, i) => {
      const y = 122 + i * 54;
      pg.text(it.d, 452, y, { size: 13, color: pal.ink });
      pg.roundRect(452, y + 8, 240, 14, 6, pal.deep);
      pg.roundRect(452, y + 8, Math.max(8, it.p * 240), 14, 6, i === 0 ? pal.verdigris : pal.prussian);
      pg.text(`${(it.p * 100).toFixed(2)}%`, 692, y, { align: "right", size: 12, font: "mono", color: pal.slate });
    });
  });
}

// =========================================================================
// M.15: Ramsey Party Game (K6 vs K5 Edge Coloring)
// =========================================================================
function m15(pg) {
  let nVerts = 6;
  const edgeColors = new Map();

  function initEdges(n) {
    edgeColors.clear();
    for (let i = 0; i < n; i++) {
      for (let j = i + 1; j < n; j++) {
        // On K5, Paley pentagon avoids monochrome triangles!
        const d = Math.min(j - i, n - (j - i));
        edgeColors.set(`${i}-${j}`, d === 1 ? 0 : 1);
      }
    }
  }
  initEdges(6);

  function findMonochromeTriangles() {
    const tris = [];
    for (let i = 0; i < nVerts; i++) {
      for (let j = i + 1; j < nVerts; j++) {
        for (let k = j + 1; k < nVerts; k++) {
          const c1 = edgeColors.get(`${i}-${j}`);
          const c2 = edgeColors.get(`${j}-${k}`);
          const c3 = edgeColors.get(`${i}-${k}`);
          if (c1 === c2 && c2 === c3) tris.push([i, j, k, c1]);
        }
      }
    }
    return tris;
  }

  function syncInsight() {
    const tris = findMonochromeTriangles();
    if (tris.length === 0) {
      pg.setInsight(
        `Zero same-color triangles on K_${nVerts}! The 5-person Paley pentagon avoids every triangle — something impossible with 6 people.`,
        `¡Cero triángulos del mismo color en K_${nVerts}! Con 5 personas el pentágono evita triángulos; con 6 es imposible.`
      );
    } else {
      pg.setInsight(
        `K_${nVerts}: ${tris.length} solid same-color triangle(s) detected! Click any edge to flip colors, or drop to 5 people to win.`,
        `K_${nVerts}: ${tris.length} triángulo(s) de un solo color detectado(s). Haz clic en aristas o baja a 5 personas para ganar.`
      );
    }
  }
  syncInsight();

  pg.addToggleGroup({
    options: [
      { id: "6", labelEn: "6 People (Impossible!)", labelEs: "6 Personas (¡Imposible!)" },
      { id: "5", labelEn: "5 People (Solvable)", labelEs: "5 Personas (Posible)" },
    ],
    value: "6",
    onChange: (v) => {
      nVerts = parseInt(v, 10);
      initEdges(nVerts);
      syncInsight();
    },
  });
  pg.addButton({
    labelEn: "Shuffle Colors",
    labelEs: "Mezclar Colores",
    onClick: () => {
      for (const k of edgeColors.keys()) edgeColors.set(k, Math.random() < 0.5 ? 0 : 1);
      syncInsight();
    },
  });

  function vertices() {
    return Array.from({ length: nVerts }, (_, i) => {
      const a = (i / nVerts) * Math.PI * 2 - Math.PI / 2;
      return { x: 265 + 132 * Math.cos(a), y: 205 + 132 * Math.sin(a) };
    });
  }

  function distToSeg(px, py, ax, ay, bx, by) {
    const l2 = dist2(ax, ay, bx, by) || 1;
    const t = Math.max(0, Math.min(1, ((px - ax) * (bx - ax) + (py - ay) * (by - ay)) / l2));
    return Math.hypot(px - (ax + t * (bx - ax)), py - (ay + t * (by - ay)));
  }

  let cursorEdgeIdx = 0;
  function allEdgeKeys() {
    const ks = [];
    for (let i = 0; i < nVerts; i++) for (let j = i + 1; j < nVerts; j++) ks.push(`${i}-${j}`);
    return ks;
  }

  pg.onKey((ev) => {
    const ks = allEdgeKeys();
    if (cursorEdgeIdx >= ks.length) cursorEdgeIdx = 0;
    if (ev.key === "ArrowRight" || ev.key === "ArrowDown") { cursorEdgeIdx = (cursorEdgeIdx + 1) % ks.length; return true; }
    if (ev.key === "ArrowLeft" || ev.key === "ArrowUp") { cursorEdgeIdx = (cursorEdgeIdx + ks.length - 1) % ks.length; return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      const k = ks[cursorEdgeIdx];
      edgeColors.set(k, edgeColors.get(k) ? 0 : 1);
      syncInsight();
      return true;
    }
    return false;
  });

  pg.onPointer({
    click: (pt) => {
      const vs = vertices();
      let bestKey = null;
      let bestD = 16;
      for (let i = 0; i < nVerts; i++) {
        for (let j = i + 1; j < nVerts; j++) {
          const d = distToSeg(pt.x, pt.y, vs[i].x, vs[i].y, vs[j].x, vs[j].y);
          if (d < bestD) { bestD = d; bestKey = `${i}-${j}`; }
        }
      }
      if (bestKey) {
        const idx = allEdgeKeys().indexOf(bestKey);
        if (idx >= 0) cursorEdgeIdx = idx;
        edgeColors.set(bestKey, edgeColors.get(bestKey) ? 0 : 1);
        syncInsight();
      }
    },
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    const vs = vertices();
    const tris = findMonochromeTriangles();
    const triEdges = new Set();
    tris.forEach(([i, j, k]) => {
      triEdges.add(`${i}-${j}`);
      triEdges.add(`${j}-${k}`);
      triEdges.add(`${i}-${k}`);
    });

    pg.text(pg.L("CLICK ANY LINE TO FLIP TERRACOTTA ↔ BLUE", "HAZ CLIC EN UNA LÍNEA PARA CAMBIAR TERRACOTA ↔ AZUL"), 265, 36, { align: "center", size: 11, color: pal.slate });

    const focusKey = allEdgeKeys()[cursorEdgeIdx];
    for (let i = 0; i < nVerts; i++) {
      for (let j = i + 1; j < nVerts; j++) {
        const key = `${i}-${j}`;
        if (focused && key === focusKey) {
          pg.line(vs[i].x, vs[i].y, vs[j].x, vs[j].y, pal.ink, 8);
        }
        const col = edgeColors.get(key) === 0 ? pal.minium : pal.prussian;
        const inTri = triEdges.has(key);
        pg.line(vs[i].x, vs[i].y, vs[j].x, vs[j].y, col, inTri ? 4.5 : 2.2);
      }
    }
    vs.forEach((p, i) => {
      pg.circle(p.x, p.y, 16, pal.card, pal.ink, 2);
      pg.text(String(i + 1), p.x, p.y, { align: "center", baseline: "middle", size: 13, color: pal.ink });
    });

    pg.roundRect(475, 86, 240, 224, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("MONOCHROME TRIANGLES", "TRIÁNGULOS DEL MISMO COLOR"), 595, 124, { align: "center", size: 11, color: pal.slate });
    pg.text(String(tris.length), 595, 182, { align: "center", size: 46, color: tris.length ? pal.minium : pal.verdigris });
    pg.pill(
      tris.length ? pg.L("RAMSEY FORCED ONE!", "¡RAMSEY FORZÓ UNO!") : pg.L("CLEAN · ZERO TRIANGLES!", "¡LIMPIO · CERO TRIÁNGULOS!"),
      595,
      244,
      { align: "center", fill: tris.length ? pal.minium : pal.verdigris, stroke: tris.length ? pal.minium : pal.verdigris, color: pal.card }
    );
  });
}

// =========================================================================
// M.16: 3-Term Arithmetic Progression Strip (1..20)
// =========================================================================
function m16(pg) {
  // Exact max r_3(20) = 9 via OEIS A003002: {1, 2, 6, 7, 9, 14, 15, 18, 20}
  let sel = new Set([1, 2, 6, 7, 9, 14, 15, 18, 20]);
  let cursorTile = 1;

  function findAPs() {
    const arr = [...sel].sort((a, b) => a - b);
    const out = [];
    for (let i = 0; i < arr.length; i++) {
      for (let j = i + 1; j < arr.length; j++) {
        const c = 2 * arr[j] - arr[i];
        if (sel.has(c)) out.push([arr[i], arr[j], c]);
      }
    }
    return out;
  }

  function syncInsight() {
    const aps = findAPs();
    if (aps.length) {
      const [a, b, c] = aps[0];
      pg.setInsight(
        `Evenly-spaced trio detected: ${a}, ${b}, ${c} (step ${b - a})! Click one of those tiles to break the pattern.`,
        `¡Trío igualmente espaciado detectado: ${a}, ${b}, ${c} (paso ${b - a})! Haz clic en uno para romperlo.`
      );
    } else {
      pg.setInsight(
        `${sel.size} tiles chosen with zero 3-term progressions! (9 is the exact maximum inside 1–20.)`,
        `¡${sel.size} casillas elegidas sin progresiones de 3! (9 es el máximo exacto del 1 al 20.)`
      );
    }
  }
  syncInsight();

  pg.addButton({
    labelEn: "Clear All",
    labelEs: "Limpiar",
    onClick: () => { sel.clear(); syncInsight(); },
  });
  pg.addButton({
    labelEn: "Load Max 9-Tile Set",
    labelEs: "Cargar Máximo (9)",
    accent: true,
    onClick: () => { sel = new Set([1, 2, 6, 7, 9, 14, 15, 18, 20]); syncInsight(); },
  });

  pg.onPointer({
    click: (pt) => {
      if (pt.y >= 175 && pt.y <= 255) {
        const idx = Math.floor((pt.x - 40) / 34) + 1;
        if (idx >= 1 && idx <= 20) {
          cursorTile = idx;
          if (sel.has(idx)) sel.delete(idx);
          else sel.add(idx);
          syncInsight();
        }
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { cursorTile = cursorTile >= 20 ? 1 : cursorTile + 1; return true; }
    if (ev.key === "ArrowLeft") { cursorTile = cursorTile <= 1 ? 20 : cursorTile - 1; return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      if (sel.has(cursorTile)) sel.delete(cursorTile);
      else sel.add(cursorTile);
      syncInsight();
      return true;
    }
    return false;
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    const aps = findAPs();
    const badNums = new Set(aps.flat());
    const tileX = (n) => 40 + (n - 1) * 34 + 15;

    pg.text(pg.L("CLICK TILES 1–20 TO PACK WITHOUT ANY 3 EVENLY-SPACED NUMBERS", "ELIGE DEL 1 AL 20 SIN TRES NÚMEROS IGUALMENTE ESPACIADOS"), pg.W / 2, 42, { align: "center", size: 11, color: pal.slate });

    // Arcs above strip for forbidden APs
    aps.forEach(([a, b, c], idx) => {
      const h = 44 + (idx % 3) * 22;
      pg.c2d.save();
      pg.c2d.strokeStyle = pal.minium;
      pg.c2d.lineWidth = 2.5;
      pg.c2d.beginPath();
      pg.c2d.moveTo(tileX(a), 178);
      pg.c2d.quadraticCurveTo((tileX(a) + tileX(b)) / 2, 178 - h, tileX(b), 178);
      pg.c2d.quadraticCurveTo((tileX(b) + tileX(c)) / 2, 178 - h, tileX(c), 178);
      pg.c2d.stroke();
      pg.c2d.restore();
    });

    for (let n = 1; n <= 20; n++) {
      const x = 40 + (n - 1) * 34;
      const on = sel.has(n);
      const bad = badNums.has(n);
      const fill = !on ? pal.card : bad ? pal.minium : pal.verdigris;
      pg.roundRect(x, 180, 30, 68, 7, fill, on ? fill : pal.ruleStrong, 1.5);
      if (focused && cursorTile === n) {
        pg.roundRect(x - 2, 177, 34, 74, 9, null, pal.ink, 2);
      }
      pg.text(String(n), x + 15, 214, { align: "center", baseline: "middle", size: 13, color: on ? pal.card : pal.ink });
    }

    pg.pill(
      aps.length
        ? `${sel.size} ${pg.L("tiles", "casillas")} · ${aps.length} ${pg.L("forbidden trio(s)", "trío(s) prohibido(s)")}`
        : `${sel.size} / 9 ${pg.L("safe tiles packed!", "casillas seguras!")}`,
      pg.W / 2,
      322,
      { align: "center", fill: aps.length ? pal.minium : pal.verdigris, stroke: aps.length ? pal.minium : pal.verdigris, color: pal.card }
    );
  });
}

// =========================================================================
// M.17: Hadwiger-Nelson Two-Mode Playground (Moser Spindle + 7-Color Floor)
// =========================================================================
function m17(pg) {
  let mode = "spindle";
  let maxColors = 3;
  let drop11th = false;
  let activeBrush = 0; // 0: Terracotta, 1: Prussian, 2: Verdigris, 3: Ochre
  let nodeColors = [0, 1, 2, 0, 1, 2, -1]; // 0 clashes initially; dot #7 touches all 3 colors!

  // Floor mode state
  let tileDiam = 0.86;
  let stickX = 365;
  let stickY = 205;
  let stickAngle = 0.35;
  let draggingStick = false;

  const brushNamesEn = ["Red", "Blue", "Green", "Ochre"];
  const brushNamesEs = ["Rojo", "Azul", "Verde", "Ocre"];

  function moserGeometry() {
    const cx = 275;
    const cy = 285;
    const L = 122; // unit edge in pixels
    const th = 2 * Math.asin(1 / (2 * Math.sqrt(3)));
    const makeRhombus = (rot) => {
      const a = rot - Math.PI / 6;
      const b = rot + Math.PI / 6;
      const p1 = { x: cx + L * Math.cos(a), y: cy + L * Math.sin(a) };
      const p2 = { x: cx + L * Math.cos(b), y: cy + L * Math.sin(b) };
      const tip = { x: p1.x + L * Math.cos(b), y: p1.y + L * Math.sin(b) };
      return [p1, p2, tip];
    };
    const left = makeRhombus(-Math.PI / 2 - th / 2);
    const right = makeRhombus(-Math.PI / 2 + th / 2);
    const pts = [
      { x: cx, y: cy }, // 0 shared pivot
      left[0], // 1
      left[1], // 2
      left[2], // 3 left tip
      right[0], // 4
      right[1], // 5
      right[2], // 6 right tip (exact distance L from left[2]!)
    ];
    // Re-center pts around (265, 205)
    const mx = pts.reduce((s, p) => s + p.x, 0) / pts.length;
    const my = pts.reduce((s, p) => s + p.y, 0) / pts.length;
    pts.forEach((p) => { p.x += 265 - mx; p.y += 205 - my; });
    const edges = [
      [0, 1], [0, 2], [1, 2], [1, 3], [2, 3],
      [0, 4], [0, 5], [4, 5], [4, 6], [5, 6],
    ];
    if (!drop11th) edges.push([3, 6]);
    return { pts, edges, unitPx: L };
  }

  function hexColorIdx(i, j) {
    return (((i - 2 * j) % 7) + 7) % 7;
  }

  function pointColorAtFloor(px, py) {
    const r = (tileDiam * 72) / 2;
    const qf = ((Math.sqrt(3) / 3) * (px - 290) - (1 / 3) * (py - 205)) / r;
    const rf = ((2 / 3) * (py - 205)) / r;
    // Cube rounding
    let x = qf;
    let z = rf;
    let y = -x - z;
    let rx = Math.round(x);
    let ry = Math.round(y);
    let rz = Math.round(z);
    const dx = Math.abs(rx - x);
    const dy = Math.abs(ry - y);
    const dz = Math.abs(rz - z);
    if (dx > dy && dx > dz) rx = -ry - rz;
    else if (dy > dz) ry = -rx - rz;
    else rz = -rx - ry;
    return hexColorIdx(rx, rz);
  }

  let cursorNode = 6;

  function rebuildBar(focusModeBtn = false) {
    pg.clearBar();
    const modeToggle = pg.addToggleGroup({
      options: [
        { id: "spindle", labelEn: "3-Color Trap", labelEs: "Trampa 3 Colores" },
        { id: "floor", labelEn: "7-Color Floor", labelEs: "Piso 7 Colores" },
      ],
      value: mode,
      onChange: (m) => {
        mode = m;
        rebuildBar(true);
        syncInsight();
      },
    });
    if (focusModeBtn) {
      const activeBtn = pg.canvas.parentElement?.parentElement?.querySelector(`.tp-pg-btn[aria-pressed="true"]`);
      if (activeBtn) activeBtn.focus();
    }
    if (mode === "spindle") {
      const brushGroup = pg.addToggleGroup({
        options: brushNamesEn.map((en, i) => ({
          id: String(i),
          labelEn: en,
          labelEs: brushNamesEs[i],
        })),
        value: String(activeBrush),
        onChange: (v) => { activeBrush = parseInt(v, 10); },
      });
      const brushBtns = pg.canvas.parentElement?.parentElement?.querySelectorAll(".tp-pg-bar .tp-pg-btn");
      const fourthBrushBtn = brushBtns && brushBtns.length >= 6 ? brushBtns[5] : null;
      if (fourthBrushBtn) fourthBrushBtn.hidden = maxColors < 4;

      const dropBtn = pg.addButton({
        labelEn: drop11th ? "Restore 11th Edge" : "Drop 11th Edge",
        labelEs: drop11th ? "Restaurar Arista 11" : "Quitar Arista 11",
        pressed: drop11th,
        onClick: (btn) => {
          drop11th = !drop11th;
          btn.setAttribute("aria-pressed", String(drop11th));
          dropBtn.setLabels(
            drop11th ? "Restore 11th Edge" : "Drop 11th Edge",
            drop11th ? "Restaurar Arista 11" : "Quitar Arista 11"
          );
          syncInsight();
        },
      });
      const colorsBtn = pg.addButton({
        labelEn: maxColors === 3 ? "Allow 4 Colors" : "Back to 3",
        labelEs: maxColors === 3 ? "4 Colores" : "Solo 3",
        pressed: maxColors === 4,
        onClick: (btn) => {
          maxColors = maxColors === 3 ? 4 : 3;
          if (activeBrush >= maxColors) {
            activeBrush = 0;
            brushGroup.setValue("0");
          }
          nodeColors = nodeColors.map((c) => (c >= maxColors ? -1 : c));
          btn.setAttribute("aria-pressed", String(maxColors === 4));
          if (fourthBrushBtn) fourthBrushBtn.hidden = maxColors < 4;
          colorsBtn.setLabels(
            maxColors === 3 ? "Allow 4 Colors" : "Back to 3",
            maxColors === 3 ? "4 Colores" : "Solo 3"
          );
          syncInsight();
        },
      });
    } else {
      pg.addToggleGroup({
        options: [
          { id: "0.72", labelEn: "Too Small (d=0.72)", labelEs: "Muy Chico (0.72)" },
          { id: "0.86", labelEn: "Sweet Spot (d=0.86)", labelEs: "Ventana (0.86)" },
          { id: "1.04", labelEn: "Too Big (d=1.04)", labelEs: "Muy Grande (1.04)" },
        ],
        value: tileDiam.toFixed(2),
        onChange: (v) => { tileDiam = parseFloat(v); syncInsight(); },
      });
      pg.addRange({
        labelEn: "Stick Angle",
        labelEs: "Ángulo",
        min: 0,
        max: 180,
        step: 5,
        value: Math.round((stickAngle * 180) / Math.PI),
        formatValue: (v) => `${v}°`,
        onInput: (deg) => { stickAngle = (deg * Math.PI) / 180; syncInsight(); },
      });
    }
    return modeToggle;
  }

  pg.onKey((ev) => {
    if (mode === "spindle") {
      if (ev.key === "ArrowRight") { cursorNode = (cursorNode + 1) % 7; return true; }
      if (ev.key === "ArrowLeft") { cursorNode = (cursorNode + 6) % 7; return true; }
      if (ev.key === "Enter" || ev.key === " ") {
        nodeColors[cursorNode] = nodeColors[cursorNode] === activeBrush ? -1 : activeBrush;
        syncInsight();
        return true;
      }
    } else {
      if (ev.key === "ArrowLeft") { stickX = Math.max(70, stickX - 14); syncInsight(); return true; }
      if (ev.key === "ArrowRight") { stickX = Math.min(pg.W - 70, stickX + 14); syncInsight(); return true; }
      if (ev.key === "ArrowUp") { stickY = Math.max(70, stickY - 14); syncInsight(); return true; }
      if (ev.key === "ArrowDown") { stickY = Math.min(pg.H - 60, stickY + 14); syncInsight(); return true; }
    }
    return false;
  });

  function syncInsight() {
    if (mode === "spindle") {
      const { edges } = moserGeometry();
      const clashes = edges.filter(([a, b]) => nodeColors[a] >= 0 && nodeColors[a] === nodeColors[b]).length;
      const uncolored = nodeColors.filter((c) => c < 0).length;
      if (clashes > 0) {
        pg.setInsight(
          `Red clash! ${clashes} unit stick(s) connect two dots with the same paint. ${maxColors === 3 && !drop11th ? "With 3 colors and all 11 sticks, no coloring can ever succeed!" : "Try another paint."}`,
          `¡Choque! ${clashes} barra(s) unen puntos del mismo color. ${maxColors === 3 && !drop11th ? "Con 3 colores y las 11 aristas, ¡ningún intento funciona!" : "Prueba otro color."}`
        );
      } else if (uncolored === 0) {
        pg.setInsight(
          drop11th
            ? "With the 11th tip-to-tip stick removed, 3 colors work easily — that single stick creates the obstruction!"
            : "Solved with 4 colors! The Moser spindle rules out 3 colors, yet 4 colors handle it cleanly.",
          drop11th
            ? "¡Sin la arista 11, 3 colores bastan! Esa última barra crea el bloqueo."
            : "¡Resuelto con 4 colores! El huso de Moser descarta 3 colores, pero 4 sí alcanzan."
        );
      } else {
        pg.setInsight(
          `Dot #7 is waiting — pick any of the 3 paints and click dot #7 to see why the 11th stick traps you!`,
          `El punto #7 espera color: elige cualquiera de las 3 pinturas y haz clic en el punto #7 para sentir la trampa.`
        );
      }
    } else {
      const len = 72;
      const cA = pointColorAtFloor(stickX - (len / 2) * Math.cos(stickAngle), stickY - (len / 2) * Math.sin(stickAngle));
      const cB = pointColorAtFloor(stickX + (len / 2) * Math.cos(stickAngle), stickY + (len / 2) * Math.sin(stickAngle));
      const validWindow = tileDiam > 0.7559 && tileDiam < 1.0;
      if (cA === cB) {
        pg.setInsight(
          `Stick ends both touch color #${cA + 1}! Because d = ${tileDiam.toFixed(2)} sits outside (0.756, 1.000), a unit stick can land inside one color.`,
          `¡Ambos extremos tocan el color #${cA + 1}! Como d = ${tileDiam.toFixed(2)} está fuera de (0.756, 1.000), una barra unitaria cae en el mismo color.`
        );
      } else if (validWindow) {
        pg.setInsight(
          `Stick ends hit color #${cA + 1} and #${cB + 1} — never equal! Inside d ∈ (0.756, 1.000), 7 colors always separate distance 1.`,
          `Los extremos tocan #${cA + 1} y #${cB + 1}: ¡siempre distintos! Dentro de d ∈ (0.756, 1.000), 7 colores siempre evitan distancia 1.`
        );
      } else {
        pg.setInsight(
          `Drag the stick across the floor — at d = ${tileDiam.toFixed(2)} it's possible to find two matching points distance 1 apart.`,
          `Arrastra la barra por el piso: con d = ${tileDiam.toFixed(2)} es posible hallar dos puntos iguales a distancia 1.`
        );
      }
    }
  }

  rebuildBar();
  syncInsight();

  pg.onPointer({
    down: (pt) => {
      if (mode === "floor") {
        draggingStick = true;
        stickX = Math.max(70, Math.min(pg.W - 70, pt.x));
        stickY = Math.max(70, Math.min(pg.H - 60, pt.y));
        syncInsight();
      }
    },
    move: (pt, isDown) => {
      if (mode === "floor" && isDown && draggingStick) {
        stickX = Math.max(70, Math.min(pg.W - 70, pt.x));
        stickY = Math.max(70, Math.min(pg.H - 60, pt.y));
        syncInsight();
      }
    },
    up: () => { draggingStick = false; },
    click: (pt) => {
      if (mode === "spindle") {
        const { pts } = moserGeometry();
        for (let i = 0; i < pts.length; i++) {
          if (dist2(pt.x, pt.y, pts[i].x, pts[i].y) < 28 * 28) {
            nodeColors[i] = nodeColors[i] === activeBrush ? -1 : activeBrush;
            syncInsight();
            return;
          }
        }
      }
    },
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const brushCols = [pal.minium, pal.prussian, pal.verdigris, pal.sienna];

    if (mode === "spindle") {
      const { pts, edges } = moserGeometry();
      pg.text(pg.L("CLICK ANY DOT TO PAINT IT WITH YOUR SELECTED BRUSH", "HAZ CLIC EN CUALQUIER PUNTO PARA PINTARLO"), 275, 36, { align: "center", size: 11, color: pal.slate });
      edges.forEach(([a, b], idx) => {
        const clash = nodeColors[a] >= 0 && nodeColors[a] === nodeColors[b];
        const is11th = !drop11th && idx === edges.length - 1;
        pg.line(pts[a].x, pts[a].y, pts[b].x, pts[b].y, clash ? "#dc2626" : is11th ? pal.sienna : pal.ruleStrong, clash ? 5 : 2.5, is11th && !clash ? [6, 4] : null);
      });
      pts.forEach((p, i) => {
        const c = nodeColors[i];
        pg.circle(p.x, p.y, 19, c >= 0 ? brushCols[c] : pal.card, c >= 0 ? pal.card : pal.ink, 2.5);
        if (typeof document !== "undefined" && document.activeElement === pg.canvas && i === cursorNode) {
          pg.circle(p.x, p.y, 24, null, pal.ink, 2.2);
        }
        pg.text(String(i + 1), p.x, p.y, { align: "center", baseline: "middle", size: 13, color: c >= 0 ? pal.card : pal.ink });
      });

      const clashes = edges.filter(([a, b]) => nodeColors[a] >= 0 && nodeColors[a] === nodeColors[b]).length;
      pg.roundRect(515, 78, 200, 240, 12, pal.card, pal.ruleStrong, 1.5);
      pg.text(pg.L("EDGE CLASHES", "CHOQUES"), 615, 118, { align: "center", size: 12, color: pal.slate });
      pg.text(String(clashes), 615, 174, { align: "center", size: 42, color: clashes ? "#dc2626" : pal.verdigris });
      pg.text(`${maxColors} ${pg.L("colors", "colores")}`, 615, 224, { align: "center", size: 13, color: pal.ink });
      pg.text(drop11th ? pg.L("10 edges", "10 aristas") : pg.L("11 edges (Moser)", "11 aristas (Moser)"), 615, 248, { align: "center", size: 12, color: pal.slate });
    } else {
      const r = (tileDiam * 72) / 2;
      const hexCols = ["#b0301e", "#153556", "#185c4b", "#9c4514", "#6d4c7d", "#c2872b", "#3d6b8a"];
      for (let q = -7; q <= 7; q++) {
        for (let s = -5; s <= 5; s++) {
          const cx = 290 + r * Math.sqrt(3) * (q + s / 2);
          const cy = 205 + r * 1.5 * s;
          if (cx < -30 || cx > pg.W + 30 || cy < -30 || cy > pg.H + 30) continue;
          const col = hexCols[hexColorIdx(q, s)];
          pg.c2d.save();
          pg.c2d.beginPath();
          for (let k = 0; k < 6; k++) {
            const ang = (Math.PI / 6) + (k * Math.PI) / 3;
            const vx = cx + (r - 1) * Math.cos(ang);
            const vy = cy + (r - 1) * Math.sin(ang);
            if (k === 0) pg.c2d.moveTo(vx, vy);
            else pg.c2d.lineTo(vx, vy);
          }
          pg.c2d.closePath();
          pg.c2d.fillStyle = col;
          pg.c2d.globalAlpha = 0.78;
          pg.c2d.fill();
          pg.c2d.strokeStyle = pal.card;
          pg.c2d.lineWidth = 1;
          pg.c2d.stroke();
          pg.c2d.restore();
        }
      }
      const len = 72;
      const ax = stickX - (len / 2) * Math.cos(stickAngle);
      const ay = stickY - (len / 2) * Math.sin(stickAngle);
      const bx = stickX + (len / 2) * Math.cos(stickAngle);
      const by = stickY + (len / 2) * Math.sin(stickAngle);
      const cA = pointColorAtFloor(ax, ay);
      const cB = pointColorAtFloor(bx, by);
      const match = cA === cB;
      pg.line(ax, ay, bx, by, pal.card, 7);
      pg.line(ax, ay, bx, by, match ? pal.minium : pal.ink, 3.5);
      pg.circle(ax, ay, 7, pal.card, match ? pal.minium : pal.ink, 2.5);
      pg.circle(bx, by, 7, pal.card, match ? pal.minium : pal.ink, 2.5);
      pg.pill(pg.L("DRAG THE 1-UNIT STICK", "ARRASTRA LA BARRA UNITARIA"), pg.W / 2, 26, { align: "center" });
    }
  });
}

// =========================================================================
// M.18: Distinct Distances Pegboard (9 Movable Pegs)
// =========================================================================
function m18(pg) {
  let pegs = [];
  let dragIdx = -1;
  let picked = null;
  let cursorPeg = 0;

  function loadSquare() {
    pegs = [];
    for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) pegs.push({ x: 185 + c * 95, y: 110 + r * 95 });
  }
  function loadHex() {
    pegs = [];
    for (let r = 0; r < 3; r++) for (let c = 0; c < 3; c++) pegs.push({ x: 170 + c * 95 + (r % 2) * 47.5, y: 115 + r * 82.3 });
  }
  function loadCircle() {
    pegs = Array.from({ length: 9 }, (_, i) => {
      const a = (i / 9) * Math.PI * 2;
      return { x: 275 + 125 * Math.cos(a), y: 205 + 125 * Math.sin(a) };
    });
  }
  loadSquare();

  function countDistinct() {
    const uniq = new Set();
    for (let i = 0; i < pegs.length; i++) {
      for (let j = i + 1; j < pegs.length; j++) {
        const d = Math.round(Math.hypot(pegs[i].x - pegs[j].x, pegs[i].y - pegs[j].y) / 3);
        uniq.add(d);
      }
    }
    return uniq.size;
  }

  function syncInsight() {
    const k = countDistinct();
    pg.setInsight(
      `9 pegs (36 pairs) produce ${k} distinct ruler distances! Symmetrical grids reuse the same lengths over and over.`,
      `9 clavijas (36 pares) producen ${k} distancias distintas. ¡Las retículas simétricas repiten longitudes!`
    );
  }
  syncInsight();

  pg.addToggleGroup({
    options: [
      { id: "sq", labelEn: "3×3 Square", labelEs: "Cuadrado 3×3" },
      { id: "hex", labelEn: "Honeycomb", labelEs: "Panal" },
      { id: "circ", labelEn: "Circle", labelEs: "Círculo" },
    ],
    value: "sq",
    onChange: (v) => {
      if (v === "sq") loadSquare();
      else if (v === "hex") loadHex();
      else loadCircle();
      syncInsight();
    },
  });

  pg.onKey((ev) => {
    if (ev.key >= "1" && ev.key <= "9") { cursorPeg = parseInt(ev.key, 10) - 1; return true; }
    if (ev.key === "n" || ev.key === "N") { cursorPeg = (cursorPeg + 1) % 9; return true; }
    if (ev.key === "p" || ev.key === "P") { cursorPeg = (cursorPeg + 8) % 9; return true; }
    if (ev.key === "ArrowLeft") { pegs[cursorPeg].x = Math.max(55, pegs[cursorPeg].x - 14); syncInsight(); return true; }
    if (ev.key === "ArrowRight") { pegs[cursorPeg].x = Math.min(460, pegs[cursorPeg].x + 14); syncInsight(); return true; }
    if (ev.key === "ArrowUp") { pegs[cursorPeg].y = Math.max(55, pegs[cursorPeg].y - 14); syncInsight(); return true; }
    if (ev.key === "ArrowDown") { pegs[cursorPeg].y = Math.min(355, pegs[cursorPeg].y + 14); syncInsight(); return true; }
    return false;
  });

  pg.onPointer({
    down: (pt) => {
      for (let i = 0; i < pegs.length; i++) {
        if (dist2(pt.x, pt.y, pegs[i].x, pegs[i].y) < 24 * 24) { dragIdx = i; cursorPeg = i; return; }
      }
    },
    move: (pt, d) => {
      if (d && dragIdx >= 0) {
        pegs[dragIdx].x = Math.max(55, Math.min(460, pt.x));
        pegs[dragIdx].y = Math.max(55, Math.min(355, pt.y));
        syncInsight();
      }
    },
    up: () => { dragIdx = -1; },
    // On a phone an up-and-down finger scrolls the page: tap a peg, then tap its new place.
    click: (pt) => {
      const hit = pegs.find((o) => dist2(pt.x, pt.y, o.x, o.y) < 24 * 24);
      if (!hit && picked) {
        picked.x = Math.max(55, Math.min(460, pt.x));
        picked.y = Math.max(55, Math.min(355, pt.y));
        syncInsight();
      }
      picked = hit || null;
    },
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const focused = typeof document !== "undefined" && document.activeElement === pg.canvas;
    pg.text(pg.L("DRAG ANY PEG TO WATCH DISTANCE COUNT JUMP", "ARRASTRA CUALQUIER CLAVIJA PARA VER CAMBIAR EL CONTEO"), 260, 36, { align: "center", size: 11, color: pal.slate });

    for (let i = 0; i < pegs.length; i++) {
      for (let j = i + 1; j < pegs.length; j++) {
        pg.line(pegs[i].x, pegs[i].y, pegs[j].x, pegs[j].y, pal.dark ? "rgba(138,200,255,0.24)" : "rgba(21,53,86,0.18)", 1.3);
      }
    }
    pegs.forEach((p, i) => {
      pg.circle(p.x, p.y, 12, i === dragIdx ? pal.minium : pal.prussian, pal.card, 2);
      if (focused && i === cursorPeg) pg.circle(p.x, p.y, 16, null, pal.ink, 2);
    });

    const k = countDistinct();
    pg.roundRect(495, 86, 220, 224, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("DISTINCT LENGTHS", "DISTANCIAS DISTINTAS"), 605, 126, { align: "center", size: 11, color: pal.slate });
    pg.text(String(k), 605, 184, { align: "center", size: 46, color: k <= 6 ? pal.verdigris : pal.minium });
    pg.text(pg.L("out of 36 pairs", "de 36 pares"), 605, 232, { align: "center", size: 13, color: pal.slate });
  });
}

// =========================================================================
// M.19: Post-Quantum ML-KEM / LWE Lattice Secret Puzzle
// =========================================================================
function m19(pg) {
  let secret = { i: 1, j: 1 };
  let noise = 0.22;
  let basis = "good";

  const nSlider = pg.addRange({
    labelEn: "Noise Jitter",
    labelEs: "Ruido",
    min: 0.05,
    max: 0.55,
    step: 0.05,
    value: noise,
    formatValue: (v) => v.toFixed(2),
    onInput: (v) => { noise = v; syncInsight(); },
  });
  pg.addToggleGroup({
    options: [
      { id: "good", labelEn: "Private Good Basis", labelEs: "Base Privada Buena" },
      { id: "bad", labelEn: "Attacker Skewed Basis", labelEs: "Base Sesgada (Atacante)" },
    ],
    value: basis,
    onChange: (b) => { basis = b; syncInsight(); },
  });

  function decodePoint() {
    const cx = 360;
    const cy = 205;
    const step = 62;
    const sx = cx + secret.i * step;
    const sy = cy - secret.j * step;
    const nx = sx + noise * step * 0.85;
    const ny = sy + noise * step * 0.55;
    if (basis === "good") {
      const gi = Math.round((nx - cx) / step);
      const gj = Math.round((cy - ny) / step);
      return { sx, sy, nx, ny, dx: cx + gi * step, dy: cy - gj * step, hit: gi === secret.i && gj === secret.j };
    }
    // Skewed basis: b1 = (1, 0), b2 = (3, 1) -> Babai linear rounding in skewed coordinates shears off!
    const c2 = (cy - ny) / step;
    const c1 = (nx - cx) / step - 3 * c2;
    const v2 = Math.round(c2);
    const v1 = Math.round(c1);
    const dx = cx + step * (v1 + 3 * v2);
    const dy = cy - step * v2;
    return { sx, sy, nx, ny, dx, dy, hit: Math.hypot(dx - sx, dy - sy) < 4 };
  }

  function syncInsight() {
    const r = decodePoint();
    if (r.hit) {
      pg.setInsight(
        `Private Good Basis snaps the noisy point straight back onto your secret (${secret.i}, ${secret.j})! Switch to Attacker's Skewed Basis to see why they miss.`,
        `La Base Privada Buena recupera tu secreto (${secret.i}, ${secret.j}) pese al ruido. Prueba la Base Sesgada para ver fallar al atacante.`
      );
    } else {
      pg.setInsight(
        `Attacker's long, skewed basis rounds to the WRONG lattice point! That geometric gap protects post-quantum keys.`,
        `¡La base larga y sesgada redondea al punto EQUIVOCADO! Esa brecha geométrica protege las llaves poscuánticas.`
      );
    }
  }
  syncInsight();

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { secret.i = Math.min(4, secret.i + 1); syncInsight(); return true; }
    if (ev.key === "ArrowLeft") { secret.i = Math.max(-4, secret.i - 1); syncInsight(); return true; }
    if (ev.key === "ArrowUp") { secret.j = Math.min(2, secret.j + 1); syncInsight(); return true; }
    if (ev.key === "ArrowDown") { secret.j = Math.max(-2, secret.j - 1); syncInsight(); return true; }
    return false;
  });

  pg.onPointer({
    click: (pt) => {
      const i = Math.round((pt.x - 360) / 62);
      const j = Math.round((205 - pt.y) / 62);
      if (Math.abs(i) <= 4 && Math.abs(j) <= 2) {
        secret = { i, j };
        syncInsight();
      }
    },
  });

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    pg.text(pg.L("CLICK ANY LATTICE DOT TO HIDE SECRET", "HAZ CLIC EN UN PUNTO PARA ESCONDER EL SECRETO"), pg.W / 2, 34, { align: "center", size: 11, color: pal.slate });

    const cx = 360;
    const cy = 205;
    const step = 62;
    for (let i = -5; i <= 5; i++) {
      for (let j = -2; j <= 2; j++) {
        pg.circle(cx + i * step, cy - j * step, 4.5, pal.ruleStrong);
      }
    }

    // Draw basis vectors from origin
    if (basis === "good") {
      pg.arrow(cx, cy, cx + step, cy, pal.verdigris, 3);
      pg.arrow(cx, cy, cx, cy - step, pal.verdigris, 3);
    } else {
      pg.arrow(cx, cy, cx + step, cy, pal.minium, 3);
      pg.arrow(cx, cy, cx + 3 * step, cy - step, pal.minium, 3);
    }

    const r = decodePoint();
    pg.circle(r.sx, r.sy, 11, pal.prussian, pal.card, 2);
    pg.line(r.sx, r.sy, r.nx, r.ny, pal.sienna, 2, [4, 3]);
    pg.circle(r.nx, r.ny, 7, pal.sienna, pal.card, 2);
    pg.arrow(r.nx, r.ny, r.dx, r.dy, r.hit ? pal.verdigris : pal.minium, 2.5);
    if (!r.hit) pg.circle(r.dx, r.dy, 11, null, pal.minium, 3);
  });
}

export const PLAYGROUNDS = {
  m01, m02, m03, m04, m05, m06, m07, m08, m09, m10,
  m11, m12, m13, m14, m15, m16, m17, m18, m19,
};
