/**
 * @module playgrounds-physics
 * Phenomenon-first interactive playgrounds for Physics Folios P.01–P.12 (Law 24).
 * Pure HTML5 Canvas 2D + DOM button/range helpers via playground-host.mjs.
 * Zero raw HTML parsing, zero style attributes, strict CSP & Trusted Types safe.
 */

function clamp(v, lo, hi) {
  return Math.max(lo, Math.min(hi, v));
}

function lerp(a, b, t) {
  return a + (b - a) * t;
}

function createRng(seedInit = 1337) {
  let s = seedInit >>> 0;
  return () => {
    s = (s + 0x6d2b79f5) | 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function createInsightSync(pg) {
  let lastEn = null;
  let lastEs = null;
  return (en, es) => {
    if (en === lastEn && es === lastEs) return;
    lastEn = en;
    lastEs = es;
    pg.setInsight(en, es);
  };
}

function drawWithAlpha(c2d, alpha, fn) {
  c2d.save();
  c2d.globalAlpha = alpha;
  fn();
  c2d.restore();
}

function drawMeter(pg, x, y, w, h, ratio, fillColor, label, valText, readout = false) {
  const pal = pg.pal;
  const r = clamp(ratio, 0, 1);
  if (label) {
    pg.text(label, x, y - 7, { size: 11, color: pal.slate });
  }
  if (valText) {
    pg.text(valText, x + w, y - 7, { readout: readout ? [label, label] : null, size: 11, align: "right", font: "mono", color: pal.ink });
  }
  pg.roundRect(x, y, w, h, h / 2, pal.deep, pal.ruleStrong, 1.2);
  if (r > 0.01) {
    pg.roundRect(x + 1, y + 1, Math.max(h - 2, (w - 2) * r), h - 2, (h - 2) / 2, fillColor, null, 0);
  }
}

// =========================================================================
// P.01: Thermal Jiggle & Molecular Gate
// =========================================================================
function p01(pg) {
  let tempKt = 0.75;
  let tilt = 0.0;
  let xPos = -0.95;
  let hops = 0;
  let lastSide = -1;
  const openSamples = [];
  for (let i = 0; i < 90; i++) openSamples.push(0);
  const trail = [];
  const syncInsight = createInsightSync(pg);
  const rng = createRng(401);

  function gaussian() {
    const u1 = Math.max(1e-6, rng());
    const u2 = rng();
    return Math.sqrt(-2 * Math.log(u1)) * Math.cos(2 * Math.PI * u2);
  }

  function potential(x) {
    const b = x * x - 1;
    return 1.35 * b * b - tilt * x;
  }

  function dUdx(x) {
    return 5.4 * x * (x * x - 1) - tilt;
  }

  function openFraction() {
    if (!openSamples.length) return 0;
    let sum = 0;
    for (let i = 0; i < openSamples.length; i++) sum += openSamples[i];
    return sum / openSamples.length;
  }

  function updateInsight() {
    const openPct = Math.round(openFraction() * 100);
    if (tempKt < 0.35 && Math.abs(tilt) < 0.8) {
      syncInsight(
        `Low heat (${tempKt.toFixed(2)} kT): the particle stays trapped in one energy well (${openPct}% Open). Turn up Thermal Jiggle to hop the barrier.`,
        `Poco calor (${tempKt.toFixed(2)} kT): la partícula queda atrapada en un pozo (${openPct}% Abierto). Sube la agitación térmica para saltar la barrera.`
      );
    } else if (tilt > 0.5) {
      syncInsight(
        `Energy tilted right (+${tilt.toFixed(2)}): the Open well sits lower, locking the gate open ${openPct}% of the time (${hops} barrier hops).`,
        `Energía inclinada a la derecha (+${tilt.toFixed(2)}): el pozo Abierto queda más bajo y mantiene la compuerta abierta ${openPct}% del tiempo (${hops} saltos).`
      );
    } else if (tilt < -0.5) {
      syncInsight(
        `Energy tilted left (${tilt.toFixed(2)}): the Closed well dominates, keeping the gate closed most of the time (${openPct}% Open).`,
        `Energía inclinada a la izquierda (${tilt.toFixed(2)}): domina el pozo Cerrado y la compuerta permanece cerrada (${openPct}% Abierto).`
      );
    } else {
      syncInsight(
        `Thermal noise (${tempKt.toFixed(2)} kT) kicks the gate back and forth across the barrier (${hops} hops, ${openPct}% Open).`,
        `El ruido térmico (${tempKt.toFixed(2)} kT) hace saltar la compuerta de un lado a otro (${hops} saltos, ${openPct}% Abierto).`
      );
    }
  }

  function stepPhysics(dt) {
    const sub = 6;
    const h = Math.max(0.002, dt) / sub;
    const sigma = Math.sqrt(2 * tempKt * h);
    for (let i = 0; i < sub; i++) {
      xPos += -dUdx(xPos) * h + sigma * gaussian();
      if (xPos < -1.42) xPos = -1.42 + (-1.42 - xPos) * 0.4;
      if (xPos > 1.42) xPos = 1.42 - (xPos - 1.42) * 0.4;
    }
    const side = xPos >= 0 ? 1 : -1;
    if (side !== lastSide && Math.abs(xPos) > 0.18) {
      hops += 1;
      lastSide = side;
    }
    openSamples.push(xPos > 0 ? 1 : 0);
    if (openSamples.length > 240) openSamples.shift();
    trail.push(xPos);
    if (trail.length > 22) trail.shift();
  }

  pg.addRange({
    labelEn: "Thermal Jiggle",
    labelEs: "Agitación Térmica",
    min: 0.15,
    max: 1.8,
    step: 0.05,
    value: tempKt,
    formatValue: (v) => `${v.toFixed(2)} kT`,
    onInput: (v) => {
      tempKt = v;
      if (pg.reducedMotion()) stepPhysics(0.18);
      updateInsight();
    },
  });

  pg.addRange({
    labelEn: "Energy Tilt",
    labelEs: "Inclinación",
    min: -1.4,
    max: 1.4,
    step: 0.05,
    value: tilt,
    formatValue: (v) => (v > 0 ? `+${v.toFixed(2)}` : v.toFixed(2)),
    onInput: (v) => {
      tilt = v;
      if (pg.reducedMotion()) stepPhysics(0.18);
      updateInsight();
    },
  });

  pg.addButton({
    labelEn: "Nudge Across",
    labelEs: "Impulsar Salto",
    accent: true,
    onClick: () => {
      xPos = xPos >= 0 ? -0.92 : 0.92;
      lastSide = xPos >= 0 ? 1 : -1;
      hops += 1;
      openSamples.push(xPos > 0 ? 1 : 0);
      if (openSamples.length > 240) openSamples.shift();
      trail.push(xPos);
      if (trail.length > 22) trail.shift();
      updateInsight();
    },
  });

  const lx = 36;
  const ly = 42;
  const lw = 486;
  const lh = 324;
  const cx = lx + lw / 2;
  const scaleX = 150;

  pg.onPointer({
    click: (pt) => {
      if (pt.x >= lx && pt.x <= lx + lw && pt.y >= ly && pt.y <= ly + lh) {
        xPos = clamp((pt.x - cx) / scaleX, -1.4, 1.4);
        lastSide = xPos >= 0 ? 1 : -1;
        openSamples.push(xPos > 0 ? 1 : 0);
        if (openSamples.length > 240) openSamples.shift();
        updateInsight();
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") { xPos = clamp(xPos - 0.18, -1.4, 1.4); updateInsight(); return true; }
    if (ev.key === "ArrowRight") { xPos = clamp(xPos + 0.18, -1.4, 1.4); updateInsight(); return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      xPos = xPos >= 0 ? -0.92 : 0.92;
      lastSide = xPos >= 0 ? 1 : -1;
      hops += 1;
      updateInsight();
      return true;
    }
    return false;
  });

  updateInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    if (dt > 0) {
      stepPhysics(dt);
      updateInsight();
    }

    pg.clear();
    const c2d = pg.c2d;
    pg.roundRect(lx, ly, lw, lh, 12, pal.card, pal.ruleStrong, 1.5);

    const baseY = ly + 222;
    const scaleY = 42;
    const toPxX = (x) => cx + x * scaleX;
    const toPxY = (u) => clamp(baseY - u * scaleY, ly + 72, ly + lh - 26);

    // Basin shading
    drawWithAlpha(c2d, pal.dark ? 0.14 : 0.08, () => {
      c2d.fillStyle = pal.prussian;
      c2d.fillRect(lx + 8, ly + 36, lw / 2 - 10, lh - 44);
      c2d.fillStyle = pal.verdigris;
      c2d.fillRect(cx + 2, ly + 36, lw / 2 - 10, lh - 44);
    });

    pg.line(cx, ly + 40, cx, ly + lh - 12, pal.ruleStrong, 1.3, [5, 4]);
    pg.text(pg.L("CLOSED WELL", "POZO CERRADO"), lx + 92, ly + 60, { align: "center", size: 11, color: pal.prussian });
    pg.text(pg.L("OPEN WELL", "POZO ABIERTO"), lx + lw - 92, ly + 60, { align: "center", size: 11, color: pal.verdigris });
    pg.text(pg.L("Barrier", "Barrera"), cx, ly + 50, { align: "center", size: 10, color: pal.slate });

    // Potential curve
    c2d.save();
    c2d.beginPath();
    for (let i = 0; i <= 120; i++) {
      const xv = -1.42 + (2.84 * i) / 120;
      const px = toPxX(xv);
      const py = toPxY(potential(xv));
      if (i === 0) c2d.moveTo(px, py);
      else c2d.lineTo(px, py);
    }
    c2d.strokeStyle = pal.ink;
    c2d.lineWidth = 3.2;
    c2d.stroke();
    c2d.restore();

    // Recent thermal trail
    for (let i = 0; i < trail.length; i++) {
      const tx = toPxX(trail[i]);
      const ty = toPxY(potential(trail[i])) - 10;
      const frac = (i + 1) / trail.length;
      drawWithAlpha(c2d, frac * 0.45, () => {
        pg.circle(tx, ty, 3 + frac * 3, trail[i] > 0 ? pal.verdigris : pal.prussian, null);
      });
    }

    // Active thermal particle
    const isOpen = xPos > 0;
    const partX = toPxX(xPos);
    const partY = toPxY(potential(xPos)) - 11;
    const partColor = isOpen ? pal.verdigris : pal.prussian;
    drawWithAlpha(c2d, 0.22, () => {
      pg.circle(partX, partY, 17, partColor, null);
    });
    pg.circle(partX, partY, 10, partColor, pal.card, 2.2);

    pg.text(
      pg.L("Click either well to place particle", "Haz clic en un pozo para mover la partícula"),
      cx,
      ly + lh - 10,
      { align: "center", size: 10, color: pal.slate }
    );

    // Right status + molecular gate schematic card
    const rx = 540;
    const rw = 188;
    pg.roundRect(rx, ly, rw, lh, 12, pal.card, pal.ruleStrong, 1.5);

    const openFrac = openFraction();
    const openPct = Math.round(openFrac * 100);
    pg.pill(
      isOpen ? pg.L("GATE OPEN", "COMPUERTA ABIERTA") : pg.L("GATE CLOSED", "COMPUERTA CERRADA"),
      rx + rw / 2,
      ly + 32,
      { align: "center", fill: isOpen ? pal.verdigris : pal.prussian, stroke: "transparent", color: pal.card, size: 11 }
    );

    drawMeter(pg, rx + 16, ly + 82, rw - 32, 14, openFrac, pal.verdigris, pg.L("Open Occupancy", "Tiempo Abierta"), `${openPct}%`);
    drawMeter(pg, rx + 16, ly + 132, rw - 32, 10, tempKt / 1.8, pal.sienna, pg.L("Thermal Kick", "Agitación kT"), `${tempKt.toFixed(2)}`);

    pg.text(pg.L("Barrier Hops", "Saltos de Barrera"), rx + 16, ly + 178, { size: 11, color: pal.slate });
    pg.text(String(hops), rx + rw - 16, ly + 178, { size: 13, align: "right", font: "mono", color: pal.ink });

    // Molecular gate cutaway
    const gx = rx + rw / 2;
    const gy = ly + 258;
    pg.roundRect(rx + 18, gy - 46, rw - 36, 92, 10, pal.deep, pal.rule, 1);
    pg.text(pg.L("Molecular Pore", "Poro Molecular"), gx, gy - 30, { align: "center", size: 10, color: pal.slate });
    const jawGap = isOpen ? 20 : 3;
    pg.roundRect(gx - 42, gy - 10, 42 - jawGap, 24, 5, isOpen ? pal.verdigris : pal.prussian, pal.card, 1.2);
    pg.roundRect(gx + jawGap, gy - 10, 42 - jawGap, 24, 5, isOpen ? pal.verdigris : pal.prussian, pal.card, 1.2);
    if (isOpen) {
      pg.arrow(gx, gy + 26, gx, gy - 18, pal.verdigris, 2.2, 7);
    } else {
      pg.line(gx - 5, gy - 5, gx + 5, gy + 9, pal.minium, 2);
      pg.line(gx + 5, gy - 5, gx - 5, gy + 9, pal.minium, 2);
    }
  });
}

// =========================================================================
// P.02: Ciliary Metachronal Stadium Wave (16 Cilia Oars)
// =========================================================================
function p02(pg) {
  const N = 16;
  const targetLag = Math.PI / 4; // 8 cilia per wavelength -> 2 crisp stadium waves
  const omega0 = 3.2;
  const rng = createRng(902);
  const phases = [];
  const freqs = [];
  for (let i = 0; i < N; i++) {
    phases.push(((i * -targetLag) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2));
    freqs.push(omega0 + (rng() - 0.5) * 0.42);
  }
  const tracers = [];
  for (let i = 0; i < 18; i++) {
    tracers.push({ x: 50 + (i * 37) % 660, y: 114 + ((i * 29) % 68), r: 3 + (i % 3) });
  }
  let coupling = 2.4;
  const syncInsight = createInsightSync(pg);

  function waveOrder() {
    let re = 0;
    let im = 0;
    for (let i = 0; i < N; i++) {
      const psi = phases[i] + i * targetLag;
      re += Math.cos(psi);
      im += Math.sin(psi);
    }
    return Math.hypot(re, im) / N;
  }

  function scramble() {
    for (let i = 0; i < N; i++) {
      phases[i] = rng() * Math.PI * 2;
    }
    updateInsight();
  }

  function updateInsight() {
    const syncPct = Math.round(waveOrder() * 100);
    if (coupling < 0.45) {
      syncInsight(
        `Low fluid coupling (${coupling.toFixed(1)}): each cilium beats on its own rhythm (Wave Sync ${syncPct}%), churning fluid in place.`,
        `Bajo acoplamiento (${coupling.toFixed(1)}): cada cilio rema a su aire (Sincronía ${syncPct}%) y solo agita el fluido en su sitio.`
      );
    } else if (syncPct > 84) {
      syncInsight(
        `Hydrodynamic coupling locks all 16 cilia into a traveling stadium wave (${syncPct}% sync), sweeping fluid smoothly rightward!`,
        `El fluido acopla los 16 cilios en una ola viajera coordinada (${syncPct}% sincronía) que barre el fluido hacia la derecha.`
      );
    } else {
      syncInsight(
        `Fluid coupling (${coupling.toFixed(1)}) is pulling neighboring oars into step (${syncPct}% wave sync)...`,
        `El acoplamiento del fluido (${coupling.toFixed(1)}) está alineando los remos vecinos (${syncPct}% sincronía)...`
      );
    }
  }

  function stepWave(dt) {
    const sub = 4;
    const h = dt / sub;
    const dPh = new Array(N).fill(0);
    for (let s = 0; s < sub; s++) {
      for (let i = 0; i < N; i++) {
        let sum = 0;
        if (i > 0) sum += Math.sin(phases[i - 1] - phases[i] - targetLag);
        if (i < N - 1) sum += Math.sin(phases[i + 1] - phases[i] + targetLag);
        if (i > 1) sum += 0.4 * Math.sin(phases[i - 2] - phases[i] - 2 * targetLag);
        if (i < N - 2) sum += 0.4 * Math.sin(phases[i + 2] - phases[i] + 2 * targetLag);
        dPh[i] = freqs[i] + coupling * sum;
      }
      for (let i = 0; i < N; i++) {
        phases[i] = (phases[i] + dPh[i] * h) % (Math.PI * 2);
        if (phases[i] < 0) phases[i] += Math.PI * 2;
      }
    }
    const order = waveOrder();
    const driftSpeed = 12 + 88 * Math.pow(order, 2);
    tracers.forEach((tr, idx) => {
      tr.x += driftSpeed * dt + Math.sin(phases[idx % N]) * 18 * dt * (1 - order * 0.7);
      if (tr.x > 715) tr.x = 45;
      if (tr.x < 45) tr.x = 715;
    });
  }

  pg.addButton({
    labelEn: "Scramble Oars",
    labelEs: "Desordenar Remos",
    accent: true,
    onClick: scramble,
  });

  pg.addRange({
    labelEn: "Fluid Coupling",
    labelEs: "Acoplamiento del Fluido",
    min: 0.0,
    max: 4.0,
    step: 0.1,
    value: coupling,
    formatValue: (v) => v.toFixed(1),
    onInput: (v) => {
      coupling = v;
      if (pg.reducedMotion() && coupling > 1.0) {
        for (let i = 0; i < N; i++) {
          const locked = ((1.1 - i * targetLag) % (Math.PI * 2) + Math.PI * 2) % (Math.PI * 2);
          phases[i] = lerp(phases[i], locked, clamp(coupling / 4, 0, 1));
        }
      }
      updateInsight();
    },
  });

  let cursorOar = 0;

  pg.onPointer({
    click: (pt) => {
      const idx = Math.round((pt.x - 72) / 41);
      if (idx >= 0 && idx < N) {
        cursorOar = idx;
        phases[idx] = (phases[idx] + Math.PI) % (Math.PI * 2);
        updateInsight();
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { cursorOar = (cursorOar + 1) % N; return true; }
    if (ev.key === "ArrowLeft") { cursorOar = (cursorOar + N - 1) % N; return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      phases[cursorOar] = (phases[cursorOar] + Math.PI) % (Math.PI * 2);
      updateInsight();
      return true;
    }
    return false;
  });

  updateInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    if (dt > 0) {
      stepWave(dt);
      updateInsight();
    }
    pg.clear();
    const c2d = pg.c2d;
    pg.roundRect(28, 36, 704, 326, 12, pal.card, pal.ruleStrong, 1.5);

    const order = waveOrder();
    const syncPct = Math.round(order * 100);
    pg.text(pg.L("METACHRONAL CILIARY ARRAY · 16 OARS", "FILA METÁCRONA DE 16 CILIOS"), 48, 62, { size: 12, color: pal.slate });
    drawMeter(pg, 500, 62, 210, 11, order, order > 0.75 ? pal.verdigris : pal.sienna, pg.L("Wave Sync", "Sincronía"), `${syncPct}%`);

    // Fluid blanket above tips
    drawWithAlpha(c2d, pal.dark ? 0.16 : 0.1, () => {
      c2d.fillStyle = pal.prussian;
      c2d.fillRect(38, 102, 684, 92);
    });
    pg.text(
      order > 0.72
        ? pg.L("Fluid transport → steady sweep", "Transporte de fluido → avance constante")
        : pg.L("Uncoordinated churn ↔ slow drift", "Agitación desordenada ↔ poco avance"),
      380,
      122,
      { align: "center", size: 11, color: order > 0.72 ? pal.verdigris : pal.sienna }
    );

    tracers.forEach((tr) => {
      pg.circle(tr.x, tr.y, tr.r, pal.prussian, pal.card, 1);
    });

    const floorY = 312;
    pg.roundRect(38, floorY, 684, 38, 6, pal.deep, pal.ruleStrong, 1.2);
    pg.text(pg.L("Click any oar to nudge its phase", "Haz clic en cualquier remo para desfasarlo"), 380, 336, { align: "center", size: 10, color: pal.slate });

    // Smooth continuous C-infinity oar cycle: power stroke sweeps high rightward, recovery crouches low leftward
    c2d.save();
    c2d.beginPath();
    const tipPts = [];
    for (let i = 0; i < N; i++) {
      const bx = 72 + i * 41;
      const ph = phases[i];
      const isPower = Math.sin(ph) >= 0;
      const sweep = Math.cos(ph);
      const tipX = bx - sweep * 26;
      const tipY = floorY - 62 - 30 * Math.sin(ph);
      tipPts.push({ bx, tipX, tipY, isPower, ph });
      if (i === 0) c2d.moveTo(tipX, tipY);
      else c2d.lineTo(tipX, tipY);
    }
    c2d.strokeStyle = order > 0.75 ? pal.verdigris : pal.ruleStrong;
    c2d.lineWidth = 2;
    c2d.setLineDash([4, 4]);
    c2d.stroke();
    c2d.restore();

    tipPts.forEach((p, idx) => {
      const ctrlX = (p.bx + p.tipX) * 0.5 + (p.isPower ? -6 : 14);
      const ctrlY = (floorY + p.tipY) * 0.5 + (p.isPower ? -8 : 10);
      c2d.save();
      c2d.beginPath();
      c2d.moveTo(p.bx, floorY);
      c2d.quadraticCurveTo(ctrlX, ctrlY, p.tipX, p.tipY);
      c2d.strokeStyle = p.isPower ? pal.verdigris : pal.slate;
      c2d.lineWidth = p.isPower ? 4.2 : 2.8;
      c2d.lineCap = "round";
      c2d.stroke();
      c2d.restore();
      pg.circle(p.tipX, p.tipY, p.isPower ? 4.5 : 3.2, p.isPower ? pal.verdigris : pal.slate, pal.card, 1);
      pg.text(String(idx + 1), p.bx, floorY + 14, { align: "center", size: 9, font: "mono", color: pal.slate });
    });
  });
}

// =========================================================================
// P.03: Micro-Scale Bead Race (Water vs Polymer Mesh)
// =========================================================================
function p03(pg) {
  let running = false;
  let simTime = 0;
  let meshSeed = 101;
  let filaments = [];
  let water = null;
  let gel = null;
  const syncInsight = createInsightSync(pg);
  let rng = createRng(meshSeed);

  const arenaW = 328;
  const arenaH = 264;
  const leftBox = { x: 34, y: 54, w: arenaW, h: arenaH };
  const rightBox = { x: 398, y: 54, w: arenaW, h: arenaH };

  function buildMesh() {
    rng = createRng(meshSeed);
    filaments = [];
    const cx = rightBox.x + rightBox.w / 2;
    const cy = rightBox.y + rightBox.h / 2;
    const rings = [
      { r: 28, count: 6 },
      { r: 58, count: 8 },
      { r: 96, count: 8 },
    ];
    rings.forEach((ring, ri) => {
      for (let i = 0; i < ring.count; i++) {
        const ang = (i / ring.count) * Math.PI * 2 + (rng() - 0.5) * 0.35 + ri * 0.4;
        const mx = cx + Math.cos(ang) * ring.r;
        const my = cy + Math.sin(ang) * ring.r;
        const tang = ang + Math.PI / 2 + (rng() - 0.5) * 0.45;
        const halfLen = 28 + rng() * 34;
        const x1 = clamp(mx - Math.cos(tang) * halfLen, rightBox.x + 8, rightBox.x + rightBox.w - 8);
        const y1 = clamp(my - Math.sin(tang) * halfLen, rightBox.y + 8, rightBox.y + rightBox.h - 8);
        const x2 = clamp(mx + Math.cos(tang) * halfLen, rightBox.x + 8, rightBox.x + rightBox.w - 8);
        const y2 = clamp(my + Math.sin(tang) * halfLen, rightBox.y + 8, rightBox.y + rightBox.h - 8);
        filaments.push({ x1, y1, x2, y2 });
      }
    });
  }

  function resetRace(regenerateMesh = false) {
    if (regenerateMesh) meshSeed += 17;
    buildMesh();
    running = false;
    simTime = 0;
    const lx = leftBox.x + leftBox.w / 2;
    const ly = leftBox.y + leftBox.h / 2;
    const rx = rightBox.x + rightBox.w / 2;
    const ry = rightBox.y + rightBox.h / 2;
    water = { x: lx, y: ly, x0: lx, y0: ly, r2: 0, trail: [{ x: lx, y: ly }] };
    gel = { x: rx, y: ry, x0: rx, y0: ry, r2: 0, bounces: 0, trail: [{ x: rx, y: ry }] };
    updateInsight();
  }

  function segDist(px, py, x1, y1, x2, y2) {
    const vx = x2 - x1;
    const vy = y2 - y1;
    const len2 = vx * vx + vy * vy || 1;
    const t = clamp(((px - x1) * vx + (py - y1) * vy) / len2, 0, 1);
    const dx = px - (x1 + t * vx);
    const dy = py - (y1 + t * vy);
    return Math.hypot(dx, dy);
  }

  function stepBeads(steps = 1) {
    const stepMag = 4.6;
    const beadR = 6.5;
    for (let s = 0; s < steps; s++) {
      simTime += 0.03;
      const a1 = rng() * Math.PI * 2;
      const d1 = stepMag * (0.5 + rng());
      water.x = clamp(water.x + Math.cos(a1) * d1, leftBox.x + 12, leftBox.x + leftBox.w - 12);
      water.y = clamp(water.y + Math.sin(a1) * d1, leftBox.y + 12, leftBox.y + leftBox.h - 12);
      water.r2 = ((water.x - water.x0) ** 2 + (water.y - water.y0) ** 2) / 144;
      water.trail.push({ x: water.x, y: water.y });
      if (water.trail.length > 420) water.trail.shift();

      const a2 = rng() * Math.PI * 2;
      const d2 = stepMag * (0.5 + rng());
      const nx = clamp(gel.x + Math.cos(a2) * d2, rightBox.x + 12, rightBox.x + rightBox.w - 12);
      const ny = clamp(gel.y + Math.sin(a2) * d2, rightBox.y + 12, rightBox.y + rightBox.h - 12);
      let blocked = false;
      for (let i = 0; i < filaments.length; i++) {
        const f = filaments[i];
        if (segDist(nx, ny, f.x1, f.y1, f.x2, f.y2) < beadR + 1.5) {
          blocked = true;
          break;
        }
      }
      if (!blocked || rng() < 0.03) {
        gel.x = nx;
        gel.y = ny;
      } else {
        gel.bounces += 1;
      }
      gel.r2 = ((gel.x - gel.x0) ** 2 + (gel.y - gel.y0) ** 2) / 144;
      gel.trail.push({ x: gel.x, y: gel.y });
      if (gel.trail.length > 420) gel.trail.shift();
    }
  }

  function updateInsight() {
    if (simTime === 0) {
      syncInsight(
        "Two identical beads receive the same random thermal kicks — press Release Beads to watch water vs. polymer mesh diverge.",
        "Dos esferas idénticas reciben la misma agitación térmica — pulsa Soltar Esferas para comparar agua pura contra malla de polímeros."
      );
    } else {
      const ratio = (water.r2 / Math.max(0.25, gel.r2)).toFixed(1);
      syncInsight(
        `Open Water r² = ${water.r2.toFixed(1)} μm² vs. Gel Mesh r² = ${gel.r2.toFixed(1)} μm² (${gel.bounces} filament collisions, ~${ratio}× ratio).`,
        `Agua Pura r² = ${water.r2.toFixed(1)} μm² vs. Malla de Gel r² = ${gel.r2.toFixed(1)} μm² (${gel.bounces} choques con fibras, razón ~${ratio}×).`
      );
    }
  }

  pg.addButton({
    labelEn: "Release Beads",
    labelEs: "Soltar Esferas",
    accent: true,
    onClick: () => {
      if (pg.reducedMotion()) {
        stepBeads(150);
        updateInsight();
      } else {
        running = true;
      }
    },
  });

  pg.addButton({
    labelEn: "Reset",
    labelEs: "Reiniciar",
    onClick: () => resetRace(true),
  });

  resetRace(false);

  pg.startLoop((dt) => {
    const pal = pg.pal;
    if (dt > 0 && running) {
      stepBeads(2);
      updateInsight();
    }

    pg.clear();
    const c2d = pg.c2d;

    pg.roundRect(leftBox.x, leftBox.y, leftBox.w, leftBox.h, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("OPEN WATER · FREE DIFFUSION", "AGUA PURA · DIFUSIÓN LIBRE"), leftBox.x + leftBox.w / 2, leftBox.y - 12, { align: "center", size: 11, color: pal.prussian });
    drawWithAlpha(c2d, pal.dark ? 0.14 : 0.07, () => {
      c2d.fillStyle = pal.prussian;
      c2d.fillRect(leftBox.x + 4, leftBox.y + 4, leftBox.w - 8, leftBox.h - 8);
    });

    pg.roundRect(rightBox.x, rightBox.y, rightBox.w, rightBox.h, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("TANGLED POLYMER MESH · CAGED", "MALLA POLIMÉRICA · ATRAPADA"), rightBox.x + rightBox.w / 2, rightBox.y - 12, { align: "center", size: 11, color: pal.minium });
    filaments.forEach((f) => {
      pg.line(f.x1, f.y1, f.x2, f.y2, pal.sienna, 2.2);
      pg.circle(f.x1, f.y1, 2.2, pal.sienna, null);
    });

    const drawTrail = (bead, col) => {
      if (bead.trail.length < 2) return;
      c2d.save();
      c2d.beginPath();
      bead.trail.forEach((pt, idx) => {
        if (idx === 0) c2d.moveTo(pt.x, pt.y);
        else c2d.lineTo(pt.x, pt.y);
      });
      c2d.strokeStyle = col;
      c2d.lineWidth = 2;
      c2d.globalAlpha = 0.72;
      c2d.stroke();
      c2d.restore();
    };

    drawTrail(water, pal.prussian);
    drawTrail(gel, pal.minium);

    pg.circle(water.x0, water.y0, 4, pal.slate, null);
    pg.circle(gel.x0, gel.y0, 4, pal.slate, null);
    pg.line(water.x0, water.y0, water.x, water.y, pal.prussian, 1.4, [4, 3]);
    pg.line(gel.x0, gel.y0, gel.x, gel.y, pal.minium, 1.4, [4, 3]);

    pg.circle(water.x, water.y, 7.5, pal.prussian, pal.card, 2);
    pg.circle(gel.x, gel.y, 7.5, pal.minium, pal.card, 2);

    const scaleMax = 120;
    drawMeter(pg, leftBox.x, 356, leftBox.w, 13, water.r2 / scaleMax, pal.prussian, pg.L("Water Distance² (r²)", "Distancia² Agua (r²)"), `${water.r2.toFixed(1)} μm²`);
    drawMeter(pg, rightBox.x, 356, rightBox.w, 13, gel.r2 / scaleMax, pal.minium, pg.L("Polymer Mesh Distance² (r²)", "Distancia² Malla (r²)"), `${gel.r2.toFixed(1)} μm²`);
  });
}

// =========================================================================
// P.04: Osmotic Squeeze on a Polymer Brush
// =========================================================================
function p04(pg) {
  let loadKpa = 22;
  let targetH = 0.85;
  let curH = 0.85;
  let velH = 0;
  let dragging = false;
  const numChains = 16;
  const ions = [];
  const rng = createRng(704);
  for (let i = 0; i < 42; i++) {
    ions.push({ rx: rng(), ry: rng(), vx: (rng() - 0.5) * 0.6, vy: (rng() - 0.5) * 0.6 });
  }
  const syncInsight = createInsightSync(pg);

  function eqBrushHeight(load) {
    if (load < 58) {
      return clamp(0.95 - (load / 58) * 0.36, 0.58, 0.95);
    }
    const over = (load - 58) / 42;
    return clamp(0.28 - over * 0.12, 0.16, 0.28);
  }

  function updateInsight() {
    const collapsed = loadKpa >= 58;
    const nm = Math.round(curH * 180);
    if (collapsed) {
      syncInsight(
        `Load ${loadKpa} kPa beats osmotic salt pressure! The polymer brush snaps flat to ${nm} nm (${Math.round(curH * 100)}% thickness).`,
        `¡La carga de ${loadKpa} kPa vence la presión osmótica! El cepillo polimérico colapsa de golpe a ${nm} nm (${Math.round(curH * 100)}%).`
      );
    } else {
      syncInsight(
        `Counter-ions trapped inside the brush push upward against ${loadKpa} kPa load, keeping bristles swollen at ${nm} nm.`,
        `Los contraiones atrapados empujan hacia arriba contra ${loadKpa} kPa y mantienen el cepillo hinchado a ${nm} nm.`
      );
    }
  }

  const loadSlider = pg.addRange({
    labelEn: "Osmotic Load",
    labelEs: "Carga Osmótica",
    min: 0,
    max: 100,
    step: 2,
    value: loadKpa,
    formatValue: (v) => `${v.toFixed(0)} kPa`,
    onInput: (v) => {
      loadKpa = v;
      targetH = eqBrushHeight(loadKpa);
      if (pg.reducedMotion()) curH = targetH;
      updateInsight();
    },
  });

  pg.addButton({
    labelEn: "Add Weight (+15)",
    labelEs: "Añadir Peso (+15)",
    accent: true,
    onClick: () => {
      loadKpa = Math.min(100, loadKpa + 15);
      loadSlider.setValue(loadKpa);
      targetH = eqBrushHeight(loadKpa);
      if (pg.reducedMotion()) curH = targetH;
      updateInsight();
    },
  });

  pg.addButton({
    labelEn: "Release Load",
    labelEs: "Soltar Carga",
    onClick: () => {
      loadKpa = 10;
      loadSlider.setValue(loadKpa);
      targetH = eqBrushHeight(loadKpa);
      if (pg.reducedMotion()) curH = targetH;
      updateInsight();
    },
  });

  const floorY = 336;
  const maxBrushPx = 175;

  function updateFromY(py) {
    const frac = clamp((floorY - py) / maxBrushPx, 0.16, 0.95);
    if (frac > 0.59) {
      loadKpa = Math.round(((0.95 - frac) / 0.36) * 57);
    } else if (frac > 0.28) {
      loadKpa = 58;
    } else {
      loadKpa = Math.round(58 + ((0.28 - frac) / 0.12) * 42);
    }
    loadKpa = clamp(loadKpa, 0, 100);
    loadSlider.setValue(loadKpa);
    targetH = eqBrushHeight(loadKpa);
    if (pg.reducedMotion()) curH = targetH;
    updateInsight();
  }

  pg.onPointer({
    down: (pt) => {
      if (pt.x >= 46 && pt.x <= 515 && pt.y >= 55 && pt.y <= floorY + 10) {
        dragging = true;
        updateFromY(pt.y);
      }
    },
    move: (pt, down) => {
      if (dragging && down) updateFromY(pt.y);
    },
    up: () => {
      dragging = false;
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowUp" || ev.key === "ArrowRight") {
      loadKpa = clamp(loadKpa + 4, 0, 100);
      loadSlider.setValue(loadKpa);
      targetH = eqBrushHeight(loadKpa);
      if (pg.reducedMotion()) curH = targetH;
      updateInsight();
      return true;
    }
    if (ev.key === "ArrowDown" || ev.key === "ArrowLeft") {
      loadKpa = clamp(loadKpa - 4, 0, 100);
      loadSlider.setValue(loadKpa);
      targetH = eqBrushHeight(loadKpa);
      if (pg.reducedMotion()) curH = targetH;
      updateInsight();
      return true;
    }
    return false;
  });

  targetH = eqBrushHeight(loadKpa);
  curH = targetH;
  updateInsight();

  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    if (dt > 0) {
      const k = 42;
      const damp = 8.5;
      velH += ((targetH - curH) * k - velH * damp) * dt;
      curH = clamp(curH + velH * dt, 0.14, 0.98);
      ions.forEach((ion) => {
        ion.rx = (ion.rx + ion.vx * dt + 1) % 1;
        ion.ry = clamp(ion.ry + ion.vy * dt, 0.06, 0.94);
        if (ion.ry <= 0.06 || ion.ry >= 0.94) ion.vy *= -1;
      });
    }

    pg.clear();
    const c2d = pg.c2d;
    const lx = 36;
    const ly = 34;
    const lw = 486;
    const lh = 334;
    pg.roundRect(lx, ly, lw, lh, 12, pal.card, pal.ruleStrong, 1.5);

    const brushPx = curH * maxBrushPx;
    const pistonY = floorY - brushPx;
    const collapsed = loadKpa >= 58;

    drawWithAlpha(c2d, pal.dark ? 0.14 : 0.08, () => {
      c2d.fillStyle = pal.prussian;
      c2d.fillRect(lx + 10, ly + 36, lw - 20, floorY - (ly + 36));
    });

    pg.roundRect(lx + 10, floorY, lw - 20, 22, 6, pal.deep, pal.ruleStrong, 1.2);
    pg.text(pg.L("Grafted Substrate", "Sustrato Anclado"), lx + lw / 2, floorY + 15, { align: "center", size: 10, color: pal.slate });

    for (let i = 0; i < numChains; i++) {
      const bx = lx + 34 + (i / (numChains - 1)) * (lw - 68);
      c2d.save();
      c2d.beginPath();
      c2d.moveTo(bx, floorY);
      const segs = 14;
      const swayAmp = collapsed ? 18 : 6;
      for (let s = 1; s <= segs; s++) {
        const u = s / segs;
        const py = floorY - u * brushPx;
        const wiggle = Math.sin(u * Math.PI * 2.5 + i * 1.1 + elapsed * 2.5) * swayAmp * Math.sin(u * Math.PI);
        const foldX = collapsed ? (i % 2 === 0 ? 1 : -1) * u * 16 : 0;
        c2d.lineTo(bx + wiggle + foldX, py);
      }
      c2d.strokeStyle = collapsed ? pal.minium : pal.verdigris;
      c2d.lineWidth = 3.2;
      c2d.lineCap = "round";
      c2d.stroke();
      c2d.restore();
      pg.circle(bx, floorY, 3, pal.ink, null);
    }

    ions.forEach((ion) => {
      const ix = lx + 26 + ion.rx * (lw - 52);
      const iy = floorY - 6 - ion.ry * Math.max(18, brushPx - 10);
      pg.circle(ix, iy, 3.2, pal.sienna, pal.card, 0.8);
    });

    pg.roundRect(lx + 18, pistonY - 14, lw - 36, 14, 5, pal.graphite, pal.ink, 1.4);
    const numWeights = Math.max(1, Math.ceil(loadKpa / 18));
    for (let w = 0; w < numWeights; w++) {
      const ww = 66 - w * 4;
      const wy = pistonY - 14 - (w + 1) * 13;
      pg.roundRect(lx + lw / 2 - ww / 2, wy, ww, 11, 4, collapsed ? pal.minium : pal.sienna, pal.card, 1.1);
    }
    if (loadKpa > 4) {
      const arrowTop = Math.max(ly + 36, pistonY - 36 - numWeights * 13);
      const arrowBot = pistonY - 16 - numWeights * 13;
      if (arrowBot > arrowTop + 10) {
        pg.arrow(lx + lw / 2, arrowTop, lx + lw / 2, arrowBot, pal.minium, 2.4, 8);
      }
    }

    pg.text(pg.L("Drag plate or add weight", "Arrastra la placa o añade peso"), lx + lw / 2, ly + 24, { align: "center", size: 11, color: pal.slate });

    const rx = 540;
    const rw = 188;
    pg.roundRect(rx, ly, rw, lh, 12, pal.card, pal.ruleStrong, 1.5);
    pg.pill(
      collapsed ? pg.L("BRUSH COLLAPSED", "CEPILLO COLAPSADO") : pg.L("OSMOTIC SWELL", "HINCHADO OSMÓTICO"),
      rx + rw / 2,
      ly + 32,
      { align: "center", fill: collapsed ? pal.minium : pal.verdigris, stroke: "transparent", color: pal.card, size: 11 }
    );

    const nm = Math.round(curH * 180);
    drawMeter(pg, rx + 16, ly + 86, rw - 32, 14, curH, collapsed ? pal.minium : pal.verdigris, pg.L("Brush Height", "Altura del Cepillo"), `${nm} nm`);
    const osmPush = collapsed
      ? clamp(Math.round(52 - (loadKpa - 58) * 0.65), 18, 52)
      : clamp(Math.round(Math.max(loadKpa + 6, 58)), 58, 62);
    drawMeter(pg, rx + 16, ly + 138, rw - 32, 12, osmPush / 100, pal.sienna, pg.L("Internal Salt Push", "Presión Salina"), `${osmPush} kPa`, true);
    drawMeter(pg, rx + 16, ly + 190, rw - 32, 12, loadKpa / 100, pal.minium, pg.L("External Load", "Carga Externa"), `${loadKpa} kPa`, true);

    pg.text(pg.L("Collapse threshold:", "Umbral de colapso:"), rx + 16, ly + 250, { size: 11, color: pal.slate });
    pg.text("58 kPa", rx + rw - 16, ly + 250, { size: 12, align: "right", font: "mono", color: pal.ink });
    pg.text(pg.L("Water state:", "Estado del agua:"), rx + 16, ly + 276, { size: 11, color: pal.slate });
    pg.text(collapsed ? pg.L("Squeezed out", "Expulsada") : pg.L("Hydrated gel", "Hidratada"), rx + rw - 16, ly + 276, { size: 11, align: "right", color: collapsed ? pal.minium : pal.verdigris });
  });
}

