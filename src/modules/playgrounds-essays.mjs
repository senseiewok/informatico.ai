/**
 * @module playgrounds-essays
 * Phenomenon-first interactive playgrounds for Informatico.ai Cross-Scale Essays (Law 24).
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

function makeBarPlay(pg, cfg) {
  let v = cfg.init;
  const s = pg.addRange({
    labelEn: cfg.labelEn,
    labelEs: cfg.labelEs,
    min: cfg.min,
    max: cfg.max,
    step: cfg.step,
    value: v,
    formatValue: cfg.fmt,
    onInput: (nv) => { v = nv; sync(); },
  });
  function sync() {
    const [en, es] = cfg.insight(v);
    pg.setInsight(en, es);
  }
  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { v = clamp(Number((v + cfg.step).toFixed(3)), cfg.min, cfg.max); s.setValue(v); sync(); return true; }
    if (ev.key === "ArrowLeft") { v = clamp(Number((v - cfg.step).toFixed(3)), cfg.min, cfg.max); s.setValue(v); sync(); return true; }
    return false;
  });
  sync();
  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    cfg.draw(pg, v, pal);
  });
}

function eBarriers(pg) {
  makeBarPlay(pg, {
    init: 0.7, min: 0.3, max: 1.0, step: 0.05, labelEn: "Pore Radius r", labelEs: "Radio Poro r", fmt: (v) => `${Math.round(v * 100)}%`,
    insight: (r) => [
      `At ${Math.round(r * 100)}% radius, Poiseuille flow drops to ${(Math.pow(r, 4) * 100).toFixed(1)}% (∝ r⁴) while transit lag stretches ${(1 / (r * r)).toFixed(1)}×.`,
      `Al ${Math.round(r * 100)}% de radio, el flujo cae a ${(Math.pow(r, 4) * 100).toFixed(1)}% (∝ r⁴) y el retardo sube ${(1 / (r * r)).toFixed(1)}×.`,
    ],
    draw: (p, r, pal) => {
      const flow = Math.pow(r, 4);
      p.roundRect(48, 86, 396, 224, 10, pal.card, pal.ruleStrong, 1.3);
      const gap = 24 + r * 68;
      p.roundRect(78, 104, 336, 92 - gap / 2, 4, pal.graphite);
      p.roundRect(78, 204 + gap / 2, 336, 92 - gap / 2, 4, pal.graphite);
      p.roundRect(78, 198 - gap / 2, 336 * flow, gap, 6, pal.prussian);
      drawPanel(p, 476, 56, 238, 286, p.L("FLOW (r⁴)", "FLUJO (r⁴)"));
      p.text(`${(flow * 100).toFixed(1)}%`, 595, 146, { align: "center", size: 34, font: "mono", color: flow < 0.3 ? pal.minium : pal.verdigris });
      p.pill(flow < 0.3 ? p.L("THROTTLED", "ESTRANGULADO") : p.L("OPEN FLOW", "FLUJO ABIERTO"), 595, 272, { align: "center", fill: flow < 0.3 ? pal.minium : pal.verdigris, stroke: flow < 0.3 ? pal.minium : pal.verdigris, color: pal.card });
    },
  });
}

function eCoupled(pg) {
  makeBarPlay(pg, {
    init: 0.35, min: 0.05, max: 0.65, step: 0.05, labelEn: "Lock Tightness", labelEs: "Cierre", fmt: (v) => `${Math.round(v * 100)}%`,
    insight: (v) => {
      const band = Math.max(0, 1 - 2 * v);
      return [
        band > 0.01 ? `Surviving feasible window: ${Math.round(band * 100)}% wide — both coupled locks hold simultaneously.` : "No overlap left! Tightening both locks past 50% closes the feasible window completely.",
        band > 0.01 ? `Ventana válida: ${Math.round(band * 100)}% — ambos candados se cumplen a la vez.` : "¡Sin intersección! Apretar ambos candados más del 50% cierra la ventana.",
      ];
    },
    draw: (p, v, pal) => {
      const w = 396;
      const x0 = 48;
      p.roundRect(x0, 150, w, 56, 8, pal.deep, pal.ruleStrong, 1.3);
      p.roundRect(x0, 152, w * v, 52, 6, pal.minium);
      p.roundRect(x0 + w * (1 - v), 152, w * v, 52, 6, pal.prussian);
      const band = Math.max(0, 1 - 2 * v);
      if (band > 0) p.roundRect(x0 + w * v, 152, w * band, 52, 4, pal.verdigris);
      drawPanel(p, 476, 56, 238, 286, p.L("SAFE WINDOW", "VENTANA SEGURA"));
      p.text(`${Math.round(band * 100)}%`, 595, 146, { align: "center", size: 38, font: "mono", color: band > 0 ? pal.verdigris : pal.minium });
      p.pill(band > 0 ? p.L("FEASIBLE", "VIABLE") : p.L("EMPTY SET", "VACÍO"), 595, 272, { align: "center", fill: band > 0 ? pal.verdigris : pal.minium, stroke: band > 0 ? pal.verdigris : pal.minium, color: pal.card });
    },
  });
}

function eCycle(pg) {
  makeBarPlay(pg, {
    init: 1.5, min: 0.0, max: 4.0, step: 0.2, labelEn: "Affinity A", labelEs: "Afinidad A", fmt: (v) => v.toFixed(1),
    insight: (a) => {
      const rect = Math.tanh(a / 2);
      return [
        `At cycle affinity A = ${a.toFixed(1)}, forward bias reaches ${Math.round(rect * 100)}% (equilibrium at A = 0 has zero net flow).`,
        `Con afinidad A = ${a.toFixed(1)}, el sesgo directo llega a ${Math.round(rect * 100)}%.`,
      ];
    },
    draw: (p, a, pal) => {
      const rect = Math.tanh(a / 2);
      p.circle(246, 200, 92, pal.card, pal.prussian, 2.5);
      p.arrow(246 + 92, 190, 246 + 92, 190 + 36 * Math.max(0.15, rect), pal.verdigris, 4, 10);
      p.text(`A = ${a.toFixed(1)}`, 246, 204, { align: "center", size: 22, font: "mono", color: pal.ink });
      drawPanel(p, 476, 56, 238, 286, p.L("DIRECTIONALITY", "DIRECCIÓN"));
      p.text(`${Math.round(rect * 100)}%`, 595, 146, { align: "center", size: 36, font: "mono", color: pal.verdigris });
      p.pill(a < 0.2 ? p.L("EQUILIBRIUM", "EQUILIBRIO") : p.L("DRIVEN GATE", "COMPUERTA ACTIVA"), 595, 272, { align: "center", fill: a < 0.2 ? pal.slate : pal.verdigris, stroke: a < 0.2 ? pal.slate : pal.verdigris, color: pal.card });
    },
  });
}

function eDamping(pg) {
  makeBarPlay(pg, {
    init: 0.45, min: 0.1, max: 1.5, step: 0.05, labelEn: "Damping ζ", labelEs: "Amort. ζ", fmt: (v) => v.toFixed(2),
    insight: (z) => [
      `At ζ = ${z.toFixed(2)}, resonance peak drops while high-frequency isolation above √2 gets worse — the damping crossover!`,
      `Con ζ = ${z.toFixed(2)}, baja la resonancia pero empeora el aislamiento por encima de √2.`,
    ],
    draw: (p, z, pal) => {
      const c2d = p.c2d;
      p.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
      c2d.save();
      c2d.strokeStyle = pal.prussian;
      c2d.lineWidth = 2.6;
      c2d.beginPath();
      for (let i = 0; i <= 100; i++) {
        const r = 0.2 + (i / 100) * 2.6;
        const num = Math.sqrt(1 + Math.pow(2 * z * r, 2));
        const den = Math.sqrt(Math.pow(1 - r * r, 2) + Math.pow(2 * z * r, 2));
        const T = clamp(num / den, 0, 3.2);
        const x = 68 + (i / 100) * 360;
        const y = 312 - (T / 3.2) * 224;
        if (i === 0) c2d.moveTo(x, y);
        else c2d.lineTo(x, y);
      }
      c2d.stroke();
      c2d.restore();
      const crossX = 68 + ((Math.SQRT2 - 0.2) / 2.6) * 360;
      p.line(crossX, 88, crossX, 318, pal.minium, 1.8, [5, 4]);
      p.text("√2", crossX, 332, { align: "center", size: 11, font: "mono", color: pal.minium });
      drawPanel(p, 476, 56, 238, 286, p.L("DAMPING ζ", "AMORTIGUAMIENTO"));
      p.text(z.toFixed(2), 595, 146, { align: "center", size: 38, font: "mono", color: pal.prussian });
      p.pill(z < 0.7 ? p.L("UNDERDAMPED", "SUBAMORTIGUADO") : p.L("HEAVY DAMP", "ALTO FRENO"), 595, 272, { align: "center", fill: z < 0.7 ? pal.sienna : pal.verdigris, stroke: z < 0.7 ? pal.sienna : pal.verdigris, color: pal.card });
    },
  });
}

function eDerived(pg) {
  makeBarPlay(pg, {
    init: 6, min: 0, max: 20, step: 1, labelEn: "Input Error %", labelEs: "Error Dato %", fmt: (v) => `${v}%`,
    insight: (err) => [
      `Kernel precision is 10⁻¹⁵, yet output uncertainty still sits at ±${err}% because exact math propagates measured error bars.`,
      `Aunque el kernel calcula con 10⁻¹⁵, el resultado conserva ±${err}% de incertidumbre del dato medido.`,
    ],
    draw: (p, err, pal) => {
      p.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
      p.roundRect(84, 150, 328, 34, 6, pal.deep);
      const bw = Math.max(8, (err / 20) * 320);
      p.roundRect(248 - bw / 2, 146, bw, 42, 6, err > 10 ? pal.minium : pal.sienna);
      p.line(248, 120, 248, 214, pal.verdigris, 3);
      p.text(p.L("GREEN: EXACT KERNEL · BAR: MEASURED ERROR", "VERDE: KERNEL · BARRA: ERROR MEDIDO"), 248, 250, { align: "center", size: 11, color: pal.slate });
      drawPanel(p, 476, 56, 238, 286, p.L("TRUE ERROR BAR", "INCERTIDUMBRE"));
      p.text(`±${err}%`, 595, 146, { align: "center", size: 36, font: "mono", color: err > 10 ? pal.minium : pal.sienna });
      p.pill(p.L("DERIVED ≠ MEASURED", "DERIVADO ≠ MEDIDO"), 595, 272, { align: "center", fill: pal.prussian, stroke: pal.prussian, color: pal.card });
    },
  });
}

function eLag(pg) {
  makeBarPlay(pg, {
    init: 1.5, min: 0.5, max: 3.0, step: 0.1, labelEn: "Thickness L", labelEs: "Espesor L", fmt: (v) => `${v.toFixed(1)}×`,
    insight: (L) => [
      `At L = ${L.toFixed(1)}×, steady resistance grows ${L.toFixed(1)}×, while arrival lag jumps ${(L * L).toFixed(2)}× (∝ L²)!`,
      `Con L = ${L.toFixed(1)}×, la resistencia crece ${L.toFixed(1)}× pero el retardo salta ${(L * L).toFixed(2)}× (∝ L²).`,
    ],
    draw: (p, L, pal) => {
      p.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
      p.text(p.L("LINEAR RESISTANCE (L)", "RESISTENCIA (L)"), 78, 128, { size: 12, color: pal.ink });
      p.roundRect(78, 140, (L / 3) * 330, 32, 6, pal.prussian);
      p.text(p.L("ARRIVAL LAG (L²)", "RETARDO (L²)"), 78, 218, { size: 12, color: pal.ink });
      p.roundRect(78, 230, ((L * L) / 9) * 330, 32, 6, pal.minium);
      drawPanel(p, 476, 56, 238, 286, p.L("LAG FACTOR", "FACTOR L²"));
      p.text(`${(L * L).toFixed(2)}×`, 595, 146, { align: "center", size: 34, font: "mono", color: pal.minium });
      p.pill(p.L("SQUARE-LENGTH LAG", "ESCALA L²"), 595, 272, { align: "center", fill: pal.minium, stroke: pal.minium, color: pal.card });
    },
  });
}

function eEmbedding(pg) {
  makeBarPlay(pg, {
    init: 24, min: 0, max: 96, step: 4, labelEn: "Inner Shift", labelEs: "Desplaz.", fmt: (v) => `${v} px`,
    insight: (dx) => {
      const hit = dx >= 44;
      return [
        hit ? "Self-intersection! Both rings stay watertight, yet the inner loop punches right through the outer shell." : "Clear embedded spacing — watertight and non-overlapping.",
        hit ? "¡Auto-intersección! Ambos anillos siguen cerrados, pero el interno atraviesa el externo." : "Espacio libre — hermético y sin cruce.",
      ];
    },
    draw: (p, dx, pal) => {
      const hit = dx >= 44;
      p.circle(236, 200, 96, null, pal.prussian, 4);
      p.circle(236 + dx, 200, 52, null, hit ? pal.minium : pal.verdigris, 4);
      drawPanel(p, 476, 56, 238, 286, p.L("CLEARANCE", "HOLGURA"));
      p.text(`${Math.max(0, 44 - dx)}`, 595, 146, { align: "center", size: 38, font: "mono", color: hit ? pal.minium : pal.verdigris });
      p.pill(hit ? p.L("INTERSECTING", "CON CRUCE") : p.L("EMBEDDED OK", "SIN CRUCE"), 595, 272, { align: "center", fill: hit ? pal.minium : pal.verdigris, stroke: hit ? pal.minium : pal.verdigris, color: pal.card });
    },
  });
}

function makeGateSieve(pg, total) {
  makeBarPlay(pg, {
    init: Math.min(2, total), min: 1, max: total, step: 1, labelEn: "Active Gates", labelEs: "Compuertas", fmt: (v) => `${v}/${total}`,
    insight: (g) => {
      const pct = Math.pow(0.58, g) * 100;
      return [
        `Passing ${g} independent gates leaves just ${pct.toFixed(1)}% of the initial parameter space standing.`,
        `Pasar ${g} compuertas independientes deja solo ${pct.toFixed(1)}% del espacio inicial.`,
      ];
    },
    draw: (p, g, pal) => {
      const pct = Math.pow(0.58, g);
      p.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
      for (let i = 0; i < total; i++) {
        const x = 74 + i * (348 / total);
        const w = (348 / total) - 8;
        const active = i < g;
        p.roundRect(x, 128, w, 140, 6, active ? pal.verdigris : pal.deep, active ? pal.verdigris : pal.rule, 1.2);
        p.text(`G${i + 1}`, x + w / 2, 198, { align: "center", baseline: "middle", size: 12, font: "mono", color: active ? pal.card : pal.slate });
      }
      drawPanel(p, 476, 56, 238, 286, p.L("SURVIVING AREA", "ÁREA VIABLE"));
      p.text(`${(pct * 100).toFixed(1)}%`, 595, 146, { align: "center", size: 34, font: "mono", color: pal.verdigris });
      p.pill(`${g}/${total} GATES`, 595, 272, { align: "center", fill: pal.prussian, stroke: pal.prussian, color: pal.card });
    },
  });
}

function eIslands(pg) {
  makeBarPlay(pg, {
    init: 0.5, min: 0, max: 1, step: 0.05, labelEn: "Progress", labelEs: "Avance", fmt: (v) => `${Math.round(v * 100)}%`,
    insight: (u) => [
      `At ${Math.round(u * 100)}%: unchecked climbs, island bends back down, and conditioned survival filters the upper tail.`,
      `Al ${Math.round(u * 100)}%: una sube sin freno, la isla baja y el filtrado recorta la cola.`,
    ],
    draw: (p, u, pal) => {
      p.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
      p.line(74, 298, 420, 96, pal.minium, 2.2, [6, 4]);
      p.line(74, 298, 247, 128, pal.verdigris, 3);
      p.line(247, 128, 420, 298, pal.verdigris, 3);
      p.line(74, 298, 420, 210, pal.prussian, 2.5);
      p.circle(74 + u * 346, 298 - Math.min(u, 1 - u) * 2 * 170, 7, pal.verdigris, pal.card, 2);
      drawPanel(p, 476, 56, 238, 286, p.L("CURVE STAGE", "ETAPA"));
      p.text(`${Math.round(u * 100)}%`, 595, 146, { align: "center", size: 36, font: "mono", color: pal.prussian });
      p.pill(u > 0.5 ? p.L("TURNOVER", "GIRO") : p.L("RISING", "SUBIENDO"), 595, 272, { align: "center", fill: u > 0.5 ? pal.verdigris : pal.sienna, stroke: u > 0.5 ? pal.verdigris : pal.sienna, color: pal.card });
    },
  });
}

function eParallel(pg) {
  makeBarPlay(pg, {
    init: 0.4, min: 0.05, max: 1.0, step: 0.05, labelEn: "Bath Noise", labelEs: "Ruido Térm.", fmt: (v) => `${Math.round(v * 100)}%`,
    insight: (n) => [
      n <= 0.45 ? "Cryogenic quietness achieved — thermal noise sits below the signal window." : "Too warm! Thermal jitter buries the subtle parallel-horizon signal.",
      n <= 0.45 ? "Quietud criogénica — el ruido térmico queda bajo la señal." : "Demasiado calor — el ruido tapa la señal.",
    ],
    draw: (p, n, pal) => {
      const ok = n <= 0.45;
      p.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
      p.line(74, 200, 420, 200, pal.verdigris, 2.2, [6, 4]);
      const h = n * 220;
      p.roundRect(170, 312 - h, 152, h, 8, ok ? pal.prussian : pal.minium);
      drawPanel(p, 476, 56, 238, 286, p.L("SIGNAL WINDOW", "VENTANA"));
      p.text(`${Math.round(n * 100)}%`, 595, 146, { align: "center", size: 36, font: "mono", color: ok ? pal.verdigris : pal.minium });
      p.pill(ok ? p.L("WINDOW OPEN", "VENTANA ABIERTA") : p.L("BURIED IN NOISE", "TAPADA"), 595, 272, { align: "center", fill: ok ? pal.verdigris : pal.minium, stroke: ok ? pal.verdigris : pal.minium, color: pal.card });
    },
  });
}

function eMesoscopic(pg) {
  makeBarPlay(pg, {
    init: 0.5, min: 0.1, max: 1.0, step: 0.05, labelEn: "Particle Size", labelEs: "Tamaño", fmt: (v) => `${Math.round(v * 100)}%`,
    insight: (s) => [
      s < 0.35 ? "Quantum-dominated regime: thermal kicks and wave spread rule." : s > 0.7 ? "Classical regime: gravity dominates smoothly." : "Mesoscopic middle ground: both regimes fight side by side!",
      s < 0.35 ? "Régimen cuántico: domina la agitación térmica." : s > 0.7 ? "Régimen clásico: domina la gravedad." : "Escala intermedia: ambos compiten.",
    ],
    draw: (p, s, pal) => {
      p.circle(246, 200, 18 + s * 84, pal.prussian, pal.card, 2.5);
      drawPanel(p, 476, 56, 238, 286, p.L("SCALE REGIME", "RÉGIMEN"));
      p.text(`${Math.round(s * 100)}%`, 595, 146, { align: "center", size: 36, font: "mono", color: pal.prussian });
      p.pill(s < 0.35 ? "QUANTUM" : s > 0.7 ? "CLASSICAL" : "MESOSCOPIC", 595, 272, { align: "center", fill: pal.verdigris, stroke: pal.verdigris, color: pal.card });
    },
  });
}

function eWitness(pg) {
  makeBarPlay(pg, {
    init: 0.65, min: 0.1, max: 1.0, step: 0.05, labelEn: "Fidelity", labelEs: "Fidelidad", fmt: (v) => `${Math.round(v * 100)}%`,
    insight: (f) => [
      f > 0.5 ? `Fidelity ${Math.round(f * 100)}% clears the 50% classical ceiling — entanglement witness fires!` : `Fidelity ${Math.round(f * 100)}% stays below 50% — classical mixtures can imitate it.`,
      f > 0.5 ? `Fidelidad ${Math.round(f * 100)}% supera el 50% clásico.` : `Fidelidad ${Math.round(f * 100)}% queda bajo el límite clásico.`,
    ],
    draw: (p, f, pal) => {
      const ok = f > 0.5;
      p.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
      p.line(248, 88, 248, 308, pal.minium, 2, [5, 4]);
      p.roundRect(74, 172, f * 348, 52, 8, ok ? pal.verdigris : pal.sienna);
      drawPanel(p, 476, 56, 238, 286, p.L("WITNESS", "TESTIGO"));
      p.text(`${Math.round(f * 100)}%`, 595, 146, { align: "center", size: 36, font: "mono", color: ok ? pal.verdigris : pal.sienna });
      p.pill(ok ? p.L("ABOVE CEILING", "SOBRE TECHO") : p.L("CLASSICAL BAND", "ZONA CLÁSICA"), 595, 272, { align: "center", fill: ok ? pal.verdigris : pal.sienna, stroke: ok ? pal.verdigris : pal.sienna, color: pal.card });
    },
  });
}

function ePorosity(pg) {
  makeBarPlay(pg, {
    init: 0.45, min: 0.15, max: 1.0, step: 0.05, labelEn: "Throat Pinch", labelEs: "Garganta", fmt: (v) => `${Math.round(v * 100)}%`,
    insight: (t) => [
      `Average porosity barely moves (~${Math.round(70 + t * 15)}%), yet pinching one series throat slashes net flow to ${Math.round(t * t * 100)}%!`,
      `La porosidad media casi no cambia (~${Math.round(70 + t * 15)}%), pero el flujo cae a ${Math.round(t * t * 100)}%.`,
    ],
    draw: (p, t, pal) => {
      p.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
      p.roundRect(74, 144, 110, 112, 8, pal.prussian);
      const th = 22 + t * 90;
      p.roundRect(184, 200 - th / 2, 128, th, 6, t < 0.4 ? pal.minium : pal.verdigris);
      p.roundRect(312, 144, 110, 112, 8, pal.prussian);
      drawPanel(p, 476, 56, 238, 286, p.L("NET FLOW", "FLUJO NETO"));
      p.text(`${Math.round(t * t * 100)}%`, 595, 146, { align: "center", size: 36, font: "mono", color: t < 0.4 ? pal.minium : pal.verdigris });
      p.pill(t < 0.4 ? p.L("CHOKE POINT", "CUELLO") : p.L("OPEN THROAT", "ABIERTO"), 595, 272, { align: "center", fill: t < 0.4 ? pal.minium : pal.verdigris, stroke: t < 0.4 ? pal.minium : pal.verdigris, color: pal.card });
    },
  });
}

function eSchur(pg) {
  makeBarPlay(pg, {
    init: 0.4, min: -1.0, max: 1.0, step: 0.1, labelEn: "Baseline Drift", labelEs: "Deriva Base", fmt: (v) => `${v >= 0 ? "+" : ""}${v.toFixed(1)}`,
    insight: (d) => [
      `Even with ${d >= 0 ? "+" : ""}${d.toFixed(1)} baseline drift, the 3-point difference cancels the nuisance offset and recovers the true slope!`,
      `Incluso con deriva de ${d >= 0 ? "+" : ""}${d.toFixed(1)}, la diferencia de 3 puntos recupera la pendiente exacta.`,
    ],
    draw: (p, d, pal) => {
      p.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
      p.line(74, 278, 420, 128, pal.verdigris, 2.5, [6, 4]);
      p.line(74, 278 - d * 55, 420, 128 - d * 55, pal.minium, 3);
      drawPanel(p, 476, 56, 238, 286, p.L("TRUE SLOPE", "PENDIENTE REAL"));
      p.text("1.00", 595, 146, { align: "center", size: 38, font: "mono", color: pal.verdigris });
      p.pill(p.L("DRIFT CANCELLED", "DERIVA CANCELADA"), 595, 272, { align: "center", fill: pal.verdigris, stroke: pal.verdigris, color: pal.card });
    },
  });
}

function eTensegrity(pg) {
  makeBarPlay(pg, {
    init: 5, min: 2, max: 6, step: 1, labelEn: "Struts / Edges", labelEs: "Barras", fmt: (v) => `${v}/6`,
    insight: (m) => {
      const zeroModes = Math.max(0, 5 - m);
      return [
        zeroModes === 0 ? `With ${m} bars on a 4-node frame, zero floppy modes remain — rigid structure!` : `${zeroModes} floppy zero mode(s) left — add diagonal bracing until it locks rigid!`,
        zeroModes === 0 ? `Con ${m} barras el marco queda rígido — 0 modos libres.` : `Quedan ${zeroModes} modo(s) libres — añade diagonales.`,
      ];
    },
    draw: (p, m, pal) => {
      const pts = [[148, 122], [344, 122], [344, 278], [148, 278]];
      const edges = [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2], [1, 3]];
      edges.slice(0, m).forEach(([a, b]) => p.line(pts[a][0], pts[a][1], pts[b][0], pts[b][1], m >= 5 ? pal.verdigris : pal.prussian, 3.5));
      pts.forEach(([x, y]) => p.circle(x, y, 8, pal.sienna, pal.card, 2));
      const zm = Math.max(0, 5 - m);
      drawPanel(p, 476, 56, 238, 286, p.L("ZERO MODES", "MODOS CERO"));
      p.text(`${zm}`, 595, 146, { align: "center", size: 42, font: "mono", color: zm === 0 ? pal.verdigris : pal.minium });
      p.pill(zm === 0 ? p.L("RIGID FRAME", "RÍGIDO") : p.L("FLOPPY", "MÓVIL"), 595, 272, { align: "center", fill: zm === 0 ? pal.verdigris : pal.minium, stroke: zm === 0 ? pal.verdigris : pal.minium, color: pal.card });
    },
  });
}

function eImpedanceBragg(pg) {
  makeBarPlay(pg, {
    init: 5.0, min: 0.5, max: 10.0, step: 0.5, labelEn: "Layer Z_m (Z₁=1, Z₂=9)", labelEs: "Capa Z_m (Z₁=1, Z₂=9)", fmt: (v) => v.toFixed(1),
    insight: (zm) => {
      const z2 = zm * zm;
      const trans = (36 * z2) / ((z2 + 9) * (z2 + 9));
      const refl = 1 - trans;
      const pctT = (trans * 100).toFixed(1);
      const pctR = (refl * 100).toFixed(1);
      if (Math.abs(zm - 3.0) < 0.05) {
        return [
          `At geometric mean Z_m = 3.0, both boundary echoes cancel: 100.0% transmitted, 0.0% reflected (up from 36.0% bare)!`,
          `En la media geométrica Z_m = 3.0, ambos ecos se cancelan: 100.0% transmitido y 0.0% reflejado (desde 36.0%).`,
        ];
      }
      if (Math.abs(zm - 1.0) < 0.05 || Math.abs(zm - 9.0) < 0.05) {
        return [
          `At endpoint Z_m = ${zm.toFixed(1)}, transmission stays 36.0% (64.0% reflected) — identical to the bare boundary; improvement requires 1 < Z_m < 9.`,
          `En el borde Z_m = ${zm.toFixed(1)}, la transmisión queda en 36.0% (64.0% reflejado), igual que sin capa; mejorar exige 1 < Z_m < 9.`,
        ];
      }
      if (zm < 1.0 || zm > 9.0) {
        return [
          `Outside (1, 9), Z_m = ${zm.toFixed(1)} drops transmission to ${pctT}% (${pctR}% reflected) — worse than the 36.0% bare boundary!`,
          `Fuera de (1, 9), Z_m = ${zm.toFixed(1)} baja la transmisión a ${pctT}% (${pctR}% reflejado), peor que el 36.0% sin capa.`,
        ];
      }
      return [
        `At Z_m = ${zm.toFixed(1)} (quarter-wave), transmission reaches ${pctT}% with ${pctR}% still reflected — slide to 3.0 for full match.`,
        `Con Z_m = ${zm.toFixed(1)} en cuarto de onda pasan ${pctT}% y rebotan ${pctR}% — desliza hacia 3.0 para ajuste total.`,
      ];
    },
    draw: (p, zm, pal) => {
      const z2 = zm * zm;
      const trans = (36 * z2) / ((z2 + 9) * (z2 + 9));
      const refl = 1 - trans;
      p.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
      p.roundRect(70, 96, 104, 206, 6, pal.surface, pal.rule, 1);
      p.roundRect(174, 96, 128, 206, 6, Math.abs(zm - 3.0) < 0.05 ? pal.verdigris : (zm < 1.0 || zm > 9.0 ? pal.minium : pal.prussian), pal.ink, 1.5);
      p.roundRect(302, 96, 124, 206, 6, pal.surface, pal.rule, 1);
      p.text("Z₁=1", 122, 120, { align: "center", size: 12, font: "mono", color: pal.ink });
      p.text(`Z_m=${zm.toFixed(1)}`, 238, 120, { align: "center", size: 12, font: "mono", color: pal.card });
      p.text("Z₂=9", 364, 120, { align: "center", size: 12, font: "mono", color: pal.ink });
      p.roundRect(80, 178, Math.max(8, refl * 84), 24, 4, pal.minium);
      p.roundRect(312, 178, Math.max(8, trans * 104), 24, 4, pal.verdigris);
      p.text(`R ${(refl * 100).toFixed(0)}%`, 122, 226, { readout: ["Reflected", "Reflejado"], align: "center", size: 11, font: "mono", color: pal.minium });
      p.text(`T ${(trans * 100).toFixed(0)}%`, 364, 226, { readout: ["Transmitted", "Transmitido"], align: "center", size: 11, font: "mono", color: pal.verdigris });
      drawPanel(p, 476, 56, 238, 286, p.L("TRANSMITTED", "TRANSMITIDO"));
      const sameAsBare = Math.abs(trans - 0.36) < 1e-9;
      const col = trans >= 0.99 ? pal.verdigris : (trans < 0.36 - 1e-9 ? pal.minium : (sameAsBare ? pal.prussian : pal.sienna));
      p.text(`${(trans * 100).toFixed(1)}%`, 595, 146, { align: "center", size: 34, font: "mono", color: col });
      const tag = trans >= 0.99
        ? p.L("ZERO REFLECTION", "REFLEJO NULO")
        : (trans < 0.36 - 1e-9
          ? p.L("WORSE THAN BARE", "PEOR QUE SIN CAPA")
          : (sameAsBare ? p.L("SAME AS BARE", "IGUAL SIN CAPA") : p.L("PARTIAL MATCH", "AJUSTE PARCIAL")));
      p.pill(tag, 595, 272, { align: "center", fill: col, stroke: col, color: pal.card });
    },
  });
}

function eHowToTrustThis(pg) {
  let diamNm = 85; // 50..180 nm vs 110 nm pore cutoff
  let defect = "clean"; // "clean" | "sorry" | "text"

  const dSlider = pg.addRange({
    labelEn: "Diameter (nm)",
    labelEs: "Diámetro (nm)",
    min: 50,
    max: 180,
    step: 5,
    value: diamNm,
    formatValue: (v) => `${v} nm`,
    onInput: (v) => { diamNm = v; sync(); },
  });

  pg.addToggleGroup({
    options: [
      { id: "clean", labelEn: "All Clean", labelEs: "Todo Limpio" },
      { id: "sorry", labelEn: "Plant sorryAx", labelEs: "Sembrar sorryAx" },
      { id: "text", labelEn: "Plant Text Leak", labelEs: "Sembrar Texto" },
    ],
    value: defect,
    onChange: (v) => { defect = v; sync(); },
  });

  function gates() {
    const poreOk = diamNm <= 110;
    const proofOk = defect !== "sorry";
    const textOk = defect !== "text";
    const hashOk = true;
    const allOk = poreOk && proofOk && textOk && hashOk;
    return { poreOk, proofOk, textOk, hashOk, allOk };
  }

  function sync() {
    const g = gates();
    if (g.allOk) {
      pg.setInsight(
        `Receipt PASS: ${diamNm} nm clears the 110 nm pore cutoff, zero sorryAx stubs, zero baked-in text leaks, and hash lock holds.`,
        `Recibo PASA: ${diamNm} nm cruza el corte de 110 nm, cero sorryAx, cero texto intruso y hash bloqueado.`
      );
    } else if (!g.proofOk) {
      pg.setInsight(
        "FAIL CLOSED · Lean 4 Gate vetoed: planted sorryAx gap detected! No receipt can pass until every obligation closes.",
        "FALLO CERRADO · Compuerta Lean 4 vetó: ¡hueco sorryAx detectado! Ningún recibo pasa con obligaciones abiertas."
      );
    } else if (!g.textOk) {
      pg.setInsight(
        "FAIL CLOSED · Zero-Text Gate vetoed: planted text leak caught in the cinema frame before delivery.",
        "FALLO CERRADO · Compuerta Cero-Texto vetó: texto sembrado detectado en el cuadro fílmico."
      );
    } else {
      pg.setInsight(
        `FAIL CLOSED · Transport Gate vetoed: ${diamNm} nm exceeds the 110 nm pore cutoff.`,
        `FALLO CERRADO · Compuerta de Transporte vetó: ${diamNm} nm rebasa el corte de 110 nm.`
      );
    }
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { diamNm = clamp(diamNm + 5, 50, 180); dSlider.setValue(diamNm); sync(); return true; }
    if (ev.key === "ArrowLeft") { diamNm = clamp(diamNm - 5, 50, 180); dSlider.setValue(diamNm); sync(); return true; }
    return false;
  });

  sync();

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    const g = gates();
    const rows = [
      { label: pg.L("01 · Pore Gate (≤ 110 nm)", "01 · Poro (≤ 110 nm)"), ok: g.poreOk, detail: `${diamNm} nm` },
      { label: pg.L("02 · Lean 4 Kernel", "02 · Núcleo Lean 4"), ok: g.proofOk, detail: g.proofOk ? "0 sorryAx" : "sorryAx" },
      { label: pg.L("03 · Zero-Text Vision", "03 · Visión Cero-Texto"), ok: g.textOk, detail: g.textOk ? "CLEAN" : "LEAK" },
      { label: pg.L("04 · SHA-256 Receipt", "04 · Recibo SHA-256"), ok: g.hashOk, detail: "MATCH" },
    ];
    rows.forEach((rw, i) => {
      const y = 78 + i * 64;
      pg.roundRect(48, y, 402, 48, 8, pal.card, rw.ok ? pal.verdigris : pal.minium, 1.8);
      pg.text(rw.label, 66, y + 24, { baseline: "middle", size: 12, color: pal.ink });
      pg.text(`${rw.ok ? "PASS" : "VETO"} · ${rw.detail}`, 432, y + 24, { align: "right", baseline: "middle", size: 11, font: "mono", color: rw.ok ? pal.verdigris : pal.minium });
    });
    drawPanel(pg, 476, 56, 238, 286, pg.L("RECEIPT GATE", "DICTAMEN"));
    pg.text(g.allOk ? "PASS" : "VETO", 595, 146, { align: "center", size: 36, font: "mono", color: g.allOk ? pal.verdigris : pal.minium });
    pg.text(g.allOk ? pg.L("All 4 gates closed clean", "4/4 compuertas limpias") : pg.L("Fail-closed triggered", "Fallo cerrado activo"), 595, 182, { align: "center", size: 11, color: pal.slate });
    pg.pill(g.allOk ? pg.L("RECEIPT ISSUED", "RECIBO EMITIDO") : pg.L("BLOCKED (AND=0)", "BLOQUEADO (AND=0)"), 595, 272, { align: "center", fill: g.allOk ? pal.verdigris : pal.minium, stroke: g.allOk ? pal.verdigris : pal.minium, color: pal.card });
  });
}

function eBucklingSnap(pg) {
  let pct = 4.0; // 0.00..20.00 (grid-aligned step 0.25: % imperfection xi, or scaled apex drop u = pct / 10 in arch mode)
  let mode = "sym"; // "sym" | "asym" | "arch"

  const slider = pg.addRange({
    labelEn: "Imperfection ξ (%) / Drop u (×0.1)",
    labelEs: "Imperfección ξ (%) / Descenso u (×0.1)",
    min: 0.0,
    max: 20.0,
    step: 0.25,
    value: pct,
    formatValue: (v) => (mode === "arch" ? `u = ${(v / 10).toFixed(2)}` : `ξ = ${v.toFixed(2)}%`),
    onInput: (v) => { pct = v; sync(); },
  });

  pg.addToggleGroup({
    options: [
      { id: "sym", labelEn: "Koiter Sym (2/3)", labelEs: "Koiter Sim (2/3)" },
      { id: "asym", labelEn: "Dimple Asym (1/2)", labelEs: "Abolladura Asim (1/2)" },
      { id: "arch", labelEn: "Arch Snap", labelEs: "Arco Chasquido" },
    ],
    value: mode,
    onChange: (v) => { mode = v; slider.setValue(pct); sync(); },
  });

  function solveSym(xi) {
    if (xi <= 0) return 1.0;
    let lo = 0.0;
    let hi = 1.0;
    for (let i = 0; i < 42; i += 1) {
      const mid = 0.5 * (lo + hi);
      if (4.0 * Math.pow(1.0 - mid, 3) > 27.0 * Math.pow(mid * xi, 2)) lo = mid;
      else hi = mid;
    }
    return 0.5 * (lo + hi);
  }

  function solveAsym(xi) {
    if (xi <= 0) return 1.0;
    const b = 1.0 + 2.0 * xi;
    return b - Math.sqrt(b * b - 1.0);
  }

  function sync() {
    if (mode === "arch") {
      const u = pct / 10.0;
      const q = u * (u - 1.0) * (u - 2.0);
      const dq = 3.0 * (u - 1.0) * (u - 1.0) - 1.0;
      const uStar = 1.0 - 1.0 / Math.sqrt(3.0);
      if (u >= uStar && u <= 1.0 + 1.0 / Math.sqrt(3.0)) {
        pg.setInsight(
          `At apex drop u = ${u.toFixed(2)}, stiffness q'(u) = ${dq.toFixed(2)} < 0: past u_* = 0.423, dead load q_snap = 0.385 snaps the arch across with ΔΠ = 3/4!`,
          `En descenso u = ${u.toFixed(2)}, la rigidez q'(u) = ${dq.toFixed(2)} < 0: tras u_* = 0.423, q_snap = 0.385 hace saltar el arco liberando ΔΠ = 3/4.`
        );
      } else {
        pg.setInsight(
          `At u = ${u.toFixed(2)}, dimensionless load q = ${q.toFixed(3)} with positive stiffness q' = ${dq.toFixed(2)} (snap peak sits at u_* = 0.423, q_snap = 0.385).`,
          `En u = ${u.toFixed(2)}, la carga adimensional es q = ${q.toFixed(3)} con rigidez positiva q' = ${dq.toFixed(2)} (el pico está en u_* = 0.423, q_snap = 0.385).`
        );
      }
      return;
    }
    const xi = pct / 100.0;
    const lam = mode === "asym" ? solveAsym(xi) : solveSym(xi);
    const dropPct = (1.0 - lam) * 100.0;
    const mult = xi > 1e-6 ? ((1.0 - lam) / xi) : 1.0;
    if (xi <= 1e-6) {
      pg.setInsight(
        "At zero imperfection (ξ = 0%), ideal load reaches 100% — drag right even 1.25% to watch subcritical capacity plunge.",
        "Con imperfección nula (ξ = 0%), la carga ideal llega a 100% — desliza apenas 1.25% a la derecha para ver la caída subcrítica."
      );
    } else {
      pg.setInsight(
        `A ${pct.toFixed(2)}% flaw knocks capacity down to ${(lam * 100).toFixed(1)}% (a ${dropPct.toFixed(1)}% drop — ${mult.toFixed(1)}× steeper than linear 1 − ξ).`,
        `Una falla de ${pct.toFixed(2)}% abate la capacidad a ${(lam * 100).toFixed(1)}% (caída de ${dropPct.toFixed(1)}%, ${mult.toFixed(1)}× más brusca que 1 − ξ).`
      );
    }
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { pct = clamp(pct + 0.5, 0.0, 20.0); slider.setValue(pct); sync(); return true; }
    if (ev.key === "ArrowLeft") { pct = clamp(pct - 0.5, 0.0, 20.0); slider.setValue(pct); sync(); return true; }
    return false;
  });

  sync();

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    pg.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);

    if (mode === "arch") {
      const u = pct / 10.0;
      const q = u * (u - 1.0) * (u - 2.0);
      const dq = 3.0 * (u - 1.0) * (u - 1.0) - 1.0;
      const uStar = 1.0 - 1.0 / Math.sqrt(3.0);
      const qSnap = 2.0 / (3.0 * Math.sqrt(3.0));
      const x0 = 76;
      const x1 = 420;
      const apexY = 96 + u * 64;
      const barCol = dq < 0 ? pal.minium : pal.prussian;
      pg.line(110, 160, 248, apexY, barCol, 4);
      pg.line(386, 160, 248, apexY, barCol, 4);
      pg.circle(110, 160, 5, pal.ink);
      pg.circle(386, 160, 5, pal.ink);
      pg.circle(248, apexY, 6, dq < 0 ? pal.minium : pal.verdigris, pal.card, 1.5);
      pg.line(x0, 296, x1, 296, pal.rule, 1.2);
      const c2d = pg.c2d;
      c2d.save();
      c2d.beginPath();
      for (let i = 0; i <= 80; i += 1) {
        const uv = (i / 80.0) * 2.2;
        const qv = uv * (uv - 1.0) * (uv - 2.0);
        const px = x0 + (uv / 2.2) * (x1 - x0);
        const py = 296 - qv * 110;
        if (i === 0) c2d.moveTo(px, py);
        else c2d.lineTo(px, py);
      }
      c2d.strokeStyle = pal.prussian;
      c2d.lineWidth = 2.6;
      c2d.stroke();
      c2d.restore();
      const ux = x0 + (Math.min(2.2, u) / 2.2) * (x1 - x0);
      const uy = 296 - q * 110;
      pg.circle(x0 + (uStar / 2.2) * (x1 - x0), 296 - qSnap * 110, 4.5, pal.sienna);
      pg.circle(ux, uy, 6, dq < 0 ? pal.minium : pal.verdigris, pal.card, 1.5);

      drawPanel(pg, 476, 56, 238, 286, pg.L("ARCH SNAP-THROUGH", "CHASQUIDO DE ARCO"));
      pg.text(q.toFixed(3), 595, 146, { align: "center", size: 34, font: "mono", color: dq < 0 ? pal.minium : pal.verdigris });
      pg.text(`q'(u) = ${dq.toFixed(2)} · q_snap = 0.385`, 595, 182, { align: "center", size: 11, font: "mono", color: pal.slate });
      pg.pill(dq < 0 ? pg.L("UNSTABLE SNAP", "SALTO INESTABLE") : pg.L("STABLE BRANCH", "RAMA ESTABLE"), 595, 272, {
        align: "center",
        fill: dq < 0 ? pal.minium : pal.verdigris,
        stroke: dq < 0 ? pal.minium : pal.verdigris,
        color: pal.card,
      });
      return;
    }

    const xi = pct / 100.0;
    const lam = mode === "asym" ? solveAsym(xi) : solveSym(xi);
    const lamLin = Math.max(0.0, 1.0 - xi);
    const x0 = 84;
    const x1 = 424;
    const y0 = 92;
    const y1 = 304;
    pg.line(x0, y1, x1, y1, pal.ink, 1.4);
    pg.line(x0, y0, x0, y1, pal.ink, 1.4);
    pg.line(x0, y0, x1, y1 - 0.8 * (y1 - y0), pal.sienna, 2.0, [5, 4]);
    const c2d = pg.c2d;
    c2d.save();
    c2d.beginPath();
    for (let i = 0; i <= 70; i += 1) {
      const xv = (i / 70.0) * 0.20;
      const lv = mode === "asym" ? solveAsym(xv) : solveSym(xv);
      const px = x0 + (xv / 0.20) * (x1 - x0);
      const py = y1 - lv * (y1 - y0);
      if (i === 0) c2d.moveTo(px, py);
      else c2d.lineTo(px, py);
    }
    c2d.strokeStyle = mode === "asym" ? pal.minium : pal.prussian;
    c2d.lineWidth = 3.0;
    c2d.stroke();
    c2d.restore();

    const mx = x0 + (xi / 0.20) * (x1 - x0);
    const my = y1 - lam * (y1 - y0);
    const myLin = y1 - lamLin * (y1 - y0);
    pg.line(mx, myLin, mx, my, pal.minium, 2.2);
    pg.circle(mx, myLin, 4.5, pal.sienna);
    pg.circle(mx, my, 6.5, lam >= 0.9 ? pal.verdigris : pal.minium, pal.card, 1.6);

    drawPanel(pg, 476, 56, 238, 286, pg.L("KNOCKDOWN LOAD λ_c", "CARGA ABATIDA λ_c"));
    const col = lam >= 0.9 ? pal.verdigris : (lam >= 0.7 ? pal.sienna : pal.minium);
    pg.text(`${(lam * 100).toFixed(1)}%`, 595, 146, { readout: ["Knockdown load λ_c", "Carga abatida λ_c"], align: "center", size: 34, font: "mono", color: col });
    pg.text(`${pg.L("Linear", "Lineal")}: ${(lamLin * 100).toFixed(1)}%`, 595, 182, { readout: true, align: "center", size: 11, font: "mono", color: pal.slate });
    pg.pill(
      lam >= 0.9 ? pg.L("ABOVE 90% FLOOR", "ARRIBA DEL PISO 90%") : pg.L("STEEP KNOCKDOWN", "ABATIMIENTO BRUSCO"),
      595,
      272,
      { align: "center", fill: col, stroke: col, color: pal.card }
    );
  });
}

export function coolerXi(ntu, r, packaged) {
  const k = -Math.expm1(-ntu / 4);
  const u = 1 - k / 2;
  const e = Math.exp(2 * k * r);
  const middle = packaged ? 1 - (r / 8) * k * u * e : (1 - 2 * r * k * u) * e;
  return (k / 2) * (1 - k / 2 + (k * k) / 4) + k * u * middle + e * e * u * u * u;
}

export function coolerShare(xi, r) {
  return (1 - 1 / xi) / r;
}

/**
 * Solve the four rows from the heat balance alone; no effectiveness formula is used.
 * Returns temperatures as shares of the gap: 0 is the air coming in, 1 is the hot fluid coming in.
 * air[0..4] is the air below row 1 and above each row; tube[0..3] is the fluid in each row, left to right.
 */
