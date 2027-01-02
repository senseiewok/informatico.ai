#!/usr/bin/env python3
"""Build the Informatico.ai Cross-Scale Featured Essays (/essays/ and /es-mx/essays/) + deterministic PNG plates.

Keeps the 48 Pillar Folios (E.01–M.12), 6 Bounties, 6 Toolboxes, and 13 Time & Gravity pages (T.00–T.12) untouched as
their own core tracks while publishing standalone long-form synthesis essays under /essays/<slug>/ (with static Spanish
twins under /es-mx/essays/<slug>/, live interactive SVG observatories, SKILL.md companions, and Python verifiers).
"""
from __future__ import annotations

import hashlib
import html
import json
import math
import re
import struct
import sys
import zlib
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))

from folios.essays import essay_headline, first_published, newest_first  # noqa: E402
import build_longform_folios as B  # noqa: E402
import standalone_checkers  # noqa: E402
from folios.mathml_render import get_cached_formula_mathml  # noqa: E402
from folios.seo_copy import BRAND, PILLAR_SEO  # noqa: E402
from folios.playgrounds_essays_meta import ESSAYS_PLAYGROUNDS_META  # noqa: E402
from folios.learning_tools_meta import LAW25_PILOT_SLUGS, LEARNING_TOOLS_META  # noqa: E402

RESEARCH = ROOT / "src"
PLATES_DIR = RESEARCH / "plates"

BOUNDARY_BANNER_EN = (
    "Research and physics education, not clinical advice. Cross-scale examples compare mathematical and physical laws "
    "across vacuum traps, clocks, civil materials, and biomolecules; nothing here is a treatment claim or clinical guidance."
)
BOUNDARY_BANNER_ES = (
    "Investigación y divulgación física, no orientación clínica. Los ejemplos entre escalas comparan leyes matemáticas y "
    "físicas entre trampas de vacío, relojes, materiales civiles y biomoléculas; nada aquí constituye consejo ni promesa clínica."
)


def a(s: str) -> str:
    return html.escape(str(s), quote=True)


def t(s: str) -> str:
    return html.escape(str(s), quote=False)


def bi(tag: str, en: str, es: str, cls: str = "", extra: str = "") -> str:
    c = f' class="{cls}"' if cls else ""
    x = f" {extra}" if extra else ""
    return f'<{tag}{c}{x} data-en="{a(en)}" data-es="{a(es)}">{t(en)}</{tag}>'


def _plate_slug(essay: dict) -> str:
    return str(essay.get("plate_slug") or essay["plate"])


def _essay_date(essay: dict) -> str:
    return str(essay.get("date") or essay["published"])


def _instrument_kind(essay: dict) -> str:
    if essay.get("instrument_kind"):
        return str(essay["instrument_kind"])
    inst = essay.get("instrument")
    if isinstance(inst, str):
        return inst
    if isinstance(inst, dict) and inst.get("kind"):
        return str(inst["kind"])
    return ""


def _skill_path(essay: dict) -> str:
    if essay.get("skill_path"):
        return str(essay["skill_path"])
    sdir = essay.get("skill_dir") or essay["slug"]
    return f"skills/essays/{sdir}/SKILL.md"


def _verifier_path(essay: dict) -> str:
    if essay.get("verifier_path"):
        return str(essay["verifier_path"])
    sdir = essay.get("skill_dir") or essay["slug"]
    return f"skills/essays/{sdir}/{essay['verifier']}"


# ---------------------------------------------------------------------------
# Pure-stdlib deterministic 1200x630 PNG plate renderer (zero baked-in text)
# ---------------------------------------------------------------------------

def _make_canvas(w: int, h: int, bg: tuple[int, int, int]) -> bytearray:
    row = bytes(bg) * w
    return bytearray(row * h)


def _blend(buf: bytearray, w: int, h: int, x: int, y: int, col: tuple[int, int, int], alpha: float) -> None:
    if x < 0 or x >= w or y < 0 or y >= h or alpha <= 0.0:
        return
    if alpha >= 1.0:
        idx = (y * w + x) * 3
        buf[idx] = col[0]
        buf[idx + 1] = col[1]
        buf[idx + 2] = col[2]
        return
    idx = (y * w + x) * 3
    inv = 1.0 - alpha
    buf[idx] = int(buf[idx] * inv + col[0] * alpha)
    buf[idx + 1] = int(buf[idx + 1] * inv + col[1] * alpha)
    buf[idx + 2] = int(buf[idx + 2] * inv + col[2] * alpha)


def _fill_rect(buf: bytearray, w: int, h: int, x0: int, y0: int, x1: int, y1: int, col: tuple[int, int, int], alpha: float = 1.0) -> None:
    xa, xb = max(0, x0), min(w, x1)
    ya, yb = max(0, y0), min(h, y1)
    for y in range(ya, yb):
        for x in range(xa, xb):
            _blend(buf, w, h, x, y, col, alpha)


def _draw_disc(buf: bytearray, w: int, h: int, cx: float, cy: float, r: float, col: tuple[int, int, int], alpha: float = 1.0) -> None:
    x0, x1 = max(0, int(cx - r - 2)), min(w, int(cx + r + 3))
    y0, y1 = max(0, int(cy - r - 2)), min(h, int(cy + r + 3))
    for y in range(y0, y1):
        for x in range(x0, x1):
            d = math.hypot(x - cx, y - cy)
            if d <= r - 0.6:
                _blend(buf, w, h, x, y, col, alpha)
            elif d <= r + 0.6:
                _blend(buf, w, h, x, y, col, alpha * (r + 0.6 - d) / 1.2)


def _draw_ring(buf: bytearray, w: int, h: int, cx: float, cy: float, r: float, stroke: float, col: tuple[int, int, int], alpha: float = 1.0) -> None:
    half = stroke * 0.5
    x0, x1 = max(0, int(cx - r - half - 2)), min(w, int(cx + r + half + 3))
    y0, y1 = max(0, int(cy - r - half - 2)), min(h, int(cy + r + half + 3))
    for y in range(y0, y1):
        for x in range(x0, x1):
            d = abs(math.hypot(x - cx, y - cy) - r)
            if d <= half - 0.5:
                _blend(buf, w, h, x, y, col, alpha)
            elif d <= half + 0.7:
                _blend(buf, w, h, x, y, col, alpha * (half + 0.7 - d) / 1.2)


def _draw_line(buf: bytearray, w: int, h: int, x0: float, y0: float, x1: float, y1: float, stroke: float, col: tuple[int, int, int], alpha: float = 1.0) -> None:
    steps = max(2, int(math.hypot(x1 - x0, y1 - y0) * 1.5))
    r = max(0.6, stroke * 0.5)
    for i in range(steps + 1):
        u = i / steps
        _draw_disc(buf, w, h, x0 + (x1 - x0) * u, y0 + (y1 - y0) * u, r, col, alpha)


def _encode_png(w: int, h: int, buf: bytearray) -> bytes:
    raw = bytearray()
    stride = w * 3
    for y in range(h):
        raw.append(0)
        raw.extend(buf[y * stride:(y + 1) * stride])

    def chunk(tag: bytes, data: bytes) -> bytes:
        crc = zlib.crc32(tag + data) & 0xFFFFFFFF
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", crc)

    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    idat = zlib.compress(bytes(raw), level=9)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", idat) + chunk(b"IEND", b"")


def generate_essay_plates() -> dict[str, str]:
    PLATES_DIR.mkdir(parents=True, exist_ok=True)
    w, h = 1200, 630
    stone = (244, 241, 234)
    vellum = (251, 249, 245)
    ink = (26, 31, 38)
    prussian = (22, 58, 95)
    minium = (158, 43, 37)
    sienna = (146, 84, 39)
    verdigris = (31, 106, 94)
    rule = (210, 204, 192)
    hashes: dict[str, str] = {}

    # Plate 1: essay01.png (Mesoscopic Floor: Vacuum diamond interferometry vs 310K polymer hydrogel mesh)
    b1 = _make_canvas(w, h, stone)
    _fill_rect(b1, w, h, 36, 36, 582, 594, vellum)
    _fill_rect(b1, w, h, 618, 36, 1164, 594, vellum)
    for gx in range(80, 560, 60):
        _draw_line(b1, w, h, gx, 60, gx, 570, 1.0, rule, 0.55)
    # Left: coherent two-path diamond interferometer + R^6 T^9 wave rings
    _draw_ring(b1, w, h, 309, 315, 195, 2.2, prussian, 0.25)
    _draw_ring(b1, w, h, 309, 315, 135, 2.2, prussian, 0.35)
    for i in range(90):
        u = i / 90
        y = 110 + u * 410
        dx = math.sin(u * math.pi) * 115
        _draw_disc(b1, w, h, 309 - dx, y, 3.2, prussian, 0.95)
        _draw_disc(b1, w, h, 309 + dx, y, 3.2, minium, 0.95)
    _draw_disc(b1, w, h, 309, 110, 9.0, ink)
    _draw_disc(b1, w, h, 309, 520, 9.0, ink)
    _draw_disc(b1, w, h, 194, 315, 11.0, prussian)
    _draw_disc(b1, w, h, 424, 315, 11.0, minium)
    # Right: polymer hydrogel mesh + hindered Brownian walk
    for mx in range(660, 1130, 52):
        _draw_line(b1, w, h, mx, 72, mx + 18, 558, 2.4, verdigris, 0.28)
    for my in range(90, 555, 48):
        _draw_line(b1, w, h, 648, my, 1136, my - 14, 2.4, verdigris, 0.28)
    px, py = 740.0, 175.0
    for step in range(44):
        ang = 1.9 * math.sin(step * 0.73) + 0.65 * math.cos(step * 1.41)
        nx = max(680.0, min(1100.0, px + 24.0 * math.cos(ang)))
        ny = max(110.0, min(525.0, py + 21.0 * math.sin(ang) + 5.5))
        _draw_line(b1, w, h, px, py, nx, ny, 3.4, sienna, 0.9)
        px, py = nx, ny
    _draw_disc(b1, w, h, 740, 175, 10.0, prussian)
    _draw_disc(b1, w, h, px, py, 13.0, minium)
    _draw_line(b1, w, h, 600, 54, 600, 576, 3.0, ink, 0.85)
    p1_bytes = _encode_png(w, h, b1)
    (PLATES_DIR / "essay01.png").write_bytes(p1_bytes)
    hashes["essay01"] = hashlib.sha256(p1_bytes).hexdigest()[:8]

    # Plate 2: essay02.png (Derived, Not Measured: 6-tier epistemic lattice + torsion ring + structural gap)
    b2 = _make_canvas(w, h, stone)
    _fill_rect(b2, w, h, 36, 36, 1164, 594, vellum)
    # Left: Eot-Wash 12-wedge torsion disc
    cx_l, cy_l = 270.0, 315.0
    _draw_ring(b2, w, h, cx_l, cy_l, 155, 3.0, prussian, 0.9)
    _draw_ring(b2, w, h, cx_l, cy_l, 92, 2.5, prussian, 0.7)
    for k in range(12):
        ang = k * (math.pi / 6.0)
        _draw_line(b2, w, h, cx_l + 92 * math.cos(ang), cy_l + 92 * math.sin(ang),
                   cx_l + 155 * math.cos(ang), cy_l + 155 * math.sin(ang), 2.4, prussian, 0.8)
    _draw_disc(b2, w, h, cx_l, cy_l, 12.0, ink)
    # Center: 6-node Epistemic Hasse Lattice
    nodes = [
        (600, 105, verdigris),
        (500, 215, prussian),
        (700, 215, sienna),
        (600, 325, prussian),
        (500, 435, minium),
        (700, 435, ink),
    ]
    edges = [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5)]
    for i, j in edges:
        _draw_line(b2, w, h, nodes[i][0], nodes[i][1], nodes[j][0], nodes[j][1], 3.0, rule, 0.95)
    for nx, ny, ncol in nodes:
        _draw_disc(b2, w, h, nx, ny, 22.0, vellum)
        _draw_ring(b2, w, h, nx, ny, 22.0, 4.0, ncol)
        _draw_disc(b2, w, h, nx, ny, 8.0, ncol)
    # Right: Resolved architectural truss with explicit unmodeled dashed gap
    cx_r, cy_r = 935.0, 315.0
    pts = [(855, 165), (915, 225), (865, 295), (945, 355), (885, 435), (965, 490)]
    for idx in range(len(pts) - 1):
        if idx == 2:
            # Explicit unresolved gap: dotted beads only, never solid interpolated rod
            for d_i in range(1, 6):
                u = d_i / 6.0
                gx = pts[idx][0] + (pts[idx + 1][0] - pts[idx][0]) * u
                gy = pts[idx][1] + (pts[idx + 1][1] - pts[idx][1]) * u
                _draw_disc(b2, w, h, gx, gy, 3.0, minium, 0.85)
        else:
            _draw_line(b2, w, h, pts[idx][0], pts[idx][1], pts[idx + 1][0], pts[idx + 1][1], 4.2, ink, 0.9)
    for px2, py2 in pts:
        _draw_disc(b2, w, h, px2, py2, 9.5, prussian)
    _draw_ring(b2, w, h, cx_r - 25, cy_r + 10, 48.0, 2.4, minium, 0.75)
    p2_bytes = _encode_png(w, h, b2)
    (PLATES_DIR / "essay02.png").write_bytes(p2_bytes)
    hashes["essay02"] = hashlib.sha256(p2_bytes).hexdigest()[:8]

    # Plate 3: essay03.png (Barriers, Pores, and Clocks: Markov clock ring + Q_TUR >= 2 hyperbola + Kramers double-well)
    b3 = _make_canvas(w, h, stone)
    _fill_rect(b3, w, h, 36, 36, 1164, 594, vellum)
    # Left: 6-state biased Markov clock ring
    rcx, rcy, rr = 235.0, 315.0, 130.0
    _draw_ring(b3, w, h, rcx, rcy, rr, 3.0, prussian, 0.45)
    for k in range(6):
        ang = -0.5 * math.pi + k * (math.pi / 3.0)
        sx, sy = rcx + rr * math.cos(ang), rcy + rr * math.sin(ang)
        _draw_disc(b3, w, h, sx, sy, 16.0, vellum)
        _draw_ring(b3, w, h, sx, sy, 16.0, 3.8, prussian if k % 2 == 0 else verdigris)
    _draw_line(b3, w, h, rcx, rcy, rcx + 76, rcy - 44, 4.0, minium)
    _draw_disc(b3, w, h, rcx, rcy, 8.0, ink)
    # Center: TUR hyperbolic bound curve (Var * Sigma >= 2 k_B)
    _draw_line(b3, w, h, 455, 515, 765, 515, 2.5, ink)
    _draw_line(b3, w, h, 455, 515, 455, 115, 2.5, ink)
    prev = None
    for i in range(90):
        u = 0.12 + (i / 89.0) * 0.88
        x = 465 + u * 290
        y = 505 - min(370.0, 72.0 / u)
        if prev is not None:
            _draw_line(b3, w, h, prev[0], prev[1], x, y, 4.0, minium)
        prev = (x, y)
    # Right: Kramers double-well free-energy barrier (high solid vs rescued dashed/lowered)
    prev_hi, prev_lo = None, None
    for i in range(110):
        q = -1.35 + (i / 109.0) * 2.7
        x = 825 + ((q + 1.35) / 2.7) * 300
        v_hi = 0.9 * (q * q - 1.0) ** 2 + 0.12 * q
        v_lo = 0.48 * (q * q - 1.0) ** 2 + 0.12 * q
        y_hi = 485 - v_hi * 240
        y_lo = 485 - v_lo * 240
        if prev_hi is not None:
            _draw_line(b3, w, h, prev_hi[0], prev_hi[1], x, y_hi, 3.6, prussian)
            _draw_line(b3, w, h, prev_lo[0], prev_lo[1], x, y_lo, 3.2, verdigris)
        prev_hi, prev_lo = (x, y_hi), (x, y_lo)
    p3_bytes = _encode_png(w, h, b3)
    (PLATES_DIR / "essay03.png").write_bytes(p3_bytes)
    hashes["essay03"] = hashlib.sha256(p3_bytes).hexdigest()[:8]

    # Plate 4: essay04.png (Tensegrity, Microcausality & Zero Modes: braced cubic truss + rank matrix + spacelike arms)
    b4 = _make_canvas(w, h, stone)
    _fill_rect(b4, w, h, 36, 36, 582, 594, vellum)
    _fill_rect(b4, w, h, 618, 36, 1164, 594, vellum)
    # Left: 3D isometric cubic truss with 6 verdigris diagonal shear braces
    cube_pts = [
        (160, 210), (360, 210), (360, 410), (160, 410),
        (245, 145), (445, 145), (445, 345), (245, 345),
    ]
    cube_edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7),
    ]
    cube_diags = [(0, 2), (4, 6), (0, 5), (3, 6), (1, 6), (0, 7)]
    for i, j in cube_diags:
        _draw_line(b4, w, h, cube_pts[i][0], cube_pts[i][1], cube_pts[j][0], cube_pts[j][1], 2.8, verdigris, 0.8)
    for i, j in cube_edges:
        _draw_line(b4, w, h, cube_pts[i][0], cube_pts[i][1], cube_pts[j][0], cube_pts[j][1], 3.8, prussian, 0.92)
    for cx_p, cy_p in cube_pts:
        _draw_disc(b4, w, h, cx_p, cy_p, 8.5, ink)
    # Right: su(4) 6+9 Cartan decomposition lattice & spacelike lightcone arms [A_A, A_B] = 0
    _draw_line(b4, w, h, 890, 110, 890, 520, 2.0, rule, 0.9)
    _draw_line(b4, w, h, 720, 145, 1060, 485, 2.2, minium, 0.45)
    _draw_line(b4, w, h, 1060, 145, 720, 485, 2.2, minium, 0.45)
    _draw_ring(b4, w, h, 755, 315, 58.0, 3.6, prussian, 0.9)
    _draw_ring(b4, w, h, 1025, 315, 58.0, 3.6, verdigris, 0.9)
    for k in range(3):
        ang = k * (2.0 * math.pi / 3.0)
        _draw_disc(b4, w, h, 755 + 58 * math.cos(ang), 315 + 58 * math.sin(ang), 7.5, prussian)
        _draw_disc(b4, w, h, 1025 + 58 * math.cos(ang), 315 + 58 * math.sin(ang), 7.5, verdigris)
    for r_i in range(3):
        for c_i in range(3):
            gx, gy = 855 + c_i * 35, 280 + r_i * 35
            _draw_disc(b4, w, h, gx, gy, 5.5, sienna, 0.85)
    _draw_line(b4, w, h, 600, 54, 600, 576, 3.0, ink, 0.85)
    p4_bytes = _encode_png(w, h, b4)
    (PLATES_DIR / "essay04.png").write_bytes(p4_bytes)
    hashes["essay04"] = hashlib.sha256(p4_bytes).hexdigest()[:8]

    # Plate 5: essay05.png (Islands, Blinders & Conditional Survival: QES Page tent vs Hawking rise + Doob barrier chain)
    b5 = _make_canvas(w, h, stone)
    _fill_rect(b5, w, h, 36, 36, 1164, 594, vellum)
    # Left-Center: Page curve axes + Hawking rising line + QES unitary tent crossing at midpoint
    ax_x0, ax_y0, ax_w, ax_h = 95, 505, 520, 360
    _draw_line(b5, w, h, ax_x0, ax_y0, ax_x0 + ax_w, ax_y0, 2.8, ink)
    _draw_line(b5, w, h, ax_x0, ax_y0, ax_x0, ax_y0 - ax_h, 2.8, ink)
    # Hawking coarse-grained / blinder line (minium)
    _draw_line(b5, w, h, ax_x0, ax_y0, ax_x0 + ax_w, ax_y0 - ax_h + 20, 3.6, minium, 0.82)
    # Island saddle descending line (verdigris faint)
    _draw_line(b5, w, h, ax_x0, ax_y0 - ax_h + 20, ax_x0 + ax_w, ax_y0, 2.4, verdigris, 0.45)
    # QES unitary tent (prussian bold)
    mid_x, mid_y = ax_x0 + ax_w * 0.5, ax_y0 - (ax_h - 20) * 0.5
    _draw_line(b5, w, h, ax_x0, ax_y0, mid_x, mid_y, 5.0, prussian)
    _draw_line(b5, w, h, mid_x, mid_y, ax_x0 + ax_w, ax_y0, 5.0, prussian)
    _draw_disc(b5, w, h, mid_x, mid_y, 11.0, sienna)
    _draw_disc(b5, w, h, ax_x0 + ax_w, ax_y0, 10.0, verdigris)
    # Right: 6-step absorbing barrier chain + Doob h-conditioned surviving trajectory
    for b_idx in range(6):
        bx = 700 + b_idx * 72
        _draw_line(b5, w, h, bx, 150, bx, 480, 2.6, rule, 0.95)
        # Absorbing sink node below
        _draw_disc(b5, w, h, bx, 495, 7.5, minium, 0.8)
        if b_idx < 5:
            y_cur = 340 - b_idx * 28
            y_nxt = 340 - (b_idx + 1) * 28
            _draw_line(b5, w, h, bx, y_cur, bx + 72, y_nxt, 4.4, verdigris)
            _draw_line(b5, w, h, bx, y_cur, bx + 26, 495, 2.0, minium, 0.55)
        _draw_disc(b5, w, h, bx, 340 - b_idx * 28, 9.0, prussian)
    p5_bytes = _encode_png(w, h, b5)
    (PLATES_DIR / "essay05.png").write_bytes(p5_bytes)
    hashes["essay05"] = hashlib.sha256(p5_bytes).hexdigest()[:8]

    # Plate 6: essay06.png (One Timeless Operator, Four Regimes & Zero-Sorry Proof: 16-tick WdW clock + bilateral echo + turnstile)
    b6 = _make_canvas(w, h, stone)
    _fill_rect(b6, w, h, 36, 36, 1164, 594, vellum)
    # Left: 16-state Page-Wootters timeless clock ring coupled to central 4-state system diamond
    wcx, wcy, wr = 265.0, 315.0, 155.0
    _draw_ring(b6, w, h, wcx, wcy, wr, 3.2, prussian, 0.85)
    _draw_ring(b6, w, h, wcx, wcy, 68.0, 2.4, verdigris, 0.75)
    for k in range(16):
        ang = -0.5 * math.pi + k * (math.pi / 8.0)
        tx, ty = wcx + wr * math.cos(ang), wcy + wr * math.sin(ang)
        _draw_disc(b6, w, h, tx, ty, 7.5 if k % 4 else 10.5, prussian if k % 2 == 0 else sienna)
        if k % 4 == 0:
            ix, iy = wcx + 68.0 * math.cos(ang), wcy + 68.0 * math.sin(ang)
            _draw_line(b6, w, h, ix, iy, tx, ty, 2.4, verdigris, 0.75)
            _draw_disc(b6, w, h, ix, iy, 8.5, ink)
    # Center: Bilateral X_A (x) X_B spin-echo pulse rails
    for ry in (235, 395):
        _draw_line(b6, w, h, 495, ry, 795, ry, 3.2, prussian)
    for px_i in (555, 625, 695, 765):
        _draw_line(b6, w, h, px_i, 195, px_i, 435, 3.8, sienna, 0.9)
        _draw_disc(b6, w, h, px_i, 235, 8.5, verdigris)
        _draw_disc(b6, w, h, px_i, 395, 8.5, verdigris)
    # Right: 4-Wall exclusion frame + formal turnstile geometry (⊢)
    _fill_rect(b6, w, h, 865, 135, 1115, 495, stone, 0.85)
    _draw_line(b6, w, h, 865, 135, 1115, 135, 3.0, minium)
    _draw_line(b6, w, h, 865, 495, 1115, 495, 3.0, minium)
    _draw_line(b6, w, h, 865, 135, 865, 495, 3.0, minium)
    _draw_line(b6, w, h, 1115, 135, 1115, 495, 3.0, minium)
    # Crisp turnstile symbol (geometric vertical + horizontal bar, not letters) + unitary survival disc
    _draw_line(b6, w, h, 945, 235, 945, 395, 6.0, ink)
    _draw_line(b6, w, h, 945, 315, 1035, 315, 6.0, ink)
    _draw_disc(b6, w, h, 1055, 315, 16.0, verdigris)
    _draw_ring(b6, w, h, 1055, 315, 26.0, 3.0, prussian)
    p6_bytes = _encode_png(w, h, b6)
    (PLATES_DIR / "essay06.png").write_bytes(p6_bytes)
    hashes["essay06"] = hashlib.sha256(p6_bytes).hexdigest()[:8]

    # Plate 7: essay07.png (Parallel Horizon & Quantum Island: 1.547σ -> 2.211σ ceiling + D=75µm island + 2.04K valley + 90° '+' null)
    b7 = _make_canvas(w, h, stone)
    _fill_rect(b7, w, h, 36, 36, 1164, 594, vellum)
    # Left panel: Parallel horizon expansion curve from 51.2 µm to 73.14 µm ceiling + green D = 75 µm island above 28.3 µm Casimir wall
    lx0, ly0, lw, lh = 95, 515, 455, 390
    # Quantum island corridor above 73.14 µm ceiling (y = 200..125)
    _fill_rect(b7, w, h, lx0, 125, lx0 + lw, 205, (215, 236, 224), 0.72)
    _draw_line(b7, w, h, lx0, ly0, lx0 + lw, ly0, 2.8, ink)
    _draw_line(b7, w, h, lx0, ly0, lx0, 125, 2.8, ink)
    # Casimir + 2R floor line (y = 415)
    _draw_line(b7, w, h, lx0, 415, lx0 + lw, 415, 3.0, sienna, 0.9)
    # 73.14 µm asymptotic parallel ceiling line (y = 205)
    _draw_line(b7, w, h, lx0, 205, lx0 + lw, 205, 3.2, minium, 0.92)
    # Monotone parallel horizon curve rising from 51.18 µm (y = 300) toward 73.14 µm (y = 205)
    prev_hx, prev_hy = float(lx0), 300.0
    for step_i in range(1, 33):
        u = step_i / 32.0
        hx = lx0 + u * lw
        frac = (u * u) / (0.14 + u * u)
        hy = 300.0 - 92.0 * frac
        _draw_line(b7, w, h, prev_hx, prev_hy, hx, hy, 4.6, minium)
        prev_hx, prev_hy = hx, hy
    # D = 60 µm naive trap point (minium warning ring) vs D = 75 µm quantum island benchmark disc (verdigris + prussian)
    _draw_disc(b7, w, h, lx0 + 0.62 * lw, 262.0, 9.0, minium)
    _draw_disc(b7, w, h, lx0 + 0.72 * lw, 168.0, 13.5, verdigris)
    _draw_ring(b7, w, h, lx0 + 0.72 * lw, 168.0, 22.0, 3.0, prussian)
    # Center divider
    _draw_line(b7, w, h, 600, 54, 600, 576, 3.0, ink, 0.85)
    # Right-top: 2.04 K isobaric cryogenic valley curve (T^-1/2 gas + T^6 photon)
    rx0, ry0, rw = 665, 295, 435
    _draw_line(b7, w, h, rx0, ry0, rx0 + rw, ry0, 2.4, rule)
    pv_x, pv_y = float(rx0), 175.0
    for k_i in range(1, 33):
        u = k_i / 32.0
        tk = 0.7 + 2.5 * u
        val = 0.55 * (tk ** -0.5) + 0.012 * (tk ** 3.8)
        vx = rx0 + u * rw
        vy = ry0 - min(165.0, max(22.0, val * 155.0))
        _draw_line(b7, w, h, pv_x, pv_y, vx, vy, 4.0, prussian)
        pv_x, pv_y = vx, vy
    # Valley minimum marker around T* = 2.04 K (u ~ 0.54)
    _draw_disc(b7, w, h, rx0 + 0.54 * rw, 228.0, 10.5, sienna)
    # Right-bottom: Midpoint-centred '+' 90° orthogonal null cross geometry
    ncx, ncy, arm = 882.0, 435.0, 82.0
    _draw_ring(b7, w, h, ncx, ncy, arm, 2.4, rule, 0.9)
    _draw_line(b7, w, h, ncx - arm, ncy, ncx + arm, ncy, 4.8, prussian)
    _draw_line(b7, w, h, ncx, ncy - arm, ncx, ncy + arm, 4.8, verdigris)
    for dx_p, dy_p, col_p in ((-arm, 0.0, prussian), (arm, 0.0, prussian), (0.0, -arm, verdigris), (0.0, arm, verdigris)):
        _draw_disc(b7, w, h, ncx + dx_p, ncy + dy_p, 8.5, col_p)
    _draw_disc(b7, w, h, ncx, ncy, 7.5, sienna)
    p7_bytes = _encode_png(w, h, b7)
    (PLATES_DIR / "essay07.png").write_bytes(p7_bytes)
    hashes["essay07"] = hashlib.sha256(p7_bytes).hexdigest()[:8]

    # Plate 8: essay08.png (Schur Identifiability: Nuisance tangent projection + 3-point Kiefer-Wolfowitz pins + sloppy spectrum)
    b8 = _make_canvas(w, h, stone)
    _fill_rect(b8, w, h, 36, 36, 1164, 594, vellum)
    # Left panel: Nuisance plane parallelogram + raw deficit vector projecting orthogonally onto P_perp residual
    poly_pts = [(88, 395), (355, 345), (435, 455), (168, 505)]
    for idx_p in range(4):
        ax0, ay0 = poly_pts[idx_p]
        ax1, ay1 = poly_pts[(idx_p + 1) % 4]
        _draw_line(b8, w, h, ax0, ay0, ax1, ay1, 3.0, rule, 0.95)
    # Fill nuisance plane softly with hatching lines
    for hu in range(1, 7):
        fu = hu / 7.0
        hx0 = 88 + (168 - 88) * fu
        hy0 = 395 + (505 - 395) * fu
        hx1 = 355 + (435 - 355) * fu
        hy1 = 345 + (455 - 345) * fu
        _draw_line(b8, w, h, hx0, hy0, hx1, hy1, 1.4, rule, 0.65)
    # Origin (195, 420), nuisance shadow (345, 392), raw tip (345, 165), orthogonal vector (195, 193)
    ox, oy = 195.0, 420.0
    sx_p, sy_p = 345.0, 392.0
    tx_p, ty_p = 345.0, 165.0
    _draw_line(b8, w, h, ox, oy, sx_p, sy_p, 3.6, sienna, 0.9)
    _draw_line(b8, w, h, ox, oy, tx_p, ty_p, 4.4, prussian, 0.95)
    for d_k in range(1, 16):
        du = d_k / 16.0
        _draw_disc(b8, w, h, sx_p, sy_p + (ty_p - sy_p) * du, 2.2, verdigris, 0.85)
    # Orthogonal Schur residual vector at origin
    _draw_line(b8, w, h, ox, oy, ox, oy - (sy_p - ty_p), 5.0, verdigris, 0.96)
    _draw_disc(b8, w, h, ox, oy, 9.0, ink)
    _draw_disc(b8, w, h, tx_p, ty_p, 9.5, prussian)
    _draw_disc(b8, w, h, ox, oy - (sy_p - ty_p), 10.5, verdigris)
    # Center panel: Kiefer-Wolfowitz directional variance curve d(s) <= 3 touching ceiling at 3 support pins
    cx0, cy0, cw_k = 485, 485, 310
    _draw_line(b8, w, h, cx0, cy0, cx0 + cw_k, cy0, 2.6, ink)
    _draw_line(b8, w, h, cx0, 185, cx0 + cw_k, 185, 3.0, minium, 0.88)
    prev_kx, prev_ky = float(cx0), 185.0
    for ki in range(1, 65):
        u = ki / 64.0
        # Non-positive dip away from u = 0, u = 0.36, u = 1.0 so curve kisses y = 185 at exact 3 Caratheodory nodes
        dip = 42.0 * (u * (u - 0.36) * (1.0 - u)) ** 2 * 18.0
        kx = cx0 + u * cw_k
        ky = 185.0 + min(240.0, dip)
        _draw_line(b8, w, h, prev_kx, prev_ky, kx, ky, 3.8, prussian)
        prev_kx, prev_ky = kx, ky
    for u_pin in (0.0, 0.36, 1.0):
        px_k = cx0 + u_pin * cw_k
        _draw_line(b8, w, h, px_k, cy0, px_k, 185.0, 2.0, sienna, 0.55)
        _draw_disc(b8, w, h, px_k, 185.0, 9.5, minium)
    # Right panel: Stiff-to-sloppy logarithmic Fisher eigenvalue bar cascade
    bars_h = [335, 255, 175, 102, 48]
    bar_cols = [prussian, prussian, verdigris, sienna, minium]
    for bi_idx, (bh, bcol) in enumerate(zip(bars_h, bar_cols)):
        bx0 = 865 + bi_idx * 52
        _fill_rect(b8, w, h, bx0, 485 - bh, bx0 + 34, 485, bcol, 0.88)
    _draw_line(b8, w, h, 850, 485, 1135, 485, 2.8, ink)
    p8_bytes = _encode_png(w, h, b8)
    (PLATES_DIR / "essay08.png").write_bytes(p8_bytes)
    hashes["essay08"] = hashlib.sha256(p8_bytes).hexdigest()[:8]

    # Plate 9: essay09.png (Multipartite Witnesses & Active Clocks: N=3 prism + M^2 vs M^(20/3) fan + proper-time wave ring)
    b9 = _make_canvas(w, h, stone)
    _fill_rect(b9, w, h, 36, 36, 1164, 594, vellum)
    # Left panel: Isometric N = 3 equilateral-triangle interferometer prism (3 parallel vertical arms)
    tri_top = [(235, 155), (125, 235), (345, 235)]
    tri_bot = [(235, 425), (125, 505), (345, 505)]
    for ti in range(3):
        tj = (ti + 1) % 3
        _draw_line(b9, w, h, tri_top[ti][0], tri_top[ti][1], tri_top[tj][0], tri_top[tj][1], 3.2, verdigris, 0.85)
        _draw_line(b9, w, h, tri_bot[ti][0], tri_bot[ti][1], tri_bot[tj][0], tri_bot[tj][1], 3.2, verdigris, 0.85)
        _draw_line(b9, w, h, tri_top[ti][0], tri_top[ti][1], tri_bot[ti][0], tri_bot[ti][1], 4.4, prussian, 0.95)
        _draw_disc(b9, w, h, tri_top[ti][0], tri_top[ti][1], 10.5, prussian)
        _draw_disc(b9, w, h, tri_bot[ti][0], tri_bot[ti][1], 10.5, minium)
    # Center panel: Log-log scaling tomography fan (shallow passive slope vs steep M^(20/3) slope + composition step)
    fx0, fy0, fw_s = 455, 495, 295
    _draw_line(b9, w, h, fx0, fy0, fx0 + fw_s, fy0, 2.8, ink)
    _draw_line(b9, w, h, fx0, fy0, fx0, 135, 2.8, ink)
    # Shallow passive Newtonian slope (prussian) vs steep Aziz-Howl slope (minium) + Yb composition jump (sienna)
    _draw_line(b9, w, h, fx0 + 20, fy0 - 55, fx0 + fw_s - 15, fy0 - 165, 4.4, prussian)
    _draw_line(b9, w, h, fx0 + 20, fy0 - 25, fx0 + fw_s - 45, 150, 4.4, minium)
    _draw_line(b9, w, h, fx0 + 175, fy0 - 110, fx0 + 175, 215, 3.2, sienna, 0.9)
    _draw_disc(b9, w, h, fx0 + 175, 215, 9.5, sienna)
    _draw_disc(b9, w, h, fx0 + 175, fy0 - 110, 9.5, prussian)
    # Right panel: Active optical clock concentric proper-time phase-modulation ring
    acx, acy = 975.0, 315.0
    _draw_ring(b9, w, h, acx, acy, 142.0, 3.0, prussian, 0.85)
    _draw_ring(b9, w, h, acx, acy, 96.0, 2.4, verdigris, 0.75)
    prev_wx, prev_wy = None, None
    for wi in range(121):
        ang = (wi / 120.0) * 2.0 * math.pi
        rad = 119.0 + 14.0 * math.sin(8.0 * ang)
        wx, wy = acx + rad * math.cos(ang), acy + rad * math.sin(ang)
        if prev_wx is not None:
            _draw_line(b9, w, h, prev_wx, prev_wy, wx, wy, 2.8, minium, 0.9)
        prev_wx, prev_wy = wx, wy
    _draw_line(b9, w, h, acx, acy, acx + 68, acy - 58, 4.5, ink)
    _draw_disc(b9, w, h, acx, acy, 10.0, sienna)
    p9_bytes = _encode_png(w, h, b9)
    (PLATES_DIR / "essay09.png").write_bytes(p9_bytes)
    hashes["essay09"] = hashlib.sha256(p9_bytes).hexdigest()[:8]

    # Plate 10: essay10.png (Four-Gate Operator Sieve: (sigma, l_b) exclusion quadrant + sign-split potential curves + 4 gates / 2 survivors)
    b10 = _make_canvas(w, h, stone)
    _fill_rect(b10, w, h, 36, 36, 1164, 594, vellum)
    # Left panel: 2D (sigma, l_b) exclusion contour quadrant (x = 86..536, y = 96..524; 10.2 px/um)
    qx0, qy0, qscale = 86.0, 524.0, 10.2
    _fill_rect(b10, w, h, int(qx0), 96, 536, int(qy0), (242, 219, 214), 0.72)
    signed_pts = [(0.0, 27.22), (10.0, 25.47), (18.0, 23.34), (24.0, 20.01), (28.0, 16.22), (32.0, 7.83), (33.01, 0.0)]
    unsigned_pts = [(0.0, 38.47), (18.0, 36.24), (32.0, 28.69), (40.4, 0.0)]

    def _interp_contour(pts: list[tuple[float, float]], sig_u: float) -> float:
        if sig_u <= pts[0][0]:
            return pts[0][1]
        if sig_u >= pts[-1][0]:
            return 0.0
        for idx_c in range(len(pts) - 1):
            x_a, y_a = pts[idx_c]
            x_b, y_b = pts[idx_c + 1]
            if x_a <= sig_u <= x_b:
                t_c = (sig_u - x_a) / max(x_b - x_a, 1e-9)
                return y_a + t_c * (y_b - y_a)
        return 0.0

    # Fill unsigned crescent (warm sienna wash) and sub-27.22 um allowed core (verdigris wash)
    for px_s in range(int(qx0) + 1, 502, 2):
        sig_val = (px_s - qx0) / qscale
        if sig_val < 40.4:
            lb_u = _interp_contour(unsigned_pts, sig_val)
            py_u = int(qy0 - lb_u * qscale)
            _fill_rect(b10, w, h, px_s, py_u, px_s + 2, int(qy0), (244, 233, 215), 0.92)
        if sig_val < 33.01:
            lb_s = _interp_contour(signed_pts, sig_val)
            py_s = int(qy0 - lb_s * qscale)
            _fill_rect(b10, w, h, px_s, py_s, px_s + 2, int(qy0), (212, 236, 224), 0.96)

    # Sienna dashed unsigned 38.47 um arc
    for idx_u in range(len(unsigned_pts) - 1):
        ux0, uy0 = unsigned_pts[idx_u]
        ux1, uy1 = unsigned_pts[idx_u + 1]
        for seg_i in range(0, 10, 2):
            ta = seg_i / 10.0
            tb = (seg_i + 1.15) / 10.0
            _draw_line(
                b10, w, h,
                qx0 + (ux0 + ta * (ux1 - ux0)) * qscale,
                qy0 - (uy0 + ta * (uy1 - uy0)) * qscale,
                qx0 + (ux0 + min(1.0, tb) * (ux1 - ux0)) * qscale,
                qy0 - (uy0 + min(1.0, tb) * (uy1 - uy0)) * qscale,
                3.4, sienna, 0.92,
            )
    # Solid minium signed 27.22..33.01 um exclusion boundary
    for idx_s in range(len(signed_pts) - 1):
        sx0, sy0 = signed_pts[idx_s]
        sx1, sy1 = signed_pts[idx_s + 1]
        _draw_line(
            b10, w, h,
            qx0 + sx0 * qscale, qy0 - sy0 * qscale,
            qx0 + sx1 * qscale, qy0 - sy1 * qscale,
            4.8, minium,
        )
    # Axes + active benchmark disc at (18, 18) um
    _draw_line(b10, w, h, qx0, qy0, 538.0, qy0, 3.0, ink)
    _draw_line(b10, w, h, qx0, qy0, qx0, 94.0, 3.0, ink)
    bm_x, bm_y = qx0 + 18.0 * qscale, qy0 - 18.0 * qscale
    _draw_line(b10, w, h, qx0, bm_y, bm_x, bm_y, 1.8, verdigris, 0.65)
    _draw_line(b10, w, h, bm_x, qy0, bm_x, bm_y, 1.8, verdigris, 0.65)
    _draw_disc(b10, w, h, bm_x, bm_y, 12.5, verdigris)
    _draw_ring(b10, w, h, bm_x, bm_y, 21.0, 3.2, prussian)

    # Center divider
    _draw_line(b10, w, h, 578.0, 56.0, 578.0, 574.0, 3.0, ink, 0.85)

    # Right-left subplot: Sign-split potential ratio curves across r (+2/3 (l_AdS/r)^2 in prussian vs -exp(-r/l_b) in minium)
    cx0, cy_zero, cw_r = 618.0, 315.0, 326.0
    _draw_line(b10, w, h, cx0, 112.0, cx0, 518.0, 2.8, ink)
    _draw_line(b10, w, h, cx0, cy_zero, cx0 + cw_r, cy_zero, 2.8, ink, 0.9)
    prev_px, prev_py_pos, prev_py_neg = None, None, None
    for ri in range(49):
        u_r = ri / 48.0
        r_um = 44.0 + u_r * 76.0
        px_r = cx0 + u_r * cw_r
        v_pos = (2.0 / 3.0) * ((30.0 / r_um) ** 2)
        v_neg = -math.exp(-r_um / 30.0)
        py_pos = cy_zero - min(192.0, v_pos * 560.0)
        py_neg = cy_zero - max(-192.0, v_neg * 560.0)
        if prev_px is not None:
            _draw_line(b10, w, h, prev_px, prev_py_pos, px_r, py_pos, 4.6, prussian)
            _draw_line(b10, w, h, prev_px, prev_py_neg, px_r, py_neg, 4.6, minium)
        prev_px, prev_py_pos, prev_py_neg = px_r, py_pos, py_neg
    # Datum markers at r = 52 um (u = 8 / 76)
    u52 = (52.0 - 44.0) / 76.0
    x52 = cx0 + u52 * cw_r
    y52_pos = cy_zero - (2.0 / 3.0) * ((30.0 / 52.0) ** 2) * 560.0
    y52_neg = cy_zero + math.exp(-52.0 / 30.0) * 560.0
    _draw_line(b10, w, h, x52, y52_pos, x52, y52_neg, 2.0, sienna, 0.7)
    _draw_disc(b10, w, h, x52, y52_pos, 9.0, prussian)
    _draw_disc(b10, w, h, x52, y52_neg, 9.0, minium)

    # Far-right 4 vertical gate columns + 6 candidate rows with 2 verdigris survivor discs
    _fill_rect(b10, w, h, 968, 102, 1148, 528, stone, 0.88)
    gate_xs = (992.0, 1034.0, 1076.0, 1118.0)
    row_ys = (142.0, 211.0, 280.0, 349.0, 418.0, 487.0)
    gate_matrix = (
        (False, True, False, False),
        (True, False, True, True),
        (True, True, False, False),
        (True, True, True, False),
        (True, True, True, True),
        (True, True, True, True),
    )
    for gx in gate_xs:
        _draw_line(b10, w, h, gx, 118.0, gx, 512.0, 2.4, rule, 0.95)
    for r_idx, ry_m in enumerate(row_ys):
        is_survivor = r_idx >= 4
        _draw_line(b10, w, h, 980.0, ry_m, 1130.0, ry_m, 1.8, verdigris if is_survivor else rule, 0.65)
        for g_idx, gx in enumerate(gate_xs):
            passed = gate_matrix[r_idx][g_idx]
            if is_survivor and g_idx == 3:
                _draw_disc(b10, w, h, gx, ry_m, 11.5, verdigris)
                _draw_ring(b10, w, h, gx, ry_m, 17.5, 2.8, prussian)
            else:
                _draw_disc(b10, w, h, gx, ry_m, 6.8, verdigris if passed else minium, 0.92)
    p10_bytes = _encode_png(w, h, b10)
    (PLATES_DIR / "essay10.png").write_bytes(p10_bytes)
    hashes["essay10"] = hashlib.sha256(p10_bytes).hexdigest()[:8]

    # Plate 11: essay11.png (Seven-Gate Crown Sieve: deep navy/gold/cyan entire UV erf(r/2l_*) + Spin(10) 16-state chiral wheel + null-horizon cone & 8x7 crown matrix)
    # Redrawn 2026-11-29 on the same paper ground as essay01-10 (it was the one dark panel among the cream diagrams),
    # and with colors that stay apart for red-green color-blind readers: Okabe-Ito blue / bluish green / vermillion /
    # orange, with a failed gate also drawn as a smaller dot so color is never the only cue. The names keep their
    # old meaning in the code that follows; only the values changed.
    navy_outer = stone
    navy_bg = vellum
    navy_card = (252, 251, 247)
    navy_rule = (150, 160, 176)
    gold = (168, 116, 8)
    gold_hi = (196, 134, 0)
    cyan = (0, 114, 178)
    emerald = (0, 128, 96)
    crimson = (213, 94, 0)
    amber = (204, 140, 20)
    ivory_line = (62, 72, 92)

    b11 = _make_canvas(w, h, navy_outer)
    _fill_rect(b11, w, h, 28, 28, 1172, 602, navy_bg)
    # Three framed triptych cards
    _fill_rect(b11, w, h, 48, 52, 412, 578, navy_card)
    _fill_rect(b11, w, h, 430, 52, 770, 578, navy_card)
    _fill_rect(b11, w, h, 788, 52, 1152, 578, navy_card)
    _draw_line(b11, w, h, 48, 52, 1152, 52, 2.2, gold, 0.55)
    _draw_line(b11, w, h, 48, 578, 1152, 578, 2.2, navy_rule, 0.85)

    # Left panel: Short-range radial potential sieve V(r)/V_N(r) (erf(r/2l_*) vs Stelle ghost Yukawa vs 88.11 um fat graviton)
    lx0, ly_bot, lw_p, lh_p = 80.0, 514.0, 304.0, 372.0
    ly_top = ly_bot - lh_p
    # Asymptote V/V_N = 1 and vertical reference walls (32.98 um, 75.0 um, 88.11 um)
    _draw_line(b11, w, h, lx0, ly_top, lx0 + lw_p, ly_top, 1.8, navy_rule, 0.9)
    for r_ref, r_col in ((32.98, cyan), (75.0, emerald), (88.11, amber)):
        rx_m = lx0 + (r_ref / 110.0) * lw_p
        for seg_y in range(int(ly_top), int(ly_bot), 14):
            _draw_line(b11, w, h, rx_m, float(seg_y), rx_m, float(min(int(ly_bot), seg_y + 7)), 2.0, r_col, 0.62)
    _draw_line(b11, w, h, lx0, ly_bot, lx0 + lw_p, ly_bot, 2.8, ivory_line, 0.92)
    _draw_line(b11, w, h, lx0, ly_bot, lx0, ly_top - 16.0, 2.8, ivory_line, 0.92)

    prev_ent, prev_st, prev_fat = None, None, None
    for idx_r in range(65):
        u_r = idx_r / 64.0
        r_um = 1.5 + u_r * 108.5
        px_r = lx0 + (r_um / 110.0) * lw_p
        py_ent = ly_bot - math.erf(r_um / 36.0) * lh_p
        py_st = ly_bot - (1.0 - math.exp(-r_um / 18.0)) * lh_p
        py_fat = ly_bot - math.erf(r_um / (2.0 * 88.11)) * lh_p
        if prev_ent is not None:
            if idx_r % 2 == 1:
                _draw_line(b11, w, h, prev_fat[0], prev_fat[1], px_r, py_fat, 3.0, amber, 0.88)
                _draw_line(b11, w, h, prev_st[0], prev_st[1], px_r, py_st, 3.2, crimson, 0.88)
            _draw_line(b11, w, h, prev_ent[0], prev_ent[1], px_r, py_ent, 4.8, gold)
        prev_ent = (px_r, py_ent)
        prev_st = (px_r, py_st)
        prev_fat = (px_r, py_fat)

    for r_bm, d_col in ((18.0, cyan), (52.0, emerald), (75.0, gold_hi)):
        bx_m = lx0 + (r_bm / 110.0) * lw_p
        by_m = ly_bot - math.erf(r_bm / 36.0) * lh_p
        _draw_disc(b11, w, h, bx_m, by_m, 8.0, d_col)
        _draw_ring(b11, w, h, bx_m, by_m, 13.0, 2.4, ivory_line, 0.85)

    # Center panel: Spin(10) 16-state chiral wheel & Fermat cube-sum triad
    wcx, wcy, wr_outer, wr_inner = 600.0, 315.0, 142.0, 88.0
    _draw_ring(b11, w, h, wcx, wcy, wr_outer + 18.0, 1.8, navy_rule, 0.75)
    _draw_ring(b11, w, h, wcx, wcy, wr_outer, 3.4, gold, 0.92)
    _draw_ring(b11, w, h, wcx, wcy, wr_inner, 2.4, cyan, 0.78)
    wheel_pts: list[tuple[float, float]] = []
    for k_w in range(16):
        ang_w = -0.5 * math.pi + k_w * (2.0 * math.pi / 16.0)
        wheel_pts.append((wcx + wr_outer * math.cos(ang_w), wcy + wr_outer * math.sin(ang_w)))
    # Chiral anomaly-cancellation star chords + Fermat cube triad
    for k_w in range(16):
        opp = (k_w + 5) % 16
        _draw_line(b11, w, h, wheel_pts[k_w][0], wheel_pts[k_w][1], wheel_pts[opp][0], wheel_pts[opp][1], 1.5, navy_rule, 0.65)
    tri_idx = (0, 5, 11)
    for ti_a in range(3):
        p_a = wheel_pts[tri_idx[ti_a]]
        p_b = wheel_pts[tri_idx[(ti_a + 1) % 3]]
        _draw_line(b11, w, h, p_a[0], p_a[1], p_b[0], p_b[1], 3.2, gold_hi, 0.9)
    # 16 Weyl state discs: k=0 (nu_R singlet crown), 1..6 (Q_L cyan), 7..9 (u^c gold), 10..12 (d^c emerald), 13..14 (L_L ivory), 15 (e^c crimson)
    for k_w, (wx, wy) in enumerate(wheel_pts):
        if k_w == 0:
            _draw_disc(b11, w, h, wx, wy, 11.5, gold_hi)
            _draw_ring(b11, w, h, wx, wy, 17.5, 2.8, cyan)
        elif k_w <= 6:
            _draw_disc(b11, w, h, wx, wy, 8.2, cyan)
        elif k_w <= 9:
            _draw_disc(b11, w, h, wx, wy, 8.2, gold)
        elif k_w <= 12:
            _draw_disc(b11, w, h, wx, wy, 8.2, emerald)
        elif k_w <= 14:
            _draw_disc(b11, w, h, wx, wy, 8.2, ivory_line)
        else:
            _draw_disc(b11, w, h, wx, wy, 8.8, crimson)
    _draw_disc(b11, w, h, wcx, wcy, 15.0, gold)
    _draw_ring(b11, w, h, wcx, wcy, 24.0, 2.6, ivory_line, 0.9)

    # Right panel top: Null-horizon causal Killing cone (Gate G6)
    hcx, hcy = 970.0, 176.0
    _draw_ring(b11, w, h, hcx, hcy, 86.0, 2.2, amber, 0.48)
    _draw_line(b11, w, h, hcx - 92.0, hcy - 78.0, hcx + 92.0, hcy + 78.0, 3.6, cyan, 0.95)
    _draw_line(b11, w, h, hcx - 92.0, hcy + 78.0, hcx + 92.0, hcy - 78.0, 3.6, cyan, 0.95)
    _draw_line(b11, w, h, hcx - 92.0, hcy - 78.0, hcx + 92.0, hcy - 78.0, 2.0, gold, 0.72)
    _draw_line(b11, w, h, hcx - 92.0, hcy + 78.0, hcx + 92.0, hcy + 78.0, 2.0, gold, 0.72)
    _draw_ring(b11, w, h, hcx, hcy, 34.0, 2.8, emerald, 0.92)
    _draw_disc(b11, w, h, hcx, hcy, 9.5, gold_hi)

    # Right panel bottom: Exact 8-Candidate x 7-Gate (G1..G7) Crown Matrix matching SevenGateCrown.lean
    crown_matrix = (
        (True, False, True, False, False, False, False),
        (True, False, False, True, False, True, False),
        (True, False, False, False, False, False, False),
        (False, True, True, True, True, False, True),
        (True, True, True, True, False, True, False),
        (False, True, True, True, False, False, False),
        (True, True, True, True, True, True, False),
        (True, True, True, True, True, True, True),
    )
    gx11 = [832.0 + g_i * 46.0 for g_i in range(7)]
    ry11 = [302.0 + r_i * 34.0 for r_i in range(8)]
    for gx_c in gx11:
        _draw_line(b11, w, h, gx_c, 286.0, gx_c, 554.0, 1.8, navy_rule, 0.85)
    for r_i, ry_c in enumerate(ry11):
        is_crown = r_i == 7
        is_eft = r_i == 6
        row_col = gold_hi if is_crown else (cyan if is_eft else navy_rule)
        _draw_line(b11, w, h, 816.0, ry_c, 1124.0, ry_c, 2.2 if is_crown else 1.4, row_col, 0.85 if is_crown else 0.55)
        for g_i, gx_c in enumerate(gx11):
            ok_g = crown_matrix[r_i][g_i]
            if is_crown:
                _draw_disc(b11, w, h, gx_c, ry_c, 9.2 if g_i == 6 else 7.4, gold_hi if g_i == 6 else gold)
                if g_i == 6:
                    _draw_ring(b11, w, h, gx_c, ry_c, 14.5, 2.6, cyan)
            else:
                _draw_disc(b11, w, h, gx_c, ry_c, 5.8 if ok_g else 4.0, cyan if ok_g else crimson, 0.95)

    p11_bytes = _encode_png(w, h, b11)
    (PLATES_DIR / "essay11.png").write_bytes(p11_bytes)
    hashes["essay11"] = hashlib.sha256(p11_bytes).hexdigest()[:8]

    # Plate 12: essay12.png (Cycle Affinity & Irreversible Gates: 3-state iso-P_o cycle ring vs 4-state burst peak f(t), zero text)
    b12 = _make_canvas(w, h, stone)
    _fill_rect(b12, w, h, 36, 36, 582, 594, vellum)
    _fill_rect(b12, w, h, 618, 36, 1164, 594, vellum)
    _draw_line(b12, w, h, 600, 54, 600, 576, 3.0, ink, 0.85)
    # Left panel: 3-state cyclic network C1 - C2 - O with outer driven flux ring and invariant P_o = 0.40 band
    rcx, rcy = 309.0, 290.0
    _draw_ring(b12, w, h, rcx, rcy, 152.0, 3.4, prussian, 0.88)
    _draw_ring(b12, w, h, rcx, rcy, 118.0, 2.0, minium, 0.55)
    tri_nodes = [
        (rcx, rcy - 138.0, prussian),
        (rcx - 122.0, rcy + 78.0, sienna),
        (rcx + 122.0, rcy + 78.0, verdigris),
    ]
    for i12 in range(3):
        na, nb = tri_nodes[i12], tri_nodes[(i12 + 1) % 3]
        _draw_line(b12, w, h, na[0], na[1], nb[0], nb[1], 3.2, ink, 0.78)
    for nx12, ny12, ncol12 in tri_nodes:
        _draw_disc(b12, w, h, nx12, ny12, 24.0, vellum)
        _draw_ring(b12, w, h, nx12, ny12, 24.0, 4.2, ncol12)
        _draw_disc(b12, w, h, nx12, ny12, 9.5, ncol12)
    # Flat iso-P_o = 0.40 horizon bar at bottom of left panel
    _draw_line(b12, w, h, 96.0, 520.0, 522.0, 520.0, 4.0, verdigris, 0.92)
    for dot_i in range(6):
        _draw_disc(b12, w, h, 116.0 + dot_i * 76.0, 520.0, 6.5, prussian)
    # Right panel: 4-state exit-time PDF f_eq(t) monotone decay vs f_drv(t) peaked curve (t_peak = 94 ms)
    rx0, ry_bot, rw12, rh12 = 668.0, 526.0, 444.0, 380.0
    _draw_line(b12, w, h, rx0, ry_bot, rx0 + rw12, ry_bot, 2.8, ink, 0.9)
    _draw_line(b12, w, h, rx0, ry_bot, rx0, ry_bot - rh12 - 16.0, 2.8, ink, 0.9)
    from folios.essays.e12_cycle_affinity_gates import open_subspace_exit_pdf

    e1_12, e2_12, k12_12, k21_12 = 1.0, 5.0, 8.0, 8.0
    prev_eq12, prev_dr12 = None, None
    for s_i in range(90):
        tv = (s_i / 89.0) * 0.65
        px12 = rx0 + (tv / 0.65) * rw12
        feq = open_subspace_exit_pdf(e1_12, e2_12, k12_12, k21_12, 1.0 / 6.0, 5.0 / 6.0, tv)
        fdr = open_subspace_exit_pdf(e1_12, e2_12, k12_12, k21_12, 1.0, 0.0, tv)
        py_eq12 = ry_bot - min(1.0, feq / 4.6) * rh12
        py_dr12 = ry_bot - min(1.0, fdr / 4.6) * rh12
        if prev_eq12 is not None:
            _draw_line(b12, w, h, prev_eq12[0], prev_eq12[1], px12, py_eq12, 3.2, minium, 0.9)
            _draw_line(b12, w, h, prev_dr12[0], prev_dr12[1], px12, py_dr12, 4.4, verdigris, 0.96)
        prev_eq12 = (px12, py_eq12)
        prev_dr12 = (px12, py_dr12)
    pk_x12 = rx0 + (0.094 / 0.65) * rw12
    pk_y12 = ry_bot - (2.0166 / 4.6) * rh12
    _draw_line(b12, w, h, pk_x12, ry_bot, pk_x12, pk_y12, 2.0, prussian, 0.7)
    _draw_disc(b12, w, h, pk_x12, pk_y12, 9.5, verdigris)
    _draw_ring(b12, w, h, pk_x12, pk_y12, 15.0, 2.6, prussian)
    p12_bytes = _encode_png(w, h, b12)
    (PLATES_DIR / "essay12.png").write_bytes(p12_bytes)
    hashes["essay12"] = hashlib.sha256(p12_bytes).hexdigest()[:8]

    # Plate 13: essay13.png (Embedding, Winding & Steric Sieves: self-intersecting U-channel w=+1/0/-1 chambers vs steric D_eff/D_0(xi), zero text)
    # Drawn on the shared cream paper ground with Okabe-Ito color-blind-safe hues + redundant shape/dash/hatch cues.
    oi_blue = (0, 114, 178)
    oi_green = (0, 128, 96)
    oi_vermillion = (213, 94, 0)
    oi_amber = (204, 140, 20)
    b13 = _make_canvas(w, h, stone)
    _fill_rect(b13, w, h, 36, 36, 582, 594, vellum)
    _fill_rect(b13, w, h, 618, 36, 1164, 594, vellum)
    _draw_line(b13, w, h, 600, 54, 600, 576, 3.0, ink, 0.85)
    # Left panel: w_in = 46 mm self-intersecting U-channel cross-section (scale 8.5 px/mm, x=0 at 139, x=40 at 479; z=0 at 492, z=10 at 407, z=36 at 186)
    ux0, ux40 = 139, 479
    ux_m3, ux43 = 113, 505
    uz0, uz10, uz36 = 492, 407, 186
    # Uninverted floor chamber w = +1 ([0, 40] x [0, 10])
    _fill_rect(b13, w, h, ux0, uz10, ux40, uz0, (212, 238, 228), 0.94)
    # Cancelled overlap corners w = 0 ([-3, 0] and [40, 43] x [0, 10])
    _fill_rect(b13, w, h, ux_m3, uz10, ux0, uz0, (246, 234, 204), 0.94)
    _fill_rect(b13, w, h, ux40, uz10, ux43, uz0, (246, 234, 204), 0.94)
    # Inverted upper side-wall chambers w = -1 ([-3, 0] and [40, 43] x [10, 36]) + diagonal hatch lines for non-color cue
    _fill_rect(b13, w, h, ux_m3, uz36, ux0, uz10, (248, 220, 206), 0.92)
    _fill_rect(b13, w, h, ux40, uz36, ux43, uz10, (248, 220, 206), 0.92)
    for hy in range(uz36 + 14, uz10, 22):
        _draw_line(b13, w, h, float(ux_m3 + 2), float(hy), float(ux0 - 2), float(max(uz36 + 2, hy - 14)), 1.6, oi_vermillion, 0.55)
        _draw_line(b13, w, h, float(ux40 + 2), float(hy), float(ux43 - 2), float(max(uz36 + 2, hy - 14)), 1.6, oi_vermillion, 0.55)
    # Outer nominal envelope [0, 40] x [0, 36]
    _draw_line(b13, w, h, ux0, uz0, ux40, uz0, 3.6, oi_blue)
    _draw_line(b13, w, h, ux0, uz0, ux0, uz36, 3.2, oi_blue, 0.9)
    _draw_line(b13, w, h, ux40, uz0, ux40, uz36, 3.2, oi_blue, 0.9)
    # Crossed inner-wall contour x = -3 and x = 43 with z = 10 floor step
    _draw_line(b13, w, h, ux_m3, uz36, ux0, uz36, 3.4, oi_vermillion)
    _draw_line(b13, w, h, ux40, uz36, ux43, uz36, 3.4, oi_vermillion)
    _draw_line(b13, w, h, ux_m3, uz36, ux_m3, uz10, 3.8, oi_vermillion)
    _draw_line(b13, w, h, ux43, uz36, ux43, uz10, 3.8, oi_vermillion)
    _draw_line(b13, w, h, ux_m3, uz10, ux43, uz10, 3.2, oi_amber, 0.94)
    # Seam self-intersection markers + 4 canonical chamber probes with distinct size/ring treatments
    _draw_ring(b13, w, h, ux0, uz10, 11.5, 2.8, oi_vermillion)
    _draw_ring(b13, w, h, ux40, uz10, 11.5, 2.8, oi_vermillion)
    _draw_disc(b13, w, h, 309.0, 449.5, 10.0, oi_green)
    _draw_ring(b13, w, h, 309.0, 449.5, 14.5, 2.2, ink, 0.85)
    _draw_disc(b13, w, h, 126.0, 449.5, 6.5, oi_amber)
    _draw_ring(b13, w, h, 126.0, 296.5, 8.5, 3.0, oi_vermillion)
    _draw_disc(b13, w, h, 126.0, 296.5, 3.0, oi_vermillion)
    _draw_ring(b13, w, h, 309.0, 296.5, 9.5, 2.6, oi_blue)

    # Right panel: Steric hydrogel sieve D_eff/D_0(xi) across xi in [40, 220] nm with hard throat wall xi = d_p = 65 nm
    rx13, ry13, rw13, rh13 = 668.0, 518.0, 444.0, 376.0
    x_dp13 = rx13 + ((65.0 - 40.0) / 180.0) * rw13
    _fill_rect(b13, w, h, int(rx13), int(ry13 - rh13), int(x_dp13), int(ry13), (248, 224, 212), 0.72)
    for seg_y in range(int(ry13 - rh13), int(ry13), 16):
        _draw_line(b13, w, h, x_dp13, float(seg_y), x_dp13, float(min(int(ry13), seg_y + 9)), 2.8, oi_vermillion, 0.9)
    _draw_line(b13, w, h, rx13, ry13, rx13 + rw13, ry13, 2.8, ink, 0.9)
    _draw_line(b13, w, h, rx13, ry13, rx13, ry13 - rh13 - 14.0, 2.8, ink, 0.9)
    prev_g13 = None
    for s_i in range(91):
        xi_v = 40.0 + (s_i / 90.0) * 180.0
        px13 = rx13 + ((xi_v - 40.0) / 180.0) * rw13
        d_ratio = math.exp(-math.pi * ((32.5 + 3.5) / (xi_v + 7.0)) ** 2)
        py13 = ry13 - d_ratio * rh13
        if prev_g13 is not None:
            if xi_v < 65.0:
                if s_i % 2 == 1:
                    _draw_line(b13, w, h, prev_g13[0], prev_g13[1], px13, py13, 3.6, oi_vermillion, 0.94)
            else:
                _draw_line(b13, w, h, prev_g13[0], prev_g13[1], px13, py13, 4.6, oi_green, 0.96)
        prev_g13 = (px13, py13)
    # Caged benchmark (55 nm: smaller hollow vermillion ring) vs passing benchmarks (120 nm, 200 nm: filled disc + outer ring)
    bx_55 = rx13 + ((55.0 - 40.0) / 180.0) * rw13
    by_55 = ry13 - math.exp(-math.pi * ((32.5 + 3.5) / (55.0 + 7.0)) ** 2) * rh13
    _draw_ring(b13, w, h, bx_55, by_55, 7.5, 2.8, oi_vermillion)
    for xi_bm, col_bm, r_disc, r_ring in ((120.0, oi_amber, 9.0, 14.0), (200.0, oi_green, 10.5, 16.0)):
        bx13 = rx13 + ((xi_bm - 40.0) / 180.0) * rw13
        dr_bm = math.exp(-math.pi * ((32.5 + 3.5) / (xi_bm + 7.0)) ** 2)
        by13 = ry13 - dr_bm * rh13
        _draw_disc(b13, w, h, bx13, by13, r_disc, col_bm)
        _draw_ring(b13, w, h, bx13, by13, r_ring, 2.6, oi_blue)
    p13_bytes = _encode_png(w, h, b13)
    (PLATES_DIR / "essay13.png").write_bytes(p13_bytes)
    hashes["essay13"] = hashlib.sha256(p13_bytes).hexdigest()[:8]

    # Plate 14: essay14.png (Porosity, Bottleneck Throats & Kirchhoff Resistance Sieves: zero text, Okabe-Ito diptych)
    b14 = _make_canvas(w, h, stone)
    _fill_rect(b14, w, h, 36, 36, 582, 594, vellum)
    _fill_rect(b14, w, h, 618, 36, 1164, 594, vellum)
    _draw_line(b14, w, h, 600, 54, 600, 576, 3.0, ink, 0.85)
    # Left panel top: 90%-open parallel bypass channel with smooth continuous streamlines
    _fill_rect(b14, w, h, 78, 92, 540, 260, (220, 236, 246), 0.78)
    _fill_rect(b14, w, h, 78, 236, 540, 260, (212, 238, 228), 0.92)
    _draw_line(b14, w, h, 78, 92, 540, 92, 3.4, oi_blue)
    _draw_line(b14, w, h, 78, 260, 540, 260, 3.4, oi_blue)
    _draw_line(b14, w, h, 78, 236, 540, 236, 2.2, oi_green, 0.9)
    for sy in (122, 156, 190, 220):
        _draw_line(b14, w, h, 96, float(sy), 522, float(sy), 2.8, oi_blue, 0.85)
        _draw_disc(b14, w, h, 522.0, float(sy), 4.5, oi_blue)
    _draw_line(b14, w, h, 96, 248.0, 522, 248.0, 4.2, oi_green, 0.95)
    _draw_disc(b14, w, h, 522.0, 248.0, 6.0, oi_green)
    # Left panel bottom: 90%-open channel choked by a 10% central bottleneck throat (r2 = r1/2)
    _fill_rect(b14, w, h, 78, 344, 286, 512, (230, 238, 234), 0.85)
    _fill_rect(b14, w, h, 332, 344, 540, 512, (230, 238, 234), 0.85)
    # Narrow central throat passage (10% length: x=286..332, half height: y=386..470)
    _fill_rect(b14, w, h, 286, 386, 332, 470, (248, 226, 214), 0.92)
    # Hatched solid constriction blocks
    _fill_rect(b14, w, h, 286, 344, 332, 386, (244, 206, 192), 0.95)
    _fill_rect(b14, w, h, 286, 470, 332, 512, (244, 206, 192), 0.95)
    for hx in range(290, 330, 10):
        _draw_line(b14, w, h, float(hx), 346.0, float(hx + 6), 384.0, 1.6, oi_vermillion, 0.7)
        _draw_line(b14, w, h, float(hx), 472.0, float(hx + 6), 510.0, 1.6, oi_vermillion, 0.7)
    _draw_line(b14, w, h, 78, 344, 540, 344, 3.4, ink, 0.85)
    _draw_line(b14, w, h, 78, 512, 540, 512, 3.4, ink, 0.85)
    _draw_line(b14, w, h, 286, 344, 286, 386, 3.4, oi_vermillion)
    _draw_line(b14, w, h, 332, 344, 332, 386, 3.4, oi_vermillion)
    _draw_line(b14, w, h, 286, 386, 332, 386, 3.8, oi_vermillion)
    _draw_line(b14, w, h, 286, 470, 332, 470, 3.8, oi_vermillion)
    _draw_line(b14, w, h, 286, 470, 286, 512, 3.4, oi_vermillion)
    _draw_line(b14, w, h, 332, 470, 332, 512, 3.4, oi_vermillion)
    # Broken streamlines choking at the throat
    for sy in (372, 428, 484):
        for seg_x in range(96, 276, 24):
            _draw_line(b14, w, h, float(seg_x), float(sy), float(min(278, seg_x + 13)), float(sy), 2.6, oi_amber, 0.85)
    _draw_line(b14, w, h, 286, 428, 332, 428, 3.0, oi_vermillion, 0.95)
    for seg_x in range(344, 518, 28):
        _draw_line(b14, w, h, float(seg_x), 428.0, float(min(522, seg_x + 12)), 428.0, 2.4, oi_vermillion, 0.75)
    _draw_ring(b14, w, h, 309.0, 428.0, 26.0, 3.2, oi_vermillion)

    # Right panel top: Normalized Void Fraction & G_par (dashed high) vs plunging G_ser (r2/r1 in [0, 1])
    rx14, ry14, rw14, rh14 = 664.0, 294.0, 452.0, 212.0
    _draw_line(b14, w, h, rx14, ry14, rx14 + rw14, ry14, 2.6, ink, 0.9)
    _draw_line(b14, w, h, rx14, ry14, rx14, ry14 - rh14 - 10.0, 2.6, ink, 0.9)
    prev_v14, prev_p14, prev_s14 = None, None, None
    for si in range(81):
        rr = si / 80.0
        px = rx14 + rr * rw14
        void_v = 0.9 + 0.1 * rr * rr
        gpar_v = 0.9 + 0.1 * (rr ** 4)
        gser_v = 0.0 if rr <= 1e-6 else (1.0 / (0.9 + 0.1 / (rr ** 4)))
        pv = (px, ry14 - void_v * rh14)
        pp = (px, ry14 - gpar_v * rh14)
        ps = (px, ry14 - gser_v * rh14)
        if prev_v14 is not None:
            if si % 2 == 1:
                _draw_line(b14, w, h, prev_v14[0], prev_v14[1], pv[0], pv[1], 2.8, oi_amber, 0.92)
                _draw_line(b14, w, h, prev_p14[0], prev_p14[1], pp[0], pp[1], 2.8, oi_blue, 0.92)
            _draw_line(b14, w, h, prev_s14[0], prev_s14[1], ps[0], ps[1], 4.4, oi_green, 0.96)
        prev_v14, prev_p14, prev_s14 = pv, pp, ps
    # Markers at r2/r1 = 0 (pinch), 0.5 (half-radius 0.40), and 1.0 (uniform 1.00)
    _draw_ring(b14, w, h, rx14, ry14, 8.5, 3.0, oi_vermillion)
    _draw_disc(b14, w, h, rx14 + 0.5 * rw14, ry14 - 0.4 * rh14, 8.5, oi_amber)
    _draw_ring(b14, w, h, rx14 + 0.5 * rw14, ry14 - 0.4 * rh14, 13.5, 2.4, ink, 0.85)
    _draw_disc(b14, w, h, rx14 + rw14, ry14 - rh14, 9.0, oi_green)

    # Right panel bottom: 4-node asymmetric Wheatstone pore diamond (16, 1, 1, 16) + dashed diagonal g12
    ns = (728.0, 452.0)
    na = (890.0, 358.0)
    nb = (890.0, 546.0)
    nt = (1052.0, 452.0)
    # Thick edges (g=16: s-a and b-t) vs thin edges (g=1: s-b and a-t)
    _draw_line(b14, w, h, ns[0], ns[1], na[0], na[1], 7.0, oi_blue, 0.92)
    _draw_line(b14, w, h, nb[0], nb[1], nt[0], nt[1], 7.0, oi_blue, 0.92)
    _draw_line(b14, w, h, ns[0], ns[1], nb[0], nb[1], 2.2, oi_amber, 0.9)
    _draw_line(b14, w, h, na[0], na[1], nt[0], nt[1], 2.2, oi_amber, 0.9)
    # Dashed cross-throat g12 connecting a <-> b
    for dy in range(372, 534, 18):
        _draw_line(b14, w, h, 890.0, float(dy), 890.0, float(min(536, dy + 10)), 4.0, oi_vermillion, 0.92)
    for pt, col in ((ns, oi_green), (na, oi_blue), (nb, oi_blue), (nt, oi_vermillion)):
        _draw_disc(b14, w, h, pt[0], pt[1], 14.0, vellum)
        _draw_ring(b14, w, h, pt[0], pt[1], 14.0, 3.6, col)
        _draw_disc(b14, w, h, pt[0], pt[1], 5.5, col)

    p14_bytes = _encode_png(w, h, b14)
    (PLATES_DIR / "essay14.png").write_bytes(p14_bytes)
    hashes["essay14"] = hashlib.sha256(p14_bytes).hexdigest()[:8]

    # Plate 15: essay15.png (Diffusive Lag, Laminates & Reaction–Diffusion Sieves: zero text, Okabe-Ito diptych)
    b15 = _make_canvas(w, h, stone)
    _fill_rect(b15, w, h, 36, 36, 582, 594, vellum)
    _fill_rect(b15, w, h, 618, 36, 1164, 594, vellum)
    _draw_line(b15, w, h, 600, 54, 600, 576, 3.0, ink, 0.85)

    # Left panel: Parabolic L^2/(6D) time-lag curve vs linear thickness proxy (L/L0 in [0, 2.0])
    lx0, lx1, ly0, ly1 = 92.0, 544.0, 96.0, 534.0
    for gx in range(148, 540, 75):
        _draw_line(b15, w, h, float(gx), ly0, float(gx), ly1, 1.0, rule, 0.55)
    for gy in range(140, 530, 75):
        _draw_line(b15, w, h, lx0, float(gy), lx1, float(gy), 1.0, rule, 0.55)
    _draw_line(b15, w, h, lx0, ly1, lx1, ly1, 2.6, ink, 0.9)
    _draw_line(b15, w, h, lx0, ly0, lx0, ly1, 2.6, ink, 0.9)

    def _lpx(ratio: float) -> float:
        return lx0 + (ratio / 2.0) * (lx1 - lx0)

    def _lpy(tlag: float) -> float:
        return ly1 - (min(2.8, tlag) / 2.8) * (ly1 - ly0)

    # Horizontal threshold line at t_req = 0.25 (dashed vermillion)
    y_req = _lpy(0.25)
    for dx_i in range(int(lx0), int(lx1), 18):
        _draw_line(b15, w, h, float(dx_i), y_req, float(min(lx1, dx_i + 10)), y_req, 2.4, oi_vermillion, 0.85)

    # Linear proxy line t_lin = (2/3) * ratio (dashed amber)
    for step_i in range(0, 60, 2):
        r_a = (step_i / 60.0) * 2.0
        r_b = ((step_i + 1.2) / 60.0) * 2.0
        _draw_line(b15, w, h, _lpx(r_a), _lpy((2.0 / 3.0) * r_a), _lpx(r_b), _lpy((2.0 / 3.0) * r_b), 3.2, oi_amber, 0.9)

    # Closed-form parabolic curve t_L = (2/3) * ratio^2 (solid Okabe-Ito blue)
    prev_p = None
    for step_i in range(96):
        r_v = (step_i / 95.0) * 2.0
        pt = (_lpx(r_v), _lpy((2.0 / 3.0) * r_v * r_v))
        if prev_p is not None:
            _draw_line(b15, w, h, prev_p[0], prev_p[1], pt[0], pt[1], 4.8, oi_blue, 0.95)
        prev_p = pt

    # Highlight vertical overprediction gap at L/L0 = 0.5 (t_L = 1/6 vs t_lin = 1/3) and key witnesses
    x_half = _lpx(0.5)
    _draw_line(b15, w, h, x_half, _lpy(1.0 / 6.0), x_half, _lpy(1.0 / 3.0), 4.2, oi_vermillion, 0.92)
    for r_mark, col_mark in ((0.5, oi_vermillion), (1.0, oi_green), (2.0, oi_blue)):
        mx, my = _lpx(r_mark), _lpy((2.0 / 3.0) * r_mark * r_mark)
        _draw_disc(b15, w, h, mx, my, 12.0, vellum)
        _draw_ring(b15, w, h, mx, my, 12.0, 3.6, col_mark)
        _draw_disc(b15, w, h, mx, my, 5.0, col_mark)
    _draw_disc(b15, w, h, x_half, _lpy(1.0 / 3.0), 8.0, oi_amber, 0.95)

    # Right-top panel: Two-layer sponge-barrier steady activity trapezoids (9:1 stored mass flip)
    rx0, rx1, ry_top, ry_mid = 668.0, 1126.0, 82.0, 294.0
    _fill_rect(b15, w, h, int(rx0), int(ry_top), int(rx1), int(ry_mid), stone, 0.5)
    rmid_x = 0.5 * (rx0 + rx1)
    for px_i in range(int(rx0), int(rx1)):
        u = (px_i - rx0) / (rx1 - rx0)
        p_sb = (1.0 - 0.1 * (u / 0.5)) if u <= 0.5 else (0.9 * (1.0 - (u - 0.5) / 0.5))
        p_bs = (1.0 - 0.9 * (u / 0.5)) if u <= 0.5 else (0.1 * (1.0 - (u - 0.5) / 0.5))
        y_sb = ry_mid - p_sb * (ry_mid - ry_top - 16.0)
        y_bs = ry_mid - p_bs * (ry_mid - ry_top - 16.0)
        _fill_rect(b15, w, h, px_i, int(y_sb), px_i + 1, int(ry_mid), oi_blue, 0.24)
        _fill_rect(b15, w, h, px_i, int(y_bs), px_i + 1, int(ry_mid), oi_amber, 0.34)
    _draw_line(b15, w, h, rmid_x, ry_top, rmid_x, ry_mid, 2.2, ink, 0.55)
    y_p1 = ry_mid - 1.0 * (ry_mid - ry_top - 16.0)
    y_p09 = ry_mid - 0.9 * (ry_mid - ry_top - 16.0)
    y_p01 = ry_mid - 0.1 * (ry_mid - ry_top - 16.0)
    _draw_line(b15, w, h, rx0, y_p1, rmid_x, y_p09, 4.4, oi_blue, 0.95)
    _draw_line(b15, w, h, rmid_x, y_p09, rx1, ry_mid, 4.4, oi_blue, 0.95)
    _draw_line(b15, w, h, rx0, y_p1, rmid_x, y_p01, 4.0, oi_vermillion, 0.92)
    _draw_line(b15, w, h, rmid_x, y_p01, rx1, ry_mid, 4.0, oi_vermillion, 0.92)
    _draw_disc(b15, w, h, rmid_x, y_p09, 9.5, oi_blue, 0.95)
    _draw_disc(b15, w, h, rmid_x, y_p01, 9.5, oi_vermillion, 0.95)
    _draw_line(b15, w, h, rx0, ry_mid, rx1, ry_mid, 2.2, ink, 0.85)
    _draw_line(b15, w, h, rx0, ry_top, rx0, ry_mid, 2.2, ink, 0.85)

    # Right-bottom panel: Thiele survival 1/cosh(phi) vs 4th-order Taylor upper bound (phi in [0, 5])
    ty0, ty1 = 352.0, 548.0
    _draw_line(b15, w, h, rx0, ty1, rx1, ty1, 2.4, ink, 0.9)
    _draw_line(b15, w, h, rx0, ty0, rx0, ty1, 2.4, ink, 0.9)
    y_floor10 = ty1 - 0.10 * (ty1 - ty0)
    for dx_i in range(int(rx0), int(rx1), 16):
        _draw_line(b15, w, h, float(dx_i), y_floor10, float(min(rx1, dx_i + 9)), y_floor10, 2.2, oi_vermillion, 0.85)
    prev_th, prev_tb = None, None
    for step_i in range(90):
        ph = (step_i / 89.0) * 5.0
        px = rx0 + (ph / 5.0) * (rx1 - rx0)
        fw = 1.0 / math.cosh(ph)
        tb = 24.0 / (24.0 + 12.0 * ph * ph + ph ** 4)
        py_fw = ty1 - fw * (ty1 - ty0)
        py_tb = ty1 - tb * (ty1 - ty0)
        if prev_th is not None:
            _draw_line(b15, w, h, prev_th[0], prev_th[1], px, py_fw, 4.4, oi_green, 0.95)
            if step_i % 2 == 0:
                _draw_line(b15, w, h, prev_tb[0], prev_tb[1], px, py_tb, 2.8, oi_amber, 0.9)
        prev_th, prev_tb = (px, py_fw), (px, py_tb)
    for ph_m, col_m in ((2.0, oi_blue), (4.0, oi_vermillion)):
        px_m = rx0 + (ph_m / 5.0) * (rx1 - rx0)
        py_m = ty1 - (1.0 / math.cosh(ph_m)) * (ty1 - ty0)
        _draw_disc(b15, w, h, px_m, py_m, 10.5, vellum)
        _draw_ring(b15, w, h, px_m, py_m, 10.5, 3.2, col_m)
        _draw_disc(b15, w, h, px_m, py_m, 4.5, col_m)

    p15_bytes = _encode_png(w, h, b15)
    (PLATES_DIR / "essay15.png").write_bytes(p15_bytes)
    hashes["essay15"] = hashlib.sha256(p15_bytes).hexdigest()[:8]

    # Plate 16: essay16.png (Damping Paradoxes, Critical Coupling & Den Hartog Fixed Points: zero text, Okabe-Ito triptych)
    b16 = _make_canvas(w, h, stone)
    _fill_rect(b16, w, h, 36, 36, 582, 594, vellum)
    _fill_rect(b16, w, h, 618, 36, 1164, 594, vellum)
    _draw_line(b16, w, h, 600, 54, 600, 576, 3.0, ink, 0.85)

    # Left panel: 1-DOF Kelvin-Voigt T(r, zeta) for zeta=0.1 (blue) vs zeta=1.0 (vermillion) crossing at r=sqrt(2)
    kx0, kx1, ky0, ky1 = 92.0, 544.0, 96.0, 534.0
    for gx in range(156, 540, 76):
        _draw_line(b16, w, h, float(gx), ky0, float(gx), ky1, 1.0, rule, 0.55)
    for gy in range(150, 530, 76):
        _draw_line(b16, w, h, kx0, float(gy), kx1, float(gy), 1.0, rule, 0.55)
    _draw_line(b16, w, h, kx0, ky1, kx1, ky1, 2.6, ink, 0.9)
    _draw_line(b16, w, h, kx0, ky0, kx0, ky1, 2.6, ink, 0.9)

    def _kpx(rv: float) -> float:
        return kx0 + ((rv - 0.2) / 3.3) * (kx1 - kx0)

    def _kpy(tv: float) -> float:
        return ky1 - (min(3.2, tv) / 3.2) * (ky1 - ky0)

    # Crossover guides at r = sqrt(2) and T = 1.0
    x_sqrt2 = _kpx(math.sqrt(2.0))
    y_t1 = _kpy(1.0)
    for dy_i in range(int(ky0), int(ky1), 16):
        _draw_line(b16, w, h, x_sqrt2, float(dy_i), x_sqrt2, float(min(ky1, dy_i + 9)), 2.0, ink, 0.45)
    for dx_i in range(int(kx0), int(kx1), 16):
        _draw_line(b16, w, h, float(dx_i), y_t1, float(min(kx1, dx_i + 9)), y_t1, 2.0, ink, 0.45)

    # Curves for zeta=0.1 (oi_blue), zeta=0.5 (oi_green), zeta=1.0 (oi_vermillion), and naive skyhook zeta=1.0 (dashed amber)
    for zv, col_z, lw_z in ((0.1, oi_blue, 4.6), (0.5, oi_green, 3.0), (1.0, oi_vermillion, 4.4)):
        prev_pt = None
        for step_i in range(140):
            rv = 0.2 + (step_i / 139.0) * 3.3
            r2 = rv * rv
            d2 = (2.0 * zv * rv) ** 2
            tv = math.sqrt((1.0 + d2) / ((1.0 - r2) ** 2 + d2))
            pt = (_kpx(rv), _kpy(tv))
            if prev_pt is not None:
                _draw_line(b16, w, h, prev_pt[0], prev_pt[1], pt[0], pt[1], lw_z, col_z, 0.94)
            prev_pt = pt

    # Highlight vertical penalty bar at r = 3 (T=0.1454 vs T=0.6083) and crossover disc at (sqrt(2), 1)
    x_r3 = _kpx(3.0)
    y_r3_l = _kpy(math.sqrt(34.0 / 1609.0))
    y_r3_c = _kpy(math.sqrt(0.37))
    _draw_line(b16, w, h, x_r3, y_r3_c, x_r3, y_r3_l, 5.2, oi_amber, 0.95)
    for mx, my, col_m in (
        (x_sqrt2, y_t1, ink),
        (x_r3, y_r3_l, oi_blue),
        (x_r3, y_r3_c, oi_vermillion),
    ):
        _draw_disc(b16, w, h, mx, my, 11.5, vellum)
        _draw_ring(b16, w, h, mx, my, 11.5, 3.6, col_m)
        _draw_disc(b16, w, h, mx, my, 4.8, col_m)

    # Right-top panel: Single-port critical coupling A(gamma_i / gamma_r) over log10(ratio) in [-1, +1]
    rx0, rx1, ry_top, ry_mid = 668.0, 1126.0, 82.0, 294.0
    _fill_rect(b16, w, h, int(rx0), int(ry_top), int(rx1), int(ry_mid), stone, 0.45)
    _draw_line(b16, w, h, rx0, ry_mid, rx1, ry_mid, 2.2, ink, 0.85)
    _draw_line(b16, w, h, rx0, ry_top, rx0, ry_mid, 2.2, ink, 0.85)
    rmid_x = 0.5 * (rx0 + rx1)
    _draw_line(b16, w, h, rmid_x, ry_top, rmid_x, ry_mid, 2.0, oi_green, 0.65)
    y_a75 = ry_mid - 0.75 * (ry_mid - ry_top - 14.0)
    for dx_i in range(int(rx0), int(rx1), 16):
        _draw_line(b16, w, h, float(dx_i), y_a75, float(min(rx1, dx_i + 9)), y_a75, 2.0, oi_amber, 0.85)
    prev_cc = None
    for step_i in range(100):
        lg = -1.0 + (step_i / 99.0) * 2.0
        rat = 10.0 ** lg
        av = (4.0 * rat) / ((1.0 + rat) ** 2)
        px = rx0 + ((lg + 1.0) / 2.0) * (rx1 - rx0)
        py = ry_mid - av * (ry_mid - ry_top - 14.0)
        if prev_cc is not None:
            _draw_line(b16, w, h, prev_cc[0], prev_cc[1], px, py, 4.6, oi_blue, 0.95)
        prev_cc = (px, py)
    for rat_m, col_m in ((1.0 / 9.0, oi_amber), (1.0, oi_green), (9.0, oi_vermillion)):
        lg_m = math.log10(rat_m)
        av_m = (4.0 * rat_m) / ((1.0 + rat_m) ** 2)
        px_m = rx0 + ((lg_m + 1.0) / 2.0) * (rx1 - rx0)
        py_m = ry_mid - av_m * (ry_mid - ry_top - 14.0)
        _draw_disc(b16, w, h, px_m, py_m, 10.5, vellum)
        _draw_ring(b16, w, h, px_m, py_m, 10.5, 3.2, col_m)
        _draw_disc(b16, w, h, px_m, py_m, 4.5, col_m)

    # Right-bottom panel: 2-DOF Den Hartog absorber (mu=0.1, f=10/11) curves passing through fixed points P, Q
    dy0, dy1 = 352.0, 548.0
    _draw_line(b16, w, h, rx0, dy1, rx1, dy1, 2.4, ink, 0.9)
    _draw_line(b16, w, h, rx0, dy0, rx0, dy1, 2.4, ink, 0.9)
    mu_p = 0.1
    f_p = 1.0 / (1.0 + mu_p)
    f2_p = f_p * f_p
    y_fp = dy1 - (math.sqrt(21.0) / 10.0) * (dy1 - dy0)
    for dx_i in range(int(rx0), int(rx1), 16):
        _draw_line(b16, w, h, float(dx_i), y_fp, float(min(rx1, dx_i + 9)), y_fp, 2.0, oi_amber, 0.85)
    for z2_v, col_z2, lw_z2 in ((0.06, oi_amber, 3.2), (1.20, oi_vermillion, 3.2), (0.184637, oi_green, 4.6)):
        prev_dh = None
        for step_i in range(110):
            rv = 0.55 + (step_i / 109.0) * 0.80
            r2 = rv * rv
            zt = (2.0 * z2_v * f_p * rv) ** 2
            num_h = (f2_p - r2) ** 2 + zt
            den_h = ((1.0 - r2) * (f2_p - r2) - mu_p * f2_p * r2) ** 2 + zt * ((1.0 - (1.0 + mu_p) * r2) ** 2)
            hv = math.sqrt(num_h / max(den_h, 1e-12))
            px = rx0 + ((rv - 0.55) / 0.80) * (rx1 - rx0)
            py = dy1 - (min(10.0, hv) / 10.0) * (dy1 - dy0)
            if prev_dh is not None:
                _draw_line(b16, w, h, prev_dh[0], prev_dh[1], px, py, lw_z2, col_z2, 0.94)
            prev_dh = (px, py)
    r_p_p = math.sqrt((1.0 / 1.1) * (1.0 - math.sqrt(0.1 / 2.1)))
    r_q_p = math.sqrt((1.0 / 1.1) * (1.0 + math.sqrt(0.1 / 2.1)))
    for rf_m in (r_p_p, r_q_p):
        px_m = rx0 + ((rf_m - 0.55) / 0.80) * (rx1 - rx0)
        _draw_disc(b16, w, h, px_m, y_fp, 10.0, vellum)
        _draw_ring(b16, w, h, px_m, y_fp, 10.0, 3.4, oi_blue)
        _draw_disc(b16, w, h, px_m, y_fp, 4.4, oi_blue)

    p16_bytes = _encode_png(w, h, b16)
    (PLATES_DIR / "essay16.png").write_bytes(p16_bytes)
    hashes["essay16"] = hashlib.sha256(p16_bytes).hexdigest()[:8]

    # Plate 17: essay17.png (Impedance Mismatch, Quarter-Wave Matching & Periodic Bragg Bandgaps: zero text, Okabe-Ito triptych)
    b17 = _make_canvas(w, h, stone)
    _fill_rect(b17, w, h, 36, 36, 582, 594, vellum)
    _fill_rect(b17, w, h, 618, 36, 1164, 594, vellum)
    _draw_line(b17, w, h, 600, 54, 600, 576, 3.0, ink, 0.85)

    # Left panel: Lossless slab T(delta) between Z1=1, Z2=9 over delta/pi in [0, 1]
    ix0, ix1, iy0, iy1 = 92.0, 544.0, 96.0, 534.0
    for gx in range(168, 540, 75):
        _draw_line(b17, w, h, float(gx), iy0, float(gx), iy1, 1.0, rule, 0.55)
    for gy in range(150, 530, 76):
        _draw_line(b17, w, h, ix0, float(gy), ix1, float(gy), 1.0, rule, 0.55)
    _draw_line(b17, w, h, ix0, iy1, ix1, iy1, 2.6, ink, 0.9)
    _draw_line(b17, w, h, ix0, iy0, ix0, iy1, 2.6, ink, 0.9)

    def _ipx(u: float) -> float:
        return ix0 + u * (ix1 - ix0)

    def _ipy(tv: float) -> float:
        return iy1 - max(0.0, min(1.0, tv)) * (iy1 - iy0)

    # Bare interface reference T0 = 0.36 and quarter-wave vertical guide delta/pi = 0.5
    y_bare = _ipy(0.36)
    x_qw = _ipx(0.5)
    for dx_i in range(int(ix0), int(ix1), 16):
        _draw_line(b17, w, h, float(dx_i), y_bare, float(min(ix1, dx_i + 9)), y_bare, 2.2, ink, 0.50)
    for dy_i in range(int(iy0), int(iy1), 16):
        _draw_line(b17, w, h, x_qw, float(dy_i), x_qw, float(min(iy1, dy_i + 9)), 2.0, ink, 0.45)

    for zm_v, col_z, lw_z in ((3.0, oi_green, 4.8), (5.0, oi_blue, 4.2), (10.0, oi_vermillion, 4.0)):
        prev_pt = None
        for step_i in range(140):
            u = step_i / 139.0
            dl = u * math.pi
            c2 = math.cos(dl) ** 2
            s2 = math.sin(dl) ** 2
            den = 100.0 * c2 + ((zm_v + 9.0 / zm_v) ** 2) * s2
            tv = 36.0 / den
            pt = (_ipx(u), _ipy(tv))
            if prev_pt is not None:
                _draw_line(b17, w, h, prev_pt[0], prev_pt[1], pt[0], pt[1], lw_z, col_z, 0.94)
            prev_pt = pt

    # Highlight quarter-wave markers (Zm=3, 5, 10) and half-wave reunion at (1.0, 0.36)
    for mx, my, col_m in (
        (x_qw, _ipy(1.0), oi_green),
        (x_qw, _ipy(225.0 / 289.0), oi_blue),
        (x_qw, _ipy(3600.0 / 11881.0), oi_vermillion),
        (_ipx(1.0), y_bare, ink),
    ):
        _draw_disc(b17, w, h, mx, my, 11.0, vellum)
        _draw_ring(b17, w, h, mx, my, 11.0, 3.6, col_m)
        _draw_disc(b17, w, h, mx, my, 4.6, col_m)

    # Right-top panel: Floquet half-trace tau(delta) for ZA=1, ZB=2 over delta/pi in [0, 1]
    bx0, bx1, by_top, by_mid = 668.0, 1126.0, 82.0, 294.0
    _fill_rect(b17, w, h, int(bx0), int(by_top), int(bx1), int(by_mid), stone, 0.45)
    hw_u = math.asin(1.0 / 3.0) / math.pi
    sb_x0 = bx0 + (0.5 - hw_u) * (bx1 - bx0)
    sb_x1 = bx0 + (0.5 + hw_u) * (bx1 - bx0)
    _fill_rect(b17, w, h, int(sb_x0), int(by_top), int(sb_x1), int(by_mid), oi_vermillion, 0.16)
    _draw_line(b17, w, h, bx0, by_mid, bx1, by_mid, 2.2, ink, 0.85)
    _draw_line(b17, w, h, bx0, by_top, bx0, by_mid, 2.2, ink, 0.85)

    def _tau_y(tv: float) -> float:
        return by_top + ((1.15 - tv) / 2.60) * (by_mid - by_top)

    y_m1 = _tau_y(-1.0)
    for dx_i in range(int(bx0), int(bx1), 16):
        _draw_line(b17, w, h, float(dx_i), y_m1, float(min(bx1, dx_i + 9)), y_m1, 2.2, oi_vermillion, 0.85)
    prev_t = None
    for step_i in range(120):
        u = step_i / 119.0
        dl = u * math.pi
        tv = 1.0 - 2.25 * (math.sin(dl) ** 2)
        px = bx0 + u * (bx1 - bx0)
        py = _tau_y(tv)
        if prev_t is not None:
            _draw_line(b17, w, h, prev_t[0], prev_t[1], px, py, 4.4, oi_blue, 0.95)
        prev_t = (px, py)
    for u_m, tv_m, col_m in ((0.5 - hw_u, -1.0, oi_vermillion), (0.5, -1.25, oi_vermillion), (0.5 + hw_u, -1.0, oi_vermillion)):
        px_m = bx0 + u_m * (bx1 - bx0)
        py_m = _tau_y(tv_m)
        _draw_disc(b17, w, h, px_m, py_m, 9.0, vellum)
        _draw_ring(b17, w, h, px_m, py_m, 9.0, 3.0, col_m)
        _draw_disc(b17, w, h, px_m, py_m, 3.8, col_m)

    # Right-bottom panel: Bragg N=1,2,4 coherent spectra T_N(delta) vs. incoherent Stokes T=0.50
    sy0, sy1 = 352.0, 548.0
    _fill_rect(b17, w, h, int(sb_x0), int(sy0), int(sb_x1), int(sy1), oi_vermillion, 0.12)
    _draw_line(b17, w, h, bx0, sy1, bx1, sy1, 2.4, ink, 0.9)
    _draw_line(b17, w, h, bx0, sy0, bx0, sy1, 2.4, ink, 0.9)
    y_stokes = sy1 - 0.50 * (sy1 - sy0)
    for dx_i in range(int(bx0), int(bx1), 16):
        _draw_line(b17, w, h, float(dx_i), y_stokes, float(min(bx1, dx_i + 9)), y_stokes, 2.2, oi_amber, 0.90)

    def _bragg_t_curve(nb: int, dl: float, za_v: float = 1.0, zb_v: float = 2.0, z0_v: float = 1.0) -> float:
        c = math.cos(dl)
        s = math.sin(dl)
        m00 = complex(c * c - (za_v / zb_v) * s * s, 0.0)
        m01 = complex(0.0, (za_v + zb_v) * c * s)
        m10 = complex(0.0, (1.0 / za_v + 1.0 / zb_v) * c * s)
        m11 = complex(c * c - (zb_v / za_v) * s * s, 0.0)
        tau = 0.5 * (m00 + m11).real
        u_prev, u_curr = 0.0, 1.0
        if nb == 1:
            u_n1, u_n2 = 1.0, 0.0
        else:
            for _ in range(nb - 1):
                u_prev, u_curr = u_curr, 2.0 * tau * u_curr - u_prev
            u_n1, u_n2 = u_curr, u_prev
        a00 = u_n1 * m00 - u_n2
        a01 = u_n1 * m01
        a10 = u_n1 * m10
        a11 = u_n1 * m11 - u_n2
        den = a00 + a01 / z0_v + a10 * z0_v + a11
        return 4.0 / (abs(den) ** 2)

    for nb_v, col_b, lw_b in ((1, oi_amber, 3.0), (2, oi_blue, 3.6), (4, oi_vermillion, 4.6)):
        prev_b = None
        for step_i in range(130):
            u = step_i / 129.0
            tv = _bragg_t_curve(nb_v, u * math.pi)
            px = bx0 + u * (bx1 - bx0)
            py = sy1 - max(0.0, min(1.0, tv)) * (sy1 - sy0)
            if prev_b is not None:
                _draw_line(b17, w, h, prev_b[0], prev_b[1], px, py, lw_b, col_b, 0.94)
            prev_b = (px, py)
    # Mark N=4 Bragg center (1024/66049 ~ 0.0155) and Stokes 0.50
    x_mid_b = bx0 + 0.5 * (bx1 - bx0)
    y_t4 = sy1 - (1024.0 / 66049.0) * (sy1 - sy0)
    _draw_line(b17, w, h, x_mid_b, y_stokes, x_mid_b, y_t4, 4.6, oi_amber, 0.95)
    for my_b, col_b in ((y_stokes, oi_amber), (y_t4, oi_vermillion)):
        _draw_disc(b17, w, h, x_mid_b, my_b, 9.5, vellum)
        _draw_ring(b17, w, h, x_mid_b, my_b, 9.5, 3.2, col_b)
        _draw_disc(b17, w, h, x_mid_b, my_b, 4.2, col_b)

    p17_bytes = _encode_png(w, h, b17)
    (PLATES_DIR / "essay17.png").write_bytes(p17_bytes)
    hashes["essay17"] = hashlib.sha256(p17_bytes).hexdigest()[:8]

    # Plate 18: essay18.png (How to Trust This — 5-color studio palette triptych, zero baked text)
    c_navy = (16, 25, 38)
    c_alab = (230, 233, 238)
    c_ice = (175, 198, 217)
    c_amber = (232, 168, 85)
    c_copper = (198, 123, 92)
    b18 = _make_canvas(w, h, c_navy)
    for px0, px1 in ((44, 388), (424, 776), (812, 1156)):
        _fill_rect(b18, w, h, px0, 56, px1, 574, (24, 36, 54), 1.0)
        _draw_line(b18, w, h, px0, 56, px1, 56, 2.0, c_ice, 0.45)
        _draw_line(b18, w, h, px0, 574, px1, 574, 2.0, c_ice, 0.45)
    dag_pts = [(116, 150), (316, 150), (116, 360), (316, 360), (216, 496)]
    for u_i, v_i in ((0, 1), (0, 2), (1, 3), (2, 4), (3, 4)):
        _draw_line(b18, w, h, dag_pts[u_i][0], dag_pts[u_i][1], dag_pts[v_i][0], dag_pts[v_i][1], 3.2, c_ice, 0.72)
    for idx_n, (nx, ny) in enumerate(dag_pts):
        col_n = c_alab if idx_n in (0, 4) else (c_amber if idx_n == 1 else c_copper)
        _draw_disc(b18, w, h, nx, ny, 22.0, c_navy)
        _draw_ring(b18, w, h, nx, ny, 22.0, 4.0, col_n)
        _draw_disc(b18, w, h, nx, ny, 8.0, col_n)
    cx0, cx1, cy0, cy1 = 468.0, 742.0, 116.0, 514.0
    _draw_line(b18, w, h, cx0, cy1, cx1, cy1, 2.4, c_alab, 0.85)
    _draw_line(b18, w, h, cx0, cy0, cx0, cy1, 2.4, c_alab, 0.85)
    x_cut = cx0 + ((110.0 - 30.0) / 170.0) * (cx1 - cx0)
    for yi in range(int(cy0), int(cy1), 16):
        _draw_line(b18, w, h, x_cut, float(yi), x_cut, float(min(cy1, yi + 9)), 2.2, c_amber, 0.85)
    prev_rk, prev_am = None, None
    for si in range(90):
        dp_v = 30.0 + (si / 89.0) * 170.0
        px = cx0 + (si / 89.0) * (cx1 - cx0)
        rk = ((110.0 - dp_v) / 110.0) ** 2 if dp_v < 110.0 else 0.0
        am = math.exp(-math.pi * (((dp_v / 2.0 + 3.5) / 117.0) ** 2))
        py_rk = cy1 - rk * (cy1 - cy0)
        py_am = cy1 - am * (cy1 - cy0)
        if prev_rk is not None:
            _draw_line(b18, w, h, prev_rk[0], prev_rk[1], px, py_rk, 4.2, c_alab, 0.95)
            _draw_line(b18, w, h, prev_am[0], prev_am[1], px, py_am, 3.6, c_copper, 0.92)
        prev_rk, prev_am = (px, py_rk), (px, py_am)
    for mx in range(862, 1110, 34):
        _draw_line(b18, w, h, float(mx), 96.0, float(mx - 8), 462.0, 2.0, c_ice, 0.35)
    for my in range(136, 444, 42):
        _draw_line(b18, w, h, 844.0, float(my), 1124.0, float(my + 8), 1.8, c_ice, 0.32)
    _draw_line(b18, w, h, 840.0, 486.0, 1128.0, 486.0, 3.0, c_ice, 0.78)
    _draw_disc(b18, w, h, 1086.0, 204.0, 14.0, c_copper)
    _draw_ring(b18, w, h, 1086.0, 204.0, 14.0, 2.5, c_alab)
    _draw_disc(b18, w, h, 948.0, 332.0, 30.0, c_copper)
    _draw_ring(b18, w, h, 948.0, 332.0, 30.0, 3.0, c_alab)
    _draw_line(b18, w, h, 986.0, 286.0, 986.0, 378.0, 3.2, c_amber, 0.95)
    _draw_disc(b18, w, h, 1112.0, 112.0, 10.0, c_amber)
    p18_bytes = _encode_png(w, h, b18)
    (PLATES_DIR / "essay18.png").write_bytes(p18_bytes)
    hashes["essay18"] = hashlib.sha256(p18_bytes).hexdigest()[:8]

    # Plate 19: essay19.png (Buckling, Imperfection Knockdown & Snap-Through Sieves: zero text, Okabe-Ito triptych)
    b19 = _make_canvas(w, h, stone)
    _fill_rect(b19, w, h, 36, 36, 582, 594, vellum)
    _fill_rect(b19, w, h, 610, 36, 1164, 304, vellum)
    _fill_rect(b19, w, h, 610, 326, 1164, 594, vellum)
    for rx0, ry0, rx1, ry1 in ((36, 36, 582, 594), (610, 36, 1164, 304), (610, 326, 1164, 594)):
        _draw_line(b19, w, h, rx0, ry0, rx1, ry0, 2.0, rule, 0.9)
        _draw_line(b19, w, h, rx0, ry1, rx1, ry1, 2.0, rule, 0.9)
        _draw_line(b19, w, h, rx0, ry0, rx0, ry1, 2.0, rule, 0.9)
        _draw_line(b19, w, h, rx1, ry0, rx1, ry1, 2.0, rule, 0.9)

    # Left panel: Euler P_E = 1/(K*r_L)^2 (dashed) and empirical Rankine-Gordon P_RG (solid) over r_L in [0.5, 2.2]
    lx0, lx1, ly0, ly1 = 76.0, 548.0, 82.0, 548.0
    _draw_line(b19, w, h, lx0, ly1, lx1, ly1, 2.4, ink, 0.85)
    _draw_line(b19, w, h, lx0, ly0, lx0, ly1, 2.4, ink, 0.85)
    # Yield ceiling P_y = 1.0 (at y corresponding to P = 1.0 on [0, 1.15] scale)
    y_py = ly1 - (1.0 / 1.15) * (ly1 - ly0)
    y_floor19 = ly1 - (0.60 / 1.15) * (ly1 - ly0)
    for xi_d in range(int(lx0), int(lx1), 18):
        _draw_line(b19, w, h, float(xi_d), y_py, float(min(lx1, xi_d + 10)), y_py, 2.0, rule, 0.85)
        _draw_line(b19, w, h, float(xi_d), y_floor19, float(min(lx1, xi_d + 9)), y_floor19, 1.8, oi_amber, 0.72)
    for kv, col_k, lw_k in ((0.5, oi_green, 4.2), (1.0, oi_blue, 4.4), (2.0, oi_vermillion, 4.2)):
        prev_rg = None
        prev_pe = None
        for si in range(110):
            rl = 0.5 + (si / 109.0) * 1.7
            pe = 1.0 / ((kv * rl) ** 2)
            prg = pe / (1.0 + pe)
            px = lx0 + ((rl - 0.5) / 1.7) * (lx1 - lx0)
            py = ly1 - (prg / 1.15) * (ly1 - ly0)
            if pe <= 1.15:
                py_pe = ly1 - (pe / 1.15) * (ly1 - ly0)
                if prev_pe is not None and (si % 3 != 0):
                    _draw_line(b19, w, h, prev_pe[0], prev_pe[1], px, py_pe, 2.2, col_k, 0.48)
                prev_pe = (px, py_pe)
            else:
                prev_pe = None
            if prev_rg is not None:
                _draw_line(b19, w, h, prev_rg[0], prev_rg[1], px, py, lw_k, col_k, 0.94)
            prev_rg = (px, py)
    # Highlight 2x crossover gap at r_L = 1.0 (K = 1): naive min = 1.0 vs P_RG = 0.50
    x_rl1 = lx0 + ((1.0 - 0.5) / 1.7) * (lx1 - lx0)
    y_rg1 = ly1 - (0.5 / 1.15) * (ly1 - ly0)
    y_rg_c = ly1 - (0.8 / 1.15) * (ly1 - ly0)
    y_rg_cant = ly1 - (0.2 / 1.15) * (ly1 - ly0)
    _draw_line(b19, w, h, x_rl1, y_py, x_rl1, y_rg1, 4.2, oi_amber, 0.92)
    for my_p, col_p in ((y_rg_c, oi_green), (y_rg1, oi_blue), (y_rg_cant, oi_vermillion), (y_py, oi_amber)):
        _draw_disc(b19, w, h, x_rl1, my_p, 10.0, vellum)
        _draw_ring(b19, w, h, x_rl1, my_p, 10.0, 3.2, col_p)
        _draw_disc(b19, w, h, x_rl1, my_p, 4.4, col_p)

    # Right top panel: Koiter knockdowns over xi in [0, 0.25] (linear vs symmetric 2/3 vs asymmetric 1/2)
    kx0, kx1, ky0, ky1 = 646.0, 1132.0, 62.0, 276.0
    _draw_line(b19, w, h, kx0, ky1, kx1, ky1, 2.2, ink, 0.82)
    _draw_line(b19, w, h, kx0, ky0, kx0, ky1, 2.2, ink, 0.82)
    # Naive linear 1 - xi (amber dashed)
    for si in range(0, 60, 2):
        u0, u1 = si / 60.0, min(1.0, (si + 1.1) / 60.0)
        x0_l, x1_l = kx0 + u0 * (kx1 - kx0), kx0 + u1 * (kx1 - kx0)
        y0_l = ky1 - (1.0 - 0.25 * u0) * (ky1 - ky0)
        y1_l = ky1 - (1.0 - 0.25 * u1) * (ky1 - ky0)
        _draw_line(b19, w, h, x0_l, y0_l, x1_l, y1_l, 2.4, oi_amber, 0.85)
    prev_sym, prev_asym = None, None
    for si in range(110):
        xi_v = (si / 109.0) * 0.25
        px = kx0 + (xi_v / 0.25) * (kx1 - kx0)
        # Symmetric 4*(1-lam)^3 = 27*(lam*xi)^2 via bisection on [0, 1]
        if xi_v == 0.0:
            lsym, lasym = 1.0, 1.0
        else:
            lo, hi = 0.0, 1.0
            for _ in range(36):
                mid = 0.5 * (lo + hi)
                if 4.0 * (1.0 - mid) ** 3 > 27.0 * (mid * xi_v) ** 2:
                    lo = mid
                else:
                    hi = mid
            lsym = 0.5 * (lo + hi)
            bb = 1.0 + 2.0 * xi_v
            lasym = bb - math.sqrt(bb * bb - 1.0)
        py_s = ky1 - lsym * (ky1 - ky0)
        py_a = ky1 - lasym * (ky1 - ky0)
        if prev_sym is not None:
            _draw_line(b19, w, h, prev_sym[0], prev_sym[1], px, py_s, 4.0, oi_blue, 0.94)
            _draw_line(b19, w, h, prev_asym[0], prev_asym[1], px, py_a, 4.2, oi_vermillion, 0.95)
        prev_sym, prev_asym = (px, py_s), (px, py_a)
    for xi_m, lam_m, col_m in ((1.0 / 26.0, 13.0 / 16.0, oi_blue), (1.0 / 80.0, 0.8, oi_vermillion), (0.125, 0.5, oi_vermillion)):
        mx = kx0 + (xi_m / 0.25) * (kx1 - kx0)
        my = ky1 - lam_m * (ky1 - ky0)
        _draw_disc(b19, w, h, mx, my, 8.5, vellum)
        _draw_ring(b19, w, h, mx, my, 8.5, 2.8, col_m)
        _draw_disc(b19, w, h, mx, my, 3.8, col_m)

    # Right bottom panel: Shallow two-bar von Mises truss q(u) = u(u-1)(u-2) over u in [0, 2.25]
    ax0, ax1, ay0, ay1 = 646.0, 1132.0, 354.0, 566.0
    q_min, q_max_p = -0.50, 0.78
    def _ay(qv: float) -> float:
        return ay1 - ((qv - q_min) / (q_max_p - q_min)) * (ay1 - ay0)
    def _ax(uv: float) -> float:
        return ax0 + (uv / 2.25) * (ax1 - ax0)
    y_zero19 = _ay(0.0)
    _draw_line(b19, w, h, ax0, y_zero19, ax1, y_zero19, 2.0, ink, 0.72)
    _draw_line(b19, w, h, ax0, ay0, ax0, ay1, 2.2, ink, 0.82)
    u_st19 = 1.0 - 1.0 / math.sqrt(3.0)
    u_ld19 = 1.0 + 2.0 / math.sqrt(3.0)
    q_sn19 = 2.0 / (3.0 * math.sqrt(3.0))
    # Shade kinetic energy release lobe DeltaPi = 3/4 between u_* and u_land
    for si in range(96):
        uv = u_st19 + (si / 95.0) * (u_ld19 - u_st19)
        qv = uv * (uv - 1.0) * (uv - 2.0)
        px = _ax(uv)
        _draw_line(b19, w, h, px, _ay(q_sn19), px, _ay(qv), 3.6, oi_amber, 0.24)
    # Horizontal dead-load snap jump line at q = q_snap
    _draw_line(b19, w, h, _ax(u_st19), _ay(q_sn19), _ax(u_ld19), _ay(q_sn19), 3.2, oi_amber, 0.94)
    # Finite-angle theta0 = 0.40 curve (verdigris) and shallow cubic (blue)
    s0_04 = math.hypot(1.0, 0.40)
    prev_sh, prev_fa = None, None
    for si in range(120):
        uv = (si / 119.0) * 2.25
        q_sh = uv * (uv - 1.0) * (uv - 2.0)
        su_04 = math.hypot(1.0, 0.40 * (1.0 - uv))
        q_fa = (2.0 * q_sh) / (su_04 * s0_04 * (s0_04 + su_04))
        px = _ax(uv)
        py_sh = max(ay0, min(ay1, _ay(q_sh)))
        py_fa = max(ay0, min(ay1, _ay(q_fa)))
        if prev_sh is not None:
            _draw_line(b19, w, h, prev_fa[0], prev_fa[1], px, py_fa, 3.0, oi_green, 0.85)
            _draw_line(b19, w, h, prev_sh[0], prev_sh[1], px, py_sh, 4.2, oi_blue, 0.96)
        prev_sh, prev_fa = (px, py_sh), (px, py_fa)
    for uv_m, col_m in ((u_st19, oi_vermillion), (u_ld19, oi_amber)):
        mx, my = _ax(uv_m), _ay(q_sn19)
        _draw_disc(b19, w, h, mx, my, 9.0, vellum)
        _draw_ring(b19, w, h, mx, my, 9.0, 3.0, col_m)
        _draw_disc(b19, w, h, mx, my, 4.0, col_m)

    p19_bytes = _encode_png(w, h, b19)
    (PLATES_DIR / "essay19.png").write_bytes(p19_bytes)
    hashes["essay19"] = hashlib.sha256(p19_bytes).hexdigest()[:8]

    # Plate 20: essay20.png (The Cooler That Got Worse as It Got Bigger; drawn from the essay's own formulas, no text)
    from folios.essays.e20_bigger_cooler_cools_less import effectiveness as _eff20, xi_corrected as _xic20, xi_package as _xip20
    b20 = _make_canvas(w, h, (16, 25, 38))
    ice20, amber20, copper20, blue20 = (230, 233, 238), (232, 168, 85), (214, 110, 78), (110, 168, 214)
    # Left: one tube through four rows, hot at the top (where it enters) and cooler at the bottom.
    rows20 = [500.0, 390.0, 280.0, 170.0]
    for ax20 in range(92, 500, 34):
        _draw_line(b20, w, h, float(ax20), 72.0, float(ax20), 566.0, 1.6, blue20, 0.20)
    for i20, ry20 in enumerate(rows20):
        f20 = i20 / 3.0
        col20 = tuple(int(round(c0 + (c1 - c0) * f20)) for c0, c1 in zip(blue20, copper20))
        _draw_line(b20, w, h, 104.0, ry20, 476.0, ry20, 17.0, col20, 1.0)
        for fx20 in range(116, 470, 17):
            _draw_line(b20, w, h, float(fx20), ry20 - 27.0, float(fx20), ry20 + 27.0, 2.0, ice20, 0.34)
        if i20 < 3:
            ex20 = 476.0 if i20 % 2 == 0 else 104.0
            sg20 = 1.0 if i20 % 2 == 0 else -1.0
            prev20 = None
            for ai20 in range(25):
                th20 = -math.pi / 2 + math.pi * ai20 / 24.0
                pt20 = (ex20 + sg20 * 40.0 * math.cos(th20), ry20 - 55.0 - 55.0 * math.sin(th20))
                if prev20 is not None:
                    _draw_line(b20, w, h, prev20[0], prev20[1], pt20[0], pt20[1], 17.0, col20, 1.0)
                prev20 = pt20
    # Right: share of the gap closed against size, corrected (light) and package (copper), R = 0.2, size 0 to 8.
    gx0, gx1, gy0, gy1 = 640.0, 1140.0, 84.0, 556.0
    _draw_line(b20, w, h, gx0, gy1, gx1, gy1, 2.4, ice20, 0.8)
    _draw_line(b20, w, h, gx0, gy0, gx0, gy1, 2.4, ice20, 0.8)
    for gd20 in range(int(gx0), int(gx1), 20):
        _draw_line(b20, w, h, float(gd20), gy0, float(gd20 + 10), gy0, 1.6, ice20, 0.4)
    for fn20, col20, lw20 in ((_xip20, copper20, 5.6), (_xic20, ice20, 5.6)):
        prev20 = (gx0, gy1)
        for si20 in range(1, 161):
            n20 = 8.0 * si20 / 160.0
            pt20 = (gx0 + (gx1 - gx0) * si20 / 160.0, gy1 - (gy1 - gy0) * _eff20(fn20(n20, 0.2), 0.2))
            _draw_line(b20, w, h, prev20[0], prev20[1], pt20[0], pt20[1], lw20, col20, 1.0)
            prev20 = pt20
        if fn20 is _xip20:
            _draw_disc(b20, w, h, prev20[0], prev20[1], 11.0, amber20)
    p20_bytes = _encode_png(w, h, b20)
    (PLATES_DIR / "essay20.png").write_bytes(p20_bytes)
    hashes["essay20"] = hashlib.sha256(p20_bytes).hexdigest()[:8]

    # Plate 21: essay21.png (The Satellite That Never Set; the GPS sky over Greenbelt at one real moment, no text)
    from folios.essays.e21_satellite_that_never_set import goddard_sky as _sky21
    b21 = _make_canvas(w, h, (14, 20, 34))
    ice21, green21, copper21, blue21 = (230, 233, 238), (110, 208, 176), (232, 120, 88), (110, 142, 190)
    now21 = _sky21()[24]
    for cx21, old21 in ((320.0, False), (w - 320.0, True)):
        cy21, rad21 = h / 2.0, 252.0
        _draw_disc(b21, w, h, cx21, cy21, rad21, (24, 36, 60))
        for ring21 in (rad21, rad21 * 2 / 3, rad21 / 3):
            _draw_ring(b21, w, h, cx21, cy21, ring21, 3.0 if ring21 == rad21 else 1.4, blue21)
        for az21, el21, heard21 in zip(now21[0::3], now21[1::3], now21[2::3]):
            if el21 < 0 and not old21:
                continue
            far21 = rad21 * (1 - abs(el21) / 900.0)
            px21 = cx21 + far21 * math.sin(math.radians(az21))
            py21 = cy21 - far21 * math.cos(math.radians(az21))
            if el21 < 0:
                _draw_ring(b21, w, h, px21, py21, 11.0, 3.4, copper21)
            else:
                _draw_disc(b21, w, h, px21, py21, 11.0, green21 if heard21 else ice21)
    p21_bytes = _encode_png(w, h, b21)
    (PLATES_DIR / "essay21.png").write_bytes(p21_bytes)
    hashes["essay21"] = hashlib.sha256(p21_bytes).hexdigest()[:8]
    # Plate 22 (essay22.png) is a crop of the two real maps in the article, drawn offline from the satellite scene and kept as is.
    p22 = PLATES_DIR / "essay22.png"
    if p22.is_file():
        hashes["essay22"] = hashlib.sha256(p22.read_bytes()).hexdigest()[:8]
    # Plate 23: essay23.png (Fracture, Size Effect & Fatigue-Life Sieves — 3-zone Okabe-Ito zero-text plate)
    b23 = _make_canvas(w, h, stone)
    _fill_rect(b23, w, h, 36, 36, 582, 594, vellum)
    _fill_rect(b23, w, h, 618, 36, 1164, 304, vellum)
    _fill_rect(b23, w, h, 618, 326, 1164, 594, vellum)
    # Left Zone: Inglis-Kirsch K_t(r) = 1 + 2r vs nominal K_t = 1 + elliptical notch flow inset
    lx0, lx1, ly0, ly1 = 76.0, 548.0, 76.0, 556.0
    for gx in range(135, 550, 78):
        _draw_line(b23, w, h, gx, ly0, gx, ly1, 1.0, rule, 0.55)
    for gy in range(136, 556, 84):
        _draw_line(b23, w, h, lx0, gy, lx1, gy, 1.0, rule, 0.55)
    _draw_line(b23, w, h, lx0, ly1, lx1, ly1, 2.4, ink, 0.85)
    _draw_line(b23, w, h, lx0, ly0, lx0, ly1, 2.4, ink, 0.85)
    # Inset elliptical hole schematic: vertical major axis a = 48 perpendicular to horizontal uniaxial tension streamlines
    ecx, ecy = 200.0, 178.0
    for si in range(72):
        th1 = (si / 72.0) * 2.0 * math.pi
        th2 = ((si + 1) / 72.0) * 2.0 * math.pi
        _draw_line(b23, w, h, ecx + 14.0 * math.cos(th1), ecy + 48.0 * math.sin(th1),
                   ecx + 14.0 * math.cos(th2), ecy + 48.0 * math.sin(th2), 3.0, oi_vermillion, 0.90)
    for sy_off in (-58.0, -34.0, 34.0, 58.0):
        prev_fl = None
        for si in range(48):
            xf = 112.0 + (si / 47.0) * 176.0
            dx_f = (xf - ecx) / 26.0
            # Horizontal tension streamlines crowd tightly over the top and bottom tips (y = ecy +/- 48)
            bump = (22.0 if sy_off < 0 else -22.0) * math.exp(-1.4 * dx_f * dx_f)
            yf = ecy + sy_off - bump
            if prev_fl is not None:
                _draw_line(b23, w, h, prev_fl[0], prev_fl[1], xf, yf, 2.0, oi_blue, 0.48)
            prev_fl = (xf, yf)
    # Dashed nominal K_t = 1 baseline & dashed elastic ceiling K_t = 5 (for nominal 1/5)
    def _k20x(rv: float) -> float:
        return lx0 + (rv / 8.0) * (lx1 - lx0)
    def _k20y(ktv: float) -> float:
        return ly1 - (ktv / 18.0) * (ly1 - ly0)
    for si in range(0, 60, 2):
        xa = lx0 + (si / 60.0) * (lx1 - lx0)
        xb = lx0 + ((si + 1) / 60.0) * (lx1 - lx0)
        _draw_line(b23, w, h, xa, _k20y(1.0), xb, _k20y(1.0), 2.4, oi_amber, 0.85)
        _draw_line(b23, w, h, xa, _k20y(5.0), xb, _k20y(5.0), 2.2, oi_green, 0.78)
    # Shade overload wedge between K_t = 1 + 2r and K_t = 5 for r in [2, 8]
    for si in range(48):
        rv = 2.0 + (si / 47.0) * 6.0
        px = _k20x(rv)
        _draw_line(b23, w, h, px, _k20y(1.0 + 2.0 * rv), px, _k20y(5.0), 4.0, oi_vermillion, 0.16)
    _draw_line(b23, w, h, _k20x(0.0), _k20y(1.0), _k20x(8.0), _k20y(17.0), 4.4, oi_blue, 0.96)
    for rv_m, col_m in ((1.0, oi_green), (2.0, oi_amber), (4.0, oi_vermillion)):
        mx, my = _k20x(rv_m), _k20y(1.0 + 2.0 * rv_m)
        _draw_disc(b23, w, h, mx, my, 9.5, vellum)
        _draw_ring(b23, w, h, mx, my, 9.5, 3.2, col_m)
        _draw_disc(b23, w, h, mx, my, 4.2, col_m)

    # Top-Right Zone: Bažant Type-2 Size Effect 1/sqrt(1 + beta) vs strength (1) & LEFM (1/sqrt(beta))
    bx0, bx1, by0, by1 = 648.0, 1134.0, 66.0, 276.0
    _draw_line(b23, w, h, bx0, by1, bx1, by1, 2.2, ink, 0.82)
    _draw_line(b23, w, h, bx0, by0, bx0, by1, 2.2, ink, 0.82)
    def _b20x(bv: float) -> float:
        # log-like spacing over beta in [0.1, 16]
        t_log = (math.log10(bv) - math.log10(0.1)) / (math.log10(16.0) - math.log10(0.1))
        return bx0 + t_log * (bx1 - bx0)
    def _b20y(sv: float) -> float:
        return by1 - (sv / 1.12) * (by1 - by0)
    # Naive piecewise asymptote min(1, 1/sqrt(beta)) dashed amber + shaded knockdown gap
    prev_bz, prev_nv = None, None
    for si in range(96):
        bv = 0.1 * ((160.0) ** (si / 95.0))
        s_bz = 1.0 / math.sqrt(1.0 + bv)
        s_nv = min(1.0, 1.0 / math.sqrt(bv))
        px = _b20x(bv)
        py_bz = _b20y(s_bz)
        py_nv = _b20y(s_nv)
        if si % 2 == 0:
            _draw_line(b23, w, h, px, py_nv, px, py_bz, 3.2, oi_amber, 0.22)
        if prev_bz is not None:
            if si % 3 != 0:
                _draw_line(b23, w, h, prev_nv[0], prev_nv[1], px, py_nv, 2.6, oi_amber, 0.90)
            _draw_line(b23, w, h, prev_bz[0], prev_bz[1], px, py_bz, 4.2, oi_blue, 0.96)
        prev_bz, prev_nv = (px, py_bz), (px, py_nv)
    # Crossover vertical gap at beta = 1 (1.0 -> 0.7071)
    cx1 = _b20x(1.0)
    _draw_line(b23, w, h, cx1, _b20y(1.0), cx1, _b20y(math.sqrt(0.5)), 3.2, oi_vermillion, 0.92)
    for bv_m, col_m in ((0.25, oi_green), (1.0, oi_vermillion), (3.0, oi_blue), (15.0, oi_amber)):
        mx, my = _b20x(bv_m), _b20y(1.0 / math.sqrt(1.0 + bv_m))
        _draw_disc(b23, w, h, mx, my, 8.5, vellum)
        _draw_ring(b23, w, h, mx, my, 8.5, 3.0, col_m)
        _draw_disc(b23, w, h, mx, my, 3.8, col_m)

    # Bottom-Right Zone: Paris m = 4 stress cliff (1/s^4) vs naive linear (1/s) & Feddersen finite-width curve
    px0, px1, py0, py1 = 648.0, 1134.0, 354.0, 566.0
    _draw_line(b23, w, h, px0, py1, px1, py1, 2.2, ink, 0.82)
    _draw_line(b23, w, h, px0, py0, px0, py1, 2.2, ink, 0.82)
    def _p20x(sv: float) -> float:
        return px0 + ((sv - 1.0) / 1.1) * (px1 - px0)
    def _p20y(lv: float) -> float:
        return py1 - (lv / 1.08) * (py1 - py0)
    # 50% life floor horizontal dashed line
    for si in range(0, 52, 2):
        xa = px0 + (si / 52.0) * (px1 - px0)
        xb = px0 + ((si + 1) / 52.0) * (px1 - px0)
        _draw_line(b23, w, h, xa, _p20y(0.5), xb, _p20y(0.5), 2.0, ink, 0.45)
    prev_m4, prev_lin, prev_fed = None, None, None
    fed_scale = 8.05935 / 9.0
    for si in range(96):
        sv = 1.0 + (si / 95.0) * 1.10
        l_m4 = 1.0 / (sv ** 4)
        l_fed = fed_scale / (sv ** 4)
        l_lin = 1.0 / sv
        px = _p20x(sv)
        py_m4, py_fed, py_lin = _p20y(l_m4), _p20y(l_fed), _p20y(l_lin)
        if si % 2 == 0:
            _draw_line(b23, w, h, px, py_lin, px, py_m4, 3.0, oi_vermillion, 0.18)
        if prev_m4 is not None:
            if si % 3 != 0:
                _draw_line(b23, w, h, prev_lin[0], prev_lin[1], px, py_lin, 2.4, oi_amber, 0.88)
            _draw_line(b23, w, h, prev_fed[0], prev_fed[1], px, py_fed, 3.0, oi_green, 0.88)
            _draw_line(b23, w, h, prev_m4[0], prev_m4[1], px, py_m4, 4.2, oi_vermillion, 0.96)
        prev_m4, prev_lin, prev_fed = (px, py_m4), (px, py_lin), (px, py_fed)
    # Mark s = 1.25 vertical cliff (80% linear vs 40.96% m=4)
    sx125 = _p20x(1.25)
    _draw_line(b23, w, h, sx125, _p20y(0.80), sx125, _p20y(256.0 / 625.0), 3.2, oi_vermillion, 0.95)
    for sv_m, lv_m, col_m in ((1.0, 1.0, oi_green), (1.25, 256.0 / 625.0, oi_vermillion), (2.0, 1.0 / 16.0, oi_blue)):
        mx, my = _p20x(sv_m), _p20y(lv_m)
        _draw_disc(b23, w, h, mx, my, 8.5, vellum)
        _draw_ring(b23, w, h, mx, my, 8.5, 3.0, col_m)
        _draw_disc(b23, w, h, mx, my, 3.8, col_m)

    p23_bytes = _encode_png(w, h, b23)
    (PLATES_DIR / "essay23.png").write_bytes(p23_bytes)
    hashes["essay23"] = hashlib.sha256(p23_bytes).hexdigest()[:8]

    # Plate 24: essay24.png (Capillary Pressure, Washburn Crossover & Kelvin Hysteresis — 3-zone Okabe-Ito zero-text plate)
    from folios.essays.e24_capillary_wicking_kelvin_hysteresis_sieve import (
        find_wide_narrow_crossover as _cross24,
        solve_washburn_gravity_u as _u24,
    )
    b24 = _make_canvas(w, h, stone)
    _fill_rect(b24, w, h, 36, 36, 582, 594, vellum)
    _fill_rect(b24, w, h, 618, 36, 1164, 304, vellum)
    _fill_rect(b24, w, h, 618, 326, 1164, 594, vellum)
    # Left Zone: Wide (rho_w = 1, blue) vs. Quarter-Radius (rho_n = 1/4, green) gravity-restrained race on log10(t_tilde) in [-1.5, 2.35]
    # Plus two-tube glass capillary inset at upper-left showing wide low meniscus vs. narrow high meniscus
    lx0, lx1, ly0, ly1 = 76.0, 548.0, 76.0, 556.0
    for gx in range(135, 550, 78):
        _draw_line(b24, w, h, gx, ly0, gx, ly1, 1.0, rule, 0.55)
    for gy in range(136, 556, 84):
        _draw_line(b24, w, h, lx0, gy, lx1, gy, 1.0, rule, 0.55)
    _draw_line(b24, w, h, lx0, ly1, lx1, ly1, 2.4, ink, 0.85)
    _draw_line(b24, w, h, lx0, ly0, lx0, ly1, 2.4, ink, 0.85)
    # Tube inset (top-left of Left Zone): water reservoir + wide tube (low climb) + narrow tube (4x high climb)
    _fill_rect(b24, w, h, 100, 224, 240, 260, oi_blue, 0.24)
    _draw_line(b24, w, h, 100.0, 224.0, 240.0, 224.0, 2.2, oi_blue, 0.85)
    # Wide tube walls & water column
    _fill_rect(b24, w, h, 118, 190, 158, 224, oi_blue, 0.42)
    _draw_line(b24, w, h, 118.0, 96.0, 118.0, 244.0, 2.4, ink, 0.78)
    _draw_line(b24, w, h, 158.0, 96.0, 158.0, 244.0, 2.4, ink, 0.78)
    # Concave meniscus arc in wide tube
    for si in range(16):
        u1 = si / 16.0
        u2 = (si + 1) / 16.0
        x1m = 118.0 + u1 * 40.0
        x2m = 118.0 + u2 * 40.0
        y1m = 190.0 + 7.0 * math.sin(math.pi * u1)
        y2m = 190.0 + 7.0 * math.sin(math.pi * u2)
        _draw_line(b24, w, h, x1m, y1m, x2m, y2m, 2.8, oi_blue, 0.95)
    # Narrow tube walls & 4x higher water column
    _fill_rect(b24, w, h, 194, 114, 208, 224, oi_green, 0.48)
    _draw_line(b24, w, h, 194.0, 96.0, 194.0, 244.0, 2.4, ink, 0.78)
    _draw_line(b24, w, h, 208.0, 96.0, 208.0, 244.0, 2.4, ink, 0.78)
    _draw_line(b24, w, h, 194.0, 114.0, 208.0, 114.0, 3.0, oi_green, 0.95)

    def _c24_tx(tv: float) -> float:
        lt = (math.log10(tv) - (-1.5)) / (2.35 - (-1.5))
        return lx0 + max(0.0, min(1.0, lt)) * (lx1 - lx0)

    def _c24_hy(hv: float) -> float:
        return ly1 - (hv / 4.25) * (ly1 - ly0)

    # Dashed h_eq ceilings at h = 1.0 (wide) and h = 4.0 (narrow)
    for si in range(0, 60, 2):
        xa = lx0 + (si / 60.0) * (lx1 - lx0)
        xb = lx0 + ((si + 1) / 60.0) * (lx1 - lx0)
        _draw_line(b24, w, h, xa, _c24_hy(1.0), xb, _c24_hy(1.0), 1.8, oi_blue, 0.45)
        _draw_line(b24, w, h, xa, _c24_hy(4.0), xb, _c24_hy(4.0), 1.8, oi_green, 0.45)
    prev_w24, prev_n24 = None, None
    for si in range(120):
        lt = -1.5 + (si / 119.0) * 3.85
        tv = 10.0 ** lt
        hw = _u24(tv)
        hn = 4.0 * _u24(tv / 64.0)
        px = _c24_tx(tv)
        pyw, pyn = _c24_hy(hw), _c24_hy(hn)
        if si % 2 == 0:
            col_sh = oi_blue if hw > hn else oi_green
            _draw_line(b24, w, h, px, pyw, px, pyn, 3.0, col_sh, 0.14)
        if prev_w24 is not None:
            _draw_line(b24, w, h, prev_w24[0], prev_w24[1], px, pyw, 4.2, oi_blue, 0.96)
            _draw_line(b24, w, h, prev_n24[0], prev_n24[1], px, pyn, 4.2, oi_green, 0.96)
        prev_w24, prev_n24 = (px, pyw), (px, pyn)
    cr24 = _cross24(0.25)
    cx24, cy24 = _c24_tx(cr24["t_cross"]), _c24_hy(cr24["h_cross"])
    _draw_line(b24, w, h, cx24, ly0 + 24.0, cx24, ly1, 2.2, oi_vermillion, 0.65)
    _draw_disc(b24, w, h, cx24, cy24, 10.0, vellum)
    _draw_ring(b24, w, h, cx24, cy24, 10.0, 3.4, oi_vermillion)
    _draw_disc(b24, w, h, cx24, cy24, 4.4, oi_vermillion)

    # Top-Right Zone: Opposing Pull (1/rho_r, vermillion, clipped at 4.5) vs. Early Speed (sqrt(rho_r), blue) crossing at (1, 1)
    tx0, tx1, ty0, ty1 = 648.0, 1134.0, 66.0, 276.0
    _draw_line(b24, w, h, tx0, ty1, tx1, ty1, 2.2, ink, 0.82)
    _draw_line(b24, w, h, tx0, ty0, tx0, ty1, 2.2, ink, 0.82)
    def _t24x(rv: float) -> float:
        return tx0 + ((rv - 0.22) / (1.50 - 0.22)) * (tx1 - tx0)
    def _t24y(yv: float) -> float:
        return ty1 - (min(4.5, yv) / 4.5) * (ty1 - ty0)
    prev_p24, prev_s24 = None, None
    for si in range(96):
        rv = 0.23 + (si / 95.0) * 1.27
        pv = min(4.5, 1.0 / rv)
        sv = math.sqrt(rv)
        px = _t24x(rv)
        pyp, pys = _t24y(pv), _t24y(sv)
        if si % 2 == 0 and rv < 1.0:
            _draw_line(b24, w, h, px, pyp, px, pys, 3.0, oi_vermillion, 0.14)
        if prev_p24 is not None:
            _draw_line(b24, w, h, prev_p24[0], prev_p24[1], px, pyp, 4.0, oi_vermillion, 0.96)
            _draw_line(b24, w, h, prev_s24[0], prev_s24[1], px, pys, 4.0, oi_blue, 0.96)
        prev_p24, prev_s24 = (px, pyp), (px, pys)
    # Vertical spread at rho_r = 0.25 (pull 4.0 vs speed 0.5) and crossing dot at (1.0, 1.0)
    qx24 = _t24x(0.25)
    _draw_line(b24, w, h, qx24, _t24y(4.0), qx24, _t24y(0.5), 3.0, oi_amber, 0.92)
    for rv_m, yv_m, col_m in ((0.25, 4.0, oi_vermillion), (0.25, 0.5, oi_blue), (1.0, 1.0, oi_green)):
        mx, my = _t24x(rv_m), _t24y(yv_m)
        _draw_disc(b24, w, h, mx, my, 8.5, vellum)
        _draw_ring(b24, w, h, mx, my, 8.5, 3.0, col_m)
        _draw_disc(b24, w, h, mx, my, 3.8, col_m)

    # Bottom-Right Zone: Cohan Hysteresis RH_evap = RH_cond^2 (blue) vs reversible RH_evap = RH_cond (amber dashed)
    hx0, hx1, hy0, hy1 = 648.0, 1134.0, 354.0, 566.0
    _draw_line(b24, w, h, hx0, hy1, hx1, hy1, 2.2, ink, 0.82)
    _draw_line(b24, w, h, hx0, hy0, hx0, hy1, 2.2, ink, 0.82)
    def _h24x(xv: float) -> float:
        return hx0 + xv * (hx1 - hx0)
    def _h24y(yv: float) -> float:
        return hy1 - yv * (hy1 - hy0)
    prev_ev, prev_rv = None, None
    for si in range(96):
        xv = si / 95.0
        px = _h24x(xv)
        py_rv = _h24y(xv)
        py_ev = _h24y(xv * xv)
        if si % 2 == 0 and 0.05 < xv < 0.98:
            _draw_line(b24, w, h, px, py_rv, px, py_ev, 3.2, oi_blue, 0.16)
        if prev_ev is not None:
            if si % 3 != 0:
                _draw_line(b24, w, h, prev_rv[0], prev_rv[1], px, py_rv, 2.6, oi_amber, 0.90)
            _draw_line(b24, w, h, prev_ev[0], prev_ev[1], px, py_ev, 4.2, oi_blue, 0.96)
        prev_ev, prev_rv = (px, py_ev), (px, py_rv)
    # Maximum hysteresis gap bar at x = 0.5 (from 0.50 down to 0.25) and 80% -> 64% benchmark
    _draw_line(b24, w, h, _h24x(0.50), _h24y(0.50), _h24x(0.50), _h24y(0.25), 3.6, oi_vermillion, 0.95)
    _draw_line(b24, w, h, _h24x(0.80), _h24y(0.80), _h24x(0.80), _h24y(0.64), 3.0, oi_green, 0.90)
    for xv_m, yv_m, col_m in ((0.50, 0.25, oi_vermillion), (0.50, 0.50, oi_amber), (0.80, 0.64, oi_green)):
        mx, my = _h24x(xv_m), _h24y(yv_m)
        _draw_disc(b24, w, h, mx, my, 8.5, vellum)
        _draw_ring(b24, w, h, mx, my, 8.5, 3.0, col_m)
        _draw_disc(b24, w, h, mx, my, 3.8, col_m)

    p24_bytes = _encode_png(w, h, b24)
    (PLATES_DIR / "essay24.png").write_bytes(p24_bytes)
    hashes["essay24"] = hashlib.sha256(p24_bytes).hexdigest()[:8]

    # Plate 25: essay25.png (The Formula Where Humid Air Cools a Wet Cloth; drawn from ES.25 equations at -10 C, zero text)
    from folios.essays.e25_humid_air_cools_wet_cloth import (
        wet_bulb as _wb25,
        wet_bulb_ice as _wbi25,
        wet_bulb_stull as _wbs25,
    )
    b25 = _make_canvas(w, h, (16, 25, 38))
    ice25, copper25, teal25, slate25, amber25 = (232, 236, 241), (218, 112, 78), (94, 198, 174), (118, 146, 178), (236, 176, 84)
    # Left panel: stylized thermometer bulb with mist droplets & evaporation waves (pure geometry)
    bx25, by25 = 248.0, 420.0
    _draw_line(b25, w, h, bx25, 118.0, bx25, by25, 22.0, (44, 62, 86), 1.0)
    _draw_line(b25, w, h, bx25, 210.0, bx25, by25, 10.0, teal25, 1.0)
    _draw_disc(b25, w, h, bx25, by25, 42.0, (44, 62, 86), 1.0)
    _draw_disc(b25, w, h, bx25, by25, 30.0, teal25, 1.0)
    _draw_ring(b25, w, h, bx25, by25, 56.0, 4.0, ice25, 0.72)
    for ring_r in (78.0, 106.0, 134.0):
        _draw_ring(b25, w, h, bx25, by25, ring_r, 2.0, slate25, 0.34)
    # Right panel: Tw(RH) at T = -10 C, P = 1013.25 hPa, RH 5%..100%, Tw in [-13.5..-9.4 C]
    px0, px1, py0, py1 = 500.0, 1136.0, 88.0, 548.0
    def _p25x(rh_v: float) -> float:
        return px0 + ((rh_v - 5.0) / 95.0) * (px1 - px0)
    def _p25y(tw_v: float) -> float:
        return py1 - ((tw_v - (-13.5)) / 4.1) * (py1 - py0)
    # Shaded band where Stull slides downwards (14% to 46% RH)
    _fill_rect(b25, w, h, int(_p25x(14.0)), int(py0), int(_p25x(46.0)), int(py1), copper25, 0.14)
    _draw_line(b25, w, h, px0, py1, px1, py1, 2.4, ice25, 0.85)
    _draw_line(b25, w, h, px0, py0, px0, py1, 2.4, ice25, 0.85)
    # Dashed T = -10 C air-temperature ceiling
    y_air25 = _p25y(-10.0)
    for dx25 in range(int(px0), int(px1), 22):
        _draw_line(b25, w, h, float(dx25), y_air25, float(min(dx25 + 11, int(px1))), y_air25, 2.0, slate25, 0.65)
    # Curves: ice-bulb (amber thin), Stull (copper), liquid enthalpy balance (ice/light)
    for fn25, col25, lw25 in ((_wbi25, amber25, 2.8), (_wbs25, copper25, 5.4), (_wb25, ice25, 5.4)):
        prev25 = None
        for i25 in range(191):
            rh_v = 5.0 + 95.0 * i25 / 190.0
            pt25 = (_p25x(rh_v), _p25y(fn25(-10.0, rh_v)))
            if prev25 is not None:
                _draw_line(b25, w, h, prev25[0], prev25[1], pt25[0], pt25[1], lw25, col25, 1.0)
            prev25 = pt25
    # Highlight markers at Stull local peak (14%) and trough (46%)
    for rh_m in (14.0, 46.0):
        _draw_disc(b25, w, h, _p25x(rh_m), _p25y(_wbs25(-10.0, rh_m)), 10.0, amber25, 1.0)
        _draw_disc(b25, w, h, _p25x(rh_m), _p25y(_wb25(-10.0, rh_m)), 9.0, teal25, 1.0)
    p25_bytes = _encode_png(w, h, b25)
    (PLATES_DIR / "essay25.png").write_bytes(p25_bytes)
    hashes["essay25"] = hashlib.sha256(p25_bytes).hexdigest()[:8]

    # Plate 26: essay26.png (The Formula Where Stronger Wind Feels Warmer; drawn from ES.26 equations at -20 C, zero text)
    from folios.essays.e26_stronger_wind_feels_warmer import (
        wcet_cylinder as _wc26,
        wcet_nws_clamped as _wn26,
        wcet_siple as _ws26,
    )
    b26 = _make_canvas(w, h, (14, 23, 36))
    ice26, copper26, teal26, slate26, amber26 = (232, 238, 245), (218, 112, 78), (94, 198, 174), (118, 146, 178), (236, 176, 84)
    # Left panel: cylinder cross-section facing horizontal wind streamlines (pure geometry)
    cx26, cy26 = 256.0, 324.0
    for sy26 in (148.0, 210.0, 268.0, 324.0, 380.0, 438.0, 500.0):
        _draw_line(b26, w, h, 52.0, sy26, 152.0, sy26, 3.0, slate26, 0.45)
    _draw_ring(b26, w, h, cx26, cy26, 108.0, 3.0, slate26, 0.35)
    _draw_disc(b26, w, h, cx26, cy26, 84.0, (44, 62, 86), 1.0)
    _draw_disc(b26, w, h, cx26, cy26, 56.0, copper26, 0.85)
    _draw_ring(b26, w, h, cx26, cy26, 84.0, 6.0, teal26, 0.92)
    # Right panel: WCT(v) at T = -20 C, v in [0..55 m/s], WCT in [-56..+10 C]
    px0, px1, py0, py1 = 480.0, 1144.0, 82.0, 552.0
    def _p26x(v_ms: float) -> float:
        return px0 + (v_ms / 55.0) * (px1 - px0)
    def _p26y(t_val: float) -> float:
        return py1 - ((t_val - (-56.0)) / 66.0) * (py1 - py0)
    # Shaded turnaround region beyond v = 25 m/s where Siple & Passel warms up
    _fill_rect(b26, w, h, int(_p26x(25.0)), int(py0), int(px1), int(py1), copper26, 0.13)
    _draw_line(b26, w, h, px0, py1, px1, py1, 2.4, ice26, 0.85)
    _draw_line(b26, w, h, px0, py0, px0, py1, 2.4, ice26, 0.85)
    # Vertical dashed turnaround guide at v = 25 m/s
    x_25 = _p26x(25.0)
    for dy26 in range(int(py0), int(py1), 22):
        _draw_line(b26, w, h, x_25, float(dy26), x_25, float(min(dy26 + 11, int(py1))), 2.2, amber26, 0.72)
    # Horizontal dashed air temperature ceiling T = -20 C
    y_air26 = _p26y(-20.0)
    for dx26 in range(int(px0), int(px1), 22):
        _draw_line(b26, w, h, float(dx26), y_air26, float(min(dx26 + 11, int(px1))), y_air26, 2.0, slate26, 0.65)
    # Curves: NWS 2001 (amber dashed-like thin), Siple & Passel (copper), two-resistance cylinder (ice/light)
    for fn26, col26, lw26 in ((_wn26, amber26, 2.8), (_ws26, copper26, 5.4), (_wc26, ice26, 5.4)):
        prev26 = None
        for i26 in range(221):
            v_ms = 55.0 * i26 / 220.0
            pt26 = (_p26x(v_ms), _p26y(fn26(-20.0, v_ms)))
            if prev26 is not None:
                _draw_line(b26, w, h, prev26[0], prev26[1], pt26[0], pt26[1], lw26, col26, 1.0)
            prev26 = pt26
    # Markers at 9 m/s, 25 m/s peak, and 49 m/s symmetric twin
    for v_m in (9.0, 25.0, 49.0):
        _draw_disc(b26, w, h, _p26x(v_m), _p26y(_ws26(-20.0, v_m)), 10.0, amber26, 1.0)
        _draw_disc(b26, w, h, _p26x(v_m), _p26y(_wc26(-20.0, v_m)), 9.0, teal26, 1.0)
    p26_bytes = _encode_png(w, h, b26)
    (PLATES_DIR / "essay26.png").write_bytes(p26_bytes)
    hashes["essay26"] = hashlib.sha256(p26_bytes).hexdigest()[:8]
    return hashes


def plate_hash(plate_slug: str) -> str:
    p = PLATES_DIR / f"{plate_slug}.png"
    return hashlib.sha256(p.read_bytes()).hexdigest()[:8] if p.is_file() else "00000000"


# ---------------------------------------------------------------------------
# Interactive SVG Instruments for ES.01, ES.02, ES.03
# ---------------------------------------------------------------------------

def render_instrument(essay: dict, is_es: bool = False) -> str:
    kind = _instrument_kind(essay)
    if kind == "mesoscopic":
        svg_aria = (
            "Comparación logarítmica de tasa colisional de helio en onda corta, tasa dipolar de fotones térmicos y fracción de difusión de Ogston en hidrogel"
            if is_es
            else "Logarithmic bar comparison of short-wavelength helium collision rate, dipole black-body photon localization rate, and Ogston hydrogel diffusion fraction"
        )
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="mesoscopic" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Cross-Scale Observatory · ES.01" data-es="Observatorio Interactivo entre Escalas · ES.01">Interactive Cross-Scale Observatory · ES.01</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Vacuum Decoherence (0.5–20 K) vs. Hydrogel Hindered Diffusion (310 K)" data-es="Decoherencia en Vacío (0.5–20 K) frente a Difusión Impedida en Hidrogel (310 K)">Vacuum Decoherence (0.5–20 K) vs. Hydrogel Hindered Diffusion (310 K)</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 250" role="img" aria-label="{svg_aria}">
          <rect x="8" y="8" width="544" height="234" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="40" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="1 · He Collisional Rate Γ_gas (short-λ saturated, 10⁻¹²–10¹⁰ s⁻¹)" data-es="1 · Tasa Colisional de He Γ_gas (onda corta saturada, 10⁻¹²–10¹⁰ s⁻¹)">1 · He Collisional Rate Γ_gas (short-λ saturated, 10⁻¹²–10¹⁰ s⁻¹)</text>
          <rect x="24" y="50" width="240" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="gas" x="24" y="50" width="107.0" height="18" rx="4" fill="var(--tp-prussian)"/>
          <text data-cs-read="gammagas" x="278" y="64" fill="var(--tp-ink)" font-family="monospace" font-size="13">6.40e-3 s⁻¹</text>

          <text x="24" y="114" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="2 · Scattered Photon Rate Γ_ph (long-λ R⁶T⁹Δx², 10⁻¹²–10¹⁰ s⁻¹)" data-es="2 · Fotones Térmicos Γ_ph (onda larga R⁶T⁹Δx², 10⁻¹²–10¹⁰ s⁻¹)">2 · Scattered Photon Rate Γ_ph (long-λ R⁶T⁹Δx², 10⁻¹²–10¹⁰ s⁻¹)</text>
          <rect x="24" y="124" width="240" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="phot" x="24" y="124" width="97.7" height="18" rx="4" fill="var(--tp-minium)"/>
          <text data-cs-read="gammaphot" x="278" y="138" fill="var(--tp-ink)" font-family="monospace" font-size="13">8.94e-4 s⁻¹</text>

          <text x="24" y="186" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="3 · 310 K Nanoparticle Mobility D_eff / D₀ (100 nm sphere in mesh ξ)" data-es="3 · Movilidad de Nanopartícula a 310 K D_eff / D₀ (esfera de 100 nm en malla ξ)">3 · 310 K Nanoparticle Mobility D_eff / D₀ (100 nm sphere in mesh ξ)</text>
          <rect x="24" y="196" width="240" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="gel" x="24" y="196" width="137.5" height="18" rx="4" fill="var(--tp-verdigris)"/>
          <text data-cs-read="deff" x="278" y="210" fill="var(--tp-ink)" font-family="monospace" font-size="13" data-en="3.77 µm²/s (57.3% of D₀)" data-es="3.77 µm²/s (57.3% de D₀)">3.77 µm²/s (57.3% of D₀)</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Vacuum gas pressure log₁₀(P / Pa)" data-es="Presión de gas en vacío log₁₀(P / Pa)">Vacuum gas pressure log₁₀(P / Pa)</span>
            <strong data-cs-read="logp">10^-15.0 Pa</strong>
            <input type="range" min="-17" max="-11" step="0.5" value="-15" data-cs-input="logp">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Ambient vacuum bath temperature T (K)" data-es="Temperatura del baño en vacío T (K)">Ambient vacuum bath temperature T (K)</span>
            <strong data-cs-read="temp">4.0 K</strong>
            <input type="range" min="0.5" max="20" step="0.5" value="4.0" data-cs-input="temp">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Diamond superposition split Δx (µm)" data-es="Separación de superposición Δx (µm)">Diamond superposition split Δx (µm)</span>
            <strong data-cs-read="split">100 µm</strong>
            <input type="range" min="10" max="250" step="10" value="100" data-cs-input="split">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="310 K polymer/mucin mesh spacing ξ (nm)" data-es="Espaciamiento de malla polimérica a 310 K ξ (nm)">310 K polymer/mucin mesh spacing ξ (nm)</span>
            <strong data-cs-read="mesh">120 nm</strong>
            <input type="range" min="60" max="350" step="10" value="120" data-cs-input="mesh">
          </label>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Planted Regime Defect" data-es="Alternar Defecto de Régimen Plantado">Toggle Planted Regime Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "epistemic":
        svg_aria = (
            "Comparación de cuatro niveles epistémicos: MEDIDO, DERIVADO (NO MEDIDO), PROPUESTO y ABIERTO / COORDENADAS NO RESUELTAS"
            if is_es
            else "Four-tier epistemic provenance comparison: MEASURED, DERIVED (NOT MEASURED), PROPOSED, and OPEN / UNRESOLVED COORDINATES"
        )
        grp_aria = "Seleccionar caso científico" if is_es else "Select scientific claim case"
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="epistemic" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Epistemic Lattice &amp; Mutation Inspector · ES.02" data-es="Inspector Interactivo de Celosía Epistémica y Mutaciones · ES.02">Interactive Epistemic Lattice &amp; Mutation Inspector · ES.02</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Why Calculation Precision Never Substitutes for a Missing Measurement" data-es="Por Qué la Precisión de Cálculo Nunca Sustituye una Medición Ausente">Why Calculation Precision Never Substitutes for a Missing Measurement</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 300" role="img" aria-label="{svg_aria}">
          <rect x="8" y="8" width="544" height="284" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <rect data-ep-highlight x="20" y="108" width="520" height="44" rx="8" fill="var(--tp-prussian-soft)" stroke="var(--tp-prussian)" stroke-width="2"/>
          <text x="36" y="68" fill="var(--tp-ink)" font-size="13" font-weight="700" data-en="MEASURED · ≥ 2 independent collaborations, peer-reviewed, &gt; 24 months" data-es="MEDIDO · ≥ 2 colaboraciones independientes, revisado por pares, &gt; 24 meses">MEASURED · ≥ 2 independent collaborations, peer-reviewed, &gt; 24 months</text>
          <text x="36" y="134" fill="var(--tp-prussian)" font-size="13" font-weight="700" data-en="DERIVED (NOT MEASURED) · Exact math from a named MEASURED parent row" data-es="DERIVADO (NO MEDIDO) · Álgebra exacta desde una fila madre MEDIDA">DERIVED (NOT MEASURED) · Exact math from a named MEASURED parent row</text>
          <text x="36" y="198" fill="var(--tp-sienna)" font-size="13" font-weight="700" data-en="PROPOSED · Unbuilt apparatus or preprint ceiling (never promoted by algebra)" data-es="PROPUESTO · Aparato no construido o preimpresión (nunca promovido por álgebra)">PROPOSED · Unbuilt apparatus or preprint ceiling (never promoted by algebra)</text>
          <text x="36" y="262" fill="var(--tp-minium)" font-size="13" font-weight="700" data-en="OPEN / UNRESOLVED · Active dispute or disordered cryo-EM density left blank" data-es="ABIERTO / NO RESUELTO · Disputa activa o densidad crio-EM desordenada en blanco">OPEN / UNRESOLVED · Active dispute or disordered cryo-EM density left blank</text>
        </svg>
        <div class="tp-essay-controls">
          <div class="tp-essay-btn-stack" role="group" aria-label="{grp_aria}">
            <button type="button" class="tp-cta" data-ep-case="derived_recast" aria-pressed="true" data-en="T.05 Fourier–Bessel σ ≤ 33 µm Recast" data-es="Recast T.05 Fourier–Bessel σ ≤ 33 µm">T.05 Fourier–Bessel σ ≤ 33 µm Recast</button>
            <button type="button" class="tp-cta" data-ep-case="cryo_rdomain" aria-pressed="false" data-en="Cryo-EM 5UAK/6MSM Unmodeled R-Domain" data-es="Dominio R No Resuelto en Crio-EM 5UAK/6MSM">Cryo-EM 5UAK/6MSM Unmodeled R-Domain</button>
            <button type="button" class="tp-cta" data-ep-case="bmv_witness" aria-pressed="false" data-en="2017 BMV 10⁻¹⁴ kg Entanglement Witness" data-es="Testigo BMV 2017 de 10⁻¹⁴ kg">2017 BMV 10⁻¹⁴ kg Entanglement Witness</button>
            <button type="button" class="tp-cta" data-ep-case="eotwash_law" aria-pressed="false" data-en="52 µm Sub-Millimetre Inverse-Square Law" data-es="Ley del Inverso del Cuadrado a 52 µm">52 µm Sub-Millimetre Inverse-Square Law</button>
          </div>
          <div class="tp-essay-readout-box">
            <div><span data-en="Assigned Badge:" data-es="Etiqueta Asignada:">Assigned Badge:</span> <strong data-cs-read="badge" data-en="DERIVED (NOT MEASURED)" data-es="DERIVADO (NO MEDIDO)">DERIVED (NOT MEASURED)</strong></div>
            <div><strong data-cs-read="parent" data-en="Parent: T05-LEE2020 (52 µm Eöt-Wash inverse-square data)" data-es="Fila madre: T05-LEE2020 (datos Eöt-Wash a 52 µm)">Parent: T05-LEE2020 (52 µm Eöt-Wash inverse-square data)</strong></div>
            <div><span data-en="Mutation Gate:" data-es="Compuerta de Mutación:">Mutation Gate:</span> <strong data-cs-read="mutants" data-en="8/8 mutants killed (PASS)" data-es="8/8 mutantes eliminados (PASA)">8/8 mutants killed (PASS)</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Lax Prose Mode (Disable Parent Gate)" data-es="Alternar Modo Laxo (Apagar Compuerta Madre)">Toggle Lax Prose Mode (Disable Parent Gate)</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "kinematic":
        svg_aria = (
            "Comparación rango-nulidad de modos blandos en celosía cúbica, modos no locales en su(4) y deriva de negatividad BMV"
            if is_es
            else "Rank-nullity comparison of cubic space-frame floppy modes, su(4) non-local zero-modes, and BMV entanglement negativity drift"
        )
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="kinematic" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Rank–Nullity &amp; Microcausality Observatory · ES.04" data-es="Observatorio Interactivo de Rango-Nulidad y Microcausalidad · ES.04">Interactive Rank–Nullity &amp; Microcausality Observatory · ES.04</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Cubic Space-Frame Bracing (3V − 6 − E) vs. su(4) Microcausality Locking" data-es="Arriostramiento de Celosía Cúbica (3V − 6 − E) frente al Bloqueo de Microcausalidad en su(4)">Cubic Space-Frame Bracing (3V − 6 − E) vs. su(4) Microcausality Locking</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 250" role="img" aria-label="{svg_aria}">
          <rect x="8" y="8" width="544" height="234" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="40" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="1 · 3D Cubic Truss Shear Zero-Modes (V = 8, E = 12 + braces)" data-es="1 · Modos Blandos de Corte en Celosía Cúbica 3D (V = 8, E = 12 + diagonales)">1 · 3D Cubic Truss Shear Zero-Modes (V = 8, E = 12 + braces)</text>
          <rect x="24" y="50" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="truss" x="24" y="50" width="8.0" height="18" rx="4" fill="var(--tp-prussian)"/>
          <text data-cs-read="trussmodes" x="268" y="64" fill="var(--tp-ink)" font-family="monospace" font-size="13" data-en="0 floppy · 0 self-stress" data-es="0 blandos · 0 autotensión">0 floppy · 0 self-stress</text>

          <text x="24" y="114" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="2 · su(4) Unpinned Cartan–Weyl σ_i ⊗ σ_j Modes (dim 15 = 6 local + 9 non-local)" data-es="2 · Modos Cartan–Weyl σ_i ⊗ σ_j Libres en su(4) (dim 15 = 6 locales + 9 no locales)">2 · su(4) Unpinned Cartan–Weyl σ_i ⊗ σ_j Modes (dim 15 = 6 local + 9 non-local)</text>
          <rect x="24" y="124" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="su4" x="24" y="124" width="8.0" height="18" rx="4" fill="var(--tp-verdigris)"/>
          <text data-cs-read="su4modes" x="268" y="138" fill="var(--tp-ink)" font-family="monospace" font-size="13" data-en="0 free non-local (local kernel = 6)" data-es="0 no locales libres (núcleo local = 6)">0 free non-local (local kernel = 6)</text>

          <text x="24" y="186" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="3 · Two-Mass BMV Negativity Gauge Drift ΔN under Allowed Algebra" data-es="3 · Deriva de Calibre de Negatividad BMV ΔN bajo el Álgebra Permitida">3 · Two-Mass BMV Negativity Gauge Drift ΔN under Allowed Algebra</text>
          <rect x="24" y="196" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="drift" x="24" y="196" width="8.0" height="18" rx="4" fill="var(--tp-minium)"/>
          <text data-cs-read="bmvdrift" x="268" y="210" fill="var(--tp-ink)" font-family="monospace" font-size="13" data-en="ΔN = 0.000 (N = 0.078 invariant)" data-es="ΔN = 0.000 (N = 0.078 invariante)">ΔN = 0.000 (N = 0.078 invariant)</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Diagonal shear braces on cubic frame" data-es="Diagonales de corte en celosía cúbica">Diagonal shear braces on cubic frame</span>
            <strong data-cs-read="braces">6 / 6</strong>
            <input type="range" min="0" max="7" step="1" value="6" data-cs-input="braces">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Pinned spatial microcausality commutators [A_A, A_B] = 0" data-es="Conmutadores espaciales fijados [A_A, A_B] = 0">Pinned spatial microcausality commutators [A_A, A_B] = 0</span>
            <strong data-cs-read="pinrank">9 / 9</strong>
            <input type="range" min="0" max="9" step="1" value="9" data-cs-input="pinrank">
          </label>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Non-Local su(4) Refactorization Defect" data-es="Alternar Defecto de Refactorización No Local en su(4)">Toggle Non-Local su(4) Refactorization Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "island_page":
        svg_aria = (
            "Comparación en nats entre la curva unitaria QES de Page, la línea de grano grueso sin vestido gravitatorio y el costo KL de Doob"
            if is_es
            else "Comparison in nats of the unitary QES Page tent, the undressed subalgebra coarse-graining line, and the Doob KL post-selection cost"
        )
        grp_aria = "Seleccionar régimen de horizonte o barrera" if is_es else "Select horizon or barrier regime"
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="island_page" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Page-Curve &amp; Doob Survival Observatory · ES.05" data-es="Observatorio Interactivo de Curva de Page y Supervivencia de Doob · ES.05">Interactive Page-Curve &amp; Doob Survival Observatory · ES.05</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Unitary QES Saddle Switch vs. Subalgebra Blinders vs. Doob Post-Selection Cost" data-es="Cambio de Silla QES Unitario frente a Subálgebra Restringida y Costo de Doob">Unitary QES Saddle Switch vs. Subalgebra Blinders vs. Doob Post-Selection Cost</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 260" role="img" aria-label="{svg_aria}">
          <rect x="8" y="8" width="544" height="244" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <line x1="64" y1="224" x2="496" y2="224" stroke="var(--tp-ink)" stroke-width="1.5"/>
          <line x1="64" y1="44" x2="64" y2="224" stroke="var(--tp-ink)" stroke-width="1.5"/>
          <line x1="64" y1="224" x2="496" y2="44" stroke="var(--tp-minium)" stroke-width="2.2" stroke-dasharray="6 4"/>
          <polyline points="64,224 280,134 496,224" fill="none" stroke="var(--tp-prussian)" stroke-width="3.4"/>
          <circle data-ip-point cx="280.0" cy="134.0" r="8.5" fill="var(--tp-verdigris)" stroke="var(--tp-vellum)" stroke-width="2.5"/>
          <text x="76" y="34" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="Entropy S(k) in nats · Solid: QES min(k, 6−k) ln 2 · Dashed: Undressed k ln 2" data-es="Entropía S(k) en nats · Sólida: QES mín(k, 6−k) ln 2 · Guiones: Sin vestido k ln 2">Entropy S(k) in nats · Solid: QES min(k, 6−k) ln 2 · Dashed: Undressed k ln 2</text>
          <text x="64" y="242" fill="var(--tp-ink)" font-size="11">k = 0</text>
          <text x="266" y="242" fill="var(--tp-ink)" font-size="11">k = 3</text>
          <text x="476" y="242" fill="var(--tp-ink)" font-size="11">k = 6</text>
        </svg>
        <div class="tp-essay-controls">
          <div class="tp-essay-btn-stack" role="group" aria-label="{grp_aria}">
            <button type="button" class="tp-cta" data-ip-mode="qes_unitary" aria-pressed="true" data-en="1 · Unitary QES Saddle Switch (DERIVED)" data-es="1 · Cambio de Silla QES Unitario (DERIVADO)">1 · Unitary QES Saddle Switch (DERIVED)</button>
            <button type="button" class="tp-cta" data-ip-mode="blinder_cptp" aria-pressed="false" data-en="2 · Subalgebra Blinders (PROPOSED CPTP)" data-es="2 · Subálgebra sin Vestido (CPTP PROPUESTO)">2 · Subalgebra Blinders (PROPOSED CPTP)</button>
            <button type="button" class="tp-cta" data-ip-mode="doob_postselect" aria-pressed="false" data-en="3 · Doob Conditional Survival (Post-Selected)" data-es="3 · Supervivencia Condicional de Doob (Postselección)">3 · Doob Conditional Survival (Post-Selected)</button>
          </div>
          <label class="tp-essay-ctrl">
            <span data-en="Evaporation / barrier step k (N = 6)" data-es="Paso de evaporación / barrera k (N = 6)">Evaporation / barrier step k (N = 6)</span>
            <strong data-cs-read="stepk">k = 3 / 6</strong>
            <input type="range" min="0" max="6" step="1" value="3" data-cs-input="stepk">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Per-step absorbing hazard γ (Doob benchmark)" data-es="Riesgo absorbente por paso γ (referencia Doob)">Per-step absorbing hazard γ (Doob benchmark)</span>
            <strong data-cs-read="hazard">γ = 0.25</strong>
            <input type="range" min="0.05" max="0.50" step="0.05" value="0.25" data-cs-input="hazard">
          </label>
          <div class="tp-essay-readout-box">
            <div><span data-en="Radiation Entropy S(k):" data-es="Entropía de Radiación S(k):">Radiation Entropy S(k):</span> <strong data-cs-read="snats">2.079 nats</strong></div>
            <div><span data-en="Doob KL Sampling Cost V_Doob:" data-es="Costo KL de Muestreo V_Doob:">Doob KL Sampling Cost V_Doob:</span> <strong data-cs-read="vdoob">0.000 nats</strong></div>
            <div><span data-en="Trajectory Selection:" data-es="Selección de Trayectorias:">Trajectory Selection:</span> <strong data-cs-read="discard" data-en="0.0% discarded" data-es="0.0 % descartado">0.0% discarded</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Ensemble-Conflation Defect" data-es="Alternar Defecto de Confusión de Ensambles">Toggle Ensemble-Conflation Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "wdw_clock":
        svg_aria = (
            "Visibilidad condicionada de Page-Wootters en el núcleo 64x64, negatividad cuántica bajo eco bilateral CPMG y exclusión híbrida a 33 micrómetros"
            if is_es
            else "Conditioned Page-Wootters visibility from the 64x64 nullspace, quantum negativity under bilateral CPMG echo, and 33-micrometre hybrid exclusion"
        )
        grp_aria = "Seleccionar protocolo de eco de espín" if is_es else "Select spin-echo protocol"
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="wdw_clock" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive 64×64 Timeless Nullspace &amp; Bilateral Echo Observatory · ES.06" data-es="Observatorio Interactivo de Núcleo Atemporal 64×64 y Eco Bilateral · ES.06">Interactive 64×64 Timeless Nullspace &amp; Bilateral Echo Observatory · ES.06</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Conditioned Clock Visibility, Synchronous X_A ⊗ X_B Echo &amp; 33 µm Hybrid Exclusion" data-es="Visibilidad de Reloj Condicionada, Eco Síncrono X_A ⊗ X_B y Exclusión Híbrida a 33 µm">Conditioned Clock Visibility, Synchronous X_A ⊗ X_B Echo &amp; 33 µm Hybrid Exclusion</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 250" role="img" aria-label="{svg_aria}">
          <rect x="8" y="8" width="544" height="234" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="40" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="1 · Conditioned Zych–Brukner Visibility ⟨t_n|Ψ⟩⟩ from ker(C) (dim 64)" data-es="1 · Visibilidad Condicionada ⟨t_n|Ψ⟩⟩ desde ker(C) (dim 64)">1 · Conditioned Zych–Brukner Visibility ⟨t_n|Ψ⟩⟩ from ker(C) (dim 64)</text>
          <rect x="24" y="50" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="vis" x="24" y="50" width="8.0" height="18" rx="4" fill="var(--tp-prussian)"/>
          <text data-cs-read="vis" x="268" y="64" fill="var(--tp-ink)" font-family="monospace" font-size="13">V(t_n) = 0.000 · η = 0</text>

          <text x="24" y="114" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="2 · Unitary Quantum BMV Negativity under Quasistatic Gradient Echo" data-es="2 · Negatividad BMV Cuántica Unitaria bajo Eco de Gradiente Cuasiestático">2 · Unitary Quantum BMV Negativity under Quasistatic Gradient Echo</text>
          <rect x="24" y="124" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="negq" x="24" y="124" width="195.4" height="18" rx="4" fill="var(--tp-verdigris)"/>
          <text data-cs-read="negq" x="268" y="138" fill="var(--tp-ink)" font-family="monospace" font-size="13">N_Q = 0.357</text>

          <text x="24" y="186" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="3 · Classical-Hybrid Smeared Gravity Channel (T.05/T.06 4-Wall Gate)" data-es="3 · Canal Híbrido Clásico de Gravedad Suavizada (Compuerta de 4 Muros)">3 · Classical-Hybrid Smeared Gravity Channel (T.05/T.06 4-Wall Gate)</text>
          <rect x="24" y="196" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="negh" x="24" y="196" width="8.0" height="18" rx="4" fill="var(--tp-minium)"/>
          <text data-cs-read="negh" x="268" y="210" fill="var(--tp-ink)" font-family="monospace" font-size="13" data-en="N_hyb = 0.000 (σ ≤ 33 µm excluded)" data-es="N_hyb = 0.000 (σ ≤ 33 µm excluido)">N_hyb = 0.000 (σ ≤ 33 µm excluded)</text>
        </svg>
        <div class="tp-essay-controls">
          <div class="tp-essay-btn-stack" role="group" aria-label="{grp_aria}">
            <button type="button" class="tp-cta" data-wdw-echo="bilateral" aria-pressed="true" data-en="Bilateral X_A ⊗ X_B Echo (Preserves Z_A Z_B)" data-es="Eco Bilateral X_A ⊗ X_B (Preserva Z_A Z_B)">Bilateral X_A ⊗ X_B Echo (Preserves Z_A Z_B)</button>
            <button type="button" class="tp-cta" data-wdw-echo="unilateral" aria-pressed="false" data-en="Unilateral X_A ⊗ I Echo (Cancels Z_A Z_B!)" data-es="Eco Unilateral X_A ⊗ I (¡Cancela Z_A Z_B!)">Unilateral X_A ⊗ I Echo (Cancels Z_A Z_B!)</button>
          </div>
          <label class="tp-essay-ctrl">
            <span data-en="Conditioned clock reading n ∈ {{0..15}}" data-es="Lectura condicionada del reloj n ∈ {{0..15}}">Conditioned clock reading n ∈ {{0..15}}</span>
            <strong data-cs-read="tickn">n = 4 (t_n = 0.50π)</strong>
            <input type="range" min="0" max="15" step="1" value="4" data-cs-input="tickn">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="CPMG π-pulses N_dd against 1/f gradient noise" data-es="Pulsos π CPMG N_dd frente a ruido de gradiente 1/f">CPMG π-pulses N_dd against 1/f gradient noise</span>
            <strong data-cs-read="ndd">N_dd = 4 (γ_eff = 7.50e-4 s⁻¹)</strong>
            <input type="range" min="1" max="8" step="1" value="4" data-cs-input="ndd">
          </label>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Retired 44 µm / White-Noise Defect" data-es="Alternar Defecto de 44 µm Retirado / Ruido Blanco">Toggle Retired 44 µm / White-Noise Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "parallel_horizon":
        svg_aria = (
            "Ancho crítico híbrido paralelo exacto frente al recast de 33.08 micrómetros, negatividad cuántica criogénica y control nulo ortogonal a 90 grados"
            if is_es
            else "Exact parallel hybrid critical width against the 33.08-micrometre recast, cryogenic quantum negativity, and 90-degree orthogonal null control"
        )
        grp_theta_aria = "Seleccionar ángulo relativo 3-D de Stern-Gerlach" if is_es else "Select 3-D Stern-Gerlach skew angle"
        grp_ens_aria = "Seleccionar ensamble termodinámico de vacío criogénico" if is_es else "Select cryogenic vacuum ensemble"
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="parallel_horizon" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive 3-D Parallel Horizon, Cryogenic Valley &amp; 90° Null Observatory · ES.07" data-es="Observatorio Interactivo de Horizonte Paralelo 3-D, Valle Criogénico y Nulo a 90° · ES.07">Interactive 3-D Parallel Horizon, Cryogenic Valley &amp; 90° Null Observatory · ES.07</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Exact Closed-Form Horizon (1.547σ → 2.211σ), D = 75 µm Quantum Island &amp; '+' Null Cross" data-es="Horizonte Cerrado Exacto (1.547σ → 2.211σ), Isla Cuántica en D = 75 µm y Cruz Nula '+'">Exact Closed-Form Horizon (1.547σ → 2.211σ), D = 75 µm Quantum Island &amp; '+' Null Cross</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 260" role="img" aria-label="{svg_aria}">
          <rect x="8" y="8" width="544" height="244" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="40" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="1 · Exact Parallel Hybrid Critical Width σ_c(D, Δx, θ) vs 33.08 µm Recast" data-es="1 · Ancho Crítico Híbrido Paralelo Exacto σ_c(D, Δx, θ) frente a 33.08 µm">1 · Exact Parallel Hybrid Critical Width σ_c(D, Δx, θ) vs 33.08 µm Recast</text>
          <rect x="24" y="50" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="sigmac" x="24" y="50" width="157.6" height="18" rx="4" fill="var(--tp-prussian)"/>
          <line x1="150.8" y1="45" x2="150.8" y2="73" stroke="var(--tp-minium)" stroke-width="2.2" stroke-dasharray="3 2"/>
          <text data-cs-read="sigmac" x="268" y="64" fill="var(--tp-ink)" font-family="monospace" font-size="12.5">σ_c = 41.12 µm &gt; 33.08 µm</text>

          <text x="24" y="116" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="2 · Unitary Quantum BMV Negativity N_Q(t = 2.5 s) under Cryogenic Bath" data-es="2 · Negatividad BMV Cuántica Unitaria N_Q(t = 2.5 s) en Baño Criogénico">2 · Unitary Quantum BMV Negativity N_Q(t = 2.5 s) under Cryogenic Bath</text>
          <rect x="24" y="126" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="negq" x="24" y="126" width="205.3" height="18" rx="4" fill="var(--tp-verdigris)"/>
          <text data-cs-read="negq" x="268" y="140" fill="var(--tp-ink)" font-family="monospace" font-size="12.5">N_Q = 0.446 · Δφ = 3.01 rad</text>

          <text x="24" y="192" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="3 · Classical-Hybrid Smeared Channel max_t N_hyb(t) at σ_95 = 33.08 µm" data-es="3 · Canal Híbrido Clásico Difuminado máx_t N_hyb(t) en σ_95 = 33.08 µm">3 · Classical-Hybrid Smeared Channel max_t N_hyb(t) at σ_95 = 33.08 µm</text>
          <rect x="24" y="202" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="negh" x="24" y="202" width="8.0" height="18" rx="4" fill="var(--tp-minium)"/>
          <text data-cs-read="negh" x="268" y="216" fill="var(--tp-ink)" font-family="monospace" font-size="12.5" data-en="N_hyb = 0.0000 (Classically Dark)" data-es="N_hyb = 0.0000 (Clásicamente Oscuro)">N_hyb = 0.0000 (Classically Dark)</text>
        </svg>
        <div class="tp-essay-controls">
          <div class="tp-essay-btn-stack" role="group" aria-label="{grp_theta_aria}">
            <button type="button" class="tp-cta" data-ph-theta="0" aria-pressed="true" data-en="θ = 0° Parallel Arms" data-es="θ = 0° Brazos Paralelos">θ = 0° Parallel Arms</button>
            <button type="button" class="tp-cta" data-ph-theta="45" aria-pressed="false" data-en="θ = 45° Skew Signature" data-es="θ = 45° Firma Sesgada">θ = 45° Skew Signature</button>
            <button type="button" class="tp-cta" data-ph-theta="90" aria-pressed="false" data-en="θ = 90° Midpoint '+' Null Cross" data-es="θ = 90° Cruz Nula '+' Centrada">θ = 90° Midpoint '+' Null Cross</button>
          </div>
          <div class="tp-essay-btn-stack" role="group" aria-label="{grp_ens_aria}">
            <button type="button" class="tp-cta" data-ph-ens="isobaric" aria-pressed="true" data-en="Isobaric P = 2.7×10⁻¹⁶ Pa (2.04 K Valley)" data-es="Isobárico P = 2.7×10⁻¹⁶ Pa (Valle 2.04 K)">Isobaric P = 2.7×10⁻¹⁶ Pa (2.04 K Valley)</button>
            <button type="button" class="tp-cta" data-ph-ens="isochoric" aria-pressed="false" data-en="Sealed Isochoric Cell (n = const)" data-es="Celda Isocórica Sellada (n = const)">Sealed Isochoric Cell (n = const)</button>
          </div>
          <label class="tp-essay-ctrl">
            <span data-en="Parallel centre-to-centre gap D (µm, Casimir floor 28.3 µm)" data-es="Separación paralela centro a centro D (µm, piso Casimir 28.3 µm)">Parallel centre-to-centre gap D (µm, Casimir floor 28.3 µm)</span>
            <strong data-cs-read="gap">D = 75 µm (Island ≥ 73.14 µm)</strong>
            <input type="range" min="35" max="110" step="1" value="75" data-cs-input="gap">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Superposition split Δx (µm)" data-es="División de superposición Δx (µm)">Superposition split Δx (µm)</span>
            <strong data-cs-read="split">Δx = 250 µm</strong>
            <input type="range" min="15" max="300" step="5" value="250" data-cs-input="split">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Cryogenic bath temperature T (K, m = 10⁻¹⁴ kg)" data-es="Temperatura del baño criogénico T (K, m = 10⁻¹⁴ kg)">Cryogenic bath temperature T (K, m = 10⁻¹⁴ kg)</span>
            <strong data-cs-read="temp">T = 2.0 K (γ = 2.20e-2 s⁻¹)</strong>
            <input type="range" min="0.6" max="3.6" step="0.1" value="2.0" data-cs-input="temp">
          </label>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Naive 51.2 µm / Uncentred-90° Defect" data-es="Alternar Defecto de 51.2 µm / Esquina 90°">Toggle Naive 51.2 µm / Uncentred-90° Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "schur_recast":
        svg_aria = (
            "Retención de información de complemento de Schur frente a parámetros parásitos, alineación ortogonal con Yukawa y ganancia D-óptima bajo 50 micrómetros"
            if is_es
            else "Schur-complement Fisher retention against floating nuisance parameters, orthogonal Yukawa mimic alignment, and sub-50-micrometre D-optimal gain"
        )
        grp_w_aria = "Seleccionar ponderación de ruido por separación" if is_es else "Select separation noise weighting"
        grp_p_aria = "Seleccionar modo de proyección de parámetros parásitos" if is_es else "Select nuisance projection mode"
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="schur_recast" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Fisher Schur-Complement &amp; Kiefer–Wolfowitz Design Observatory · ES.08" data-es="Observatorio Interactivo de Complemento de Schur de Fisher y Diseño de Kiefer–Wolfowitz · ES.08">Interactive Fisher Schur-Complement &amp; Kiefer–Wolfowitz Design Observatory · ES.08</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Orthogonal Projection P_⊥ Against Floating (γ, s₀) &amp; Sub-50 µm D-Optimal Leverage" data-es="Proyección Ortogonal P_⊥ Frente a (γ, s₀) Flotantes y Apalancamiento D-Óptimo Bajo 50 µm">Orthogonal Projection P_⊥ Against Floating (γ, s₀) &amp; Sub-50 µm D-Optimal Leverage</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 260" role="img" aria-label="{svg_aria}">
          <rect x="8" y="8" width="544" height="244" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="40" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="1 · Schur Fisher Retention I_schur / I_raw = ||P_⊥ d_σ||_W² / ||d_σ||_W²" data-es="1 · Retención de Fisher de Schur I_schur / I_raw = ||P_⊥ d_σ||_W² / ||d_σ||_W²">1 · Schur Fisher Retention I_schur / I_raw = ||P_⊥ d_σ||_W² / ||d_σ||_W²</text>
          <rect x="24" y="50" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="ret" x="24" y="50" width="154.8" height="18" rx="4" fill="var(--tp-prussian)"/>
          <text data-cs-read="ret" x="268" y="64" fill="var(--tp-ink)" font-family="monospace" font-size="12.5">67.3% Fisher (||P_⊥d||/||d|| = 0.821)</text>

          <text x="24" y="116" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="2 · Orthogonal Yukawa Mimic Alignment cos θ_⊥ &amp; Effective α_eff vs α_95,−" data-es="2 · Alineación Ortogonal con Yukawa cos θ_⊥ y α_eff Efectivo frente a α_95,−">2 · Orthogonal Yukawa Mimic Alignment cos θ_⊥ &amp; Effective α_eff vs α_95,−</text>
          <rect x="24" y="126" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="align" x="24" y="126" width="229.9" height="18" rx="4" fill="var(--tp-verdigris)"/>
          <text data-cs-read="align" x="268" y="140" fill="var(--tp-ink)" font-family="monospace" font-size="11.6">cos θ_⊥ = 0.9998 · α_eff = −7.38 &lt; −7.36</text>

          <text x="24" y="192" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="3 · Next-Gen Sub-50 µm Schur Information Gain I_schur(s_min) / I_schur(52 µm)" data-es="3 · Ganancia de Información de Schur Bajo 50 µm I_schur(s_min) / I_schur(52 µm)">3 · Next-Gen Sub-50 µm Schur Information Gain I_schur(s_min) / I_schur(52 µm)</text>
          <rect x="24" y="202" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="gain" x="24" y="202" width="24.0" height="18" rx="4" fill="var(--tp-sienna)"/>
          <text data-cs-read="gain" x="268" y="216" fill="var(--tp-ink)" font-family="monospace" font-size="12.5">1.00× (max_s d(s) = 3.000 D-opt)</text>
        </svg>
        <div class="tp-essay-controls">
          <div class="tp-essay-btn-stack" role="group" aria-label="{grp_w_aria}">
            <button type="button" class="tp-cta" data-sr-weight="equal" aria-pressed="true" data-en="Equal Fractional Weights (W = I)" data-es="Pesos Fraccionales Iguales (W = I)">Equal Fractional Weights (W = I)</button>
            <button type="button" class="tp-cta" data-sr-weight="abs_torque" aria-pressed="false" data-en="Constant Torque Noise (W = T_N²)" data-es="Ruido de Par Constante (W = T_N²)">Constant Torque Noise (W = T_N²)</button>
          </div>
          <div class="tp-essay-btn-stack" role="group" aria-label="{grp_p_aria}">
            <button type="button" class="tp-cta" data-sr-proj="schur" aria-pressed="true" data-en="Schur Orthogonal P_⊥ (Profiles γ, s₀)" data-es="Ortogonal de Schur P_⊥ (Perfila γ, s₀)">Schur Orthogonal P_⊥ (Profiles γ, s₀)</button>
            <button type="button" class="tp-cta" data-sr-proj="raw" aria-pressed="false" data-en="Unprojected Raw Shape (T.05 Baseline)" data-es="Forma Cruda Sin Proyectar (Base T.05)">Unprojected Raw Shape (T.05 Baseline)</button>
          </div>
          <label class="tp-essay-ctrl">
            <span data-en="Gaussian smearing width σ (µm, recast σ_95 ≈ 32.9–33.1 µm)" data-es="Ancho de suavizado gaussiano σ (µm, recast σ_95 ≈ 32.9–33.1 µm)">Gaussian smearing width σ (µm, recast σ_95 ≈ 32.9–33.1 µm)</span>
            <strong data-cs-read="sigma">σ = 33.0 µm (λ_mimic = 18.0 µm)</strong>
            <input type="range" min="18" max="60" step="0.5" value="33.0" data-cs-input="sigma">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Closest torsion-foil separation s_min (µm, 2020 floor = 52 µm)" data-es="Separación mínima entre láminas s_min (µm, piso 2020 = 52 µm)">Closest torsion-foil separation s_min (µm, 2020 floor = 52 µm)</span>
            <strong data-cs-read="smin">s_min = 52 µm (3-pt support: 52, 162, 3000 µm)</strong>
            <input type="range" min="25" max="52" step="1" value="52" data-cs-input="smin">
          </label>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Nuisance-Washout Fallacy Defect" data-es="Alternar Defecto de Borrado por Parámetros Parásitos">Toggle Nuisance-Washout Fallacy Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "multipartite_witness":
        svg_aria = (
            "Testigo tripartito exacto de Mermin M3 frente a cotas LHV y biseparables, razón de composición frente a Aziz-Howl y modulación de reloj cuántico activo"
            if is_es
            else "Exact tripartite Mermin witness M3 against LHV and biseparable bounds, composition leverage against Aziz-Howl, and active quantum clock modulation"
        )
        grp_comp_aria = "Seleccionar composición isotópica de las masas de prueba" if is_es else "Select test-mass isotopic composition"
        grp_chan_aria = "Seleccionar canal gravitatorio" if is_es else "Select gravitational channel"
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="multipartite_witness" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive N = 3 Mermin Witness, Scaling Tomography &amp; Active Clock Observatory · ES.09" data-es="Observatorio Interactivo de Testigo Mermin N = 3, Tomografía de Escalamiento y Reloj Activo · ES.09">Interactive N = 3 Mermin Witness, Scaling Tomography &amp; Active Clock Observatory · ES.09</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Equilateral-Prism GTE (⟨M₃⟩ &gt; 2√2), ¹⁷³Yb / ¹²C Composition Lever &amp; Proper-Time Beats" data-es="Entrelazamiento Genuino Tripartito (⟨M₃⟩ &gt; 2√2), Palanca ¹⁷³Yb / ¹²C y Batidos de Tiempo Propio">Equilateral-Prism GTE (⟨M₃⟩ &gt; 2√2), ¹⁷³Yb / ¹²C Composition Lever &amp; Proper-Time Beats</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 260" role="img" aria-label="{svg_aria}">
          <rect x="8" y="8" width="544" height="244" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="40" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="1 · Tripartite Mermin Witness ⟨M₃(t)⟩ (LHV ≤ 2.0 · Biseparable GTE &gt; 2√2 = 2.828)" data-es="1 · Testigo Mermin Tripartito ⟨M₃(t)⟩ (VL ≤ 2.0 · GTE Biseparable &gt; 2√2 = 2.828)">1 · Tripartite Mermin Witness ⟨M₃(t)⟩ (LHV ≤ 2.0 · Biseparable GTE &gt; 2√2 = 2.828)</text>
          <rect x="24" y="50" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="mermin" x="24" y="50" width="211.3" height="18" rx="4" fill="var(--tp-verdigris)"/>
          <line x1="139.0" y1="45" x2="139.0" y2="73" stroke="var(--tp-sienna)" stroke-width="2.0" stroke-dasharray="3 2"/>
          <line x1="186.6" y1="45" x2="186.6" y2="73" stroke="var(--tp-minium)" stroke-width="2.2" stroke-dasharray="3 2"/>
          <text data-cs-read="mermin" x="268" y="64" fill="var(--tp-ink)" font-family="monospace" font-size="12.5">⟨M₃⟩ = 3.674 &gt; 2√2 (GTE PASS)</text>

          <text x="24" y="116" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="2 · Composition Tomography: Passive WEP Ratio vs Aziz–Howl √ϑ Ratio" data-es="2 · Tomografía de Composición: Razón WEP Pasiva frente a Razón √ϑ de Aziz–Howl">2 · Composition Tomography: Passive WEP Ratio vs Aziz–Howl √ϑ Ratio</text>
          <rect x="24" y="126" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="comp" x="24" y="126" width="28.0" height="18" rx="4" fill="var(--tp-prussian)"/>
          <text data-cs-read="comp" x="268" y="140" fill="var(--tp-ink)" font-family="monospace" font-size="12.5">WEP 1.00× · √ϑ_AH 1.00× (¹²C ref)</text>

          <text x="24" y="192" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="3 · Active Optical Clock Proper-Time Visibility V_clock = |cos(½ ω₀ ΔΦ_g t / c²)|" data-es="3 · Visibilidad de Tiempo Propio de Reloj Óptico Activo V_clock = |cos(½ ω₀ ΔΦ_g t / c²)|">3 · Active Optical Clock Proper-Time Visibility V_clock = |cos(½ ω₀ ΔΦ_g t / c²)|</text>
          <rect x="24" y="202" width="230" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="clock" x="24" y="202" width="182.0" height="18" rx="4" fill="var(--tp-sienna)"/>
          <text data-cs-read="clock" x="268" y="216" fill="var(--tp-ink)" font-family="monospace" font-size="12.5">V_clock = 0.791 · 1|23 σ_c = 34.93 µm</text>
        </svg>
        <div class="tp-essay-controls">
          <div class="tp-essay-btn-stack" role="group" aria-label="{grp_chan_aria}">
            <button type="button" class="tp-cta" data-mw-chan="quantum" aria-pressed="true" data-en="Unitary Quantum Prism (D = 75 µm)" data-es="Prisma Cuántico Unitario (D = 75 µm)">Unitary Quantum Prism (D = 75 µm)</button>
            <button type="button" class="tp-cta" data-mw-chan="hybrid" aria-pressed="false" data-en="3-Body DP Hybrid (σ_95 = 33.08 µm)" data-es="Híbrido DP de 3 Cuerpos (σ_95 = 33.08 µm)">3-Body DP Hybrid (σ_95 = 33.08 µm)</button>
          </div>
          <div class="tp-essay-btn-stack" role="group" aria-label="{grp_comp_aria}">
            <button type="button" class="tp-cta" data-mw-comp="diamond" aria-pressed="true" data-en="¹²C Diamond (12 u, 3.5 g/cm³)" data-es="Diamante ¹²C (12 u, 3.5 g/cm³)">¹²C Diamond (12 u, 3.5 g/cm³)</button>
            <button type="button" class="tp-cta" data-mw-comp="yb173" aria-pressed="false" data-en="¹⁷³Yb Crystal (173 u, 6.9 g/cm³)" data-es="Cristal ¹⁷³Yb (173 u, 6.9 g/cm³)">¹⁷³Yb Crystal (173 u, 6.9 g/cm³)</button>
          </div>
          <label class="tp-essay-ctrl">
            <span data-en="Prism hold time t (s, π-gate peak at t_π = 2.61 s)" data-es="Tiempo de espera del prisma t (s, pico π en t_π = 2.61 s)">Prism hold time t (s, π-gate peak at t_π = 2.61 s)</span>
            <strong data-cs-read="holdt">t = 2.61 s (Δφ = 3.14 rad)</strong>
            <input type="range" min="0.20" max="5.20" step="0.01" value="2.61" data-cs-input="holdt">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Cryogenic bath temperature T (K, Z-pointer preserves ZZZ)" data-es="Temperatura del baño criogénico T (K, puntero Z preserva ZZZ)">Cryogenic bath temperature T (K, Z-pointer preserves ZZZ)</span>
            <strong data-cs-read="temp">T = 2.0 K (η = 0.944)</strong>
            <input type="range" min="0.6" max="3.6" step="0.1" value="2.0" data-cs-input="temp">
          </label>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Biseparable-LHV Conflation Defect" data-es="Alternar Defecto de Confusión Biseparable / VL">Toggle Biseparable-LHV Conflation Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "four_gate_sieve":
        svg_aria = (
            "Cuadrante de exclusión con signo y sin signo para suavizado gaussiano y longitud de flexión, frente a curvas de cambio fraccional de potencial"
            if is_es
            else "Signed and unsigned 95 percent exclusion quadrant for Gaussian smearing and bending length, paired with fractional potential shift curves"
        )
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="four_gate_sieve" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Four-Gate Operator Sieve &amp; Scale-Bridge Observatory · ES.10" data-es="Observatorio Interactivo de la Criba de Operadores de Cuatro Compuertas · ES.10">Interactive Four-Gate Operator Sieve &amp; Scale-Bridge Observatory · ES.10</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Signed (σ, ℓ_b) Exclusion Quadrant, Opposite-Sign Potential Shifts &amp; 310 K Helfrich Bridge" data-es="Cuadrante de Exclusión con Signo (σ, ℓ_b), Signos Opuestos de Potencial y Puente de Helfrich a 310 K">Signed (σ, ℓ_b) Exclusion Quadrant, Opposite-Sign Potential Shifts &amp; 310 K Helfrich Bridge</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 320" role="img" aria-label="{svg_aria}">
          <rect x="6" y="6" width="548" height="308" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <g data-fgs-left></g>
          <g data-fgs-right></g>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Gaussian smearing width σ (µm)" data-es="Ancho de suavizado gaussiano σ (µm)">Gaussian smearing width σ (µm)</span>
            <strong data-cs-val="sigma">18.0 µm</strong>
            <input type="range" min="0" max="35" step="0.5" value="18.0" data-cs-input="sigma">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Spatial bending length ℓ_b (µm)" data-es="Longitud de flexión espacial ℓ_b (µm)">Spatial bending length ℓ_b (µm)</span>
            <strong data-cs-val="lb">18.0 µm</strong>
            <input type="range" min="0" max="42" step="0.5" value="18.0" data-cs-input="lb">
          </label>
          <button type="button" class="tp-cta" data-fgs-scale="brane" aria-pressed="false" data-en="Scale: 2.0 K Spacetime Brane (d = 3) ⇄ 310.15 K Bilayer" data-es="Escala: Brana Espaciotemporal 2.0 K (d = 3) ⇄ Bicapa 310.15 K">Scale: 2.0 K Spacetime Brane (d = 3) ⇄ 310.15 K Bilayer</button>
          <div class="tp-essay-readout-box">
            <div><span data-en="Mermin Witness:" data-es="Testigo Mermin:">Mermin Witness:</span> <strong data-cs-read="mermin">⟨M₃⟩ = 3.6509 &gt; 2.8284 (DP 0.3227)</strong></div>
            <div><span data-en="Signed Edge &amp; Shift:" data-es="Borde con Signo y Cambio:">Signed Edge &amp; Shift:</span> <strong data-cs-read="edge" data-en="ALLOWED · Δφ/Δφ_N = −5.83% (D = 75 µm)" data-es="PERMITIDO · Δφ/Δφ_N = −5.83 % (D = 75 µm)">ALLOWED · Δφ/Δφ_N = −5.83% (D = 75 µm)</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Planted Sign-Conflation Defect" data-es="Alternar Defecto Plantado de Signo">Toggle Planted Sign-Conflation Defect</button>
        </div>
      </div>
      <div class="tp-essay-table-wrap">
        <table class="tp-telemetry-benchmark-table" data-fgs-table>
          <caption data-en="Live 6-Model × 4-Gate Sieve · G1: Sub-50 µm Torsion · G2: Cassini PPN &amp; Unitarity · G3: Mermin ⟨M₃⟩ &gt; 2√2 · G4: Proper-Time Clocks" data-es="Criba en Vivo 6 Modelos × 4 Compuertas · G1: Torsión Sub-50 µm · G2: Cassini PPN y Unitaridad · G3: Mermin ⟨M₃⟩ &gt; 2√2 · G4: Relojes de Tiempo Propio">Live 6-Model × 4-Gate Sieve · G1: Sub-50 µm Torsion · G2: Cassini PPN &amp; Unitarity · G3: Mermin ⟨M₃⟩ &gt; 2√2 · G4: Proper-Time Clocks</caption>
          <thead>
            <tr>
              <th scope="col" data-en="Candidate Operator" data-es="Operador Candidato">Candidate Operator</th>
              <th scope="col">G1</th>
              <th scope="col">G2</th>
              <th scope="col">G3</th>
              <th scope="col">G4</th>
            </tr>
          </thead>
          <tbody>
            <tr data-fgs-row="scalar_sheet">
              <th scope="row" data-en="Scalar Sheet" data-es="Lámina Escalar">Scalar Sheet</th>
              <td data-fgs-cell="scalar_sheet:0" data-en="PASS" data-es="PASA">PASS</td>
              <td data-fgs-cell="scalar_sheet:1" data-en="FAIL" data-es="FALLA">FAIL</td>
              <td data-fgs-cell="scalar_sheet:2" data-en="PASS" data-es="PASA">PASS</td>
              <td data-fgs-cell="scalar_sheet:3" data-en="FAIL" data-es="FALLA">FAIL</td>
            </tr>
            <tr data-fgs-row="stelle_box2">
              <th scope="row" data-en="Stelle □²" data-es="Stelle □²">Stelle □²</th>
              <td data-fgs-cell="stelle_box2:0" data-en="PASS" data-es="PASA">PASS</td>
              <td data-fgs-cell="stelle_box2:1" data-en="FAIL" data-es="FALLA">FAIL</td>
              <td data-fgs-cell="stelle_box2:2" data-en="FAIL" data-es="FALLA">FAIL</td>
              <td data-fgs-cell="stelle_box2:3" data-en="PASS" data-es="PASA">PASS</td>
            </tr>
            <tr data-fgs-row="classical_dp">
              <th scope="row" data-en="Classical DP" data-es="DP Clásico">Classical DP</th>
              <td data-fgs-cell="classical_dp:0" data-en="PASS" data-es="PASA">PASS</td>
              <td data-fgs-cell="classical_dp:1" data-en="COND" data-es="COND">COND</td>
              <td data-fgs-cell="classical_dp:2" data-en="FAIL" data-es="FALLA">FAIL</td>
              <td data-fgs-cell="classical_dp:3" data-en="FAIL" data-es="FALLA">FAIL</td>
            </tr>
            <tr data-fgs-row="horava_nabla4">
              <th scope="row" data-en="Hořava ∇⁴" data-es="Hořava ∇⁴">Hořava ∇⁴</th>
              <td data-fgs-cell="horava_nabla4:0" data-en="PASS" data-es="PASA">PASS</td>
              <td data-fgs-cell="horava_nabla4:1" data-en="COND" data-es="COND">COND</td>
              <td data-fgs-cell="horava_nabla4:2" data-en="PASS" data-es="PASA">PASS</td>
              <td data-fgs-cell="horava_nabla4:3" data-en="PASS" data-es="PASA">PASS</td>
            </tr>
            <tr data-fgs-row="warped_rs2">
              <th scope="row" data-en="Warped RS-II Brane" data-es="Brana Alabeada RS-II">Warped RS-II Brane</th>
              <td data-fgs-cell="warped_rs2:0" data-en="PASS" data-es="PASA">PASS</td>
              <td data-fgs-cell="warped_rs2:1" data-en="PASS" data-es="PASA">PASS</td>
              <td data-fgs-cell="warped_rs2:2" data-en="PASS" data-es="PASA">PASS</td>
              <td data-fgs-cell="warped_rs2:3" data-en="PASS" data-es="PASA">PASS</td>
            </tr>
            <tr data-fgs-row="canonical_qg">
              <th scope="row" data-en="Canonical QG EFT" data-es="TCE Cuántica Canónica">Canonical QG EFT</th>
              <td data-fgs-cell="canonical_qg:0" data-en="PASS" data-es="PASA">PASS</td>
              <td data-fgs-cell="canonical_qg:1" data-en="PASS" data-es="PASA">PASS</td>
              <td data-fgs-cell="canonical_qg:2" data-en="PASS" data-es="PASA">PASS</td>
              <td data-fgs-cell="canonical_qg:3" data-en="PASS" data-es="PASA">PASS</td>
            </tr>
          </tbody>
        </table>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "seven_gate_crown":
        svg_aria = (
            "Comparación en dos paneles de la razón de potencial gravitatorio a corto alcance V(r)/V_N(r) para regularidad UV entera erf(r/2ℓ_*), Yukawa fantasma de Stelle y gravitón grueso de 88.11 µm, junto con diagnósticos en vivo de anomalías quirales y horizonte nulo"
            if is_es
            else "Two-panel comparison of short-range gravitational potential ratio V(r)/V_N(r) for ghost-free entire UV erf(r/2l_*), Stelle ghost Yukawa, and 88.11 micrometre fat-graviton cutoff, paired with live chiral anomaly and null-horizon diagnostics"
        )
        lstar_def = 18.0
        l_vac = 88.11
        x0_p, w_p = 56.0, 396.0
        y_top, y_bot, h_p = 134.0, 348.0, 214.0

        def _cpx(r_u: float) -> float:
            return x0_p + ((r_u - 5.0) / 105.0) * w_p

        def _cpy(v_u: float) -> float:
            return y_bot - max(0.0, min(1.0, v_u)) * h_p

        pts_ent: list[str] = []
        pts_st: list[str] = []
        pts_fat: list[str] = []
        for idx_p in range(71):
            r_u = 5.0 + (idx_p / 70.0) * 105.0
            rx_u = _cpx(r_u)
            pts_ent.append(f"{rx_u:.1f},{_cpy(math.erf(r_u / (2.0 * lstar_def))):.1f}")
            pts_st.append(f"{rx_u:.1f},{_cpy(1.0 - math.exp(-r_u / lstar_def)):.1f}")
            pts_fat.append(f"{rx_u:.1f},{_cpy(math.erf(r_u / (2.0 * l_vac))):.1f}")
        ent_poly = " ".join(pts_ent)
        st_poly = " ".join(pts_st)
        fat_poly = " ".join(pts_fat)

        x_schur = _cpx(32.98)
        x_m75 = _cpx(75.0)
        x_vac = _cpx(88.11)
        x_ls = _cpx(lstar_def)
        y_ls = _cpy(math.erf(0.5))
        y_m75 = _cpy(math.erf(75.0 / (2.0 * lstar_def)))
        v52_def = math.erf(52.0 / (2.0 * lstar_def))
        x_uv_bar = (lstar_def / 95.0) * 393.0
        x_uv_schur = 495.0 + (32.98 / 95.0) * 393.0
        x_uv_vac = 495.0 + (88.11 / 95.0) * 393.0

        crown_rows_spec = (
            ("scalarSheet", "Scalar Sheet / Brans–Dicke", "Lámina Escalar / Brans–Dicke", (True, False, True, False, False, False, False), "2/7", "2/7"),
            ("stelleBox2", "Stelle Local R + R² + C²", "Stelle Local R + R² + C²", (True, False, False, True, False, True, False), "3/7", "3/7"),
            ("classicalDPHybrid", "Classical + Diósi–Penrose", "Clásico + Diósi–Penrose", (True, False, False, False, False, False, False), "1/7", "1/7"),
            ("fatGraviton85um", "Fat Graviton (85–88 µm)", "Gravitón Grueso (85–88 µm)", (False, True, True, True, True, False, True), "5/7", "5/7"),
            ("pureGaugeIrrationalSM", "Pure-Gauge Irrational U(1)", "U(1) Irracional Puro de Norma", (True, True, True, True, False, True, False), "5/7", "5/7"),
            ("flatCircleKK5D", "Smooth Circle KK (M₄ × S¹)", "Círculo Liso KK (M₄ × S¹)", (False, True, True, True, False, False, False), "3/7", "3/7"),
            ("canonicalQuantumGREFT", "Canonical GR EFT + Spin(10)", "TCE RG Canónica + Spin(10)", (True, True, True, True, True, True, False), "6/7 EFT", "6/7 TCE"),
            ("nonlocalChiralHorizonCrown", "Entire UV + Chiral Crown", "UV Entera + Corona Quiral", (True, True, True, True, True, True, True), "7/7 Crown", "7/7 Corona"),
        )
        tr_blocks: list[str] = []
        for r_key, name_en, name_es, gates, sc_en, sc_es in crown_rows_spec:
            tds_g = []
            for g_i, g_ok in enumerate(gates):
                ce, cs = ("PASS", "PASA") if g_ok else ("FAIL", "FALLA")
                tds_g.append(f'              <td data-crown-cell="{r_key}:{g_i}" data-en="{ce}" data-es="{cs}">{ce}</td>')
            tds_joined = "\n".join(tds_g)
            tr_blocks.append(
                f"""            <tr data-crown-row="{r_key}">
              <th scope="row" data-en="{a(name_en)}" data-es="{a(name_es)}">{t(name_en)}</th>
{tds_joined}
              <td data-crown-score="{r_key}" data-en="{a(sc_en)}" data-es="{a(sc_es)}">{t(sc_en)}</td>
            </tr>"""
            )
        crown_tbody_html = "\n".join(tr_blocks)

        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="seven_gate_crown" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Seven-Gate Crown Sieve Observatory · ES.11" data-es="Observatorio Interactivo de la Criba Corona de Siete Compuertas · ES.11">Interactive Seven-Gate Crown Sieve Observatory · ES.11</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Entire UV Potential Sieve, [Grav]²U(1)_Y Chiral Anomaly Lock &amp; 8×7 Crown Elimination" data-es="Criba de Potencial UV Entera, Bloqueo Quiral [Grav]²U(1)_Y y Eliminación Corona 8×7">Entire UV Potential Sieve, [Grav]²U(1)_Y Chiral Anomaly Lock &amp; 8×7 Crown Elimination</h2>
      </div>
      <svg class="tp-essay-svg" viewBox="0 0 920 420" role="img" aria-label="{a(svg_aria)}">
        <rect x="6" y="6" width="908" height="408" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
        <rect x="20" y="18" width="448" height="384" rx="8" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
        <text x="34" y="40" fill="var(--tp-ink)" font-size="11.8" font-weight="700" data-en="1 · Short-Range Potential Ratio V(r) / V_N(r) (r = 5–110 µm)" data-es="1 · Razón de Potencial a Corto Alcance V(r) / V_N(r) (r = 5–110 µm)">1 · Short-Range Potential Ratio V(r) / V_N(r) (r = 5–110 µm)</text>
        <line x1="34" y1="56" x2="54" y2="56" stroke="var(--tp-verdigris)" stroke-width="2.8"/>
        <text x="60" y="60" fill="var(--tp-verdigris)" font-size="9.5" font-weight="600" data-en="Entire UV erf(r / 2ℓ_*) (0 ghosts)" data-es="UV entera erf(r / 2ℓ_*) (0 fantasmas)">Entire UV erf(r / 2ℓ_*) (0 ghosts)</text>
        <line x1="248" y1="56" x2="268" y2="56" stroke="var(--tp-minium)" stroke-width="2.3" stroke-dasharray="5 3"/>
        <text x="274" y="60" fill="var(--tp-minium)" font-size="9.5" font-weight="600" data-en="Stelle 1 − e^(−r/ℓ_*) (−1 ghost)" data-es="Stelle 1 − e^(−r/ℓ_*) (fantasma −1)">Stelle 1 − e^(−r/ℓ_*) (−1 ghost)</text>
        <line x1="34" y1="73" x2="54" y2="73" stroke="var(--tp-sienna)" stroke-width="2.3" stroke-dasharray="2 3"/>
        <text x="60" y="77" fill="var(--tp-sienna)" font-size="9.3" data-en="Fat-Graviton erf(r / 2ℓ_Λ) · ℓ_Λ = 88.11 µm (Planck 2018; 84.89 µm Kapner 2007)" data-es="Gravitón grueso erf(r / 2ℓ_Λ) · ℓ_Λ = 88.11 µm (Planck 2018; 84.89 µm Kapner)">Fat-Graviton erf(r / 2ℓ_Λ) · ℓ_Λ = 88.11 µm (Planck 2018; 84.89 µm Kapner 2007)</text>

        <line x1="{x0_p:.1f}" y1="{y_top:.1f}" x2="{x0_p + w_p:.1f}" y2="{y_top:.1f}" stroke="var(--tp-rule)" stroke-dasharray="4 3"/>
        <line x1="{x0_p:.1f}" y1="241.0" x2="{x0_p + w_p:.1f}" y2="241.0" stroke="var(--tp-rule)" stroke-dasharray="2 4"/>
        <line x1="{x0_p:.1f}" y1="{y_bot:.1f}" x2="{x0_p + w_p:.1f}" y2="{y_bot:.1f}" stroke="var(--tp-ink)" stroke-width="1.5"/>
        <line x1="{x0_p:.1f}" y1="{y_top - 6.0:.1f}" x2="{x0_p:.1f}" y2="{y_bot:.1f}" stroke="var(--tp-ink)" stroke-width="1.5"/>

        <text x="50" y="138" text-anchor="end" fill="var(--tp-ink)" font-size="9.3">1.0</text>
        <text x="50" y="245" text-anchor="end" fill="var(--tp-ink)" font-size="9.3">0.5</text>
        <text x="50" y="351" text-anchor="end" fill="var(--tp-ink)" font-size="9.3">0.0</text>
        <text x="30" y="122" fill="var(--tp-ink)" font-size="9.4" font-weight="700">V/V_N</text>

        <line x1="{x_schur:.1f}" y1="102" x2="{x_schur:.1f}" y2="{y_bot:.1f}" stroke="var(--tp-minium)" stroke-width="1.5" stroke-dasharray="4 3"/>
        <text x="{x_schur + 4.0:.1f}" y="101" fill="var(--tp-minium)" font-size="9.2" font-weight="700" data-en="Schur 32.98 µm" data-es="Schur 32.98 µm">Schur 32.98 µm</text>

        <line x1="{x_m75:.1f}" y1="118" x2="{x_m75:.1f}" y2="{y_bot:.1f}" stroke="var(--tp-prussian)" stroke-width="1.4" stroke-dasharray="3 3"/>
        <text x="{x_m75 - 4.0:.1f}" y="119" text-anchor="end" fill="var(--tp-prussian)" font-size="9.2" font-weight="700" data-en="Mermin 75.0 µm" data-es="Mermin 75.0 µm">Mermin 75.0 µm</text>

        <line x1="{x_vac:.1f}" y1="102" x2="{x_vac:.1f}" y2="{y_bot:.1f}" stroke="var(--tp-sienna)" stroke-width="1.5" stroke-dasharray="3 3"/>
        <text x="{x_vac + 4.0:.1f}" y="101" fill="var(--tp-sienna)" font-size="9.2" font-weight="700" data-en="Vacuum 88.11 µm" data-es="Vacío 88.11 µm">Vacuum 88.11 µm</text>

        <polyline data-crown-curve="fat" points="{fat_poly}" fill="none" stroke="var(--tp-sienna)" stroke-width="2.3" stroke-dasharray="2 3"/>
        <polyline data-crown-curve="stelle" points="{st_poly}" fill="none" stroke="var(--tp-minium)" stroke-width="2.3" stroke-dasharray="5 3"/>
        <polyline data-crown-curve="entire" points="{ent_poly}" fill="none" stroke="var(--tp-verdigris)" stroke-width="3.0"/>

        <line data-crown-lstar-line x1="{x_ls:.1f}" y1="{y_ls:.1f}" x2="{x_ls:.1f}" y2="{y_bot:.1f}" stroke="var(--tp-verdigris)" stroke-width="1.4" stroke-dasharray="2 2"/>
        <circle data-crown-lstar-dot cx="{x_ls:.1f}" cy="{y_ls:.1f}" r="4.8" fill="var(--tp-verdigris)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
        <circle data-crown-m75-dot cx="{x_m75:.1f}" cy="{y_m75:.1f}" r="4.8" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.5"/>

        <text x="74.9" y="364" text-anchor="middle" fill="var(--tp-ink)" font-size="9.3">10</text>
        <text x="{x_schur:.1f}" y="364" text-anchor="middle" fill="var(--tp-ink)" font-size="9.3">33</text>
        <text x="233.3" y="364" text-anchor="middle" fill="var(--tp-ink)" font-size="9.3">52</text>
        <text x="{x_m75:.1f}" y="364" text-anchor="middle" fill="var(--tp-ink)" font-size="9.3">75</text>
        <text x="{x_vac:.1f}" y="364" text-anchor="middle" fill="var(--tp-ink)" font-size="9.3">88</text>
        <text x="452.0" y="364" text-anchor="middle" fill="var(--tp-ink)" font-size="9.3">110</text>
        <text data-crown-read="left_foot" x="254" y="388" text-anchor="middle" fill="var(--tp-ink)" font-family="monospace" font-size="9.8" font-weight="700" data-en="r (µm) · ℓ_* = 18 µm · V(52 µm)/V_N = {v52_def:.4f} (0 ghosts)" data-es="r (µm) · ℓ_* = 18 µm · V(52 µm)/V_N = {v52_def:.4f} (0 fantasmas)">r (µm) · ℓ_* = 18 µm · V(52 µm)/V_N = {v52_def:.4f} (0 ghosts)</text>

        <rect x="480" y="18" width="420" height="384" rx="8" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
        <text x="495" y="40" fill="var(--tp-ink)" font-size="11.8" font-weight="700" data-en="2 · Chiral Anomaly &amp; Null-Horizon Diagnostics (G1, G5, G6, G7)" data-es="2 · Diagnóstico de Anomalía Quiral y Horizonte Nulo (G1, G5, G6, G7)">2 · Chiral Anomaly &amp; Null-Horizon Diagnostics (G1, G5, G6, G7)</text>
        <text data-crown-read="tuple" x="495" y="58" fill="var(--tp-prussian)" font-family="monospace" font-size="9.6">6Y = (q, u, d, ℓ, e) = (+1.00, −4.00, +2.00, −3.00, +6.00)</text>

        <text x="495" y="82" fill="var(--tp-ink)" font-size="10.0" font-weight="700">1 · [SU(3)]²U(1)_Y = 2q + u + d</text>
        <text data-crown-read="su3" x="888" y="82" text-anchor="end" fill="var(--tp-verdigris)" font-family="monospace" font-size="10.0" font-weight="700" data-en="0.000 · PASS" data-es="0.000 · PASA">0.000 · PASS</text>
        <rect x="495" y="90" width="393" height="12" rx="3" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
        <line x1="691.5" y1="88" x2="691.5" y2="104" stroke="var(--tp-ink)" stroke-width="1.2"/>
        <rect data-crown-bar="su3" x="685.5" y="90" width="12.0" height="12" rx="3" fill="var(--tp-verdigris)"/>

        <text x="495" y="127" fill="var(--tp-ink)" font-size="10.0" font-weight="700">2 · [SU(2)]²U(1)_Y = 3q + ℓ</text>
        <text data-crown-read="su2" x="888" y="127" text-anchor="end" fill="var(--tp-verdigris)" font-family="monospace" font-size="10.0" font-weight="700" data-en="0.000 · PASS" data-es="0.000 · PASA">0.000 · PASS</text>
        <rect x="495" y="135" width="393" height="12" rx="3" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
        <line x1="691.5" y1="133" x2="691.5" y2="149" stroke="var(--tp-ink)" stroke-width="1.2"/>
        <rect data-crown-bar="su2" x="685.5" y="135" width="12.0" height="12" rx="3" fill="var(--tp-verdigris)"/>

        <text x="495" y="172" fill="var(--tp-ink)" font-size="10.0" font-weight="700">3 · [Grav]²U(1)_Y = 6q + 3u + 3d + 2ℓ + e</text>
        <text data-crown-read="grav" x="888" y="172" text-anchor="end" fill="var(--tp-verdigris)" font-family="monospace" font-size="10.0" font-weight="700" data-en="0.000 (e=6.00) · PASS" data-es="0.000 (e=6.00) · PASA">0.000 (e=6.00) · PASS</text>
        <rect x="495" y="180" width="393" height="12" rx="3" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
        <line x1="691.5" y1="178" x2="691.5" y2="194" stroke="var(--tp-ink)" stroke-width="1.2"/>
        <rect data-crown-bar="grav" x="685.5" y="180" width="12.0" height="12" rx="3" fill="var(--tp-verdigris)"/>

        <text x="495" y="217" fill="var(--tp-ink)" font-size="10.0" font-weight="700">4 · Fermat [U(1)_Y]³: (u+4)³ + (d+4)³ − e³</text>
        <text data-crown-read="fermat" x="888" y="217" text-anchor="end" fill="var(--tp-verdigris)" font-family="monospace" font-size="10.0" font-weight="700" data-en="0.000 · PASS" data-es="0.000 · PASA">0.000 · PASS</text>
        <rect x="495" y="225" width="393" height="12" rx="3" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
        <line x1="691.5" y1="223" x2="691.5" y2="239" stroke="var(--tp-ink)" stroke-width="1.2"/>
        <rect data-crown-bar="fermat" x="685.5" y="225" width="12.0" height="12" rx="3" fill="var(--tp-verdigris)"/>

        <text x="495" y="262" fill="var(--tp-ink)" font-size="10.0" font-weight="700" data-en="5 · Hydrogen Neutrality 6 Q(p + e⁻)" data-es="5 · Neutralidad de Hidrógeno 6 Q(p + e⁻)">5 · Hydrogen Neutrality 6 Q(p + e⁻)</text>
        <text data-crown-read="hatom" x="888" y="262" text-anchor="end" fill="var(--tp-verdigris)" font-family="monospace" font-size="10.0" font-weight="700" data-en="0.000 · QUANTIZED" data-es="0.000 · CUANTIZADO">0.000 · QUANTIZED</text>
        <rect x="495" y="270" width="393" height="12" rx="3" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
        <line x1="691.5" y1="268" x2="691.5" y2="284" stroke="var(--tp-ink)" stroke-width="1.2"/>
        <rect data-crown-bar="hatom" x="685.5" y="270" width="12.0" height="12" rx="3" fill="var(--tp-verdigris)"/>

        <text x="495" y="307" fill="var(--tp-ink)" font-size="10.0" font-weight="700" data-en="6 · Scale Gate: ℓ_* vs 32.98 &amp; 88.11 µm" data-es="6 · Escala: ℓ_* vs 32.98 y 88.11 µm">6 · Scale Gate: ℓ_* vs 32.98 &amp; 88.11 µm</text>
        <text data-crown-read="uv" x="888" y="307" text-anchor="end" fill="var(--tp-verdigris)" font-family="monospace" font-size="10.0" font-weight="700" data-en="18 µm &lt; 32.98 · PASS" data-es="18 µm &lt; 32.98 · PASA">18 µm &lt; 32.98 · PASS</text>
        <rect x="495" y="315" width="393" height="12" rx="3" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
        <rect data-crown-bar="uv" x="495" y="315" width="{x_uv_bar:.1f}" height="12" rx="3" fill="var(--tp-verdigris)"/>
        <line x1="{x_uv_schur:.1f}" y1="312" x2="{x_uv_schur:.1f}" y2="330" stroke="var(--tp-minium)" stroke-width="2.0" stroke-dasharray="3 2"/>
        <line x1="{x_uv_vac:.1f}" y1="312" x2="{x_uv_vac:.1f}" y2="330" stroke="var(--tp-sienna)" stroke-width="2.0" stroke-dasharray="2 2"/>

        <rect data-crown-badge-bg x="495" y="346" width="393" height="44" rx="6" fill="var(--tp-stone)" stroke="var(--tp-verdigris)" stroke-width="1.6"/>
        <text data-crown-read="crown_verdict" x="691.5" y="364" text-anchor="middle" fill="var(--tp-verdigris)" font-family="monospace" font-size="10.3" font-weight="700" data-en="CROWN: 7/7 GATES PASS AS SCORED · CONJECTURE" data-es="CORONA: 7/7 COMPUERTAS SEGÚN PUNTAJE · CONJETURA">CROWN: 7/7 GATES PASS AS SCORED · CONJECTURE</text>
        <text data-crown-read="crown_sub" x="691.5" y="381" text-anchor="middle" fill="var(--tp-ink)" font-family="monospace" font-size="8.8" data-en="G6 null-ray: ℓ_Λ = 88.11 / 84.89 µm · ⟨M₃(75µm)⟩ = 3.674 &gt; 2" data-es="G6 rayo nulo: ℓ_Λ = 88.11 / 84.89 µm · ⟨M₃(75µm)⟩ = 3.674 &gt; 2">G6 null-ray: ℓ_Λ = 88.11 / 84.89 µm · ⟨M₃(75µm)⟩ = 3.674 &gt; 2</text>
      </svg>

      <div class="tp-controls-row">
        <label class="tp-essay-ctrl">
          <span data-en="Nonlocal UV scale ℓ_* (8–60 µm)" data-es="Escala UV no local ℓ_* (8–60 µm)">Nonlocal UV scale ℓ_* (8–60 µm)</span>
          <strong data-crown-val="lstar">18 µm</strong>
          <input type="range" min="8" max="60" step="1" value="18" data-crown-lstar>
        </label>
        <label class="tp-essay-ctrl">
          <span data-en="Quark hypercharge shift δ(3Y_Q)" data-es="Perturbación de hipercarga δ(3Y_Q)">Quark hypercharge shift δ(3Y_Q)</span>
          <strong data-crown-val="dq">+0.00</strong>
          <input type="range" min="-1.0" max="1.0" step="0.05" value="0.00" data-crown-dq>
        </label>
        <div class="tp-spl-control-group">
          <label class="tp-spl-label" for="crown-grav-mode" data-en="Mixed Gravitational Anomaly Gate (G5)" data-es="Compuerta de Anomalía Gravitatoria Mixta (G5)">Mixed Gravitational Anomaly Gate (G5)</label>
          <select id="crown-grav-mode" class="tp-spl-select" data-crown-grav>
            <option value="with_grav" selected data-en="[Grav]²U(1)_Y = 0 active — locks e = 6" data-es="[Grav]²U(1)_Y = 0 activa — fija e = 6">[Grav]²U(1)_Y = 0 active — locks e = 6</option>
            <option value="omit_grav_sym" data-en="Omit [Grav]²U(1)_Y — irrational e = (18(t²+3))^(1/3)" data-es="Omitir [Grav]²U(1)_Y — rama irracional e = (18(t²+3))^(1/3)">Omit [Grav]²U(1)_Y — irrational e = (18(t²+3))^(1/3)</option>
          </select>
        </div>
      </div>

      <div class="tp-essay-table-wrap">
        <table class="tp-telemetry-benchmark-table" data-crown-table>
          <caption data-en="8 Candidate Architectures × 7 Gates (SevenGateCrown.lean) · G1: Sub-50 µm Torsion (&lt;32.98 µm) · G2: Lorentz PPN &amp; Ghost-Free Spin-2 · G3: Tripartite Mermin (⟨M₃⟩ &gt; 2) · G4: Clock &amp; TUR Floor (Q_TUR ≥ 2) · G5: Chiral Anomaly &amp; Domain Wall · G6: Null Horizon Vacuum Decoupling · G7: Entire UV Regularity (erf)" data-es="8 Arquitecturas Candidatas × 7 Compuertas (SevenGateCrown.lean) · G1: Torsión Sub-50 µm (&lt;32.98 µm) · G2: PPN Lorentz y Espín-2 sin Fantasmas · G3: Mermin Tripartito (⟨M₃⟩ &gt; 2) · G4: Reloj y Piso TUR (Q_TUR ≥ 2) · G5: Anomalía Quiral y Muro de Dominio · G6: Desacoplo en Horizonte Nulo · G7: Regularidad UV Entera (erf)">8 Candidate Architectures × 7 Gates (SevenGateCrown.lean) · G1: Sub-50 µm Torsion (&lt;32.98 µm) · G2: Lorentz PPN &amp; Ghost-Free Spin-2 · G3: Tripartite Mermin (⟨M₃⟩ &gt; 2) · G4: Clock &amp; TUR Floor (Q_TUR ≥ 2) · G5: Chiral Anomaly &amp; Domain Wall · G6: Null Horizon Vacuum Decoupling · G7: Entire UV Regularity (erf)</caption>
          <thead>
            <tr>
              <th scope="col" data-en="Candidate Architecture" data-es="Arquitectura Candidata">Candidate Architecture</th>
              <th scope="col" title="Sub-50 µm Torsion (&lt;32.98 µm)">G1</th>
              <th scope="col" title="Lorentz PPN &amp; Ghost-Free Spin-2">G2</th>
              <th scope="col" title="Tripartite Mermin (⟨M₃⟩ &gt; 2)">G3</th>
              <th scope="col" title="Clock &amp; TUR Floor (Q_TUR ≥ 2)">G4</th>
              <th scope="col" title="Chiral Anomaly &amp; Domain Wall">G5</th>
              <th scope="col" title="Null Horizon Vacuum Decoupling">G6</th>
              <th scope="col" title="Entire UV Regularity (erf)">G7</th>
              <th scope="col" data-en="Verdict" data-es="Veredicto">Verdict</th>
            </tr>
          </thead>
          <tbody>
{crown_tbody_html}
          </tbody>
        </table>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "cycle_affinity":
        svg_aria = (
            "Observatorio interactivo de afinidad cíclica iso-Po, piso Q_TUR mayor o igual que 2 y ruptura de monotonicidad en cuatro estados"
            if is_es
            else "Interactive iso-Po cycle affinity, Q_TUR >= 2 dissipation floor, and 4-state burst monotonicity observatory"
        )
        po_init = "P_o = 0.4000 (plano)" if is_es else "P_o = 0.4000 (flat)"
        panel3_init = (
            "3 · Densidad 4 Estados: Eq. (guiones) vs. Impulsada (sólida)"
            if is_es
            else "3 · 4-State Burst PDF: Eq. (dashed) vs. Driven O₁→O₂ (solid)"
        )
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="cycle_affinity" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Iso-P_o Cycle Affinity &amp; Burst Peak Observatory · ES.12" data-es="Observatorio Interactivo de Afinidad Cíclica Iso-P_o y Picos de Ráfaga · ES.12">Interactive Iso-P_o Cycle Affinity &amp; Burst Peak Observatory · ES.12</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Flat Scalar P_o = 0.40 vs. Cycle Affinity A(J), Heterogeneous Q_TUR ≥ 2 &amp; Dual-Open Burst Peak" data-es="Escalar Plano P_o = 0.40 frente a Afinidad A(J), Q_TUR ≥ 2 Heterogénea y Pico de Ráfaga">Flat Scalar P_o = 0.40 vs. Cycle Affinity A(J), Heterogeneous Q_TUR ≥ 2 &amp; Dual-Open Burst Peak</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 285" role="img" aria-label="{a(svg_aria)}">
          <rect x="8" y="8" width="544" height="269" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="34" fill="var(--tp-ink)" font-size="11.5" font-weight="700" data-en="1 · Stationary Open Fraction P_o (Identically 0.4000 across all J ≥ 0)" data-es="1 · Fracción Abierta Estacionaria P_o (Idéntica en 0.4000 para todo J ≥ 0)">1 · Stationary Open Fraction P_o (Identically 0.4000 across all J ≥ 0)</text>
          <rect x="24" y="42" width="230" height="16" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="po" x="24" y="42" width="92.0" height="16" rx="4" fill="var(--tp-verdigris)"/>
          <text data-cs-read="po" x="266" y="55" fill="var(--tp-ink)" font-family="monospace" font-size="12">{po_init}</text>

          <text x="24" y="86" fill="var(--tp-ink)" font-size="11.5" font-weight="700" data-en="2 · Cycle Affinity A = ln(Φ⁺/Φ⁻) &amp; Q_TUR ≥ 2 Floor" data-es="2 · Afinidad Cíclica A = ln(Φ⁺/Φ⁻) y Piso Q_TUR ≥ 2">2 · Cycle Affinity A = ln(Φ⁺/Φ⁻) &amp; Q_TUR ≥ 2 Floor</text>
          <rect x="24" y="94" width="230" height="16" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="aff" x="24" y="94" width="115.2" height="16" rx="4" fill="var(--tp-prussian)"/>
          <text data-cs-read="aff" x="266" y="107" fill="var(--tp-ink)" font-family="monospace" font-size="12">A = 4.007 k_B T · Q_TUR = 2.320</text>

          <text x="24" y="138" fill="var(--tp-ink)" font-size="11.5" font-weight="700" data-en="3 · 4-State Burst PDF: Eq. (dashed) vs. Driven O₁→O₂ (solid)" data-es="3 · Densidad 4 Estados: Eq. (guiones) vs. Impulsada (sólida)">{panel3_init}</text>
          <line x1="28" y1="252" x2="528" y2="252" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="28" y1="154" x2="28" y2="252" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <polyline data-ca-curve="eq" points="28,159 80,192 140,214 220,231 320,242 420,248 528,251" fill="none" stroke="var(--tp-minium)" stroke-width="2.2" stroke-dasharray="5 3"/>
          <polyline data-ca-curve="drv" points="28,231 58,214 98,209 150,216 220,229 340,242 528,250" fill="none" stroke="var(--tp-verdigris)" stroke-width="3.0"/>
          <circle data-ca-peak cx="100.3" cy="209.9" r="5.5" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.6"/>
          <text data-cs-read="burst" x="266" y="170" fill="var(--tp-ink)" font-family="monospace" font-size="11.5">f'_drv(0) = +31.0 s⁻² · t_peak = 94 ms</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Cycle driving flux J (s⁻¹)" data-es="Flujo cíclico impulsor J (s⁻¹)">Cycle driving flux J (s⁻¹)</span>
            <strong data-cs-read="flux">4.0 s⁻¹</strong>
            <input type="range" min="0" max="12" step="0.5" value="4.0" data-cs-input="flux">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Open internal rate k₁₂ (O₁ → O₂, s⁻¹)" data-es="Tasa interna abierta k₁₂ (O₁ → O₂, s⁻¹)">Open internal rate k₁₂ (O₁ → O₂, s⁻¹)</span>
            <strong data-cs-read="k12">8.0 s⁻¹</strong>
            <input type="range" min="1" max="16" step="0.5" value="8.0" data-cs-input="k12">
          </label>
          <div class="tp-essay-readout-box">
            <div><span data-en="Flux Ratio Φ⁺ / Φ⁻:" data-es="Razón de Flujo Φ⁺ / Φ⁻:">Flux Ratio Φ⁺ / Φ⁻:</span> <strong data-cs-read="ratio">55.0×</strong></div>
            <div><span data-en="Entropy Rate σ / k_B:" data-es="Tasa de Entropía σ / k_B:">Entropy Rate σ / k_B:</span> <strong data-cs-read="sigma">16.03 s⁻¹</strong></div>
            <div><span data-en="Eq. Slope f'_eq(0):" data-es="Pendiente Eq. f'_eq(0):">Eq. Slope f'_eq(0):</span> <strong data-cs-read="eqslope">−42.3 s⁻²</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Equilibrium-Entry Conflation Defect" data-es="Alternar Defecto de Entrada en Equilibrio">Toggle Equilibrium-Entry Conflation Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "embedding_sieve":
        svg_aria_en = "Interactive U-channel polyhedral self-intersection, generalized winding chambers, and hydrogel steric sieve observatory"
        svg_aria_es = "Observatorio interactivo de autointersección poliedral en canal en U, cámaras de devanado generalizado y criba estérica de hidrogel"
        svg_aria = svg_aria_es if is_es else svg_aria_en
        vol_init = "V = +24,480 mm³ (w ∈ {0,+1})"
        wall_init = "t_min = 8.0 mm · 0 cruces" if is_es else "t_min = 8.0 mm · 0 hits"
        gel_init = "c_pore = +135 nm · D/D₀ = 0.909"
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="embedding_sieve" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Polyhedral Winding &amp; Steric Clearance Observatory · ES.13" data-es="Observatorio Interactivo de Devanado Poliedral y Holgura Estérica · ES.13">Interactive Polyhedral Winding &amp; Steric Clearance Observatory · ES.13</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Positive Signed Volume vs. Disjoint Triangle Crossings, Complete Rays &amp; Steric Throat Slack" data-es="Volumen con Signo Positivo frente a Cruces Triangulares, Rayos Completos y Garganta Estérica">Positive Signed Volume vs. Disjoint Triangle Crossings, Complete Rays &amp; Steric Throat Slack</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 296" role="img" aria-label="{a(svg_aria)}" data-aria-en="{a(svg_aria_en)}" data-aria-es="{a(svg_aria_es)}">
          <rect x="8" y="8" width="544" height="280" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="32" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="1 · U-Channel Section (40 × 36 mm)" data-es="1 · Sección Canal U (40 × 36 mm)">1 · U-Channel Section (40 × 36 mm)</text>
          <rect x="66" y="56" width="144" height="104" fill="none" stroke="var(--tp-ink)" stroke-width="1.4" stroke-dasharray="4 3"/>
          <rect x="66" y="132" width="144" height="28" fill="var(--tp-verdigris)" fill-opacity="0.32" stroke="var(--tp-prussian)" stroke-width="1.6"/>
          <rect data-es-wall="left" x="66" y="56" width="28.8" height="76" fill="var(--tp-verdigris)" fill-opacity="0.48" stroke="var(--tp-prussian)" stroke-width="1.6"/>
          <rect data-es-wall="right" x="181.2" y="56" width="28.8" height="76" fill="var(--tp-verdigris)" fill-opacity="0.48" stroke="var(--tp-prussian)" stroke-width="1.6"/>
          <text data-cs-read="chamber_tag" x="138" y="150" text-anchor="middle" fill="var(--tp-ink)" font-family="monospace" font-size="12">w = +1</text>

          <text x="268" y="32" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="2 · Signed Divergence Volume" data-es="2 · Volumen con Signo">2 · Signed Divergence Volume</text>
          <rect x="268" y="40" width="256" height="15" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="vol" x="268" y="40" width="174.1" height="15" rx="4" fill="var(--tp-prussian)"/>
          <text data-cs-read="vol" x="268" y="71" fill="var(--tp-ink)" font-family="monospace" font-size="12">{vol_init}</text>

          <text x="268" y="98" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="3 · Complete Ray &amp; Intersection Gate" data-es="3 · Rayos Completos e Intersecciones">3 · Complete Ray &amp; Intersection Gate</text>
          <rect x="268" y="106" width="256" height="15" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="wall" x="268" y="106" width="170.7" height="15" rx="4" fill="var(--tp-verdigris)"/>
          <text data-cs-read="wall" x="268" y="137" fill="var(--tp-ink)" font-family="monospace" font-size="12">{wall_init}</text>

          <text x="24" y="186" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="4 · Steric Hydrogel Sieve D_eff / D₀(ξ) vs. Hard Throat ξ = d_p = 65 nm" data-es="4 · Criba Estérica D_eff / D₀(ξ) frente a Garganta Rígida ξ = d_p = 65 nm">4 · Steric Hydrogel Sieve D_eff / D₀(ξ) vs. Hard Throat ξ = d_p = 65 nm</text>
          <rect x="28" y="196" width="69.4" height="70" fill="var(--tp-minium-soft)"/>
          <line x1="97.4" y1="196" x2="97.4" y2="266" stroke="var(--tp-minium)" stroke-width="1.8" stroke-dasharray="4 3"/>
          <line x1="28" y1="266" x2="528" y2="266" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="28" y1="196" x2="28" y2="266" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <polyline data-es-gel-curve points="28,254 69,245 97,239 167,225 250,213 361,206 472,204 528,203" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.8"/>
          <circle data-es-gel-dot cx="472.4" cy="204.2" r="5.8" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.6"/>
          <text data-cs-read="gel" x="268" y="256" fill="var(--tp-ink)" font-family="monospace" font-size="12">{gel_init}</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Inner slot width w_in (W_out = 40 mm)" data-es="Ancho interior w_in (W_out = 40 mm)">Inner slot width w_in (W_out = 40 mm)</span>
            <strong data-cs-read="win">24 mm</strong>
            <input type="range" min="8" max="48" step="2" value="24" data-cs-input="win">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Hydrogel mesh spacing ξ (d_p = 65 nm)" data-es="Espaciamiento de malla ξ (d_p = 65 nm)">Hydrogel mesh spacing ξ (d_p = 65 nm)</span>
            <strong data-cs-read="xi">200 nm</strong>
            <input type="range" min="40" max="220" step="5" value="200" data-cs-input="xi">
          </label>
          <div class="tp-essay-readout-box">
            <div><span data-en="Nominal Wall Offset t_wall:" data-es="Espesor Nominal t_wall:">Nominal Wall Offset t_wall:</span> <strong data-cs-read="twall">8.0 mm</strong></div>
            <div><span data-en="Winding Spectrum:" data-es="Espectro de Devanado:">Winding Spectrum:</span> <strong data-cs-read="wspec">w ∈ {{0, +1}}</strong></div>
            <div><span data-en="Mesh Clearance Gate:" data-es="Compuerta de Pared:">Mesh Clearance Gate:</span> <strong data-cs-read="cgate" data-en="8.0 mm ≥ 4.0 mm (PASS)" data-es="8.0 mm ≥ 4.0 mm (PASA)">8.0 mm ≥ 4.0 mm (PASS)</strong></div>
            <div><span data-en="Rigid Pore Gate:" data-es="Compuerta de Poro Rígido:">Rigid Pore Gate:</span> <strong data-cs-read="pgate" data-en="+135 nm &gt; 0 (PASS)" data-es="+135 nm &gt; 0 (PASA)">+135 nm &gt; 0 (PASS)</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Naive Volume / Ray Defect" data-es="Alternar Defecto de Volumen / Rayo Parcial">Toggle Naive Volume / Ray Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "conductance_sieve":
        svg_aria_en = "Interactive series-parallel bottleneck throat, 4-node Kirchhoff Wheatstone bridge, and thermal-bridge shunt observatory"
        svg_aria_es = "Observatorio interactivo de garganta cuello de botella serie-paralelo, puente de Kirchhoff de 4 nodos y derivación térmica"
        svg_aria = svg_aria_es if is_es else svg_aria_en
        void_init = "Vacío = 0.925 (37/40)" if is_es else "Void = 0.925 (37/40)"
        gpar_init = "G_par = 14.5 (media)" if is_es else "G_par = 14.5 (mean)"
        gser_init = "G_ser = 6.4 (32/5 · −60%)" if is_es else "G_ser = 6.4 (32/5 · −60%)"
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="conductance_sieve" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Series–Parallel Bottleneck &amp; Kirchhoff Bridge Observatory · ES.14" data-es="Observatorio Interactivo de Gargantas Serie–Paralelo y Puente de Kirchhoff · ES.14">Interactive Series–Parallel Bottleneck &amp; Kirchhoff Bridge Observatory · ES.14</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Bulk Void Fraction vs. r⁴ Series Conductance, Wheatstone Cross-Throat &amp; Thermal Shunt" data-es="Fracción Vacía Global frente a Conductancia Serie r⁴, Garganta Cruzada y Puente Térmico">Bulk Void Fraction vs. r⁴ Series Conductance, Wheatstone Cross-Throat &amp; Thermal Shunt</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 316" role="img" aria-label="{a(svg_aria)}" data-aria-en="{a(svg_aria_en)}" data-aria-es="{a(svg_aria_es)}">
          <rect x="8" y="8" width="544" height="300" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="22" y="30" fill="var(--tp-ink)" font-size="12.5" font-weight="700" data-en="1 · 10% Series Constriction (r₂ / r₁)" data-es="1 · Constricción Serie 10% (r₂ / r₁)">1 · 10% Series Constriction (r₂ / r₁)</text>
          <rect x="22" y="44" width="212" height="82" fill="none" stroke="var(--tp-prussian)" stroke-width="1.4" stroke-dasharray="4 3"/>
          <rect x="22" y="48" width="90" height="74" fill="var(--tp-verdigris)" fill-opacity="0.24" stroke="var(--tp-prussian)" stroke-width="1.4"/>
          <rect x="144" y="48" width="90" height="74" fill="var(--tp-verdigris)" fill-opacity="0.24" stroke="var(--tp-prussian)" stroke-width="1.4"/>
          <rect data-cs-neck="passage" x="112" y="66.5" width="32" height="37" fill="var(--tp-sienna)" fill-opacity="0.34" stroke="var(--tp-minium)" stroke-width="1.8"/>
          <rect data-cs-neck="top" x="112" y="48" width="32" height="18.5" fill="var(--tp-minium)" fill-opacity="0.55"/>
          <rect data-cs-neck="bot" x="112" y="103.5" width="32" height="18.5" fill="var(--tp-minium)" fill-opacity="0.55"/>

          <text x="256" y="30" fill="var(--tp-ink)" font-size="12.5" font-weight="700" data-en="2 · Void &amp; G_par vs. Series G_ser" data-es="2 · Vacío y G_par vs. G_ser">2 · Void &amp; G_par vs. Series G_ser</text>
          <rect x="256" y="38" width="276" height="14" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="void" x="256" y="38" width="255.3" height="14" rx="4" fill="var(--tp-sienna)"/>
          <text data-cs-read="voidbar" x="256" y="66" fill="var(--tp-ink)" font-family="monospace" font-size="12.5">{void_init}</text>

          <rect x="256" y="76" width="276" height="14" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="gpar" x="256" y="76" width="250.1" height="14" rx="4" fill="var(--tp-prussian)"/>
          <text data-cs-read="gparbar" x="256" y="104" fill="var(--tp-ink)" font-family="monospace" font-size="12.5">{gpar_init}</text>

          <rect x="256" y="114" width="276" height="14" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="gser" x="256" y="114" width="110.4" height="14" rx="4" fill="var(--tp-minium)"/>
          <text data-cs-read="gserbar" x="256" y="142" fill="var(--tp-ink)" font-family="monospace" font-size="12.5">{gser_init}</text>

          <line x1="22" y1="154" x2="538" y2="154" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="22" y="174" fill="var(--tp-ink)" font-size="12.5" font-weight="700" data-en="3 · 4-Node Pore Bridge (16, 1, 1, 16) &amp; Rayleigh Gain G_eff(g₁₂)" data-es="3 · Puente de 4 Nodos (16, 1, 1, 16) y Ganancia de Rayleigh G_eff(g₁₂)">3 · 4-Node Pore Bridge (16, 1, 1, 16) &amp; Rayleigh Gain G_eff(g₁₂)</text>
          <line x1="48" y1="242" x2="128" y2="196" stroke="var(--tp-prussian)" stroke-width="5.0"/>
          <line x1="48" y1="242" x2="128" y2="288" stroke="var(--tp-sienna)" stroke-width="1.8"/>
          <line x1="128" y1="196" x2="208" y2="242" stroke="var(--tp-sienna)" stroke-width="1.8"/>
          <line x1="128" y1="288" x2="208" y2="242" stroke="var(--tp-prussian)" stroke-width="5.0"/>
          <line data-cs-diag x1="128" y1="196" x2="128" y2="288" stroke="var(--tp-verdigris)" stroke-width="3.6" stroke-dasharray="5 3"/>
          <circle cx="48" cy="242" r="9" fill="var(--tp-verdigris)" stroke="var(--tp-vellum)" stroke-width="1.8"/>
          <circle cx="128" cy="196" r="8" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.8"/>
          <circle cx="128" cy="288" r="8" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.8"/>
          <circle cx="208" cy="242" r="9" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.8"/>
          <text data-cs-read="lam2" x="22" y="302" fill="var(--tp-ink)" font-family="monospace" font-size="12.5">λ₂(L) &gt; 0 · s–t ok</text>

          <line x1="256" y1="278" x2="532" y2="278" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="256" y1="190" x2="256" y2="278" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <polyline data-cs-rayleigh-curve points="256,256.9 325,233.2 394,221.0 463,213.5 532,208.5" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.8"/>
          <circle data-cs-rayleigh-dot cx="394.0" cy="221.0" r="5.8" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.6"/>
          <text data-cs-read="bridge_svg" x="256" y="302" fill="var(--tp-ink)" font-family="monospace" font-size="12.5">G_eff = 5.09 (e = 8.0)</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Throat radius ratio r₂ / r₁ (10% neck)" data-es="Razón de radios r₂ / r₁ (cuello 10%)">Throat radius ratio r₂ / r₁ (10% neck)</span>
            <strong data-cs-read="rratio">0.50 (r₂ = 1.00)</strong>
            <input type="range" min="0" max="1" step="0.05" value="0.50" data-cs-input="rratio">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Cross-throat conductance g₁₂ (bridge)" data-es="Conductancia cruzada g₁₂ (puente)">Cross-throat conductance g₁₂ (bridge)</span>
            <strong data-cs-read="g12">8.0</strong>
            <input type="range" min="0" max="16" step="1" value="8" data-cs-input="g12">
          </label>
          <div class="tp-essay-readout-box">
            <div><span data-en="Overprediction G_par / G_ser:" data-es="Sobreestimación G_par / G_ser:">Overprediction G_par / G_ser:</span> <strong data-cs-read="overpred">2.266×</strong></div>
            <div><span data-en="Series Throat Gate (≥ 8.0):" data-es="Compuerta Serie (≥ 8.0):">Series Throat Gate (≥ 8.0):</span> <strong data-cs-read="tgate" data-en="6.40 < 8.0 (FAIL)" data-es="6.40 < 8.0 (FALLA)">6.40 &lt; 8.0 (FAIL)</strong></div>
            <div><span data-en="Wheatstone G_eff(g₁₂):" data-es="Puente Wheatstone G_eff(g₁₂):">Wheatstone G_eff(g₁₂):</span> <strong data-cs-read="geff" data-en="5.091 (2.70× vs. 0)" data-es="5.091 (2.70× frente a 0)">5.091 (2.70× vs. 0)</strong></div>
            <div><span data-en="1D Thermal Bridge (9:1):" data-es="Puente Térmico 1D (9:1):">1D Thermal Bridge (9:1):</span> <strong data-cs-read="tshunt" data-en="2.50 vs. 1.103 (2.266×)" data-es="2.50 vs. 1.103 (2.266×)">2.50 vs. 1.103 (2.266×)</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Naive Porosity / Arithmetic Defect" data-es="Alternar Defecto de Porosidad / Media Aritmética">Toggle Naive Porosity / Arithmetic Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "diffusive_lag_sieve":
        svg_aria_en = "Interactive parabolic L^2 time-lag scaling, two-layer sponge-barrier 9:1 stored-mass reversal, and reaction-diffusion Thiele screening observatory"
        svg_aria_es = "Observatorio interactivo de escala parabólica L^2, inversión 9:1 de masa almacenada en laminado de dos capas y cribado de reacción-difusión de Thiele"
        svg_aria = svg_aria_es if is_es else svg_aria_en
        slab_svg_init = "t_L = 0.167 vs. lin 0.333 (2.00×)"
        lam_svg_init = "M_eq = 9.00 · t_L = 6.00 (R = 10)"
        thiele_svg_init = "f_wall = 0.2658 (≤ 0.2727)"
        p_pts = []
        l_pts = []
        for idx_s in range(41):
            rr = (idx_s / 40.0) * 2.0
            sx = 32.0 + (rr / 2.0) * 228.0
            sy_p = 250.0 - (min(2.8, (2.0 / 3.0) * rr * rr) / 2.8) * 202.0
            sy_l = 250.0 - (min(2.8, (2.0 / 3.0) * rr) / 2.8) * 202.0
            p_pts.append(f"{sx:.1f},{sy_p:.1f}")
            l_pts.append(f"{sx:.1f},{sy_l:.1f}")
        para_poly = " ".join(p_pts)
        lin_poly = " ".join(l_pts)
        th_pts = []
        tb_pts = []
        for idx_t in range(41):
            ph = (idx_t / 40.0) * 5.0
            tx = 304.0 + (ph / 5.0) * 232.0
            ty_f = 276.0 - (1.0 / math.cosh(ph)) * 88.0
            ty_b = 276.0 - (24.0 / (24.0 + 12.0 * ph * ph + ph ** 4)) * 88.0
            th_pts.append(f"{tx:.1f},{ty_f:.1f}")
            tb_pts.append(f"{tx:.1f},{ty_b:.1f}")
        thiele_poly = " ".join(th_pts)
        taylor_poly = " ".join(tb_pts)
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="diffusive_lag_sieve" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Diffusive Lag, Laminate Reversal &amp; Thiele Sieve Observatory · ES.15" data-es="Observatorio Interactivo de Rezago Difusivo, Laminados y Criba de Thiele · ES.15">Interactive Diffusive Lag, Laminate Reversal &amp; Thiele Sieve Observatory · ES.15</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Parabolic L²/(6D) Scaling, 9:1 Two-Layer Storage Flip &amp; 1/cosh(φ) Screening" data-es="Escala Parabólica L²/(6D), Inversión 9:1 en Dos Capas y Cribado 1/cosh(φ)">Parabolic L²/(6D) Scaling, 9:1 Two-Layer Storage Flip &amp; 1/cosh(φ) Screening</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 316" role="img" aria-label="{a(svg_aria)}" data-aria-en="{a(svg_aria_en)}" data-aria-es="{a(svg_aria_es)}">
          <rect x="8" y="8" width="544" height="300" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="30" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="1 · Parabolic t_L vs. Linear Proxy" data-es="1 · t_L Parabólico vs. Proxy Lineal">1 · Parabolic t_L vs. Linear Proxy</text>
          <line x1="32" y1="250" x2="260" y2="250" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="32" y1="48" x2="32" y2="250" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="32" y1="232.0" x2="260" y2="232.0" stroke="var(--tp-minium)" stroke-width="1.4" stroke-dasharray="4 3"/>
          <polyline points="{lin_poly}" fill="none" stroke="var(--tp-sienna)" stroke-width="2.0" stroke-dasharray="5 3"/>
          <polyline points="{para_poly}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.8"/>
          <line data-dl-gap x1="89.0" y1="226.0" x2="89.0" y2="238.0" stroke="var(--tp-minium)" stroke-width="2.6"/>
          <circle data-dl-lin-dot cx="89.0" cy="226.0" r="4.8" fill="var(--tp-sienna)" stroke="var(--tp-vellum)" stroke-width="1.4"/>
          <circle data-dl-slab-dot cx="89.0" cy="238.0" r="5.6" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.6"/>
          <text data-cs-read="slab_svg" x="24" y="294" fill="var(--tp-ink)" font-family="monospace" font-size="11.5">{slab_svg_init}</text>

          <line x1="284" y1="22" x2="284" y2="296" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="304" y="30" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="2 · Two-Layer Activity p(x) &amp; M_eq" data-es="2 · Actividad p(x) en Dos Capas y M_eq">2 · Two-Layer Activity p(x) &amp; M_eq</text>
          <rect x="304" y="42" width="232" height="86" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <line x1="420" y1="42" x2="420" y2="128" stroke="var(--tp-rule)" stroke-width="1.3" stroke-dasharray="4 3"/>
          <polygon data-dl-fill points="304,128 304,50 420,57.8 536,128" fill="var(--tp-prussian)" fill-opacity="0.22"/>
          <polyline data-dl-profile points="304,50 420,57.8 536,128" fill="none" stroke="var(--tp-prussian)" stroke-width="2.8"/>
          <circle data-dl-int-dot cx="420" cy="57.8" r="5.2" fill="var(--tp-verdigris)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="lam_svg" x="304" y="146" fill="var(--tp-ink)" font-family="monospace" font-size="11.5">{lam_svg_init}</text>

          <line x1="296" y1="158" x2="544" y2="158" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="304" y="176" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="3 · Thiele Survival 1/cosh(φ) vs. Taylor" data-es="3 · Supervivencia 1/cosh(φ) vs. Taylor">3 · Thiele Survival 1/cosh(φ) vs. Taylor</text>
          <line x1="304" y1="276" x2="536" y2="276" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="304" y1="188" x2="304" y2="276" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="304" y1="267.2" x2="536" y2="267.2" stroke="var(--tp-minium)" stroke-width="1.3" stroke-dasharray="4 3"/>
          <polyline points="{taylor_poly}" fill="none" stroke="var(--tp-sienna)" stroke-width="1.9" stroke-dasharray="4 3"/>
          <polyline points="{thiele_poly}" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.8"/>
          <circle data-dl-thiele-dot cx="396.8" cy="252.6" r="5.4" fill="var(--tp-verdigris)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="thiele_svg" x="304" y="294" fill="var(--tp-ink)" font-family="monospace" font-size="11.5">{thiele_svg_init}</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Slab thickness ratio L / L₀ (L₀ = 2, D = 1)" data-es="Razón de espesor L / L₀ (L₀ = 2, D = 1)">Slab thickness ratio L / L₀ (L₀ = 2, D = 1)</span>
            <strong data-cs-read="lratio">0.50 (L = 1.00)</strong>
            <input type="range" min="0.25" max="2.0" step="0.05" value="0.50" data-cs-input="lratio">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Thiele modulus φ = L √(k / D)" data-es="Módulo de Thiele φ = L √(k / D)">Thiele modulus φ = L √(k / D)</span>
            <strong data-cs-read="phi">2.00 (Da = 4.00)</strong>
            <input type="range" min="0" max="5" step="0.25" value="2.0" data-cs-input="phi">
          </label>
          <button type="button" class="tp-cta" data-cs-order="sponge_first" aria-pressed="false" data-en="Layer Order: Sponge (1, 9) → Barrier (9, 1) ⇄ Flip" data-es="Orden: Esponja (1, 9) → Barrera (9, 1) ⇄ Invertir">Layer Order: Sponge (1, 9) → Barrier (9, 1) ⇄ Flip</button>
          <div class="tp-essay-readout-box">
            <div><span data-en="Parabolic Lag Gate (≥ 0.25):" data-es="Compuerta de Rezago (≥ 0.25):">Parabolic Lag Gate (≥ 0.25):</span> <strong data-cs-read="slab_lag" data-en="0.167 &lt; 0.25 (FAIL · 2.00× lin)" data-es="0.167 &lt; 0.25 (FALLA · 2.00× lin)">0.167 &lt; 0.25 (FAIL · 2.00× lin)</strong></div>
            <div><span data-en="Composite Laminate (R = 10):" data-es="Laminado Compuesto (R = 10):">Composite Laminate (R = 10):</span> <strong data-cs-read="laminate" data-en="t_L = 6.00 (2× sum) · M_eq = 9.00" data-es="t_L = 6.00 (2× suma) · M_eq = 9.00">t_L = 6.00 (2× sum) · M_eq = 9.00</strong></div>
            <div><span data-en="Thiele Back-Wall (≥ 0.10):" data-es="Pared Trasera Thiele (≥ 0.10):">Thiele Back-Wall (≥ 0.10):</span> <strong data-cs-read="thiele" data-en="0.2658 (η = 0.482 · PASS)" data-es="0.2658 (η = 0.482 · PASA)">0.2658 (η = 0.482 · PASS)</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Naive Linear / Zero-Reaction Defect" data-es="Alternar Defecto Lineal / Sin Reacción">Toggle Naive Linear / Zero-Reaction Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "damping_resonance_sieve":
        svg_aria_en = (
            "Three-zone damping paradox observatory: 1-DOF Kelvin-Voigt transmissibility crossover at r equals square root of two, "
            "single-port critical coupling absorption bell curve, and 2-DOF Den Hartog fixed-point curves"
        )
        svg_aria_es = (
            "Observatorio de tres zonas de paradojas de amortiguamiento: cruce de transmisibilidad Kelvin-Voigt en raíz de dos, "
            "curva de acoplamiento crítico de un puerto y puntos fijos de Den Hartog en dos grados de libertad"
        )
        svg_aria = svg_aria_es if is_es else svg_aria_en
        # Zone 1: static reference curves for zeta=0.1 (light) and zeta=1.0 (critical), r in [0.4, 3.5], T in [0, 3.0]
        kv_light_pts, kv_crit_pts = [], []
        for idx_k in range(63):
            rv = 0.4 + (idx_k / 62.0) * 3.1
            kx = 32.0 + ((rv - 0.4) / 3.1) * 228.0
            r2 = rv * rv
            d_l = (2.0 * 0.1 * rv) ** 2
            d_c = (2.0 * 1.0 * rv) ** 2
            tl = math.sqrt((1.0 + d_l) / ((1.0 - r2) ** 2 + d_l))
            tc = math.sqrt((1.0 + d_c) / ((1.0 - r2) ** 2 + d_c))
            kv_light_pts.append(f"{kx:.1f},{250.0 - (min(3.0, tl) / 3.0) * 202.0:.1f}")
            kv_crit_pts.append(f"{kx:.1f},{250.0 - (min(3.0, tc) / 3.0) * 202.0:.1f}")
        kv_light_poly = " ".join(kv_light_pts)
        kv_crit_poly = " ".join(kv_crit_pts)

        # Zone 2: single-port absorption A(ratio) over log10(gamma_i/gamma_r) in [-1, 1]
        cc_pts = []
        for idx_c in range(41):
            lg = -1.0 + (idx_c / 40.0) * 2.0
            rat = 10.0 ** lg
            av = (4.0 * rat) / ((1.0 + rat) ** 2)
            cx_v = 304.0 + ((lg + 1.0) / 2.0) * 232.0
            cy_v = 128.0 - av * 86.0
            cc_pts.append(f"{cx_v:.1f},{cy_v:.1f}")
        cc_poly = " ".join(cc_pts)

        # Zone 3: 2-DOF Den Hartog curve for default zeta2 = 0.20, mu = 0.1, f = 10/11, r in [0.55, 1.35], H1 in [0, 10]
        mu_i = 0.1
        f_i = 1.0 / 1.1
        f2_i = f_i * f_i
        dh_pts = []
        for idx_d in range(55):
            rv = 0.55 + (idx_d / 54.0) * 0.80
            r2 = rv * rv
            zt = (2.0 * 0.20 * f_i * rv) ** 2
            hv = math.sqrt(((f2_i - r2) ** 2 + zt) / max(((1.0 - r2) * (f2_i - r2) - mu_i * f2_i * r2) ** 2 + zt * ((1.0 - 1.1 * r2) ** 2), 1e-12))
            dx_v = 304.0 + ((rv - 0.55) / 0.80) * 232.0
            dy_v = 276.0 - (min(10.0, hv) / 10.0) * 88.0
            dh_pts.append(f"{dx_v:.1f},{dy_v:.1f}")
        dh_poly = " ".join(dh_pts)

        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="damping_resonance_sieve" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Damping Paradox, Critical Coupling &amp; Fixed-Point Observatory · ES.16" data-es="Observatorio Interactivo de Amortiguamiento, Acoplamiento Crítico y Puntos Fijos · ES.16">Interactive Damping Paradox, Critical Coupling &amp; Fixed-Point Observatory · ES.16</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Kelvin–Voigt r = √2 Crossover, Single-Port γ_i = γ_r Match &amp; Den Hartog Fixed Points" data-es="Cruce Kelvin–Voigt en r = √2, Acoplamiento γ_i = γ_r y Puntos Fijos de Den Hartog">Kelvin–Voigt r = √2 Crossover, Single-Port γ_i = γ_r Match &amp; Den Hartog Fixed Points</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 316" role="img" aria-label="{a(svg_aria)}" data-aria-en="{a(svg_aria_en)}" data-aria-es="{a(svg_aria_es)}">
          <rect x="8" y="8" width="544" height="300" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="30" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="1 · 1-DOF T(r, ζ) &amp; r = √2 Crossover" data-es="1 · 1-GDL T(r, ζ) y Cruce r = √2">1 · 1-DOF T(r, ζ) &amp; r = √2 Crossover</text>
          <line x1="32" y1="250" x2="260" y2="250" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="32" y1="48" x2="32" y2="250" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="106.6" y1="48" x2="106.6" y2="250" stroke="var(--tp-rule)" stroke-width="1.3" stroke-dasharray="4 3"/>
          <line x1="32" y1="182.7" x2="260" y2="182.7" stroke="var(--tp-rule)" stroke-width="1.2" stroke-dasharray="4 3"/>
          <line x1="32" y1="216.3" x2="260" y2="216.3" stroke="var(--tp-minium)" stroke-width="1.3" stroke-dasharray="4 3"/>
          <polyline points="{kv_light_poly}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.4"/>
          <polyline points="{kv_crit_poly}" fill="none" stroke="var(--tp-minium)" stroke-width="2.0" stroke-dasharray="5 3"/>
          <polyline data-dr-kv-curve points="{kv_crit_poly}" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.8"/>
          <line data-dr-kv-gap x1="223.2" y1="209.0" x2="223.2" y2="243.3" stroke="var(--tp-sienna)" stroke-width="2.4"/>
          <circle data-dr-naive-dot cx="223.2" cy="243.3" r="4.6" fill="var(--tp-sienna)" stroke="var(--tp-vellum)" stroke-width="1.4"/>
          <circle data-dr-kv-dot cx="223.2" cy="209.0" r="5.6" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.6"/>
          <text data-cs-read="kv_svg" x="24" y="294" fill="var(--tp-ink)" font-family="monospace" font-size="11.5">T = 0.6083 · T² = 0.3700 (r = 3.00)</text>

          <line x1="284" y1="22" x2="284" y2="296" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="304" y="30" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="2 · Single-Port A(γ_i / γ_r) &amp; Γ" data-es="2 · Un Puerto A(γ_i / γ_r) y Γ">2 · Single-Port A(γ_i / γ_r) &amp; Γ</text>
          <rect x="304" y="42" width="232" height="86" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <line x1="420" y1="42" x2="420" y2="128" stroke="var(--tp-verdigris)" stroke-width="1.3" stroke-dasharray="4 3"/>
          <line x1="304" y1="63.5" x2="536" y2="63.5" stroke="var(--tp-sienna)" stroke-width="1.2" stroke-dasharray="4 3"/>
          <polyline points="{cc_poly}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.6"/>
          <circle data-dr-cc-dot cx="530.7" cy="97.0" r="5.4" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="cc_svg" x="304" y="146" fill="var(--tp-ink)" font-family="monospace" font-size="11.5">A = 0.360 · Γ = -0.80 (9:1)</text>

          <line x1="296" y1="158" x2="544" y2="158" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="304" y="176" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="3 · 2-DOF Den Hartog Fixed Points (μ = 0.1)" data-es="3 · Puntos Fijos Den Hartog (μ = 0.1)">3 · 2-DOF Den Hartog Fixed Points (μ = 0.1)</text>
          <line x1="304" y1="276" x2="536" y2="276" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="304" y1="188" x2="304" y2="276" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="304" y1="235.7" x2="536" y2="235.7" stroke="var(--tp-sienna)" stroke-width="1.2" stroke-dasharray="4 3"/>
          <polyline data-dr-dh-curve points="{dh_poly}" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.6"/>
          <circle cx="389.0" cy="235.7" r="4.6" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.4"/>
          <circle cx="449.7" cy="235.7" r="4.6" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.4"/>
          <text data-cs-read="dh_svg" x="304" y="294" fill="var(--tp-ink)" font-family="monospace" font-size="11.5" data-en="peak H₁ = 4.65 · FP = 4.58 (ζ₂ = 0.20)" data-es="pico H₁ = 4.65 · PF = 4.58 (ζ₂ = 0.20)">peak H₁ = 4.65 · FP = 4.58 (ζ₂ = 0.20)</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="1-DOF frequency ratio r = ω / ω₀" data-es="Razón de frecuencia 1-GDL r = ω / ω₀">1-DOF frequency ratio r = ω / ω₀</span>
            <strong data-cs-read="freq_r">3.00 (r² = 9.00)</strong>
            <input type="range" min="0.40" max="3.50" step="0.05" value="3.00" data-cs-input="freq_r">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="1-DOF Kelvin–Voigt damping ratio ζ" data-es="Amortiguamiento Kelvin–Voigt 1-GDL ζ">1-DOF Kelvin–Voigt damping ratio ζ</span>
            <strong data-cs-read="zeta1">1.00</strong>
            <input type="range" min="0.10" max="1.50" step="0.05" value="1.00" data-cs-input="zeta1">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="2-DOF absorber damping ζ₂ (μ = 0.1, f = 10/11)" data-es="Amortiguamiento del absorbedor ζ₂ (μ = 0.1, f = 10/11)">2-DOF absorber damping ζ₂ (μ = 0.1, f = 10/11)</span>
            <strong data-cs-read="zeta2">0.20</strong>
            <input type="range" min="0.02" max="2.00" step="0.02" value="0.20" data-cs-input="zeta2">
          </label>
          <button type="button" class="tp-cta" data-cs-ccmode="undercoupled" aria-pressed="false" data-en="Single-Port Ratio: γ_i/γ_r = 9:1 (Undercoupled) ⇄ Cycle" data-es="Razón de Un Puerto: γ_i/γ_r = 9:1 (Subacoplado) ⇄ Cambiar">Single-Port Ratio: γ_i/γ_r = 9:1 (Undercoupled) ⇄ Cycle</button>
          <div class="tp-essay-readout-box">
            <div><span data-en="1-DOF Isolation (T² ≤ 0.25):" data-es="Aislamiento 1-GDL (T² ≤ 0.25):">1-DOF Isolation (T² ≤ 0.25):</span> <strong data-cs-read="kv_gate" data-en="T² = 0.3700 &gt; 0.25 (FAIL · 4.18× vs ζ=0.1)" data-es="T² = 0.3700 &gt; 0.25 (FALLA · 4.18× vs ζ=0.1)">T² = 0.3700 &gt; 0.25 (FAIL · 4.18× vs ζ=0.1)</strong></div>
            <div><span data-en="Single-Port Coupling (A ≥ 0.75):" data-es="Acoplamiento Un Puerto (A ≥ 0.75):">Single-Port Coupling (A ≥ 0.75):</span> <strong data-cs-read="cc_gate" data-en="A = 0.360 &lt; 0.75 (FAIL · Γ = -0.80)" data-es="A = 0.360 &lt; 0.75 (FALLA · Γ = -0.80)">A = 0.360 &lt; 0.75 (FAIL · Γ = -0.80)</strong></div>
            <div><span data-en="Den Hartog Peak (≥ √21 = 4.58):" data-es="Pico Den Hartog (≥ √21 = 4.58):">Den Hartog Peak (≥ √21 = 4.58):</span> <strong data-cs-read="dh_gate" data-en="peak 4.65 · H₁(r_P,r_Q) = 4.58 (BALANCED)" data-es="pico 4.65 · H₁(r_P,r_Q) = 4.58 (BALANCEADO)">peak 4.65 · H₁(r_P,r_Q) = 4.58 (BALANCED)</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Naive Skyhook / Monotone-Friction Defect" data-es="Alternar Defecto Skyhook / Fricción Monótona">Toggle Naive Skyhook / Monotone-Friction Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "impedance_bragg_sieve":
        svg_aria_en = (
            "Three-zone impedance matching and Bragg bandgap observatory: lossless slab transmittance T(delta) between "
            "Z1 equals 1 and Z2 equals 9, Floquet half-trace tau(delta) stop-band dip, and periodic N-bilayer Bragg spectrum"
        )
        svg_aria_es = (
            "Observatorio de tres zonas de impedancia y banda prohibida de Bragg: transmisión de lámina T(delta) entre "
            "Z1 igual a 1 y Z2 igual a 9, semitraza de Floquet tau(delta) y espectro periódico de N bicapas de Bragg"
        )
        svg_aria = svg_aria_es if is_es else svg_aria_en

        # Zone 1: static reference curves for geometric mean Zm=3 (verdigris) and live Zm=5 (prussian) over delta/pi in [0, 1]
        qw_geom_pts, qw_live_pts = [], []
        for idx_q in range(61):
            u = idx_q / 60.0
            dl = u * math.pi
            c2 = math.cos(dl) ** 2
            s2 = math.sin(dl) ** 2
            qx = 32.0 + u * 228.0
            tg = 36.0 / (100.0 * c2 + 36.0 * s2)
            tl = 36.0 / (100.0 * c2 + ((5.0 + 9.0 / 5.0) ** 2) * s2)
            qw_geom_pts.append(f"{qx:.1f},{250.0 - tg * 202.0:.1f}")
            qw_live_pts.append(f"{qx:.1f},{250.0 - tl * 202.0:.1f}")
        qw_geom_poly = " ".join(qw_geom_pts)
        qw_live_poly = " ".join(qw_live_pts)

        # Zone 2: Floquet half-trace tau(delta) for ZA=1, ZB=2 over delta/pi in [0, 1]
        tau_pts = []
        for idx_t in range(49):
            u = idx_t / 48.0
            tv = 1.0 - 2.25 * (math.sin(u * math.pi) ** 2)
            tx = 304.0 + u * 232.0
            ty = 42.0 + ((1.2 - max(-2.2, tv)) / 3.4) * 86.0
            tau_pts.append(f"{tx:.1f},{ty:.1f}")
        tau_poly = " ".join(tau_pts)

        # Zone 3: Bragg spectrum T_N(delta) for default N=4, ZA=1, ZB=2, Z0=1
        bragg_pts = []
        for idx_b in range(61):
            u = idx_b / 60.0
            dl = u * math.pi
            c = math.cos(dl)
            s = math.sin(dl)
            m00 = complex(c * c - 0.5 * s * s, 0.0)
            m01 = complex(0.0, 3.0 * c * s)
            m10 = complex(0.0, 1.5 * c * s)
            m11 = complex(c * c - 2.0 * s * s, 0.0)
            tau = 0.5 * (m00 + m11).real
            u_p, u_c = 0.0, 1.0
            for _ in range(3):
                u_p, u_c = u_c, 2.0 * tau * u_c - u_p
            a00 = u_c * m00 - u_p
            a01 = u_c * m01
            a10 = u_c * m10
            a11 = u_c * m11 - u_p
            den = a00 + a01 + a10 + a11
            tb = 4.0 / (abs(den) ** 2)
            bx = 304.0 + u * 232.0
            by = 276.0 - min(1.0, max(0.0, tb)) * 88.0
            bragg_pts.append(f"{bx:.1f},{by:.1f}")
        bragg_poly = " ".join(bragg_pts)

        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="impedance_bragg_sieve" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Quarter-Wave Matching &amp; Periodic Bragg Observatory · ES.17" data-es="Observatorio Interactivo de Cuarto de Onda y Banda de Bragg · ES.17">Interactive Quarter-Wave Matching &amp; Periodic Bragg Observatory · ES.17</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Quarter-Wave Geometric Mean (Z_m = √(Z₁Z₂)), Floquet Half-Trace &amp; N-Bilayer Bragg Stop Band" data-es="Media Geométrica de Cuarto de Onda (Z_m = √(Z₁Z₂)), Semitraza de Floquet y Banda de Bragg">Quarter-Wave Geometric Mean (Z_m = √(Z₁Z₂)), Floquet Half-Trace &amp; N-Bilayer Bragg Stop Band</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 316" role="img" aria-label="{a(svg_aria)}" data-aria-en="{a(svg_aria_en)}" data-aria-es="{a(svg_aria_es)}">
          <rect x="8" y="8" width="544" height="300" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="30" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="1 · Lossless Slab T(δ) (Z₁ = 1, Z₂ = 9)" data-es="1 · Lámina T(δ) (Z₁ = 1, Z₂ = 9)">1 · Lossless Slab T(δ) (Z₁ = 1, Z₂ = 9)</text>
          <line x1="32" y1="250" x2="260" y2="250" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="32" y1="48" x2="32" y2="250" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="146.0" y1="48" x2="146.0" y2="250" stroke="var(--tp-rule)" stroke-width="1.3" stroke-dasharray="4 3"/>
          <line x1="32" y1="177.3" x2="260" y2="177.3" stroke="var(--tp-rule)" stroke-width="1.3" stroke-dasharray="4 3"/>
          <line x1="32" y1="68.2" x2="260" y2="68.2" stroke="var(--tp-sienna)" stroke-width="1.2" stroke-dasharray="4 3"/>
          <polyline points="{qw_geom_poly}" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.0" stroke-dasharray="5 3"/>
          <polyline data-ib-qw-curve points="{qw_live_poly}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.8"/>
          <circle data-ib-qw-dot cx="146.0" cy="92.7" r="5.6" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.6"/>
          <text data-cs-read="qw_svg" x="24" y="294" fill="var(--tp-ink)" font-family="monospace" font-size="11.5" data-en="T = 0.7785 · R = 0.2215 (Z_m = 5.0)" data-es="T = 0.7785 · R = 0.2215 (Z_m = 5.0)">T = 0.7785 · R = 0.2215 (Z_m = 5.0)</text>

          <line x1="284" y1="22" x2="284" y2="296" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="304" y="30" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="2 · Floquet Half-Trace τ(δ) &amp; Stop Band" data-es="2 · Semitraza τ(δ) y Banda Prohibida">2 · Floquet Half-Trace τ(δ) &amp; Stop Band</text>
          <rect x="304" y="42" width="232" height="86" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-ib-sb-band x="394.9" y="42" width="50.2" height="86" fill="var(--tp-minium-soft)"/>
          <line x1="304" y1="97.6" x2="536" y2="97.6" stroke="var(--tp-minium)" stroke-width="1.3" stroke-dasharray="4 3"/>
          <polyline data-ib-tau-curve points="{tau_poly}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.6"/>
          <circle data-ib-tau-dot cx="420.0" cy="104.0" r="5.2" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="tau_svg" x="304" y="146" fill="var(--tp-ink)" font-family="monospace" font-size="11.5" data-en="τ = -1.250 (STOP BAND · Z_B/Z_A = 2)" data-es="τ = -1.250 (BANDA PROH. · Z_B/Z_A = 2)">τ = -1.250 (STOP BAND · Z_B/Z_A = 2)</text>

          <line x1="296" y1="158" x2="544" y2="158" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="304" y="176" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="3 · Bragg T_N(δ) vs. Incoherent Stokes" data-es="3 · Bragg T_N(δ) vs. Stokes Incoherente">3 · Bragg T_N(δ) vs. Incoherent Stokes</text>
          <line x1="304" y1="276" x2="536" y2="276" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="304" y1="188" x2="304" y2="276" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line data-ib-stokes-line x1="304" y1="232.0" x2="536" y2="232.0" stroke="var(--tp-sienna)" stroke-width="1.4" stroke-dasharray="4 3"/>
          <polyline data-ib-bragg-curve points="{bragg_poly}" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.6"/>
          <circle data-ib-bragg-dot cx="420.0" cy="274.6" r="5.2" fill="var(--tp-verdigris)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="bragg_svg" x="304" y="294" fill="var(--tp-ink)" font-family="monospace" font-size="11.5" data-en="T_4 = 0.0155 · Stokes = 0.500 (32.25×)" data-es="T_4 = 0.0155 · Stokes = 0.500 (32.25×)">T_4 = 0.0155 · Stokes = 0.500 (32.25×)</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Matching layer impedance Z_m (between Z₁ = 1 and Z₂ = 9)" data-es="Impedancia de capa Z_m (entre Z₁ = 1 y Z₂ = 9)">Matching layer impedance Z_m (between Z₁ = 1 and Z₂ = 9)</span>
            <strong data-cs-read="slab_zm" data-en="5.0 (arith. mean)" data-es="5.0 (media aritm.)">5.0 (arith. mean)</strong>
            <input type="range" min="0.5" max="10.0" step="0.5" value="5.0" data-cs-input="slab_zm">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Phase thickness δ / π (0.50 = quarter-wave, 1.00 = half-wave)" data-es="Espesor de fase δ / π (0.50 = cuarto de onda, 1.00 = media onda)">Phase thickness δ / π (0.50 = quarter-wave, 1.00 = half-wave)</span>
            <strong data-cs-read="phase_frac">0.50 π (λ/4)</strong>
            <input type="range" min="0.00" max="1.00" step="0.05" value="0.50" data-cs-input="phase_frac">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Bragg bilayer count N (Z_A = 1, ambient Z₀ = 1)" data-es="Número de bicapas Bragg N (Z_A = 1, ambiente Z₀ = 1)">Bragg bilayer count N (Z_A = 1, ambient Z₀ = 1)</span>
            <strong data-cs-read="bragg_n" data-en="4 (8 active faces)" data-es="4 (8 caras activas)">4 (8 active faces)</strong>
            <input type="range" min="1" max="8" step="1" value="4" data-cs-input="bragg_n">
          </label>
          <button type="button" class="tp-cta" data-cs-zbmode="2" aria-pressed="false" data-en="Bragg Contrast: Z_B / Z_A = 2 (R_single = 1/9) ⇄ Cycle" data-es="Contraste Bragg: Z_B / Z_A = 2 (R_single = 1/9) ⇄ Cambiar">Bragg Contrast: Z_B / Z_A = 2 (R_single = 1/9) ⇄ Cycle</button>
          <div class="tp-essay-readout-box">
            <div><span data-en="Quarter-Wave Gate (T ≥ 0.90):" data-es="Compuerta Cuarto de Onda (T ≥ 0.90):">Quarter-Wave Gate (T ≥ 0.90):</span> <strong data-cs-read="qw_gate" data-en="T = 0.7785 &lt; 0.90 (FAIL · R = 22.15%)" data-es="T = 0.7785 &lt; 0.90 (FALLA · R = 22.15%)">T = 0.7785 &lt; 0.90 (FAIL · R = 22.15%)</strong></div>
            <div><span data-en="Floquet Bandgap (|τ| &gt; 1):" data-es="Banda de Floquet (|τ| &gt; 1):">Floquet Bandgap (|τ| &gt; 1):</span> <strong data-cs-read="tau_gate" data-en="τ = -1.250 &lt; -1 (IN STOP BAND)" data-es="τ = -1.250 &lt; -1 (EN BANDA PROHIBIDA)">τ = -1.250 &lt; -1 (IN STOP BAND)</strong></div>
            <div><span data-en="Bragg Mirror Gate (T_N ≤ 0.05):" data-es="Compuerta Espejo Bragg (T_N ≤ 0.05):">Bragg Mirror Gate (T_N ≤ 0.05):</span> <strong data-cs-read="bragg_gate" data-en="T_4 = 0.0155 ≤ 0.05 (PASS · 32.25× vs Stokes)" data-es="T_4 = 0.0155 ≤ 0.05 (PASA · 32.25× frente a Stokes)">T_4 = 0.0155 ≤ 0.05 (PASS · 32.25× vs Stokes)</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Arithmetic-Mean / Incoherent-Stokes Defect" data-es="Alternar Defecto Media Aritmética / Stokes Incoherente">Toggle Arithmetic-Mean / Incoherent-Stokes Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "buckling_snap_sieve":
        svg_aria_en = (
            "Three-zone elastic stability observatory: Euler and empirical Rankine-Gordon column curves, "
            "Koiter symmetric and asymmetric imperfection knockdowns, and shallow two-bar arch snap-through S-curve"
        )
        svg_aria_es = (
            "Observatorio de tres zonas de estabilidad elástica: curvas de Euler y Rankine-Gordon empírica, "
            "abatimientos por imperfección de Koiter simétrico y asimétrico, y curva S de chasquido en arco somero"
        )
        svg_aria = svg_aria_es if is_es else svg_aria_en

        # Zone 1: Rankine-Gordon P_RG(r_L) for K=1 (live prussian) and K=1/2 reference (verdigris dashed) over r_L in [0.5, 2.2]
        rg_cl_pts, rg_live_pts = [], []
        for idx_r in range(55):
            rl = 0.5 + (idx_r / 54.0) * 1.7
            rx = 32.0 + ((rl - 0.5) / 1.7) * 228.0
            pe_c = 1.0 / ((0.5 * rl) ** 2)
            pe_p = 1.0 / (rl * rl)
            prg_c = pe_c / (1.0 + pe_c)
            prg_p = pe_p / (1.0 + pe_p)
            rg_cl_pts.append(f"{rx:.1f},{250.0 - (prg_c / 1.1) * 202.0:.1f}")
            rg_live_pts.append(f"{rx:.1f},{250.0 - (prg_p / 1.1) * 202.0:.1f}")
        rg_cl_poly = " ".join(rg_cl_pts)
        rg_live_poly = " ".join(rg_live_pts)

        # Zone 2: Koiter symmetric 2/3 (prussian) and asymmetric 1/2 (minium) over xi in [0, 0.20]
        ks_pts, ka_pts = [], []
        for idx_k in range(51):
            xi_v = (idx_k / 50.0) * 0.20
            kx = 304.0 + (xi_v / 0.20) * 232.0
            if xi_v == 0.0:
                ls, la = 1.0, 1.0
            else:
                lo, hi = 0.0, 1.0
                for _ in range(34):
                    mid = 0.5 * (lo + hi)
                    if 4.0 * (1.0 - mid) ** 3 > 27.0 * (mid * xi_v) ** 2:
                        lo = mid
                    else:
                        hi = mid
                ls = 0.5 * (lo + hi)
                bb = 1.0 + 2.0 * xi_v
                la = bb - math.sqrt(bb * bb - 1.0)
            ks_pts.append(f"{kx:.1f},{128.0 - ls * 86.0:.1f}")
            ka_pts.append(f"{kx:.1f},{128.0 - la * 86.0:.1f}")
        ks_poly = " ".join(ks_pts)
        ka_poly = " ".join(ka_pts)

        # Zone 3: Shallow two-bar arch q(u) = u(u-1)(u-2) over u in [0, 2.20], q in [-0.45, 0.55] (zero clip)
        arch_pts = []
        for idx_a in range(61):
            uv = (idx_a / 60.0) * 2.20
            qv = uv * (uv - 1.0) * (uv - 2.0)
            ax = 304.0 + (uv / 2.20) * 232.0
            ay = 276.0 - ((max(-0.45, min(0.55, qv)) + 0.45) / 1.0) * 88.0
            arch_pts.append(f"{ax:.1f},{ay:.1f}")
        arch_poly = " ".join(arch_pts)

        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="buckling_snap_sieve" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Elastic Stability, Koiter Knockdown &amp; Snap-Through Observatory · ES.19" data-es="Observatorio Interactivo de Pandeo, Koiter y Chasquido Súbito · ES.19">Interactive Elastic Stability, Koiter Knockdown &amp; Snap-Through Observatory · ES.19</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Euler 16× Support Span, Koiter Knockdown Laws &amp; Shallow-Arch Snap-Through (ΔΠ = 3/4)" data-es="Rango 16× de Euler, Leyes de Koiter y Chasquido de Arco Somero (ΔΠ = 3/4)">Euler 16× Support Span, Koiter Knockdown Laws &amp; Shallow-Arch Snap-Through (ΔΠ = 3/4)</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 316" role="img" aria-label="{a(svg_aria)}" data-aria-en="{a(svg_aria_en)}" data-aria-es="{a(svg_aria_es)}">
          <rect x="8" y="8" width="544" height="300" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="30" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="1 · Euler &amp; Rankine–Gordon P_RG(r_L)" data-es="1 · Euler y Rankine–Gordon P_RG(r_L)">1 · Euler &amp; Rankine–Gordon P_RG(r_L)</text>
          <line x1="32" y1="250" x2="260" y2="250" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="32" y1="48" x2="32" y2="250" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="32" y1="66.4" x2="260" y2="66.4" stroke="var(--tp-rule)" stroke-width="1.2" stroke-dasharray="4 3"/>
          <line x1="32" y1="139.8" x2="260" y2="139.8" stroke="var(--tp-sienna)" stroke-width="1.2" stroke-dasharray="4 3"/>
          <polyline points="{rg_cl_poly}" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.0" stroke-dasharray="5 3"/>
          <polyline data-bs-rg-curve points="{rg_live_poly}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.8"/>
          <circle data-bs-rg-dot cx="99.1" cy="158.2" r="5.6" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.6"/>
          <text data-cs-read="col_svg" x="24" y="294" fill="var(--tp-ink)" font-family="monospace" font-size="11.5" data-en="P_E = 1.000 · P_RG = 0.500 (K = 1, r_L = 1.0)" data-es="P_E = 1.000 · P_RG = 0.500 (K = 1, r_L = 1.0)">P_E = 1.000 · P_RG = 0.500 (K = 1, r_L = 1.0)</text>

          <line x1="284" y1="22" x2="284" y2="296" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="304" y="30" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="2 · Koiter Knockdown λ_c(ξ)" data-es="2 · Abatimiento de Koiter λ_c(ξ)">2 · Koiter Knockdown λ_c(ξ)</text>
          <rect x="304" y="42" width="232" height="86" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <line x1="304" y1="50.6" x2="536" y2="50.6" stroke="var(--tp-sienna)" stroke-width="1.2" stroke-dasharray="4 3"/>
          <polyline points="{ks_poly}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.4"/>
          <polyline points="{ka_poly}" fill="none" stroke="var(--tp-minium)" stroke-width="2.4" stroke-dasharray="4 2"/>
          <circle data-bs-koiter-dot cx="350.4" cy="58.5" r="5.2" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="koiter_svg" x="304" y="146" fill="var(--tp-ink)" font-family="monospace" font-size="11.5" data-en="λ_c = 0.8082 (Sym 2/3 · ξ = 0.0400)" data-es="λ_c = 0.8082 (Sim 2/3 · ξ = 0.0400)">λ_c = 0.8082 (Sym 2/3 · ξ = 0.0400)</text>

          <line x1="296" y1="158" x2="544" y2="158" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="304" y="176" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="3 · Arch Snap-Through q(u; θ₀)" data-es="3 · Chasquido de Arco q(u; θ₀)">3 · Arch Snap-Through q(u; θ₀)</text>
          <line x1="304" y1="236.4" x2="536" y2="236.4" stroke="var(--tp-ink)" stroke-width="1.1" stroke-dasharray="3 3"/>
          <line x1="304" y1="276" x2="536" y2="276" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="304" y1="188" x2="304" y2="276" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line data-bs-jump-line x1="348.6" y1="202.5" x2="531.2" y2="202.5" stroke="var(--tp-sienna)" stroke-width="1.8" stroke-dasharray="4 2"/>
          <polyline data-bs-arch-curve points="{arch_poly}" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.6"/>
          <circle data-bs-arch-dot cx="348.6" cy="202.5" r="5.2" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="arch_svg" x="304" y="294" fill="var(--tp-ink)" font-family="monospace" font-size="11.5" data-en="q_max = 0.3849 · u_* = 0.423 (θ₀ = 0.00)" data-es="q_max = 0.3849 · u_* = 0.423 (θ₀ = 0.00)">q_max = 0.3849 · u_* = 0.423 (θ₀ = 0.00)</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Column length ratio r_L = L / L₀ (P_y = P_{{E,0}} = 1)" data-es="Razón de largo r_L = L / L₀ (P_y = P_{{E,0}} = 1)">Column length ratio r_L = L / L₀ (P_y = P_{{E,0}} = 1)</span>
            <strong data-cs-read="col_rl" data-en="1.00 (crossover)" data-es="1.00 (cruce)">1.00 (crossover)</strong>
            <input type="range" min="0.50" max="2.20" step="0.10" value="1.00" data-cs-input="col_rl">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Koiter geometric imperfection ξ (0.000 to 0.200)" data-es="Imperfección geométrica de Koiter ξ (0.000 a 0.200)">Koiter geometric imperfection ξ (0.000 to 0.200)</span>
            <strong data-cs-read="koiter_xi">0.0400 (4.00%)</strong>
            <input type="range" min="0.000" max="0.200" step="0.0025" value="0.0400" data-cs-input="koiter_xi">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Two-bar truss initial rise slope θ₀ = h / L" data-es="Pendiente inicial de la armadura θ₀ = h / L">Two-bar truss initial rise slope θ₀ = h / L</span>
            <strong data-cs-read="arch_theta" data-en="0.00 (shallow limit)" data-es="0.00 (límite somero)">0.00 (shallow limit)</strong>
            <input type="range" min="0.00" max="0.40" step="0.05" value="0.00" data-cs-input="arch_theta">
          </label>
          <button type="button" class="tp-cta" data-cs-kmode="1" aria-pressed="false" data-en="Support: Pinned–Pinned (K = 1) ⇄ Cycle K" data-es="Apoyo: Articulada (K = 1) ⇄ Cambiar K">Support: Pinned–Pinned (K = 1) ⇄ Cycle K</button>
          <button type="button" class="tp-cta" data-cs-koitermode="sym" aria-pressed="false" data-en="Koiter Mode: Symmetric 2/3-Power ⇄ Asymmetric 1/2" data-es="Modo Koiter: Simétrico 2/3 ⇄ Asimétrico 1/2">Koiter Mode: Symmetric 2/3-Power ⇄ Asymmetric 1/2</button>
          <div class="tp-essay-readout-box">
            <div><span data-en="Gate 1 (P_RG ≥ 0.60):" data-es="Compuerta 1 (P_RG ≥ 0.60):">Gate 1 (P_RG ≥ 0.60):</span> <strong data-cs-read="col_gate" data-en="P_RG = 0.500 &lt; 0.60 (FAIL · P_E = 1.000)" data-es="P_RG = 0.500 &lt; 0.60 (FALLA · P_E = 1.000)">P_RG = 0.500 &lt; 0.60 (FAIL · P_E = 1.000)</strong></div>
            <div><span data-en="Gate 2 (λ_c ≥ 0.90):" data-es="Compuerta 2 (λ_c ≥ 0.90):">Gate 2 (λ_c ≥ 0.90):</span> <strong data-cs-read="koiter_gate" data-en="λ_c = 0.8082 &lt; 0.90 (FAIL · linear 0.9600)" data-es="λ_c = 0.8082 &lt; 0.90 (FALLA · lineal 0.9600)">λ_c = 0.8082 &lt; 0.90 (FAIL · linear 0.9600)</strong></div>
            <div><span data-en="Gate 3 (q_max vs. q = 0.40):" data-es="Compuerta 3 (q_max vs. q = 0.40):">Gate 3 (q_max vs. q = 0.40):</span> <strong data-cs-read="arch_gate" data-en="q_max = 0.3849 &lt; 0.40 (SNAPS · u_land = 2.155)" data-es="q_max = 0.3849 &lt; 0.40 (SALTA · u_land = 2.155)">q_max = 0.3849 &lt; 0.40 (SNAPS · u_land = 2.155)</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Naive Linear / Min-Cap Planted Defect" data-es="Alternar Defecto Lineal / Tope Mínimo Ingenuo">Toggle Naive Linear / Min-Cap Planted Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "fracture_fatigue_sieve":
        svg_aria_en = (
            "Three-zone fracture mechanics observatory showing Inglis elliptical stress concentration, "
            "Bažant Type-2 size effect crossover at D equals D0, and Paris m equals 4 fatigue life with Feddersen finite-width shift"
        )
        svg_aria_es = (
            "Observatorio de fractura de tres zonas mostrando concentración de Inglis, "
            "efecto de escala Tipo 2 de Bažant en D igual a D0 y vida de fatiga de Paris m igual a 4 con ajuste de Feddersen"
        )
        svg_aria = svg_aria_es if is_es else svg_aria_en

        # Zone 1: Inglis K_t(r) = 1 + 2r over r in [0.5, 8.0], K_t in [0, 18]
        kt_pts = []
        for idx_k in range(31):
            rv = 0.5 + (idx_k / 30.0) * 7.5
            kx = 32.0 + ((rv - 0.5) / 7.5) * 228.0
            ky = 250.0 - ((1.0 + 2.0 * rv) / 18.0) * 202.0
            kt_pts.append(f"{kx:.1f},{ky:.1f}")
        kt_poly = " ".join(kt_pts)
        # Default r = 4.0 -> K_t = 9.0
        kt_dot_x = 32.0 + ((4.0 - 0.5) / 7.5) * 228.0
        kt_dot_y = 250.0 - (9.0 / 18.0) * 202.0

        # Zone 2: Bažant Type-2 sigma_N/f_0 = 1/sqrt(1 + beta) over log10(beta) in [-1, log10(16)] (beta in [0.1, 16.0])
        bz_pts, nv_pts = [], []
        for idx_b in range(49):
            bv = 0.1 * ((160.0) ** (idx_b / 48.0))
            bx = 304.0 + (idx_b / 48.0) * 232.0
            s_bz = 1.0 / math.sqrt(1.0 + bv)
            s_nv = min(1.0, 1.0 / math.sqrt(bv))
            bz_pts.append(f"{bx:.1f},{128.0 - s_bz * 82.0:.1f}")
            nv_pts.append(f"{bx:.1f},{128.0 - s_nv * 82.0:.1f}")
        bz_poly = " ".join(bz_pts)
        nv_poly = " ".join(nv_pts)
        # Default beta = 1.0 -> log10(1) = 0 -> frac = 1 / log10(160)
        bz_frac1 = (0.0 - (-1.0)) / (math.log10(16.0) - (-1.0))
        bz_dot_x = 304.0 + bz_frac1 * 232.0
        bz_dot_y = 128.0 - math.sqrt(0.5) * 82.0

        # Zone 3: Paris m = 4 relative life 1/s^4 vs naive 1/s over s in [0.80, 2.00], life in [0, 1.20]
        p4_pts, pl_pts = [], []
        for idx_p in range(49):
            sv = 0.80 + (idx_p / 48.0) * 1.20
            px = 304.0 + ((sv - 0.80) / 1.20) * 232.0
            l4 = min(1.20, 1.0 / (sv ** 4))
            ll = min(1.20, 1.0 / sv)
            p4_pts.append(f"{px:.1f},{276.0 - (l4 / 1.20) * 88.0:.1f}")
            pl_pts.append(f"{px:.1f},{276.0 - (ll / 1.20) * 88.0:.1f}")
        p4_poly = " ".join(p4_pts)
        pl_poly = " ".join(pl_pts)
        # Default s = 1.25 -> 1/s^4 = 256/625 = 0.4096
        p_dot_x = 304.0 + ((1.25 - 0.80) / 1.20) * 232.0
        p_dot_y = 276.0 - ((256.0 / 625.0) / 1.20) * 88.0

        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="fracture_fatigue_sieve" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Fracture, Size Effect &amp; Fatigue Observatory · ES.23" data-es="Observatorio Interactivo de Fractura, Escala y Fatiga · ES.23">Interactive Fracture, Size Effect &amp; Fatigue Observatory · ES.23</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Inglis Stress Concentration, Bažant Type-2 Crossover &amp; Paris m = 4 Fatigue Cliff" data-es="Concentración de Inglis, Cruce Tipo 2 de Bažant y Precipicio de Fatiga Paris m = 4">Inglis Stress Concentration, Bažant Type-2 Crossover &amp; Paris m = 4 Fatigue Cliff</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 316" role="img" aria-label="{a(svg_aria)}" data-aria-en="{a(svg_aria_en)}" data-aria-es="{a(svg_aria_es)}">
          <rect x="8" y="8" width="544" height="300" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="30" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="1 · Inglis Uniaxial K_t(r) = 1 + 2r" data-es="1 · Inglis Uniaxial K_t(r) = 1 + 2r">1 · Inglis Uniaxial K_t(r) = 1 + 2r</text>
          <line x1="32" y1="250" x2="260" y2="250" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="32" y1="48" x2="32" y2="250" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="32" y1="193.9" x2="260" y2="193.9" stroke="var(--tp-verdigris)" stroke-width="1.2" stroke-dasharray="4 3"/>
          <line x1="32" y1="238.8" x2="260" y2="238.8" stroke="var(--tp-sienna)" stroke-width="1.2" stroke-dasharray="4 3"/>
          <polyline data-ff-kt-curve points="{kt_poly}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.8"/>
          <circle data-ff-kt-dot cx="{kt_dot_x:.1f}" cy="{kt_dot_y:.1f}" r="5.6" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.6"/>
          <text data-cs-read="kt_svg" x="24" y="294" fill="var(--tp-ink)" font-family="monospace" font-size="11.5" data-en="K_t = 9.00 · σ_max/σ_u = 1.80 (r = 4.0)" data-es="K_t = 9.00 · σ_max/σ_u = 1.80 (r = 4.0)">K_t = 9.00 · σ_max/σ_u = 1.80 (r = 4.0)</text>

          <line x1="284" y1="22" x2="284" y2="296" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="304" y="30" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="2 · Bažant Type-2 σ_N / f₀ (β = D/D₀)" data-es="2 · Bažant Tipo 2 σ_N / f₀ (β = D/D₀)">2 · Bažant Type-2 σ_N / f₀ (β = D/D₀)</text>
          <rect x="304" y="42" width="232" height="86" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <line x1="304" y1="62.4" x2="536" y2="62.4" stroke="var(--tp-verdigris)" stroke-width="1.1" stroke-dasharray="4 3"/>
          <polyline points="{nv_poly}" fill="none" stroke="var(--tp-sienna)" stroke-width="1.8" stroke-dasharray="4 3"/>
          <polyline points="{bz_poly}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.6"/>
          <circle data-ff-bz-dot cx="{bz_dot_x:.1f}" cy="{bz_dot_y:.1f}" r="5.2" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="bz_svg" x="304" y="146" fill="var(--tp-ink)" font-family="monospace" font-size="11.5" data-en="σ_N/f₀ = 0.7071 (β = 1.00 · −29.3% vs min)" data-es="σ_N/f₀ = 0.7071 (β = 1.00 · −29.3% vs min)">σ_N/f₀ = 0.7071 (β = 1.00 · −29.3% vs min)</text>

          <line x1="296" y1="158" x2="544" y2="158" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="304" y="176" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="3 · Paris m = 4 Life &amp; Feddersen (2a_c/W)" data-es="3 · Vida Paris m = 4 y Feddersen (2a_c/W)">3 · Paris m = 4 Life &amp; Feddersen (2a_c/W)</text>
          <line x1="304" y1="239.3" x2="536" y2="239.3" stroke="var(--tp-verdigris)" stroke-width="1.1" stroke-dasharray="3 3"/>
          <line x1="304" y1="276" x2="536" y2="276" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="304" y1="188" x2="304" y2="276" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <polyline points="{pl_poly}" fill="none" stroke="var(--tp-sienna)" stroke-width="1.8" stroke-dasharray="4 3"/>
          <polyline data-ff-paris-curve points="{p4_poly}" fill="none" stroke="var(--tp-minium)" stroke-width="2.6"/>
          <circle data-ff-paris-dot cx="{p_dot_x:.1f}" cy="{p_dot_y:.1f}" r="5.2" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="paris_svg" x="304" y="294" fill="var(--tp-ink)" font-family="monospace" font-size="11.5" data-en="Life = 40.96% (s = 1.25 · 2a_c/W = 0.00)" data-es="Vida = 40.96% (s = 1.25 · 2a_c/W = 0.00)">Life = 40.96% (s = 1.25 · 2a_c/W = 0.00)</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Notch aspect ratio r = a/b (nominal load σ_nom/σ_u = 0.20)" data-es="Razón de muesca r = a/b (carga nominal σ_nom/σ_u = 0.20)">Notch aspect ratio r = a/b (nominal load σ_nom/σ_u = 0.20)</span>
            <strong data-cs-read="notch_r" data-en="4.0 (4:1 notch)" data-es="4.0 (muesca 4:1)">4.0 (4:1 notch)</strong>
            <input type="range" min="0.5" max="8.0" step="0.5" value="4.0" data-cs-input="notch_r">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Specimen size ratio β = D / D₀ (0.25 to 15.0)" data-es="Razón de tamaño β = D / D₀ (0.25 a 15.0)">Specimen size ratio β = D / D₀ (0.25 to 15.0)</span>
            <strong data-cs-read="size_beta" data-en="1.00 (crossover)" data-es="1.00 (cruce)">1.00 (crossover)</strong>
            <input type="range" min="0.25" max="15.00" step="0.25" value="1.00" data-cs-input="size_beta">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Cyclic stress scale s = Δσ / Δσ₀ (Paris m = 4)" data-es="Escala de esfuerzo cíclico s = Δσ / Δσ₀ (Paris m = 4)">Cyclic stress scale s = Δσ / Δσ₀ (Paris m = 4)</span>
            <strong data-cs-read="paris_s" data-en="1.25 (+25% load)" data-es="1.25 (+25% carga)">1.25 (+25% load)</strong>
            <input type="range" min="0.80" max="2.00" step="0.05" value="1.25" data-cs-input="paris_s">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Panel finite-width ratio u_max = 2a_c / W (≤ 0.70)" data-es="Razón de ancho finito u_max = 2a_c / W (≤ 0.70)">Panel finite-width ratio u_max = 2a_c / W (≤ 0.70)</span>
            <strong data-cs-read="fed_u" data-en="0.00 (infinite plate)" data-es="0.00 (placa infinita)">0.00 (infinite plate)</strong>
            <input type="range" min="0.00" max="0.70" step="0.10" value="0.00" data-cs-input="fed_u">
          </label>
          <div class="tp-essay-readout-box">
            <div><span data-en="Gate 1 (σ_max/σ_u ≤ 1.00):" data-es="Compuerta 1 (σ_max/σ_u ≤ 1.00):">Gate 1 (σ_max/σ_u ≤ 1.00):</span> <strong data-cs-read="kt_gate" data-en="1.80 &gt; 1.00 (FAIL · K_t = 9.0)" data-es="1.80 &gt; 1.00 (FALLA · K_t = 9.0)">1.80 &gt; 1.00 (FAIL · K_t = 9.0)</strong></div>
            <div><span data-en="Gate 2 (σ_N/f₀ ≥ 0.80):" data-es="Compuerta 2 (σ_N/f₀ ≥ 0.80):">Gate 2 (σ_N/f₀ ≥ 0.80):</span> <strong data-cs-read="bz_gate" data-en="0.7071 &lt; 0.80 (FAIL · naive 1.0000)" data-es="0.7071 &lt; 0.80 (FALLA · ingenua 1.0000)">0.7071 &lt; 0.80 (FAIL · naive 1.0000)</strong></div>
            <div><span data-en="Gate 3 (Life ≥ 50%):" data-es="Compuerta 3 (Vida ≥ 50%):">Gate 3 (Life ≥ 50%):</span> <strong data-cs-read="paris_gate" data-en="40.96% &lt; 50% (FAIL · N_f = 3.69)" data-es="40.96% &lt; 50% (FALLA · N_f = 3.69)">40.96% &lt; 50% (FAIL · N_f = 3.69)</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Nominal / Piecewise / Linear Planted Defect" data-es="Alternar Defecto Nominal / Lineal Ingenuo">Toggle Nominal / Piecewise / Linear Planted Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "wind_chill_curves":
        from folios.essays.e26_stronger_wind_feels_warmer import (
            wcet_cylinder as _wc_i,
            wcet_nws_clamped as _wn_i,
            wcet_siple as _ws_i,
        )
        svg_aria_en = "Wind-chill equivalent temperature versus wind speed: two-resistance cheek balance and 2001 operational curve compared against Siple and Passel (1945) and the air-temperature ceiling"
        svg_aria_es = "Temperatura equivalente por viento frente a velocidad del viento: balance de dos resistencias y curva operativa de 2001 frente a Siple y Passel (1945) y el techo del aire"
        svg_aria = svg_aria_es if is_es else svg_aria_en
        t0, v0 = -20.0, 36.0
        y_min, y_max = -56.0, 12.0
        def _wx26(vv: float) -> float:
            return 56.0 + (vv / 55.0) * 474.0
        def _wy26(tv: float) -> float:
            return 222.0 - ((tv - y_min) / (y_max - y_min)) * 184.0
        v_pts = [0.0, 0.5, 1.0, 1.33, 1.34, 2.0] + [float(x) for x in range(3, 56)]
        cyl_pts = " ".join(f"{_wx26(vv):.1f},{_wy26(_wc_i(t0, vv)):.1f}" for vv in v_pts)
        nws_pts = " ".join(f"{_wx26(vv):.1f},{_wy26(_wn_i(t0, vv)):.1f}" for vv in v_pts)
        sip_pts = " ".join(f"{_wx26(vv):.1f},{_wy26(_ws_i(t0, vv)):.1f}" for vv in v_pts)
        vx0 = _wx26(v0)
        x25 = _wx26(25.0)
        cy0 = _wy26(_wc_i(t0, v0))
        sy0 = _wy26(_ws_i(t0, v0))
        ay0 = _wy26(t0)
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="wind_chill_curves" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        {bi("p", "Interactive Wind-Chill Observatory · ES.26", "Observatorio Interactivo de Sensación Térmica · ES.26", "tp-kicker")}
        {bi("h2", "Two-Resistance Cheek Balance vs. 2001 NWS & Siple–Passel Across Wind Speed", "Balance de Dos Resistencias frente a NWS 2001 y Siple–Passel Según el Viento", "tp-h2", 'id="inst-heading"')}
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 270" role="img" aria-label="{a(svg_aria)}" data-aria-en="{a(svg_aria_en)}" data-aria-es="{a(svg_aria_es)}">
          <rect x="6" y="6" width="548" height="258" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <line x1="56" y1="222" x2="530" y2="222" stroke="var(--tp-ink)" stroke-width="1.4"/>
          <line x1="56" y1="38" x2="56" y2="222" stroke="var(--tp-ink)" stroke-width="1.4"/>
          <line x1="{x25:.1f}" y1="38" x2="{x25:.1f}" y2="222" stroke="var(--tp-sienna)" stroke-width="1.3" stroke-dasharray="4 3"/>
          <line data-wc-air-line x1="56" y1="{ay0:.1f}" x2="530" y2="{ay0:.1f}" stroke="var(--tp-slate)" stroke-width="1.5" stroke-dasharray="6 4"/>
          <text data-wc-air-label x="64" y="{ay0 - 6:.1f}" fill="var(--tp-slate)" font-size="10" font-family="monospace">T = -20.0 °C</text>
          <text data-wc-ymax x="50" y="42" text-anchor="end" fill="var(--tp-ink)" font-size="10" font-family="monospace">+12°</text>
          <text data-wc-ymin x="50" y="224" text-anchor="end" fill="var(--tp-ink)" font-size="10" font-family="monospace">-56°</text>
          <text x="56" y="238" fill="var(--tp-ink)" font-size="10" font-family="monospace">0 m/s</text>
          <text x="{x25:.1f}" y="238" text-anchor="middle" fill="var(--tp-sienna)" font-size="10" font-family="monospace">25 m/s</text>
          <text x="530" y="238" text-anchor="end" fill="var(--tp-ink)" font-size="10" font-family="monospace">55 m/s</text>
          <polyline data-wc-nws-curve points="{nws_pts}" fill="none" stroke="var(--tp-sienna)" stroke-width="1.9" stroke-dasharray="5 3"/>
          <polyline data-wc-siple-curve points="{sip_pts}" fill="none" stroke="var(--tp-minium)" stroke-width="2.6"/>
          <polyline data-wc-cyl-curve points="{cyl_pts}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.8"/>
          <line data-wc-v-line x1="{vx0:.1f}" y1="38" x2="{vx0:.1f}" y2="222" stroke="var(--tp-rule)" stroke-width="1.2" stroke-dasharray="3 3"/>
          <circle data-wc-siple-dot cx="{vx0:.1f}" cy="{sy0:.1f}" r="5.2" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <circle data-wc-cyl-dot cx="{vx0:.1f}" cy="{cy0:.1f}" r="5.6" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="wc_legend" x="56" y="256" fill="var(--tp-ink)" font-size="10" font-family="monospace" data-en="Blue: Two-resistance cylinder · Red: Siple &amp; Passel (1945) · Dashed amber: NWS (2001)" data-es="Azul: Cilindro 2 resistencias · Rojo: Siple y Passel (1945) · Ámbar punteada: NWS (2001)">Blue: Two-resistance cylinder · Red: Siple &amp; Passel (1945) · Dashed amber: NWS (2001)</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            {bi("span", "Air temperature T (-45 to 5 °C)", "Temperatura del aire T (-45 a 5 °C)")}
            <strong data-cs-read="temp">-20.0 °C</strong>
            <input type="range" min="-45" max="5" step="1" value="-20" data-cs-input="temp">
          </label>
          <label class="tp-essay-ctrl">
            {bi("span", "10 m wind speed v (0 to 55 m/s)", "Velocidad del viento a 10 m v (0 a 55 m/s)")}
            <strong data-cs-read="wind">36.0 m/s (129.6 km/h)</strong>
            <input type="range" min="0" max="55" step="0.5" value="36" data-cs-input="wind">
          </label>
          <div class="tp-essay-readout-box">
            <div>{bi("span", "Two-resistance cylinder:", "Cilindro de dos resistencias:")} <strong data-cs-read="cylinder">-42.05 °C</strong></div>
            <div>{bi("span", "NWS (2001, active mode):", "NWS (2001, modo activo):")} <strong data-cs-read="nws">-41.34 °C</strong></div>
            <div>{bi("span", "Siple & Passel (1945):", "Siple y Passel (1945):")} <strong data-cs-read="siple">-49.86 °C</strong></div>
            <div>{bi("span", "Siple factor K(v):", "Factor K(v) de Siple:")} <strong data-cs-read="kfactor">34.45</strong></div>
          </div>
          <button type="button" class="tp-cta" data-wc-clamp aria-pressed="true" data-en="NWS 2001 Mode: Clamped (<4.8 km/h → T)" data-es="Modo NWS 2001: Acotada (<4.8 km/h → T)">NWS 2001 Mode: Clamped (&lt;4.8 km/h → T)</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "wet_bulb_curves":
        from folios.essays.e25_humid_air_cools_wet_cloth import wet_bulb as _wb_i, wet_bulb_ice as _wbi_i, wet_bulb_stull as _wbs_i
        svg_aria_en = "Wet-bulb temperature versus relative humidity: heat balance (liquid or ice wick) compared against Stull (2011) and the air-temperature ceiling"
        svg_aria_es = "Temperatura de bulbo húmedo frente a la humedad relativa: balance de calor (mecha líquida o hielo) comparado con Stull (2011) y el techo de temperatura del aire"
        svg_aria = svg_aria_es if is_es else svg_aria_en
        t0, rh0, p0 = -10.0, 30.0, 1013.25
        y_min, y_max = -13.5, -9.2
        def _wx(rv: float) -> float:
            return 56.0 + ((rv - 5.0) / 95.0) * 474.0
        def _wy(tv: float) -> float:
            return 222.0 - ((tv - y_min) / (y_max - y_min)) * 184.0
        rh_pts = list(range(5, 100, 2)) + [100]
        bal_pts = " ".join(f"{_wx(rv):.1f},{_wy(_wb_i(t0, rv, p0)):.1f}" for rv in rh_pts)
        ice_pts = " ".join(f"{_wx(rv):.1f},{_wy(_wbi_i(t0, rv, p0)):.1f}" for rv in rh_pts)
        stu_pts = " ".join(f"{_wx(rv):.1f},{_wy(_wbs_i(t0, rv, p0)):.1f}" for rv in rh_pts)
        dx0 = _wx(rh0)
        by0 = _wy(_wb_i(t0, rh0, p0))
        sy0 = _wy(_wbs_i(t0, rh0, p0))
        ay0 = _wy(t0)
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="wet_bulb_curves" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        {bi("p", "Interactive Psychrometric Observatory · ES.25", "Observatorio Psicrométrico Interactivo · ES.25", "tp-kicker")}
        {bi("h2", "Heat Balance vs. Stull Across Temperature, Humidity, Pressure & Wick Phase", "Balance de Calor frente a Stull Según Temperatura, Humedad, Presión y Fase de la Mecha", "tp-h2", 'id="inst-heading"')}
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 270" role="img" aria-label="{a(svg_aria)}" data-aria-en="{a(svg_aria_en)}" data-aria-es="{a(svg_aria_es)}">
          <rect x="6" y="6" width="548" height="258" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <line x1="56" y1="222" x2="530" y2="222" stroke="var(--tp-ink)" stroke-width="1.4"/>
          <line x1="56" y1="38" x2="56" y2="222" stroke="var(--tp-ink)" stroke-width="1.4"/>
          <line data-wb-air-line x1="56" y1="{ay0:.1f}" x2="530" y2="{ay0:.1f}" stroke="var(--tp-slate)" stroke-width="1.5" stroke-dasharray="6 4"/>
          <text data-wb-air-label x="64" y="{ay0 - 6:.1f}" fill="var(--tp-slate)" font-size="10" font-family="monospace">T = -10.0 °C</text>
          <text data-wb-ymax x="50" y="42" text-anchor="end" fill="var(--tp-ink)" font-size="10" font-family="monospace">-9.2°</text>
          <text data-wb-ymin x="50" y="224" text-anchor="end" fill="var(--tp-ink)" font-size="10" font-family="monospace">-13.5°</text>
          <text x="56" y="238" fill="var(--tp-ink)" font-size="10" font-family="monospace">5% RH</text>
          <text x="293" y="238" text-anchor="middle" fill="var(--tp-ink)" font-size="10" font-family="monospace">50% RH</text>
          <text x="530" y="238" text-anchor="end" fill="var(--tp-ink)" font-size="10" font-family="monospace">100% RH</text>
          <polyline data-wb-ice-curve points="{ice_pts}" fill="none" stroke="var(--tp-sienna)" stroke-width="1.8" stroke-dasharray="4 3"/>
          <polyline data-wb-stull-curve points="{stu_pts}" fill="none" stroke="var(--tp-minium)" stroke-width="2.6"/>
          <polyline data-wb-bal-curve points="{bal_pts}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.8"/>
          <line data-wb-rh-line x1="{dx0:.1f}" y1="38" x2="{dx0:.1f}" y2="222" stroke="var(--tp-rule)" stroke-width="1.2" stroke-dasharray="3 3"/>
          <circle data-wb-stull-dot cx="{dx0:.1f}" cy="{sy0:.1f}" r="5.2" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <circle data-wb-bal-dot cx="{dx0:.1f}" cy="{by0:.1f}" r="5.6" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="wb_legend" x="56" y="256" fill="var(--tp-ink)" font-size="10" font-family="monospace" data-en="Blue: Heat balance · Red: Stull (2011) · Dashed amber: Frozen ice wick (&lt;0 °C)" data-es="Azul: Balance de calor · Rojo: Stull (2011) · Ámbar punteada: Mecha congelada (&lt;0 °C)">Blue: Heat balance · Red: Stull (2011) · Dashed amber: Frozen ice wick (&lt;0 °C)</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            {bi("span", "Air temperature T (-20 to 50 °C)", "Temperatura del aire T (-20 a 50 °C)")}
            <strong data-cs-read="temp">-10.0 °C</strong>
            <input type="range" min="-20" max="50" step="1" value="-10" data-cs-input="temp">
          </label>
          <label class="tp-essay-ctrl">
            {bi("span", "Relative humidity RH (5 to 100%)", "Humedad relativa RH (5 a 100%)")}
            <strong data-cs-read="rh">30%</strong>
            <input type="range" min="5" max="100" step="1" value="30" data-cs-input="rh">
          </label>
          <label class="tp-essay-ctrl">
            {bi("span", "Station pressure P (650 to 1050 hPa)", "Presión de estación P (650 a 1050 hPa)")}
            <strong data-cs-read="pressure">1013 hPa</strong>
            <input type="range" min="650" max="1050" step="5" value="1013" data-cs-input="pressure">
          </label>
          <div class="tp-essay-readout-box">
            <div>{bi("span", "Heat balance (active wick):", "Balance de calor (mecha activa):")} <strong data-cs-read="balance">-12.35 °C</strong></div>
            <div>{bi("span", "Stull (2011) formula:", "Fórmula de Stull (2011):")} <strong data-cs-read="stull">-11.86 °C</strong></div>
            <div>{bi("span", "Difference (Stull − balance):", "Diferencia (Stull − balance):")} <strong data-cs-read="diff">+0.49 °C</strong></div>
            <div>{bi("span", "Dew point (liquid):", "Punto de rocío (líquido):")} <strong data-cs-read="dew">-24.21 °C</strong></div>
          </div>
          <button type="button" class="tp-cta" data-wb-phase aria-pressed="false" data-en="Switch Below-0 °C Wick: Liquid → Frozen Ice" data-es="Cambiar Mecha Bajo 0 °C: Líquida → Hielo">Switch Below-0 °C Wick: Liquid → Frozen Ice</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    if kind == "capillary_kelvin_sieve":
        from folios.essays.e24_capillary_wicking_kelvin_hysteresis_sieve import (
            find_wide_narrow_crossover as _cross24i,
            solve_washburn_gravity_u as _u24i,
        )
        svg_aria_en = (
            "Three-zone capillarity observatory: wide versus narrow gravity-restrained capillary rise crossover, "
            "opposing Young-Laplace pull versus Lucas-Washburn early wicking speed, and Cohan squared condensation hysteresis"
        )
        svg_aria_es = (
            "Observatorio capilar de tres zonas: cruce de ascenso con gravedad entre poro ancho y fino, "
            "succión Young-Laplace frente a rapidez inicial Lucas-Washburn e histéresis cuadrática de Cohan"
        )
        svg_aria = svg_aria_es if is_es else svg_aria_en

        # Zone 1: Wide (rho_w = 1) vs Narrow (default rho_n = 0.25) height h/h_0 over log10(t_tilde) in [-1.5, 2.35]
        w_pts, n_pts = [], []
        for idx_r in range(49):
            lt = -1.5 + (idx_r / 48.0) * 3.85
            tv = 10.0 ** lt
            rx = 32.0 + (idx_r / 48.0) * 228.0
            hw = _u24i(tv)
            hn = 4.0 * _u24i(tv / 64.0)
            w_pts.append(f"{rx:.1f},{250.0 - (hw / 4.25) * 202.0:.1f}")
            n_pts.append(f"{rx:.1f},{250.0 - (hn / 4.25) * 202.0:.1f}")
        w_poly = " ".join(w_pts)
        n_poly = " ".join(n_pts)
        cr_i = _cross24i(0.25)
        t_def = cr_i["t_cross"]
        lt_def = (math.log10(t_def) - (-1.5)) / 3.85
        r_dot_x = 32.0 + lt_def * 228.0
        w_dot_y = 250.0 - (_u24i(t_def) / 4.25) * 202.0
        n_dot_y = 250.0 - ((4.0 * _u24i(t_def / 64.0)) / 4.25) * 202.0

        # Zone 2: Opposing 1/rho_r (pull, clipped at 4.5) and sqrt(rho_r) (speed) over rho_r in [0.25, 1.50]
        pull_pts, spd_pts = [], []
        for idx_p in range(37):
            rv = 0.25 + (idx_p / 36.0) * 1.25
            px = 304.0 + ((rv - 0.25) / 1.25) * 232.0
            pull_pts.append(f"{px:.1f},{128.0 - (min(4.5, 1.0 / rv) / 4.5) * 82.0:.1f}")
            spd_pts.append(f"{px:.1f},{128.0 - (math.sqrt(rv) / 4.5) * 82.0:.1f}")
        pull_poly = " ".join(pull_pts)
        spd_poly = " ".join(spd_pts)
        p_dot_x = 304.0
        p_dot_y = 128.0 - (4.0 / 4.5) * 82.0
        s_dot_y = 128.0 - (0.5 / 4.5) * 82.0

        # Zone 3: Cohan RH_evap = RH_cond^2 vs reversible diagonal over RH_cond in [0.20, 0.95]
        ev_pts, rv_pts = [], []
        for idx_h in range(31):
            xv = 0.20 + (idx_h / 30.0) * 0.75
            hx = 304.0 + ((xv - 0.20) / 0.75) * 232.0
            ev_pts.append(f"{hx:.1f},{276.0 - (xv * xv) * 86.0:.1f}")
            rv_pts.append(f"{hx:.1f},{276.0 - xv * 86.0:.1f}")
        ev_poly = " ".join(ev_pts)
        rv_poly = " ".join(rv_pts)
        # Default RH_cond = 0.80 -> RH_evap = 0.64
        h_dot_x = 304.0 + ((0.80 - 0.20) / 0.75) * 232.0
        h_dot_y = 276.0 - 0.64 * 86.0
        h_rev_y = 276.0 - 0.80 * 86.0

        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="capillary_kelvin_sieve" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Capillarity, Washburn Crossover &amp; Kelvin Hysteresis Observatory · ES.24" data-es="Observatorio Interactivo de Capilaridad, Cruce Washburn e Histéresis Kelvin · ES.24">Interactive Capillarity, Washburn Crossover &amp; Kelvin Hysteresis Observatory · ES.24</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Wide vs. Narrow Gravity Race, Opposing Pull/Speed Curves &amp; Cohan Squared Hysteresis" data-es="Carrera con Gravedad Ancho vs. Fino, Succión/Rapidez Opuestas e Histéresis Cuadrática de Cohan">Wide vs. Narrow Gravity Race, Opposing Pull/Speed Curves &amp; Cohan Squared Hysteresis</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 316" role="img" aria-label="{a(svg_aria)}" data-aria-en="{a(svg_aria_en)}" data-aria-es="{a(svg_aria_es)}">
          <rect x="8" y="8" width="544" height="300" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <text x="24" y="30" fill="var(--tp-ink)" font-size="11" font-weight="700" data-en="1 · Gravity Race: ρ=1 vs. Narrow ρ_r" data-es="1 · Carrera: Ancho ρ=1 vs. Fino ρ_r">1 · Gravity Race: ρ=1 vs. Narrow ρ_r</text>
          <line x1="32" y1="250" x2="260" y2="250" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="32" y1="48" x2="32" y2="250" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line data-ck-wide-ceiling x1="32" y1="{250.0 - (1.0 / 4.25) * 202.0:.1f}" x2="260" y2="{250.0 - (1.0 / 4.25) * 202.0:.1f}" stroke="var(--tp-prussian)" stroke-width="1.1" stroke-dasharray="4 3"/>
          <line data-ck-time-line x1="{r_dot_x:.1f}" y1="48" x2="{r_dot_x:.1f}" y2="250" stroke="var(--tp-minium)" stroke-width="1.2" stroke-dasharray="4 3"/>
          <polyline data-ck-wide-curve points="{w_poly}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.6"/>
          <polyline data-ck-narrow-curve points="{n_poly}" fill="none" stroke="var(--tp-verdigris)" stroke-width="2.6"/>
          <circle data-ck-wide-dot cx="{r_dot_x:.1f}" cy="{w_dot_y:.1f}" r="5.0" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <circle data-ck-narrow-dot cx="{r_dot_x:.1f}" cy="{n_dot_y:.1f}" r="5.4" fill="var(--tp-verdigris)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="race_svg" x="24" y="294" fill="var(--tp-ink)" font-family="monospace" font-size="10" data-en="h_w=0.957 h_n=0.957 (t̃=2.19 CROSS)" data-es="h_w=0.957 h_n=0.957 (t̃=2.19 CRUCE)">h_w=0.957 h_n=0.957 (t̃=2.19 CROSS)</text>

          <line x1="284" y1="22" x2="284" y2="296" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="304" y="30" fill="var(--tp-ink)" font-size="11" font-weight="700" data-en="2 · Pull (1/ρ_r) vs. Speed (√ρ_r)" data-es="2 · Succión (1/ρ_r) vs. Rapidez (√ρ_r)">2 · Pull (1/ρ_r) vs. Speed (√ρ_r)</text>
          <rect x="304" y="42" width="232" height="86" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <polyline data-ck-pull-curve points="{pull_poly}" fill="none" stroke="var(--tp-minium)" stroke-width="2.4"/>
          <polyline data-ck-spd-curve points="{spd_poly}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.4"/>
          <circle data-ck-pull-dot cx="{p_dot_x:.1f}" cy="{p_dot_y:.1f}" r="4.8" fill="var(--tp-minium)" stroke="var(--tp-vellum)" stroke-width="1.4"/>
          <circle data-ck-spd-dot cx="{p_dot_x:.1f}" cy="{s_dot_y:.1f}" r="4.8" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="1.4"/>
          <text data-cs-read="ps_svg" x="304" y="146" fill="var(--tp-ink)" font-family="monospace" font-size="10" data-en="ΔP=4.00× · v=0.50× (ρ=0.25)" data-es="ΔP=4.00× · v=0.50× (ρ=0.25)">ΔP=4.00× · v=0.50× (ρ=0.25)</text>

          <line x1="296" y1="158" x2="544" y2="158" stroke="var(--tp-rule)" stroke-width="1.2"/>
          <text x="304" y="176" fill="var(--tp-ink)" font-size="11" font-weight="700" data-en="3 · Open-Pore Cohan: RH_evap = RH_cond²" data-es="3 · Cohan Poro Abierto: RH_evap=RH_cond²">3 · Open-Pore Cohan: RH_evap = RH_cond²</text>
          <line x1="304" y1="276" x2="536" y2="276" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <line x1="304" y1="188" x2="304" y2="276" stroke="var(--tp-ink)" stroke-width="1.3"/>
          <polyline points="{rv_poly}" fill="none" stroke="var(--tp-sienna)" stroke-width="1.8" stroke-dasharray="4 3"/>
          <polyline data-ck-cohan-curve points="{ev_poly}" fill="none" stroke="var(--tp-prussian)" stroke-width="2.6"/>
          <line data-ck-gap-line x1="{h_dot_x:.1f}" y1="{h_rev_y:.1f}" x2="{h_dot_x:.1f}" y2="{h_dot_y:.1f}" stroke="var(--tp-minium)" stroke-width="2.4"/>
          <circle data-ck-cohan-dot cx="{h_dot_x:.1f}" cy="{h_dot_y:.1f}" r="5.2" fill="var(--tp-verdigris)" stroke="var(--tp-vellum)" stroke-width="1.5"/>
          <text data-cs-read="cohan_svg" x="304" y="294" fill="var(--tp-ink)" font-family="monospace" font-size="10" data-en="RH: 80%→64% (Δ=16%)" data-es="HR: 80%→64% (Δ=16%)">RH: 80%→64% (Δ=16%)</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Narrow pore radius ratio ρ_r = r/r₀ (0.25 to 1.00)" data-es="Razón de radio fino ρ_r = r/r₀ (0.25 a 1.00)">Narrow pore radius ratio ρ_r = r/r₀ (0.25 to 1.00)</span>
            <strong data-cs-read="pore_r" data-en="0.25 (quarter radius)" data-es="0.25 (cuarto de radio)">0.25 (quarter radius)</strong>
            <input type="range" min="0.25" max="1.00" step="0.05" value="0.25" data-cs-input="pore_r">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Wetting cosine c = cos θ (Gate 1 allows &lt; 0; Gate 2 requires &gt; 0)" data-es="Coseno de mojado c = cos θ (Comp. 1 permite &lt; 0; Comp. 2 exige &gt; 0)">Wetting cosine c = cos θ (Gate 1 allows &lt; 0; Gate 2 requires &gt; 0)</span>
            <strong data-cs-read="cos_th" data-en="1.00 (wetting)" data-es="1.00 (humectable)">1.00 (wetting)</strong>
            <input type="range" min="-0.50" max="1.00" step="0.25" value="1.00" data-cs-input="cos_th">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Log10 scaled time log₁₀(t̃ = t/t_g(r₀)) (crossover ≈ 0.34)" data-es="Tiempo logarítmico log₁₀(t̃ = t/t_g(r₀)) (cruce ≈ 0.34)">Log10 scaled time log₁₀(t̃ = t/t_g(r₀)) (crossover ≈ 0.34)</span>
            <strong data-cs-read="log_t" data-en="t̃ = 2.19 (crossover)" data-es="t̃ = 2.19 (cruce)">t̃ = 2.19 (crossover)</strong>
            <input type="range" min="-1.50" max="2.30" step="0.02" value="0.34" data-cs-input="log_t">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Condensation humidity RH_cond (20% to 95%)" data-es="Humedad de condensación RH_cond (20% a 95%)">Condensation humidity RH_cond (20% to 95%)</span>
            <strong data-cs-read="rh_cond" data-en="80% (r ≈ 2.42 nm)" data-es="80% (r ≈ 2.42 nm)">80% (r ≈ 2.42 nm)</strong>
            <input type="range" min="0.20" max="0.95" step="0.05" value="0.80" data-cs-input="rh_cond">
          </label>
          <div class="tp-essay-readout-box">
            <div><span data-en="Gate 1 (Young–Laplace ΔP/ΔP₀):" data-es="Compuerta 1 (Young–Laplace ΔP/ΔP₀):">Gate 1 (Young–Laplace ΔP/ΔP₀):</span> <strong data-cs-read="g1_gate" data-en="4.00× suction (4.00× ceiling)" data-es="4.00× succión (techo 4.00×)">4.00× suction (4.00× ceiling)</strong></div>
            <div><span data-en="Gate 2 (Early L/L₀ · Gravity Race):" data-es="Compuerta 2 (L/L₀ · Carrera):">Gate 2 (Early L/L₀ · Gravity Race):</span> <strong data-cs-read="g2_gate" data-en="0.50× speed · h_n/h_w = 1.00" data-es="0.50× rapidez · h_n/h_w = 1.00">0.50× speed · h_n/h_w = 1.00</strong></div>
            <div><span data-en="Gate 3 (Cohan Emptying RH_evap):" data-es="Compuerta 3 (Vaciado Cohan RH_evap):">Gate 3 (Cohan Emptying RH_evap):</span> <strong data-cs-read="g3_gate" data-en="64.0% (ΔRH = 16.0% trap)" data-es="64.0% (trampa ΔRH = 16.0%)">64.0% (ΔRH = 16.0% trap)</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Planted Flat-Pull / 1/r-Speed / Reversible Defect" data-es="Alternar Defecto Sin 1/r / Rapidez 1/r / Reversible">Toggle Planted Flat-Pull / 1/r-Speed / Reversible Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""

    svg_aria = (
        "Cota de la Relación de Incertidumbre Termodinámica en Q_TUR = 2 con punto operativo en vivo"
        if is_es
        else "Thermodynamic Uncertainty Relation bound line at Q_TUR = 2 with live operating point"
    )
    if kind == "water_bands":
        from folios.essays.e22_air_pressure_rises_as_you_climb import scenes
        got = scenes()
        rows = {k: ([["", s["model"], s["main"]]] if k == "coast" else [[f"{b[0]}–{b[0] + 500} m", b[2], b[3]] for b in s["bands"]]) for k, s in got.items()}
        svg_aria = (
            "Barras: cuánto baja la pérdida de agua al corregir el código, por cada 500 metros de altura"
            if is_es
            else "Bars: how much lower the water loss is once the code is corrected, for each 500 meters of height"
        )
        ticks = "\n".join(
            f'          <line x1="{150 + 7 * v}" y1="40" x2="{150 + 7 * v}" y2="280" stroke="var(--tp-rule)"/><text x="{150 + 7 * v}" y="30" text-anchor="middle" fill="var(--tp-ink)" font-size="13">{v}%</text>'
            for v in (0, 10, 20, 30, 40, 50)
        )
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="water_bands" data-wb="{a(json.dumps(rows, ensure_ascii=False, separators=(",", ":")))}" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        {bi("p", "Real data · ES.22", "Datos reales · ES.22", "tp-kicker")}
        {bi("h2", "How the Change Varies with Height", "Cómo Varía el Cambio con la Altura", "tp-h2", 'id="inst-heading"')}
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 300" role="img" data-wb-svg aria-label="{svg_aria}">
          <rect x="4" y="4" width="552" height="292" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
{ticks}
          <g data-wb-bars></g>
        </svg>
        <div class="tp-essay-controls">
          <div class="tp-swipe-row" role="group" aria-label="Satellite pass" data-aria-en="Satellite pass" data-aria-es="Paso del satélite">
{_buttons("data-wb-scene", (("june", "Colorado, June", "Colorado, junio"), ("august", "Colorado, August", "Colorado, agosto"), ("mexico", "Mexico City", "Ciudad de México"), ("coast", "Georgia coast", "Costa de Georgia")))}
          </div>
          <div class="tp-swipe-row" role="group" aria-label="Map" data-aria-en="Map" data-aria-es="Mapa">
{_buttons("data-wb-layer", (("1", "This model", "Este modelo"), ("2", "Main map", "Mapa principal")))}
          </div>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""
    if kind == "gps_sky":
        from folios.essays.e21_satellite_that_never_set import goddard_sky
        svg_aria = (
            "Mapa del cielo sobre Greenbelt, Maryland: el centro es justo arriba y el borde es el horizonte. Cada punto es un satélite GPS"
            if is_es
            else "Map of the sky over Greenbelt, Maryland: the center is straight up and the rim is the horizon. Each dot is a GPS satellite"
        )
        sky = "|".join(",".join(str(v) for v in half) for half in goddard_sky())
        rings = "\n".join(f'          <circle cx="170" cy="150" r="{r}" fill="none" stroke="var(--tp-rule-strong)"/>' for r in (40, 80))
        sides = "\n".join(
            f'          <text x="{x}" y="{y}" text-anchor="middle" fill="var(--tp-ink)" font-size="13" data-en="{en}" data-es="{es}">{en}</text>'
            for x, y, en, es in ((170, 22, "N", "N"), (170, 288, "S", "S"), (302, 155, "E", "E"), (38, 155, "W", "O"))
        )
        keys = "\n".join(
            f'          <circle cx="342" cy="{y}" r="6" fill="{fill}" stroke="{line}" stroke-width="2.4"{' stroke-dasharray="3.2 3.1"' if "minium" in line else ""}/>'
            f'<text x="358" y="{y + 5}" fill="var(--tp-ink)" font-size="13" data-en="{en}" data-es="{es}">{en}</text>'
            for y, fill, line, en, es in (
                (104, "var(--tp-verdigris)", "var(--tp-verdigris)", "Heard by the receiver", "El receptor lo escuchó"),
                (134, "var(--tp-vellum)", "var(--tp-verdigris)", "Above the horizon, not heard", "Sobre el horizonte, sin oírse"),
                (164, "var(--tp-vellum)", "var(--tp-minium)", "Really below the horizon", "En realidad, bajo el horizonte"),
            )
        )
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="gps_sky" data-gs-sky="{sky}" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        {bi("p", "Real data · ES.21", "Datos reales · ES.21", "tp-kicker")}
        {bi("h2", "One Day of GPS over NASA Goddard", "Un Día de GPS sobre NASA Goddard", "tp-h2", 'id="inst-heading"')}
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 300" role="img" aria-label="{svg_aria}">
          <rect x="4" y="4" width="552" height="292" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <circle cx="170" cy="150" r="120" fill="var(--tp-vellum)" stroke="var(--tp-ink)" stroke-width="2"/>
{rings}
{sides}
{keys}
          <g data-gs-dots></g>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            {bi("span", "Time on December 10, 2026 (GPS time)", "Hora del 10 de diciembre de 2026 (hora GPS)")}
            <strong data-cs-read="time">12:00</strong>
            <input type="range" min="0" max="47" step="1" value="24" data-cs-input="time">
          </label>
          <div class="tp-essay-readout-box">
            <div>{bi("span", "Heard by the receiver:", "Escuchados por el receptor:")} <strong data-cs-read="heard">–</strong></div>
            <div>{bi("span", "In the sky, corrected formula:", "En el cielo, fórmula corregida:")} <strong data-cs-read="right">–</strong></div>
            <div>{bi("span", "In the sky, package's formula:", "En el cielo, fórmula del paquete:")} <strong data-cs-read="package">–</strong></div>
          </div>
          <button type="button" class="tp-cta" data-gs-old aria-pressed="false" data-en="Show the sky by the package's formula" data-es="Mostrar el cielo según el paquete">Show the sky by the package's formula</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""
    if kind == "cooler_rows":
        svg_aria = (
            "Temperatura del fluido a lo largo del tubo en las cuatro filas, con el aire que sale al final"
            if is_es
            else "Temperature of the fluid along the tube in each of the four rows, with the air leaving at the end"
        )
        ticks = "\n".join(
            f'          <line x1="54" y1="{y}" x2="430" y2="{y}" stroke="var(--tp-rule)"/><text x="48" y="{y + 4}" text-anchor="end" fill="var(--tp-ink)" font-size="11">{lab}</text>'
            for y, lab in ((30, "100%"), (125, "50%"), (220, "0%"))
        )
        lines = "\n".join(
            f'          <polyline data-cr-row="{i}" points="" fill="none" stroke="{col}" stroke-width="2.6"/>'
            f'<text data-cr-label="{i}" x="438" y="40" fill="var(--tp-ink)" font-size="12" data-en="Row {i}" data-es="Fila {i}">Row {i}</text>'
            for i, col in ((1, "var(--tp-prussian)"), (2, "var(--tp-verdigris)"), (3, "var(--tp-sienna)"), (4, "var(--tp-minium)"))
        )
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="cooler_rows" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        {bi("p", "Interactive model · ES.20", "Modelo interactivo · ES.20", "tp-kicker")}
        {bi("h2", "Inside the Four Rows", "Dentro de las Cuatro Filas", "tp-h2", 'id="inst-heading"')}
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 250" role="img" aria-label="{svg_aria}">
          <rect x="4" y="4" width="552" height="242" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
{ticks}
{lines}
          <line x1="54" y1="125" x2="430" y2="125" data-cr-air stroke="var(--tp-ink)" stroke-width="2" stroke-dasharray="6 5"/>
          <text data-cr-airlabel x="60" y="118" fill="var(--tp-ink)" font-size="12" data-en="Mean air leaving" data-es="Aire medio al salir">Mean air leaving</text>
          <text x="54" y="238" fill="var(--tp-ink)" font-size="11" data-en="Tube temperature, from one end of the row to the other" data-es="Temperatura del tubo, de un extremo de la fila al otro">Tube temperature, from one end of the row to the other</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            {bi("span", "Cooler size (NTU)", "Tamaño del enfriador (NTU)")}
            <strong data-cs-read="ntu">4.0</strong>
            <input type="range" min="0.5" max="8" step="0.1" value="4" data-cs-input="ntu">
          </label>
          <label class="tp-essay-ctrl">
            {bi("span", "Heat the air carries, compared with the tube fluid (R)", "Calor que lleva el aire, comparado con el fluido del tubo (R)")}
            <strong data-cs-read="ratio">0.20</strong>
            <input type="range" min="0.05" max="1.5" step="0.05" value="0.2" data-cs-input="ratio">
          </label>
          <div class="tp-essay-readout-box">
            <div>{bi("span", "Solved row by row:", "Resuelto fila por fila:")} <strong data-cs-read="solved">96.34%</strong></div>
            <div>{bi("span", "Corrected formula:", "Fórmula corregida:")} <strong data-cs-read="right">96.34%</strong></div>
            <div>{bi("span", "Package formula:", "Fórmula del paquete:")} <strong data-cs-read="package">84.90%</strong></div>
          </div>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""
    if kind == "trust_provenance_dag":
        svg_aria = (
            "Grafo interactivo de procedencia de cuatro compuertas y comparación Renkin frente a Amsden"
            if is_es
            else "Interactive four-gate provenance DAG and Renkin versus Amsden steric comparison"
        )
        return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="trust_provenance_dag" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Provenance DAG &amp; Planted-Defect Sandbox · ES.18" data-es="Grafo de Procedencia y Simulador de Defectos Sembrados · ES.18">Interactive Provenance DAG &amp; Planted-Defect Sandbox · ES.18</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Four Deterministic Gates &amp; Renkin vs. Amsden Reconciliation" data-es="Cuatro Compuertas Deterministas y Conciliación Renkin frente a Amsden">Four Deterministic Gates &amp; Renkin vs. Amsden Reconciliation</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 250" role="img" aria-label="{svg_aria}">
          <rect x="8" y="8" width="544" height="234" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <line x1="92" y1="68" x2="218" y2="68" stroke="var(--tp-ink)" stroke-width="2" stroke-opacity="0.5"/>
          <line x1="218" y1="68" x2="344" y2="68" stroke="var(--tp-ink)" stroke-width="2" stroke-opacity="0.5"/>
          <line x1="344" y1="68" x2="468" y2="68" stroke="var(--tp-ink)" stroke-width="2" stroke-opacity="0.5"/>
          <rect data-cs-gate="grounding" x="30" y="42" width="114" height="50" rx="8" fill="var(--tp-vellum)" stroke="var(--tp-verdigris)" stroke-width="2.5"/>
          <text x="87" y="64" text-anchor="middle" fill="var(--tp-ink)" font-size="11" font-weight="700">1 · grounding</text>
          <text data-cs-read="g1" x="87" y="80" text-anchor="middle" fill="var(--tp-verdigris)" font-family="monospace" font-size="11">PASS</text>
          <rect data-cs-gate="negation" x="160" y="42" width="114" height="50" rx="8" fill="var(--tp-vellum)" stroke="var(--tp-verdigris)" stroke-width="2.5"/>
          <text x="217" y="64" text-anchor="middle" fill="var(--tp-ink)" font-size="11" font-weight="700">2 · word_gate</text>
          <text data-cs-read="g2" x="217" y="80" text-anchor="middle" fill="var(--tp-verdigris)" font-family="monospace" font-size="11">PASS</text>
          <rect data-cs-gate="coda" x="290" y="42" width="114" height="50" rx="8" fill="var(--tp-vellum)" stroke="var(--tp-verdigris)" stroke-width="2.5"/>
          <text x="347" y="64" text-anchor="middle" fill="var(--tp-ink)" font-size="11" font-weight="700">3 · coda_map</text>
          <text data-cs-read="g3" x="347" y="80" text-anchor="middle" fill="var(--tp-verdigris)" font-family="monospace" font-size="11">PASS</text>
          <rect data-cs-gate="chaina" x="420" y="42" width="114" height="50" rx="8" fill="var(--tp-vellum)" stroke="var(--tp-verdigris)" stroke-width="2.5"/>
          <text x="477" y="64" text-anchor="middle" fill="var(--tp-ink)" font-size="11" font-weight="700">4 · 9DW9 Ch.A</text>
          <text data-cs-read="g4" x="477" y="80" text-anchor="middle" fill="var(--tp-verdigris)" font-family="monospace" font-size="11">PASS</text>

          <text x="24" y="132" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="Renkin Rigid Cutoff (1 - d/ξ)² vs. Amsden Smooth Tail (ξ = 110 nm)" data-es="Corte Rígido Renkin (1 - d/ξ)² frente a Cola Suave Amsden (ξ = 110 nm)">Renkin Rigid Cutoff (1 - d/ξ)² vs. Amsden Smooth Tail (ξ = 110 nm)</text>
          <rect x="24" y="146" width="260" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="renkin" x="24" y="146" width="0" height="18" rx="4" fill="var(--tp-prussian)"/>
          <text data-cs-read="renkin" x="298" y="160" fill="var(--tp-ink)" font-family="monospace" font-size="12">Renkin: 0.0000</text>
          <rect x="24" y="182" width="260" height="18" rx="4" fill="var(--tp-vellum)" stroke="var(--tp-rule)"/>
          <rect data-cs-bar="amsden" x="24" y="182" width="103.1" height="18" rx="4" fill="var(--tp-minium)"/>
          <text data-cs-read="amsden" x="298" y="196" fill="var(--tp-ink)" font-family="monospace" font-size="12">Amsden: 0.3964</text>
          <text data-cs-read="receipt" x="24" y="226" fill="var(--tp-ink)" font-family="monospace" font-size="12">COMPOSITE RECEIPT: PASS (4/4 gates)</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Comparison bead diameter d (nm, pore ξ = 110 nm)" data-es="Diámetro de esfera d (nm, poro ξ = 110 nm)">Comparison bead diameter d (nm, pore ξ = 110 nm)</span>
            <strong data-cs-read="dia">120 nm</strong>
            <input type="range" min="30" max="200" step="10" value="120" data-cs-input="dia">
          </label>
          <div class="tp-essay-readout-box">
            <div><span data-en="Rigid throat (ξ − d):" data-es="Garganta rígida (ξ − d):">Rigid throat (ξ − d):</span> <strong data-cs-read="cpore">-10 nm (STALLED)</strong></div>
            <div><span data-en="Lean 4 kernel axioms:" data-es="Axiomas Lean 4:">Lean 4 kernel axioms:</span> <strong>Quot.sound, propext</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-defect="untagged_mesh" aria-pressed="false" data-en="Plant Defect 1: Untagged Mesh" data-es="Sembrar Defecto 1: Malla Sin Etiqueta">Plant Defect 1: Untagged Mesh</button>
          <button type="button" class="tp-cta" data-cs-defect="dropped_negation" aria-pressed="false" data-en="Plant Defect 2: Drop 'cannot'" data-es="Sembrar Defecto 2: Perder 'cannot'">Plant Defect 2: Drop 'cannot'</button>
          <button type="button" class="tp-cta" data-cs-defect="omitted_coda_item" aria-pressed="false" data-en="Plant Defect 3: Omit Coda Layer" data-es="Sembrar Defecto 3: Omitir Capa Coda">Plant Defect 3: Omit Coda Layer</button>
          <button type="button" class="tp-cta" data-cs-defect="bovine_pka_leak" aria-pressed="false" data-en="Plant Defect 4: Leak Bovine PKA-C" data-es="Sembrar Defecto 4: Filtrar PKA-C Bovina">Plant Defect 4: Leak Bovine PKA-C</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""
    if kind != "tur_pores":
        raise ValueError(f"Unknown essay instrument: {kind!r}")
    return f"""    <section id="instrument" class="tp-essay-observatory" data-cs-instrument="tur_pores" aria-labelledby="inst-heading">
      <div class="tp-essay-obs-head">
        <p class="tp-kicker" data-en="Interactive Thermodynamic Clock &amp; Barrier Explorer · ES.03" data-es="Explorador Termodinámico de Relojes y Barreras · ES.03">Interactive Thermodynamic Clock &amp; Barrier Explorer · ES.03</p>
        <h2 id="inst-heading" class="tp-h2" data-en="Markovian Clock Precision Bound (Q_TUR ≥ 2) &amp; Kramers Barrier Rescue" data-es="Cota de Precisión en Relojes Markovianos (Q_TUR ≥ 2) y Rescate de Kramers">Markovian Clock Precision Bound (Q_TUR ≥ 2) &amp; Kramers Barrier Rescue</h2>
      </div>
      <div class="tp-essay-obs-grid">
        <svg class="tp-essay-svg" viewBox="0 0 560 260" role="img" aria-label="{svg_aria}">
          <rect x="8" y="8" width="544" height="244" rx="10" fill="var(--tp-stone)" stroke="var(--tp-rule)"/>
          <rect x="60" y="212" width="370" height="30" fill="var(--tp-minium-soft)"/>
          <line x1="60" y1="212" x2="430" y2="212" stroke="var(--tp-minium)" stroke-width="2.5" stroke-dasharray="6 4"/>
          <text x="440" y="216" fill="var(--tp-minium)" font-size="12" font-weight="700">Q_TUR = 2</text>
          <text x="70" y="232" fill="var(--tp-minium)" font-size="11" data-en="Forbidden classical Markovian region (Q_TUR &lt; 2)" data-es="Región markoviana clásica prohibida (Q_TUR &lt; 2)">Forbidden classical Markovian region (Q_TUR &lt; 2)</text>
          <line x1="60" y1="40" x2="60" y2="242" stroke="var(--tp-ink)" stroke-width="1.5"/>
          <circle data-tur-point cx="240.0" cy="160.9" r="9" fill="var(--tp-prussian)" stroke="var(--tp-vellum)" stroke-width="2.5"/>
          <text x="72" y="58" fill="var(--tp-ink)" font-size="12" font-weight="700" data-en="Operating point above universal 2 k_B dissipation floor" data-es="Punto operativo sobre el piso universal de disipación 2 k_B">Operating point above universal 2 k_B dissipation floor</text>
        </svg>
        <div class="tp-essay-controls">
          <label class="tp-essay-ctrl">
            <span data-en="Cycle thermodynamic affinity A (k_B T, e.g. ATP ≈ 20)" data-es="Afinidad termodinámica por ciclo A (k_B T, ej. ATP ≈ 20)">Cycle thermodynamic affinity A (k_B T, e.g. ATP ≈ 20)</span>
            <strong data-cs-read="affinity">20.0 k_B T</strong>
            <input type="range" min="1" max="40" step="1" value="20" data-cs-input="affinity">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Markov ring states per tick N_states" data-es="Estados del anillo markoviano por pulso N_states">Markov ring states per tick N_states</span>
            <strong data-cs-read="states">4</strong>
            <input type="range" min="2" max="12" step="1" value="4" data-cs-input="states">
          </label>
          <label class="tp-essay-ctrl">
            <span data-en="Allosteric / thermal barrier reduction ΔΔG‡ (k_B T)" data-es="Reducción de barrera de activación ΔΔG‡ (k_B T)">Allosteric / thermal barrier reduction ΔΔG‡ (k_B T)</span>
            <strong data-cs-read="ddg">3.0 k_B T</strong>
            <input type="range" min="0" max="6" step="0.5" value="3.0" data-cs-input="ddg">
          </label>
          <div class="tp-essay-readout-box">
            <div><span>Q_TUR:</span> <strong data-cs-read="qtur" data-en="5.068 ≥ 2 (PASS)" data-es="5.068 ≥ 2 (PASA)">5.068 ≥ 2 (PASS)</strong></div>
            <div><span data-en="Cycle Fano factor Var(N)/⟨N⟩:" data-es="Factor de Fano cíclico Var(N)/⟨N⟩:">Cycle Fano factor Var(N)/⟨N⟩:</span> <strong data-cs-read="relvar">0.253</strong></div>
            <div><span data-en="Kramers flux multiplier:" data-es="Multiplicador de flujo Kramers:">Kramers flux multiplier:</span> <strong data-cs-read="boost">20.1×</strong></div>
          </div>
          <button type="button" class="tp-cta" data-cs-knockout aria-pressed="false" data-en="Toggle Perpetuum-Mobile Defect" data-es="Alternar Defecto de Móvil Perpetuo">Toggle Perpetuum-Mobile Defect</button>
        </div>
      </div>
      <p class="tp-essay-status" data-cs-status role="status"></p>
    </section>"""


# ---------------------------------------------------------------------------
# Block, Sidenote, Source, Skill, Pager & Hub Renderers
# ---------------------------------------------------------------------------

def render_link(link: dict) -> str:
    # A relative address is one of our own pages: it opens in place and keeps the reader's language.
    away = ' target="_blank" rel="noopener noreferrer"' if link["url"].startswith("https:") else ""
    return (f'<a href="{a(link["url"])}"{away} '
            f'data-en="{a(link["en"])}" data-es="{a(link["es"])}">{t(link["en"])}</a>')


def _buttons(attr: str, options: tuple) -> str:
    return "\n".join(
        f'            <button type="button" class="tp-cta" {attr}="{key}" aria-pressed="{"true" if i == 0 else "false"}" data-en="{a(en)}" data-es="{a(es)}">{t(en)}</button>'
        for i, (key, en, es) in enumerate(options)
    )


def render_swipe_map() -> str:
    """Two real maps of the same land with a seam to drag. Works as a still half-and-half picture without JavaScript."""
    maps = RESEARCH / "images" / "maps"
    names = [f"{place}-{layer}.png" for place in ("june", "mexico") for layer in ("pm0", "pm1", "et0", "et1")]
    v = hashlib.sha256(b"".join((maps / n).read_bytes() for n in names) + (maps / "grid.json").read_bytes()).hexdigest()[:8]
    # viridis, light to dark: the colors stay in order in gray and for color-blind readers
    stops = "".join(f'<stop offset="{i * 25}%" stop-color="{c}"/>' for i, c in enumerate(("#fde725", "#5ec962", "#21918c", "#3b528b", "#440154")))
    return f"""        <figure class="tp-swipe" data-cs-swipe data-v="{v}">
          <div class="tp-swipe-row" role="group" aria-label="Place" data-aria-en="Place" data-aria-es="Lugar">
{_buttons("data-sw-place", (("june", "Colorado Rockies", "Rocosas de Colorado"), ("mexico", "Mexico City and Toluca", "Ciudad de México y Toluca")))}
          </div>
          <div class="tp-swipe-row" role="group" aria-label="Map" data-aria-en="Map" data-aria-es="Mapa">
{_buttons("data-sw-layer", (("pm", "This model", "Este modelo"), ("et", "Main map", "Mapa principal")))}
          </div>
          <div class="tp-swipe-ends" aria-hidden="true">{bi("span", "◀ As published", "◀ Como se publicó")}{bi("span", "Code corrected ▶", "Código corregido ▶")}</div>
          <svg class="tp-swipe-svg" viewBox="0 0 480 480" tabindex="0" role="group" aria-label="Map of water leaving the land. Use the arrow keys to read a point" data-aria-en="Map of water leaving the land. Use the arrow keys to read a point" data-aria-es="Mapa del agua que la tierra y las plantas le dan al aire. Usa las flechas para leer un punto">
            <defs><clipPath id="sw-clip"><rect data-sw-clip x="240" y="0" width="240" height="480"/></clipPath></defs>
            <image data-sw-img="0" href="../../images/maps/june-pm0.png?v={v}" width="480" height="480"/>
            <image data-sw-img="1" href="../../images/maps/june-pm1.png?v={v}" width="480" height="480" clip-path="url(#sw-clip)"/>
            <g data-sw-pin visibility="hidden"><circle r="9" fill="none" stroke="#111" stroke-width="5"/><circle r="9" fill="none" stroke="#fff" stroke-width="2.4"/></g>
            <g data-sw-seam transform="translate(240 0)"><line y1="0" y2="480" stroke="#111" stroke-width="5"/><line y1="0" y2="480" stroke="#fff" stroke-width="2.4"/><circle cy="240" r="17" fill="#fff" stroke="#111" stroke-width="1.6"/><path d="M-5 -6 -11 0 -5 6 M5 -6 11 0 5 6" transform="translate(0 240)" fill="none" stroke="#111" stroke-width="2.2"/></g>
          </svg>
          <label class="tp-swipe-range">{bi("span", "Slide the seam", "Mueve la línea")}<input type="range" min="0" max="100" step="1" value="50" data-sw-range></label>
          <div class="tp-swipe-key">
            <svg viewBox="0 0 300 34" role="img" aria-label="Color scale, light to dark, from no water to the most water" data-aria-en="Color scale, light to dark, from no water to the most water" data-aria-es="Escala de color, de claro a oscuro, de nada de agua a la mayor cantidad"><defs><linearGradient id="sw-grad">{stops}</linearGradient></defs><rect x="1" y="1" width="298" height="14" fill="url(#sw-grad)" stroke="var(--tp-rule-strong)"/><text x="1" y="30" fill="var(--tp-ink)" font-size="13">0</text><text data-sw-top x="299" y="30" text-anchor="end" fill="var(--tp-ink)" font-size="13" data-en="8 mm a day or more" data-es="8 mm al día o más">8 mm a day or more</text></svg>
            {bi("p", "Darker means more water leaving the land. Gray is cloud, open water or no data. The black line marks 3000 meters.", "Más oscuro quiere decir más agua que la tierra y las plantas le dan al aire. El gris es nube, agua abierta o falta de datos. La línea negra marca los 3000 metros.")}
          </div>
          <p class="tp-swipe-read" data-sw-read role="status" data-en="Tap the map to read any spot." data-es="Toca el mapa para leer cualquier punto.">Tap the map to read any spot.</p>
          <figcaption class="tp-swipe-cap">
            {bi("span", "ECOSTRESS, June 11, 2026.", "ECOSTRESS, 11 de junio de 2026.", "", "data-sw-date")}
            {bi("span", "About 110 kilometers across, north at the top. Corrected half: our rerun, with both corrections. Maps made by us from NASA ECOSTRESS data. Contains modified Copernicus Sentinel data 2019 and 2026. NASA has not reviewed or endorsed them.", "Unos 110 kilómetros de lado, el norte arriba. Mitad corregida: nuestro cálculo, con las dos correcciones. Mapas hechos por nosotros con datos ECOSTRESS de la NASA. Contiene datos modificados de Copernicus Sentinel (Contains modified Copernicus Sentinel data 2019, 2026). La NASA no los ha revisado ni avalado.")}
          </figcaption>
        </figure>"""


def render_day_strips() -> str:
    """One day of four objects in the sky, minute by minute: a bar for NASA's answer over a bar for the package's formula."""
    from folios.essays.e21_satellite_that_never_set import day_above_horizon
    names = (("Space station", "Estación espacial"), ("Hubble telescope", "Telescopio Hubble"), ("The Moon", "La Luna"), ("Webb telescope", "Telescopio Webb"))
    parts = []
    for i, ((en, es), (nasa, package)) in enumerate(zip(names, day_above_horizon(), strict=True)):
        y = 6 + i * 74
        parts.append(f'            <text x="0" y="{y + 14}" fill="var(--tp-ink)" font-size="17" data-en="{a(en)}" data-es="{a(es)}">{t(en)}</text>')
        for top, up, color in ((y + 22, nasa, "verdigris"), (y + 42, package, "minium")):
            parts.append(f'            <rect x="0" y="{top}" width="480" height="17" fill="var(--tp-mortar)"/>')
            edges = [k for k in range(len(up) + 1) if (k < len(up) and up[k]) != (k > 0 and up[k - 1])]
            for start, end in zip(edges[0::2], edges[1::2], strict=True):
                wide = 480 * (end - start) / len(up)
                parts.append(f'            <rect x="{480 * start / len(up):.1f}" y="{top}" width="{wide:.1f}" height="17" fill="var(--tp-{color})"/>')
    aria_en = "Bars for one day, left to right. By NASA the space station and Hubble are up in short bursts and the Moon and Webb for less than, or about, half the day. By the package's formula all four are up all day"
    aria_es = "Barras de un día, de izquierda a derecha. Según la NASA, la estación espacial y Hubble están arriba en ratos cortos, y la Luna y Webb menos de medio día o cerca de medio día. Según la fórmula del paquete, los cuatro están arriba todo el día"
    return f"""        <figure class="tp-swipe tp-day-strips">
          <svg class="tp-day-svg" viewBox="0 0 480 296" role="img" aria-label="{a(aria_en)}" data-aria-en="{a(aria_en)}" data-aria-es="{a(aria_es)}">
{chr(10).join(parts)}
          </svg>
          <figcaption class="tp-swipe-cap">
            {bi("span", "One day from left to right. A colored stretch means above the horizon. Top bar of each pair, green: NASA. Bottom bar, red: the package's formula.", "Un día de izquierda a derecha. Un tramo de color quiere decir sobre el horizonte. Barra de arriba de cada par, verde: la NASA. Barra de abajo, roja: la fórmula del paquete.")}
          </figcaption>
        </figure>"""


def render_block(blk: dict) -> str:
    btype = blk["type"]
    if btype == "link":
        return f"        <p>{render_link(blk)}</p>"
    if btype == "p":
        return f"        {bi('p', blk['en'], blk['es'])}"
    if btype in ("bridge", "analogy"):
        cls = "tp-plain-bridge-box" if btype == "bridge" else "tp-analogy-box"
        ps = "\n".join(f"          {bi('p', pe, ps_)}" for pe, ps_ in blk["paras"])
        h3 = f"\n          {bi('h3', blk['title_en'], blk['title_es'])}" if blk.get("title_en") else ""
        return f"""        <aside class="{cls}">
          {bi("span", blk["kicker_en"], blk["kicker_es"], "tp-plain-bridge-kicker")}{h3}
{ps}
        </aside>"""
    if btype == "equation":
        mathml_html = get_cached_formula_mathml(blk["formula"])
        return f"""        <div class="tp-essay-eq" role="region" aria-label="{a(blk['label_en'])}" data-aria-en="{a(blk['label_en'])}" data-aria-es="{a(blk['label_es'])}">
          {bi("span", blk["label_en"], blk["label_es"], "tp-essay-eq-label")}
          <div class="tp-essay-eq-mathml">{mathml_html}</div>
          {bi("p", blk["note_en"], blk["note_es"], "tp-essay-eq-note")}
        </div>"""
    if btype == "table":
        ths = "".join(f'<th scope="col" data-en="{a(he)}" data-es="{a(hs)}">{t(he)}</th>'
                      for he, hs in zip(blk["headers_en"], blk["headers_es"]))
        trs = []
        for row in blk["rows"]:
            tds = []
            for idx, cell in enumerate(row):
                if isinstance(cell, dict):
                    tag, close = ('th scope="row"', "th") if idx == 0 else ("td", "td")
                    tds.append(f"<{tag}>{render_link(cell)}</{close}>")
                    continue
                ce, cs = cell if isinstance(cell, (tuple, list)) else (str(cell), str(cell))
                tag = 'th scope="row"' if idx == 0 else "td"
                close = "th" if idx == 0 else "td"
                tds.append(f'<{tag} data-en="{a(ce)}" data-es="{a(cs)}">{t(ce)}</{close}>')
            trs.append("              <tr>" + "".join(tds) + "</tr>")
        trs_html = "\n".join(trs)
        # Rows named by a link, and tables that ask for it, keep words and numbers whole on a phone.
        names = " tp-essay-table-names" if blk.get("whole_words") or any(isinstance(row[0], dict) for row in blk["rows"]) else ""
        return f"""        <div class="tp-essay-table-wrap">
          <table class="tp-telemetry-benchmark-table{names}">
            <caption data-en="{a(blk['caption_en'])}" data-es="{a(blk['caption_es'])}">{t(blk['caption_en'])}</caption>
            <thead><tr>{ths}</tr></thead>
            <tbody>
{trs_html}
            </tbody>
          </table>
        </div>"""
    if btype == "swipe_map":
        return render_swipe_map()
    if btype == "day_strips":
        return render_day_strips()
    if btype == "lean":
        # The statement is cut from the checked file at build time, so the page cannot drift from the proof.
        src = (Path(__file__).resolve().parent.parent / blk["file"]).read_text(encoding="utf-8")
        start = src.index(f"theorem {blk['theorem']} ")
        code = src[start:src.index(" := by", start)]
        url = f"https://github.com/senseiewok/informatico.ai/blob/main/{blk['file']}"
        return f"""        <div class="tp-essay-eq">
          {bi("span", blk["label_en"], blk["label_es"], "tp-essay-eq-label")}
          <pre class="tp-essay-lean" tabindex="0" role="region" aria-label="{a(blk['label_en'])}" data-aria-en="{a(blk['label_en'])}" data-aria-es="{a(blk['label_es'])}"><code translate="no">{t(code)}</code></pre>
          <p class="tp-essay-eq-note"><a href="{a(url)}" target="_blank" rel="noopener noreferrer" data-en="{a(blk['link_en'])}" data-es="{a(blk['link_es'])}">{t(blk['link_en'])}</a></p>
        </div>"""
    raise ValueError(f"Unknown essay block type: {btype!r}")


def render_sections(essay: dict) -> str:
    out = []
    for sec in essay["sections"]:
        blocks = "\n".join(render_block(b) for b in sec["blocks"])
        out.append(
            f"""        <section id="{a(sec['id'])}" class="tp-essay-sec">
          <h2 class="tp-h2" data-en="{a(sec['h2_en'])}" data-es="{a(sec['h2_es'])}">{t(sec['h2_en'])}</h2>
{blocks}
        </section>"""
        )
    if essay.get("pause_en"):  # one fact from the essay, large and alone, after the second section
        out.insert(2, f'        <blockquote class="tp-pullquote">{bi("p", essay["pause_en"], essay["pause_es"])}</blockquote>')
    return "\n".join(out)


_SINGLE_AUTHOR_RX = re.compile(r"[\w'’-]+,[ \t]+[A-Z]\.(?:[ \t]*[A-Z]\.)*")
_AUTHOR_SEP_RX = re.compile(r",[ \t]*(?:&[ \t]+)?|[ \t]+&[ \t]+")
_ET_AL_RX = re.compile(r"[ \t]+et al\.")


def _split_author_prefix(raw_citation: str) -> tuple[str, str] | None:
    """Split a leading author list from the title in strictly linear time (no nested quantifiers)."""
    m = _SINGLE_AUTHOR_RX.match(raw_citation)
    if not m:
        return None
    pos = m.end()
    while True:
        sep = _AUTHOR_SEP_RX.match(raw_citation, pos)
        if not sep:
            break
        nxt = _SINGLE_AUTHOR_RX.match(raw_citation, sep.end())
        if not nxt:
            break
        pos = nxt.end()
    et_al = _ET_AL_RX.match(raw_citation, pos)
    if et_al:
        pos = et_al.end()
    if pos >= len(raw_citation) or not raw_citation[pos].isspace():
        return None
    rest = raw_citation[pos:].lstrip()
    if not rest:
        return None
    return raw_citation[:pos], rest


def _format_source_cell(raw_citation: str, year: object) -> str:
    """Wrap work/venue titles in <cite> (WHATWG §4.5.6), keeping authors, descriptors, and year outside."""
    yr = t(str(year))
    if " — " in raw_citation:
        authors, _, rest = raw_citation.partition(" — ")
        return f"<td>{t(authors)} — <cite>{t(rest)}</cite> ({yr})</td>"
    m = re.match(r"^(.+?\((?:\d{4}[a-z]?|[^)]+Collaboration)\)\.)\s+(.+)$", raw_citation)
    if m:
        return f"<td>{t(m.group(1)).rstrip()} <cite>{t(m.group(2))}</cite> ({yr})</td>"
    split = _split_author_prefix(raw_citation)
    if split:
        authors, rest = split
        return f"<td>{t(authors).rstrip()} <cite>{t(rest)}</cite> ({yr})</td>"
    return f"<td><cite>{t(raw_citation)}</cite> ({yr})</td>"


def render_sources(essay: dict) -> str:
    rows = []
    for s in essay["sources"]:
        doi = s.get("doi") or urlsplit(s["url"]).netloc
        url = f"https://doi.org/{doi}" if s.get("doi") else s["url"]
        cite = _format_source_cell(s["citation"], s["year"])
        if s.get("citation_es"):
            cite = bi("td", f"{s['citation']} ({s['year']})", f"{s['citation_es']} ({s['year']})")
        rows.append(
            f"""              <tr>
                <th scope="row"><code>{t(s['id'])}</code></th>
                {cite}
                <td><a href="{a(url)}" target="_blank" rel="noopener noreferrer"><code>{t(doi)}</code></a></td>
                <td data-en="{a(s['role_en'])}" data-es="{a(s['role_es'])}">{t(s['role_en'])}</td>
              </tr>"""
        )
    rows_html = "\n".join(rows)
    return f"""        <section id="sources" class="tp-essay-sec">
          <h2 class="tp-h2" data-en="Sources" data-es="Fuentes">Sources</h2>
          <div class="tp-essay-table-wrap">
            <table class="tp-telemetry-benchmark-table tp-essay-sources">
              <thead>
                <tr>
                  <th scope="col">ID</th>
                  <th scope="col" data-en="Reference" data-es="Referencia">Reference</th>
                  <th scope="col">DOI</th>
                  <th scope="col" data-en="Role in this Essay" data-es="Papel en este Ensayo">Role in this Essay</th>
                </tr>
              </thead>
              <tbody>
{rows_html}
              </tbody>
            </table>
          </div>
        </section>"""


def render_skill_box(essay: dict, is_es: bool = False, rel_res: str = "../..") -> str:
    sp = _skill_path(essay)
    vp = _verifier_path(essay)
    gh_skill = f"https://github.com/senseiewok/informatico.ai/blob/main/{sp}"
    gh_ver = f"https://github.com/senseiewok/informatico.ai/blob/main/{vp}"
    fn = Path(vp).name
    short, short_en, short_es, short_link = standalone_checkers.reproduce_href(essay["slug"], rel_res), "", "", ""
    if short:
        short_en = " The shorter `reproduce.py` prints only the wrong value and the right value."
        short_es = " El archivo `reproduce.py`, más corto, muestra solo el valor equivocado y el correcto."
        short_link = (f'\n            <a class="tp-cta" href="{a(short)}" download="reproduce.py" data-en="Download the short version (reproduce.py)" '
                      f'data-es="Descargar la versión corta (reproduce.py)">Download the short version (reproduce.py)</a>')
    aria_skill = "SKILL.md portable y verificador en Python" if is_es else "Portable SKILL.md and Python verifier"
    return f"""        <aside class="tp-plain-bridge-box tp-essay-skill-box" aria-label="{aria_skill}">
          {bi("span", "Portable AI SKILL.md & Deterministic Python Verifier", "Compañero SKILL.md Portable y Verificador en Python", "tp-plain-bridge-kicker")}
          {bi("p",
              f"Download the verifier and run `python {fn}` in any folder (one file, standard library only, zero network calls). It prints the article's numbers beside the ones it computes. Add `--planted-defect` to check that it fails when a defect is planted.{short_en}",
              f"Descarga el verificador y ejecuta `python {fn}` en cualquier carpeta (un solo archivo, solo biblioteca estándar, cero red). Muestra los números del artículo junto a los que calcula. Agrega `--planted-defect` para comprobar que falla ante un defecto plantado.{short_es}")}
          <p class="tp-series-rack-ctas">
            <a class="tp-cta" href="{a(standalone_checkers.href(vp, rel_res))}" download="{a(fn)}" data-en="Download the verifier ({a(fn)})" data-es="Descargar el verificador ({a(fn)})">Download the verifier ({t(fn)})</a>{short_link}
            <a class="tp-cta" href="{a(gh_skill)}" target="_blank" rel="noopener noreferrer"><code>{t(sp)}</code> →</a>
            <a class="tp-cta" href="{a(gh_ver)}" target="_blank" rel="noopener noreferrer" data-en="Read the checker (needs the full repository) →" data-es="Leer el verificador (necesita el repositorio completo) →">Read the checker (needs the full repository) →</a>
          </p>
        </aside>"""


def render_sidenotes(essay: dict) -> str:
    notes = []
    for sn in essay["sidenotes"]:
        notes.append(
            f"""        <div class="tp-sidenote">
          {bi("strong", sn["label_en"], sn["label_es"], "tp-sidenote-label")}
          {bi("p", sn["en"], sn["es"])}
        </div>"""
        )
    return B.rail_notes(*notes)


def render_essay_cards(essays: list[dict], rel_res: str, is_es: bool = False) -> str:
    cards = []
    for es_doc in essays:
        slug = es_doc["slug"]
        head_en, head_es = essay_headline(es_doc)
        pslug = _plate_slug(es_doc)
        v = plate_hash(pslug)
        href = B._href(rel_res, f"essays/{slug}/")
        img_src = B._href(rel_res, f"plates/{pslug}.png?v={v}")
        alt_txt = head_es if is_es else head_en
        cards.append(
            f"""        <a class="tp-rack-card tp-essay-card" href="{a(href)}">
          <span class="tp-rack-thumb-wrap"><img class="tp-essay-thumb" src="{a(img_src)}" alt="{a(alt_txt)}" width="1200" height="630" loading="lazy" decoding="async"></span>
          <span class="tp-rack-top"><span class="tp-rack-id" data-en="{a(es_doc['code'])} · Cross-Scale" data-es="{a(es_doc['code'])} · Entre Escalas">{t(es_doc['code'])} · Cross-Scale</span><span class="tp-rack-badge" data-en="{a(es_doc['reading_time_en'])}" data-es="{a(es_doc['reading_time_es'])}">{t(es_doc['reading_time_en'])}</span></span>
          <strong class="tp-rack-title" data-en="{a(head_en)}" data-es="{a(head_es)}">{t(head_en)}</strong>
          <span class="tp-rack-dek" data-en="{a(es_doc['card_dek_en'])}" data-es="{a(es_doc['card_dek_es'])}">{t(es_doc['card_dek_en'])}</span>
        </a>"""
        )
    return "\n".join(cards)


def render_essay_page(essay: dict, essays: list[dict], catalog: dict, lang: str = "en") -> str:
    is_es = lang == "es"
    slug = essay["slug"]
    path = f"essays/{slug}/"
    rel_root = "../.."
    rel_res = "../.."
    t_en, d_en, t_es, d_es = essay["seo"]
    seo_t = t_es if is_es else t_en
    seo_d = d_es if is_es else d_en
    full_title = seo_t if seo_t.endswith(BRAND) else f"{seo_t} | {BRAND}"
    canon = B.page_url(path, lang)
    pslug = _plate_slug(essay)
    edate = _essay_date(essay)
    v = plate_hash(pslug)
    image = f"https://informatico.ai/plates/{pslug}.png"
    crumbs = [
        ("Informatico.ai", B.page_url("", lang)),
        ("Ensayos entre escalas" if is_es else "Essays across scales", B.page_url("essays/", lang)),
        (essay["code"], canon),
    ]
    ld = B._ld(
        "ScholarlyArticle",
        seo_t,
        seo_d,
        canon,
        lang,
        image=image,
        date_published=first_published(essay),
        date_modified=edate,
        crumbs=crumbs,
    )
    head = B.render_head(full_title, seo_d, path, "article", image, rel_root, rel_res, ld, lang)

    jumps = [(f"#tp-pg-title-{slug}", "Play", "Jugar"), ("#instrument", "Interactive Observatory", "Observatorio Interactivo")]
    for sec in essay["sections"]:
        jumps.append((f"#{sec['id']}", sec["short_en"], sec["short_es"]))
    jumps.append(("#sources", "Sources", "Fuentes"))
    series_html = f'        {bi("p", essay["series_en"], essay["series_es"], "tp-essay-series")}\n' if essay.get("series_en") else ""
    jump_html = "\n".join(
        f'      <a class="tp-essay-jump-pill" href="{a(jh)}" data-en="{a(je)}" data-es="{a(js)}">{t(je)}</a>'
        for jh, je, js in jumps
    )

    idx = next(i for i, e in enumerate(essays) if e["slug"] == slug)
    def near(i: int) -> dict | None:
        if not 0 <= i < len(essays):
            return None
        e = essays[i]
        img = f'<img class="tp-next-img" src="{rel_res}/plates/{_plate_slug(e)}.png" width="1200" height="630" alt="" loading="lazy" decoding="async">'
        return {"href": f"../{a(e['slug'])}/", "title_en": e["title_en"], "title_es": e["title_es"],
                "line_en": e["card_dek_en"], "line_es": e["card_dek_es"], "image": img}

    aria_crumb = "Ruta de navegación" if is_es else "Breadcrumb"
    aria_jump = "Secciones del ensayo" if is_es else "Sections of this essay"
    if "boundary_en" in essay:  # an essay's own limits, where the shared notice does not fit its subject
        aria_bound = "Límites de esta página" if is_es else "Limits of this page"
        bound_html = (bi("strong", "LIMITS OF THIS PAGE", "LÍMITES DE ESTA PÁGINA") + "\n          "
                      + bi("span", essay["boundary_en"], essay["boundary_es"]))
    else:
        aria_bound = "Límite de investigación no clínica" if is_es else "Non-clinical research boundary"
        bound_html = ('<strong data-en="NON-CLINICAL RESEARCH &amp; PHYSICS BOUNDARY" data-es="LÍMITE DE INVESTIGACIÓN FÍSICA NO CLÍNICA">'
                      "NON-CLINICAL RESEARCH &amp; PHYSICS BOUNDARY</strong>\n          "
                      + bi("span", BOUNDARY_BANNER_EN, BOUNDARY_BANNER_ES))
    aria_essay = "Ensayo" if is_es else "Essay"
    aria_rail = f"Notas al margen de {essay['code']}" if is_es else f"{essay['code']} margin notes"
    plate_alt = essay.get("plate_alt_es" if is_es else "plate_alt_en") or (
        f"Lámina esquemática de {essay['title_es']}" if is_es else f"{essay['title_en']} schematic diagram"
    )

    plate_credit = ""
    if essay.get("plate_credit_en"):
        plate_credit = "\n        " + bi("figcaption", essay["plate_credit_en"], essay["plate_credit_es"], "tp-plate-credit")

    lt_gloss = lt_json = ""
    if slug in LAW25_PILOT_SLUGS and slug in LEARNING_TOOLS_META:
        _lt_j = json.dumps(LEARNING_TOOLS_META[slug], ensure_ascii=False).replace("</", "<\\/")
        if LEARNING_TOOLS_META[slug].get("glossary"):  # a page without its own words gets no list
            lt_gloss = f'      <section class="tp-lt-card tp-lt-gloss" data-lt-gloss="{a(slug)}" aria-label="Key concepts glossary" data-aria-en="Key concepts glossary" data-aria-es="Glosario de ideas clave"></section>\n'
        lt_json = f'      <script type="application/json" data-learning-tools="{a(slug)}">{_lt_j}</script>\n'
    # The plain headline is the large line and the technical title stays the h1 under it, as on the folios.
    headline_html = ""
    if essay.get("headline_en"):
        headline_html = bi("p", essay["headline_en"], essay["headline_es"], "tp-headline-eyebrow") + "\n        "
    # An essay with a plain deck shows it under the title; its technical standfirst then opens the specialists' fold.
    deck_en, deck_es = essay.get("deck_en") or essay["standfirst_en"], essay.get("deck_es") or essay["standfirst_es"]
    lab_note_html = ""
    if essay.get("deck_en"):
        lab_note_html = "          " + bi("p", essay["standfirst_en"], essay["standfirst_es"], "tp-method-subtitle") + "\n"
    return f"""{head}
<body class="tp-body tp-page-folio tp-page-cross-essay">
{B.render_masthead(rel_res, essay["pillar"], lang)}
{B.render_contents_dialog(rel_res, catalog, slug, active_pillar=essay["pillar"])}
  <main id="main" class="tp-shell" tabindex="-1">
    <nav class="tp-breadcrumb-bar" aria-label="{aria_crumb}">
      <ol class="tp-breadcrumb-list">
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="../../">Informatico.ai</a></li>
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="../" data-en="Essays across scales" data-es="Ensayos entre escalas">Essays across scales</a></li>
        <li class="tp-crumb-item" aria-current="page"><span>{t(essay['code'])}</span></li>
      </ol>
    </nav>
    <div id="tp-folio-mount" data-folio-id="{a(essay['code'])}" data-folio-slug="{a(slug)}">
      <section class="tp-hero">
        <p class="tp-kicker">{bi("span", f"Essay · {essay['code']}", f"Ensayo · {essay['code']}")} · {bi("span", essay["reading_time_en"].split(" · ")[0], essay["reading_time_es"].split(" · ")[0])}</p>
        {headline_html}<h1 class="tp-h1" data-en="{a(essay['title_en'])}" data-es="{a(essay['title_es'])}">{t(essay['title_en'])}</h1>
{series_html}        {bi("p", deck_en, deck_es, "tp-standfirst")}
        <div class="tz-dignity-stamp" role="note" aria-label="{aria_bound}">
          {bound_html}
        </div>
      </section>
      <figure class="tp-essay-lead-plate">
        <img src="{rel_res}/plates/{pslug}.png?v={v}" width="1200" height="630" loading="eager" decoding="async" alt="{a(plate_alt)}">{plate_credit}
      </figure>
      <nav class="tp-essay-jump-bar" aria-label="{aria_jump}">
{jump_html}
      </nav>
      <section class="tp-playground" data-playground-slug="{a(slug)}" data-playground-pillar="essays" data-playground-archetype="{a(ESSAYS_PLAYGROUNDS_META[slug]['archetype'])}" aria-labelledby="tp-pg-title-{a(slug)}">
        <header class="tp-pg-head">
          <span class="tp-pg-kicker" data-en="{a(ESSAYS_PLAYGROUNDS_META[slug]['kicker_en'])}" data-es="{a(ESSAYS_PLAYGROUNDS_META[slug]['kicker_es'])}">{t(ESSAYS_PLAYGROUNDS_META[slug]['kicker_es'] if is_es else ESSAYS_PLAYGROUNDS_META[slug]['kicker_en'])}</span>
          <h3 id="tp-pg-title-{a(slug)}" class="tp-pg-title" data-en="{a(ESSAYS_PLAYGROUNDS_META[slug]['title_en'])}" data-es="{a(ESSAYS_PLAYGROUNDS_META[slug]['title_es'])}">{t(ESSAYS_PLAYGROUNDS_META[slug]['title_es'] if is_es else ESSAYS_PLAYGROUNDS_META[slug]['title_en'])}</h3>
          <div class="tp-pg-prompt" data-en="{a(ESSAYS_PLAYGROUNDS_META[slug]['prompt_en'])}" data-es="{a(ESSAYS_PLAYGROUNDS_META[slug]['prompt_es'])}">{t(ESSAYS_PLAYGROUNDS_META[slug]['prompt_es'] if is_es else ESSAYS_PLAYGROUNDS_META[slug]['prompt_en'])}</div>
        </header>
        <div class="tp-pg-stage-wrap">
          <canvas class="tp-pg-canvas" width="760" height="400" aria-label="{a(ESSAYS_PLAYGROUNDS_META[slug]['aria_es'] if is_es else ESSAYS_PLAYGROUNDS_META[slug]['aria_en'])}" data-aria-en="{a(ESSAYS_PLAYGROUNDS_META[slug]['aria_en'])}" data-aria-es="{a(ESSAYS_PLAYGROUNDS_META[slug]['aria_es'])}"></canvas>
        </div>
        <div class="tp-pg-bar" role="group" aria-label="{'Controles del simulador interactivo' if is_es else 'Interactive playground controls'}" data-aria-en="Interactive playground controls" data-aria-es="Controles del simulador interactivo"></div>
        <div class="tp-pg-insight" role="status" aria-live="polite" aria-atomic="true"></div>
      </section>
{lt_gloss}      <details class="tp-deep-lab-drawer" data-deep-lab-slug="{a(slug)}" data-no-auto-open="true">
        <summary class="tp-deep-lab-summary">
          <span class="tp-deep-lab-title" data-en="The full model, for specialists" data-es="El modelo completo, para especialistas">{'El modelo completo, para especialistas' if is_es else 'The full model, for specialists'}</span>
          <span class="tp-deep-lab-hint" data-en="For researchers &amp; engineers: full coupled SVG instrument, sliders &amp; telemetry" data-es="Para investigación e ingeniería: instrumento SVG acoplado, deslizadores y telemetría">{'Para investigación e ingeniería: instrumento SVG acoplado, deslizadores y telemetría' if is_es else 'For researchers &amp; engineers: full coupled SVG instrument, sliders &amp; telemetry'}</span>
        </summary>
        <div class="tp-deep-lab-body">
{lab_note_html}{render_instrument(essay, is_es=is_es)}
        </div>
      </details>
{lt_json}
      <section class="tp-folio-layout" aria-label="{aria_essay}">
        <div class="tp-prose">
{render_sections(essay)}
          {bi("p", essay["ai_line_en"], essay["ai_line_es"], "tg-ai-line")}
{render_skill_box(essay, is_es=is_es, rel_res=rel_res)}
{render_sources(essay)}
        </div>
        <aside class="tp-rail" aria-label="{a(aria_rail)}">
{render_sidenotes(essay)}
        </aside>
      </section>
    </div>
{B.next_nav(section_en="the essays", section_es="los ensayos", next_en="Next essay", next_es="Siguiente ensayo", index_href="../", all_en=f"All {len(essays)} essays", all_es=f"Los {len(essays)} ensayos", nxt=near(idx + 1), prev=near(idx - 1))}
{B.render_site_footer(rel_res)}
  </main>
  <script type="module" src="{rel_res}/modules/main.mjs"></script>
  <script type="module" src="{rel_res}/modules/cross-scale-essays.mjs"></script>
</body>
</html>
"""


# The seven groups in writing order: first essay, one past the last, and a plain name (EN, ES) that says what the
# essays in it are about. The hub shows them newest first. The last one is open: a new essay joins it.
MOVEMENTS = (
    (0, 3, "Diamonds, labels and clocks", "Diamantes, etiquetas y relojes"),
    (3, 6, "Frames, horizons and an equation with no time", "Armazones, horizontes y una ecuación sin tiempo"),
    (6, 9, "Proposed tabletop tests of gravity", "Pruebas de mesa propuestas para la gravedad"),
    (9, 12, "Filters for ideas, and gates that run one way", "Filtros para ideas y compuertas de un solo sentido"),
    (12, 15, "Shapes, bottlenecks and waiting times", "Formas, cuellos de botella y tiempos de espera"),
    (15, 18, "Shaking, waves and how we check our work", "Vibraciones, ondas y cómo comprobamos nuestro trabajo"),
    (18, None, "Things that snap or crack, and three answers that must never happen",
     "Cosas que saltan o se agrietan, y tres respuestas que nunca deberían pasar"),
)


# The hub opens on the three stories a reader can hold at once; each clause is that essay's own title, retold.
HUB_STANDFIRST_EN = (
    "A cooler that cools less as it grows. A satellite that never sets. Air pressure that rises as you climb. "
    "Three of these essays each follow one answer that must never happen. The rest show how the same mathematical "
    "structures connect falling clocks, stone vaults and living pores. The newest are first."
)
HUB_STANDFIRST_ES = (
    "Un enfriador que enfría menos al crecer. Un satélite que nunca se oculta. Una presión del aire que aumenta conforme subes la montaña. "
    "Tres de estos ensayos siguen, cada uno, una respuesta que nunca debería pasar. Los demás muestran cómo las mismas "
    "estructuras matemáticas conectan relojes en caída, bóvedas de piedra y poros vivos. Los más nuevos van primero."
)


def render_essays_hub(essays: list[dict], catalog: dict, lang: str = "en") -> str:
    is_es = lang == "es"
    path = "essays/"
    rel_root = ".."
    rel_res = ".."
    t_en, d_en, t_es, d_es = PILLAR_SEO["essays"]
    seo_t = t_es if is_es else t_en
    seo_d = d_es if is_es else d_en
    canon = B.page_url(path, lang)
    image = "https://informatico.ai/plates/essay01.png"
    crumbs = [
        ("Informatico.ai", B.page_url("", lang)),
        ("Ensayos entre escalas" if is_es else "Essays across scales", canon),
    ]
    ld = B._ld("CollectionPage", seo_t.replace(f" | {BRAND}", ""), seo_d, canon, lang, image=image, crumbs=crumbs)
    head = B.render_head(seo_t, seo_d, path, "website", image, rel_root, rel_res, ld, lang)
    racks = []
    for first, stop, head_en, head_es in reversed(MOVEMENTS):
        members = essays[first:stop]
        group = newest_first(members)
        if not group:
            continue
        codes = f"{members[0]['code']}–{members[-1]['code']}"
        racks.append(f"""    <section class="tp-issue-rack" aria-label="{a(head_es if is_es else head_en)}">
      <div class="tp-section-head">
        <p class="tp-kicker">{t(codes)}</p>
        <h2 class="tp-h2" data-en="{a(head_en)}" data-es="{a(head_es)}">{t(head_en)}</h2>
      </div>
      <div class="tp-rack-grid">
{render_essay_cards(group, rel_res, is_es=is_es)}
      </div>
    </section>""")
    racks_html = "\n".join(racks)
    newest_slug = newest_first(essays)[0]["slug"]
    n = len(essays)
    # The three stories that share a series line, each named by its own title and linked from the top of the hub.
    stories = [e for e in essays if e.get("series_en")]
    story_links = " · ".join(
        f'<a class="tp-text-link" href="{a(e["slug"])}/" data-en="{a(essay_headline(e)[0])}" data-es="{a(essay_headline(e)[1])}">{t(essay_headline(e)[0])}</a>'
        for e in stories)
    stories_html = (f'      <p class="tp-essay-series"><span data-en="The three stories:" data-es="Las tres historias:">The three stories:</span> {story_links}</p>\n'
                    if len(stories) == 3 else "")
    aria_crumb = "Ruta de navegación" if is_es else "Breadcrumb"

    return f"""{head}
<body class="tp-body tp-page-hub">
{B.render_masthead(rel_res, "essays", lang)}
{B.render_contents_dialog(rel_res, catalog, active_pillar="essays")}
  <main id="main" class="tp-shell" tabindex="-1">
    <nav class="tp-breadcrumb-bar" aria-label="{aria_crumb}">
      <ol class="tp-breadcrumb-list">
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="../">Informatico.ai</a></li>
        <li class="tp-crumb-item" aria-current="page"><span data-en="Essays across scales" data-es="Ensayos entre escalas">Essays across scales</span></li>
      </ol>
    </nav>
    <section class="tp-hero">
      <p class="tp-kicker" data-en="{n} essays" data-es="{n} ensayos">{n} essays</p>
      <h1 class="tp-h1" data-en="Essays Across Scales: Clocks, Stone, and Living Matter" data-es="Ensayos entre Escalas: Relojes, Piedra y Materia Viva">Essays Across Scales: Clocks, Stone, and Living Matter</h1>
      {bi("p", HUB_STANDFIRST_EN, HUB_STANDFIRST_ES, "tp-standfirst")}
      <div class="tp-series-rack-ctas">
        <a class="tp-cta tp-cta-primary" href="{newest_slug}/" data-en="Start with the newest" data-es="Empieza por lo más nuevo">Start with the newest</a>
        <a class="tp-cta" href="how-to-trust-this/" data-en="How we check our work" data-es="Cómo comprobamos nuestro trabajo">How we check our work</a>
        <a class="tp-cta" href="../timegravity/" data-en="Time &amp; Gravity, in 14 steps" data-es="Tiempo y Gravedad, en 14 pasos">Time &amp; Gravity, in 14 steps</a>
      </div>
{stories_html}    </section>
{racks_html}
    <section class="tp-specialists" aria-labelledby="for-specialists">
      <h2 id="for-specialists" class="tp-h2" data-en="For specialists" data-es="Para especialistas">For specialists</h2>
      <p data-en="Across the collection, the same mathematical structures and verification rules—fluctuation-dissipation, epistemic parent-row provenance, thermodynamic uncertainty, rank–nullity microcausality, Doob conditional survival, coupled timeless constraints, closed-form parallel horizons, Fisher Schur-complement identifiability, tripartite Mermin / active-clock witnesses, the four-gate biharmonic operator sieve, the seven-gate chiral and entire-UV crown sieve, iso-P_o cycle-affinity gates, polyhedral winding / steric clearance sieves, series–parallel conductance / Kirchhoff resistance sieves, parabolic diffusive lag / two-layer storage / Thiele reaction–diffusion sieves, Kelvin–Voigt crossover / critical coupling / Den Hartog fixed-point sieves, quarter-wave impedance matching / Floquet–Bragg stop-band sieves, fail-closed provenance DAGs, Euler/Rankine–Gordon/Koiter/snap-through stability sieves, and Inglis/Griffith–Bažant/Paris–Erdogan fracture and fatigue sieves—recur in models of 10⁻¹⁴ kg matter-wave diamonds, space-frame trusses, thin shells, cracked beams, CAD meshes, porous mortars, black-hole horizons, acoustic cavities, optical coatings, and nanoscale biological membranes." data-es="En toda la colección, las mismas estructuras matemáticas y reglas de verificación —fluctuación-disipación, procedencia epistémica, incertidumbre termodinámica, rango-nulidad y microcausalidad, supervivencia condicional de Doob, ligaduras atemporales acopladas, horizontes paralelos cerrados, complementos de Schur de Fisher, testigos Mermin / relojes activos, la criba de operadores de cuatro compuertas, la criba corona de siete compuertas, las compuertas de afinidad cíclica iso-P_o, las cribas de devanado poliedral y holgura estérica, las cotas serie–paralelo con redes de Kirchhoff, el rezago difusivo parabólico con inversión de dos capas y cribado de Thiele, el cruce de Kelvin–Voigt con acoplamiento crítico y puntos fijos de Den Hartog, el ajuste de cuarto de onda con bandas prohibidas de Bragg, grafos de procedencia con fallo cerrado, cribas de pandeo, Koiter y chasquido súbito, y cribas de fractura de Inglis, escala de Bažant y fatiga de Paris— reaparecen en modelos de diamantes de ondas de materia de 10⁻¹⁴ kg, celosías estructurales, cascarones delgados, vigas fisuradas, mallas CAD, morteros porosos, horizontes de agujeros negros, cavidades acústicas, recubrimientos ópticos y membranas biológicas a nanoescala.">Across the collection, the same mathematical structures and verification rules—fluctuation-dissipation, epistemic parent-row provenance, thermodynamic uncertainty, rank–nullity microcausality, Doob conditional survival, coupled timeless constraints, closed-form parallel horizons, Fisher Schur-complement identifiability, tripartite Mermin / active-clock witnesses, the four-gate biharmonic operator sieve, the seven-gate chiral and entire-UV crown sieve, iso-P_o cycle-affinity gates, polyhedral winding / steric clearance sieves, series–parallel conductance / Kirchhoff resistance sieves, parabolic diffusive lag / two-layer storage / Thiele reaction–diffusion sieves, Kelvin–Voigt crossover / critical coupling / Den Hartog fixed-point sieves, quarter-wave impedance matching / Floquet–Bragg stop-band sieves, fail-closed provenance DAGs, Euler/Rankine–Gordon/Koiter/snap-through stability sieves, and Inglis/Griffith–Bažant/Paris–Erdogan fracture and fatigue sieves—recur in models of 10⁻¹⁴ kg matter-wave diamonds, space-frame trusses, thin shells, cracked beams, CAD meshes, porous mortars, black-hole horizons, acoustic cavities, optical coatings, and nanoscale biological membranes.</p>
    </section>
{B.render_site_footer(rel_res)}
  </main>
  <script type="module" src="{rel_res}/modules/main.mjs"></script>
</body>
</html>
"""


def load_essays() -> list[dict]:
    from folios.essays import ESSAYS  # noqa: E402
    return list(ESSAYS)


def write_essay_pages(catalog: dict | None = None) -> list[Path]:
    generate_essay_plates()
    essays = load_essays()
    catalog = catalog or B.update_catalogs()
    B.write_contents_index_module(catalog)
    written: list[Path] = []
    standalone_checkers.write("skills/essays/")

    en_hub = RESEARCH / "essays"
    es_hub = RESEARCH / B.ES_PREFIX.strip("/") / "essays"
    en_hub.mkdir(parents=True, exist_ok=True)
    es_hub.mkdir(parents=True, exist_ok=True)
    (en_hub / "index.html").write_text(render_essays_hub(essays, catalog, "en"), encoding="utf-8", newline="\n")
    (es_hub / "index.html").write_text(B.to_spanish_static(render_essays_hub(essays, catalog, "es")), encoding="utf-8", newline="\n")
    written += [en_hub / "index.html", es_hub / "index.html"]

    for es_doc in essays:
        slug = es_doc["slug"]
        en_dir = en_hub / slug
        es_dir = es_hub / slug
        en_dir.mkdir(parents=True, exist_ok=True)
        es_dir.mkdir(parents=True, exist_ok=True)
        (en_dir / "index.html").write_text(render_essay_page(es_doc, essays, catalog, "en"), encoding="utf-8", newline="\n")
        (es_dir / "index.html").write_text(B.to_spanish_static(render_essay_page(es_doc, essays, catalog, "es")), encoding="utf-8", newline="\n")
        written += [en_dir / "index.html", es_dir / "index.html"]
    return written


def main() -> int:
    catalog = B.update_catalogs()
    written = write_essay_pages(catalog)
    (RESEARCH / "index.html").write_text(B.render_hub_index(catalog), encoding="utf-8", newline="\n")
    (RESEARCH / B.ES_PREFIX.strip("/") / "index.html").write_text(B.to_spanish_static(B.render_hub_index(catalog, "es")), encoding="utf-8", newline="\n")
    (RESEARCH / "sitemap.xml").write_text(B.render_research_sitemap(catalog), encoding="utf-8", newline="\n")
    (RESEARCH / "llms.txt").write_text(B.render_llms_txt(catalog), encoding="utf-8", newline="\n")
    print(f"PASS: Built {len(written)} Cross-Scale Essay pages (hub + {len(load_essays())} essays × EN/ES-MX) + {len(load_essays())} PNG plates + cover, sitemap.xml and llms.txt.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
