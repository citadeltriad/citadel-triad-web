# Citadel Triad — Performance Guardrails & Maintenance Guide

## 1. Core Web Vitals & Asset Budgets

| Metric / Budget | Target |
|---|---|
| **LCP (Largest Contentful Paint)** | `<= 2.5s` (Hero image `599396.webp` preloaded with `fetchpriority="high"`) |
| **INP (Interaction to Next Paint)** | `<= 200ms` (Debounced search, delegated clicks, no sync TreeWalker) |
| **CLS (Cumulative Layout Shift)** | `<= 0.05` (Explicit `width`/`height` on logos & hero images, `min-height` on `#siteHeaderMount`) |
| **Static Tailwind CSS (`css/tailwind.css`)** | `<= 50 KB` minified (never re-add `cdn.tailwindcss.com`) |
| **Render-blocking JS** | `0` external scripts without `defer` |
| **Frame pacing** | `60 FPS` desktop target; Vanta governor auto-degrades if avg frame time `> 28ms` |

---

## 2. Build Commands

Rebuild static Tailwind CSS after adding/changing utility classes in HTML or JS:

```powershell
npx tailwindcss@3.4.17 -c tailwind.config.js -o css/tailwind.css --minify
```

Verify JS syntax:

```powershell
node --check js/app.js
node --check js/motion.js
node --check js/translations.js
```

---

## 3. Vanta 60-Frame Governor Degradation Ladder

When `html.vanta-active` is running on `index.html`, `startVantaGovernor()` samples 60 consecutive frames. If average frame time exceeds `28ms` (~35 FPS):

| Step | Action | Effect |
|---|---|---|
| **1** | `renderer.setPixelRatio(min(dpr, 1.25))` | Reduces fragment shader fill-rate |
| **2** | `renderer.setPixelRatio(1.0)` | 1x native pixel rendering |
| **3** | `setOptions({ speed: 0.45, blurFactor: 0.45 })` | Halves shader motion & blur cost |
| **4** | `destroyVanta(true)` | Destroys WebGL context, sets `html.perf-lite` & `sessionStorage['perf-lite'] = '1'` |

---

## 4. Query-String Diagnostic Flags

- `?lite` — Forces `html.perf-lite` (disables Vanta, grain, marquee, parallax, heavy transitions).
- `?novanta` — Disables Vanta WebGL only while keeping CSS gradient fallback hidden.
- `?perf` — Enables the bottom-right FPS + Long Task (`LT`) + Mode HUD.

---

## 5. Visual Trade-Offs (Documented)

| Change | Flag / Selector | Rationale |
|---|---|---|
| Vanta scoped to `#hero` instead of full-page fixed | `#vantaHeroBg`, `html.vanta-active` | Eliminates scroll stutter over sticky pillar cards |
| `JetBrains Mono` replaced by system monospace | `--font-mono` | Removes external mono font download; minimal visual delta |
| Sinhala fonts loaded on-demand | `#sinhala-fonts` | Saves 100+ KB for English visitors |
| `backdrop-filter` disabled while Vanta is active | `html.vanta-active .nav-capsule`, `.glass-pill` | Prevents dual GPU blur + WebGL overdraw |
| `.nav-capsule` `max-width`/`padding`/`height` transitions removed | `.nav-capsule`, `.site-header .brand-logo` | Eliminates per-scroll layout thrashing |

---

## 6. Test Matrix

1. **Desktop Light/Dark + EN/SI** on `index.html` and all 9 subpages.
2. **Low-end simulation**: load `index.html?lite` and `index.html?perf` to verify zero Vanta, smooth scroll, and HUD output.
3. **Accessibility**: Tab from top of page to verify `.skip-to-content` focus visibility; toggle `#reduceMotionToggle` in footer and reload to verify persistence.
4. **Navigation**: Verify Speculation Rules `<script type="speculationrules">` and back/forward bfcache (`pageshow`).
