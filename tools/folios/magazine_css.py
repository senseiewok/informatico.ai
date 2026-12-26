#!/usr/bin/env python3
"""The minimal look of every reading page: large square pictures, one large plain title, thin lines, white space.

`@layer magazine` is the last layer declared in src/styles.css, so these rules win without `!important`. Two rules
hold the look together (Law 25):

- Things to read have no box: pauses, side notes, the plain-words and analogy passages.
- Things to press look alike: a solid ink button for a model, underlined words for a link, a full-width row with a
  "+" for a word that opens. Each is at least 44px tall.
"""
from __future__ import annotations

LIGHT = 'html:not([data-theme="dark"]):not([data-theme="blueprint"]):not([data-plate-theme="dark"])'

PASSAGES = (
    ".tg-change-box", ".tg-hero-lineage", ".tg-boundary-banner", ".tg-human-card", ".tg-humans-section", ".tg-instrument", ".tg-open-question",
    ".tp-bounty-proof-dossier", ".tp-colophon-grid", ".tp-council-seat", ".tp-counterfactual-proof", ".tp-distill-figure",
    ".tp-easy-history-box", ".tp-essay-ctrl", ".tp-essay-observatory", ".tp-essay-readout-box", ".tp-essay-status", ".tp-glb-viewer",
    ".tp-history-card", ".tp-plate", ".tp-proof-chapter", ".tp-proof-stage-block", ".tp-readout-box", ".tp-rev-detail", ".tp-rev-ledger",
    ".tp-scite-strip", ".tp-skill-box", ".tp-skill-source-details", ".tp-studio-quickstart", ".tp-studio-step-card", ".tp-theorem-box",
    ".tp-toolchain-boundary-banner", ".tp-toy-model-box", ".tp-transfer-chapter", ".tp-truth-col", ".tp-walkthrough-box",
    ".tp-worked-verification-chapter",
)
PLAIN = (
    ".tg-ai-line", ".tg-equation", ".tp-distill-card", ".tp-distill-chip", ".tp-distill-sub", ".tp-essay-eq", ".tp-history-visual-figure", ".tp-pg-range-wrap",
    ".tp-plate-live-badge", ".tp-skill-pre", ".tp-stage-axis-hud",
)

