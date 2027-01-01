/**
 * @module space-observatory
 * Equation-driven 3-pass WebGL2 (GLSL ES 3.00) observatory for /space/ and S.01.
 *
 * Pipeline:
 * - Shared std140 Uniform Buffer Object (4 x vec4 = 64 bytes, 16-byte aligned).
 * - Pass 1 (sceneProgram): raymarched conformal gravitational funnel (k -> 3/7),
 *   ochre-amber photon sphere (r = 3m), tilting acoustic sonic cone (c_s = sqrt(k)),
 *   dwarf-halo potential well (V_max = 15 km/s), or z = 1090 CMB reference shell.
 * - Pass 2 (instancedProgram + lineProgram): hardware-instanced soft-Gaussian
 *   billboards (gl.drawArraysInstanced + vertexAttribDivisor) and 3D trajectory /
 *   recoil / redshift lines drawn from space-sim-data.mjs with zero per-frame
 *   heap allocations.
 * - Pass 3 (postProgram): offscreen RGBA8 FBO + 5-tap Kawase bloom + Narkowicz
 *   ACES Filmic tone mapping (with direct-to-null fallback if FBO incomplete).
 *
 * Strict CSP & Trusted Types: declarative DOM only, zero markup injection,
 * zero inline style mutations, zero workers, zero data or blob URLs.
 */
import { HALO_RECOIL_SUBSET, PANTHEON_SKY_SUBSET, SPIRAL_RUNGS } from "./space-sim-data.mjs";

const MAX_INSTANCES = 480;
const MAX_LINE_VERTICES = 2048;
const FOV_SCALE = 1.68;
const DEFAULT_YAW = -0.58;
const DEFAULT_PITCH = 0.48;
const DEFAULT_ZOOM = 4.65;
const MIN_ZOOM = 2.45;
const MAX_ZOOM = 7.4;

