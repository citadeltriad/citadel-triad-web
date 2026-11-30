# citadel-triad-web


Corporate website for **Citadel Triad**, the parent company of the Citadel group, and its companies (starting with **Citadel IT Solutions**).

## Site structure

| Page | Purpose |
|---|---|
| `index.html` | Group home page, including the "Citadel Triad Group" companies section |
| `companies.html` | Group structure: parent company, operating companies, upcoming companies |
| `citadel-it-solutions.html` | Citadel IT Solutions company hub (Managed IT, Custom Software, Citadel POS) |
| `it-solutions.html`, `software.html`, `pos.html` | Citadel IT Solutions service lines |
| `bpo.html`, `services.html` | Group services |
| `industries.html`, `methodology.html`, `about.html`, `contact.html` | Shared group pages |
| `404.html` | Not-found page |

### Adding a new company

1. Copy `citadel-it-solutions.html` to a new file and change its copy (keys live under `group` in `js/translations.js`, English and Sinhala).
2. Replace the "Next Citadel company" placeholder card in `index.html` and `companies.html` with a card for the new company.
3. Add the company to the "Our Companies" mega menu and footer in `renderChrome()` in `js/app.js`.
4. Add it to `sitemap.xml` and to `subOrganization` in the JSON-LD on `index.html` and `companies.html`.

### Contact details

Phone, WhatsApp and email are set once in `window.CITADEL_CONTACT` at the top of `js/app.js`.

### Third-party scripts

GSAP and Lenis are self-hosted in `assets/vendor/` so pages do not depend on a CDN.
