#!/usr/bin/env python3
"""Magazine CSS bundle and update_informatico_css() generator for Informatico.ai."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
from .build_shadow import BUILD_SHADOW_CSS  # noqa: E402

REVAMP_CSS = r"""
/* Informatico.ai navigation & declutter revamp (2026-11): one slim header, Contents dialog, pager, quiet metadata. */
@layer revamp {
  .tp-masthead.tp-masthead-slim {
    padding: 0;
    margin: 0;
    border-bottom: 1px solid var(--tp-rule-strong);
    backdrop-filter: saturate(1.2) blur(6px);
  }

  .tp-masthead-slim .tp-masthead-inner {
    flex-wrap: nowrap;
    height: 3.5rem;
    min-height: 0;
    padding-block: 0;
    gap: 1.25rem;
  }

  .tp-masthead-slim .tp-se-logo {
    width: 2rem;
    height: 2rem;
  }

  .tp-masthead-slim .tp-brand-title {
    font-size: 1rem;
    letter-spacing: 0.04em;
  }

  .tp-masthead-slim .tp-nav {
    flex: 1 1 auto;
    flex-wrap: nowrap;
    justify-content: center;
    gap: 0.25rem;
    overflow: visible;
    width: auto;
  }

  .tp-masthead-slim .tp-nav-link {
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.92rem;
    letter-spacing: 0;
    text-transform: none;
    padding: 0.5rem 0.75rem;
    border: 0;
    border-radius: 999px;
    background: none;
    color: var(--tp-graphite);
    min-height: 2.5rem;
    white-space: nowrap;
    display: inline-flex;
    align-items: center;
  }

  .tp-masthead-slim .tp-nav-link:hover {
    color: var(--tp-ink);
    background-color: var(--tp-stone-deep);
  }

  .tp-masthead-slim .tp-nav-link[aria-current="page"] {
    color: var(--tp-ink);
    background-color: var(--tp-stone-deep);
    font-weight: 600;
  }

  .tp-masthead-tools {
    display: flex;
    align-items: center;
    gap: 0.4rem;
    flex-shrink: 0;
  }

  .tp-tool-btn {
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.88rem;
    min-height: 2.5rem;
    min-width: 2.75rem;
    padding: 0.4rem 0.8rem;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    gap: 0.45rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 999px;
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
    cursor: pointer;
  }

  .tp-tool-btn:hover {
    border-color: var(--tp-ink);
  }

  .tp-contents-btn {
    background-color: var(--tp-ink);
    color: var(--tp-vellum);
    border-color: var(--tp-ink);
  }

  .tp-contents-btn:hover {
    opacity: 0.9;
  }

  .tp-contents-icon {
    width: 0.95rem;
    height: 0.7rem;
    border-block: 2px solid currentColor;
    position: relative;
  }

  .tp-contents-icon::after {
    content: "";
    position: absolute;
    left: 0;
    right: 0;
    top: 50%;
    border-top: 2px solid currentColor;
    transform: translateY(-50%);
  }

  @media (max-width: 1279px) {
    .tp-masthead-slim .tp-nav {
      display: none;
    }

    .tp-masthead-slim .tp-masthead-inner {
      justify-content: space-between;
    }
  }

  @media (max-width: 420px) {
    .tp-contents-btn [data-en] {
      position: absolute;
      width: 1px;
      height: 1px;
      overflow: hidden;
      clip-path: inset(50%);
      white-space: nowrap;
    }

    .tp-masthead-tools {
      gap: 0.25rem;
    }

    .tp-tool-btn {
      min-width: 2.25rem;
      padding: 0.35rem 0.55rem;
      font-size: 0.8rem;
    }

    .tp-masthead-slim .tp-brand-title {
      font-size: 0.92rem;
    }
  }

  /* Contents dialog */
  .tp-contents {
    width: min(1180px, calc(100vw - 2rem));
    max-height: min(86vh, 920px);
    padding: 0;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 14px;
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
    box-shadow: 0 24px 64px color-mix(in srgb, var(--tp-ink) 28%, transparent);
    /* The list is long: it scrolls inside the dialog, and reaching either end never scrolls the page behind. */
    overflow-x: hidden;
    overflow-y: auto;
    overscroll-behavior: contain;
  }

  .tp-contents::backdrop {
    background-color: color-mix(in srgb, var(--tp-ink) 55%, transparent);
  }

  /* While Contents is open the page behind it stays where it is (folio-router.mjs sets and clears the classes).
     Where the page had a scrollbar that takes up width, its gutter is kept, so the page does not shift sideways. */
  html.tp-contents-open {
    overflow: hidden;
  }

  html.tp-contents-open.tp-contents-gutter {
    scrollbar-gutter: stable;
  }

  html.tp-contents-open body {
    overflow: hidden;
  }

  @media (prefers-reduced-motion: no-preference) {
    .tp-contents[open] {
      animation: tp-contents-in 160ms ease-out;
    }

    .tp-contents[open]::backdrop {
      animation: tp-contents-fade 160ms ease-out;
    }
  }

  @keyframes tp-contents-in {
    from {
      opacity: 0;
      transform: translateY(0.5rem);
    }
  }

  @keyframes tp-contents-fade {
    from {
      opacity: 0;
    }
  }

  .tp-contents-inner {
    padding: 1.25rem clamp(1rem, 2.5vw, 2rem) 1.75rem;
  }

  .tp-contents-head {
    display: flex;
    align-items: center;
    gap: 0.75rem;
    position: sticky;
    top: 0;
    padding-block: 0.25rem 1rem;
    background-color: var(--tp-vellum);
    z-index: 1;
  }

  .tp-contents-head h2 {
    margin: 0;
    font-family: var(--font-display, Georgia, serif);
    font-size: 1.5rem;
  }

  /* The heading only receives the opening focus, so a phone keyboard stays down; it is not a control. */
  .tp-contents-head h2:focus {
    outline: none;
  }

  /* Every section, shown in the dialog wherever the masthead hides them (1279px and below). */
  .tp-contents-sections {
    display: none;
  }

  @media (max-width: 1279px) {
    .tp-contents-sections:not([hidden]) {
      display: block;
      margin-bottom: 1.25rem;
      padding-bottom: 1.1rem;
      border-bottom: 1px solid var(--tp-rule-strong);
    }

    .tp-contents-sections h3 {
      margin: 0 0 0.6rem;
      font-family: var(--tp-font-ui, system-ui, sans-serif);
      font-size: 0.78rem;
      font-weight: 600;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--tp-graphite);
    }

    .tp-contents-sections ul {
      list-style: none;
      margin: 0;
      padding: 0;
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 0.5rem;
    }

    .tp-contents-sections a {
      display: flex;
      align-items: center;
      min-height: 2.75rem;
      padding: 0.5rem 0.85rem;
      border: 1px solid var(--tp-rule-strong);
      border-radius: 10px;
      background-color: var(--tp-stone);
      color: var(--tp-ink);
      font-family: var(--tp-font-ui, system-ui, sans-serif);
      font-size: 0.95rem;
      line-height: 1.2;
      text-decoration: none;
      overflow-wrap: anywhere;
    }

    .tp-contents-sections a:hover,
    .tp-contents-sections a:focus-visible {
      border-color: var(--tp-ink);
    }

    .tp-contents-sections a[aria-current="page"] {
      background-color: var(--tp-ink);
      border-color: var(--tp-ink);
      color: var(--tp-vellum);
      font-weight: 600;
    }
  }

  .tp-contents-search {
    flex: 1 1 auto;
    min-height: 2.6rem;
    padding: 0.5rem 0.9rem;
    font: inherit;
    font-size: 1rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 999px;
    background-color: var(--tp-stone);
    color: var(--tp-ink);
  }

  .tp-contents-controls {
    display: grid;
    gap: 0.65rem;
    margin: 0 0 1rem;
    padding: 0 0 0.9rem;
    border-bottom: 1px solid var(--tp-rule);
  }

  .tp-contents-lenses {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
  }

  .tp-contents-lens-btn {
    min-height: 2.25rem;
    padding: 0.35rem 0.8rem;
    font: inherit;
    font-size: 0.85rem;
    font-weight: 500;
    color: var(--tp-ink);
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule-strong);
    border-radius: 999px;
    cursor: pointer;
  }

  .tp-contents-lens-btn:hover,
  .tp-contents-lens-btn:focus-visible {
    border-color: var(--tp-ink);
  }

  .tp-contents-lens-btn[aria-pressed="true"] {
    background-color: var(--tp-ink);
    border-color: var(--tp-ink);
    color: var(--tp-vellum);
    font-weight: 600;
  }

  .tp-contents-continue:not([hidden]) {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem 0.75rem;
    padding: 0.55rem 0.8rem;
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule);
    border-radius: 10px;
    font-size: 0.88rem;
  }

  .tp-contents-continue-label {
    color: var(--tp-slate);
    font-weight: 600;
  }

  .tp-contents-continue-link {
    color: var(--tp-prussian);
    font-weight: 600;
    text-decoration: underline;
    text-underline-offset: 2px;
  }

  .tp-contents-clear-btn {
    margin-left: auto;
    padding: 0.25rem 0.6rem;
    font: inherit;
    font-size: 0.78rem;
    color: var(--tp-slate);
    background: transparent;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 6px;
    cursor: pointer;
  }

  .tp-contents-clear-btn:hover,
  .tp-contents-clear-btn:focus-visible {
    color: var(--tp-ink);
    border-color: var(--tp-ink);
  }

  .tp-contents-status {
    margin: 0;
    font-size: 0.82rem;
    color: var(--tp-slate);
  }

  #tp-contents li[data-read="true"] > a {
    color: var(--tp-slate);
  }

  #tp-contents li[data-read="true"] .tp-contents-id::after {
    content: " ✓";
    color: var(--tp-verdigris);
    font-weight: 700;
  }

  .tp-contents-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 1.5rem;
  }

  .tp-contents-col h3 {
    margin: 0 0 0.6rem;
    font-size: 1rem;
  }

  .tp-contents-col h3 a {
    color: var(--tp-ink);
    text-decoration: none;
    border-bottom: 2px solid var(--tp-minium);
  }

  .tp-contents-col ol {
    list-style: none;
    margin: 0;
    padding: 0;
    display: grid;
    gap: 0.1rem;
  }

  .tp-contents-col li a {
    display: grid;
    grid-template-columns: 3.1rem minmax(0, 1fr);
    gap: 0.4rem;
    padding: 0.45rem 0.4rem;
    border-radius: 8px;
    color: var(--tp-ink);
    text-decoration: none;
    font-size: 0.92rem;
    line-height: 1.3;
  }

  .tp-contents-col li a:hover,
  .tp-contents-col li a:focus-visible {
    background-color: var(--tp-stone-deep);
  }

  .tp-contents-col li a[aria-current="page"] {
    background-color: var(--tp-stone-deep);
    font-weight: 600;
  }

  .tp-contents-id {
    font-family: var(--tp-font-mono, monospace);
    font-size: 0.78rem;
    color: var(--tp-slate);
    padding-top: 0.1rem;
  }

  .tp-contents-title {
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
    overflow: hidden;
  }

  .tp-contents-empty {
    color: var(--tp-graphite);
  }

  @media (max-width: 980px) {
    .tp-contents-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }

  @media (max-width: 600px) {
    .tp-contents {
      width: 100vw;
      max-width: 100vw;
      height: 100dvh;
      max-height: 100dvh;
      margin: 0;
      border-radius: 0;
    }

    .tp-contents-grid {
      grid-template-columns: 1fr;
    }

    .tp-contents-head {
      flex-wrap: wrap;
    }

    .tp-contents-search {
      order: 3;
      flex-basis: 100%;
    }

    .tp-contents-close {
      margin-left: auto;
    }
  }

  /* Breadcrumb: one quiet line */
  .tp-breadcrumb-bar {
    position: static;
    background: none;
    border: 0;
    padding: 1rem 0 0;
  }

  .tp-breadcrumb-list {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
    list-style: none;
    margin: 0;
    padding: 0;
    font-size: 0.86rem;
    color: var(--tp-slate);
  }

  .tp-breadcrumb-list .tp-crumb-item + .tp-crumb-item::before {
    content: "›";
    margin-right: 0.35rem;
    color: var(--tp-slate);
  }

  .tp-breadcrumb-list .tp-crumb-link {
    color: var(--tp-graphite);
    text-decoration: none;
  }

  .tp-breadcrumb-list .tp-crumb-link:hover {
    text-decoration: underline;
  }

  /* Calmer type: kickers are small but not shouted */
  .tp-body .tp-kicker {
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.82rem;
    letter-spacing: 0.04em;
    text-transform: uppercase;
  }

  /* Cover hero */
  .tp-cover-hero {
    display: grid;
    grid-template-columns: minmax(0, 1.18fr) minmax(0, 0.82fr);
    gap: 1.15rem clamp(1.25rem, 2.8vw, 2.5rem);
    align-items: center;
    padding: clamp(0.95rem, 1.8vw, 1.35rem) 0 clamp(0.95rem, 1.8vw, 1.25rem);
    border-bottom: 1px solid var(--tp-rule-strong);
  }

  .tp-cover-hero .tp-h1 {
    font-size: clamp(1.72rem, 2.55vw, 2.45rem);
    line-height: 1.1;
    margin: 0.2rem 0 0.45rem;
    max-width: 24ch;
  }

  .tp-cover-hero .tp-standfirst {
    font-size: clamp(0.94rem, 1.1vw, 1.05rem);
    line-height: 1.44;
    margin: 0;
    max-width: 56ch;
  }

  /* .tp-cover-figure is the hero's still picture on / and /about/ while a film has no YouTube id (the dormant
     fallback in render_hub_index and render_about_page); tests/test_films.py renders both that way. */
  .tp-cover-figure {
    margin: 0;
  }

  .tp-cover-figure img {
    display: block;
    width: 100%;
    max-height: 205px;
    height: auto;
    aspect-ratio: 16 / 9;
    object-fit: cover;
    border-radius: 10px;
    background-color: var(--tp-stone-deep);
  }

  .tp-cover-figure figcaption {
    margin-top: 0.35rem;
    font-size: 0.76rem;
    line-height: 1.32;
    color: var(--tp-slate);
  }

  .tp-cover-ctas {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-top: 0.85rem;
  }

  .tp-cta {
    display: inline-flex;
    align-items: center;
    min-height: 2.45rem;
    padding: 0.42rem 0.95rem;
    border-radius: 999px;
    border: 1px solid var(--tp-ink);
    background-color: transparent;
    color: var(--tp-ink);
    font: inherit;
    font-size: 0.88rem;
    font-weight: 600;
    text-decoration: none;
    cursor: pointer;
  }

  .tp-cta-primary {
    background-color: var(--tp-ink);
    color: var(--tp-vellum);
  }

  .tp-cta-bounty {
    border-color: var(--tp-prussian);
    background-color: var(--tp-prussian-soft);
    color: var(--tp-prussian);
  }

  .tp-cta-bounty:hover {
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
  }

  .tp-toolchain-boundary-banner {
    margin: 1rem 0 1.35rem;
    padding: 0.85rem 1.1rem;
    border: 1.5px solid var(--tp-minium);
    border-left-width: 5px;
    border-radius: 8px;
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    font-size: 0.88rem;
    line-height: 1.5;
  }

  .tp-toolchain-boundary-banner strong {
    font-family: var(--font-mono, monospace);
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: var(--tp-minium);
    display: block;
    margin-bottom: 0.25rem;
  }

  .tp-glb-viewer {
    margin: 1.25rem 0;
    padding: 1rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 10px;
    background-color: var(--tp-stone);
  }

  .tp-glb-toolbar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.6rem;
    margin-bottom: 0.65rem;
  }

  .tp-glb-status {
    font-family: var(--font-mono, monospace);
    font-size: 0.76rem;
    font-weight: 600;
    color: var(--tp-prussian);
  }

  .tp-glb-canvas {
    width: 100%;
    height: 320px;
    display: block;
    border-radius: 8px;
    border: 1px solid var(--tp-rule);
    background-color: var(--tp-vellum);
    cursor: grab;
    touch-action: none;
  }

  .tp-glb-canvas:active {
    cursor: grabbing;
  }

  .tp-toolchain-files-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 0.75rem;
    margin: 1rem 0;
  }

  .tp-toolchain-file-card {
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
    padding: 0.75rem 0.9rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 8px;
    background-color: var(--tp-vellum);
    text-decoration: none;
    color: var(--tp-ink);
    transition: border-color 0.15s ease;
  }

  .tp-toolchain-file-card:hover {
    border-color: var(--tp-prussian);
  }

  .tp-toolchain-file-fmt {
    font-family: var(--font-mono, monospace);
    font-size: 0.7rem;
    font-weight: 700;
    color: var(--tp-verdigris);
  }

  .tp-toolchain-file-name {
    font-family: var(--font-mono, monospace);
    font-size: 0.85rem;
    font-weight: 700;
    color: var(--tp-prussian);
  }

  .tp-toolchain-file-meta {
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    color: var(--tp-graphite);
    overflow-wrap: anywhere;
  }

  .tp-small-studio-box {
    margin: 1.15rem 0;
    padding: 1rem 1.2rem;
    border: 1px solid var(--tp-verdigris);
    border-left-width: 4px;
    border-radius: 8px;
    background-color: var(--tp-vellum);
  }

  .tp-small-studio-kicker {
    font-family: var(--font-mono, monospace);
    font-size: 0.73rem;
    font-weight: 700;
    color: var(--tp-verdigris);
    text-transform: uppercase;
    letter-spacing: 0.04em;
    display: block;
    margin-bottom: 0.3rem;
  }

  @media (max-width: 860px) {
    .tp-cover-hero {
      grid-template-columns: 1fr;
      gap: 0.85rem;
      padding: 0.85rem 0 1rem;
    }

    .tp-cover-copy {
      order: 1;
    }

    .tp-cover-figure {
      order: 3;
    }

    .tp-cover-figure img {
      max-height: 175px;
    }

  }

  /* Cards: image, title, deck (never cut), then time and code */
  .tp-body .tp-rack-card {
    padding: 0;
    gap: 0;
    border-radius: 12px;
    overflow: hidden;
    justify-content: flex-start;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule);
  }

  .tp-body .tp-rack-card:hover {
    border-color: var(--tp-ink);
  }

  .tp-body .tp-rack-thumb-wrap {
    display: block;
    width: 100%;
    aspect-ratio: 16 / 9;
    background-color: var(--tp-stone-deep);
    overflow: hidden;
  }

  .tp-body .tp-rack-thumb {
    display: block;
    width: 100%;
    height: 100%;
    object-fit: cover;
  }

  .tp-body .tp-rack-top {
    display: flex;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 0.2rem 0.5rem;
    width: 100%;
    box-sizing: border-box;
    padding: 0.8rem 0.95rem 0;
    font-size: 0.8rem;
    color: var(--tp-slate);
  }

  .tp-body .tp-rack-id {
    font-family: var(--tp-font-mono, monospace);
    color: var(--tp-minium);
  }

  .tp-body .tp-rack-badge {
    border: 0;
    padding: 0;
    background: none;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.8rem;
    text-transform: none;
    letter-spacing: 0;
  }

  .tp-body .tp-rack-title {
    padding: 0.35rem 0.95rem 0;
    font-family: var(--font-display, Georgia, serif);
    font-size: 1.06rem;
    line-height: 1.25;
  }

  .tp-rack-dek {
    padding: 0;
    margin: 0.4rem 0.95rem 1rem;
    font-size: 0.88rem;
    line-height: 1.4;
    color: var(--tp-graphite);
  }

  /* Pillar hub */
  .tp-pillar-hero {
    padding: clamp(1.25rem, 4vw, 3rem) 0 clamp(1.5rem, 3vw, 2.25rem);
  }

  .tp-pillar-hero .tp-standfirst {
    max-width: 62ch;
    font-size: clamp(1.06rem, 1.4vw, 1.25rem);
  }

  .tp-page-hub .tp-issue-rack {
    border: 0;
    padding: 0 0 2rem;
    background: none;
  }

  .tp-page-hub .tp-rack-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
    gap: 1.1rem;
  }

  /* Folio: hero, lead image, one act bar */
  .tp-page-folio .tp-hero {
    padding-top: clamp(1rem, 3vw, 2rem);
    border-bottom: 0;
  }

  .tp-page-folio .tp-why-matters-lead {
    max-width: 68ch;
  }

  .tp-editorial-figure[data-lead-figure] {
    margin: 1.5rem 0 0;
  }

  .tp-editorial-figure[data-lead-figure] .tp-editorial-img {
    width: 100%;
    height: auto;
    border-radius: 12px;
    background-color: var(--tp-stone-deep);
  }

  .tp-body .tp-act-jump-bar {
    position: sticky;
    top: calc(3.5rem + 1px);
    z-index: 30;
    flex-wrap: nowrap;
    overflow-x: auto;
    scrollbar-width: none;
    margin: 1.25rem 0 0;
    padding: 0.5rem 0;
    border-top: 1px solid var(--tp-rule);
    border-bottom: 1px solid var(--tp-rule);
    background-color: var(--tp-stone);
  }

  .tp-body .tp-act-jump-bar::-webkit-scrollbar {
    display: none;
  }

  .tp-body .tp-act-pill {
    flex-shrink: 0;
    min-height: 2.25rem;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.86rem;
    letter-spacing: 0;
    text-transform: none;
    border-radius: 999px;
  }

  .tp-page-folio [id^="act"] {
    scroll-margin-top: 0.5rem;
  }

  .tp-chronology th[scope="row"],
  .tp-chronology thead th:first-child {
    min-width: 4.5rem;
    white-space: nowrap;
  }

  .tp-sources-list .tp-scite-badge-link {
    display: none;
  }

  @media (max-width: 860px) {
    .tp-body .tp-act-jump-bar::after {
      content: "";
      position: sticky;
      right: 0;
      flex: 0 0 2.5rem;
      margin-left: -2.5rem;
      align-self: stretch;
      pointer-events: none;
      background: linear-gradient(to right, transparent, var(--tp-stone) 85%);
    }
  }

  .tp-body tp-article-audio .tp-audio-chapters {
    display: none;
  }

  html:not([lang="es-MX"]) .tp-es-dossier {
    display: none;
  }

  /* Builders' disclosure at the end */
  .tp-method-disclosure {
    margin: 2rem 0 0;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 12px;
    background-color: var(--tp-vellum);
  }

  .tp-method-summary {
    cursor: pointer;
    padding: 1rem 1.25rem;
    font-weight: 600;
    min-height: 2.75rem;
  }

  .tp-method-body {
    padding: 0 1.25rem 1.25rem;
    display: grid;
    gap: 1.25rem;
  }

  /* Pager */
  .tp-pager {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1rem;
    margin: 2.5rem 0 0.75rem;
  }

  .tp-pager-link {
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
    padding: 1.1rem 1.25rem;
    min-height: 5.5rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 12px;
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
    text-decoration: none;
  }

  .tp-pager-link:hover {
    border-color: var(--tp-ink);
  }

  .tp-pager-next {
    text-align: right;
  }

  .tp-pager-empty {
    visibility: hidden;
  }

  .tp-pager-dir {
    font-size: 0.82rem;
    color: var(--tp-slate);
  }

  .tp-pager-link strong {
    font-family: var(--font-display, Georgia, serif);
    font-size: 1.08rem;
    line-height: 1.3;
  }

  .tp-pager-all {
    margin: 0 0 2rem;
  }

  .tp-pager-all a {
    color: var(--tp-ink);
    font-weight: 600;
  }

  @media (max-width: 640px) {
    .tp-pager {
      grid-template-columns: 1fr;
    }

    .tp-pager-next {
      text-align: left;
    }

    .tp-pager-empty {
      display: none;
    }
  }

  /* One footer */
  .tp-site-footer {
    display: grid;
    gap: 0.5rem;
    padding: 2rem 0 1rem;
    margin-top: 1rem;
    border-top: 1px solid var(--tp-rule-strong);
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.9rem;
    color: var(--tp-graphite);
  }

  .tp-site-footer p {
    margin: 0;
  }

  .tp-site-footer a {
    color: var(--tp-ink);
  }

  /* ---- Layer 5 Art of the Possible SVG Generative Overlays ---- */
  .tp-svg-art-possible-layer {
    pointer-events: none;
  }
  .tp-svg-precision-loupe,
  .tp-svg-phase-attractor-group,
  .tp-svg-quantum-wef-bridge {
    opacity: 0;
    visibility: hidden;
    transition: opacity 0.22s ease, visibility 0.22s ease;
  }
  .tp-plate.is-svg-loupe-active .tp-svg-precision-loupe,
  .tp-plate.is-svg-attractor-active .tp-svg-phase-attractor-group,
  .tp-plate.is-svg-quantum-wef-active .tp-svg-quantum-wef-bridge {
    opacity: 1;
    visibility: visible;
  }
  .tp-svg-proof-dag-edge {
    stroke-dasharray: 6 4;
  }
  .tp-plate.is-svg-knockout-active .tp-svg-art-possible-layer {
    opacity: 1;
  }
  @media (prefers-reduced-motion: no-preference) {
    .tp-svg-proof-dag-edge,
    .tp-svg-phase-attractor {
      animation: tpSvgDashFlow 12s linear infinite;
    }
  }

  /* ---- Open-Bounty & Prize Crucible Special Feature + Standalone Bounty Folios ---- */
  .tp-bounty-crucible {
    margin: 2.75rem 0;
    padding: 1.75rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 10px;
    background-color: var(--tp-vellum);
    scroll-margin-top: 5rem;
    box-sizing: border-box;
    max-width: 100%;
    overflow: hidden;
  }
  .tp-bounty-header {
    max-width: 78ch;
    margin-bottom: 1.25rem;
  }
  .tp-bounty-svg-wrap {
    margin: 1rem 0 1.25rem;
    overflow-x: auto;
    max-width: 100%;
  }
  .tp-bounty-crucible-svg {
    width: 100%;
    height: auto;
    display: block;
  }
  .tp-bounty-filter-bar {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin: 0 0 1.25rem;
    padding: 0.65rem 0.85rem;
    border: 1px solid var(--tp-rule);
    border-radius: 8px;
    background-color: var(--tp-stone);
  }
  .tp-bounty-filter-btn {
    appearance: none;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 999px;
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
    font-family: var(--font-mono, monospace);
    font-size: 0.75rem;
    font-weight: 600;
    padding: 0.36rem 0.8rem;
    cursor: pointer;
    transition: background-color 0.16s ease, color 0.16s ease, border-color 0.16s ease;
  }
  .tp-bounty-filter-btn:hover {
    border-color: var(--tp-prussian);
  }
  .tp-bounty-filter-btn[aria-pressed="true"] {
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    border-color: var(--tp-prussian);
  }
  .tp-bounty-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.25rem;
    width: 100%;
  }
  @media (max-width: 1180px) {
    .tp-bounty-grid {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }
  @media (max-width: 720px) {
    .tp-bounty-grid {
      grid-template-columns: minmax(0, 1fr);
      gap: 1rem;
    }
  }
  .tp-bounty-card {
    padding: 1.2rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 10px;
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    display: flex;
    flex-direction: column;
    gap: 0.68rem;
    min-width: 0;
    max-width: 100%;
    box-sizing: border-box;
    scroll-margin-top: 5rem;
  }
  .tp-bounty-card[hidden] {
    display: none;
  }
  .tp-bounty-card-top {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 0.45rem;
    flex-wrap: wrap;
    min-width: 0;
  }
  .tp-bounty-badge {
    font-family: var(--font-mono, monospace);
    font-size: 0.7rem;
    font-weight: 700;
    padding: 0.2rem 0.52rem;
    border-radius: 4px;
    background-color: var(--tp-prussian-soft);
    color: var(--tp-prussian);
    overflow-wrap: anywhere;
  }
  .tp-bounty-pillar {
    font-family: var(--font-mono, monospace);
    font-size: 0.71rem;
    color: var(--tp-verdigris);
    font-weight: 600;
  }
  .tp-bounty-title {
    font-size: 1.05rem;
    line-height: 1.3;
    margin: 0;
    color: var(--tp-ink);
  }
  .tp-bounty-title a {
    color: inherit;
    text-decoration: none;
  }
  .tp-bounty-title a:hover {
    text-decoration: underline;
  }
  .tp-bounty-spec-strip {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.4rem;
    padding: 0.42rem 0.6rem;
    border-radius: 6px;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule);
    min-width: 0;
  }
  .tp-bounty-eq {
    font-family: var(--font-mono, monospace);
    font-size: 0.72rem;
    color: var(--tp-prussian);
    font-weight: 600;
    overflow-wrap: anywhere;
    word-break: break-word;
    min-width: 0;
  }
  .tp-bounty-pass-pill {
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    font-weight: 700;
    color: var(--tp-verdigris);
    white-space: nowrap;
  }
  .tp-bounty-body {
    font-size: 0.9rem;
    line-height: 1.54;
    margin: 0;
    flex-grow: 1;
    color: var(--tp-ink-soft);
    overflow-wrap: break-word;
  }
  .tp-bounty-card-actions {
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
    padding-top: 0.6rem;
    border-top: 1px solid var(--tp-rule);
    min-width: 0;
  }
  .tp-bounty-story-cta {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 0.5rem 0.85rem;
    border-radius: 7px;
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.84rem;
    font-weight: 600;
    text-decoration: none;
    text-align: center;
    transition: opacity 0.15s ease;
  }
  .tp-bounty-story-cta:hover {
    opacity: 0.92;
  }
  .tp-bounty-pills {
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
    min-width: 0;
  }
  .tp-bounty-folio-pill,
  .tp-bounty-ext-pill {
    display: inline-flex;
    align-items: center;
    padding: 0.22rem 0.52rem;
    border-radius: 5px;
    font-family: var(--font-mono, monospace);
    font-size: 0.71rem;
    font-weight: 600;
    text-decoration: none;
    line-height: 1.28;
    max-width: 100%;
    overflow-wrap: anywhere;
  }
  .tp-bounty-folio-pill {
    background-color: var(--tp-prussian-soft);
    color: var(--tp-prussian);
    border: 1px solid var(--tp-rule-strong);
  }
  .tp-bounty-folio-pill:hover {
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
  }
  .tp-bounty-ext-pill {
    background-color: var(--tp-vellum);
    color: var(--tp-verdigris);
    border: 1px solid var(--tp-rule);
  }
  .tp-bounty-ext-pill:hover {
    border-color: var(--tp-verdigris);
  }
  .tp-bounty-links {
    font-size: 0.8rem;
    line-height: 1.48;
    margin: 0;
    padding-top: 0.45rem;
    border-top: 1px dashed var(--tp-rule);
    overflow-wrap: anywhere;
  }
  .tp-bounty-grounding-note {
    margin-top: 1.35rem;
    padding: 1rem 1.2rem;
    border-left: 3px solid var(--tp-prussian);
    border-radius: 0 8px 8px 0;
    background-color: var(--tp-stone);
    color: var(--tp-ink-soft);
    font-size: 0.85rem;
    line-height: 1.56;
  }
  .tp-bounty-grounding-note p {
    margin: 0;
    max-width: none;
  }
  .tp-bounty-grounding-links {
    margin-top: 0.5rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.76rem;
    overflow-wrap: anywhere;
  }
  /* Contents Dialog Bounties Band */
  .tp-contents-bounties {
    margin-top: 1.25rem;
    padding-top: 1rem;
    border-top: 1px solid var(--tp-rule-strong);
  }
  .tp-contents-bounties h3 {
    margin: 0 0 0.6rem;
    font-size: 1rem;
  }
  .tp-contents-bounties h3 a {
    color: var(--tp-ink);
    text-decoration: none;
    border-bottom: 2px solid var(--tp-verdigris);
  }
  .tp-contents-bounties-list {
    list-style: none;
    margin: 0;
    padding: 0;
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 0.4rem;
  }
  .tp-contents-bounties-list li a {
    display: grid;
    grid-template-columns: 3.1rem minmax(0, 1fr);
    gap: 0.4rem;
    padding: 0.45rem 0.5rem;
    border-radius: 8px;
    border: 1px solid var(--tp-rule);
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    text-decoration: none;
    font-size: 0.88rem;
    line-height: 1.3;
  }
  .tp-contents-bounties-list li a:hover {
    border-color: var(--tp-prussian);
  }
  @media (max-width: 860px) {
    .tp-contents-bounties-list {
      grid-template-columns: 1fr;
    }
  }
  /* Dedicated Bounty Folio Truth Boundary & Proof Dossier */
  .tp-truth-boundary-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1.25rem;
    margin: 1.25rem 0 1.75rem;
  }
  @media (max-width: 780px) {
    .tp-truth-boundary-grid {
      grid-template-columns: minmax(0, 1fr);
    }
  }
  .tp-truth-card {
    padding: 1.25rem 1.35rem;
    border-radius: 10px;
    border: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-vellum);
  }
  .tp-truth-card-certified {
    border-top: 4px solid var(--tp-verdigris);
  }
  .tp-truth-card-horizon {
    border-top: 4px solid var(--tp-prussian);
  }
  .tp-truth-card h3 {
    margin-top: 0.25rem;
    font-size: 1.05rem;
  }
  .tp-truth-card ul {
    margin: 0.65rem 0 0;
    padding-left: 1.2rem;
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
    font-size: 0.9rem;
    line-height: 1.5;
  }
  .tp-bounty-proof-dossier {
    margin: 1.5rem 0;
    padding: 1.35rem;
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-verdigris);
    border-radius: 0 10px 10px 0;
    background-color: var(--tp-vellum);
  }
  @media (max-width: 640px) {
    .tp-bounty-crucible {
      padding: 1rem 0.85rem;
      margin: 2rem 0;
    }
    .tp-bounty-card {
      padding: 1rem;
    }
    input[type="range"] {
      min-height: 32px;
    }
  }
  @media (prefers-reduced-motion: no-preference) {
    .tp-bounty-ribbon {
      animation: tpSvgDashFlow 14s linear infinite;
    }
    .tp-bounty-ribbon-alt {
      animation: tpSvgDashFlow 18s linear infinite reverse;
    }
  }

  /* ---- Feature 1 & 2: Symbolic Physics Discovery Lab & Open-Source Stack Radar ---- */
  .tp-symbolic-physics-lab,
  .tp-oss-physics-radar {
    margin: 3.5rem 0;
    padding: 2rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 10px;
    background-color: var(--tp-vellum);
    scroll-margin-top: 5rem;
  }
  .tp-spl-controls,
  .tp-oss-controls {
    display: flex;
    flex-wrap: wrap;
    gap: 1.25rem;
    align-items: flex-end;
    margin: 1.25rem 0;
    padding: 1.1rem 1.25rem;
    border: 1px solid var(--tp-rule);
    border-radius: 8px;
    background-color: var(--tp-stone);
  }
  .tp-spl-field {
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
    min-width: 190px;
    flex: 1 1 200px;
  }
  .tp-spl-label {
    font-family: var(--font-mono, monospace);
    font-size: 0.76rem;
    font-weight: 600;
    color: var(--tp-ink);
  }
  .tp-spl-select {
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.88rem;
    padding: 0.45rem 0.65rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 6px;
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
  }
  .tp-spl-Readout-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 1rem;
    margin: 1.25rem 0;
  }
  .tp-spl-metric-card {
    padding: 1rem 1.15rem;
    border: 1px solid var(--tp-rule);
    border-radius: 8px;
    background-color: var(--tp-stone);
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
  }
  .tp-spl-metric-label {
    font-family: var(--font-mono, monospace);
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    color: var(--tp-ink-soft);
  }
  .tp-spl-metric-val {
    font-family: var(--font-mono, monospace);
    font-size: 1rem;
    font-weight: 700;
    color: var(--tp-prussian);
  }
  .tp-oss-grounding-strip {
    display: flex;
    flex-wrap: wrap;
    gap: 0.55rem;
    margin: 0.9rem 0 1rem;
    padding: 0.65rem 0.9rem;
    border: 1px solid var(--tp-rule);
    border-radius: 8px;
    background-color: var(--tp-stone);
  }
  .tp-oss-grounding-pill {
    font-family: var(--font-mono, monospace);
    font-size: 0.73rem;
    font-weight: 600;
    color: var(--tp-verdigris);
    padding: 0.2rem 0.55rem;
    border: 1px solid var(--tp-rule);
    border-radius: 999px;
    background-color: var(--tp-vellum);
  }
  .tp-oss-filter-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem;
    margin: 1rem 0 1.25rem;
  }
  .tp-oss-search-input {
    font-family: var(--font-mono, monospace);
    font-size: 0.76rem;
    padding: 0.4rem 0.75rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 999px;
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    min-width: 210px;
    flex: 1 1 210px;
  }
  .tp-oss-scite-meta {
    font-family: var(--font-mono, monospace);
    font-size: 0.72rem;
    font-weight: 600;
    color: var(--tp-verdigris);
    margin: 0.35rem 0;
  }
  .tp-oss-filter-btn {
    font-family: var(--font-mono, monospace);
    font-size: 0.76rem;
    padding: 0.4rem 0.85rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 999px;
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    cursor: pointer;
  }
  .tp-oss-filter-btn[aria-pressed="true"] {
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    border-color: var(--tp-prussian);
  }
  .tp-oss-card.is-hidden {
    display: none;
  }
  /* ---- Multi-Chapter Proof & Derivation Monograph Spine ---- */
  .tp-proof-spine {
    display: flex;
    flex-direction: column;
    gap: 1.75rem;
    margin: 2rem 0 2.5rem;
  }
  .tp-proof-chapter,
  .tp-worked-verification-chapter,
  .tp-transfer-chapter {
    padding: 1.5rem 1.65rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 10px;
    background-color: var(--tp-vellum);
  }
  .tp-proof-chapter h3,
  .tp-worked-verification-chapter h3,
  .tp-transfer-chapter h3 {
    margin-top: 0;
  }
  .tp-theorem-box {
    margin: 1rem 0 1.25rem;
    padding: 1.1rem 1.35rem;
    border-left: 4px solid var(--tp-prussian);
    border-radius: 0 8px 8px 0;
    background-color: var(--tp-stone);
  }
  .tp-theorem-eq {
    font-size: 1.02rem;
    font-weight: 700;
    margin: 0.35rem 0;
    color: var(--tp-prussian);
  }
  .tp-theorem-eq--mathml {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    align-items: center;
    gap: 0.45rem 1.05rem;
    padding: 0.4rem 0;
    font-weight: 400;
    max-width: 100%;
  }
  .tp-theorem-eq--mathml math {
    font-size: clamp(0.84rem, 2.2vw, 1.12rem);
    line-height: 1.5;
    color: var(--tp-prussian);
    max-width: 100%;
  }
  .tp-theorem-gloss {
    font-size: 0.9rem;
    line-height: 1.55;
    color: var(--tp-ink);
    max-width: 100%;
    margin: 0.45rem 0 0.55rem;
    padding-top: 0.45rem;
    border-top: 1px dashed var(--tp-rule);
  }
  .tp-theorem-meta {
    font-size: 0.84rem;
    color: var(--tp-ink-soft);
    margin: 0;
  }
  .tp-proof-stage-block {
    margin: 1rem 0;
    padding: 1rem 1.25rem;
    border-left: 3px solid var(--tp-verdigris);
    border-radius: 0 8px 8px 0;
    background-color: var(--tp-stone);
  }
  .tp-proof-stage-block h4 {
    margin: 0 0 0.45rem;
    font-size: 0.96rem;
    color: var(--tp-ink);
  }
  .tp-invariant-list {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    margin: 1rem 0;
    padding-left: 1.35rem;
  }
  .tp-invariant-list li span {
    display: block;
    font-size: 0.83rem;
    color: var(--tp-ink-soft);
    margin-top: 0.2rem;
  }
  .tp-counterfactual-proof {
    padding: 1.1rem 1.35rem;
    border-left: 4px solid var(--tp-minium);
    border-radius: 0 8px 8px 0;
    background-color: var(--tp-stone);
  }
  .tp-worked-verification-chapter,
  .tp-transfer-chapter {
    margin: 2rem 0;
  }

  /* ---- 5-Pace Human Distillation Ladder & Inline Visual Intuition Bridge ---- */
  .tp-plain-bridge-box,
  .tp-analogy-box {
    margin: 1.4rem 0 1.65rem;
    padding: 1.25rem 1.45rem;
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-verdigris);
    border-radius: 0 10px 10px 0;
    background-color: var(--tp-vellum);
    box-sizing: border-box;
  }
  .tp-analogy-box {
    border-left-color: var(--tp-prussian);
  }
  .tp-plain-bridge-kicker {
    display: inline-block;
    margin-bottom: 0.45rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: var(--tp-verdigris);
  }
  .tp-analogy-box .tp-plain-bridge-kicker {
    color: var(--tp-prussian);
  }
  .tp-plain-bridge-box p,
  .tp-analogy-box p {
    margin: 0.45rem 0 0;
    font-size: 1.01rem;
    line-height: 1.68;
  }
  .tp-distill-figure {
    margin: 1.5rem 0 1.85rem;
    padding: 1.15rem 1.25rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 10px;
    background-color: var(--tp-vellum);
    box-sizing: border-box;
    max-width: 100%;
    overflow: hidden;
  }
  .tp-distill-svg {
    display: block;
    width: 100%;
    height: auto;
  }
  .tp-distill-grid {
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto minmax(0, 1.1fr) auto minmax(0, 1fr);
    gap: 0.75rem;
    align-items: stretch;
  }
  .tp-distill-arrow {
    align-self: center;
    font-size: 1.5rem;
    color: var(--tp-prussian);
  }
  .tp-distill-card {
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
    padding: 0.9rem 1rem;
    border: 1.5px solid var(--tp-rule-strong);
    border-radius: 8px;
    background-color: var(--tp-vellum);
    min-width: 0;
  }
  .tp-distill-card--analogy { border-color: var(--tp-prussian); }
  .tp-distill-card--threshold { border-color: var(--tp-verdigris); }
  .tp-distill-card p,
  .tp-distill-card h4 { margin: 0; }
  .tp-distill-kicker {
    font-family: var(--font-mono, monospace);
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: var(--tp-prussian);
  }
  .tp-distill-card--threshold > .tp-distill-kicker { color: var(--tp-verdigris); }
  .tp-distill-title {
    font-size: 1.02rem;
    line-height: 1.3;
    color: var(--tp-ink);
  }
  .tp-distill-text {
    font-size: 0.94rem;
    line-height: 1.5;
    color: var(--tp-ink);
  }
  .tp-distill-chip {
    padding: 0.45rem 0.6rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 5px;
    background-color: var(--tp-stone);
    font-family: var(--font-mono, monospace);
    font-size: 0.82rem;
    font-weight: 600;
    color: var(--tp-prussian);
  }
  .tp-distill-chip--b { color: var(--tp-verdigris); }
  .tp-distill-sub {
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
    padding: 0.6rem 0.75rem;
    border: 1.2px solid var(--tp-prussian);
    border-radius: 6px;
    background-color: var(--tp-stone);
  }
  .tp-distill-sub--ok { border-color: var(--tp-verdigris); }
  .tp-distill-sub--ok .tp-distill-kicker { color: var(--tp-verdigris); }
  .tp-distill-sub--bad { border-color: var(--tp-minium); }
  .tp-distill-sub--bad .tp-distill-kicker,
  .tp-distill-sub--bad .tp-distill-title { color: var(--tp-minium); }
  .tp-distill-foot {
    margin: 0.85rem 0 0;
    text-align: center;
    font-family: var(--font-mono, monospace);
    font-size: 0.8rem;
    font-weight: 700;
    line-height: 1.45;
    color: var(--tp-prussian);
    overflow-wrap: anywhere;
  }
  @media (max-width: 900px) {
    .tp-distill-grid { grid-template-columns: minmax(0, 1fr); }
    .tp-distill-arrow { justify-self: center; transform: rotate(90deg); }
  }
  @media (max-width: 640px) {
    .tp-distill-figure { padding: 0.75rem; }
  }
  .tp-distill-caption {
    margin-top: 0.65rem;
    font-size: 0.84rem;
    line-height: 1.48;
    color: var(--tp-graphite);
  }

  /* ---- Story-First Easy History, Plate H Visual Timeline & 20-Second Toy Model ---- */
  .tp-easy-history-box {
    margin: 1.5rem 0 1.75rem;
    padding: 1.35rem 1.55rem;
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-prussian);
    border-radius: 0 10px 10px 0;
    background-color: var(--tp-stone);
    box-sizing: border-box;
  }
  .tp-easy-history-box h3 {
    margin: 0.2rem 0 0.7rem;
    font-size: 1.15rem;
    line-height: 1.35;
    color: var(--tp-ink);
  }
  .tp-easy-history-box p {
    margin: 0.6rem 0 0;
    font-size: 1.01rem;
    line-height: 1.7;
  }
  .tp-history-visual-figure {
    margin: 1.5rem 0 2rem;
    padding: 1.25rem 1.35rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 10px;
    background-color: var(--tp-vellum);
    box-sizing: border-box;
  }
  .tp-history-visual-svg {
    display: block;
    width: 100%;
    height: auto;
    margin-bottom: 1rem;
  }
  .tp-history-cards-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(168px, 1fr));
    gap: 0.75rem;
    margin-top: 0.75rem;
  }
  .tp-history-card {
    padding: 0.85rem 0.95rem;
    border: 1px solid var(--tp-rule-strong);
    border-top: 3px solid var(--tp-prussian);
    border-radius: 8px;
    background-color: var(--tp-stone);
    display: flex;
    flex-direction: column;
    gap: 0.32rem;
  }
  .tp-history-card:last-child {
    border-top-color: var(--tp-verdigris);
  }
  .tp-history-era-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 0.4rem;
  }
  .tp-history-year-pill {
    font-family: var(--font-mono, monospace);
    font-size: 0.73rem;
    font-weight: 700;
    color: var(--tp-vellum);
    background-color: var(--tp-prussian);
    padding: 0.14rem 0.48rem;
    border-radius: 4px;
  }
  .tp-history-card:last-child .tp-history-year-pill {
    background-color: var(--tp-verdigris);
  }
  .tp-history-who {
    font-family: var(--font-mono, monospace);
    font-size: 0.7rem;
    font-weight: 600;
    color: var(--tp-graphite);
  }
  .tp-history-title {
    margin: 0.1rem 0 0;
    font-size: 0.9rem;
    font-weight: 700;
    line-height: 1.3;
    color: var(--tp-ink);
  }
  .tp-history-summary {
    margin: 0;
    font-size: 0.82rem;
    line-height: 1.48;
    color: var(--tp-ink-soft);
  }
  .tp-history-roadblock {
    margin: 0.2rem 0 0;
    padding-top: 0.35rem;
    border-top: 1px dashed var(--tp-rule-strong);
    font-size: 0.77rem;
    line-height: 1.42;
    color: var(--tp-graphite);
  }
  .tp-toy-model-box {
    margin: 1.35rem 0 1.65rem;
    padding: 1.25rem 1.45rem;
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-minium);
    border-radius: 0 10px 10px 0;
    background-color: var(--tp-stone);
    box-sizing: border-box;
  }
  .tp-toy-model-box .tp-plain-bridge-kicker {
    color: var(--tp-minium);
  }
  .tp-toy-model-box h3,
  .tp-toy-model-box h4 {
    margin: 0.15rem 0 0.5rem;
    font-size: 1.04rem;
    color: var(--tp-ink);
  }
  .tp-toy-model-box p {
    margin: 0.4rem 0 0;
    font-size: 0.98rem;
    line-height: 1.66;
  }
  .tp-truth-col {
    min-width: 0;
    overflow-wrap: anywhere;
    padding: 1.25rem 1.35rem;
    border-radius: 10px;
    border: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-vellum);
  }
  .tp-truth-col-certified {
    border-top: 4px solid var(--tp-verdigris);
  }
  .tp-truth-col-horizon {
    border-top: 4px solid var(--tp-prussian);
  }
  .tp-truth-kicker {
    display: inline-block;
    font-family: var(--font-mono, monospace);
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: var(--tp-verdigris);
    margin-bottom: 0.3rem;
  }
  .tp-truth-col-horizon .tp-truth-kicker {
    color: var(--tp-prussian);
  }
  .tp-truth-col h4 {
    margin: 0.2rem 0 0.65rem;
    font-size: 1.02rem;
    color: var(--tp-ink);
  }
  .tp-truth-col ul {
    margin: 0;
    padding-left: 1.2rem;
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
    font-size: 0.9rem;
    line-height: 1.54;
  }
  @keyframes tpBountyPulse {
    0%, 100% { transform: scale(1); opacity: 0.92; }
    50% { transform: scale(1.16); opacity: 1; }
  }
  @keyframes tpBountyFloat {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-4px); }
  }
  @media (prefers-reduced-motion: no-preference) {
    .tp-bw-anim-dash {
      animation: tpSvgDashFlow 12s linear infinite;
    }
    .tp-bw-anim-dash-rev {
      animation: tpSvgDashFlow 14s linear infinite reverse;
    }
    .tp-bw-anim-pulse {
      transform-box: fill-box;
      transform-origin: center;
      animation: tpBountyPulse 2.6s ease-in-out infinite;
    }
    .tp-bw-anim-orbit {
      transform-box: fill-box;
      transform-origin: center;
      animation: tpReticleOrbit 16s linear infinite;
    }
    .tp-bw-anim-float {
      animation: tpBountyFloat 3.2s ease-in-out infinite;
    }
  }

  /* ---- 30-Second Studio Quick-Start Action Bar (Tech & Tools) ---- */
  .tp-studio-quickstart {
    margin: 1.4rem 0 2rem;
    padding: 1.25rem 1.45rem;
    border: 2px solid var(--tp-prussian);
    border-radius: 12px;
    background: linear-gradient(180deg, var(--tp-vellum) 0%, var(--tp-stone) 100%);
    box-shadow: var(--tp-shadow-card);
  }
  .tp-studio-quickstart-head {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.75rem;
    margin-bottom: 1rem;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid var(--tp-rule-strong);
  }
  .tp-studio-quickstart-badge {
    font-family: var(--font-mono, monospace);
    font-size: 0.75rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--tp-vellum);
    background-color: var(--tp-prussian);
    padding: 0.28rem 0.65rem;
    border-radius: 4px;
  }
  .tp-studio-quickstart-sub {
    font-size: 0.9rem;
    color: var(--tp-ink-soft);
  }
  .tp-studio-steps-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 1rem;
  }
  .tp-studio-step-card {
    padding: 0.95rem 1.1rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 8px;
    background-color: var(--tp-vellum);
  }
  .tp-studio-step-num {
    display: inline-block;
    font-family: var(--font-mono, monospace);
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    color: var(--tp-verdigris);
    margin-bottom: 0.35rem;
  }
  .tp-studio-step-title {
    margin: 0 0 0.45rem;
    font-size: 0.98rem;
    font-weight: 700;
    color: var(--tp-ink);
  }
  .tp-studio-step-card p {
    margin: 0 0 0.65rem;
    font-size: 0.87rem;
    line-height: 1.5;
    color: var(--tp-ink-soft);
  }
  .tp-studio-pill-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.4rem;
  }
  .tp-studio-dl-pill {
    display: inline-flex;
    align-items: center;
    gap: 0.3rem;
    padding: 0.34rem 0.68rem;
    border: 1px solid var(--tp-prussian);
    border-radius: 6px;
    font-family: var(--font-mono, monospace);
    font-size: 0.75rem;
    font-weight: 700;
    color: var(--tp-prussian);
    background-color: var(--tp-stone);
    text-decoration: none;
    transition: background-color 0.15s ease, color 0.15s ease;
  }
  .tp-studio-dl-pill:hover {
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
  }
  .tp-studio-dl-pill--primary {
    background-color: var(--tp-verdigris);
    border-color: var(--tp-verdigris);
    color: var(--tp-vellum);
  }

  /* ---- Essay Zero (/about/ & /es-mx/about/) Trace-a-Sentence & Engineer-to-CF Bridge ---- */
  .tz-dignity-stamp {
    margin: 0.85rem 0 1rem;
    padding: 0.7rem 1rem;
    border-left: 4px solid var(--tp-minium);
    border-top: 1px solid var(--tp-rule);
    border-right: 1px solid var(--tp-rule);
    border-bottom: 1px solid var(--tp-rule);
    border-radius: 0 8px 8px 0;
    background-color: var(--tp-vellum);
    font-family: var(--font-sans, system-ui, sans-serif);
    font-size: 0.92rem;
    line-height: 1.5;
    color: var(--tp-ink);
    max-width: 68ch;
  }
  .tz-dignity-stamp strong {
    font-family: var(--font-mono, monospace);
    font-size: 0.74rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--tp-minium);
    display: block;
    margin-bottom: 0.2rem;
  }
  .tz-hint,
  .tz-status,
  .tz-noscript {
    font-family: var(--font-sans, system-ui, sans-serif);
    font-size: 0.9rem;
    color: var(--tp-graphite);
    max-width: 68ch;
    margin: 0.35rem 0;
  }
  .tz-status[data-state="ok"] {
    color: var(--tp-verdigris);
    font-weight: 600;
  }
  .tz-status[data-state="drift"],
  .tz-status[data-state="error"],
  .tz-noscript {
    color: var(--tp-minium);
  }
  .tz-sentence {
    display: inline;
  }
  button.tz-sentence {
    appearance: none;
    background: none;
    border: 0;
    padding: 0.05em 0.14em;
    margin: 0;
    font: inherit;
    line-height: inherit;
    text-align: inherit;
    color: inherit;
    cursor: pointer;
    text-decoration: underline;
    text-decoration-style: dotted;
    text-decoration-color: var(--tp-rule-strong);
    text-underline-offset: 0.22em;
    border-radius: 3px;
  }
  button.tz-sentence:hover {
    background-color: var(--tp-prussian-soft);
    text-decoration-color: var(--tp-ink);
  }
  button.tz-sentence[aria-expanded="true"] {
    background-color: var(--tp-minium-soft);
    text-decoration-style: solid;
    text-decoration-color: var(--tp-minium);
  }
  button.tz-sentence[data-drift="true"] {
    text-decoration-color: var(--tp-minium);
    text-decoration-style: wavy;
  }
  .tz-tier-mark {
    font-family: var(--font-mono, monospace);
    font-size: 0.62em;
    font-weight: 700;
    vertical-align: super;
    margin-left: 0.18em;
    padding: 0 0.32em;
    border-radius: 999px;
    line-height: 1.4;
    color: var(--tp-ink);
    background-color: var(--tp-stone-deep);
    border: 1px solid var(--tp-rule-strong);
  }
  .tz-tier-mark[data-tier="T1"] {
    background-color: var(--tp-prussian-soft);
    border-color: var(--tp-prussian);
  }
  .tz-tier-mark[data-tier="T2"] {
    background-color: var(--tp-sienna-soft);
    border-color: var(--tp-sienna);
  }
  .tz-tier-mark[data-tier="T3"] {
    background-color: var(--tp-minium-soft);
    border-color: var(--tp-minium);
  }
  .tz-rail-title {
    font-family: var(--font-mono, monospace);
    font-size: 0.76rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--tp-verdigris);
    margin: 0.4rem 0 0.5rem;
  }
  .tz-rail-list {
    margin: 0 0 1.25rem;
    padding-left: 1.1rem;
    font-family: var(--font-sans, system-ui, sans-serif);
    font-size: 0.9rem;
    line-height: 1.55;
    color: var(--tp-graphite);
  }
  .tz-svg-kicker {
    font-family: var(--font-mono, monospace);
    font-size: 9px;
    font-weight: 700;
    letter-spacing: 0.08em;
    fill: var(--tp-minium);
  }
  .tz-svg-step-no {
    font-family: var(--font-mono, monospace);
    font-size: 13px;
    font-weight: 700;
    fill: var(--tp-minium);
  }
  .tz-svg-step-title {
    font-family: var(--font-serif, Georgia, serif);
    font-size: 15px;
    font-weight: 700;
    fill: var(--tp-ink);
  }
  .tz-svg-body {
    font-family: var(--font-sans, system-ui, sans-serif);
    font-size: 10.5px;
    fill: var(--tp-graphite);
  }
  .tz-svg-mono {
    font-family: var(--font-mono, monospace);
    font-size: 8.6px;
    fill: var(--tp-slate);
  }
  .tz-svg-tier {
    font-family: var(--font-mono, monospace);
    font-size: 9px;
    font-weight: 700;
    fill: var(--tp-ink);
  }
  .tz-svg-return {
    font-family: var(--font-sans, system-ui, sans-serif);
    font-size: 10px;
    fill: var(--tp-minium);
  }
  .tz-tier-badge rect {
    transition: stroke-width 180ms ease-out;
  }
  .tp-distill-svg[data-active-tier="T0"] .tz-tier-badge[data-tier="T0"] rect,
  .tp-distill-svg[data-active-tier="T1"] .tz-tier-badge[data-tier="T1"] rect,
  .tp-distill-svg[data-active-tier="T2"] .tz-tier-badge[data-tier="T2"] rect,
  .tp-distill-svg[data-active-tier="T3"] .tz-tier-badge[data-tier="T3"] rect {
    stroke-width: 3;
  }
  .tp-distill-svg[data-active-tier="T0"] .tz-tier-badge[data-tier="T0"] text,
  .tp-distill-svg[data-active-tier="T1"] .tz-tier-badge[data-tier="T1"] text,
  .tp-distill-svg[data-active-tier="T2"] .tz-tier-badge[data-tier="T2"] text,
  .tp-distill-svg[data-active-tier="T3"] .tz-tier-badge[data-tier="T3"] text {
    text-decoration: underline;
  }
  .tz-rosette-group {
    transition: opacity 220ms ease-out;
    opacity: 0.72;
  }
  .tp-distill-svg[data-rosette-bloom="true"] .tz-rosette-group {
    opacity: 1;
  }
  .tp-distill-svg[data-rosette-bloom="true"] .tz-rosette-petal {
    stroke: var(--tp-minium);
    stroke-width: 1.45;
  }
  .tz-caption-actions {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem;
    margin-top: 0.55rem;
  }
  .tz-legend-btn,
  .tz-rosette-btn {
    display: inline-flex;
    align-items: center;
    gap: 0.35rem;
    padding: 0.32rem 0.75rem;
    border-radius: 999px;
    border: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    font-family: var(--font-sans, system-ui, sans-serif);
    font-size: 0.82rem;
    cursor: pointer;
  }
  .tz-rosette-btn[aria-pressed="true"] {
    border-color: var(--tp-minium);
    background-color: var(--tp-minium-soft);
  }
  .tz-rosette-whisper {
    margin: 0.45rem 0 0;
    padding: 0.45rem 0.75rem;
    border-left: 3px solid var(--tp-minium);
    background-color: var(--tp-stone);
    font-family: var(--font-mono, monospace);
    font-size: 0.78rem;
    color: var(--tp-ink);
  }
  .tz-legend {
    margin: auto;
    max-width: min(34rem, calc(100vw - 2rem));
    padding: 1rem 1.2rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 10px;
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
    box-shadow: var(--tp-shadow-flyout);
    font-family: var(--font-sans, system-ui, sans-serif);
    font-size: 0.92rem;
  }
  .tz-legend::backdrop {
    background: var(--tp-rule-strong);
  }
  .tz-legend-title {
    font-size: 1.1rem;
    margin: 0 0 0.6rem;
  }
  .tz-legend-list {
    display: grid;
    grid-template-columns: 2.6rem 1fr;
    gap: 0.35rem 0.6rem;
    margin: 0;
  }
  .tz-legend-list dt {
    font-family: var(--font-mono, monospace);
    font-weight: 700;
  }
  .tz-legend-list dd {
    margin: 0;
  }
  .tz-fallback {
    margin-top: 2rem;
    font-family: var(--font-sans, system-ui, sans-serif);
    font-size: 0.9rem;
  }
  .tz-fallback summary {
    cursor: pointer;
    font-weight: 600;
    padding: 0.5rem 0;
  }
  .tz-table {
    border-collapse: collapse;
    width: 100%;
    margin-top: 0.6rem;
  }
  .tz-table caption {
    text-align: left;
    color: var(--tp-graphite);
    padding-bottom: 0.5rem;
  }
  .tz-table th,
  .tz-table td {
    border: 1px solid var(--tp-rule);
    padding: 0.45rem 0.55rem;
    vertical-align: top;
    text-align: left;
  }
  .tz-table th {
    background-color: var(--tp-vellum);
  }
  @media (max-width: 720px) {
    .tz-table thead {
      position: absolute;
      width: 1px;
      height: 1px;
      overflow: hidden;
      clip: rect(0 0 0 0);
    }
    .tz-table tr {
      display: block;
      margin-bottom: 0.9rem;
      border: 1px solid var(--tp-rule-strong);
    }
    .tz-table td,
    .tz-table th {
      display: block;
      border: 0;
      border-bottom: 1px solid var(--tp-rule);
    }
  }
  .tz-panel {
    position: fixed;
    inset: 3.6rem 0 0 auto;
    margin: 0;
    width: min(26rem, 100vw);
    max-width: none;
    max-height: none;
    height: auto;
    padding: 1.1rem 1.25rem 1.5rem;
    overflow-y: auto;
    overflow-x: hidden;
    overflow-wrap: anywhere;
    border: 0;
    border-left: 2px solid var(--tp-ink);
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
    box-shadow: var(--tp-shadow-flyout);
    z-index: 35;
    font-family: var(--font-sans, system-ui, sans-serif);
    font-size: 0.95rem;
  }
  .tz-panel:not([open]) {
    display: none;
  }
  @media (min-width: 1024px) {
    html:has(.tz-panel[open]) .tp-shell {
      padding-right: calc(min(26rem, 100vw) + 1.5rem);
    }
  }
  .tz-panel-head {
    display: grid;
    grid-template-columns: 1fr auto;
    gap: 0.2rem 0.8rem;
    align-items: start;
  }
  .tz-panel-kicker {
    grid-column: 1 / -1;
    margin-bottom: 0.2rem;
  }
  .tz-panel-title {
    font-size: 1.25rem;
    margin: 0 0 0.6rem;
  }
  .tz-panel-close {
    align-self: start;
  }
  .tz-panel-sentence {
    margin: 0.25rem 0 1rem;
    padding: 0.6rem 0.9rem;
    border-left: 3px solid var(--tp-minium);
    background-color: var(--tp-stone);
    font-family: var(--font-serif, Georgia, serif);
    font-size: 1rem;
    line-height: 1.55;
  }
  .tz-panel-list {
    margin: 0;
    display: grid;
    grid-template-columns: 1fr;
    gap: 0.15rem 0;
  }
  .tz-panel-list dt {
    font-family: var(--font-mono, monospace);
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--tp-verdigris);
    margin-top: 0.7rem;
  }
  .tz-panel-list dd {
    margin: 0.1rem 0 0;
  }
  .tz-panel-list code {
    display: block;
    padding: 0.4rem 0.6rem;
    background-color: var(--tp-stone);
    border-radius: 4px;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
  }
  .tz-tier-pill {
    display: inline-block;
    font-family: var(--font-mono, monospace);
    font-size: 0.8rem;
    font-weight: 700;
    padding: 0.15rem 0.6rem;
    border-radius: 999px;
    border: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-stone-deep);
  }
  .tz-tier-pill[data-tier="T1"] {
    background-color: var(--tp-prussian-soft);
    border-color: var(--tp-prussian);
  }
  .tz-tier-pill[data-tier="T2"] {
    background-color: var(--tp-sienna-soft);
    border-color: var(--tp-sienna);
  }
  .tz-tier-pill[data-tier="T3"] {
    background-color: var(--tp-minium-soft);
    border-color: var(--tp-minium);
  }
  .tz-panel-nav {
    display: flex;
    gap: 0.5rem;
    flex-wrap: wrap;
    margin-top: 1.25rem;
    padding-top: 1rem;
    border-top: 1px solid var(--tp-rule);
  }
  @media (max-width: 720px) {
    .tz-panel {
      inset: auto 0 0 0;
      width: 100%;
      height: auto;
      max-height: 72dvh;
      border-left: 0;
      border-top: 2px solid var(--tp-ink);
      border-radius: 14px 14px 0 0;
      padding-bottom: max(1.5rem, env(safe-area-inset-bottom));
    }
    .tz-panel-nav .tp-tool-btn {
      flex: 1 1 auto;
    }
  }
  .tz-bridge-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
    gap: 1rem;
    margin: 1.25rem 0 1.75rem;
  }
  .tz-bridge-card {
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
    padding: 1rem 1.15rem;
    border: 1px solid var(--tp-rule-strong);
    border-top: 3px solid var(--tp-prussian);
    border-radius: 8px;
    background-color: var(--tp-vellum);
    text-decoration: none;
    color: var(--tp-ink);
  }
  .tz-bridge-card:hover {
    border-color: var(--tp-ink);
  }
  .tz-bridge-kicker {
    font-family: var(--font-mono, monospace);
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--tp-minium);
  }
  .tz-bridge-title {
    font-family: var(--font-display, Georgia, serif);
    font-size: 1.05rem;
    font-weight: 700;
    color: var(--tp-ink);
  }
  .tz-bridge-desc {
    font-family: var(--font-sans, system-ui, sans-serif);
    font-size: 0.88rem;
    line-height: 1.48;
    color: var(--tp-graphite);
  }
  .tz-bridge-thumb {
    display: block;
    width: calc(100% + 2.3rem);
    max-height: 152px;
    height: auto;
    aspect-ratio: 16 / 9;
    object-fit: cover;
    margin: -1rem -1.15rem 0.65rem;
    border-radius: 5px 5px 0 0;
    border-bottom: 1px solid var(--tp-rule);
    background-color: var(--tp-stone-deep);
  }
  .tz-bridge-card-featured {
    border-top-width: 4px;
    border-top-color: var(--tp-minium);
    box-shadow: var(--tp-shadow-flyout);
  }
  .tz-council-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
    gap: 0.9rem;
    margin: 1.15rem 0 1.65rem;
  }
  .tz-council-card {
    display: flex;
    flex-direction: column;
    gap: 0.32rem;
    padding: 0.95rem 1.05rem;
    border: 1px solid var(--tp-rule-strong);
    border-top: 3px solid var(--tp-verdigris);
    border-radius: 8px;
    background-color: var(--tp-vellum);
  }
  .tz-council-kicker {
    font-family: var(--font-mono, monospace);
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--tp-verdigris);
  }
  .tz-council-title {
    font-family: var(--font-display, Georgia, serif);
    font-size: 1rem;
    font-weight: 700;
    color: var(--tp-ink);
  }
  .tz-council-desc {
    font-family: var(--font-sans, system-ui, sans-serif);
    font-size: 0.85rem;
    line-height: 1.46;
    color: var(--tp-graphite);
  }
  .tz-cff-card {
    margin: 1.5rem 0;
    padding: 1.25rem 1.4rem;
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-verdigris);
    border-radius: 0 10px 10px 0;
    background-color: var(--tp-vellum);
    max-width: 68ch;
  }
  .tz-cff-card h3 {
    margin: 0 0 0.45rem;
    font-size: 1.12rem;
  }
  .tz-cff-card p {
    margin: 0.45rem 0;
    font-size: 0.96rem;
    line-height: 1.6;
  }
  .tz-cff-cta {
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
    margin-top: 0.55rem;
    padding: 0.52rem 1rem;
    border-radius: 8px;
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    font-family: var(--font-sans, system-ui, sans-serif);
    font-size: 0.9rem;
    font-weight: 600;
    text-decoration: none;
  }
  .tz-cff-cta:hover {
    opacity: 0.92;
  }
  .tz-neg-list {
    max-width: 66ch;
    padding-left: 1.25rem;
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
  }
  @media (prefers-reduced-motion: no-preference) {
    .tz-draw {
      stroke-dasharray: 1;
      stroke-dashoffset: 1;
      animation: tz-draw 700ms ease-out forwards;
    }
    .tz-draw:nth-child(2) {
      animation-delay: 150ms;
    }
    .tz-draw:nth-child(3) {
      animation-delay: 300ms;
    }
    .tz-return {
      animation-delay: 520ms;
      animation-duration: 900ms;
    }
    @keyframes tz-draw {
      to {
        stroke-dashoffset: 0;
      }
    }
    .tz-panel[open] {
      animation: tz-slide 220ms ease-out;
    }
    @keyframes tz-slide {
      from {
        opacity: 0;
        translate: 1rem 0;
      }
      to {
        opacity: 1;
        translate: 0 0;
      }
    }
  }
  /* Time & Gravity as a featured series on the Home cover and at the top of Physics (2026-11-10):
     lead series rack above the 12 standalone Physics monographs, Featured Series Essay-Showcase on the cover,
     and the series block in reading order inside the Contents dialog's Physics column. */
  .tp-series-rack {
    margin-top: 2.6rem;
    padding-top: 1.6rem;
    border-top: 2px solid var(--tp-ink);
  }
  .tp-series-rack.tp-series-rack-lead {
    margin-top: 1.6rem;
    margin-bottom: 2.6rem;
    padding: 1.5rem 1.5rem 1.65rem;
    border: 1.5px solid var(--tp-rule-strong);
    border-top: 4px solid var(--tp-prussian);
    border-radius: 12px;
    background: linear-gradient(180deg, var(--tp-vellum) 0%, var(--tp-stone) 100%);
  }
  .tp-series-rack .tp-kicker { margin-bottom: 0.35rem; color: var(--tp-prussian); font-weight: 700; }
  .tp-series-rack .tp-h2 { margin-top: 0; }
  .tp-series-rack .tp-h2 a { color: inherit; text-decoration: none; }
  .tp-series-rack .tp-h2 a:hover, .tp-series-rack .tp-h2 a:focus-visible { text-decoration: underline; }
  .tp-series-rack .tp-standfirst { max-width: 68ch; margin-bottom: 1rem; }
  .tp-series-rack-ctas {
    display: flex;
    flex-wrap: wrap;
    gap: 0.65rem;
    margin: 0 0 1.35rem;
  }
  .tp-series-rack-ctas .tp-cta {
    min-height: 44px;
    display: inline-flex;
    align-items: center;
  }
  .tp-rack-card-series .tp-rack-thumb { aspect-ratio: 1200 / 630; }
  .tp-rack-card-series .tp-rack-top { flex-wrap: wrap; gap: 0.25rem 0.5rem; }
  .tp-issue-rack-headed {
    margin-top: 2.2rem;
    padding-top: 1.6rem;
    border-top: 2px solid var(--tp-ink);
  }
  .tp-issue-rack-head {
    margin-bottom: 1.15rem;
  }
  .tp-issue-rack-head .tp-kicker { margin-bottom: 0.3rem; }
  .tp-issue-rack-head .tp-h2 { margin: 0; }
  .tp-contents-series { margin-top: 1rem; padding-top: 0.75rem; border-top: 1px solid var(--tp-rule); }

  @media (max-width: 960px) {
    .tp-series-rack.tp-series-rack-lead {
      padding: 1.15rem 1rem 1.25rem;
    }
  }

  /* Cross-Scale Featured Essays (/essays/ & /es-mx/essays/, 2026-11-10) */
  .tp-body .tp-essay-thumb {
    display: block;
    width: 100%;
    height: 100%;
    object-fit: cover;
    aspect-ratio: 1200 / 630;
  }
  .tp-cross-scale-showcase {
    margin: 1.8rem 0 2.4rem;
    padding: 1.45rem 1.5rem 1.55rem;
    border: 1.5px solid var(--tp-rule-strong);
    border-top: 4px solid var(--tp-verdigris);
    border-radius: 12px;
    background: linear-gradient(180deg, var(--tp-vellum) 0%, var(--tp-stone) 100%);
    box-sizing: border-box;
  }
  .tp-cross-scale-showcase .tp-kicker {
    margin: 0 0 0.35rem;
    color: var(--tp-verdigris);
    font-weight: 700;
  }
  .tp-cross-scale-showcase .tp-h2 {
    margin: 0 0 0.55rem;
  }
  .tp-cross-scale-showcase .tp-h2 a {
    color: inherit;
    text-decoration: none;
  }
  .tp-cross-scale-showcase .tp-h2 a:hover,
  .tp-cross-scale-showcase .tp-h2 a:focus-visible {
    text-decoration: underline;
  }
  .tp-cross-scale-showcase .tp-standfirst {
    max-width: 72ch;
    margin: 0 0 1rem;
  }
  .tp-cross-scale-grid {
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.1rem;
  }
  @media (max-width: 960px) {
    .tp-cross-scale-showcase {
      padding: 1.15rem 1rem 1.25rem;
    }
    .tp-cross-scale-grid {
      grid-template-columns: 1fr;
    }
  }
  .tp-page-cross-essay .tz-dignity-stamp {
    margin-top: 1rem;
    padding: 0.8rem 1rem;
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-verdigris);
    border-radius: 0 8px 8px 0;
    background-color: var(--tp-vellum);
    font-size: 0.9rem;
    line-height: 1.52;
    max-width: 72ch;
  }
  .tp-page-cross-essay .tz-dignity-stamp strong {
    display: block;
    font-family: var(--tp-font-mono, monospace);
    font-size: 0.74rem;
    letter-spacing: 0.05em;
    color: var(--tp-verdigris);
    margin-bottom: 0.25rem;
  }
  .tp-essay-lead-plate {
    margin: 1.25rem 0 0;
    padding: 0.6rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 12px;
    background-color: var(--tp-vellum);
  }
  .tp-essay-lead-plate img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 1200 / 630;
    border-radius: 8px;
    background-color: var(--tp-stone);
  }
  .tp-plate-credit {
    margin: 0.5rem 0.2rem 0;
    font-size: 0.875rem;
    line-height: 1.45;
    color: var(--tp-graphite);
  }
  .tp-essay-jump-bar {
    position: sticky;
    top: calc(3.5rem + 1px);
    z-index: 25;
    display: flex;
    flex-wrap: nowrap;
    gap: 0.45rem;
    overflow-x: auto;
    scrollbar-width: none;
    margin: 1.2rem 0 1.4rem;
    padding: 0.5rem 0;
    border-top: 1px solid var(--tp-rule);
    border-bottom: 1px solid var(--tp-rule);
    background-color: var(--tp-stone);
  }
  .tp-essay-jump-bar::-webkit-scrollbar {
    display: none;
  }
  .tp-essay-jump-pill {
    flex-shrink: 0;
    display: inline-flex;
    align-items: center;
    min-height: 2.5rem;
    padding: 0.35rem 0.85rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 999px;
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.86rem;
    font-weight: 500;
    text-decoration: none;
  }
  .tp-essay-jump-pill:hover,
  .tp-essay-jump-pill:focus-visible {
    border-color: var(--tp-prussian);
    background-color: var(--tp-prussian-soft);
  }
  .tp-essay-predict {
    margin: 1.25rem 0 1.6rem;
    padding: 1.25rem 1.4rem;
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-prussian);
    border-radius: 0 10px 10px 0;
    background-color: var(--tp-vellum);
  }
  .tp-essay-predict-q {
    margin: 0.35rem 0 0.85rem;
    font-size: 1.02rem;
    line-height: 1.58;
    max-width: 72ch;
  }
  .tp-essay-predict-btns {
    display: flex;
    flex-wrap: wrap;
    gap: 0.55rem;
  }
  .tp-essay-predict-btns .tp-cta {
    min-height: 44px;
    cursor: pointer;
    text-align: left;
  }
  .tp-essay-predict-btns .tp-cta[aria-pressed="true"] {
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    border-color: var(--tp-prussian);
  }
  .tp-essay-predict-verdict {
    margin: 0.85rem 0 0;
    padding: 0.75rem 0.95rem;
    border-radius: 8px;
    border-left: 3px solid var(--tp-verdigris);
    background-color: var(--tp-stone);
    font-size: 0.94rem;
    line-height: 1.55;
  }
  .tp-essay-predict-verdict[data-correct="false"] {
    border-left-color: var(--tp-minium);
  }
  .tp-essay-observatory {
    margin: 1.5rem 0 2rem;
    padding: 1.4rem 1.5rem;
    border: 1.5px solid var(--tp-rule-strong);
    border-radius: 12px;
    background-color: var(--tp-vellum);
    scroll-margin-top: 0.5rem;
    box-sizing: border-box;
  }
  .tp-essay-obs-head .tp-h2 {
    margin: 0.25rem 0 1rem;
  }
  .tp-essay-obs-grid {
    display: grid;
    grid-template-columns: minmax(0, 1.18fr) minmax(0, 1fr);
    gap: 1.35rem;
    align-items: start;
  }
  .tp-essay-svg {
    display: block;
    width: 100%;
    height: auto;
    border-radius: 10px;
  }
  .tp-essay-controls {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
    min-width: 0;
  }
  .tp-essay-ctrl {
    display: grid;
    grid-template-columns: minmax(0, 1fr) auto;
    gap: 0.28rem 0.65rem;
    padding: 0.55rem 0.75rem;
    border: 1px solid var(--tp-rule);
    border-radius: 8px;
    background-color: var(--tp-stone);
    font-size: 0.86rem;
  }
  .tp-essay-ctrl strong {
    font-family: var(--tp-font-mono, monospace);
    color: var(--tp-prussian);
  }
  .tp-essay-ctrl input[type="range"] {
    grid-column: 1 / -1;
    width: 100%;
    min-height: 32px;
    cursor: pointer;
  }
  .tp-essay-btn-stack {
    display: flex;
    flex-direction: column;
    gap: 0.45rem;
  }
  .tp-essay-btn-stack .tp-cta,
  .tp-essay-controls > .tp-cta {
    min-height: 44px;
    cursor: pointer;
    justify-content: flex-start;
    text-align: left;
  }
  .tp-essay-btn-stack .tp-cta[aria-pressed="true"],
  .tp-essay-controls > .tp-cta[aria-pressed="true"] {
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    border-color: var(--tp-prussian);
  }
  .tp-essay-readout-box {
    display: grid;
    gap: 0.35rem;
    padding: 0.75rem 0.9rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 8px;
    background-color: var(--tp-stone);
    font-size: 0.88rem;
  }
  .tp-essay-readout-box strong {
    font-family: var(--tp-font-mono, monospace);
    color: var(--tp-prussian);
  }
  .tp-essay-status {
    margin: 1rem 0 0;
    padding: 0.75rem 1rem;
    border-left: 4px solid var(--tp-verdigris);
    border-radius: 0 8px 8px 0;
    background-color: var(--tp-stone);
    font-size: 0.93rem;
    line-height: 1.55;
  }
  .tp-essay-status[data-state="defect"] {
    border-left-color: var(--tp-minium);
    background-color: var(--tp-minium-soft);
  }
  .tp-essay-sec {
    margin: 0 0 2.2rem;
    scroll-margin-top: 0.5rem;
  }
  .tp-essay-eq {
    margin: 1.25rem 0 1.5rem;
    padding: 1rem 1.2rem;
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-prussian);
    border-radius: 0 10px 10px 0;
    background-color: var(--tp-stone);
    box-sizing: border-box;
    max-width: 100%;
    overflow-x: auto;
  }
  .tp-essay-eq-label {
    display: block;
    font-family: var(--tp-font-mono, monospace);
    font-size: 0.74rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--tp-prussian);
    margin-bottom: 0.35rem;
  }
  .tp-essay-eq-code {
    display: block;
    padding: 0.45rem 0.65rem;
    font-family: var(--tp-font-mono, monospace);
    font-size: 0.94rem;
    font-weight: 700;
    background-color: var(--tp-vellum);
    border-radius: 6px;
    overflow-wrap: anywhere;
  }
  .tp-essay-lean {
    margin: 0;
    padding: 0.7rem 0.8rem;
    font-family: var(--tp-font-mono, monospace);
    font-size: 0.86rem;
    line-height: 1.6;
    color: var(--tp-ink);
    background-color: var(--tp-vellum);
    border-radius: 6px;
    white-space: pre-wrap;
    overflow-wrap: anywhere;
  }
  .tp-essay-eq-mathml,
  .tg-equation--mathml {
    display: flex;
    flex-wrap: wrap;
    justify-content: center;
    align-items: center;
    gap: 0.45rem 1.05rem;
    padding: 0.55rem 0.75rem;
    background-color: var(--tp-vellum);
    border-radius: 6px;
    max-width: 100%;
    box-sizing: border-box;
  }
  .tg-equation--mathml {
    margin: 1rem 0 1.25rem;
    border: 1px solid var(--tp-rule);
    border-left: 3px solid var(--tp-prussian);
    border-radius: 0 8px 8px 0;
  }
  .tp-essay-eq-mathml math,
  .tg-equation--mathml math {
    font-size: clamp(0.84rem, 2.2vw, 1.1rem);
    line-height: 1.5;
    color: var(--tp-prussian);
    max-width: 100%;
  }
  .tp-essay-eq-note {
    margin: 0.5rem 0 0;
    font-size: 0.9rem;
    line-height: 1.52;
    color: var(--tp-graphite);
  }
  .tp-essay-table-wrap {
    position: relative;
    margin: 1.2rem 0 1.6rem;
    max-width: 100%;
    overflow-x: auto;
  }
  .tp-essay-table-wrap table {
    width: 100%;
    border-collapse: collapse;
  }
  .tp-essay-table-wrap table.tp-essay-table-names :is(th, td) {
    overflow-wrap: break-word;
    word-break: normal;
  }
  /* Sources: four columns do not fit a phone, so each source becomes a short stack */
  @media (max-width: 720px) {
    .tp-essay-table-wrap table.tp-essay-sources :is(tbody, tr, th, td) {
      display: block;
      width: auto;
      min-width: 0;
      text-align: left;
    }
    .tp-essay-table-wrap table.tp-essay-sources thead {
      position: absolute;
      width: 1px;
      height: 1px;
      overflow: hidden;
      clip-path: inset(50%);
      white-space: nowrap;
    }
    .tp-essay-table-wrap table.tp-essay-sources tbody :is(th, td) {
      border: 0;
      padding: 0.2rem 0;
      word-break: normal;
      overflow-wrap: anywhere;
    }
    .tp-essay-table-wrap table.tp-essay-sources tbody tr {
      padding: 0.8rem 0;
      border-bottom: 1px solid var(--tp-rule);
    }
  }
  /* A real map with a seam to drag (ES.22) */
  .tp-swipe {
    max-width: 40rem;
    margin: 1.6rem 0 2rem;
    font-family: var(--tp-font-ui, sans-serif);
    font-size: 0.95rem;
    line-height: 1.5;
    color: var(--tp-ink);
  }
  .tp-swipe-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-bottom: 0.6rem;
  }
  .tp-swipe-row .tp-cta[aria-pressed="true"] {
    color: var(--tp-vellum);
    background-color: var(--tp-ink);
  }
  .tp-swipe-ends {
    display: flex;
    justify-content: space-between;
    gap: 1rem;
    padding: 0.2rem 0 0.35rem;
    font-weight: 700;
  }
  .tp-swipe-svg {
    display: block;
    width: 100%;
    height: auto;
    border: 1px solid var(--tp-rule-strong);
    cursor: crosshair;
    touch-action: pan-y;
  }
  .tp-day-svg {
    display: block;
    width: 100%;
    height: auto;
  }
  .tp-swipe-svg [data-sw-seam] {
    cursor: ew-resize;
  }
  .tp-swipe-range {
    display: block;
    margin: 0.7rem 0;
  }
  .tp-swipe-range input {
    display: block;
    width: 100%;
    min-height: 2rem;
  }
  .tp-swipe-key svg {
    display: block;
    width: 100%;
    max-width: 22rem;
    height: auto;
  }
  .tp-swipe .tp-swipe-key p,
  .tp-swipe .tp-swipe-read {
    margin: 0.45rem 0;
    font-family: inherit;
    font-size: 0.95rem;
    line-height: 1.5;
  }
  .tp-swipe .tp-swipe-read {
    min-height: 6.4em;
    padding: 0.7rem 0.85rem;
    white-space: pre-line;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule);
    border-radius: 6px;
  }
  .tp-swipe-cap {
    font-size: 0.86rem;
    color: var(--tp-graphite);
  }
  @media (max-width: 860px) {
    .tp-essay-obs-grid {
      grid-template-columns: minmax(0, 1fr);
    }
    .tp-essay-observatory {
      padding: 1.1rem 1rem;
    }
  }

  /* Rotating Featured Cover Essay Spotlight & Scheduled Release Desk (#tp-featured-edition-desk) */
  .tp-featured-edition-desk {
    margin: 2rem 0 2.4rem;
    padding: 1.45rem 1.5rem;
    border-top: 2px solid var(--tp-ink);
    border-bottom: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-vellum);
  }
  .tp-spotlight-stage {
    grid-column: span 8;
    min-height: 21.5rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }
  .tp-spotlight-slide {
    display: grid;
    grid-template-columns: minmax(0, 1.12fr) minmax(0, 0.88fr);
    gap: 1.2rem;
    align-items: center;
  }
  .tp-spotlight-slide[hidden] {
    display: none;
  }
  .tp-spotlight-meta-row {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.55rem;
  }
  .tp-spotlight-slide-title {
    margin: 0 0 0.6rem;
    font-family: var(--tp-font-serif, Georgia, serif);
    font-size: clamp(1.25rem, 1.8vw, 1.62rem);
    line-height: 1.22;
  }
  .tp-spotlight-slide-title a {
    color: var(--tp-ink);
    text-decoration: none;
  }
  .tp-spotlight-slide-title a:hover {
    text-decoration: underline;
  }
  .tp-spotlight-dek {
    margin: 0 0 0.75rem;
    font-size: 0.96rem;
    line-height: 1.56;
    color: var(--tp-graphite);
  }
  .tp-spotlight-figure {
    margin: 0;
  }
  .tp-spotlight-img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 9;
    object-fit: cover;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 4px;
    background-color: var(--tp-mortar);
  }
  .tp-sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    border: 0;
  }
  @media (max-width: 1080px) {
    .tp-spotlight-stage {
      grid-column: span 12;
    }
  }
  @media (max-width: 760px) {
    .tp-spotlight-slide {
      grid-template-columns: minmax(0, 1fr);
    }
  }

  /* Cover films shelf (#films): plain links out to youtube.com, no embed. Rendered only when data/films.json has an ID. */
  .tp-cover-films {
    margin: 0 0 2.2rem;
    padding: 1.1rem 0 0;
    border-top: 1px solid var(--tp-rule-strong);
  }
  .tp-cover-films-head {
    margin-bottom: 0.8rem;
  }
  .tp-cover-films-head .tp-h2 {
    margin: 0.15rem 0 0;
  }
  .tp-films-list {
    list-style: none;
    margin: 0;
    padding: 0;
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(min(100%, 17rem), 1fr));
    gap: 1.1rem 1.35rem;
  }
  .tp-film {
    min-width: 0;
  }
  .tp-film-link {
    display: flex;
    flex-direction: column;
    gap: 0.4rem;
    color: var(--tp-ink);
    text-decoration: none;
    border-radius: 4px;
  }
  .tp-film-poster {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 9;
    object-fit: cover;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 4px;
    background-color: var(--tp-mortar);
  }
  .tp-film-title {
    font-family: var(--tp-font-serif, Georgia, serif);
    font-size: 1.08rem;
    line-height: 1.3;
    overflow-wrap: anywhere;
  }
  .tp-film-ext {
    font-family: var(--tp-font-mono, monospace);
    font-size: 0.74rem;
    color: var(--tp-graphite);
  }
  .tp-film-link:hover .tp-film-title {
    text-decoration: underline;
  }
  .tp-film-link:focus-visible {
    outline: 3px solid var(--tp-prussian, var(--tp-ink));
    outline-offset: 3px;
  }
  .tp-film-textonly .tp-film-link {
    padding: 0.7rem 0.8rem;
    border: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-paper, var(--tp-vellum));
  }
  .tp-film-note {
    margin: 0.4rem 0 0;
    font-size: 0.86rem;
    line-height: 1.45;
    color: var(--tp-graphite);
  }
  .tp-film-credit {
    margin: 0.3rem 0 0;
    font-size: 0.78rem;
    line-height: 1.4;
    color: var(--tp-graphite);
  }
  /* Cover film player (hero media slot): a poster with a play button over it. film-facade.mjs swaps the button
     for the player frame on the press; the frame is sized here by class, never by an inline style. */
  .tp-cover-film {
    margin: 0;
    width: 100%;
    max-width: 640px;
    justify-self: end;
  }
  .tp-film-facade {
    position: relative;
    aspect-ratio: 16 / 9;
    overflow: hidden;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 10px;
    background-color: var(--tp-stone-deep);
  }
  .tp-film-facade .tp-film-poster {
    width: 100%;
    height: 100%;
    border: 0;
    border-radius: 0;
  }
  .tp-film-play,
  .tp-film-frame {
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    border: 0;
  }
  .tp-film-play {
    display: grid;
    place-items: center;
    margin: 0;
    padding: 0;
    background: transparent;
    cursor: pointer;
  }
  .tp-film-play[hidden],
  .tp-film-privacy[hidden] {
    display: none;
  }
  .tp-film-play:focus-visible {
    outline: 3px solid #fff;
    outline-offset: -6px;
    box-shadow: inset 0 0 0 9px #0b1220;
  }
  .tp-film-play-glyph {
    display: grid;
    place-items: center;
    width: 4.25rem;
    height: 4.25rem;
    border: 2px solid #fff;
    border-radius: 50%;
    background-color: rgba(11, 18, 32, 0.78);
  }
  .tp-film-play-glyph::before {
    content: "";
    width: 1.35rem;
    height: 1.5rem;
    margin-left: 0.3rem;
    background-color: #fff;
    clip-path: polygon(0 0, 100% 50%, 0 100%);
  }
  .tp-film-play:hover .tp-film-play-glyph {
    background-color: #0b1220;
  }
  .tp-film-frame {
    background-color: #000;
  }
  .tp-film-caption {
    display: flex;
    flex-wrap: wrap;
    align-items: baseline;
    gap: 0.15rem 0.9rem;
    margin-top: 0.45rem;
  }
  .tp-film-caption .tp-film-title {
    font-size: 1rem;
  }
  .tp-film-out {
    font-family: var(--tp-font-mono, monospace);
    font-size: 0.76rem;
    color: var(--tp-ink);
  }
  .tp-film-caption .tp-film-privacy,
  .tp-film-caption .tp-film-note {
    flex-basis: 100%;
    margin: 0;
    font-size: 0.78rem;
    line-height: 1.38;
    color: var(--tp-graphite);
  }
  @media (max-width: 860px) {
    .tp-cover-film {
      order: 0;
      max-width: none;
    }
  }
  @media (prefers-reduced-motion: no-preference) {
    .tp-film-poster {
      transition: transform 160ms ease-out;
    }
    .tp-film-link:hover .tp-film-poster,
    .tp-film-link:focus-visible .tp-film-poster {
      transform: translateY(-2px);
    }
  }
  /* Magazine pass, phase 1 (2026-11-28): a calmer first impression on the cover. Everyday words, serif titles,
     codes in small grey, no clipped labels. Palette and page structure are unchanged (phase 2). */
  .tp-cover-hero .tp-standfirst {
    font-size: clamp(1.04rem, 1.3vw, 1.2rem);
    line-height: 1.5;
    max-width: 44ch;
  }
  .tp-cover-film {
    scroll-margin-top: 5rem;
  }
  .tp-cover-coders {
    margin: 1.6rem 0 0;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.86rem;
  }
  .tp-cover-coders a {
    color: var(--tp-graphite);
  }

  /* Phone, cover only: headline, deck and Start reading first; then the film with its privacy line; then this
     week's essay and the section fronts. /about/ shares the hero classes and keeps its film first. */
  @media (max-width: 860px) {
    .tp-page-cover .tp-cover-copy {
      order: 1;
    }
    .tp-page-cover .tp-cover-film {
      order: 2;
    }
  }

  /* This week's essay and Coming next (#tp-featured-edition-desk). */
  .tp-featured-edition-desk.tp-this-week {
    margin: 1.6rem 0 2.2rem;
    padding: 0 0 1.6rem;
    border-top: 0;
    border-bottom: 1px solid var(--tp-rule);
    background-color: transparent;
  }
  .tp-this-week-grid {
    display: grid;
    grid-template-columns: minmax(0, 2.1fr) minmax(0, 1fr);
    gap: 1.5rem clamp(1.5rem, 3vw, 2.75rem);
    align-items: start;
  }
  .tp-this-week .tp-spotlight-stage {
    grid-column: auto;
    min-width: 0;
  }
  .tp-this-week-label {
    margin: 0 0 0.8rem;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.86rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: var(--tp-minium);
  }
  .tp-this-week .tp-spotlight-slide {
    display: grid;
    grid-template-columns: minmax(0, 1.25fr) minmax(0, 1fr);
    gap: 1rem clamp(1rem, 2.2vw, 1.75rem);
    align-items: center;
  }
  .tp-this-week .tp-spotlight-slide[hidden],
  .tp-coming-item[hidden] {
    display: none;
  }
  .tp-this-week .tp-spotlight-figure {
    margin: 0;
  }
  .tp-this-week .tp-spotlight-img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 10;
    object-fit: cover;
    border: 0;
    border-radius: 10px;
    background-color: var(--tp-stone-deep);
  }
  .tp-spotlight-kicker {
    margin: 0 0 0.4rem;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.84rem;
    color: var(--tp-slate);
  }
  .tp-this-week .tp-spotlight-slide-title {
    margin: 0 0 0.55rem;
    font-family: var(--font-serif, Georgia, serif);
    font-size: clamp(1.4rem, 2.2vw, 1.95rem);
    font-weight: 600;
    line-height: 1.16;
  }
  .tp-this-week .tp-spotlight-dek {
    margin: 0 0 1rem;
    max-width: 46ch;
    font-size: 1.02rem;
    line-height: 1.5;
    color: var(--tp-graphite);
  }
  .tp-coming-next {
    padding-left: clamp(1rem, 2.2vw, 1.75rem);
    border-left: 1px solid var(--tp-rule);
  }
  .tp-coming-list {
    margin: 0;
    padding: 0;
    list-style: none;
  }
  .tp-coming-item {
    padding: 0.7rem 0;
    border-top: 1px solid var(--tp-rule);
  }
  /* The first shown item always follows a hidden one: slot 0 without scripts, the moved-to-the-end three with them. */
  .tp-coming-item[hidden] + .tp-coming-item:not([hidden]) {
    padding-top: 0;
    border-top: 0;
  }
  .tp-coming-title {
    display: block;
    font-family: var(--font-serif, Georgia, serif);
    font-size: 1.04rem;
    font-weight: 600;
    line-height: 1.28;
    color: var(--tp-ink);
    text-decoration: none;
  }
  .tp-body .tp-coming-title {
    color: var(--tp-ink);
  }
  .tp-coming-title:hover,
  .tp-coming-title:focus-visible {
    text-decoration: underline;
  }
  .tp-coming-section {
    display: block;
    margin-top: 0.2rem;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.78rem;
    color: var(--tp-slate);
  }
  .tp-coming-note {
    margin: 0.9rem 0 0;
    font-size: 0.84rem;
    line-height: 1.45;
    color: var(--tp-slate);
  }
  @media (max-width: 1080px) {
    .tp-this-week-grid {
      grid-template-columns: minmax(0, 1fr);
    }
    .tp-coming-next {
      padding-left: 0;
      padding-top: 1.1rem;
      border-left: 0;
      border-top: 1px solid var(--tp-rule);
    }
  }
  @media (max-width: 760px) {
    .tp-this-week .tp-spotlight-slide {
      grid-template-columns: minmax(0, 1fr);
    }
  }

  /* Essay cards: picture, title in the serif, deck, then reading time and the folio code in small grey.
     The code is never the first thing read; monospace is kept for real code and formulas. */
  .tp-body .tp-rack-card {
    display: flex;
    flex-direction: column;
  }
  .tp-body .tp-rack-title {
    order: 1;
    padding-top: 0.8rem;
    font-family: var(--font-serif, Georgia, serif);
    font-weight: 600;
  }
  .tp-body .tp-rack-dek {
    order: 2;
    margin-bottom: 0.6rem;
  }
  .tp-body .tp-rack-top {
    order: 3;
    justify-content: flex-start;
    gap: 0.15rem 0.7rem;
    margin-top: auto;
    padding: 0 0.95rem 0.85rem;
    font-size: 0.76rem;
  }
  .tp-body .tp-rack-badge {
    order: 1;
    font-size: 0.76rem;
  }
  .tp-body .tp-rack-id {
    order: 2;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.72rem;
    letter-spacing: 0.02em;
    color: var(--tp-slate);
  }
  /* A card with no picture (none on disk, or one that failed to load) is a text card on purpose: no empty box. */
  .tp-body .tp-rack-card-textonly .tp-rack-thumb-wrap,
  .tp-body .tp-rack-card-noimg .tp-rack-thumb-wrap {
    display: none;
  }
  .tp-body .tp-rack-card-textonly,
  .tp-body .tp-rack-card-noimg {
    border-top: 3px solid var(--tp-ink);
  }
  .tp-body .tp-rack-card-textonly .tp-rack-title,
  .tp-body .tp-rack-card-noimg .tp-rack-title {
    padding-top: 1.1rem;
    font-size: 1.18rem;
  }

  /* Phone fixes (2026-11-28): large-phone masthead, readable wide tables. */
  /* Large phones (up to 480 px, e.g. 430 px): the Contents label ("Contenido") pushed the theme button off
     screen, so the button shows its icon only up to 480 px, and the row tightens. */
  @media (max-width: 480px) {
    .tp-masthead-slim .tp-masthead-inner {
      gap: 0.5rem;
    }
    .tp-masthead-slim .tp-brand-title {
      font-size: 0.85rem;
    }
    .tp-masthead-slim .tp-contents-btn [data-en] {
      position: absolute;
      width: 1px;
      height: 1px;
      overflow: hidden;
      clip-path: inset(50%);
      white-space: nowrap;
    }
  }
  /* Tables: a cell may break inside a long word (a DOI) only when the word alone is wider than the cell
     ("break-word" does not shrink a column's minimum width the way "anywhere" does). So a wide table keeps
     readable columns and scrolls sideways in its .tp-table-wrap instead of stacking letters one per line. */
  .tp-body .tp-table th,
  .tp-body .tp-table td {
    overflow-wrap: break-word;
    word-break: normal;
  }
  /* In the Time & Gravity ledger tables, row codes and DOI links read as one token: one line each (the table
     scrolls in its focusable wrapper instead). Other tables keep wrapping their paths and values. */
  .tp-body .tg-ledger-table td:first-child > code,
  .tp-body .tg-ledger-table td > .tp-cite-link {
    overflow-wrap: normal;
    word-break: normal;
    white-space: nowrap;
  }

  /* Magazine pass, phase 2 (2026-11-28): warm paper, fewer boxes, four section fronts on the cover.
     Nothing on a front or in the "More to explore" row is clamped or cut: text wraps and rows size to content. */
  .tp-masthead.tp-masthead-slim {
    border-bottom: 1px solid var(--tp-rule);
  }

  /* One filled button per block. Every other call to action on the cover and the hubs is an underlined text link. */
  .tp-body .tp-text-link,
  .tp-page-cover a.tp-cta:not(.tp-cta-primary),
  .tp-page-cover button.tp-cta:not(.tp-cta-primary),
  .tp-page-hub a.tp-cta:not(.tp-cta-primary) {
    padding: 0;
    border: 0;
    border-radius: 0;
    background: none;
    color: var(--tp-ink);
    font-weight: 600;
    text-decoration: underline;
    text-decoration-thickness: 1px;
    text-underline-offset: 0.22em;
  }
  .tp-body .tp-text-link:hover,
  .tp-page-cover a.tp-cta:not(.tp-cta-primary):hover,
  .tp-page-cover button.tp-cta:not(.tp-cta-primary):hover,
  .tp-page-hub a.tp-cta:not(.tp-cta-primary):hover {
    color: var(--tp-minium);
    text-decoration-thickness: 2px;
  }
  .tp-page-cover .tp-cover-ctas .tp-cta:not(.tp-cta-primary)::after {
    content: "\00a0\2192";
  }
  /* Touch: a text link keeps its look but gets a 44px-tall hit area. Vertical padding on an inline box does not
     move the line it sits in. Buttons (.tp-cta, inline-flex) get a min-height instead. The slim header gets
     the page gutter. */
  @media (max-width: 860px) {
    .tp-body .tp-text-link {
      padding-block: 0.85rem;
    }
    .tp-page-cover a.tp-cta,
    .tp-page-cover button.tp-cta,
    .tp-page-hub a.tp-cta {
      min-height: 44px;
    }
    /* Two links stacked in one paragraph: padded inline boxes would overlap, so each becomes its own row. */
    .tp-body .tp-cover-coders .tp-text-link {
      display: flex;
      align-items: center;
      min-height: 44px;
      padding-block: 0;
    }
    .tp-masthead-slim .tp-masthead-inner {
      padding-inline: 1rem;
    }
    .tp-masthead-slim .tp-tool-btn {
      min-height: 44px;
      min-width: 44px;
    }
  }
  .tp-cover-ctas,
  .tp-series-rack-ctas {
    align-items: center;
    gap: 0.5rem 1.4rem;
  }

  /* Cover sections: one visible hairline above each, and room to breathe. */
  .tp-page-cover .tp-cover-hero {
    padding-bottom: 0;
    border-bottom: 0;
  }
  /* Desktop cover hero: the film takes the wider column and fills it, and the headline grows to fill its own,
     so no empty band is left between the two. Phones keep the single column set above. */
  @media (min-width: 861px) {
    .tp-page-cover .tp-cover-hero {
      grid-template-columns: minmax(0, 0.92fr) minmax(0, 1.08fr);
    }
    .tp-page-cover .tp-cover-hero .tp-h1 {
      font-size: clamp(2.1rem, 3.7vw, 3.5rem);
      max-width: 22ch;
    }
    .tp-page-cover .tp-cover-hero .tp-standfirst {
      max-width: 56ch;
    }
    .tp-page-cover .tp-cover-film,
    .tp-page-cover .tp-cover-figure {
      max-width: none;
      justify-self: stretch;
    }
  }
  /* A section heading that is also a link reads as a heading: ink colour, underline on hover or focus only. */
  .tp-bounty-header .tp-h2 a {
    color: inherit;
    text-decoration: none;
  }
  .tp-bounty-header .tp-h2 a:hover,
  .tp-bounty-header .tp-h2 a:focus-visible {
    text-decoration: underline;
  }
  /* "For builders" on the Bounties and Toolbox hubs: the quick-start steps, below the essays. */
  .tp-builders-box {
    margin: clamp(2.5rem, 5vw, 4rem) 0 0;
    padding: clamp(1.25rem, 2.5vw, 1.75rem) 0 0;
    border-top: 1px solid var(--tp-rule-strong);
  }
  .tp-builders-box > .tp-h2 {
    margin: 0 0 0.25rem;
  }
  .tp-builders-box .tp-studio-quickstart {
    margin-top: 1rem;
  }
  .tp-page-cover .tp-featured-edition-desk.tp-this-week,
  .tp-page-cover .tp-cover-films,
  .tp-fronts,
  .tp-more,
  .tp-page-cover .tp-puzzle-atelier,
  .tp-cover-coders {
    margin: clamp(3rem, 6vw, 5rem) 0 0;
    padding: clamp(1.5rem, 3vw, 2.25rem) 0 0;
    border: 0;
    border-top: 1px solid var(--tp-rule-strong);
    border-radius: 0;
    background: none;
    box-shadow: none;
  }

  /* Section fronts. */
  .tp-fronts {
    display: grid;
    grid-template-columns: minmax(0, 1fr);
    gap: clamp(2.75rem, 5vw, 3.75rem) clamp(2rem, 4.5vw, 4rem);
    align-items: start;
  }
  @media (min-width: 1080px) {
    .tp-fronts {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }
  .tp-front {
    min-width: 0;
  }
  .tp-front-name {
    margin: 0 0 1rem;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.86rem;
    font-weight: 600;
    letter-spacing: 0.04em;
    line-height: 1.3;
    text-transform: uppercase;
  }
  .tp-body .tp-front-name a {
    color: var(--tp-minium);
    text-decoration: none;
  }
  .tp-front-figure {
    display: block;
    margin: 0 0 0.95rem;
  }
  .tp-front-img {
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 9;
    object-fit: cover;
    border-radius: 6px;
    background-color: var(--tp-stone-deep);
  }
  .tp-front-title {
    margin: 0 0 0.55rem;
    font-family: var(--font-serif, Georgia, serif);
    font-size: clamp(1.3rem, 2vw, 1.62rem);
    font-weight: 600;
    line-height: 1.2;
  }
  .tp-body .tp-front-title a,
  .tp-body .tp-front-link,
  .tp-body a.tp-more-title {
    color: var(--tp-ink);
    text-decoration: none;
  }
  .tp-body .tp-front-name a:hover,
  .tp-body .tp-front-title a:hover,
  .tp-body .tp-front-link:hover,
  .tp-body a.tp-more-title:hover {
    text-decoration: underline;
  }
  /* The technical title under a plain headline (phase 3): small grey sans-serif, shown whole. */
  .tp-front-tech {
    margin: -0.25rem 0 0.6rem;
    max-width: 62ch;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.8rem;
    line-height: 1.4;
    color: var(--tp-slate);
  }
  .tp-front-item .tp-front-tech {
    display: block;
    margin: 0.25rem 0 0;
    font-size: 0.78rem;
  }
  .tp-front-dek {
    margin: 0 0 0.55rem;
    max-width: 62ch;
    font-size: 1.02rem;
    line-height: 1.5;
    color: var(--tp-graphite);
  }
  .tp-front-time {
    margin: 0;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.8rem;
    color: var(--tp-slate);
  }
  .tp-front-list {
    margin: 1.15rem 0 0;
    padding: 0;
    list-style: none;
  }
  .tp-front-item {
    padding: 0.75rem 0;
    border-top: 1px solid var(--tp-rule);
  }
  .tp-front-link {
    display: block;
    font-family: var(--font-serif, Georgia, serif);
    font-size: 1.05rem;
    font-weight: 600;
    line-height: 1.3;
  }
  .tp-front-item .tp-front-time {
    display: block;
    margin-top: 0.25rem;
  }
  .tp-front-all {
    margin: 0;
    padding-top: 0.9rem;
    border-top: 1px solid var(--tp-rule);
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.92rem;
  }

  /* "More to explore": a plain name and one plain line each. */
  .tp-more-list {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 1.75rem clamp(1.5rem, 3vw, 2.75rem);
    margin: 0;
    padding: 0;
    list-style: none;
  }
  @media (max-width: 1080px) {
    .tp-more-list {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }
  @media (max-width: 560px) {
    .tp-more-list {
      grid-template-columns: minmax(0, 1fr);
    }
  }
  .tp-more-item {
    min-width: 0;
  }
  /* The newest essays: a strip of four under the cover's hero, and the whole dated list on /latest/. */
  .tp-newest {
    margin: 1.6rem 0 1.8rem;
    padding: 1.2rem 0 1.4rem;
    border-top: 1px solid var(--tp-rule-strong);
    border-bottom: 1px solid var(--tp-rule);
  }
  .tp-newest-list,
  .tp-latest-list {
    margin: 0;
    padding: 0;
    list-style: none;
  }
  .tp-newest-list {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 1.1rem clamp(1.25rem, 2.5vw, 2.25rem);
  }
  .tp-latest-item {
    min-width: 0;
  }
  .tp-body a.tp-latest-title {
    display: inline-block;
    font-family: var(--font-serif, Georgia, serif);
    font-size: 1.14rem;
    font-weight: 600;
    line-height: 1.25;
    color: var(--tp-ink);
    text-decoration: none;
    overflow-wrap: break-word;
  }
  .tp-body a.tp-latest-title:hover {
    text-decoration: underline;
  }
  .tp-standfirst + .tp-series-rack-ctas {
    margin-top: 1.1rem;
  }
  .tp-specialists {
    margin: 2rem 0;
    padding-top: 1.2rem;
    border-top: 1px solid var(--tp-rule-strong);
  }
  .tp-specialists p {
    max-width: 72ch;
    font-size: 0.98rem;
    line-height: 1.6;
    color: var(--tp-graphite);
  }
  .tp-latest-meta {
    display: flex;
    flex-wrap: wrap;
    gap: 0.1rem 0.75rem;
    margin: 0.35rem 0 0;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.84rem;
    line-height: 1.4;
    color: var(--tp-slate);
  }
  .tp-latest-section {
    font-weight: 600;
  }
  .tp-newest-all {
    margin: 1rem 0 0;
  }
  .tp-latest-month {
    margin: 0 0 2.2rem;
    max-width: 52rem;
  }
  .tp-latest-list .tp-latest-item {
    padding: 0.9rem 0;
    border-top: 1px solid var(--tp-rule);
  }
  .tp-latest-list .tp-latest-meta {
    margin: 0;
  }
  .tp-latest-head {
    margin: 0.15rem 0 0;
  }
  .tp-body .tp-latest-list a.tp-latest-title {
    font-size: 1.3rem;
  }
  .tp-latest-line {
    margin: 0.3rem 0 0;
    font-size: 0.98rem;
    line-height: 1.5;
    color: var(--tp-graphite);
  }
  @media (max-width: 1080px) {
    .tp-newest-list {
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }
  }
  @media (max-width: 560px) {
    .tp-newest-list {
      grid-template-columns: minmax(0, 1fr);
    }
  }
  .tp-more-title {
    display: block;
    font-family: var(--font-serif, Georgia, serif);
    font-size: 1.14rem;
    font-weight: 600;
    line-height: 1.25;
    color: var(--tp-ink);
  }
  .tp-more-desc {
    display: block;
    margin-top: 0.35rem;
    font-size: 0.92rem;
    line-height: 1.45;
    color: var(--tp-slate);
  }
  .tp-more-links {
    margin: 0.35rem 0 0;
    padding: 0;
    list-style: none;
    font-size: 0.92rem;
    line-height: 1.7;
  }
  .tp-cover-coders {
    display: flex;
    max-width: none;
    flex-wrap: wrap;
    gap: 0.6rem 2rem;
    font-size: 0.9rem;
    line-height: 1.5;
  }
  .tp-body .tp-cover-coders a {
    color: var(--tp-graphite);
    font-weight: 500;
  }

  /* Essay cards without the box: a picture with soft corners, then type on the page. */
  .tp-body .tp-rack-card {
    border-width: 0;
    border-radius: 0;
    overflow: visible;
    background-color: transparent;
  }
  .tp-body .tp-rack-thumb-wrap {
    border-radius: 6px;
  }
  .tp-body .tp-rack-card > .tp-rack-title,
  .tp-body .tp-rack-card > .tp-rack-dek,
  .tp-body .tp-rack-card > .tp-rack-top {
    padding-inline: 0;
    margin-inline: 0;
  }
  .tp-body .tp-rack-card:hover .tp-rack-title {
    text-decoration: underline;
  }
  /* Series and showcase racks on the hubs: a hairline above instead of a tinted, bordered box. */
  .tp-series-rack,
  .tp-series-rack.tp-series-rack-lead,
  .tp-cross-scale-showcase {
    margin: clamp(2.5rem, 5vw, 4rem) 0 0;
    padding: clamp(1.5rem, 3vw, 2.25rem) 0 0;
    border: 0;
    border-top: 1px solid var(--tp-rule-strong);
    border-radius: 0;
    background: none;
  }
  /* Drawn plates have a cool grey ground baked in; on the light, warm page they take the paper's tint. */
  html:not([data-theme="blueprint"]):not([data-theme="dark"]):not([data-plate-theme="dark"]) .tp-rack-thumb-series,
  html:not([data-theme="blueprint"]):not([data-theme="dark"]):not([data-plate-theme="dark"]) .tp-essay-thumb {
    mix-blend-mode: multiply;
  }
  .tp-body .tp-rack-card-textonly,
  .tp-body .tp-rack-card-noimg {
    border-top: 3px solid var(--tp-ink);
  }
  /* The law-finder's regime buttons had no rule of their own, so in the dark theme they kept the browser's
     light button face under light text (found by the dark-theme axe run of 2026-11-28). */
  .tp-sym-regime-btn {
    appearance: none;
    padding: 0.4rem 0.8rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 6px;
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
    font: inherit;
    font-size: 0.86rem;
    cursor: pointer;
  }
  .tp-sym-regime-btn[aria-pressed="true"] {
    border-color: var(--tp-ink);
    background-color: var(--tp-ink);
    color: var(--tp-vellum);
  }

  /* Plain headlines (magazine pass, phase 3): a card, the cover and the Contents list lead with the plain
     headline from tools/folios/headlines.py; the technical title sits beneath it in small grey sans-serif.
     On the essay page the headline is a line above the unchanged technical <h1>. */
  .tp-body .tp-rack-dek-tech {
    /* Shown whole: nothing clamps .tp-rack-dek since phase 2, so no reset is needed here. */
    margin-top: 0.35rem;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.78rem;
    line-height: 1.4;
    color: var(--tp-slate);
  }
  .tp-headline-eyebrow {
    max-width: 46ch;
    margin: 0.5rem 0 0.45rem;
    font-family: var(--font-serif, Georgia, serif);
    font-size: clamp(1.3rem, 2.3vw, 1.75rem);
    font-style: italic;
    font-weight: 500;
    line-height: 1.2;
    color: var(--tp-ink);
  }
  .tp-this-week .tp-spotlight-tech {
    margin: -0.2rem 0 0.6rem;
    max-width: 52ch;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.82rem;
    line-height: 1.4;
    color: var(--tp-slate);
  }
  .tp-coming-tech {
    display: block;
    margin-top: 0.2rem;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.76rem;
    line-height: 1.35;
    color: var(--tp-slate);
  }
  .tp-bounty-tech {
    margin: 0;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.78rem;
    line-height: 1.4;
    color: var(--tp-slate);
  }
  .tp-body .tp-bounty-title {
    font-family: var(--font-serif, Georgia, serif);
    font-size: 1.12rem;
    font-weight: 600;
  }

  /* Law 24: Phenomenon-first Interactive Playgrounds & Layer 2 Deep Lab Drawer */
  .tp-playground {
    margin: 1.5rem 0 1.25rem;
    padding: clamp(1rem, 2.2vw, 1.55rem);
    border: 1.5px solid var(--tp-rule-strong);
    border-radius: 14px;
    background-color: var(--tp-vellum);
    box-shadow: var(--tp-shadow-card);
  }

  .tp-pg-head {
    margin: 0 0 0.9rem;
  }

  .tp-pg-kicker {
    display: inline-block;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--tp-minium);
    margin-bottom: 0.25rem;
  }

  .tp-pg-title {
    margin: 0 0 0.35rem;
    font-family: var(--tp-font-editorial, Georgia, serif);
    font-size: clamp(1.22rem, 1.9vw, 1.55rem);
    font-weight: 700;
    line-height: 1.24;
    color: var(--tp-ink);
  }

  .tp-pg-prompt {
    margin: 0;
    font-family: var(--tp-font-editorial, Georgia, serif);
    font-size: 1rem;
    line-height: 1.55;
    color: var(--tp-graphite);
    max-width: 68ch;
  }

  .tp-pg-stage-wrap {
    position: relative;
    margin: 0.75rem 0;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 10px;
    overflow: hidden;
    background-color: var(--tp-stone);
  }

  .tp-pg-canvas {
    width: 100%;
    height: auto;
    aspect-ratio: 760 / 400;
    display: block;
    touch-action: none;
    cursor: pointer;
    user-select: none;
  }

  .tp-pg-bar {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.55rem;
    margin: 0.8rem 0 0.75rem;
  }

  .tp-pg-btn {
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.9rem;
    font-weight: 600;
    min-height: 2.5rem;
    padding: 0.42rem 0.9rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 999px;
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    cursor: pointer;
    transition: background-color 140ms ease, border-color 140ms ease, color 140ms ease;
  }

  .tp-pg-btn:hover {
    border-color: var(--tp-ink);
    background-color: var(--tp-stone-deep);
  }

  .tp-pg-btn[aria-pressed="true"] {
    background-color: var(--tp-prussian);
    border-color: var(--tp-prussian);
    color: var(--tp-vellum);
  }

  .tp-pg-btn-accent {
    background-color: var(--tp-minium);
    border-color: var(--tp-minium);
    color: var(--tp-vellum);
  }

  .tp-pg-btn-accent:hover {
    opacity: 0.92;
    background-color: var(--tp-minium);
    border-color: var(--tp-minium);
  }

  .tp-pg-range-wrap {
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    min-height: 2.5rem;
    padding: 0.25rem 0.75rem;
    border: 1px solid var(--tp-rule);
    border-radius: 999px;
    background-color: var(--tp-stone);
  }

  .tp-pg-range-label {
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.85rem;
    font-weight: 600;
    color: var(--tp-ink);
    white-space: nowrap;
  }

  .tp-pg-range {
    width: clamp(6.5rem, 15vw, 10rem);
    accent-color: var(--tp-minium);
    cursor: pointer;
  }

  .tp-pg-readout {
    display: none;
  }

  @media (max-width: 640px) {
    .tp-pg-readout {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(7.5rem, 1fr));
      gap: 0.35rem 1rem;
      margin: 0 0 0.75rem;
    }

    .tp-pg-readout dt {
      font-family: var(--tp-font-ui, system-ui, sans-serif);
      font-size: 0.85rem;
      color: var(--tp-graphite);
    }

    .tp-pg-readout dd {
      margin: 0;
      font-family: var(--font-mono, monospace);
      font-size: 1.45rem;
      font-weight: 700;
      color: var(--tp-ink);
    }

    .tp-pg-readout .tp-pg-readout-good {
      color: var(--tp-verdigris);
    }

    .tp-pg-readout .tp-pg-readout-bad {
      color: var(--tp-minium);
    }
  }

  .tp-essay-series {
    margin: 0.35rem 0 0.6rem;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.95rem;
    color: var(--tp-slate);
  }

  .tp-pg-insight {
    padding: 0.72rem 0.95rem;
    border-left: 3px solid var(--tp-prussian);
    border-radius: 0 8px 8px 0;
    background-color: var(--tp-stone);
    font-family: var(--tp-font-editorial, Georgia, serif);
    font-size: 0.98rem;
    line-height: 1.5;
    color: var(--tp-ink);
    min-height: 2.6rem;
  }

  .tp-pg-bridge {
    display: flex;
    justify-content: flex-end;
    margin-top: 0.65rem;
  }

  .tp-pg-bridge-btn {
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.88rem;
    font-weight: 600;
    min-height: 2.5rem;
    padding: 0.35rem 0.85rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 999px;
    background-color: var(--tp-vellum);
    color: var(--tp-prussian);
    cursor: pointer;
    transition: background-color 140ms ease, border-color 140ms ease, color 140ms ease;
  }

  .tp-pg-bridge-btn:hover {
    background-color: var(--tp-stone-deep);
    border-color: var(--tp-prussian);
  }

  .tp-deep-lab-drawer {
    margin: 0.85rem 0 1.75rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 12px;
    background-color: var(--tp-stone);
  }

  .tp-deep-lab-summary {
    display: flex;
    flex-direction: column;
    gap: 0.18rem;
    padding: 0.85rem 1.1rem;
    cursor: pointer;
    list-style: none;
    user-select: none;
    color: var(--tp-ink);
  }

  .tp-deep-lab-summary::-webkit-details-marker {
    display: none;
  }

  .tp-deep-lab-title {
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.95rem;
    font-weight: 700;
    color: var(--tp-ink);
  }

  .tp-deep-lab-title::before {
    content: "▸ ";
    display: inline-block;
    color: var(--tp-prussian);
    margin-right: 0.25rem;
  }

  .tp-deep-lab-drawer[open] .tp-deep-lab-title::before {
    content: "▾ ";
  }

  .tp-deep-lab-hint {
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.82rem;
    color: var(--tp-slate);
  }

  .tp-deep-lab-body {
    padding: 0.25rem 0.9rem 1rem;
  }

  .tp-deep-lab-body .tp-plate {
    margin-top: 0.35rem;
  }

  @media (max-width: 720px) {
    .tp-playground {
      padding: 0.85rem;
      border-radius: 10px;
    }

    .tp-pg-bar {
      gap: 0.45rem;
    }

    .tp-pg-btn,
    .tp-pg-range-wrap,
    .tp-pg-bridge-btn {
      font-size: 0.86rem;
      min-height: 2.75rem;
    }

    .tp-pg-bridge {
      justify-content: stretch;
    }

    .tp-pg-bridge-btn {
      width: 100%;
      text-align: center;
    }

    .tp-deep-lab-body {
      padding: 0.15rem 0.5rem 0.75rem;
    }
  }
}

  /* Phone width: a long file name, link or label must wrap inside its column instead of widening it.
     Found by the 390 px Playwright sweep of 2026-11-21 (plate header actions, colophon, toolbox pills, skill source). */
  .tp-plate-head,
  .tp-plate-head-actions,
  .tp-plate-head-actions > *,
  .tp-colophon-grid,
  .tp-colophon-cell,
  .tp-bounty-pills,
  .tp-bounty-pill,
  .tp-method-body > *,
  .tp-proof-spine > *,
  .tp-proof-stage-block,
  .tp-skill-source-summary {
    min-width: 0;
    max-width: 100%;
    overflow-wrap: anywhere;
  }
  @media (max-width: 560px) {
    .tp-colophon-grid,
    .tp-method-body {
      grid-template-columns: minmax(0, 1fr);
    }
    .tp-bounty-pill,
    .tp-plate-head-actions > * {
      white-space: normal;
    }
  }

  /* In-page jumps (jump-bar pills, #anchors, source links) land below what is stuck to the top of the screen:
     the masthead, plus the one bar a page type keeps under it. Outside any layer, so it replaces the
     scroll-padding-top that styles.css sets for the older shared header. Heights are the bars' own:
     masthead 3.5rem + 1px border; act bar 3.4rem; essay bar 3.7rem; the Cult Classics generation rail and the
     Sagrada era rail end 7.4rem down; the Time & Gravity bar sticks from 981px up and ends 7.2rem down.
     tests/test_mobile_contents_browser.py measures the real bars against these. */
  html:has(.tp-body) {
    --tp-masthead-h: calc(3.5rem + 1px);
    --tp-sticky-stack: var(--tp-masthead-h);
    scroll-padding-top: calc(var(--tp-sticky-stack) + 0.75rem);
  }

  html:has(.tp-act-jump-bar) {
    --tp-sticky-stack: calc(var(--tp-masthead-h) + 3.4rem);
  }

  html:has(.tp-essay-jump-bar) {
    --tp-sticky-stack: calc(var(--tp-masthead-h) + 3.7rem);
  }

  html:has(.cc-gen-rail),
  html:has(.sf-era-rail) {
    --tp-sticky-stack: 7.4rem;
  }

  @media (min-width: 981px) {
    html:has(.tg-jump-bar) {
      --tp-sticky-stack: 7.2rem;
    }
  }