const STATE_BLOCK_GLSL = `
layout(std140) uniform SpaceState {
  vec4 u_pack0; // x: width, y: height, z: timeSec, w: zoom
  vec4 u_pack1; // x: yawRad, y: pitchRad, z: theme (0=Limestone, 1=Blueprint), w: sceneMode (0/1/2)
  vec4 u_pack2; // x: stiffness k, y: rungIdx, z: defectMix, w: directPass (1 if FBO bypassed)
  vec4 u_pack3; // x: fovScale, y: dpr, z: compactFlag, w: pausedFlag
};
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
${STATE_BLOCK_GLSL}
in vec2 v_uv;
out vec4 fragColor;

float hash21(vec2 p) {
  p = fract(p * vec2(123.34, 456.21));
  p += dot(p, p + 45.32);
  return fract(p.x * p.y);
}

float funnelHeight(float r, float kVal, float theta, float tSec) {
  float comp = (4.0 * kVal) / (1.0 + 6.0 * kVal + kVal * kVal);
  float depth = 0.50 + 0.80 * comp;
  float base = -depth / (r + 0.30) + 0.54;
  float sDisc = sqrt(max(0.5, 7.0 + 42.0 * kVal - kVal * kVal));
  float freq = sDisc / (2.0 * (1.0 + kVal));
  float ripple = 0.018 * sin(2.0 * theta - freq * log(max(r, 0.14)) - tSec * 0.65) * exp(-0.42 * r);
  return base + ripple;
}

vec3 funnelNormal(vec3 p, float kVal, float tSec) {
  float eps = 0.012;
  float hL = funnelHeight(length(p.xz - vec2(eps, 0.0)), kVal, atan(p.z, p.x - eps), tSec);
  float hR = funnelHeight(length(p.xz + vec2(eps, 0.0)), kVal, atan(p.z, p.x + eps), tSec);
  float hD = funnelHeight(length(p.xz - vec2(0.0, eps)), kVal, atan(p.z - eps, p.x), tSec);
  float hU = funnelHeight(length(p.xz + vec2(0.0, eps)), kVal, atan(p.z + eps, p.x), tSec);
  return normalize(vec3(hL - hR, 2.0 * eps, hD - hU));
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

  // Subtle schematic background star dust.
  vec2 starUv = vec2(atan(rd.z, rd.x) * 20.0, asin(clamp(rd.y, -1.0, 1.0)) * 30.0);
  vec2 cell = floor(starUv);
  vec2 f = fract(starUv) - 0.5;
  float h = hash21(cell);
  if (h > 0.925) {
    float tw = 0.78 + 0.22 * sin(tSec * 1.4 + h * 41.0);
    float d = length(f);
    float s = smoothstep(0.14, 0.012, d) * tw * (0.24 + 0.58 * (h - 0.925) / 0.075);
    vec3 tint = mix(vec3(0.68, 0.82, 1.0), vec3(1.0, 0.86, 0.64), fract(h * 13.7));
    col += tint * s * (mode > 1.5 ? 0.62 : 0.48);
  }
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
        float gl = smoothstep(0.028, 0.0, min(g.x, g.y));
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
        float h = funnelHeight(r, kVal, atan(p.z, p.x), tSec);
        if (p.y <= h) {
          hit = true;
          float tA = tPrev;
          float tB = t;
          for (int b = 0; b < 6; b++) {
            float tM = 0.5 * (tA + tB);
            vec3 pm = ro + rd * tM;
            float rm = max(0.12, length(pm.xz));
            float hm = funnelHeight(rm, kVal, atan(pm.z, pm.x), tSec);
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
    vec3 n = funnelNormal(pHit, kVal, tSec);
    if (dot(n, -rd) < 0.0) n = -n;
    vec3 lDir = normalize(vec3(0.45, 0.85, 0.35));
    float diff = max(dot(n, lDir), 0.0);
    float fres = pow(1.0 - max(dot(n, -rd), 0.0), 3.0);
    vec3 hv = normalize(lDir - rd);
    float spec = pow(max(dot(n, hv), 0.0), 32.0);

    float sDisc = sqrt(max(0.5, 7.0 + 42.0 * kVal - kVal * kVal));
    float logR = log(max(r, 0.14));
    float ringWave = abs(fract(logR * 2.25) - 0.5);
    float ringLine = smoothstep(0.036, 0.0, ringWave);
    float spokeWave = abs(fract((th / 6.2831853) * 12.0) - 0.5);
    float spokeLine = smoothstep(0.026, 0.0, spokeWave);
    float spiralPhase = 0.5 + 0.5 * cos(2.0 * th - (sDisc / (1.0 + kVal)) * logR - tSec * 0.55);
    float spiralGlow = pow(spiralPhase, 5.5) * smoothstep(2.05, 0.24, r);

    float depthShade = smoothstep(2.05, 0.20, r);
    vec3 baseCol = mix(vec3(0.010, 0.024, 0.056), vec3(0.032, 0.088, 0.195), depthShade);
    vec3 lit = baseCol * (0.30 + 0.85 * diff) + vec3(0.28, 0.48, 0.78) * spec * 0.45;
    lit += mix(vec3(0.16, 0.54, 0.90), accentCore, 0.45) * ringLine * (0.28 + 0.42 * depthShade);
    lit += vec3(0.18, 0.46, 0.78) * spokeLine * 0.16;
    lit += accentCore * spiralGlow * 0.62;
    lit += vec3(0.24, 0.68, 1.0) * fres * 0.34;

    // Silky radial feather ending well inside the raymarch radius so outer edge never stair-steps.
    float edgeFade = 1.0 - smoothstep(1.52, 2.08, r);
    col = mix(col, lit, edgeFade);
  }

  // Luminous throat glow + glowing ochre-amber photon sphere (r = 3m analog at r_ph = 0.48).
  vec3 corePt = vec3(0.0, -0.35, 0.0);
  float dCore = rayClosestDist(ro, rd, corePt);
  col += vec3(0.95, 0.58, 0.18) * exp(-dCore * dCore * 14.0) * 0.55;
  col += vec3(0.26, 0.58, 0.98) * exp(-dCore * dCore * 4.5) * 0.22;

  // Volumetric photon-ring shell sample along ray for crisp glowing ochre-amber ring at y = -0.18, r = 0.48.
  float ringGlow = 0.0;
  float coneGlow = 0.0;
  float shockGlow = 0.0;
  float tanCs = clamp(sqrt(max(0.02, kVal)), 0.14, 0.94);

  float tStartVol = max(0.35, length(ro) - 2.65);
  for (int i = 0; i < 40; i++) {
    float t = tStartVol + float(i) * 0.132;
    vec3 p = ro + rd * t;
    float r = length(p.xz);
    // Photon sphere equatorial torus ring at r = 0.48, y = -0.22
    float dyPh = p.y + 0.22;
    float drPh = r - 0.48;
    float dTor = sqrt(drPh * drPh + dyPh * dyPh);
    ringGlow += exp(-dTor * dTor * 165.0) * 0.14;

    // Translucent photon sphere edge halo
    float dSph = abs(length(p - vec3(0.0, -0.18, 0.0)) - 0.46);
    ringGlow += exp(-dSph * dSph * 190.0) * 0.022;

    // Acoustic sonic cone (y = 3 throat) opening angle tan(alpha) = sqrt(k)
    float yc = p.y + 0.02;
    if (yc > 0.02 && yc < 1.32) {
      float coneR = 0.14 + yc * tanCs;
      float dCone = abs(r - coneR);
      float fadeY = smoothstep(0.02, 0.12, yc) * (1.0 - smoothstep(0.95, 1.32, yc));
      coneGlow += exp(-dCone * dCone * 210.0) * fadeY * 0.068;

      if (defectMix > 0.005) {
        float pulse = 0.22 + 0.78 * fract(tSec * 0.52);
        float dShock = abs(yc - pulse * 1.15);
        shockGlow += exp(-dCone * dCone * 130.0) * exp(-dShock * dShock * 95.0) * fadeY * 0.24;
      }
    }
  }

  vec3 photonCol = vec3(1.0, 0.68, 0.20);
  vec3 coneCol = mix(vec3(0.24, 0.84, 0.96), vec3(1.0, 0.46, 0.22), isRad);
  coneCol = mix(coneCol, vec3(0.20, 0.96, 0.74), isMin);
  col += photonCol * min(ringGlow, 2.2);
  col += coneCol * min(coneGlow, 1.8);
  if (defectMix > 0.005) {
    col += vec3(1.0, 0.22, 0.18) * min(shockGlow, 2.4);
  }
  return col;
}

vec3 renderHaloWell(vec3 ro, vec3 rd, float tSec, float theme) {
  vec3 col = skyBackdrop(rd, theme, 1.0, tSec);

  // Subtle equatorial kpc scale grid (2, 4, 6, 8 kpc -> r = 0.48, 0.95, 1.43, 1.90).
  if (abs(rd.y) > 0.015) {
    float tPl = -ro.y / rd.y;
    if (tPl > 0.0 && tPl < 18.0) {
      vec3 p = ro + rd * tPl;
      float r = length(p.xz);
      if (r < 2.2) {
        float ring = smoothstep(0.018, 0.0, abs(fract(r / 0.476) - 0.5) * 0.476);
        float crossLine = smoothstep(0.014, 0.0, min(abs(p.x), abs(p.z)));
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
  return col;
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
        float c0 = smoothstep(0.014, 0.0, abs(r - 0.36));
        float c1 = smoothstep(0.014, 0.0, abs(r - 0.86));
        float c2 = smoothstep(0.014, 0.0, abs(r - 1.24));
        float c3 = smoothstep(0.016, 0.0, abs(r - 1.66));
        float mer = smoothstep(0.012, 0.0, min(abs(p.x), abs(p.z)));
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
      float latGrid = smoothstep(0.015, 0.0, abs(fract(asin(clamp(pB.y, -1.0, 1.0)) * 2.546) - 0.5));
      float lonGrid = smoothstep(0.015, 0.0, abs(fract(atan(pB.z, pB.x) * 1.9098) - 0.5));
      col += cmbTint * 0.16 + vec3(0.24, 0.54, 0.88) * (latGrid + lonGrid) * 0.06;
    }
    if (sp.x > 0.0) {
      vec3 nF = normalize(ro + rd * sp.x);
      float rim = pow(1.0 - abs(dot(nF, -rd)), 3.6);
      col += vec3(0.95, 0.64, 0.28) * rim * 0.52;
      col += vec3(0.32, 0.64, 1.0) * rim * 0.20;
    }
  }

  // Subtle observer origin glow.
  float d0 = rayClosestDist(ro, rd, vec3(0.0));
  col += vec3(0.86, 0.92, 1.0) * exp(-d0 * d0 * 95.0) * 0.55;
  return col;
}

void main() {
  vec2 res = u_pack0.xy;
  float tSec = u_pack0.z;
  float camDist = u_pack0.w;
  float yaw = u_pack1.x;
  float pitch = u_pack1.y;
  float theme = u_pack1.z;
  float mode = u_pack1.w;
  float kVal = u_pack2.x;
  float defectMix = u_pack2.z;
  float directPass = u_pack2.w;
  float fovScale = u_pack3.x;

  vec2 coord = (gl_FragCoord.xy - 0.5 * res) / max(1.0, min(res.x, res.y));
  vec3 target = vec3(0.0, mode < 0.5 ? -0.05 : 0.0, 0.0);
  vec3 ro = vec3(
    camDist * cos(pitch) * sin(yaw),
    camDist * sin(pitch),
    camDist * cos(pitch) * cos(yaw)
  );
  vec3 fwd = normalize(target - ro);
  vec3 right = normalize(cross(fwd, vec3(0.0, 1.0, 0.0)));
  vec3 up = cross(right, fwd);
  vec3 rd = normalize(fwd * fovScale + right * coord.x + up * coord.y);

  vec3 col;
  if (mode < 0.5) col = renderSpiralMetric(ro, rd, kVal, defectMix, tSec, theme);
  else if (mode < 1.5) col = renderHaloWell(ro, rd, tSec, theme);
  else col = renderSupernovaSky(ro, rd, tSec, theme);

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
  vec2 res = u_pack0.xy;
  float camDist = u_pack0.w;
  float yaw = u_pack1.x;
  float pitch = u_pack1.y;
  float mode = u_pack1.w;
  float fovScale = u_pack3.x;

  vec3 target = vec3(0.0, mode < 0.5 ? -0.05 : 0.0, 0.0);
  vec3 ro = vec3(
    camDist * cos(pitch) * sin(yaw),
    camDist * sin(pitch),
    camDist * cos(pitch) * cos(yaw)
  );
  vec3 fwd = normalize(target - ro);
  vec3 right = normalize(cross(fwd, vec3(0.0, 1.0, 0.0)));
  vec3 up = cross(right, fwd);

  vec3 rel = a_instPosSize.xyz - ro;
  float zView = dot(rel, fwd);
  if (zView <= 0.12) {
    gl_Position = vec4(2.0, 2.0, 2.0, 1.0);
    v_color = vec4(0.0);
    v_local = vec2(0.0);
    v_depthFade = 0.0;
    return;
  }

  float xView = dot(rel, right);
  float yView = dot(rel, up);
  float aspectMin = max(1.0, min(res.x, res.y));
  vec2 centerNdc = vec2(
    (xView / zView) * fovScale * (aspectMin / max(1.0, res.x)),
    (yView / zView) * fovScale * (aspectMin / max(1.0, res.y))
  ) * 2.0;

  float worldRad = a_instPosSize.w;
  vec2 halfSizeNdc = vec2(
    (worldRad / zView) * fovScale * (aspectMin / max(1.0, res.x)),
    (worldRad / zView) * fovScale * (aspectMin / max(1.0, res.y))
  ) * 2.0;

  gl_Position = vec4(centerNdc + a_quad * halfSizeNdc, 0.0, 1.0);
  v_local = a_quad;
  v_color = a_instColorAlpha;
  v_depthFade = clamp(1.22 - 0.14 * (zView - camDist * 0.65), 0.36, 1.15);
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
  fragColor = vec4(col * alpha, alpha);
}
`;