// =========================================================================
// P.05: Quantum Tunneling Cannon (Classical Marble vs Wavepacket)
// =========================================================================
function p05(pg) {
  let thicknessMode = "medium";
  let tFlight = 0.0;
  let firing = true;
  const syncInsight = createInsightSync(pg);

  const barrierSpecs = {
    thin: { widthPx: 22, L: 0.7, en: "Thin", es: "Delgada" },
    medium: { widthPx: 48, L: 1.4, en: "Medium", es: "Media" },
    thick: { widthPx: 86, L: 2.2, en: "Thick", es: "Gruesa" },
  };

  function transmissionProb() {
    const L = barrierSpecs[thicknessMode].L;
    const kappa = 1.45;
    const eOverV = 0.62;
    const pre = 1 / (4 * eOverV * (1 - eOverV));
    const sh = Math.sinh(kappa * L);
    return 1 / (1 + pre * sh * sh);
  }

  function updateInsight() {
    const T = transmissionProb();
    const spec = barrierSpecs[thicknessMode];
    const pct = T >= 0.05 ? `${(T * 100).toFixed(1)}%` : `${(T * 100).toFixed(2)}%`;
    syncInsight(
      `${spec.en} barrier: classical marble bounces 100% back, while the quantum wave decays inside and transmits ${pct} out the far side.`,
      `Barrera ${spec.es.toLowerCase()}: la canica clásica rebota al 100%, mientras la onda cuántica decae dentro y transmite ${pct} al otro lado.`
    );
  }

  function fire() {
    if (pg.reducedMotion()) {
      tFlight = 0.88;
      firing = false;
    } else {
      tFlight = 0.0;
      firing = true;
    }
    updateInsight();
  }

  pg.addToggleGroup({
    options: [
      { id: "thin", labelEn: "Thin Barrier", labelEs: "Barrera Delgada" },
      { id: "medium", labelEn: "Medium Barrier", labelEs: "Barrera Media" },
      { id: "thick", labelEn: "Thick Barrier", labelEs: "Barrera Gruesa" },
    ],
    value: thicknessMode,
    onChange: (v) => {
      thicknessMode = v;
      fire();
    },
  });

  pg.addButton({
    labelEn: "Fire Wavepacket",
    labelEs: "Disparar Onda",
    accent: true,
    onClick: fire,
  });

  if (pg.reducedMotion()) tFlight = 0.88;
  updateInsight();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    if (dt > 0 && firing) {
      tFlight += dt * 0.42;
      if (tFlight > 1.35) tFlight = 0.0;
    }

    pg.clear();
    const c2d = pg.c2d;
    const bx = 390;
    const bw = barrierSpecs[thicknessMode].widthPx;
    const bLeft = bx - bw / 2;
    const bRight = bx + bw / 2;
    const T = transmissionProb();
    const ampT = Math.sqrt(T);
    const ampR = Math.sqrt(1 - T);

    // Top lane: Classical Marble
    pg.roundRect(28, 36, 704, 152, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("CLASSICAL MARBLE · E < V₀ (0% TRANSMITTED)", "CANICA CLÁSICA · E < V₀ (0% TRANSMITIDO)"), 46, 58, { size: 11, color: pal.slate });
    const topMidY = 122;
    pg.line(86, topMidY + 26, 708, topMidY + 26, pal.ruleStrong, 1.5);
    pg.roundRect(bLeft, 68, bw, 80, 4, pal.deep, pal.minium, 1.8);
    pg.roundRect(42, topMidY - 12, 44, 24, 5, pal.graphite, pal.ink, 1.4);

    const hitT = 0.45;
    const startX = 96;
    const impactX = bLeft - 11;
    const ballX = tFlight <= hitT ? lerp(startX, impactX, tFlight / hitT) : lerp(impactX, startX, clamp((tFlight - hitT) / 0.55, 0, 1));
    pg.circle(ballX, topMidY + 14, 11, pal.sienna, pal.card, 2);
    pg.arrow(
      ballX + (tFlight <= hitT ? 14 : -14),
      topMidY - 8,
      ballX + (tFlight <= hitT ? 36 : -36),
      topMidY - 8,
      tFlight <= hitT ? pal.sienna : pal.minium,
      2,
      7
    );
    if (Math.abs(tFlight - hitT) < 0.06) {
      pg.circle(bLeft, topMidY + 14, 16, null, pal.minium, 2);
    }
    pg.text(pg.L("100% Bounce", "100% Rebote"), 235, 86, { align: "center", size: 11, color: pal.minium });
    pg.text(pg.L("0% Past Wall", "0% Cruza el Muro"), 560, 108, { align: "center", size: 11, color: pal.slate });

    // Bottom lane: Quantum Wavepacket
    pg.roundRect(28, 204, 704, 166, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(
      pg.L("QUANTUM WAVEPACKET · EXPONENTIAL BARRIER DECAY", "PAQUETE DE ONDA CUÁNTICO · DECAIMIENTO EXPONENCIAL"),
      46,
      226,
      { size: 11, color: pal.prussian }
    );
    const midWaveY = 292;
    pg.line(86, midWaveY, 708, midWaveY, pal.rule, 1.2, [4, 4]);
    drawWithAlpha(c2d, 0.25, () => {
      c2d.fillStyle = pal.minium;
      c2d.fillRect(bLeft, 240, bw, 104);
    });
    pg.roundRect(bLeft, 240, bw, 104, 4, null, pal.minium, 1.6);
    pg.roundRect(42, midWaveY - 12, 44, 24, 5, pal.prussian, pal.card, 1.4);

    const packetCenterInc = lerp(100, bLeft + 18, Math.min(1, tFlight / 0.45));
    const afterHit = Math.max(0, tFlight - 0.45);
    const packetCenterRef = bLeft - afterHit * 490;
    const packetCenterTra = bRight + afterHit * 490;
    const sigma = 28;
    const kWave = 0.34;
    const omegaWave = 24;

    const ptsEnv = [];
    const ptsRe = [];
    for (let x = 88; x <= 706; x += 3) {
      let env = 0;
      let re = 0;
      if (x < bLeft) {
        if (tFlight < 0.56) {
          const wInc = Math.exp(-((x - packetCenterInc) ** 2) / (2 * sigma * sigma)) * clamp(1 - (tFlight - 0.44) * 8, 0, 1);
          env += wInc;
          re += wInc * Math.cos(kWave * x - omegaWave * tFlight);
        }
        if (afterHit > 0) {
          const wRef = ampR * Math.exp(-((x - packetCenterRef) ** 2) / (2 * sigma * sigma)) * clamp(afterHit * 9, 0, 1);
          env += wRef;
          re += wRef * Math.cos(-kWave * x - omegaWave * tFlight);
        }
      } else if (x <= bRight) {
        const strike = Math.exp(-((tFlight - 0.5) ** 2) / (2 * 0.14 * 0.14));
        const depth = (x - bLeft) / bw;
        const decay = Math.exp(-depth * barrierSpecs[thicknessMode].L * 1.45);
        env = strike * decay * 0.85;
        re = env * Math.cos(omegaWave * tFlight * 0.6);
      } else if (afterHit > 0.02) {
        const wTra = ampT * Math.exp(-((x - packetCenterTra) ** 2) / (2 * sigma * sigma)) * clamp((afterHit - 0.02) * 9, 0, 1);
        env = wTra;
        re = wTra * Math.cos(kWave * x - omegaWave * tFlight);
      }
      ptsEnv.push({ x, env });
      ptsRe.push({ x, re });
    }

    // Symmetric probability envelope |psi|
    c2d.save();
    c2d.beginPath();
    ptsEnv.forEach((p, idx) => {
      const py = midWaveY - p.env * 42;
      if (idx === 0) c2d.moveTo(p.x, py);
      else c2d.lineTo(p.x, py);
    });
    for (let i = ptsEnv.length - 1; i >= 0; i--) {
      c2d.lineTo(ptsEnv[i].x, midWaveY + ptsEnv[i].env * 42);
    }
    c2d.closePath();
    c2d.fillStyle = pal.prussian;
    c2d.globalAlpha = pal.dark ? 0.28 : 0.18;
    c2d.fill();
    c2d.restore();

    // Real wavefunction oscillation Re(psi)
    c2d.save();
    c2d.beginPath();
    ptsRe.forEach((p, idx) => {
      const py = midWaveY - p.re * 40;
      if (idx === 0) c2d.moveTo(p.x, py);
      else c2d.lineTo(p.x, py);
    });
    c2d.strokeStyle = pal.verdigris;
    c2d.lineWidth = 2.2;
    c2d.stroke();
    c2d.restore();

    const pctStr = T >= 0.05 ? `${(T * 100).toFixed(1)}%` : `${(T * 100).toFixed(2)}%`;
    pg.pill(
      pg.L(`Tunneling: ${pctStr}`, `Efecto Túnel: ${pctStr}`),
      595,
      258,
      { align: "center", fill: pal.verdigris, stroke: "transparent", color: pal.card, size: 11 }
    );
  });
}

