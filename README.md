# citadel-triad-web


Corporate website for **Citadel Triad**, the parent company of the Citadel group, and its companies (starting with **Citadel IT Solutions**).

## Site structure

Citadel Triad is the parent group. Each company has its own website on its own subdomain.

| Folder | Website | What it is |
|---|---|---|
| repo root | `citadeltriad.com` | Group site: home, our companies, about, contact |
| `it/` | `it.citadeltriad.com` | Citadel IT Solutions: Citadel POS (first), Digital Marketing, Business Automation, IT Infrastructure Management, industries, how we work, contact |

Read `CLAUDE_MEMORY.md` for the group structure, content rules and a log of changes.

### How pages are built

Pages are generated, not edited by hand:

1. Edit the content (English and Sinhala) in `scripts/build-pages.py`.
2. Run `bash scripts/build.sh`. It writes the HTML pages, `js/translations.js` and the sitemaps, rebuilds `css/tailwind.css`, and runs `scripts/sync-shared.sh`.
3. `scripts/sync-shared.sh` copies the shared CSS, JS and images from the root into `it/`, so each folder can be deployed on its own. Do not edit files in `it/css`, `it/js` or `it/assets`; edit the root copies and sync.

The header and footer come from `renderChrome()` in `js/app.js`. Each page says which site it belongs to with `<meta name="site" content="group|it">`, and `getSiteConfig()` returns that site's menu and footer.

### Hosting (Cloudflare Pages)

- **Group site:** existing Pages project, root directory `/`, custom domain `citadeltriad.com`.
- **Citadel IT Solutions:** a second Pages project from the same repo with **root directory `it`**, no build command, custom domain `it.citadeltriad.com`.
- Until `it.citadeltriad.com` is live, the IT site also works at `citadeltriad.com/it/`, and `_redirects` sends old URLs (`pos.html`, `it-solutions.html` and so on) there. Once it is live, change the targets in `_redirects` to `https://it.citadeltriad.com/...` and add `/it/* https://it.citadeltriad.com/:splat 301`.

### Adding a new company (for example Citadel Real Estate)

1. Add a site config to `getSiteConfig()` in `js/app.js` (menu, footer, labels).
2. Add a `build_<company>()` function in `scripts/build-pages.py` that writes pages into a new folder such as `realestate/`.
3. Add the folder to the loop in `scripts/sync-shared.sh` and to `content` in `tailwind.config.js`.
4. Update the company card on the group site (`company_cards()` in the build script) to link to it.
5. Create a new Cloudflare Pages project with that root directory and its subdomain.

### Contact details

Phone, WhatsApp and email are set once in `window.CITADEL_CONTACT` at the top of `js/app.js`.

### Third-party scripts

GSAP and Lenis are self-hosted in `assets/vendor/` so pages do not depend on a CDN.