const LINE_VS = `#version 300 es
${STATE_BLOCK_GLSL}
in vec3 a_pos;
in vec4 a_col;
out vec4 v_col;

void main() {
  vec2 res = u_pack0.xy;
  float camDist = u_pack0.w;
  float yaw = u_pack1.x;
  float pitch = u_pack1.y;
  float mode = u_pack1.w;
  float fovScale = u_pack3.x;

  vec3 target = vec3(0.0, mode < 0.5 ? -0.05 : 0.0, 0.0);
  vec3 ro = vec3(
    camDist * cos(pitch) * sin(yaw),
    camDist * sin(pitch),
    camDist * cos(pitch) * cos(yaw)
  );
  vec3 fwd = normalize(target - ro);
  vec3 right = normalize(cross(fwd, vec3(0.0, 1.0, 0.0)));
  vec3 up = cross(right, fwd);

  vec3 rel = a_pos - ro;
  float zView = max(0.12, dot(rel, fwd));
  float aspectMin = max(1.0, min(res.x, res.y));
  vec2 ndc = vec2(
    (dot(rel, right) / zView) * fovScale * (aspectMin / max(1.0, res.x)),
    (dot(rel, up) / zView) * fovScale * (aspectMin / max(1.0, res.y))
  ) * 2.0;
  gl_Position = vec4(ndc, 0.0, 1.0);
  v_col = a_col;
}
`;