// =========================================================================
// P.06: Polymer Reptation Snake Race (6-Bead vs 24-Bead)
// =========================================================================
function p06(pg) {
  let racing = false;
  let elapsedRace = 0;
  let sShort = 135;
  let sLong = 340;
  let shortTime = null;
  let longTime = null;
  const syncInsight = createInsightSync(pg);

  function buildTrack(yCenter) {
    const posts = [];
    const cols = 8;
    for (let c = 0; c < cols; c++) {
      const px = 118 + c * 68;
      const offset = c % 2 === 0 ? -24 : 24;
      posts.push({ x: px, y: yCenter + offset });
      posts.push({ x: px, y: yCenter + offset + (c % 2 === 0 ? 52 : -52) });
    }
    const pts = [];
    for (let i = 0; i <= 180; i++) {
      const u = i / 180;
      const x = 64 + u * 612;
      const wave = Math.sin(u * Math.PI * 8) * 18;
      pts.push({ x, y: yCenter + wave });
    }
    const arc = [0];
    for (let i = 1; i < pts.length; i++) {
      arc.push(arc[i - 1] + Math.hypot(pts[i].x - pts[i - 1].x, pts[i].y - pts[i - 1].y));
    }
    return { yCenter, posts, pts, arc, totalLen: arc[arc.length - 1] };
  }

  const topTrack = buildTrack(112);
  const botTrack = buildTrack(256);
  const exitArc = topTrack.totalLen * 0.84;

  function sampleTrack(track, sTarget) {
    if (sTarget > track.totalLen) {
      const last = track.pts[track.pts.length - 1];
      return { x: Math.min(722, last.x + (sTarget - track.totalLen)), y: track.yCenter };
    }
    const s = Math.max(0, sTarget);
    const arc = track.arc;
    let lo = 0;
    let hi = arc.length - 1;
    while (lo + 1 < hi) {
      const mid = (lo + hi) >> 1;
      if (arc[mid] <= s) lo = mid;
      else hi = mid;
    }
    const span = arc[hi] - arc[lo] || 1;
    const f = (s - arc[lo]) / span;
    return {
      x: lerp(track.pts[lo].x, track.pts[hi].x, f),
      y: lerp(track.pts[lo].y, track.pts[hi].y, f),
    };
  }

  function resetRace() {
    racing = false;
    elapsedRace = 0;
    sShort = 135;
    sLong = 340;
    shortTime = null;
    longTime = null;
    updateInsight();
  }

  function stepRace(dt) {
    elapsedRace += dt;
    const wiggleS = Math.sin(elapsedRace * 11) * 16 * dt;
    const wiggleL = Math.sin(elapsedRace * 5.5) * 6 * dt;
    if (shortTime === null) {
      sShort += 165 * dt + wiggleS;
      if (sShort - 65 >= exitArc) shortTime = elapsedRace;
    } else {
      sShort = Math.min(topTrack.totalLen + 110, sShort + 140 * dt);
    }
    if (longTime === null) {
      sLong += 10.3 * dt + wiggleL;
      if (sLong - 260 >= exitArc) longTime = elapsedRace;
    } else {
      sLong = Math.min(botTrack.totalLen + 280, sLong + 10.3 * dt);
    }
  }

  function updateInsight() {
    if (elapsedRace === 0) {
      syncInsight(
        "Compare a 6-bead polymer vs. a 24-bead polymer (4× longer) slithering through identical obstacles — press Start Race!",
        "Compara una cadena de 6 eslabones contra una de 24 (4× más larga) serpenteando entre postes fijos — ¡pulsa Iniciar Carrera!"
      );
    } else if (shortTime !== null && longTime === null) {
      const longPct = Math.round(clamp((sLong - 340) / (exitArc + 260 - 340), 0, 1) * 100);
      syncInsight(
        `6-bead chain escaped in ${shortTime.toFixed(1)}s! Meanwhile the 4× longer 24-bead chain is only ${longPct}% out (~16× slower reptation).`,
        `¡La cadena de 6 eslabones escapó en ${shortTime.toFixed(1)} s! La de 24 (4× más larga) apenas lleva ${longPct}% del escape (~16× más lenta).`
      );
    } else if (longTime !== null) {
      syncInsight(
        `Both escaped! Short: ${shortTime.toFixed(1)}s vs. Long: ${longTime.toFixed(1)}s — 4× the length, ~16× the time to cross the same maze. To leave its own, longer tube, the rule gives 64×.`,
        `¡Ambas escaparon! Corta: ${shortTime.toFixed(1)} s vs. Larga: ${longTime.toFixed(1)} s — 4 veces más larga, ~16 veces más tiempo en el mismo laberinto. Para salir de su propio tubo, que es más largo, la regla da 64 veces.`
      );
    } else {
      syncInsight(
        `Slithering through confined tubes (${elapsedRace.toFixed(1)}s): watch how quickly the short chain unwinds out the right gate.`,
        `Deslizándose por sus tubos (${elapsedRace.toFixed(1)} s): mira qué rápido sale la cadena corta por la compuerta derecha.`
      );
    }
  }

  pg.addButton({
    labelEn: "Start Race",
    labelEs: "Iniciar Carrera",
    accent: true,
    onClick: () => {
      resetRace();
      if (pg.reducedMotion()) {
        for (let i = 0; i < 85; i++) stepRace(0.04);
        updateInsight();
      } else {
        racing = true;
      }
    },
  });

  pg.addButton({
    labelEn: "Reset",
    labelEs: "Reiniciar",
    onClick: resetRace,
  });

  resetRace();

  pg.startLoop((dt) => {
    const pal = pg.pal;
    if (dt > 0 && racing) {
      stepRace(dt);
      updateInsight();
    }
    pg.clear();
    const c2d = pg.c2d;

    const drawSnakeLane = (track, headS, nBeads, spacing, color, yBox, label, doneTime) => {
      pg.roundRect(28, yBox, 704, 130, 12, pal.card, pal.ruleStrong, 1.5);
      pg.text(label, 46, yBox + 22, { size: 11, color });

      const exitPt = sampleTrack(track, exitArc);
      pg.line(exitPt.x, yBox + 28, exitPt.x, yBox + 122, pal.verdigris, 2, [5, 4]);
      pg.text(pg.L("EXIT", "SALIDA"), exitPt.x + 6, yBox + 40, { size: 10, color: pal.verdigris });

      track.posts.forEach((p) => {
        pg.circle(p.x, p.y, 6, pal.deep, pal.ruleStrong, 1.4);
      });

      const tailS = headS - (nBeads - 1) * spacing;
      const beads = [];
      for (let k = 0; k < nBeads; k++) {
        beads.push(sampleTrack(track, tailS + k * spacing));
      }

      c2d.save();
      c2d.beginPath();
      beads.forEach((pt, k) => (k === 0 ? c2d.moveTo(pt.x, pt.y) : c2d.lineTo(pt.x, pt.y)));
      c2d.strokeStyle = color;
      c2d.lineWidth = 20;
      c2d.lineCap = "round";
      c2d.lineJoin = "round";
      c2d.globalAlpha = pal.dark ? 0.2 : 0.14;
      c2d.stroke();
      c2d.restore();

      c2d.save();
      c2d.beginPath();
      beads.forEach((pt, k) => (k === 0 ? c2d.moveTo(pt.x, pt.y) : c2d.lineTo(pt.x, pt.y)));
      c2d.strokeStyle = color;
      c2d.lineWidth = 3;
      c2d.stroke();
      c2d.restore();

      beads.forEach((b, k) => {
        pg.circle(b.x, b.y, k === beads.length - 1 ? 6.5 : 4.5, color, pal.card, 1.2);
      });

      if (doneTime !== null) {
        pg.pill(pg.L(`Escaped ${doneTime.toFixed(1)}s`, `Escapó ${doneTime.toFixed(1)}s`), 645, yBox + 22, {
          align: "center",
          fill: pal.verdigris,
          stroke: "transparent",
          color: pal.card,
          size: 10,
        });
      }
    };

    drawSnakeLane(topTrack, sShort, 6, 13, pal.verdigris, 34, pg.L("SHORT CHAIN · 6 BEADS (1× LENGTH)", "CADENA CORTA · 6 ESLABONES (1× LARGO)"), shortTime);
    drawSnakeLane(botTrack, sLong, 24, 11.2, pal.minium, 178, pg.L("LONG CHAIN · 24 BEADS (4× LENGTH → ~16× SLOWER)", "CADENA LARGA · 24 ESLABONES (4× LARGO → ~16× MÁS LENTA)"), longTime);

    const pShort = clamp((sShort - 135) / (exitArc + 65 - 135), 0, 1);
    const pLong = clamp((sLong - 340) / (exitArc + 260 - 340), 0, 1);
    drawMeter(pg, 34, 356, 326, 12, pShort, pal.verdigris, pg.L("Short Progress", "Avance Corta"), `${Math.round(pShort * 100)}%`, true);
    drawMeter(pg, 398, 356, 326, 12, pLong, pal.minium, pg.L("Long Progress", "Avance Larga"), `${Math.round(pLong * 100)}%`, true);
  });
}