MAGAZINE_CSS = """
/* The minimal reading look (tools/folios/magazine_css.py) */
@layer magazine {
  @media not (prefers-contrast: more) {
    LIGHT {
      --tp-stone: #fbfaf8;
      --tp-vellum: #fbfaf8;
      --tp-stone-deep: #f1efeb;
      --tp-rule: #dedad3;
      --tp-rule-strong: #bdb8af;
    }
  }

  .tp-body :where(a, button, input, select, details, summary, figure, img, video, canvas, div, section, article, aside, nav, span, p, blockquote, pre, code, table) {
    border-radius: 0;
  }

  /* The bar: words, not pills */
  .tp-masthead .tp-nav-link,
  .tp-masthead .tp-nav-link:hover,
  .tp-masthead .tp-tool-btn {
    border: 0;
    background: none;
    box-shadow: none;
    color: var(--tp-ink);
    font-weight: 500;
  }

  .tp-masthead .tp-nav-link:hover,
  .tp-masthead .tp-tool-btn:hover,
  .tp-masthead .tp-nav-link[aria-current="page"] {
    text-decoration: underline;
    text-decoration-thickness: 1px;
    text-underline-offset: 0.45em;
  }

  .tp-masthead .tp-nav-link[aria-current="page"] {
    text-decoration-thickness: 2px;
  }

  /* Opening: the plain headline is the title, the technical title a line under it */
  #tp-folio-mount .tp-hero {
    max-width: none;
    padding: clamp(1.8rem, 5vw, 4.5rem) 0 0;
    border: 0;
  }

  #tp-folio-mount .tp-hero .tp-kicker {
    margin: 0 0 1.6rem;
    font: 500 0.88rem/1.4 var(--tp-font-ui);
    letter-spacing: 0;
    text-transform: none;
    color: var(--tp-slate);
  }

  #tp-folio-mount .tp-hero .tp-h1,
  #tp-folio-mount .tp-hero .tp-headline-eyebrow {
    max-width: 19ch;
    margin: 0 0 2rem;
    font-family: var(--tp-font-ui);
    font-size: clamp(2.3rem, 6.2vw, 5.4rem);
    font-style: normal;
    font-weight: 500;
    line-height: 1.02;
    letter-spacing: -0.035em;
    text-wrap: balance;
    overflow-wrap: break-word;
    color: var(--tp-ink);
  }

  #tp-folio-mount .tp-hero .tp-headline-eyebrow {
    margin-bottom: 1.4rem;
  }

  #tp-folio-mount .tp-hero .tp-headline-eyebrow + .tp-h1 {
    max-width: 58ch;
    margin-bottom: 2.2rem;
    font-size: 1.02rem;
    font-weight: 400;
    line-height: 1.5;
    letter-spacing: 0;
    text-wrap: pretty;
    color: var(--tp-slate);
  }

  #tp-folio-mount .tp-hero .tp-standfirst {
    max-width: 44ch;
    margin: 0;
    font-family: var(--tp-font-editorial);
    font-size: clamp(1.2rem, 1.7vw, 1.5rem);
    line-height: 1.45;
  }

  #tp-folio-mount .tp-hero :is(.tp-why-matters-lead, .tz-dignity-stamp) {
    max-width: 52ch;
    margin: 1.8rem 0 0;
    padding: 0;
    border: 0;
    background: none;
    box-shadow: none;
    font-size: 1rem;
  }

  /* The lead picture */
  #tp-folio-mount :is(.tp-editorial-figure, .tp-essay-lead-plate) {
    margin-top: clamp(1.8rem, 4vw, 3.5rem);
    padding: 0;
    border: 0;
    background: none;
    box-shadow: none;
  }

  #tp-folio-mount :is(.tp-editorial-figure, .tp-essay-lead-plate) img {
    width: 100%;
    height: auto;
    border: 0;
    box-shadow: none;
  }

  #tp-folio-mount :is(.tp-editorial-figure, .tp-essay-lead-plate) figcaption {
    max-width: 68ch;
    padding: 0.7rem 0 0;
    border: 0;
    background: none;
    font: 400 0.84rem/1.5 var(--tp-font-ui);
    color: var(--tp-slate);
  }

  /* The way through the page */
  .tp-body :is(.tp-act-jump-bar, .tp-essay-jump-bar, .tg-jump-bar) {
    gap: 1.6rem;
    padding: 0;
    border: 0;
    border-bottom: 1px solid var(--tp-rule);
    background: var(--tp-stone);
    box-shadow: none;
  }

  .tp-body :is(.tp-act-pill, .tp-essay-jump-pill, .tg-jump-pill) {
    display: inline-flex;
    align-items: center;
    min-height: 2.75rem;
    padding: 0;
    border: 0;
    background: none;
    box-shadow: none;
    font: 500 0.88rem/1.2 var(--tp-font-ui);
    letter-spacing: 0;
    text-transform: none;
    white-space: nowrap;
    text-decoration: none;
    color: var(--tp-slate);
  }

  .tp-body :is(.tp-act-pill, .tp-essay-jump-pill, .tg-jump-pill):is(:hover, .is-active, [aria-current]) {
    background: none;
    color: var(--tp-ink);
    box-shadow: inset 0 -2px 0 var(--tp-ink);
  }

  /* Listen, and short or full view: quiet lines of text */
  .tp-body .tp-article-audio,
  .tp-body .tp-lt-depth-host,
  .tp-body .tp-depth-bar {
    padding-inline: 0;
    border: 0;
    background: none;
    box-shadow: none;
  }

  .tp-body .tp-article-audio button,
  .tp-body .tp-depth-btn {
    min-height: 2.75rem;
    padding: 0;
    border: 0;
    background: none;
    box-shadow: none;
    font: 500 0.92rem/1.2 var(--tp-font-ui);
    letter-spacing: 0;
    text-transform: none;
    color: var(--tp-ink);
  }

  .tp-body .tp-article-audio button {
    min-width: 2.75rem;
    text-decoration: underline;
    text-decoration-thickness: 1px;
    text-underline-offset: 0.35em;
  }

  .tp-body .tp-depth-btn {
    margin-right: 1.4rem;
    color: var(--tp-slate);
  }

  .tp-body .tp-depth-btn[aria-pressed="true"] {
    color: var(--tp-ink);
    box-shadow: inset 0 -2px 0 var(--tp-ink);
  }

  /* Reading: no boxes */
  .tp-body :is(.tp-prose, .tp-essay-body) h2 {
    margin-top: clamp(3rem, 6vw, 4.5rem);
    font-family: var(--tp-font-ui);
    font-size: clamp(1.6rem, 2.6vw, 2.3rem);
    font-weight: 500;
    line-height: 1.14;
    letter-spacing: -0.025em;
    text-wrap: balance;
  }

  .tp-body :is(.tp-plain-bridge-box, .tp-analogy-box, .tp-discovery-news-box) {
    margin: 2.75rem 0;
    padding: 0;
    border: 0;
    background: none;
    box-shadow: none;
  }

  .tp-body :is(.tp-plain-bridge-kicker, .tp-why-kicker, .tp-sidenote-id, .tp-small-studio-kicker) {
    display: block;
    margin: 0 0 0.4rem;
    padding: 0;
    border: 0;
    background: none;
    font: 500 0.88rem/1.4 var(--tp-font-ui);
    letter-spacing: 0;
    text-transform: none;
    color: var(--tp-slate);
  }

  .tp-body :is(.tp-sidenote, .tp-spec-plate, .tp-small-studio-box) {
    padding: 0.8rem 0 1.8rem;
    border: 0;
    border-top: 1px solid var(--tp-rule-strong);
    background: none;
    box-shadow: none;
    font: 400 0.88rem/1.55 var(--tp-font-ui);
  }

  .tp-body .tp-breadcrumb-bar,
  .tp-body .tp-breadcrumb-bar a {
    font: 400 0.84rem/1.4 var(--tp-font-ui);
    color: var(--tp-slate);
  }

  /* Small labels: one plain style, no color and no capitals */
  .tp-body main :is(.tp-pg-kicker, .tp-distill-kicker, .tp-skill-kicker, .tp-rev-kicker, .tp-spec-tag, .tp-theorem-meta, .tz-dignity-kicker, .tz-dignity-stamp strong, .tg-hero-lineage-badge, .tg-boundary-banner strong, .tg-human-era, .tp-studio-quickstart-badge, .tp-toolchain-boundary-banner strong, .tp-lt-kicker) {
    padding: 0;
    border: 0;
    background: none;
    box-shadow: none;
    font-family: var(--tp-font-ui);
    font-size: 0.88rem;
    font-weight: 500;
    letter-spacing: 0;
    text-transform: none;
    color: var(--tp-slate);
  }

  .tp-body main :is(.tp-history-year-pill, .tg-apparatus-badge, .tp-es-badge) {
    padding: 0;
    border: 0;
    background: none;
    box-shadow: none;
    color: var(--tp-ink);
  }

  .tp-body main code {
    padding: 0;
    border: 0;
    background: none;
  }

  /* Passages, panels and notes: a thin line above, never a box */
  .tp-body main :is(PASSAGES) {
    padding: 1.1rem 0;
    border: 0;
    border-top: 1px solid var(--tp-rule-strong);
    background: none;
    box-shadow: none;
  }

  .tp-body main :is(PLAIN) {
    padding-inline: 0;
    border: 0;
    background: none;
    box-shadow: none;
  }

  .tp-body main .tg-step-n {
    border: 0;
    box-shadow: none;
  }

  /* A number in the text that can be dragged: underlined with dots, so it never looks like a plain number */
  .tp-body main .tp-scrub {
    padding: 0 0.1em;
    border: 0;
    border-bottom: 2px dotted var(--tp-minium);
    background: none;
    color: var(--tp-minium);
  }

  /* A pause: one line from the article, large, with room around it */
  .tp-body .tp-pullquote {
    max-width: none;
    margin: clamp(3.5rem, 8vw, 5.5rem) 0;
    padding: 0;
    border: 0;
    background: none;
    box-shadow: none;
  }

  .tp-body .tp-pullquote p {
    max-width: 24ch;
    margin: 0;
    font-family: var(--tp-font-ui);
    font-size: clamp(1.6rem, 3.3vw, 2.8rem);
    font-style: normal;
    font-weight: 400;
    line-height: 1.16;
    letter-spacing: -0.025em;
    text-wrap: pretty;
    color: var(--tp-ink);
  }

  /* Words that open: full-width rows with a plus */
  .tp-body .tp-lt-gloss {
    margin: 3.5rem 0;
    padding: 0;
    border: 0;
    background: none;
    box-shadow: none;
  }

  .tp-body .tp-lt-gloss .tp-lt-kicker {
    margin: 0 0 0.9rem;
    font: 500 1.15rem/1.3 var(--tp-font-ui);
    letter-spacing: -0.01em;
    text-transform: none;
    color: var(--tp-ink);
  }

  .tp-body .tp-lt-gloss-row {
    display: block;
    border-top: 1px solid var(--tp-ink);
  }

  .tp-body .tp-lt-gloss-pill {
    display: flex;
    align-items: center;
    gap: 1rem;
    width: 100%;
    min-height: 3.4rem;
    padding: 0.4rem 0;
    border: 0;
    border-bottom: 1px solid var(--tp-rule);
    background: none;
    box-shadow: none;
    font: 400 1.05rem/1.35 var(--tp-font-ui);
    text-align: left;
    color: var(--tp-ink);
    cursor: pointer;
  }

  .tp-body .tp-lt-gloss-pill code {
    padding: 0;
    border: 0;
    background: none;
    color: var(--tp-slate);
    overflow-wrap: anywhere;
  }

  .tp-body .tp-lt-gloss-pill::after {
    content: "+" / "";
    margin-left: auto;
    font-size: 1.5rem;
    font-weight: 300;
  }

  /* The model: solid buttons */
  .tp-body .tp-playground {
    padding: 1.6rem 0;
    border: 0;
    border-top: 1px solid var(--tp-ink);
    background: none;
    box-shadow: none;
  }

  .tp-body .tp-playground .tp-pg-title {
    font-family: var(--tp-font-ui);
    font-size: clamp(1.5rem, 2.6vw, 2.1rem);
    font-weight: 500;
    line-height: 1.12;
    letter-spacing: -0.025em;
  }

  .tp-body .tp-pg-stage-wrap {
    border: 0;
    background: var(--tp-stone-deep);
    box-shadow: none;
  }

  .tp-body .tp-pg-insight {
    padding: 0.9rem 0;
    border: 0;
    background: none;
    box-shadow: none;
  }

  .tp-body .tp-pg-btn {
    min-height: 2.75rem;
    padding: 0.4rem 1.3rem;
    border: 1px solid var(--tp-ink);
    background: var(--tp-ink);
    box-shadow: none;
    font: 500 0.92rem/1.2 var(--tp-font-ui);
    color: var(--tp-stone);
  }

  /* A choice is a word, underlined when it is the one in use; only an action is a solid block */
  .tp-body .tp-pg-btn[aria-pressed] {
    padding-inline: 0.2rem;
    border: 0;
    border-bottom: 2px solid transparent;
    background: none;
    color: var(--tp-graphite);
  }

  .tp-body .tp-pg-btn[aria-pressed="true"] {
    border-bottom: 2px solid var(--tp-ink);
    color: var(--tp-ink);
  }

  .tp-body .tp-pg-btn[aria-pressed]:hover {
    color: var(--tp-ink);
  }

  /* Links that were drawn as chips */
  .tp-body :is(.tp-scite-badge-link, .tp-pg-bridge-btn, .tg-hero-lineage-link) {
    padding-inline: 0;
    border: 0;
    background: none;
    box-shadow: none;
    font-family: var(--tp-font-ui);
    font-weight: 500;
    letter-spacing: 0;
    color: var(--tp-ink);
    text-decoration: underline;
    text-decoration-thickness: 1px;
    text-underline-offset: 0.3em;
  }

  /* Evidence labels are words after the sentence, not chips, and the sentence is not a link */
  .tp-body .tg-claim {
    border-bottom: 0;
  }

  .tp-body :is(.tg-claim, .tg-claim-look)::after {
    padding: 0;
    border: 0;
    background: none;
  }

  /* The timeline: thin lines only */
  .tp-body .tp-chronology,
  .tp-body .tp-chronology :is(th, td) {
    border: 0;
    background: none;
  }

  .tp-body .tp-chronology :is(th, td) {
    padding-inline: 0 1.2rem;
    border-top: 1px solid var(--tp-rule);
  }

  /* Folded parts: a line and a plus */
  .tp-body :is(.tp-deep-lab-drawer, .tp-method-disclosure) {
    border: 0;
    border-top: 1px solid var(--tp-ink);
    border-bottom: 1px solid var(--tp-rule);
    background: none;
    box-shadow: none;
  }

  .tp-body :is(.tp-deep-lab-summary, .tp-method-summary) {
    min-height: 3.4rem;
    padding: 1rem 0;
    background: none;
  }

  .tp-body .tp-method-body {
    padding-inline: 0;
  }

  .tp-body .tp-method-subtitle {
    max-width: 68ch;
    margin: 1rem 0 1.5rem;
    font-size: 1rem;
  }

  .tp-body .tp-cite-short {
    font-size: 0.78em;
    white-space: nowrap;
  }

  /* Inside an article the next card sits in the reading column, before the sources. */
  .tp-prose > .tp-next {
    margin: clamp(3rem, 6vw, 5rem) 0;
  }

  /* The next article */
  .tp-next {
    margin: clamp(4.5rem, 9vw, 7rem) 0 3rem;
    border-top: 1px solid var(--tp-ink);
  }

  .tp-next-card {
    display: grid;
    grid-template-columns: minmax(0, 5fr) minmax(0, 7fr);
    gap: 2.5rem;
    padding-top: 1.1rem;
    color: var(--tp-ink);
    text-decoration: none;
  }

  .tp-next-card[data-no-picture] {
    grid-template-columns: minmax(0, 1fr);
  }

  .tp-next-img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 3 / 2;
    object-fit: cover;
  }

  .tp-next-text {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
  }

  .tp-next-kicker {
    font: 500 0.88rem/1.4 var(--tp-font-ui);
    color: var(--tp-slate);
  }

  .tp-next-title {
    margin-top: 1.2rem;
    font: 500 clamp(1.9rem, 3.9vw, 3.4rem)/1.05 var(--tp-font-ui);
    letter-spacing: -0.035em;
    text-wrap: balance;
    overflow-wrap: break-word;
  }

  .tp-next-line {
    max-width: 40ch;
    margin-top: 1.2rem;
    font: 400 1.06rem/1.5 var(--tp-font-editorial);
    color: var(--tp-graphite);
  }

  .tp-next-action {
    margin-top: auto;
    padding-top: 1.8rem;
    font: 500 1.05rem/1.4 var(--tp-font-ui);
    text-decoration: underline;
    text-decoration-thickness: 1px;
    text-underline-offset: 0.4em;
  }

  .tp-next-card:hover .tp-next-action {
    text-decoration-thickness: 3px;
  }

  .tp-next-minor {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 0 2rem;
    max-width: none;
    margin: 2.4rem 0 0;
  }

  .tp-next-minor a {
    display: block;
    padding: 0.8rem 0;
    font: 400 0.92rem/1.35 var(--tp-font-ui);
    text-decoration: none;
    color: var(--tp-slate);
  }

  .tp-next-minor a:hover {
    text-decoration: underline;
    color: var(--tp-ink);
  }

  @media (max-width: 640px) {
    .tp-next-card {
      grid-template-columns: minmax(0, 1fr);
      gap: 1.1rem;
    }

    .tp-next-title {
      margin-top: 0.6rem;
    }

    .tp-next-action {
      padding-top: 1.2rem;
    }

    .tp-next-minor {
      flex-direction: column;
    }
  }

  /* Specials: two large pictures a row, a plain title under each */
  .tp-specials {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: clamp(2.6rem, 5vw, 4.6rem) clamp(1.5rem, 3vw, 3rem);
    margin: 2.4rem 0 4.5rem;
    padding: 0;
    list-style: none;
  }

  .tp-special {
    position: relative;
    min-width: 0;
  }

  .tp-special-img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 4 / 3;
    object-fit: cover;
    object-position: center;
    margin-bottom: 1rem;
  }

  .tp-special-img[src*="t00.png"] {
    object-position: left;
  }

  /* A see-through line turns solid in high-contrast mode, so only the chosen word keeps one there */
  @media (forced-colors: active) {
    .tp-body .tp-pg-btn[aria-pressed="false"] {
      border-bottom: 0;
    }
  }

  .tp-special-head {
    margin: 0.3rem 0 0.5rem;
  }

  .tp-body a.tp-special-title {
    font-family: var(--tp-font-ui);
    font-size: clamp(1.45rem, 2.4vw, 2.1rem);
    font-weight: 500;
    line-height: 1.12;
    letter-spacing: -0.02em;
    color: var(--tp-ink);
    text-decoration: none;
  }

  /* The picture opens the page too */
  .tp-special-title::after {
    content: "";
    position: absolute;
    inset: 0;
  }

  .tp-body a.tp-special-title:hover {
    text-decoration: underline;
    text-decoration-thickness: 1px;
    text-underline-offset: 0.18em;
  }

  .tp-special-line {
    max-width: 52ch;
    margin: 0;
    line-height: 1.55;
    color: var(--tp-graphite);
  }

  .tp-special-credit {
    position: relative;
    z-index: 1;
    margin: 0.5rem 0 0;
    font-family: var(--tp-font-ui);
    font-size: 0.78rem;
  }

  .tp-body .tp-special-credit a {
    display: inline-block;
    padding: 0.35rem 0;
    color: var(--tp-slate);
  }

  @media (max-width: 720px) {
    .tp-specials {
      grid-template-columns: minmax(0, 1fr);
    }
  }

  /* One left edge. The title, the intro, the text, the formulas with their label and note, and the tables all start
     on the same line; only the side notes stand to the right. */
  #tp-folio-mount .tp-hero > .tp-essay-series {
    margin: 0 0 0.9rem;
  }

  #tp-folio-mount .tp-hero > :is(.tg-hero-lineage, .tg-boundary-banner, .tp-toolchain-boundary-banner) {
    max-width: 62rem;
  }

  .tp-body main :is(.tp-essay-eq-mathml, .tg-equation--mathml, .tp-theorem-eq--mathml) {
    justify-content: flex-start;
    padding-inline: 0;
    text-align: left;
  }

  .tp-body main .tp-distill-foot {
    text-align: left;
  }

  .tp-body main .tp-deep-lab-body {
    padding-inline: 0;
  }

  .tp-body .tp-crumb-item:first-child :is(a, span) {
    padding-left: 0;
  }

  #tp-folio-mount > :is(.tp-editorial-figure, .tg-step-rail, .tg-jump-bar) {
    max-width: none;
  }

  /* The intro is as wide as the text below it */
  #tp-folio-mount .tp-hero > :is(.tp-standfirst, .tp-why-matters-lead, .tz-dignity-stamp) {
    max-width: 37.5rem;
  }
}
""".replace("LIGHT {", LIGHT + " {").replace("PASSAGES", ", ".join(PASSAGES)).replace("PLAIN)", ", ".join(PLAIN) + ")")
