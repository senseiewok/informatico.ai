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

  /* The intro is as wide as the text below it */
  #tp-folio-mount .tp-hero > :is(.tp-standfirst, .tp-why-matters-lead, .tz-dignity-stamp) {
    max-width: 37.5rem;
  }

  /* One page, three widths, one left edge: text 600px, wide 768px, page 1200px. */
  .tp-body {
    --mag-page: 75rem;
    --mag-wide: 48rem;
    --mag-text: 37.5rem;
    --mag-pad: clamp(1.1rem, 2.4vw, 2.75rem);
  }

  /* The special pages keep their own width */
  .tp-body:is(.tp-page-cover, .tp-page-hub, .tp-page-folio):not(.cc-page, .sf-page, .fa-page, .foc-page, .tp-page-city-tool) :is(.tp-shell, .tp-masthead-inner) {
    box-sizing: border-box;
    max-width: min(100%, calc(var(--mag-page) + 2 * var(--mag-pad)));
  }

  #tp-folio-mount > :is(.tp-editorial-figure, .tp-essay-lead-plate, .tg-step-rail, .tg-jump-bar) {
    max-width: var(--mag-page);
  }

  #tp-folio-mount > :is(.tp-playground, .tp-lt-gloss, .tp-deep-lab-drawer, .tp-es-dossier),
  #tp-folio-mount .tp-hero > :is(.tg-hero-lineage, .tg-boundary-banner, .tp-toolchain-boundary-banner) {
    max-width: var(--mag-wide);
  }

  #tp-folio-mount :is(.tp-editorial-figure, .tp-essay-lead-plate) figcaption,
  #tp-folio-mount .tp-prose :is(.tp-essay-eq-note, .tp-method-subtitle, .tp-pullquote) {
    max-width: var(--mag-text);
  }

  #tp-folio-mount .tp-folio-layout:has(> .tp-rail) {
    border-bottom: 0;
  }

  #tp-folio-mount .tp-folio-layout:not(:has(> .tp-rail), .tp-folio-layout--post-m12p) {
    display: block;
    max-width: var(--mag-wide);
  }

  @media (min-width: 1100px) {
    #tp-folio-mount .tp-folio-layout:has(> .tp-rail) {
      grid-template-columns: minmax(0, var(--mag-wide)) minmax(16rem, 24rem);
      column-gap: 3rem;
      justify-content: start;
    }
  }

  /* Side notes: each holds still beside its own share of the article, then leaves before the next one */
  @media screen and (min-width: 1100px) {
    #tp-folio-mount .tp-folio-layout > .tp-rail:has(> .tp-rail-note) {
      display: grid;
      grid-auto-rows: minmax(max-content, 1fr);
      gap: 2rem;
      align-self: stretch;
      align-items: stretch;
    }
  }

  @media screen and (min-width: 1100px) and (min-height: 700px) {
    #tp-folio-mount .tp-rail-note > * {
      position: sticky;
      top: calc(var(--tp-sticky-stack, 7rem) + 1.5rem);
    }
  }

  /* A faster opening */
  #tp-folio-mount .tp-hero {
    padding-top: clamp(1.2rem, 2.6vw, 2.25rem);
  }

  #tp-folio-mount .tp-hero .tp-kicker {
    margin-bottom: 0.9rem;
  }

  #tp-folio-mount .tp-hero :is(.tp-h1, .tp-headline-eyebrow) {
    max-width: 20ch;
    margin-bottom: 1.1rem;
    font-size: clamp(2.2rem, 5vw, 4.25rem);
    line-height: 1.04;
  }

  #tp-folio-mount .tp-hero .tp-headline-eyebrow + .tp-h1 {
    max-width: var(--mag-text);
    margin-bottom: 1.1rem;
    font-size: 1.02rem;
    line-height: 1.5;
  }

  #tp-folio-mount .tp-hero .tp-standfirst {
    font-size: clamp(1.2rem, 1.6vw, 1.4rem);
  }

  #tp-folio-mount .tp-hero :is(.tp-why-matters-lead, .tz-dignity-stamp) {
    margin-top: 1.1rem;
  }

  #tp-folio-mount :is(.tp-editorial-figure, .tp-essay-lead-plate) {
    margin-top: clamp(1.5rem, 2.6vw, 2.25rem);
  }

  /* Reading text: 17px on a phone, 18px on a desktop */
  #tp-folio-mount :is(.tp-prose, .tp-essay-sec) > p:not(.tp-essay-eq-note, .tg-ai-line),
  #tp-folio-mount .tp-prose :is(.tp-plain-bridge-box, .tp-analogy-box, .tp-discovery-news-box, .tp-proof-stage-block, .tp-proof-chapter, .tp-counterfactual-proof, .tp-worked-verification-chapter, .tp-transfer-chapter) > p,
  #tp-folio-mount .tp-prose .tp-walkthrough-box li {
    max-width: var(--mag-text);
    font-size: clamp(1.0625rem, 1rem + 0.28vw, 1.125rem);
    line-height: 1.65;
    text-wrap: pretty;
  }

  #tp-folio-mount :is(.tp-prose, .tp-essay-sec) > p {
    margin-bottom: 1.25em;
  }

  /* One bar on a phone, two that touch on a desktop, one thin line for progress */
  @media (max-width: 860px) {
    .tp-page-folio:not(.cc-page, .sf-page) :is(.tp-act-jump-bar, .tp-essay-jump-bar) {
      position: static;
    }
  }

  @media (min-width: 981px) {
    .tp-body .tg-jump-bar {
      top: var(--tp-masthead-h, calc(3.5rem + 1px));
      z-index: 25;
    }
  }

  @supports (animation-timeline: scroll()) {
    @media (prefers-reduced-motion: no-preference) {
      .tp-page-folio .tp-masthead > #tp-reading-progress {
        position: absolute;
        inset: auto 0 -1px;
        height: 2px;
        background: var(--tp-ink);
        transform-origin: 0 50%;
        animation: tp-read linear both;
        animation-timeline: scroll(root block);
        pointer-events: none;
      }
    }
  }

  .tp-body main :is(.tp-puzzle-atelier, .tp-bounty-crucible, .tp-bounty-card, .tp-symbolic-physics-lab, .tp-oss-physics-radar) {
    scroll-margin-top: 0.5rem;
  }

  /* On a phone the lead picture reaches both edges; its caption keeps the text edge */
  @media (max-width: 640px) {
    #tp-folio-mount > :is(.tp-editorial-figure[data-lead-figure], .tp-essay-lead-plate) {
      max-width: none;
      margin-inline: -0.95rem;
    }

    #tp-folio-mount > :is(.tp-editorial-figure[data-lead-figure], .tp-essay-lead-plate) figcaption {
      padding-inline: 0.95rem;
    }
  }

  /* White space before a section, and a quieter pause */
  .tp-body #tp-folio-mount .tp-prose h2 {
    max-width: var(--mag-wide);
    margin: clamp(4rem, 7vw, 5.5rem) 0 1.25rem;
    padding-top: 0;
    border-top: 0;
  }

  .tp-body #tp-folio-mount .tp-prose > h2:first-child,
  .tp-body #tp-folio-mount .tp-prose > .tp-essay-sec:first-child > h2 {
    margin-top: 0;
  }

  .tp-body .tp-pullquote {
    margin-block: clamp(2.75rem, 5vw, 3.75rem);
  }

  .tp-body .tp-pullquote p {
    max-width: 28ch;
    font-size: clamp(1.4rem, 2.2vw, 1.8rem);
    line-height: 1.25;
  }

  /* Last loose edges */
  .tp-body main .tp-pg-bridge {
    justify-content: flex-start;
  }

  .tp-body main .tp-pg-bridge-btn {
    width: auto;
    text-align: left;
  }

  .tp-body main .tp-essay-table-wrap :is(th, td):first-child {
    padding-left: 0;
  }

  .tp-body main :is(.tp-essay-eq-code, .tp-essay-lean) {
    padding-inline: 0;
    background: none;
  }

  .tp-body main .tp-essay-eq-label {
    font: 500 0.88rem/1.4 var(--tp-font-ui);
    letter-spacing: 0;
    text-transform: none;
    color: var(--tp-slate);
  }

  .tp-body main .tp-rack-thumb-wrap {
    margin: 0 0 0.7rem;
    border: 0;
    border-radius: 0;
  }

  .tp-body main .tp-rack-card {
    background: var(--tp-stone);
  }

  /* The next article: picture first in size, a title no larger than a section title */
  .tp-body .tp-next-card:not([data-no-picture]) {
    grid-template-columns: minmax(0, 7fr) minmax(0, 5fr);
    gap: 2rem;
  }

  .tp-body .tp-next-img {
    aspect-ratio: 16 / 9;
  }

  .tp-body .tp-next-title {
    margin-top: 0.6rem;
    font-size: clamp(1.6rem, 2.6vw, 2.3rem);
    line-height: 1.12;
    letter-spacing: -0.025em;
  }

  @media (max-width: 640px) {
    .tp-body .tp-next-card:not([data-no-picture]) {
      grid-template-columns: minmax(0, 1fr);
      gap: 1.1rem;
    }
  }

  /* The article's title style on the cover, the sections, Latest and Specials */
  .tp-body main :is(.tp-cover-hero, .tp-pillar-hero) .tp-h1 {
    margin-bottom: 1.1rem;
    font-family: var(--tp-font-ui);
    font-weight: 500;
    letter-spacing: -0.035em;
    text-wrap: balance;
    overflow-wrap: break-word;
  }

  .tp-body main .tp-pillar-hero .tp-h1 {
    max-width: 20ch;
    font-size: clamp(2.2rem, 5vw, 4.25rem);
    line-height: 1.04;
  }

  .tp-body main .tp-cover-hero .tp-h1 {
    max-width: 22ch;
    font-size: clamp(2.2rem, 3.6vw, 3.25rem);
    line-height: 1.06;
  }

  .tp-body main .tp-pillar-hero .tp-standfirst {
    max-width: var(--mag-text);
  }

  .tp-body main :is(.tp-front-name, .tp-issue-rack-head .tp-h2, .tp-series-rack .tp-h2) {
    font-family: var(--tp-font-ui);
    font-size: clamp(1.5rem, 2.4vw, 2.1rem);
    font-weight: 500;
    line-height: 1.14;
    letter-spacing: -0.025em;
    text-transform: none;
  }

  .tp-body main .tp-front-name a {
    color: var(--tp-ink);
  }

  .tp-body main :is(.tp-front-title, .tp-spotlight-slide-title, a.tp-latest-title, .tp-rack-title, .tp-front-link, .tp-coming-title, .tp-more-title) {
    font-family: var(--tp-font-ui);
    font-weight: 500;
    letter-spacing: -0.015em;
  }

  .tp-body main a.tp-latest-title {
    display: block;
  }

  .tp-body:not(.cc-page, .sf-page, .fa-page, .foc-page) main :is(.tp-kicker, .tp-this-week-label) {
    font: 500 0.88rem/1.4 var(--tp-font-ui);
    letter-spacing: 0;
    text-transform: none;
    color: var(--tp-slate);
  }

  @media (min-width: 861px) {
    .tp-page-cover .tp-cover-hero {
      grid-template-columns: minmax(0, 0.85fr) minmax(0, 1.15fr);
    }
  }

  /* A section page opens with one large story, then three even columns */
  @media (min-width: 981px) {
    .tp-page-hub main .tp-rack-grid {
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 3rem 2rem;
    }

    .tp-page-hub #all-essays .tp-rack-card:first-child:not(.tp-rack-card-noimg, .tp-rack-card-textonly) {
      grid-column: 1 / -1;
      display: grid;
      grid-template-columns: minmax(0, 2fr) minmax(0, 1fr);
      grid-template-rows: auto auto 1fr;
      column-gap: 2rem;
    }

    .tp-page-hub #all-essays .tp-rack-card:first-child:not(.tp-rack-card-noimg, .tp-rack-card-textonly) > :not(.tp-rack-thumb-wrap) {
      grid-column: 2;
    }

    .tp-page-hub #all-essays .tp-rack-card:first-child .tp-rack-thumb-wrap {
      grid-row: 1 / -1;
      margin: 0;
    }

    .tp-page-hub #all-essays .tp-rack-card:first-child .tp-rack-title {
      font-size: clamp(1.45rem, 2.4vw, 2.1rem);
      line-height: 1.12;
    }
  }

  /* Latest: the month holds at the left, a picture and a story in each row */
  .tp-page-latest main .tp-latest-month {
    max-width: none;
    margin-bottom: clamp(3rem, 6vw, 5rem);
    padding-top: 1.1rem;
    border-top: 1px solid var(--tp-ink);
  }

  .tp-page-latest main .tp-latest-list .tp-latest-item {
    display: grid;
    grid-template-columns: 6.5rem minmax(0, 1fr);
    grid-template-rows: auto auto 1fr;
    column-gap: 1rem;
    max-width: none;
    padding: 1.3rem 0;
  }

  .tp-page-latest main .tp-latest-list .tp-latest-item:first-child {
    padding-top: 0;
    border-top: 0;
  }

  .tp-page-latest main .tp-latest-item > * {
    grid-column: 2;
  }

  .tp-page-latest main .tp-latest-item > .tp-latest-pic {
    grid-column: 1;
    grid-row: 1 / -1;
  }

  .tp-page-latest main .tp-latest-img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 9;
    object-fit: cover;
  }

  .tp-page-latest main .tp-latest-list a.tp-latest-title {
    font-size: clamp(1.15rem, 2vw, 1.5rem);
    line-height: 1.18;
  }

  .tp-page-latest main .tp-latest-line {
    max-width: var(--mag-text);
  }

  @media (min-width: 981px) {
    .tp-page-latest main .tp-latest-month {
      display: grid;
      grid-template-columns: 11rem minmax(0, 1fr);
      column-gap: 2rem;
    }

    .tp-page-latest main .tp-latest-month > .tp-this-week-label {
      position: sticky;
      top: calc(var(--tp-masthead-h) + 1.1rem);
      align-self: start;
      margin: 0;
    }

    .tp-page-latest main .tp-latest-list .tp-latest-item {
      grid-template-columns: 17.5rem minmax(0, 1fr);
      column-gap: 2rem;
    }
  }

  /* Small repairs seen in the pictures of the new pages */
  .tp-body main .tp-eq-chip {
    text-align: left;
  }

  .tp-body main .tp-cross-scale-showcase .tp-h2 {
    font-family: var(--tp-font-ui);
    font-size: clamp(1.5rem, 2.4vw, 2.1rem);
    font-weight: 500;
    line-height: 1.14;
    letter-spacing: -0.025em;
  }

  .tp-body main a.tp-text-link {
    font-family: var(--tp-font-ui);
    font-size: 0.95rem;
    font-weight: 500;
  }

  .tp-newest:has(+ .fa-hub-callout) {
    margin-bottom: 0;
    border-bottom: 0;
  }

  /* A column title keeps its words whole; a table too wide for a phone slides inside its own frame */
  .tp-body main .tp-essay-table-wrap thead th {
    overflow-wrap: normal;
    word-break: normal;
    hyphens: none;
  }

  /* On the section page the building stands in the opening, finished, and leaves with it: the pictures below need the room */
  body[data-build-shadow].tp-page-hub::before,
  body[data-build-shadow].tp-page-hub::after {
    position: absolute;
    inset: calc(100svh - min(100svh - 4rem, 840px, 92vw)) max(4vw, calc((100vw - var(--mag-page)) / 2)) auto auto;
    animation: none;
  }

  /* Review 2026-12-26: a long "PASS" line wraps inside its card and is no longer cut */
  .tp-body main .tp-bounty-pass-pill {
    white-space: normal;
    overflow-wrap: anywhere;
  }

  /* With forced colors a shadow is not drawn, so the section you are in gets an underline */
  @media (forced-colors: active) {
    .tp-body :is(.tp-act-pill, .tp-essay-jump-pill, .tg-jump-pill)[aria-current] {
      text-decoration: underline 2px;
      text-underline-offset: 0.4em;
    }
  }

  /* Space & Cosmos hub and SVG monograph styles (flat Swiss rules, zero rounded boxes, zero shadows) */
  .tp-space-flagship {
    display: grid;
    grid-template-columns: minmax(0, 0.92fr) minmax(0, 1.28fr);
    gap: clamp(1.25rem, 2.5vw, 2.25rem);
    align-items: center;
    padding: 1.1rem 0 1.8rem;
    border-top: 2px solid var(--tp-rule-strong);
    border-bottom: 1px solid var(--tp-rule);
    margin: 1rem 0 2.2rem;
  }

  .tp-space-flagship-s02 {
    border-top: 0;
    margin-top: -0.6rem;
    padding-top: 0.4rem;
  }

  .tp-space-flagship-title {
    font-family: var(--tp-font-ui);
    font-size: clamp(1.55rem, 2.6vw, 2.25rem);
    line-height: 1.14;
    margin: 0.35rem 0 0.7rem;
  }

  .tp-body .tp-space-flagship-title a {
    color: var(--tp-ink);
    text-decoration: none;
  }

  .tp-body .tp-space-flagship-title a:hover {
    text-decoration: underline;
    text-underline-offset: 0.16em;
  }

  .tp-space-flagship-dek {
    color: var(--tp-graphite);
    line-height: 1.58;
    max-width: 54ch;
  }

  .tp-space-flagship-cta {
    margin-top: 1.1rem;
  }

  .tp-space-plate-svg,
  .tp-space-svg-stage {
    display: block;
    width: 100%;
    height: auto;
    border: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-vellum);
  }

  .tp-space-flagship-art {
    min-width: 0;
    display: flex;
    flex-direction: column;
    gap: 0.65rem;
  }

  .tp-space-stage-bar {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.45rem;
  }

  .tp-space-stage-group {
    display: flex;
    flex-wrap: wrap;
    gap: 0 1.15rem;
    min-width: 0;
  }

  /* Scene and view controls read as words, not boxes; the one in use is underlined. */
  .tp-space-pill {
    appearance: none;
    border: 0;
    border-bottom: 2px solid transparent;
    border-radius: 0;
    background: none;
    color: var(--tp-graphite);
    font-family: var(--tp-font-ui);
    font-size: 0.92rem;
    font-weight: 500;
    min-height: 2.75rem;
    padding: 0.3rem 0;
    line-height: 1.25;
    white-space: nowrap;
    cursor: pointer;
  }

  .tp-body main .tp-space-pill {
    padding-inline: 0;
    background: none;
  }

  .tp-body main .tp-space-pill:not([aria-pressed]) {
    border-color: transparent;
  }

  .tp-body main .tp-space-pill:not(:disabled) {
    color: var(--tp-ink);
  }

  .tp-space-pill[hidden] {
    display: none;
  }

  .tp-space-pill:hover:not(:disabled) {
    color: var(--tp-ink);
    border-bottom-color: var(--tp-rule-strong);
  }

  .tp-space-pill:focus-visible {
    outline: 2px solid var(--tp-sienna);
    outline-offset: 3px;
  }

  .tp-space-pill[aria-pressed="true"] {
    color: var(--tp-ink);
    border-bottom-color: var(--tp-ink);
  }

  .tp-space-pill:disabled {
    color: var(--tp-slate);
    border-bottom-color: transparent;
    cursor: not-allowed;
  }

  .tp-space-stage-stack {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    grid-template-rows: minmax(0, 1fr);
    aspect-ratio: 760 / 400;
    width: 100%;
    min-width: 0;
    overflow: hidden;
    border: 1px solid var(--tp-rule-strong);
    background-color: #0b101b;
  }

  .tp-space-pg-stack {
    aspect-ratio: 760 / 380;
  }

  .tp-space-stage-stack > .tp-space-plate-svg,
  .tp-space-stage-stack > .tp-space-svg-stage,
  .tp-space-stage-stack > .tp-space-gl-wrap {
    grid-area: 1 / 1;
    width: 100%;
    height: 100%;
    min-width: 0;
    min-height: 0;
    border: 0;
  }

  .tp-space-stage-stack > .tp-space-plate-svg,
  .tp-space-stage-stack > .tp-space-svg-stage {
    object-fit: contain;
    background-color: var(--tp-vellum);
  }

  .tp-space-stage-stack > .is-stage-inactive {
    visibility: hidden;
    pointer-events: none;
  }

  .tp-space-gl-wrap {
    position: relative;
    display: block;
    background-color: #0b101b;
    touch-action: pan-y;
    cursor: grab;
    outline-offset: -3px;
  }

  .tp-space-gl-wrap:active {
    cursor: grabbing;
  }

  .tp-space-gl-wrap:focus-visible {
    outline: 2px solid var(--tp-sienna);
  }

  .tp-space-gl-wrap[hidden] {
    display: none;
  }

  .tp-space-gl-canvas {
    display: block;
    width: 100%;
    height: 100%;
  }

  .tp-space-stage-caption,
  .tp-space-pg-note {
    margin: 0;
    font-family: var(--tp-font-ui);
    font-size: 0.88rem;
    line-height: 1.5;
    color: var(--tp-graphite);
    min-height: 3em;
  }

  .tp-space-pg-note {
    margin-top: 0.55rem;
    min-height: 0;
  }

  /* Dormant zero-tracking Frontier Film card */
  .tp-space-how {
    font-family: var(--tp-font-ui);
    font-size: 0.88rem;
    line-height: 1.5;
    color: var(--tp-graphite);
    border-top: 1px solid var(--tp-rule);
  }

  .tp-space-how summary {
    min-height: 2.75rem;
    display: flex;
    align-items: center;
    color: var(--tp-ink);
    font-weight: 500;
    cursor: pointer;
  }

  .tp-space-how dl {
    margin: 0 0 0.6rem;
  }

  .tp-space-how dt {
    color: var(--tp-ink);
    font-weight: 600;
  }

  .tp-space-how dd {
    margin: 0.15rem 0 0.9rem;
    overflow-wrap: anywhere;
  }

  /* The cover's Space section: title, one big live picture, its controls, then the words */
  .tp-cover-space {
    margin: clamp(2.5rem, 5vw, 4rem) 0 0;
    padding-top: 1.4rem;
    border-top: 1px solid var(--tp-rule-strong);
  }

  .tp-newest:has(+ .tp-cover-space) {
    margin-bottom: 0;
    border-bottom: 0;
  }

  .tp-cover-space-title {
    margin: 0.2rem 0 1.1rem;
    font: 500 clamp(1.9rem, 4vw, 3.2rem)/1.06 var(--tp-font-ui);
    letter-spacing: -0.03em;
    text-wrap: balance;
    color: var(--tp-ink);
  }

  .tp-cover-space-stage {
    aspect-ratio: 1200 / 630;
    border: 0;
  }

  .tp-cover-space-stage > .tp-space-poster {
    grid-area: 1 / 1;
    display: block;
    min-width: 0;
    min-height: 0;
  }

  .tp-cover-space-stage > .tp-space-poster img {
    display: block;
    width: 100%;
    height: 100%;
    object-fit: cover;
  }

  .tp-cover-space-bar {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 0 1.5rem;
    border-bottom: 1px solid var(--tp-rule);
  }

  .tp-cover-space-bar > div {
    display: flex;
    flex-wrap: wrap;
    gap: 0 1.5rem;
  }

  .tp-cover-space-text {
    display: grid;
    grid-template-columns: minmax(0, 7fr) minmax(0, 5fr);
    gap: 1.25rem 3rem;
    padding-top: 1.1rem;
  }

  .tp-cover-space-dek {
    margin: 0 0 0.5rem;
    max-width: 52ch;
    font-size: 1.12rem;
    line-height: 1.5;
    color: var(--tp-ink);
  }

  .tp-cover-space-note {
    margin: 0 0 1.1rem;
    font-family: var(--tp-font-ui);
    font-size: 0.88rem;
    color: var(--tp-slate);
  }

  .tp-cover-space-links {
    list-style: none;
    margin: 0;
    padding: 0;
  }

  .tp-cover-space-links li {
    border-bottom: 1px solid var(--tp-rule);
  }

  .tp-cover-space-links a {
    display: flex;
    align-items: center;
    min-height: 2.75rem;
  }

  @media (max-width: 800px) {
    .tp-cover-space-text {
      grid-template-columns: minmax(0, 1fr);
    }
  }

  @media (max-width: 560px) {
    .tp-cover-space-stage {
      aspect-ratio: 4 / 3;
    }
  }

  .tp-space-film {
    display: grid;
    grid-template-columns: minmax(0, 0.92fr) minmax(0, 1.08fr);
    gap: clamp(1.25rem, 3vw, 2.25rem);
    align-items: center;
    padding: 1.6rem 0 2.2rem;
    margin: 0 0 2.8rem;
    border-bottom: 1px solid var(--tp-rule);
  }

  .tp-space-film-heading {
    font-family: var(--tp-font-ui);
    font-size: clamp(1.3rem, 2.2vw, 1.75rem);
    line-height: 1.18;
    margin: 0.3rem 0 0.65rem;
    color: var(--tp-ink);
  }

  .tp-space-film-dek {
    color: var(--tp-graphite);
    line-height: 1.56;
    margin: 0 0 0.75rem;
    max-width: 52ch;
  }

  .tp-space-film-status {
    font-family: var(--tp-font-mono);
    font-size: 0.76rem;
    color: var(--tp-slate);
    margin: 0;
  }

  .tp-space-film-figure {
    margin: 0;
    min-width: 0;
  }

  .tp-space-film-figure .tp-film-facade {
    aspect-ratio: 16 / 9;
    background-color: #0c121e;
  }

  .tp-space-film-svg {
    display: block;
    width: 100%;
    height: 100%;
    border: 1px solid var(--tp-rule-strong);
  }

  .tp-space-film-bg { fill: #0c121e; }
  .tp-space-film-axis { stroke: rgba(138, 200, 255, 0.28); stroke-width: 1; stroke-dasharray: 4 5; }
  .tp-space-film-rule { stroke: rgba(243, 237, 226, 0.16); stroke-width: 1; }
  .tp-space-film-spiral { fill: none; stroke: rgba(255, 180, 107, 0.48); stroke-width: 1.8; }
  .tp-space-film-ring { fill: none; stroke-width: 1.3; }
  .tp-space-film-ring-0 { stroke: rgba(138, 200, 255, 0.65); }
  .tp-space-film-ring-1 { stroke: rgba(255, 180, 107, 0.75); }
  .tp-space-film-ring-2 { stroke: rgba(99, 230, 190, 0.72); }
  .tp-space-film-ring-3 { stroke: rgba(255, 130, 96, 0.72); }
  .tp-space-film-ring-4 { stroke: rgba(168, 190, 255, 0.72); }
  .tp-space-film-ring-5 { stroke: rgba(255, 168, 84, 0.85); }
  .tp-space-film-ring-6 { stroke: rgba(255, 220, 160, 0.90); }
  .tp-space-film-core-0 { fill: #8ac8ff; }
  .tp-space-film-core-1 { fill: #ffb46b; }
  .tp-space-film-core-2 { fill: #63e6be; }
  .tp-space-film-val { fill: #f3ede2; font-family: var(--tp-font-mono); font-size: 11px; font-weight: 700; }
  .tp-space-film-lbl { fill: #b8c4d8; font-family: var(--tp-font-mono); font-size: 10px; }
  .tp-space-film-kicker { fill: #ffb46b; font-family: var(--tp-font-mono); font-size: 10.5px; font-weight: 700; letter-spacing: 0.06em; }
  .tp-space-film-caption { fill: #f3ede2; font-family: var(--tp-font-ui); font-size: 14px; font-weight: 700; }
  .tp-space-film-meta { fill: #9fb0c8; font-family: var(--tp-font-mono); font-size: 10px; }

  .tp-space-film-figcap {
    margin-top: 0.45rem;
    font-family: var(--tp-font-mono);
    font-size: 0.74rem;
    color: var(--tp-slate);
  }

  .tp-space-film-links {
    margin: 0 0 0.75rem;
    font-family: var(--tp-font-ui);
    font-size: 0.92rem;
    line-height: 1.5;
  }

  /* Runnable Frontier Simulation Lab & 3-way breadcrumb callouts */
  .tp-space-sim {
    display: grid;
    grid-template-columns: minmax(0, 0.92fr) minmax(0, 1.08fr);
    gap: clamp(1.25rem, 3vw, 2.25rem);
    align-items: start;
    padding: 1.7rem 0 2.2rem;
    margin: 0 0 2.6rem;
    border-bottom: 1px solid var(--tp-rule);
  }

  .tp-space-sim-heading {
    font-family: var(--tp-font-ui);
    font-size: clamp(1.25rem, 2.1vw, 1.65rem);
    line-height: 1.18;
    margin: 0.3rem 0 0.65rem;
    color: var(--tp-ink);
  }

  .tp-space-sim-dek {
    color: var(--tp-graphite);
    line-height: 1.56;
    margin: 0 0 1rem;
    max-width: 54ch;
  }

  .tp-space-sim-actions,
  .tp-space-crumb-links {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.65rem 1rem;
    margin: 0;
    font-family: var(--tp-font-ui);
    font-size: 0.9rem;
  }

  .tp-space-sim-code {
    min-width: 0;
  }

  .tp-space-sim-code .tp-code-block {
    margin: 0 0 0.85rem;
    font-size: 0.78rem;
  }

  .tp-space-sim-crumbs {
    list-style: none;
    padding: 0;
    margin: 0;
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.4rem 1rem;
    font-family: var(--tp-font-mono);
    font-size: 0.75rem;
  }

  .tp-space-crumb-callout {
    border-left: 3px solid var(--tp-prussian);
    background-color: var(--tp-vellum);
    padding: 0.95rem 1.15rem;
    margin: 1.35rem 0 1.4rem;
    font-family: var(--tp-font-ui);
    font-size: 0.93rem;
    line-height: 1.52;
    color: var(--tp-graphite);
  }

  .tp-space-crumb-callout p {
    margin: 0.35rem 0 0.65rem;
  }

  .tp-space-crumb-callout .tp-code-block {
    margin: 0 0 0.7rem;
    font-size: 0.8rem;
  }

  /* Scene buttons in three short rows, each with its name in front */
  .tp-space-stage-bar:has(.tp-space-scene-row) {
    flex-direction: column;
    align-items: stretch;
    gap: 0;
  }

  .tp-space-scene-row {
    align-items: baseline;
    border-bottom: 1px solid var(--tp-rule);
  }

  .tp-space-row-name {
    flex: 0 0 6.2rem;
    font-family: var(--tp-font-ui);
    font-size: 0.88rem;
    color: var(--tp-slate);
  }

  .tp-space-svg-name { fill: var(--tp-ink); font: 600 16px var(--tp-font-ui); }
  .tp-space-svg-note { fill: var(--tp-graphite); font: 400 14px var(--tp-font-ui); }
  @media (max-width: 640px) {
    .tp-space-svg-name { font-size: 25px; }
    .tp-space-svg-note { font-size: 22px; }
  }

  .tp-space-svg-part { fill: none; stroke: var(--tp-slate); stroke-width: 1.5; }

  /* S.03: a magazine page with no side rail. One large title, one large picture, one column of text. */
  .tp-starflight {
    display: block;
    min-width: 0;
  }

  .tp-starflight-head {
    max-width: 62rem;
    margin: clamp(1.5rem, 4vw, 3.5rem) 0 clamp(1.5rem, 3vw, 2.5rem);
  }

  .tp-body main .tp-starflight-head .tp-h1 {
    margin: 0 0 1.2rem;
    font: 500 clamp(2.5rem, 7vw, 5.4rem)/1.02 var(--tp-font-ui);
    letter-spacing: -0.035em;
    text-wrap: balance;
  }

  .tp-starflight-head .tp-standfirst {
    max-width: 44rem;
    margin: 0;
  }

  .tp-starflight-kinds {
    max-width: 44rem;
    margin: 1rem 0 0;
    font: 400 0.95rem/1.55 var(--tp-font-ui);
    color: var(--tp-slate);
  }

  .tp-starflight .tp-proof-spine {
    display: block;
    max-width: 44rem;
    margin: 0 auto;
  }

  .tp-starflight figure {
    margin: 0 0 clamp(2.5rem, 5vw, 4.5rem);
  }

  .tp-starflight-picture,
  .tp-starflight-picture img {
    display: block;
    width: 100%;
    height: auto;
  }

  .tp-starflight figcaption {
    max-width: 44rem;
    margin-top: 0.75rem;
    font: 400 0.9rem/1.5 var(--tp-font-ui);
    color: var(--tp-slate);
  }

  .tp-body .tp-starflight .tp-prose {
    max-width: 44rem;
    margin-inline: auto;
  }

  .tp-starflight .tp-prose > h2 {
    margin-top: clamp(3rem, 6vw, 5rem);
    padding-top: 1.2rem;
    border-top: 1px solid var(--tp-rule-strong);
  }

  .tp-body .tp-starflight .tp-distill-figure {
    padding: 0;
    border: 0;
    border-radius: 0;
    background: none;
  }

  .tp-space-where-svg {
    display: block;
    width: 100%;
    max-width: 38rem;
    height: auto;
  }

  .tp-space-where-svg :is(.tp-space-svg-note, .tp-space-svg-name) {
    font-size: 18px;
  }

  .tp-space-eq {
    margin: 1.6rem 0;
    padding: 0.9rem 0;
    border-block: 1px solid var(--tp-rule);
    font: 400 clamp(1.05rem, 2.4vw, 1.3rem)/1.7 var(--tp-font-editorial, Georgia, serif);
    color: var(--tp-ink);
    overflow-wrap: anywhere;
  }

  .tp-space-rockets caption {
    padding-bottom: 0.6rem;
    text-align: start;
    font: 500 0.95rem/1.4 var(--tp-font-ui);
    color: var(--tp-ink);
  }

  .tp-space-rockets td {
    font-variant-numeric: tabular-nums;
  }

  .tp-body main .tp-starflight .tp-playground .tp-h2 {
    font-family: var(--tp-font-ui);
    font-weight: 500;
    letter-spacing: -0.02em;
  }

  .tp-starflight .tp-playground {
    margin-block: clamp(2.5rem, 5vw, 4.5rem);
  }

  /* Two skies side by side; on a phone, one above the other */
  .tp-space-pg-sky:not([data-space-view="3d"]) {
    aspect-ratio: auto;
  }

  @media (max-width: 720px) {
    .tp-space-pg-sky:not([data-space-view="3d"]) {
      aspect-ratio: 380 / 720;
    }
  }

  @media (min-width: 720.02px) {
    .tp-space-pg-sky:not([data-space-view="3d"]) {
      aspect-ratio: 760 / 380;
    }
  }

  .tp-starflight-next {
    margin-top: 2.5rem;
    border-top: 1px solid var(--tp-rule-strong);
  }

  .tp-starflight-next p {
    margin: 0;
    padding: 1rem 0;
    border-bottom: 1px solid var(--tp-rule);
  }

  .tp-starflight-next a {
    display: block;
    font: 500 1.25rem/1.3 var(--tp-font-ui);
  }

  /* The record of what held and what failed: three bands, thin rules, no colors that judge */
  .tp-record {
    margin: 0 0 clamp(2.5rem, 5vw, 4rem);
    scroll-margin-top: 5rem;
  }

  .tp-body main .tp-record-title {
    margin: 0 0 0.8rem;
    font: 500 clamp(1.9rem, 4vw, 3.2rem)/1.06 var(--tp-font-ui);
    letter-spacing: -0.03em;
    text-wrap: balance;
  }

  .tp-record-dek {
    max-width: 44rem;
    margin: 0 0 1rem;
    line-height: 1.6;
    color: var(--tp-graphite);
  }

  .tp-record-filter {
    display: flex;
    flex-wrap: wrap;
    gap: 0 1.15rem;
    margin-bottom: 0.6rem;
  }

  .tp-record-filter[hidden],
  .tp-record-band[hidden] {
    display: none;
  }

  .tp-record-band {
    display: grid;
    grid-template-columns: minmax(0, 11rem) minmax(0, 1fr);
    gap: 0 2rem;
    padding: 1.4rem 0;
    border-top: 1px solid var(--tp-rule-strong);
  }

  .tp-body main .tp-record-band h3 {
    margin: 0;
    font: 500 1.25rem/1.3 var(--tp-font-ui);
  }

  .tp-record-list {
    max-width: 52rem;
    margin: 0;
    padding: 0;
    list-style: none;
  }

  .tp-record-list li {
    padding: 0 0 0.9rem;
    margin: 0 0 0.9rem;
    border-bottom: 1px solid var(--tp-rule);
    line-height: 1.58;
  }

  .tp-record-list li:last-child {
    margin: 0;
    padding: 0;
    border: 0;
  }

  .tp-record-kind {
    display: block;
    font: 400 0.88rem/1.5 var(--tp-font-ui);
    color: var(--tp-slate);
  }

  .tp-record .tp-cite-link {
    font-size: 0.88rem;
    overflow-wrap: anywhere;
  }

  .tp-record-table {
    width: 100%;
    border-collapse: collapse;
    line-height: 1.5;
  }

  .tp-body main .tp-record-table :is(th, td) {
    padding: 0 1.2rem 0.9rem 0;
    border: 0;
    background: none;
    text-align: start;
    vertical-align: top;
  }

  .tp-body main .tp-record-table tbody :is(th, td) {
    padding-top: 0.9rem;
    border-top: 1px solid var(--tp-rule);
    font-weight: 400;
    color: var(--tp-ink);
  }

  .tp-body main .tp-record-table thead th {
    font: 400 0.88rem/1.5 var(--tp-font-ui);
    color: var(--tp-slate);
  }

  .tp-record-label {
    display: none;
  }

  .tp-record-note {
    max-width: 52rem;
    margin: 0.8rem 0 0;
    font-size: 0.95rem;
    line-height: 1.58;
    color: var(--tp-graphite);
  }

  @media (max-width: 720px) {
    .tp-record-band {
      grid-template-columns: minmax(0, 1fr);
      gap: 0.9rem;
    }

    .tp-record-table thead {
      position: absolute;
      width: 1px;
      height: 1px;
      overflow: hidden;
      clip-path: inset(50%);
    }

    .tp-record-table :is(tbody, tr, th, td) {
      display: block;
    }

    .tp-body main .tp-record-table tbody td {
      padding-top: 0;
      border-top: 0;
    }

    .tp-body main .tp-record-table tbody th {
      font-weight: 600;
    }

    .tp-record-label {
      display: block;
      font: 400 0.84rem/1.5 var(--tp-font-ui);
      color: var(--tp-slate);
    }

    .tp-space-row-name {
      flex-basis: 100%;
      padding-top: 0.5rem;
    }
  }

  .tp-space-svg-bg { fill: var(--tp-stone); }
  .tp-space-svg-panel { fill: var(--tp-vellum); stroke: var(--tp-rule-strong); stroke-width: 1.2; }
  .tp-space-svg-axis { stroke: var(--tp-rule-strong); stroke-width: 1.1; }
  .tp-space-svg-curve { fill: none; stroke: var(--tp-prussian); stroke-width: 2.3; }
  .tp-space-svg-limit { stroke: var(--tp-minium); stroke-width: 1.4; stroke-dasharray: 5 4; }
  .tp-space-svg-bar-muted { fill: var(--tp-slate); }
  .tp-space-svg-bar-mid { fill: var(--tp-verdigris); }
  .tp-space-svg-bar { fill: var(--tp-prussian); }
  .tp-space-svg-limit-bar { fill: var(--tp-minium); }
  .tp-space-svg-dot { fill: var(--tp-minium); stroke: var(--tp-vellum); stroke-width: 1.2; }
  .tp-space-svg-accent-dot { fill: var(--tp-sienna); }
  .tp-space-svg-kicker { fill: var(--tp-slate); font-family: var(--tp-font-mono); font-size: 11px; font-weight: 700; }
  .tp-space-svg-mono { fill: var(--tp-ink); font-family: var(--tp-font-mono); font-size: 11px; }
  .tp-space-svg-mono-sm { fill: var(--tp-graphite); font-family: var(--tp-font-mono); font-size: 10px; }

  .tp-space-group {
    margin: 0 0 3rem;
  }

  .tp-space-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.8rem 1.5rem;
    list-style: none;
    padding: 0;
    margin: 1rem 0 0;
  }

  .tp-space-card {
    position: relative;
    min-width: 0;
    border-top: 1px solid var(--tp-rule);
    padding-top: 0.75rem;
  }

  .tp-space-card-img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 9;
    object-fit: cover;
    margin-bottom: 0.65rem;
  }

  .tp-space-card-head {
    margin: 0.25rem 0 0.4rem;
    font-family: var(--tp-font-ui);
    font-size: 1.12rem;
    line-height: 1.24;
  }

  .tp-body a.tp-space-card-title {
    color: var(--tp-ink);
    text-decoration: none;
  }

  .tp-space-card-title::after {
    content: "";
    position: absolute;
    inset: 0;
  }

  .tp-body a.tp-space-card-title:hover {
    text-decoration: underline;
    text-underline-offset: 0.16em;
  }

  .tp-space-epistemic-banner {
    border-left: 3px solid var(--tp-minium);
    background-color: var(--tp-vellum);
    padding: 0.9rem 1.1rem;
    margin: 1.2rem 0 1.4rem;
    font-family: var(--tp-font-ui);
    font-size: 0.93rem;
    line-height: 1.54;
    color: var(--tp-graphite);
  }

  .tp-space-back-nav {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    gap: 1rem;
    border-top: 1px solid var(--tp-rule-strong);
    padding-top: 1.1rem;
    margin-top: 2rem;
  }

  .tp-pg-svg-host {
    width: 100%;
    min-width: 0;
  }

  .tp-page-space .tp-code-block {
    overflow-x: auto;
    padding: 0.85rem 1rem;
    border: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-vellum);
    font-family: var(--tp-font-mono);
    font-size: 0.86rem;
    line-height: 1.5;
  }

  .tp-page-space .tp-sources-list {
    padding-left: 1.2rem;
    line-height: 1.62;
  }

  @media (max-width: 960px) {
    .tp-space-flagship,
    .tp-space-film,
    .tp-space-sim {
      grid-template-columns: minmax(0, 1fr);
    }
    .tp-space-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }

  @media (max-width: 640px) {
    .tp-space-grid,
    .tp-space-sim-crumbs {
      grid-template-columns: minmax(0, 1fr);
    }
    .tp-space-pill {
      white-space: normal;
    }
    .tp-space-stage-caption {
      min-height: 0;
    }
  }
}

@keyframes tp-read {
  from { transform: scaleX(0); }
  to { transform: scaleX(1); }
}
""".replace("LIGHT {", LIGHT + " {").replace("PASSAGES", ", ".join(PASSAGES)).replace("PLAIN)", ", ".join(PLAIN) + ")")