// =========================================================================
// P.07: Interactive Formula 1 Ground-Effect Wind Tunnel
// =========================================================================
function p07(pg) {
  let rideMm = 44;
  let wingMode = "z";
  let draggingCar = false;
  let bouncePhase = 0;
  const syncInsight = createInsightSync(pg);

  function calcAero() {
    const critMm = 19; // same stall line as the essay's model, in both wing modes
    const stalling = rideMm < critMm;
    const hEff = Math.max(14, rideMm);
    const throatSpeed = 1 + (42 / hEff) * (wingMode === "z" ? 0.62 : 0.48);
    const wingDownforce = wingMode === "z" ? 7.8 : 3.6;
    const floorDownforce = stalling ? 10.5 * (rideMm / critMm) : 14.5 * (30 / Math.max(24, hEff)) * (hEff < 24 ? 1 - 0.02 * (24 - hEff) : 1); // peaks at 24 mm
    const totalKn = clamp(wingDownforce + floorDownforce, 4, 28);
    return { critMm, stalling, throatSpeed, totalKn };
  }

  function updateInsight() {
    const a = calcAero();
    if (a.stalling) {
      syncInsight(
        `Ride height ${rideMm} mm chokes the underfloor tunnel! Suction collapses and rebounds in violent porpoising bounces.`,
        `¡A ${rideMm} mm se ahoga el túnel del piso! La succión colapsa y rebota provocando porpoising violento.`
      );
    } else if (wingMode === "z") {
      syncInsight(
        `Corner Mode at ${rideMm} mm: closed rear flaps + fast Venturi floor suction (${a.throatSpeed.toFixed(2)}× airspeed) build ${a.totalKn.toFixed(1)} kN of downforce.`,
        `Corner Mode (curva) a ${rideMm} mm: alerón cerrado y Venturi rápido (${a.throatSpeed.toFixed(2)}× flujo) generan ${a.totalKn.toFixed(1)} kN de carga.`
      );
    } else {
      syncInsight(
        `Straight Mode at ${rideMm} mm: active wing flattens to shed drag while underfloor Venturi maintains ${a.totalKn.toFixed(1)} kN grip.`,
        `Straight Mode (recta) a ${rideMm} mm: el alerón se aplana para bajar resistencia mientras el piso mantiene ${a.totalKn.toFixed(1)} kN de agarre.`
      );
    }
  }

  const heightSlider = pg.addRange({
    labelEn: "Ride Height",
    labelEs: "Altura al Piso",
    min: 12,
    max: 85,
    step: 1,
    value: rideMm,
    formatValue: (v) => `${v.toFixed(0)} mm`,
    onInput: (v) => {
      rideMm = v;
      updateInsight();
    },
  });

  pg.addToggleGroup({
    options: [
      { id: "z", labelEn: "Corner Mode", labelEs: "Corner Mode (curva)" },
      { id: "x", labelEn: "Straight Mode", labelEs: "Straight Mode (recta)" },
    ],
    value: wingMode,
    onChange: (v) => {
      wingMode = v;
      updateInsight();
    },
  });

  const tarmacY = 318;
  const mmToPx = (mm) => mm * 0.85;

  function setRideFromY(py) {
    const gapPx = clamp(tarmacY - (py + 22), mmToPx(12), mmToPx(85));
    rideMm = Math.round(gapPx / 0.85);
    heightSlider.setValue(rideMm);
    updateInsight();
  }

  pg.onPointer({
    down: (pt) => {
      if (pt.x >= 90 && pt.x <= 505 && pt.y >= 120 && pt.y <= tarmacY + 10) {
        draggingCar = true;
        setRideFromY(pt.y);
      }
    },
    move: (pt, down) => {
      if (draggingCar && down) setRideFromY(pt.y);
    },
    up: () => {
      draggingCar = false;
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowUp") { rideMm = clamp(rideMm + 3, 12, 85); heightSlider.setValue(rideMm); updateInsight(); return true; }
    if (ev.key === "ArrowDown") { rideMm = clamp(rideMm - 3, 12, 85); heightSlider.setValue(rideMm); updateInsight(); return true; }
    return false;
  });

  updateInsight();

  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    const aero = calcAero();
    if (dt > 0 && aero.stalling) {
      bouncePhase += dt * 19;
    }
    const bouncePx = aero.stalling ? (pg.reducedMotion() ? 6 : Math.sin(bouncePhase) * 11) : 0;

    pg.clear();
    const c2d = pg.c2d;
    const lx = 28;
    const ly = 36;
    const lw = 516;
    const lh = 334;
    pg.roundRect(lx, ly, lw, lh, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("DRAG F1 CAR UP / DOWN IN WIND TUNNEL", "ARRASTRA EL AUTO ARRIBA / ABAJO EN EL TÚNEL"), lx + lw / 2, ly + 22, { align: "center", size: 11, color: pal.slate });

    pg.roundRect(lx + 10, tarmacY, lw - 20, 42, 6, pal.deep, pal.ruleStrong, 1.2);
    const roadTickOffset = pg.reducedMotion() ? 0 : (elapsed * 260) % 46;
    for (let x = lx + 30 - roadTickOffset; x < lx + lw - 24; x += 46) {
      if (x > lx + 14) pg.line(x, tarmacY + 20, x + 20, tarmacY + 20, pal.ruleStrong, 2);
    }

    const floorY = clamp(tarmacY - mmToPx(rideMm) - bouncePx, 175, tarmacY - 6);
    const carLeft = 110;

    const numStreams = 6;
    for (let s = 0; s < numStreams; s++) {
      const baseY = 126 + s * 34;
      const isUnder = s >= 4;
      c2d.save();
      c2d.beginPath();
      for (let px = lx + 18; px <= lx + lw - 18; px += 10) {
        let sy = baseY;
        if (px >= 145 && px <= 465) {
          const u = (px - 145) / 320;
          const bell = Math.sin(u * Math.PI);
          if (isUnder) {
            const targetUnder = lerp(floorY + 3, tarmacY - 3, (s - 3.6) / 2.2);
            sy = lerp(baseY, targetUnder, bell);
          } else {
            const lift = floorY - 38 - (3 - s) * 20;
            sy = lerp(baseY, lift, bell * 0.72);
          }
        }
        if (px === lx + 18) c2d.moveTo(px, sy);
        else c2d.lineTo(px, sy);
      }
      c2d.strokeStyle = isUnder ? (aero.stalling ? pal.minium : pal.verdigris) : pal.prussian;
      c2d.lineWidth = isUnder ? 2.4 : 1.7;
      c2d.setLineDash([16, 10]);
      c2d.lineDashOffset = pg.reducedMotion() ? 0 : -elapsed * (isUnder ? 150 * aero.throatSpeed : 130);
      c2d.stroke();
      c2d.restore();
    }

    c2d.save();
    c2d.beginPath();
    c2d.moveTo(carLeft, floorY - 2);
    c2d.lineTo(carLeft + 52, floorY - 10);
    c2d.lineTo(carLeft + 145, floorY - 34);
    c2d.lineTo(carLeft + 215, floorY - 46);
    c2d.lineTo(carLeft + 300, floorY - 24);
    c2d.lineTo(carLeft + 335, floorY - 18);
    c2d.lineTo(carLeft + 290, floorY - 3);
    c2d.lineTo(carLeft + 135, floorY - 1);
    c2d.closePath();
    c2d.fillStyle = pal.minium;
    c2d.fill();
    c2d.strokeStyle = pal.ink;
    c2d.lineWidth = 1.8;
    c2d.stroke();
    c2d.restore();

    const wingX = carLeft + 318;
    const wingY = floorY - 48;
    pg.line(wingX - 10, floorY - 20, wingX - 2, wingY + 8, pal.ink, 3);
    c2d.save();
    c2d.translate(wingX, wingY);
    c2d.rotate(wingMode === "z" ? -0.45 : -0.05);
    pg.roundRect(-18, -5, 36, 9, 3, pal.ink, pal.card, 1);
    c2d.restore();

    const wheelR = 20;
    const wheelY = tarmacY - wheelR;
    [carLeft + 62, carLeft + 278].forEach((wx) => {
      pg.circle(wx, wheelY, wheelR, pal.graphite, pal.ink, 2);
      pg.circle(wx, wheelY, 9, pal.deep, pal.ruleStrong, 1.2);
    });

    if (aero.stalling) {
      pg.pill(pg.L("PORPOISING STALL!", "¡REBOTE PORPOISING!"), carLeft + 170, floorY - 68, {
        align: "center",
        fill: pal.minium,
        stroke: "transparent",
        color: pal.card,
        size: 11,
      });
    }

    const rx = 558;
    const rw = 176;
    pg.roundRect(rx, ly, rw, lh, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("WIND TUNNEL", "TÚNEL DE VIENTO"), rx + rw / 2, ly + 26, { align: "center", size: 11, color: pal.slate });

    drawMeter(pg, rx + 14, ly + 74, rw - 28, 14, aero.totalKn / 28, aero.stalling ? pal.minium : pal.verdigris, pg.L("Downforce", "Carga Aero."), `${aero.totalKn.toFixed(1)} kN`, true);
    drawMeter(pg, rx + 14, ly + 128, rw - 28, 12, (aero.throatSpeed - 1) / 2.2, pal.prussian, pg.L("Floor Speed", "Velocidad Piso"), `${aero.throatSpeed.toFixed(2)}×`, true);
    drawMeter(pg, rx + 14, ly + 182, rw - 28, 12, rideMm / 85, aero.stalling ? pal.minium : pal.sienna, pg.L("Ride Height", "Altura"), `${rideMm} mm`);

    pg.pill(
      wingMode === "z" ? pg.L("CORNER MODE", "CORNER MODE") : pg.L("STRAIGHT MODE", "STRAIGHT MODE"),
      rx + rw / 2,
      ly + 242,
      { align: "center", fill: pal.deep, stroke: pal.ruleStrong, color: pal.ink, size: 11 }
    );
    pg.text(pg.L(`Stall < ${aero.critMm} mm`, `Pérdida < ${aero.critMm} mm`), rx + rw / 2, ly + 280, { align: "center", size: 11, font: "mono", color: aero.stalling ? pal.minium : pal.slate });
  });
}

