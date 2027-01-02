/**
 * @module space-observatory
 * Equation-driven WebGL2 (GLSL ES 3.00) observatory for /space/, S.01, S.02 and the homepage.
 *
 * Pipeline:
 * - One std140 uniform block (5 x vec4 = 80 bytes), uploaded once per frame.
 * - Pass 1 (sceneProgram): raymarched backdrop of the active scene.
 * - Pass 2 (meshProgram, partProgram, lineProgram, instancedProgram): the lit lunar base and rover;
 *   up to 32,768 particles whose place, color and brightness come from gl_InstanceID and time in the
 *   vertex shader (no particle buffers, nothing allocated per frame); guide lines; catalog points.
 * - Pass 3 (postProgram): bloom, Narkowicz ACES tone map and dither, from an RGBA16F target where the
 *   browser can render to one, else RGBA8, else straight to the canvas.
 *
 * What the particles obey (each caption says what is drawn rather than computed):
 * - Scene 0: log-periodic shells of a static radiation sphere, r^(-3/4) cos((sqrt(47)/4) ln r), so each
 *   shell is exp(4 pi / sqrt(47)) = 6.2526 times wider than the last. Infalling gas is brightened by
 *   delta^3 / gamma, delta = 1 / (gamma (1 - beta cos theta)). The core (2Gm/(rc^2) = 3/7) has no photon ring.
 * - Scene 1: Zel'dovich map x = q - D sum_j a_j n_j sin(k_j n_j.q + p_j) / k_j; folds are where
 *   an eigenvalue of dx/dq is negative. Then the dwarf-halo recoil model.
 * - Scene 2: real catalog points only. No particles are added to measured data.
 * - Scene 3: drag-free hops and dust under g = 1.625 m/s^2.
 * - Scene 4: dipole lines r = L sin^2(theta) inside the light cylinder R_L = c / Omega, and the
 *   split-monopole current sheet cos(a) cos(th) + sin(a) sin(th) cos(ph - Omega (t - (r - R_L) / v)) = 0.
 * - Scene 5: made-up stars seen from a ship at speed beta. cos(ship) = (cos(star) + beta) / (1 + beta cos(star)),
 *   light shifts by delta = gamma (1 + beta cos(star)), and a star stays a black body, at delta T.
 *   Optional second sky: the thin-wall limit of a warp bubble, stars in place, delta = 1 + beta cos(star).
 * - Scene 6: two textbook pictures of a proton drawn together, circles that link once (nearly stereographic Hopf
 *   fibers, for the B = 1 knot) and a Y-shaped tube, scaled by L in E(L) = L E2 + E4 / L.
 *
 * Strict CSP & Trusted Types: declarative DOM only, zero markup injection,
 * zero inline style mutations, zero workers, zero data or blob URLs.
 */
import { HALO_RECOIL_SUBSET, PANTHEON_SKY_SUBSET, SPIRAL_RUNGS } from "./space-sim-data.mjs";

const MAX_INSTANCES = 480;
// GPU-evaluated particles: no buffer grows with these, only the instance count of one draw call.
export const PARTICLES_DESKTOP = 32768;
export const PARTICLES_COMPACT = 8192;
const PARTICLES_FLOOR = 6000;
const MAX_LINE_VERTICES = 2048;
const FOV_SCALE = 1.68;
const DEFAULT_YAW = -0.58;
const DEFAULT_PITCH = 0.48;
const DEFAULT_ZOOM = 4.65;
const MIN_ZOOM = 2.45;
const MAX_ZOOM = 7.4;
// Where each scene is first seen from: yaw, pitch, distance.
const SCENE_VIEW = [
  { yaw: DEFAULT_YAW, pitch: DEFAULT_PITCH, zoom: DEFAULT_ZOOM },
  { yaw: DEFAULT_YAW, pitch: 0.34, zoom: DEFAULT_ZOOM },
  { yaw: DEFAULT_YAW, pitch: DEFAULT_PITCH, zoom: DEFAULT_ZOOM },
  { yaw: 0.42, pitch: 0.17, zoom: 5.6 },
  { yaw: DEFAULT_YAW, pitch: 0.42, zoom: 4.9 },
  { yaw: 0, pitch: 0, zoom: DEFAULT_ZOOM }, // looking straight ahead
  { yaw: DEFAULT_YAW, pitch: 0.92, zoom: 4.5 },
];
// Scene 5: the speed climbs to 0.994 c in equal steps of rapidity, holds, and comes back.
export const BETA_MAX = 0.994;
const RAPIDITY_MAX = Math.atanh(BETA_MAX);
const SKY_FOV = 0.95; // wider than the other scenes: this one looks out, not at an object
const SKY_CYCLE_S = 30.0;
// Scene 6, with the ruler off: the knot shrinks, rests small, and starts again.
const KNOT_CYCLE_S = 9.0;

function smooth(a, b, x) {
  const k = Math.max(0, Math.min(1, (x - a) / (b - a)));
  return k * k * (3 - 2 * k);
}

// Speed of the near-light scene, as a share of light speed. It opens at top speed, so a picture that never moves
// (reduced motion) shows the sky its caption describes; then it slows to rest and climbs back.
export function skyBetaAt(t) {
  const u = (t / SKY_CYCLE_S + 0.55) % 1;
  return Math.tanh(RAPIDITY_MAX * smooth(0.04, 0.44, u) * (1 - smooth(0.80, 0.98, u)));
}

// With the ruler the knot settles at L = 1, where E(L) = L E2 + E4 / L is least. Without it the energy only falls
// as L shrinks, so nothing stops it; the pace is drawn. A picture that has not moved yet shows it already small.
export function knotSizeAt(t, ruler, still) {
  if (ruler) return 1.0 + 0.035 * Math.sin(1.3 * t);
  if (still) return 0.3;
  const u = (t % KNOT_CYCLE_S) / KNOT_CYCLE_S;
  return 1.0 - 0.9 * smooth(0.05, 0.62, u) + 0.9 * smooth(0.90, 1.0, u);
}
// Lunar hop of S.02 (6 m/s at 35 degrees, g = 1.625 m/s^2), drawn at 0.145 units per meter in real time.
const M_UNIT = 0.145;
const HOP_G = 1.625;
const HOP_VX = 6.0 * Math.cos((35 * Math.PI) / 180);
const HOP_VY = 6.0 * Math.sin((35 * Math.PI) / 180);
export const HOP = {
  flightS: (2 * HOP_VY) / HOP_G,
  rangeM: (2 * HOP_VX * HOP_VY) / HOP_G,
  heightM: (HOP_VY * HOP_VY) / (2 * HOP_G),
  earthRangeM: (2 * HOP_VX * HOP_VY) / 9.81,
  earthHeightM: (HOP_VY * HOP_VY) / (2 * 9.81),
};
const HOP_REST_S = 1.6;
const HOP_Z = 1.62;
const GROUND_Y = -0.34;
// Scene 1 runs in two parts: the folding sheet, then the recoil halo.
const HALO_CYCLE_S = 26.0;
const HALO_START_S = 11.6;
const SHEET_END = 0.6;

const STATE_BLOCK_GLSL = `
layout(std140) uniform SpaceState {
  vec4 u_pack0; // x: width, y: height, z: timeSec, w: zoom
  vec4 u_pack1; // x: yawRad, y: pitchRad, z: theme (0=Limestone, 1=Blueprint), w: sceneMode (0..6)
  vec4 u_pack2; // x: stiffness k, speed beta (scene 5) or size L (scene 6), y: scene 1 cycle phase, scene 3 hop flag or scene 5 bubble flag, z: defectMix, w: directPass
  vec4 u_pack3; // x: fovScale, y: hop cycle time, z: compactFlag, w: brightness share of one particle
  vec4 u_pack4; // rover: xyz position, w: heading (+1 or -1 along x, 0 parked facing +z)
};
struct Cam { vec3 ro; vec3 f; vec3 r; vec3 u; };
Cam spaceCam() {
  float d = u_pack0.w, yw = u_pack1.x, pt = u_pack1.y, m = u_pack1.w;
  vec3 target = vec3(0.0, m < 0.5 ? -0.05 : (m > 2.5 && m < 3.5 ? -0.10 : 0.0), 0.0);
  Cam c;
  c.ro = d * vec3(cos(pt) * sin(yw), sin(pt), cos(pt) * cos(yw));
  c.f = normalize(target - c.ro);
  c.r = normalize(cross(c.f, vec3(0.0, 1.0, 0.0)));
  c.u = cross(c.r, c.f);
  return c;
}
vec2 ndcPerUnit() {
  float m = max(1.0, min(u_pack0.x, u_pack0.y));
  return 2.0 * u_pack3.x * m / max(vec2(1.0), u_pack0.xy);
}
float depthNdc(float z) { return clamp((z - 0.12) / 24.0, 0.0, 1.0) * 2.0 - 1.0; }
`;

const FUNNEL_GLSL = `
// Half turns of the static-core spiral per unit of drawn ln(r). Drawn radius is a compressed log scale:
// one ring here is a factor exp(4 pi / sqrt(47)) = 6.2526 in real radius at k = 1/3.
float halfTurns(float r, float kVal) {
  float w = sqrt(max(0.5, 7.0 + 42.0 * kVal - kVal * kVal)) / (2.0 * (1.0 + kVal));
  return log(max(r, 0.14)) * 2.25 * w / 1.7139137;
}
float funnelHeight(float r, float kVal) {
  float comp = (4.0 * kVal) / (1.0 + 6.0 * kVal + kVal * kVal);
  float depth = 0.50 + 0.80 * comp;
  return -depth / (r + 0.30) + 0.54 + 0.012 * cos(3.14159265 * halfTurns(r, kVal)) * exp(-0.42 * r);
}
`;

const SUN_GLSL = `
// Sun 1.5 degrees up, the most a lunar pole sees; exposure is raised so the ground can be read.
const vec3 SUN = normalize(vec3(0.7505, 0.0262, 0.6603));
const vec3 EARTH = normalize(vec3(0.4200, 0.1050, -0.9015));
float sunVis(vec3 p) {
  vec3 lo[5]; vec3 hi[5];
  lo[0] = vec3(-0.62, -0.34, -0.87); hi[0] = vec3(0.45, 0.17, 0.46);
  lo[1] = vec3(0.52, -0.34, -0.74); hi[1] = vec3(1.28, 0.06, 0.33);
  lo[2] = vec3(-1.13, -0.34, -0.39); hi[2] = vec3(-0.87, 0.28, -0.13);
  lo[3] = vec3(-1.29, -0.34, 0.19); hi[3] = vec3(-1.20, 0.34, 0.99);
  vec3 rh = abs(u_pack4.w) > 0.5 ? vec3(0.25, 0.14, 0.17) : vec3(0.17, 0.14, 0.25);
  vec3 rc = u_pack4.xyz + vec3(0.0, 0.16, 0.0);
  lo[4] = rc - rh; hi[4] = rc + rh;
  for (int i = 0; i < 5; i++) {
    if (all(greaterThan(p, lo[i] - 0.012)) && all(lessThan(p, hi[i] + 0.012))) continue;
    vec3 a = (lo[i] - p) / SUN, b = (hi[i] - p) / SUN;
    vec3 mn = min(a, b), mx = max(a, b);
    float t0 = max(max(mn.x, mn.y), mn.z), t1 = min(min(mx.x, mx.y), mx.z);
    if (t1 > max(t0, 0.0)) return 0.0;
  }
  return 1.0;
}
`;

const PASS1_VS = `#version 300 es
in vec2 a_pos;
out vec2 v_uv;
void main() {
  v_uv = a_pos * 0.5 + 0.5;
  gl_Position = vec4(a_pos, 0.0, 1.0);
}
`;

