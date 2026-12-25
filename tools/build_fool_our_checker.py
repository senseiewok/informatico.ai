#!/usr/bin/env python3
"""Build "Fool our checker" (/fool-our-checker/ and /es-mx/fool-our-checker/).

One puzzle and one short statement of how this site works. The page text lives here; the texts that change while
playing live in src/modules/fool-our-checker.mjs, and the styles in src/fool-our-checker.css.
"""
from __future__ import annotations

import sys
from pathlib import Path

TOOLS_DIR = Path(__file__).resolve().parent
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import build_longform_folios as B  # noqa: E402
from build_frontier_atlas import _asset_version, _bi  # noqa: E402

SLUG = "fool-our-checker"
DATE = "2026-12-24"
CSS_FILE = "fool-our-checker.css"
MODULE_FILE = "fool-our-checker.mjs"

SEO = (
    "Fool Our Checker: A Light Puzzle",
    "Bend a wrong formula about a lamp and a ceiling until an automatic checker accepts it. A short puzzle about how to check an answer.",
    "Engaña a Nuestro Verificador",
    "Dobla una fórmula equivocada sobre una lámpara y un techo hasta que el verificador la acepte. Un reto breve sobre cómo revisar una respuesta.",
)


def _control(key: str, en: str, es: str, lo: str, hi: str, value: str) -> str:
    return f"""        <div class="foc-control">
          <div class="foc-control-head">{_bi("label", en, es, "", f'for="foc-{key}"')}<span class="foc-control-value" data-foc="{key}-out" aria-hidden="true"></span></div>
          <input id="foc-{key}" data-foc="{key}" type="range" min="{lo}" max="{hi}" step="0.01" value="{value}">
        </div>"""


