/**
 * City Tool C.01 — Rooftop solar annual electricity yield (rooftop-solar-yield.mjs).
 * Native ES module, zero dependencies, zero storage, zero analytics, strict CSP safe (textContent DOM updates only).
 * Reads every coefficient, default, and valid range from ./model.json.
 */

const DRIVER_CANDIDATES = [
  "usable_roof_pct",
  "in_plane_irradiation_kwh_m2_yr",
  "module_efficiency_pct",
  "system_loss_pct",
];

export function formatNumber(x) {
  if (Number.isInteger(x)) {
    return x.toLocaleString("en-US");
  }
  const ax = Math.abs(x);
  if (ax >= 100 || ax === 0) {
    return Math.round(x).toLocaleString("en-US", { maximumFractionDigits: 0 });
  }
  let decimals = 2;
  while (ax < Math.pow(10, 2 - decimals) && decimals < 12) {
    decimals += 1;
  }
  if (ax >= 10) {
    decimals = 1;
  }
  return x.toLocaleString("en-US", {
    minimumFractionDigits: decimals,
    maximumFractionDigits: decimals,
  });
}

function computeCore(vals, coeffs) {
  const stc = coeffs.stc_irradiance_kw_per_m2.value;
  const lossLow = coeffs.thermal_irradiance_loss_low.value;
  const lossHigh = coeffs.thermal_irradiance_loss_high.value;

  const usableArea = vals.roof_area_m2 * (vals.usable_roof_pct / 100);
  const peakKwp = usableArea * (vals.module_efficiency_pct / 100) * stc;
  const idealStc = peakKwp * (vals.in_plane_irradiation_kwh_m2_yr / stc);

  const bosKeep = 1 - vals.system_loss_pct / 100;
  const prLow = (1 - lossHigh) * bosKeep;
  const prHigh = (1 - lossLow) * bosKeep;

  return {
    usableArea,
    peakKwp,
    idealStc,
    prLow,
    prHigh,
    low: idealStc * prLow,
    high: idealStc * prHigh,
  };
}

export function estimateFromModel(rawInputs, model, isEs = false) {
  const coeffs = model.coefficients;
  const specs = model.inputs;
  const vals = {};

  for (const [id, spec] of Object.entries(specs)) {
    const raw = rawInputs[id];
    const label = isEs ? spec.label_es : spec.label_en;
    if (raw === undefined || raw === null || String(raw).trim() === "") {
      return {
        ok: false,
        error: isEs
          ? `Ingrese un número para «${label}» (${formatNumber(spec.min)} – ${formatNumber(spec.max)} ${spec.unit}).`
          : `Enter a number for "${label}" (${formatNumber(spec.min)} – ${formatNumber(spec.max)} ${spec.unit}).`,
      };
    }
    const num = Number(raw);
    if (!Number.isFinite(num) || num < spec.min || num > spec.max) {
      const reason = isEs ? spec.guard_es : spec.guard_en;
      return {
        ok: false,
        error: reason,
      };
    }
    vals[id] = num;
  }

  const core = computeCore(vals, coeffs);
  let bestDriver = DRIVER_CANDIDATES[0];
  let bestSwing = -1;

  for (const cand of DRIVER_CANDIDATES) {
    const spec = specs[cand];
    const atMin = { ...vals, [cand]: spec.min };
    const cMin = computeCore(atMin, coeffs);
    const midMin = 0.5 * (cMin.low + cMin.high);

    const atMax = { ...vals, [cand]: spec.max };
    const cMax = computeCore(atMax, coeffs);
    const midMax = 0.5 * (cMax.low + cMax.high);

    const swing = Math.abs(midMax - midMin);
    if (swing > bestSwing) {
      bestSwing = swing;
      bestDriver = cand;
    }
  }

  return {
    ok: true,
    low: core.low,
    high: core.high,
    unit: model.output_unit || "kWh/yr",
    driver: bestDriver,
  };
}

async function mountCityTool() {
  if (typeof document === "undefined") return;
  const form = document.querySelector('form[data-city-tool="c01"]');
  if (!form) return;

  const section = form.closest(".tp-city-calculator") || document;
  const resultOut = section.querySelector("[data-city-result]");
  const driverRow = section.querySelector("[data-city-driver]");
  const errorEl = section.querySelector("[data-city-error]");
  if (!resultOut || !driverRow || !errorEl) return;

  const modelUrl = new URL("./model.json", import.meta.url);
  const resp = await fetch(modelUrl);
  if (!resp.ok) return;
  const model = Object.freeze(await resp.json());

  const isSpanish = () =>
    (document.documentElement.lang || "").toLowerCase().startsWith("es");

  const update = () => {
    const es = isSpanish();
    const rawInputs = {};
    for (const id of Object.keys(model.inputs)) {
      const field = form.elements.namedItem(id);
      rawInputs[id] = field && "value" in field ? field.value : "";
    }

    const res = estimateFromModel(rawInputs, model, es);
    if (!res.ok) {
      errorEl.textContent = res.error;
      errorEl.hidden = false;
      resultOut.textContent = "—";
      return;
    }

    errorEl.textContent = "";
    errorEl.hidden = true;
    resultOut.textContent = `${formatNumber(res.low)} – ${formatNumber(res.high)} ${res.unit}`;

    const driverSpec = model.inputs[res.driver];
    const spans = driverRow.querySelectorAll("span");
    const driverSpan = spans.length > 1 ? spans[spans.length - 1] : null;
    if (driverSpan && driverSpec) {
      driverSpan.setAttribute("data-en", driverSpec.label_en);
      driverSpan.setAttribute("data-es", driverSpec.label_es);
      driverSpan.textContent = es ? driverSpec.label_es : driverSpec.label_en;
    }
  };

  form.addEventListener("submit", (ev) => {
    ev.preventDefault();
    update();
  });
  form.addEventListener("input", update);
  form.addEventListener("change", update);
  window.addEventListener("tp-lang-change", update);
  update();
}

mountCityTool();