export function coolerField(ntu, r, steps = 120) {
  const k = -Math.expm1(-ntu / 4);
  const a = (r * k) / steps;
  const air = [new Array(steps + 1).fill(0)];
  const tube = [];
  let t = 1;
  for (let row = 0; row < 4; row += 1) {
    const g = air[row];
    const line = new Array(steps + 1).fill(0);
    let prev = -1;
    for (let j = 0; j <= steps; j += 1) {
      const i = row % 2 === 0 ? j : steps - j;
      if (prev >= 0) t = (t * (1 + a / 2) - (a * (g[prev] + g[i])) / 2) / (1 - a / 2);
      line[i] = t;
      prev = i;
    }
    tube.push(line);
    air.push(g.map((v, i) => (1 - k) * v + k * line[i]));
  }
  const top = air[4];
  const mean = (top.reduce((x, y) => x + y, 0) - (top[0] + top[steps]) / 2) / steps;
  const scale = (line) => line.map((v) => v / t);
  return { share: mean / t, air: air.map(scale), tube: tube.map(scale) };
}

export function coolerSolve(ntu, r, steps = 120) {
  return coolerField(ntu, r, steps).share;
}

/** Cold blue through sand to hot red, for a share between 0 and 1. */
export function heatColor(v, alpha = 1) {
  const stops = [[36, 92, 158], [104, 160, 200], [232, 208, 160], [222, 122, 62], [170, 36, 26]];
  const x = clamp(v, 0, 1) * (stops.length - 1);
  const i = Math.min(stops.length - 2, Math.floor(x));
  const c = stops[i].map((s, n) => Math.round(s + (stops[i + 1][n] - s) * (x - i)));
  return `rgba(${c[0]},${c[1]},${c[2]},${alpha})`;
}