// =========================================================================
// P.08: Thin-Film Soap-Bubble & Automotive Paint Optics
// =========================================================================
function p08(pg) {
  let thicknessNm = 290;
  let eyeDeg = 18;
  let draggingEye = false;
  const nFilm = 1.38;
  const syncInsight = createInsightSync(pg);

  function computeOptics() {
    const rad = (eyeDeg * Math.PI) / 180;
    const sinT = Math.sin(rad);
    const nCos = Math.sqrt(nFilm * nFilm - sinT * sinT);
    const opd = 2 * thicknessNm * nCos;

    let rSum = 0;
    let gSum = 0;
    let bSum = 0;
    let rNorm = 0;
    let gNorm = 0;
    let bNorm = 0;
    for (let lam = 400; lam <= 700; lam += 12) {
      const refl = Math.sin((Math.PI * opd) / lam) ** 2;
      const wr = Math.exp(-(((lam - 610) / 48) ** 2)) + 0.16 * Math.exp(-(((lam - 445) / 24) ** 2));
      const wg = Math.exp(-(((lam - 540) / 44) ** 2));
      const wb = Math.exp(-(((lam - 455) / 38) ** 2));
      rSum += refl * wr;
      gSum += refl * wg;
      bSum += refl * wb;
      rNorm += wr;
      gNorm += wg;
      bNorm += wb;
    }
    const r = Math.round(clamp((rSum / rNorm) * 275, 0, 255));
    const g = Math.round(clamp((gSum / gNorm) * 275, 0, 255));
    const b = Math.round(clamp((bSum / bNorm) * 275, 0, 255));

    const reflOf = (lam) => Math.sin((Math.PI * opd) / lam) ** 2;
    return {
      opd,
      colorCss: `rgb(${r}, ${g}, ${b})`,
      redI: reflOf(650),
      greenI: reflOf(530),
      blueI: reflOf(450),
    };
  }

  function updateInsight() {
    const opt = computeOptics();
    const isRed = opt.redI >= opt.greenI && opt.redI >= opt.blueI;
    const isGreen = !isRed && opt.greenI >= opt.blueI;
    const domEn = isRed ? "Red reinforces" : isGreen ? "Green reinforces" : "Blue-violet reinforces";
    const domEs = isRed ? "Se refuerza el rojo" : isGreen ? "Se refuerza el verde" : "Se refuerza el azul-violeta";
    syncInsight(
      `Thickness ${thicknessNm} nm at θ_i = ${eyeDeg}° → path difference 2d√(n² − sin²θ_i) = ${opt.opd.toFixed(0)} nm (${domEn}).`,
      `Espesor ${thicknessNm} nm a θ_i = ${eyeDeg}° → diferencia de camino 2d√(n² − sin²θ_i) = ${opt.opd.toFixed(0)} nm (${domEs}).`
    );
  }

  pg.addRange({
    labelEn: "Film Thickness",
    labelEs: "Espesor",
    min: 120,
    max: 720,
    step: 5,
    value: thicknessNm,
    formatValue: (v) => `${v.toFixed(0)} nm`,
    onInput: (v) => {
      thicknessNm = v;
      updateInsight();
    },
  });

  const angSlider = pg.addRange({
    labelEn: "Eye Angle",
    labelEs: "Ángulo de Vista",
    min: 0,
    max: 65,
    step: 1,
    value: eyeDeg,
    formatValue: (v) => `${v.toFixed(0)}°`,
    onInput: (v) => {
      eyeDeg = v;
      updateInsight();
    },
  });

  const pivotX = 250;
  const topSurfaceY = 148;

  function updateAngleFromPt(pt) {
    const dx = Math.max(0, pt.x - pivotX);
    const dy = Math.max(15, topSurfaceY - pt.y);
    const deg = clamp(Math.round((Math.atan2(dx, dy) * 180) / Math.PI), 0, 65);
    eyeDeg = deg;
    angSlider.setValue(deg);
    updateInsight();
  }

  pg.onPointer({
    down: (pt) => {
      if (pt.x >= 220 && pt.x <= 470 && pt.y >= 38 && pt.y <= 170) {
        draggingEye = true;
        updateAngleFromPt(pt);
      }
    },
    move: (pt, down) => {
      if (draggingEye && down) updateAngleFromPt(pt);
    },
    up: () => {
      draggingEye = false;
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") { eyeDeg = clamp(eyeDeg - 3, 0, 65); angSlider.setValue(eyeDeg); updateInsight(); return true; }
    if (ev.key === "ArrowRight") { eyeDeg = clamp(eyeDeg + 3, 0, 65); angSlider.setValue(eyeDeg); updateInsight(); return true; }
    return false;
  });

  updateInsight();

  pg.startLoop((_dt, elapsed) => {
    const pal = pg.pal;
    const opt = computeOptics();
    pg.clear();
    const c2d = pg.c2d;

    pg.roundRect(28, 34, 466, 206, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("DRAG THE VIEWING EYE TO TILT ANGLE", "ARRASTRA EL OJO PARA INCLINAR EL ÁNGULO"), 260, 54, { align: "center", size: 11, color: pal.slate });

    const filmPx = 14 + ((thicknessNm - 120) / 600) * 42;
    const botSurfaceY = topSurfaceY + filmPx;

    c2d.save();
    c2d.fillStyle = opt.colorCss;
    c2d.globalAlpha = 0.42;
    c2d.fillRect(48, topSurfaceY, 426, filmPx);
    c2d.restore();
    pg.line(48, topSurfaceY, 474, topSurfaceY, pal.ink, 1.8);
    pg.line(48, botSurfaceY, 474, botSurfaceY, pal.ink, 1.8);
    pg.text(`d = ${thicknessNm} nm  (n = ${nFilm})`, 56, botSurfaceY + 16, { size: 10, font: "mono", color: pal.slate });

    const rad = (eyeDeg * Math.PI) / 180;
    const sinR = Math.sin(rad) / nFilm;
    const thetaT = Math.asin(sinR);
    const incLen = 96;
    const inX = pivotX - Math.sin(rad) * incLen;
    const inY = topSurfaceY - Math.cos(rad) * incLen;
    const bounceX = pivotX + Math.tan(thetaT) * filmPx;
    const emergeX = bounceX + Math.tan(thetaT) * filmPx;
    const eyeDist = 96;
    const eyeX = emergeX + Math.sin(rad) * eyeDist;
    const eyeY = topSurfaceY - Math.cos(rad) * eyeDist;

    pg.line(pivotX, topSurfaceY - 82, pivotX, topSurfaceY + 8, pal.ruleStrong, 1, [4, 3]);
    pg.arrow(inX, inY, pivotX, topSurfaceY, pal.sienna, 2.2, 8);
    pg.arrow(pivotX, topSurfaceY, pivotX + Math.sin(rad) * eyeDist, topSurfaceY - Math.cos(rad) * eyeDist, pal.prussian, 2, 7);
    pg.line(pivotX, topSurfaceY, bounceX, botSurfaceY, pal.verdigris, 2);
    pg.line(bounceX, botSurfaceY, emergeX, topSurfaceY, pal.verdigris, 2);
    pg.arrow(emergeX, topSurfaceY, eyeX, eyeY, pal.verdigris, 2, 7);

    pg.circle(eyeX, eyeY, 13, pal.card, pal.ink, 2);
    pg.circle(eyeX, eyeY, 5.5, pal.prussian, null);
    pg.text(`${eyeDeg}°`, eyeX + 16, eyeY + 4, { size: 11, font: "mono", color: pal.ink });

    pg.roundRect(28, 250, 466, 122, 12, pal.card, pal.ruleStrong, 1.5);
    const bands = [
      { name: pg.L("Red (650 nm)", "Rojo (650 nm)"), y: 274, lam: 650, inten: opt.redI, color: "rgb(214,62,48)" },
      { name: pg.L("Green (530 nm)", "Verde (530 nm)"), y: 312, lam: 530, inten: opt.greenI, color: "rgb(36,148,96)" },
      { name: pg.L("Blue (450 nm)", "Azul (450 nm)"), y: 350, lam: 450, inten: opt.blueI, color: "rgb(48,112,214)" },
    ];
    const phaseShiftBase = 2 * Math.PI * opt.opd;
    const tShift = pg.reducedMotion() ? 0 : elapsed * 4.2;

    bands.forEach((b) => {
      pg.text(b.name, 42, b.y + 4, { size: 10, color: pal.slate });
      const deltaPhi = phaseShiftBase / b.lam + Math.PI;
      const k = (2 * Math.PI * 3.4) / (b.lam / 450);
      c2d.save();
      c2d.beginPath();
      for (let x = 148; x <= 386; x += 3) {
        const u = (x - 148) / 238;
        const w1 = Math.sin(k * u * 6 - tShift);
        const w2 = Math.sin(k * u * 6 - tShift + deltaPhi);
        const py = b.y + (w1 + w2) * 5.2;
        if (x === 148) c2d.moveTo(x, py);
        else c2d.lineTo(x, py);
      }
      c2d.strokeStyle = b.color;
      c2d.lineWidth = 2.4;
      c2d.stroke();
      c2d.restore();

      drawMeter(pg, 400, b.y - 5, 78, 10, b.inten, b.color, "", `${Math.round(b.inten * 100)}%`);
    });

    const rx = 510;
    const rw = 222;
    pg.roundRect(rx, 34, rw, 338, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("REFLECTED COLOR", "COLOR REFLEJADO"), rx + rw / 2, 58, { align: "center", size: 11, color: pal.slate });

    const bx = rx + rw / 2;
    const by = 148;
    const grad = c2d.createRadialGradient(bx - 20, by - 22, 8, bx, by, 68);
    grad.addColorStop(0, "rgba(255,255,255,0.85)");
    grad.addColorStop(0.35, opt.colorCss);
    grad.addColorStop(1, pal.deep);
    c2d.save();
    c2d.beginPath();
    c2d.arc(bx, by, 66, 0, Math.PI * 2);
    c2d.fillStyle = grad;
    c2d.fill();
    c2d.strokeStyle = pal.ruleStrong;
    c2d.lineWidth = 2;
    c2d.stroke();
    c2d.restore();

    pg.roundRect(rx + 26, 232, rw - 52, 42, 8, opt.colorCss, pal.ruleStrong, 1.5);
    pg.text(pg.L("Paint Chip Match", "Muestra de Color"), bx, 292, { align: "center", size: 10, color: pal.slate });

    pg.line(rx + 20, 306, rx + rw - 20, 306, pal.rule, 1);
    pg.text("2 n d cos(θₜ) =", rx + 22, 330, { size: 11, font: "mono", color: pal.slate });
    pg.text(`${opt.opd.toFixed(0)} nm`, rx + rw - 22, 330, { size: 13, align: "right", font: "mono", color: pal.ink });
    pg.text(pg.L("Tilt eye → blue shift", "Inclinar → corrimiento azul"), bx, 355, { align: "center", size: 10, color: pal.verdigris });
  });
}

// =========================================================================
// P.09: Electrified 49.3° Taylor Cone & Electrospray
// =========================================================================
function p09(pg) {
  let kv = 3.2;
  const vCrit = 5.4;
  const droplets = [];
  let emitAccum = 0;
  const syncInsight = createInsightSync(pg);

  const tipX = 250;
  const nozY = 102;
  const nozHalfW = 42;
  const coneHalfW = 38;
  const halfAngleRad = (49.3 * Math.PI) / 180;
  const coneHeight = coneHalfW / Math.tan(halfAngleRad); // ~32.7 px at 49.3 deg
  const apexY = 205;
  const coneBaseY = apexY - coneHeight;
  const jetTipY = apexY + 20;

  function updateInsight() {
    if (kv < 2.2) {
      syncInsight(
        `Low voltage (${kv.toFixed(1)} kV): surface tension easily holds a smooth rounded droplet at the nozzle.`,
        `Bajo voltaje (${kv.toFixed(1)} kV): la tensión superficial sostiene sin esfuerzo una gota redondeada en la boquilla.`
      );
    } else if (kv < vCrit) {
      syncInsight(
        `Electric attraction (${kv.toFixed(1)} kV) stretches the meniscus downward — raise past ${vCrit.toFixed(1)} kV to snap into the 49.3° Taylor cone.`,
        `La fuerza eléctrica (${kv.toFixed(1)} kV) estira el menisco hacia abajo — supera ${vCrit.toFixed(1)} kV para formar el cono de Taylor de 49.3°.`
      );
    } else {
      syncInsight(
        `Above ${vCrit.toFixed(1)} kV (${kv.toFixed(1)} kV): electrostatic pull balances capillary tension at exact 49.3° half-angle, spraying uniform droplets!`,
        `Sobre ${vCrit.toFixed(1)} kV (${kv.toFixed(1)} kV): el empuje eléctrico iguala la tensión superficial a exactos 49.3° y pulveriza gotas uniformes.`
      );
    }
  }

  function seedStaticDroplets() {
    droplets.length = 0;
    for (let i = 0; i < 12; i++) {
      const f = i / 11;
      const spread = (i % 2 === 0 ? 1 : -1) * Math.pow(f, 1.3) * 14 * ((i % 3) * 0.4 + 0.3);
      droplets.push({ x: tipX + spread, y: lerp(jetTipY, 344, f), vy: 210, vx: spread * 0.6, r: 3.1 });
    }
  }

  const kvSlider = pg.addRange({
    labelEn: "Voltage",
    labelEs: "Voltaje",
    min: 0.0,
    max: 10.0,
    step: 0.1,
    value: kv,
    formatValue: (v) => `${v.toFixed(1)} kV`,
    onInput: (v) => {
      kv = v;
      if (pg.reducedMotion() && kv >= vCrit) seedStaticDroplets();
      updateInsight();
    },
  });

  pg.addButton({
    labelEn: "Snap to 49.3° (6.4 kV)",
    labelEs: "Cono 49.3° (6.4 kV)",
    accent: true,
    onClick: () => {
      kv = 6.4;
      kvSlider.setValue(kv);
      if (pg.reducedMotion()) seedStaticDroplets();
      updateInsight();
    },
  });

  if (pg.reducedMotion() && kv >= vCrit) seedStaticDroplets();
  updateInsight();

  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    const isCone = kv >= vCrit;
    const stretch = isCone ? 1 : clamp(kv / vCrit, 0, 1);

    if (dt > 0) {
      if (isCone) {
        const rate = 24 + (kv - vCrit) * 5;
        emitAccum += dt * rate;
        while (emitAccum >= 1) {
          emitAccum -= 1;
          const jitter = Math.sin(droplets.length * 1.9 + elapsed * 13) * (kv > 8.6 ? 42 : 16);
          droplets.push({
            x: tipX,
            y: jetTipY,
            vx: jitter,
            vy: 185 + (kv - vCrit) * 26,
            r: clamp(3.6 - (kv - vCrit) * 0.25, 2.2, 3.6),
          });
        }
      }
      for (let i = droplets.length - 1; i >= 0; i--) {
        const d = droplets[i];
        d.x += d.vx * dt;
        d.y += d.vy * dt;
        if (d.y > 346) droplets.splice(i, 1);
      }
    }

    pg.clear();
    const c2d = pg.c2d;
    pg.roundRect(28, 36, 444, 334, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("ELECTRIFIED CAPILLARY NOZZLE", "BOQUILLA CAPILAR ELECTRIZADA"), tipX, 58, { align: "center", size: 11, color: pal.slate });

    pg.roundRect(tipX - nozHalfW, 68, nozHalfW * 2, 34, 4, pal.deep, pal.ruleStrong, 1.5);
    pg.text(`${kv.toFixed(1)} kV`, tipX, 90, { align: "center", size: 11, font: "mono", color: pal.ink });

    pg.roundRect(tipX - 130, 346, 260, 12, 4, pal.graphite, pal.ink, 1.2);
    pg.text(pg.L("Grounded Collector (0 V)", "Placa Colectora (0 V)"), tipX, 340, { align: "center", size: 10, color: pal.slate });

    if (kv > 0.5) {
      drawWithAlpha(c2d, clamp(kv / 10, 0.1, 0.45), () => {
        for (const side of [-1, 1]) {
          c2d.save();
          c2d.beginPath();
          c2d.moveTo(tipX + side * 36, nozY + 6);
          c2d.quadraticCurveTo(tipX + side * 125, 220, tipX + side * 95, 345);
          c2d.strokeStyle = pal.sienna;
          c2d.lineWidth = 1.4;
          c2d.setLineDash([5, 5]);
          c2d.stroke();
          c2d.restore();
        }
      });
    }

    c2d.save();
    c2d.beginPath();
    c2d.moveTo(tipX - nozHalfW, nozY);
    if (isCone) {
      c2d.quadraticCurveTo(tipX - nozHalfW, nozY + 34, tipX - coneHalfW, coneBaseY);
      c2d.lineTo(tipX, apexY);
      c2d.lineTo(tipX + coneHalfW, coneBaseY);
      c2d.quadraticCurveTo(tipX + nozHalfW, nozY + 34, tipX + nozHalfW, nozY);
    } else {
      const sag = 48 + stretch * 54 + (pg.reducedMotion() ? 0 : Math.sin(elapsed * 6) * 3 * stretch);
      const pinch = lerp(1.0, 0.52, stretch);
      c2d.bezierCurveTo(
        tipX - nozHalfW * pinch,
        nozY + sag * 0.72,
        tipX - 18 * (1 - stretch * 0.4),
        nozY + sag,
        tipX,
        nozY + sag
      );
      c2d.bezierCurveTo(
        tipX + 18 * (1 - stretch * 0.4),
        nozY + sag,
        tipX + nozHalfW * pinch,
        nozY + sag * 0.72,
        tipX + nozHalfW,
        nozY
      );
    }
    c2d.closePath();
    c2d.fillStyle = isCone ? pal.prussian : pal.verdigris;
    c2d.globalAlpha = pal.dark ? 0.55 : 0.42;
    c2d.fill();
    c2d.globalAlpha = 1;
    c2d.strokeStyle = isCone ? pal.prussian : pal.verdigris;
    c2d.lineWidth = 2.4;
    c2d.stroke();
    c2d.restore();

    if (isCone) {
      pg.line(tipX, apexY - 46, tipX, apexY + 8, pal.ruleStrong, 1.3, [4, 3]);
      c2d.save();
      c2d.beginPath();
      c2d.arc(tipX, apexY, 34, -Math.PI / 2, -Math.PI / 2 + halfAngleRad);
      c2d.strokeStyle = pal.minium;
      c2d.lineWidth = 2.2;
      c2d.stroke();
      c2d.restore();
      pg.pill("49.3°", tipX + 52, apexY - 30, { align: "center", fill: pal.minium, stroke: "transparent", color: pal.card, size: 11 });

      pg.line(tipX, apexY, tipX, jetTipY, pal.prussian, 2.2);
      droplets.forEach((d) => {
        pg.circle(d.x, d.y, d.r, pal.prussian, pal.card, 0.8);
      });
    }

    const rx = 492;
    const rw = 240;
    pg.roundRect(rx, 36, rw, 334, 12, pal.card, pal.ruleStrong, 1.5);
    pg.pill(
      isCone ? pg.L("TAYLOR CONE-JET", "CONO DE TAYLOR") : pg.L("PENDANT MENISCUS", "GOTA COLGANTE"),
      rx + rw / 2,
      68,
      { align: "center", fill: isCone ? pal.prussian : pal.verdigris, stroke: "transparent", color: pal.card, size: 11 }
    );

    const pullRatio = clamp((kv / vCrit) * 0.65, 0, 1);
    drawMeter(pg, rx + 18, 120, rw - 36, 14, pullRatio, pal.sienna, pg.L("Electric Pull", "Fuerza Eléctrica"), `${kv.toFixed(1)} kV`);
    drawMeter(pg, rx + 18, 174, rw - 36, 14, 0.65, pal.verdigris, pg.L("Surface Tension", "Tensión Superficial"), `${vCrit.toFixed(1)} kV`);

    pg.line(rx + 18, 222, rx + rw - 18, 222, pal.rule, 1);
    const angleTxt = isCone ? "49.3° (P₁/₂ = 0)" : `${Math.round(lerp(90, 56, stretch))}°`;
    pg.text(pg.L("Tip Half-Angle:", "Semiángulo:"), rx + 18, 250, { size: 11, color: pal.slate });
    pg.text(angleTxt, rx + rw - 18, 250, { readout: ["Tip half-angle", "Semiángulo de la punta"], size: 12, align: "right", font: "mono", color: isCone ? pal.minium : pal.ink });

    pg.text(pg.L("Spray Output:", "Chorro:"), rx + 18, 282, { size: 11, color: pal.slate });
    pg.text(
      isCone ? pg.L("Monodisperse mist", "Gotas uniformes") : pg.L("Held in drop", "Retenido"),
      rx + rw - 18,
      282,
      { size: 11, align: "right", color: isCone ? pal.prussian : pal.slate }
    );
  });
}