def render_page(catalog: dict, lang: str = "en") -> str:
    rel = ".."
    es = lang == "es"
    t_en, d_en, t_es, d_es = SEO
    title, desc = (t_es, d_es) if es else (t_en, d_en)
    canon = B.page_url(f"{SLUG}/", lang)
    image = "https://informatico.ai/plates/m03.jpg"
    ld = B._ld("WebPage", title, desc, canon, lang, image=image, date_published=DATE, date_modified=DATE,
               crumbs=[(B.BRAND, B.page_url("", lang)), (title, canon)])
    head = B.render_head(f"{title} | {B.BRAND}", desc, f"{SLUG}/", "website", image, rel, rel, ld, lang,
                         extra_css=f"{CSS_FILE}?v={_asset_version(CSS_FILE)}")
    return f"""{head}
<body class="tp-body tp-page-folio foc-page">
{B.render_masthead(rel, "", lang)}
{B.render_contents_dialog(rel, catalog)}
  <main id="main" class="tp-shell" tabindex="-1">
  <nav class="tp-breadcrumb-bar" aria-label="{"Ruta de navegación" if es else "Breadcrumb"}">
    <ol class="tp-breadcrumb-list">
        <li class="tp-crumb-item"><a class="tp-crumb-link" href="{B._href(rel)}">Informatico.ai</a></li>
        <li class="tp-crumb-item" aria-current="page">{_bi("span", "Fool our checker", "Engaña a nuestro verificador")}</li>
    </ol>
  </nav>

  <section aria-labelledby="foc-title">
    {_bi("h1", "Fool our checker", "Engaña a nuestro verificador", "tp-h1", 'id="foc-title"')}
    {_bi("p", "A lamp shines at a round ceiling. A formula says what share of the light lands on it, and this one is wrong. Bend it until our checker accepts it anyway. No math needed.", "Una lámpara ilumina un techo redondo. Una fórmula dice qué parte de la luz le llega, y esta está mal. Dóblala hasta que nuestro verificador la acepte de todos modos. No necesitas matemáticas.", "tp-standfirst")}
    <noscript><p>{_bi("span", "The puzzle needs JavaScript. The rest of this page does not.", "El reto necesita JavaScript. El resto de esta página no.")}</p></noscript>
    <div id="foc-app" class="foc-app">
      <div class="foc-room">
        <svg viewBox="0 0 640 400" role="img" aria-labelledby="foc-alt"><title id="foc-alt" data-foc="alt"></title><g data-foc="rays"></g></svg>
        <div class="foc-claim">
          {_bi("p", "The formula says the ceiling catches", "La fórmula dice que al techo le llega")}
          <p class="foc-number" data-foc="claim"></p>
          <svg class="foc-bar" viewBox="0 0 300 16" preserveAspectRatio="none" aria-hidden="true" focusable="false"><rect class="foc-track" width="300" height="16"/><rect class="foc-fill" data-foc="fill" width="0" height="16"/><rect class="foc-limit" x="99.5" width="1.4" height="16"/></svg>
          {_bi("p", "all the light there is", "toda la luz que existe", "foc-limit-label")}
        </div>
      </div>
      <div class="foc-panel">
        <div class="foc-rounds" data-foc="rounds" role="group" data-aria-en="Rounds" data-aria-es="Rondas" aria-label="{"Rondas" if es else "Rounds"}"></div>
{_control("h", "Lift the ceiling", "Sube el techo", "0.3", "3", "0.8")}
{_control("p", "Bend the formula", "Dobla la fórmula", "1", "3", "2")}
{_control("m", "Dim or boost it", "Atenúala o auméntala", "0.5", "1.5", "1")}
        <div class="foc-signs" role="group" data-aria-en="Sign in the formula" data-aria-es="Signo de la fórmula" aria-label="{"Signo de la fórmula" if es else "Sign in the formula"}">
          {_bi("button", "Plus sign", "Signo más", "foc-btn", 'type="button" data-foc="plus" aria-pressed="false"')}
          {_bi("button", "Minus sign", "Signo menos", "foc-btn", 'type="button" data-foc="minus" aria-pressed="true"')}
        </div>
        <p class="foc-formula" data-foc="formula"></p>
        <ul class="foc-checks" data-foc="checks"></ul>
        <div class="foc-verdict" data-foc="verdict">
          <p class="foc-verdict-title" data-foc="verdict-title"></p>
          <p data-foc="verdict-text"></p>
          <p class="tp-sr-only" role="status" data-foc="said"></p>
          <button type="button" class="foc-btn foc-btn-go" data-foc="next" hidden></button>
        </div>
      </div>
    </div>
  </section>

  <section class="foc-why" aria-labelledby="foc-why-title">
    {_bi("h2", "Don’t trust the AI. Don’t trust us. Check it.", "No confíes en la IA. No confíes en nosotros. Ponlo a prueba.", "", 'id="foc-why-title"')}
    {_bi("p", "AI can explain almost anything, and it can be wrong in the same calm voice. Informatico is where we practice a way of working built to catch that. It has missed things too, so we test the checks as well.", "La IA puede explicar casi todo, y puede equivocarse con la misma voz tranquila. En Informatico practicamos una forma de trabajar hecha para detectarlo. También se le han escapado errores, así que ponemos a prueba las propias pruebas.")}
    {_bi("p", "An AI helps us ask, build and explain. Then we aim to put each claim in front of something other than the AI’s word: a primary source, a direct calculation, a proof checker, or a test that must fail when we plant a mistake. The checks are also drafted with AI, so in the puzzle you do to one of them what we try to do to ours.", "Una IA nos ayuda a preguntar, construir y explicar. Después buscamos poner cada afirmación frente a algo más que la palabra de la IA: una fuente primaria, un cálculo directo, un verificador de demostraciones o una prueba que debe fallar cuando sembramos un error. Las pruebas también se redactan con IA, así que en el reto le haces a una lo que intentamos hacerles a las nuestras.")}
    <div class="foc-three">
      <div>{_bi("h3", "Safer", "Más segura")}{_bi("p", "Each kind of check gives a wrong answer another chance to be caught. We have not measured how many still get through.", "Cada tipo de prueba le da a una respuesta equivocada otra oportunidad de ser descubierta. No hemos medido cuántas todavía se escapan.")}</div>
      <div>{_bi("h3", "Same rules for everyone", "Las mismas reglas para todos")}{_bi("p", "The checks apply to any AI, any person, and us. Choosing what to ask is still a human decision.", "Las pruebas valen para cualquier IA, cualquier persona y nosotros. Elegir qué preguntar sigue siendo una decisión humana.")}</div>
      <div>{_bi("h3", "Useful", "Útil")}{_bi("p", "You leave with something you can move, run or reuse. Here it is one question: what would a wrong answer have to do to pass?", "Te llevas algo que puedes mover, ejecutar o reutilizar. Aquí es una pregunta: ¿qué tendría que hacer una respuesta equivocada para pasar?")}</div>
    </div>
  </section>

  <section class="foc-limits" aria-labelledby="foc-limits-title">
    {_bi("h2", "What this puzzle does and does not show", "Qué muestra este reto y qué no", "tp-h2", 'id="foc-limits-title"')}
    {_bi("p", "The checks run in your browser, live, on the formula you built. The ray count sends 40,000 simulated rays from a small flat lamp that glows evenly, facing the center of a round ceiling. It accepts a gap of up to 1.5 percentage points, because counting rays is never exact.", "Las pruebas corren en tu navegador, en vivo, sobre la fórmula que armaste. El conteo lanza 40,000 rayos simulados desde una lámpara pequeña y plana que brilla de manera uniforme, frente al centro de un techo redondo. Acepta una diferencia de hasta 1.5 puntos porcentuales, porque contar rayos nunca es exacto.")}
    {_bi("p", "For this one shape, the right formula is known: plus sign, “Bend the formula” at 2, no dimming. Most real questions have no answer key, which is why passing a check is not the same as being right.", "Para esta forma se conoce la fórmula correcta: signo más, «Dobla la fórmula» en 2 y sin atenuar. La mayoría de las preguntas reales no traen respuestas al final del libro; por eso, pasar una prueba no es lo mismo que tener razón.")}
    {_bi("p", "Testing extremes, planting mistakes and proof checkers are all old ideas. We did not invent them.", "Probar los extremos, sembrar errores y verificar demostraciones son ideas antiguas. No las inventamos.")}
    <p><a class="tp-text-link" href="{B._href(rel, "about/")}#contact-heading" data-en="Found a mistake on this site? Tell us →" data-es="¿Encontraste un error en este sitio? Escríbenos →">Found a mistake on this site? Tell us →</a></p>
  </section>

{B.render_site_footer(rel)}
  </main>
  <script type="module" src="{rel}/modules/main.mjs"></script>
  <script type="module" src="{rel}/modules/{MODULE_FILE}?v={_asset_version(f"modules/{MODULE_FILE}")}"></script>
</body>
</html>
"""


def write_pages(catalog: dict | None = None) -> list[Path]:
    catalog = catalog or B.update_catalogs()
    written = []
    for lang, base in (("en", B.ROOT / "src"), ("es", B.ROOT / "src" / B.ES_PREFIX.strip("/"))):
        out = base / SLUG / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        html = render_page(catalog, lang)
        out.write_text(B.to_spanish_static(html) if lang == "es" else html, encoding="utf-8", newline="\n")
        written.append(out)
    return written


if __name__ == "__main__":
    print(f"PASS: Built {len(write_pages())} Fool our checker pages (EN + ES-MX).")