function eBiggerCooler(pg) {
  const DAM = { ntu: 2.63, r: 6.3 / 32.6 }; // Rocky Reach at its rating: air 61.3 to 28.7, water 25.0 to 31.3
  const STEPS = 60;
  let want = 4; // open where the two answers disagree: 96.3% solved, 84.9% by the package
  let ntu = 4;
  let r = 0.2;
  let growing = false;
  let dam = false;
  let field = coolerField(ntu, r, STEPS);
  let solved = [ntu, r];
  const pct = (v) => `${(v * 100).toFixed(1)}%`;
  const right = (n) => coolerShare(coolerXi(n, r, false), r);
  const wrong = (n) => coolerShare(coolerXi(n, r, true), r);
  const peak = (n) => {
    let best = [0, 0];
    for (let q = 0.05; q <= n + 1e-9; q += 0.05) if (wrong(q) > best[1]) best = [q, wrong(q)];
    return best;
  };

  const size = pg.addRange({
    labelEn: "Add tube: cooler size", labelEs: "Agrega tubo: tamaño", min: 0.5, max: 8, step: 0.1, value: want,
    formatValue: (v) => Number(v).toFixed(1), onInput: (v) => set(Number(v)),
  });
  const ratio = pg.addRange({
    labelEn: "Heat the air carries (R)", labelEs: "Calor del aire (R)", min: 0.05, max: 1.5, step: 0.05, value: r,
    formatValue: (v) => Number(v).toFixed(2), onInput: (v) => { r = Number(v); set(want); },
  });
  pg.addButton({
    labelEn: "Watch it grow", labelEs: "Míralo crecer", accent: true,
    onClick: () => {
      r = Number(ratio.input.value);
      dam = false;
      if (pg.reducedMotion()) { set(8); return; }
      want = 0.5;
      ntu = 0.5;
      growing = true;
      pg.setInsight("The cooler is growing. Watch the two lines.", "El enfriador está creciendo. Mira las dos líneas.");
    },
  });
  pg.addButton({
    labelEn: "The cooler in the dam", labelEs: "El enfriador de la presa",
    onClick: () => { dam = false; r = DAM.r; ratio.setValue(0.2); set(DAM.ntu); dam = true; sync(); },
  });

  function set(n) {
    growing = false;
    if (dam) r = Number(ratio.input.value); // back from the dam's own ratio to the one on the slider
    dam = false;
    want = clamp(n, 0.5, 8);
    size.setValue(want);
    sync();
  }

  function sync() {
    const good = coolerSolve(want, r);
    const bad = wrong(want);
    const top = peak(8)[1];
    if (dam) {
      pg.setInsight(
        `Its maker's rated temperatures work out to 89.8%. Following the heat, this size gives ${pct(good)}. The package formula says ${pct(bad)}, and at this flow it never passes ${pct(top)}. In the real one the air is hot and the water cold; the share works the same way.`,
        `Las temperaturas nominales de su fabricante dan 89.8%. Siguiendo el calor, este tamaño da ${pct(good)}. La fórmula del paquete dice ${pct(bad)}, y con este flujo nunca pasa de ${pct(top)}. En el real, el aire es el caliente y el agua la fría; la parte funciona igual.`
      );
    } else if (wrong(want + 0.05) < bad - 1e-6) {
      pg.setInsight(
        `Follow the heat and the air closes ${pct(good)} of the gap. The package formula says ${pct(bad)}, and that more tube would cool less.`,
        `Si sigues el calor, el aire cierra ${pct(good)} de la diferencia. La fórmula del paquete dice ${pct(bad)}, y que más tubo enfriaría menos.`
      );
    } else {
      pg.setInsight(
        `Follow the heat and the air closes ${pct(good)} of the gap. The package formula says ${pct(bad)}. Add more tube.`,
        `Si sigues el calor, el aire cierra ${pct(good)} de la diferencia. La fórmula del paquete dice ${pct(bad)}. Agrega más tubo.`
      );
    }
  }

  // Drawing: the box is a sketch whose width follows the size; every color is a solved temperature.
  const LEFT = 58;
  const BASE = 306;
  const TOP = 84;
  const rowY = (i) => 280 - i * 56; // row 1, where the air enters, is at the bottom
  const width = (n) => 90 + (n / 8) * 300;
  pg.onPointer({
    down: (pt) => { grab = Math.abs(pt.x - (LEFT + width(ntu) + 34)) < 34 && pt.y > TOP - 20 && pt.y < BASE + 20; },
    move: (pt, active) => { if (active && grab) set(Number((((pt.x - LEFT - 124) / 300) * 8).toFixed(1))); },
    up: () => { grab = false; },
  });
  let grab = false;
  pg.onKey((ev) => {
    const d = ev.key === "ArrowRight" ? 0.1 : (ev.key === "ArrowLeft" ? -0.1 : 0);
    if (!d) return false;
    set(Number((want + d).toFixed(1)));
    return true;
  });
  sync();

  const at = (line, u) => {
    const x = clamp(u, 0, 1) * STEPS;
    const i = Math.min(STEPS - 1, Math.floor(x));
    return line[i] + (line[i + 1] - line[i]) * (x - i);
  };
  /** Air temperature at height y: it changes only while crossing a row. */
  const airAt = (u, y) => {
    let v = 0;
    for (let i = 0; i < 4; i += 1) {
      const p = clamp((rowY(i) + 16 - y) / 32, 0, 1);
      v += (at(field.air[i + 1], u) - at(field.air[i], u)) * p;
    }
    return v;
  };

  function drawCooler(time) {
    const { c2d, pal } = pg;
    const w = width(ntu);
    const alpha = pal.dark ? 0.5 : 0.36;
    pg.roundRect(LEFT - 8, TOP, w + 16, BASE - TOP, 12, pal.card, null);
    // The air, as a field.
    const cols = 24;
    for (let c = 0; c < cols; c += 1) {
      const u = (c + 0.5) / cols;
      const g = c2d.createLinearGradient(0, BASE, 0, TOP);
      for (let s = 0; s <= 14; s += 1) g.addColorStop(s / 14, heatColor(airAt(u, BASE - (s / 14) * (BASE - TOP)), alpha));
      c2d.fillStyle = g;
      c2d.fillRect(LEFT + (c / cols) * w, TOP + 2, w / cols + 0.6, BASE - TOP - 4);
    }
    // Fins: always the same spacing, so more tube means more of them.
    for (let x = LEFT + 6; x < LEFT + w; x += 9) pg.line(x, TOP + 8, x, BASE - 8, pal.rule, 1);
    // Air rising, one streak at a time.
    const lanes = Math.max(6, Math.round(w / 17));
    for (let n = 0; n < lanes * 3; n += 1) {
      const u = ((n % lanes) + 0.5) / lanes;
      const span = BASE - TOP + 74;
      const y = BASE + 34 - ((time * 62 + ((n * 0.618034) % 1) * span + Math.floor(n / lanes) * (span / 3)) % span);
      const x = LEFT + u * w + Math.sin(y / 23 + n) * 2.4;
      const edge = Math.min(1, (BASE + 34 - y) / 26, (y - (TOP - 40)) / 26);
      pg.line(x, y, x, y + 13, heatColor(airAt(u, y), 0.9 * Math.max(0, edge)), 3);
    }
    // The tube: one long pipe, four rows, drawn from the solved fluid temperature.
    const out = at(field.tube[0], 0);
    const bends = [[LEFT + w, 0, 1], [LEFT, 1, -1], [LEFT + w, 2, 1]];
    const bend = ([x, i, side], color, lw) => {
      c2d.beginPath();
      c2d.strokeStyle = color;
      c2d.lineWidth = lw;
      c2d.ellipse(x, (rowY(i) + rowY(i + 1)) / 2, 20, 28, 0, -Math.PI / 2, Math.PI / 2, side < 0);
      c2d.stroke();
    };
    for (let i = 0; i < 4; i += 1) pg.line(i % 3 ? LEFT : 12, rowY(i), LEFT + w, rowY(i), pal.graphite, 17);
    bends.forEach((v) => bend(v, pal.graphite, 17));
    pg.line(12, rowY(3), LEFT, rowY(3), heatColor(1), 12);
    pg.line(12, rowY(0), LEFT, rowY(0), heatColor(out), 12);
    bends.forEach((v) => bend(v, heatColor(at(field.tube[v[1]], v[2] > 0 ? 1 : 0)), 12));
    const seg = 30;
    for (let i = 0; i < 4; i += 1) {
      const y = rowY(i);
      for (let n = 0; n < seg; n += 1) {
        pg.line(LEFT + (n / seg) * w, y, LEFT + ((n + 1) / seg) * w, y, heatColor(at(field.tube[i], (n + 0.5) / seg)), 12);
      }
      pg.line(i % 3 ? LEFT : 12, y - 3, LEFT + w, y - 3, "rgba(255,255,255,0.26)", 2.4);
    }
    // The fluid moving: beads along the whole pipe, bends included, top row to bottom row.
    const arc = 76;
    const lead = LEFT - 12;
    const total = 2 * lead + 4 * w + 3 * arc;
    const spot = (d) => {
      let q = d;
      if (q < lead) return [12 + q, rowY(3)];
      q -= lead;
      for (let i = 3; i >= 0; i -= 1) {
        const toRight = i % 2 === 1;
        if (q < w || i === 0) return [toRight ? LEFT + q : LEFT + w - q, rowY(i)];
        q -= w;
        if (q < arc) {
          const turn = (q / arc) * Math.PI - Math.PI / 2;
          return [(toRight ? LEFT + w : LEFT) + (toRight ? 20 : -20) * Math.cos(turn), (rowY(i) + rowY(i - 1)) / 2 + 28 * Math.sin(turn)];
        }
        q -= arc;
      }
      return [LEFT, rowY(0)];
    };
    const beads = Math.round(total / 44);
    for (let n = 0; n < beads; n += 1) {
      const [x, y] = spot(((time * 48 + (n / beads) * total) % total));
      pg.circle(x, y, 2.7, "rgba(255,255,255,0.9)");
    }
    // A handle, so the cooler can be stretched by hand.
    const hx = LEFT + w + 34;
    pg.roundRect(hx - 8, 178, 16, 44, 8, pal.card, pal.ink, 1.6);
    pg.line(hx - 2.5, 190, hx - 2.5, 210, pal.ink, 1.6);
    pg.line(hx + 2.5, 190, hx + 2.5, 210, pal.ink, 1.6);
    pg.text(pg.L("Hot fluid goes in", "Entra fluido caliente"), 8, 36, { size: 17 });
    pg.arrow(26, 46, 26, 88, pal.ink, 2, 8);
    pg.text(pg.L("Cold air rises through the fins", "El aire frío sube entre las aletas"), 8, 376, { size: 17 });
  }

  function drawLines() {
    const pal = pg.pal;
    const x0 = 540;
    const x1 = 740;
    const y0 = 196;
    const y1 = 346;
    const px = (n) => x0 + (n / 8) * (x1 - x0);
    const py = (v) => y1 - v * (y1 - y0);
    pg.line(x0 - 24, 24, x0 - 24, 376, pal.rule, 1);
    pg.text(pg.L("Follow the heat", "Sigue el calor"), x0, 38, { size: 17 });
    pg.text(pct(field.share), x0, 74, { size: 34, font: "mono", color: pal.verdigris });
    pg.text(pg.L("Package formula", "Fórmula del paquete"), x0, 116, { size: 17 });
    pg.text(pct(wrong(ntu)), x0, 152, { size: 34, font: "mono", color: pal.minium });
    [0, 0.5, 1].forEach((v) => pg.line(x0, py(v), x1, py(v), pal.rule, 1));
    pg.text("100%", x0, y0 - 7, { size: 13, color: pal.slate });
    pg.text(pg.L("More tube →", "Más tubo →"), x1, y1 + 26, { size: 16, align: "right", color: pal.slate });
    // Both lines draw themselves only as far as the reader has built.
    const trace = (fn, color, dash, lw) => {
      const { c2d } = pg;
      c2d.save();
      c2d.beginPath();
      c2d.moveTo(px(0), py(0));
      for (let n = 0.05; n <= ntu; n += 0.05) c2d.lineTo(px(n), py(fn(n)));
      c2d.lineTo(px(ntu), py(fn(ntu)));
      c2d.strokeStyle = color;
      c2d.lineWidth = lw;
      c2d.lineJoin = "round";
      if (dash) c2d.setLineDash([9, 6]);
      c2d.stroke();
      c2d.restore();
    };
    // The gap between the two answers, shaded.
    {
      const { c2d } = pg;
      c2d.save();
      c2d.globalAlpha = 0.16;
      c2d.beginPath();
      c2d.moveTo(px(0), py(0));
      for (let n = 0.05; n <= ntu; n += 0.05) c2d.lineTo(px(n), py(right(n)));
      for (let n = ntu; n > 0; n -= 0.05) c2d.lineTo(px(n), py(wrong(n)));
      c2d.closePath();
      c2d.fillStyle = pal.minium;
      c2d.fill();
      c2d.restore();
    }
    trace(right, pal.verdigris, false, 3.6);
    trace(wrong, pal.minium, true, 3.6);
    pg.circle(px(ntu), py(field.share), 6, pal.verdigris, pal.card, 1.6);
    pg.circle(px(ntu), py(wrong(ntu)), 6, pal.minium, pal.card, 1.6);
    const [at0, best] = peak(ntu);
    if (best - wrong(ntu) > 0.004) {
      pg.line(px(at0), py(best), px(ntu), py(best), pal.minium, 1.4, [3, 4]);
      pg.arrow(px(ntu), py(best), px(ntu), py(wrong(ntu)) - 8, pal.minium, 2, 7);
      pg.text(pg.L("Worse with more tube?", "¿Peor con más tubo?"), x1, py(0.5) + 22, { size: 16, align: "right", color: pal.minium });
    }
  }

  pg.startLoop((dt, time) => {
    if (growing) {
      want = Math.min(8, want + dt * 1.15);
      size.setValue(Number(want.toFixed(1)));
      if (want >= 8) set(8);
    }
    ntu = growing || pg.reducedMotion() || grab ? want : ntu + (want - ntu) * Math.min(1, dt * 7);
    if (Math.abs(want - ntu) < 0.004) ntu = want;
    if (solved[0] !== ntu || solved[1] !== r) {
      field = coolerField(ntu, r, STEPS);
      solved = [ntu, r];
    }
    pg.setReadout([
      ["Follow the heat", "Sigue el calor", pct(field.share), "good"],
      ["Package formula", "Fórmula del paquete", pct(wrong(ntu)), "bad"],
    ]);
    pg.clear();
    drawCooler(time);
    drawLines();
  });
}

