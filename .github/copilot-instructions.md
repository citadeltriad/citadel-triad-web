# Citadel Triad Web Agent Instructions

## Project overview

- This is a dependency-free, static marketing website. Serve `index.html` and its relative assets directly; there is no package manager, build step, or framework toolchain.
- The main entry point is `index.html`. Styling lives in `css/styles.css`, and behavior/data lives in `js/app.js` and `js/translations.js`.
- The project uses Tailwind utility classes loaded from the Tailwind CDN plus custom CSS in `css/styles.css`. Do not introduce a build-time Tailwind setup unless the user explicitly requests it.
- The site is a single-page surface in the current checkout, but navigation and footer links may point to future or additional `*.html` pages. Preserve relative-link behavior.

## Source of truth and change discipline

- Keep `index.html`, `js/translations.js`, and `js/app.js` synchronized when changing visible content or interaction.
- Make the smallest complete change. Preserve existing copy, section structure, and visual language unless the request explicitly changes them.
- Reuse existing CSS variables and utility patterns before adding new colors or components.
- Do not generate new asset files, placeholders, or speculative data. Reuse existing files in `assets/images/`.
- Do not modify unrelated files or remove existing content for the sake of simplification.

## HTML and semantic markup

- Use semantic elements and keep heading hierarchy consistent.
- Preserve `data-i18n`, `data-i18n-aria-label`, `data-i18n-placeholder`, and `data-i18n-title` hooks when editing translatable elements.
- Use real `<button type="button">` controls for actions and anchors for navigation.
- Keep existing `id` values used by `js/app.js` unchanged unless a matching JS and documentation update is included.
- Preserve accessible names, `aria-*` state, visible focus styles, and keyboard behavior.
- When adding interactive elements, support both keyboard activation and pointer activation and add clear `aria-expanded`, `aria-pressed`, or `aria-current` state where appropriate.

## Localization

- English and Sinhala are the supported languages. English is the source of truth; every English content key used by the UI should have an equivalent Sinhala entry.
- Keep translation keys aligned across `EXACT_SITE_TRANSLATIONS.en` and `EXACT_SITE_TRANSLATIONS.si`.
- Add runtime-generated labels, placeholders, status text, and dynamic `aria-label` values to `js/app.js` under `EXACT_SITE_TRANSLATIONS.en.runtime` and `.si.runtime`.
- When adding translatable text, prefer `data-i18n="section.key"` and a matching key in `js/translations.js`. Avoid hard-coding visible English text inside JS-generated HTML unless the text is already in the translation data.
- Preserve the existing Unicode Sinhala text convention and the Sinhala font classes (`font-sinhala-heading`, `font-sinhala-body`). Do not add legacy FM font-encoding assumptions.
- Search-by-industry and all generated consultation content must work in both English and Sinhala.

## Themes and styling

- Theme state is stored in `localStorage` under `citadel-theme`; supported values are `dark` and `light`.
- Language state is stored in `localStorage` under `citadel-lang`; supported values are `en` and `si`.
- Theme and language initialization also occurs in the `<head>` of `index.html` to prevent flashes of incorrect state. Keep this behavior when adding shared initialization or saved preferences.
- Use existing CSS custom properties for colors, surfaces, borders, shadows, backgrounds, and transitions.
- Maintain both dark and light theme selectors. Check overrides in `css/styles.css`, not only the default `:root` variables.
- Maintain Sinhala-specific typography and spacing in both themes.
- Preserve the `prefers-reduced-motion` behavior for animations and pointer effects.
- Protect the mobile layout, especially the 380px, 768px, 1024px, 1024-1199px, 1200px, and 1280px breakpoints.

## JavaScript

- Use plain browser JavaScript with no framework or external package imports.
- DOM initialization is centralized in the `DOMContentLoaded` listener in `js/app.js`. Add new feature setup there only when it is page-wide.
- Use null-safe DOM lookup before attaching listeners or mutating optional elements.
- Reuse existing helpers such as `scrollToSection`, `getTranslation`, `renderIndustries`, `setPillar`, and `renderConsultationBrief`.
- Preserve passive scroll/mouse listeners and `requestAnimationFrame` patterns where they reduce layout work or improve animation smoothness.
- Wrap `localStorage`, URL parameter parsing, clipboard operations, and browser-feature access with appropriate guards or existing fallback patterns.
- Do not log sensitive form values or consultation data.
- Avoid inline HTML with unsanitized user input. Existing text from form fields is used in generated summaries; escape or otherwise safely handle new dynamic values.

## Assets and external resources

- Use relative asset paths, for example `assets/images/590915.jpg`.
- Preload hero images only when they are used as the primary above-the-fold media.
- Tailwind, Google Fonts, and other CDN resources are intentional. Do not replace or remove them unless the requested change explicitly calls for it.
- Test image fallbacks and console warnings when changing hero media or loading behavior.

## Validation

- There is no automated test suite or package script in the repository. Validate changes in a browser.
- At minimum, check:
  - Desktop and mobile layouts.
  - Dark and light themes.
  - English and Sinhala language switching.
  - Persistence of theme and language after reload.
  - Existing navigation, pillar switching, industry filtering, consultation form, brief preview, copy action, and WhatsApp link behavior.
  - Keyboard focus, Escape behavior for the mobile menu, and reduced-motion behavior.
- If VS Code Live Preview or a local static server is available, use `index.html` as the preview entry point.
- Before completing a change, inspect the browser console for JavaScript and asset-loading errors.
