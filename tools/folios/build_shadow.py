"""Prototype: a faint line drawing of a building going up behind the page as the reader scrolls, with a crane and a
robot arm riding the construction front, and drawing-spec line work in an article's margin. CSS only, no script.
See the design brief in the lab scratch folder.

What this adds, and nothing else:
- BUILD_SHADOW_PAGES: the pages that opt in (a prototype, not the whole site).
- BUILD_SHADOW_CSS: appended once to src/informatico.css by css_bundle.update_informatico_css().

The drawing is an illustration of a generic tapering diagrid tower with a cantilever, a low curved roof, a height
dimension line, a climbing tower crane and a two-link robot arm placing a piece. It is not a real building and makes
no claim about one. Single-weight strokes only. Both drawings are alpha masks, so the page's own ink token colours
them and dark mode needs no second image.
"""

from __future__ import annotations

from urllib.parse import quote

# (pillar, slug) pairs. A pillar hub has slug None.
BUILD_SHADOW_PAGES = {("architecture", None), ("architecture", "a01")}

GROUND, TOP = 770, 130  # y of the ground line and of the finished tower top, in 400 x 800 drawing units
LEFT = ((170, GROUND), (160, 450), (190, TOP))  # quadratic curves: tapering, leaning tower sides
RIGHT = ((330, GROUND), (342, 450), (310, TOP))


def build_shadow_attr(pillar: str, slug: str | None) -> str:
    return " data-build-shadow" if (pillar, slug) in BUILD_SHADOW_PAGES else ""


def _q(c: tuple, t: float) -> tuple[float, float]:
    (x0, y0), (x1, y1), (x2, y2) = c
    u = 1 - t
    return (u * u * x0 + 2 * u * t * x1 + t * t * x2, u * u * y0 + 2 * u * t * y1 + t * t * y2)


def _f(p: tuple[float, float]) -> str:
    return f"{p[0]:.0f} {p[1]:.0f}"


def _svg(body: str) -> str:
    return (
        "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 800' fill='none' stroke='#000' "
        "stroke-width='1.6' stroke-linecap='round' stroke-linejoin='round'>" + body + "</svg>"
    )


def _building_svg() -> str:
    """Open outlines only: tower sides, diagrid, floor rings, a cantilever, a low roof, a dimension line."""
    d: list[str] = []
    d.append(f"M{_f(LEFT[0])}Q{LEFT[1][0]} {LEFT[1][1]} {_f(LEFT[2])}")
    d.append(f"M{_f(RIGHT[0])}Q{RIGHT[1][0]} {RIGHT[1][1]} {_f(RIGHT[2])}")
    n = 10
    mid = lambda t: ((_q(LEFT, t)[0] + _q(RIGHT, t)[0]) / 2, (_q(LEFT, t)[1] + _q(RIGHT, t)[1]) / 2)  # noqa: E731
    for i in range(0, n, 2):  # two diamonds across each face, spanning two nodes: a diagrid, not a lattice mast
        a, c = i / n, (i + 2) / n
        d.append(f"M{_f(_q(LEFT, a))}L{_f(mid(c))}M{_f(mid(a))}L{_f(_q(RIGHT, c))}M{_f(mid(a))}L{_f(_q(LEFT, c))}M{_f(_q(RIGHT, a))}L{_f(mid(c))}")
    for i in range(0, n + 1):
        t = i / n
        d.append(f"M{_f(_q(LEFT, t))}L{_f(_q(RIGHT, t))}")  # a floor ring at every node
    # Cantilever off the right side: a horizontal box one node deep, no strut.
    p = _q(RIGHT, 0.5)
    q = _q(RIGHT, 0.6)
    d.append(f"M{_f(p)}H392V{q[1]:.0f}H{q[0]:.0f}")
    # A low curved roof beside the tower, open outline with two columns.
    d.append(f"M24 {GROUND}V700Q74 652 124 700V{GROUND}M24 700H124")
    # Height dimension line: a vertical hairline, end ticks, and a tick every floor pair. No numerals.
    d.append(f"M140 {TOP}V{GROUND}M134 {TOP}H146M134 {GROUND}H146")
    for i in range(1, n):
        y = TOP + (GROUND - TOP) * i / n
        d.append(f"M137 {y:.0f}H143")
    d.append(f"M0 {GROUND}H400")
    return _svg(f"<path d='{''.join(d)}'/>")


