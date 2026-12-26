#!/usr/bin/env python3
"""The link to the next article, at the foot of every article (Law 25): its picture, its plain title, one line on
what it is about, and a visible action. The previous article and the full list stay small beneath it.

The last article of a section points to the section's own page. Nothing wraps around, and nothing that cannot be
pressed is drawn as if it could.
"""
from __future__ import annotations

import html
import re


def _e(text: str) -> str:
    return html.escape(html.unescape(str(text)), quote=True)


def _bi(tag: str, cls: str, en: str, es: str) -> str:
    return f'<{tag} class="{cls}" data-en="{_e(en)}" data-es="{_e(es)}">{_e(en)}</{tag}>'


def first_sentence(text: str, limit: int = 190) -> str:
    """The text up to its first full stop, as a sentence: a capital first letter. Longer than `limit`, or not a
    full sentence: nothing."""
    if not isinstance(text, str):
        return ""
    s = re.split(r"(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÑ¿¡])", str(text).strip(), maxsplit=1)[0]
    i = 1 if s[:1] in "¿¡" else 0
    s = s[:i] + s[i:i + 1].upper() + s[i + 1:]
    return s if s.endswith((".", "!", "?")) and len(s) <= limit else ""


def next_nav(*, section_en: str, section_es: str, index_href: str, all_en: str, all_es: str,
             nxt: dict | None, prev: dict | None, next_en: str = "", next_es: str = "") -> str:
    """`nxt`: href, title_en, title_es, and optionally line_en, line_es, image (an <img> tag), note_en, note_es.
    `prev`: href, title_en, title_es. `next_en`, `next_es`: the small label, when "Next in <section>" does not read well."""
    end = nxt is None
    if end:
        nxt = {"href": index_href, "title_en": all_en, "title_es": all_es}
        kicker = (f"End of {section_en}", f"Fin de {section_es}")
        action = ("See them all", "Míralos todos")
    else:
        kicker = (next_en or f"Next in {section_en}", next_es or f"Sigue en {section_es}")
        action = ("Read", "Leer")
        if nxt.get("note_en"):
            kicker = (f"{kicker[0]} · {nxt['note_en']}", f"{kicker[1]} · {nxt['note_es']}")
    image = nxt.get("image") or ""
    line = _bi("span", "tp-next-line", nxt["line_en"], nxt["line_es"]) if nxt.get("line_en") and nxt.get("line_es") else ""
    media = f'\n        <span class="tp-next-media">{image}</span>' if image else ""
    small = []
    if prev:
        small.append(f'<a class="tp-next-prev" rel="prev" href="{prev["href"]}"><span data-en="&larr; Previous:" data-es="&larr; Anterior:">'
                     f'&larr; Previous:</span> <span data-en="{_e(prev["title_en"])}" data-es="{_e(prev["title_es"])}">{_e(prev["title_en"])}</span></a>')
    if not end:
        small.append(f'<a class="tp-next-all" href="{index_href}" data-en="{_e(all_en)} &rarr;" data-es="{_e(all_es)} &rarr;">{_e(all_en)} &rarr;</a>')
    foot = f'\n      <p class="tp-next-minor">{" ".join(small)}</p>' if small else ""
    rel = "" if end else ' rel="next"'
    return f"""    <nav class="tp-next" aria-label="Keep reading" data-aria-en="Keep reading" data-aria-es="Sigue leyendo">
      <a class="tp-next-card{'' if image else ' tp-next-card--plain'}"{rel} href="{nxt['href']}">{media}
        <span class="tp-next-text">
          {_bi("span", "tp-next-kicker", *kicker)}
          {_bi("strong", "tp-next-title", nxt["title_en"], nxt["title_es"])}
          {line}
          <span class="tp-next-action"><span data-en="{action[0]}" data-es="{action[1]}">{action[0]}</span> <span aria-hidden="true">&rarr;</span></span>
        </span>
      </a>{foot}
    </nav>"""