const LINE_FS = `#version 300 es
precision highp float;
in vec4 v_col;
out vec4 fragColor;
void main() {
  fragColor = vec4(v_col.rgb * v_col.a, v_col.a);
}
`;

const POST_FS = `#version 300 es
precision highp float;
in vec2 v_uv;
out vec4 fragColor;
uniform sampler2D u_scene;
uniform vec2 u_texel;

void main() {
  vec3 c0 = texture(u_scene, v_uv).rgb;
  // 5-tap Kawase bloom kernel
  vec2 o = u_texel * 2.2;
  vec3 bloom = texture(u_scene, v_uv + vec2(o.x, o.y)).rgb
             + texture(u_scene, v_uv + vec2(-o.x, o.y)).rgb
             + texture(u_scene, v_uv + vec2(o.x, -o.y)).rgb
             + texture(u_scene, v_uv + vec2(-o.x, -o.y)).rgb;
  bloom *= 0.25;
  vec3 bright = max(bloom - vec3(0.54), vec3(0.0));
  vec3 col = c0 + bright * 0.38;

  // Narkowicz ACES Filmic tone mapping
  col = clamp((col * (2.51 * col + 0.03)) / (col * (2.43 * col + 0.59) + 0.14), 0.0, 1.0);

  // Subtle edge vignette keeping center crisp
  vec2 p = v_uv - 0.5;
  col *= 1.0 - dot(p, p) * 0.22;

  col = pow(col, vec3(1.0 / 2.2));
  fragColor = vec4(col, 1.0);
}
`;

function compileShader(gl, type, src) {
  const sh = gl.createShader(type);
  if (!sh) return null;
  gl.shaderSource(sh, src);
  gl.compileShader(sh);
  if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) {
    console.warn("[space-observatory] shader error:", gl.getShaderInfoLog(sh));
    gl.deleteShader(sh);
    return null;
  }
  return sh;
}