const PASS1_FS = `#version 300 es
precision highp float;
precision highp int;
${STATE_BLOCK_GLSL}
${FUNNEL_GLSL}
${SUN_GLSL}
in vec2 v_uv;
out vec4 fragColor;

float hash21(vec2 p) {
  p = fract(p * vec2(123.34, 456.21));
  p += dot(p, p + 45.32);
  return fract(p.x * p.y);
}

uvec3 pcg3(uvec3 v) {
  v = v * 1664525u + 1013904223u;
  v.x += v.y * v.z; v.y += v.z * v.x; v.z += v.x * v.y;
  v ^= v >> 16u;
  v.x += v.y * v.z; v.y += v.z * v.x; v.z += v.x * v.y;
  return v;
}

// Round background stars: one candidate per cell of a grid on the unit sphere. Decorative, not a catalog.
vec3 starField(vec3 rd, float n, float keep) {
  vec3 cell = floor(rd * n);
  vec3 h = vec3(pcg3(uvec3(ivec3(cell) + 512))) / 4294967296.0;
  if (h.x > keep) return vec3(0.0);
  vec3 dir = normalize(cell + 0.2 + 0.6 * fract(h.yzx * 17.0));
  // Keep only stars whose whole disc fits in this cell, so none is cut in half at a border.
  vec3 inCell = dir * n - cell;
  if (any(lessThan(min(inCell, 1.0 - inCell), vec3(0.13)))) return vec3(0.0);
  float d = length(rd - dir) * n;
  float mag = h.x / keep;
  float s = exp(-d * d * 260.0) * (0.10 + 0.9 * mag * mag * mag);
  return mix(vec3(0.68, 0.82, 1.0), vec3(1.0, 0.86, 0.64), h.z) * s;
}

vec3 funnelNormal(vec3 p, float kVal) {
  float r = max(length(p.xz), 0.02), e = 0.012;
  float dh = (funnelHeight(r + e, kVal) - funnelHeight(max(r - e, 0.01), kVal)) / (2.0 * e);
  return normalize(vec3(-dh * p.x / r, 1.0, -dh * p.z / r));
}

float rayClosestDist(vec3 ro, vec3 rd, vec3 pt) {
  float t = max(0.0, dot(pt - ro, rd));
  return length(ro + rd * t - pt);
}

vec2 intersectSphere(vec3 ro, vec3 rd, float rad) {
  float b = dot(ro, rd);
  float c = dot(ro, ro) - rad * rad;
  float h = b * b - c;
  if (h < 0.0) return vec2(1.0, -1.0);
  h = sqrt(h);
  return vec2(-b - h, -b + h);
}

vec3 skyBackdrop(vec3 rd, float theme, float mode, float tSec) {
  float elev = clamp(rd.y * 0.5 + 0.5, 0.0, 1.0);
  // True deep obsidian sky in linear space (post gamma 1/2.2 lifts 0.004 -> ~0.08 sRGB).
  vec3 zenith = mix(vec3(0.0022, 0.0038, 0.0105), vec3(0.0010, 0.0020, 0.0062), theme);
  vec3 horiz = mix(vec3(0.0055, 0.0110, 0.0255), vec3(0.0032, 0.0065, 0.0165), theme);
  vec3 col = mix(horiz, zenith, smoothstep(0.10, 0.90, elev));

  // Decorative stars, but never among the measured supernovae of scene 2.
  if (mode < 1.5 || mode > 2.5) col += starField(rd, 34.0, 0.22) * 0.9;
  return col;
}

vec3 renderSpiralMetric(vec3 ro, vec3 rd, float kVal, float defectMix, float tSec, float theme) {
  vec3 col = skyBackdrop(rd, theme, 0.0, tSec);

  // Subtle reference equatorial coordinate grid fading smoothly outward.
  if (rd.y < -0.02) {
    float tPl = (0.52 - ro.y) / rd.y;
    if (tPl > 0.0 && tPl < 18.0) {
      vec3 pPl = ro + rd * tPl;
      float rr = length(pPl.xz);
      if (rr > 1.75 && rr < 4.8) {
        vec2 g = abs(fract(pPl.xz * 1.25) - 0.5);
        float gl = (1.0 - smoothstep(0.0, 0.028, min(g.x, g.y)));
        float fade = smoothstep(1.75, 2.35, rr) * (1.0 - smoothstep(2.9, 4.8, rr)) * 0.14;
        col += vec3(0.22, 0.50, 0.82) * gl * fade;
      }
    }
  }

  // Intersect tight vertical slab [y = -2.25, y = 0.64] so raymarch steps stay dense and artifact-free.
  float tStart = 0.15;
  float tEnd = 10.5;
  if (abs(rd.y) > 0.0001) {
    float ta = (-2.25 - ro.y) / rd.y;
    float tb = (0.64 - ro.y) / rd.y;
    tStart = max(tStart, min(ta, tb));
    tEnd = min(tEnd, max(ta, tb));
  }

  bool hit = false;
  float tHit = tStart;
  if (tStart < tEnd) {
    float dt = (tEnd - tStart) / 64.0;
    float tPrev = tStart;
    for (int i = 0; i <= 64; i++) {
      float t = tStart + float(i) * dt;
      vec3 p = ro + rd * t;
      float r = length(p.xz);
      if (r <= 2.38 && r >= 0.12) {
        float h = funnelHeight(r, kVal);
        if (p.y <= h) {
          hit = true;
          float tA = tPrev;
          float tB = t;
          for (int b = 0; b < 6; b++) {
            float tM = 0.5 * (tA + tB);
            vec3 pm = ro + rd * tM;
            float rm = max(0.12, length(pm.xz));
            float hm = funnelHeight(rm, kVal);
            if (pm.y <= hm) tB = tM;
            else tA = tM;
          }
          tHit = 0.5 * (tA + tB);
          break;
        }
      }
      tPrev = t;
    }
  }

  float isRad = 1.0 - smoothstep(0.008, 0.042, abs(kVal - 0.333333));
  float isMin = 1.0 - smoothstep(0.008, 0.042, abs(kVal - 0.636364));

  vec3 accentCore = mix(vec3(0.28, 0.64, 0.98), vec3(1.0, 0.44, 0.20), isRad);
  accentCore = mix(accentCore, vec3(0.18, 0.94, 0.72), isMin);

  if (hit) {
    vec3 pHit = ro + rd * tHit;
    float r = length(pHit.xz);
    float th = atan(pHit.z, pHit.x);
    vec3 n = funnelNormal(pHit, kVal);
    if (dot(n, -rd) < 0.0) n = -n;
    vec3 lDir = normalize(vec3(0.45, 0.85, 0.35));
    float diff = max(dot(n, lDir), 0.0);
    float fres = pow(1.0 - max(dot(n, -rd), 0.0), 3.0);
    vec3 hv = normalize(lDir - rd);
    float spec = pow(max(dot(n, hv), 0.0), 32.0);

    // Shells only: the collapse is spherically symmetric, so nothing here may turn around the axis.
    float turns = halfTurns(r, kVal);
    float ringLine = (1.0 - smoothstep(0.0, 0.030, abs(fract(turns + 0.5) - 0.5)));
    float shell = pow(0.5 + 0.5 * cos(6.2831853 * turns), 3.0) * (1.0 - smoothstep(0.24, 2.05, r));
    float spokeLine = (1.0 - smoothstep(0.0, 0.022, abs(fract((th / 6.2831853) * 12.0) - 0.5)));

    float depthShade = (1.0 - smoothstep(0.20, 2.05, r));
    vec3 baseCol = mix(vec3(0.010, 0.024, 0.056), vec3(0.032, 0.088, 0.195), depthShade);
    vec3 lit = baseCol * (0.30 + 0.85 * diff) + vec3(0.28, 0.48, 0.78) * spec * 0.45;
    lit += mix(vec3(0.16, 0.54, 0.90), accentCore, 0.45) * ringLine * (0.28 + 0.42 * depthShade);
    lit += vec3(0.18, 0.46, 0.78) * spokeLine * 0.16;
    lit += accentCore * shell * 0.22;
    lit += vec3(0.24, 0.68, 1.0) * fres * 0.34;

    // Silky radial feather ending well inside the raymarch radius so outer edge never stair-steps.
    float edgeFade = 1.0 - smoothstep(1.52, 2.08, r);
    col = mix(col, lit, edgeFade);
  }

  // Throat glow. No photon ring is drawn: inside this core r dnu/dr = 2k/(1+k) = 1/2, never the 1 a light ring needs.
  float dCore = rayClosestDist(ro, rd, vec3(0.0, -0.35, 0.0));
  col += vec3(0.95, 0.58, 0.18) * exp(-dCore * dCore * 16.0) * 0.30;

  float shockGlow = 0.0;
  float tanCs = clamp(sqrt(max(0.02, kVal)), 0.14, 0.94);

  float tStartVol = max(0.35, length(ro) - 2.65);
  for (int i = 0; i < 40 && defectMix > 0.005; i++) {
    float t = tStartVol + float(i) * 0.132;
    vec3 p = ro + rd * t;
    float r = length(p.xz);
    // Acoustic sonic cone (y = 3 throat) opening angle tan(alpha) = sqrt(k)
    float yc = p.y + 0.02;
    if (yc > 0.02 && yc < 1.32) {
      float coneR = 0.14 + yc * tanCs;
      float dCone = abs(r - coneR);
      float fadeY = smoothstep(0.02, 0.12, yc) * (1.0 - smoothstep(0.95, 1.32, yc));
      if (defectMix > 0.005) {
        float pulse = 0.22 + 0.78 * fract(tSec * 0.52);
        float dShock = abs(yc - pulse * 1.15);
        shockGlow += exp(-dCone * dCone * 130.0) * exp(-dShock * dShock * 95.0) * fadeY * 0.24;
      }
    }
  }

  if (defectMix > 0.005) {
    col += vec3(1.0, 0.22, 0.18) * min(shockGlow, 2.4);
  }
  return col;
}

vec3 renderHaloWell(vec3 ro, vec3 rd, float tSec, float theme) {
  vec3 sky = skyBackdrop(rd, theme, 1.0, tSec);
  float show = smoothstep(0.60, 0.66, u_pack2.y) * (1.0 - smoothstep(0.96, 1.0, u_pack2.y));
  if (show <= 0.0) return sky;
  vec3 col = vec3(0.0);

  // Subtle equatorial kpc scale grid (2, 4, 6, 8 kpc -> r = 0.48, 0.95, 1.43, 1.90).
  if (abs(rd.y) > 0.015) {
    float tPl = -ro.y / rd.y;
    if (tPl > 0.0 && tPl < 18.0) {
      vec3 p = ro + rd * tPl;
      float r = length(p.xz);
      if (r < 2.2) {
        float ring = (1.0 - smoothstep(0.0, 0.018, abs(fract(r / 0.476 + 0.5) - 0.5) * 0.476));
        float crossLine = (1.0 - smoothstep(0.0, 0.014, min(abs(p.x), abs(p.z))));
        float fade = 1.0 - smoothstep(1.65, 2.2, r);
        col += vec3(0.18, 0.44, 0.68) * (ring * 0.34 + crossLine * 0.16) * fade;
      }
    }
  }

  // Translucent surviving dwarf-halo potential core (V_max = 15 km/s, r_s = 1.74 kpc ~ 0.41 units).
  float d0 = rayClosestDist(ro, rd, vec3(0.0));
  col += vec3(0.14, 0.62, 0.72) * exp(-d0 * d0 * 6.5) * 0.34;
  col += vec3(0.45, 0.88, 0.95) * exp(-d0 * d0 * 32.0) * 0.42;

  // Gentle expanding decay-wave shell echoing rate = 0.54/t.
  float wRad = 0.45 + 1.45 * fract(tSec * 0.16);
  vec2 sp = intersectSphere(ro, rd, wRad);
  if (sp.y > 0.0 && sp.x > 0.0) {
    vec3 pHit = ro + rd * sp.x;
    vec3 n = normalize(pHit);
    float rim = pow(1.0 - abs(dot(n, -rd)), 3.5);
    float waveFade = (1.0 - (wRad - 0.45) / 1.45);
    col += vec3(1.0, 0.58, 0.24) * rim * waveFade * 0.30;
  }

  // Outer virial halo boundary halo.
  vec2 spCore = intersectSphere(ro, rd, 0.42);
  if (spCore.y > 0.0 && spCore.x > 0.0) {
    vec3 nC = normalize(ro + rd * spCore.x);
    float rimC = pow(1.0 - abs(dot(nC, -rd)), 2.6);
    col += vec3(0.28, 0.86, 0.84) * rimC * 0.48;
  }
  return sky + col * show;
}

vec3 renderSupernovaSky(vec3 ro, vec3 rd, float tSec, float theme) {
  vec3 col = skyBackdrop(rd, theme, 2.0, tSec);

  // Equatorial log-redshift rings: z = 0.1, 0.5, 1.0, 2.0 mapped onto unit sphere R_cmb = 2.05.
  if (abs(rd.y) > 0.015) {
    float tPl = -ro.y / rd.y;
    if (tPl > 0.0 && tPl < 18.0) {
      vec3 p = ro + rd * tPl;
      float r = length(p.xz);
      if (r < 2.06) {
        float c0 = (1.0 - smoothstep(0.0, 0.014, abs(r - 0.36)));
        float c1 = (1.0 - smoothstep(0.0, 0.014, abs(r - 0.86)));
        float c2 = (1.0 - smoothstep(0.0, 0.014, abs(r - 1.24)));
        float c3 = (1.0 - smoothstep(0.0, 0.016, abs(r - 1.66)));
        float mer = (1.0 - smoothstep(0.0, 0.012, min(abs(p.x), abs(p.z))));
        col += vec3(0.28, 0.54, 0.86) * ((c0 + c1 + c2 + c3) * 0.30 + mer * 0.14);
      }
    }
  }

  // Translucent schematic CMB z = 1090 oldest-light boundary sphere (back + faint front rim).
  vec2 sp = intersectSphere(ro, rd, 2.05);
  if (sp.y > 0.0) {
    float tBack = sp.y;
    if (tBack > 0.0) {
      vec3 pB = normalize(ro + rd * tBack);
      // Schematic acoustic mottling harmonic pattern (not pixel-level Planck sky data).
      float m1 = sin(pB.x * 7.2 + pB.y * 5.4) * cos(pB.z * 6.8 - pB.x * 3.1);
      float m2 = sin(pB.y * 13.0 - pB.z * 11.2 + 1.2) * cos(pB.x * 10.6 + pB.z * 7.4);
      float patchVal = 0.5 + 0.32 * m1 + 0.18 * m2;
      vec3 cmbTint = mix(vec3(0.025, 0.075, 0.21), vec3(0.62, 0.28, 0.08), smoothstep(0.22, 0.82, patchVal));
      float latGrid = (1.0 - smoothstep(0.0, 0.015, abs(fract(asin(clamp(pB.y, -1.0, 1.0)) * 2.546) - 0.5)));
      float lonGrid = (1.0 - smoothstep(0.0, 0.015, abs(fract(atan(pB.z, pB.x) * 1.9098) - 0.5)));
      col += cmbTint * 0.035 + vec3(0.24, 0.54, 0.88) * (latGrid + lonGrid) * 0.06;
    }
    if (sp.x > 0.0) {
      vec3 nF = normalize(ro + rd * sp.x);
      float rim = pow(1.0 - abs(dot(nF, -rd)), 3.6);
      col += vec3(0.95, 0.64, 0.28) * rim * 0.20;
      col += vec3(0.32, 0.64, 1.0) * rim * 0.08;
    }
  }

  // Subtle observer origin glow.
  float d0 = rayClosestDist(ro, rd, vec3(0.0));
  col += vec3(0.86, 0.92, 1.0) * exp(-d0 * d0 * 95.0) * 0.55;
  return col;
}

vec3 renderLunarCrater(vec3 ro, vec3 rd, float tSec, float theme) {
  // Pure vacuum lunar sky: pitch black with sharp pinpoint stars (zero atmospheric haze).
  float elev = clamp(rd.y, -1.0, 1.0);
  vec3 col = mix(vec3(0.0012, 0.0016, 0.0028), vec3(0.0005, 0.0008, 0.0016), clamp(elev + 0.15, 0.0, 1.0));
  if (rd.y > -0.12) col += starField(rd, 40.0, 0.26) * 1.1;

  // The sun's disc is half a degree wide; Earth's is two, low over the rim and lit from the side.
  float sDot = max(dot(rd, SUN), 0.0);
  col += vec3(1.0, 0.95, 0.86) * smoothstep(0.999975, 0.99999, sDot) * 6.0;
  col += vec3(1.0, 0.82, 0.56) * pow(sDot, 220.0) * 0.10;
  float eDot = dot(rd, EARTH);
  if (eDot > 0.9998) {
    vec3 off = (rd - EARTH * eDot) / 0.0175;
    float r2 = dot(off, off);
    if (r2 < 1.0) {
      vec3 nE = normalize(off - EARTH * sqrt(1.0 - r2));
      float lit = smoothstep(-0.05, 0.35, dot(nE, SUN));
      float cloud = 0.5 + 0.5 * sin(nE.x * 9.0 + nE.y * 4.0) * cos(nE.y * 11.0);
      col = mix(vec3(0.05, 0.20, 0.52), vec3(0.80, 0.90, 1.0), cloud * 0.6) * (0.03 + 1.3 * lit);
    }
  }

  // Raymarch curved Shackleton crater rim & micro-cratered regolith floor.
  float tMin = 0.2;
  float tMax = 26.0;
  float dt = (tMax - tMin) / 72.0;
  bool hit = false;
  float tPrev = tMin;
  float tHit = tMin;
  for (int i = 0; i <= 72; i++) {
    float t = tMin + float(i) * dt;
    vec3 p = ro + rd * t;
    float r = length(p.xz);
    float h = -0.34 - 0.012 * r * r + 0.065 * sin(p.x * 0.65) * cos(p.z * 0.58)
            + 0.022 * sin(p.x * 2.1 + p.z * 1.4) * exp(-0.08 * r);
    // Keep central landing plateau flat under the habitat vaults & rover.
    float flatMask = smoothstep(1.9, 3.6, r);
    h = mix(-0.34, h, flatMask);
    if (p.y <= h) {
      hit = true;
      float tA = tPrev;
      float tB = t;
      for (int b = 0; b < 5; b++) {
        float tM = 0.5 * (tA + tB);
        vec3 pm = ro + rd * tM;
        float rm = length(pm.xz);
        float hm = mix(-0.34, -0.34 - 0.012 * rm * rm + 0.065 * sin(pm.x * 0.65) * cos(pm.z * 0.58) + 0.022 * sin(pm.x * 2.1 + pm.z * 1.4) * exp(-0.08 * rm), smoothstep(1.9, 3.6, rm));
        if (pm.y <= hm) tB = tM;
        else tA = tM;
      }
      tHit = 0.5 * (tA + tB);
      break;
    }
    tPrev = t;
  }

  if (hit) {
    vec3 p = ro + rd * tHit;
    float r = length(p.xz);
    float eps = 0.06;
    float fm = smoothstep(1.9, 3.6, r);
    float hL = mix(-0.34, -0.34 - 0.012 * dot(p.xz - vec2(eps, 0.0), p.xz - vec2(eps, 0.0)) + 0.065 * sin((p.x - eps) * 0.65) * cos(p.z * 0.58), fm);
    float hR = mix(-0.34, -0.34 - 0.012 * dot(p.xz + vec2(eps, 0.0), p.xz + vec2(eps, 0.0)) + 0.065 * sin((p.x + eps) * 0.65) * cos(p.z * 0.58), fm);
    float hD = mix(-0.34, -0.34 - 0.012 * dot(p.xz - vec2(0.0, eps), p.xz - vec2(0.0, eps)) + 0.065 * sin(p.x * 0.65) * cos((p.z - eps) * 0.58), fm);
    float hU = mix(-0.34, -0.34 - 0.012 * dot(p.xz + vec2(0.0, eps), p.xz + vec2(0.0, eps)) + 0.065 * sin(p.x * 0.65) * cos((p.z + eps) * 0.58), fm);
    vec3 n = normalize(vec3(hL - hR, 2.0 * eps, hD - hU));
    float grain = 0.90 + 0.10 * hash21(floor(p.xz * 60.0));
    // Lit ground is set to one for level soil, so slopes facing the low sun stay readable.
    float diff = clamp(dot(n, SUN) / SUN.y, 0.0, 2.4) * sunVis(p + vec3(0.0, 0.012, 0.0));
    float ringFade = 1.0 - smoothstep(9.0, 15.0, r);
    vec3 regCol = vec3(0.25, 0.24, 0.225) * grain * (0.045 + 0.62 * diff) + vec3(0.012, 0.018, 0.028);
    // Soft concentric engineering pad grid around the outpost (r <= 2.4).
    float padGrid = (1.0 - smoothstep(0.0, 0.025, min(abs(fract(p.x * 1.6) - 0.5), abs(fract(p.z * 1.6) - 0.5)))) * (1.0 - smoothstep(1.6, 2.4, r));
    regCol += vec3(0.24, 0.52, 0.72) * padGrid * 0.14;
    col = mix(col, regCol, ringFade);
  }
  return col;
}

// Neutron star, enlarged. The magnetic axis leans 40 degrees from the spin axis and turns with it.
vec3 renderPulsar(vec3 ro, vec3 rd, float tSec, float theme) {
  vec3 col = skyBackdrop(rd, theme, 4.0, tSec);
  vec2 sp = intersectSphere(ro, rd, 0.10);
  float d0 = rayClosestDist(ro, rd, vec3(0.0));
  col += vec3(0.50, 0.70, 1.0) * exp(-d0 * d0 * 46.0) * 0.20;
  if (sp.y > 0.0 && sp.x > 0.0) {
    vec3 n = normalize(ro + rd * sp.x);
    float ph = 0.9 * tSec;
    vec3 mu = vec3(0.6428 * cos(ph), 0.7660, 0.6428 * sin(ph));
    float cap = smoothstep(0.86, 0.97, abs(dot(n, mu)));
    float limb = 0.35 + 0.65 * max(dot(n, -rd), 0.0);
    col = mix(vec3(0.34, 0.52, 0.86), vec3(1.5, 1.3, 1.1), cap) * limb;
  }
  return col;
}

// The ship's sky is all stars. The ring and the cross are lines laid over them (see fillGeometryBuffers).
vec3 renderShipSky() {
  return vec3(0.0016, 0.0022, 0.0042);
}

vec3 renderKnot(vec3 ro, vec3 rd) {
  vec3 col = vec3(0.004, 0.007, 0.016); // no stars: this is smaller than an atom
  float L = u_pack2.x;
  // The energy is gathered near the middle: a soft glow of the knot's own size.
  float d0 = rayClosestDist(ro, rd, vec3(0.0));
  col += vec3(0.22, 0.46, 0.86) * exp(-d0 * d0 * 2.6 / (L * L)) * 0.15;
  // Y-shaped tube: three arms at 120 degrees from the middle to the quarks.
  for (int i = 0; i < 3; i++) {
    float a = 1.5707963 + 2.0943951 * float(i);
    vec3 q = 0.62 * L * vec3(cos(a), 0.0, sin(a));
    // Closest approach of the view ray to the arm.
    vec3 u = normalize(q);
    float b = dot(rd, u), dd = dot(rd, -ro), e = dot(u, -ro);
    float den = max(1.0e-4, 1.0 - b * b);
    float sArm = clamp((b * dd - e) / den, 0.0, length(q));
    float dArm = rayClosestDist(ro, rd, u * sArm);
    float rT = 0.070 * L;
    col += vec3(1.0, 0.56, 0.22) * exp(-dArm * dArm / (rT * rT)) * 0.42;
    float dQ = rayClosestDist(ro, rd, q);
    float rQ = 0.085 * L;
    col += vec3(1.0, 0.86, 0.66) * exp(-dQ * dQ / (rQ * rQ)) * 1.1;
  }
  return col;
}

void main() {
  vec2 res = u_pack0.xy;
  float tSec = u_pack0.z;
  float theme = u_pack1.z;
  float mode = u_pack1.w;
  float kVal = u_pack2.x;
  float defectMix = u_pack2.z;
  float directPass = u_pack2.w;

  vec2 coord = (gl_FragCoord.xy - 0.5 * res) / max(1.0, min(res.x, res.y));
  Cam cam = spaceCam();
  vec3 ro = cam.ro;
  vec3 rd = normalize(cam.f * u_pack3.x + cam.r * coord.x + cam.u * coord.y);

  vec3 col;
  if (mode < 0.5) col = renderSpiralMetric(ro, rd, kVal, defectMix, tSec, theme);
  else if (mode < 1.5) col = renderHaloWell(ro, rd, tSec, theme);
  else if (mode < 2.5) col = renderSupernovaSky(ro, rd, tSec, theme);
  else if (mode < 3.5) col = renderLunarCrater(ro, rd, tSec, theme);
  else if (mode < 4.5) col = renderPulsar(ro, rd, tSec, theme);
  else if (mode < 5.5) col = renderShipSky();
  else col = renderKnot(ro, rd);

  if (directPass > 0.5) {
    col = clamp((col * (2.51 * col + 0.03)) / (col * (2.43 * col + 0.59) + 0.14), 0.0, 1.0);
    col = pow(col, vec3(1.0 / 2.2));
  }
  fragColor = vec4(col, 1.0);
}
`;