"""


def update_informatico_css() -> None:
    css_path = ROOT / "src" / "informatico.css"
    css = css_path.read_text(encoding="utf-8")
    marker = "/* 5-Act Long-Form Editorial Magazine & Informatico.ai Styles */"
    if marker in css:
        css = css.split(marker)[0].rstrip() + "\n}\n"

    addition = f"""  {marker}
  .tp-rack-grid {{
    grid-template-columns: repeat(3, minmax(0, 1fr));
  }}

  @media (max-width: 980px) {{
    .tp-rack-grid {{
      grid-template-columns: repeat(2, minmax(0, 1fr));
    }}
  }}

  @media (max-width: 640px) {{
    .tp-rack-grid {{
      grid-template-columns: 1fr;
    }}
  }}

  .tp-reading-meta {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-bottom: 0.85rem;
  }}

  .tp-meta-pill {{
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    padding: 0.22rem 0.55rem;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule-strong);
    color: var(--tp-graphite);
  }}

  .tp-meta-pill-verified {{
    border-color: var(--tp-verdigris);
    color: var(--tp-verdigris);
    background-color: var(--tp-verdigris-soft);
  }}

  .tp-dropcap::first-letter {{
    float: left;
    font-family: var(--font-display, Georgia, serif);
    font-size: 3.35rem;
    line-height: 0.84;
    padding-right: 0.55rem;
    padding-top: 0.12rem;
    color: var(--tp-minium);
    font-weight: 700;
  }}

  .tp-pullquote {{
    margin: 1.4rem 0;
    padding: 1rem 1.25rem;
    background-color: var(--tp-vellum);
    border-left: 4px solid var(--tp-minium);
    border-top: 1px solid var(--tp-rule);
    border-bottom: 1px solid var(--tp-rule);
    font-family: var(--font-display, Georgia, serif);
    font-size: 1.12rem;
    font-style: italic;
    line-height: 1.45;
    color: var(--tp-ink);
  }}

  .tp-pullquote p {{
    margin: 0;
  }}

  .tp-analogy-box {{
    margin: 1rem 0 1.35rem;
    padding: 0.9rem 1.1rem;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule-strong);
    border-left: 3px solid var(--tp-prussian);
    font-size: 0.92rem;
    color: var(--tp-ink);
  }}

  .tp-walkthrough-box {{
    margin: 0.85rem 0 1.15rem;
    padding: 0.95rem 1.15rem;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule-strong);
    border-top: 3px solid var(--tp-verdigris);
  }}

  .tp-walkthrough-box h3 {{
    margin: 0 0 0.45rem 0;
    font-size: 0.95rem;
    font-family: var(--font-mono, monospace);
    text-transform: uppercase;
    letter-spacing: 0.05em;
    color: var(--tp-verdigris);
  }}

  .tp-walkthrough-box ol {{
    margin: 0;
    padding-left: 1.2rem;
    font-size: 0.88rem;
    line-height: 1.5;
  }}

  .tp-walkthrough-box li {{
    margin-bottom: 0.35rem;
  }}

  .tp-cf-bridge-box {{
    margin: 1.15rem 0 1.4rem;
    padding: 1.05rem 1.2rem;
    background-color: var(--tp-vellum);
    border: 1.5px solid var(--tp-verdigris);
    border-left: 5px solid var(--tp-verdigris);
  }}

  .tp-cf-bridge-box h3 {{
    margin: 0 0 0.45rem 0;
    font-family: var(--font-mono, monospace);
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--tp-verdigris);
  }}

  .tp-cf-bridge-box p {{
    margin: 0;
    font-size: 0.93rem;
  }}

  .tp-discovery-news-box {{
    margin: 1.15rem 0;
    padding: 1.05rem 1.2rem;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule-strong);
    border-left: 5px solid var(--tp-prussian);
  }}

  .tp-discovery-news-box h3 {{
    margin: 0.25rem 0 0.45rem 0;
    font-size: 1.02rem;
    color: var(--tp-ink);
  }}

  .tp-discovery-news-box p {{
    margin: 0;
    font-size: 0.92rem;
    line-height: 1.55;
  }}

  .tp-cite-link {{
    color: var(--tp-prussian);
    text-decoration: underline;
    text-underline-offset: 2px;
    font-weight: 600;
  }}

  .tp-scite-badge-link {{
    display: inline-block;
    font-family: var(--font-mono, monospace);
    font-size: 0.72rem;
    font-weight: 600;
    color: var(--tp-verdigris);
    text-decoration: none;
    padding: 0.08rem 0.38rem;
    border: 1px solid var(--tp-verdigris);
    background-color: var(--tp-verdigris-soft);
  }}

  .tp-scite-strip {{
    margin: 1rem 0 1.35rem;
    padding: 1rem 1.15rem;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-prussian);
    font-size: 0.88rem;
  }}

  .tp-scite-strip h3 {{
    margin: 0 0 0.45rem 0;
    font-family: var(--font-mono, monospace);
    font-size: 0.78rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--tp-prussian);
  }}

  .tp-discovery-steps {{
    margin: 0.6rem 0 0;
    padding-left: 1.2rem;
    font-size: 0.85rem;
    line-height: 1.48;
  }}

  .tp-discovery-steps li {{
    margin-bottom: 0.3rem;
  }}

  .tp-sources-list {{
    font-size: 0.84rem;
    line-height: 1.5;
    color: var(--tp-graphite);
    padding-left: 1.25rem;
  }}

  .tp-sources-list li {{
    margin-bottom: 0.4rem;
  }}

  .tp-sponsor-slot {{
    min-height: 176px;
    padding: 1rem;
    background-color: var(--tp-vellum);
    border: 1px dashed var(--tp-rule-strong);
    border-top: 3px solid var(--tp-ochre);
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  .tp-sponsor-kicker {{
    display: inline-block;
    font-family: var(--font-mono, monospace);
    font-size: 0.64rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--tp-sienna);
    margin-bottom: 0.35rem;
  }}

  .tp-rail code,
  .tp-spec-plate code,
  .tp-sponsor-slot code,
  .tp-scite-strip code {{
    overflow-wrap: anywhere;
    word-break: break-word;
  }}

  .tp-editorial-figure {{
    margin: 0 0 1.6rem 0;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule-strong);
    border-top: 3px solid var(--tp-prussian);
    overflow: hidden;
  }}

  .tp-editorial-badge-bar {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    flex-wrap: wrap;
    gap: 0.5rem;
    padding: 0.45rem 0.85rem;
    background-color: var(--tp-stone);
    border-bottom: 1px solid var(--tp-rule);
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--tp-graphite);
  }}

  .tp-editorial-img {{
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 9;
    object-fit: cover;
    background-color: var(--tp-stone);
  }}

  .tp-editorial-caption {{
    padding: 0.75rem 1rem;
    font-size: 0.84rem;
    line-height: 1.5;
    color: var(--tp-ink);
    border-top: 1px solid var(--tp-rule);
  }}

  .tp-drawn-note {{
    display: block;
    margin-top: 0.35rem;
    font-size: 0.78rem;
    color: var(--tp-graphite);
  }}

  .tp-dispatch-plate-wrap {{
    margin: -0.25rem 0 0.85rem 0;
    border: 1px solid var(--tp-rule-strong);
    overflow: hidden;
    background-color: var(--tp-stone);
  }}

  .tp-dispatch-thumb {{
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 9;
    object-fit: cover;
  }}

  .tp-utopia-showcase {{
    margin: 1.5rem 0 2.2rem 0;
    padding: 1.5rem;
    background-color: var(--tp-vellum);
    border: 1.5px solid var(--tp-rule-strong);
    border-top: 4px solid var(--tp-prussian);
  }}

  .tp-utopia-diptych {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1.25rem;
    margin: 1.25rem 0;
  }}

  @media (max-width: 920px) {{
    .tp-utopia-diptych {{
      grid-template-columns: 1fr;
    }}
  }}


  .tp-human-potential-box {{
    margin: 1.15rem 0;
    padding: 1rem 1.2rem;
    background-color: var(--tp-verdigris-soft);
    border: 1px solid var(--tp-verdigris);
    border-left: 5px solid var(--tp-verdigris);
    font-size: 0.92rem;
    line-height: 1.55;
    color: var(--tp-ink);
  }}

  .tp-human-potential-box p {{
    margin: 0.25rem 0 0 0;
  }}

  .tp-sweep-btn[aria-pressed="true"] {{
    background-color: var(--tp-verdigris);
    border-color: var(--tp-verdigris);
    color: var(--tp-vellum);
  }}

  .tp-lens-bar {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.35rem;
    align-items: center;
  }}

  .tp-lens-btn {{
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    font-weight: 600;
    padding: 0.28rem 0.58rem;
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    border: 1px solid var(--tp-rule-strong);
    cursor: pointer;
    transition: background-color 150ms ease, color 150ms ease, transform 150ms ease;
  }}

  .tp-lens-btn[aria-pressed="true"] {{
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    border-color: var(--tp-prussian);
  }}

  .tp-lens-btn-util {{
    border-style: dashed;
  }}

  .tp-svg-wrap,
  .tp-webgl-wrap {{
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    height: 100%;
    background-color: var(--tp-vellum);
  }}

  .tp-svg-wrap .tp-plate-head,
  .tp-webgl-wrap .tp-plate-head {{
    min-height: 44px;
    margin-bottom: 0.45rem;
    padding-bottom: 0.42rem;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.45rem;
  }}

  .tp-plate-live-badge {{
    display: inline-flex;
    align-items: center;
    height: 24px;
    padding: 0 0.5rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.67rem;
    font-weight: 700;
    color: var(--tp-prussian);
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule-strong);
    white-space: nowrap;
  }}

  .tp-svg-wrap .tp-svg-stage,
  .tp-webgl-wrap .tp-webgl-canvas,
  .tp-webgl-wrap .tp-lens-svg {{
    width: 100%;
    height: 265px;
    margin-top: 0;
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule-strong);
    box-sizing: border-box;
  }}

  .tp-lens-svg:not([hidden]),
  .tp-webgl-canvas:not([hidden]) {{
    display: block;
  }}

  .tp-lens-svg[hidden],
  .tp-webgl-canvas[hidden] {{
    display: none;
  }}

  .tp-stage-axis-hud {{
    margin-top: 0.42rem;
    padding: 0.34rem 0.62rem;
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule);
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    line-height: 1.35;
    color: var(--tp-graphite);
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.4rem;
  }}

  .tp-svg-beacon {{
    transition: transform 320ms cubic-bezier(0.22, 1, 0.36, 1);
  }}

  .tp-svg-stage path,
  .tp-svg-stage polygon,
  .tp-svg-stage circle,
  .tp-svg-stage rect {{
    transition: d 180ms ease, points 180ms ease, r 180ms ease, cx 180ms ease, cy 180ms ease, x 180ms ease, fill 180ms ease;
  }}

  @media (prefers-reduced-motion: no-preference) {{
    @keyframes tpSvgDashFlow {{
      to {{
        stroke-dashoffset: -24;
      }}
    }}

    @keyframes tpBeaconPulse {{
      0%, 100% {{
        r: 12px;
        stroke-opacity: 0.85;
      }}
      50% {{
        r: 17px;
        stroke-opacity: 0.35;
      }}
    }}

    .tp-svg-flow-line {{
      animation: tpSvgDashFlow var(--tp-flow-duration, 1.8s) linear infinite;
    }}

    .tp-svg-beacon-ring {{
      animation: tpBeaconPulse 2.2s ease-in-out infinite;
    }}

    @keyframes tpWavefrontExpand {{
      0% {{
        r: 6px;
        stroke-opacity: 0.78;
        fill-opacity: 0.18;
      }}
      100% {{
        r: 34px;
        stroke-opacity: 0;
        fill-opacity: 0;
      }}
    }}

    .tp-wave-ring {{
      animation: tpWavefrontExpand 2.6s cubic-bezier(0.16, 1, 0.3, 1) infinite;
    }}

    .tp-wave-ring-2 {{
      animation-delay: 0.86s;
    }}

    .tp-wave-ring-3 {{
      animation-delay: 1.72s;
    }}
  }}

  /* Widescreen Full-Viewport Editorial Grid, Split-Stage Workbench & Motion Plate Controls */
  @media (min-width: 1520px) {{
    .tp-rack-grid {{
      grid-template-columns: repeat(4, minmax(0, 1fr));
    }}
  }}

  @media (min-width: 1360px) {{
    .tp-folio-layout {{
      grid-template-columns: minmax(0, 2.35fr) minmax(300px, 0.78fr);
      gap: 2.5rem;
    }}

    .tp-dispatch-list {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 1.35rem;
    }}
  }}

  .tp-plate-head-actions {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.55rem;
  }}

  .tp-plate-split-workbench {{
    display: grid;
    grid-template-columns: 1fr;
    gap: 1.15rem;
    align-items: stretch;
  }}

  @media (min-width: 1220px) {{
    .tp-plate-split-workbench[data-layout-mode="split"] {{
      grid-template-columns: minmax(0, 1.06fr) minmax(0, 0.94fr);
    }}
  }}

  .tp-plate-col-svg,
  .tp-plate-col-webgl {{
    min-width: 0;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
  }}

  .tp-plate-col-webgl .tp-webgl-wrap {{
    margin-top: 0;
    height: 100%;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
  }}

  .tp-layout-toggle-btn[aria-pressed="true"] {{
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    border-color: var(--tp-prussian);
  }}

  .tp-media-mode-bar {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.35rem;
  }}

  .tp-media-mode-btn {{
    font-family: var(--font-mono, monospace);
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    padding: 0.2rem 0.52rem;
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
    border: 1px solid var(--tp-rule-strong);
    cursor: pointer;
    transition: background-color 140ms ease, color 140ms ease, border-color 140ms ease;
  }}

  .tp-media-mode-btn[aria-pressed="true"] {{
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    border-color: var(--tp-prussian);
  }}

  .tp-editorial-media-stage {{
    position: relative;
    width: 100%;
    aspect-ratio: 16 / 9;
    background-color: var(--tp-stone);
    overflow: hidden;
  }}

  .tp-editorial-svg-overlay {{
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 2;
  }}

  .tp-svg-particle {{
    transition: r 150ms ease, fill-opacity 150ms ease;
  }}

  .tp-vector-arrow line,
  .tp-vector-arrow polygon {{
    transition: transform 160ms ease, stroke 160ms ease, fill 160ms ease;
  }}

  .tp-volumes-grid {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1.25rem;
    margin: 1.25rem 0 2rem 0;
  }}

  @media (max-width: 1100px) {{
    .tp-volumes-grid {{
      grid-template-columns: 1fr;
    }}
  }}

  .tp-volume-card {{
    background-color: var(--tp-vellum);
    border: 1.5px solid var(--tp-rule-strong);
    border-top: 4px solid var(--tp-prussian);
    padding: 1.25rem;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    gap: 1rem;
  }}

  .tp-volume-card h3 {{
    margin: 0.35rem 0 0.55rem 0;
    font-size: 1.08rem;
    line-height: 1.35;
    color: var(--tp-ink);
  }}

  .tp-volume-card p {{
    margin: 0 0 0.75rem 0;
    font-size: 0.88rem;
    line-height: 1.52;
    color: var(--tp-graphite);
  }}

  .tp-volume-folios {{
    font-family: var(--font-mono, monospace);
    font-size: 0.78rem;
    padding: 0.5rem 0.65rem;
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule);
    margin-bottom: 0.35rem;
  }}

  .tp-volume-card[data-volume-active="true"] {{
    border-color: var(--tp-verdigris);
    border-top-width: 4px;
    border-top-color: var(--tp-verdigris);
    background-color: var(--tp-verdigris-soft);
  }}

  .tp-volume-pillar-grid {{
    display: flex;
    flex-direction: column;
    gap: 0.32rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.74rem;
    padding: 0.55rem 0.68rem;
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule);
    margin-bottom: 0.45rem;
  }}

  .tp-vol-pillar-row {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.35rem;
    line-height: 1.4;
  }}

  .tp-vol-p-tag {{
    display: inline-block;
    min-width: 3.1rem;
    text-align: center;
    font-size: 0.64rem;
    font-weight: 700;
    padding: 0.08rem 0.32rem;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule-strong);
    color: var(--tp-prussian);
  }}

  .tp-volume-card-actions {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    align-items: center;
  }}

  .tp-volume-nav-bar {{
    background-color: var(--tp-vellum);
    border-bottom: 1px solid var(--tp-rule-strong);
    padding: 0.42rem clamp(1.1rem, 2.4vw, 2.75rem);
    position: relative;
    z-index: 35;
  }}

  .tp-volume-nav-inner {{
    max-width: clamp(1440px, 95vw, 1880px);
    margin: 0 auto;
  }}

  .tp-volume-nav-top {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    min-height: 30px;
    gap: 0.65rem;
  }}

  .tp-breadcrumb-list {{
    list-style: none;
    margin: 0;
    padding: 0;
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.38rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.73rem;
    line-height: 1;
  }}

  .tp-crumb-item {{
    display: inline-flex;
    align-items: center;
    min-height: 28px;
    line-height: 1;
  }}

  .tp-crumb-link {{
    display: inline-flex;
    align-items: center;
    height: 28px;
    line-height: 1;
    color: var(--tp-graphite);
    text-decoration: none;
    font-weight: 600;
    padding: 0 0.42rem;
    border-radius: 2px;
    box-sizing: border-box;
  }}

  .tp-crumb-link:hover {{
    color: var(--tp-ink);
    background-color: var(--tp-mortar);
    text-decoration: underline;
  }}

  .tp-crumb-sep {{
    display: inline-flex;
    align-items: center;
    height: 28px;
    line-height: 1;
    color: var(--tp-slate);
    opacity: 0.65;
    user-select: none;
  }}

  .tp-crumb-current {{
    color: var(--tp-ink);
    display: inline-flex;
    flex-wrap: wrap;
    align-items: center;
    min-height: 28px;
    line-height: 1;
    gap: 0.35rem;
  }}

  .tp-crumb-title {{
    color: var(--tp-graphite);
    font-weight: 500;
  }}

  .tp-vol-hub-link,
  .tp-crumb-vol-tag {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    height: 28px;
    line-height: 1;
    font-family: var(--font-mono, monospace);
    font-size: 0.67rem;
    font-weight: 700;
    color: var(--tp-verdigris);
    background-color: var(--tp-verdigris-soft);
    border: 1px solid var(--tp-verdigris);
    padding: 0 0.52rem;
    text-decoration: none;
    box-sizing: border-box;
    white-space: nowrap;
  }}

  .tp-vol-hub-link:hover {{
    background-color: var(--tp-verdigris);
    color: var(--tp-vellum);
  }}

  .tp-volume-nav-left,
  .tp-volume-nav-right {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.42rem;
  }}

  .tp-crumb-drawer {{
    position: relative;
    display: inline-flex;
    align-items: center;
  }}

  .tp-crumb-drawer-toggle {{
    list-style: none;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    height: 28px;
    line-height: 1;
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    font-weight: 700;
    padding: 0 0.68rem;
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    border: 1px solid var(--tp-prussian);
    cursor: pointer;
    user-select: none;
    box-sizing: border-box;
    white-space: nowrap;
  }}

  .tp-crumb-drawer-toggle::-webkit-details-marker {{
    display: none;
  }}

  .tp-crumb-drawer[open] .tp-crumb-drawer-toggle {{
    background-color: var(--tp-verdigris);
    color: var(--tp-vellum);
    border-color: var(--tp-verdigris);
  }}

  .tp-crumb-drawer-panel {{
    position: absolute;
    right: 0;
    top: calc(100% + 0.45rem);
    width: min(1220px, 95vw);
    max-height: 82vh;
    overflow-y: auto;
    background-color: var(--tp-vellum);
    border: 1.5px solid var(--tp-ink);
    box-shadow: var(--tp-shadow-flyout);
    padding: 1rem 1.15rem;
    z-index: 60;
    display: flex;
    flex-direction: column;
    gap: 0.85rem;
  }}

  .tp-crumb-drawer-section {{
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
  }}

  .tp-crumb-drawer-section + .tp-crumb-drawer-section {{
    padding-top: 0.72rem;
    border-top: 1px solid var(--tp-rule-strong);
  }}

  .tp-crumb-drawer-header {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
  }}

  .tp-topic-mega-grid {{
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    gap: 0.65rem;
  }}

  @media (max-width: 1120px) {{
    .tp-topic-mega-grid {{
      grid-template-columns: repeat(3, minmax(0, 1fr));
    }}
  }}

  @media (max-width: 720px) {{
    .tp-topic-mega-grid {{
      grid-template-columns: 1fr;
    }}
  }}

  .tp-topic-col {{
    display: flex;
    flex-direction: column;
    gap: 0.32rem;
    padding: 0.55rem;
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule);
    border-top: 3px solid var(--tp-prussian);
  }}

  .tp-topic-col[data-active-topic="true"] {{
    border-top-color: var(--tp-verdigris);
    background-color: var(--tp-verdigris-soft);
  }}

  .tp-topic-col-head {{
    display: flex;
    flex-direction: column;
    gap: 0.1rem;
    text-decoration: none;
    color: var(--tp-ink);
    padding-bottom: 0.35rem;
    border-bottom: 1px solid var(--tp-rule);
    font-family: var(--font-mono, monospace);
    font-size: 0.71rem;
  }}

  .tp-topic-roman {{
    font-size: 0.61rem;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    color: var(--tp-graphite);
  }}

  .tp-topic-article-list {{
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
  }}

  .tp-topic-article-link {{
    display: flex;
    flex-direction: column;
    gap: 0.08rem;
    padding: 0.28rem 0.42rem;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule);
    text-decoration: none;
    color: var(--tp-ink);
    font-size: 0.71rem;
    line-height: 1.25;
  }}

  .tp-topic-article-link:hover {{
    border-color: var(--tp-prussian);
    background-color: var(--tp-mortar);
  }}

  .tp-topic-article-link[data-active-folio="true"] {{
    background-color: var(--tp-verdigris);
    border-color: var(--tp-verdigris);
    color: var(--tp-vellum);
  }}

  .tp-topic-article-top {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-family: var(--font-mono, monospace);
    font-size: 0.65rem;
  }}

  .tp-topic-vol-chip {{
    font-style: normal;
    font-size: 0.59rem;
    opacity: 0.8;
  }}

  .tp-topic-article-title {{
    font-size: 0.69rem;
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
  }}

  .tp-archive-disclosure {{
    margin: 1.75rem 0;
    border: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-vellum);
  }}

  .tp-archive-summary {{
    list-style: none;
    cursor: pointer;
    padding: 0.75rem 1rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: var(--tp-ink);
    display: flex;
    justify-content: space-between;
    align-items: center;
  }}

  .tp-archive-summary::-webkit-details-marker {{
    display: none;
  }}

  .tp-archive-disclosure[open] .tp-archive-summary {{
    border-bottom: 1px solid var(--tp-rule);
  }}

  .tp-archive-disclosure .tp-dispatch-stream {{
    padding: 1rem;
    margin: 0;
  }}

  .tp-vol-active-badge {{
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    padding: 0.22rem 0.55rem;
    background-color: var(--tp-verdigris-soft);
    border: 1px solid var(--tp-verdigris);
    color: var(--tp-verdigris);
  }}

  .tp-vol-tab-group,
  .tp-pillar-vol-filter,
  .tp-vol-stepper-links {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.32rem;
  }}

  .tp-vol-filter-kicker,
  .tp-vol-step-pos,
  .tp-vol-sibling-label {{
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    font-weight: 600;
    color: var(--tp-graphite);
  }}

  .tp-vol-nav-pill,
  .tp-vol-filter-btn,
  .tp-vol-step-link {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    height: 28px;
    line-height: 1;
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    font-weight: 600;
    padding: 0 0.55rem;
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    border: 1px solid var(--tp-rule-strong);
    text-decoration: none;
    cursor: pointer;
    box-sizing: border-box;
    white-space: nowrap;
  }}

  .tp-vol-step-link:hover,
  .tp-vol-nav-pill:hover {{
    background-color: var(--tp-mortar);
  }}

  .tp-vol-nav-pill[aria-pressed="true"],
  .tp-vol-filter-btn[aria-pressed="true"] {{
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    border-color: var(--tp-prussian);
  }}

  .tp-volume-sibling-bar {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.45rem;
    padding-top: 0.42rem;
    border-top: 1px dashed var(--tp-rule);
  }}
  .tp-volume-sibling-bar[hidden] {{
    display: none;
  }}

  .tp-vol-sibling-list {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.32rem;
  }}

  .tp-vol-sibling-pill {{
    font-family: var(--font-mono, monospace);
    font-size: 0.67rem;
    padding: 0.18rem 0.48rem;
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule);
    color: var(--tp-ink);
    text-decoration: none;
  }}

  .tp-vol-sibling-pill[data-active-folio="true"] {{
    background-color: var(--tp-verdigris);
    border-color: var(--tp-verdigris);
    color: var(--tp-vellum);
    font-weight: 700;
  }}

  .tp-es-dossier {{
    margin: 1.15rem 0 1.4rem 0;
    border: 1.5px solid var(--tp-prussian);
    background-color: var(--tp-vellum);
  }}
  .tp-es-summary {{
    list-style: none;
    cursor: pointer;
    padding: 0.68rem 1rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.76rem;
    color: var(--tp-prussian);
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
    background-color: var(--tp-stone);
  }}
  .tp-es-summary::-webkit-details-marker {{
    display: none;
  }}
  .tp-es-badge {{
    font-size: 0.68rem;
    font-weight: 700;
    padding: 0.14rem 0.48rem;
    border: 1px solid var(--tp-prussian);
    background-color: var(--tp-vellum);
    color: var(--tp-prussian);
  }}
  .tp-es-body {{
    padding: 0.9rem 1.1rem;
    border-top: 1px solid var(--tp-rule);
    font-size: 0.92rem;
    line-height: 1.58;
    color: var(--tp-ink);
  }}
  .tp-es-body p {{
    margin: 0 0 0.65rem 0;
  }}
  .tp-es-body p:last-child {{
    margin-bottom: 0;
  }}
  .tp-matrix-status-bar {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.65rem;
    margin-top: 0.55rem;
    padding: 0.42rem 0.75rem;
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule);
    font-family: var(--font-mono, monospace);
    font-size: 0.74rem;
    color: var(--tp-prussian);
  }}

  /* ---- Informatico.ai Bauhaus 2x2 Matrix [Io / ai] Square Seal & SVG Animation ---- */
  .tp-logo-draw {{
    stroke-dasharray: none;
    stroke-dashoffset: 0;
  }}

  .tp-logo-datum {{
    fill: var(--tp-minium);
    stroke: none;
    transform-box: fill-box;
    transform-origin: center;
    transition: transform 0.25s ease;
  }}

  @keyframes tpLogoDraw {{
    0% {{
      stroke-dasharray: 1;
      stroke-dashoffset: 1;
    }}
    99% {{
      stroke-dasharray: 1;
      stroke-dashoffset: 0;
    }}
    100% {{
      stroke-dasharray: none;
      stroke-dashoffset: 0;
    }}
  }}

  @keyframes tpDatumBreathe {{
    0%, 100% {{
      opacity: 0.86;
      transform: scale(1);
    }}
    50% {{
      opacity: 1;
      transform: scale(1.22);
    }}
  }}

  @media (prefers-reduced-motion: no-preference) {{
    .tp-logo-q1 {{
      stroke-dasharray: 1;
      stroke-dashoffset: 1;
      animation: tpLogoDraw 0.45s cubic-bezier(0.22, 1, 0.36, 1) 0s forwards;
    }}

    .tp-logo-q2 {{
      stroke-dasharray: 1;
      stroke-dashoffset: 1;
      animation: tpLogoDraw 0.45s cubic-bezier(0.22, 1, 0.36, 1) 0.14s forwards;
    }}

    .tp-logo-q3 {{
      stroke-dasharray: 1;
      stroke-dashoffset: 1;
      animation: tpLogoDraw 0.45s cubic-bezier(0.22, 1, 0.36, 1) 0.28s forwards;
    }}

    .tp-logo-q4 {{
      stroke-dasharray: 1;
      stroke-dashoffset: 1;
      animation: tpLogoDraw 0.45s cubic-bezier(0.22, 1, 0.36, 1) 0.42s forwards;
    }}

    .tp-logo-datum {{
      animation: tpDatumBreathe 4s ease-in-out 0.75s infinite;
    }}

    .tp-brand:hover .tp-logo-datum,
    .tp-brand:focus-visible .tp-logo-datum {{
      transform: rotate(45deg) scale(1.25);
    }}
  }}

  /* ---- Editorial Art Director & Mobile Magazine Choreography (Quanta / El Croquis / Kinfolk) ---- */
  .tp-standfirst {{
    font-family: var(--font-display, Georgia, "Times New Roman", serif);
    font-size: clamp(1.1rem, 1.38vw, 1.28rem);
    line-height: 1.56;
    color: var(--tp-ink);
    max-width: 68ch;
  }}

  .tp-prose p {{
    font-size: 1.05rem;
    line-height: 1.74;
    color: var(--tp-ink);
  }}

  .tp-why-matters-lead {{
    margin: 1.05rem 0 1.15rem 0;
    padding: 0.95rem 1.2rem;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-minium);
    max-width: 68ch;
  }}

  .tp-why-kicker {{
    display: block;
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--tp-minium);
    margin-bottom: 0.32rem;
  }}

  .tp-why-matters-lead p {{
    margin: 0;
    font-family: var(--font-display, Georgia, "Times New Roman", serif);
    font-size: 1.02rem;
    line-height: 1.54;
    color: var(--tp-ink);
  }}

  .tp-act-jump-bar {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.42rem;
    margin-top: 0.95rem;
    padding-top: 0.75rem;
    border-top: 1px solid var(--tp-rule);
  }}

  .tp-act-pill {{
    display: inline-flex;
    align-items: center;
    padding: 0.3rem 0.68rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.03em;
    color: var(--tp-ink);
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule-strong);
    text-decoration: none;
    white-space: nowrap;
    transition: background-color 140ms ease, color 140ms ease, border-color 140ms ease;
  }}

  .tp-act-pill:hover {{
    background-color: var(--tp-mortar);
    border-color: var(--tp-prussian);
  }}

  .tp-act-pill-highlight {{
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    border-color: var(--tp-prussian);
  }}

  .tp-act-pill-highlight:hover {{
    background-color: var(--tp-verdigris);
    border-color: var(--tp-verdigris);
    color: var(--tp-vellum);
  }}

  .tp-dossier-strip {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 0.85rem;
    margin: 0.85rem 0 1.35rem 0;
    align-items: start;
  }}

  @media (max-width: 960px) {{
    .tp-dossier-strip {{
      grid-template-columns: 1fr;
      gap: 0.55rem;
    }}
  }}

  .tp-dossier-strip .tp-es-dossier,
  .tp-colophon-disclosure {{
    margin: 0;
    border: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-vellum);
  }}

  .tp-colophon-summary {{
    list-style: none;
    cursor: pointer;
    padding: 0.62rem 0.95rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.73rem;
    color: var(--tp-graphite);
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: center;
    gap: 0.5rem;
    background-color: var(--tp-stone);
  }}

  .tp-colophon-summary::-webkit-details-marker {{
    display: none;
  }}

  .tp-colophon-disclosure[open] .tp-colophon-summary {{
    border-bottom: 1px solid var(--tp-rule);
  }}

  .tp-colophon-disclosure .tp-colophon-grid {{
    margin: 0;
    border: none;
  }}

  .tp-plate-provenance-details {{
    margin-top: 0.45rem;
    border-top: 1px dashed var(--tp-rule);
    padding-top: 0.38rem;
  }}

  .tp-plate-provenance-summary {{
    list-style: none;
    cursor: pointer;
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    font-weight: 600;
    color: var(--tp-graphite);
    user-select: none;
  }}

  .tp-plate-provenance-summary::-webkit-details-marker {{
    display: none;
  }}

  .tp-skill-source-details {{
    margin-top: 0.85rem;
    border: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-stone);
  }}

  .tp-skill-source-summary {{
    list-style: none;
    cursor: pointer;
    padding: 0.55rem 0.85rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.72rem;
    font-weight: 600;
    color: var(--tp-prussian);
  }}

  .tp-skill-source-summary::-webkit-details-marker {{
    display: none;
  }}

  .tp-rack-thumb-wrap {{
    margin: -0.25rem -0.25rem 0.55rem -0.25rem;
    overflow: hidden;
    border-bottom: 1px solid var(--tp-rule);
    background-color: var(--tp-stone);
  }}

  .tp-rack-thumb {{
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 9;
    object-fit: cover;
    transition: transform 240ms ease;
  }}

  .tp-rack-card:hover .tp-rack-thumb {{
    transform: scale(1.03);
  }}

  .tp-pillars-showcase {{
    margin: 1.35rem 0 2.1rem 0;
  }}

  .tp-issue-card-cover {{
    display: block;
    margin: -1.15rem -1.15rem 0.95rem -1.15rem;
    overflow: hidden;
    border-bottom: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-stone);
  }}

  .tp-issue-card-img {{
    display: block;
    width: 100%;
    height: auto;
    aspect-ratio: 16 / 9;
    object-fit: cover;
    transition: transform 280ms ease;
  }}

  .tp-issue-card:hover .tp-issue-card-img {{
    transform: scale(1.03);
  }}

  .tp-pillar-curiosity-hook {{
    padding: 0.68rem 0.85rem;
    margin: 0.55rem 0 0.75rem 0;
    background-color: var(--tp-stone);
    border-left: 3px solid var(--tp-minium);
    font-family: var(--font-display, Georgia, "Times New Roman", serif);
    font-size: 0.94rem;
    line-height: 1.48;
    color: var(--tp-ink);
  }}

  .tp-issue-card-folios {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.32rem;
    margin: 0.75rem 0 0.35rem 0;
  }}

  .tp-folio-chip {{
    display: inline-flex;
    align-items: center;
    padding: 0.2rem 0.48rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.66rem;
    font-weight: 600;
    color: var(--tp-prussian);
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule-strong);
    text-decoration: none;
    transition: background-color 140ms ease, color 140ms ease;
  }}

  .tp-folio-chip:hover {{
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    border-color: var(--tp-prussian);
  }}

  .tp-matrix-search-row {{
    margin: 0.65rem 0 0.75rem 0;
  }}

  .tp-matrix-search-input {{
    width: 100%;
    max-width: 680px;
    padding: 0.58rem 0.85rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.8rem;
    color: var(--tp-ink);
    background-color: var(--tp-vellum);
    border: 1.5px solid var(--tp-rule-strong);
    box-sizing: border-box;
  }}

  .tp-matrix-search-input:focus {{
    outline: 2px solid var(--tp-prussian);
    border-color: var(--tp-prussian);
  }}

  /* Mobile Editorial Pacing & De-Cluttering (@media max-width: 720px) */
  @media (max-width: 720px) {{
    .tp-masthead {{
      padding: 0.55rem 0.9rem;
    }}

    .tp-masthead-inner {{
      gap: 0.45rem;
    }}

    .tp-brand-sub {{
      font-size: 0.62rem;
    }}

    .tp-cat-badge {{
      display: none;
    }}

    .tp-nav {{
      width: 100%;
      flex-wrap: nowrap;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: none;
      padding-bottom: 0.15rem;
      gap: 0.35rem;
    }}

    .tp-nav::-webkit-scrollbar {{
      display: none;
    }}

    .tp-nav-link,
    .tp-plate-btn {{
      flex: 0 0 auto;
      font-size: 0.7rem;
      padding: 0.28rem 0.55rem;
    }}

    .tp-volume-nav-bar {{
      padding: 0.35rem 0.9rem;
    }}

    .tp-crumb-title,
    .tp-vol-step-pos {{
      display: none;
    }}

    .tp-shell {{
      padding: 1rem 0.95rem 2.5rem;
    }}

    .tp-hero {{
      padding: 1.1rem 1rem;
    }}

    .tp-meta-pill-secondary {{
      display: none;
    }}

    .tp-meta-pill {{
      font-size: 0.62rem;
      padding: 0.18rem 0.45rem;
    }}

    .tp-h1 {{
      font-size: clamp(1.58rem, 6.4vw, 2.05rem);
      line-height: 1.16;
      letter-spacing: -0.015em;
    }}

    .tp-standfirst {{
      font-size: 1.06rem;
      line-height: 1.54;
    }}

    .tp-why-matters-lead {{
      padding: 0.8rem 0.95rem;
      margin: 0.85rem 0;
    }}

    .tp-why-matters-lead p {{
      font-size: 0.96rem;
    }}

    .tp-act-jump-bar {{
      flex-wrap: nowrap;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: none;
      padding-bottom: 0.2rem;
    }}

    .tp-act-jump-bar::-webkit-scrollbar {{
      display: none;
    }}

    .tp-editorial-figure {{
      margin-left: 0;
      margin-right: 0;
    }}

    .tp-prose p {{
      font-size: 1.02rem;
      line-height: 1.72;
    }}

    .tp-pullquote {{
      font-size: 1.05rem;
      padding: 0.85rem 1rem;
    }}
  }}

  /* ---- Frontier Magazine Council: Literary Serif Prose, De-Boxed Byline, <tp-article-audio> Web Component & Zero-Overflow Contract ---- */
  .tp-h1,
  .tp-h2,
  .tp-standfirst,
  .tp-prose p,
  .tp-prose li,
  .tp-why-matters-lead p,
  .tp-pullquote,
  .tp-dropcap::first-letter {{
    font-family: var(--tp-font-editorial, Georgia, "Times New Roman", serif);
  }}

  .tp-prose p,
  .tp-prose li {{
    font-size: clamp(1.04rem, 1.08vw, 1.13rem);
    line-height: 1.76;
    letter-spacing: 0.002em;
    color: var(--tp-ink);
  }}

  .tp-prose > h2 {{
    padding-top: 1.35rem;
    margin-top: 2.1rem;
    border-top: 1px solid var(--tp-rule-strong);
  }}

  .tp-prose > h2:first-of-type {{
    margin-top: 0.5rem;
  }}

  .tp-reading-meta {{
    align-items: center;
    gap: 0.35rem 0.75rem;
    padding-bottom: 0.55rem;
    margin-bottom: 0.75rem;
    border-bottom: 1px solid var(--tp-rule);
  }}

  .tp-meta-pill {{
    background: transparent;
    border: none;
    padding: 0;
    font-size: 0.68rem;
    color: var(--tp-graphite);
  }}

  .tp-meta-pill + .tp-meta-pill::before {{
    content: "·";
    margin-right: 0.65rem;
    color: var(--tp-slate);
  }}

  .tp-meta-pill-verified {{
    color: var(--tp-verdigris);
    font-weight: 700;
  }}

  /* Native Bilingual Article Audio Web Component (<tp-article-audio>) */
  tp-article-audio.tp-article-audio {{
    display: flex;
    flex-direction: column;
    gap: 0.52rem;
    margin-top: 0.95rem;
    padding: 0.72rem 0.95rem;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-prussian);
    box-sizing: border-box;
    max-width: 100%;
  }}

  .tp-audio-top-row {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.65rem;
  }}

  .tp-audio-controls-left {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.4rem;
  }}

  .tp-audio-play-btn {{
    display: inline-flex;
    align-items: center;
    gap: 0.42rem;
    min-height: 36px;
    padding: 0.32rem 0.82rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: var(--tp-vellum);
    background-color: var(--tp-prussian);
    border: 1px solid var(--tp-prussian);
    cursor: pointer;
    touch-action: manipulation;
    -webkit-tap-highlight-color: transparent;
    box-sizing: border-box;
  }}

  .tp-audio-play-btn[aria-pressed="true"] {{
    background-color: var(--tp-verdigris);
    border-color: var(--tp-verdigris);
  }}

  .tp-audio-util-btn {{
    display: inline-flex;
    align-items: center;
    justify-content: center;
    min-height: 36px;
    min-width: 36px;
    padding: 0.28rem 0.58rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.7rem;
    font-weight: 700;
    color: var(--tp-ink);
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule-strong);
    cursor: pointer;
    touch-action: manipulation;
    -webkit-tap-highlight-color: transparent;
    box-sizing: border-box;
  }}

  .tp-audio-voice-select {{
    max-width: 240px;
    text-overflow: ellipsis;
  }}

  .tp-audio-status-group {{
    display: flex;
    flex: 1 1 220px;
    flex-direction: column;
    gap: 0.25rem;
    min-width: 0;
  }}

  .tp-audio-status-text {{
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    color: var(--tp-graphite);
    overflow-wrap: anywhere;
  }}

  .tp-audio-progress {{
    width: 100%;
    height: 8px;
    cursor: pointer;
    touch-action: manipulation;
    accent-color: var(--tp-verdigris);
  }}

  @media (max-width: 720px) {{
    .tp-audio-play-btn,
    .tp-audio-util-btn {{
      min-height: 42px;
    }}
  }}

  .tp-audio-chapters {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.35rem;
    padding-top: 0.42rem;
    border-top: 1px dashed var(--tp-rule);
  }}

  .tp-audio-chapter-btn {{
    display: inline-flex;
    align-items: center;
    min-height: 32px;
    padding: 0.2rem 0.55rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.66rem;
    font-weight: 600;
    color: var(--tp-ink);
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule);
    cursor: pointer;
    box-sizing: border-box;
  }}

  .tp-audio-chapter-btn[aria-pressed="true"] {{
    background-color: var(--tp-prussian-soft);
    border-color: var(--tp-prussian);
    color: var(--tp-prussian);
    font-weight: 700;
  }}

  /* Strict Viewport Containment & Zero Horizontal Overflow Contract */
  .tp-volume-nav-inner {{
    position: relative;
  }}

  .tp-crumb-drawer {{
    position: static;
  }}

  .tp-crumb-drawer-panel {{
    position: absolute;
    left: 0;
    right: 0;
    top: calc(100% + 0.35rem);
    width: 100%;
    max-width: 100%;
    box-sizing: border-box;
  }}

  .tp-shell,
  #tp-folio-mount,
  #tp-active-folio-mount,
  .tp-folio-layout,
  .tp-folio-layout > *,
  .tp-prose,
  .tp-rail,
  .tp-dossier-strip,
  .tp-dossier-strip > *,
  details.tp-colophon-disclosure,
  details.tp-es-dossier,
  .tp-colophon-summary,
  .tp-es-summary,
  .tp-colophon-grid,
  .tp-colophon-cell,
  .tp-es-body,
  .tp-plate,
  .tp-plate-split-workbench,
  .tp-plate-split-workbench > *,
  .tp-svg-wrap,
  .tp-webgl-wrap,
  .tp-editorial-figure,
  .tp-editorial-badge-bar,
  .tp-editorial-caption,
  .tp-puzzle-atelier,
  .tp-cw-workbench,
  .tp-cw-clues-columns,
  .tp-skill-box {{
    min-width: 0;
    max-width: 100%;
    box-sizing: border-box;
  }}

  /* tp-wide-screen-cap (council 2026-11-10). The containment contract above sets max-width: 100% on .tp-shell and
     so cancels the shell's own clamp, which is the masthead's: the page grew without bound on wide screens
     (2,461 px lead figures at 2560, the margin rail 1,900 px from its text). The clamp returns, wrapped in min()
     so phones keep the contract. From 1600 px up, editorial figures stop at 1,080 px like the Time & Gravity
     plates and the essay grid's main column stops at the same width, so the margin rail sits beside the text. */
  .tp-shell {{
    max-width: min(100%, clamp(1440px, 95vw, 1880px));
  }}

  @media (min-width: 1600px) {{
    .tp-editorial-figure,
    .tp-editorial-figure > figcaption,
    .tp-cover-figure {{
      max-width: 1080px;
    }}

    .tp-folio-layout {{
      grid-template-columns: minmax(0, 1080px) minmax(280px, 26rem);
      justify-content: start;
    }}
  }}

  /* ---- Subtle Futuristic SVG Telemetry HUD & Interactive Bilingual Crossword Atelier ---- */
  .tp-futuristic-hud-strip {{
    width: 100%;
    margin-bottom: 0.65rem;
    padding: 0.18rem 0.45rem;
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule);
    border-left: 3px solid var(--tp-verdigris);
    box-sizing: border-box;
    overflow: hidden;
  }}

  .tp-futuristic-cadence-svg {{
    display: block;
    width: 100%;
    height: 26px;
  }}

  .tp-act-pill-puzzle {{
    border-color: var(--tp-verdigris);
    color: var(--tp-verdigris);
    font-weight: 700;
  }}

  .tp-puzzle-atelier {{
    margin: 2.25rem 0;
    padding: 1.45rem 1.55rem;
    scroll-margin-top: 6.2rem;
    background-color: var(--tp-vellum);
    border: 1.5px solid var(--tp-rule-strong);
    border-top: 4px solid var(--tp-prussian);
    display: flex;
    flex-direction: column;
    gap: 1.05rem;
  }}

  .tp-puzzle-atelier.is-puzzle-solved {{
    border-top-color: var(--tp-verdigris);
    box-shadow: inset 0 0 0 1px var(--tp-verdigris);
  }}

  .tp-puzzle-header {{
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: flex-start;
    gap: 1rem;
    padding-bottom: 0.9rem;
    border-bottom: 1px solid var(--tp-rule-strong);
  }}

  .tp-puzzle-header-left {{
    display: flex;
    align-items: flex-start;
    gap: 0.95rem;
    flex: 1 1 460px;
    min-width: 0;
  }}

  .tp-puzzle-seal-wrap {{
    flex: 0 0 48px;
    width: 48px;
    height: 48px;
    display: flex;
    align-items: center;
    justify-content: center;
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule-strong);
  }}

  .tp-puzzle-title-stack {{
    display: flex;
    flex-direction: column;
    gap: 0.28rem;
    min-width: 0;
  }}

  .tp-puzzle-sub {{
    margin: 0;
    font-size: 0.92rem;
    line-height: 1.5;
    color: var(--tp-graphite);
  }}

  .tp-puzzle-header-right {{
    display: flex;
    flex-direction: column;
    align-items: flex-end;
    gap: 0.45rem;
    flex: 0 1 320px;
  }}

  .tp-cw-edition-badge {{
    display: inline-flex;
    align-items: center;
    padding: 0.22rem 0.58rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.66rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: var(--tp-prussian);
    background-color: var(--tp-prussian-soft);
    border: 1px solid var(--tp-prussian);
  }}

  .tp-passport-bar {{
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
    padding: 0.45rem 0.68rem;
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule-strong);
    width: 100%;
    box-sizing: border-box;
  }}

  .tp-passport-count {{
    font-family: var(--font-mono, monospace);
    font-size: 0.67rem;
    font-weight: 700;
    color: var(--tp-ink);
  }}

  .tp-passport-progress,
  .tp-cw-word-progress {{
    width: 100%;
    height: 6px;
    accent-color: var(--tp-verdigris);
  }}

  .tp-cw-active-bar {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    justify-content: space-between;
    gap: 0.65rem;
    padding: 0.58rem 0.85rem;
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-prussian);
  }}

  .tp-cw-active-clue-dir {{
    font-family: var(--font-mono, monospace);
    font-size: 0.72rem;
    font-weight: 700;
    padding: 0.16rem 0.48rem;
    color: var(--tp-vellum);
    background-color: var(--tp-prussian);
    letter-spacing: 0.04em;
  }}

  .tp-cw-active-clue-text {{
    flex: 1 1 320px;
    font-size: 0.95rem;
    font-weight: 600;
    color: var(--tp-ink);
  }}

  .tp-cw-active-bar .tp-cw-word-progress {{
    flex: 0 0 130px;
    width: 130px;
  }}

  .tp-cw-workbench {{
    display: grid;
    grid-template-columns: minmax(310px, 430px) minmax(0, 1fr);
    gap: 1.45rem;
    align-items: start;
  }}

  .tp-crossword-stage-wrap {{
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
  }}

  .tp-crossword-grid {{
    display: grid;
    grid-template-rows: repeat(10, minmax(0, 1fr));
    width: 100%;
    max-width: 420px;
    aspect-ratio: 1 / 1;
    background-color: var(--tp-mortar);
    border: 2px solid var(--tp-rule-strong);
    gap: 1px;
    box-sizing: border-box;
    user-select: none;
  }}

  .tp-cw-row {{
    display: grid;
    grid-template-columns: repeat(10, minmax(0, 1fr));
    gap: 1px;
  }}

  .tp-cw-cell {{
    position: relative;
    width: 100%;
    height: 100%;
    min-height: 28px;
    padding: 0;
    margin: 0;
    border: none;
    display: flex;
    align-items: center;
    justify-content: center;
    box-sizing: border-box;
    font-family: var(--font-mono, monospace);
  }}

  .tp-cw-cell.is-block {{
    background-color: var(--tp-mortar);
    background-image: repeating-linear-gradient(
      -45deg,
      transparent,
      transparent 4px,
      var(--tp-rule) 4px,
      var(--tp-rule) 5px
    );
  }}

  .tp-cw-cell.is-letter {{
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
    cursor: pointer;
    transition: background-color 120ms ease, color 120ms ease;
  }}

  .tp-cw-cell.is-letter.is-word-highlight {{
    background-color: var(--tp-prussian-soft);
    color: var(--tp-ink);
  }}

  html[data-theme="blueprint"] .tp-cw-cell.is-letter.is-word-highlight,
  html[data-theme="dark"] .tp-cw-cell.is-letter.is-word-highlight,
  html[data-plate-theme="dark"] .tp-cw-cell.is-letter.is-word-highlight {{
    background-color: var(--tp-prussian-soft);
    color: var(--tp-ink);
  }}

  .tp-cw-cell.is-letter.is-active-cell {{
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
  }}

  .tp-cw-cell.is-letter.is-active-cell .tp-cw-num {{
    color: var(--tp-vellum);
  }}

  .tp-cw-cell.is-letter.is-correct {{
    box-shadow: inset 0 0 0 2px var(--tp-verdigris);
  }}

  .tp-cw-cell.is-letter.is-wrong {{
    box-shadow: inset 0 0 0 2px var(--tp-minium);
    color: var(--tp-minium);
  }}

  .tp-cw-num {{
    position: absolute;
    top: 2px;
    left: 3px;
    font-size: 0.56rem;
    font-weight: 700;
    line-height: 1;
    color: var(--tp-graphite);
    pointer-events: none;
  }}

  .tp-cw-char {{
    font-size: 1.02rem;
    font-weight: 800;
    line-height: 1;
    letter-spacing: 0.02em;
    margin-top: 4px;
    pointer-events: none;
  }}

  .tp-cw-toolbar {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.38rem;
  }}

  .tp-cw-btn {{
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    font-weight: 700;
    padding: 0.36rem 0.62rem;
    min-height: 34px;
    color: var(--tp-ink);
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule-strong);
    cursor: pointer;
    touch-action: manipulation;
    -webkit-tap-highlight-color: transparent;
    box-sizing: border-box;
  }}

  .tp-cw-btn:hover {{
    border-color: var(--tp-prussian);
    background-color: var(--tp-mortar);
  }}

  .tp-cw-btn-primary {{
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
    border-color: var(--tp-prussian);
  }}

  .tp-cw-btn-primary:hover {{
    background-color: var(--tp-verdigris);
    border-color: var(--tp-verdigris);
    color: var(--tp-vellum);
  }}

  .tp-cw-clues-columns {{
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 1.15rem;
  }}

  .tp-cw-clue-col {{
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule-strong);
    padding: 0.85rem 0.95rem;
    display: flex;
    flex-direction: column;
    gap: 0.55rem;
  }}

  .tp-cw-clue-heading {{
    margin: 0;
    padding-bottom: 0.38rem;
    border-bottom: 1.5px solid var(--tp-prussian);
    font-family: var(--font-mono, monospace);
    font-size: 0.78rem;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: var(--tp-ink);
  }}

  .tp-cw-clues-list {{
    list-style: none;
    margin: 0;
    padding: 0;
    display: flex;
    flex-direction: column;
    gap: 0.35rem;
  }}

  .tp-cw-clue-item {{
    margin: 0;
  }}

  .tp-cw-clue-btn {{
    width: 100%;
    text-align: left;
    padding: 0.42rem 0.55rem;
    background-color: var(--tp-vellum);
    border: 1px solid var(--tp-rule);
    border-left: 3px solid transparent;
    color: var(--tp-ink);
    font-size: 0.84rem;
    line-height: 1.42;
    cursor: pointer;
    display: flex;
    flex-wrap: wrap;
    gap: 0.28rem;
    align-items: baseline;
    box-sizing: border-box;
  }}

  .tp-cw-clue-item.is-active-clue .tp-cw-clue-btn {{
    border-color: var(--tp-prussian);
    border-left-color: var(--tp-prussian);
    background-color: var(--tp-prussian-soft);
    font-weight: 600;
  }}

  .tp-cw-clue-item.is-clue-complete .tp-cw-clue-btn {{
    border-left-color: var(--tp-verdigris);
    color: var(--tp-graphite);
  }}

  .tp-cw-clue-item.is-clue-complete .tp-cw-clue-num {{
    color: var(--tp-verdigris);
  }}

  .tp-cw-clue-num {{
    font-family: var(--font-mono, monospace);
    font-size: 0.75rem;
    font-weight: 700;
    color: var(--tp-prussian);
    min-width: 1.35rem;
  }}

  .tp-cw-clue-meta {{
    font-family: var(--font-mono, monospace);
    font-size: 0.68rem;
    color: var(--tp-graphite);
  }}

  .tp-cw-status-readout {{
    margin: 0;
    padding: 0.45rem 0.72rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.73rem;
    color: var(--tp-graphite);
    background-color: var(--tp-stone);
    border: 1px solid var(--tp-rule);
  }}

  .tp-cw-status-readout.is-status-ok {{
    color: var(--tp-verdigris);
    border-color: var(--tp-verdigris);
    background-color: var(--tp-verdigris-soft);
    font-weight: 700;
  }}

  .tp-cw-status-readout.is-status-warn {{
    color: var(--tp-minium);
    border-color: var(--tp-minium);
    font-weight: 700;
  }}

  .tp-rack-card-meta {{
    display: inline-flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.32rem;
  }}

  .tp-rack-solved-seal {{
    display: inline-flex;
    align-items: center;
    padding: 0.08rem 0.38rem;
    font-family: var(--font-mono, monospace);
    font-size: 0.62rem;
    font-weight: 700;
    color: var(--tp-verdigris);
    background-color: var(--tp-verdigris-soft);
    border: 1px solid var(--tp-verdigris);
    margin-left: 0.25rem;
  }}

  @media (prefers-reduced-motion: no-preference) {{
    @keyframes tpFuturisticWaveFlow {{
      to {{
        stroke-dashoffset: -52;
      }}
    }}

    @keyframes tpReticleOrbit {{
      to {{
        transform: rotate(360deg);
      }}
    }}

    @keyframes tpScanBeamGlide {{
      0%, 100% {{
        transform: translateX(0);
        stroke-opacity: 0.12;
      }}
      50% {{
        transform: translateX(220px);
        stroke-opacity: 0.34;
      }}
    }}

    @keyframes tpPuzzleSealPulse {{
      0%, 100% {{
        transform: scale(1);
      }}
      50% {{
        transform: scale(1.16);
      }}
    }}

    .tp-futuristic-wave-primary {{
      animation: tpFuturisticWaveFlow 3.4s linear infinite;
    }}

    .tp-futuristic-wave-secondary {{
      animation: tpFuturisticWaveFlow 5.2s linear infinite reverse;
    }}

    .tp-futuristic-reticle,
    .tp-svg-orbit-reticle,
    .tp-seal-outer-ring {{
      transform-box: fill-box;
      transform-origin: center;
      animation: tpReticleOrbit 14s linear infinite;
    }}

    .tp-futuristic-reticle-right,
    .tp-seal-inner-ring {{
      transform-box: fill-box;
      transform-origin: center;
      animation: tpReticleOrbit 10s linear infinite reverse;
    }}

    .tp-svg-scan-beam {{
      animation: tpScanBeamGlide 7.5s ease-in-out infinite;
    }}

    .tp-puzzle-atelier.is-puzzle-solved .tp-seal-core-node {{
      transform-box: fill-box;
      transform-origin: center;
      animation: tpPuzzleSealPulse 1.8s ease-in-out infinite;
    }}
  }}

  .tp-shell {{
    overflow-x: clip;
  }}

  .tp-plate-live-badge {{
    display: inline-flex;
    flex-wrap: wrap;
    align-items: center;
    min-height: 24px;
    height: auto;
    max-width: 100%;
    padding: 0.2rem 0.5rem;
    white-space: normal;
    overflow-wrap: anywhere;
    word-break: break-word;
    box-sizing: border-box;
  }}

  .tp-shell code,
  .tp-prose code,
  .tp-prose p,
  .tp-prose li,
  .tp-transfer-chapter p,
  .tp-sidenote,
  .tp-es-body code,
  .tp-colophon-val,
  .tp-kicker,
  .tp-scite-badge-link,
  .tp-cite-link,
  .tp-colophon-summary span,
  .tp-colophon-summary strong,
  .tp-es-summary span,
  .tp-es-summary strong {{
    overflow-wrap: anywhere;
    word-break: break-word;
  }}

  .tp-table-wrap {{
    width: 100%;
    max-width: 100%;
    overflow-x: auto;
    -webkit-overflow-scrolling: touch;
    box-sizing: border-box;
  }}

  @media (max-width: 900px) {{
    .tp-masthead {{
      padding: 0.45rem 0.9rem;
    }}

    .tp-masthead-inner {{
      padding: 0;
      gap: 0.4rem;
    }}

    .tp-cat-badge {{
      display: none;
    }}

    .tp-nav {{
      width: 100%;
      flex-wrap: nowrap;
      overflow-x: auto;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: none;
      gap: 0.35rem;
    }}

    .tp-nav::-webkit-scrollbar {{
      display: none;
    }}

    .tp-crumb-title,
    .tp-vol-step-pos {{
      display: none;
    }}

    .tp-folio-layout,
    .tp-dossier-strip,
    .tp-colophon-grid,
    .tp-plate-split-workbench,
    .tp-dispatch-grid,
    .tp-volumes-grid,
    .tp-issue-cards,
    .tp-cw-workbench,
    .tp-cw-clues-columns {{
      grid-template-columns: minmax(0, 1fr);
    }}
  }}
}}