// =========================================================================
// P.10: Topological Photonics Waveguide (Defect Backscatter vs Clean Detour)
// =========================================================================
function p10(pg) {
  let topoMode = "topo";
  let defectX = 390;
  let defectY = 200;
  const defectR = 26;
  const syncInsight = createInsightSync(pg);

  function updateInsight() {
    if (topoMode === "topo") {
      syncInsight(
        "Topological Edge (Chern C = +1): in this ideal model backward reflection is forbidden, so light glides around the boulder.",
        "Borde Topológico (Chern C = +1): en este modelo ideal el rebote hacia atrás está prohibido, así que la luz rodea el obstáculo."
      );
    } else {
      syncInsight(
        "Ordinary Waveguide (C = 0): hitting the defect boulder bounces ~82% of the light backward and chokes transmission.",
        "Guía Ordinaria (C = 0): al chocar con el obstáculo, ~82% de la luz rebota hacia atrás y cae la transmisión."
      );
    }
  }

  pg.addToggleGroup({
    options: [
      { id: "ordinary", labelEn: "Ordinary Waveguide", labelEs: "Guía Ordinaria" },
      { id: "topo", labelEn: "Topological Edge", labelEs: "Borde Topológico" },
    ],
    value: topoMode,
    onChange: (v) => {
      topoMode = v;
      updateInsight();
    },
  });

  pg.addButton({
    labelEn: "Shift Boulder",
    labelEs: "Mover Obstáculo",
    onClick: () => {
      defectX = defectX < 340 ? 410 : defectX < 470 ? 500 : 280;
      defectY = defectY === 200 ? 186 : 200;
      updateInsight();
    },
  });

  pg.onPointer({
    click: (pt) => {
      if (pt.x >= 100 && pt.x <= 650 && pt.y >= 85 && pt.y <= 295) {
        defectX = clamp(pt.x, 180, 585);
        defectY = clamp(pt.y, 150, 250);
        updateInsight();
      }
    },
  });

  pg.onKey((ev) => {
    if (ev.key === "ArrowLeft") { defectX = clamp(defectX - 18, 180, 585); updateInsight(); return true; }
    if (ev.key === "ArrowRight") { defectX = clamp(defectX + 18, 180, 585); updateInsight(); return true; }
    if (ev.key === "ArrowUp") { defectY = clamp(defectY - 12, 150, 250); updateInsight(); return true; }
    if (ev.key === "ArrowDown") { defectY = clamp(defectY + 12, 150, 250); updateInsight(); return true; }
    return false;
  });

  updateInsight();

  pg.startLoop((_dt, elapsed) => {
    const pal = pg.pal;
    pg.clear();
    const c2d = pg.c2d;
    const isTopo = topoMode === "topo";

    pg.roundRect(28, 34, 704, 286, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(
      pg.L("CLICK ALONG THE CHANNEL TO MOVE THE DEFECT BOULDER", "HAZ CLIC EN EL CANAL PARA MOVER EL OBSTÁCULO"),
      380,
      54,
      { align: "center", size: 11, color: pal.slate }
    );

    const chanY = 200;
    if (isTopo) {
      drawWithAlpha(c2d, pal.dark ? 0.16 : 0.1, () => {
        c2d.fillStyle = pal.prussian;
        c2d.fillRect(42, 66, 676, chanY - 66);
        c2d.fillStyle = pal.verdigris;
        c2d.fillRect(42, chanY, 676, 106);
      });
      pg.text(pg.L("Topological Domain (C = +1)", "Dominio Topológico (C = +1)"), 58, 86, { size: 10, color: pal.prussian });
      pg.text(pg.L("Trivial Crystal (C = 0)", "Cristal Trivial (C = 0)"), 58, 296, { size: 10, color: pal.verdigris });
    } else {
      drawWithAlpha(c2d, pal.dark ? 0.12 : 0.06, () => {
        c2d.fillStyle = pal.sienna;
        c2d.fillRect(42, 66, 676, 240);
      });
      pg.roundRect(54, chanY - 26, 652, 52, 6, pal.bg, pal.ruleStrong, 1.4);
      pg.text(pg.L("Ordinary Dielectric Channel", "Canal Dieléctrico Ordinario"), 58, 86, { size: 10, color: pal.sienna });
    }

    for (let gx = 68; gx <= 692; gx += 32) {
      for (let gy = 98; gy <= 278; gy += 32) {
        if (Math.abs(gy - chanY) < 20) continue;
        if (Math.hypot(gx - defectX, gy - defectY) < defectR + 14) continue;
        pg.circle(gx, gy, 3.8, isTopo && gy < chanY ? pal.prussian : pal.ruleStrong, null);
      }
    }

    const pathDetourY = (x) => {
      const dx = x - defectX;
      const distFromEdge = Math.abs(defectY - chanY);
      const bumpSign = defectY >= chanY ? -1 : 1;
      const clearance = Math.max(0, defectR + 18 - distFromEdge);
      const sigma = defectR + 24;
      return chanY + bumpSign * clearance * Math.exp(-(dx * dx) / (2 * sigma * sigma));
    };

    c2d.save();
    c2d.beginPath();
    for (let x = 64; x <= 700; x += 6) {
      const py = isTopo ? pathDetourY(x) : chanY;
      if (x === 64) c2d.moveTo(x, py);
      else c2d.lineTo(x, py);
    }
    c2d.strokeStyle = isTopo ? pal.verdigris : pal.sienna;
    c2d.lineWidth = 2;
    c2d.setLineDash([6, 5]);
    c2d.stroke();
    c2d.restore();

    c2d.save();
    c2d.beginPath();
    const sides = 9;
    for (let i = 0; i < sides; i++) {
      const a = (i / sides) * Math.PI * 2;
      const r = defectR * (0.85 + 0.18 * ((i * 7) % 3) * 0.5);
      const vx = defectX + Math.cos(a) * r;
      const vy = defectY + Math.sin(a) * r;
      if (i === 0) c2d.moveTo(vx, vy);
      else c2d.lineTo(vx, vy);
    }
    c2d.closePath();
    c2d.fillStyle = pal.deep;
    c2d.fill();
    c2d.strokeStyle = pal.minium;
    c2d.lineWidth = 2.2;
    c2d.stroke();
    c2d.restore();
    pg.text(pg.L("Defect", "Defecto"), defectX, defectY + 4, { align: "center", size: 10, color: pal.minium });

    pg.roundRect(38, chanY - 14, 26, 28, 4, pal.verdigris, pal.card, 1.4);
    pg.roundRect(696, chanY - 14, 26, 28, 4, isTopo ? pal.verdigris : pal.minium, pal.card, 1.4);

    const numPackets = 4;
    const period = 1.6;
    const tBase = pg.reducedMotion() ? 0.55 : elapsed;
    const hitX = defectX - defectR - 4;
    const hitsCenter = Math.abs(defectY - chanY) < defectR + 6;

    for (let k = 0; k < numPackets; k++) {
      const frac = (tBase / period + k / numPackets) % 1;
      if (isTopo) {
        const px = lerp(70, 692, frac);
        const py = pathDetourY(px);
        drawWithAlpha(c2d, 0.25, () => pg.circle(px, py, 16, pal.verdigris, null));
        pg.circle(px, py, 8, pal.verdigris, pal.card, 1.6);
        pg.arrow(px - 8, py, px + 14, py, pal.verdigris, 2, 6);
      } else {
        const travel = lerp(70, 692, frac);
        if (!hitsCenter || travel <= hitX) {
          drawWithAlpha(c2d, 0.25, () => pg.circle(travel, chanY, 15, pal.sienna, null));
          pg.circle(travel, chanY, 8, pal.sienna, pal.card, 1.6);
        } else {
          const bounceDist = travel - hitX;
          const backX = Math.max(70, hitX - bounceDist * 0.92);
          drawWithAlpha(c2d, 0.28, () => pg.circle(backX, chanY - 8, 13, pal.minium, null));
          pg.circle(backX, chanY - 8, 7, pal.minium, pal.card, 1.5);
          pg.arrow(backX + 6, chanY - 8, backX - 14, chanY - 8, pal.minium, 1.8, 6);

          drawWithAlpha(c2d, 0.32, () => {
            pg.circle(Math.min(692, travel), chanY + 6, 4.5, pal.sienna, null);
          });
        }
      }
    }

    const transPct = isTopo ? 100 : hitsCenter ? 18 : 76;
    const backPct = 100 - transPct;
    drawMeter(pg, 34, 354, 326, 13, transPct / 100, pal.verdigris, pg.L("Forward Transmission", "Transmisión Directa"), `${transPct}%`, true);
    drawMeter(pg, 398, 354, 326, 13, backPct / 100, pal.minium, pg.L("Backscatter Loss", "Retrodispersión"), `${backPct}%`, true);
  });
}

// =========================================================================
// P.11: Playable 3x3 Quantum Surface-Code Error Hunter
// =========================================================================
function p11(pg) {
  let errMode = "y";
  const qX = new Array(9).fill(false);
  const qZ = new Array(9).fill(false);
  let healedFlag = false;
  const syncInsight = createInsightSync(pg);
  const rng = createRng(1111);

  const gridOriginX = 160;
  const gridOriginY = 120;
  const cellStep = 90;

  function qubitPos(idx) {
    const r = Math.floor(idx / 3);
    const c = idx % 3;
    return { x: gridOriginX + c * cellStep, y: gridOriginY + r * cellStep, r, c };
  }

  // Stabilizer plaquettes & boundary tabs positioned cleanly without overlapping data qubits
  const zChecks = [
    { id: "Z-TL", cx: gridOriginX + 0.5 * cellStep, cy: gridOriginY + 0.5 * cellStep, qubits: [0, 1, 3, 4], weight: 4 },
    { id: "Z-BR", cx: gridOriginX + 1.5 * cellStep, cy: gridOriginY + 1.5 * cellStep, qubits: [4, 5, 7, 8], weight: 4 },
    { id: "Z-T", cx: gridOriginX + 1.5 * cellStep, cy: gridOriginY - 34, qubits: [1, 2], weight: 2 },
    { id: "Z-B", cx: gridOriginX + 0.5 * cellStep, cy: gridOriginY + 2 * cellStep + 34, qubits: [6, 7], weight: 2 },
  ];
  const xChecks = [
    { id: "X-TR", cx: gridOriginX + 1.5 * cellStep, cy: gridOriginY + 0.5 * cellStep, qubits: [1, 2, 4, 5], weight: 4 },
    { id: "X-BL", cx: gridOriginX + 0.5 * cellStep, cy: gridOriginY + 1.5 * cellStep, qubits: [3, 4, 6, 7], weight: 4 },
    { id: "X-L", cx: gridOriginX - 42, cy: gridOriginY + 0.5 * cellStep, qubits: [0, 3], weight: 2 },
    { id: "X-R", cx: gridOriginX + 2 * cellStep + 42, cy: gridOriginY + 1.5 * cellStep, qubits: [5, 8], weight: 2 },
  ];

  function parity(arr, indices) {
    let p = 0;
    for (let i = 0; i < indices.length; i++) p ^= arr[indices[i]] ? 1 : 0;
    return p === 1;
  }

  function syndromeMask(arr, checks) {
    let mask = 0;
    for (let i = 0; i < checks.length; i++) {
      if (parity(arr, checks[i].qubits)) mask |= 1 << i;
    }
    return mask;
  }

  function decodeMinWeight(targetMask, checks) {
    if (targetMask === 0) return [];
    const singleMask = (q) => {
      let m = 0;
      for (let i = 0; i < checks.length; i++) {
        if (checks[i].qubits.includes(q)) m |= 1 << i;
      }
      return m;
    };
    for (let q = 0; q < 9; q++) {
      if (singleMask(q) === targetMask) return [q];
    }
    for (let a = 0; a < 9; a++) {
      const ma = singleMask(a);
      for (let b = a + 1; b < 9; b++) {
        if ((ma ^ singleMask(b)) === targetMask) return [a, b];
      }
    }
    return null;
  }

  function activeCounts() {
    let xF = 0;
    let zF = 0;
    for (let i = 0; i < 9; i++) {
      if (qX[i]) xF += 1;
      if (qZ[i]) zF += 1;
    }
    const zFired = zChecks.filter((c) => parity(qX, c.qubits)).length;
    const xFired = xChecks.filter((c) => parity(qZ, c.qubits)).length;
    return { xF, zF, zFired, xFired };
  }

  let logicalErrorFlag = false;

  function updateInsight(justHealed = false) {
    const { xF, zF, zFired, xFired } = activeCounts();
    if (justHealed) {
      if (logicalErrorFlag) {
        syncInsight(
          "Silent logical error! All 8 parity checks read zero, yet an undetected chain of flips shifted the logical state.",
          "¡Error lógico silencioso! Los 8 sensores marcan cero, pero una cadena de fallos alteró el estado lógico."
        );
      } else {
        syncInsight(
          "Minimum-weight syndrome decoder applied the inverse flips — all 8 parity stabilizers are quiet again!",
          "El decodificador aplicó las correcciones mínimas — ¡los 8 estabilizadores de paridad volvieron a cero!"
        );
      }
      return;
    }
    if (zFired === 0 && xFired === 0 && (xF > 0 || zF > 0)) {
      syncInsight(
        "Silent logical error! Zero parity checks fired because the error spans the code distance undetected.",
        "¡Error lógico silencioso! Ningún sensor se encendió porque la cadena cruza la distancia del código sin ser detectada."
      );
      return;
    }
    if (zFired === 0 && xFired === 0 && xF === 0 && zF === 0) {
      syncInsight(
        "All 9 data qubits are clean. Click any qubit to inject a silent flip and watch neighboring Z / X check tiles light up.",
        "Los 9 qubits de datos están limpios. Haz clic en cualquiera para inyectar un error y encender los sensores vecinos."
      );
    } else {
      syncInsight(
        `Syndrome alert: ${zFired} Z-check(s) and ${xFired} X-check(s) lit up! Press Heal Error to decode and fix the grid.`,
        `¡Alerta de síndrome! ${zFired} cuadro(s) Z y ${xFired} cuadro(s) X encendidos. Pulsa Corregir Error para reparar la malla.`
      );
    }
  }

  pg.addToggleGroup({
    options: [
      { id: "y", labelEn: "X+Z Flip", labelEs: "Error X+Z" },
      { id: "x", labelEn: "X Flip", labelEs: "Error X" },
      { id: "z", labelEn: "Z Flip", labelEs: "Error Z" },
    ],
    value: errMode,
    onChange: (v) => {
      errMode = v;
    },
  });

  pg.addButton({
    labelEn: "Random Error",
    labelEs: "Error Aleatorio",
    onClick: () => {
      qX.fill(false);
      qZ.fill(false);
      const q = Math.floor(rng() * 9);
      if (errMode === "x" || errMode === "y") qX[q] = true;
      if (errMode === "z" || errMode === "y") qZ[q] = true;
      healedFlag = false;
      updateInsight(false);
    },
  });

  pg.addButton({
    labelEn: "Heal Error",
    labelEs: "Corregir Error",
    accent: true,
    onClick: () => {
      const mZ = syndromeMask(qX, zChecks);
      const mX = syndromeMask(qZ, xChecks);
      const fixX = decodeMinWeight(mZ, zChecks);
      const fixZ = decodeMinWeight(mX, xChecks);
      if (fixX) fixX.forEach((q) => { qX[q] = !qX[q]; });
      if (fixZ) fixZ.forEach((q) => { qZ[q] = !qZ[q]; });
      const { xF, zF } = activeCounts();
      logicalErrorFlag =
        syndromeMask(qX, zChecks) === 0 &&
        syndromeMask(qZ, xChecks) === 0 &&
        (xF > 0 || zF > 0);
      healedFlag = !logicalErrorFlag;
      updateInsight(true);
    },
  });

  let cursorQ = 4;

  pg.onPointer({
    click: (pt) => {
      for (let i = 0; i < 9; i++) {
        const qp = qubitPos(i);
        if (Math.hypot(pt.x - qp.x, pt.y - qp.y) < 26) {
          cursorQ = i;
          if (errMode === "x") qX[i] = !qX[i];
          else if (errMode === "z") qZ[i] = !qZ[i];
          else {
            const next = !(qX[i] || qZ[i]);
            qX[i] = next;
            qZ[i] = next;
          }
          healedFlag = false;
          updateInsight(false);
          return;
        }
      }
    },
  });

  pg.onKey((ev) => {
    const r = Math.floor(cursorQ / 3);
    const c = cursorQ % 3;
    if (ev.key === "ArrowRight") { cursorQ = r * 3 + ((c + 1) % 3); return true; }
    if (ev.key === "ArrowLeft") { cursorQ = r * 3 + ((c + 2) % 3); return true; }
    if (ev.key === "ArrowDown") { cursorQ = ((r + 1) % 3) * 3 + c; return true; }
    if (ev.key === "ArrowUp") { cursorQ = ((r + 2) % 3) * 3 + c; return true; }
    if (ev.key === "Enter" || ev.key === " ") {
      if (errMode === "x") qX[cursorQ] = !qX[cursorQ];
      else if (errMode === "z") qZ[cursorQ] = !qZ[cursorQ];
      else {
        const next = !(qX[cursorQ] || qZ[cursorQ]);
        qX[cursorQ] = next;
        qZ[cursorQ] = next;
      }
      healedFlag = false;
      updateInsight(false);
      return true;
    }
    return false;
  });

  qX[4] = true;
  qZ[4] = true;
  updateInsight(false);

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const c2d = pg.c2d;

    pg.roundRect(28, 34, 444, 336, 12, pal.card, pal.ruleStrong, 1.5);
    pg.text(pg.L("CLICK DATA QUBITS ON 3×3 SURFACE CODE", "HAZ CLIC EN LOS QUBITS DEL CÓDIGO DE SUPERFICIE 3×3"), 250, 56, { align: "center", size: 11, color: pal.slate });

    const drawCheckTile = (chk, isZ, lit) => {
      const baseCol = isZ ? pal.prussian : pal.verdigris;
      const fillCol = lit ? pal.minium : pal.deep;
      const strokeCol = lit ? pal.minium : baseCol;

      if (chk.weight === 2) {
        chk.qubits.forEach((qi) => {
          const qp = qubitPos(qi);
          pg.line(chk.cx, chk.cy, qp.x, qp.y, strokeCol, lit ? 2.2 : 1.3);
        });
        pg.roundRect(chk.cx - 24, chk.cy - 15, 48, 30, 15, fillCol, strokeCol, lit ? 2.4 : 1.5);
      } else {
        pg.roundRect(chk.cx - cellStep * 0.44, chk.cy - cellStep * 0.44, cellStep * 0.88, cellStep * 0.88, 10, fillCol, strokeCol, lit ? 2.4 : 1.5);
      }
      pg.text(
        isZ ? (lit ? "Z !" : "Z") : lit ? "X !" : "X",
        chk.cx,
        chk.cy + 4,
        { align: "center", size: 12, font: "mono", color: lit ? pal.card : baseCol }
      );
    };

    zChecks.forEach((chk) => drawCheckTile(chk, true, parity(qX, chk.qubits)));
    xChecks.forEach((chk) => drawCheckTile(chk, false, parity(qZ, chk.qubits)));

    for (let i = 0; i < 9; i++) {
      const qp = qubitPos(i);
      const ex = qX[i];
      const ez = qZ[i];
      const hasErr = ex || ez;
      const col = hasErr ? pal.sienna : pal.card;
      const stroke = hasErr ? pal.minium : pal.ink;
      if (hasErr) {
        drawWithAlpha(c2d, 0.25, () => pg.circle(qp.x, qp.y, 24, pal.minium, null));
      }
      pg.circle(qp.x, qp.y, 17, col, stroke, 2.2);
      if (typeof document !== "undefined" && document.activeElement === pg.canvas && i === cursorQ) {
        pg.circle(qp.x, qp.y, 22, null, pal.ink, 2);
      }
      const lbl = ex && ez ? "Y" : ex ? "X" : ez ? "Z" : `q${i + 1}`;
      pg.text(lbl, qp.x, qp.y + 4, { align: "center", size: 11, font: "mono", color: hasErr ? pal.card : pal.ink });
    }

    const rx = 488;
    const rw = 244;
    pg.roundRect(rx, 34, rw, 336, 12, pal.card, pal.ruleStrong, 1.5);
    const { zFired, xFired } = activeCounts();
    const totalFired = zFired + xFired;

    pg.pill(
      totalFired === 0 ? pg.L("SYNDROME QUIET", "SÍNDROME LIMPIO") : pg.L(`${totalFired} CHECKS LIT`, `${totalFired} SENSORES ACTIVOS`),
      rx + rw / 2,
      68,
      { align: "center", fill: totalFired === 0 ? pal.verdigris : pal.minium, stroke: "transparent", color: pal.card, size: 11 }
    );

    drawMeter(pg, rx + 18, 120, rw - 36, 13, zFired / 4, pal.prussian, pg.L("Z-Checks (Catch X)", "Sensores Z (Detectan X)"), `${zFired}/4`);
    drawMeter(pg, rx + 18, 174, rw - 36, 13, xFired / 4, pal.verdigris, pg.L("X-Checks (Catch Z)", "Sensores X (Detectan Z)"), `${xFired}/4`);

    pg.line(rx + 18, 218, rx + rw - 18, 218, pal.rule, 1);
    pg.text(pg.L("Code Budget:", "Presupuesto:"), rx + 18, 244, { size: 11, color: pal.slate });
    pg.text(pg.L("9 data − 8 checks = 1 logical", "9 datos − 8 chequeos = 1 lógico"), rx + 18, 264, { size: 11, font: "mono", color: pal.ink });

    pg.text(
      healedFlag
        ? pg.L("Healed back to clean code space", "Error corregido sin medir qubits")
        : pg.L("Stabilizers inspect pairs, never data", "Miden paridad sin destruir datos"),
      rx + rw / 2,
      316,
      { align: "center", size: 11, color: healedFlag ? pal.verdigris : pal.slate }
    );
  });
}