const INST_VS = `#version 300 es
${STATE_BLOCK_GLSL}
in vec2 a_quad;
in vec4 a_instPosSize;
in vec4 a_instColorAlpha;
out vec2 v_local;
out vec4 v_color;
out float v_depthFade;

void main() {
  Cam cam = spaceCam();
  vec3 rel = a_instPosSize.xyz - cam.ro;
  float z = dot(rel, cam.f);
  v_local = a_quad;
  v_color = a_instColorAlpha;
  v_depthFade = clamp(1.22 - 0.14 * (z - u_pack0.w * 0.65), 0.36, 1.15);
  if (z <= 0.12) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  vec2 at = vec2(dot(rel, cam.r), dot(rel, cam.u)) + a_quad * a_instPosSize.w;
  gl_Position = vec4(at / z * ndcPerUnit(), depthNdc(z), 1.0);
}
`;

const INST_FS = `#version 300 es
precision highp float;
in vec2 v_local;
in vec4 v_color;
in float v_depthFade;
out vec4 fragColor;

void main() {
  float d2 = dot(v_local, v_local);
  if (d2 > 1.0) discard;
  float halo = exp(-d2 * 4.4);
  float core = exp(-d2 * 18.0);
  vec3 col = v_color.rgb * (halo * 0.85 + core * 1.15) * v_depthFade;
  float alpha = (halo * 0.65 + core * 0.55) * v_color.a * v_depthFade;
  fragColor = vec4(col * alpha * alpha, 1.0);
}
`;

const LINE_VS = `#version 300 es
${STATE_BLOCK_GLSL}
in vec3 a_pos;
in vec4 a_col;
out vec4 v_col;

void main() {
  Cam cam = spaceCam();
  vec3 rel = a_pos - cam.ro;
  float z = max(0.12, dot(rel, cam.f));
  gl_Position = vec4(vec2(dot(rel, cam.r), dot(rel, cam.u)) / z * ndcPerUnit(), depthNdc(z), 1.0);
  v_col = a_col;
}
`;

const LINE_FS = `#version 300 es
precision highp float;
in vec4 v_col;
out vec4 fragColor;
void main() {
  fragColor = vec4(v_col.rgb * v_col.a * v_col.a, v_col.a * v_col.a); // only the ship's sky uses this alpha, to cover stars
}
`;

const MESH_VS = `#version 300 es
${STATE_BLOCK_GLSL}
in vec3 a_pos;
in vec3 a_nrm;
in vec3 a_col;
in float a_emissive;
uniform float u_isRover;
out vec3 v_nrm;
out vec3 v_col;
out float v_emissive;
out vec3 v_pos;

void main() {
  vec3 p = a_pos, n = a_nrm;
  if (u_isRover > 0.5) {
    // The rover mesh is built at the origin facing +z; heading turns it along the hop.
    float h = u_pack4.w;
    if (abs(h) > 0.5) { p = vec3(h * p.z, p.y, -h * p.x); n = vec3(h * n.z, n.y, -h * n.x); }
    p += u_pack4.xyz;
  }
  Cam cam = spaceCam();
  vec3 rel = p - cam.ro;
  float z = max(0.15, dot(rel, cam.f));
  gl_Position = vec4(vec2(dot(rel, cam.r), dot(rel, cam.u)) / z * ndcPerUnit(), depthNdc(z), 1.0);
  v_nrm = n;
  v_col = a_col;
  v_emissive = a_emissive;
  v_pos = p;
}
`;

const MESH_FS = `#version 300 es
precision highp float;
${STATE_BLOCK_GLSL}
${SUN_GLSL}
in vec3 v_nrm;
in vec3 v_col;
in float v_emissive;
in vec3 v_pos;
out vec4 fragColor;

void main() {
  vec3 n = normalize(v_nrm);
  if (dot(n, spaceCam().ro - v_pos) < 0.0) n = -n;
  float diff = max(dot(n, SUN), 0.0) * sunVis(v_pos + n * 0.01);
  float eFill = max(dot(n, EARTH), 0.0) * 0.05;
  float bounce = max(-n.y, 0.0) * 0.03 + 0.035;
  float defectPulse = u_pack2.z > 0.005 ? (0.55 + 0.45 * sin(u_pack0.z * 5.0)) : 0.0;
  vec3 base = v_col * (bounce + 1.05 * diff) + vec3(0.24, 0.42, 0.68) * eFill;
  vec3 emiss = v_col * v_emissive * (0.62 + 0.18 * u_pack2.x);
  if (defectPulse > 0.0 && v_emissive > 0.2 && v_col.r < 0.7) {
    emiss = mix(emiss, vec3(1.0, 0.22, 0.16) * (0.85 + defectPulse * 0.6), defectPulse * 0.65);
  }
  vec3 col = base + emiss;
  if (u_pack2.w > 0.5) {
    col = clamp((col * (2.51 * col + 0.03)) / (col * (2.43 * col + 0.59) + 0.14), 0.0, 1.0);
    col = pow(col, vec3(1.0 / 2.2));
  }
  fragColor = vec4(col, 1.0);
}
`;