/** ES.21: height angle in degrees. ratio = Earth radius / distance from its center; gap in degrees. */
export function satelliteHeight(ratio, gap, packaged) {
  const g = (gap * Math.PI) / 180;
  const up = Math.cos(g) - ratio;
  const along = Math.sin(g);
  const rad = packaged ? Math.acos(Math.min(1, along / Math.hypot(up, along))) : Math.atan2(up, along);
  return (rad * 180) / Math.PI;
}

function eSatellite(pg) {
  const heights = { station: 420, gps: 20200 };
  let which = "gps";
  let turn = 125;
  const deg = (v) => `${v < 0 ? "−" : ""}${Math.abs(v).toFixed(Math.abs(v) < 2 ? 1 : 0)}°`;
  const state = () => {
    const ratio = 6371 / (6371 + heights[which]);
    const gap = Math.min(turn, 360 - turn);
    return { ratio, gap, right: satelliteHeight(ratio, gap, false), old: satelliteHeight(ratio, gap, true) };
  };

  function sync() {
    const s = state();
    if (s.right > 0) {
      pg.setInsight(
        `The satellite is above your horizon, ${deg(s.right)} up. Both formulas agree.`,
        `El satélite está sobre tu horizonte, a ${deg(s.right)} de altura. Las dos fórmulas coinciden.`
      );
    } else {
      pg.setInsight(
        `The Earth is in the way: the satellite is at ${deg(s.right)}, below your horizon. The package's formula says ${deg(s.old)}, up in the sky.`,
        `La Tierra estorba: el satélite está a ${deg(s.right)}, bajo tu horizonte. La fórmula del paquete dice ${deg(s.old)}, arriba en el cielo.`
      );
    }
  }
  const orbit = pg.addRange({
    labelEn: "Move the satellite", labelEs: "Mueve el satélite", min: 0, max: 360, step: 1, value: turn,
    formatValue: (v) => `${Number(v).toFixed(0)}°`, onInput: (v) => { turn = Number(v); sync(); },
  });
  pg.addToggleGroup({
    value: which,
    options: [
      { id: "gps", labelEn: "GPS satellite", labelEs: "Satélite GPS" },
      { id: "station", labelEn: "Space station", labelEs: "Estación espacial" },
    ],
    onChange: (v) => { which = v; sync(); },
  });
  pg.onKey((ev) => {
    const d = ev.key === "ArrowRight" ? 5 : (ev.key === "ArrowLeft" ? -5 : 0);
    if (!d) return false;
    turn = (turn + d + 360) % 360;
    orbit.setValue(turn);
    sync();
    return true;
  });
  const follow = (pt) => {
    turn = Math.round((Math.atan2(pt.x - 235, 238 - pt.y) * 180) / Math.PI + 360) % 360;
    orbit.setValue(turn);
    sync();
  };
  pg.onPointer({ down: (pt) => { held = pt.x < 446; if (held) follow(pt); }, move: (pt, active) => { if (active && held) follow(pt); }, up: () => { held = false; } });
  let held = false;
  sync();

  pg.setDraw(() => {
    const pal = pg.pal;
    const s = state();
    pg.setReadout([
      ["Corrected formula", "Fórmula corregida", deg(s.right), "good"],
      ["The package's formula", "Fórmula del paquete", deg(s.old), s.right < 0 ? "bad" : "good"],
    ]);
    pg.clear();
    const cx = 235;
    const cy = 238;
    const far = 138;
    const earth = far * s.ratio;
    const you = [cx, cy - earth];
    const a = (turn * Math.PI) / 180;
    const sat = [cx + far * Math.sin(a), cy - far * Math.cos(a)];
    pg.circle(cx, cy, far, null, pal.ruleStrong, 1.2);
    pg.circle(cx, cy, earth, pal.deep, pal.slate, 1.6);
    for (let x = 24; x < 446; x += 14) pg.line(x, you[1], x + 7, you[1], pal.slate, 1.2);
    pg.text(pg.L("Your horizon", "Tu horizonte"), 26, you[1] - 8, { size: 13, color: pal.ink });
    pg.line(you[0], you[1], sat[0], sat[1], s.right > 0 ? pal.verdigris : pal.slate, 2);
    if (s.right < 0) {
      // Where the package's formula points: the same line, mirrored above the horizon.
      const dx = sat[0] - you[0];
      const dy = you[1] - sat[1];
      const len = Math.hypot(dx, dy) || 1;
      const show = Math.min(len, 84);
      pg.arrow(you[0], you[1], you[0] + (dx / len) * show, you[1] + (dy / len) * show, pal.minium, 3);
      pg.text(pg.L("The package points here", "El paquete apunta aquí"), clamp(you[0] + (dx / len) * show, 96, 386), Math.max(16, you[1] + (dy / len) * show - 24), {
        size: 14, weight: "700", color: pal.minium, align: "center",
      });
    }
    pg.circle(you[0], you[1], 6, pal.ink, pal.card, 1.5);
    pg.circle(sat[0], sat[1], 8, s.right > 0 ? pal.verdigris : pal.sienna, pal.card, 1.5);

    const lx = 486;
    pg.text(pg.L("How high in your sky?", "¿Qué tan alto en tu cielo?"), lx, 56, { size: 15, color: pal.ink });
    pg.text(pg.L("Corrected formula", "Fórmula corregida"), lx, 108, { size: 14, color: pal.ink });
    pg.text(deg(s.right), lx, 146, { size: 32, font: "mono", color: pal.verdigris });
    pg.text(pg.L("The package's formula", "Fórmula del paquete"), lx, 204, { size: 14, color: pal.ink });
    pg.text(deg(s.old), lx, 242, { size: 32, font: "mono", color: s.right < 0 ? pal.minium : pal.verdigris });
    pg.text(s.right > 0 ? pg.L("In your sky", "En tu cielo") : pg.L("Behind the Earth", "Detrás de la Tierra"), lx, 306, { size: 15, color: pal.ink });
    pg.text(pg.L("Drawn to scale", "Dibujado a escala"), lx, 332, { size: 13, color: pal.slate });
  });
}