// =========================================================================
// P.12: Hilbert's 6th Problem 3-Scale Zoom Lens
// =========================================================================
function p12(pg) {
  let scaleMode = "micro";
  let targetScale = 0;
  let curScale = 0;
  const syncInsight = createInsightSync(pg);

  const box = { x: 34, y: 44, w: 692, h: 276 };
  const cyl = { x: 315, y: box.y + box.h / 2, r: 42 };

  const rng = createRng(1206);
  const atoms = [];
  const nAtoms = 64;
  for (let i = 0; i < nAtoms; i++) {
    let ax = box.x + 20 + rng() * (box.w - 40);
    let ay = box.y + 18 + rng() * (box.h - 36);
    if (Math.hypot(ax - cyl.x, ay - cyl.y) < cyl.r + 14) {
      ax = box.x + 30 + ((i * 19) % 180);
    }
    atoms.push({
      x: ax,
      y: ay,
      vx: 72 + (rng() - 0.5) * 95,
      vy: (rng() - 0.5) * 95,
      flash: 0,
    });
  }

  function potentialFlowVel(x, y) {
    const dx = x - cyl.x;
    const dy = y - cyl.y;
    const r2 = Math.max(cyl.r * cyl.r * 1.05, dx * dx + dy * dy);
    const R2 = cyl.r * cyl.r;
    const U = 1.0;
    const vx = U * (1 - (R2 * (dx * dx - dy * dy)) / (r2 * r2));
    const vy = -U * ((2 * R2 * dx * dy) / (r2 * r2));
    return { vx, vy, speed: Math.hypot(vx, vy) };
  }

  function stepAtoms(dt) {
    const rAtom = 5.5;
    for (let i = 0; i < atoms.length; i++) {
      const a = atoms[i];
      a.x += a.vx * dt;
      a.y += a.vy * dt;
      a.flash = Math.max(0, a.flash - dt * 3.5);

      if (a.y < box.y + rAtom + 4) {
        a.y = box.y + rAtom + 4;
        a.vy = Math.abs(a.vy);
      }
      if (a.y > box.y + box.h - rAtom - 4) {
        a.y = box.y + box.h - rAtom - 4;
        a.vy = -Math.abs(a.vy);
      }
      if (a.x > box.x + box.w - rAtom) {
        a.x = box.x + rAtom + 4;
        a.vx = Math.abs(a.vx) * 0.4 + 62;
      }
      if (a.x < box.x + rAtom) {
        a.x = box.x + box.w - rAtom - 4;
      }

      const dx = a.x - cyl.x;
      const dy = a.y - cyl.y;
      const dist = Math.hypot(dx, dy);
      if (dist < cyl.r + rAtom && dist > 0.01) {
        const nx = dx / dist;
        const ny = dy / dist;
        a.x = cyl.x + nx * (cyl.r + rAtom + 0.5);
        a.y = cyl.y + ny * (cyl.r + rAtom + 0.5);
        const vn = a.vx * nx + a.vy * ny;
        if (vn < 0) {
          a.vx -= 2 * vn * nx;
          a.vy -= 2 * vn * ny;
          a.flash = 1;
        }
      }
    }

    const minDist = rAtom * 2;
    for (let i = 0; i < atoms.length; i++) {
      for (let j = i + 1; j < atoms.length; j++) {
        const a = atoms[i];
        const b = atoms[j];
        const dx = b.x - a.x;
        const dy = b.y - a.y;
        const d2 = dx * dx + dy * dy;
        if (d2 < minDist * minDist && d2 > 0.01) {
          const d = Math.sqrt(d2);
          const nx = dx / d;
          const ny = dy / d;
          const overlap = (minDist - d) * 0.5;
          a.x -= nx * overlap;
          a.y -= ny * overlap;
          b.x += nx * overlap;
          b.y += ny * overlap;
          const relVn = (a.vx - b.vx) * nx + (a.vy - b.vy) * ny;
          if (relVn > 0) {
            a.vx -= relVn * nx;
            a.vy -= relVn * ny;
            b.vx += relVn * nx;
            b.vy += relVn * ny;
            a.flash = 1;
            b.flash = 1;
          }
        }
      }
    }
  }

  function updateInsight() {
    if (scaleMode === "micro") {
      syncInsight(
        "Micro Scale (Newton Billiards): individual hard spheres collide elastically, bouncing chaotically off neighbors and the cylinder.",
        "Escala Microscópica (Billar de Newton): esferas duras individuales chocan elásticamente al azar entre sí y contra el cilindro."
      );
    } else if (scaleMode === "meso") {
      syncInsight(
        "Mesoscopic Scale (Boltzmann Kinetic Cloud): averaging millions of collisions turns particles into smooth density clouds and local velocity arrows.",
        "Escala Mesoscópica (Nube de Boltzmann): promediar millones de choques vuelve las partículas nubes de densidad y flechas de velocidad."
      );
    } else {
      syncInsight(
        "Macro Scale (Navier–Stokes Continuum): at Kn < 0.001, discrete bounces disappear completely into silky fluid streamlines!",
        "Escala Macroscópica (Flujo Navier–Stokes): con Kn < 0.001, los choques individuales desaparecen y emergen líneas de corriente suaves."
      );
    }
  }

  pg.addToggleGroup({
    options: [
      { id: "micro", labelEn: "Micro Billiards", labelEs: "Billar Micro" },
      { id: "meso", labelEn: "Mesoscopic Cloud", labelEs: "Nube Meso" },
      { id: "macro", labelEn: "Macro Streamlines", labelEs: "Flujo Macro" },
    ],
    value: scaleMode,
    onChange: (v) => {
      scaleMode = v;
      targetScale = v === "micro" ? 0 : v === "meso" ? 1 : 2;
      if (pg.reducedMotion()) curScale = targetScale;
      updateInsight();
    },
  });

  updateInsight();

  pg.startLoop((dt, elapsed) => {
    const pal = pg.pal;
    if (dt > 0) {
      stepAtoms(dt);
      curScale += (targetScale - curScale) * clamp(dt * 5.2, 0, 1);
    }

    const wMicro = clamp(1 - curScale, 0, 1);
    const wMeso = clamp(1 - Math.abs(curScale - 1), 0, 1);
    const wMacro = clamp(curScale - 1, 0, 1);

    pg.clear();
    const c2d = pg.c2d;
    pg.roundRect(box.x, box.y, box.w, box.h, 12, pal.card, pal.ruleStrong, 1.5);

    c2d.save();
    c2d.beginPath();
    c2d.roundRect(box.x + 2, box.y + 2, box.w - 4, box.h - 4, 10);
    c2d.clip();

    if (wMeso > 0.02) {
      drawWithAlpha(c2d, wMeso, () => {
        for (let gx = box.x + 36; gx < box.x + box.w - 20; gx += 46) {
          for (let gy = box.y + 30; gy < box.y + box.h - 20; gy += 42) {
            if (Math.hypot(gx - cyl.x, gy - cyl.y) < cyl.r + 12) continue;
            const fl = potentialFlowVel(gx, gy);
            const densityAlpha = clamp(0.32 / Math.max(0.45, fl.speed), 0.08, 0.36);
            drawWithAlpha(c2d, densityAlpha, () => {
              pg.circle(gx, gy, 24, fl.vx < 0.75 ? pal.sienna : pal.prussian, null);
            });
            pg.arrow(gx - fl.vx * 10, gy - fl.vy * 10, gx + fl.vx * 12, gy + fl.vy * 12, pal.verdigris, 1.8, 5.5);
          }
        }
      });
    }

    if (wMacro > 0.02) {
      drawWithAlpha(c2d, wMacro, () => {
        drawWithAlpha(c2d, 0.25, () => {
          pg.circle(cyl.x - cyl.r - 12, cyl.y, 26, pal.sienna, null);
          pg.circle(cyl.x, cyl.y - cyl.r - 16, 26, pal.verdigris, null);
          pg.circle(cyl.x, cyl.y + cyl.r + 16, 26, pal.verdigris, null);
        });

        for (let row = -5; row <= 5; row++) {
          const y0 = cyl.y + row * 23;
          c2d.save();
          c2d.beginPath();
          let px = box.x + 8;
          let py = y0;
          c2d.moveTo(px, py);
          for (let step = 0; step < 120; step++) {
            const fl = potentialFlowVel(px, py);
            const wakeY = px > cyl.x && Math.abs(py - cyl.y) < cyl.r ? Math.sin(elapsed * 4 + px * 0.05) * 2.2 * (row >= 0 ? 1 : -1) : 0;
            px += fl.vx * 6.5;
            py += fl.vy * 6.5 + wakeY * 0.15;
            c2d.lineTo(px, py);
            if (px > box.x + box.w) break;
          }
          c2d.strokeStyle = Math.abs(row) <= 2 ? pal.verdigris : pal.prussian;
          c2d.lineWidth = Math.abs(row) <= 2 ? 2.5 : 1.8;
          c2d.setLineDash([18, 10]);
          c2d.lineDashOffset = pg.reducedMotion() ? 0 : -elapsed * 120;
          c2d.stroke();
          c2d.restore();
        }
      });
    }

    if (wMicro > 0.02) {
      drawWithAlpha(c2d, wMicro, () => {
        atoms.forEach((a) => {
          if (a.flash > 0.05) {
            pg.circle(a.x, a.y, 11, pal.minium, null);
          }
          pg.circle(a.x, a.y, 5.5, a.flash > 0.2 ? pal.minium : pal.prussian, pal.card, 1);
        });
      });
    }

    pg.circle(cyl.x, cyl.y, cyl.r, pal.deep, pal.ink, 2.2);
    pg.text(pg.L("Obstacle", "Obstáculo"), cyl.x, cyl.y + 4, { align: "center", size: 11, color: pal.ink });

    c2d.restore();

    const scaleNames = [
      pg.L("1. MICRO: Hard-Sphere Billiards (Kn ≈ 0.15)", "1. MICRO: Billar Atómico (Kn ≈ 0.15)"),
      pg.L("2. MESO: Kinetic Cloud (Boltzmann f)", "2. MESO: Nube Cinética (Boltzmann f)"),
      pg.L("3. MACRO: Navier–Stokes Continuum (Kn < 0.001)", "3. MACRO: Continuo Navier–Stokes (Kn < 0.001)"),
    ];
    const activeTitle = scaleNames[scaleMode === "micro" ? 0 : scaleMode === "meso" ? 1 : 2];
    pg.text(activeTitle, 380, 26, { align: "center", size: 12, color: pal.ink });

    drawMeter(pg, 36, 356, 688, 12, curScale / 2, curScale < 0.5 ? pal.prussian : curScale < 1.5 ? pal.sienna : pal.verdigris, pg.L("Coarse-Graining Scale (Zoom Out)", "Escala de Promedio (Alejar Vista)"), `${Math.round((curScale / 2) * 100)}%`);
  });
}