const PART_VS = `#version 300 es
precision highp int;
${STATE_BLOCK_GLSL}
${FUNNEL_GLSL}
in vec2 a_quad;
out vec2 v_local;
out vec3 v_col;
const float TAU = 6.2831853;

uint pcg(uint v) {
  uint s = v * 747796405u + 2891336453u;
  uint w = ((s >> ((s >> 28u) + 4u)) ^ s) * 277803737u;
  return (w >> 22u) ^ w;
}
vec3 rnd(uint i, uint salt) {
  uint a = pcg(i + salt * 7919u), b = pcg(a), c = pcg(b);
  return vec3(a, b, c) / 4294967296.0;
}
vec3 onSphere(vec2 h) {
  float c = 2.0 * h.x - 1.0, s = sqrt(max(0.0, 1.0 - c * c));
  return vec3(s * cos(TAU * h.y), c, s * sin(TAU * h.y));
}
// Brightness of steady, optically thin gas counted at one moment: delta^3 / gamma.
float beamed(vec3 vHat, float beta, vec3 toEye) {
  float g = 1.0 / sqrt(1.0 - beta * beta);
  float d = 1.0 / (g * (1.0 - beta * dot(vHat, toEye)));
  return d * d * d / g;
}

// Scene 0: gas falling in on the curved-space diagram, gathered into log-periodic shells.
void collapseGas(uint id, float t, vec3 eye, out vec3 p, out float rad, out vec3 c) {
  vec3 h = rnd(id, 1u);
  float x = -1.70 + 2.40 * fract(h.x - t * 0.030);   // drawn ln r: equal steps are equal zooms
  float r = exp(x), th = TAU * h.y;
  p = vec3(r * cos(th), funnelHeight(r, u_pack2.x) + 0.012 + 0.05 * h.z * h.z, r * sin(th));
  float shell = pow(0.5 + 0.5 * cos(TAU * halfTurns(r, u_pack2.x)), 2.0); // each crest or trough of the ripple
  // Infall speed rises to the sound speed of radiation, c/sqrt(3). The profile is drawn, not solved.
  float beta = 0.577 * (1.0 - smoothstep(-1.1, 0.75, x));
  float ends = smoothstep(-1.70, -1.45, x) * (1.0 - smoothstep(0.35, 0.70, x));
  rad = 0.0085 + 0.004 * h.z;
  c = vec3(1.0, 0.64, 0.34) * (0.10 + 1.25 * shell) * beamed(vec3(-cos(th), 0.0, -sin(th)), beta, normalize(eye - p)) * ends * 0.62;
}

// Scene 1a: Zel'dovich map of a smooth sheet of matter. dx/dq is computed beside x; where one of its
// eigenvalues has gone negative, the sheet has folded through itself.
void foldedSheet(uint id, float u, out vec3 p, out float rad, out vec3 c) {
  vec3 q = (vec3(uvec3(id + 1u) * uvec3(3518319155u, 2882110345u, 2360945575u)) / 4294967296.0 - 0.5) * 3.1;
  float D = 2.5 * u / 0.6;
  vec4 w[6];
  w[0] = vec4(0.8651, 0.3120, 0.3928, 0.56); w[1] = vec4(-0.3714, 0.8853, 0.2798, 0.47);
  w[2] = vec4(0.2673, -0.5345, 0.8018, 0.43); w[3] = vec4(0.5774, 0.5774, -0.5774, 0.36);
  w[4] = vec4(-0.7428, 0.3714, 0.5571, 0.33); w[5] = vec4(0.1690, 0.5071, 0.8452, 0.30);
  float kk[6]; kk[0] = 2.5; kk[1] = 2.9; kk[2] = 3.3; kk[3] = 4.1; kk[4] = 4.7; kk[5] = 5.6;
  float ps[6]; ps[0] = 0.4; ps[1] = 1.9; ps[2] = 3.1; ps[3] = 4.4; ps[4] = 5.2; ps[5] = 0.9;
  p = q;
  mat3 J = mat3(1.0);
  for (int j = 0; j < 6; j++) {
    vec3 n = w[j].xyz;
    float a = kk[j] * dot(n, q) + ps[j];
    p -= D * w[j].w * n * sin(a) / kk[j];
    J -= D * w[j].w * cos(a) * outerProduct(n, n);
  }
  // Unfolded means all three stretches are still positive. For a symmetric matrix that is trace, sum of the principal
  // 2x2 minors and determinant all positive; the determinant alone turns positive again after a second fold.
  float tr = J[0][0] + J[1][1] + J[2][2];
  float minors = J[0][0] * J[1][1] - J[0][1] * J[1][0] + J[0][0] * J[2][2] - J[0][2] * J[2][0] + J[1][1] * J[2][2] - J[1][2] * J[2][1];
  float folded = 1.0 - smoothstep(-0.06, 0.02, min(determinant(J), min(minors, tr)));
  float edge = (1.0 - smoothstep(1.10, 1.55, length(q))) * smoothstep(0.0, 0.03, u) * (1.0 - smoothstep(0.55, 0.60, u));
  rad = 0.0085;
  c = mix(vec3(0.26, 0.52, 0.95), vec3(1.0, 0.62, 0.28), folded) * mix(0.50, 0.95, folded) * edge;
}

// Scene 1b: the dwarf halo. Radii follow an NFW mass profile; 54.6% are kicked outward and leave.
void recoilHalo(uint id, float u, out vec3 p, out float rad, out vec3 c) {
  vec3 h = rnd(id, 2u), g = rnd(id, 3u);
  float want = h.x * (log(9.0) - 8.0 / 9.0), lo = 0.0, hi = 8.0;
  for (int i = 0; i < 14; i++) {
    float m = 0.5 * (lo + hi);
    if (log(1.0 + m) - m / (1.0 + m) < want) lo = m; else hi = m;
  }
  p = onSphere(h.yz) * lo * 0.1911;
  float show = smoothstep(0.60, 0.66, u) * (1.0 - smoothstep(0.96, 1.0, u));
  float tau = clamp((u - 0.62) / 0.34 - 0.5 * g.z, 0.0, 1.0);
  bool kicked = g.x < 0.5458 && tau > 0.0;
  // The model's kick is 55 (t/T0)^(1/7) km/s with decay times following 0.54/t: 45 to 55 km/s. g.y picks the decay time.
  float kick = pow(0.2391 * pow(1.0 - 0.538 * g.y, -1.852), 0.142857);
  if (kicked) p += onSphere(rnd(id, 4u).xy) * tau * 1.65 * kick; // the same pace as the 480 model points
  rad = 0.0085;
  c = (kicked ? vec3(1.0, 0.58, 0.24) * (1.0 - 0.55 * tau) : vec3(0.28, 0.90, 0.86) * 0.62) * 0.66 * show;
}

// Scene 3: dust kicked up at take-off and landing. No air, so every grain flies its own parabola.
void regolithDust(uint id, out vec3 p, out float rad, out vec3 c) {
  c = vec3(0.0); p = vec3(0.0); rad = 0.0;
  if (u_pack2.y < 0.5 || (id & 3u) != 0u) return;
  float tau = u_pack3.y, dir = u_pack4.w;
  bool landing = (id & 4u) != 0u;
  float age = tau, x0 = -1.5093 * dir;
  if (landing) {
    if (tau >= ${((2 * HOP_VY) / HOP_G).toFixed(4)}) { age = tau - ${((2 * HOP_VY) / HOP_G).toFixed(4)}; x0 = -x0; }
    else age = tau + ${HOP_REST_S.toFixed(1)};
  }
  vec3 h = rnd(id, 5u), g = rnd(id, 6u);
  float az = TAU * h.x, el = mix(0.25, 1.15, h.y), sp = mix(0.3, 2.9, h.z * h.z);
  vec3 v = sp * vec3(cos(el) * cos(az), sin(el), cos(el) * sin(az));
  if (!landing) v.x -= 0.9 * dir * g.x;
  float y = v.y * age - 0.5 * ${HOP_G.toFixed(3)} * age * age;
  float fly = 2.0 * v.y / ${HOP_G.toFixed(3)};
  float a = min(age, fly);
  p = vec3(x0 + v.x * a * ${M_UNIT}, ${GROUND_Y} + 0.006 + max(y, 0.0) * ${M_UNIT}, ${HOP_Z} + v.z * a * ${M_UNIT} + (g.y - 0.5) * 0.16);
  p.x += (g.z - 0.5) * 0.22;
  rad = 0.0062;
  c = vec3(0.90, 0.84, 0.76) * 0.16 * exp(-0.55 * max(0.0, age - fly)) * exp(-0.18 * age);
}

// Scene 4: closed dipole lines inside the light cylinder, the wavy current sheet, and the wind beyond it.
void pulsarWind(uint id, float t, vec3 eye, out vec3 p, out float rad, out vec3 c) {
  const float RS = 0.10, RL = 0.42, RMAX = 2.75, OM = 0.9, BETA = 0.6, CA = 0.7660, SA = 0.6428;
  vec3 h = rnd(id, 7u), g = rnd(id, 8u);
  float ph = OM * t;
  uint kind = id % 10u;
  rad = 0.0075;
  if (kind < 2u) {
    vec3 mu = vec3(SA * cos(ph), CA, SA * sin(ph));
    vec3 e1 = normalize(cross(mu, vec3(-sin(ph), 0.0, cos(ph)))), e2 = cross(mu, e1);
    float L = RL * (0.46 + 0.26 * floor(h.x * 3.0));
    float az = TAU * (floor(h.y * 14.0) + 0.05 * (g.x - 0.5)) / 14.0;
    float t0 = asin(sqrt(RS / L)), th = mix(t0, 3.14159265 - t0, fract(h.z + t * 0.03));
    float s2 = sin(th) * sin(th);
    p = L * s2 * (sin(th) * (cos(az) * e1 + sin(az) * e2) + cos(th) * mu);
    rad = 0.0055;
    c = vec3(0.42, 0.68, 1.0) * 0.42;
    return;
  }
  float v = BETA * RL * OM;
  float r = RL + (RMAX - RL) * fract(h.x + t * v / (RMAX - RL));
  float az = TAU * h.y;
  vec3 n;
  if (kind < 8u) {
    float psi = az - OM * (t - (r - RL) / v);
    vec2 d = normalize(vec2(CA, -SA * cos(psi)));   // (sin theta, cos theta) on the sheet
    n = vec3(d.x * cos(az), d.y, d.x * sin(az));
    c = vec3(1.0, 0.66, 0.34) * 0.50;
  } else {
    n = onSphere(h.yz);
    c = vec3(0.42, 0.68, 1.0) * 0.10;
  }
  p = r * n;
  float ends = smoothstep(RL, RL + 0.12, r) * (1.0 - smoothstep(RMAX - 0.8, RMAX, r));
  c *= ends * beamed(n, BETA, normalize(eye - p));
}

// Color of a black body of temperature T (kelvin), from Planck's law at 610, 550 and 465 nm, peak set to one.
vec3 bodyColor(float T) {
  vec3 x = vec3(23587.0, 26160.0, 30942.0) / T;
  vec3 lum = vec3(0.3553, 0.5956, 1.3777) / (exp(min(x, vec3(60.0))) - 1.0);
  return lum / max(lum.r, max(lum.g, lum.b));
}
// Scene 5: one made-up star. Places are random; a third sit along a tilted band, like the Milky Way's.
void shipSky(uint id, vec3 eye, out vec3 p, out float rad, out vec3 c) {
  vec3 h = rnd(id, 9u), g = rnd(id, 10u);
  vec3 n = onSphere(h.xy);
  if (g.x < 0.34) {
    float az = TAU * h.x, off = 0.16 * (h.y + h.z - 1.0);
    vec3 e1 = vec3(1.0, 0.0, 0.0), e2 = vec3(0.0, 0.5150, 0.8572), e3 = vec3(0.0, 0.8572, -0.5150);
    n = normalize(cos(az) * e1 + sin(az) * e2 + off * e3);
  }
  float T = mix(3000.0, 11000.0, g.y * g.y);
  float flux = 0.011 * pow(1.0 - 0.9985 * g.z, -0.72);   // many faint stars, few bright ones
  float beta = u_pack2.x, cs = -n.z;                     // straight ahead is -z
  float delta, seen, sky;
  if (u_pack2.y > 0.5) { delta = 1.0 + beta * cs; seen = cs; sky = 1.0; }
  else {
    delta = (1.0 + beta * cs) / sqrt(1.0 - beta * beta);
    seen = (cs + beta) / (1.0 + beta * cs);
    sky = 1.0 / (delta * delta);                         // the star's image shrinks by delta squared
  }
  float side = length(n.xy);
  vec2 dir = side > 1.0e-5 ? n.xy / side : vec2(1.0, 0.0);
  float sn = sqrt(max(0.0, 1.0 - seen * seen));
  p = eye + 9.0 * vec3(dir * sn, -seen);
  float gain = (exp(26160.0 / T) - 1.0) / max(1.0e-6, exp(min(60.0, 26160.0 / (delta * T))) - 1.0) * sky;
  // Like a camera, take in less light as the ship's sky crowds. The bubble's sky does not crowd, so its stop stays put.
  float stop = u_pack2.y > 0.5 ? 2.6 : 2.6 * pow(1.0 - beta * beta, 0.36);
  float see = flux * gain * stop;
  rad = 9.0 * (0.0019 + 0.0030 * clamp(log(1.0 + 9.0 * see) * 0.5, 0.0, 1.0));
  rad *= pow(0.95 / u_pack3.x, 0.8);                     // zooming in separates the stars more than it fattens them
  c = bodyColor(delta * T) * min(see * 5.0, 2.6);
}
// Scene 6: points running along circles in space that link with each other exactly once: the
// fibers of the Hopf map in a nearly stereographic projection, so they look slightly oval. L is the size of the knot.
void knotFibers(uint id, float t, out vec3 p, out float rad, out vec3 c) {
  vec3 h = rnd(id, 11u), g = rnd(id, 12u);
  float shell = floor(h.x * 3.0);
  float eta = 0.52 + 0.30 * shell;                       // which torus
  float xi = TAU * floor(h.y * 12.0) / 12.0 + 0.3 * shell + 0.018 * (g.x - 0.5);
  float s = TAU * h.z + 0.22 * t;
  eta += 0.014 * (g.y - 0.5);
  vec4 q = vec4(cos(eta) * cos(s + xi), cos(eta) * sin(s + xi), sin(eta) * cos(s), sin(eta) * sin(s));
  float w = 1.0 - q.w * 0.94;                            // just short of the pole, so no circle runs off the picture
  p = u_pack2.x * 0.58 * vec3(q.x, q.z, q.y) / w;
  rad = 0.0070 * mix(0.55, 1.0, u_pack2.x);
  float hue = h.y;
  c = mix(vec3(0.34, 0.62, 1.0), vec3(0.36, 0.92, 0.82), hue) * 0.34;
}

void main() {
  Cam cam = spaceCam();
  uint id = uint(gl_InstanceID);
  float mode = u_pack1.w, t = u_pack0.z;
  vec3 p, c;
  float rad;
  if (mode < 0.5) collapseGas(id, t, cam.ro, p, rad, c);
  else if (mode < 1.5) { if (u_pack2.y < 0.60) foldedSheet(id, u_pack2.y, p, rad, c); else recoilHalo(id, u_pack2.y, p, rad, c); }
  else if (mode < 3.5) regolithDust(id, p, rad, c);
  else if (mode < 4.5) pulsarWind(id, t, cam.ro, p, rad, c);
  else if (mode < 5.5) shipSky(id, cam.ro, p, rad, c);
  else knotFibers(id, t, p, rad, c);
  vec3 rel = p - cam.ro;
  float z = dot(rel, cam.f);
  v_local = a_quad;
  v_col = vec3(0.0);
  if (z <= 0.12 || max(c.r, max(c.g, c.b)) <= 0.0) { gl_Position = vec4(2.0, 2.0, 2.0, 1.0); return; }
  // Never thinner than about one pixel; a grain that had to grow is dimmed by the same area.
  float px = rad / z * u_pack3.x * min(u_pack0.x, u_pack0.y);
  float grow = max(1.0, 1.1 / max(px, 1.0e-4));
  v_col = c * u_pack3.w / (grow * grow);
  vec2 at = vec2(dot(rel, cam.r), dot(rel, cam.u)) + a_quad * rad * grow;
  gl_Position = vec4(at / z * ndcPerUnit(), depthNdc(z), 1.0);
}
`;

const PART_FS = `#version 300 es
precision highp float;
in vec2 v_local;
in vec3 v_col;
out vec4 fragColor;
void main() {
  float d2 = dot(v_local, v_local);
  if (d2 > 1.0) discard;
  fragColor = vec4(v_col * exp(-3.2 * d2), 1.0);
}
`;

function buildLunarBaseMeshData() {
  // Compact procedural triangle list [px,py,pz, nx,ny,nz, cr,cg,cb, emissive]
  // Scaled by 0.145 from meter-scale S.02 kit so base spans ~[-1.3, 1.3] on crater pad (y = -0.34).
  const out = [];
  const yBase = -0.34;
  const s = 0.145;
  const pushTri = (a, b, c, col, emiss = 0.0) => {
    const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2];
    const vx = c[0] - a[0], vy = c[1] - a[1], vz = c[2] - a[2];
    let nx = uy * vz - uz * vy;
    let ny = uz * vx - ux * vz;
    let nz = ux * vy - uy * vx;
    const nl = Math.hypot(nx, ny, nz) || 1;
    nx /= nl; ny /= nl; nz /= nl;
    for (const p of [a, b, c]) {
      out.push(p[0], p[1], p[2], nx, ny, nz, col[0], col[1], col[2], emiss);
    }
  };
  const pushBox = (cx, cy, cz, wx, wy, wz, col, emiss = 0.0) => {
    const x0 = cx - wx * 0.5, x1 = cx + wx * 0.5;
    const y0 = cy - wy * 0.5, y1 = cy + wy * 0.5;
    const z0 = cz - wz * 0.5, z1 = cz + wz * 0.5;
    const p = [
      [x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0],
      [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1],
    ];
    const q = (i, j, k, l) => { pushTri(p[i], p[j], p[k], col, emiss); pushTri(p[i], p[k], p[l], col, emiss); };
    q(4, 5, 6, 7); q(1, 0, 3, 2); q(5, 1, 2, 6); q(0, 4, 7, 3); q(7, 6, 2, 3); q(0, 1, 5, 4);
  };
  const pushArch = (cx, cz, span, rise, thick, length, col, winCol = null) => {
    const segs = 14;
    const z0 = (cz - length * 0.5) * s, z1 = (cz + length * 0.5) * s;
    const half = span * 0.5;
    for (let i = 0; i < segs; i++) {
      const u0 = -1 + 2 * (i / segs), u1 = -1 + 2 * ((i + 1) / segs);
      const x0i = (cx + u0 * (half - thick)) * s, y0i = yBase + Math.max(0, rise * (1 - u0 * u0)) * s;
      const x1i = (cx + u1 * (half - thick)) * s, y1i = yBase + Math.max(0, rise * (1 - u1 * u1)) * s;
      const x0o = (cx + u0 * half) * s, y0o = yBase + Math.max(0, (rise + thick) * (1 - u0 * u0)) * s;
      const x1o = (cx + u1 * half) * s, y1o = yBase + Math.max(0, (rise + thick) * (1 - u1 * u1)) * s;
      const a = [x0o, y0o, z0], b = [x1o, y1o, z0], c = [x1o, y1o, z1], d = [x0o, y0o, z1];
      const ai = [x0i, y0i, z1], bi = [x1i, y1i, z1], a0 = [x0i, y0i, z0], b0 = [x1i, y1i, z0];
      // Outer arch shell
      pushTri(a, d, c, col, 0.0); pushTri(a, c, b, col, 0.0);
      // Inner tunnel vault shell
      pushTri(a0, b0, bi, col, 0.0); pushTri(a0, bi, ai, col, 0.0);
      // Front/back arch thickness rings
      pushTri(d, ai, bi, col, 0.0); pushTri(d, bi, c, col, 0.0);
      pushTri(a, b, b0, col, 0.0); pushTri(a, b0, a0, col, 0.0);
      if (winCol && i >= 2 && i <= 11) {
        pushTri([x0i, y0i, z1 - 0.015], [x1i, y1i, z1 - 0.015], [x1i, yBase + 0.02, z1 - 0.015], winCol, 0.72);
        pushTri([x0i, y0i, z1 - 0.015], [x1i, yBase + 0.02, z1 - 0.015], [x0i, yBase + 0.02, z1 - 0.015], winCol, 0.72);
      }
    }
  };
  const pushCyl = (cx, cy, cz, r0, r1, h, segs, col, axis = "y", emiss = 0.0) => {
    for (let i = 0; i < segs; i++) {
      const t0 = (i / segs) * Math.PI * 2, t1 = ((i + 1) / segs) * Math.PI * 2;
      const c0 = Math.cos(t0), s0 = Math.sin(t0), c1 = Math.cos(t1), s1 = Math.sin(t1);
      if (axis === "y") {
        const a = [cx + r0 * c0, cy, cz + r0 * s0];
        const b = [cx + r0 * c1, cy, cz + r0 * s1];
        const c = [cx + r1 * c1, cy + h, cz + r1 * s1];
        const d = [cx + r1 * c0, cy + h, cz + r1 * s0];
        pushTri(a, c, b, col, emiss); pushTri(a, d, c, col, emiss);
        pushTri([cx, cy + h, cz], c, d, col, emiss);
        pushTri([cx, cy, cz], a, b, col, emiss);
      } else {
        const a = [cx - h * 0.5, cy + r0 * c0, cz + r0 * s0];
        const b = [cx - h * 0.5, cy + r0 * c1, cz + r0 * s1];
        const c = [cx + h * 0.5, cy + r1 * c1, cz + r1 * s1];
        const d = [cx + h * 0.5, cy + r1 * c0, cz + r1 * s0];
        pushTri(a, b, c, col, emiss); pushTri(a, c, d, col, emiss);
        pushTri([cx + h * 0.5, cy, cz], d, c, col, emiss);
        pushTri([cx - h * 0.5, cy, cz], b, a, col, emiss);
      }
    }
  };

  // 1. Habitat Funicular Regolith Vault (cool sintered stone)
  pushArch(-0.6, -1.4, 7.4, 3.2, 0.68, 9.2, [0.58, 0.56, 0.53], [0.95, 0.72, 0.34]);
  // 2. Bioregenerative Farming Wing (soft emerald/magenta aeroponic glow)
  pushArch(6.2, -1.4, 5.2, 2.6, 0.46, 7.4, [0.42, 0.48, 0.45], [0.22, 0.94, 0.68]);
  // 3. MRE Oxygen Reactor frustum + glowing amber crucible collar
  pushCyl(-6.9 * s, yBase, -1.8 * s, 1.38 * s, 0.72 * s, 4.4 * s, 16, [0.46, 0.49, 0.54], "y", 0.0);
  pushCyl(-6.9 * s, yBase + 1.5 * s, -1.8 * s, 1.18 * s, 1.12 * s, 0.55 * s, 16, [1.0, 0.56, 0.16], "y", 0.92);
  // 4. Two Miura-folded solar fins standing in the grazing sun: fold lines alternate in depth along z and zigzag along y
  const fin = (z0) => {
    const at = (i, j) => [
      -8.6 * s + (i % 2 ? 0.032 : -0.032),
      yBase + (0.1 + 0.767 * j) * s,
      (z0 + (2.5 * i) / 6) * s + (j % 2 ? 0.026 : -0.026),
    ];
    for (let i = 0; i < 6; i++) {
      for (let j = 0; j < 6; j++) {
        const a = at(i, j), b = at(i + 1, j), c = at(i + 1, j + 1), d = at(i, j + 1);
        pushTri(a, b, c, [0.20, 0.42, 0.78], 0.05);
        pushTri(a, c, d, [0.20, 0.42, 0.78], 0.05);
      }
    }
  };
  fin(1.35);
  fin(4.25);
  // 5. 1/6-g lunar hopper rover at the origin, wheels on y = 0, facing +z; the vertex shader places it
  const baseVerts = out.length / 10;
  pushBox(0.0, 1.45 * s, 0.0, 2.04 * s, 1.15 * s, 3.35 * s, [0.84, 0.86, 0.89], 0.0);
  pushBox(0.0, 1.65 * s, 1.65 * s, 1.62 * s, 0.48 * s, 0.18 * s, [0.22, 0.72, 0.96], 0.65);
  for (const [wx, wz] of [[-1.38, 1.15], [1.38, 1.15], [-1.38, -1.15], [1.38, -1.15]]) {
    pushCyl(wx * s, 0.54 * s, wz * s, 0.54 * s, 0.54 * s, 0.40 * s, 14, [0.26, 0.29, 0.34], "x", 0.0);
  }
  return { verts: new Float32Array(out), baseVerts };
}