/** ES.22: air pressure in hPa at a height, by the formula or as coded in meteorology-conversion 1.0.3. */
export function climbPressure(height, celsius, coded) {
  return 1013.25 * (1 - (0.0065 * height) / (celsius + (coded ? -273.15 : 273.15))) ** (9.807 / (0.0065 * 287));
}

function eClimb(pg) {
  const TOP = 4400;
  const CITY = 2303; // the Mexico City weather station in the article's table
  let height = CITY; // open where the two disagree
  let climbing = false;
  let climbed = 0; // meters so far in this climb; the height shown moves in 20-meter steps
  // The trail, from the beach to the summit: canvas points, evenly spaced in height.
  const trail = [[70, 336], [128, 314], [176, 280], [214, 246], [262, 214], [292, 172], [322, 130], [352, 84]];
  const spot = (h) => {
    const y = 336 - (h / TOP) * 252;
    let i = 1;
    while (i < trail.length - 1 && trail[i][1] > y) i += 1;
    const [x0, y0] = trail[i - 1];
    const [x1, y1] = trail[i];
    return [x0 + ((y0 - y) / (y0 - y1)) * (x1 - x0), y];
  };

  function sync() {
    const good = Math.round(climbPressure(height, 20, false));
    const bad = Math.round(climbPressure(height, 20, true));
    if (height < 1) {
      pg.setInsight(
        "At the sea both tubes read 1013, the right answer. A test here would pass, and that is how the mistake stayed hidden.",
        "Al nivel del mar los dos tubos marcan 1013, la respuesta correcta. Una prueba aquí saldría bien, y así el error siguió escondido."
      );
    } else {
      pg.setInsight(
        `At ${Math.round(height)} meters the formula says ${good} hPa. The code says ${bad}, more than at the sea. Now go down to sea level.`,
        `A ${Math.round(height)} metros la fórmula dice ${good} hPa. El código dice ${bad}, más que al nivel del mar. Ahora baja al nivel del mar.`
      );
    }
  }
  const walk = pg.addRange({
    labelEn: "Height", labelEs: "Altura", min: 0, max: TOP, step: 1, value: height,
    formatValue: (v) => `${Math.round(Number(v))} m`, onInput: (v) => { climbing = false; height = Number(v); sync(); },
  });
  const go = (h) => { climbing = false; height = h; walk.setValue(h); sync(); };
  pg.addButton({
    labelEn: "Climb", labelEs: "Subir", accent: true,
    onClick: () => {
      if (pg.reducedMotion()) { go(TOP); return; }
      if (height >= TOP) go(0);
      climbing = true;
      climbed = height;
      pg.setInsight("Climbing. Watch the two tubes.", "Subiendo. Fíjate en los dos tubos.");
    },
  });
  pg.addButton({ labelEn: "Sea level", labelEs: "Nivel del mar", onClick: () => go(0) });
  pg.addButton({ labelEn: "Mexico City", labelEs: "Ciudad de México", onClick: () => go(CITY) });
  pg.onKey((ev) => {
    const d = { ArrowRight: 100, ArrowUp: 100, ArrowLeft: -100, ArrowDown: -100 }[ev.key];
    if (!d) return false;
    go(clamp(height + d, 0, TOP));
    return true;
  });
  sync();

  const tube = (x, name, value, color) => {
    const { pal } = pg;
    const y = (v) => 336 - (v / 1800) * 216;
    pg.text(name, x, 40, { size: 17, color: pal.ink });
    pg.text(String(Math.round(value)), x, 80, { size: 34, font: "mono", color });
    pg.roundRect(x, 108, 46, 232, 10, pal.card, pal.ruleStrong, 1.6);
    pg.roundRect(x + 5, y(value), 36, 336 - y(value), 5, color);
    pg.line(x - 7, y(1013.25), x + 53, y(1013.25), pal.ink, 1.6, [5, 4]);
    pg.text(pg.L("Sea", "Mar"), x + 60, y(1013.25) + 5, { size: 14, color: pal.ink });
  };

  pg.startLoop((dt) => {
    if (climbing) {
      climbed = Math.min(TOP, climbed + dt * 1100);
      height = Math.floor(climbed / 20) * 20;
      walk.setValue(height);
      if (height >= TOP) {
        climbing = false;
        sync();
      }
    }
    const { pal, c2d } = pg;
    pg.setReadout([
      ["Formula, hPa", "Fórmula, hPa", String(Math.round(climbPressure(height, 20, false))), "good"],
      ["Code, hPa", "Código, hPa", String(Math.round(climbPressure(height, 20, true))), "bad"],
    ]);
    pg.clear();
    c2d.save();
    c2d.beginPath();
    trail.forEach(([x, y], i) => (i ? c2d.lineTo(x, y) : c2d.moveTo(x, y)));
    c2d.lineTo(384, 128);
    c2d.lineTo(410, 176);
    c2d.lineTo(452, 236);
    c2d.lineTo(486, 336);
    c2d.closePath();
    c2d.fillStyle = pal.deep;
    c2d.strokeStyle = pal.slate;
    c2d.lineWidth = 2;
    c2d.lineJoin = "round";
    c2d.fill();
    c2d.stroke();
    c2d.restore();
    pg.line(8, 337, 70, 337, pal.prussian, 5);
    pg.text(pg.L("Sea", "Mar"), 10, 360, { size: 15, color: pal.ink });
    const city = spot(CITY);
    pg.line(city[0] + 8, city[1], 400, city[1], pal.slate, 1.2, [4, 4]);
    pg.text(pg.L("Mexico City", "Ciudad de México"), 292, city[1] + 20, { size: 15, color: pal.ink });
    // The hiker: a head, a body, two legs and a pole.
    const [x, y] = spot(height);
    pg.line(x, y - 9, x, y - 22, pal.ink, 4);
    pg.line(x, y - 10, x - 5, y, pal.ink, 3);
    pg.line(x, y - 10, x + 5, y, pal.ink, 3);
    pg.line(x, y - 19, x + 10, y - 13, pal.ink, 2.4);
    pg.line(x + 10, y - 24, x + 10, y, pal.sienna, 2);
    pg.circle(x, y - 28, 5.5, pal.ink);
    pg.text(`${Math.round(height)} m`, Math.max(10, x - 74), y - 34, { size: 17, font: "mono", color: pal.ink });
    tube(528, pg.L("Formula", "Fórmula"), climbPressure(height, 20, false), pal.verdigris);
    tube(652, pg.L("Code", "Código"), climbPressure(height, 20, true), pal.minium);
    pg.text(pg.L("Air pressure, hPa", "Presión del aire, hPa"), 528, 366, { size: 15, color: pal.ink });
  });
}

function eFractureFatigue(pg) {
  // Integer tick index 0..24 (step 1) hitting exact headline benchmarks:
  //   size:    beta(k) = (0.5 + k/6)^2  -> k=0: 0.25, k=3: 1.00 (crossover), k=21: 16.00
  //   notch:   r(k)    = 0.5 + 0.25*k   -> k=2: 1.0 (Kirsch), k=6: 2.0, k=14: 4.0 (9x), k=24: 6.5
  //   fatigue: s(k)    = 0.80 + 0.05*k  -> k=4: 1.00, k=9: 1.25 (+25% -> 40.96%), k=24: 2.00
  let ctrl = 3;
  let mode = "size"; // "size" | "notch" | "fatigue"

  function curNotchR(v = ctrl) { return 0.5 + 0.25 * v; }
  function curBeta(v = ctrl) { const q = 0.5 + v / 6.0; return q * q; }
  function curStressS(v = ctrl) { return 0.80 + 0.05 * v; }

  const slider = pg.addRange({
    labelEn: "Control (Size β / Notch r / Load s)",
    labelEs: "Control (Tamaño β / Muesca r / Carga s)",
    min: 0,
    max: 24,
    step: 1,
    value: ctrl,
    formatValue: (v) => {
      if (mode === "notch") return `r = ${curNotchR(v).toFixed(2)}`;
      if (mode === "fatigue") return `s = ${curStressS(v).toFixed(2)}×`;
      return `β = ${curBeta(v).toFixed(2)}`;
    },
    onInput: (v) => { ctrl = v; sync(); },
  });

  pg.addToggleGroup({
    options: [
      { id: "size", labelEn: "Bažant Size", labelEs: "Escala Bažant" },
      { id: "notch", labelEn: "Inglis Notch", labelEs: "Muesca Inglis" },
      { id: "fatigue", labelEn: "Paris m = 4", labelEs: "Paris m = 4" },
    ],
    value: mode,
    onChange: (v) => {
      mode = v;
      if (mode === "notch") ctrl = 14;
      else if (mode === "fatigue") ctrl = 9;
      else ctrl = 3;
      slider.setValue(ctrl);
      sync();
    },
  });

  function sync() {
    if (mode === "notch") {
      const r = curNotchR(ctrl);
      const kt = 1.0 + 2.0 * r;
      const pk = 0.20 * kt;
      pg.setInsight(
        `At aspect ratio r = ${r.toFixed(2)}, Inglis concentration K_t = ${kt.toFixed(1)} turns 0.20 nominal load into ${pk.toFixed(2)} local stress (${pk > 1 ? "exceeds 1.00 ceiling" : "within 1.00 ceiling"}).`,
        `Con razón r = ${r.toFixed(2)}, la concentración de Inglis K_t = ${kt.toFixed(1)} vuelve 0.20 nominal en ${pk.toFixed(2)} local (${pk > 1 ? "rebasa 1.00" : "debajo de 1.00"}).`
      );
      return;
    }
    if (mode === "fatigue") {
      const s = curStressS(ctrl);
      const rel = 100.0 / Math.pow(s, 4);
      const lin = 100.0 / s;
      pg.setInsight(
        `At cyclic stress s = ${s.toFixed(2)}×, Stage-II Paris m = 4 leaves ${rel.toFixed(2)}% life (linear 1/s falsely predicts ${lin.toFixed(1)}%).`,
        `Con esfuerzo cíclico s = ${s.toFixed(2)}×, Paris Etapa II (m = 4) deja ${rel.toFixed(2)}% de vida (la regla lineal 1/s predice ${lin.toFixed(1)}%).`
      );
      return;
    }
    const beta = curBeta(ctrl);
    const bz = 1.0 / Math.sqrt(1.0 + beta);
    const nv = Math.min(1.0, 1.0 / Math.sqrt(beta));
    pg.setInsight(
      `At size β = D/D₀ = ${beta.toFixed(2)}, Bažant Type-2 strength is ${(bz * 100).toFixed(1)}% vs. naive piecewise ${(nv * 100).toFixed(1)}% (drops to 70.7% at β = 1.00).`,
      `En tamaño β = D/D₀ = ${beta.toFixed(2)}, Bažant Tipo 2 da ${(bz * 100).toFixed(1)}% frente a ${(nv * 100).toFixed(1)}% ingenuo (cae a 70.7% en β = 1.00).`
    );
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { ctrl = clamp(ctrl + 1, 0, 24); slider.setValue(ctrl); sync(); return true; }
    if (ev.key === "ArrowLeft") { ctrl = clamp(ctrl - 1, 0, 24); slider.setValue(ctrl); sync(); return true; }
    return false;
  });

  sync();

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    pg.roundRect(46, 56, 404, 286, 10, pal.card, pal.ruleStrong, 1.3);
    const x0 = 84;
    const x1 = 424;
    const y0 = 92;
    const y1 = 304;
    pg.line(x0, y1, x1, y1, pal.ink, 1.4);
    pg.line(x0, y0, x0, y1, pal.ink, 1.4);

    if (mode === "notch") {
      const r = curNotchR(ctrl);
      const kt = 1.0 + 2.0 * r;
      const pk = 0.20 * kt;
      const yCeil = y1 - (5.0 / 15.0) * (y1 - y0);
      pg.line(x0, yCeil, x1, yCeil, pal.verdigris, 1.8, [5, 4]);
      pg.line(x0, y1 - (1.0 / 15.0) * (y1 - y0), x1, y1 - (1.0 / 15.0) * (y1 - y0), pal.sienna, 1.8, [4, 4]);
      pg.line(x0, y1 - (2.0 / 15.0) * (y1 - y0), x1, y1 - (14.0 / 15.0) * (y1 - y0), pal.prussian, 3.0);
      const mx = x0 + ((r - 0.5) / 6.0) * (x1 - x0);
      const my = y1 - (kt / 15.0) * (y1 - y0);
      pg.circle(mx, my, 6.5, pk > 1.0 ? pal.minium : pal.verdigris, pal.card, 1.6);

      drawPanel(pg, 476, 56, 238, 286, pg.L("INGLIS PEAK σ_max/σ_u", "PICO INGLIS σ_max/σ_u"));
      const col = pk > 1.0 ? pal.minium : pal.verdigris;
      pg.text(`${pk.toFixed(2)}×`, 595, 146, { align: "center", size: 34, font: "mono", color: col });
      pg.text(`K_t = ${kt.toFixed(1)} · r = ${r.toFixed(2)}`, 595, 182, { align: "center", size: 11, font: "mono", color: pal.slate });
      pg.pill(
        pk > 1.0 ? pg.L("ABOVE ELASTIC CEILING", "ARRIBA DEL TECHO") : pg.L("BELOW ELASTIC CEILING", "DEBAJO DEL TECHO"),
        595,
        272,
        { align: "center", fill: col, stroke: col, color: pal.card }
      );
      return;
    }

    if (mode === "fatigue") {
      const s = curStressS(ctrl);
      const rel = 1.0 / Math.pow(s, 4);
      const lin = 1.0 / s;
      const c2d = pg.c2d;
      // Dashed naive linear 1/s reference curve
      c2d.save();
      c2d.setLineDash([5, 4]);
      c2d.beginPath();
      for (let i = 0; i <= 60; i += 1) {
        const sv = 0.80 + (i / 60.0) * 1.20;
        const px = x0 + ((sv - 0.80) / 1.20) * (x1 - x0);
        const py = y1 - (Math.min(1.20, 1.0 / sv) / 1.20) * (y1 - y0);
        if (i === 0) c2d.moveTo(px, py);
        else c2d.lineTo(px, py);
      }
      c2d.strokeStyle = pal.sienna;
      c2d.lineWidth = 2.0;
      c2d.stroke();
      c2d.restore();
      // Solid Paris m = 4 curve
      c2d.save();
      c2d.beginPath();
      for (let i = 0; i <= 60; i += 1) {
        const sv = 0.80 + (i / 60.0) * 1.20;
        const px = x0 + ((sv - 0.80) / 1.20) * (x1 - x0);
        const py = y1 - (Math.min(1.20, 1.0 / Math.pow(sv, 4)) / 1.20) * (y1 - y0);
        if (i === 0) c2d.moveTo(px, py);
        else c2d.lineTo(px, py);
      }
      c2d.strokeStyle = pal.minium;
      c2d.lineWidth = 3.0;
      c2d.stroke();
      c2d.restore();
      const y50 = y1 - (0.50 / 1.20) * (y1 - y0);
      pg.line(x0, y50, x1, y50, pal.verdigris, 1.6, [5, 4]);
      const mx = x0 + ((s - 0.80) / 1.20) * (x1 - x0);
      const my = y1 - (Math.min(1.20, rel) / 1.20) * (y1 - y0);
      const myLin = y1 - (Math.min(1.20, lin) / 1.20) * (y1 - y0);
      pg.line(mx, myLin, mx, my, pal.minium, 2.2);
      pg.circle(mx, myLin, 4.5, pal.sienna);
      pg.circle(mx, my, 6.5, rel >= 0.5 ? pal.verdigris : pal.minium, pal.card, 1.6);

      drawPanel(pg, 476, 56, 238, 286, pg.L("PARIS m = 4 LIFE", "VIDA PARIS m = 4"));
      const col = rel >= 0.5 ? pal.verdigris : pal.minium;
      pg.text(`${(rel * 100).toFixed(2)}%`, 595, 146, { align: "center", size: 32, font: "mono", color: col });
      pg.text(`${pg.L("Linear 1/s", "Lineal 1/s")}: ${(lin * 100).toFixed(1)}%`, 595, 182, { align: "center", size: 11, font: "mono", color: pal.slate });
      pg.pill(
        rel >= 0.5 ? pg.L("ABOVE 50% FLOOR", "ARRIBA DEL 50%") : pg.L("FOURTH-POWER CLIFF", "CAÍDA DE 4ª POTENCIA"),
        595,
        272,
        { align: "center", fill: col, stroke: col, color: pal.card }
      );
      return;
    }

    const beta = curBeta(ctrl);
    const bz = 1.0 / Math.sqrt(1.0 + beta);
    const nv = Math.min(1.0, 1.0 / Math.sqrt(beta));
    const c2d = pg.c2d;
    // 0.80 Bažant floor reference line
    const y80 = y1 - 0.80 * (y1 - y0);
    pg.line(x0, y80, x1, y80, pal.verdigris, 1.6, [5, 4]);
    // Dashed naive piecewise asymptote min(1, 1/sqrt(beta))
    c2d.save();
    c2d.setLineDash([5, 4]);
    c2d.beginPath();
    for (let i = 0; i <= 60; i += 1) {
      const bv = 0.25 * Math.pow(81.0, i / 60.0);
      const px = x0 + (i / 60.0) * (x1 - x0);
      const py = y1 - Math.min(1.0, 1.0 / Math.sqrt(bv)) * (y1 - y0);
      if (i === 0) c2d.moveTo(px, py);
      else c2d.lineTo(px, py);
    }
    c2d.strokeStyle = pal.sienna;
    c2d.lineWidth = 2.0;
    c2d.stroke();
    c2d.restore();
    // Solid Bažant Type-2 curve
    c2d.save();
    c2d.beginPath();
    for (let i = 0; i <= 60; i += 1) {
      const bv = 0.25 * Math.pow(81.0, i / 60.0);
      const px = x0 + (i / 60.0) * (x1 - x0);
      const py = y1 - (1.0 / Math.sqrt(1.0 + bv)) * (y1 - y0);
      if (i === 0) c2d.moveTo(px, py);
      else c2d.lineTo(px, py);
    }
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 3.0;
    c2d.stroke();
    c2d.restore();
    const frac = Math.log(beta / 0.25) / Math.log(81.0);
    const mx = x0 + Math.min(1.0, Math.max(0.0, frac)) * (x1 - x0);
    const my = y1 - bz * (y1 - y0);
    const myNv = y1 - nv * (y1 - y0);
    pg.line(mx, myNv, mx, my, pal.minium, 2.2);
    pg.circle(mx, myNv, 4.5, pal.sienna);
    pg.circle(mx, my, 6.5, bz >= 0.8 ? pal.verdigris : pal.minium, pal.card, 1.6);

    drawPanel(pg, 476, 56, 238, 286, pg.L("BAŽANT σ_N / f₀", "BAŽANT σ_N / f₀"));
    const col = bz >= 0.8 ? pal.verdigris : (bz >= 0.6 ? pal.sienna : pal.minium);
    pg.text(`${(bz * 100).toFixed(1)}%`, 595, 146, { align: "center", size: 34, font: "mono", color: col });
    pg.text(`${pg.L("Naive min", "Mín ingenuo")}: ${(nv * 100).toFixed(1)}%`, 595, 182, { align: "center", size: 11, font: "mono", color: pal.slate });
    pg.pill(
      bz >= 0.8 ? pg.L("STRENGTH REGIME", "RÉGIMEN PLÁSTICO") : pg.L("BRITTLE SIZE DROP", "CAÍDA POR ESCALA"),
      595,
      272,
      { align: "center", fill: col, stroke: col, color: pal.card }
    );
  });
}