// =========================================================================
// P.13: Neural Weather Surrogate vs. Classical Fluid Solver (Split-Screen)
// =========================================================================
function p13(pg) {
  let leadDays = 10.0;
  let betaS = 0.35;
  let mode = "unconstrained"; // "unconstrained" | "eonly" | "hybrid"
  let playing = false;
  const syncInsight = createInsightSync(pg);

  const U_STAR = 0.288;
  const B_STAR = 6.2208;
  const K_D = 3.0;
  const L0_KM = 4500.0;
  const DT_DAY = 0.25;
  const MODES = [1, 2, 3, 4, 5, 6, 7, 8];

  function omegaQg(k) {
    return k * U_STAR - (B_STAR * k) / (k * k + K_D * K_D);
  }

  function initialSpec() {
    return MODES.map((k) => {
      const amp = 1.0 / (1.0 + 0.08 * (k - 1) * (k - 1));
      const sign = k % 2 === 0 ? 1.0 : -1.0; // exp(-i*k*pi)
      return { k, re: amp * sign, im: 0.0 };
    });
  }

  function computeRollout(days, bs, surrMode) {
    const nSteps = Math.max(1, Math.round(days / DT_DAY));
    const q0 = initialSpec();
    let e0 = 0.0;
    let z0 = 0.0;
    for (let i = 0; i < q0.length; i++) {
      const m = q0[i];
      const mag2 = m.re * m.re + m.im * m.im;
      e0 += mag2 / (m.k * m.k + K_D * K_D);
      z0 += mag2;
    }

    const qCl = q0.map((m) => ({ k: m.k, re: m.re, im: m.im }));
    const qSu = q0.map((m) => ({ k: m.k, re: m.re, im: m.im }));

    const g2 = 0.010 * bs;
    const g4 = 0.00025 * bs;
    const eps = 0.025 * bs;
    const pb = 0.032 * bs;

    for (let s = 0; s < nSteps; s++) {
      for (let i = 0; i < MODES.length; i++) {
        const k = MODES[i];
        const half = 0.5 * omegaQg(k) * DT_DAY;
        const denom = 1.0 + half * half;
        const gRe = (1.0 - half * half) / denom;
        const gIm = (-2.0 * half) / denom;

        const cRe = qCl[i].re * gRe - qCl[i].im * gIm;
        const cIm = qCl[i].re * gIm + qCl[i].im * gRe;
        qCl[i].re = cRe;
        qCl[i].im = cIm;

        if (surrMode === "hybrid") {
          qSu[i].re = cRe;
          qSu[i].im = cIm;
        } else {
          const rate = eps - g2 * k * k - g4 * k * k * k * k;
          const ampStep = Math.exp(rate * DT_DAY);
          const ph = -pb * k * DT_DAY;
          const pRe = Math.cos(ph);
          const pIm = Math.sin(ph);
          const mRe = (gRe * pRe - gIm * pIm) * ampStep;
          const mIm = (gRe * pIm + gIm * pRe) * ampStep;
          const sRe = qSu[i].re * mRe - qSu[i].im * mIm;
          const sIm = qSu[i].re * mIm + qSu[i].im * mRe;
          qSu[i].re = sRe;
          qSu[i].im = sIm;
        }
      }
    }

    let eSu = 0.0;
    let zSu = 0.0;
    for (let i = 0; i < qSu.length; i++) {
      const m = qSu[i];
      const mag2 = m.re * m.re + m.im * m.im;
      eSu += mag2 / (m.k * m.k + K_D * K_D);
      zSu += mag2;
    }

    if (surrMode === "eonly" && eSu > 1e-12) {
      const sc = Math.sqrt(e0 / eSu);
      for (let i = 0; i < qSu.length; i++) {
        qSu[i].re *= sc;
        qSu[i].im *= sc;
      }
      eSu = e0;
      zSu *= sc * sc;
    }

    const nPts = 128;
    const waveCl = [];
    const waveSu = [];
    let peakCl = -1e9;
    let crestCl = 0;
    let peakSu = -1e9;
    let crestSu = 0;
    for (let j = 0; j < nPts; j++) {
      const x = (2.0 * Math.PI * j) / nPts;
      let vCl = 0.0;
      let vSu = 0.0;
      for (let i = 0; i < MODES.length; i++) {
        const k = MODES[i];
        const c = Math.cos(k * x);
        const sn = Math.sin(k * x);
        vCl += 2.0 * (qCl[i].re * c - qCl[i].im * sn);
        vSu += 2.0 * (qSu[i].re * c - qSu[i].im * sn);
      }
      waveCl.push(vCl);
      waveSu.push(vSu);
      if (vCl > peakCl) {
        peakCl = vCl;
        crestCl = x;
      }
      if (vSu > peakSu) {
        peakSu = vSu;
        crestSu = x;
      }
    }

    const dAng = Math.abs(crestCl - crestSu) % (2.0 * Math.PI);
    const crestErrKm = Math.min(dAng, 2.0 * Math.PI - dAng) * L0_KM;

    return {
      waveCl,
      waveSu,
      eRatio: eSu / e0,
      zRatio: zSu / z0,
      peakRatio: peakCl > 1e-6 ? peakSu / peakCl : 1.0,
      crestErrKm,
      nSteps,
    };
  }

  function updateInsight(sim) {
    const ePct = (sim.eRatio * 100).toFixed(1);
    const zPct = (sim.zRatio * 100).toFixed(1);
    const lagKm = Math.round(sim.crestErrKm);
    if (mode === "hybrid") {
      syncInsight(
        `Day ${leadDays.toFixed(1)} (${sim.nSteps} steps) · Physics-checked hybrid locks both energy (${ePct}%) and enstrophy (${zPct}%), keeping the storm crest aligned (0 km lag).`,
        `Día ${leadDays.toFixed(1)} (${sim.nSteps} pasos) · El híbrido con física fija energía (${ePct}%) y enstrofía (${zPct}%), manteniendo la cresta alineada (0 km de desfase).`
      );
    } else if (mode === "eonly") {
      syncInsight(
        `Day ${leadDays.toFixed(1)} · Energy-only rescaling snaps E/E₀ back to ${ePct}%, yet enstrophy still falls to ${zPct}% and the storm peak blurs (${lagKm} km lag) — energy alone is not enough.`,
        `Día ${leadDays.toFixed(1)} · Reescalar solo energía devuelve E/E₀ a ${ePct}%, pero la enstrofía cae a ${zPct}% y la cresta se difumina (${lagKm} km) — la energía sola no basta.`
      );
    } else {
      syncInsight(
        `Day ${leadDays.toFixed(1)} (${sim.nSteps} steps) · Unconstrained rollout bleeds energy to ${ePct}% and fine-scale enstrophy to ${zPct}%, shifting the storm crest by ${lagKm} km (pedagogical 1D QG model).`,
        `Día ${leadDays.toFixed(1)} (${sim.nSteps} pasos) · El despliegue libre pierde energía (${ePct}%) y enstrofía (${zPct}%), desplazando la cresta ${lagKm} km (modelo QG 1D didáctico).`
      );
    }
  }

  // Declared before the lead-time slider, whose handler uses it, so a slider event can never reach an
  // uninitialised binding if mounting stops early.
  let playBtn = null;

  const leadCtrl = pg.addRange({
    labelEn: "Lead Time",
    labelEs: "Horizonte",
    min: 1,
    max: 15,
    step: 0.5,
    value: leadDays,
    formatValue: (v) => `${Number(v).toFixed(1)} d`,
    onInput: (v) => {
      leadDays = v;
      playing = false;
      if (playBtn) playBtn.setPressed(false);
    },
  });

  pg.addRange({
    labelEn: "Blur / Drift β_s",
    labelEs: "Deriva β_s",
    min: 0,
    max: 1,
    step: 0.05,
    value: betaS,
    formatValue: (v) => Number(v).toFixed(2),
    onInput: (v) => {
      betaS = v;
    },
  });

  pg.addToggleGroup({
    options: [
      { id: "unconstrained", labelEn: "Unconstrained", labelEs: "Libre" },
      { id: "eonly", labelEn: "Energy-Only", labelEs: "Solo Energía" },
      { id: "hybrid", labelEn: "Physics-Checked", labelEs: "Con Física" },
    ],
    value: mode,
    onChange: (v) => {
      mode = v;
    },
  });

  playBtn = pg.addButton({
    labelEn: "Roll Out",
    labelEs: "Avanzar",
    pressed: false,
    onClick: () => {
      playing = !playing;
      if (playing && leadDays >= 14.5) {
        leadDays = 1.0;
        leadCtrl.setValue(leadDays);
      }
      playBtn.setPressed(playing);
    },
  });

  pg.onKey((key) => {
    if (key === "ArrowRight") {
      leadDays = clamp(leadDays + 0.5, 1, 15);
      leadCtrl.setValue(leadDays);
      return true;
    }
    if (key === "ArrowLeft") {
      leadDays = clamp(leadDays - 0.5, 1, 15);
      leadCtrl.setValue(leadDays);
      return true;
    }
    if (key === " ") {
      playing = !playing;
      playBtn.setPressed(playing);
      return true;
    }
    return false;
  });

  function drawPanel(x, y, w, h, title, wave, ghostWave, accent, eRat, zRat) {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.roundRect(x, y, w, h, 10, pal.card, pal.ruleStrong, 1.4);
    pg.text(title, x + 12, y + 20, { size: 11.5, color: pal.ink });

    const px = x + 12;
    const py = y + 32;
    const pw = w - 24;
    const ph = h - 104;
    const midY = py + ph * 0.54;
    const yScale = ph * 0.052;

    pg.roundRect(px, py, pw, ph, 6, pal.deep, pal.rule, 1);
    pg.line(px + 4, midY, px + pw - 4, midY, pal.ruleStrong, 1);

    if (ghostWave) {
      c2d.save();
      c2d.beginPath();
      for (let i = 0; i < ghostWave.length; i++) {
        const gx = px + (i / (ghostWave.length - 1)) * pw;
        const gy = midY - ghostWave[i] * yScale;
        if (i === 0) c2d.moveTo(gx, gy);
        else c2d.lineTo(gx, gy);
      }
      c2d.strokeStyle = pal.slate;
      c2d.lineWidth = 1.4;
      c2d.setLineDash([4, 4]);
      c2d.stroke();
      c2d.restore();
    }

    c2d.save();
    c2d.beginPath();
    for (let i = 0; i < wave.length; i++) {
      const gx = px + (i / (wave.length - 1)) * pw;
      const gy = midY - wave[i] * yScale;
      if (i === 0) c2d.moveTo(gx, gy);
      else c2d.lineTo(gx, gy);
    }
    c2d.strokeStyle = accent;
    c2d.lineWidth = 2.6;
    c2d.stroke();
    c2d.restore();

    const mY1 = py + ph + 24;
    const mY2 = py + ph + 50;
    const eCol = Math.abs(eRat - 1.0) <= 0.05 ? pal.verdigris : pal.minium;
    const zCol = Math.abs(zRat - 1.0) <= 0.10 ? pal.verdigris : pal.sienna;
    drawMeter(pg, px, mY1, pw, 9, clamp(eRat, 0, 1.2) / 1.2, eCol, pg.L("Total Energy E/E₀", "Energía E/E₀"), `${(eRat * 100).toFixed(1)}%`);
    drawMeter(pg, px, mY2, pw, 9, clamp(zRat, 0, 1.2) / 1.2, zCol, pg.L("Potential Enstrophy Z/Z₀", "Enstrofía Z/Z₀"), `${(zRat * 100).toFixed(1)}%`);
  }

  pg.startLoop((dt) => {
    if (playing && !pg.reducedMotion() && dt > 0) {
      leadDays += dt * 1.8;
      if (leadDays >= 15.0) {
        leadDays = 15.0;
        playing = false;
        playBtn.setPressed(false);
      }
      leadCtrl.setValue(Math.round(leadDays * 2) / 2);
    }

    const sim = computeRollout(leadDays, betaS, mode);
    updateInsight(sim);

    const pal = pg.pal;
    pg.clear();

    pg.text(
      pg.L(
        `SPLIT-SCREEN STORM ROLLOUT · DAY ${leadDays.toFixed(1)} (${sim.nSteps} × 6h STEPS · 1.5-LAYER QG MODEL)`,
        `DESPLIEGUE COMPARADO · DÍA ${leadDays.toFixed(1)} (${sim.nSteps} PASOS × 6h · MODELO QG 1.5 CAPAS)`
      ),
      380,
      20,
      { align: "center", size: 11, font: "mono", color: pal.slate }
    );

    drawPanel(
      20,
      32,
      350,
      292,
      pg.L("Classical Fluid Core (Unitary Cayley)", "Núcleo Fluido Clásico (Cayley)"),
      sim.waveCl,
      null,
      pal.prussian,
      1.0,
      1.0
    );

    const rightTitle =
      mode === "hybrid"
        ? pg.L("Physics-Checked Hybrid Core", "Híbrido con Núcleo Físico")
        : mode === "eonly"
          ? pg.L("Surrogate + Energy-Only Rescale", "Sustituto + Solo Reescalar Energía")
          : pg.L("Unconstrained Neural Surrogate", "Sustituto Neuronal Libre");

    const rightAccent =
      mode === "hybrid" ? pal.verdigris : mode === "eonly" ? pal.sienna : pal.minium;

    drawPanel(
      390,
      32,
      350,
      292,
      rightTitle,
      sim.waveSu,
      sim.waveCl,
      rightAccent,
      sim.eRatio,
      sim.zRatio
    );

    pg.roundRect(20, 334, 720, 42, 8, pal.deep, pal.ruleStrong, 1.2);
    const peakPct = (sim.peakRatio * 100).toFixed(0);
    const lagKm = Math.round(sim.crestErrKm);
    const statusText =
      mode === "hybrid"
        ? pg.L("DUAL GUARD: E & Z HELD", "CONTROL DUAL: E Y Z FIJOS")
        : mode === "eonly"
          ? pg.L("TRAP: E HELD, Z BLURRED", "TRAMPA: E FIJA, Z DIFUSA")
          : Math.abs(sim.zRatio - 1.0) <= 0.10
            ? pg.L("WITHIN GUARD WINDOW", "DENTRO DE MARGEN")
            : pg.L("CONSERVATION DRIFT", "DERIVA DE CONSERVACIÓN");
    pg.text(
      pg.L(`Storm Peak: ${peakPct}%`, `Pico Tormenta: ${peakPct}%`),
      36,
      359,
      { readout: true, size: 11.5, font: "mono", color: pal.ink }
    );
    pg.text(
      pg.L(`Crest Lag: ${lagKm} km`, `Desfase Cresta: ${lagKm} km`),
      260,
      359,
      { readout: true, size: 11.5, font: "mono", color: lagKm > 150 ? pal.minium : pal.verdigris }
    );
    pg.text(statusText, 724, 359, {
      align: "right",
      size: 11.5,
      font: "mono",
      color: mode === "hybrid" ? pal.verdigris : mode === "eonly" ? pal.sienna : pal.minium,
    });
  });
}

export const PLAYGROUNDS = {
  p01, p02, p03, p04, p05, p06,
  p07, p08, p09, p10, p11, p12,
  p13,
};