const POST_FS = `#version 300 es
precision highp float;
in vec2 v_uv;
out vec4 fragColor;
uniform sampler2D u_scene;
uniform vec2 u_texel;

void main() {
  vec3 c0 = texture(u_scene, v_uv).rgb;
  // Two-ring Kawase bloom
  vec3 bloom = vec3(0.0);
  for (int i = 0; i < 8; i++) {
    float s = i < 4 ? 2.2 : 7.0;
    vec2 o = u_texel * s * vec2((i & 1) == 0 ? 1.0 : -1.0, (i & 2) == 0 ? 1.0 : -1.0);
    if (i >= 4) o = vec2(o.x - o.y, o.x + o.y) * 0.7071;
    bloom += min(texture(u_scene, v_uv + o).rgb, vec3(4.0)) * (i < 4 ? 0.15 : 0.10);
  }
  vec3 col = c0 + max(bloom - vec3(0.40), vec3(0.0)) * 0.42;

  // Narkowicz ACES Filmic tone mapping
  col = clamp((col * (2.51 * col + 0.03)) / (col * (2.43 * col + 0.59) + 0.14), 0.0, 1.0);

  // Subtle edge vignette keeping center crisp
  vec2 p = v_uv - 0.5;
  col *= 1.0 - dot(p, p) * 0.22;

  col = pow(col, vec3(1.0 / 2.2));
  // Half a step of noise hides banding in the dark sky.
  col += (fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715)))) - 0.5) / 255.0;
  fragColor = vec4(col, 1.0);
}
`;

// Start every program first and ask for results afterwards: asking makes the browser wait for that one compile,
// so this order lets it work on all of them at once.
function startProgram(gl, vsSrc, fsSrc) {
  const prog = gl.createProgram();
  for (const [type, src] of [[gl.VERTEX_SHADER, vsSrc], [gl.FRAGMENT_SHADER, fsSrc]]) {
    const sh = gl.createShader(type);
    gl.shaderSource(sh, src);
    gl.compileShader(sh);
    gl.attachShader(prog, sh);
    gl.deleteShader(sh); // freed with the program
  }
  gl.linkProgram(prog);
  return prog;
}

function finishProgram(gl, prog, bindUbo) {
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) {
    if (!gl.isContextLost()) {
      const logs = (gl.getAttachedShaders(prog) || []).map((sh) => gl.getShaderInfoLog(sh));
      console.warn("[space-observatory] shader", gl.getProgramInfoLog(prog), ...logs);
    }
    gl.deleteProgram(prog);
    return null;
  }
  if (bindUbo) {
    const idx = gl.getUniformBlockIndex(prog, "SpaceState");
    if (idx !== gl.INVALID_INDEX) gl.uniformBlockBinding(prog, idx, 0);
  }
  return prog;
}

function readFrozenTime() {
  if (typeof window === "undefined") return null;
  const params = new URLSearchParams(window.location.search);
  if (!params.has("t")) return null;
  const raw = params.get("t");
  if (raw === null || raw.trim() === "") return null;
  const val = Number(raw);
  if (!Number.isFinite(val) || val < 0 || val > 3600) return null;
  return val;
}

function isDarkTheme() {
  const root = document.documentElement;
  return (
    root.getAttribute("data-theme") === "blueprint" ||
    root.getAttribute("data-theme") === "dark" ||
    root.getAttribute("data-plate-theme") === "dark"
  );
}

function isEsDoc() {
  const lang = (document.documentElement.lang || "").toLowerCase();
  const dlang = (document.documentElement.dataset.lang || "").toLowerCase();
  return lang.startsWith("es") || dlang.startsWith("es");
}

const RGB = new Float32Array(3); // scratch for redshiftColor, so a frame allocates nothing
function redshiftColor(z) {
  const t = Math.max(0, Math.min(1, Math.log10(1 + z * 4.0) / Math.log10(1 + 2.27 * 4.0)));
  const u = t < 0.5 ? t * 2 : (t - 0.5) * 2;
  if (t < 0.5) {
    RGB[0] = 0.55 + u * 0.45; RGB[1] = 0.84 + u * 0.04; RGB[2] = 1.0 - u * 0.54;
  } else {
    RGB[0] = 1.0; RGB[1] = 0.88 - u * 0.50; RGB[2] = 0.46 - u * 0.14;
  }
}

/**
 * Mount the 3-pass WebGL2 space observatory inside `wrap` (which contains a `.tp-space-gl-canvas`).
 * Returns a controller `{ setState, resize, destroy, isReady, setPaused }`.
 */