function eCapillaryKelvin(pg) {
  // Integer tick index 0..24 (step 1) hitting exact headline landmarks:
  //   race:    t_tilde table of 25 curated times including 0.10, 0.50, 1.00, 2.00, 2.1886 (k=11), 4.00, 10.0, 50.0, 200.0
  //   paradox: rho_r(k) = 0.25 + 0.05*k  -> k=0: 0.25 (4x pull / 0.5x speed), k=5: 0.50, k=15: 1.00, k=24: 1.45
  //   cohan:   RH(k)    = 0.35 + 0.025*k -> k=6: 0.50 (max 25% gap), k=10: 0.60, k=18: 0.80 (64% evap), k=22: 0.90 (81%), k=24: 0.95
  const RACE_TIMES = [
    0.04, 0.06, 0.10, 0.16, 0.25, 0.35, 0.50, 0.70, 1.00, 1.40, 2.00,
    2.18862, 2.80, 3.50, 4.00, 6.00, 8.00, 10.0, 16.0, 25.0, 40.0, 50.0, 80.0, 120.0, 200.0,
  ];
  let ctrl = 11;
  let mode = "race"; // "race" | "paradox" | "cohan"

  function solveU(tau) {
    if (!(tau > 0.0)) return 0.0;
    let lo = tau;
    let hi = tau + 1.0;
    let z = tau < 0.2 ? Math.sqrt(2.0 * tau) : tau + (1.0 - Math.exp(-tau));
    if (!(lo < z && z < hi)) z = 0.5 * (lo + hi);
    for (let it = 0; it < 50; it += 1) {
      const f = z + Math.expm1(-z) - tau;
      if (Math.abs(f) < 1e-13 * Math.max(1.0, tau)) break;
      if (f < 0.0) lo = z;
      else hi = z;
      const fp = -Math.expm1(-z);
      const cand = fp > 1e-14 ? z - f / fp : 0.5 * (lo + hi);
      z = (lo < cand && cand < hi) ? cand : 0.5 * (lo + hi);
    }
    return -Math.expm1(-z);
  }

  function curTime(v = ctrl) {
    const idx = Math.min(RACE_TIMES.length - 1, Math.max(0, Math.round(v)));
    return RACE_TIMES[idx];
  }
  function curRho(v = ctrl) { return 0.25 + 0.05 * v; }
  function curRh(v = ctrl) { return 0.35 + 0.025 * v; }

  const slider = pg.addRange({
    labelEn: "Control (Time t̃ / Radius ρ_r / Humidity RH)",
    labelEs: "Control (Tiempo t̃ / Radio ρ_r / Humedad RH)",
    min: 0,
    max: 24,
    step: 1,
    value: ctrl,
    formatValue: (v) => {
      if (mode === "paradox") return `ρ_r = ${curRho(v).toFixed(2)}`;
      if (mode === "cohan") return `RH = ${(curRh(v) * 100).toFixed(1)}%`;
      const tv = curTime(v);
      return Math.abs(tv - 2.18862) < 1e-3 ? `t̃* = ${tv.toFixed(4)}` : `t̃ = ${tv.toFixed(2)}`;
    },
    onInput: (v) => { ctrl = v; sync(); },
  });

  pg.addToggleGroup({
    options: [
      { id: "race", labelEn: "Gravity Race", labelEs: "Carrera Gravedad" },
      { id: "paradox", labelEn: "Pull vs. Speed", labelEs: "Succión vs. Rapidez" },
      { id: "cohan", labelEn: "Cohan Loop", labelEs: "Lazo Cohan" },
    ],
    value: mode,
    onChange: (v) => {
      mode = v;
      if (mode === "paradox") ctrl = 0;
      else if (mode === "cohan") ctrl = 18;
      else ctrl = 11;
      slider.setValue(ctrl);
      sync();
    },
  });

  function sync() {
    if (mode === "paradox") {
      const r = curRho(ctrl);
      const pull = 1.0 / r;
      const spd = Math.sqrt(r);
      if (Math.abs(r - 1.0) <= 0.001) {
        pg.setInsight(
          "At reference radius ρ_r = 1.00, Young–Laplace pull (1.00×), early Lucas–Washburn advance (1.00×), and arrival time (1.00×) all meet at baseline.",
          "En el radio de referencia ρ_r = 1.00, la succión Young–Laplace (1.00×), el avance inicial Lucas–Washburn (1.00×) y el tiempo de llegada (1.00×) coinciden en la base."
        );
      } else if (r < 1.0) {
        pg.setInsight(
          `At narrower radius ρ_r = ${r.toFixed(2)}, Young–Laplace pull rises to ${pull.toFixed(2)}× yet early Lucas–Washburn advance slows to ${spd.toFixed(2)}× (arrival time ${(1.0 / r).toFixed(2)}×).`,
          `En un radio más fino ρ_r = ${r.toFixed(2)}, la succión Young–Laplace sube a ${pull.toFixed(2)}× pero el avance temprano Lucas–Washburn baja a ${spd.toFixed(2)}× (tiempo de llegada ${(1.0 / r).toFixed(2)}×).`
        );
      } else {
        pg.setInsight(
          `At wider radius ρ_r = ${r.toFixed(2)}, Young–Laplace pull weakens to ${pull.toFixed(2)}× yet early Lucas–Washburn advance speeds up to ${spd.toFixed(2)}× (arrival time ${(1.0 / r).toFixed(2)}×).`,
          `En un radio más ancho ρ_r = ${r.toFixed(2)}, la succión Young–Laplace baja a ${pull.toFixed(2)}× pero el avance temprano Lucas–Washburn sube a ${spd.toFixed(2)}× (tiempo de llegada ${(1.0 / r).toFixed(2)}×).`
        );
      }
      return;
    }
    if (mode === "cohan") {
      const x = curRh(ctrl);
      const ev = x * x;
      const gap = x - ev;
      pg.setInsight(
        `An open cylinder condensing at ${(x * 100).toFixed(1)}% RH holds water down to RH_evap = ${(ev * 100).toFixed(2)}% (hysteresis gap ${(gap * 100).toFixed(2)}%).`,
        `Un cilindro abierto que condensa a ${(x * 100).toFixed(1)}% RH retiene agua hasta RH_evap = ${(ev * 100).toFixed(2)}% (brecha de histéresis ${(gap * 100).toFixed(2)}%).`
      );
      return;
    }
    const tv = curTime(ctrl);
    const tStr = Math.abs(tv - 2.18862) < 1e-3 ? `t̃* = ${tv.toFixed(4)}` : `t̃ = ${tv.toFixed(2)}`;
    const hw = solveU(tv);
    const hn = 4.0 * solveU(tv / 64.0);
    const stateEn = Math.abs(hn - hw) < 0.005 ? "level at crossover" : (hn > hw ? "narrow pore leads" : "wide pore leads");
    const stateEs = Math.abs(hn - hw) < 0.005 ? "empatados en el cruce" : (hn > hw ? "gana el poro fino" : "gana el poro ancho");
    pg.setInsight(
      `At scaled time ${tStr}, wide pore height is ${hw.toFixed(3)} h₀ versus narrow (ρ_r = 1/4) height ${hn.toFixed(3)} h₀ (${stateEn}).`,
      `En tiempo ${tStr}, el poro ancho marca ${hw.toFixed(3)} h₀ frente al poro fino (ρ_r = 1/4) con ${hn.toFixed(3)} h₀ (${stateEs}).`
    );
  }

  pg.onKey((ev) => {
    if (ev.key === "ArrowRight") { ctrl = clamp(ctrl + 1, 0, 24); slider.setValue(ctrl); sync(); return true; }
    if (ev.key === "ArrowLeft") { ctrl = clamp(ctrl - 1, 0, 24); slider.setValue(ctrl); sync(); return true; }
    return false;
  });

  sync();

  pg.setDraw(() => {
    const pal = pg.pal;
    pg.clear();
    drawPanel(
      pg,
      26,
      56,
      432,
      286,
      mode === "paradox"
        ? pg.L("YOUNG–LAPLACE PULL (1/ρ_r) vs. SPEED (√ρ_r)", "SUCCIÓN (1/ρ_r) vs. RAPIDEZ (√ρ_r)")
        : mode === "cohan"
          ? pg.L("COHAN HYSTERESIS RH_evap = RH_cond²", "HISTÉRESIS DE COHAN RH_evap = RH_cond²")
          : pg.L("GRAVITY RACE: WIDE (ρ_w=1) vs. NARROW (ρ_n=1/4)", "CARRERA: ANCHO (ρ_w=1) vs. FINO (ρ_n=1/4)")
    );
    const x0 = 56, x1 = 434, y0 = 96, y1 = 314;
    pg.line(x0, y1, x1, y1, pal.ink, 1.4);
    pg.line(x0, y0, x0, y1, pal.ink, 1.4);
    const c2d = pg.c2d;

    if (mode === "paradox") {
      const r = curRho(ctrl);
      const pull = 1.0 / r;
      const spd = Math.sqrt(r);
      // Pull curve (minium)
      c2d.save();
      c2d.beginPath();
      for (let i = 0; i <= 60; i += 1) {
        const rv = 0.25 + (i / 60.0) * 1.20;
        const px = x0 + ((rv - 0.25) / 1.20) * (x1 - x0);
        const py = y1 - (Math.min(4.5, 1.0 / rv) / 4.5) * (y1 - y0);
        if (i === 0) c2d.moveTo(px, py); else c2d.lineTo(px, py);
      }
      c2d.strokeStyle = pal.minium;
      c2d.lineWidth = 3.0;
      c2d.stroke();
      c2d.restore();
      // Speed curve (prussian)
      c2d.save();
      c2d.beginPath();
      for (let i = 0; i <= 60; i += 1) {
        const rv = 0.25 + (i / 60.0) * 1.20;
        const px = x0 + ((rv - 0.25) / 1.20) * (x1 - x0);
        const py = y1 - (Math.sqrt(rv) / 4.5) * (y1 - y0);
        if (i === 0) c2d.moveTo(px, py); else c2d.lineTo(px, py);
      }
      c2d.strokeStyle = pal.prussian;
      c2d.lineWidth = 3.0;
      c2d.stroke();
      c2d.restore();

      const mx = x0 + ((r - 0.25) / 1.20) * (x1 - x0);
      const myP = y1 - (Math.min(4.5, pull) / 4.5) * (y1 - y0);
      const myS = y1 - (spd / 4.5) * (y1 - y0);
      pg.line(mx, myP, mx, myS, pal.sienna, 2.0);
      pg.circle(mx, myP, 6.0, pal.minium, pal.card, 1.5);
      pg.circle(mx, myS, 6.0, pal.prussian, pal.card, 1.5);

      drawPanel(pg, 476, 56, 238, 286, pg.L("PULL / SPEED SPLIT", "SUCCIÓN / RAPIDEZ"));
      pg.text(`${pull.toFixed(2)}×`, 595, 134, { align: "center", size: 30, font: "mono", color: pal.minium, readout: ["Pull", "Succión"] });
      pg.text(`${pg.L("Early speed", "Rapidez inicial")}: ${spd.toFixed(2)}×`, 595, 174, { align: "center", size: 12, font: "mono", color: pal.prussian, readout: ["Early speed", "Rapidez inicial"] });
      pg.text(`${pg.L("Arrive time", "Tiempo llegada")}: ${(1.0 / r).toFixed(2)}×`, 595, 200, { align: "center", size: 11, font: "mono", color: pal.slate, readout: ["Arrive time", "Tiempo llegada"] });
      const isUnit = Math.abs(r - 1.0) <= 0.001;
      const col = isUnit ? pal.prussian : (r < 1.0 ? pal.minium : pal.verdigris);
      pg.pill(
        isUnit
          ? pg.L("REFERENCE UNIT PORE", "PORO DE REFERENCIA")
          : (r < 1.0 ? pg.L("HARDER PULL · SLOWER WICK", "MÁS SUCCIÓN · MÁS LENTO") : pg.L("WEAKER PULL · FASTER START", "MENOS SUCCIÓN · MÁS RÁPIDO")),
        595,
        272,
        { align: "center", fill: col, stroke: col, color: pal.card }
      );
      return;
    }

    if (mode === "cohan") {
      const x = curRh(ctrl);
      const ev = x * x;
      const gap = x - ev;
      // Reversible diagonal (sienna dashed)
      pg.line(x0, y1, x1, y0, pal.sienna, 2.0, [5, 4]);
      // Cohan squared curve (prussian)
      c2d.save();
      c2d.beginPath();
      for (let i = 0; i <= 60; i += 1) {
        const xv = i / 60.0;
        const px = x0 + xv * (x1 - x0);
        const py = y1 - (xv * xv) * (y1 - y0);
        if (i === 0) c2d.moveTo(px, py); else c2d.lineTo(px, py);
      }
      c2d.strokeStyle = pal.prussian;
      c2d.lineWidth = 3.0;
      c2d.stroke();
      c2d.restore();
      const mx = x0 + x * (x1 - x0);
      const myRev = y1 - x * (y1 - y0);
      const myEv = y1 - ev * (y1 - y0);
      pg.line(mx, myRev, mx, myEv, pal.minium, 2.6);
      pg.circle(mx, myRev, 4.5, pal.sienna);
      pg.circle(mx, myEv, 6.5, pal.verdigris, pal.card, 1.5);

      drawPanel(pg, 476, 56, 238, 286, pg.L("COHAN EMPTYING RH", "VACIADO COHAN RH"));
      pg.text(`${(ev * 100).toFixed(2)}%`, 595, 142, { align: "center", size: 28, font: "mono", color: pal.prussian, readout: ["Emptying RH_evap", "Vaciado RH_evap"] });
      pg.text(`${pg.L("Condense", "Condensa")}: ${(x * 100).toFixed(1)}%`, 595, 178, { align: "center", size: 11, font: "mono", color: pal.slate, readout: ["Condense RH_cond", "Condensa RH_cond"] });
      pg.text(`ΔRH = ${(gap * 100).toFixed(2)}%`, 595, 202, { align: "center", size: 12, font: "mono", color: pal.minium, readout: ["Gap ΔRH", "Brecha ΔRH"] });
      pg.pill(
        Math.abs(x - 0.5) < 0.01 ? pg.L("PEAK 25% GAP", "BRECHA MÁX. 25%") : pg.L("SQUARED DRYING LAG", "REZAGO CUADRÁTICO"),
        595,
        272,
        { align: "center", fill: pal.verdigris, stroke: pal.verdigris, color: pal.card }
      );
      return;
    }

    // Mode: Gravity race (log10 time from -1.5 to 2.35)
    const tv = curTime(ctrl);
    const hw = solveU(tv);
    const hn = 4.0 * solveU(tv / 64.0);
    // Wide ceiling h = 1.0 dashed
    const yCeil = y1 - (1.0 / 4.25) * (y1 - y0);
    pg.line(x0, yCeil, x1, yCeil, pal.prussian, 1.4, [4, 4]);
    // Wide curve (prussian)
    c2d.save();
    c2d.beginPath();
    for (let i = 0; i <= 64; i += 1) {
      const lt = -1.5 + (i / 64.0) * 3.85;
      const px = x0 + (i / 64.0) * (x1 - x0);
      const py = y1 - (solveU(Math.pow(10.0, lt)) / 4.25) * (y1 - y0);
      if (i === 0) c2d.moveTo(px, py); else c2d.lineTo(px, py);
    }
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 3.0;
    c2d.stroke();
    c2d.restore();
    // Narrow curve (verdigris)
    c2d.save();
    c2d.beginPath();
    for (let i = 0; i <= 64; i += 1) {
      const lt = -1.5 + (i / 64.0) * 3.85;
      const px = x0 + (i / 64.0) * (x1 - x0);
      const py = y1 - ((4.0 * solveU(Math.pow(10.0, lt) / 64.0)) / 4.25) * (y1 - y0);
      if (i === 0) c2d.moveTo(px, py); else c2d.lineTo(px, py);
    }
    c2d.strokeStyle = pal.verdigris;
    c2d.lineWidth = 3.0;
    c2d.stroke();
    c2d.restore();

    const frac = (Math.log10(tv) - (-1.5)) / 3.85;
    const mx = x0 + Math.min(1.0, Math.max(0.0, frac)) * (x1 - x0);
    const myW = y1 - (hw / 4.25) * (y1 - y0);
    const myN = y1 - (hn / 4.25) * (y1 - y0);
    pg.line(mx, y0, mx, y1, pal.minium, 1.5, [4, 3]);
    pg.circle(mx, myW, 6.0, pal.prussian, pal.card, 1.5);
    pg.circle(mx, myN, 6.0, pal.verdigris, pal.card, 1.5);

    drawPanel(pg, 476, 56, 238, 286, pg.L("LIVE HEIGHT h / h₀", "ALTURA EN VIVO h / h₀"));
    pg.text(`h_w: ${hw.toFixed(3)}`, 595, 134, { align: "center", size: 21, font: "mono", color: pal.prussian, readout: ["Wide h_w/h₀", "Ancho h_w/h₀"] });
    pg.text(`h_n: ${hn.toFixed(3)}`, 595, 170, { align: "center", size: 21, font: "mono", color: pal.verdigris, readout: ["Narrow h_n/h₀", "Fino h_n/h₀"] });
    pg.text(`h_n/h_w = ${(hn / Math.max(hw, 1e-9)).toFixed(2)}×`, 595, 204, { align: "center", size: 12, font: "mono", color: pal.slate, readout: ["Ratio h_n/h_w", "Razón h_n/h_w"] });
    const isCross = Math.abs(hn - hw) < 0.005;
    const col = isCross ? pal.minium : (hn > hw ? pal.verdigris : pal.prussian);
    pg.pill(
      isCross ? pg.L("CROSSOVER t̃* = 2.1886", "CRUCE t̃* = 2.1886") : (hn > hw ? pg.L("NARROW OVERTAKES", "FINO REBASA") : pg.L("WIDE LEADS EARLY", "ANCHO LIDERA")),
      595,
      272,
      { align: "center", fill: col, stroke: col, color: pal.card }
    );
  });
}