def _crane_svg() -> str:
    """Climbing tower crane and a two-link robot arm placing a piece, as thin line figures near the tower top."""
    d: list[str] = []
    jib_y, mast_x = 84, 262
    # Lattice mast, zigzag, from the jib down into the tower.
    pts = [(mast_x - 8 if i % 2 else mast_x + 8, jib_y + i * 14) for i in range(9)]
    d.append("M" + "L".join(_f(p) for p in pts))
    d.append(f"M{mast_x - 8} {jib_y}V{jib_y + 112}M{mast_x + 8} {jib_y}V{jib_y + 112}")
    # Jib and counter-jib, apex and stays, trolley, hoist line and hook.
    d.append(f"M196 {jib_y}H396M{mast_x} 44L196 {jib_y}M{mast_x} 44L396 {jib_y}M{mast_x} 44V{jib_y}")
    d.append(f"M338 {jib_y}V150M334 150H342")
    d.append(f"M330 {jib_y - 5}H346V{jib_y + 5}H330Z")
    d.append(f"M196 {jib_y}V{jib_y + 14}H218V{jib_y}")  # counterweight outline
    # Robot arm: base at the tower top, two links, wrist, and a diagrid piece (a rhombus) being set.
    base, elbow, wrist = (196, 130), (180, 92), (226, 110)
    d.append(f"M{_f(base)}L{_f(elbow)}L{_f(wrist)}M186 130V120H206V130")
    d.append(f"M{wrist[0]} {wrist[1]}V{wrist[1] + 8}M{wrist[0] - 6} {wrist[1] + 8}H{wrist[0] + 6}")
    d.append(f"M{wrist[0]} {wrist[1] + 8}L{wrist[0] + 12} {wrist[1] + 24}L{wrist[0]} {wrist[1] + 40}L{wrist[0] - 12} {wrist[1] + 24}Z")
    body = f"<path d='{''.join(d)}'/>"
    for c in (base, elbow, wrist):
        body += f"<circle cx='{c[0]}' cy='{c[1]}' r='4'/>"
    return _svg(body)


def _uri(svg: str) -> str:
    return "data:image/svg+xml," + quote(svg, safe="/:=' .,-")