export function mountSpaceObservatory(wrap, opts = {}) {
  let canvas = wrap.querySelector("canvas.tp-space-gl-canvas");
  if (!canvas) {
    return { ready: false, setState() {}, resize() {}, resetCamera() {}, redraw() {}, setPaused() {}, isPaused: () => true, isFrozen: () => false, destroy() {} };
  }

  const state = {
    mode: opts.mode ?? 0, // 0 = collapse, 1 = dark matter, 2 = supernovae, 3 = Moon base, 4 = neutron star, 5 = ship's sky, 6 = proton
    kVal: opts.kVal ?? 1 / 3,
    rungIdx: opts.rungIdx ?? 1,
    defectMix: opts.defectMix ?? 0,
    hop: opts.hop ?? true,
    beta: opts.beta ?? -1, // scene 5 speed as a share of c; below zero the scene sweeps it
    bubble: opts.bubble ?? false,
    ruler: opts.ruler ?? true,
    yaw: 0,
    pitch: 0,
    zoom: 0,
  };
  function homeCamera() {
    const v = SCENE_VIEW[state.mode] || SCENE_VIEW[0];
    state.yaw = opts.yaw ?? v.yaw;
    state.pitch = opts.pitch ?? v.pitch;
    state.zoom = opts.zoom ?? v.zoom;
  }
  homeCamera();

  const reduceQuery =
    typeof window !== "undefined" && window.matchMedia
      ? window.matchMedia("(prefers-reduced-motion: reduce)")
      : { matches: false };

  const frozenTime = readFrozenTime();
  let isPaused = opts.paused ?? (frozenTime !== null || Boolean(reduceQuery.matches));
  let simTime = frozenTime !== null ? frozenTime : 0.0;
  let lastNow = performance.now();
  let isVisible = true;
  let tabHidden = typeof document !== "undefined" ? document.hidden : false;
  let rafId = 0;
  let destroyed = false;
  let glLost = false;
  let useFbo = false;
  let gl = null;

  // Pre-allocated typed arrays (zero per-frame heap allocations).
  const uboData = new Float32Array(20);
  const instPosSizeData = new Float32Array(MAX_INSTANCES * 4);
  const instColorAlphaData = new Float32Array(MAX_INSTANCES * 4);
  const linePosData = new Float32Array(MAX_LINE_VERTICES * 3);
  const lineColData = new Float32Array(MAX_LINE_VERTICES * 4);

  let instCount = 0;
  let lineVerts = 0;
  let particleCount = 0; // set from the stage width, then lowered if frames run slow
  let particleCap = PARTICLES_DESKTOP;
  let slowFrames = 0;
  let lastFrameLong = false;
  let dprCap = 2; // lowered before the particle count when frames run slow
  let halfFloatOk = false;

  let sceneProg = null;
  let partProg = null;
  let partVao = null;
  let instProg = null;
  let lineProg = null;
  let meshProg = null;
  let postProg = null;
  let quadVbo = null;
  let quadVao = null;
  let instVao = null;
  let instPosVbo = null;
  let instColVbo = null;
  let lineVao = null;
  let linePosVbo = null;
  let lineColVbo = null;
  let meshVao = null;
  let meshVbo = null;
  let meshVertCount = 0;
  let meshBaseVerts = 0;
  let roverLoc = null;
  let ubo = null;
  let fbo = null;
  let fboTex = null;
  let fboDepth = null;
  let fboW = 0;
  let fboH = 0;
  let postSceneLoc = null;
  let postTexelLoc = null;
  let fallbackFired = false;

  function disposeFbo() {
    if (!gl) return;
    if (fboDepth) {
      gl.deleteRenderbuffer(fboDepth);
      fboDepth = null;
    }
    if (fboTex) {
      gl.deleteTexture(fboTex);
      fboTex = null;
    }
    if (fbo) {
      gl.deleteFramebuffer(fbo);
      fbo = null;
    }
    fboW = 0;
    fboH = 0;
    useFbo = false;
  }

  function disposeGLResources() {
    if (!gl) return;
    disposeFbo();
    [sceneProg, partProg, instProg, lineProg, meshProg, postProg].forEach((p) => {
      if (p) gl.deleteProgram(p);
    });
    [quadVbo, instPosVbo, instColVbo, linePosVbo, lineColVbo, meshVbo, ubo].forEach((b) => {
      if (b) gl.deleteBuffer(b);
    });
    [quadVao, partVao, instVao, lineVao, meshVao].forEach((v) => {
      if (v) gl.deleteVertexArray(v);
    });
    sceneProg = partProg = instProg = lineProg = meshProg = postProg = null;
    quadVbo = instPosVbo = instColVbo = linePosVbo = lineColVbo = meshVbo = ubo = null;
    quadVao = partVao = instVao = lineVao = meshVao = null;
    meshVertCount = 0;
  }

  function ensureFbo(w, h) {
    if (!gl || !postProg) return false;
    if (fbo && fboW === w && fboH === h) return useFbo;
    disposeFbo();
    const tex = gl.createTexture();
    gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    if (halfFloatOk) gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA16F, w, h, 0, gl.RGBA, gl.HALF_FLOAT, null);
    else gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);

    const rb = gl.createRenderbuffer();
    gl.bindRenderbuffer(gl.RENDERBUFFER, rb);
    gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT16, w, h);

    const fb = gl.createFramebuffer();
    gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0);
    gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, rb);
    const status = gl.checkFramebufferStatus(gl.FRAMEBUFFER);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.bindTexture(gl.TEXTURE_2D, null);
    gl.bindRenderbuffer(gl.RENDERBUFFER, null);

    if (status !== gl.FRAMEBUFFER_COMPLETE) {
      gl.deleteRenderbuffer(rb);
      gl.deleteTexture(tex);
      gl.deleteFramebuffer(fb);
      useFbo = false;
      if (halfFloatOk) {
        halfFloatOk = false;
        return ensureFbo(w, h);
      }
      return false;
    }
    fboDepth = rb;
    fboTex = tex;
    fbo = fb;
    fboW = w;
    fboH = h;
    useFbo = true;
    return true;
  }

  let onContextLost = null;
  let onContextRestored = null;

  function downgradeFallback() {
    disposeGLResources();
    if (canvas && onContextLost && onContextRestored) {
      canvas.removeEventListener("webglcontextlost", onContextLost);
      canvas.removeEventListener("webglcontextrestored", onContextRestored);
    }
    if (gl && canvas.parentElement) {
      const unlocked = canvas.cloneNode(false);
      canvas.replaceWith(unlocked);
      canvas = unlocked;
    }
    gl = null;
    wrap.dataset.glFallback = "true";
    if (!fallbackFired && typeof opts.onFallback === "function") {
      fallbackFired = true;
      opts.onFallback();
    }
  }

  function initGLResources() {
    if (!gl) return false;
    disposeGLResources();

    halfFloatOk = Boolean(gl.getExtension("EXT_color_buffer_float"));
    const programs = [[PASS1_VS, PASS1_FS], [PART_VS, PART_FS], [INST_VS, INST_FS], [LINE_VS, LINE_FS], [MESH_VS, MESH_FS], [PASS1_VS, POST_FS]]
      .map(([vs, fs]) => startProgram(gl, vs, fs));
    [sceneProg, partProg, instProg, lineProg, meshProg, postProg] = programs.map((p, i) => finishProgram(gl, p, i < 5));
    if (!sceneProg || !partProg || !instProg || !lineProg || !meshProg || !postProg) {
      downgradeFallback();
      return false;
    }
    postSceneLoc = gl.getUniformLocation(postProg, "u_scene");
    postTexelLoc = gl.getUniformLocation(postProg, "u_texel");

    ubo = gl.createBuffer();
    gl.bindBuffer(gl.UNIFORM_BUFFER, ubo);
    gl.bufferData(gl.UNIFORM_BUFFER, uboData.byteLength, gl.DYNAMIC_DRAW);
    gl.bindBufferBase(gl.UNIFORM_BUFFER, 0, ubo);

    quadVbo = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, quadVbo);
    gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, -1, 1, 1, -1, 1, 1]), gl.STATIC_DRAW);

    // Pass 1 & Pass 3 full-screen quad VAO
    quadVao = gl.createVertexArray();
    gl.bindVertexArray(quadVao);
    gl.bindBuffer(gl.ARRAY_BUFFER, quadVbo);
    const aPosScene = gl.getAttribLocation(sceneProg, "a_pos");
    gl.enableVertexAttribArray(aPosScene);
    gl.vertexAttribPointer(aPosScene, 2, gl.FLOAT, false, 0, 0);

    // Pass 2 particles: the shared quad only; everything else comes from gl_InstanceID
    partVao = gl.createVertexArray();
    gl.bindVertexArray(partVao);
    const aPartQuad = gl.getAttribLocation(partProg, "a_quad");
    gl.enableVertexAttribArray(aPartQuad);
    gl.vertexAttribPointer(aPartQuad, 2, gl.FLOAT, false, 0, 0);

    // Pass 2 instanced billboard VAO
    instVao = gl.createVertexArray();
    gl.bindVertexArray(instVao);
    gl.bindBuffer(gl.ARRAY_BUFFER, quadVbo);
    const aQuad = gl.getAttribLocation(instProg, "a_quad");
    gl.enableVertexAttribArray(aQuad);
    gl.vertexAttribPointer(aQuad, 2, gl.FLOAT, false, 0, 0);

    instPosVbo = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, instPosVbo);
    gl.bufferData(gl.ARRAY_BUFFER, instPosSizeData.byteLength, gl.DYNAMIC_DRAW);
    const aInstPos = gl.getAttribLocation(instProg, "a_instPosSize");
    gl.enableVertexAttribArray(aInstPos);
    gl.vertexAttribPointer(aInstPos, 4, gl.FLOAT, false, 0, 0);
    gl.vertexAttribDivisor(aInstPos, 1);

    instColVbo = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, instColVbo);
    gl.bufferData(gl.ARRAY_BUFFER, instColorAlphaData.byteLength, gl.DYNAMIC_DRAW);
    const aInstCol = gl.getAttribLocation(instProg, "a_instColorAlpha");
    gl.enableVertexAttribArray(aInstCol);
    gl.vertexAttribPointer(aInstCol, 4, gl.FLOAT, false, 0, 0);
    gl.vertexAttribDivisor(aInstCol, 1);

    // Pass 2 trajectory/velocity line VAO
    lineVao = gl.createVertexArray();
    gl.bindVertexArray(lineVao);
    linePosVbo = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, linePosVbo);
    gl.bufferData(gl.ARRAY_BUFFER, linePosData.byteLength, gl.DYNAMIC_DRAW);
    const aLinePos = gl.getAttribLocation(lineProg, "a_pos");
    gl.enableVertexAttribArray(aLinePos);
    gl.vertexAttribPointer(aLinePos, 3, gl.FLOAT, false, 0, 0);

    lineColVbo = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, lineColVbo);
    gl.bufferData(gl.ARRAY_BUFFER, lineColData.byteLength, gl.DYNAMIC_DRAW);
    const aLineCol = gl.getAttribLocation(lineProg, "a_col");
    gl.enableVertexAttribArray(aLineCol);
    gl.vertexAttribPointer(aLineCol, 4, gl.FLOAT, false, 0, 0);

    // Procedural S.02 Lunar Base & 1/6-g Rover mesh VAO (Scene 3)
    const mesh = buildLunarBaseMeshData();
    const meshData = mesh.verts;
    meshVertCount = meshData.length / 10;
    meshBaseVerts = mesh.baseVerts;
    roverLoc = gl.getUniformLocation(meshProg, "u_isRover");
    meshVao = gl.createVertexArray();
    gl.bindVertexArray(meshVao);
    meshVbo = gl.createBuffer();
    gl.bindBuffer(gl.ARRAY_BUFFER, meshVbo);
    gl.bufferData(gl.ARRAY_BUFFER, meshData, gl.STATIC_DRAW);
    const stride = 10 * 4;
    const mPos = gl.getAttribLocation(meshProg, "a_pos");
    const mNrm = gl.getAttribLocation(meshProg, "a_nrm");
    const mCol = gl.getAttribLocation(meshProg, "a_col");
    const mEmi = gl.getAttribLocation(meshProg, "a_emissive");
    gl.enableVertexAttribArray(mPos);
    gl.vertexAttribPointer(mPos, 3, gl.FLOAT, false, stride, 0);
    gl.enableVertexAttribArray(mNrm);
    gl.vertexAttribPointer(mNrm, 3, gl.FLOAT, false, stride, 12);
    gl.enableVertexAttribArray(mCol);
    gl.vertexAttribPointer(mCol, 3, gl.FLOAT, false, stride, 24);
    gl.enableVertexAttribArray(mEmi);
    gl.vertexAttribPointer(mEmi, 1, gl.FLOAT, false, stride, 36);

    gl.bindVertexArray(null);
    gl.getError(); // Drain allocation status once (never called per frame).
    return true;
  }

  function pushPoint(x, y, z, size, r, g, b, a) {
    if (instCount >= MAX_INSTANCES) return;
    const o = instCount * 4;
    instPosSizeData[o] = x;
    instPosSizeData[o + 1] = y;
    instPosSizeData[o + 2] = z;
    instPosSizeData[o + 3] = size;
    instColorAlphaData[o] = r;
    instColorAlphaData[o + 1] = g;
    instColorAlphaData[o + 2] = b;
    instColorAlphaData[o + 3] = a;
    instCount++;
  }

  // A level circle of radius `rad` at height `y`.
  function pushRing(rad, y, segs, r, g, b, a) {
    for (let i = 0; i < segs; i++) {
      const a0 = (i / segs) * Math.PI * 2;
      const a1 = ((i + 1) / segs) * Math.PI * 2;
      lineVerts = pushLine(lineVerts, rad * Math.cos(a0), y, rad * Math.sin(a0), rad * Math.cos(a1), y, rad * Math.sin(a1), r, g, b, a);
    }
  }

  // Where the rover is: u_pack2.y (hop on), u_pack3.y (seconds into this hop), u_pack4 (place, heading).
  function placeRover() {
    uboData[9] = 0;
    uboData[13] = 0;
    uboData[16] = 0;
    uboData[17] = GROUND_Y;
    uboData[18] = 8.2 * M_UNIT;
    uboData[19] = 0;
    if (!state.hop) return;
    const cycle = HOP.flightS + HOP_REST_S;
    const clock = simTime + 0.9; // a still frame shows the rover in flight
    const tau = clock % cycle;
    const dir = Math.floor(clock / cycle) % 2 === 0 ? 1 : -1;
    const ta = Math.min(tau, HOP.flightS);
    uboData[9] = 1;
    uboData[13] = tau;
    uboData[16] = dir * (HOP_VX * ta - 0.5 * HOP.rangeM) * M_UNIT;
    uboData[17] = GROUND_Y + Math.max(0, HOP_VY * ta - 0.5 * HOP_G * ta * ta) * M_UNIT;
    uboData[18] = HOP_Z;
    uboData[19] = dir;
  }

  function pushLine(lv, x1, y1, z1, x2, y2, z2, r, g, b, a) {
    if (lv + 2 > MAX_LINE_VERTICES) return lv;
    const p = lv * 3;
    linePosData[p] = x1;
    linePosData[p + 1] = y1;
    linePosData[p + 2] = z1;
    linePosData[p + 3] = x2;
    linePosData[p + 4] = y2;
    linePosData[p + 5] = z2;
    const c = lv * 4;
    lineColData[c] = r;
    lineColData[c + 1] = g;
    lineColData[c + 2] = b;
    lineColData[c + 3] = a;
    lineColData[c + 4] = r;
    lineColData[c + 5] = g;
    lineColData[c + 6] = b;
    lineColData[c + 7] = a;
    return lv + 2;
  }

  function fillGeometryBuffers(isCompact) {
    instCount = 0;
    lineVerts = 0;
    const cap = MAX_INSTANCES; // phones too: the catalog is sorted by distance, so a cut would drop the farthest
    const t = simTime;

    if (state.mode === 0) {
      const pts = SPIRAL_RUNGS.points;
      const activeRung = Math.max(0, Math.min(4, Math.round(state.rungIdx)));

      // Sonic cone, opening tan(alpha) = sqrt(k): twelve thin generators and two rings
      const tanCs = Math.max(0.14, Math.min(0.94, Math.sqrt(Math.max(0.02, state.kVal))));
      for (let i = 0; i < 12; i++) {
        const a = (i / 12) * Math.PI * 2;
        const r1 = 0.14 + 1.1 * tanCs;
        lineVerts = pushLine(lineVerts, 0.14 * Math.cos(a), 0, 0.14 * Math.sin(a), r1 * Math.cos(a), 1.1, r1 * Math.sin(a), 0.30, 0.86, 0.92, 0.34);
      }
      pushRing(0.14 + 0.55 * tanCs, 0.55, 56, 0.30, 0.86, 0.92, 0.34);
      pushRing(0.14 + 1.1 * tanCs, 1.1, 56, 0.30, 0.86, 0.92, 0.42);

      // The solution is static, so these curves do not turn. Draw trajectory lines + instanced shell nodes for Rungs 0..4
      for (let ri = 0; ri < SPIRAL_RUNGS.rungs.length; ri++) {
        const meta = SPIRAL_RUNGS.rungs[ri];
        const isAct = meta.n === activeRung;
        const alpha = isAct ? 0.92 : 0.22;
        const baseR = isAct ? 1.0 : 0.35;
        const baseG = isAct ? (meta.n === 1 ? 0.52 : 0.84) : 0.65;
        const baseB = isAct ? (meta.n === 1 ? 0.22 : 1.0) : 0.92;

        const stride = isCompact && !isAct ? 2 : 1;
        for (let i = 0; i < meta.count - 1; i += stride) {
          const i0 = (meta.offset + i) * 4;
          const nextIdx = Math.min(meta.count - 1, i + stride);
          const i1 = (meta.offset + nextIdx) * 4;
          lineVerts = pushLine(lineVerts, pts[i0], pts[i0 + 1], pts[i0 + 2], pts[i1], pts[i1 + 1], pts[i1 + 2], baseR, baseG, baseB, alpha * 0.78);
        }

        const pStep = isAct ? 2 : 4;
        for (let i = 0; i < meta.count && instCount < cap; i += pStep) {
          const idx = (meta.offset + i) * 4;
          pushPoint(pts[idx], pts[idx + 1] + 0.012, pts[idx + 2], isAct ? 0.020 : 0.013, baseR, baseG, baseB, alpha);
        }

        // Draw active rung velocity-zero shell rings on the conformal funnel
        if (isAct && meta.zeroRadii.length > 0) {
          const comp = (4.0 * state.kVal) / (1.0 + 6.0 * state.kVal + state.kVal * state.kVal);
          const depth = 0.50 + 0.80 * comp;
          for (let zi = 0; zi < meta.zeroRadii.length; zi++) {
            const rad = meta.zeroRadii[zi];
            pushRing(rad, -depth / (rad + 0.30) + 0.555, 48, 1.0, 0.76, 0.28, 0.55);
          }
        }
      }
    } else if (state.mode === 1) {
      const pos = HALO_RECOIL_SUBSET.positions;
      const vel = HALO_RECOIL_SUBSET.velocities;
      const total = HALO_RECOIL_SUBSET.meta.particleCount;
      const limit = Math.min(total, cap);
      const u = haloPhase();
      const show = smooth(SHEET_END, 0.66, u) * (1 - smooth(0.96, 1.0, u));
      const drift = Math.max(0, Math.min(1, (u - 0.62) / 0.34)); // kicked particles leave and do not come back

      for (let i = 0; i < limit && show > 0; i++) {
        const pi = i * 4;
        const bound = vel[pi + 3] > 0.5;
        let x = pos[pi];
        let y = pos[pi + 1];
        let z = pos[pi + 2];
        const vx = vel[pi];
        const vy = vel[pi + 1];
        const vz = vel[pi + 2];

        if (!bound) {
          const disp = 0.0300 * drift;
          x += vx * disp;
          y += vy * disp;
          z += vz * disp;
          const tail = Math.min(0.0036, disp);
          const tx = x - vx * tail;
          const ty = y - vy * tail;
          const tz = z - vz * tail;
          if (i % (isCompact ? 3 : 2) === 0) {
            lineVerts = pushLine(
              lineVerts,
              tx,
              ty,
              tz,
              x,
              y,
              z,
              1.0,
              0.54,
              0.22,
              0.42 * show
            );
          }
        } else {
          // Bound particles gently orbit around the dwarf core.
          const orb = t * 0.16 * (i % 2 === 0 ? 1 : -1) * 0.5;
          const co = Math.cos(orb);
          const so = Math.sin(orb);
          const nx = x * co - z * so;
          const nz = x * so + z * co;
          x = nx;
          z = nz;
        }

        if (bound) pushPoint(x, y, z, 0.022, 0.28, 0.90, 0.86, 0.86 * show);
        else pushPoint(x, y, z, 0.026, 1.0, 0.58, 0.24, 0.92 * show);
      }
    } else if (state.mode === 2) {
      const stars = PANTHEON_SKY_SUBSET.stars;
      const total = PANTHEON_SKY_SUBSET.meta.subsetCount;
      const limit = Math.min(total, cap);
      const logDen = Math.log10(1 + 2.27 * 2.5);
      const rotAng = t * 0.06;
      const cR = Math.cos(rotAng);
      const sR = Math.sin(rotAng);

      for (let i = 0; i < limit; i++) {
        const si = i * 4;
        const zCmb = stars[si + 3];
        const rad = 0.16 + 1.56 * (Math.log10(1 + zCmb * 2.5) / logDen);
        const ux = stars[si];
        const uy = stars[si + 1];
        const uz = stars[si + 2];
        const wx = (ux * cR - uz * sR) * rad;
        const wy = uy * rad;
        const wz = (ux * sR + uz * cR) * rad;
        redshiftColor(zCmb);
        const cr = RGB[0];
        const cg = RGB[1];
        const cb = RGB[2];
        pushPoint(wx, wy, wz, 0.030 + 0.020 * Math.min(1, zCmb / 1.4), cr, cg, cb, 0.94);

        // Soft radial sightline ticks to high-z distant supernovae
        if (zCmb > 0.72 && i % (isCompact ? 3 : 2) === 0) {
          lineVerts = pushLine(lineVerts, 0, 0, 0, wx, wy, wz, cr, cg, cb, 0.18);
        }
      }
    } else if (state.mode === 3) {
      // Landing-pad lights
      const pulse = 0.026 + 0.005 * Math.sin(t * 2.4);
      pushPoint(-1.0, -0.24, 0.72, pulse, 0.95, 0.56, 0.16, 0.8);
      pushPoint(0.92, -0.24, 0.62, pulse, 0.22, 0.94, 0.68, 0.8);
      pushPoint(-1.55, -0.24, 0.58, pulse, 0.35, 0.72, 1.0, 0.8);
      if (state.hop) {
        // The same launch twice: on the Moon, and (short gray arc) on Earth.
        const x0 = -0.5 * HOP.rangeM * M_UNIT * uboData[19];
        pushArc(x0, HOP.rangeM, HOP.heightM, 44, 1.0, 0.72, 0.36, 0.75);
        pushArc(x0, HOP.earthRangeM, HOP.earthHeightM, 16, 0.70, 0.78, 0.90, 0.62);
      }
    } else if (state.mode === 5) {
      const d = uboData[3];
      const ex = d * Math.cos(state.pitch) * Math.sin(state.yaw);
      const ey = d * Math.sin(state.pitch);
      const ez = d * Math.cos(state.pitch) * Math.cos(state.yaw);
      // The ring: where a star at 90 degrees is now seen. Three lines a pixel apart, so it reads over crowded stars.
      const side = uboData[9] > 0.5 ? 0.5 * Math.PI : Math.acos(uboData[8]);
      const pixel = 1 / (uboData[12] * Math.max(1, Math.min(uboData[0], uboData[1])));
      for (let k = -1; k <= 1; k++) {
        const rho = 9 * Math.sin(side + k * pixel);
        const z = ez - 9 * Math.cos(side + k * pixel);
        for (let i = 0; i < 128; i++) {
          const a = (i / 128) * 2 * Math.PI;
          const b = ((i + 1) / 128) * 2 * Math.PI;
          lineVerts = pushLine(lineVerts, ex + rho * Math.cos(a), ey + rho * Math.sin(a), z, ex + rho * Math.cos(b), ey + rho * Math.sin(b), z, 0.95, 0.36, 0.06, 1.0);
        }
      }
      // Straight ahead: a small cross, unless the reader is looking back.
      if (ez > 0) {
        lineVerts = pushLine(lineVerts, ex - 0.16, ey, ez - 9, ex + 0.16, ey, ez - 9, 0.95, 0.36, 0.06, 1.0);
        lineVerts = pushLine(lineVerts, ex, ey - 0.16, ez - 9, ex, ey + 0.16, ez - 9, 0.95, 0.36, 0.06, 1.0);
      }
    } else if (state.mode === 6) {
      // The ruler: a fixed bar of 0.84 fm, the proton's charge radius, measured out from the middle.
      if (state.ruler) {
        for (let i = 0; i <= 24; i++) pushPoint(0.84 * (i / 24), 0, 0, i % 24 === 0 ? 0.045 : 0.018, 1.0, 0.84, 0.50, 0.95);
      }
    } else {
      // Neutron star: light cylinder, spin axis (gray) and magnetic axis (blue)
      const ph = 0.9 * t;
      for (let i = -1; i <= 1; i++) pushRing(0.42, i * 0.34, 56, 0.62, 0.72, 0.86, i === 0 ? 0.5 : 0.3);
      lineVerts = pushLine(lineVerts, 0, -0.62, 0, 0, 0.62, 0, 0.62, 0.72, 0.86, 0.5);
      const mx = 0.6428 * Math.cos(ph) * 0.34;
      const mz = 0.6428 * Math.sin(ph) * 0.34;
      lineVerts = pushLine(lineVerts, -mx, -0.2604, -mz, mx, 0.2604, mz, 0.45, 0.72, 1.0, 0.8);
    }
  }

  function haloPhase() {
    return ((simTime + HALO_START_S) % HALO_CYCLE_S) / HALO_CYCLE_S;
  }

  // Dashed parabola for a hop of the given range and height (meters), leaving x0 along the heading.
  function pushArc(x0, rangeM, heightM, segs, r, g, b, a) {
    const dir = uboData[19];
    for (let i = 0; i < segs; i += 2) {
      const a0 = i / segs;
      const a1 = (i + 1.2) / segs;
      lineVerts = pushLine(
        lineVerts,
        x0 + dir * rangeM * a0 * M_UNIT, GROUND_Y + 0.03 + 4 * heightM * a0 * (1 - a0) * M_UNIT, HOP_Z,
        x0 + dir * rangeM * a1 * M_UNIT, GROUND_Y + 0.03 + 4 * heightM * a1 * (1 - a1) * M_UNIT, HOP_Z,
        r, g, b, a
      );
    }
  }

  // How many particles this stage gets: by screen width, and never above the cap slow frames have set.
  function syncParticleCount(isCompact) {
    const lowPower = typeof navigator !== "undefined" && (navigator.hardwareConcurrency || 8) <= 4;
    const n = Math.min(isCompact || lowPower ? PARTICLES_COMPACT : PARTICLES_DESKTOP, particleCap);
    if (n === particleCount) return;
    particleCount = n;
    wrap.dataset.particles = String(n);
  }

  // A second or two of frames slower than 30 a second: first fewer pixels (2, 1.5, 1 per point), then fewer particles.
  function watchFrameTime(ms) {
    const longFrame = ms > 250;
    const alone = longFrame && !lastFrameLong;
    lastFrameLong = longFrame;
    if (alone) return; // one long task, not a slow picture
    slowFrames = ms > 34 ? slowFrames + (longFrame ? 8 : 1) : Math.max(0, slowFrames - 2);
    if (slowFrames < 30) return;
    slowFrames = 0;
    const dpr = Math.min(window.devicePixelRatio || 1, dprCap);
    if (dpr > 1) dprCap = dpr > 1.5 ? 1.5 : 1;
    else if (particleCount > PARTICLES_FLOOR) particleCap = Math.max(PARTICLES_FLOOR, particleCount >> 1);
  }

  function resize() {
    if (!gl || destroyed || glLost) return;
    const dpr = Math.min(typeof window !== "undefined" ? window.devicePixelRatio || 1 : 1, dprCap);
    const cw = Math.max(1, wrap.clientWidth || canvas.clientWidth || 760);
    const ch = Math.max(1, wrap.clientHeight || canvas.clientHeight || 380);
    const tw = Math.round(cw * dpr);
    const th = Math.round(ch * dpr);
    if (canvas.width !== tw || canvas.height !== th) {
      canvas.width = tw;
      canvas.height = th;
      gl.viewport(0, 0, tw, th);
    }
  }

  function drawFrame() {
    if (!gl || destroyed || glLost || !sceneProg) return;
    resize();
    const w = gl.drawingBufferWidth;
    const h = gl.drawingBufferHeight;
    if (w < 4 || h < 4) return;

    const isCompact = window.innerWidth <= 720 ? 1.0 : 0.0; // a phone, not a narrow column on a big screen
    const fboOk = ensureFbo(w, h);
    const theme = isDarkTheme() ? 1.0 : 0.0;

    uboData[0] = w;
    uboData[1] = h;
    uboData[2] = simTime;
    uboData[3] = state.zoom;
    uboData[4] = state.yaw;
    uboData[5] = state.pitch;
    uboData[6] = theme;
    uboData[7] = state.mode;
    uboData[8] = state.kVal;
    uboData[10] = state.defectMix;
    uboData[11] = fboOk ? 0.0 : 1.0;
    uboData[12] = state.mode === 5 ? (SKY_FOV * DEFAULT_ZOOM) / state.zoom : FOV_SCALE;
    uboData[14] = isCompact;
    syncParticleCount(isCompact > 0.5);
    uboData[15] = Math.pow(PARTICLES_DESKTOP / particleCount, 0.7);
    placeRover();
    if (state.mode === 1) uboData[9] = haloPhase();
    else if (state.mode === 5) {
      uboData[8] = state.beta >= 0 ? state.beta : skyBetaAt(simTime);
      uboData[9] = state.bubble ? 1.0 : 0.0;
    } else if (state.mode === 6) uboData[8] = knotSizeAt(simTime, state.ruler, isPaused && simTime < 0.01);

    gl.bindBuffer(gl.UNIFORM_BUFFER, ubo);
    gl.bufferSubData(gl.UNIFORM_BUFFER, 0, uboData);

    fillGeometryBuffers(isCompact > 0.5);

    gl.bindFramebuffer(gl.FRAMEBUFFER, fboOk ? fbo : null);
    gl.viewport(0, 0, w, h);
    gl.disable(gl.DEPTH_TEST);
    gl.disable(gl.BLEND);

    // Pass 1: raymarched scene
    gl.useProgram(sceneProg);
    gl.bindVertexArray(quadVao);
    gl.drawArrays(gl.TRIANGLES, 0, 6);

    // Pass 2a (Scene 3): solid lit 3D lunar base & 1/6-g rover geometry with depth buffer
    if (state.mode === 3 && meshProg && meshVertCount > 0) {
      gl.enable(gl.DEPTH_TEST);
      gl.depthFunc(gl.LEQUAL);
      gl.depthMask(true);
      gl.clearDepth(1.0);
      gl.clear(gl.DEPTH_BUFFER_BIT);
      gl.useProgram(meshProg);
      gl.bindVertexArray(meshVao);
      gl.uniform1f(roverLoc, 0.0);
      gl.drawArrays(gl.TRIANGLES, 0, meshBaseVerts);
      gl.uniform1f(roverLoc, 1.0);
      gl.drawArrays(gl.TRIANGLES, meshBaseVerts, meshVertCount - meshBaseVerts);
      gl.depthMask(false); // what follows is light: hidden behind walls, hiding nothing
    }

    // Pass 2b: light adds up. Shaders have already weighted the color, so the blend is a plain sum.
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.ONE, gl.ONE);

    // The supernova scene is measured data only, so it gets no particles.
    if (state.mode !== 2) {
      gl.useProgram(partProg);
      gl.bindVertexArray(partVao);
      gl.drawArraysInstanced(gl.TRIANGLES, 0, 6, particleCount);
    }

    if (lineVerts > 0) {
      gl.useProgram(lineProg);
      gl.bindVertexArray(lineVao);
      gl.bindBuffer(gl.ARRAY_BUFFER, linePosVbo);
      gl.bufferSubData(gl.ARRAY_BUFFER, 0, linePosData, 0, lineVerts * 3);
      gl.bindBuffer(gl.ARRAY_BUFFER, lineColVbo);
      gl.bufferSubData(gl.ARRAY_BUFFER, 0, lineColData, 0, lineVerts * 4);
      if (state.mode === 5) gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); // marks cover the stars instead of adding to them
      gl.drawArrays(gl.LINES, 0, lineVerts);
      gl.blendFunc(gl.ONE, gl.ONE);
    }

    if (instCount > 0) {
      gl.useProgram(instProg);
      gl.bindVertexArray(instVao);
      gl.bindBuffer(gl.ARRAY_BUFFER, instPosVbo);
      gl.bufferSubData(gl.ARRAY_BUFFER, 0, instPosSizeData, 0, instCount * 4);
      gl.bindBuffer(gl.ARRAY_BUFFER, instColVbo);
      gl.bufferSubData(gl.ARRAY_BUFFER, 0, instColorAlphaData, 0, instCount * 4);
      gl.drawArraysInstanced(gl.TRIANGLES, 0, 6, instCount);
    }

    gl.disable(gl.BLEND);
    gl.disable(gl.DEPTH_TEST);
    gl.depthMask(true);

    // Pass 3: Kawase bloom + Narkowicz ACES tone map
    if (fboOk) {
      gl.bindFramebuffer(gl.FRAMEBUFFER, null);
      gl.viewport(0, 0, w, h);
      gl.useProgram(postProg);
      gl.activeTexture(gl.TEXTURE0);
      gl.bindTexture(gl.TEXTURE_2D, fboTex);
      if (postSceneLoc !== null) gl.uniform1i(postSceneLoc, 0);
      if (postTexelLoc !== null) gl.uniform2f(postTexelLoc, 1.0 / w, 1.0 / h);
      gl.bindVertexArray(quadVao);
      gl.drawArrays(gl.TRIANGLES, 0, 6);
    }
    gl.bindVertexArray(null);
  }

  function stopLoop() {
    if (rafId) {
      cancelAnimationFrame(rafId);
      rafId = 0;
    }
  }

  function shouldAnimate() {
    return !destroyed && !glLost && gl !== null && isVisible && !tabHidden && !isPaused && frozenTime === null && !wrap.hidden;
  }

  function tick(now) {
    rafId = 0;
    if (destroyed || !wrap.isConnected) {
      destroy();
      return;
    }
    if (!shouldAnimate()) return;
    watchFrameTime(now - lastNow);
    const dt = Math.min(0.05, Math.max(0.0, (now - lastNow) * 0.001));
    lastNow = now;
    simTime += dt;
    if (!dragging && state.mode !== 5) { // the ship keeps facing forward
      state.yaw += dt * (state.mode === 2 || state.mode === 3 ? 0.04 : 0.08);
    }
    drawFrame();
    rafId = requestAnimationFrame(tick);
  }

  function kickLoop() {
    if (shouldAnimate() && !rafId) {
      lastNow = performance.now();
      rafId = requestAnimationFrame(tick);
    }
  }

  // Acquire WebGL2 context
  gl = canvas.getContext("webgl2", { antialias: false, alpha: false, preserveDrawingBuffer: false });
  if (!gl) {
    downgradeFallback();
    return { get ready() { return false; }, setState() {}, resize() {}, resetCamera() {}, redraw() {}, setPaused() {}, isPaused: () => true, isFrozen: () => false, destroy() {} };
  }

  // Pointer/touch orbit attached to stable wrapper so listeners survive cloneNode(false)
  let io = null;
  let roObs = null;
  let mo = null;
  let dragging = false;
  let lastX = 0;
  let lastY = 0;

  const onPointerDown = (e) => {
    if (!e.isPrimary) return;
    dragging = true;
    lastX = e.clientX;
    lastY = e.clientY;
    try {
      wrap.setPointerCapture(e.pointerId);
    } catch (_err) { /* ignore */ }
  };
  const onPointerMove = (e) => {
    if (!dragging) return;
    const dx = e.clientX - lastX;
    const dy = e.clientY - lastY;
    lastX = e.clientX;
    lastY = e.clientY;
    state.yaw -= dx * 0.0085;
    state.pitch = Math.max(-0.35, Math.min(1.28, state.pitch + dy * 0.0075));
    if (!rafId) drawFrame();
  };
  const onPointerEnd = (e) => {
    dragging = false;
    try {
      wrap.releasePointerCapture(e.pointerId);
    } catch (_err) { /* ignore */ }
  };
  const onKeyDown = (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey) return; // browser zoom and reload stay the browser's
    let handled = true;
    if (e.key === "ArrowLeft") state.yaw -= 0.14;
    else if (e.key === "ArrowRight") state.yaw += 0.14;
    else if (e.key === "ArrowUp") state.pitch = Math.min(1.28, state.pitch + 0.09);
    else if (e.key === "ArrowDown") state.pitch = Math.max(-0.35, state.pitch - 0.09);
    else if (e.key === "+" || e.key === "=") state.zoom = Math.max(MIN_ZOOM, state.zoom - 0.25);
    else if (e.key === "-" || e.key === "_") state.zoom = Math.min(MAX_ZOOM, state.zoom + 0.25);
    else if (e.key === "r" || e.key === "R") {
      homeCamera();
    } else if (e.key === " " && frozenTime === null) {
      isPaused = !isPaused;
      if (typeof opts.onPauseChange === "function") opts.onPauseChange(isPaused);
      if (isPaused) stopLoop();
      else kickLoop();
    } else {
      handled = false;
    }
    if (handled) {
      e.preventDefault();
      drawFrame();
    }
  };

  const onContextLostFn = (e) => {
    e.preventDefault();
    disposeGLResources(); // the old objects die with the lost context; letting go now keeps the restore clean
    glLost = true;
    stopLoop();
  };
  const onContextRestoredFn = () => {
    glLost = false;
    if (!initGLResources()) return;
    drawFrame();
    kickLoop();
  };
  onContextLost = onContextLostFn;
  onContextRestored = onContextRestoredFn;
  const onVisibility = () => {
    tabHidden = document.hidden;
    if (tabHidden) stopLoop();
    else kickLoop();
  };
  const onReduceChange = () => {
    if (reduceQuery.matches) {
      isPaused = true;
      stopLoop();
      if (typeof opts.onPauseChange === "function") opts.onPauseChange(true);
    }
  };

  wrap.addEventListener("pointerdown", onPointerDown);
  wrap.addEventListener("pointermove", onPointerMove);
  wrap.addEventListener("pointerup", onPointerEnd);
  wrap.addEventListener("pointercancel", onPointerEnd);
  wrap.addEventListener("keydown", onKeyDown);
  canvas.addEventListener("webglcontextlost", onContextLost);
  canvas.addEventListener("webglcontextrestored", onContextRestored);
  document.addEventListener("visibilitychange", onVisibility);
  if (typeof reduceQuery.addEventListener === "function") {
    reduceQuery.addEventListener("change", onReduceChange);
  }

  if (!initGLResources()) {
    destroy();
    return { get ready() { return false; }, setState() {}, resize() {}, resetCamera() {}, redraw() {}, setPaused() {}, isPaused: () => true, isFrozen: () => false, destroy() {} };
  }

  if (typeof IntersectionObserver !== "undefined") {
    io = new IntersectionObserver(
      (entries) => {
        if (!wrap.isConnected) {
          destroy();
          return;
        }
        entries.forEach((entry) => {
          isVisible = entry.isIntersecting;
          if (isVisible) {
            drawFrame();
            kickLoop();
          } else {
            stopLoop();
          }
        });
      },
      { threshold: 0.05 }
    );
    io.observe(wrap);
  }

  if (typeof ResizeObserver !== "undefined") {
    roObs = new ResizeObserver(() => {
      if (!wrap.isConnected) {
        destroy();
        return;
      }
      if (!wrap.hidden) drawFrame();
    });
    roObs.observe(wrap);
  }

  if (typeof MutationObserver !== "undefined") {
    mo = new MutationObserver((muts) => {
      if (!wrap.isConnected) {
        destroy();
        return;
      }
      for (const m of muts) {
        if (m.attributeName === "data-theme" || m.attributeName === "data-plate-theme") {
          drawFrame();
          break;
        }
      }
    });
    mo.observe(document.documentElement, {
      attributes: true,
      attributeFilter: ["data-theme", "data-plate-theme"],
    });
  }

  function setState(patch) {
    const was = state.mode;
    const ruled = state.ruler;
    Object.assign(state, patch);
    // Each scene, and each setting of the ruler, starts its own story from the beginning, moving or still.
    if ((state.mode !== was || state.ruler !== ruled) && frozenTime === null) simTime = 0.0;
    if (state.mode !== was) homeCamera();
    if (!wrap.hidden) drawFrame();
  }

  function setPaused(next) {
    if (frozenTime !== null) return;
    isPaused = Boolean(next);
    if (isPaused) stopLoop();
    else kickLoop();
  }

  function destroy() {
    if (destroyed) return;
    destroyed = true;
    stopLoop();
    wrap.removeEventListener("pointerdown", onPointerDown);
    wrap.removeEventListener("pointermove", onPointerMove);
    wrap.removeEventListener("pointerup", onPointerEnd);
    wrap.removeEventListener("pointercancel", onPointerEnd);
    wrap.removeEventListener("keydown", onKeyDown);
    canvas.removeEventListener("webglcontextlost", onContextLost);
    canvas.removeEventListener("webglcontextrestored", onContextRestored);
    document.removeEventListener("visibilitychange", onVisibility);
    if (typeof reduceQuery.removeEventListener === "function") {
      reduceQuery.removeEventListener("change", onReduceChange);
    }
    if (io) io.disconnect();
    if (roObs) roObs.disconnect();
    if (mo) mo.disconnect();
    disposeGLResources();
    // Browsers keep only so many live contexts; hand this one back now instead of waiting for garbage collection.
    if (gl) gl.getExtension("WEBGL_lose_context")?.loseContext();
  }

  // Initial synchronous frame draw
  if (!wrap.hidden) {
    drawFrame();
    kickLoop();
  }

  return {
    get ready() {
      return gl !== null && !destroyed;
    },
    setState,
    resetCamera() {
      homeCamera();
      if (!wrap.hidden) drawFrame();
    },
    redraw() {
      if (!wrap.hidden) drawFrame();
    },
    resize,
    setPaused,
    isPaused: () => isPaused,
    isFrozen: () => frozenTime !== null,
    destroy,
  };
}