export function esWaterHpa(tempC) {
  const t = tempC + 273.15;
  const lnP =
    -5.8002206e3 / t
    + 1.3914993
    - 4.8640239e-2 * t
    + 4.1764768e-5 * t * t
    - 1.4452093e-8 * t * t * t
    + 6.5459673 * Math.log(t);
  return Math.exp(lnP) / 100.0;
}

export function esIceHpa(tempC) {
  const t = tempC + 273.15;
  const lnP =
    -5.6745359e3 / t
    + 6.3925247
    - 9.6778430e-3 * t
    + 6.2215701e-7 * t * t
    + 2.0747825e-9 * t * t * t
    - 9.4840240e-13 * t * t * t * t
    + 4.1635019 * Math.log(t);
  return Math.exp(lnP) / 100.0;
}

function assertWetBulbInputs(tempC, rhPct, pressureHpa) {
  if (!Number.isFinite(tempC) || tempC < -50 || tempC > 60) throw new RangeError("tempC out of range");
  if (!Number.isFinite(rhPct) || rhPct < 0 || rhPct > 100) throw new RangeError("rhPct out of range");
  if (!Number.isFinite(pressureHpa) || pressureHpa < 500 || pressureHpa > 1100) throw new RangeError("pressureHpa out of range");
}

export function wetBulbLiquid(tempC, rhPct, pressureHpa = 1013.25) {
  assertWetBulbInputs(tempC, rhPct, pressureHpa);
  const e = (rhPct / 100.0) * esWaterHpa(tempC);
  const w = (0.621945 * e) / (pressureHpa - e);
  let lo = -80.0;
  let hi = tempC;
  for (let i = 0; i < 70; i += 1) {
    const mid = 0.5 * (lo + hi);
    const esw = esWaterHpa(mid);
    if (esw >= pressureHpa) {
      hi = mid;
      continue;
    }
    const ws = (0.621945 * esw) / (pressureHpa - esw);
    const res = (1.006 + 1.86 * w) * (tempC - mid) - (2501.0 + (1.86 - 4.186) * mid) * (ws - w);
    if (res > 0.0) lo = mid; else hi = mid;
  }
  return 0.5 * (lo + hi);
}

export function wetBulbIce(tempC, rhPct, pressureHpa = 1013.25) {
  assertWetBulbInputs(tempC, rhPct, pressureHpa);
  const liq = wetBulbLiquid(tempC, rhPct, pressureHpa);
  if (tempC > 0.0 && liq > 0.0) return liq;
  const e = (rhPct / 100.0) * esWaterHpa(tempC);
  const w = (0.621945 * e) / (pressureHpa - e);
  let lo = -80.0;
  let hi = Math.min(0.0, tempC + 2.0);
  for (let i = 0; i < 70; i += 1) {
    const mid = 0.5 * (lo + hi);
    const esi = mid <= 0.0 ? esIceHpa(mid) : esWaterHpa(mid);
    if (esi >= pressureHpa) {
      hi = mid;
      continue;
    }
    const ws = (0.621945 * esi) / (pressureHpa - esi);
    const res = (1.006 + 1.86 * w) * (tempC - mid) - (2834.0 + (1.86 - 2.11) * mid) * (ws - w);
    if (res > 0.0) lo = mid; else hi = mid;
  }
  return 0.5 * (lo + hi);
}

export function wetBulbStull(tempC, rhPct) {
  assertWetBulbInputs(tempC, rhPct, 1013.25);
  return (
    tempC * Math.atan(0.151977 * Math.sqrt(rhPct + 8.313659))
    + Math.atan(tempC + rhPct)
    - Math.atan(rhPct - 1.676331)
    + 0.00391838 * Math.pow(rhPct, 1.5) * Math.atan(0.023101 * rhPct)
    - 4.686035
  );
}

function eWetBulb(pg) {
  const presets = [
    { key: "winter", en: "Winter -10 °C", es: "Invierno -10 °C", t: -10.0, p: 1013.25 },
    { key: "snow", en: "Snowmaking -5 °C", es: "Nieve -5 °C", t: -5.0, p: 830.0 },
    { key: "cdmx", en: "Mexico City 25 °C", es: "CDMX 25 °C", t: 25.0, p: 774.3 },
    { key: "coast", en: "Humid Coast 35 °C", es: "Costa 35 °C", t: 35.0, p: 1013.25 },
  ];
  let modeIdx = 0;
  let rh = 30;
  const ctrl = pg.addSlider({
    labelEn: "Relative humidity (%)",
    labelEs: "Humedad relativa (%)",
    min: 5,
    max: 100,
    step: 1,
    value: 30,
    format: (v) => `${Math.round(v)}%`,
    onChange: (v) => { rh = v; },
  });
  const modeBtns = presets.map((pr, idx) =>
    pg.addButton(pr.en, pr.es, () => {
      modeIdx = idx;
      modeBtns.forEach((b, j) => b.setAttribute("aria-pressed", String(j === idx)));
      pg.redraw();
    }, idx === 0)
  );
  pg.onKey((key) => {
    if (key === "ArrowLeft") { ctrl.setValue(Math.max(5, rh - 2)); return true; }
    if (key === "ArrowRight") { ctrl.setValue(Math.min(100, rh + 2)); return true; }
    return false;
  });

  pg.onDraw((c2d, pal) => {
    const pr = presets[modeIdx];
    const T = pr.t;
    const P = pr.p;
    const x0 = 64;
    const x1 = 446;
    const y0 = 64;
    const y1 = 312;

    const ysBal = [];
    const ysStu = [];
    for (let r = 5; r <= 100; r += 1) {
      ysBal.push(wetBulbLiquid(T, r, P));
      ysStu.push(wetBulbStull(T, r));
    }
    const yMin = Math.min(...ysBal, ...ysStu) - 0.6;
    const yMax = Math.max(T, ...ysBal, ...ysStu) + 0.6;
    const mapX = (r) => x0 + ((r - 5) / 95) * (x1 - x0);
    const mapY = (v) => y1 - ((v - yMin) / (yMax - yMin)) * (y1 - y0);

    drawPanel(pg, 22, 42, 438, 304, pg.L(`T = ${T} °C · P = ${P.toFixed(0)} hPa`, `T = ${T} °C · P = ${P.toFixed(0)} hPa`));
    pg.line(x0, y1, x1, y1, pal.ink, 1.4);
    pg.line(x0, y0, x0, y1, pal.ink, 1.4);
    // Air temperature ceiling
    const yAir = mapY(T);
    pg.line(x0, yAir, x1, yAir, pal.slate, 1.3, [5, 4]);
    pg.text(`T = ${T} °C`, x1 - 4, yAir - 8, { align: "right", size: 10, font: "mono", color: pal.slate });

    // Stull curve (minium)
    c2d.save();
    c2d.beginPath();
    for (let i = 0; i < ysStu.length; i += 1) {
      const px = mapX(5 + i);
      const py = mapY(ysStu[i]);
      if (i === 0) c2d.moveTo(px, py); else c2d.lineTo(px, py);
    }
    c2d.strokeStyle = pal.minium;
    c2d.lineWidth = 2.8;
    c2d.stroke();
    c2d.restore();

    // Heat-balance curve (prussian)
    c2d.save();
    c2d.beginPath();
    for (let i = 0; i < ysBal.length; i += 1) {
      const px = mapX(5 + i);
      const py = mapY(ysBal[i]);
      if (i === 0) c2d.moveTo(px, py); else c2d.lineTo(px, py);
    }
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 3.0;
    c2d.stroke();
    c2d.restore();

    const twBal = wetBulbLiquid(T, rh, P);
    const twStu = wetBulbStull(T, rh);
    const slopeStu = rh < 100 ? wetBulbStull(T, rh + 1) - twStu : twStu - wetBulbStull(T, rh - 1);
    const mx = mapX(rh);
    pg.line(mx, y0, mx, y1, pal.rule, 1.2, [3, 3]);
    pg.circle(mx, mapY(twStu), 6.0, pal.minium, pal.card, 1.5);
    pg.circle(mx, mapY(twBal), 6.4, pal.prussian, pal.card, 1.5);
    pg.text("5%", x0, y1 + 16, { align: "left", size: 10, font: "mono", color: pal.slate });
    pg.text("50% RH", 0.5 * (x0 + x1), y1 + 16, { align: "center", size: 10, font: "mono", color: pal.slate });
    pg.text("100%", x1, y1 + 16, { align: "right", size: 10, font: "mono", color: pal.slate });

    drawPanel(pg, 476, 42, 238, 304, pg.L("TWO ANSWERS", "DOS RESPUESTAS"));
    pg.text(`${twBal.toFixed(2)} °C`, 595, 118, { align: "center", size: 24, font: "mono", color: pal.prussian, readout: ["Heat balance Tw", "Balance de calor Tw"] });
    pg.text(pg.L("Heat balance", "Balance de calor"), 595, 138, { align: "center", size: 11, color: pal.slate });
    pg.text(`${twStu.toFixed(2)} °C`, 595, 186, { align: "center", size: 24, font: "mono", color: pal.minium, readout: ["Stull Tw", "Stull Tw"] });
    pg.text("Stull (2011)", 595, 206, { align: "center", size: 11, color: pal.slate });
    const diff = twStu - twBal;
    pg.text(`Δ = ${diff >= 0 ? "+" : ""}${diff.toFixed(2)} °C`, 595, 236, { align: "center", size: 13, font: "mono", color: pal.ink });

    let badgeEn = "RISING WITH HUMIDITY";
    let badgeEs = "SUBE CON HUMEDAD";
    let badgeCol = pal.verdigris;
    if (twStu > T) {
      badgeEn = "STULL ABOVE AIR TEMP";
      badgeEs = "STULL ARRIBA DEL AIRE";
      badgeCol = pal.minium;
    } else if (slopeStu < 0) {
      badgeEn = "STULL SLIDING DOWN";
      badgeEs = "STULL BAJA AL SUBIR HR";
      badgeCol = pal.minium;
    } else if (Math.abs(diff) >= 0.8) {
      badgeEn = "ALTITUDE BIAS";
      badgeEs = "SESGO POR ALTITUD";
      badgeCol = pal.sienna;
    }
    pg.pill(pg.L(badgeEn, badgeEs), 595, 294, { align: "center", fill: badgeCol, stroke: badgeCol, color: pal.card });

    let msgEn = `At ${T} °C and ${Math.round(rh)}% RH (${P.toFixed(0)} hPa), the heat balance gives ${twBal.toFixed(2)} °C and Stull gives ${twStu.toFixed(2)} °C.`;
    let msgEs = `A ${T} °C y ${Math.round(rh)}% HR (${P.toFixed(0)} hPa), el balance de calor da ${twBal.toFixed(2)} °C y Stull da ${twStu.toFixed(2)} °C.`;
    if (twStu > T) {
      msgEn += ` Stull sits ${(twStu - T).toFixed(2)} °C warmer than the dry air itself.`;
      msgEs += ` Stull queda ${(twStu - T).toFixed(2)} °C más caliente que el propio aire seco.`;
    } else if (slopeStu < 0) {
      msgEn += " Adding humidity here makes Stull drop while the heat balance rises.";
      msgEs += " Aquí, agregar humedad hace bajar a Stull mientras el balance de calor sube.";
    }
    pg.setInsight(msgEn, msgEs);
  });
}

