/**
 * @module playgrounds-timegravity
 * Phenomenon-first interactive playgrounds for Informatico.ai Time & Gravity Folios T.01–T.13 (Law 24).
 * Pure HTML5 Canvas 2D + DOM helpers via playground-host.mjs.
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
// T.01: Clock-Rate Slope (Gravity Without a Force Arrow)
// =========================================================================
function t01(pg) {
  let grad = 1.0; // 0 .. 2x Earth

  const s = pg.addRange({
    labelEn: "Clock Gradient",
    labelEs: "Gradiente Reloj",
    min: 0,
    max: 2,
    step: 0.1,
    value: grad,
    formatValue: (v) => `${v.toFixed(1)}×`,
    onInput: (v) => { grad = v; sync(); },
  });

  function sync() {
    const a = (grad * 9.81).toFixed(2);
    pg.setInsight(
      grad < 0.05
        ? "Flat time (0×): upper and lower clocks tick together, so the path stays dead straight — zero fall!"
        : `At ${grad.toFixed(1)}× Earth's clock-rate slope, lower clocks run slightly slower and free fall curves downward at ${a} m/s².`,
      grad < 0.05
        ? "Tiempo plano (0×): los relojes de arriba y abajo avanzan igual, así que la trayectoria es recta."
        : `Con gradiente ${grad.toFixed(1)}×, el reloj inferior atrasa y la caída libre se curva a ${a} m/s².`
    );
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { grad = clamp(Number((grad + 0.1).toFixed(1)), 0, 2); s.setValue(grad); sync(); return true; }
    if (ev.key === "ArrowLeft") { grad = clamp(Number((grad - 0.1).toFixed(1)), 0, 2); s.setValue(grad); sync(); return true; }
    return false;
  });

  sync();

  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();

    // Background band showing tick-rate shading
    pg.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
    pg.text(pg.L("SPACE-TIME PATH (LOWER CLOCKS RUN SLOWER)", "TRAYECTORIA (ABAJO EL RELOJ ATRASA)"), 248, 80, { align: "center", size: 11, color: pal.slate });

    // Parabolic drop trajectory
    c2d.save();
    c2d.strokeStyle = grad < 0.05 ? pal.slate : pal.sienna;
    c2d.lineWidth = 3;
    c2d.beginPath();
    for (let i = 0; i <= 40; i++) {
      const u = i / 40;
      const x = 84 + u * 320;
      const y = 128 + u * u * grad * 90;
      if (i === 0) c2d.moveTo(x, y);
      else c2d.lineTo(x, y);
    }
    c2d.stroke();
    c2d.restore();

    // Start & end apple markers
    pg.circle(84, 128, 7, pal.prussian, pal.card, 1.5);
    pg.circle(404, 128 + grad * 90, 8, grad < 0.05 ? pal.slate : pal.sienna, pal.card, 1.5);
    pg.text(pg.L("FAST CLOCK (TOP)", "RELOJ RÁPIDO"), 150, 114, { size: 11, color: pal.verdigris });
    pg.text(pg.L("SLOW CLOCK (FLOOR)", "RELOJ LENTO"), 150, 326, { size: 11, color: pal.minium });

    drawPanel(pg, 476, 56, 238, 286, pg.L("EFFECTIVE FALL", "CAÍDA EFECTIVA"));
    pg.text(`${(grad * 9.81).toFixed(2)}`, 595, 140, { align: "center", size: 38, font: "mono", color: grad < 0.05 ? pal.slate : pal.sienna });
    pg.text("m/s²", 595, 168, { align: "center", size: 12, color: pal.slate });
    pg.pill(grad < 0.05 ? pg.L("ZERO GRADIENT", "GRADIENTE CERO") : pg.L("FALLS BY TIME SLOPE", "CAE POR EL TIEMPO"), 595, 272, { align: "center", fill: grad < 0.05 ? pal.slate : pal.verdigris, stroke: grad < 0.05 ? pal.slate : pal.verdigris, color: pal.card });
  });
}

// =========================================================================
// T.02: GPS Height vs. Speed Balance
// =========================================================================
function t02(pg) {
  let orbitKm = 26560; // GPS semi-major axis km (7000 .. 42164)

  const s = pg.addRange({
    labelEn: "Orbit Radius",
    labelEs: "Radio Orbital",
    min: 7000,
    max: 42164,
    step: 10,
    value: orbitKm,
    formatValue: (v) => `${Math.round(v / 1000 * 10) / 10}k km`,
    onInput: (v) => { orbitKm = v; sync(); },
  });

  function calc() {
    const GM = 3.986004418e14;
    const Re = 6.378137e6; // equatorial radius, as in the article's kernel
    const c = 299792458;
    const r = orbitKm * 1000;
    const gravUs = (GM / (c * c)) * (1 / Re - 1 / r) * 86400 * 1e6;
    const velUs = -(GM / (2 * c * c * r)) * 86400 * 1e6;
    return { gravUs, velUs, netUs: gravUs + velUs };
  }

  function sync() {
    const m = calc();
    pg.setInsight(
      `At ${orbitKm.toLocaleString()} km: height speeds clocks up +${m.gravUs.toFixed(1)} μs/day, speed slows them ${m.velUs.toFixed(1)} μs/day → net ${m.netUs >= 0 ? "+" : ""}${m.netUs.toFixed(1)} μs/day.`,
      `A ${orbitKm.toLocaleString()} km: la altura adelanta +${m.gravUs.toFixed(1)} μs/día y la velocidad atrasa ${m.velUs.toFixed(1)} μs/día → neto ${m.netUs >= 0 ? "+" : ""}${m.netUs.toFixed(1)} μs/día.`
    );
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { orbitKm = clamp(orbitKm + 1000, 7000, 42164); s.setValue(orbitKm); sync(); return true; }
    if (ev.key === "ArrowLeft") { orbitKm = clamp(orbitKm - 1000, 7000, 42164); s.setValue(orbitKm); sync(); return true; }
    return false;
  });

  sync();

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const m = calc();
    const bx = 64;
    const midX = 240;
    const scale = 2.9;

    pg.text(pg.L("DAILY CLOCK SHIFT (μs / day)", "DESFASE DIARIO DEL RELOJ (μs / día)"), 248, 44, { align: "center", size: 11, color: pal.slate });
    pg.line(midX, 74, midX, 326, pal.graphite, 1.5);

    const rows = [
      { label: pg.L("Height (+)", "Altura (+)"), val: m.gravUs, y: 112, col: pal.verdigris },
      { label: pg.L("Speed (−)", "Velocidad (−)"), val: m.velUs, y: 192, col: pal.minium },
      { label: pg.L("Net Shift", "Neto"), val: m.netUs, y: 272, col: pal.prussian },
    ];
    rows.forEach((r) => {
      pg.text(r.label, bx, r.y - 10, { size: 12, color: pal.ink });
      const w = clamp(Math.abs(r.val) * scale, 6, 175);
      const x = r.val >= 0 ? midX : midX - w;
      pg.roundRect(x, r.y, w, 28, 6, r.col);
      pg.text(`${r.val >= 0 ? "+" : ""}${r.val.toFixed(1)}`, r.val >= 0 ? x + w + 8 : x - 8, r.y + 14, { align: r.val >= 0 ? "left" : "right", baseline: "middle", size: 11, font: "mono", color: pal.ink });
    });

    drawPanel(pg, 476, 56, 238, 286, pg.L("UNCORRECTED DRIFT", "DERIVA SIN CORREGIR"));
    const kmErr = (Math.abs(m.netUs) * 0.3).toFixed(1);
    pg.text(`${kmErr} km`, 595, 140, { readout: ["Distance error per day", "Error de distancia por día"], align: "center", size: 32, font: "mono", color: pal.minium });
    pg.text(pg.L("distance error / day", "error de distancia / día"), 595, 168, { align: "center", size: 11, color: pal.slate });
    pg.pill(Math.abs(orbitKm - 26560) < 1200 ? pg.L("GPS ORBIT (~26.6k km)", "ÓRBITA GPS") : pg.L("CUSTOM ORBIT", "ÓRBITA LIBRE"), 595, 272, { align: "center", fill: pal.prussian, stroke: pal.prussian, color: pal.card });
  });
}

// =========================================================================
// T.03: Poisson Potential Well
// =========================================================================
function t03(pg) {
  let mass = 1.0; // 0 .. 2
  const s = pg.addRange({ labelEn: "Central Mass", labelEs: "Masa Central", min: 0, max: 2, step: 0.1, value: mass, formatValue: (v) => `${v.toFixed(1)}×`, onInput: (v) => { mass = v; sync(); } });
  function sync() {
    pg.setInsight(
      mass < 0.05 ? "Empty space (0× mass): potential Φ is flat everywhere, zero slope, zero gravity." : `Mass ${mass.toFixed(1)}× carves a smooth 1/r potential well; slope is steepest right next to the mass.`,
      mass < 0.05 ? "Espacio vacío (0× masa): el potencial Φ es plano y no hay gravedad." : `Una masa de ${mass.toFixed(1)}× excava un pozo 1/r más profundo cerca del centro.`
    );
  }
  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { mass = clamp(Number((mass + 0.1).toFixed(1)), 0, 2); s.setValue(mass); sync(); return true; }
    if (ev.key === "ArrowLeft") { mass = clamp(Number((mass - 0.1).toFixed(1)), 0, 2); s.setValue(mass); sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();
    pg.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
    c2d.save();
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 3;
    c2d.beginPath();
    for (let i = 0; i <= 100; i++) {
      const u = -1 + (i / 100) * 2;
      const x = 248 + u * 182;
      const well = mass / Math.sqrt(u * u + 0.09);
      const y = 112 + well * 32;
      if (i === 0) c2d.moveTo(x, y);
      else c2d.lineTo(x, y);
    }
    c2d.stroke();
    c2d.restore();
    pg.circle(248, 112 + (mass / 0.3) * 32, Math.max(4, 7 + mass * 7), pal.sienna, pal.card, 1.5);
    drawPanel(pg, 476, 56, 238, 286, pg.L("WELL DEPTH", "PROFUNDIDAD"));
    pg.text(`${mass.toFixed(1)}×`, 595, 140, { align: "center", size: 38, font: "mono", color: pal.prussian });
    pg.text(pg.L("Central density scale", "Escala de densidad"), 595, 168, { align: "center", size: 11, color: pal.slate });
    pg.pill(mass < 0.05 ? pg.L("FLAT SPACE", "ESPACIO PLANO") : pg.L("CURVED WELL", "POZO CURVADO"), 595, 272, { align: "center", fill: mass < 0.05 ? pal.slate : pal.verdigris, stroke: mass < 0.05 ? pal.slate : pal.verdigris, color: pal.card });
  });
}

// =========================================================================
// T.04: Quantum Clock Interferometer (Zych Visibility)
// =========================================================================
function t04(pg) {
  let sep = 0.4; // 0 .. 1.5 (normalized where 1.0 hits first zero)
  const s = pg.addRange({ labelEn: "Height Gap Δh", labelEs: "Diferencia Δh", min: 0, max: 1.5, step: 0.05, value: sep, formatValue: (v) => `${v.toFixed(2)}`, onInput: (v) => { sep = v; sync(); } });
  function vis() { return Math.abs(Math.cos((sep * Math.PI) / 2)); }
  function sync() {
    const v = vis();
    pg.setInsight(
      `Visibility V = ${Math.round(v * 100)}%: when the upper and lower proper times drift apart by half a tick (Δh = 1.00), interference disappears!`,
      `Visibilidad V = ${Math.round(v * 100)}%: cuando ambos relojes se desfasan medio ciclo (Δh = 1.00), la interferencia desaparece.`
    );
  }
  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { sep = clamp(Number((sep + 0.05).toFixed(2)), 0, 1.5); s.setValue(sep); sync(); return true; }
    if (ev.key === "ArrowLeft") { sep = clamp(Number((sep - 0.05).toFixed(2)), 0, 1.5); s.setValue(sep); sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();
    const v = vis();
    pg.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
    c2d.save();
    c2d.strokeStyle = v < 0.15 ? pal.minium : pal.verdigris;
    c2d.lineWidth = 2.8;
    c2d.beginPath();
    for (let i = 0; i <= 100; i++) {
      const u = i / 100;
      const x = 68 + u * 360;
      const y = 200 - Math.sin(u * Math.PI * 8) * (v * 92);
      if (i === 0) c2d.moveTo(x, y);
      else c2d.lineTo(x, y);
    }
    c2d.stroke();
    c2d.restore();
    drawPanel(pg, 476, 56, 238, 286, pg.L("FRINGE VISIBILITY", "VISIBILIDAD"));
    pg.text(`${Math.round(v * 100)}%`, 595, 140, { align: "center", size: 38, font: "mono", color: v < 0.15 ? pal.minium : pal.verdigris });
    pg.pill(v < 0.15 ? pg.L("TIME MARKS PATH", "EL TIEMPO DELATA") : pg.L("INTERFERENCE LIVE", "INTERFERENCIA ACTIVA"), 595, 272, { align: "center", fill: v < 0.15 ? pal.minium : pal.verdigris, stroke: v < 0.15 ? pal.minium : pal.verdigris, color: pal.card });
  });
}

// =========================================================================
// T.05: BMV Entanglement Phase
// =========================================================================
function t05(pg) {
  let distUm = 200; // 100 .. 400 um
  const s = pg.addRange({ labelEn: "Gap d", labelEs: "Distancia d", min: 100, max: 400, step: 10, value: distUm, formatValue: (v) => `${v} μm`, onInput: (v) => { distUm = v; sync(); } });
  function phase() { return clamp((200 / distUm) * 1.4, 0.2, 3.14); }
  function sync() {
    const phi = phase();
    pg.setInsight(
      `At d = ${distUm} μm, accumulated gravitational phase φ ≈ ${phi.toFixed(2)} rad (${phi >= 1.5 ? "strong entanglement signal!" : "weak — bring masses closer"}).`,
      `A d = ${distUm} μm, la fase gravitacional es φ ≈ ${phi.toFixed(2)} rad.`
    );
  }
  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { distUm = clamp(distUm + 10, 100, 400); s.setValue(distUm); sync(); return true; }
    if (ev.key === "ArrowLeft") { distUm = clamp(distUm - 10, 100, 400); s.setValue(distUm); sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const phi = phase();
    const halfGap = 24 + ((distUm - 100) / 300) * 120;
    pg.circle(248 - halfGap, 200, 26, pal.prussian, pal.card, 2);
    pg.circle(248 + halfGap, 200, 26, pal.prussian, pal.card, 2);
    pg.line(248 - halfGap + 26, 200, 248 + halfGap - 26, 200, phi >= 1.5 ? pal.verdigris : pal.sienna, 2.5, [6, 4]);
    pg.text(`d = ${distUm} μm`, 248, 250, { align: "center", size: 12, font: "mono", color: pal.ink });
    drawPanel(pg, 476, 56, 238, 286, pg.L("BMV PHASE φ", "FASE BMV φ"));
    pg.text(`${phi.toFixed(2)}`, 595, 140, { align: "center", size: 38, font: "mono", color: phi >= 1.5 ? pal.verdigris : pal.sienna });
    pg.text("rad", 595, 168, { align: "center", size: 12, color: pal.slate });
    pg.pill(phi >= 1.5 ? pg.L("STRONG PHASE", "FASE FUERTE") : pg.L("WEAK SIGNAL", "SEÑAL DÉBIL"), 595, 272, { align: "center", fill: phi >= 1.5 ? pal.verdigris : pal.sienna, stroke: phi >= 1.5 ? pal.verdigris : pal.sienna, color: pal.card });
  });
}

// =========================================================================
// T.06: Diósi-Penrose Collapse Bound
// =========================================================================
function t06(pg) {
  let logR0 = -10.0; // 10^-11 .. 10^-8 m
  const s = pg.addRange({ labelEn: "log₁₀(R₀ / m)", labelEs: "log₁₀(R₀ / m)", min: -11, max: -8, step: 0.1, value: logR0, formatValue: (v) => v.toFixed(1), onInput: (v) => { logR0 = v; sync(); } });
  const boundLog = -9.3;
  function sync() {
    const ok = logR0 >= boundLog;
    pg.setInsight(
      ok ? `R₀ = 10^${logR0.toFixed(1)} m stays quiet enough to clear the underground exclusion bound.` : `R₀ = 10^${logR0.toFixed(1)} m predicts too much spontaneous heating — ruled out by underground detectors!`,
      ok ? `R₀ = 10^${logR0.toFixed(1)} m permanece dentro de la zona permitida.` : `R₀ = 10^${logR0.toFixed(1)} m predice demasiado ruido térmico — descartado por los límites experimentales.`
    );
  }
  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { logR0 = clamp(Number((logR0 + 0.1).toFixed(1)), -11, -8); s.setValue(logR0); sync(); return true; }
    if (ev.key === "ArrowLeft") { logR0 = clamp(Number((logR0 - 0.1).toFixed(1)), -11, -8); s.setValue(logR0); sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const ok = logR0 >= boundLog;
    pg.roundRect(54, 150, 386, 44, 8, pal.deep, pal.ruleStrong, 1.4);
    const boundX = 54 + ((boundLog + 11) / 3) * 386;
    pg.roundRect(54, 152, boundX - 54, 40, 6, "rgba(181, 56, 36, 0.25)");
    pg.line(boundX, 118, boundX, 224, pal.minium, 2, [5, 4]);
    pg.text(pg.L("EXCLUDED", "DESCARTADO"), 130, 134, { align: "center", size: 11, color: pal.minium });
    pg.text(pg.L("ALLOWED", "PERMITIDO"), 360, 134, { align: "center", size: 11, color: pal.verdigris });
    const mx = 54 + ((logR0 + 11) / 3) * 386;
    pg.circle(mx, 172, 11, ok ? pal.verdigris : pal.minium, pal.card, 2);
    drawPanel(pg, 476, 56, 238, 286, pg.L("DP BOUND STATUS", "LÍMITE DP"));
    pg.text(`10^${logR0.toFixed(1)}`, 595, 140, { align: "center", size: 30, font: "mono", color: ok ? pal.verdigris : pal.minium });
    pg.text("m", 595, 168, { align: "center", size: 12, color: pal.slate });
    pg.pill(ok ? pg.L("UNEXCLUDED", "NO DESCARTADO") : pg.L("RULED OUT", "DESCARTADO"), 595, 272, { align: "center", fill: ok ? pal.verdigris : pal.minium, stroke: ok ? pal.verdigris : pal.minium, color: pal.card });
  });
}

// =========================================================================
// T.07: Page-Wootters Internal Clock Stepper
// =========================================================================
function t07(pg) {
  let step = 0; // 0..4
  const labels = ["0", "1", "2", "3", "4"];
  pg.addToggleGroup({ options: labels.map((l) => ({ id: l, labelEn: `t = ${l}`, labelEs: `t = ${l}` })), value: "0", onChange: (v) => { step = Number(v); sync(); } });
  function sync() {
    const angleDeg = step * 45;
    pg.setInsight(
      `Global state is timeless, yet conditioning on clock hand t = ${step} selects one moving slice (system angle ${angleDeg}°).`,
      `El estado global no cambia, pero al leer la hora t = ${step} aparece una historia en movimiento (${angleDeg}°).`
    );
  }
  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { step = (step + 1) % 5; sync(); return true; }
    if (ev.key === "ArrowLeft") { step = (step + 4) % 5; sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const ang = -Math.PI / 2 + step * (Math.PI / 4);
    pg.circle(168, 200, 74, pal.card, pal.prussian, 2.5);
    pg.arrow(168, 200, 168 + Math.cos(ang) * 58, 200 + Math.sin(ang) * 58, pal.sienna, 3.5, 9);
    pg.text(pg.L("INTERNAL CLOCK", "RELOJ INTERNO"), 168, 304, { align: "center", size: 11, color: pal.slate });
    pg.circle(348, 200, 74, pal.card, pal.verdigris, 2.5);
    pg.arrow(348, 200, 348 + Math.cos(ang) * 58, 200 + Math.sin(ang) * 58, pal.verdigris, 3.5, 9);
    pg.text(pg.L("SYSTEM SLICE", "ESTADO DEL SISTEMA"), 348, 304, { align: "center", size: 11, color: pal.slate });
    drawPanel(pg, 476, 56, 238, 286, pg.L("CONDITIONAL TIME", "TIEMPO CONDICIONAL"));
    pg.text(`t = ${step}`, 595, 146, { align: "center", size: 38, font: "mono", color: pal.prussian });
    pg.pill(pg.L("TIMELESS WHOLE", "TODO SIN TIEMPO"), 595, 272, { align: "center", fill: pal.verdigris, stroke: pal.verdigris, color: pal.card });
  });
}

// =========================================================================
// T.08: Hawking Temperature vs. Mass
// =========================================================================
function t08(pg) {
  let massSolar = 10; // 1 .. 50 M_sun
  const s = pg.addRange({ labelEn: "Mass (M☉)", labelEs: "Masa (M☉)", min: 1, max: 50, step: 1, value: massSolar, formatValue: (v) => `${v} M☉`, onInput: (v) => { massSolar = v; sync(); } });
  function tempNk() { return 61.7 / massSolar; }
  function sync() {
    pg.setInsight(
      `At ${massSolar} solar masses, Hawking temperature is just ${tempNk().toFixed(1)} nK (nanokelvin) — T scales inversely with mass (1/M)!`,
      `Con ${massSolar} masas solares, la temperatura de Hawking es apenas ${tempNk().toFixed(1)} nK (1/M).`
    );
  }
  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { massSolar = clamp(massSolar + 2, 1, 50); s.setValue(massSolar); sync(); return true; }
    if (ev.key === "ArrowLeft") { massSolar = clamp(massSolar - 2, 1, 50); s.setValue(massSolar); sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const r = 24 + massSolar * 1.9;
    pg.circle(248, 200, r, pal.ink, massSolar < 8 ? pal.sienna : pal.prussian, 4);
    drawPanel(pg, 476, 56, 238, 286, pg.L("HAWKING TEMP", "TEMPERATURA"));
    pg.text(`${tempNk().toFixed(1)}`, 595, 140, { align: "center", size: 36, font: "mono", color: massSolar < 8 ? pal.sienna : pal.prussian });
    pg.text("nK (nanokelvin)", 595, 168, { align: "center", size: 11, color: pal.slate });
    pg.pill(pg.L("BIGGER = COLDER", "MÁS GRANDE = MÁS FRÍO"), 595, 272, { align: "center", fill: pal.prussian, stroke: pal.prussian, color: pal.card });
  });
}

// =========================================================================
// T.09: Kerr Black Hole Ringdown
// =========================================================================
function t09(pg) {
  let spin = 0.7; // 0 .. 0.95
  const s = pg.addRange({ labelEn: "Spin a/M", labelEs: "Giro a/M", min: 0, max: 0.95, step: 0.05, value: spin, formatValue: (v) => v.toFixed(2), onInput: (v) => { spin = v; sync(); } });
  function sync() {
    const damp = (1 - spin * 0.65).toFixed(2);
    pg.setInsight(
      `Spin a/M = ${spin.toFixed(2)}: higher spin lowers damping (${damp}×) so the horizon chime rings longer and sharper.`,
      `Giro a/M = ${spin.toFixed(2)}: mayor giro reduce el amortiguamiento y el eco dura más tiempo.`
    );
  }
  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { spin = clamp(Number((spin + 0.05).toFixed(2)), 0, 0.95); s.setValue(spin); sync(); return true; }
    if (ev.key === "ArrowLeft") { spin = clamp(Number((spin - 0.05).toFixed(2)), 0, 0.95); s.setValue(spin); sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();
    pg.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
    const decay = 4.2 - spin * 2.8;
    const freq = 5 + spin * 5;
    c2d.save();
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 2.6;
    c2d.beginPath();
    for (let i = 0; i <= 140; i++) {
      const u = i / 140;
      const x = 68 + u * 360;
      const y = 200 - Math.exp(-u * decay) * Math.sin(u * Math.PI * 2 * freq) * 102;
      if (i === 0) c2d.moveTo(x, y);
      else c2d.lineTo(x, y);
    }
    c2d.stroke();
    c2d.restore();
    drawPanel(pg, 476, 56, 238, 286, pg.L("RINGDOWN CHIME", "ECO DE GIRO"));
    pg.text(`${spin.toFixed(2)}`, 595, 140, { align: "center", size: 38, font: "mono", color: pal.prussian });
    pg.text("spin a/M", 595, 168, { align: "center", size: 12, color: pal.slate });
    pg.pill(spin > 0.65 ? pg.L("LONG RING", "ECO PROLONGADO") : pg.L("QUICK FADE", "ECO CORTO"), 595, 272, { align: "center", fill: pal.verdigris, stroke: pal.verdigris, color: pal.card });
  });
}

// =========================================================================
// T.10: Page Curve Turnover
// =========================================================================
function t10(pg) {
  let frac = 0.5; // 0 .. 1
  const s = pg.addRange({ labelEn: "Evaporation", labelEs: "Evaporación", min: 0, max: 1, step: 0.05, value: frac, formatValue: (v) => `${Math.round(v * 100)}%`, onInput: (v) => { frac = v; sync(); } });
  function sync() {
    const pageV = Math.min(frac, 1 - frac) * 2;
    pg.setInsight(
      `At ${Math.round(frac * 100)}% evaporated: naive Hawking entropy climbs to ${(frac * 100).toFixed(0)}%, while the unitary Page curve stands at ${(pageV * 100).toFixed(0)}%.`,
      `Al ${Math.round(frac * 100)}% de evaporación: Hawking sube a ${(frac * 100).toFixed(0)}%, mientras Page marca ${(pageV * 100).toFixed(0)}%.`
    );
  }
  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { frac = clamp(Number((frac + 0.05).toFixed(2)), 0, 1); s.setValue(frac); sync(); return true; }
    if (ev.key === "ArrowLeft") { frac = clamp(Number((frac - 0.05).toFixed(2)), 0, 1); s.setValue(frac); sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    pg.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
    pg.line(74, 296, 418, 96, pal.minium, 2.2, [6, 5]); // naive Hawking
    pg.line(74, 296, 246, 112, pal.verdigris, 3.2);
    pg.line(246, 112, 418, 296, pal.verdigris, 3.2);
    const px = 74 + frac * 344;
    const py = 296 - Math.min(frac, 1 - frac) * 2 * 184;
    pg.circle(px, py, 8, pal.verdigris, pal.card, 2);
    pg.text(pg.L("PAGE TIME", "TIEMPO DE PAGE"), 246, 98, { align: "center", size: 11, color: pal.verdigris });
    drawPanel(pg, 476, 56, 238, 286, pg.L("PAGE CURVE", "CURVA DE PAGE"));
    pg.text(`${Math.round(frac * 100)}%`, 595, 140, { align: "center", size: 36, font: "mono", color: pal.prussian });
    pg.text(pg.L("evaporated", "evaporado"), 595, 168, { align: "center", size: 12, color: pal.slate });
    pg.pill(frac > 0.5 ? pg.L("INFO RETURNING", "INFO REGRESA") : pg.L("ENTROPY RISING", "ENTROPÍA SUBE"), 595, 272, { align: "center", fill: frac > 0.5 ? pal.verdigris : pal.sienna, stroke: frac > 0.5 ? pal.verdigris : pal.sienna, color: pal.card });
  });
}

// =========================================================================
// T.11: Einselection & Off-Diagonal Decoherence
// =========================================================================
function t11(pg) {
  let gamma = 0.6; // 0 .. 1
  const s = pg.addRange({ labelEn: "Env Coupling", labelEs: "Acoplamiento", min: 0, max: 1, step: 0.05, value: gamma, formatValue: (v) => `${Math.round(v * 100)}%`, onInput: (v) => { gamma = v; sync(); } });
  function sync() {
    const off = Math.round((1 - gamma) * 100);
    pg.setInsight(
      `With ${Math.round(gamma * 100)}% coupling, diagonal pointer states remain 100% crisp while off-diagonal ghosts fade to ${off}%.`,
      `Con ${Math.round(gamma * 100)}% de contacto, los estados clásicos siguen firmes y la coherencia baja a ${off}%.`
    );
  }
  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { gamma = clamp(Number((gamma + 0.05).toFixed(2)), 0, 1); s.setValue(gamma); sync(); return true; }
    if (ev.key === "ArrowLeft") { gamma = clamp(Number((gamma - 0.05).toFixed(2)), 0, 1); s.setValue(gamma); sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();
    const ox = 148;
    const oy = 100;
    const sz = 96;
    const offA = clamp(1 - gamma, 0.04, 1);
    [[0, 0, 1, pal.prussian], [1, 1, 1, pal.prussian], [0, 1, offA, pal.sienna], [1, 0, offA, pal.sienna]].forEach(([r, c, a, col]) => {
      c2d.save();
      c2d.globalAlpha = a;
      pg.roundRect(ox + c * (sz + 12), oy + r * (sz + 12), sz, sz, 10, col, pal.card, 1.5);
      c2d.restore();
    });
    drawPanel(pg, 476, 56, 238, 286, pg.L("COHERENCE LEFT", "COHERENCIA"));
    pg.text(`${Math.round((1 - gamma) * 100)}%`, 595, 140, { align: "center", size: 38, font: "mono", color: gamma > 0.7 ? pal.verdigris : pal.sienna });
    pg.pill(gamma > 0.7 ? pg.L("CLASSICAL POINTERS", "ESTADOS CLÁSICOS") : pg.L("SUPERPOSED", "SUPERPOSICIÓN"), 595, 272, { align: "center", fill: pal.prussian, stroke: pal.prussian, color: pal.card });
  });
}

// =========================================================================
// T.12: Two Clocks Sharing One Signal
// =========================================================================
function t12(pg) {
  let coupling = 0.7; // 0 .. 1
  const s = pg.addRange({ labelEn: "Shared Pulse", labelEs: "Pulso Común", min: 0, max: 1, step: 0.05, value: coupling, formatValue: (v) => `${Math.round(v * 100)}%`, onInput: (v) => { coupling = v; sync(); } });
  function sync() {
    pg.setInsight(
      `Shared pulse strength ${Math.round(coupling * 100)}%: two separate clocks drift in lockstep when the same potential sweeps across both.`,
      `Pulso común al ${Math.round(coupling * 100)}%: ambos relojes derivan al unísono al cruzar el mismo potencial.`
    );
  }
  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { coupling = clamp(Number((coupling + 0.05).toFixed(2)), 0, 1); s.setValue(coupling); sync(); return true; }
    if (ev.key === "ArrowLeft") { coupling = clamp(Number((coupling - 0.05).toFixed(2)), 0, 1); s.setValue(coupling); sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();
    pg.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
    const drawTrace = (y0, col, sign) => {
      c2d.save();
      c2d.strokeStyle = col;
      c2d.lineWidth = 2.6;
      c2d.beginPath();
      for (let i = 0; i <= 80; i++) {
        const u = i / 80;
        const bump = Math.exp(-Math.pow((u - 0.5) / 0.12, 2)) * 52 * coupling;
        const x = 68 + u * 360;
        const y = y0 - sign * bump;
        if (i === 0) c2d.moveTo(x, y);
        else c2d.lineTo(x, y);
      }
      c2d.stroke();
      c2d.restore();
    };
    drawTrace(164, pal.prussian, 1);
    drawTrace(278, pal.verdigris, 1);
    drawPanel(pg, 476, 56, 238, 286, pg.L("CORRELATION", "CORRELACIÓN"));
    pg.text(`${Math.round(coupling * 100)}%`, 595, 140, { align: "center", size: 38, font: "mono", color: pal.verdigris });
    pg.pill(coupling > 0.2 ? pg.L("COUPLED BLIP", "SEÑAL ACOPLADA") : pg.L("NOISE ONLY", "SOLO RUIDO"), 595, 272, { align: "center", fill: pal.verdigris, stroke: pal.verdigris, color: pal.card });
  });
}

// =========================================================================
// T.13: Infrared Gravitational Memory
// =========================================================================
function t13(pg) {
  let mem = 0.6; // 0 .. 1
  const s = pg.addRange({ labelEn: "Memory Offset", labelEs: "Memoria IR", min: 0, max: 1, step: 0.05, value: mem, formatValue: (v) => `${Math.round(v * 100)}%`, onInput: (v) => { mem = v; sync(); } });
  function sync() {
    pg.setInsight(
      `After the burst passes, a permanent ${Math.round(mem * 100)}% stretch remains — infrared geometry records what happened.`,
      `Tras pasar el pulso, permanece un estiramiento del ${Math.round(mem * 100)}%: la geometría conserva memoria.`
    );
  }
  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { mem = clamp(Number((mem + 0.05).toFixed(2)), 0, 1); s.setValue(mem); sync(); return true; }
    if (ev.key === "ArrowLeft") { mem = clamp(Number((mem - 0.05).toFixed(2)), 0, 1); s.setValue(mem); sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    const c2d = pg.c2d;
    pg.clear();
    pg.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
    c2d.save();
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 3;
    c2d.beginPath();
    for (let i = 0; i <= 100; i++) {
      const u = i / 100;
      const step = 1 / (1 + Math.exp(-(u - 0.5) * 18));
      const burst = Math.exp(-Math.pow((u - 0.5) / 0.08, 2)) * Math.sin((u - 0.5) * 40) * 0.4;
      const x = 68 + u * 360;
      const y = 266 - (step * mem + burst) * 116;
      if (i === 0) c2d.moveTo(x, y);
      else c2d.lineTo(x, y);
    }
    c2d.stroke();
    c2d.restore();
    drawPanel(pg, 476, 56, 238, 286, pg.L("FINAL OFFSET", "MEMORIA FINAL"));
    pg.text(`${Math.round(mem * 100)}%`, 595, 140, { align: "center", size: 38, font: "mono", color: pal.verdigris });
    pg.pill(pg.L("PERMANENT SHIFT", "HUELLA PERMANENTE"), 595, 272, { align: "center", fill: pal.verdigris, stroke: pal.verdigris, color: pal.card });
  });
}

export const PLAYGROUNDS = { t01, t02, t03, t04, t05, t06, t07, t08, t09, t10, t11, t12, t13 };