const HERO_CAPTIONS = [
  {
    en: "Light about to become a black hole. Each glowing ring marks the next crest or trough of a ripple, 6.25 times wider than the one inside it (the picture squeezes distances so several fit). Nothing here spins. Gas falling in on the far side moves toward you, so it looks brighter. Computed: the core 2Gm/(rc^2) = 3/7, the ring spacing exp(4π/√47) and the sonic cone. Drawn: the infall speed and the colors. This core is too spread out to have a photon ring. Curves for Rungs 2–4 are our own unreviewed estimates.",
    es: "Luz a punto de volverse un agujero negro. Cada anillo brillante marca la siguiente cresta o valle de una onda, 6.25 veces más ancho que el de adentro (la imagen comprime las distancias para que quepan varios). Aquí nada gira. El gas que cae por el lado lejano viene hacia ti, por eso se ve más brillante. Calculado: el núcleo 2Gm/(rc^2) = 3/7, la separación de los anillos exp(4π/√47) y el cono sónico. Dibujado: la velocidad de caída y los colores. Este núcleo está demasiado extendido para tener un anillo de fotones. Las curvas de los peldaños 2–4 son estimaciones nuestras sin revisar.",
  },
  {
    en: "First, a smooth sheet of dark matter folds over itself as it falls together (Zel'dovich's map); amber marks where it has folded. Then, a small galaxy's halo: some particles get a kick of 45 to 55 km/s and escape (amber), the rest stay (teal). The sheet is an idealized example, not at the halo's scale. The kick speed and the share that gets kicked come from our halo model, and 480 larger points are sampled from it; when each one leaves is drawn. Colors are drawn.",
    es: "Primero, una lámina lisa de materia oscura se pliega sobre sí misma al caer (el mapa de Zel'dovich); el ámbar marca dónde ya se plegó. Después, el halo de una galaxia pequeña: unas partículas reciben un empujón de 45 a 55 km/s y escapan (ámbar), las demás se quedan (cian). La lámina es un ejemplo idealizado, no está a la escala del halo. La velocidad del empujón y la parte que lo recibe vienen de nuestro modelo de halo, y 480 puntos más grandes son una muestra de él; el momento en que sale cada uno es dibujado. Los colores son dibujados.",
  },
  {
    en: "Real catalog, no added points: 360 exploding stars (Type Ia supernovae) in their true directions on the sky, farther out for higher redshift. Sampled from Pantheon+SH0ES (1,543 unique supernovae in 1,701 rows; 1,309 unique in 1,371 rows at zHD > 0.023). The outer shell stands for the oldest light, z ≈ 1090, and is drawn.",
    es: "Catálogo real, sin puntos añadidos: 360 estrellas que explotaron (supernovas de tipo Ia) en su dirección verdadera en el cielo, más lejos cuanto mayor es su corrimiento al rojo. Muestra de Pantheon+SH0ES (1,543 supernovas únicas en 1,701 filas; 1,309 únicas en 1,371 filas con zHD > 0.023). La capa exterior representa la luz más antigua, z ≈ 1090, y es dibujada.",
  },
  {
    en: "Our S.02 Moon base, with the rover's hop in real time: a 6 m/s launch at 35° carries it 20.8 m on the Moon. The short gray arc is the same launch on Earth, 3.4 m. With no air, each dust grain flies its own arc. The Sun sits 1.5° above the ground, so shadows are long; brightness is raised so you can see. An educational concept, not a flight design.",
    es: "Nuestra base lunar S.02, con el salto del vehículo en tiempo real: un despegue a 6 m/s y 35° lo lleva 20.8 m en la Luna. El arco gris y corto es el mismo despegue en la Tierra, 3.4 m. Sin aire, cada grano de polvo sigue su propio arco. El Sol está a 1.5° sobre el suelo, por eso las sombras son largas; subimos el brillo para que puedas ver. Es un concepto educativo, no un diseño de vuelo.",
  },
  {
    en: "A spinning neutron star. Its tilted magnet turns with it, and a wavy sheet of current (amber) streams out past the light cylinder, the distance where turning with the star would mean moving at light speed. The side flowing toward you looks brighter. Shapes follow textbook formulas: dipole field lines and the split-monopole sheet. The star is drawn much too large, and the wind is slowed to 0.6 of light speed so the brightening is easy to see.",
    es: "Una estrella de neutrones que gira. Su imán inclinado gira con ella, y una lámina ondulada de corriente (ámbar) sale más allá del cilindro de luz, la distancia a la que girar con la estrella sería moverse a la velocidad de la luz. El lado que fluye hacia ti se ve más brillante. Las formas siguen fórmulas de libro: líneas de campo de un dipolo y la lámina del monopolo dividido. La estrella está dibujada demasiado grande y el viento va a 0.6 de la velocidad de la luz para que el brillo se note.",
  },
  {
    en: "The sky from a ship that climbs to 99.4% of light speed and back, looking straight ahead. Stars crowd toward the front, and the ring shows where a star that was straight to the side is now seen: 6.3° from ahead at top speed. Each star keeps the color of a hot body, hotter ahead and cooler behind, so no rainbow forms. Computed: places, color shift and brightness for ideal stars, at green light. Made up: the stars themselves and their band. The picture takes in less light as the sky crowds, like a camera.",
    es: "El cielo desde una nave que sube al 99.4% de la velocidad de la luz y regresa, mirando justo al frente. Las estrellas se juntan hacia adelante, y el anillo muestra dónde se ve ahora una estrella que estaba justo a un lado: a 6.3° del frente a la velocidad máxima. Cada estrella conserva el color de un cuerpo caliente, más caliente al frente y más frío atrás, así que no se forma un arcoíris. Calculado: los lugares, el cambio de color y el brillo de estrellas ideales, en luz verde. Inventado: las estrellas y su banda. La imagen deja entrar menos luz cuando el cielo se junta, como una cámara.",
  },
  {
    en: "Two ways physicists picture a proton, drawn on top of each other. Blue: a knot in a field, with loops that each link once with every other. Amber: three quarks joined by a Y-shaped tube, the shape computer studies of the strong force support. The bright bar is the proton's measured size, 0.84 fm. Switch the ruler off and nothing holds the knot at one size, so it shrinks. Nobody has shown that a proton is a knot; this is a scaling argument, and the shapes and pace are drawn.",
    es: "Dos formas en que la física imagina un protón, dibujadas una sobre otra. Azul: un nudo en un campo, con lazos que se enlazan una vez con cada uno de los demás. Ámbar: tres quarks unidos por un tubo en forma de Y, la forma que apoyan los estudios por computadora de la fuerza fuerte. La barra brillante es el tamaño medido del protón, 0.84 fm. Apaga la regla y nada mantiene al nudo en un tamaño, así que se encoge. Nadie ha demostrado que un protón sea un nudo; es un argumento de escala, y las formas y el ritmo son dibujados.",
  },
];