BUILD_SHADOW_CSS = (
    "\n/* Prototype: building line drawing + article spec lines (tools/folios/build_shadow.py). Opt-in per page. */\n"
    "@layer revamp {\n"
    "  :root { --tp-shadow-mask: url(\"" + _uri(_building_svg()) + "\"); --tp-shadow-crane: url(\""
    + _uri(_crane_svg()) + "\"); --tp-shadow-pct: 16%; }\n"
    "  html[data-theme='blueprint'], html[data-theme='dark'], html[data-plate-theme='dark'] { --tp-shadow-pct: 14%; }\n"
    + r"""
  /* The still picture: the finished drawing, behind everything, never in the way of a click or a line of text.
     ::before is the building, ::after the crane and robot arm. Illustration only; no text, no claims. */
  body[data-build-shadow]::before,
  body[data-build-shadow]::after {
    content: "";
    position: fixed;
    inset: auto 4vw 0 auto;
    height: min(calc(100svh - 4rem), 840px, 92vw);
    aspect-ratio: 1 / 2;
    z-index: -1;
    pointer-events: none;
    /* Pre-mixed and opaque, not an opacity: where the two layers cross, ink does not double. */
    background-color: color-mix(in srgb, var(--tp-ink) var(--tp-shadow-pct), var(--tp-stone));
    mask: var(--tp-shadow-mask) 0 0 / 100% 100% no-repeat;
    -webkit-mask: var(--tp-shadow-mask) 0 0 / 100% 100% no-repeat;
    contain: strict;
  }
  body[data-build-shadow]::after {
    mask-image: var(--tp-shadow-crane);
    -webkit-mask-image: var(--tp-shadow-crane);
  }

  /* The one movement: the construction front rises from the ground as the page scrolls, one step per diagrid node (about two floors).
     The drawing below the front is revealed, and the crane and arm ride the same front, so it is one motion.
     Only where scroll timelines exist and the reader has not asked for less motion. Otherwise: the finished drawing. */
  @supports (animation-timeline: scroll()) {
    @media (prefers-reduced-motion: no-preference) {
      body[data-build-shadow]::before,
      body[data-build-shadow]::after {
        animation: tp-build-up steps(8, end) both;
        animation-duration: auto;
        animation-timeline: scroll(root block);
        animation-range: 0% 82%;
      }
      body[data-build-shadow].tp-page-folio::before,
      body[data-build-shadow].tp-page-folio::after { animation-range: 0% 75%; }
      body[data-build-shadow]::after { animation-name: tp-build-crane; }
    }
  }
  @keyframes tp-build-up {
    from { clip-path: inset(80.25% 0 0 0); }
    to { clip-path: inset(16.25% 0 0 0); }
  }
  @keyframes tp-build-crane {
    from { transform: translateY(64%); }
    to { transform: translateY(0); }
  }

  /* In an article the sticky bars take the top 7.5rem, and on a phone the opaque cards hide the drawing: keep the
     crane clear of the bars and skip the layers where nothing would show. */
  body[data-build-shadow].tp-page-folio::before,
  body[data-build-shadow].tp-page-folio::after { height: min(calc(100svh - 7.5rem), 840px, 92vw); }
  @media (max-width: 759px) {
    body[data-build-shadow] { --tp-shadow-pct: 10%; }
    body[data-build-shadow]::before,
    body[data-build-shadow]::after { height: min(calc(100svh - 4rem), 840px, 72vw); }
    body[data-build-shadow].tp-page-folio::before,
    body[data-build-shadow].tp-page-folio::after { display: none; }
  }

  /* Spec lines in an article: a dimension rule in the left margin with end caps and a tick every 5 rem, and a hairline with end ticks under the hero. Decorative: empty generated content, no text. */
  @media (min-width: 1100px) {
    body[data-build-shadow].tp-page-folio .tp-shell { position: relative; }
    body[data-build-shadow].tp-page-folio .tp-shell::before {
      content: "";
      position: absolute;
      top: 8rem;
      bottom: 6rem;
      left: calc(clamp(1.1rem, 2.4vw, 2.75rem) / 2 - 5px);
      width: 11px;
      pointer-events: none;
      background:
        linear-gradient(var(--tp-rule-strong), var(--tp-rule-strong)) 5px 0 / 1px 100% no-repeat,
        linear-gradient(var(--tp-rule-strong), var(--tp-rule-strong)) 0 0 / 11px 1px no-repeat,
        repeating-linear-gradient(to bottom, var(--tp-rule-strong) 0 1px, transparent 1px 5rem) 0 0 / 11px 100% no-repeat;
    }
  }
  body[data-build-shadow].tp-page-folio .tp-hero { position: relative; padding-bottom: 1.25rem; }
  body[data-build-shadow].tp-page-folio .tp-hero::after {
    content: "";
    position: absolute;
    left: 0;
    right: 0;
    bottom: 0;
    height: 9px;
    pointer-events: none;
    background:
      linear-gradient(var(--tp-rule-strong), var(--tp-rule-strong)) 0 4px / 100% 1px no-repeat,
      linear-gradient(var(--tp-rule-strong), var(--tp-rule-strong)) 0 0 / 1px 9px no-repeat,
      linear-gradient(var(--tp-rule-strong), var(--tp-rule-strong)) 100% 0 / 1px 9px no-repeat,
      linear-gradient(var(--tp-rule-strong), var(--tp-rule-strong)) 50% 1px / 1px 7px no-repeat;
  }

  @media print, (forced-colors: active), (prefers-contrast: more) {
    body[data-build-shadow]::before,
    body[data-build-shadow]::after,
    body[data-build-shadow].tp-page-folio .tp-shell::before,
    body[data-build-shadow].tp-page-folio .tp-hero::after { display: none; }
  }
}
"""
)