function airPropsWc(tempC) {
  const tk = tempC + 273.15;
  const k = 0.0241 + 7.5e-5 * tempC;
  const mu = 1.716e-5 * Math.pow(tk / 273.15, 1.5) * (273.15 + 110.4) / (tk + 110.4);
  const rho = 101325.0 / (287.058 * tk);
  return { k, nu: mu / rho, pr: 0.71 };
}

function assertWcInputs(tempC, windMs) {
  if (!Number.isFinite(tempC) || tempC < -60 || tempC > 35) throw new RangeError("tempC out of range");
  if (!Number.isFinite(windMs) || windMs < 0 || windMs > 150) throw new RangeError("windMs out of range");
}

function skinTempRaw(tempC, v10Ms, rTissue = 0.091, tCore = 38.0, vWalk = 1.34) {
  const vFace = vWalk + (2.0 / 3.0) * v10Ms;
  const angleFactor = 1.0 - Math.pow(50.0 / 90.0, 3);
  const sigma = 5.670374419e-8;
  let ts = 0.5 * (tCore + tempC);
  for (let i = 0; i < 50; i += 1) {
    const tf = 0.5 * (ts + tempC);
    const { k, nu, pr } = airPropsWc(tf);
    const re = (Math.max(vFace, 1e-6) * 0.18) / nu;
    const hc = 1.14 * (k / 0.18) * Math.sqrt(re) * Math.pow(pr, 0.4) * angleFactor;
    const tsk = ts + 273.15;
    const tak = tempC + 273.15;
    const hr = 0.98 * sigma * (tsk * tsk + tak * tak) * (tsk + tak);
    const rExt = 1.0 / (hc + hr);
    ts = tCore - (rTissue / (rTissue + rExt)) * (tCore - tempC);
  }
  return ts;
}

export function skinTempCylinder(tempC, v10Ms, rTissue = 0.091, tCore = 38.0, vWalk = 1.34) {
  assertWcInputs(tempC, v10Ms);
  return skinTempRaw(tempC, v10Ms, rTissue, tCore, vWalk);
}

export function wcetCylinder(tempC, v10Ms, rTissue = 0.091, tCore = 38.0, vWalk = 1.34) {
  assertWcInputs(tempC, v10Ms);
  if (v10Ms === 0.0) return tempC;
  const targetTs = skinTempRaw(tempC, v10Ms, rTissue, tCore, vWalk);
  let lo = -160.0;
  let hi = tCore;
  for (let i = 0; i < 70; i += 1) {
    const mid = 0.5 * (lo + hi);
    if (skinTempRaw(mid, 0.0, rTissue, tCore, vWalk) < targetTs) lo = mid; else hi = mid;
  }
  return 0.5 * (lo + hi);
}

const SIPLE_K0_PG = 10.0 * Math.sqrt(1.78816) + 10.45 - 1.78816;

export function wcetSiple(tempC, windMs) {
  assertWcInputs(tempC, windMs);
  const k = 10.0 * Math.sqrt(windMs) + 10.45 - windMs;
  return 33.0 - (k / SIPLE_K0_PG) * (33.0 - tempC);
}

export function wcetNwsRaw(tempC, v10Ms) {
  assertWcInputs(tempC, v10Ms);
  const vKmh = v10Ms * 3.6;
  const vp = Math.pow(vKmh, 0.16);
  return 13.12 + 0.6215 * tempC - 11.37 * vp + 0.3965 * tempC * vp;
}

export function wcetNwsClamped(tempC, v10Ms) {
  assertWcInputs(tempC, v10Ms);
  if (v10Ms * 3.6 < 4.8) return tempC;
  return wcetNwsRaw(tempC, v10Ms);
}

function eWindChill(pg) {
  const presets = [
    { key: "mw20", en: "Mt. Washington -20 °C", es: "Mte. Washington -20 °C", t: -20.0, v: 36.0 },
    { key: "mw28", en: "Summit Gale -28 °C", es: "Ventisca -28 °C", t: -28.0, v: 39.5 },
    { key: "fb45", en: "Fairbanks Calm -45 °C", es: "Fairbanks Calma -45 °C", t: -45.0, v: 0.0 },
    { key: "zero", en: "Freezing 0 °C", es: "Cero 0 °C", t: 0.0, v: 25.0 },
  ];
  let modeIdx = 0;
  let wind = 36.0;
  const ctrl = pg.addSlider({
    labelEn: "Wind speed v (m/s)",
    labelEs: "Velocidad del viento v (m/s)",
    min: 0,
    max: 55,
    step: 0.5,
    value: 36.0,
    format: (v) => `${Number(v).toFixed(1)} m/s`,
    onChange: (v) => { wind = v; },
  });
  const modeBtns = presets.map((pr, idx) =>
    pg.addButton(pr.en, pr.es, () => {
      modeIdx = idx;
      wind = pr.v;
      ctrl.setValue(wind);
      modeBtns.forEach((b, j) => b.setAttribute("aria-pressed", String(j === idx)));
      pg.redraw();
    }, idx === 0)
  );
  pg.onKey((key) => {
    if (key === "ArrowLeft") { ctrl.setValue(Math.max(0, wind - 1)); return true; }
    if (key === "ArrowRight") { ctrl.setValue(Math.min(55, wind + 1)); return true; }
    return false;
  });

  pg.onDraw((c2d, pal) => {
    const pr = presets[modeIdx];
    const T = pr.t;
    const x0 = 64;
    const x1 = 446;
    const y0 = 64;
    const y1 = 312;

    const vs = [];
    for (let v = 0; v <= 55; v += 1) vs.push(v);
    const ysCyl = vs.map((v) => wcetCylinder(T, v));
    const ysNws = vs.map((v) => wcetNwsClamped(T, v));
    const ysSip = vs.map((v) => wcetSiple(T, v));
    const yMin = Math.min(...ysCyl, ...ysNws, ...ysSip) - 2.0;
    const yMax = Math.max(T, ...ysCyl, ...ysNws, ...ysSip) + 2.0;
    const mapX = (v) => x0 + (v / 55.0) * (x1 - x0);
    const mapY = (val) => y1 - ((val - yMin) / (yMax - yMin)) * (y1 - y0);

    drawPanel(pg, 22, 42, 438, 304, pg.L(`T = ${T} °C · v = ${wind.toFixed(1)} m/s (${(wind * 3.6).toFixed(0)} km/h)`, `T = ${T} °C · v = ${wind.toFixed(1)} m/s (${(wind * 3.6).toFixed(0)} km/h)`));
    pg.line(x0, y1, x1, y1, pal.ink, 1.4);
    pg.line(x0, y0, x0, y1, pal.ink, 1.4);
    const x25 = mapX(25.0);
    pg.line(x25, y0, x25, y1, pal.sienna, 1.3, [4, 3]);
    pg.text("25 m/s", x25, y0 - 6, { align: "center", size: 10, font: "mono", color: pal.sienna });
    const yAir = mapY(T);
    pg.line(x0, yAir, x1, yAir, pal.slate, 1.3, [5, 4]);
    pg.text(`T = ${T} °C`, x1 - 4, yAir - 8, { align: "right", size: 10, font: "mono", color: pal.slate });

    // NWS 2001 curve (sienna dashed)
    c2d.save();
    c2d.beginPath();
    c2d.setLineDash([5, 3]);
    for (let i = 0; i < vs.length; i += 1) {
      const px = mapX(vs[i]);
      const py = mapY(ysNws[i]);
      if (i === 0) c2d.moveTo(px, py); else c2d.lineTo(px, py);
    }
    c2d.strokeStyle = pal.sienna;
    c2d.lineWidth = 2.0;
    c2d.stroke();
    c2d.restore();

    // Siple & Passel curve (minium)
    c2d.save();
    c2d.beginPath();
    for (let i = 0; i < vs.length; i += 1) {
      const px = mapX(vs[i]);
      const py = mapY(ysSip[i]);
      if (i === 0) c2d.moveTo(px, py); else c2d.lineTo(px, py);
    }
    c2d.strokeStyle = pal.minium;
    c2d.lineWidth = 2.8;
    c2d.stroke();
    c2d.restore();

    // Two-resistance cylinder curve (prussian)
    c2d.save();
    c2d.beginPath();
    for (let i = 0; i < vs.length; i += 1) {
      const px = mapX(vs[i]);
      const py = mapY(ysCyl[i]);
      if (i === 0) c2d.moveTo(px, py); else c2d.lineTo(px, py);
    }
    c2d.strokeStyle = pal.prussian;
    c2d.lineWidth = 3.0;
    c2d.stroke();
    c2d.restore();

    const wCyl = wcetCylinder(T, wind);
    const wNws = wcetNwsClamped(T, wind);
    const wSip = wcetSiple(T, wind);
    const mx = mapX(wind);
    pg.line(mx, y0, mx, y1, pal.rule, 1.2, [3, 3]);
    pg.circle(mx, mapY(wSip), 6.0, pal.minium, pal.card, 1.5);
    pg.circle(mx, mapY(wCyl), 6.4, pal.prussian, pal.card, 1.5);
    pg.text("0 m/s", x0, y1 + 16, { align: "left", size: 10, font: "mono", color: pal.slate });
    pg.text("25 m/s", x25, y1 + 16, { align: "center", size: 10, font: "mono", color: pal.sienna });
    pg.text("55 m/s", x1, y1 + 16, { align: "right", size: 10, font: "mono", color: pal.slate });

    drawPanel(pg, 476, 42, 238, 304, pg.L("THREE ANSWERS", "TRES RESPUESTAS"));
    pg.text(`${wCyl.toFixed(2)} °C`, 595, 114, { align: "center", size: 23, font: "mono", color: pal.prussian, readout: ["Two-res. cylinder", "Cilindro 2 res."] });
    pg.text(pg.L("Two-res. cylinder", "Cilindro 2 res."), 595, 134, { align: "center", size: 11, color: pal.slate });
    pg.text(`${wSip.toFixed(2)} °C`, 595, 178, { align: "center", size: 23, font: "mono", color: pal.minium, readout: ["Siple & Passel", "Siple y Passel"] });
    pg.text("Siple & Passel (1945)", 595, 198, { align: "center", size: 11, color: pal.slate });
    pg.text(`NWS 2001: ${wNws.toFixed(2)} °C`, 595, 232, { align: "center", size: 12, font: "mono", color: pal.sienna });

    let badgeEn = "COOLING WITH WIND";
    let badgeEs = "ENFRÍA CON EL VIENTO";
    let badgeCol = pal.verdigris;
    if (wSip > T) {
      badgeEn = "SIPLE ABOVE AIR TEMP";
      badgeEs = "SIPLE ARRIBA DEL AIRE";
      badgeCol = pal.minium;
    } else if (wind > 25.0) {
      badgeEn = "SIPLE WARMING PAST 25 M/S";
      badgeEs = "SIPLE SUBE ARRIBA DE 25 M/S";
      badgeCol = pal.minium;
    }
    pg.pill(pg.L(badgeEn, badgeEs), 595, 294, { align: "center", fill: badgeCol, stroke: badgeCol, color: pal.card });

    let msgEn = `At ${T} °C and ${wind.toFixed(1)} m/s (${(wind * 3.6).toFixed(1)} km/h), the two-resistance cylinder gives ${wCyl.toFixed(2)} °C, NWS 2001 gives ${wNws.toFixed(2)} °C, and Siple & Passel gives ${wSip.toFixed(2)} °C.`;
    let msgEs = `A ${T} °C y ${wind.toFixed(1)} m/s (${(wind * 3.6).toFixed(1)} km/h), el cilindro de dos resistencias da ${wCyl.toFixed(2)} °C, NWS 2001 da ${wNws.toFixed(2)} °C y Siple y Passel da ${wSip.toFixed(2)} °C.`;
    if (wSip > T) {
      msgEn += ` Siple & Passel sits ${(wSip - T).toFixed(2)} °C warmer than the air itself.`;
      msgEs += ` Siple y Passel queda ${(wSip - T).toFixed(2)} °C más cálido que el propio aire.`;
    } else if (wind > 25.0) {
      msgEn += " Past 25 m/s, faster wind makes Siple & Passel climb warmer while the cylinder balance keeps cooling.";
      msgEs += " Arriba de 25 m/s, más viento hace subir a Siple y Passel mientras el balance cilíndrico sigue enfriando.";
    }
    pg.setInsight(msgEn, msgEs);
  });
}

export const PLAYGROUNDS = {
  "air-pressure-rises-as-you-climb": eClimb,
  "barriers-pores-clocks": eBarriers,
  "bigger-cooler-cools-less": eBiggerCooler,
  "buckling-imperfection-snap-through-sieve": eBucklingSnap,
  "capillary-wicking-kelvin-hysteresis-sieve": eCapillaryKelvin,
  "coupled-constraints-formal-proof": eCoupled,
  "cycle-affinity-tur-gates": eCycle,
  "damping-paradox-resonance-sieve": eDamping,
  "derived-not-measured": eDerived,
  "diffusive-lag-penetration-sieve": eLag,
  "embedding-winding-steric-sieve": eEmbedding,
  "four-gate-operator-sieve": (pg) => makeGateSieve(pg, 4),
  "fracture-size-effect-fatigue-sieve": eFractureFatigue,
  "how-to-trust-this": eHowToTrustThis,
  "humid-air-cools-wet-cloth": eWetBulb,
  "impedance-quarter-wave-bragg-sieve": eImpedanceBragg,
  "islands-blinders-conditional-survival": eIslands,
  "loophole-free-parallel-horizon": eParallel,
  "mesoscopic-floor": eMesoscopic,
  "multipartite-witnesses-active-clocks": eWitness,
  "porosity-throat-conductance-sieve": ePorosity,
  "satellite-that-never-set": eSatellite,
  "schur-complements-nuisance-identifiability": eSchur,
  "seven-gate-crown-sieve": (pg) => makeGateSieve(pg, 7),
  "stronger-wind-feels-warmer": eWindChill,
  "tensegrity-microcausality-zero-modes": eTensegrity,
};