// The two scenes that have a flat diagram of their own, besides the collapse.
const FLAT_CAPTIONS = {
  5: {
    en: "The same 36 stars, seen standing still and at 99.4% of light speed. Dot size follows the brightness of a Sun-like star in green light, and its color follows the shifted temperature. Hollow dots are too dim to see. Computed from the formulas in our article S.03.",
    es: "Las mismas 36 estrellas, vistas sin moverse y al 99.4% de la velocidad de la luz. El tamaño del punto sigue el brillo de una estrella como el Sol en luz verde, y su color sigue la temperatura desplazada. Los puntos huecos son demasiado tenues para verse. Calculado con las fórmulas de nuestro artículo S.03.",
  },
  6: {
    en: "The energy of a knot of size L has two parts, one that grows with L and one that grows as L shrinks. With the ruler on, their sum has a lowest point, so the knot has a size. With it off, smaller is always cheaper and nothing stops the shrinking. Known physics, Derrick 1964.",
    es: "La energía de un nudo de tamaño L tiene dos partes, una que crece con L y otra que crece cuando L se encoge. Con la regla encendida, su suma tiene un punto más bajo y el nudo tiene un tamaño. Sin ella, más chico siempre cuesta menos y nada detiene el encogimiento. Física conocida, Derrick 1964.",
  },
};

/**
 * Hydrate every space stage (`[data-space-hero-stage]`): the full one on /space/ and the short one on the homepage.
 * The short stage has a still picture instead of a 2D diagram, and no 2D/3D switch: pressing Play or choosing a
 * scene starts the live view, so a reader who asked for less motion sees the still until they ask otherwise.
 */
export function initSpaceHero(scope = document) {
  const stages = scope.querySelectorAll("[data-space-hero-stage]");
  stages.forEach((stage) => {
    if (stage.dataset.spaceHeroBound === "true") return;
    stage.dataset.spaceHeroBound = "true";

    const glWrap = stage.querySelector(".tp-space-gl-wrap");
    // One flat diagram per scene that has one; the first belongs to scene 0.
    const plates = [...stage.querySelectorAll(".tp-space-plate-svg, .tp-space-poster")];
    const svgEl = plates[0];
    const plateFor = (m) => plates.find((p) => p.getAttribute("data-space-plate") === String(m)) || null;
    const captionEl = stage.querySelector(".tp-space-stage-caption");
    const sceneBtns = [...stage.querySelectorAll("[data-space-scene]")];
    const view3dBtn = stage.querySelector("[data-space-view='3d']");
    const view2dBtn = stage.querySelector("[data-space-view='2d']");
    const pauseBtn = stage.querySelector("[data-space-pause]");
    const resetBtn = stage.querySelector("[data-space-reset]");
    const hopBtn = stage.querySelector("[data-space-hop]");
    const rulerBtn = stage.querySelector("[data-space-ruler]");
    const hasViewSwitch = Boolean(view3dBtn && view2dBtn);
    if (!glWrap || !svgEl) return;

    const reduceQuery =
      typeof window !== "undefined" && window.matchMedia
        ? window.matchMedia("(prefers-reduced-motion: reduce)")
        : { matches: false };

    let activeMode = Number(stage.getAttribute("data-space-first")) || 0;
    let hop = true;
    let ruler = true;
    let viewMode = reduceQuery.matches ? "2d" : "3d";
    let userPaused = reduceQuery.matches || readFrozenTime() !== null;
    let ctrl = null;

    function syncCaption() {
      if (!captionEl) return;
      if (viewMode === "2d" && activeMode > 4) {
        const flat = FLAT_CAPTIONS[activeMode];
        captionEl.textContent = isEsDoc() ? flat.es : flat.en;
        return;
      }
      if (viewMode === "2d") {
        captionEl.textContent = isEsDoc()
          ? "Diagrama SVG 2D determinista: espiral del núcleo estático 2Gm/(rc^2) = 3/7 (λ = (−3 ± i√47)/4) y razones Q_n hacia exp(8π/√47) ≈ 39.0947 (peldaños 2–4 sin revisión). Cambia a Vista 3D para ver las siete escenas."
          : "Deterministic 2D SVG diagram: static core spiral 2Gm/(rc^2) = 3/7 (λ = (−3 ± i√47)/4) and Q_n ratios approaching exp(8π/√47) ≈ 39.0947 (Rungs 2–4 unreviewed). Switch to 3D View to see all seven scenes.";
        return;
      }
      const entry = HERO_CAPTIONS[activeMode] || HERO_CAPTIONS[0];
      captionEl.textContent = isEsDoc() ? entry.es : entry.en;
    }

    function syncButtons() {
      sceneBtns.forEach((b) => {
        const m = Number(b.getAttribute("data-space-scene"));
        b.setAttribute("aria-pressed", m === activeMode ? "true" : "false");
      });
      if (view3dBtn) view3dBtn.setAttribute("aria-pressed", viewMode === "3d" ? "true" : "false");
      if (view2dBtn) view2dBtn.setAttribute("aria-pressed", viewMode === "2d" ? "true" : "false");
      if (pauseBtn) {
        const p = ctrl ? ctrl.isPaused() : userPaused;
        pauseBtn.setAttribute("aria-pressed", p ? "true" : "false");
        const es = isEsDoc();
        const still = p || viewMode !== "3d";
        if (hasViewSwitch) pauseBtn.textContent = p ? (es ? "Reanudar" : "Play") : (es ? "Pausar" : "Pause");
        else {
          pauseBtn.removeAttribute("aria-pressed");
          pauseBtn.textContent = still ? (es ? "Reproducir" : "Play") : (es ? "Pausar" : "Pause");
        }
      }
      if (resetBtn) {
        resetBtn.disabled = viewMode !== "3d";
      }
      if (pauseBtn) {
        pauseBtn.disabled = (hasViewSwitch && viewMode !== "3d") || Boolean(ctrl && ctrl.isFrozen());
      }
      if (!hasViewSwitch && glWrap.dataset.glFallback) {
        // No WebGL2 here: the still picture stays, and no control pretends otherwise.
        [pauseBtn, ...sceneBtns].forEach((b) => {
          if (b) b.disabled = true;
        });
      }
      if (hopBtn) {
        hopBtn.hidden = activeMode !== 3 || viewMode !== "3d";
        hopBtn.setAttribute("aria-pressed", hop ? "true" : "false");
      }
      if (rulerBtn) {
        rulerBtn.hidden = activeMode !== 6;
        rulerBtn.setAttribute("aria-pressed", ruler ? "true" : "false");
      }
      // A scene without its own flat diagram does not offer one.
      if (view2dBtn) view2dBtn.hidden = viewMode === "3d" && activeMode > 0 && !plateFor(activeMode);
    }

    function syncPlates() {
      const show = viewMode === "3d" ? null : plateFor(activeMode) || svgEl;
      plates.forEach((p) => p.classList.toggle("is-stage-inactive", p !== show));
      stage.querySelectorAll("[data-ruler-state]").forEach((g) => {
        g.setAttribute("visibility", (g.getAttribute("data-ruler-state") === "on") === ruler ? "inherit" : "hidden");
      });
    }

    function ensureCtrl() {
      if (ctrl) return ctrl;
      ctrl = mountSpaceObservatory(glWrap, {
        mode: activeMode,
        kVal: 1 / 3,
        rungIdx: 1,
        paused: userPaused,
        onPauseChange: (p) => {
          userPaused = Boolean(p);
          syncButtons();
        },
        onFallback: () => {
          viewMode = "2d";
          applyView();
        },
      });
      return ctrl;
    }

    function applyView() {
      const show3d = viewMode === "3d";
      stage.setAttribute("data-space-view", show3d ? "3d" : "2d");
      if (show3d) {
        glWrap.hidden = false;
        const c = ensureCtrl();
        if (!c.ready) {
          glWrap.hidden = true;
          viewMode = "2d";
          stage.setAttribute("data-space-view", "2d");
        } else {
          c.setState({ mode: activeMode, hop, ruler });
          c.setPaused(userPaused);
        }
      } else {
        glWrap.hidden = true;
        if (ctrl) ctrl.setPaused(true);
      }
      syncPlates();
      syncCaption();
      syncButtons();
    }

    sceneBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        activeMode = Number(btn.getAttribute("data-space-scene")) || 0;
        if (viewMode !== "3d") viewMode = "3d";
        applyView();
      });
    });
    if (view3dBtn) {
      view3dBtn.addEventListener("click", () => {
        viewMode = "3d";
        applyView();
      });
    }
    if (view2dBtn) {
      view2dBtn.addEventListener("click", () => {
        viewMode = "2d";
        applyView();
      });
    }
    if (pauseBtn) {
      pauseBtn.addEventListener("click", () => {
        if (!hasViewSwitch && viewMode !== "3d") {
          viewMode = "3d";
          userPaused = false;
          applyView();
          return;
        }
        if (!ctrl || ctrl.isFrozen()) return;
        userPaused = !ctrl.isPaused();
        ctrl.setPaused(userPaused);
        syncButtons();
      });
    }
    if (hopBtn) {
      hopBtn.addEventListener("click", () => {
        hop = !hop;
        if (ctrl) ctrl.setState({ hop });
        syncButtons();
      });
    }
    if (rulerBtn) {
      rulerBtn.addEventListener("click", () => {
        ruler = !ruler;
        if (ctrl) ctrl.setState({ ruler });
        syncPlates();
        syncButtons();
      });
    }
    if (resetBtn) {
      resetBtn.addEventListener("click", () => {
        if (ctrl) ctrl.resetCamera();
      });
    }

    if (typeof reduceQuery.addEventListener === "function") {
      reduceQuery.addEventListener("change", function onReduce() {
        if (!stage.isConnected) {
          reduceQuery.removeEventListener("change", onReduce);
          return;
        }
        if (reduceQuery.matches) {
          userPaused = true;
          viewMode = "2d";
          applyView();
        }
      });
    }

    if (typeof MutationObserver !== "undefined") {
      const langMo = new MutationObserver((muts) => {
        if (!stage.isConnected) {
          langMo.disconnect();
          return;
        }
        for (const m of muts) {
          if (m.attributeName === "lang" || m.attributeName === "data-lang") {
            syncCaption();
            syncButtons();
            break;
          }
        }
      });
      langMo.observe(document.documentElement, { attributes: true, attributeFilter: ["lang", "data-lang"] });
    }

    if (typeof window !== "undefined") {
      const onLang = () => {
        if (!stage.isConnected) {
          window.removeEventListener("tp-lang-change", onLang);
          return;
        }
        syncCaption();
        syncButtons();
      };
      window.addEventListener("tp-lang-change", onLang);
    }

    applyView();
  });
}
