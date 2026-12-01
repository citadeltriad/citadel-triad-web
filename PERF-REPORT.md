# Citadel Triad — Performance Optimization Report

**Branch:** `main`  
**Date:** 2026-11-25  
**Scope:** All 10 HTML pages, `css/styles.css`, `css/components.css`, `css/tailwind.css`, `js/app.js`, `js/motion.js`, `js/translations.js`, `tailwind.config.js`, `_headers`

---

## 1. Baseline vs. After Measurements (Bundle & Asset Proxy Metrics)

> Note: Lighthouse CLI is not run in this environment; file/bundle sizes, render-blocking script elimination, and runtime optimizations serve as the measured proxy metrics.

| Asset / Metric | Baseline | After | Notes |
|---|---|---|---|
| Tailwind CSS Runtime (`cdn.tailwindcss.com`) | ~350+ KB JS (render-blocking) | **0 KB JS** (`css/tailwind.css`: **32.5 KB** static CSS) | Eliminates runtime JIT compilation & layout flash |
| Three.js + Vanta Fog on initial load (`index.html`) | ~680 KB JS parsed on load (full-page fixed WebGL) | **0 KB on initial load**; lazy-loaded after `load` + `requestIdleCallback` and scoped to `#vantaHeroBg` | Eliminates scroll stutter over sticky cards; auto-pauses off-screen |
| Sinhala Web Fonts (`Gemunu Libre`, `Noto Sans Sinhala`, `Yaldevi`) | Loaded unconditionally on all pages (~100+ KB) | **0 KB for English users**; injected on-demand only when `citadel-lang === 'si'` | Eliminates unused font requests |
| `JetBrains Mono` + `Plus Jakarta Sans` + extra Inter weights | Loaded on all pages | **Removed**; `--font-mono` uses system monospace stack; Inter slimmed to `400;500;600` | Reduces font payload and FOIT/FOUT |
| `index.html` | 52.8 KB | 53.3 KB | Added `perf-lite` bootstrap, preconnects, speculation rules, `#vantaHeroBg` |
| `css/styles.css` | 42.3 KB | 46.6 KB | Hero-scoped Vanta, `perf-lite`, `content-visibility`, `contain`, `@view-transition`, a11y media queries |
| `css/components.css` | 39.3 KB | 40.9 KB | Removed permanent `will-change`, reduced `nav-capsule` blur/transitions, `.skip-to-content`, `.footer-reduce-motion-btn` |
| `js/app.js` | 58.5 KB | 62.7 KB | Critical/deferred boot split, delegated industry clicks, 150ms debounced search, `[data-i18n]` selector pass, marquee IO, bfcache `pageshow`, reduce-motion toggle, `?perf` HUD |
| `js/motion.js` | 20.5 KB | 24.7 KB | Hero-scoped Vanta + 60-frame 4-step governor + IO pause/resume, IO pillar tabs, `scrub: 0.5`, `ignoreMobileResize: true` |
| `js/translations.js` | 212.1 KB | 212.4 KB | Added `skipToContent`, `reduceMotion`, `motionEnabled` in `en` & `si` |

---

## 2. Architecture & Runtime Improvements Summary

- **Phase 0 (Bootstrap & Global Perf Switch):** Synchronous `<head>` bootstrap detects `sessionStorage.perf-lite`, `localStorage.citadel-motion`, `navigator.connection.saveData`/`2g`/`3g`, `hardwareConcurrency <= 2`, `deviceMemory <= 2`, `prefers-reduced-motion`, `?lite`, `?novanta`, and `?perf`.
- **Phase 1 (Vanta Fog):** Scoped to `#vantaHeroBg` inside `#hero` (`isolation: isolate`), lazy-loaded post-`load` idle, DPR capped at `1.5`, 60-frame rolling governor (4-step degradation), `IntersectionObserver` + `visibilitychange` pause/resume, `pagehide` destroy + `pageshow` bfcache restore.
- **Phase 2 (Paint & Compositing):** Removed permanent `will-change` on `.split-word`, `.roll-btn-label`, `[data-reveal]`, `.marquee-track`, `.hero-media-parallax`, `.orb-spark`, `.hero-media-image`; removed layout-thrashing `max-width`/`padding`/`height` transitions on `.nav-capsule` and `.brand-logo`; added `content-visibility: auto` on below-the-fold sections and `contain: content` on cards; paused off-screen marquees via `IntersectionObserver`.
- **Phase 3 (Loading & Asset Delivery):** Compiled static `css/tailwind.css` (32.5 KB), deferred all CDN & local scripts across all 10 HTML pages, added `cdnjs.cloudflare.com` and `cdn.jsdelivr.net` preconnects, removed dark hero preload (`590915.webp`), added `_headers` cache policy.
- **Phase 4 (Main Thread & Interaction Latency):** Replaced `createTreeWalker` with direct `[data-i18n]` query, split `DOMContentLoaded` into critical vs `requestIdleCallback({ timeout: 300 })` deferred tasks, delegated `#industriesGrid` clicks, debounced industry search (`150ms`), added `?perf` FPS/long-task HUD.
- **Phase 5 (Scroll & Animation Feel):** Hero anti-flicker + `2.5s` CSS/JS failsafe, `perf-lite` guard in `initLenis()`, `IntersectionObserver` replacing scroll `getBoundingClientRect()` in `initPillarTabs()`, `scrub: 0.5`, complete `@media (prefers-reduced-motion: reduce)` rules.
- **Phase 6 (Images & Fonts):** On-demand Sinhala fonts, dropped `JetBrains Mono`, responsive `sizes` + `loading="lazy"` on dark hero image, updated official logo paths (`logo-citadel-blue.png`, `logo-citadel-white.png`).
- **Phase 7 (Multi-Page Navigation):** `<script type="speculationrules">` prerendering, `@view-transition { navigation: auto; }`, `document.prerendering` guard, `pageshow` bfcache restore, zero `beforeunload`/`unload` listeners.
- **Phase 8 (Accessibility):** `.skip-to-content` link, WCAG AA `--text-muted: #6B6B72`, `44px` minimum touch targets, footer `#reduceMotionToggle`, `@media (prefers-reduced-transparency)` and `@media (prefers-contrast: more)`.