function linkProgram(gl, vsSrc, fsSrc, bindUbo = false) {
  const vs = compileShader(gl, gl.VERTEX_SHADER, vsSrc);
  const fs = compileShader(gl, gl.FRAGMENT_SHADER, fsSrc);
  if (!vs || !fs) {
    if (vs) gl.deleteShader(vs);
    if (fs) gl.deleteShader(fs);
    return null;
  }
  const prog = gl.createProgram();
  gl.attachShader(prog, vs);
  gl.attachShader(prog, fs);
  gl.linkProgram(prog);
  gl.deleteShader(vs);
  gl.deleteShader(fs);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) {
    console.warn("[space-observatory] link error:", gl.getProgramInfoLog(prog));
    gl.deleteProgram(prog);
    return null;
  }
  if (bindUbo) {
    const idx = gl.getUniformBlockIndex(prog, "SpaceState");
    if (idx !== gl.INVALID_INDEX) {
      gl.uniformBlockBinding(prog, idx, 0);
    }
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

function redshiftColor(z) {
  const t = Math.max(0, Math.min(1, Math.log10(1 + z * 4.0) / Math.log10(1 + 2.27 * 4.0)));
  if (t < 0.5) {
    const u = t * 2;
    return [0.55 + u * 0.45, 0.84 + u * 0.04, 1.0 - u * 0.54];
  }
  const u = (t - 0.5) * 2;
  return [1.0, 0.88 - u * 0.50, 0.46 - u * 0.14];
}

/**
 * Mount the 3-pass WebGL2 space observatory inside `wrap` (which contains a `.tp-space-gl-canvas`).
 * Returns a controller `{ setState, resize, destroy, isReady, setPaused }`.
 */
export function mountSpaceObservatory(wrap, opts = {}) {
  let canvas = wrap.querySelector("canvas.tp-space-gl-canvas");
  if (!canvas) {
    return { ready: false, setState() {}, resize() {}, setPaused() {}, destroy() {} };
  }

  const state = {
    mode: opts.mode ?? 0, // 0 = spiral, 1 = halo, 2 = supernova
    kVal: opts.kVal ?? 1 / 3,
    rungIdx: opts.rungIdx ?? 1,
    defectMix: opts.defectMix ?? 0,
    yaw: opts.yaw ?? DEFAULT_YAW,
    pitch: opts.pitch ?? DEFAULT_PITCH,
    zoom: opts.zoom ?? DEFAULT_ZOOM,
  };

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
  const uboData = new Float32Array(16);
  const instPosSizeData = new Float32Array(MAX_INSTANCES * 4);
  const instColorAlphaData = new Float32Array(MAX_INSTANCES * 4);
  const linePosData = new Float32Array(MAX_LINE_VERTICES * 3);
  const lineColData = new Float32Array(MAX_LINE_VERTICES * 4);

  let sceneProg = null;
  let instProg = null;
  let lineProg = null;
  let postProg = null;
  let quadVbo = null;
  let quadVao = null;
  let instVao = null;
  let instPosVbo = null;
  let instColVbo = null;
  let lineVao = null;
  let linePosVbo = null;
  let lineColVbo = null;
  let ubo = null;
  let fbo = null;
  let fboTex = null;
  let fboW = 0;
  let fboH = 0;
  let postSceneLoc = null;
  let postTexelLoc = null;

  function disposeFbo() {
    if (!gl) return;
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
    [sceneProg, instProg, lineProg, postProg].forEach((p) => {
      if (p) gl.deleteProgram(p);
    });
    [quadVbo, instPosVbo, instColVbo, linePosVbo, lineColVbo, ubo].forEach((b) => {
      if (b) gl.deleteBuffer(b);
    });
    [quadVao, instVao, lineVao].forEach((v) => {
      if (v) gl.deleteVertexArray(v);
    });
    sceneProg = instProg = lineProg = postProg = null;
    quadVbo = instPosVbo = instColVbo = linePosVbo = lineColVbo = ubo = null;
    quadVao = instVao = lineVao = null;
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
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);

    const fb = gl.createFramebuffer();
    gl.bindFramebuffer(gl.FRAMEBUFFER, fb);
    gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, tex, 0);
    const status = gl.checkFramebufferStatus(gl.FRAMEBUFFER);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    gl.bindTexture(gl.TEXTURE_2D, null);

    if (status !== gl.FRAMEBUFFER_COMPLETE) {
      gl.deleteTexture(tex);
      gl.deleteFramebuffer(fb);
      useFbo = false;
      return false;
    }
    fboTex = tex;
    fbo = fb;
    fboW = w;
    fboH = h;
    useFbo = true;
    return true;
  }

  function downgradeFallback() {
    disposeGLResources();
    if (gl && canvas.parentElement) {
      const unlocked = canvas.cloneNode(false);
      canvas.replaceWith(unlocked);
      canvas = unlocked;
    }
    gl = null;
    wrap.dataset.glFallback = "true";
    if (typeof opts.onFallback === "function") opts.onFallback();
  }

  function initGLResources() {
    if (!gl) return false;
    disposeGLResources();

    sceneProg = linkProgram(gl, PASS1_VS, PASS1_FS, true);
    instProg = linkProgram(gl, INST_VS, INST_FS, true);
    lineProg = linkProgram(gl, LINE_VS, LINE_FS, true);
    postProg = linkProgram(gl, PASS1_VS, POST_FS, false);
    if (!sceneProg || !instProg || !lineProg || !postProg) {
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

    gl.bindVertexArray(null);
    gl.getError(); // Drain allocation status once (never called per frame).
    return true;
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
    let instCount = 0;
    let lineVerts = 0;
    const cap = isCompact ? 320 : MAX_INSTANCES;
    const t = simTime;

    if (state.mode === 0) {
      const pts = SPIRAL_RUNGS.points;
      const activeRung = Math.max(0, Math.min(4, Math.round(state.rungIdx)));
      const rotAng = t * 0.14;
      const cR = Math.cos(rotAng);
      const sR = Math.sin(rotAng);

      // Draw spiral trajectory lines + instanced shell nodes for Rungs 0..4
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
          const x0 = pts[i0] * cR - pts[i0 + 2] * sR;
          const z0 = pts[i0] * sR + pts[i0 + 2] * cR;
          const x1 = pts[i1] * cR - pts[i1 + 2] * sR;
          const z1 = pts[i1] * sR + pts[i1 + 2] * cR;
          lineVerts = pushLine(lineVerts, x0, pts[i0 + 1], z0, x1, pts[i1 + 1], z1, baseR, baseG, baseB, alpha * 0.78);
        }

        const pStep = isAct ? 2 : 4;
        for (let i = 0; i < meta.count && instCount < cap; i += pStep) {
          const idx = (meta.offset + i) * 4;
          const px = pts[idx] * cR - pts[idx + 2] * sR;
          const pz = pts[idx] * sR + pts[idx + 2] * cR;
          const pulse = isAct ? 0.048 + 0.015 * Math.sin(t * 2.2 - i * 0.25) : 0.028;
          const o = instCount * 4;
          instPosSizeData[o] = px;
          instPosSizeData[o + 1] = pts[idx + 1] + 0.012;
          instPosSizeData[o + 2] = pz;
          instPosSizeData[o + 3] = pulse;
          instColorAlphaData[o] = baseR;
          instColorAlphaData[o + 1] = baseG;
          instColorAlphaData[o + 2] = baseB;
          instColorAlphaData[o + 3] = alpha;
          instCount++;
        }

        // Draw active rung velocity-zero shell rings on the conformal funnel
        if (isAct && meta.zeroRadii.length > 0) {
          const comp = (4.0 * state.kVal) / (1.0 + 6.0 * state.kVal + state.kVal * state.kVal);
          const depth = 0.50 + 0.80 * comp;
          const segs = 28;
          for (let zi = 0; zi < meta.zeroRadii.length; zi++) {
            const rad = meta.zeroRadii[zi];
            const yy = -depth / (rad + 0.30) + 0.555;
            for (let s = 0; s < segs; s++) {
              const a0 = (s / segs) * Math.PI * 2;
              const a1 = ((s + 1) / segs) * Math.PI * 2;
              lineVerts = pushLine(
                lineVerts,
                rad * Math.cos(a0),
                yy,
                rad * Math.sin(a0),
                rad * Math.cos(a1),
                yy,
                rad * Math.sin(a1),
                1.0,
                0.76,
                0.28,
                0.68
              );
            }
          }
        }
      }
    } else if (state.mode === 1) {
      const pos = HALO_RECOIL_SUBSET.positions;
      const vel = HALO_RECOIL_SUBSET.velocities;
      const total = HALO_RECOIL_SUBSET.meta.particleCount;
      const limit = Math.min(total, cap);
      const drift = Math.sin(t * 0.35) * 0.5 + 0.5;
      const rotAng = t * 0.10;
      const cR = Math.cos(rotAng);
      const sR = Math.sin(rotAng);

      for (let i = 0; i < limit; i++) {
        const pi = i * 4;
        const bound = vel[pi + 3] > 0.5;
        let x = pos[pi];
        let y = pos[pi + 1];
        let z = pos[pi + 2];
        const vx = vel[pi];
        const vy = vel[pi + 1];
        const vz = vel[pi + 2];

        if (!bound) {
          const disp = 0.0052 * (0.35 + drift * 0.95);
          x += vx * disp;
          y += vy * disp;
          z += vz * disp;
          const tail = 0.0036;
          const tx = x - vx * tail;
          const ty = y - vy * tail;
          const tz = z - vz * tail;
          if (i % (isCompact ? 3 : 2) === 0) {
            lineVerts = pushLine(
              lineVerts,
              tx * cR - tz * sR,
              ty,
              tx * sR + tz * cR,
              x * cR - z * sR,
              y,
              x * sR + z * cR,
              1.0,
              0.54,
              0.22,
              0.42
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

        const rx = x * cR - z * sR;
        const rz = x * sR + z * cR;
        const o = instCount * 4;
        instPosSizeData[o] = rx;
        instPosSizeData[o + 1] = y;
        instPosSizeData[o + 2] = rz;
        instPosSizeData[o + 3] = bound ? 0.042 : 0.056;
        if (bound) {
          instColorAlphaData[o] = 0.28;
          instColorAlphaData[o + 1] = 0.90;
          instColorAlphaData[o + 2] = 0.86;
          instColorAlphaData[o + 3] = 0.86;
        } else {
          instColorAlphaData[o] = 1.0;
          instColorAlphaData[o + 1] = 0.58;
          instColorAlphaData[o + 2] = 0.24;
          instColorAlphaData[o + 3] = 0.92;
        }
        instCount++;
      }
    } else {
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
        const [cr, cg, cb] = redshiftColor(zCmb);

        const o = instCount * 4;
        instPosSizeData[o] = wx;
        instPosSizeData[o + 1] = wy;
        instPosSizeData[o + 2] = wz;
        instPosSizeData[o + 3] = 0.036 + 0.026 * Math.min(1, zCmb / 1.4);
        instColorAlphaData[o] = cr;
        instColorAlphaData[o + 1] = cg;
        instColorAlphaData[o + 2] = cb;
        instColorAlphaData[o + 3] = 0.94;
        instCount++;

        // Soft radial sightline ticks to high-z distant supernovae
        if (zCmb > 0.72 && i % (isCompact ? 3 : 2) === 0) {
          lineVerts = pushLine(lineVerts, 0, 0, 0, wx, wy, wz, cr, cg, cb, 0.18);
        }
      }
    }

    return { instCount, lineVerts };
  }

  function resize() {
    if (!gl || destroyed || glLost) return;
    const dpr = Math.min(typeof window !== "undefined" ? window.devicePixelRatio || 1 : 1, 2.0);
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

    const isCompact = (wrap.clientWidth || w) <= 720 ? 1.0 : 0.0;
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
    uboData[9] = state.rungIdx;
    uboData[10] = state.defectMix;
    uboData[11] = fboOk ? 0.0 : 1.0;
    uboData[12] = FOV_SCALE;
    uboData[13] = Math.min(window.devicePixelRatio || 1, 2.0);
    uboData[14] = isCompact;
    uboData[15] = isPaused ? 1.0 : 0.0;

    gl.bindBuffer(gl.UNIFORM_BUFFER, ubo);
    gl.bufferSubData(gl.UNIFORM_BUFFER, 0, uboData);

    const { instCount, lineVerts } = fillGeometryBuffers(isCompact > 0.5);

    gl.bindFramebuffer(gl.FRAMEBUFFER, fboOk ? fbo : null);
    gl.viewport(0, 0, w, h);
    gl.disable(gl.DEPTH_TEST);
    gl.disable(gl.BLEND);

    // Pass 1: raymarched scene
    gl.useProgram(sceneProg);
    gl.bindVertexArray(quadVao);
    gl.drawArrays(gl.TRIANGLES, 0, 6);

    // Pass 2: additive glowing lines + hardware-instanced billboards
    gl.enable(gl.BLEND);
    gl.blendFunc(gl.SRC_ALPHA, gl.ONE);

    if (lineVerts > 0) {
      gl.useProgram(lineProg);
      gl.bindVertexArray(lineVao);
      gl.bindBuffer(gl.ARRAY_BUFFER, linePosVbo);
      gl.bufferSubData(gl.ARRAY_BUFFER, 0, linePosData.subarray(0, lineVerts * 3));
      gl.bindBuffer(gl.ARRAY_BUFFER, lineColVbo);
      gl.bufferSubData(gl.ARRAY_BUFFER, 0, lineColData.subarray(0, lineVerts * 4));
      gl.drawArrays(gl.LINES, 0, lineVerts);
    }

    if (instCount > 0) {
      gl.useProgram(instProg);
      gl.bindVertexArray(instVao);
      gl.bindBuffer(gl.ARRAY_BUFFER, instPosVbo);
      gl.bufferSubData(gl.ARRAY_BUFFER, 0, instPosSizeData.subarray(0, instCount * 4));
      gl.bindBuffer(gl.ARRAY_BUFFER, instColVbo);
      gl.bufferSubData(gl.ARRAY_BUFFER, 0, instColorAlphaData.subarray(0, instCount * 4));
      gl.drawArraysInstanced(gl.TRIANGLES, 0, 6, instCount);
    }

    gl.disable(gl.BLEND);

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
    const dt = Math.min(0.05, Math.max(0.0, (now - lastNow) * 0.001));
    lastNow = now;
    simTime += dt;
    if (!dragging) {
      state.yaw += dt * (state.mode === 2 ? 0.06 : 0.11);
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
  gl = canvas.getContext("webgl2", { antialias: true, alpha: false, preserveDrawingBuffer: false });
  if (!gl || !initGLResources()) {
    downgradeFallback();
    return { ready: false, setState() {}, resize() {}, setPaused() {}, destroy() {} };
  }

  // Pointer/touch orbit attached to stable wrapper so listeners survive cloneNode(false)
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
    drawFrame();
  };
  const onPointerEnd = (e) => {
    dragging = false;
    try {
      wrap.releasePointerCapture(e.pointerId);
    } catch (_err) { /* ignore */ }
  };
  const onKeyDown = (e) => {
    let handled = true;
    if (e.key === "ArrowLeft") state.yaw -= 0.14;
    else if (e.key === "ArrowRight") state.yaw += 0.14;
    else if (e.key === "ArrowUp") state.pitch = Math.min(1.28, state.pitch + 0.09);
    else if (e.key === "ArrowDown") state.pitch = Math.max(-0.35, state.pitch - 0.09);
    else if (e.key === "+" || e.key === "=") state.zoom = Math.max(MIN_ZOOM, state.zoom - 0.25);
    else if (e.key === "-" || e.key === "_") state.zoom = Math.min(MAX_ZOOM, state.zoom + 0.25);
    else if (e.key === "r" || e.key === "R") {
      state.yaw = DEFAULT_YAW;
      state.pitch = DEFAULT_PITCH;
      state.zoom = DEFAULT_ZOOM;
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

  const onContextLost = (e) => {
    e.preventDefault();
    glLost = true;
    stopLoop();
  };
  const onContextRestored = () => {
    glLost = false;
    if (!initGLResources()) return;
    drawFrame();
    kickLoop();
  };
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

  let io = null;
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

  let roObs = null;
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

  let mo = null;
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
    Object.assign(state, patch);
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
  }

  // Initial synchronous frame draw
  if (!wrap.hidden) {
    drawFrame();
    kickLoop();
  }

  return {
    ready: true,
    setState,
    resetCamera() {
      state.yaw = DEFAULT_YAW;
      state.pitch = DEFAULT_PITCH;
      state.zoom = DEFAULT_ZOOM;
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
    en: "Computed: static core 2Gm/(rc^2) = 3/7, spiral discriminant s(k) = √(7 + 42k − k^2), sonic cone tan(α) = √k, and Rung 1–4 shell curves (Rungs 2–4 unreviewed numerical estimates). Glow colors are schematic.",
    es: "Calculado: núcleo estático 2Gm/(rc^2) = 3/7, discriminante espiral s(k) = √(7 + 42k − k^2), cono sónico tan(α) = √k y curvas de los peldaños 1–4 (peldaños 2–4 sin revisión). Los colores de brillo son esquemáticos.",
  },
  {
    en: "Representative 480-particle subset sampled from the V_max = 15 km/s dwarf-halo decay equations (rate 0.54/t): amber particles mark the 55 km/s kick class; teal core marks the 18 km/s surviving envelope. Colors and glow sizes are schematic.",
    es: "Subconjunto representativo de 480 partículas muestreado de las ecuaciones de decaimiento de halo enano V_max = 15 km/s (tasa 0.54/t): ámbar indica la clase de retroceso 55 km/s; cian indica la envolvente superviviente 18 km/s. Colores y tamaños son esquemáticos.",
  },
  {
    en: "Real catalog: 360 unique-CID Type Ia supernovae stratified by zCMB from Pantheon+SH0ES (SHA-256 1cb0fc379ef066af) mapped in celestial (RA, DEC) directions inside a schematic z ≈ 1090 oldest-light reference shell.",
    es: "Catálogo real: 360 supernovas Tipo Ia únicas estratificadas por zCMB de Pantheon+SH0ES (SHA-256 1cb0fc379ef066af) en direcciones celestes (RA, DEC) dentro de una capa de referencia esquemática de la luz más antigua (z ≈ 1090).",
  },
];

/**
 * Hydrate the /space/ hub hero observatory (`[data-space-hero-stage]`).
 */
export function initSpaceHero(scope = document) {
  const stages = scope.querySelectorAll("[data-space-hero-stage]");
  stages.forEach((stage) => {
    if (stage.dataset.spaceHeroBound === "true") return;
    stage.dataset.spaceHeroBound = "true";

    const glWrap = stage.querySelector(".tp-space-gl-wrap");
    const svgEl = stage.querySelector(".tp-space-plate-svg");
    const captionEl = stage.querySelector(".tp-space-stage-caption");
    const sceneBtns = [...stage.querySelectorAll("[data-space-scene]")];
    const view3dBtn = stage.querySelector("[data-space-view='3d']");
    const view2dBtn = stage.querySelector("[data-space-view='2d']");
    const pauseBtn = stage.querySelector("[data-space-pause]");
    const resetBtn = stage.querySelector("[data-space-reset]");
    if (!glWrap || !svgEl) return;

    const reduceQuery =
      typeof window !== "undefined" && window.matchMedia
        ? window.matchMedia("(prefers-reduced-motion: reduce)")
        : { matches: false };

    let activeMode = 0;
    let viewMode = reduceQuery.matches ? "2d" : "3d";
    let userPaused = reduceQuery.matches || readFrozenTime() !== null;
    let ctrl = null;

    function syncCaption() {
      if (!captionEl) return;
      if (viewMode === "2d") {
        captionEl.textContent = isEsDoc()
          ? "Diagrama SVG 2D determinista: espiral del núcleo estático 2Gm/(rc^2) = 3/7 (λ = (−3 ± i√47)/4) y razones Q_n hacia exp(8π/√47) ≈ 39.0947 (peldaños 2–4 sin revisión). Cambia a Vista 3D para explorar el cono sónico, el halo enano y el catálogo de supernovas."
          : "Deterministic 2D SVG diagram: static core spiral 2Gm/(rc^2) = 3/7 (λ = (−3 ± i√47)/4) and Q_n ratios approaching exp(8π/√47) ≈ 39.0947 (Rungs 2–4 unreviewed). Switch to 3D View to explore the sonic cone, dwarf halo, and supernova sky.";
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
        pauseBtn.textContent = p ? (es ? "▶ Reanudar" : "▶ Play") : (es ? "⏸ Pausar" : "⏸ Pause");
      }
      if (resetBtn) {
        resetBtn.disabled = viewMode !== "3d";
      }
      if (pauseBtn) {
        pauseBtn.disabled = viewMode !== "3d" || Boolean(ctrl && ctrl.isFrozen());
      }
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
        svgEl.classList.add("is-stage-inactive");
        const c = ensureCtrl();
        if (!c.ready) {
          glWrap.hidden = true;
          svgEl.classList.remove("is-stage-inactive");
          viewMode = "2d";
          stage.setAttribute("data-space-view", "2d");
        } else {
          c.setState({ mode: activeMode });
          c.setPaused(userPaused);
        }
      } else {
        glWrap.hidden = true;
        svgEl.classList.remove("is-stage-inactive");
        if (ctrl) ctrl.setPaused(true);
      }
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
        if (!ctrl || ctrl.isFrozen()) return;
        userPaused = !ctrl.isPaused();
        ctrl.setPaused(userPaused);
        syncButtons();
      });
    }
    if (resetBtn) {
      resetBtn.addEventListener("click", () => {
        if (ctrl) ctrl.resetCamera();
      });
    }

    if (typeof reduceQuery.addEventListener === "function") {
      reduceQuery.addEventListener("change", () => {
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
      window.addEventListener("tp-lang-change", () => {
        syncCaption();
        syncButtons();
      });
    }

    applyView();
  });
}