@layer overrides {{
  .tp-body strong,
  .tp-body b,
  .tp-body em,
  .tp-body i {{
    color: inherit;
  }}

  .tp-body td {{
    color: var(--tp-graphite);
  }}

  .tp-body th {{
    color: var(--tp-ink);
  }}

  .tp-body a {{
    color: var(--tp-prussian);
  }}

  .tp-body .tp-brand,
  .tp-body .tp-rack-card,
  .tp-body .tp-topic-article-link,
  .tp-body .tp-act-pill,
  .tp-body .tp-crumb-link {{
    color: var(--tp-ink);
  }}

  .tp-body .tp-topic-article-link[data-active-folio="true"],
  .tp-body .tp-vol-sibling-pill[data-active-folio="true"],
  .tp-body .tp-crumb-drawer-toggle,
  .tp-body .tp-act-pill-highlight,
  .tp-body .tp-audio-play-btn,
  .tp-body .tp-cw-btn-primary,
  .tp-body .tp-cw-cell.is-letter.is-active-cell,
  .tp-body .tp-cw-active-clue-dir,
  .tp-body .tz-cff-cta,
  .tp-body .tp-skill-btn:not(.tp-skill-btn-secondary) {{
    color: var(--tp-vellum);
  }}

  .tp-body .tp-skill-btn.tp-skill-btn-secondary {{
    color: var(--tp-ink);
    background-color: var(--tp-stone);
  }}

  .tp-body .tp-cw-cell.is-letter {{
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
  }}

  .tp-body .tp-cw-cell.is-letter.is-word-highlight {{
    background-color: var(--tp-prussian-soft);
    color: var(--tp-ink);
  }}

  html[data-theme="blueprint"] .tp-body .tp-cw-cell.is-letter.is-word-highlight,
  html[data-theme="dark"] .tp-body .tp-cw-cell.is-letter.is-word-highlight,
  html[data-plate-theme="dark"] .tp-body .tp-cw-cell.is-letter.is-word-highlight {{
    background-color: var(--tp-prussian-soft);
    color: var(--tp-ink);
  }}

  .tp-body .tp-cw-cell.is-letter.is-active-cell {{
    background-color: var(--tp-prussian);
    color: var(--tp-vellum);
  }}

  .tp-body .skip-link {{
    background-color: var(--tp-ink);
    color: var(--tp-vellum);
  }}

  .tp-body code {{
    color: var(--tp-code-fg, var(--tp-prussian));
    background-color: var(--tp-mortar);
    padding: 0.1rem 0.34rem;
    border-radius: 3px;
  }}

  .tp-body .tp-human-potential-box {{
    background-color: var(--tp-vellum);
  }}

  .tp-body .skip-link:focus,
  .tp-body .skip-link:focus-visible {{
    position: fixed;
    top: 0.65rem;
    left: 0.65rem;
    z-index: 9999;
    padding: 0.55rem 1rem;
    background-color: var(--tp-ink);
    color: var(--tp-vellum);
    font-family: var(--tp-font-mono);
    font-size: 0.82rem;
    font-weight: 700;
    text-decoration: none;
    outline: 3px solid var(--tp-minium);
    outline-offset: 2px;
  }}

  .tp-body a:focus-visible,
  .tp-body button:focus-visible,
  .tp-body input:focus-visible,
  .tp-body select:focus-visible,
  .tp-body summary:focus-visible,
  .tp-body [tabindex="0"]:focus-visible,
  .tp-body .tp-scrub:focus-visible,
  .tp-body .tp-webgl-canvas:focus-visible {{
    outline: 3px solid var(--tp-minium);
    outline-offset: 2px;
    box-shadow: 0 0 0 2px var(--tp-vellum);
  }}

  /* Law 25: Cognitive-Science Learning Architecture (Depth Switcher, POE, Tap-to-Gloss, Worked Example, Retrieval Checks) */
  .tp-lt-depth-host {{
    margin: 0.75rem 0 1rem;
  }}

  .tp-depth-bar {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.65rem 0.9rem;
    padding: 0.65rem 0.95rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 10px;
    background-color: var(--tp-vellum);
  }}

  .tp-depth-label {{
    font-family: var(--tp-font-mono);
    font-size: 0.74rem;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--tp-slate);
    font-weight: 700;
  }}

  .tp-depth-pills {{
    display: inline-flex;
    flex-wrap: wrap;
    gap: 0.35rem;
  }}

  .tp-depth-btn {{
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.85rem;
    font-weight: 600;
    padding: 0.38rem 0.82rem;
    min-height: 2.25rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 999px;
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    cursor: pointer;
  }}

  .tp-depth-btn.is-active {{
    background-color: var(--tp-prussian);
    border-color: var(--tp-prussian);
    color: var(--tp-vellum);
  }}

  .tp-depth-hint {{
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.83rem;
    color: var(--tp-graphite);
    flex: 1 1 16rem;
    min-width: 0;
  }}

  #tp-folio-mount[data-reader-depth="story"] [data-depth-tier="deep"] {{
    display: none;
  }}

  .tp-depth-fold-banner {{
    display: none;
    margin: 1.25rem 0;
  }}

  #tp-folio-mount[data-reader-depth="story"] .tp-depth-fold-banner {{
    display: flex;
    justify-content: flex-start;
  }}

  .tp-depth-fold-btn {{
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.88rem;
    font-weight: 600;
    padding: 0.55rem 1rem;
    min-height: 2.5rem;
    border: 1px dashed var(--tp-prussian);
    border-radius: 8px;
    background-color: var(--tp-vellum);
    color: var(--tp-prussian);
    cursor: pointer;
  }}

  .tp-lt-card {{
    margin: 1.35rem 0;
    padding: 1.15rem 1.25rem;
    border: 1px solid var(--tp-rule-strong);
    border-left: 4px solid var(--tp-prussian);
    border-radius: 10px;
    background-color: var(--tp-vellum);
  }}

  .tp-lt-poe {{
    border-left-color: var(--tp-minium);
  }}

  .tp-lt-gloss {{
    border-left-color: var(--tp-verdigris);
  }}

  .tp-lt-kicker {{
    font-family: var(--tp-font-mono);
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: var(--tp-minium);
    margin-bottom: 0.4rem;
  }}

  .tp-lt-gloss .tp-lt-kicker,
  .tp-lt-worked .tp-lt-kicker,
  .tp-lt-checks .tp-lt-kicker {{
    color: var(--tp-prussian);
  }}

  .tp-lt-title,
  .tp-lt-check-q {{
    font-family: var(--tp-font-editorial, Georgia, serif);
    font-size: 1.12rem;
    line-height: 1.42;
    margin: 0 0 0.75rem;
    color: var(--tp-ink);
  }}

  .tp-lt-subhint {{
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.86rem;
    line-height: 1.48;
    color: var(--tp-graphite);
    margin-bottom: 0.75rem;
  }}

  .tp-lt-choices {{
    display: grid;
    gap: 0.5rem;
  }}

  .tp-lt-choice-btn {{
    text-align: left;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.92rem;
    line-height: 1.45;
    padding: 0.68rem 0.95rem;
    min-height: 2.75rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 8px;
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    cursor: pointer;
  }}

  .tp-lt-choice-btn:hover {{
    border-color: var(--tp-prussian);
  }}

  .tp-lt-choice-btn.is-correct,
  .tp-lt-choice-btn.is-reveal-correct {{
    border-color: var(--tp-verdigris);
    background-color: var(--tp-stone-deep);
    font-weight: 600;
  }}

  .tp-lt-choice-btn.is-wrong {{
    border-color: var(--tp-minium);
    background-color: var(--tp-stone-deep);
  }}

  .tp-lt-feedback {{
    display: none;
    margin-top: 0.8rem;
    padding: 0.8rem 0.95rem;
    border-radius: 8px;
    border: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.9rem;
    line-height: 1.54;
  }}

  .tp-lt-feedback.is-visible {{
    display: block;
  }}

  .tp-lt-feedback.is-correct {{
    border-left: 4px solid var(--tp-verdigris);
  }}

  .tp-lt-feedback.is-wrong {{
    border-left: 4px solid var(--tp-minium);
  }}

  .tp-lt-verdict {{
    display: block;
    margin-bottom: 0.3rem;
    color: var(--tp-ink);
  }}

  .tp-lt-cta-note,
  .tp-lt-leitner-note {{
    margin-top: 0.45rem;
    font-family: var(--tp-font-mono);
    font-size: 0.76rem;
    color: var(--tp-slate);
  }}

  .tp-lt-gloss-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
  }}

  .tp-lt-gloss-pill {{
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.45rem 0.78rem;
    min-height: 2.5rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 999px;
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.86rem;
    font-weight: 600;
    cursor: pointer;
    max-width: 100%;
  }}

  .tp-lt-gloss-pill:hover {{
    border-color: var(--tp-verdigris);
  }}

  .tp-lt-gloss-sym {{
    font-size: 0.78rem;
    font-weight: 500;
  }}

  .tp-lt-popover {{
    max-width: min(30rem, 92vw);
    padding: 1rem 1.15rem;
    border: 1px solid var(--tp-rule-strong);
    border-top: 4px solid var(--tp-verdigris);
    border-radius: 10px;
    background-color: var(--tp-vellum);
    color: var(--tp-ink);
    box-shadow: 0 14px 36px rgba(0, 0, 0, 0.22);
    margin: auto;
  }}

  .tp-lt-popover-head {{
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.5rem;
    margin-bottom: 0.55rem;
  }}

  .tp-lt-popover-title {{
    font-family: var(--tp-font-editorial, Georgia, serif);
    font-size: 1.05rem;
    color: var(--tp-ink);
  }}

  .tp-lt-popover-close {{
    margin-left: auto;
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.8rem;
    padding: 0.25rem 0.65rem;
    min-height: 2rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 999px;
    background-color: var(--tp-stone);
    color: var(--tp-ink);
    cursor: pointer;
  }}

  .tp-lt-popover-body {{
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.92rem;
    line-height: 1.56;
    color: var(--tp-graphite);
  }}

  .tp-lt-worked-steps {{
    display: grid;
    gap: 0.8rem;
  }}

  .tp-lt-worked-card {{
    padding: 0.85rem 1rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 8px;
    background-color: var(--tp-stone);
  }}

  .tp-lt-worked-card.is-turn {{
    border-color: var(--tp-prussian);
    background-color: var(--tp-stone-deep);
  }}

  .tp-lt-step-badge {{
    font-family: var(--tp-font-mono);
    font-size: 0.74rem;
    font-weight: 700;
    color: var(--tp-prussian);
    margin-bottom: 0.35rem;
  }}

  .tp-lt-step-body {{
    font-family: var(--tp-font-ui, system-ui, sans-serif);
    font-size: 0.91rem;
    line-height: 1.55;
    color: var(--tp-ink);
    margin-bottom: 0.55rem;
  }}

  .tp-lt-checks-grid {{
    display: grid;
    gap: 1rem;
  }}

  .tp-lt-check-card {{
    padding: 0.9rem 1rem;
    border: 1px solid var(--tp-rule-strong);
    border-radius: 8px;
    background-color: var(--tp-stone);
  }}

  .tp-lt-study-summary {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.5rem;
    margin-bottom: 0.85rem;
    font-family: var(--tp-font-mono);
    font-size: 0.76rem;
    color: var(--tp-slate);
  }}

  .tp-lt-study-pill,
  .tp-lt-study-due {{
    padding: 0.25rem 0.6rem;
    border-radius: 999px;
    border: 1px solid var(--tp-rule-strong);
    background-color: var(--tp-stone);
  }}

  .tp-lt-study-due {{
    border-color: var(--tp-minium);
    color: var(--tp-minium);
  }}
}}
"""
    css = css.rstrip()
    if css.endswith("}"):
        css = css[:-1].rstrip() + "\n\n" + addition
    css = css.rstrip() + "\n" + REVAMP_CSS + BUILD_SHADOW_CSS
    css_path.write_text(css, encoding="utf-8", newline="\n")

