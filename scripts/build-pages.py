# Usage: python3 scripts/build-pages.py   (then scripts/sync-shared.sh)
# Generates the Citadel Triad group site (repo root) and the Citadel IT Solutions site (it/).
# Every visible string is registered with T() in English and Sinhala and written to js/translations.js.
import json, os, re, html
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

GROUP = 'https://citadeltriad.com'
IT = 'https://it.citadeltriad.com'
TECH = 'https://technologies.citadeltriad.com'
TR = {'en': {}, 'si': {}}

def _set(lang, key, val):
    d = TR[lang]
    parts = key.split('.')
    for p in parts[:-1]:
        d = d.setdefault(p, {})
    d[parts[-1]] = val

def T(key, en, si):
    _set('en', key, en); _set('si', key, si)
    return f'data-i18n="{key}"'

def e(t): return html.escape(t, quote=False)

def tx(tag, key, en, si, cls='', extra=''):
    c = f' class="{cls}"' if cls else ''
    x = f' {extra}' if extra else ''
    return f'<{tag}{c}{x} {T(key, en, si)}>{e(en)}</{tag}>'

def pill(key, en, si, dark=False, icon=None):
    cls = 'dm-pill' + (' is-dark' if dark else '') + (' has-icon' if icon else '')
    mark = f'<span class="dm-pill-mark" aria-hidden="true">{icon}</span>' if icon else '<span class="dm-pill-dot" aria-hidden="true"></span>'
    return f'<span class="{cls}">{mark}<span {T(key, en, si)}>{e(en)}</span></span>'

def aria(key, en, si):
    _set('en', key, en); _set('si', key, si)
    return 'aria-label="' + html.escape(en, quote=True) + '" data-i18n-aria-label="' + key + '"'

ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def ic(body): return f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>'
ICONS = {
 'it': ic('<rect x="3" y="4" width="18" height="13" rx="2"/><path d="M8 21h8M12 17v4M9 9l-2 2 2 2M15 9l2 2-2 2"/>'),
 'estate': ic('<path d="M3 21h18M5 21V9l7-5 7 5v12"/><path d="M10 21v-6h4v6"/>'),
 'people': ic('<circle cx="9" cy="8" r="3.2"/><path d="M3 20c.6-3.3 3-5.2 6-5.2s5.4 1.9 6 5.2"/><path d="M16 4.5a3 3 0 0 1 0 6M18 14.6c1.7.6 2.7 2.4 3 5.4"/>'),
 'plus': ic('<path d="M12 5v14M5 12h14"/>'),
 'tech': ic('<rect x="7" y="7" width="10" height="10" rx="2"/><path d="M10 3v4M14 3v4M10 17v4M14 17v4M3 10h4M3 14h4M17 10h4M17 14h4"/>'),
 'pos': ic('<rect x="4" y="3" width="16" height="11" rx="2"/><path d="M4 18h16v3H4zM8 7h8M8 10h5"/>'),
 'shop': ic('<path d="M4 9l1.5-5h13L20 9M4 9h16v11H4zM4 9c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3s3-1.3 3-3c0 1.7 1.3 3 3 3"/>'),
 'cart': ic('<circle cx="9" cy="20" r="1.4"/><circle cx="17" cy="20" r="1.4"/><path d="M3 4h2l2.4 11h11l2-8H6.3"/>'),
 'food': ic('<path d="M7 3v8M5 3v5a2 2 0 0 0 4 0V3M7 11v10M16 3c-1.7 1-3 3.2-3 6v4h3v8"/>'),
 'pharma': ic('<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8 12h8"/>'),
}

def btn(href, key, en, si, kind='primary'):
    return f'<a href="{href}" class="grp-btn grp-btn-{kind}"><span {T(key, en, si)}>{e(en)}</span>{ARROW}</a>'

# Photos: assets/images/<folder>/<name>-<width>.webp, made by scripts/prepare-photos.py.
# scripts/site_photos.py lists every one: its source, size and crop.
exec(compile(open('scripts/site_photos.py', encoding='utf-8').read(), 'scripts/site_photos.py', 'exec'))

def photo(name, sizes, cap=None, cls='', tag='figure'):
    """A photo, decorative unless it has a caption: cap = (key, en, si). Names without a folder are in group/."""
    name = name if '/' in name else 'group/' + name
    _, w, h, small = PHOTOS[name][:4]
    path = f'assets/images/{name}'
    img = (f'<img src="{path}-{w}.webp" srcset="{path}-{small}.webp {small}w, {path}-{w}.webp {w}w" '
           f'sizes="{sizes}" alt="" width="{w}" height="{h}" loading="lazy" decoding="async">')
    c = tx('figcaption', *cap, cls='font-sinhala-body') if cap else ''
    hidden = '' if cap else ' aria-hidden="true"'
    return f'<{tag} class="grp-photo {cls}"{hidden}>{img}{c}</{tag}>'

def head_photo(head, name, cap=None):
    """Section heading with a wide photo in the empty half beside it."""
    return f'<div class="grp-head-photo">{head}' + photo(name, '(max-width: 899px) 100vw, 680px', cap) + '</div>'

def head_block(key, kicker, title, lead, row_btn=None, hid=None):
    k = tx('span', key+'.kicker', *kicker, cls='grp-kicker font-sinhala-heading')
    h = tx('h2', key+'.title', *title, cls='grp-title font-sinhala-heading', extra=(f'id="{hid}" ' if hid else '') + 'data-split data-split-scroll')
    l = tx('p', key+'.lead', *lead, cls='grp-lead font-sinhala-body') if lead else ''
    if row_btn:
        return f'<div class="grp-head grp-head-row"><div>{k}{h}{l}</div>{row_btn}</div>'
    return f'<div class="grp-head">{k}{h}{l}</div>'

def features(key, items, pics=None, fill=None, wide=False, media=None):
    """Numbered cards. pics: one photo per card; wide: photo beside the text; media: ready-made
    HTML per card (a product picture or icon); fill: a photo that closes the last row of the grid."""
    out = []
    for i, (t, d) in enumerate(items):
        pic = photo(pics[i], '(max-width: 639px) 100vw, (max-width: 1099px) 50vw, 340px', cls='grp-feature-pic', tag='div') if pics else ''
        out.append(f'<article class="grp-feature{" has-pic" if pics else ""}{" has-media" if media else ""}">{pic}'
                   + (media[i] if media else '')
                   + f'<div class="grp-feature-text"><span class="grp-feature-num" aria-hidden="true">{i+1:02d}</span>'
                   + tx('h3', f'{key}.{i}.t', *t, cls='font-sinhala-heading')
                   + tx('p', f'{key}.{i}.d', *d, cls='font-sinhala-body') + '</div></article>')
    if fill:
        out.append(photo(fill, '(max-width: 899px) 100vw, 860px', cls='grp-features-fill', tag='div'))
    return f'<div class="grp-features{" has-pics" if pics else ""}{" is-wide" if wide else ""}{" has-fill" if fill else ""}">' + ''.join(out) + '</div>'

def tags(key, items):
    return '<ul class="grp-tags">' + ''.join(tx('li', f'{key}.{i}', *t) for i, t in enumerate(items)) + '</ul>'

def card(key, href, icon, status, status_cls, name, desc, tag_items=None, link=None, featured=False, placeholder=False, pic=None):
    cls = 'grp-card' + (' is-featured' if featured else '') + (' is-placeholder' if placeholder else '') + (' has-top' if pic else '')
    tag = 'a' if href else 'div'
    h = f' href="{href}"' if href else ''
    top = photo(pic, '(max-width: 640px) 100vw, (max-width: 1099px) 50vw, 440px', cls='grp-card-photo', tag='div') if pic else ''
    inner = (top + (f'<div class="grp-card-top"><span class="grp-card-mark">{ICONS[icon]}</span>'
             + tx('span', key+'.status', *status, cls=f'grp-status {status_cls} font-sinhala-heading') + '</div>' if icon else '')
             + tx('h3', key+'.name', *name, cls='grp-card-name font-sinhala-heading')
             + tx('p', key+'.desc', *desc, cls='grp-card-desc font-sinhala-body')
             + (tags(key+'.tags', tag_items) if tag_items else '')
             + (f'<span class="grp-card-link"><span {T(key+".link", *link)}>{e(link[0])}</span>{ARROW}</span>' if link else ''))
    return f'<{tag}{h} class="{cls}">{inner}</{tag}>'

def hero(key, kicker, title, lead, actions='', img='590915'):
    return (f'<section class="grp-hero" aria-labelledby="pageHeading"><div class="grp-hero-media" aria-hidden="true">'
            '<img class="grp-hero-img-light" loading="lazy" src="assets/images/599396.webp" srcset="assets/images/599396-960.webp 960w, assets/images/599396.webp 1920w" sizes="100vw" alt="" width="1920" height="1080" decoding="async" fetchpriority="high">'
            '<img class="grp-hero-img-dark" loading="lazy" src="assets/images/590915.webp" srcset="assets/images/590915-960.webp 960w, assets/images/590915.webp 1920w" sizes="100vw" alt="" width="1920" height="1080" decoding="async"></div>'
            '<div class="grp-hero-inner">'
            + tx('span', key+'.kicker', *kicker, cls='grp-kicker font-sinhala-heading')
            + tx('h1', key+'.title', *title, cls='font-sinhala-heading', extra='id="pageHeading" data-split data-split-scroll')
            + tx('p', key+'.lead', *lead, cls='font-sinhala-body')
            + (f'<div class="grp-hero-actions">{actions}</div>' if actions else '') + '</div></section>')

def home_hero(key, kicker, title, lead, actions):
    return ('<section id="top" class="home-hero" aria-labelledby="homeHeading"><div class="home-hero-media" aria-hidden="true">'
            '<img class="home-hero-img home-hero-img-light" loading="lazy" src="assets/images/599396.webp" srcset="assets/images/599396-960.webp 960w, assets/images/599396.webp 1920w" sizes="100vw" alt="" width="1920" height="1080" fetchpriority="high" decoding="async">'
            '<img class="home-hero-img home-hero-img-dark" loading="lazy" src="assets/images/590915.webp" srcset="assets/images/590915-960.webp 960w, assets/images/590915.webp 1920w" sizes="100vw" alt="" width="1920" height="1080" decoding="async"></div>'
            '<div class="home-hero-inner">'
            + tx('span', key+'.kicker', *kicker, cls='grp-kicker font-sinhala-heading')
            + tx('h1', key+'.title', *title, cls='font-sinhala-heading', extra='id="homeHeading" data-split data-split-scroll')
            + tx('p', key+'.lead', *lead, cls='font-sinhala-body')
            + f'<div class="grp-hero-actions">{actions}</div></div></section>')

def facts(key, items, cls='grp-facts'):
    return f'<dl class="{cls}">' + ''.join(
        f'<div class="grp-fact">' + tx('dt', f'{key}.{i}.l', *l) + tx('dd', f'{key}.{i}.v', *v) + '</div>' for i, (l, v) in enumerate(items)) + '</dl>'

# Anchor ids for sections the dropdown menus link to, keyed by the section's head_block key.
SECTION_IDS = {'g.about.who': 'overview', 'g.about.vm': 'vision', 'g.about.org': 'structure', 'g.about.jr': 'journey',
               'g.inv.ov': 'overview', 'g.inv.app': 'approach', 'g.inv.opp': 'opportunities',
               'tc.home.who': 'industries', 'tc.sol.areas': 'areas', 'tc.sol.plat': 'platform', 'tc.pilot.how': 'how', 'tc.pilot.get': 'benefits'}

def section(inner, cls='grp-section', reveal=True, sid=None):
    r = ' data-reveal="up"' if reveal else ''
    sid = sid or next((v for k, v in SECTION_IDS.items() if f'data-i18n="{k}.kicker"' in inner), None)
    i = f' id="{sid}"' if sid else ''
    return f'<section{i} class="{cls}"{r}>{inner}</section>'

def cta(key, title, lead, href, button, pic=None):
    return (f'<section class="grp-cta{" has-photo" if pic else ""}" data-reveal="up">'
            + (photo(pic, '(max-width: 899px) 100vw, 900px', cls='grp-cta-photo', tag='div') if pic else '') + '<div>' + tx('h2', key+'.title', *title, cls='font-sinhala-heading')
            + tx('p', key+'.lead', *lead, cls='font-sinhala-body') + '</div>' + btn(href, key+'.button', *button) + '</section>')

def steps(key, items, cls='how-steps', pics=None):
    return f'<ol class="{cls}{" has-pics" if pics else ""}">' + ''.join(
        '<li class="how-step">' + (photo(pics[i], '(max-width: 600px) 100vw, (max-width: 1023px) 50vw, 340px', cls='how-pic', tag='div') if pics else '')
        + f'<span class="how-num" aria-hidden="true">{i+1:02d}</span>' + tx('h3', f'{key}.{i}.t', *t, cls='font-sinhala-heading')
        + tx('p', f'{key}.{i}.d', *d, cls='font-sinhala-body') + '</li>' for i, (t, d) in enumerate(items)) + '</ol>'

def split(key, kicker, title, lead, tag_items, actions, step_items):
    left = ('<div>' + tx('span', key+'.kicker', *kicker, cls='grp-kicker font-sinhala-heading')
            + tx('h2', key+'.title', *title, cls='grp-title font-sinhala-heading', extra='data-split data-split-scroll')
            + tx('p', key+'.lead', *lead, cls='grp-lead font-sinhala-body')
            + (tags(key+'.tags', tag_items) if tag_items else '')
            + (f'<div class="grp-hero-actions">{actions}</div>' if actions else '') + '</div>')
    right = '<ol class="grp-steps">' + ''.join(
        f'<li class="grp-step"><span class="grp-step-num" aria-hidden="true">{i+1:02d}</span><div>' + tx('h3', f'{key}.s.{i}.t', *t, cls='font-sinhala-heading')
        + tx('p', f'{key}.s.{i}.d', *d, cls='font-sinhala-body') + '</div></li>' for i, (t, d) in enumerate(step_items)) + '</ol>'
    return f'<section class="grp-section" data-reveal="up"><div class="grp-split">{left}{right}</div></section>'

def note(key, title, lead, href, button, sid=None):
    i = f' id="{sid}"' if sid else ''
    return (f'<section{i} class="grp-section" data-reveal="up"><div class="grp-note">'
            '<img src="assets/images/logo-citadel-white.png" alt="" width="40" height="40" loading="lazy" decoding="async"><div>'
            + tx('h2', key+'.title', *title, cls='font-sinhala-heading') + tx('p', key+'.lead', *lead, cls='font-sinhala-body')
            + '</div>' + btn(href, key+'.button', *button, kind='outline') + '</div></section>')

# ------------------------------------------------------------------ page shell
# The theme/language/perf-lite bootstrap runs in <head> before the CSS paints.
# scripts/cache-bust.py writes the SHA-256 of this block into _headers.
BOOT = '''  <script>
    /* -- Citadel Triad: Theme + Language + Perf-Lite + Hero preload bootstrap -- */
    (function () {
      var root = document.documentElement;
      try { if (localStorage.getItem('citadel-theme') === 'dark') root.dataset.theme = 'dark'; } catch (e) {}
      try {
        var lang = localStorage.getItem('citadel-lang');
        var pageLang = root.getAttribute('data-page-lang');
        /* A page with its own Sinhala URL: someone who chose Sinhala goes there; the page's language is fixed. */
        if (pageLang === 'en' && lang === 'si') {
          var alt = document.querySelector('link[rel="alternate"][hreflang="si"]');
          if (alt) { location.replace(new URL(alt.href).pathname + location.search + location.hash); return; }
        }
        if (pageLang) lang = pageLang;
        if (lang === 'en' || lang === 'si') { root.dataset.lang = lang; root.lang = lang; }
      } catch (e) {}
      try {
        if (root.dataset.lang === 'si') {
          var lk = document.createElement('link');
          lk.rel = 'stylesheet'; lk.id = 'sinhala-fonts';
          lk.href = 'https://fonts.googleapis.com/css2?family=Gemunu+Libre:wght@600;700;800&family=Noto+Sans+Sinhala:wght@400;500;700&family=Yaldevi:wght@400;500;600&display=swap';
          document.head.appendChild(lk);
        }
      } catch (e) {}
      var lite = false;
      try { lite = sessionStorage.getItem('perf-lite') === '1'; } catch (e) {}
      try { if (localStorage.getItem('citadel-motion') === 'off') lite = true; } catch (e) {}
      if (!lite) {
        try {
          var conn = navigator.connection;
          if (conn && (conn.saveData || conn.effectiveType === '2g' || conn.effectiveType === '3g' || conn.effectiveType === 'slow-2g')) lite = true;
        } catch (e) {}
        if (!lite && navigator.hardwareConcurrency <= 2) lite = true;
        if (!lite && navigator.deviceMemory <= 2) lite = true;
        if (!lite && window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) lite = true;
        if (!lite && window.location.search.indexOf('lite') !== -1) lite = true;
      }
      if (lite) root.classList.add('perf-lite');
      if (window.location.search.indexOf('perf') !== -1) root.classList.add('perf-hud');
      if (!lite) root.classList.add('hero-anim-pending');
      /* Only the hero photo for the current theme is fetched first. Pages with
         no hero photo (POS) carry no data attributes and preload nothing. */
      var srcset = root.dataset.theme === 'dark' ? root.dataset.heroDark : root.dataset.heroLight;
      if (srcset) {
        var parts = srcset.split(',');
        var biggest = parts[parts.length - 1].trim().split(' ')[0];
        var p = document.createElement('link');
        p.rel = 'preload'; p.as = 'image'; p.type = 'image/webp';
        p.href = biggest;
        p.setAttribute('imagesrcset', srcset);
        p.setAttribute('imagesizes', '100vw');
        p.fetchPriority = 'high';
        document.head.appendChild(p);
      }
    })();
  </script>
'''

SPECULATION = '  <script type="speculationrules">{"prefetch":[{"source":"document","where":{"href_matches":"/*"},"eagerness":"moderate"}]}</script>\n'

def _hero_attrs(main):
    """Pass the hero photo candidates to <head> for a per-theme preload."""
    if 'autumn.webp' in main:
        return (' data-hero-light="assets/images/autumn-960.webp 960w, assets/images/autumn.webp 1920w"'
                ' data-hero-dark="assets/images/autumn-960.webp 960w, assets/images/autumn.webp 1920w"')
    if 'grp-hero-img-light' in main or 'home-hero-img-light' in main:
        return (' data-hero-light="assets/images/599396-960.webp 960w, assets/images/599396.webp 1920w"'
                ' data-hero-dark="assets/images/590915-960.webp 960w, assets/images/590915.webp 1920w"')
    return ''

# ------------------------------------------------------------------ shared chrome
# Header and footer are written into every page here, so the logo, menu and
# footer paint with the HTML. js/app.js only attaches behaviour.
GROUP_URL = 'https://citadeltriad.com/'
NAV_EXT = '<svg class="nav-dd-ext" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M8 7h9v9"/></svg>'
NAV_CHEVRON = '<svg class="nav-dd-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'

def c(href, i18n, label, di=None, desc=None, ext=False):
    return dict(href=href, i18n=i18n, label=label, di=di, desc=desc, ext=ext)

NAV = {
 'group': [
    dict(key='about', href='about.html', i18n='chrome.group.nav.about', label='About Us', children=[
        c('about.html#overview', 'chrome.dd.about.overview', 'Who we are', 'chrome.dd.about.overviewD', 'The group and how it works'),
        c('about.html#vision', 'chrome.dd.about.vision', 'Vision and values', 'chrome.dd.about.visionD', 'What we work towards and stand for'),
        c('about.html#structure', 'chrome.dd.about.structure', 'Group structure', 'chrome.dd.about.structureD', 'The parent company and its companies'),
        c('about.html#journey', 'chrome.dd.about.journey', 'Our journey', 'chrome.dd.about.journeyD', 'How the group is growing')]),
    dict(key='sectors', href='sectors.html', i18n='chrome.group.nav.sectors', label='Sectors', wide=True, children=[
        c('https://it.citadeltriad.com/', 'chrome.dd.sec.it', 'Citadel IT Solutions', 'chrome.dd.sec.itD', 'Information technology', ext=True),
        c('https://technologies.citadeltriad.com/', 'chrome.dd.sec.tech', 'Citadel Triad Technologies', 'chrome.dd.sec.techD', 'IoT and innovation', ext=True),
        c(None, 'chrome.dd.sec.re', 'Citadel Real Estate', 'chrome.dd.sec.reD', 'Real estate, planned'),
        c('sectors.html', 'chrome.dd.sec.all', 'All sectors', 'chrome.dd.sec.allD', "Overview of the group's sectors")]),
    dict(key='investors', href='investors.html', i18n='chrome.group.nav.investors', label='Investors', children=[
        c('investors.html#overview', 'chrome.dd.inv.overview', 'Overview', 'chrome.dd.inv.overviewD', 'The group at a glance'),
        c('investors.html#approach', 'chrome.dd.inv.approach', 'Our approach', 'chrome.dd.inv.approachD', 'How the group grows'),
        c('investors.html#opportunities', 'chrome.dd.inv.opp', 'Opportunities', 'chrome.dd.inv.oppD', 'Ways to work with the group'),
        c('contact.html?topic=investor', 'chrome.dd.inv.contact', 'Investor contact', 'chrome.dd.inv.contactD', 'Discuss an investment or partnership')]),
    dict(key='news', href='news.html', i18n='chrome.group.nav.news', label='News'),
    dict(key='blog', href='blog.html', i18n='chrome.group.nav.blog', label='Blog'),
 ],
 'it': [
    dict(key='pos', href='pos.html', i18n='chrome.it.nav.pos', label='Citadel POS', children=[
        c('pos.html', 'chrome.dd.pos.over', 'Citadel POS system', 'chrome.dd.pos.overD', 'What it does and how it works'),
        c('pos.html#pos-pricing', 'chrome.dd.pos.plans', 'Software plans', 'chrome.dd.pos.plansD', 'Monthly and yearly prices'),
        c('pos-machine-prices.html', 'chrome.dd.pos.hw', 'POS hardware and prices', 'chrome.dd.pos.hwD', 'Terminals, printers, scanners and drawers')]),
    dict(key='digital-marketing', href='digital-marketing.html', i18n='chrome.it.nav.marketing', label='Digital Marketing'),
    dict(key='automation', href='automation.html', i18n='chrome.it.nav.automation', label='Automation'),
    dict(key='it-infrastructure', href='it-infrastructure.html', i18n='chrome.it.nav.infrastructure', label='IT Infrastructure'),
    dict(key='industries', href='industries.html', i18n='chrome.it.nav.industries', label='Industries'),
 ],
 'tech': [
    dict(key='tc-solutions', href='solutions.html', i18n='chrome.tc.nav.solutions', label='Solutions', children=[
        c('solutions.html#areas', 'chrome.dd.tc.areas', 'Solution areas', 'chrome.dd.tc.areasD', 'Cold chain, energy, equipment and security'),
        c('solutions.html#platform', 'chrome.dd.tc.platform', 'Platform', 'chrome.dd.tc.platformD', 'Dashboard, alerts and reports'),
        c('index.html#industries', 'chrome.dd.tc.who', 'Who it is for', 'chrome.dd.tc.whoD', 'Retail, food, health and operations')]),
    dict(key='tc-pilot', href='pilot-program.html', i18n='chrome.tc.nav.pilot', label='Pilot Program', children=[
        c('pilot-program.html#how', 'chrome.dd.tc.how', 'How it works', 'chrome.dd.tc.howD', 'Four steps from problem to results'),
        c('pilot-program.html#benefits', 'chrome.dd.tc.benefits', 'What partners get', 'chrome.dd.tc.benefitsD', 'Early access and a say in the product'),
        c('contact.html?topic=pilot', 'chrome.dd.tc.apply', 'Apply', 'chrome.dd.tc.applyD', 'Become a pilot partner')]),
    dict(key='tc-group', href='https://citadeltriad.com/', i18n='chrome.tc.nav.group', label='Citadel Triad Group', children=[
        c('https://citadeltriad.com/', 'chrome.it.footer.groupHome', 'Group home', 'chrome.dd.tc.groupD', 'The parent company', ext=True),
        c('https://citadeltriad.com/sectors.html', 'chrome.it.footer.groupCompanies', 'Group sectors', 'chrome.dd.tc.sectorsD', 'All Citadel companies', ext=True),
        c('https://citadeltriad.com/news.html', 'chrome.it.footer.groupNews', 'Group news', 'chrome.dd.tc.newsD', 'Announcements from the group', ext=True)]),
 ],
}

FOOTER = {
 'group': dict(brandLabel='', brandKey=None, crossLink=None, taglineKey='chrome.group.tagline',
    tagline='Specialist companies. One trusted group.', summaryKey='chrome.group.summary',
    summary='Citadel Triad is a Sri Lankan group of companies, headquartered in Colombo.',
    copyrightKey='chrome.group.copyright', copyright='© 2026 Citadel Triad. All rights reserved. Colombo, Sri Lanka.',
    cols=[
      dict(i18n='chrome.group.footer.companiesTitle', title='Our sectors', links=[
        c('https://it.citadeltriad.com/', 'chrome.group.footer.it', 'Citadel IT Solutions'),
        c('https://technologies.citadeltriad.com/', 'chrome.group.footer.tech', 'Citadel Triad Technologies'),
        c(None, 'chrome.group.footer.realEstate', 'Citadel Real Estate (planned)')]),
      dict(i18n='chrome.group.footer.groupTitle', title='The group', links=[
        c('about.html', 'chrome.group.nav.about', 'About Us'),
        c('sectors.html', 'chrome.group.nav.sectors', 'Sectors'),
        c('investors.html', 'chrome.group.nav.investors', 'Investors'),
        c('news.html', 'chrome.group.nav.news', 'News'),
        c('blog.html', 'chrome.group.nav.blog', 'Blog'),
        c('contact.html', 'nav.contactUs', 'Contact us')])]),
 'it': dict(brandLabel='IT Solutions', brandKey='chrome.it.brandLabel',
    crossLink=c(GROUP_URL, 'chrome.it.groupLink', 'A Citadel Triad company'), taglineKey='chrome.it.tagline',
    tagline='Technology that runs your business.', summaryKey='chrome.it.summary',
    summary='Citadel IT Solutions is the technology company of the Citadel Triad Group, based in Colombo, Sri Lanka.',
    copyrightKey='chrome.it.copyright', copyright='© 2026 Citadel IT Solutions, a Citadel Triad company. All rights reserved.',
    cols=[
      dict(i18n='chrome.it.footer.servicesTitle', title='Services', links=[
        c('pos.html', 'chrome.it.nav.pos', 'Citadel POS'),
        c('pos-machine-prices.html', 'chrome.dd.pos.hw', 'POS hardware and prices'),
        c('digital-marketing.html', 'chrome.it.nav.marketing', 'Digital Marketing'),
        c('automation.html', 'chrome.it.nav.automation', 'Automation'),
        c('it-infrastructure.html', 'chrome.it.nav.infrastructure', 'IT Infrastructure')]),
      dict(i18n='chrome.it.footer.companyTitle', title='Company', links=[
        c('industries.html', 'chrome.it.nav.industries', 'Industries'),
        c('how-we-work.html', 'chrome.it.footer.howWeWork', 'How we work'),
        c('contact.html', 'nav.contactUs', 'Contact us')]),
      dict(i18n='chrome.it.footer.groupTitle', title='Citadel Triad Group', links=[
        c(GROUP_URL, 'chrome.it.footer.groupHome', 'Group home'),
        c(GROUP_URL + 'sectors.html', 'chrome.it.footer.groupCompanies', 'Group sectors'),
        c(GROUP_URL + 'news.html', 'chrome.it.footer.groupNews', 'Group news'),
        c(GROUP_URL + 'about.html', 'chrome.it.footer.groupAbout', 'About the group')])]),
 'tech': dict(brandLabel='Technologies', brandKey='chrome.tc.brandLabel',
    crossLink=c(GROUP_URL, 'chrome.it.groupLink', 'A Citadel Triad company'), taglineKey='chrome.tc.tagline',
    tagline='See it sooner. Act in time.', summaryKey='chrome.tc.summary',
    summary='Citadel Triad Technologies is the IoT and innovation company of the Citadel Triad Group, based in Colombo, Sri Lanka.',
    copyrightKey='chrome.tc.copyright', copyright='© 2026 Citadel Triad Technologies, a Citadel Triad company. All rights reserved.',
    cols=[
      dict(i18n='chrome.tc.footer.solutionsTitle', title='Solutions', links=[
        c('solutions.html', 'chrome.tc.nav.solutions', 'Solutions'),
        c('pilot-program.html', 'chrome.tc.nav.pilot', 'Pilot Program')]),
      dict(i18n='chrome.tc.footer.companyTitle', title='Company', links=[
        c('contact.html', 'nav.contactUs', 'Contact us')]),
      dict(i18n='chrome.it.footer.groupTitle', title='Citadel Triad Group', links=[
        c(GROUP_URL, 'chrome.it.footer.groupHome', 'Group home'),
        c(GROUP_URL + 'sectors.html', 'chrome.it.footer.groupCompanies', 'Group sectors'),
        c(GROUP_URL + 'news.html', 'chrome.it.footer.groupNews', 'Group news')])]),
}

def _nav_child(child, cls):
    body = f'<span class="nav-dd-title" data-i18n="{child["i18n"]}">{e(child["label"])}</span>'
    if child.get('di'):
        body += f'<span class="nav-dd-desc font-sinhala-body" data-i18n="{child["di"]}">{e(child["desc"])}</span>'
    if not child.get('href'):
        return f'<span class="{cls} is-muted">{body}</span>'
    ext = ' target="_blank" rel="noopener"' if child.get('ext') else ''
    return f'<a class="{cls}" href="{child["href"]}"{ext}>{body}{NAV_EXT if child.get("ext") else ""}</a>'

def _desktop_item(item):
    if not item.get('children'):
        return (f'<a href="{item["href"]}" data-nav="{item["key"]}" class="nav-pill-item font-sinhala-heading">'
                f'<span data-i18n="{item["i18n"]}">{e(item["label"])}</span></a>')
    wide = ' nav-dd-wide' if item.get('wide') else ''
    kids = ''.join(_nav_child(k, 'nav-dd-link') for k in item['children'])
    return (f'<div class="nav-dd{wide}" data-nav-dd>'
            f'<button type="button" class="nav-pill-item nav-dd-trigger font-sinhala-heading" data-nav="{item["key"]}" aria-expanded="false" aria-controls="navdd-{item["key"]}">'
            f'<span data-i18n="{item["i18n"]}">{e(item["label"])}</span>{NAV_CHEVRON}</button>'
            f'<div class="nav-dd-panel" id="navdd-{item["key"]}">'
            f'<div class="nav-dd-list font-sinhala-heading">{kids}</div></div></div>')

def _mobile_item(item):
    if not item.get('children'):
        return (f'<a href="{item["href"]}" data-nav="{item["key"]}" data-i18n="{item["i18n"]}" '
                f'class="mobile-nav-link font-sinhala-heading">{e(item["label"])}</a>')
    kids = ''.join(_nav_child(k, 'mobile-nav-sublink') for k in item['children'])
    return (f'<details class="mobile-nav-group">'
            f'<summary class="mobile-nav-link mobile-nav-summary font-sinhala-heading" data-nav="{item["key"]}">'
            f'<span data-i18n="{item["i18n"]}">{e(item["label"])}</span>{NAV_CHEVRON}</summary>'
            f'<div class="mobile-nav-sublinks">{kids}</div></details>')

def brand_logo(site):
    f = FOOTER[site]
    company = ' brand-logo-company' if f['brandLabel'] else ''
    def one(kind):
        base = f'assets/images/logo-citadel-{kind}'
        return ('<picture class="brand-logo-picture">'
                f'<source type="image/webp" srcset="{base}-400.webp">'
                f'<img class="brand-logo brand-logo-hrz brand-logo-{kind}{company}" src="{base}.png" '
                'alt="Citadel Triad" width="400" height="75" decoding="async">'
                '</picture>')
    label = (f'<span class="brand-company-label" data-i18n="{f["brandKey"]}">{e(f["brandLabel"])}</span>'
             if f['brandLabel'] else '')
    return one('blue') + one('white') + label

def header_html(site):
    logo = brand_logo(site)
    nav = NAV[site]
    footer = FOOTER[site]
    desktop = ''.join(_desktop_item(i) for i in nav)
    mobile = ''.join(_mobile_item(i) for i in nav)
    cross = (f'<a href="{footer["crossLink"]["href"]}" class="mobile-nav-sublink font-sinhala-heading" '
             f'data-i18n="{footer["crossLink"]["i18n"]}">{e(footer["crossLink"]["label"])}</a>') if footer['crossLink'] else ''
    moon = ('<svg class="theme-icon theme-icon-moon" viewBox="0 0 24 24" fill="none" aria-hidden="true">'
            '<path d="M20.2 15.2A8.7 8.7 0 0 1 8.8 3.8 8.7 8.7 0 1 0 20.2 15.2Z" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>')
    sun = ('<svg class="theme-icon theme-icon-sun" viewBox="0 0 24 24" fill="none" aria-hidden="true">'
           '<circle cx="12" cy="12" r="4" stroke="currentColor" stroke-width="1.7"/>'
           '<path d="M12 2v2m0 16v2M4.9 4.9l1.4 1.4m11.4 11.4 1.4 1.4M2 12h2m16 0h2M4.9 19.1l1.4-1.4m11.4-11.4 1.4-1.4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>')
    theme_btn = (f'<button type="button" class="theme-toggle-header" data-theme-toggle aria-label="Switch to dark mode" aria-pressed="true" title="Switch to dark mode">'
                 f'<span class="sr-only">Switch to dark mode</span>{moon}{sun}</button>')
    arrow = '<svg class="roll-btn-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
    label = '<span class="roll-btn-label font-sinhala-heading" data-i18n="nav.contactUs">Contact us</span>'
    dup = '<span class="roll-btn-label roll-btn-duplicate font-sinhala-heading" aria-hidden="true" data-i18n="nav.contactUs">Contact us</span>'
    return f'''
      <a href="#main" class="skip-to-content" data-i18n="runtime.skipToContent">Skip to main content</a>
      <header class="site-header" id="siteHeader">
        <div class="nav-capsule">
          <a href="index.html" id="brandHomeBtn" class="brand-dock">{logo}</a>
          <nav class="primary-nav" aria-label="Primary navigation" data-i18n-aria-label="runtime.navLabel">
            <div class="primary-nav-links">{desktop}</div>
          </nav>
          <div class="utility-dock">
            <a href="contact.html" data-nav="contact" class="roll-btn roll-btn-outline roll-btn-sm nav-roll-cta">
              <span class="roll-btn-inner">{label}{dup}</span>
            </a>
            <div class="header-lang-switch" role="group" aria-label="Language" data-i18n-aria-label="runtime.languageGroupLabel">
              <button type="button" class="language-switch-option" data-language-choice="en" lang="en" aria-label="EN, English">EN</button>
              <button type="button" class="language-switch-option font-sinhala-heading" data-language-choice="si" lang="si" aria-label="සිං, සිංහල">සිං</button>
            </div>
            {theme_btn}
            <button type="button" id="mobileNavToggle" class="mobile-nav-toggle" aria-label="Open navigation menu" aria-controls="mobileNavPanel" aria-expanded="false">
              <span class="menu-bars" aria-hidden="true"><span></span><span></span></span>
            </button>
          </div>
        </div>
      </header>

      <nav id="mobileNavPanel" class="mobile-nav-panel" aria-label="Mobile Navigation" data-i18n-aria-label="runtime.navLabel" data-lenis-prevent hidden>
        <div class="mobile-nav-header">
          <a href="index.html" class="brand-dock">{logo}</a>
          <div class="mobile-nav-header-controls">
            {theme_btn}
            <button type="button" id="mobileNavCloseBtn" class="mobile-nav-close-btn" aria-label="Close navigation menu" data-i18n-aria-label="runtime.mobileMenuClose">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M18 6 6 18M6 6l12 12"/></svg>
            </button>
          </div>
        </div>
        <div class="mobile-nav-links-wrap">{mobile}{cross}</div>
        <div class="mobile-nav-footer-dock">
          <div class="header-lang-switch mobile-lang-switch" role="group" aria-label="Language" data-i18n-aria-label="runtime.languageGroupLabel">
            <button type="button" class="language-switch-option" data-language-choice="en" lang="en" aria-label="EN, English">EN</button>
            <button type="button" class="language-switch-option font-sinhala-heading" data-language-choice="si" lang="si" aria-label="සිං, සිංහල">සිං</button>
          </div>
          <a href="contact.html" data-nav="contact" class="roll-btn roll-btn-primary" style="width:100%">
            <span class="roll-btn-inner">{label}{dup}</span>{arrow}
          </a>
        </div>
      </nav>
'''

def footer_html(site):
    logo = brand_logo(site)
    f = FOOTER[site]
    cols = ''
    for col in f['cols']:
        links = ''
        for lk in col['links']:
            if lk.get('href'):
                links += f'<li><a href="{lk["href"]}" data-i18n="{lk["i18n"]}">{e(lk["label"])}</a></li>'
            else:
                links += f'<li><span class="footer-link-muted" data-i18n="{lk["i18n"]}">{e(lk["label"])}</span></li>'
        cols += (f'<div><div class="footer-col-title font-sinhala-heading" data-i18n="{col["i18n"]}">{e(col["title"])}</div>'
                 f'<ul class="footer-links-list font-sinhala-body">{links}</ul></div>')
    cross = (f'<a href="{f["crossLink"]["href"]}" class="footer-cross-link" data-i18n="{f["crossLink"]["i18n"]}">'
             f'{e(f["crossLink"]["label"])}</a>') if f['crossLink'] else ''
    arrow = '<svg class="roll-btn-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
    label = '<span class="roll-btn-label font-sinhala-heading" data-i18n="nav.contactUs">Contact us</span>'
    dup = '<span class="roll-btn-label roll-btn-duplicate font-sinhala-heading" aria-hidden="true" data-i18n="nav.contactUs">Contact us</span>'
    return f'''<footer class="site-footer" id="siteFooter">
        <div class="footer-bg-stack" aria-hidden="true">
          <picture class="footer-bg-picture">
            <img src="assets/images/fortress-blue-hour.webp"
              srcset="assets/images/fortress-blue-hour-960.webp 960w, assets/images/fortress-blue-hour.webp 1536w"
              sizes="100vw" alt="" width="1536" height="864"
              loading="lazy" decoding="async" class="footer-bg-image" />
          </picture>
          <div class="footer-bg-overlay"></div>
        </div>
        <div class="footer-top">
          <a href="index.html" class="brand-dock">{logo}</a>
        </div>
        <div class="footer-main-container">
          <div class="footer-cta-row">
            <span class="footer-tagline font-sinhala-heading" data-i18n="{f["taglineKey"]}">{e(f["tagline"])}</span>
            <a href="contact.html" class="roll-btn roll-btn-light"><span class="roll-btn-inner">{label}{dup}</span>{arrow}</a>
          </div>
          <div class="footer-grid footer-grid-site">
            <div><p class="footer-brand-summary font-sinhala-body" data-i18n="{f["summaryKey"]}">{e(f["summary"])}</p></div>
            {cols}
          </div>
          <div class="footer-bottom-bar">
            <div class="font-sinhala-body" data-i18n="{f["copyrightKey"]}">{e(f["copyright"])}</div>
            <div class="footer-badges font-sinhala-body">{cross}
              <button type="button" id="reduceMotionToggle" class="footer-reduce-motion-btn" aria-pressed="false" data-i18n="runtime.reduceMotion">Reduce motion</button>
            </div>
          </div>
        </div>
      </footer>'''

def clean_path(rel):
    """'index.html' -> '', 'pos.html' -> 'pos': the URL the server really serves."""
    rel = rel[:-5] if rel.endswith('.html') else rel
    if rel.endswith('/index'): return rel[:-5]
    return '' if rel == 'index' else rel

def page(path, site, page_id, title, desc, main, main_cls='grp-page', extra_js='', ld=None, noindex=False, extra_css='', raw_body=False, pre_js='', head_extra=''):
    base = {'group': GROUP, 'it': IT, 'tech': TECH}[site]
    rel = path.split('/', 1)[1] if path.startswith(('it/', 'tech/')) else path
    # The server answers /pos for pos.html (and redirects pos.html to /pos), so canonical URLs carry no .html.
    url = base + '/' + clean_path(rel)
    # The 404 page is served at any address, such as /news/old-page, so its links must start from the site root.
    base_tag = '\n  <base href="/" />' if rel == '404.html' else ''
    site_name = {'group': 'Citadel Triad', 'it': 'Citadel IT Solutions', 'tech': 'Citadel Triad Technologies'}[site]
    _set('en', f'pageTitles.{page_id}', title[0]); _set('si', f'pageTitles.{page_id}', title[1])
    seo = (f'  <meta name="description" content="{html.escape(desc)}" />\n'
           + ('  <meta name="robots" content="noindex" />\n' if noindex else f'  <link rel="canonical" href="{url}" />\n')
           + f'  <meta property="og:type" content="website" />\n  <meta property="og:site_name" content="{site_name}" />\n'
           f'  <meta property="og:title" content="{html.escape(title[0])}" />\n  <meta property="og:description" content="{html.escape(desc)}" />\n'
           f'  <meta property="og:url" content="{url}" />\n  <meta property="og:image" content="{base}/assets/images/599396.webp" />\n'
           '  <meta name="twitter:card" content="summary_large_image" />\n')
    # IT site pages have a static Sinhala copy at /si/ (scripts/build-si.py); link the pair both ways.
    bilingual = site == 'it' and not noindex and page_id != '404'
    if bilingual:
        si_url = base + '/si/' + clean_path(rel)
        seo += (f'  <link rel="alternate" hreflang="en" href="{url}" />\n  <link rel="alternate" hreflang="si" href="{si_url}" />\n'
                f'  <link rel="alternate" hreflang="x-default" href="{url}" />\n')
    if ld:
        seo += '  <script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n'
    chrome_header = header_html(site)
    chrome_footer = footer_html(site)
    hero_attrs = _hero_attrs(main)
    doc = f'''<!DOCTYPE html>
<html lang="en" data-theme="light" data-lang="en"{' data-page-lang="en"' if bilingual else ''}{hero_attrs}>
<head>
  <meta charset="UTF-8" />{base_tag}
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="site" content="{site}" />
  <meta name="page-id" content="{page_id}" />
  <meta id="themeColorMeta" name="theme-color" content="#FFFFFF" />
  <title data-i18n="pageTitles.{page_id}">{e(title[0])}</title>

{seo}
  <link rel="icon" type="image/png" href="assets/images/CTFAVICON.png?v=2" />
  <link rel="apple-touch-icon" href="assets/images/CTFAVICON.png?v=2" />
  <link rel="preload" as="font" type="font/woff2" href="assets/fonts/inter-400.woff2" crossorigin />
  <link rel="preload" as="font" type="font/woff2" href="assets/fonts/inter-tight-500.woff2" crossorigin />
  <meta name="i18n-si" data-src="js/translations-si.js" />{head_extra}
{BOOT}
  <link rel="stylesheet" href="css/tailwind.css" />
  <link rel="stylesheet" href="css/styles.css" />
  <link rel="stylesheet" href="css/components.css" />
  <link rel="stylesheet" href="css/group.css" />
  <link rel="stylesheet" href="css/site.css" />{extra_css}
{SPECULATION}</head>
<body>
  <div id="siteHeaderMount">{chrome_header}
  </div>

  <div id="appFrame" class="site-frame">
    {main if raw_body else f'<main id="main" class="{main_cls}">{main}</main>'}
  </div>

  <div id="siteFooterMount">{chrome_footer}</div>

  <script src="assets/vendor/gsap.min.js" defer></script>
  <script src="assets/vendor/ScrollTrigger.min.js" defer></script>
  <script src="assets/vendor/lenis.min.js" defer></script>
{pre_js}
  <script src="js/motion.js" defer></script>
  <script src="js/app.js" defer></script>{extra_js}
</body>
</html>
'''
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    open(path, 'w').write(doc)

# ------------------------------------------------------------------ shared: contact page
def contact_page(path, site, ns, topics, intro_title, intro_lead, desc, ld, pic=''):
    opts = ''.join(f'<option value="{e(t[0])}" {T(f"{ns}.contact.topics.{i}", *t)}>{e(t[0])}</option>' for i, t in enumerate(topics))
    cards = (
      f'<a class="contact-card" data-contact-href="whatsapp" href="https://wa.me/94762441238" target="_blank" rel="noopener noreferrer">'
      + tx('span', 'chrome.contact.whatsapp', 'WhatsApp', 'WhatsApp', cls='contact-card-label')
      + '<span class="contact-card-value" data-contact-text="phoneDisplay">076 244 1238</span></a>'
      + f'<a class="contact-card" data-contact-href="phone" href="tel:+94762441238">'
      + tx('span', 'chrome.contact.phone', 'Phone', 'දුරකථනය', cls='contact-card-label')
      + '<span class="contact-card-value" data-contact-text="phoneDisplay">076 244 1238</span></a>'
      + f'<a class="contact-card" data-contact-href="email" href="mailto:hello@citadeltriad.com">'
      + tx('span', 'chrome.contact.email', 'Email', 'ඊමේල්', cls='contact-card-label')
      + '<span class="contact-card-value" data-contact-text="email">hello@citadeltriad.com</span></a>'
      + '<div class="contact-card">' + tx('span', 'chrome.contact.office', 'Office', 'කාර්යාලය', cls='contact-card-label')
      + tx('span', 'chrome.contact.city', 'Colombo, Sri Lanka', 'කොළඹ, ශ්‍රී ලංකාව', cls='contact-card-value') + '</div>')
    form = f'''<form id="enquiryForm" class="contact-form" novalidate data-site="{site}">
          <div class="contact-row">
            <label class="contact-field"><span {T('chrome.contact.name', 'Your name', 'ඔබගේ නම')}>Your name</span><input id="enqName" name="name" type="text" autocomplete="name" required aria-describedby="enqError"></label>
            <label class="contact-field"><span {T('chrome.contact.company', 'Business name (optional)', 'ව්‍යාපාරයේ නම (අත්‍යවශ්‍ය නොවේ)')}>Business name (optional)</span><input id="enqCompany" name="company" type="text" autocomplete="organization"></label>
          </div>
          <label class="contact-field"><span {T('chrome.contact.topic', 'What is it about?', 'මෙය කුමක් ගැනද?')}>What is it about?</span><select id="enqTopic" name="topic">{opts}</select></label>
          <label class="contact-field"><span {T('chrome.contact.message', 'Message', 'පණිවිඩය')}>Message</span><textarea id="enqMessage" name="message" rows="5" required aria-describedby="enqError"></textarea></label>
          <p id="enqError" class="contact-error" role="alert" hidden {T('chrome.contact.error', 'Please add your name and a short message.', 'කරුණාකර ඔබගේ නම සහ කෙටි පණිවිඩයක් ඇතුළත් කරන්න.')}>Please add your name and a short message.</p>
          <div class="contact-actions">
            <button type="submit" class="grp-btn grp-btn-primary" data-send="whatsapp"><span {T('chrome.contact.sendWhatsapp', 'Send on WhatsApp', 'WhatsApp හරහා යවන්න')}>Send on WhatsApp</span>{ARROW}</button>
            <button type="button" class="grp-btn grp-btn-outline" data-send="email"><span {T('chrome.contact.sendEmail', 'Send by email', 'ඊමේල් මගින් යවන්න')}>Send by email</span>{ARROW}</button>
          </div>
          <p class="contact-hint" {T('chrome.contact.hint', 'Your message opens in WhatsApp or your email app, ready to send. Nothing is stored on this website.', 'ඔබගේ පණිවිඩය යැවීමට සූදානම්ව WhatsApp හෝ ඔබගේ ඊමේල් යෙදුම තුළ විවෘත වේ. මෙම වෙබ් අඩවියේ කිසිවක් ගබඩා නොකෙරේ.')}>Your message opens in WhatsApp or your email app, ready to send. Nothing is stored on this website.</p>
        </form>'''
    main = (f'<section class="grp-section contact-intro">' + tx('span', f'{ns}.contact.kicker', 'CONTACT', 'සම්බන්ධ වන්න', cls='grp-kicker font-sinhala-heading')
            + tx('h1', f'{ns}.contact.title', *intro_title, cls='grp-title font-sinhala-heading')
            + tx('p', f'{ns}.contact.lead', *intro_lead, cls='grp-lead font-sinhala-body') + '</section>'
            + f'<section class="grp-section"><div class="contact-layout"><div class="contact-form-wrap">{form}</div><div class="contact-cards">{cards}{pic}</div></div></section>')
    page_id = {'group': 'contact', 'it': 'it-contact', 'tech': 'tc-contact'}[site]
    title = intro_title if site == 'tech' else ('Contact Citadel Triad', 'Citadel Triad අමතන්න') if site == 'group' else ('Contact Citadel IT Solutions', 'Citadel IT Solutions අමතන්න')
    page(path, site, page_id, title, desc, main, extra_js='\n  <script src="js/contact.js" defer></script>', ld=ld)

def page_404(path, site):
    pid = {'group': '404', 'it': 'it-404', 'tech': 'tc-404'}[site]
    main = ('<section class="grp-404">' + '<span class="grp-404-code">404</span>'
            + tx('h1', 'chrome.notFound.title', 'This page could not be found', 'මෙම පිටුව සොයාගත නොහැක', cls='grp-title font-sinhala-heading')
            + tx('p', 'chrome.notFound.lead', 'The page may have moved. Use the links below to find your way.', 'පිටුව වෙනත් තැනකට ගෙන ගොස් ඇති විය හැක. පහත සබැඳි භාවිතා කරන්න.', cls='grp-lead font-sinhala-body')
            + '<div class="grp-hero-actions">' + btn('/', 'chrome.notFound.home', 'Go to the home page', 'මුල් පිටුවට යන්න')
            + btn('/contact.html', 'chrome.notFound.contact', 'Contact us', 'අප අමතන්න', kind='outline') + '</div></section>')
    page(path, site, pid, ('Page not found', 'පිටුව හමු නොවීය'), 'The page you were looking for could not be found.', main, noindex=True)

# ================================================================== GROUP SITE
ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Citadel Triad", "url": GROUP + "/",
       "logo": GROUP + "/assets/images/logo-citadel-blue.png", "email": "hello@citadeltriad.com", "telephone": "+94762441238",
       "address": {"@type": "PostalAddress", "addressLocality": "Colombo", "addressCountry": "LK"},
       "subOrganization": [{"@type": "Organization", "name": "Citadel IT Solutions", "url": IT + "/"}]}
IT_ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Citadel IT Solutions", "url": IT + "/",
          "logo": IT + "/assets/images/logo-citadel-blue.png", "email": "hello@citadeltriad.com", "telephone": "+94762441238",
          "parentOrganization": {"@type": "Organization", "name": "Citadel Triad", "url": GROUP + "/"},
          "address": {"@type": "PostalAddress", "addressLocality": "Colombo", "addressCountry": "LK"}}

SECTOR_CARDS = [
  # key, href, icon, status, status_cls, sector, company, desc, tags, link, featured, placeholder
  ('g.sec.it', IT + '/', 'it', ('Operating', 'ක්‍රියාත්මකයි'), 'is-live',
   ('Information Technology', 'තොරතුරු තාක්ෂණය'), ('Citadel IT Solutions', 'Citadel IT Solutions'),
   ('Point of sale systems, digital marketing, business automation and IT infrastructure management for businesses of every size.',
    'සෑම ප්‍රමාණයකම ව්‍යාපාර සඳහා විකුණුම් පද්ධති, ඩිජිටල් අලෙවිකරණය, ව්‍යාපාර ස්වයංක්‍රීයකරණය සහ IT යටිතල පහසුකම් කළමනාකරණය.'),
   [('Citadel POS', 'Citadel POS'), ('Digital marketing', 'ඩිජිටල් අලෙවිකරණය'), ('Automation', 'ස්වයංක්‍රීයකරණය'), ('IT infrastructure', 'IT යටිතල පහසුකම්')],
   ('Visit Citadel IT Solutions', 'Citadel IT Solutions වෙත පිවිසෙන්න'), True, False),
  ('g.sec.tech', TECH + '/', 'tech', ('Launching', 'දියත් කෙරෙමින්'), 'is-group',
   ('IoT and Innovation', 'IoT සහ නවෝත්පාදන'), ('Citadel Triad Technologies', 'Citadel Triad Technologies'),
   ('Connected devices, sensors and software products designed and built by the group, starting with solutions for businesses.',
    'ව්‍යාපාර සඳහා විසඳුම්වලින් ආරම්භ කරමින්, සමූහය විසින් නිර්මාණය කර ගොඩනගන සම්බන්ධිත උපාංග, සංවේදක සහ මෘදුකාංග නිෂ්පාදන.'),
   [('IoT', 'IoT'), ('Monitoring', 'නිරීක්ෂණය'), ('Own products', 'අපේම නිෂ්පාදන')],
   ('Visit Citadel Triad Technologies', 'Citadel Triad Technologies වෙත පිවිසෙන්න'), False, False),
  ('g.sec.re', None, 'estate', ('Planned', 'සැලසුම් කර ඇත'), '',
   ('Real Estate', 'නිශ්චල දේපළ'), ('Citadel Real Estate', 'Citadel Real Estate'),
   ('A planned company for real estate. Details will be announced on our news page when it launches.',
    'නිශ්චල දේපළ සඳහා සැලසුම් කළ සමාගමකි. එය දියත් කරන විට විස්තර අපගේ පුවත් පිටුවේ නිවේදනය කෙරේ.'),
   None, None, False, False),
  ('g.sec.next', None, 'plus', ('Future', 'අනාගතය'), '',
   ('Future sectors', 'අනාගත ක්ෂේත්‍ර'), ('New Citadel companies', 'නව Citadel සමාගම්'),
   ('The group enters new sectors one at a time, each through a dedicated company with its own team.',
    'සමූහය වරකට එක් ක්ෂේත්‍රයක් බැගින් නව ක්ෂේත්‍රවලට පිවිසෙන්නේ, තමන්ගේම කණ්ඩායමක් සහිත කැපවූ සමාගමක් හරහාය.'),
   None, None, False, True),
]

def sector_cards():
    out = []
    for (key, href, icon, status, scls, sector, company, desc, tg, link, feat, ph) in SECTOR_CARDS:
        cls = 'grp-card' + (' is-featured' if feat else '') + (' is-placeholder' if ph else '')
        tag = 'a' if href else 'div'
        h = f' href="{href}"' if href else ''
        inner = (f'<div class="grp-card-top"><span class="grp-card-mark">{ICONS[icon]}</span>'
                 + tx('span', key+'.status', *status, cls=f'grp-status {scls} font-sinhala-heading') + '</div>'
                 + '<div>' + tx('span', key+'.sector', *sector, cls='grp-card-sector font-sinhala-heading')
                 + tx('h3', key+'.name', *company, cls='grp-card-name font-sinhala-heading') + '</div>'
                 + tx('p', key+'.desc', *desc, cls='grp-card-desc font-sinhala-body')
                 + (tags(key+'.tags', tg) if tg else '')
                 + (f'<span class="grp-card-link"><span {T(key+".link", *link)}>{e(link[0])}</span>{ARROW}</span>' if link else ''))
        if not link:  # no tags or link yet: a photo fades in where the card would be empty
            cls += ' has-peek'
            inner += photo('horizon' if ph else 'homes', '(max-width: 639px) 100vw, 360px', cls='grp-card-peek', tag='div')
        out.append(f'<{tag}{h} class="{cls}">{inner}</{tag}>')
    return '<div class="grp-companies grp-companies-4">' + ''.join(out) + '</div>'

GROUP_FACTS = [
  (('Headquarters', 'මූලස්ථානය'), ('Colombo, Sri Lanka', 'කොළඹ, ශ්‍රී ලංකාව')),
  (('Sectors', 'ක්ෂේත්‍ර'), ('IT, IoT and innovation, real estate', 'IT, IoT සහ නවෝත්පාදන, නිශ්චල දේපළ')),
  (('Operating company', 'ක්‍රියාත්මක සමාගම'), ('Citadel IT Solutions', 'Citadel IT Solutions')),
  (('Customer line', 'පාරිභෝගික දුරකථනය'), ('076 244 1238', '076 244 1238')),
]

WHY = [
  (('Specialists in every field', 'සෑම ක්ෂේත්‍රයකම විශේෂඥයන්'), ('Each Citadel company works in one sector only, so you deal with a team that knows your needs in depth.', 'සෑම Citadel සමාගමක්ම එක් ක්ෂේත්‍රයක පමණක් කටයුතු කරන නිසා, ඔබේ අවශ්‍යතා ගැඹුරින් දන්නා කණ්ඩායමක් සමඟ ඔබ කටයුතු කරයි.')),
  (('One group standard', 'එක් සමූහ ප්‍රමිතියක්'), ('Every company follows the same group standards for service, quality and the care of your information.', 'සෑම සමාගමක්ම සේවාව, ගුණාත්මකභාවය සහ ඔබේ තොරතුරු රැකබලා ගැනීම සඳහා එකම සමූහ ප්‍රමිතීන් අනුගමනය කරයි.')),
  (('Local and reachable', 'දේශීය සහ ළඟා විය හැකි'), ('Our teams are based in Colombo and you can reach them directly by phone, WhatsApp or email, in English or Sinhala.', 'අපගේ කණ්ඩායම් කොළඹ පිහිටා ඇති අතර, දුරකථනය, WhatsApp හෝ ඊමේල් හරහා ඉංග්‍රීසියෙන් හෝ සිංහලෙන් ඔවුන් වෙත සෘජුවම ළඟා විය හැක.')),
  (('A long-term partner', 'දිගුකාලීන හවුල්කරුවෙක්'), ('We set up, train and support. Our relationship continues after the work is delivered.', 'අපි සකසා, පුහුණු කර, සහාය දෙමු. වැඩ භාර දීමෙන් පසුවද අපගේ සබඳතාව දිගටම පවතී.')),
]

JOURNEY = [
  (('Citadel Triad established in Colombo', 'Citadel Triad කොළඹ පිහිටුවන ලදී'), ('The parent company of the group, set up to build specialist companies in Sri Lanka.', 'ශ්‍රී ලංකාවේ විශේෂඥ සමාගම් ගොඩනැගීම සඳහා පිහිටුවන ලද සමූහයේ මව් සමාගම.')),
  (('Citadel IT Solutions begins operating', 'Citadel IT Solutions ක්‍රියාත්මක වීම ආරම්භ විය'), ('The group\'s first company, serving businesses with Citadel POS and IT services.', 'Citadel POS සහ IT සේවා සමඟ ව්‍යාපාරවලට සේවය කරන සමූහයේ පළමු සමාගම.')),
  (('Citadel Triad Technologies announced', 'Citadel Triad Technologies නිවේදනය කරන ලදී'), ('The group\'s second company, for its own products in IoT and innovation.', 'IoT සහ නවෝත්පාදන ක්ෂේත්‍රයේ සමූහයේම නිෂ්පාදන සඳහා දෙවන සමාගම.')),
  (('Citadel Real Estate in planning', 'Citadel Real Estate සැලසුම් කෙරෙමින්'), ('The group\'s planned company for real estate.', 'නිශ්චල දේපළ සඳහා සමූහයේ සැලසුම් කළ සමාගම.')),
]

GROUP_CTA = lambda: cta('g.cta', ('Talk to Citadel Triad', 'Citadel Triad සමඟ කතා කරන්න'),
    ('Tell us what you need and we will connect you with the right Citadel company.',
     'ඔබට අවශ්‍ය දේ අපට කියන්න. අපි ඔබව නිවැරදි Citadel සමාගම සමඟ සම්බන්ධ කරන්නෙමු.'),
    'contact.html', ('Contact us', 'අප අමතන්න'), pic='colombo-cta')

# ------------------------------------------------------------------ news and blog articles
# body blocks: ('p', en, si) | ('h2', en, si) | ('ul', [(en, si), ...])
NEWS = [
  dict(slug='news-citadel-triad-technologies.html', date=('1 December 2026', '2026 දෙසැම්බර් 1'), icon='tech',
       title=('Citadel Triad announces Citadel Triad Technologies, its company for IoT and innovation',
              'Citadel Triad, IoT සහ නවෝත්පාදන සඳහා වූ Citadel Triad Technologies සමාගම නිවේදනය කරයි'),
       summary=('The group\'s second company will design and build its own connected devices and software products.',
                'සමූහයේ දෙවන සමාගම තමන්ගේම සම්බන්ධිත උපාංග සහ මෘදුකාංග නිෂ්පාදන නිර්මාණය කර ගොඩනගනු ඇත.'),
       body=[
         ('p', 'Colombo, 1 December 2026. Citadel Triad today announced Citadel Triad Technologies, a new company in the group dedicated to IoT and innovation.',
               'කොළඹ, 2026 දෙසැම්බර් 1. IoT සහ නවෝත්පාදන සඳහා කැපවූ, සමූහයේ නව සමාගමක් වන Citadel Triad Technologies අද Citadel Triad විසින් නිවේදනය කරන ලදී.'),
         ('p', 'Where Citadel IT Solutions provides technology services to businesses, Citadel Triad Technologies will develop products that the group owns: connected devices, sensors and the software that runs them.',
               'Citadel IT Solutions ව්‍යාපාරවලට තාක්ෂණ සේවා සපයන අතර, Citadel Triad Technologies සමූහය සතු නිෂ්පාදන සංවර්ධනය කරනු ඇත: සම්බන්ධිත උපාංග, සංවේදක සහ ඒවා ක්‍රියාත්මක කරන මෘදුකාංග.'),
         ('h2', 'What the company will focus on', 'සමාගම අවධානය යොමු කරන දේ'),
         ('ul', [('Monitoring products that track conditions such as temperature, power and equipment status', 'උෂ්ණත්වය, විදුලිය සහ උපකරණ තත්ත්වය වැනි තත්ත්වයන් නිරීක්ෂණය කරන නිෂ්පාදන'),
                 ('Dashboards and alerts that let owners see what is happening from their phone', 'අයිතිකරුවන්ට තම දුරකථනයෙන් සිදුවන දේ බැලීමට ඉඩ දෙන උපකරණ පුවරු සහ ඇඟවීම්'),
                 ('Pilot projects with businesses before any product is released', 'ඕනෑම නිෂ්පාදනයක් නිකුත් කිරීමට පෙර ව්‍යාපාර සමඟ පරීක්ෂණ ව්‍යාපෘති')]),
         ('p', 'The company has its own website at technologies.citadeltriad.com. Businesses interested in taking part in a pilot can apply there.',
               'සමාගමට technologies.citadeltriad.com හි තමන්ගේම වෙබ් අඩවියක් ඇත. පරීක්ෂණ ව්‍යාපෘතියකට සහභාගී වීමට කැමති ව්‍යාපාරවලට එහිදී අයදුම් කළ හැක.'),
       ]),
  dict(slug='news-group-website.html', date=('1 December 2026', '2026 දෙසැම්බර් 1'), icon='it',
       title=('Citadel Triad launches its new group website', 'Citadel Triad සිය නව සමූහ වෙබ් අඩවිය දියත් කරයි'),
       summary=('The new citadeltriad.com brings together the group\'s sectors, news, insights and investor information.',
                'නව citadeltriad.com සමූහයේ ක්ෂේත්‍ර, පුවත්, ලිපි සහ ආයෝජක තොරතුරු එක තැනකට ගෙන එයි.'),
       body=[
         ('p', 'Colombo, 1 December 2026. Citadel Triad has launched its new group website at citadeltriad.com.',
               'කොළඹ, 2026 දෙසැම්බර් 1. Citadel Triad සිය නව සමූහ වෙබ් අඩවිය citadeltriad.com හි දියත් කර ඇත.'),
         ('p', 'The website is the starting point for customers, partners and investors who want to know the group and find the right Citadel company.',
               'සමූහය දැන ගැනීමට සහ නිවැරදි Citadel සමාගම සොයා ගැනීමට කැමති ගනුදෙනුකරුවන්, හවුල්කරුවන් සහ ආයෝජකයන් සඳහා ආරම්භක ස්ථානය මෙම වෙබ් අඩවියයි.'),
         ('h2', 'What you will find', 'ඔබට සොයා ගත හැකි දේ'),
         ('ul', [('Sectors: the group\'s companies and what each one offers', 'ක්ෂේත්‍ර: සමූහයේ සමාගම් සහ එක් එක් සමාගම ලබා දෙන දේ'),
                 ('News: announcements from across the group', 'පුවත්: සමූහය පුරා නිවේදන'),
                 ('Blog: practical articles for business owners', 'බ්ලොග්: ව්‍යාපාර හිමියන් සඳහා ප්‍රායෝගික ලිපි'),
                 ('Investors: how the group is organised and how to reach us', 'ආයෝජකයන්: සමූහය සංවිධානය වී ඇති ආකාරය සහ අප හා සම්බන්ධ වන ආකාරය')]),
         ('p', 'The website is available in English and Sinhala.', 'වෙබ් අඩවිය ඉංග්‍රීසි සහ සිංහල භාෂාවලින් ලබා ගත හැක.'),
       ]),
  dict(slug='news-citadel-it-solutions-website.html', date=('November 2026', '2026 නොවැම්බර්'), icon='pos',
       title=('Citadel IT Solutions opens its own website at it.citadeltriad.com', 'Citadel IT Solutions සිය වෙබ් අඩවිය it.citadeltriad.com හි විවෘත කරයි'),
       summary=('Customers can now find Citadel POS and the company\'s IT services in one place.',
                'ගනුදෙනුකරුවන්ට දැන් Citadel POS සහ සමාගමේ IT සේවා එක තැනකින් සොයා ගත හැක.'),
       body=[
         ('p', 'Citadel IT Solutions, the information technology company of the Citadel Triad Group, now has its own website at it.citadeltriad.com.',
               'Citadel Triad සමූහයේ තොරතුරු තාක්ෂණ සමාගම වන Citadel IT Solutions හට දැන් it.citadeltriad.com හි තමන්ගේම වෙබ් අඩවියක් ඇත.'),
         ('p', 'The website presents the company\'s services to businesses:', 'වෙබ් අඩවිය ව්‍යාපාර සඳහා සමාගමේ සේවා ඉදිරිපත් කරයි:'),
         ('ul', [('Citadel POS, a point of sale system for retail, supermarkets, restaurants and pharmacies', 'සිල්ලර, සුපිරි වෙළඳසැල්, අවන්හල් සහ ෆාමසි සඳහා විකුණුම් පද්ධතියක් වන Citadel POS'),
                 ('Digital marketing', 'ඩිජිටල් අලෙවිකරණය'), ('Business automation', 'ව්‍යාපාර ස්වයංක්‍රීයකරණය'),
                 ('IT infrastructure management', 'IT යටිතල පහසුකම් කළමනාකරණය')]),
         ('p', 'Businesses can request a demonstration of Citadel POS or a proposal directly from the website.',
               'ව්‍යාපාරවලට වෙබ් අඩවියෙන් සෘජුවම Citadel POS ප්‍රදර්ශනයක් හෝ යෝජනාවක් ඉල්ලා සිටිය හැක.'),
       ]),
]

BLOG = [
  dict(slug='blog-choosing-a-pos-system.html', date=('1 December 2026', '2026 දෙසැම්බර් 1'), icon='pos',
       by=('Citadel IT Solutions', 'Citadel IT Solutions'), tag=('Retail and POS', 'සිල්ලර සහ POS'),
       title=('How to choose a POS system for your business: a practical checklist', 'ඔබේ ව්‍යාපාරයට POS පද්ධතියක් තෝරා ගන්නේ කෙසේද: ප්‍රායෝගික පරීක්ෂා ලැයිස්තුවක්'),
       summary=('Seven questions to ask before you buy a point of sale system for a shop, supermarket, restaurant or pharmacy.',
                'සාප්පුවක්, සුපිරි වෙළඳසැලක්, අවන්හලක් හෝ ෆාමසියක් සඳහා විකුණුම් පද්ධතියක් මිලදී ගැනීමට පෙර ඇසිය යුතු ප්‍රශ්න හතක්.'),
       body=[
         ('p', 'A point of sale system does more than print bills. It holds your stock, your prices and your sales history. Choosing well saves time every day; choosing badly is expensive to undo. Use these questions when you compare systems.',
               'විකුණුම් පද්ධතියක් බිල්පත් මුද්‍රණය කිරීමට වඩා වැඩි දෙයක් කරයි. එය ඔබේ තොග, මිල ගණන් සහ විකුණුම් ඉතිහාසය රඳවා තබා ගනී. හොඳින් තෝරා ගැනීම සෑම දිනකම කාලය ඉතිරි කරයි; වැරදි තේරීමක් වෙනස් කිරීම මිල අධිකයි. පද්ධති සසඳන විට මෙම ප්‍රශ්න භාවිතා කරන්න.'),
         ('h2', 'Seven questions to ask', 'ඇසිය යුතු ප්‍රශ්න හත'),
         ('ul', [('Does it fit your industry? A pharmacy needs batch and expiry tracking; a restaurant needs tables and kitchen orders.', 'එය ඔබේ කර්මාන්තයට ගැළපේද? ෆාමසියකට කාණ්ඩ සහ කල් ඉකුත්වීම නිරීක්ෂණය අවශ්‍යයි; අවන්හලකට මේස සහ මුළුතැන්ගෙයි ඇණවුම් අවශ්‍යයි.'),
                 ('Does it keep working when the internet goes down?', 'අන්තර්ජාලය නැති වූ විටත් එය දිගටම ක්‍රියා කරයිද?'),
                 ('Can it print Sinhala and English bills, and work with your barcode scanner, printer and weighing scale?', 'එයට සිංහල සහ ඉංග්‍රීසි බිල්පත් මුද්‍රණය කළ හැකිද, ඔබේ බාර්කෝඩ් ස්කෑනරය, මුද්‍රණ යන්ත්‍රය සහ කිරුම් තරාදිය සමඟ ක්‍රියා කළ හැකිද?'),
                 ('Who sets it up and trains your staff?', 'එය සකසා ඔබේ කාර්ය මණ්ඩලය පුහුණු කරන්නේ කවුද?'),
                 ('How are your data backed up, and can you get your data out if you change systems?', 'ඔබේ දත්ත උපස්ථ කරන්නේ කෙසේද, පද්ධති වෙනස් කළහොත් ඔබේ දත්ත ලබා ගත හැකිද?'),
                 ('What support do you get, at what hours, and in which language?', 'ඔබට ලැබෙන සහාය කුමක්ද, කුමන වේලාවලදී, කුමන භාෂාවෙන්ද?'),
                 ('What is the full cost over three years, including hardware, licences and support?', 'දෘඩාංග, බලපත්‍ර සහ සහාය ඇතුළුව වසර තුනක සම්පූර්ණ පිරිවැය කුමක්ද?')]),
         ('h2', 'Before you decide', 'තීරණය කිරීමට පෙර'),
         ('p', 'Ask for a demonstration with your own items and prices. Ten minutes of real billing tells you more than any brochure.',
               'ඔබේම භාණ්ඩ සහ මිල ගණන් සමඟ ප්‍රදර්ශනයක් ඉල්ලන්න. සැබෑ බිල්පත් කිරීමේ විනාඩි දහයක් ඕනෑම පත්‍රිකාවකට වඩා ඔබට කියා දෙයි.'),
       ]),
  dict(slug='blog-iot-for-business.html', date=('1 December 2026', '2026 දෙසැම්බර් 1'), icon='tech',
       by=('Citadel Triad Technologies', 'Citadel Triad Technologies'), tag=('IoT', 'IoT'),
       title=('Where IoT helps a business: four practical uses', 'IoT ව්‍යාපාරයකට උදව් වන තැන්: ප්‍රායෝගික භාවිත හතරක්'),
       summary=('IoT means connecting everyday equipment so it can report on itself. Here is where that pays off first.',
                'IoT යනු දෛනික උපකරණ තමන් ගැනම වාර්තා කළ හැකි වන සේ සම්බන්ධ කිරීමයි. එහි ප්‍රතිලාභ මුලින්ම ලැබෙන තැන් මෙන්න.'),
       body=[
         ('p', 'The Internet of Things (IoT) connects equipment such as fridges, meters and machines to the internet, so they can report what is happening without someone checking by hand. For most businesses the value is simple: you find out about a problem before it becomes a loss.',
               'Internet of Things (IoT) ශීතකරණ, මීටර සහ යන්ත්‍ර වැනි උපකරණ අන්තර්ජාලයට සම්බන්ධ කරන නිසා, කෙනෙකු අතින් පරීක්ෂා නොකර සිදුවන දේ ඒවාට වාර්තා කළ හැක. බොහෝ ව්‍යාපාර සඳහා වටිනාකම සරලයි: ගැටලුවක් පාඩුවක් වීමට පෙර ඔබ ඒ ගැන දැන ගනී.'),
         ('h2', 'Four uses that pay off first', 'මුලින්ම ප්‍රතිලාභ දෙන භාවිත හතර'),
         ('ul', [('Cold storage: an alert when a fridge or freezer warms up, before stock spoils.', 'ශීත ගබඩා: තොග නරක් වීමට පෙර, ශීතකරණයක් හෝ අධිශීතකරණයක් උණුසුම් වූ විට ඇඟවීමක්.'),
                 ('Power: seeing which equipment uses the most electricity, and when.', 'විදුලිය: වැඩිම විදුලිය භාවිතා කරන්නේ කුමන උපකරණද, කවදාද යන්න දැකීම.'),
                 ('Equipment health: knowing a pump or generator is failing before it stops.', 'උපකරණ සෞඛ්‍යය: පොම්පයක් හෝ ජනකයක් නතර වීමට පෙර එය අක්‍රිය වෙමින් පවතින බව දැන ගැනීම.'),
                 ('Security: door, motion and water-leak sensors that notify your phone.', 'ආරක්ෂාව: ඔබේ දුරකථනයට දැනුම් දෙන දොර, චලන සහ ජල කාන්දු සංවේදක.')]),
         ('h2', 'Start small', 'කුඩාවෙන් ආරම්භ කරන්න'),
         ('p', 'Pick one problem that costs you money today, measure it with a few sensors for a month, and decide from the results. That is how Citadel Triad Technologies runs its pilots.',
               'අද ඔබට මුදල් වැය කරන එක් ගැටලුවක් තෝරා, මාසයක් සංවේදක කිහිපයකින් එය මැන, ප්‍රතිඵල අනුව තීරණය කරන්න. Citadel Triad Technologies සිය පරීක්ෂණ ව්‍යාපෘති පවත්වන්නේ එලෙසයි.'),
       ]),
  dict(slug='blog-it-basics-for-small-business.html', date=('1 December 2026', '2026 දෙසැම්බර් 1'), icon='it',
       by=('Citadel IT Solutions', 'Citadel IT Solutions'), tag=('IT management', 'IT කළමනාකරණය'),
       title=('Five IT basics every small business should have in place', 'සෑම කුඩා ව්‍යාපාරයකම තිබිය යුතු IT මූලික කරුණු පහ'),
       summary=('Simple steps that protect your data, your money and your time.', 'ඔබේ දත්ත, මුදල් සහ කාලය ආරක්ෂා කරන සරල පියවර.'),
       body=[
         ('p', 'Most IT problems in small businesses are preventable. These five basics cost little and avoid the most common losses.',
               'කුඩා ව්‍යාපාරවල බොහෝ IT ගැටලු වළක්වා ගත හැක. මෙම මූලික කරුණු පහ අඩු වියදමක් වන අතර බහුලව සිදුවන පාඩු වළක්වයි.'),
         ('ul', [('Back up automatically, and keep one copy away from the office. Test that you can restore it.', 'ස්වයංක්‍රීයව උපස්ථ කර, එක් පිටපතක් කාර්යාලයෙන් ඈත තබා ගන්න. එය ප්‍රතිසාධනය කළ හැකිදැයි පරීක්ෂා කරන්න.'),
                 ('Use a different strong password for each account, and turn on two-step sign-in for email and banking.', 'එක් එක් ගිණුමට වෙනස් ශක්තිමත් මුරපදයක් භාවිතා කර, ඊමේල් සහ බැංකු සඳහා පියවර දෙකේ පිවිසුම සක්‍රිය කරන්න.'),
                 ('Keep computers and phones updated. Most attacks use problems that already have a fix.', 'පරිගණක සහ දුරකථන යාවත්කාලීනව තබා ගන්න. බොහෝ ප්‍රහාර දැනටමත් විසඳුමක් ඇති ගැටලු භාවිතා කරයි.'),
                 ('Give each staff member their own login, and remove access the day someone leaves.', 'සෑම සේවකයෙකුටම තමන්ගේම පිවිසුමක් ලබා දී, කෙනෙකු ඉවත් වන දිනයේම ප්‍රවේශය ඉවත් කරන්න.'),
                 ('Keep a simple list of your devices, accounts and who to call when something breaks.', 'ඔබේ උපාංග, ගිණුම් සහ යමක් කැඩුණු විට අමතන්නේ කාටද යන්න පිළිබඳ සරල ලැයිස්තුවක් තබා ගන්න.')]),
         ('p', 'If you would rather not manage this yourself, Citadel IT Solutions can look after it for you as part of IT infrastructure management.',
               'මෙය ඔබම කළමනාකරණය කිරීමට අකමැති නම්, IT යටිතල පහසුකම් කළමනාකරණයේ කොටසක් ලෙස Citadel IT Solutions හට එය ඔබ වෙනුවෙන් රැකබලා ගත හැක.'),
       ]),
]

POST_PHOTOS = {'g.blog': ('post-pos', 'post-iot', 'post-it'), 'g.news': ('post-tech', 'post-website', 'post-itsite')}

def post_cards(items, ns, kind, photos=True, level='h3', skip=None):
    out = []
    for i, it in enumerate(items):
        if i == skip: continue
        meta = (tx('span', f'{ns}.{i}.date', *it['date'], cls='post-date font-sinhala-body')
                + (tx('span', f'{ns}.{i}.tag', *it['tag'], cls='post-tag font-sinhala-heading') if it.get('tag') else ''))
        out.append(f'<a href="{it["slug"]}" class="grp-card post-card">'
                   + (photo(POST_PHOTOS[ns][i], '(max-width: 640px) 100vw, 440px', cls='post-thumb', tag='div') if photos else '')
                   + f'<div class="post-meta">{meta}</div>'
                   + tx(level, f'{ns}.{i}.title', *it['title'], cls='grp-card-name font-sinhala-heading')
                   + tx('p', f'{ns}.{i}.summary', *it['summary'], cls='grp-card-desc font-sinhala-body')
                   + f'<span class="grp-card-link"><span {T(f"{ns}.read", "Read more", "තව කියවන්න")}>Read more</span>{ARROW}</span></a>')
    return '<div class="grp-companies post-grid">' + ''.join(out) + '</div>'

def article_page(it, ns, i, kind):
    k = f'{ns}.{i}'
    label = ('NEWS', 'පුවත්') if kind == 'news' else ('BLOG', 'බ්ලොග්')
    back = ('news.html', ('All news', 'සියලු පුවත්')) if kind == 'news' else ('blog.html', ('All articles', 'සියලු ලිපි'))
    body = []
    for j, b in enumerate(it['body']):
        if b[0] == 'ul':
            body.append('<ul>' + ''.join(tx('li', f'{k}.b{j}.{m}', *li) for m, li in enumerate(b[1])) + '</ul>')
        else:
            body.append(tx(b[0], f'{k}.b{j}', b[1], b[2], cls='font-sinhala-heading' if b[0] == 'h2' else 'font-sinhala-body'))
    by = (' · ' + f'<span {T(k+".by", *it["by"])}>{e(it["by"][0])}</span>') if it.get('by') else ''
    main = (f'<article class="grp-section post-article" data-reveal="up">'
            + f'<a class="post-back font-sinhala-heading" href="{back[0]}"><span {T(f"{ns}.back", *back[1])}>{e(back[1][0])}</span></a>'
            + tx('span', f'{ns}.kicker', *label, cls='grp-kicker font-sinhala-heading')
            + tx('h1', k+'.title', *it['title'], cls='grp-title font-sinhala-heading', extra='id="pageHeading"')
            + f'<p class="post-byline font-sinhala-body"><span {T(k+".date", *it["date"])}>{e(it["date"][0])}</span>{by}</p>'
            + tx('p', k+'.summary', *it['summary'], cls='grp-lead font-sinhala-body')
            + photo(POST_PHOTOS[ns][i], '(max-width: 800px) 100vw, 760px', cls='post-photo')
            + '<div class="post-body">' + ''.join(body) + '</div></article>'
            + section(head_block(f'{ns}.more', label, ('Keep reading', 'තවත් කියවන්න'), None,
                                 row_btn=btn(back[0], f'{ns}.back', *back[1], kind='outline'))
                      + post_cards(NEWS if kind == 'news' else BLOG, ns, kind, skip=i), cls='grp-section post-more')
            + GROUP_CTA())
    ld = {"@context": "https://schema.org", "@type": "NewsArticle" if kind == 'news' else "BlogPosting", "headline": it['title'][0],
          "publisher": {"@type": "Organization", "name": "Citadel Triad", "url": GROUP + "/"}, "description": it['summary'][0]}
    page(it['slug'], 'group', it['slug'][:-5], (it['title'][0] + ' | Citadel Triad', it['title'][1] + ' | Citadel Triad'), it['summary'][0], main, ld=ld)

def org_diagram():
    return ('<div class="grp-org"><div class="grp-parent"><div class="grp-parent-logo"><img src="assets/images/logo-citadel-white.png" alt="" width="40" height="40" loading="lazy" decoding="async"></div><div>'
            + tx('div', 'g.org.parent.label', 'Parent company', 'මව් සමාගම', cls='grp-parent-label font-sinhala-heading')
            + tx('div', 'g.org.parent.name', 'Citadel Triad', 'Citadel Triad', cls='grp-parent-name')
            + tx('p', 'g.org.parent.desc', 'Owns the group\'s companies, sets group strategy and standards, and supports each company as it grows.', 'සමූහයේ සමාගම්වල හිමිකරු වන අතර, සමූහ උපාය මාර්ග සහ ප්‍රමිතීන් තීරණය කර, සෑම සමාගමකටම වර්ධනය වීමට සහාය දෙයි.', cls='grp-parent-desc font-sinhala-body')
            + '</div></div><div class="grp-connector" aria-hidden="true"></div>' + sector_cards() + '</div>')

def build_group():
    # ---------------- home
    main = (home_hero('g.home.hero', ('CITADEL TRIAD · GROUP OF COMPANIES · SRI LANKA', 'CITADEL TRIAD · සමාගම් සමූහය · ශ්‍රී ලංකාව'),
              ('Specialist companies. One trusted group.', 'විශේෂඥ සමාගම්. විශ්වාසනීය එක් සමූහයක්.'),
              ('Citadel Triad is a Sri Lankan group of companies headquartered in Colombo. Through dedicated companies in information technology, IoT and innovation, and real estate, we give every customer a specialist team and the accountability of one group.',
               'Citadel Triad යනු කොළඹ මූලස්ථානය පිහිටි ශ්‍රී ලාංකේය සමාගම් සමූහයකි. තොරතුරු තාක්ෂණය, IoT සහ නවෝත්පාදන, සහ නිශ්චල දේපළ යන ක්ෂේත්‍රවල කැපවූ සමාගම් හරහා, අපි සෑම ගනුදෙනුකරුවෙකුටම විශේෂඥ කණ්ඩායමක් සහ එක් සමූහයක වගකීම ලබා දෙමු.'),
              btn('sectors.html', 'g.home.hero.cta1', 'Explore our sectors', 'අපගේ ක්ෂේත්‍ර ගවේෂණය කරන්න') + btn('contact.html', 'g.home.hero.cta2', 'Contact us', 'අප අමතන්න', kind='ghost'))
        + f'<section class="grp-section grp-facts-band" aria-label="Citadel Triad at a glance">{facts("g.facts", GROUP_FACTS)}</section>'
        + section(head_block('g.home.sec', ('OUR SECTORS', 'අපගේ ක්ෂේත්‍ර'), ('Where Citadel Triad works', 'Citadel Triad කටයුතු කරන ක්ෂේත්‍ර'),
              ('Each sector is served by a dedicated Citadel company with its own team and website.',
               'සෑම ක්ෂේත්‍රයකටම තමන්ගේම කණ්ඩායමක් සහ වෙබ් අඩවියක් සහිත කැපවූ Citadel සමාගමක් සේවය කරයි.'),
              row_btn=btn('sectors.html', 'g.home.sec.all', 'All sectors', 'සියලු ක්ෂේත්‍ර', kind='outline')) + sector_cards(), cls='home-section')
        + section(head_photo(head_block('g.home.why', ('WHY CITADEL', 'ඇයි Citadel'), ('What you can expect from every Citadel company', 'සෑම Citadel සමාගමකින්ම ඔබට බලාපොරොත්තු විය හැකි දේ'), None), 'colombo-dusk', ('g.photo.dusk', 'Colombo at dusk', 'සැඳෑ කාලයේ කොළඹ'))
              + features('g.why', WHY), cls='home-section')
        + section(head_block('g.home.news', ('NEWS', 'පුවත්'), ('Latest from the group', 'සමූහයෙන් නවතම පුවත්'), None,
              row_btn=btn('news.html', 'g.home.news.all', 'All news', 'සියලු පුවත්', kind='outline')) + post_cards(NEWS, 'g.news', 'news', photos=False), cls='home-section')
        + section(head_block('g.home.blog', ('BLOG', 'බ්ලොග්'), ('Practical advice for business owners', 'ව්‍යාපාර හිමියන් සඳහා ප්‍රායෝගික උපදෙස්'), None,
              row_btn=btn('blog.html', 'g.home.blog.all', 'All articles', 'සියලු ලිපි', kind='outline')) + post_cards(BLOG, 'g.blog', 'blog'), cls='home-section')
        + note('g.home.inv', ('Investors and partners', 'ආයෝජකයන් සහ හවුල්කරුවන්'),
               ('Learn how the group is organised and how to discuss an investment or partnership with Citadel Triad.',
                'සමූහය සංවිධානය වී ඇති ආකාරය සහ Citadel Triad සමඟ ආයෝජනයක් හෝ හවුල්කාරිත්වයක් ගැන සාකච්ඡා කරන ආකාරය දැන ගන්න.'),
               'investors.html', ('Investor relations', 'ආයෝජක සබඳතා'))
        + GROUP_CTA())
    page('index.html', 'group', 'home', ('Citadel Triad | Group of Companies, Sri Lanka', 'Citadel Triad | සමාගම් සමූහය, ශ්‍රී ලංකාව'),
         'Citadel Triad is a Sri Lankan group of companies headquartered in Colombo, with dedicated companies in information technology, IoT and innovation, and real estate.',
         main, main_cls='home-page', ld=ORG)

    # ---------------- sectors
    main = (hero('g.sec.hero', ('OUR SECTORS', 'අපගේ ක්ෂේත්‍ර'), ('One group, dedicated companies for each sector', 'එක් සමූහයක්, එක් එක් ක්ෂේත්‍රයට කැපවූ සමාගම්'),
                 ('Citadel Triad serves customers through a separate company in each sector. Each has its own specialists, its own website and the backing of the group.',
                  'Citadel Triad එක් එක් ක්ෂේත්‍රයේ වෙනම සමාගමක් හරහා ගනුදෙනුකරුවන්ට සේවය කරයි. සෑම එකකටම තමන්ගේම විශේෂඥයන්, තමන්ගේම වෙබ් අඩවිය සහ සමූහයේ සහාය ඇත.'),
                 btn(IT + '/', 'g.sec.hero.cta1', 'Citadel IT Solutions', 'Citadel IT Solutions') + btn(TECH + '/', 'g.sec.hero.cta2', 'Citadel Triad Technologies', 'Citadel Triad Technologies', kind='ghost'))
        + section(head_block('g.sec.list', ('SECTORS AND COMPANIES', 'ක්ෂේත්‍ර සහ සමාගම්'), ('Our sectors', 'අපගේ ක්ෂේත්‍ර'), None) + sector_cards())
        + section(head_photo(head_block('g.home.why', ('WHY CITADEL', 'ඇයි Citadel'), ('What you can expect from every Citadel company', 'සෑම Citadel සමාගමකින්ම ඔබට බලාපොරොත්තු විය හැකි දේ'), None), 'colombo-night', ('g.photo.night', 'Colombo at night', 'රාත්‍රී කාලයේ කොළඹ'))
              + features('g.why', WHY))
        + GROUP_CTA())
    page('sectors.html', 'group', 'sectors', ('Our Sectors | Citadel Triad', 'අපගේ ක්ෂේත්‍ර | Citadel Triad'),
         'The sectors of the Citadel Triad Group: information technology through Citadel IT Solutions, IoT and innovation through Citadel Triad Technologies, and real estate through Citadel Real Estate (planned).', main, ld=ORG)

    # ---------------- about
    main = (hero('g.about.hero', ('ABOUT US', 'අප ගැන'), ('About Citadel Triad', 'Citadel Triad ගැන'),
                 ('A Sri Lankan group of companies headquartered in Colombo, building specialist businesses that customers can rely on.',
                  'ගනුදෙනුකරුවන්ට විශ්වාසය තැබිය හැකි විශේෂඥ ව්‍යාපාර ගොඩනගන, කොළඹ මූලස්ථානය පිහිටි ශ්‍රී ලාංකේය සමාගම් සමූහයකි.'))
        + section('<div class="grp-intro">' + head_block('g.about.who', ('WHO WE ARE', 'අපි කවුද'), ('A group built on specialist companies', 'විශේෂඥ සමාගම් මත ගොඩනැගූ සමූහයක්'),
              ('Citadel Triad is the parent company of the group. Rather than offering everything under one name, it builds a separate company for each sector, led by people who know that field, and gives each the standards and support of the group.',
               'Citadel Triad යනු සමූහයේ මව් සමාගමයි. සියල්ල එක නමක් යටතේ ලබා දෙනවා වෙනුවට, එය එක් එක් ක්ෂේත්‍රය සඳහා එම ක්ෂේත්‍රය දන්නා අය විසින් මෙහෙයවන වෙනම සමාගමක් ගොඩනගා, සෑම එකකටම සමූහයේ ප්‍රමිතීන් සහ සහාය ලබා දෙයි.'))
              + facts('g.facts', GROUP_FACTS, cls='grp-facts grp-facts-panel') + '</div>')
        + section(head_photo(head_block('g.about.vm', ('VISION AND MISSION', 'දැක්ම සහ මෙහෙවර'), ('What we are working towards', 'අප වැඩ කරන්නේ කුමක් සඳහාද'), None), 'sigiriya', ('g.photo.sigiriya', 'Sigiriya, the island\'s rock fortress', 'සීගිරිය, දිවයිනේ පර්වත බලකොටුව'))
              + features('g.about.vmi', [
                  (('Our vision', 'අපගේ දැක්ම'), ('To be a trusted Sri Lankan group whose companies lead in every sector they serve.', 'තමන් සේවය කරන සෑම ක්ෂේත්‍රයකම සමාගම් ඉදිරියෙන් සිටින, විශ්වාසනීය ශ්‍රී ලාංකේය සමූහයක් වීම.')),
                  (('Our mission', 'අපගේ මෙහෙවර'), ('To build specialist companies that solve real problems for customers, deliver what they promise and support customers for the long term.', 'ගනුදෙනුකරුවන්ගේ සැබෑ ගැටලු විසඳන, පොරොන්දු වූ දේ ලබා දෙන සහ දිගු කාලීනව ගනුදෙනුකරුවන්ට සහාය දෙන විශේෂඥ සමාගම් ගොඩනැගීම.')),
              ]))
        + section(head_block('g.about.val', ('OUR VALUES', 'අපගේ වටිනාකම්'), ('The values every Citadel company shares', 'සෑම Citadel සමාගමක්ම බෙදාගන්නා වටිනාකම්'), None)
              + features('g.about.vals', [
                  (('Integrity', 'අවංකභාවය'), ('Clear prices, honest advice and written agreements.', 'පැහැදිලි මිල ගණන්, අවංක උපදෙස් සහ ලිඛිත ගිවිසුම්.')),
                  (('Customer focus', 'ගනුදෙනුකරු කෙරෙහි අවධානය'), ('We start from how the customer works, not from what we sell.', 'අපි ආරම්භ කරන්නේ අප විකුණන දෙයින් නොව, ගනුදෙනුකරු වැඩ කරන ආකාරයෙනි.')),
                  (('Quality', 'ගුණාත්මකභාවය'), ('Work is tested before it is handed over, and we stand behind it afterwards.', 'වැඩ භාර දීමට පෙර පරීක්ෂා කරන අතර, පසුවද අපි ඒ වෙනුවෙන් පෙනී සිටිමු.')),
                  (('Responsibility', 'වගකීම'), ('We protect customer information and take ownership when something goes wrong.', 'අපි ගනුදෙනුකරුවන්ගේ තොරතුරු ආරක්ෂා කරන අතර යමක් වැරදුණු විට වගකීම භාර ගනිමු.')),
              ]))
        + section(head_block('g.about.org', ('GROUP STRUCTURE', 'සමූහ ව්‍යුහය'), ('How the group is organised', 'සමූහය සංවිධානය වී ඇති ආකාරය'), None) + org_diagram())
        + section(head_block('g.about.jr', ('OUR JOURNEY', 'අපගේ ගමන'), ('How the group is growing', 'සමූහය වර්ධනය වන ආකාරය'), None) + steps('g.about.journey', JOURNEY))
        + GROUP_CTA())
    page('about.html', 'group', 'about', ('About Us | Citadel Triad', 'අප ගැන | Citadel Triad'),
         'About Citadel Triad, a Sri Lankan group of companies headquartered in Colombo: our vision, mission, values and group structure.', main, ld=ORG)

    # ---------------- investors
    main = (hero('g.inv.hero', ('INVESTOR RELATIONS', 'ආයෝජක සබඳතා'), ('Investors and partners', 'ආයෝජකයන් සහ හවුල්කරුවන්'),
                 ('Information for investors and strategic partners interested in the Citadel Triad Group.',
                  'Citadel Triad සමූහය ගැන උනන්දුවක් දක්වන ආයෝජකයන් සහ උපායමාර්ගික හවුල්කරුවන් සඳහා තොරතුරු.'),
                 btn('contact.html?topic=investor', 'g.inv.hero.cta1', 'Contact investor relations', 'ආයෝජක සබඳතා අමතන්න'))
        + section('<div class="grp-intro">' + head_block('g.inv.ov', ('OVERVIEW', 'දළ විශ්ලේෂණය'), ('The group at a glance', 'සමූහය එක බැල්මකින්'),
              ('Citadel Triad builds and owns specialist companies in Sri Lanka. Citadel IT Solutions is operating, Citadel Triad Technologies is launching and Citadel Real Estate is planned.',
               'Citadel Triad ශ්‍රී ලංකාවේ විශේෂඥ සමාගම් ගොඩනගා ඒවායේ හිමිකාරිත්වය දරයි. Citadel IT Solutions ක්‍රියාත්මක වන අතර, Citadel Triad Technologies දියත් කෙරෙමින් පවතින අතර, Citadel Real Estate සැලසුම් කර ඇත.'))
              + facts('g.inv.facts', [
                  (('Headquarters', 'මූලස්ථානය'), ('Colombo, Sri Lanka', 'කොළඹ, ශ්‍රී ලංකාව')),
                  (('Companies', 'සමාගම්'), ('1 operating, 1 launching, 1 planned', '1 ක්‍රියාත්මකයි, 1 දියත් කෙරෙමින්, 1 සැලසුම් කර ඇත')),
                  (('Investor contact', 'ආයෝජක සම්බන්ධතා'), ('hello@citadeltriad.com', 'hello@citadeltriad.com')),
                  (('Reports', 'වාර්තා'), ('Published here when available', 'ලබා ගත හැකි වූ විට මෙහි ප්‍රකාශයට පත් කෙරේ'))], cls='grp-facts grp-facts-panel') + '</div>')
        + section(head_photo(head_block('g.inv.app', ('OUR APPROACH', 'අපගේ ප්‍රවේශය'), ('How the group grows', 'සමූහය වර්ධනය වන ආකාරය'), None), 'colombo-night', ('g.photo.night', 'Colombo at night', 'රාත්‍රී කාලයේ කොළඹ'))
              + features('g.inv.apps', [
                  (('Focused companies', 'අවධානය යොමු කළ සමාගම්'), ('Each company serves one sector, with its own management, team and customers.', 'සෑම සමාගමක්ම තමන්ගේම කළමනාකාරිත්වය, කණ්ඩායම සහ ගනුදෙනුකරුවන් සමඟ එක් ක්ෂේත්‍රයකට සේවය කරයි.')),
                  (('One sector at a time', 'වරකට එක් ක්ෂේත්‍රයක්'), ('A new company is started only when the previous one is established.', 'නව සමාගමක් ආරම්භ කරන්නේ පෙර සමාගම ස්ථාපිත වූ පසුව පමණි.')),
                  (('Group governance', 'සමූහ පාලනය'), ('The parent company sets strategy, standards and financial controls for every company.', 'මව් සමාගම සෑම සමාගමක් සඳහාම උපාය මාර්ග, ප්‍රමිතීන් සහ මූල්‍ය පාලනයන් සකසයි.')),
                  (('Long-term ownership', 'දිගුකාලීන හිමිකාරිත්වය'), ('The group builds companies to own and grow, not to sell quickly.', 'සමූහය සමාගම් ගොඩනගන්නේ ඉක්මනින් විකිණීමට නොව, හිමිකර ගෙන වර්ධනය කිරීමටයි.')),
              ]))
        + section(head_block('g.inv.opp', ('OPPORTUNITIES', 'අවස්ථා'), ('Ways to work with the group', 'සමූහය සමඟ කටයුතු කළ හැකි ආකාර'), None)
              + '<div class="grp-steps-photo">' + steps('g.inv.opps', [
                  (('Strategic partnerships', 'උපායමාර්ගික හවුල්කාරිත්ව'), ('Distribution, technology and service partners for Citadel companies.', 'Citadel සමාගම් සඳහා බෙදාහැරීම්, තාක්ෂණ සහ සේවා හවුල්කරුවන්.')),
                  (('Pilot partners for Citadel Triad Technologies', 'Citadel Triad Technologies සඳහා පරීක්ෂණ හවුල්කරුවන්'), ('Businesses that want to test new IoT products in real conditions.', 'සැබෑ තත්ත්වයන් යටතේ නව IoT නිෂ්පාදන අත්හදා බැලීමට කැමති ව්‍යාපාර.')),
                  (('Investment in new companies', 'නව සමාගම්වල ආයෝජනය'), ('Discussions with investors about the group\'s planned companies, including Citadel Real Estate.', 'Citadel Real Estate ඇතුළු සමූහයේ සැලසුම් කළ සමාගම් පිළිබඳව ආයෝජකයන් සමඟ සාකච්ඡා.')),
              ]) + photo('desk', '340px') + '</div>')
        + cta('g.inv.cta', ('Discuss an investment or partnership', 'ආයෝජනයක් හෝ හවුල්කාරිත්වයක් ගැන සාකච්ඡා කරන්න'),
              ('Send us a short note about your interest and we will arrange a meeting.', 'ඔබේ උනන්දුව ගැන කෙටි සටහනක් එවන්න. අපි හමුවක් සකස් කරන්නෙමු.'),
              'contact.html?topic=investor', ('Contact investor relations', 'ආයෝජක සබඳතා අමතන්න'), pic='colombo-cta'))
    page('investors.html', 'group', 'investors', ('Investor Relations | Citadel Triad', 'ආයෝජක සබඳතා | Citadel Triad'),
         'Investor relations for the Citadel Triad Group, Colombo, Sri Lanka: how the group is organised, how it grows and how to discuss an investment or partnership.', main, ld=ORG)

    # ---------------- news and blog
    main = (hero('g.newsp.hero', ('NEWS', 'පුවත්'), ('News and announcements', 'පුවත් සහ නිවේදන'),
                 ('Announcements from Citadel Triad and its companies.', 'Citadel Triad සහ එහි සමාගම්වලින් නිවේදන.'))
        + section(post_cards(NEWS, 'g.news', 'news', level='h2'))
        + note('g.media', ('Media enquiries', 'මාධ්‍ය විමසීම්'),
               ('Journalists can contact the group at hello@citadeltriad.com or on 076 244 1238.', 'මාධ්‍යවේදීන්ට hello@citadeltriad.com හරහා හෝ 076 244 1238 අමතා සමූහය හා සම්බන්ධ විය හැක.'),
               'contact.html?topic=media', ('Contact the media team', 'මාධ්‍ය කණ්ඩායම අමතන්න'), sid='media'))
    page('news.html', 'group', 'news', ('News | Citadel Triad', 'පුවත් | Citadel Triad'), 'News and announcements from the Citadel Triad Group and its companies.', main, ld=ORG)
    for i, it in enumerate(NEWS): article_page(it, 'g.news', i, 'news')

    main = (hero('g.blogp.hero', ('BLOG', 'බ්ලොග්'), ('Insights for business owners', 'ව්‍යාපාර හිමියන් සඳහා අදහස්'),
                 ('Practical articles from the teams at Citadel IT Solutions and Citadel Triad Technologies.', 'Citadel IT Solutions සහ Citadel Triad Technologies කණ්ඩායම්වලින් ප්‍රායෝගික ලිපි.'))
        + section(post_cards(BLOG, 'g.blog', 'blog', level='h2')) + GROUP_CTA())
    page('blog.html', 'group', 'blog', ('Blog | Citadel Triad', 'බ්ලොග් | Citadel Triad'), 'Practical articles on point of sale systems, IoT and IT for business owners in Sri Lanka.', main, ld=ORG)
    for i, it in enumerate(BLOG): article_page(it, 'g.blog', i, 'blog')

    # ---------------- contact
    contact_page('contact.html', 'group', 'g', [
        ('Citadel IT Solutions', 'Citadel IT Solutions'), ('Citadel Triad Technologies', 'Citadel Triad Technologies'), ('Citadel Real Estate', 'Citadel Real Estate'),
        ('Investor relations', 'ආයෝජක සබඳතා'), ('Media enquiries', 'මාධ්‍ය විමසීම්'), ('Careers', 'රැකියා'), ('Something else', 'වෙනත් දෙයක්')],
        ('Contact Citadel Triad', 'Citadel Triad අමතන්න'),
        ('Send us a message and we will pass it to the right Citadel company.', 'අපට පණිවිඩයක් එවන්න. අපි එය නිවැරදි Citadel සමාගම වෙත යොමු කරන්නෙමු.'),
        'Contact the Citadel Triad Group in Colombo, Sri Lanka, by WhatsApp, phone or email.', ORG,
        pic=photo('colombo-day', '(max-width: 899px) 100vw, 520px', ('g.photo.colombo', 'Colombo', 'කොළඹ'), cls='contact-photo'))

    page_404('404.html', 'group')

# ================================================================== IT SITE
SERVICES = [  # key, href, title, by, desc
  ('pos', 'pos.html', ('Citadel POS', 'Citadel POS'), ('Our product', 'අපගේ නිෂ්පාදනය'),
   ('Point of sale for shops, supermarkets, restaurants and pharmacies. One system, set up for your industry by our team.', 'සාප්පු, සුපිරි වෙළඳසැල්, අවන්හල් සහ ෆාමසි සඳහා විකුණුම් පද්ධතිය. අපගේ කණ්ඩායම විසින් ඔබේ කර්මාන්තයට සකසන එක් පද්ධතියක්.')),
  ('marketing', 'digital-marketing.html', ('Digital Marketing', 'ඩිජිටල් අලෙවිකරණය'), ('Service', 'සේවාව'),
   ('Websites, social media, search and online advertising that give your business a strong digital presence.', 'ඔබේ ව්‍යාපාරයට ශක්තිමත් ඩිජිටල් පැවැත්මක් ලබා දෙන වෙබ් අඩවි, සමාජ මාධ්‍ය, සෙවුම් සහ මාර්ගගත දැන්වීම්.')),
  ('automation', 'automation.html', ('Business Automation', 'ව්‍යාපාර ස්වයංක්‍රීයකරණය'), ('Service', 'සේවාව'),
   ('Automating the repeated work in your business, from approvals and data entry to reports and notifications.', 'අනුමැතීන් සහ දත්ත ඇතුළත් කිරීමේ සිට වාර්තා සහ දැනුම්දීම් දක්වා, ඔබේ ව්‍යාපාරයේ නැවත නැවත කරන වැඩ ස්වයංක්‍රීය කිරීම.')),
  ('infra', 'it-infrastructure.html', ('IT Infrastructure Management', 'IT යටිතල පහසුකම් කළමනාකරණය'), ('Service', 'සේවාව'),
   ('Looking after your computers, networks, cloud accounts, backups and security, so your team can keep working.', 'ඔබේ කණ්ඩායමට නොනවත්වා වැඩ කිරීමට හැකි වන සේ ඔබේ පරිගණක, ජාල, වලාකුළු ගිණුම්, උපස්ථ සහ ආරක්ෂාව රැකබලා ගැනීම.')),
]

IT_CTA = lambda: cta('it.cta', ('Tell us about your business', 'ඔබේ ව්‍යාපාරය ගැන අපට කියන්න'),
                     ('Send us a message on WhatsApp or email and we will get back to you.', 'WhatsApp හෝ ඊමේල් මගින් අපට පණිවිඩයක් එවන්න. අපි ඔබ හා සම්බන්ධ වන්නෙමු.'),
                     'contact.html', ('Contact us', 'අප අමතන්න'), pic='service/cta')

GROUP_NOTE = lambda: note('it.groupNote', ('Part of the Citadel Triad Group', 'Citadel Triad සමූහයේ කොටසකි'),
                          ('Citadel IT Solutions is the IT company of Citadel Triad, a Sri Lankan group of companies headquartered in Colombo.',
                           'Citadel IT Solutions යනු කොළඹ මූලස්ථානය පිහිටි ශ්‍රී ලාංකේය සමාගම් සමූහයක් වන Citadel Triad හි තාක්ෂණ සමාගමයි.'),
                          GROUP + '/', ('Visit the group', 'සමූහයට පිවිසෙන්න'))

HOW = [
  (('Understand', 'අවබෝධ කර ගැනීම'), ('We visit or call, learn how your business runs and agree what needs to change.', 'අපි පැමිණ හෝ ඇමතුමක් ගෙන, ඔබේ ව්‍යාපාරය ක්‍රියා කරන ආකාරය ඉගෙන, වෙනස් විය යුතු දේ එකඟ වෙමු.')),
  (('Propose', 'යෝජනා කිරීම'), ('You get a clear written proposal: what we will do, the timeline and the price.', 'අප කරන දේ, කාල රාමුව සහ මිල ඇතුළත් පැහැදිලි ලිඛිත යෝජනාවක් ඔබට ලැබේ.')),
  (('Set up', 'සැකසීම'), ('We set up, install and test, then train your team before you go live.', 'අපි සකසා, ස්ථාපනය කර, පරීක්ෂා කර, ඔබ ආරම්භ කිරීමට පෙර ඔබේ කණ්ඩායම පුහුණු කරමු.')),
  (('Support', 'සහාය'), ('After launch we stay with you for support, updates and improvements.', 'ආරම්භයෙන් පසුව සහාය, යාවත්කාලීන කිරීම් සහ වැඩිදියුණු කිරීම් සඳහා අපි ඔබ සමඟ සිටිමු.')),
]

INDUSTRIES = [  # key, icon, name, desc, modules
  ('retail', 'shop', ('Retail shops', 'සිල්ලර වෙළඳසැල්'), ('Clothing, hardware, electronics, books and other shops.', 'ඇඳුම්, දෘඩාංග, ඉලෙක්ට්‍රොනික, පොත් සහ වෙනත් වෙළඳසැල්.'),
   [('Stock', 'තොග'), ('Barcodes and labels', 'බාර්කෝඩ් සහ ලේබල්'), ('Customers', 'ගනුදෙනුකරුවන්'), ('Loyalty points', 'ලෝයල්ටි ලකුණු')]),
  ('super', 'cart', ('Supermarkets and grocery', 'සුපිරි වෙළඳසැල් සහ සිල්ලර බඩු'), ('Supermarkets, grocery and mini-marts with many items and fast checkouts.', 'බොහෝ භාණ්ඩ සහ වේගවත් බිල්පත් සහිත සුපිරි වෙළඳසැල් සහ කුඩා වෙළඳසැල්.'),
   [('Stock', 'තොග'), ('Barcodes and labels', 'බාර්කෝඩ් සහ ලේබල්'), ('Weighing scale', 'කිරුම් තරාදිය'), ('Suppliers and purchasing', 'සැපයුම්කරුවන් සහ මිලදී ගැනීම්')]),
  ('food', 'food', ('Restaurants and cafes', 'අවන්හල් සහ කැෆේ'), ('Restaurants, cafes, bakeries and takeaways.', 'අවන්හල්, කැෆේ, බේකරි සහ රැගෙන යාමේ ආපනශාලා.'),
   [('Tables', 'මේස'), ('Kitchen orders (KOT)', 'මුළුතැන්ගෙයි ඇණවුම් (KOT)'), ('Recipes', 'වට්ටෝරු'), ('Stock', 'තොග')]),
  ('pharma', 'pharma', ('Pharmacies', 'ෆාමසි'), ('Pharmacies and medical shops that track batches and expiry dates.', 'කාණ්ඩ සහ කල් ඉකුත් වන දින නිරීක්ෂණය කරන ෆාමසි සහ වෛද්‍ය වෙළඳසැල්.'),
   [('Batch and expiry', 'කාණ්ඩ සහ කල් ඉකුත්වීම'), ('Prescriptions', 'බෙහෙත් වට්ටෝරු'), ('Stock', 'තොග'), ('Customers', 'ගනුදෙනුකරුවන්')]),
]

def industry_cards(ns):
    return '<div class="grp-companies grp-companies-4">' + ''.join(
        card(f'{ns}.{k}', None, icon, ('Citadel POS', 'Citadel POS'), 'is-live', name, desc, mods) for k, icon, name, desc, mods in INDUSTRIES) + '</div>'

# Citadel POS industry pages and the POS page FAQ live in their own file.
exec(compile(open('scripts/industry_pages.py', encoding='utf-8').read(), 'scripts/industry_pages.py', 'exec'))
exec(compile(open('scripts/hardware.py', encoding='utf-8').read(), 'scripts/hardware.py', 'exec'))

def service_page(path, pid, key, title, desc_meta, kicker, h1, lead, what_title, items, approach_title, approach, extra=''):
    main = (hero(f'it.{key}.hero', kicker, h1, lead, btn('contact.html', f'it.{key}.hero.cta', 'Talk to us', 'අප සමඟ කතා කරන්න'))
            + section(head_block(f'it.{key}.what', ('WHAT WE DO', 'අප කරන දේ'), what_title, None) + features(f'it.{key}.items', items))
            + extra
            + section(head_block(f'it.{key}.how', ('HOW IT WORKS', 'එය ක්‍රියා කරන ආකාරය'), approach_title, None) + steps(f'it.{key}.steps', approach))
            + IT_CTA())
    page(path, 'it', pid, title, desc_meta, main, ld=IT_ORG)

# ================================================================== DIGITAL MARKETING PAGE
# One page, nine sections, in the order of the reference layout, painted in the IT site's
# own blue. Every visible string is registered here in English and Sinhala.
DM_SERVICES = [  # icon, (en, si) title, (en, si) text
  ('globe', ('Websites', 'වෙබ් අඩවි'),
   ('Fast, mobile-ready sites in English and Sinhala.', 'ඉංග්‍රීසි සහ සිංහලෙන් වේගවත්, ජංගමයට ගැළපෙන වෙබ් අඩවි.')),
  ('chat', ('Social media', 'සමාජ මාධ්‍ය'),
   ('Posts and pages on Facebook, Instagram and TikTok.', 'Facebook, Instagram සහ TikTok හි පළ කිරීම් සහ පිටු.')),
  ('map', ('Search and maps', 'සෙවුම් සහ සිතියම්'),
   ('SEO and Google Maps, so customers find you.', 'ගනුදෙනුකරුවන් ඔබව සොයා ගන්නා සේ SEO සහ Google Maps.')),
  ('ads', ('Online advertising', 'මාර්ගගත දැන්වීම්'),
   ('Google and Meta ads with a clear budget.', 'පැහැදිලි අයවැයක් සහිත Google සහ Meta දැන්වීම්.')),
  ('camera', ('Content and design', 'අන්තර්ගතය සහ නිර්මාණය'),
   ('Photos, graphics and short videos for your brand.', 'ඔබේ සන්නාමය සඳහා ඡායාරූප, ග්‍රැෆික් සහ කෙටි වීඩියෝ.')),
  ('chart', ('Monthly reporting', 'මාසික වාර්තා'),
   ('One clear report every month.', 'සෑම මසකම එක් පැහැදිලි වාර්තාවක්.')),
]

DM_STEPS = [  # (en, si) title, (en, si) text
  (('Review', 'සමාලෝචනය'), ('We look at your current website, pages and competitors.', 'ඔබේ වත්මන් වෙබ් අඩවිය, පිටු සහ තරඟකරුවන් අපි පරීක්ෂා කරමු.')),
  (('Plan', 'සැලසුම'), ('We agree goals, channels and a monthly budget with you.', 'ඉලක්ක, නාලිකා සහ මාසික අයවැයක් අපි ඔබ සමඟ එකඟ වෙමු.')),
  (('Build and run', 'ගොඩනැගීම සහ ක්‍රියාත්මක කිරීම'), ('We build what is needed and run your channels every week.', 'අවශ්‍ය දේ ගොඩනගා සෑම සතියකම ඔබේ නාලිකා ක්‍රියාත්මක කරමු.')),
  (('Report and improve', 'වාර්තා කිරීම සහ වැඩිදියුණු කිරීම'), ('Each month we report results and adjust the plan.', 'සෑම මසකම ප්‍රතිඵල වාර්තා කර සැලැස්ම සකස් කරමු.')),
]

DM_WHY = [  # illustration, (en, si) title, (en, si) text
  ('track', ('Results, not vanity numbers', 'ප්‍රතිඵල, හිස් සංඛ්‍යා නොවේ'),
   ('We report on enquiries, calls, visits and sales, not just likes.', 'අපි වාර්තා කරන්නේ ලයික් පමණක් නොව, විමසීම්, ඇමතුම්, පැමිණීම් සහ විකුණුම් ගැනයි.')),
  ('lang', ('English and Sinhala', 'ඉංග්‍රීසි සහ සිංහල'),
   ('Websites, posts and ads written for your customers in both languages.', 'ඔබේ ගනුදෙනුකරුවන් සඳහා භාෂා දෙකෙන්ම ලියූ වෙබ් අඩවි, පළ කිරීම් සහ දැන්වීම්.')),
  ('shield', ('Your information stays private', 'ඔබේ තොරතුරු රහසිගතව තබමු'),
   ('We keep your business details private and use them only to do the work you have asked for.', 'ඔබේ ව්‍යාපාරයේ තොරතුරු රහසිගතව තබා, ඔබ ඉල්ලා ඇති කටයුතු කිරීමට පමණක් ඒවා භාවිත කරමු.')),
  ('window', ('A clear report every month', 'සෑම මසකම පැහැදිලි වාර්තාවක්'),
   ('One simple report: what we did, what it cost and what it brought in.', 'එක් සරල වාර්තාවක්: අප කළ දේ, එහි වියදම සහ එයින් ලැබුණු දේ.')),
]

# Photo per industry (assets/images/dm/dm-ind-<name>-{560,960}.webp), same order
# as DM_INDUSTRIES. Scenes only, no people (scripts/prepare-dm-images.py).
DM_IND_PHOTOS = ['retail', 'supermarket', 'restaurant', 'pharmacy']

DM_INDUSTRIES = [  # icon, (en, si) name, (en, si) focus, (en, si) description
  ('shop', ('Retail shops', 'සිල්ලර වෙළඳසැල්'), ('Google Maps, Facebook and Instagram offers', 'Google Maps, Facebook සහ Instagram දීමනා'),
   ('Google Maps, Facebook and Instagram, kept up to date with your offers. We write the posts, take the photos and answer the enquiries.',
    'ඔබේ දීමනා සමඟ යාවත්කාලීනව තබන Google Maps, Facebook සහ Instagram. අපි පළ කිරීම් ලියා, ඡායාරූප ගෙන, විමසීම්වලට පිළිතුරු දෙමු.')),
  ('cart', ('Supermarkets', 'සුපිරි වෙළඳසැල්'), ('Weekly deals on social media and WhatsApp', 'සමාජ මාධ්‍ය සහ WhatsApp හරහා සතිපතා දීමනා'),
   ('Weekly deals planned ahead and posted on social media and WhatsApp. Your shop also appears in local search for the items people look for.',
    'සතිපතා දීමනා කලින් සැලසුම් කර සමාජ මාධ්‍ය සහ WhatsApp හි පළ කෙරේ. මිනිසුන් සොයන භාණ්ඩ සඳහා ඔබේ වෙළඳසැල ප්‍රාදේශීය සෙවුම්වලත් පෙනේ.')),
  ('food', ('Restaurants and cafes', 'අවන්හල් සහ කැෆේ'), ('Menus, food photos and short videos', 'මෙනු, ආහාර ඡායාරූප සහ කෙටි වීඩියෝ'),
   ('Menus, food photos and short videos that make people want to visit. We keep your Google profile and opening hours correct.',
    'මිනිසුන් පැමිණීමට කැමති කරවන මෙනු, ආහාර ඡායාරූප සහ කෙටි වීඩියෝ. ඔබේ Google පැතිකඩ සහ විවෘත වේලාවන් නිවැරදිව තබමු.')),
  ('pharma', ('Pharmacies', 'ෆාමසි'), ('Google Business Profile and local search', 'Google Business Profile සහ ප්‍රාදේශීය සෙවුම්'),
   ('A complete Google Business Profile with the services and hours you offer. Local search helps nearby customers find the right pharmacy.',
    'ඔබ ලබා දෙන සේවා සහ වේලාවන් සහිත සම්පූර්ණ Google Business Profile. ප්‍රාදේශීය සෙවුම් අවට ගනුදෙනුකරුවන්ට නිවැරදි ෆාමසිය සොයා ගැනීමට උපකාරී වේ.')),
]

DM_PLANS = [  # key, (en, si) name, (en, si) for, monthly, yearly, (en, si) badge, (en, si) first line, features
  dict(key='starter', name=('Starter', 'ආරම්භක'),
       sub=('Small shops getting started online', 'මාර්ගගතව ආරම්භ කරන කුඩා ව්‍යාපාර සඳහා'),
       monthly=24900, yearly=249000, badge=None, first=None,
       features=[('Facebook and Instagram', 'Facebook සහ Instagram'),
                 ('12 posts a month', 'මසකට පළ කිරීම් 12ක්'),
                 ('Google Business Profile set up and kept current', 'Google Business Profile සකසා යාවත්කාලීනව තබමු'),
                 ('Monthly report', 'මාසික වාර්තාව')]),
  dict(key='growth', name=('Growth', 'වර්ධන'),
       sub=('Businesses ready to advertise', 'දැන්වීම් පළ කිරීමට සූදානම් ව්‍යාපාර සඳහා'),
       monthly=54900, yearly=549000, badge=('Most popular', 'වඩාත් ජනප්‍රිය'),
       first=('Everything in Starter, plus:', 'ආරම්භක සියල්ල, සමඟ:'),
       features=[('Facebook, Instagram and TikTok', 'Facebook, Instagram සහ TikTok'),
                 ('20 posts and 4 short videos a month', 'මසකට පළ කිරීම් 20ක් සහ කෙටි වීඩියෝ 4ක්'),
                 ('Meta ads managed (ad spend up to LKR 100,000)', 'Meta දැන්වීම් කළමනාකරණය (දැන්වීම් වියදම LKR 100,000 දක්වා)'),
                 ('Local search and Google Maps', 'ප්‍රාදේශීය සෙවුම් සහ Google Maps'),
                 ('Monthly report and review call', 'මාසික වාර්තාව සහ සමාලෝචන ඇමතුම')]),
  dict(key='premium', name=('Premium', 'ප්‍රිමියම්'),
       sub=('Growing brands on every channel', 'සෑම නාලිකාවකම වර්ධනය වන සන්නාම සඳහා'),
       monthly=94900, yearly=949000, badge=None,
       first=('Everything in Growth, plus:', 'වර්ධන සියල්ල, සමඟ:'),
       features=[('Up to 5 channels including LinkedIn and YouTube', 'LinkedIn සහ YouTube ඇතුළුව නාලිකා 5ක් දක්වා'),
                 ('30 posts and 8 short videos a month', 'මසකට පළ කිරීම් 30ක් සහ කෙටි වීඩියෝ 8ක්'),
                 ('Google and Meta ads managed (ad spend up to LKR 300,000)', 'Google සහ Meta දැන්වීම් කළමනාකරණය (දැන්වීම් වියදම LKR 300,000 දක්වා)'),
                 ('Website SEO and 2 blog articles a month', 'වෙබ් අඩවි SEO සහ මසකට බ්ලොග් ලිපි 2ක්'),
                 ('Report every two weeks', 'සති දෙකකට වරක් වාර්තාව')]),
]

DM_ADDONS = [  # (en, si) name, (en, si) price
  (('Business website (5 pages, English and Sinhala)', 'ව්‍යාපාරික වෙබ් අඩවිය (පිටු 5, ඉංග්‍රීසි සහ සිංහල)'),
   ('from LKR 89,000', 'LKR 89,000 සිට')),
  (('Logo and brand kit', 'ලාංඡනය සහ සන්නාම කට්ටලය'), ('LKR 35,000', 'LKR 35,000')),
  (('Product photo shoot (half day)', 'නිෂ්පාදන ඡායාරූප සැසිය (දින භාගයක්)'), ('LKR 25,000', 'LKR 25,000')),
  (('Extra short video', 'අමතර කෙටි වීඩියෝවක්'), ('LKR 6,500 each', 'එකකට LKR 6,500')),
]

DM_FAQ = [  # (en, si) question, (en, si) answer
  (('Is ad spend included?', 'දැන්වීම් වියදම ඇතුළත්ද?'),
   ('No. You pay Google or Meta directly, so you always see the spend. Our fee covers planning, design and management.',
    'නැත. ඔබ Google හෝ Meta වෙත කෙලින්ම ගෙවන නිසා වියදම ඔබට සැමවිටම පෙනේ. අපගේ ගාස්තුවට සැලසුම, නිර්මාණය සහ කළමනාකරණය ඇතුළත් වේ.')),
  (('Is there a contract?', 'ගිවිසුමක් තිබේද?'),
   ('Plans run month to month. Paying yearly gives you two months free.',
    'සැලසුම් මාසයෙන් මාසයට ක්‍රියාත්මක වේ. වාර්ෂිකව ගෙවීමෙන් මාස දෙකක් නොමිලේ ලැබේ.')),
  (('Can I change plans later?', 'පසුව සැලසුම වෙනස් කළ හැකිද?'),
   ('Yes, from the next month.', 'ඔව්, ඊළඟ මාසයේ සිට.')),
  (('Who creates the content?', 'අන්තර්ගතය නිර්මාණය කරන්නේ කවුද?'),
   ('Our team writes, designs and posts. You approve the monthly plan before anything goes out.',
    'අපගේ කණ්ඩායම ලියා, නිර්මාණය කර, පළ කරයි. කිසිවක් පළ කිරීමට පෙර ඔබ මාසික සැලැස්ම අනුමත කරයි.')),
  (('When will I see results?', 'ප්‍රතිඵල පෙනෙන්නේ කවදාද?'),
   ('Ads usually bring enquiries soon after launch. Search and social media take longer, usually a few months.',
    'දැන්වීම් සාමාන්‍යයෙන් ආරම්භයෙන් ටික කලකින් විමසීම් ගෙන එයි. සෙවුම් සහ සමාජ මාධ්‍ය සඳහා වැඩි කාලයක්, සාමාන්‍යයෙන් මාස කිහිපයක් ගතවේ.')),
]

DM_CHECK = '<svg class="dm-plan-check" aria-hidden="true" viewBox="0 0 22 22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="10"/><path d="m7 11 3 3 5-5"/></svg>'

def dm_plan_card(plan):
    key = 'it.dm.plans.' + plan['key']
    featured = bool(plan.get('badge'))
    badge = ''
    if featured:
        badge = f'<span class="dm-plan-badge font-sinhala-heading" {T(key + ".badge", *plan["badge"])}>{e(plan["badge"][0])}</span>'
    first = ''
    if plan.get('first'):
        first = f'<p class="dm-plan-first" {T(key + ".first", *plan["first"])}>{e(plan["first"][0])}</p>'
    feats = ''.join(f'<li>{DM_CHECK}<span {T(f"{key}.f{i}", *f)}>{e(f[0])}</span></li>'
                    for i, f in enumerate(plan['features']))
    return ('<li class="dm-plan-item">'
            + f'<article class="dm-plan{" is-featured" if featured else ""}" data-plan="{plan["key"]}" data-price-monthly="{plan["monthly"]}" data-price-yearly="{plan["yearly"]}" aria-labelledby="dmPlan-{plan["key"]}">'
            + badge
            + f'<h3 class="dm-plan-title font-sinhala-heading" id="dmPlan-{plan["key"]}" {T(key + ".name", *plan["name"])}>{e(plan["name"][0])}</h3>'
            + f'<p class="dm-plan-sub font-sinhala-body" {T(key + ".sub", *plan["sub"])}>{e(plan["sub"][0])}</p>'
            + f'<p class="dm-plan-price"><span class="dm-plan-amount" data-price-amount>LKR {plan["monthly"]:,}</span>'
            + f'<span class="dm-plan-period" data-price-period {T("it.dm.plans.perMonth", "/ month", "/ මසකට")}>/ month</span></p>'
            + first
            + f'<ul class="dm-plan-list" role="list">{feats}</ul>'
            + '<div class="dm-plan-cta">'
            + btn(f'contact.html?plan={plan["key"]}', 'it.dm.plans.cta', 'Get started', 'ආරම්භ කරන්න', kind='primary' if featured else 'outline')
            + '</div></article></li>')

DM_CHANNELS = ['Google', 'Facebook', 'Instagram', 'TikTok', 'LinkedIn', 'YouTube', 'WhatsApp Business']

DM_ICONS = {
 'mega': ic('<path d="M3 10.5v3A1.5 1.5 0 0 0 4.5 15H7l5 4V5L7 9H4.5A1.5 1.5 0 0 0 3 10.5Z"/><path d="M16 9.2a4.6 4.6 0 0 1 0 5.6"/><path d="M19 6.5a8.5 8.5 0 0 1 0 11"/>'),
 'search': ic('<circle cx="11" cy="11" r="6.4"/><path d="m15.8 15.8 4.2 4.2"/>'),
 'chart': ic('<path d="M4 20v-6M10 20V6M16 20v-9M22 20H2"/>'),
 'globe': ic('<circle cx="12" cy="12" r="8.4"/><path d="M3.7 12h16.6M12 3.6c2.4 2.5 3.7 5.3 3.7 8.4s-1.3 5.9-3.7 8.4c-2.4-2.5-3.7-5.3-3.7-8.4S9.6 6.1 12 3.6Z"/>'),
 'chat': ic('<path d="M3 6.6A2.6 2.6 0 0 1 5.6 4h6.8A2.6 2.6 0 0 1 15 6.6v3.8a2.6 2.6 0 0 1-2.6 2.6H8L4.4 15.8V13H5a2 2 0 0 1-2-2Z"/><path d="M17 8h1.4A2.6 2.6 0 0 1 21 10.6v3.3a2.6 2.6 0 0 1-2.6 2.6H17V19l-3-2.5h-2.6"/>'),
 'map': ic('<path d="M12 21s7-6.1 7-11a7 7 0 1 0-14 0c0 4.9 7 11 7 11Z"/><circle cx="12" cy="10" r="2.6"/>'),
 'ads': ic('<circle cx="12" cy="12" r="8.4"/><circle cx="12" cy="12" r="4"/><circle cx="12" cy="12" r="1"/>'),
 'camera': ic('<path d="M4 8h2.6L8.2 5.4h7.6L17.4 8H20a1 1 0 0 1 1 1v9a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V9a1 1 0 0 1 1-1Z"/><circle cx="12" cy="13" r="3.4"/>'),
 'play': ic('<rect x="3" y="5.5" width="18" height="13" rx="3"/><path d="M11 9.6l4 2.4-4 2.4z"/>'),
 'send': ic('<path d="M21 11.6a8.4 8.4 0 0 1-12.4 7.3L4 20.6l1.7-4.4A8.4 8.4 0 1 1 21 11.6Z"/><path d="M9.2 8.8c1.6 3.5 3 4.6 5.9 5.4"/>'),
 'check': ic('<path d="m5 12.6 4.4 4.4L19 7.4"/>'),
 'down': ic('<path d="M12 5v13.5M6 13l6 6 6-6"/>'),
 'left': ic('<path d="M15 5l-7 7 7 7"/>'),
 'right': ic('<path d="m9 5 7 7-7 7"/>'),
 'chevron': ic('<path d="m9 6 6 6-6 6"/>'),
}

def dm_soft_btn(href, key, en, si):
    return f'<a href="{href}" class="grp-btn dm-btn-soft"><span {T(key, en, si)}>{e(en)}</span>{ARROW}</a>'

def dm_why_art(kind):
    if kind == 'track':
        chips = [('Enquiries', 'විමසීම්'), ('Calls', 'ඇමතුම්'), ('Visits', 'පැමිණීම්'), ('Sales', 'විකුණුම්')]
        return ('<div class="dm-art dm-art-track">'
                + ''.join(tx('span', f'it.dm.why.0.chip.{i}', *c, cls='dm-art-chip') for i, c in enumerate(chips))
                + '</div>')
    if kind == 'lang':
        return ('<div class="dm-art dm-art-lang" aria-hidden="true">'
                '<span class="dm-art-tile">EN</span>'
                '<span class="dm-art-tile is-big">' + DM_ICONS['check'] + '</span>'
                '<span class="dm-art-tile">සිං</span></div>')
    if kind == 'shield':
        return ('<div class="dm-art dm-art-shield" aria-hidden="true"><svg viewBox="0 0 132 152" fill="none" aria-hidden="true">'
                '<path d="M66 6l48 17v47c0 34-21 57-48 70C39 127 18 104 18 70V23Z" fill="rgba(37,99,235,.12)" stroke="rgba(37,99,235,.42)" stroke-width="2"/>'
                '<rect x="45" y="68" width="42" height="34" rx="8" fill="#2563EB"/>'
                '<path d="M54 68v-9a12 12 0 0 1 24 0v9" stroke="#2563EB" stroke-width="4" stroke-linecap="round"/>'
                '<circle cx="66" cy="83" r="4" fill="#fff"/><path d="M66 87v7" stroke="#fff" stroke-width="4" stroke-linecap="round"/>'
                '</svg></div>')
    return ('<div class="dm-art dm-art-window" aria-hidden="true"><div class="dm-window">'
            '<span class="dm-window-bar"></span><span class="dm-window-bar is-short"></span><span class="dm-window-bar"></span>'
            '<div class="dm-window-chart"><i style="--h:38%"></i><i style="--h:62%"></i><i style="--h:84%"></i><i style="--h:52%"></i></div>'
            '</div><span class="dm-window-badge">' + DM_ICONS['check'] + '</span></div>')

def dm_hub_card(i, icon, t, d):
    return ('<article class="dm-hub-card">'
            f'<span class="dm-hub-icon" aria-hidden="true">{DM_ICONS[icon]}</span>'
            + tx('h3', f'it.dm.hub.{i}.t', *t, cls='font-sinhala-heading')
            + tx('p', f'it.dm.hub.{i}.d', *d, cls='font-sinhala-body')
            + '</article>')

def build_dm():
    # ---- 1. Hero
    hero_html = (
      '<section id="top" class="dm-hero">'
      '<div class="dm-hero-media" aria-hidden="true">'
      '<img src="assets/images/autumn.webp" srcset="assets/images/autumn-960.webp 960w, assets/images/autumn.webp 1920w" sizes="(max-width: 960px) 100vw, 1392px" alt="" width="1920" height="1279" fetchpriority="high" decoding="async">'
      '</div>'
      '<div class="dm-hero-inner">'
      + pill('it.dm.hero.pill', 'Digital Marketing', 'ඩිජිටල් අලෙවිකරණය')
      + '<h1 class="dm-hero-title font-sinhala-heading" id="pageHeading">'
        + tx('span', 'it.dm.hero.l1', 'Your Marketing Team', 'ඔබේ අලෙවිකරණ කණ්ඩායම', cls='dm-hero-line', extra='data-split data-split-scroll')
        + tx('span', 'it.dm.hero.l2', 'on Call', 'ඕනෑම වේලාවක', cls='dm-hero-line', extra='data-split data-split-scroll')
      + '</h1>'
      + tx('p', 'it.dm.hero.lead', 'We plan, build and run your website, social media and ads, in English and Sinhala.',
           'ඔබේ වෙබ් අඩවිය, සමාජ මාධ්‍ය සහ දැන්වීම් අපි ඉංග්‍රීසි සහ සිංහලෙන් සැලසුම් කර, ගොඩනගා, පවත්වාගෙන යමු.',
           cls='dm-hero-lead font-sinhala-body')
      + '<div class="dm-actions">'
      + btn('#packages', 'it.dm.hero.cta1', 'See packages', 'පැකේජ බලන්න')
      + dm_soft_btn('contact.html', 'it.dm.hero.cta2', 'Talk to us', 'අප සමඟ කතා කරන්න')
      + '</div></div>'
      + '<a class="dm-notch" href="#about"><span ' + T('it.dm.hero.notch', 'Scroll for more', 'තවත් බලන්න') + '>Scroll for more</span>'
      + f'<span class="dm-notch-icon" aria-hidden="true">{DM_ICONS["down"]}</span></a>'
      + '</section>')

    # ---- 2. About
    about_html = (
      '<section id="about" class="dm-about" data-reveal="up">'
      '<div class="dm-about-head">'
      + pill('it.dm.about.pill', 'About this service', 'මෙම සේවාව ගැන')
      + '<h2 class="dm-display font-sinhala-heading">'
        + tx('span', 'it.dm.about.l1', 'Marketing people notice,', 'මිනිසුන් දකින අලෙවිකරණය,', cls='dm-display-line', extra='data-split data-split-scroll')
        + tx('span', 'it.dm.about.l2', 'built to last', 'කල් පවතින ලෙස ගොඩනැගූ', cls='dm-display-line is-faded', extra='data-split data-split-scroll')
      + '</h2></div>'
      '<div class="dm-bento">'
      '<article class="dm-feature-card">'
      '<div class="dm-feature-media" aria-hidden="true">'
      '<img src="assets/images/dm/dm-lighthouse-1184.webp" srcset="assets/images/dm/dm-lighthouse-640.webp 640w, assets/images/dm/dm-lighthouse-1184.webp 1184w" sizes="(max-width: 899px) 100vw, 760px" alt="" width="1184" height="880" loading="lazy" decoding="async">'
      '</div>'
      '<div class="dm-photo-top"><span class="dm-glass">'
      '<span class="dm-dot-green" aria-hidden="true"></span>'
      '<span ' + T('it.dm.about.status', 'Taking new projects across Sri Lanka', 'ශ්‍රී ලංකාව පුරා නව ව්‍යාපෘති භාර ගනිමු') + '>Taking new projects across Sri Lanka</span>'
      '</span></div>'
      '<div class="dm-photo-bottom">'
      '<h3 class="font-sinhala-heading">'
      + tx('span', 'it.dm.about.photo.t', 'Stand tall online.', 'මාර්ගගතව ඉහළින් සිටින්න.', cls='dm-photo-title')
      + tx('span', 'it.dm.about.photo.a', 'Be seen from far.', 'දුර සිටත් පෙනෙන්න.', cls='dm-photo-accent')
      + '</h3>'
      + tx('p', 'it.dm.about.photo.meta', 'Citadel IT Solutions, Colombo, Sri Lanka', 'Citadel IT Solutions, කොළඹ, ශ්‍රී ලංකාව', cls='dm-photo-meta font-sinhala-body')
      + '<a href="contact.html" class="grp-btn grp-btn-ghost"><span ' + T('it.dm.about.photo.cta', 'Start a project', 'ව්‍යාපෘතියක් අරඹන්න') + '>Start a project</span>' + ARROW + '</a>'
      '</div></article>'
      '<div class="dm-stat-card">'
      + tx('p', 'it.dm.about.stat', 'One team for your website, social media, search and ads, so nothing falls between agencies.',
           'ඔබේ වෙබ් අඩවිය, සමාජ මාධ්‍ය, සෙවුම් සහ දැන්වීම් සඳහා එකම කණ්ඩායමක්, එබැවින් කිසිවක් ආයතන අතර අතරමං නොවේ.',
           cls='dm-stat-text font-sinhala-body')
      + '<div class="dm-stat-foot">'
      + tags('it.dm.about.tags', [('Web', 'වෙබ්'), ('Social', 'සමාජ'), ('Search', 'සෙවුම්'), ('Ads', 'දැන්වීම්'), ('Content', 'අන්තර්ගතය'), ('Reports', 'වාර්තා')])
      + '<span class="dm-stat-num" aria-hidden="true">06</span>'
      '</div></div>'
      '<div class="dm-quote-card">'
      '<div class="dm-quote-tile" aria-hidden="true"><img src="assets/images/dm/dm-desk-240.webp" alt="" width="240" height="300" loading="lazy" decoding="async"><span class="dm-quote-glyph">&ldquo;</span></div>'
      '<div class="dm-quote-body">'
      + tx('blockquote', 'it.dm.about.quote', 'Good marketing feels effortless, because the hard work happens behind the scenes.',
           'හොඳ අලෙවිකරණයක් පහසු බවක් දැනෙන්නේ, වෙහෙස මහන්සිය තිරය පිටුපස සිදු වන නිසාය.',
           cls='dm-quote-text font-sinhala-body')
      + tx('p', 'it.dm.about.quoteBy', 'Our approach · Citadel IT Solutions', 'අපගේ ප්‍රවේශය · Citadel IT Solutions', cls='dm-quote-by font-sinhala-body')
      + '</div></div>'
      '</div></section>')

    # ---- 3. Channels strip
    strip_html = ('<div class="dm-strip" data-reveal="up" role="group" tabindex="0" aria-labelledby="dmStripLabel">'
                  + tx('span', 'it.dm.strip.label', 'Channels we manage', 'අප කළමනාකරණය කරන නාලිකා', cls='dm-strip-label font-sinhala-heading', extra='id="dmStripLabel"')
                  + '<ul class="dm-strip-marks">' + ''.join(f'<li>{c}</li>' for c in DM_CHANNELS) + '</ul></div>')

    # ---- 4. Services hub
    hub_html = ('<section id="services" class="dm-hub" data-reveal="up">'
                '<div class="dm-hub-head">'
                + pill('it.dm.hub.pill', 'Services', 'සේවා')
                + tx('h2', 'it.dm.hub.title', 'Everything online, in one place', 'මාර්ගගත සියල්ල, එකම තැනක',
                     cls='grp-title font-sinhala-heading', extra='data-split data-split-scroll')
                + '</div>'
                '<div class="dm-hub-grid">'
                '<svg class="dm-hub-lines" aria-hidden="true"></svg>'
                '<div class="dm-hub-side is-left">'
                + ''.join(dm_hub_card(i, *DM_SERVICES[i]) for i in range(3))
                + '</div>'
                '<div class="dm-hub-centre">'
                '<span class="dm-hub-tile"><img src="assets/images/logo-citadel-white.png" alt="" width="120" height="120" loading="lazy" decoding="async"></span>'
                '<span class="dm-hub-label">Citadel IT Solutions</span>'
                '</div>'
                '<div class="dm-hub-side is-right">'
                + ''.join(dm_hub_card(i, *DM_SERVICES[i]) for i in range(3, 6))
                + '</div></div></section>')

    # ---- 5. Packages
    T('it.dm.plans.perYear', '/ year', '/ වසරකට')  # js/dm.js shows this once Yearly is chosen
    plans_html = (
      '<section id="packages" class="dm-plans" data-reveal="up" aria-labelledby="dmPlansHeading">'
      '<div class="dm-plans-shell" data-dm-plans>'
      '<div class="dm-plans-head">'
      + tx('h2', 'it.dm.plans.title', 'Packages', 'පැකේජ', cls='grp-title font-sinhala-heading',
           extra='id="dmPlansHeading" data-split data-split-scroll')
      + '<div class="dm-plans-switch-wrap"><div class="dm-plans-switch" role="group" '
      + aria('it.dm.plans.switchLabel', 'Billing period', 'බිල්පත් කාලය') + '>'
      + '<button type="button" class="dm-billing-option is-active" data-billing-choice="monthly" aria-pressed="true"><span '
      + T('it.dm.plans.monthly', 'Monthly', 'මාසික') + '>Monthly</span></button>'
      + '<button type="button" class="dm-billing-option" data-billing-choice="yearly" aria-pressed="false"><span '
      + T('it.dm.plans.yearly', 'Yearly', 'වාර්ෂික') + '>Yearly</span><span class="dm-billing-hint" '
      + T('it.dm.plans.yearlyHint', '2 months free', 'මාස 2ක් නොමිලේ') + '>2 months free</span></button>'
      + '</div></div></div>'
      + '<div class="dm-plan-scroll" role="region" tabindex="0" '
      + aria('it.dm.plans.region', 'Compare packages', 'පැකේජ සසඳන්න') + '>'
      + '<ul class="dm-plan-grid" role="list">' + ''.join(dm_plan_card(p) for p in DM_PLANS) + '</ul></div>'
      + tx('p', 'it.dm.plans.note',
           'Prices are a guide and do not include ad spend, which you pay to Google or Meta directly. We confirm the final price after a short call about your business.',
           'මිල ගණන් මාර්ගෝපදේශයක් පමණි. දැන්වීම් වියදම ඇතුළත් නොවේ; එය ඔබ Google හෝ Meta වෙත කෙලින්ම ගෙවයි. ඔබේ ව්‍යාපාරය ගැන කෙටි ඇමතුමකින් පසු අවසන් මිල තහවුරු කරමු.',
           cls='dm-plans-note font-sinhala-body')
      + '</div></section>')

    # ---- 6. Add-ons
    addons_html = (
      '<section class="dm-addons" data-reveal="up">'
      + tx('h2', 'it.dm.addons.title', 'Also available', 'මෙයද ලබා ගත හැක', cls='grp-title font-sinhala-heading')
      + '<div class="dm-addons-grid">'
      + ''.join('<a class="dm-addon" href="contact.html">'
                + f'<span class="dm-addon-name font-sinhala-heading" {T(f"it.dm.addons.{i}.n", *name)}>{e(name[0])}</span>'
                + f'<span class="dm-addon-price font-sinhala-body" {T(f"it.dm.addons.{i}.p", *price)}>{e(price[0])}</span>'
                + '</a>' for i, (name, price) in enumerate(DM_ADDONS))
      + '</div></section>')

    # ---- 7. Why choose us
    why_cards = ''.join(
        '<article class="dm-why-card" data-reveal="up" data-reveal-delay="' + str(80 * i) + '">'
        + dm_why_art(art)
        + tx('h3', f'it.dm.why.{i}.t', *t, cls='font-sinhala-heading')
        + tx('p', f'it.dm.why.{i}.d', *d, cls='font-sinhala-body')
        + '</article>' for i, (art, t, d) in enumerate(DM_WHY))
    why_html = ('<section class="dm-why">'
                '<div class="dm-why-head">'
                + pill('it.dm.why.pill', 'Why Citadel', 'ඇයි Citadel')
                + tx('h2', 'it.dm.why.title', 'Why businesses choose us', 'ව්‍යාපාර අප තෝරා ගන්නේ ඇයි',
                     cls='grp-title font-sinhala-heading', extra='data-split data-split-scroll')
                + '</div><div class="dm-why-grid" role="region" tabindex="0" '
                + aria('it.dm.why.region', 'Why choose us cards', 'අපව තෝරා ගැනීමට හේතු') + '>' + why_cards + '</div></section>')

    # ---- 8. Channels panel
    floats = [('search', 'var(--val-blue)', -12, 5, 20, 0), ('map', 'var(--val-cyan)', 8, 12, 52, 0.7), ('chat', 'var(--val-indigo)', -6, 5, 80, 1.3),
              ('send', 'var(--val-green)', 10, 95, 18, 0.35), ('play', '#0A0A0B', -8, 88, 55, 1.9), ('camera', 'var(--val-purple)', 6, 95, 82, 2.5)]
    float_tiles = ''.join(
        f'<span class="dm-tools-slot" style="--tile-x:{x}%;--tile-y:{y}%">'
        f'<span class="dm-float" style="--d:{delay}s">'
        f'<span class="dm-tools-tile" style="--tile-bg:{bg};--r:{rot}deg">{DM_ICONS[name]}</span>'
        f'</span></span>'
        for name, bg, rot, x, y, delay in floats)
    tools_html = ('<section class="dm-tools">'
                  '<span class="dm-tab is-top" aria-hidden="true"></span>'
                  '<span class="dm-tab is-bottom" aria-hidden="true"></span>'
                  f'<div class="dm-tools-float" aria-hidden="true">{float_tiles}</div>'
                  '<div class="dm-tools-inner">'
                  + pill('it.dm.tools.pill', 'Channels', 'නාලිකා')
                  + tx('h2', 'it.dm.tools.title', 'We work where your customers already are', 'ඔබේ ගනුදෙනුකරුවන් දැනටමත් සිටින තැන අපි වැඩ කරමු',
                       cls='grp-title font-sinhala-heading', extra='data-split data-split-scroll')
                  + tx('p', 'it.dm.tools.lead', 'Search, maps, social media and messaging, managed together so your business looks the same everywhere.',
                       'සෙවුම්, සිතියම්, සමාජ මාධ්‍ය සහ පණිවිඩ සේවා එකට කළමනාකරණය කරන නිසා ඔබේ ව්‍යාපාරය සෑම තැනකම එක ලෙස පෙනේ.',
                       cls='dm-tools-lead font-sinhala-body')
                  + '<div class="dm-actions">' + btn('contact.html', 'it.dm.tools.cta', 'Get started', 'ආරම්භ කරන්න') + '</div>'
                  '</div></section>')

    # ---- 9. One continuous dark band
    step_cards = ''.join(
        f'<article class="dm-step-card" data-reveal="up" data-reveal-delay="{80 * i}">'
        f'<span class="dm-step-tile" aria-hidden="true">{i + 1:02d}</span>'
        f'<span class="dm-step-tag"><span {T("it.dm.steps.step", "Step", "පියවර")}>Step</span> {i + 1:02d}</span>'
        + tx('h3', f'it.dm.steps.{i}.t', *t, cls='font-sinhala-heading')
        + tx('p', f'it.dm.steps.{i}.d', *d, cls='font-sinhala-body')
        + '</article>' for i, (t, d) in enumerate(DM_STEPS))
    steps_html = ('<section class="dm-steps">'
                  '<div class="dm-dark-head">'
                  + pill('it.dm.steps.pill', 'How we work', 'අප වැඩ කරන ආකාරය', dark=True)
                  + tx('h2', 'it.dm.steps.title', 'From first meeting to monthly results', 'පළමු හමුවේ සිට මාසික ප්‍රතිඵල දක්වා',
                       cls='grp-title font-sinhala-heading', extra='data-split data-split-scroll')
                  + '</div><div class="dm-steps-grid">' + step_cards + '</div></section>')

    stat_slides = [('06', '6', 'services managed by one team', 'එක් කණ්ඩායමක් කළමනාකරණය කරන සේවා'),
                   ('02', '2', 'languages, English and Sinhala', 'භාෂා, ඉංග්‍රීසි සහ සිංහල'),
                   ('04', '4', 'clear steps from first call to monthly report', 'පළමු ඇමතුමේ සිට මාසික වාර්තාව දක්වා පැහැදිලි පියවර')]
    slides = ''.join(
        f'<div class="dm-slide{" is-active" if i == 0 else ""}">'
        f'<div class="dm-stat-number">0<span class="dm-accent">{last}</span></div>'
        + tx('p', f'it.dm.stats.{i}', *copy, cls='dm-stat-caption font-sinhala-body')
        + '</div>' for i, (num, last, *copy) in enumerate(stat_slides))
    stats_html = ('<section class="dm-stats">'
                  + tx('p', 'it.dm.stats.lead', 'We keep it simple: a few clear numbers about how we work with you.',
                       'අපි දේවල් සරලව තබමු: අප ඔබ සමඟ වැඩ කරන ආකාරය ගැන පැහැදිලි සංඛ්‍යා කිහිපයක්.',
                       cls='dm-stats-lead font-sinhala-body')
                  + '<div class="dm-stats-right" data-dm-stats>'
                  + tx('span', 'it.dm.stats.kicker', 'AT A GLANCE', 'කෙටියෙන්', cls='grp-kicker font-sinhala-heading')
                  + f'<div class="dm-stats-stage" aria-live="polite">{slides}</div>'
                  '<div class="dm-stats-nav">'
                  f'<button type="button" class="dm-nav-btn" data-dm-prev {aria("it.dm.stats.prev", "Previous", "පෙර")}>{DM_ICONS["left"]}</button>'
                  f'<button type="button" class="dm-nav-btn" data-dm-next {aria("it.dm.stats.next", "Next", "ඊළඟ")}>{DM_ICONS["right"]}</button>'
                  '</div></div></section>')

    rows = ''.join(
        f'<li><button type="button" class="dm-ind-row{" is-active" if i == 0 else ""}" data-dm-row="{i}" aria-pressed="{"true" if i == 0 else "false"}">'
        + tx('span', f'it.dm.ind.{i}.t', *name, cls='dm-ind-title font-sinhala-heading')
        + tx('span', f'it.dm.ind.{i}.f', *focus, cls='dm-ind-focus font-sinhala-body')
        + f'<span class="dm-ind-arrow" aria-hidden="true">{DM_ICONS["chevron"]}</span>'
        + '</button></li>' for i, (icon, name, focus, desc) in enumerate(DM_INDUSTRIES))
    ind_slides = ''.join(
        f'<div class="dm-ind-slide{" is-active" if i == 0 else ""}" aria-hidden="{"false" if i == 0 else "true"}">'
        f'<span class="dm-ind-photo"><img src="assets/images/dm/dm-ind-{DM_IND_PHOTOS[i]}-960.webp" srcset="assets/images/dm/dm-ind-{DM_IND_PHOTOS[i]}-560.webp 560w, assets/images/dm/dm-ind-{DM_IND_PHOTOS[i]}-960.webp 960w" sizes="(max-width: 899px) 92vw, 520px" alt="" width="960" height="600" loading="lazy" decoding="async"></span>'
        f'<span class="dm-ind-icon" aria-hidden="true">{ICONS[icon]}</span>'
        + tx('p', f'it.dm.ind.{i}.d', *desc, cls='font-sinhala-body')
        + '</div>' for i, (icon, name, focus, desc) in enumerate(DM_INDUSTRIES))
    ind_html = ('<section class="dm-ind">'
                '<div class="dm-ind-head">'
                + pill('it.dm.ind.pill', 'Industries', 'කර්මාන්ත', dark=True)
                + tx('h2', 'it.dm.ind.title', 'Marketing for the businesses we know', 'අප හොඳින් දන්නා ව්‍යාපාර සඳහා අලෙවිකරණය',
                     cls='grp-title font-sinhala-heading', extra='data-split data-split-scroll')
                + '</div>'
                '<div class="dm-ind-grid" data-dm-ind>'
                '<div><ul class="dm-ind-list">' + rows + '</ul>'
                + '<p class="dm-ind-note font-sinhala-body"><span ' + T('it.dm.ind.note', 'Many of these businesses also run Citadel POS.', 'මෙම ව්‍යාපාර බොහොමයක් Citadel POS ද භාවිතා කරයි.') + '>Many of these businesses also run Citadel POS.</span>'
                ' <a href="pos.html" ' + T('it.dm.ind.noteLink', 'See Citadel POS', 'Citadel POS බලන්න') + '>See Citadel POS</a></p>'
                + '</div>'
                '<div class="dm-ind-panel" id="dm-ind-panel">'
                '<div class="dm-ind-frame">' + ind_slides + '</div>'
                '<p class="dm-ind-pager"><strong data-dm-pager-current>01</strong> / 04</p>'
                '</div></div></section>')

    dark_html = ('<div class="dm-dark" data-reveal="up">' + steps_html + stats_html + ind_html + '</div>')

    # ---- 10. FAQ
    faq_html = (
      '<section id="faq" class="dm-faq" data-reveal="up" aria-labelledby="dmFaqHeading">'
      + tx('h2', 'it.dm.faq.title', 'Frequently asked questions', 'නිතර අසන ප්‍රශ්න',
           cls='grp-title font-sinhala-heading', extra='id="dmFaqHeading"')
      + '<div class="dm-faq-list">'
      + ''.join('<details class="dm-faq-item"><summary class="dm-faq-q font-sinhala-heading">'
                + f'<span {T(f"it.dm.faq.{i}.q", *q)}>{e(q[0])}</span>'
                + '<span class="dm-faq-icon" aria-hidden="true"></span></summary>'
                + f'<p class="dm-faq-a font-sinhala-body" {T(f"it.dm.faq.{i}.a", *a)}>{e(a[0])}</p></details>'
                for i, (q, a) in enumerate(DM_FAQ))
      + '</div></section>')

    main = (hero_html + about_html + strip_html + hub_html + plans_html + addons_html
            + why_html + tools_html + dark_html + faq_html + IT_CTA())
    page('it/digital-marketing.html', 'it', 'digital-marketing',
         ('Digital Marketing | Citadel IT Solutions', 'ඩිජිටල් අලෙවිකරණය | Citadel IT Solutions'),
         'Digital marketing from Citadel IT Solutions: websites, social media, search, online advertising and content for businesses in Sri Lanka.',
         main, main_cls='dm-page', ld=IT_ORG,
         extra_css='\n  <link rel="stylesheet" href="css/dm.css" />',
         extra_js='\n  <script src="js/dm.js" defer></script>')

# ================================================================== IT INFRASTRUCTURE PAGE
# One page, eight sections, laid out after the owner's reference (framed light hero
# with an isometric network of glass tiles, a platforms strip, then the service detail).
# The hero illustration is one inline SVG drawn here, so it stays sharp at any size
# and costs no image download. Styles: css/infra.css. Script: js/infra.js.

INFRA_ICONS = {
 'support': ic('<path d="M4 13v-1a8 8 0 0 1 16 0v1"/><rect x="3" y="13" width="4" height="6" rx="1.6"/><rect x="17" y="13" width="4" height="6" rx="1.6"/><path d="M19 19c0 1.3-1.5 2-3.5 2H13"/>'),
 'wifi': ic('<path d="M2.8 9.2a13.4 13.4 0 0 1 18.4 0"/><path d="M5.9 12.6a8.8 8.8 0 0 1 12.2 0"/><path d="M9 16a4.2 4.2 0 0 1 6 0"/><circle cx="12" cy="19.3" r="1"/>'),
 'cloud': ic('<path d="M7.2 18.5h10.2a4.1 4.1 0 0 0 .6-8.2 6 6 0 0 0-11.5 1.6A3.3 3.3 0 0 0 7.2 18.5Z"/>'),
 'backup': ic('<ellipse cx="12" cy="6" rx="7" ry="2.6"/><path d="M5 6v6c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6V6"/><path d="M5 12v6c0 1.4 3.1 2.6 7 2.6s7-1.2 7-2.6v-6"/>'),
 'shield': ic('<path d="M12 3 5 5.8v5.4c0 4.5 3 8.1 7 9.8 4-1.7 7-5.3 7-9.8V5.8Z"/><path d="m9 12 2.2 2.2L15.4 10"/>'),
 'devices': ic('<rect x="2.8" y="4.5" width="13.5" height="10" rx="1.6"/><path d="M1.8 18h15.5"/><rect x="17.6" y="8" width="4.2" height="10.5" rx="1.2"/>'),
 'check': ic('<path d="m5 12.6 4.4 4.4L19 7.4"/>'),
 'down': ic('<path d="M12 5v13.5M6 13l6 6 6-6"/>'),
 'search': ic('<circle cx="11" cy="11" r="6.4"/><path d="m15.8 15.8 4.2 4.2"/>'),
 'wrench': ic('<path d="M14.7 6.3a4 4 0 0 0-5.4 5.1L4 16.7 7.3 20l5.3-5.3a4 4 0 0 0 5.1-5.4l-2.5 2.5-2.3-.6-.6-2.3Z"/>'),
 'cycle': ic('<path d="M20 11.5A8 8 0 0 0 5.6 6.8L4 8.4"/><path d="M4 4v4.4h4.4"/><path d="M4 12.5a8 8 0 0 0 14.4 4.7l1.6-1.6"/><path d="M20 20v-4.4h-4.4"/>'),
 'compass': ic('<circle cx="12" cy="12" r="8.4"/><path d="m15.6 8.4-2.2 5-5 2.2 2.2-5Z"/>'),
 'store': ic('<path d="M4 9.5 5.4 4h13.2L20 9.5"/><path d="M4 9.5a2.7 2.7 0 0 0 5.3 0 2.7 2.7 0 0 0 5.4 0 2.7 2.7 0 0 0 5.3 0"/><path d="M5.2 11.8V20h13.6v-8.2"/><path d="M10 20v-4.6h4V20"/>'),
}

# ---- hero illustration --------------------------------------------------------------
# Plane coordinates (u, v) are projected isometrically onto the screen:
#   x = X0 + (u - v) * 0.866,  y = Y0 + (u + v) * 0.5 - height
_ISO_X0, _ISO_Y0 = 600, 330
_ISO = f'matrix(0.866 0.5 -0.866 0.5 {_ISO_X0} {_ISO_Y0})'

def _iso_pt(u, v, h=0):
    return (_ISO_X0 + (u - v) * 0.866, _ISO_Y0 + (u + v) * 0.5 - h)

def _iso_uv(x, y):
    """Screen point (at height 0) back to plane coordinates."""
    dx, dy = (x - _ISO_X0) / 0.866, (y - _ISO_Y0) / 0.5
    return ((dx + dy) / 2, (dy - dx) / 2)

def _slab(u, v, size, h, thick, r, cls=''):
    """A rounded square slab lying on the plane, its top face at height h."""
    x, y = u - size / 2, v - size / 2
    out = []
    steps = max(2, int(thick / 1.5))
    for k in range(steps, 0, -1):  # the side: copies stacked from the bottom up
        dz = h - thick * k / steps
        c = 'if-edge' if k == steps else 'if-side'
        out.append(f'<rect class="{c}" transform="translate(0 {-dz:.1f}) {_ISO}" x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size}" rx="{r}"/>')
    out.append(f'<rect class="if-top{(" " + cls) if cls else ""}" transform="translate(0 {-h:.1f}) {_ISO}" x="{x:.1f}" y="{y:.1f}" width="{size}" height="{size}" rx="{r}"/>')
    return ''.join(out)

def _glow(u, v, size):
    x, y = _iso_pt(u, v)
    return f'<ellipse class="if-glow" cx="{x:.1f}" cy="{y + 6:.1f}" rx="{size * 0.95:.1f}" ry="{size * 0.55:.1f}"/>'

def _dots_grid(x, y, cols=3, rows=3, gap=14):
    return ''.join(f'<circle class="if-deco" cx="{x + c * gap}" cy="{y + r * gap}" r="2.4"/>' for r in range(rows) for c in range(cols))

# Satellite tiles: screen position of the tile centre, icon, float delay
_INFRA_SATS = [
    (238, 168, 'cloud', 0.0),
    (968, 150, 'shield', 1.4),
    (160, 412, 'backup', 2.6),
    (1046, 402, 'wifi', 0.8),
]

def _sized(svg):
    return svg.replace('<svg ', '<svg width="24" height="24" ', 1)

def infra_scene():
    lines, nodes, sats = [], [], []
    cu, cv = 0, 0
    for i, (sx, sy, icon, delay) in enumerate(_INFRA_SATS):
        su, sv = _iso_uv(sx, sy)
        # route: along u from the centre, then along v to the tile
        lines.append(f'M{cu:.1f} {cv:.1f}L{su:.1f} {cv:.1f}L{su:.1f} {sv:.1f}')
        nodes.append((su, cv))
        mid_u = (cu + su) / 2
        nodes.append((mid_u, cv))
    # extra circuit lines running off towards the edges (faded by the mask)
    extra = [(-60, -60, -60, -520), (60, 60, 520, 60), (-60, 60, -560, 60), (60, -60, 60, -500),
             (-130, -170, -470, -170), (150, 130, 150, 420), (-160, 140, -160, 430), (140, -160, 470, -160)]
    for u1, v1, u2, v2 in extra:
        lines.append(f'M{u1} {v1}L{u2} {v2}')
        nodes.append((u2 * 0.62 + u1 * 0.38, v2 * 0.62 + v1 * 0.38))
    line_paths = ''.join(f'<path d="{d}"/>' for d in lines)
    node_dots = ''.join(f'<circle cx="{u:.1f}" cy="{v:.1f}" r="4.5"/>' for u, v in nodes)

    for i, (sx, sy, icon, delay) in enumerate(_INFRA_SATS):
        su, sv = _iso_uv(sx, sy)
        ix, iy = _iso_pt(su, sv, 40)
        # each outer tile is its own small SVG, so its float runs on the compositor
        bx, by, bw, bh = sx - 130, sy - 118, 260, 214
        sats.append(
            f'<svg class="if-sat" style="--d:{delay}s;left:{bx / 12:.3f}%;top:{by / 5.6:.3f}%;width:{bw / 12:.3f}%" '
            f'viewBox="{bx:.0f} {by:.0f} {bw} {bh}" aria-hidden="true" focusable="false">'
            + _glow(su, sv, 96)
            + _slab(su, sv, 132, 14, 14, 26)
            + _slab(su, sv, 106, 30, 12, 22)
            + _slab(su, sv, 62, 40, 7, 14, 'is-key')
            + f'<g class="if-sat-icon" transform="translate({ix - 21:.1f} {iy - 34:.1f}) scale(1.75)">{_sized(INFRA_ICONS[icon])}</g>'
            + '</svg>')

    # centre stack with a dot matrix on its top face
    dots = []
    seed = 7
    for r in range(9):
        for c in range(9):
            seed = (seed * 1103515245 + 12345) & 0x7fffffff
            o = 0.25 + (seed % 100) / 100 * 0.75
            if (r + c) % 3 == 0 or seed % 5 == 0:
                o = min(1, o + 0.2)
            dots.append(f'<circle cx="{-64 + c * 16}" cy="{-64 + r * 16}" r="3.4" opacity="{o:.2f}"/>')
    centre = ('<g class="if-core">'
              + _glow(0, 0, 230)
              + _slab(0, 0, 270, 16, 16, 44)
              + _slab(0, 0, 232, 36, 16, 38)
              + _slab(0, 0, 190, 56, 14, 32)
              + _slab(0, 0, 156, 70, 10, 26, 'is-key')
              + f'<g class="if-matrix" transform="translate(0 -70) {_ISO}">{"".join(dots)}</g>'
              + '</g>')

    return ('<svg class="if-scene" viewBox="0 0 1200 560" preserveAspectRatio="xMidYMid meet" aria-hidden="true" focusable="false">'
            '<defs>'
            '<radialGradient id="ifGlowGrad"><stop offset="0" class="if-glow-a"/><stop offset="1" class="if-glow-b"/></radialGradient>'
            '<linearGradient id="ifFadeX" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".18" stop-color="#fff"/>'
            '<stop offset=".82" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>'
            '<radialGradient id="ifHole"><stop offset="0" stop-color="#000"/><stop offset=".72" stop-color="#000"/><stop offset="1" stop-color="#000" stop-opacity="0"/></radialGradient>'
            '<mask id="ifFade" maskUnits="userSpaceOnUse" x="0" y="0" width="1200" height="560"><rect width="1200" height="560" fill="url(#ifFadeX)"/>'
            '<ellipse cx="600" cy="40" rx="430" ry="250" fill="url(#ifHole)"/></mask>'
            '</defs>'
            f'<g mask="url(#ifFade)"><g class="if-lines" transform="{_ISO}">{line_paths}</g>'
            f'<g class="if-nodes" transform="{_ISO}">{node_dots}</g></g>'
            + _dots_grid(176, 250) + _dots_grid(1000, 262) + _dots_grid(300, 492)
            + centre + '</svg>' + ''.join(sats))

# ---- content -----------------------------------------------------------------------
INFRA_PLATFORMS = ['Microsoft 365', 'Google Workspace', 'Windows', 'macOS', 'Cloudflare']

INFRA_SERVICES = [  # icon, (en, si) title, (en, si) text
  ('support', ('IT support', 'IT සහාය'),
   ('One number to call when something stops working, with remote and on-site help.', 'යමක් ක්‍රියා නොකරන විට ඇමතීමට එක් අංකයක්, දුරස්ථ සහ ස්ථානීය සහාය සමඟ.')),
  ('wifi', ('Networks and Wi-Fi', 'ජාල සහ Wi-Fi'),
   ('Office networks, Wi-Fi, firewalls and internet connections.', 'කාර්යාල ජාල, Wi-Fi, ෆයර්වෝල් සහ අන්තර්ජාල සම්බන්ධතා.')),
  ('cloud', ('Cloud and email', 'වලාකුළ සහ ඊමේල්'),
   ('Microsoft 365, Google Workspace, company email and file sharing.', 'Microsoft 365, Google Workspace, සමාගම් ඊමේල් සහ ගොනු බෙදාගැනීම.')),
  ('backup', ('Backups', 'උපස්ථ'),
   ('Regular backups of important data, checked so they can be restored.', 'වැදගත් දත්තවල නිතිපතා උපස්ථ, නැවත ලබා ගත හැකි දැයි පරීක්ෂා කර.')),
  ('shield', ('Security', 'ආරක්ෂාව'),
   ('Antivirus, updates, user accounts and access, so your data stays protected.', 'ඔබේ දත්ත ආරක්ෂිතව පවතින සේ ප්‍රතිවයිරස, යාවත්කාලීන, පරිශීලක ගිණුම් සහ ප්‍රවේශය.')),
  ('devices', ('Devices', 'උපාංග'),
   ('Buying advice, setup and care for computers, printers and other equipment.', 'පරිගණක, මුද්‍රණ යන්ත්‍ර සහ වෙනත් උපකරණ සඳහා මිලදී ගැනීමේ උපදෙස්, සැකසීම සහ නඩත්තුව.')),
]

INFRA_STEPS = [  # icon, (en, si) title, (en, si) text
  ('search', ('Check', 'පරීක්ෂාව'), ('We list your devices, accounts and network and find the risks.', 'ඔබේ උපාංග, ගිණුම් සහ ජාලය ලැයිස්තුගත කර අවදානම් සොයා ගනිමු.')),
  ('wrench', ('Fix', 'නිවැරදි කිරීම'), ('We fix urgent problems first, then tidy up the rest.', 'හදිසි ගැටලු මුලින්ම විසඳා, ඉතිරිය පිළිවෙළට සකසමු.')),
  ('cycle', ('Manage', 'කළමනාකරණය'), ('We look after updates, backups and support every month.', 'සෑම මසකම යාවත්කාලීන, උපස්ථ සහ සහාය අපි බලාගනිමු.')),
  ('compass', ('Plan ahead', 'ඉදිරි සැලසුම'), ('We advise you on what to upgrade and when, before it fails.', 'අසාර්ථක වීමට පෙර කුමක් සහ කවදා යාවත්කාලීන කළ යුතුද යන්න අපි උපදෙස් දෙමු.')),
]

INFRA_MONTHLY = [  # (en, si) — what a managed client gets every month
  ('Updates installed on computers and servers', 'පරිගණක සහ සේවාදායකවල යාවත්කාලීන ස්ථාපනය'),
  ('Backups checked, with a test restore', 'පරීක්ෂණ ප්‍රතිසාධනයක් සමඟ උපස්ථ පරීක්ෂා කිරීම'),
  ('User accounts and access reviewed', 'පරිශීලක ගිණුම් සහ ප්‍රවේශය සමාලෝචනය'),
  ('Network, Wi-Fi and firewall looked over', 'ජාලය, Wi-Fi සහ ෆයර්වෝල් පරීක්ෂාව'),
  ('A short report and advice for next month', 'කෙටි වාර්තාවක් සහ ඊළඟ මාසය සඳහා උපදෙස්'),
]

INFRA_WAYS = [  # key, (en, si) name, (en, si) for, (en, si) items, featured
  dict(key='check', name=('IT health check', 'IT සෞඛ්‍ය පරීක්ෂාව'),
       sub=('A one-off look at where your IT stands today', 'ඔබේ IT අද පවතින තත්ත්වය පිළිබඳ එක් වරක පරීක්ෂාවක්'),
       items=[('List of your devices, accounts and network', 'ඔබේ උපාංග, ගිණුම් සහ ජාලයේ ලැයිස්තුව'),
              ('The risks we find, most urgent first', 'අප සොයාගන්නා අවදානම්, වඩාත් හදිසි ඒවා මුලින්'),
              ('A written plan you can keep', 'ඔබට තබා ගත හැකි ලිඛිත සැලැස්මක්')]),
  dict(key='managed', name=('Managed IT', 'කළමනාකරණය කළ IT'), badge=('Recommended', 'නිර්දේශිත'),
       sub=('We look after your IT every month', 'සෑම මසකම ඔබේ IT අපි රැකබලා ගනිමු'),
       items=[('Support by phone, WhatsApp and on site', 'දුරකථනය, WhatsApp සහ ස්ථානීය සහාය'),
              ('Updates, backups and security every month', 'සෑම මසකම යාවත්කාලීන, උපස්ථ සහ ආරක්ෂාව'),
              ('Cloud, email and user accounts managed', 'වලාකුළ, ඊමේල් සහ පරිශීලක ගිණුම් කළමනාකරණය'),
              ('A monthly report and advice', 'මාසික වාර්තාවක් සහ උපදෙස්')]),
  dict(key='projects', name=('Projects', 'ව්‍යාපෘති'),
       sub=('One-time work with a clear scope and price', 'පැහැදිලි විෂය පථයක් සහ මිලක් සහිත එක් වරක කාර්ය'),
       items=[('Setting up a new office or branch', 'නව කාර්යාලයක් හෝ ශාඛාවක් සැකසීම'),
              ('Network and Wi-Fi upgrades', 'ජාල සහ Wi-Fi වැඩිදියුණු කිරීම'),
              ('Moving email to Microsoft 365 or Google Workspace', 'ඊමේල් Microsoft 365 හෝ Google Workspace වෙත ගෙන යාම')]),
]

INFRA_FAQ = [  # (en, si) question, (en, si) answer
  (('Where do you work?', 'ඔබ සේවය කරන්නේ කොහේද?'),
   ('We are based in Colombo and help companies anywhere in Sri Lanka remotely. For on-site work, tell us where you are and we will confirm how we can visit.',
    'අප කොළඹ පිහිටා ඇති අතර ශ්‍රී ලංකාවේ ඕනෑම තැනක සමාගම්වලට දුරස්ථව උදව් කරමු. ස්ථානීය වැඩ සඳහා ඔබ සිටින තැන අපට කියන්න; අපට පැමිණිය හැකි ආකාරය අපි තහවුරු කරමු.')),
  (('Do we need to buy new equipment?', 'අපට නව උපකරණ මිලදී ගැනීමට සිදු වේද?'),
   ('Usually not. We start with what you already have and only suggest an upgrade when it is needed, with the reason and the cost.',
    'සාමාන්‍යයෙන් නැත. ඔබ සතුව ඇති දෙයින් අපි ආරම්භ කරන අතර, අවශ්‍ය වූ විට පමණක් හේතුව සහ වියදම සමඟ යාවත්කාලීන කිරීමක් යෝජනා කරමු.')),
  (('We already have an IT person. Can you still help?', 'අපට දැනටමත් IT නිලධාරියෙක් සිටී. ඔබට තවමත් උදව් කළ හැකිද?'),
   ('Yes. We can work alongside them, take on the jobs they do not have time for, and cover them when they are away.',
    'ඔව්. අපට ඔවුන් සමඟ එක්ව වැඩ කර, ඔවුන්ට කාලය නැති කාර්යයන් භාර ගෙන, ඔවුන් නොමැති විට ආවරණය කළ හැක.')),
  (('What happens when something breaks?', 'යමක් කැඩුණු විට කුමක් සිදු වේද?'),
   ('You call or message one number. We fix it remotely when we can, and arrange a visit when we cannot.',
    'ඔබ එක් අංකයකට අමතන්න හෝ පණිවිඩයක් එවන්න. හැකි විට අපි එය දුරස්ථව නිවැරදි කරන අතර, නොහැකි විට පැමිණීමක් සලසා දෙමු.')),
  (('How is the price worked out?', 'මිල තීරණය කරන්නේ කෙසේද?'),
   ('It depends on how many people, devices and locations you have. After the IT health check we give you a fixed monthly price.',
    'එය ඔබ සතු පුද්ගලයින්, උපාංග සහ ස්ථාන ගණන මත රඳා පවතී. IT සෞඛ්‍ය පරීක්ෂාවෙන් පසු අපි ඔබට ස්ථාවර මාසික මිලක් ලබා දෙමු.')),
  (('Who can see our data?', 'අපගේ දත්ත දැකිය හැක්කේ කාටද?'),
   ('We use only the access the work needs, through accounts you own, and we remove it whenever you ask.',
    'අපි කාර්යයට අවශ්‍ය ප්‍රවේශය පමණක්, ඔබට අයත් ගිණුම් හරහා භාවිත කරන අතර, ඔබ ඉල්ලන ඕනෑම විටෙක එය ඉවත් කරමු.')),
]

def build_infra():
    K = 'it.if'

    # ---- 1. Hero
    hero_html = (
      '<section id="top" class="if-hero" data-if-hero>'
      '<span class="if-rail is-left" aria-hidden="true"></span><span class="if-rail is-right" aria-hidden="true"></span>'
      '<div class="if-hero-inner">'
      + pill(f'{K}.hero.pill', 'All your IT. One team looking after it.', 'ඔබේ සියලු IT. රැකබලා ගන්නා එක් කණ්ඩායමක්.')
      + '<h1 class="if-hero-title font-sinhala-heading" id="pageHeading">'
      + tx('span', f'{K}.hero.l1', "Your Company's IT,", 'ඔබේ සමාගමේ IT,', cls='if-hero-line')
      + tx('span', f'{K}.hero.l2', 'Looked After', 'රැකබලා ගනු ලැබේ', cls='if-hero-line is-accent')
      + '</h1>'
      + tx('p', f'{K}.hero.lead', 'We manage the computers, networks, cloud accounts and security your business runs on, so problems are fixed and prevented.',
           'ඔබේ ව්‍යාපාරය රඳා පවතින පරිගණක, ජාල, වලාකුළු ගිණුම් සහ ආරක්ෂාව අපි කළමනාකරණය කරන නිසා ගැටලු විසඳී, වළක්වනු ලැබේ.',
           cls='if-hero-lead font-sinhala-body')
      + '<div class="if-actions">'
      + btn('contact.html', f'{K}.hero.cta1', 'Talk to us', 'අප සමඟ කතා කරන්න')
      + f'<a href="#how" class="grp-btn if-btn-soft"><span {T(f"{K}.hero.cta2", "See how it works", "එය ක්‍රියා කරන ආකාරය බලන්න")}>See how it works</span>'
        f'<span class="if-btn-dot" aria-hidden="true">{INFRA_ICONS["down"]}</span></a>'
      + '</div></div>'
      + f'<div class="if-hero-art">{infra_scene()}</div>'
      + '</section>')

    # ---- 2. Platforms strip
    strip_html = ('<div class="if-strip" data-reveal="up">'
                  '<p class="if-strip-label font-sinhala-body">'
                  + tx('span', f'{K}.strip.l1', 'We look after', 'අපි රැකබලා ගන්නේ')
                  + tx('strong', f'{K}.strip.l2', 'the tools you already use', 'ඔබ දැනටමත් භාවිත කරන මෙවලම්')
                  + '</p><ul class="if-strip-marks" role="list">'
                  + ''.join(f'<li>{p}</li>' for p in INFRA_PLATFORMS) + '</ul></div>')

    # ---- 3. What we manage
    cards = ''.join(
        f'<article class="if-card" data-reveal="up" data-reveal-delay="{60 * i}">'
        f'<span class="if-icon" aria-hidden="true">{INFRA_ICONS[icon]}</span>'
        + tx('h3', f'{K}.svc.{i}.t', *t, cls='font-sinhala-heading')
        + tx('p', f'{K}.svc.{i}.d', *d, cls='font-sinhala-body')
        + '</article>' for i, (icon, t, d) in enumerate(INFRA_SERVICES))
    manage_html = (
      '<section id="manage" class="if-manage" aria-labelledby="ifManageHeading">'
      '<div class="if-head" data-reveal="up">'
      + pill(f'{K}.manage.pill', 'What we manage', 'අප කළමනාකරණය කරන දේ')
      + tx('h2', f'{K}.manage.title', 'Every layer of your IT, in one place', 'ඔබේ IT හි සෑම ස්තරයක්ම, එකම තැනක',
           cls='grp-title font-sinhala-heading', extra='id="ifManageHeading"')
      + '</div>'
      '<div class="if-bento">'
      '<article class="if-photo" data-reveal="up">'
      '<img src="assets/images/infra/infra-rack-1184.webp" srcset="assets/images/infra/infra-rack-640.webp 640w, assets/images/infra/infra-rack-1184.webp 1184w" '
      'sizes="(max-width: 767px) 92vw, (max-width: 1099px) 92vw, 460px" alt="" width="1184" height="880" loading="lazy" decoding="async">'
      '<div class="if-photo-top"><span class="if-glass">'
      f'<span class="if-glass-icon" aria-hidden="true">{INFRA_ICONS["wifi"]}</span>'
      + tx('span', f'{K}.photo.chip', 'Networks, cabling and Wi-Fi', 'ජාල, රැහැන් සහ Wi-Fi')
      + '</span></div>'
      '<div class="if-photo-bottom">'
      + tx('h3', f'{K}.photo.t', 'Tidy networks that keep working.', 'නොනවත්වා ක්‍රියා කරන පිළිවෙළ ජාල.', cls='font-sinhala-heading')
      + tx('p', f'{K}.photo.d', 'Labelled, documented and set up so the next problem is quick to find.',
           'ඊළඟ ගැටලුව ඉක්මනින් සොයා ගත හැකි සේ ලේබල් කර, ලේඛනගත කර, සකසා ඇත.', cls='font-sinhala-body')
      + '</div></article>'
      + cards + '</div></section>')

    # ---- 4. How we take over your IT
    steps = ''.join(
        f'<li class="if-step" data-reveal="up" data-reveal-delay="{80 * i}">'
        f'<span class="if-step-tile" aria-hidden="true"><span class="if-step-num">{i + 1:02d}</span>{INFRA_ICONS[icon]}</span>'
        + tx('h3', f'{K}.steps.{i}.t', *t, cls='font-sinhala-heading')
        + tx('p', f'{K}.steps.{i}.d', *d, cls='font-sinhala-body')
        + '</li>' for i, (icon, t, d) in enumerate(INFRA_STEPS))
    how_html = (
      '<section id="how" class="if-how" aria-labelledby="ifHowHeading">'
      '<div class="if-head" data-reveal="up">'
      + pill(f'{K}.how.pill', 'How it works', 'එය ක්‍රියා කරන ආකාරය')
      + tx('h2', f'{K}.how.title', 'How we take over your IT', 'අප ඔබේ IT භාර ගන්නා ආකාරය',
           cls='grp-title font-sinhala-heading', extra='id="ifHowHeading"')
      + tx('p', f'{K}.how.lead', 'Four steps, starting with a clear picture of what you have today.',
           'ඔබ අද සතු දේ පිළිබඳ පැහැදිලි චිත්‍රයකින් ආරම්භ වන පියවර හතරක්.', cls='if-lead font-sinhala-body')
      + '</div><ol class="if-steps" role="list">' + steps + '</ol></section>')

    # ---- 5. Every month (dark band)
    monthly = ''.join(f'<li><span class="if-tick" aria-hidden="true">{INFRA_ICONS["check"]}</span><span {T(f"{K}.month.{i}", *m)}>{e(m[0])}</span></li>'
                      for i, m in enumerate(INFRA_MONTHLY))
    report_rows = ''.join(
        f'<li><span class="if-report-icon" aria-hidden="true">{INFRA_ICONS[icon]}</span>'
        + tx('span', f'{K}.report.{i}', *label, cls='if-report-label')
        + f'<span class="if-report-state" aria-hidden="true">{INFRA_ICONS["check"]}</span></li>'
        for i, (icon, label) in enumerate([('cycle', ('Updates', 'යාවත්කාලීන')), ('backup', ('Backups', 'උපස්ථ')),
                                          ('shield', ('Security', 'ආරක්ෂාව')), ('wifi', ('Network', 'ජාලය')),
                                          ('devices', ('Devices', 'උපාංග'))]))
    month_html = (
      '<section class="if-month" data-reveal="up" aria-labelledby="ifMonthHeading">'
      '<div class="if-month-copy">'
      + pill(f'{K}.month.pill', 'Every month', 'සෑම මසකම', dark=True)
      + tx('h2', f'{K}.month.title', 'Problems prevented, not just fixed', 'ගැටලු විසඳීම පමණක් නොව, වළක්වා ගැනීම',
           cls='grp-title font-sinhala-heading', extra='id="ifMonthHeading"')
      + tx('p', f'{K}.month.lead', 'Most IT trouble is avoidable. With Managed IT, these checks happen every month without you having to ask.',
           'බොහෝ IT ගැටලු වළක්වා ගත හැක. කළමනාකරණය කළ IT සමඟ, ඔබ ඉල්ලා සිටීමකින් තොරව සෑම මසකම මෙම පරීක්ෂාවන් සිදු වේ.',
           cls='if-month-lead font-sinhala-body')
      + f'<ul class="if-month-list" role="list">{monthly}</ul>'
      + '</div>'
      '<div class="if-report" aria-hidden="true">'
      '<div class="if-report-card">'
      '<div class="if-report-head">'
      + tx('span', f'{K}.report.title', 'Monthly IT report', 'මාසික IT වාර්තාව', cls='if-report-title')
      + tx('span', f'{K}.report.sub', 'Sample layout', 'නියැදි සැකැස්ම', cls='if-report-sub')
      + '</div>'
      f'<ul class="if-report-list">{report_rows}</ul>'
      '<div class="if-report-note">'
      + tx('span', f'{K}.report.next', 'Advice for next month', 'ඊළඟ මාසය සඳහා උපදෙස්', cls='if-report-next')
      + '<span class="if-report-bar"></span><span class="if-report-bar is-short"></span>'
      '</div></div></div>'
      '</section>')

    # ---- 6. Ways to work with us
    def way(w):
        k = f'{K}.ways.{w["key"]}'
        featured = bool(w.get('badge'))
        badge = (f'<span class="if-way-badge font-sinhala-heading" {T(k + ".badge", *w["badge"])}>{e(w["badge"][0])}</span>' if featured else '')
        items = ''.join(f'<li><span class="if-tick" aria-hidden="true">{INFRA_ICONS["check"]}</span><span {T(f"{k}.i{i}", *it)}>{e(it[0])}</span></li>'
                        for i, it in enumerate(w['items']))
        return (f'<article class="if-way{" is-featured" if featured else ""}" data-reveal="up">'
                + badge
                + tx('h3', k + '.name', *w['name'], cls='font-sinhala-heading')
                + tx('p', k + '.sub', *w['sub'], cls='if-way-sub font-sinhala-body')
                + f'<ul class="if-way-list" role="list">{items}</ul>'
                + '<div class="if-way-cta">'
                + btn('contact.html', f'{K}.ways.cta', 'Ask about this', 'මේ ගැන විමසන්න', kind='primary' if featured else 'outline')
                + '</div></article>')
    ways_html = (
      '<section id="ways" class="if-ways" aria-labelledby="ifWaysHeading">'
      '<div class="if-head" data-reveal="up">'
      + pill(f'{K}.ways.pill', 'Ways to work with us', 'අප සමඟ වැඩ කිරීමේ ක්‍රම')
      + tx('h2', f'{K}.ways.title', 'Start small or hand it all over', 'කුඩාවට අරඹන්න, නැතහොත් සියල්ල භාර දෙන්න',
           cls='grp-title font-sinhala-heading', extra='id="ifWaysHeading"')
      + '</div>'
      '<div class="if-ways-grid">' + ''.join(way(w) for w in INFRA_WAYS) + '</div>'
      + tx('p', f'{K}.ways.note', 'Every company is different, so we give you a fixed price after a short call and the IT health check.',
           'සෑම සමාගමක්ම වෙනස් බැවින්, කෙටි ඇමතුමකින් සහ IT සෞඛ්‍ය පරීක්ෂාවෙන් පසු අපි ඔබට ස්ථාවර මිලක් ලබා දෙමු.',
           cls='if-note font-sinhala-body')
      + '</section>')

    # ---- 7. Citadel POS band
    pos_html = (
      '<section class="if-pos" data-reveal="up">'
      '<div class="if-pos-media" aria-hidden="true">'
      '<img src="assets/images/dm/dm-ind-retail-960.webp" srcset="assets/images/dm/dm-ind-retail-560.webp 560w, assets/images/dm/dm-ind-retail-960.webp 960w" '
      'sizes="(max-width: 899px) 92vw, 560px" alt="" width="960" height="600" loading="lazy" decoding="async">'
      '</div><div class="if-pos-copy">'
      + pill(f'{K}.pos.pill', 'Citadel POS', 'Citadel POS', icon=INFRA_ICONS['store'])
      + tx('h2', f'{K}.pos.title', 'Running Citadel POS? We look after the IT around it too.', 'Citadel POS භාවිත කරනවාද? ඒ වටා ඇති IT ද අපි රැකබලා ගනිමු.',
           cls='grp-title font-sinhala-heading')
      + tx('p', f'{K}.pos.lead', 'The network, receipt printers, scanners and computers at your tills, looked after by the same team that set up your POS.',
           'ඔබේ ගෙවීම් කවුළුවල ජාලය, රිසිට්පත් මුද්‍රණ යන්ත්‍ර, ස්කෑනර් සහ පරිගණක, ඔබේ POS සැකසූ කණ්ඩායම විසින්ම රැකබලා ගනු ලැබේ.',
           cls='if-lead font-sinhala-body')
      + '<div class="if-actions is-left">' + btn('pos.html', f'{K}.pos.cta', 'See Citadel POS', 'Citadel POS බලන්න', kind='outline') + '</div>'
      + '</div></section>')

    # ---- 8. FAQ (reuses the Digital Marketing FAQ look, scoped here)
    faq_html = (
      '<section id="faq" class="if-faq" data-reveal="up" aria-labelledby="ifFaqHeading">'
      '<div class="if-head">'
      + pill(f'{K}.faq.pill', 'Questions', 'ප්‍රශ්න')
      + tx('h2', f'{K}.faq.title', 'Frequently asked questions', 'නිතර අසන ප්‍රශ්න', cls='grp-title font-sinhala-heading', extra='id="ifFaqHeading"')
      + '</div><div class="if-faq-list">'
      + ''.join('<details class="if-faq-item"><summary class="if-faq-q font-sinhala-heading">'
                + f'<span {T(f"{K}.faq.{i}.q", *q)}>{e(q[0])}</span>'
                + '<span class="if-faq-icon" aria-hidden="true"></span></summary>'
                + f'<p class="if-faq-a font-sinhala-body" {T(f"{K}.faq.{i}.a", *a)}>{e(a[0])}</p></details>'
                for i, (q, a) in enumerate(INFRA_FAQ))
      + '</div></section>')

    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q[0], "acceptedAnswer": {"@type": "Answer", "text": a[0]}} for q, a in INFRA_FAQ]}
    service_ld = {"@context": "https://schema.org", "@type": "Service", "name": "IT Infrastructure Management",
                  "serviceType": "Managed IT services", "provider": IT_ORG, "areaServed": {"@type": "Country", "name": "Sri Lanka"},
                  "url": IT + "/it-infrastructure"}

    main = (hero_html + strip_html + manage_html + how_html + month_html + ways_html + pos_html + faq_html + IT_CTA())
    page('it/it-infrastructure.html', 'it', 'it-infrastructure',
         ('IT Infrastructure Management | Citadel IT Solutions', 'IT යටිතල පහසුකම් කළමනාකරණය | Citadel IT Solutions'),
         'IT infrastructure management from Citadel IT Solutions: support, networks, cloud and email, backups, security and devices for companies in Sri Lanka.',
         main, main_cls='if-page', ld=[IT_ORG, service_ld, faq_ld],
         extra_css='\n  <link rel="stylesheet" href="css/infra.css" />',
         extra_js='\n  <script src="js/infra.js" defer></script>')

# ================================================================== AUTOMATION PAGE
# One page in seven parts, laid out after the owner's reference: a soft hero with floating
# task cards, three "fast and simple" cards, a six-card showcase of what we automate (each
# with a small working mock-up), one dark band with the project steps and industry examples,
# then FAQ and the shared contact strip. Styles in css/auto.css, behaviour in js/auto.js.
# Every visible string is registered here in English and Sinhala.
AU_ICONS = {
 'bolt': ic('<path d="M13 2.8 5 13.4h6.2L10.4 21.2 19 10.4h-6.2Z"/>'),
 'mail': ic('<rect x="3" y="5" width="18" height="14" rx="2.6"/><path d="m4 7.2 8 5.8 8-5.8"/>'),
 'check': ic('<path d="m5 12.6 4.4 4.4L19 7.4"/>'),
 'send': ic('<path d="M20.5 3.5 10.4 13.6"/><path d="M20.5 3.5 14.2 20.5l-3.8-6.9-6.9-3.8Z"/>'),
 'flow': ic('<rect x="3" y="3.5" width="7" height="7" rx="2"/><rect x="14" y="13.5" width="7" height="7" rx="2"/><path d="M6.5 10.5v3a2.5 2.5 0 0 0 2.5 2.5H14"/>'),
 'form': ic('<rect x="5" y="3" width="14" height="18" rx="2.6"/><path d="M9 8h6M9 12h6M9 16h3.5"/>'),
 'report': ic('<path d="M4 20V11M10 20V5M16 20v-6M21.5 20h-19"/>'),
 'bell': ic('<path d="M6 16.5V11a6 6 0 0 1 12 0v5.5l1.6 2H4.4Z"/><path d="M10 20.8a2.1 2.1 0 0 0 4 0"/>'),
 'link': ic('<path d="M10 14a4 4 0 0 0 5.7 0l3-3A4 4 0 0 0 13 5.3l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/>'),
 'tool': ic('<rect x="3" y="4" width="18" height="16" rx="2.6"/><path d="M3 9h18M8.5 9v11"/>'),
 'doc': ic('<path d="M7 3h7l5 5v13H7Z"/><path d="M14 3v5h5M10 13h6M10 17h4"/>'),
 'lock': ic('<rect x="5" y="11" width="14" height="10" rx="2.6"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/>'),
 'sync': ic('<path d="M20 11a8 8 0 0 0-14.3-4.6L4 8"/><path d="M4 4v4h4"/><path d="M4 13a8 8 0 0 0 14.3 4.6L20 16"/><path d="M20 20v-4h-4"/>'),
 'clip': ic('<path d="m20 11.5-7.8 7.8a5 5 0 0 1-7-7l8.3-8.4a3.3 3.3 0 0 1 4.7 4.7l-8.3 8.3a1.7 1.7 0 0 1-2.4-2.4l7.6-7.6"/>'),
 'arrow': ic('<path d="M5 12h14M13 6l6 6-6 6"/>'),
 'down': ic('<path d="M12 5v13.5M6 13l6 6 6-6"/>'),
 'chat': ic('<path d="M20 12a8 8 0 0 1-11.7 7.1L4 20.5l1.4-4.1A8 8 0 1 1 20 12Z"/>'),
 'phone': ic('<rect x="7" y="2.8" width="10" height="18.4" rx="2.4"/><path d="M11 18h2"/>'),
}

def au_pill(key, en, si, dark=False):
    return (f'<span class="au-pill{" is-dark" if dark else ""}"><span class="au-pill-dot" aria-hidden="true"></span>'
            f'<span {T(key, en, si)}>{e(en)}</span></span>')

def au_t(key, en, si, cls=''):
    return tx('span', key, en, si, cls=cls)

def au_heading(tag, key, before, hi, after='', cls='', hid=''):
    # A heading with one highlighted phrase. Each part is its own translated element,
    # so a language switch can never remove the highlight.
    idattr = f' id="{hid}"' if hid else ''
    out = f'<{tag} class="au-head-title font-sinhala-heading {cls}"{idattr}>'
    if before:
        out += au_t(key + '.a', *before, cls='au-line') + ' '
    out += '<span class="au-line">' + au_t(key + '.hi', *hi, cls='au-hi')
    if after:
        out += ' ' + au_t(key + '.b', *after)
    out += f'</span></{tag}>'
    return out

AU_SHOW = [  # key, icon, (en, si) title, (en, si) text, wide
  ('approve', 'flow', ('Approvals that move on their own', 'තනිවම ඉදිරියට යන අනුමැතීන්'),
   ('Requests, approvals and hand-offs go to the right person at the right time, with a record of every step.',
    'ඉල්ලීම්, අනුමැතීන් සහ භාරදීම් නියම වේලාවට නියම පුද්ගලයා වෙත යයි. සෑම පියවරකම වාර්තාවක් ද ඉතිරි වේ.'), True),
  ('entry', 'form', ('Data entry without retyping', 'නැවත ටයිප් නොකර දත්ත ඇතුළත් කිරීම'),
   ('Details from invoices, forms and emails go into your spreadsheets and systems by themselves.',
    'ඉන්වොයිස්, ආකෘති සහ ඊමේල්වල තොරතුරු තනිවම ඔබේ පැතුරුම්පත් සහ පද්ධති වෙත යයි.'), False),
  ('reports', 'report', ('Reports that build themselves', 'තනිවම සැකසෙන වාර්තා'),
   ('Sales, stock and cash reports are put together and sent to you on time, every day.',
    'විකුණුම්, තොග සහ මුදල් වාර්තා සෑම දිනකම සකස් වී නියමිත වේලාවට ඔබට ලැබේ.'), False),
  ('connect', 'link', ('Systems that talk to each other', 'එකිනෙක සම්බන්ධ වන පද්ධති'),
   ('We link your POS, accounts, website and other tools, so a sale or an order is entered once and shared everywhere.',
    'ඔබේ POS, ගිණුම්, වෙබ් අඩවිය සහ වෙනත් මෙවලම් අපි සම්බන්ධ කරන නිසා විකුණුමක් හෝ ඇණවුමක් එක් වරක් ඇතුළත් කළ විට සෑම තැනටම යයි.'), True),
  ('notify', 'bell', ('Messages that send themselves', 'තනිවම යැවෙන පණිවිඩ'),
   ('Order updates, payment receipts and reminders reach staff and customers by WhatsApp, SMS or email.',
    'ඇණවුම් යාවත්කාලීන, ගෙවීම් රිසිට්පත් සහ සිහිකැඳවීම් WhatsApp, SMS හෝ ඊමේල් මගින් කාර්ය මණ්ඩලයට සහ ගනුදෙනුකරුවන්ට ලැබේ.'), True),
  ('tools', 'tool', ('Simple tools made for you', 'ඔබ වෙනුවෙන්ම සැදූ සරල මෙවලම්'),
   ('When off-the-shelf software does not fit a job, we build a small, simple tool that does.',
    'සාමාන්‍ය මෘදුකාංගයක් කාර්යයකට නොගැළපෙන විට, එයට ගැළපෙන කුඩා සරල මෙවලමක් අපි සාදමු.'), False),
]

AU_STEPS = [
  (('Map', 'සිතියම්ගත කිරීම'), ('We sit with your team and map how the work is done today.', 'අද වැඩ කරන ආකාරය සිතියම්ගත කිරීමට අපි ඔබේ කණ්ඩායම සමඟ වාඩි වෙමු.')),
  (('Choose', 'තෝරා ගැනීම'), ('We pick the tasks where automation saves the most time.', 'ස්වයංක්‍රීයකරණයෙන් වැඩිම කාලයක් ඉතිරි වන කාර්යයන් අපි තෝරා ගනිමු.')),
  (('Build and test', 'ගොඩනැගීම සහ පරීක්ෂාව'), ('We build the automation and test it with real examples before switching it on.', 'ස්වයංක්‍රීයකරණය ගොඩනගා, ක්‍රියාත්මක කිරීමට පෙර සැබෑ උදාහරණ සමඟ පරීක්ෂා කරමු.')),
  (('Hand over and support', 'භාරදීම සහ සහාය'), ('We train your team and keep it running as your business changes.', 'ඔබේ කණ්ඩායම පුහුණු කර, ඔබේ ව්‍යාපාරය වෙනස් වන විට එය ක්‍රියාත්මකව තබා ගනිමු.')),
]

AU_INDUSTRIES = [  # photo, (en, si) name, [(en, si) example x3]
  ('retail', ('Retail shops', 'සිල්ලර වෙළඳසැල්'),
   [('Low-stock alerts on the owner\'s phone', 'හිමිකරුගේ දුරකථනයට අඩු තොග දැනුම්දීම්'),
    ('Supplier orders drafted from what sold', 'විකිණුණු දේ අනුව සැපයුම්කරු ඇණවුම් කෙටුම්පත් කිරීම'),
    ('Receipts and offers sent on WhatsApp', 'රිසිට්පත් සහ දීමනා WhatsApp මගින් යැවීම')]),
  ('supermarket', ('Supermarkets', 'සුපිරි වෙළඳසැල්'),
   [('Price changes sent to every till at once', 'මිල වෙනස්කම් සියලු කවුන්ටර වෙත එකවර යැවීම'),
    ('A daily sales and stock report before opening', 'විවෘත කිරීමට පෙර දෛනික විකුණුම් සහ තොග වාර්තාවක්'),
    ('Supplier invoices entered into the accounts', 'සැපයුම්කරු ඉන්වොයිස් ගිණුම්වලට ඇතුළත් කිරීම')]),
  ('restaurant', ('Restaurants and cafes', 'අවන්හල් සහ කැෆේ'),
   [('Phone and online orders sent to the kitchen', 'දුරකථන සහ මාර්ගගත ඇණවුම් මුළුතැන්ගෙට යැවීම'),
    ('Ingredient stock reduced from each recipe', 'එක් එක් වට්ටෝරුව අනුව අමුද්‍රව්‍ය තොග අඩු කිරීම'),
    ('An end-of-day cash-up report for the owner', 'හිමිකරුට දිනය අවසානයේ මුදල් වාර්තාවක්')]),
  ('pharmacy', ('Pharmacies', 'ෆාමසි'),
   [('Expiry alerts before stock goes out of date', 'තොග කල් ඉකුත් වීමට පෙර දැනුම්දීම්'),
    ('Reorders for fast-moving medicines', 'ඉක්මනින් විකිණෙන ඖෂධ නැවත ඇණවුම් කිරීම'),
    ('Refill reminders for regular customers', 'නිත්‍ය ගනුදෙනුකරුවන්ට නැවත ලබා ගැනීමේ සිහිකැඳවීම්')]),
]

AU_FAQ = [
  (('Do we need to buy new software?', 'අපට නව මෘදුකාංග මිලදී ගැනීමට අවශ්‍යද?'),
   ('Usually not. We start with the tools you already use, such as your POS, spreadsheets, email and WhatsApp, and connect them. If something is missing, we build a simple tool for it.',
    'සාමාන්‍යයෙන් නැත. ඔබ දැනටමත් භාවිතා කරන POS, පැතුරුම්පත්, ඊමේල් සහ WhatsApp වැනි මෙවලම්වලින් ආරම්භ කර අපි ඒවා සම්බන්ධ කරමු. යමක් අඩු නම්, ඒ සඳහා සරල මෙවලමක් සාදමු.')),
  (('How long does a project take?', 'ව්‍යාපෘතියකට කොපමණ කාලයක් ගතවේද?'),
   ('It depends on the size of the work. A single report or alert is quicker than a full approval workflow. We agree the timeline with you in the written proposal before we start.',
    'එය වැඩෙහි ප්‍රමාණය මත රඳා පවතී. සම්පූර්ණ අනුමැති ක්‍රියාවලියකට වඩා තනි වාර්තාවක් හෝ දැනුම්දීමක් ඉක්මන්ය. ආරම්භ කිරීමට පෙර ලිඛිත යෝජනාවේදී කාල රාමුව ඔබ සමඟ එකඟ වෙමු.')),
  (('How much does it cost?', 'එහි වියදම කොපමණද?'),
   ('Each project is priced once we understand the work. You get a written proposal with the price before anything is built.',
    'වැඩ තේරුම් ගත් පසු එක් එක් ව්‍යාපෘතියට මිල නියම කෙරේ. කිසිවක් ගොඩනැගීමට පෙර මිල සහිත ලිඛිත යෝජනාවක් ඔබට ලැබේ.')),
  (('Can you connect it to Citadel POS?', 'එය Citadel POS සමඟ සම්බන්ධ කළ හැකිද?'),
   ('Yes. Citadel POS is our own product, so we can link its sales, stock and customer records to your reports, accounts and messages.',
    'ඔව්. Citadel POS අපගේම නිෂ්පාදනයක් නිසා එහි විකුණුම්, තොග සහ ගනුදෙනුකරු වාර්තා ඔබේ වාර්තා, ගිණුම් සහ පණිවිඩ සමඟ සම්බන්ධ කළ හැක.')),
  (('What happens if something stops working?', 'යමක් ක්‍රියා නොකළොත් කුමක් සිදුවේද?'),
   ('We support every automation we build. Call or WhatsApp us and we will fix it, and we update it as your business changes.',
    'අප සාදන සෑම ස්වයංක්‍රීයකරණයකටම අපි සහාය දෙමු. අපට ඇමතුමක් හෝ WhatsApp පණිවිඩයක් එවන්න, අපි එය නිවැරදි කරමු. ඔබේ ව්‍යාපාරය වෙනස් වන විට එයද යාවත්කාලීන කරමු.')),
  (('Will automation replace my staff?', 'ස්වයංක්‍රීයකරණය මගේ කාර්ය මණ්ඩලය වෙනුවට පත් වේද?'),
   ('No. It takes over repeated typing and checking, so your team has more time for customers and for the work that needs a person.',
    'නැත. එය නැවත නැවත කරන ටයිප් කිරීම් සහ පරීක්ෂා කිරීම් භාර ගන්නා නිසා ඔබේ කණ්ඩායමට ගනුදෙනුකරුවන් සඳහා සහ මිනිසෙකු අවශ්‍ය වැඩ සඳහා වැඩි කාලයක් ලැබේ.')),
]

def au_bars(*widths):
    return ''.join(f'<i class="au-bar" style="--w:{w}%"></i>' for w in widths)

def au_hero_floats():
    k = 'it.au.hero.fl'
    mail_rows = ''.join(f'<span class="au-mailrow"><span class="au-ico-sq">{AU_ICONS["mail"]}</span><span class="au-bars">{au_bars(w1, w2)}</span></span>'
                        for w1, w2 in [(70, 46), (84, 52), (62, 38)])
    order_rows = ''.join(
        f'<li><span class="au-dot-ico is-{c}">{AU_ICONS[ico]}</span>' + au_t(f'{k}.order.{i}', *t) + '</li>'
        for i, (c, ico, t) in enumerate([('blue', 'doc', ('Invoice created', 'ඉන්වොයිසිය සෑදිණි')),
                                         ('green', 'chat', ('Receipt sent on WhatsApp', 'රිසිට්පත WhatsApp මගින් යැවිණි')),
                                         ('amber', 'report', ('Stock updated', 'තොග යාවත්කාලීන විය'))]))
    alerts = ''.join(
        f'<span class="au-alert"><span class="au-alert-dot is-{c}"></span>' + au_t(f'{k}.alert.{i}', *t) + '</span>'
        for i, (c, t) in enumerate([('amber', ('Low stock: rice 5 kg', 'අඩු තොග: සහල් 5 kg')),
                                    ('green', ('Payment received', 'ගෙවීම ලැබිණි')),
                                    ('blue', ('Leave request approved', 'නිවාඩු ඉල්ලීම අනුමතයි'))]))
    report = ('<span class="au-win"><span class="au-win-top"><i></i><i></i><i></i></span>'
              + au_t(f'{k}.report', 'Daily sales report', 'දෛනික විකුණුම් වාර්තාව', cls='au-win-title')
              + '<span class="au-win-chart"><i style="--h:42%"></i><i style="--h:64%"></i><i style="--h:50%"></i><i style="--h:86%"></i><i style="--h:70%"></i></span>'
              + f'<span class="au-bars">{au_bars(88, 64, 76)}</span></span>')
    return (
      '<div class="au-hero-floats" aria-hidden="true">'
      f'<div class="au-fl au-fl-1"><div class="au-bob" style="--d:0s">{mail_rows}</div></div>'
      '<div class="au-fl au-fl-2"><div class="au-bob" style="--d:1.2s"><div class="au-order">'
      + au_t(f'{k}.order.t', 'New order #1042', 'නව ඇණවුම #1042', cls='au-order-title')
      + f'<ul>{order_rows}</ul>'
      + f'<span class="au-sent-chip">{AU_ICONS["check"]}' + au_t(f'{k}.sent', 'Done', 'අවසන්') + '</span>'
      '</div></div></div>'
      f'<div class="au-fl au-fl-3"><div class="au-bob" style="--d:.6s">{report}</div></div>'
      f'<div class="au-fl au-fl-4"><div class="au-bob" style="--d:1.8s"><span class="au-plane-btn">{AU_ICONS["send"]}</span></div></div>'
      f'<div class="au-fl au-fl-5"><div class="au-bob" style="--d:2.4s"><div class="au-alerts">{alerts}</div></div></div>'
      '<svg class="au-trail au-trail-r" viewBox="0 0 220 120" fill="none"><path d="M6 112c30-6 52-30 40-48-10-15-34-2-22 14 16 22 78 10 120-40" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-dasharray="4 6"/>'
      '<path d="M178 30l26-18-8 30-7-9-11-3Z" fill="currentColor"/></svg>'
      '<svg class="au-trail au-trail-l" viewBox="0 0 160 90" fill="none"><path d="M4 70c26 10 50 6 60-12 9-17-8-28-18-16-12 15 14 34 48 30 20-2 40-14 60-32" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
      '</div>')

def au_silk():
    # Static drawn "fabric" folds behind the hero: a few large gradient shapes, no blur filters.
    return ('<svg class="au-silk" viewBox="0 0 1400 800" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
            '<defs>'
            '<linearGradient id="auS1" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="var(--au-silk-hi)"/><stop offset="1" stop-color="var(--au-silk-hi)" stop-opacity="0"/></linearGradient>'
            '<linearGradient id="auS2" x1="1" y1="0" x2="0" y2="1"><stop offset="0" stop-color="var(--au-silk-lo)"/><stop offset="1" stop-color="var(--au-silk-lo)" stop-opacity="0"/></linearGradient>'
            '<linearGradient id="auS3" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="var(--au-silk-hi)" stop-opacity=".9"/><stop offset=".6" stop-color="var(--au-silk-hi)" stop-opacity="0"/></linearGradient>'
            '</defs>'
            '<path d="M-40 120C220 40 380 260 640 210S1040 20 1460 120V-40H-40Z" fill="url(#auS1)"/>'
            '<path d="M-40 360C180 250 420 470 700 400s420-260 760-150V40C1120 0 960 220 700 260S240 140-40 230Z" fill="url(#auS2)"/>'
            '<path d="M-40 640c260-120 520 60 760-40s420-200 740-120v360H-40Z" fill="url(#auS3)"/>'
            '<path d="M-40 520c240-90 470 90 760 10s460-210 740-140" stroke="var(--au-silk-line)" stroke-width="2" fill="none"/>'
            '<path d="M-40 250c250-80 420 120 700 60s470-190 780-110" stroke="var(--au-silk-line)" stroke-width="2" fill="none"/>'
            '</svg>')

def au_trio_art(kind):
    k = f'it.au.trio.{kind}'
    if kind == 'tools':
        rows = ''.join(f'<li><span>{e(name)}</span><span class="au-switch{" is-on" if on else ""}"><i></i></span></li>'
                       for name, on in [('Citadel POS', True), ('Google Sheets', True), ('WhatsApp Business', True), ('Email', False)])
        return ('<div class="au-panel au-panel-tools">'
                + au_t(f'{k}.head', 'Connected to', 'සම්බන්ධිතයි', cls='au-panel-head')
                + f'<ul class="au-switches">{rows}</ul></div>')
    if kind == 'easy':
        tags = ''.join(f'<span class="au-tag is-{c}">' + au_t(f'{k}.tag.{i}', *t) + '</span>'
                       for i, (c, t) in enumerate([('green', ('Approved', 'අනුමතයි')), ('amber', ('In review', 'සමාලෝචනයේ')), ('blue', ('Sent', 'යැවිණි'))]))
        return ('<div class="au-doc-wrap"><div class="au-panel au-panel-doc">'
                f'<span class="au-panel-head"><span class="au-ico-inline">{AU_ICONS["doc"]}</span>'
                + au_t(f'{k}.doc', 'Purchase request', 'මිලදී ගැනීමේ ඉල්ලීම') + '</span>'
                + f'<span class="au-bars">{au_bars(92, 74, 84, 58, 70)}</span></div>'
                + f'<div class="au-tags">{tags}</div></div>')
    rows = ''.join(f'<li><span class="au-box is-on">{AU_ICONS["check"]}</span>' + au_t(f'{k}.f{i}', *t) + '</li>'
                   for i, t in enumerate([('NIC number', 'ජා.හැ. අංකය'), ('Address', 'ලිපිනය'), ('Bank account', 'බැංකු ගිණුම')]))
    return ('<div class="au-priv">'
            '<div class="au-panel au-panel-list">' + au_t(f'{k}.list', 'Customer details', 'ගනුදෙනුකරු තොරතුරු', cls='au-panel-head')
            + f'<ul class="au-checks">{rows}</ul></div>'
            '<div class="au-panel au-panel-mask">'
            + f'<span class="au-panel-head"><span class="au-ico-inline">{AU_ICONS["lock"]}</span>' + au_t(f'{k}.mask', 'Hidden', 'සඟවා ඇත') + '</span>'
            '<span class="au-mask">&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;V</span>'
            '<span class="au-mask">&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;&bull;</span>'
            '<span class="au-mask">&bull;&bull;&bull;&bull; &bull;&bull;&bull;&bull; 4821</span>'
            '</div></div>')

def au_mock(kind):
    k = f'it.au.show.{kind}.m'
    if kind == 'approve':
        return ('<div class="au-mock au-m-approve" data-au-seq>'
                '<div class="au-req">'
                f'<span class="au-req-ico">{AU_ICONS["doc"]}</span>'
                '<span class="au-req-text">' + au_t(f'{k}.title', 'Purchase request', 'මිලදී ගැනීමේ ඉල්ලීම', cls='au-strong')
                + au_t(f'{k}.item', 'Printer paper, 40 boxes', 'මුද්‍රණ කඩදාසි, පෙට්ටි 40', cls='au-sub') + '</span>'
                '<span class="au-req-amt">Rs 48,500</span></div>'
                '<div class="au-thread">'
                '<div class="au-msg"><span class="au-av is-a" aria-hidden="true">SM</span><div>'
                + au_t(f'{k}.from', 'Store manager', 'ගබඩා කළමනාකරු', cls='au-strong')
                + au_t(f'{k}.ask', 'Please approve. We need it by Friday.', 'කරුණාකර අනුමත කරන්න. සිකුරාදා වන විට අවශ්‍යයි.', cls='au-sub')
                + '</div></div>'
                '<div class="au-msg is-reply"><span class="au-av is-b" aria-hidden="true">AC</span><div>'
                + au_t(f'{k}.to', 'Accounts', 'ගිණුම් අංශය', cls='au-strong')
                + au_t(f'{k}.ok', 'Approved. Order sent to the supplier.', 'අනුමතයි. ඇණවුම සැපයුම්කරුට යැවිණි.', cls='au-sub')
                + '</div>'
                + f'<span class="au-ok">{AU_ICONS["check"]}' + au_t(f'{k}.badge', 'Approved', 'අනුමතයි') + '</span>'
                '</div></div></div>')
    if kind == 'entry':
        fields = [(('Supplier', 'සැපයුම්කරු'), ('Paper supplier', 'කඩදාසි සැපයුම්කරු')), (('Invoice no.', 'ඉන්වොයිස් අංකය'), ('INV-2291', 'INV-2291')),
                  (('Amount', 'මුදල'), ('Rs 48,500', 'Rs 48,500')), (('Due', 'ගෙවිය යුතු'), ('In 30 days', 'දින 30කින්'))]
        rows = ''.join(f'<li style="--i:{i}">' + au_t(f'{k}.l{i}', *lab, cls='au-field-l')
                       + '<span class="au-field-v">' + au_t(f'{k}.v{i}', *val) + '</span></li>' for i, (lab, val) in enumerate(fields))
        return ('<div class="au-mock au-m-entry" data-au-seq>'
                f'<span class="au-attach"><span class="au-ico-inline">{AU_ICONS["clip"]}</span>supplier-invoice.pdf</span>'
                f'<span class="au-flow-arrow">{AU_ICONS["down"]}</span>'
                f'<ul class="au-fields">{rows}</ul></div>')
    if kind == 'reports':
        steps_ = [('Collecting sales from 3 branches', 'ශාඛා 3කින් විකුණුම් එකතු කරමින්'), ('Counting stock', 'තොග ගණනය කරමින්'),
                  ('Building the PDF', 'PDF එක සකසමින්'), ('Sending to the owner', 'හිමිකරුට යවමින්')]
        rows = ''.join(f'<li style="--i:{i}"><span class="au-tick">{AU_ICONS["check"]}</span>' + au_t(f'{k}.s{i}', *s) + '</li>'
                       for i, s in enumerate(steps_))
        return ('<div class="au-mock au-m-reports" data-au-seq>'
                '<div class="au-rep-head">' + au_t(f'{k}.title', 'Daily report', 'දෛනික වාර්තාව', cls='au-strong')
                + '<span class="au-time">6:00 PM</span></div>'
                f'<ul class="au-steps-list">{rows}</ul></div>')
    if kind == 'connect':
        data = [(('Item', 'භාණ්ඩය'), ('Rice 5 kg', 'සහල් 5 kg')), (('Qty', 'ප්‍රමාණය'), ('2', '2')),
                (('Total', 'එකතුව'), ('Rs 3,960', 'Rs 3,960')), (('Customer', 'ගනුදෙනුකරු'), ('Account 118', 'ගිණුම 118'))]
        rows = ''.join('<li>' + au_t(f'{k}.d{i}', *a, cls='au-field-l') + au_t(f'{k}.dv{i}', *b) + '</li>' for i, (a, b) in enumerate(data))
        dests = (f'<li style="--i:0"><span>Citadel POS</span><span class="au-box is-on">{AU_ICONS["check"]}</span></li>'
                 + f'<li style="--i:1">' + au_t(f'{k}.dest1', 'Accounts', 'ගිණුම්') + f'<span class="au-box is-on">{AU_ICONS["check"]}</span></li>'
                 + f'<li style="--i:2">' + au_t(f'{k}.dest2', 'Website', 'වෙබ් අඩවිය') + f'<span class="au-box is-on">{AU_ICONS["check"]}</span></li>')
        return ('<div class="au-mock au-m-connect" data-au-seq>'
                '<div class="au-con-src">'
                f'<span class="au-mini-doc"><span class="au-ico-inline">{AU_ICONS["doc"]}</span>' + au_t(f'{k}.sale', 'Sale #1042', 'විකුණුම #1042') + '</span>'
                f'<span class="au-sync"><span class="au-sync-ico">{AU_ICONS["sync"]}</span>' + au_t(f'{k}.sync', 'Syncing', 'සමමුහුර්ත වෙමින්') + '</span>'
                '</div>'
                '<div class="au-panel au-con-data">' + au_t(f'{k}.key', 'Key details', 'ප්‍රධාන තොරතුරු', cls='au-panel-head')
                + f'<ul class="au-kv">{rows}</ul></div>'
                '<div class="au-panel au-con-dest">' + au_t(f'{k}.to', 'Sending to', 'යවන්නේ', cls='au-panel-head')
                + f'<ul class="au-dests">{dests}</ul></div>'
                '</div>')
    if kind == 'notify':
        chips = ''.join(f'<span class="au-chan">{e(n)}</span>' for n in ['WhatsApp', 'SMS', 'Email'])
        return ('<div class="au-mock au-m-notify" data-au-seq>'
                '<div class="au-phone">'
                f'<span class="au-phone-head"><span class="au-ico-inline">{AU_ICONS["chat"]}</span>' + au_t(f'{k}.head', 'Customer messages', 'ගනුදෙනුකරු පණිවිඩ') + '</span>'
                '<span class="au-bubble" style="--i:0">' + au_t(f'{k}.b0', 'Your order #1042 is ready for pickup.', 'ඔබේ ඇණවුම #1042 රැගෙන යාමට සූදානම්.') + '</span>'
                '<span class="au-bubble" style="--i:1">' + au_t(f'{k}.b1', 'Payment of Rs 12,400 received. Thank you!', 'Rs 12,400 ක ගෙවීම ලැබිණි. ස්තූතියි!') + '</span>'
                '<span class="au-bubble is-staff" style="--i:2">' + au_t(f'{k}.b2', 'Reminder: delivery to Kandy branch at 3 PM.', 'සිහිකැඳවීම: ප.ව. 3ට මහනුවර ශාඛාවට බෙදාහැරීම.') + '</span>'
                '</div>'
                f'<div class="au-chans">{chips}</div></div>')
    cols = [(('To do', 'කළ යුතු'), 2), (('Doing', 'කරමින්'), 1), (('Done', 'අවසන්'), 2)]
    board = ''.join('<div class="au-col">' + au_t(f'{k}.c{i}', *name, cls='au-col-head')
                    + ''.join(f'<span class="au-card-mini{" is-done" if i == 2 else ""}">{au_bars(80, 50)}</span>' for _ in range(n))
                    + '</div>' for i, (name, n) in enumerate(cols))
    return ('<div class="au-mock au-m-tools">'
            '<div class="au-panel au-board-wrap">' + au_t(f'{k}.title', 'Delivery jobs', 'බෙදාහැරීමේ කාර්යයන්', cls='au-panel-head')
            + f'<div class="au-board">{board}</div></div></div>')

def build_auto():
    # ---- 1. Hero
    hero_html = (
      '<section id="top" class="au-hero">'
      + au_silk() + au_hero_floats()
      + '<div class="au-hero-inner">'
      '<span class="au-hero-badge" aria-hidden="true">'
      '<svg class="au-cloud is-l" viewBox="0 0 64 28" fill="none"><path d="M10 25h44a9 9 0 0 0 0-18 13 13 0 0 0-24-3A10 10 0 0 0 10 25Z" stroke="currentColor" stroke-width="1.6"/></svg>'
      f'<span class="au-badge-core">{AU_ICONS["bolt"]}</span>'
      '<svg class="au-cloud is-r" viewBox="0 0 64 28" fill="none"><path d="M10 25h44a9 9 0 0 0 0-18 13 13 0 0 0-24-3A10 10 0 0 0 10 25Z" stroke="currentColor" stroke-width="1.6"/></svg>'
      '</span>'
      + au_pill('it.au.hero.pill', 'Business Automation', 'ව්‍යාපාර ස්වයංක්‍රීයකරණය')
      + '<h1 class="au-hero-title font-sinhala-heading" id="pageHeading">'
      + au_t('it.au.hero.l1', 'Type it once.', 'එක් වරක් ඇතුළත් කරන්න.', cls='au-line') + ' '
      + '<span class="au-line">' + au_t('it.au.hero.hi', 'Automate', 'ඉතිරිය', cls='au-hi') + ' '
      + au_t('it.au.hero.l2', 'the rest.', 'ස්වයංක්‍රීයව කෙරේ.') + '</span>'
      + '</h1>'
      + tx('p', 'it.au.hero.lead',
           'We find the repeated work in your company, such as approvals, data entry, reports and messages, and set it to run on its own. Your team gets back to customers.',
           'අනුමැතීන්, දත්ත ඇතුළත් කිරීම්, වාර්තා සහ පණිවිඩ වැනි ඔබේ සමාගමේ නැවත නැවත කරන වැඩ සොයාගෙන අපි ඒවා තනිවම ක්‍රියාත්මක වන ලෙස සකසමු. ඔබේ කණ්ඩායමට නැවතත් ගනුදෙනුකරුවන් කෙරෙහි අවධානය යොමු කළ හැක.',
           cls='au-hero-lead font-sinhala-body')
      + '<div class="au-actions">'
      + btn('contact.html', 'it.au.hero.cta1', 'Talk to us', 'අප සමඟ කතා කරන්න')
      + f'<a href="#what" class="grp-btn au-btn-soft"><span {T("it.au.hero.cta2", "See what we automate", "අප ස්වයංක්‍රීය කරන දේ බලන්න")}>See what we automate</span>{ARROW}</a>'
      + '</div></div></section>')

    # ---- 2. Fast, simple and connected
    trio = [('tools', ('Works with the tools you have', 'ඔබ සතු මෙවලම් සමඟ ක්‍රියා කරයි'),
             ('We connect your POS, spreadsheets, email and WhatsApp instead of replacing them.', 'ඔබේ POS, පැතුරුම්පත්, ඊමේල් සහ WhatsApp ඉවත් නොකර අපි ඒවා සම්බන්ධ කරමු.')),
            ('easy', ('Nothing new to learn', 'අලුතින් ඉගෙන ගැනීමට දෙයක් නැත'),
             ('Work arrives where your staff already look: email, WhatsApp or one simple screen.', 'ඔබේ කාර්ය මණ්ඩලය දැනටමත් බලන තැනට වැඩ ලැබේ: ඊමේල්, WhatsApp හෝ එක් සරල තිරයක්.')),
            ('private', ('Your information stays private', 'ඔබේ තොරතුරු පෞද්ගලිකව පවතී'),
             ('Each person sees only what their job needs, and you can remove our access at any time.', 'සෑම කෙනෙකුටම පෙනෙන්නේ ඔවුන්ගේ කාර්යයට අවශ්‍ය දේ පමණි. ඔබට ඕනෑම වේලාවක අපගේ ප්‍රවේශය ඉවත් කළ හැක.'))]
    trio_cards = ''.join(
        f'<article class="au-tcard" data-reveal="up" data-reveal-delay="{90 * i}">'
        f'<div class="au-tcard-art" aria-hidden="true">{au_trio_art(kind)}</div>'
        + tx('h3', f'it.au.trio.{kind}.t', *t, cls='font-sinhala-heading')
        + tx('p', f'it.au.trio.{kind}.d', *d, cls='font-sinhala-body')
        + '</article>' for i, (kind, t, d) in enumerate(trio))
    fast_html = (
      '<section id="what" class="au-fast" aria-labelledby="auFastHeading">'
      '<div class="au-fast-head" data-reveal="up">'
      '<div>' + au_pill('it.au.fast.pill', 'Why it works', 'එය සාර්ථක වන්නේ ඇයි')
      + au_heading('h2', 'it.au.fast.title', ('Fast, simple and', 'වේගවත්, සරල සහ'), ('connected', 'සම්බන්ධිතයි'), hid='auFastHeading')
      + '</div>'
      '<svg class="au-fast-art" viewBox="0 0 320 200" fill="none" aria-hidden="true">'
      '<ellipse cx="170" cy="118" rx="132" ry="72" fill="var(--au-blob)"/>'
      '<path d="M76 112h52M196 112h40" stroke="var(--accent-blue)" stroke-width="2" stroke-dasharray="4 6" stroke-linecap="round"/>'
      '<rect x="30" y="86" width="52" height="52" rx="14" fill="var(--card-bg)" stroke="var(--border-strong)"/>'
      '<path d="M42 102h28v20H42zM42 103l14 10 14-10" stroke="var(--text-primary)" stroke-width="2" stroke-linejoin="round"/>'
      '<rect x="132" y="76" width="68" height="72" rx="20" fill="var(--accent-blue)"/>'
      '<path d="M169 92l-15 20h12l-2 18 16-21h-12Z" fill="#fff"/>'
      '<rect x="240" y="86" width="52" height="52" rx="14" fill="var(--card-bg)" stroke="var(--border-strong)"/>'
      '<path d="M254 112l8 8 16-16" stroke="#059669" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>'
      '<rect x="206" y="22" width="92" height="40" rx="14" fill="var(--card-bg)" stroke="var(--border-strong)"/>'
      '<path d="M222 62l-6 12 16-12" fill="var(--card-bg)" stroke="var(--border-strong)"/>'
      '<rect x="220" y="35" width="52" height="5" rx="2.5" fill="var(--text-primary)" opacity=".75"/><rect x="220" y="46" width="34" height="5" rx="2.5" fill="var(--text-muted)" opacity=".5"/>'
      '<circle cx="62" cy="40" r="5" fill="var(--accent-blue)" opacity=".35"/><circle cx="120" cy="176" r="4" fill="var(--accent-blue)" opacity=".3"/>'
      '</svg></div>'
      f'<div class="au-trio">{trio_cards}</div></section>')

    # ---- 3. What we automate: grey band, six cards with mock-ups
    cards = ''
    for i, (key, icon, t, d, wide) in enumerate(AU_SHOW):
        cards += (f'<article class="au-card{" is-wide" if wide else ""}" data-reveal="up" data-reveal-delay="{60 * (i % 2)}">'
                  f'<div class="au-card-top"><span class="au-card-ico" aria-hidden="true">{AU_ICONS[icon]}</span>'
                  + tx('h3', f'it.au.show.{key}.t', *t, cls='font-sinhala-heading') + '</div>'
                  f'<div class="au-mock-wrap" aria-hidden="true">{au_mock(key)}</div>'
                  + tx('p', f'it.au.show.{key}.d', *d, cls='font-sinhala-body')
                  + '</article>')
    show_html = (
      '<section id="automate" class="au-show" aria-labelledby="auShowHeading">'
      '<div class="au-show-floats" aria-hidden="true">'
      f'<div class="au-fl au-fl-s1"><div class="au-bob" style="--d:.4s"><span class="au-mailrow is-card"><span class="au-ico-sq">{AU_ICONS["mail"]}</span><span class="au-bars">{au_bars(80, 50)}</span></span></div></div>'
      f'<div class="au-fl au-fl-s2"><div class="au-bob" style="--d:1.4s"><span class="au-check-tile">{AU_ICONS["check"]}</span></div></div>'
      '<svg class="au-trail au-trail-s" viewBox="0 0 160 90" fill="none"><path d="M4 8c30 6 40 30 26 44-12 12-30-2-16-14 20-16 60 4 74 40" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>'
      '</div>'
      '<div class="au-show-head" data-reveal="up">'
      + au_pill('it.au.show.pill', 'What we automate', 'අප ස්වයංක්‍රීය කරන දේ')
      + au_heading('h2', 'it.au.show.title', ('Your office that', 'තනිවම ක්‍රියා කරන'), ('runs itself', 'ඔබේ කාර්යාලය'), hid='auShowHeading')
      + tx('p', 'it.au.show.lead',
           'Many companies still copy the same details between forms, spreadsheets and chats every day. We take those jobs off your team\'s desk.',
           'බොහෝ සමාගම් තවමත් සෑම දිනකම එකම තොරතුරු ආකෘති, පැතුරුම්පත් සහ චැට් අතර පිටපත් කරයි. අපි එම වැඩ ඔබේ කණ්ඩායමේ මේසයෙන් ඉවත් කරමු.',
           cls='au-lead font-sinhala-body')
      + '</div>'
      f'<div class="au-grid" data-au-live>{cards}</div></section>')

    # ---- 4. Dark band: steps + industry examples
    step_cards = ''.join(
        f'<li class="au-step" data-reveal="up" data-reveal-delay="{80 * i}">'
        f'<span class="au-step-num" aria-hidden="true">{i + 1:02d}</span>'
        + tx('h3', f'it.au.steps.{i}.t', *t, cls='font-sinhala-heading')
        + tx('p', f'it.au.steps.{i}.d', *d, cls='font-sinhala-body')
        + '</li>' for i, (t, d) in enumerate(AU_STEPS))
    steps_html = ('<section class="au-steps" aria-labelledby="auStepsHeading">'
                  '<div class="au-dark-head">'
                  + au_pill('it.au.steps.pill', 'How it works', 'එය ක්‍රියා කරන ආකාරය', dark=True)
                  + tx('h2', 'it.au.steps.title', 'How an automation project runs', 'ස්වයංක්‍රීයකරණ ව්‍යාපෘතියක් ක්‍රියාත්මක වන ආකාරය',
                       cls='grp-title font-sinhala-heading', extra='id="auStepsHeading"')
                  + '</div>'
                  f'<ol class="au-steps-grid" role="list">{step_cards}</ol></section>')

    tabs = ''.join(
        f'<button type="button" class="au-tab{" is-active" if i == 0 else ""}" role="tab" id="auTab{i}" aria-controls="auPanel{i}" '
        f'aria-selected="{"true" if i == 0 else "false"}" tabindex="{0 if i == 0 else -1}">'
        + au_t(f'it.au.ind.{i}.t', *name, cls='font-sinhala-heading')
        + f'<span class="au-tab-arrow" aria-hidden="true">{AU_ICONS["arrow"]}</span></button>'
        for i, (photo, name, ex) in enumerate(AU_INDUSTRIES))
    panels = ''.join(
        f'<div class="au-ind-panel{" is-active" if i == 0 else ""}" role="tabpanel" id="auPanel{i}" aria-labelledby="auTab{i}">'
        f'<span class="au-ind-photo"><img src="assets/images/dm/dm-ind-{photo}-960.webp" srcset="assets/images/dm/dm-ind-{photo}-560.webp 560w, assets/images/dm/dm-ind-{photo}-960.webp 960w" sizes="(max-width: 899px) 92vw, 560px" alt="" width="960" height="600" loading="lazy" decoding="async"></span>'
        '<ul class="au-ind-list" role="list">'
        + ''.join(f'<li><span class="au-tick is-on" aria-hidden="true">{AU_ICONS["check"]}</span>' + au_t(f'it.au.ind.{i}.e{j}', *x, cls='font-sinhala-body') + '</li>'
                  for j, x in enumerate(ex))
        + '</ul></div>' for i, (photo, name, ex) in enumerate(AU_INDUSTRIES))
    ind_html = ('<section class="au-ind" aria-labelledby="auIndHeading">'
                '<div class="au-dark-head">'
                + au_pill('it.au.ind.pill', 'Examples', 'උදාහරණ', dark=True)
                + tx('h2', 'it.au.ind.title', 'What it looks like in your business', 'ඔබේ ව්‍යාපාරයේදී එය පෙනෙන ආකාරය',
                     cls='grp-title font-sinhala-heading', extra='id="auIndHeading"')
                + '</div>'
                '<div class="au-ind-grid" data-au-tabs>'
                '<div><div class="au-tabs" role="tablist" aria-orientation="vertical" ' + aria('it.au.ind.tabs', 'Industries', 'කර්මාන්ත') + '>' + tabs + '</div>'
                + '<p class="au-ind-note font-sinhala-body"><span ' + T('it.au.ind.note', 'These are examples. We look at your own work first.', 'මේවා උදාහරණ පමණි. අපි මුලින්ම ඔබේම වැඩ දෙස බලමු.')
                + '>These are examples. We look at your own work first.</span> <a href="pos.html" '
                + T('it.au.ind.noteLink', 'Using Citadel POS?', 'Citadel POS භාවිතා කරනවාද?') + '>Using Citadel POS?</a></p></div>'
                f'<div class="au-ind-stage">{panels}</div>'
                '</div></section>')
    dark_html = '<div class="au-dark" data-reveal="up">' + steps_html + ind_html + '</div>'

    # ---- 5. FAQ
    faq_html = (
      '<section id="faq" class="au-faq" data-reveal="up" aria-labelledby="auFaqHeading">'
      '<svg class="au-faq-art" viewBox="0 0 150 110" fill="none" aria-hidden="true">'
      '<rect x="8" y="30" width="96" height="64" rx="16" fill="var(--card-bg)" stroke="var(--text-primary)" stroke-width="2"/>'
      '<path d="M30 94l-8 14 22-14" fill="var(--card-bg)" stroke="var(--text-primary)" stroke-width="2" stroke-linejoin="round"/>'
      '<rect x="22" y="44" width="16" height="16" rx="4" fill="var(--accent-blue)"/><path d="M26 52l3 3 6-6" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>'
      '<rect x="46" y="48" width="44" height="6" rx="3" fill="var(--text-primary)" opacity=".7"/>'
      '<rect x="22" y="68" width="16" height="16" rx="4" fill="var(--accent-blue)" opacity=".85"/><path d="M26 72l8 8M34 72l-8 8" stroke="#fff" stroke-width="2" stroke-linecap="round"/>'
      '<rect x="46" y="72" width="34" height="6" rx="3" fill="var(--text-primary)" opacity=".45"/>'
      '<circle cx="118" cy="26" r="20" fill="var(--card-bg)" stroke="var(--text-primary)" stroke-width="2"/>'
      '<path d="M112 21a6 6 0 1 1 8 5.6c-1.5.6-2 1.6-2 3.2" stroke="var(--text-primary)" stroke-width="2" stroke-linecap="round"/><circle cx="118" cy="35" r="1.6" fill="var(--text-primary)"/>'
      '<path d="M104 40l-4 8 10-5" fill="var(--card-bg)" stroke="var(--text-primary)" stroke-width="2" stroke-linejoin="round"/>'
      '</svg>'
      + au_heading('h2', 'it.au.faq.title', ('Frequently asked', 'නිතර අසන'), ('questions', 'ප්‍රශ්න'), cls='is-center', hid='auFaqHeading')
      + '<div class="au-faq-list">'
      + ''.join('<details class="au-faq-item"><summary class="au-faq-q font-sinhala-heading">'
                + f'<span {T(f"it.au.faq.{i}.q", *q)}>{e(q[0])}</span>'
                + '<span class="au-faq-icon" aria-hidden="true"></span></summary>'
                + f'<p class="au-faq-a font-sinhala-body" {T(f"it.au.faq.{i}.a", *a)}>{e(a[0])}</p></details>'
                for i, (q, a) in enumerate(AU_FAQ))
      + '</div></section>')

    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q[0], "acceptedAnswer": {"@type": "Answer", "text": a[0]}} for q, a in AU_FAQ]}

    main = hero_html + fast_html + show_html + dark_html + faq_html + IT_CTA()
    page('it/automation.html', 'it', 'automation',
         ('Business Automation | Citadel IT Solutions', 'ව්‍යාපාර ස්වයංක්‍රීයකරණය | Citadel IT Solutions'),
         'Business automation from Citadel IT Solutions: automating workflows, approvals, data entry, reports and notifications for companies in Sri Lanka.',
         main, main_cls='au-page', ld=IT_ORG,
         extra_css='\n  <link rel="stylesheet" href="css/auto.css" />',
         extra_js='\n  <script src="js/auto.js" defer></script>',
         head_extra='\n  <link rel="preload" as="font" type="font/woff2" href="assets/fonts/inter-tight-600.woff2" crossorigin />'
                    + '\n  <script type="application/ld+json">' + json.dumps(faq_ld, ensure_ascii=False) + '</script>')


def build_it():
    cap = '<div class="cap-grid">' + ''.join(
        f'<a href="{href}" class="cap-card{" is-lead" if k == "pos" else ""}">'
        + photo(f'service/{k}', '(max-width: 600px) 100vw, (max-width: 1023px) 50vw, 340px', cls='cap-photo', tag='div') + tx('span', f'it.svc.{k}.by', *by, cls='cap-by')
        + tx('h3', f'it.svc.{k}.t', *t, cls='font-sinhala-heading') + tx('p', f'it.svc.{k}.d', *d, cls='font-sinhala-body')
        + f'<span class="cap-link" aria-hidden="true">{ARROW}</span></a>' for k, href, t, by, d in SERVICES) + '</div>'
    pos_split = split('it.home.pos', ('CITADEL POS', 'CITADEL POS'), ('One POS system, set up for your industry', 'ඔබේ කර්මාන්තයට සකසන එක් POS පද්ධතියක්'),
        ('Every client runs the same Citadel POS. Our team switches on the features your industry needs, installs it and looks after it.',
         'සෑම ගනුදෙනුකරුවෙක්ම එකම Citadel POS භාවිතා කරයි. ඔබේ කර්මාන්තයට අවශ්‍ය විශේෂාංග අපගේ කණ්ඩායම සක්‍රිය කර, ස්ථාපනය කර, රැකබලා ගනී.'),
        [('Retail shops', 'සිල්ලර වෙළඳසැල්'), ('Supermarkets', 'සුපිරි වෙළඳසැල්'), ('Restaurants and cafes', 'අවන්හල් සහ කැෆේ'), ('Pharmacies', 'ෆාමසි')],
        btn('pos.html', 'it.home.pos.cta', 'Explore Citadel POS', 'Citadel POS ගවේෂණය කරන්න'),
        [(('Keeps selling when the power or internet goes', 'විදුලිය හෝ අන්තර්ජාලය නැති වූ විටත් විකුණුම් කරගෙන යයි'), ('Bills, printing and the cash drawer keep working offline.', 'බිල්පත්, මුද්‍රණය සහ මුදල් ලාච්චුව නොබැඳි ලෙස ක්‍රියා කරයි.')),
         (('Your numbers on your phone', 'ඔබේ දුරකථනයෙන් ඔබේ සංඛ්‍යා'), ('Owners see sales and customer balances from anywhere.', 'හිමිකරුවන්ට ඕනෑම තැනක සිට විකුණුම් සහ ගනුදෙනුකරුවන්ගේ ශේෂ බැලිය හැක.')),
         (('Set up and supported by Citadel', 'Citadel විසින් සකසා සහාය දෙයි'), ('Only our staff change a shop\'s setup, so every install stays correct.', 'වෙළඳසැලක සැකසුම් වෙනස් කරන්නේ අපගේ කාර්ය මණ්ඩලය පමණක් නිසා සෑම ස්ථාපනයක්ම නිවැරදිව පවතී.'))])
    main = (home_hero('it.home.hero', ('CITADEL IT SOLUTIONS · A CITADEL TRIAD COMPANY', 'CITADEL IT SOLUTIONS · CITADEL TRIAD සමාගමක්'),
              ('Technology that runs your business.', 'ඔබේ ව්‍යාපාරය ක්‍රියාත්මක කරන තාක්ෂණය.'),
              ('We build and run the systems Sri Lankan businesses depend on, starting with Citadel POS, our point-of-sale system.',
               'ශ්‍රී ලාංකේය ව්‍යාපාර රඳා පවතින පද්ධති අපි ගොඩනගා පවත්වාගෙන යන්නෙමු. ඒ අතරින් පළමුවැන්න අපගේ විකුණුම් පද්ධතිය වන Citadel POS යි.'),
              btn('pos.html', 'it.home.hero.cta1', 'Explore Citadel POS', 'Citadel POS ගවේෂණය කරන්න') + btn('contact.html', 'it.home.hero.cta2', 'Talk to us', 'අප සමඟ කතා කරන්න', kind='ghost'))
        + section(head_block('it.home.svc', ('WHAT WE DO', 'අප කරන දේ'), ('Four ways we help businesses', 'අප ව්‍යාපාරවලට උදව් කරන ක්‍රම හතරක්'), None) + cap, cls='home-section')
        + pos_split
        + hw_strip('it.home.hw', cls='home-section')
        + section(head_block('it.home.how', ('HOW WE WORK', 'අප වැඩ කරන ආකාරය'), ('A clear process from first call to long-term support', 'පළමු ඇමතුමේ සිට දිගුකාලීන සහාය දක්වා පැහැදිලි ක්‍රියාවලියක්'), None,
              row_btn=btn('how-we-work.html', 'it.home.how.more', 'How we work', 'අප වැඩ කරන ආකාරය', kind='outline')) + steps('it.how', HOW), cls='home-section')
        + GROUP_NOTE() + IT_CTA())
    page('it/index.html', 'it', 'it-home', ('Citadel IT Solutions | Citadel POS and Business Technology, Sri Lanka', 'Citadel IT Solutions | Citadel POS සහ ව්‍යාපාර තාක්ෂණය, ශ්‍රී ලංකාව'),
         'Citadel IT Solutions, a Citadel Triad company in Colombo: Citadel POS, digital marketing, business automation and IT infrastructure management.',
         main, main_cls='home-page', ld=IT_ORG, extra_css='\n  <link rel="stylesheet" href="css/shop.css" />')

    # ---- POS: the owner's interactive page (3D POS scene, product mock-up, plans), ported from Citadel-Triad-Org/citadel-triad-web.
    # Body lives in scripts/pages/it-pos.body.html; its text lives under "posx" in js/pos-i18n.js.
    page('it/pos.html', 'it', 'pos', ('Citadel POS | Point of Sale by Citadel IT Solutions', 'Citadel POS | Citadel IT Solutions විසින් විකුණුම් පද්ධතිය'),
         'Citadel POS is a point-of-sale system for retail shops, supermarkets, restaurants and pharmacies in Sri Lanka, set up, installed and supported by Citadel IT Solutions.',
         open('scripts/pages/it-pos.body.html').read().replace('    </main>', '      <div class="pos-faq-wrap">' + hw_strip('it.poshw', cls='grp-section hw-strip-pos') + pos_faq_html() + '</div>\n    </main>', 1),
         ld=[IT_ORG, pos_app_ld(), faq_ld(POS_FAQ), crumbs_ld([('Home', IT + '/'), ('Citadel POS', IT + '/pos')])], raw_body=True,
         extra_css='\n  <link rel="stylesheet" href="css/pos.css" />\n  <link rel="stylesheet" href="css/industry.css" />\n  <link rel="stylesheet" href="css/shop.css" />', extra_js='\n  <script src="js/pos.js" defer></script>',
         pre_js='\n  <script src="js/pos-i18n.js" defer></script>',
         head_extra='\n  <link rel="preload" as="script" href="assets/vendor/three.min.js" />')

    build_dm()

    build_auto()

    build_infra()

    # ---- Industries
    main = (hero('it.indp.hero', ('INDUSTRIES', 'කර්මාන්ත'), ('Built for the businesses we serve.', 'අප සේවය කරන ව්‍යාපාර සඳහා ගොඩනගා ඇත.'),
                 ('Citadel POS has modules for each trade: weighing for supermarkets and fresh food, size grids for clothing and shoes, tables and kitchen tickets for cafes and restaurants, batches and prescriptions for pharmacies, IMEI and warranty for phone shops, appointments for salons and dry days for wine stores. Our marketing, automation and IT services work for companies of any kind.',
                  'Citadel POS සෑම ව්‍යාපාරයකටම මොඩියුල ඇත: සුපිරි වෙළඳසැල් සහ නැවුම් ආහාර සඳහා කිරීම, ඇඳුම් සහ පාවහන් සඳහා ප්‍රමාණ ජාලක, කැෆේ සහ අවන්හල් සඳහා මේස සහ මුළුතැන්ගෙයි ටිකට්, ෆාමසි සඳහා කාණ්ඩ සහ බෙහෙත් වට්ටෝරු, දුරකථන වෙළඳසැල් සඳහා IMEI සහ වගකීම, සැලෝන් සඳහා වෙන්කිරීම් සහ වයින් ස්ටෝර්ස් සඳහා වියළි දින. අපගේ අලෙවිකරණ, ස්වයංක්‍රීයකරණ සහ IT සේවා ඕනෑම වර්ගයක සමාගම් සඳහා ක්‍රියා කරයි.'))
        + section(head_block('it.indp.pos', ('CITADEL POS', 'CITADEL POS'), ('Industries Citadel POS is set up for', 'Citadel POS සකසා ඇති කර්මාන්ත'),
              ('Each industry gets the core system plus the modules it needs. Pick yours to see how it works.', 'සෑම කර්මාන්තයකටම මූලික පද්ධතිය සහ එයට අවශ්‍ය මොඩියුල ලැබේ. එය ක්‍රියා කරන ආකාරය බැලීමට ඔබේ ව්‍යාපාරය තෝරන්න.')) + industry_hub_cards('it.ind2hub'))
        + section(head_block('it.indp.other', ('OTHER SERVICES', 'වෙනත් සේවා'), ('For every kind of company', 'සෑම වර්ගයකම සමාගම් සඳහා'),
              ('Digital marketing, business automation and IT infrastructure management are not tied to one industry. Tell us about your business and we will tell you how we can help.',
               'ඩිජිටල් අලෙවිකරණය, ව්‍යාපාර ස්වයංක්‍රීයකරණය සහ IT යටිතල පහසුකම් කළමනාකරණය එක් කර්මාන්තයකට සීමා නොවේ. ඔබේ ව්‍යාපාරය ගැන අපට කියන්න. අපට උදව් කළ හැකි ආකාරය අපි කියන්නෙමු.'))
              + '<div class="grp-companies">' + ''.join(
                  card(f'it.indp.svc.{k}', href, None, None, '', t, d, link=('Learn more', 'තව දැනගන්න'), pic=f'service/{k}')
                  for k, href, t, by, d in SERVICES if k != 'pos') + '</div>')
        + IT_CTA())
    page('it/industries.html', 'it', 'industries', ('Industries | Citadel IT Solutions', 'කර්මාන්ත | Citadel IT Solutions'),
         'Citadel POS for 16 trades in Sri Lanka: supermarkets, grocery, vegetable and meat shops, hardware, bookshops, wholesale, clothing, shoes, cafes, restaurants, bakeries, wine stores, pharmacies, salons, phone and electronics shops.', main,
         ld=[IT_ORG, crumbs_ld([('Home', IT + '/'), ('Industries', IT + '/industries')])],
         extra_css='\n  <link rel="stylesheet" href="css/industry.css" />')
    build_industry_pages()
    build_hardware()

    # ---- How we work
    main = (hero('it.howp.hero', ('HOW WE WORK', 'අප වැඩ කරන ආකාරය'), ('Clear steps, no surprises.', 'පැහැදිලි පියවර, අනපේක්ෂිත දේ නැත.'),
                 ('Every project at Citadel IT Solutions follows the same four steps, whether it is a POS install, a website or an IT takeover.',
                  'POS ස්ථාපනයක්, වෙබ් අඩවියක් හෝ IT භාරගැනීමක් වුවද, Citadel IT Solutions හි සෑම ව්‍යාපෘතියක්ම එකම පියවර හතර අනුගමනය කරයි.'))
        + section(head_block('it.howp.steps', ('OUR PROCESS', 'අපගේ ක්‍රියාවලිය'), ('From first call to long-term support', 'පළමු ඇමතුමේ සිට දිගුකාලීන සහාය දක්වා'), None) + steps('it.how', HOW, pics=['service/how-understand', 'service/how-propose', 'service/how-setup', 'service/how-support']))
        + section(head_photo(head_block('it.howp.prin', ('OUR PRINCIPLES', 'අපගේ මූලධර්ම'), ('What you can expect from us', 'ඔබට අපෙන් අපේක්ෂා කළ හැකි දේ'), None), 'service/counter-wide')
              + features('it.howp.principles', [
                  (('Plain language', 'සරල භාෂාව'), ('We explain what we will do and why, without jargon, in English or Sinhala.', 'අප කරන දේ සහ ඇයි දැයි ඉංග්‍රීසි හෝ සිංහලෙන්, තාක්ෂණික වචන නොමැතිව පැහැදිලි කරමු.')),
                  (('Clear prices', 'පැහැදිලි මිල'), ('You get the price in writing before work starts.', 'වැඩ ආරම්භ කිරීමට පෙර මිල ලිඛිතව ඔබට ලැබේ.')),
                  (('One team, one contact', 'එක් කණ්ඩායමක්, එක් සම්බන්ධතාවක්'), ('One person is responsible for your account across all our services.', 'අපගේ සියලු සේවා පුරා ඔබේ ගිණුම සඳහා එක් පුද්ගලයෙක් වගකිව යුතුය.')),
              ]))
        + GROUP_NOTE() + IT_CTA())
    page('it/how-we-work.html', 'it', 'how-we-work', ('How We Work | Citadel IT Solutions', 'අප වැඩ කරන ආකාරය | Citadel IT Solutions'),
         'How Citadel IT Solutions works with clients: understand, propose, set up and support.', main, ld=IT_ORG)

    contact_page('it/contact.html', 'it', 'it', [
        ('Citadel POS', 'Citadel POS'), ('Digital marketing', 'ඩිජිටල් අලෙවිකරණය'), ('Business automation', 'ව්‍යාපාර ස්වයංක්‍රීයකරණය'),
        ('IT infrastructure management', 'IT යටිතල පහසුකම් කළමනාකරණය'), ('Something else', 'වෙනත් දෙයක්')],
        ('Contact Citadel IT Solutions', 'Citadel IT Solutions අමතන්න'),
        ('Ask for a Citadel POS demo or tell us what your business needs.', 'Citadel POS ප්‍රදර්ශනයක් ඉල්ලන්න, නැතහොත් ඔබේ ව්‍යාපාරයට අවශ්‍ය දේ අපට කියන්න.'),
        'Contact Citadel IT Solutions in Colombo, Sri Lanka, by WhatsApp, phone or email for Citadel POS, digital marketing, automation and IT infrastructure.', IT_ORG,
        pic=photo('service/contact', '(max-width: 899px) 100vw, 520px', cls='contact-photo', tag='div'))
    page_404('it/404.html', 'it')

# ------------------------------------------------------------------ chrome strings (used by js/app.js)
def chrome_strings():
    C = [
     ('chrome.group.nav.sectors', 'Sectors', 'ක්ෂේත්‍ර'), ('chrome.group.nav.investors', 'Investors', 'ආයෝජකයන්'), ('chrome.group.nav.news', 'News', 'පුවත්'), ('chrome.group.nav.blog', 'Blog', 'බ්ලොග්'),
     ('chrome.group.nav.about', 'About Us', 'අප ගැන'), ('chrome.group.summary', 'Citadel Triad is a Sri Lankan group of companies, headquartered in Colombo.', 'Citadel Triad යනු කොළඹ මූලස්ථානය පිහිටි ශ්‍රී ලාංකේය සමාගම් සමූහයකි.'),
     ('chrome.group.tagline', 'Specialist companies. One trusted group.', 'විශේෂඥ සමාගම්. විශ්වාසනීය එක් සමූහයක්.'),
     ('chrome.group.copyright', '© 2026 Citadel Triad. All rights reserved. Colombo, Sri Lanka.', '© 2026 Citadel Triad. සියලු හිමිකම් ඇවිරිණි. කොළඹ, ශ්‍රී ලංකාව.'),
     ('chrome.group.footer.companiesTitle', 'Our sectors', 'අපගේ ක්ෂේත්‍ර'), ('chrome.group.footer.groupTitle', 'The group', 'සමූහය'),
     ('chrome.group.footer.it', 'Citadel IT Solutions', 'Citadel IT Solutions'), ('chrome.group.footer.tech', 'Citadel Triad Technologies', 'Citadel Triad Technologies'), ('chrome.group.footer.realEstate', 'Citadel Real Estate (planned)', 'Citadel Real Estate (සැලසුම් කර ඇත)'),
     ('chrome.it.brandLabel', 'IT Solutions', 'IT Solutions'), ('chrome.it.nav.pos', 'Citadel POS', 'Citadel POS'),
     ('chrome.it.nav.marketing', 'Digital Marketing', 'ඩිජිටල් අලෙවිකරණය'), ('chrome.it.nav.automation', 'Automation', 'ස්වයංක්‍රීයකරණය'),
     ('chrome.it.nav.infrastructure', 'IT Infrastructure', 'IT යටිතල පහසුකම්'), ('chrome.it.nav.industries', 'Industries', 'කර්මාන්ත'),
     ('chrome.it.groupLink', 'A Citadel Triad company', 'Citadel Triad සමාගමක්'),
     ('chrome.it.summary', 'Citadel IT Solutions is the IT company of the Citadel Triad Group, based in Colombo, Sri Lanka.', 'Citadel IT Solutions යනු කොළඹ, ශ්‍රී ලංකාවේ පිහිටි Citadel Triad සමූහයේ IT සමාගමයි.'),
     ('chrome.it.tagline', 'Technology that runs your business.', 'ඔබේ ව්‍යාපාරය ක්‍රියාත්මක කරන තාක්ෂණය.'),
     ('chrome.it.copyright', '© 2026 Citadel IT Solutions, a Citadel Triad company. All rights reserved.', '© 2026 Citadel IT Solutions, Citadel Triad සමාගමක්. සියලු හිමිකම් ඇවිරිණි.'),
     ('chrome.it.footer.servicesTitle', 'Services', 'සේවා'), ('chrome.it.footer.companyTitle', 'Company', 'සමාගම'),
     ('chrome.it.footer.groupTitle', 'Citadel Triad Group', 'Citadel Triad සමූහය'), ('chrome.it.footer.howWeWork', 'How we work', 'අප වැඩ කරන ආකාරය'),
     ('chrome.it.footer.groupHome', 'Group home', 'සමූහයේ මුල් පිටුව'), ('chrome.it.footer.groupCompanies', 'Group sectors', 'සමූහ ක්ෂේත්‍ර'), ('chrome.it.footer.groupNews', 'Group news', 'සමූහ පුවත්'),
     ('chrome.it.footer.groupAbout', 'About the group', 'සමූහය ගැන'),
     ('chrome.dd.pos.over', 'Citadel POS system', 'Citadel POS පද්ධතිය'), ('chrome.dd.pos.overD', 'What it does and how it works', 'එය කරන දේ සහ ක්‍රියා කරන ආකාරය'),
     ('chrome.dd.pos.plans', 'Software plans', 'මෘදුකාංග සැලසුම්'), ('chrome.dd.pos.plansD', 'Monthly and yearly prices', 'මාසික සහ වාර්ෂික මිල'),
     ('chrome.dd.pos.hw', 'POS hardware and prices', 'POS දෘඩාංග සහ මිල'), ('chrome.dd.pos.hwD', 'Terminals, printers, scanners and drawers', 'ටර්මිනල්, මුද්‍රණ යන්ත්‍ර, ස්කෑනර් සහ ලාච්චු'),
     ('chrome.dd.about.overview', 'Who we are', 'අපි කවුද'),
     ('chrome.dd.about.overviewD', 'The group and how it works', 'සමූහය සහ එය ක්\u200dරියා කරන ආකාරය'),
     ('chrome.dd.about.vision', 'Vision and values', 'දැක්ම සහ වටිනාකම්'),
     ('chrome.dd.about.visionD', 'What we work towards and stand for', 'අප වැඩ කරන්නේ කුමක් සඳහාද, අප පෙනී සිටින්නේ කුමක් සඳහාද'),
     ('chrome.dd.about.structure', 'Group structure', 'සමූහ ව්\u200dයුහය'),
     ('chrome.dd.about.structureD', 'The parent company and its companies', 'මව් සමාගම සහ එහි සමාගම්'),
     ('chrome.dd.about.journey', 'Our journey', 'අපගේ ගමන'),
     ('chrome.dd.about.journeyD', 'How the group is growing', 'සමූහය වර්ධනය වන ආකාරය'),
     ('chrome.dd.sec.it', 'Citadel IT Solutions', 'Citadel IT Solutions'),
     ('chrome.dd.sec.itD', 'Information technology', 'තොරතුරු තාක්ෂණය'),
     ('chrome.dd.sec.tech', 'Citadel Triad Technologies', 'Citadel Triad Technologies'),
     ('chrome.dd.sec.techD', 'IoT and innovation', 'IoT සහ නවෝත්පාදන'),
     ('chrome.dd.sec.re', 'Citadel Real Estate', 'Citadel Real Estate'),
     ('chrome.dd.sec.reD', 'Real estate, planned', 'නිශ්චල දේපළ, සැලසුම් කර ඇත'),
     ('chrome.dd.sec.all', 'All sectors', 'සියලු ක්ෂේත්\u200dර'),
     ('chrome.dd.sec.allD', "Overview of the group's sectors", 'සමූහයේ ක්ෂේත්\u200dර පිළිබඳ දළ විශ්ලේෂණය'),
     ('chrome.dd.inv.overview', 'Overview', 'දළ විශ්ලේෂණය'),
     ('chrome.dd.inv.overviewD', 'The group at a glance', 'සමූහය එක බැල්මකින්'),
     ('chrome.dd.inv.approach', 'Our approach', 'අපගේ ප්\u200dරවේශය'),
     ('chrome.dd.inv.approachD', 'How the group grows', 'සමූහය වර්ධනය වන ආකාරය'),
     ('chrome.dd.inv.opp', 'Opportunities', 'අවස්ථා'),
     ('chrome.dd.inv.oppD', 'Ways to work with the group', 'සමූහය සමඟ කටයුතු කළ හැකි ආකාර'),
     ('chrome.dd.inv.contact', 'Investor contact', 'ආයෝජක සම්බන්ධතා'),
     ('chrome.dd.inv.contactD', 'Discuss an investment or partnership', 'ආයෝජනයක් හෝ හවුල්කාරිත්වයක් ගැන සාකච්ඡා කරන්න'),
     ('chrome.dd.tc.areas', 'Solution areas', 'විසඳුම් ක්ෂේත්\u200dර'),
     ('chrome.dd.tc.areasD', 'Cold chain, energy, equipment and security', 'ශීත දාමය, බලශක්තිය, උපකරණ සහ ආරක්ෂාව'),
     ('chrome.dd.tc.platform', 'Platform', 'වේදිකාව'),
     ('chrome.dd.tc.platformD', 'Dashboard, alerts and reports', 'උපකරණ පුවරුව, ඇඟවීම් සහ වාර්තා'),
     ('chrome.dd.tc.who', 'Who it is for', 'කා සඳහාද'),
     ('chrome.dd.tc.whoD', 'Retail, food, health and operations', 'සිල්ලර, ආහාර, සෞඛ්\u200dය සහ මෙහෙයුම්'),
     ('chrome.dd.tc.how', 'How it works', 'එය ක්\u200dරියා කරන ආකාරය'),
     ('chrome.dd.tc.howD', 'Four steps from problem to results', 'ගැටලුවේ සිට ප්\u200dරතිඵල දක්වා පියවර හතරක්'),
     ('chrome.dd.tc.benefits', 'What partners get', 'හවුල්කරුවන්ට ලැබෙන දේ'),
     ('chrome.dd.tc.benefitsD', 'Early access and a say in the product', 'කලින් ප්\u200dරවේශය සහ නිෂ්පාදනයේ හඬක්'),
     ('chrome.dd.tc.apply', 'Apply', 'අයදුම් කරන්න'),
     ('chrome.dd.tc.applyD', 'Become a pilot partner', 'පරීක්ෂණ හවුල්කරුවෙකු වන්න'),
     ('chrome.dd.tc.groupD', 'The parent company', 'මව් සමාගම'),
     ('chrome.dd.tc.sectorsD', 'All Citadel companies', 'සියලු Citadel සමාගම්'),
     ('chrome.dd.tc.newsD', 'Announcements from the group', 'සමූහයෙන් නිවේදන'),
     ('chrome.tc.nav.group', 'Citadel Triad Group', 'Citadel Triad සමූහය'),
     ('chrome.tc.brandLabel', 'Technologies', 'Technologies'), ('chrome.tc.nav.solutions', 'Solutions', 'විසඳුම්'), ('chrome.tc.nav.pilot', 'Pilot Program', 'පරීක්ෂණ වැඩසටහන'),
     ('chrome.tc.summary', 'Citadel Triad Technologies is the IoT and innovation company of the Citadel Triad Group, based in Colombo, Sri Lanka.', 'Citadel Triad Technologies යනු කොළඹ, ශ්‍රී ලංකාවේ පිහිටි Citadel Triad සමූහයේ IoT සහ නවෝත්පාදන සමාගමයි.'),
     ('chrome.tc.tagline', 'See it sooner. Act in time.', 'ඉක්මනින් දකින්න. නියමිත වේලාවට ක්‍රියා කරන්න.'),
     ('chrome.tc.copyright', '© 2026 Citadel Triad Technologies, a Citadel Triad company. All rights reserved.', '© 2026 Citadel Triad Technologies, Citadel Triad සමාගමකි. සියලු හිමිකම් ඇවිරිණි.'),
     ('chrome.tc.footer.solutionsTitle', 'Solutions', 'විසඳුම්'), ('chrome.tc.footer.companyTitle', 'Company', 'සමාගම'),
     ('chrome.contact.waGreeting', 'Hello Citadel, I am contacting you from your website.', 'ආයුබෝවන් Citadel, මම ඔබේ වෙබ් අඩවියෙන් සම්බන්ධ වෙමි.'),
     ('chrome.contact.waName', 'Name', 'නම'), ('chrome.contact.waCompany', 'Business', 'ව්‍යාපාරය'), ('chrome.contact.waTopic', 'Topic', 'මාතෘකාව'),
     ('chrome.contact.emailSubject', 'Website enquiry', 'වෙබ් අඩවි විමසීම'),
    ]
    for k, en, si in C: T(k, en, si)

SITEMAP = []

def last_changed(path):
    """The day a built page last changed in git, YYYY-MM-DD; today when it is new."""
    import subprocess, datetime
    try:
        out = subprocess.run(['git', 'log', '-1', '--format=%cs', '--', path], capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        out = ''
    return out or datetime.date.today().isoformat()

def write_sitemaps():
    def sm(base, folder, pages):
        urls = ''
        for p in pages:
            f = folder + (p or 'index.html')
            urls += f'  <url><loc>{base}/{clean_path(p)}</loc><lastmod>{last_changed(f)}</lastmod></url>\n'
        return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'
    open('sitemap.xml', 'w').write(sm(GROUP, '', ['', 'sectors.html', 'about.html', 'investors.html', 'news.html', 'blog.html', 'contact.html'] + [x['slug'] for x in NEWS + BLOG]))
    it_pages = ['', 'pos.html', 'pos-machine-prices.html', 'digital-marketing.html', 'automation.html', 'it-infrastructure.html', 'industries.html'] + IND_SLUGS + ['how-we-work.html', 'contact.html']
    open('it/sitemap.xml', 'w').write(sm(IT, 'it/', it_pages + ['si/' + (p or 'index.html') for p in it_pages]))
    open('tech/sitemap.xml', 'w').write(sm(TECH, 'tech/', ['', 'solutions.html', 'pilot-program.html', 'contact.html']))
    open('tech/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {TECH}/sitemap.xml\n')
    open('it/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {IT}/sitemap.xml\n')
    write_llms()

def write_llms():
    """llms.txt (llmstxt.org): a short plain-text guide to each site for AI tools. Google ignores it; others may read it."""
    contact = 'Phone and WhatsApp: +94 76 244 1238. Email: hello@citadeltriad.com. Based in Colombo, Sri Lanka.'
    def doc(name, summary, about, sections):
        out = f'# {name}\n\n> {summary}\n\n{about}\n\n{contact}\n'
        for title, links in sections:
            out += f'\n## {title}\n\n' + ''.join(f'- [{t}]({u}): {d}\n' for t, u, d in links)
        return out
    open('it/llms.txt', 'w').write(doc(
        'Citadel IT Solutions',
        'Citadel IT Solutions is a Sri Lankan technology company in the Citadel Triad group. It makes Citadel POS, a point-of-sale system for Sri Lankan supermarkets, grocery shops, clothing and shoe shops, cafes, restaurants, pharmacies and hardware shops, and offers digital marketing, business automation and IT infrastructure management.',
        'Citadel POS is set up, installed, customised for each industry and supported by Citadel staff. The website is in English and Sinhala.',
        [('Main pages', [
            ('Citadel POS', IT + '/pos', 'the point-of-sale system: features, industries, hardware and plans'),
            ('POS hardware and prices', HW_URL, 'touch terminals, bill printers, barcode scanners, label printers and cash drawers with prices in rupees'),
            ('Industries', IT + '/industries', 'the industries Citadel POS is set up for'),
            *[('Citadel POS for ' + d['name'][0].lower(), IT + '/' + d['slug'], d['card'][0][0].lower() + d['card'][0][1:-1]) for d in IND],
            ('Digital marketing', IT + '/digital-marketing', 'websites, social media, search and advertising for businesses'),
            ('Business automation', IT + '/automation', 'automating company workflows'),
            ('IT infrastructure management', IT + '/it-infrastructure', 'networks, cloud, security and IT support'),
            ('How we work', IT + '/how-we-work', 'how projects run from first call to support'),
            ('Contact', IT + '/contact', 'WhatsApp, phone and email')]),
         ('Group', [('Citadel Triad', GROUP + '/', 'the parent group of companies')])]))
    open('llms.txt', 'w').write(doc(
        'Citadel Triad',
        'Citadel Triad is a Sri Lankan group of companies headquartered in Colombo. Each company has its own website.',
        'Companies: Citadel IT Solutions (technology and Citadel POS, ' + IT + '/) and Citadel Triad Technologies (IoT and innovation, ' + TECH + '/).',
        [('Main pages', [
            ('Sectors', GROUP + '/sectors', 'the group companies and what each does'),
            ('About', GROUP + '/about', 'who the group is'),
            ('News', GROUP + '/news', 'group news'),
            ('Blog', GROUP + '/blog', 'guides for business owners'),
            ('Contact', GROUP + '/contact', 'how to reach the group')])]))
    open('tech/llms.txt', 'w').write(doc(
        'Citadel Triad Technologies',
        'Citadel Triad Technologies is the IoT and innovation company of the Citadel Triad group in Sri Lanka.',
        'It is part of Citadel Triad (' + GROUP + '/).',
        [('Main pages', [
            ('Solutions', TECH + '/solutions', 'what the company builds'),
            ('Pilot program', TECH + '/pilot-program', 'how businesses can run a pilot'),
            ('Contact', TECH + '/contact', 'how to reach the team')])]))

# ================================================================== TECHNOLOGIES SITE (technologies.citadeltriad.com, folder tech/)
TECH_ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Citadel Triad Technologies", "url": TECH + "/",
            "logo": TECH + "/assets/images/logo-citadel-blue.png", "email": "hello@citadeltriad.com", "telephone": "+94762441238",
            "parentOrganization": {"@type": "Organization", "name": "Citadel Triad", "url": GROUP + "/"},
            "address": {"@type": "PostalAddress", "addressLocality": "Colombo", "addressCountry": "LK"}}

TC_CTA = lambda: cta('tc.cta', ('Have a problem IoT could solve?', 'IoT මගින් විසඳිය හැකි ගැටලුවක් තිබේද?'),
    ('Tell us about it. Pilot partners help shape our first products.', 'ඒ ගැන අපට කියන්න. පරීක්ෂණ හවුල්කරුවන් අපගේ පළමු නිෂ්පාදන හැඩගැස්වීමට උදව් කරයි.'),
    'contact.html', ('Contact us', 'අප අමතන්න'), pic='iot/cta')

TC_NOTE = lambda: note('tc.groupNote', ('Part of the Citadel Triad Group', 'Citadel Triad සමූහයේ කොටසකි'),
    ('Citadel Triad Technologies is the IoT and innovation company of Citadel Triad, a Sri Lankan group of companies headquartered in Colombo.',
     'Citadel Triad Technologies යනු කොළඹ මූලස්ථානය පිහිටි ශ්‍රී ලාංකේය සමාගම් සමූහයක් වන Citadel Triad හි IoT සහ නවෝත්පාදන සමාගමයි.'),
    GROUP + '/', ('Visit the group', 'සමූහයට පිවිසෙන්න'))

TC_AREAS = [
  (('Cold chain monitoring', 'ශීත දාම නිරීක්ෂණය'), ('Temperature and humidity sensors for fridges, freezers and cold rooms, with an alert before stock is at risk.', 'තොග අවදානමට ලක් වීමට පෙර ඇඟවීමක් සහිතව, ශීතකරණ, අධිශීතකරණ සහ ශීත කාමර සඳහා උෂ්ණත්ව සහ ආර්ද්‍රතා සංවේදක.')),
  (('Energy monitoring', 'බලශක්ති නිරීක්ෂණය'), ('Meters that show how much electricity each area or machine uses, and when, so you can cut waste.', 'අපතේ යාම අඩු කිරීමට හැකි වන සේ, එක් එක් ප්‍රදේශය හෝ යන්ත්‍රය කොපමණ විදුලිය භාවිතා කරන්නේද, කවදාද යන්න පෙන්වන මීටර.')),
  (('Equipment health', 'උපකරණ සෞඛ්‍යය'), ('Status and run-time tracking for pumps, generators and machines, so faults are found before a breakdown.', 'බිඳවැටීමකට පෙර දෝෂ සොයා ගැනීමට, පොම්ප, ජනක සහ යන්ත්‍ර සඳහා තත්ත්වය සහ ක්‍රියාකාරී කාලය නිරීක්ෂණය.')),
  (('Security and safety', 'ආරක්ෂාව සහ සුරක්ෂිතභාවය'), ('Door, motion, smoke and water-leak sensors that notify the right person straight away.', 'නිවැරදි පුද්ගලයාට වහාම දැනුම් දෙන දොර, චලන, දුම් සහ ජල කාන්දු සංවේදක.')),
]

TC_AREA_PICS = ['iot/cold', 'iot/energy', 'iot/equipment', 'iot/security']

TC_FLOW = [  # icon, (en, si) title, (en, si) text
  ('<path d="M12 14.5V5a2.2 2.2 0 0 0-4.4 0v9.5a4 4 0 1 0 4.4 0z"/><path d="M9.8 9v7.5M16 6h4M16 10h3M16 14h4"/>',
   ('A sensor measures', 'සංවේදකයක් මනියි'), ('Temperature, power, movement or water, where it matters.', 'වැදගත් තැන උෂ්ණත්වය, විදුලිය, චලනය හෝ ජලය.')),
  ('<rect x="3" y="13" width="18" height="7" rx="2"/><path d="M7 16.5h.01M11 16.5h.01M12 13V9M8.5 7.5a5 5 0 0 1 7 0M6 5a8.5 8.5 0 0 1 12 0"/>',
   ('A gateway sends it', 'ගේට්වේ එකක් එය යවයි'), ('One small box on your site passes every reading on.', 'ඔබේ ස්ථානයේ ඇති කුඩා පෙට්ටියක් සෑම කියවීමක්ම ඉදිරියට යවයි.')),
  ('<path d="M7 18a4.5 4.5 0 0 1-.5-9A6 6 0 0 1 18 8.5 4.8 4.8 0 0 1 17.5 18z"/><path d="m9.5 13 2 2 3.5-3.5"/>',
   ('Our software checks it', 'අපගේ මෘදුකාංගය එය පරීක්ෂා කරයි'), ('Each reading is compared with the limits you set.', 'සෑම කියවීමක්ම ඔබ සකසන සීමාවන් සමඟ සැසඳේ.')),
  ('<rect x="7" y="2.5" width="10" height="19" rx="2.2"/><path d="M11 18.5h2M10 7h4M10 10h4"/>',
   ('The right person knows', 'නිවැරදි පුද්ගලයා දැනගනියි'), ('An alert by app, SMS or WhatsApp, in time to act.', 'ක්‍රියා කිරීමට වේලාවක් තිබියදී, යෙදුම, SMS හෝ WhatsApp හරහා ඇඟවීමක්.')),
]

def tc_flow():
    """How a reading travels, from the sensor to a person. A plain diagram, not a sample screen."""
    return '<ol class="tc-flow">' + ''.join(
        f'<li class="tc-flow-step"><span class="tc-flow-icon">{ic(icon)}</span>' + tx('h3', f'tc.flow.{i}.t', *t, cls='font-sinhala-heading')
        + tx('p', f'tc.flow.{i}.d', *d, cls='font-sinhala-body') + '</li>' for i, (icon, t, d) in enumerate(TC_FLOW)) + '</ol>'

def build_tech():
    # ---------------- home
    main = (home_hero('tc.home.hero', ('CITADEL TRIAD TECHNOLOGIES · IOT AND INNOVATION', 'CITADEL TRIAD TECHNOLOGIES · IOT සහ නවෝත්පාදන'),
                 ('Connected products that help businesses see and act sooner.', 'ව්‍යාපාරවලට ඉක්මනින් දැක ක්‍රියා කිරීමට උදව් වන සම්බන්ධිත නිෂ්පාදන.'),
                 ('Citadel Triad Technologies designs and builds IoT and software products: devices that measure what matters in a business and tell the right person in time.',
                  'Citadel Triad Technologies IoT සහ මෘදුකාංග නිෂ්පාදන නිර්මාණය කර ගොඩනගයි: ව්‍යාපාරයක වැදගත් දේ මැන, නියමිත වේලාවට නිවැරදි පුද්ගලයාට දන්වන උපාංග.'),
                 btn('pilot-program.html', 'tc.home.hero.cta1', 'Become a pilot partner', 'පරීක්ෂණ හවුල්කරුවෙකු වන්න') + btn('solutions.html', 'tc.home.hero.cta2', 'Our solutions', 'අපගේ විසඳුම්', kind='ghost'))
        + '<section class="grp-section grp-facts-band" aria-label="Citadel Triad Technologies at a glance">' + facts('tc.facts', [
              (('Status', 'තත්ත්වය'), ('Launching, pilots open', 'දියත් කෙරෙමින්, පරීක්ෂණ විවෘතයි')),
              (('Sector', 'ක්ෂේත්‍රය'), ('IoT and innovation', 'IoT සහ නවෝත්පාදන')),
              (('Part of', 'අයත් වන්නේ'), ('Citadel Triad Group', 'Citadel Triad සමූහය')),
              (('Based in', 'පිහිටීම'), ('Colombo, Sri Lanka', 'කොළඹ, ශ්‍රී ලංකාව'))]) + '</section>'
        + section(head_block('tc.home.what', ('WHAT WE BUILD', 'අප ගොඩනගන දේ'), ('Solution areas', 'විසඳුම් ක්ෂේත්‍ර'),
              ('Each solution starts from a problem a business already has, and is tested with real users before release.',
               'සෑම විසඳුමක්ම ආරම්භ වන්නේ ව්‍යාපාරයකට දැනටමත් ඇති ගැටලුවකින් වන අතර, නිකුත් කිරීමට පෙර සැබෑ පරිශීලකයන් සමඟ පරීක්ෂා කෙරේ.'),
              row_btn=btn('solutions.html', 'tc.home.what.all', 'All solutions', 'සියලු විසඳුම්', kind='outline'))
              + features('tc.areas', TC_AREAS, pics=TC_AREA_PICS), cls='home-section')
        + section(head_block('tc.home.who', ('WHO IT IS FOR', 'කා සඳහාද'), ('Built for Sri Lankan businesses', 'ශ්‍රී ලාංකේය ව්‍යාපාර සඳහා ගොඩනගා'), None)
              + '<div class="grp-companies grp-companies-4">'
              + card('tc.who.retail', None, 'cart', ('Retail', 'සිල්ලර'), '', ('Supermarkets and shops', 'සුපිරි වෙළඳසැල් සහ සාප්පු'),
                     ('Cold chain, energy use and after-hours security.', 'ශීත දාමය, බලශක්ති භාවිතය සහ වැඩ වේලාවෙන් පසු ආරක්ෂාව.'), pic='iot/retail')
              + card('tc.who.food', None, 'food', ('Food', 'ආහාර'), '', ('Restaurants and bakeries', 'අවන්හල් සහ බේකරි'),
                     ('Fridge and freezer temperatures, gas and smoke alerts.', 'ශීතකරණ සහ අධිශීතකරණ උෂ්ණත්වය, ගෑස් සහ දුම් ඇඟවීම්.'), pic='iot/food')
              + card('tc.who.pharma', None, 'pharma', ('Health', 'සෞඛ්‍ය'), '', ('Pharmacies and clinics', 'ෆාමසි සහ සායන'),
                     ('Temperature records for medicines that must be kept cool.', 'සිසිල්ව තබා ගත යුතු ඖෂධ සඳහා උෂ්ණත්ව වාර්තා.'), pic='iot/pharma')
              + card('tc.who.ops', None, 'it', ('Operations', 'මෙහෙයුම්'), '', ('Offices, warehouses and factories', 'කාර්යාල, ගබඩා සහ කර්මාන්තශාලා'),
                     ('Power, equipment health and water-leak detection.', 'විදුලිය, උපකරණ සෞඛ්‍යය සහ ජල කාන්දු හඳුනා ගැනීම.'), pic='iot/ops')
              + '</div>')
        + split('tc.home.pilot', ('PILOT PROGRAM', 'පරීක්ෂණ වැඩසටහන'), ('Start with one problem', 'එක් ගැටලුවකින් ආරම්භ කරන්න'),
              ('We are working with a small number of partner businesses on pilots. You help shape the product and see results in your own business first.',
               'අපි පරීක්ෂණ සඳහා හවුල්කාර ව්‍යාපාර කුඩා සංඛ්‍යාවක් සමඟ කටයුතු කරමු. ඔබ නිෂ්පාදනය හැඩගැස්වීමට උදව් කරන අතර, ප්‍රතිඵල මුලින්ම ඔබේම ව්‍යාපාරයේ දකියි.'),
              None, btn('pilot-program.html', 'tc.home.pilot.cta', 'How the pilot program works', 'පරීක්ෂණ වැඩසටහන ක්‍රියා කරන ආකාරය'),
              [(('Choose a problem', 'ගැටලුවක් තෝරන්න'), ('We agree one problem that costs your business time or money.', 'ඔබේ ව්‍යාපාරයට කාලය හෝ මුදල් වැය කරන එක් ගැටලුවක් අපි එකඟ වෙමු.')),
               (('Install and measure', 'ස්ථාපනය කර මනින්න'), ('We install a small set of devices and measure for an agreed period.', 'අපි උපාංග කුඩා කට්ටලයක් ස්ථාපනය කර එකඟ වූ කාලයක් මනිමු.')),
               (('Review the results', 'ප්‍රතිඵල සමාලෝචනය කරන්න'), ('Together we review the data and decide what to keep and improve.', 'අපි එක්ව දත්ත සමාලෝචනය කර තබා ගත යුතු සහ වැඩිදියුණු කළ යුතු දේ තීරණය කරමු.'))])
        + TC_NOTE() + TC_CTA())
    page('tech/index.html', 'tech', 'tc-home', ('Citadel Triad Technologies | IoT and Innovation, Sri Lanka', 'Citadel Triad Technologies | IoT සහ නවෝත්පාදන, ශ්‍රී ලංකාව'),
         'Citadel Triad Technologies, part of the Citadel Triad Group in Colombo, Sri Lanka, designs and builds IoT and software products for businesses.', main, main_cls='home-page', ld=TECH_ORG)

    # ---------------- solutions
    main = (hero('tc.sol.hero', ('SOLUTIONS', 'විසඳුම්'), ('IoT solutions for businesses', 'ව්‍යාපාර සඳහා IoT විසඳුම්'),
                 ('Sensors, devices and software that watch the things that cost money when they go wrong.',
                  'වැරදුණු විට මුදල් වැය වන දේ නිරීක්ෂණය කරන සංවේදක, උපාංග සහ මෘදුකාංග.'),
                 btn('contact.html', 'tc.sol.hero.cta1', 'Talk to us', 'අප අමතන්න'))
        + section(head_block('tc.sol.areas', ('SOLUTION AREAS', 'විසඳුම් ක්ෂේත්‍ර'), ('What we monitor', 'අප නිරීක්ෂණය කරන දේ'), None) + features('tc.areas', TC_AREAS, pics=TC_AREA_PICS, wide=True))
        + section(head_block('tc.sol.plat', ('ONE PLATFORM', 'එක් වේදිකාවක්'), ('Every device, one view', 'සෑම උපාංගයක්ම, එක් දසුනක්'),
              ('All our devices report to the same software, so you see every site in one place.', 'අපගේ සියලු උපාංග එකම මෘදුකාංගයට වාර්තා කරන නිසා, ඔබට සෑම ස්ථානයක්ම එක තැනකින් දැකිය හැක.'))
              + tc_flow() + features('tc.sol.platf', [
                  (('Dashboard', 'උපකරණ පුවරුව'), ('Live readings and history for every sensor, on a computer or phone.', 'පරිගණකයක හෝ දුරකථනයක, සෑම සංවේදකයක් සඳහාම සජීවී කියවීම් සහ ඉතිහාසය.')),
                  (('Alerts', 'ඇඟවීම්'), ('Notifications by app, SMS or WhatsApp when a reading goes outside the limits you set.', 'ඔබ සකසන සීමාවෙන් කියවීමක් පිටතට ගිය විට යෙදුම, SMS හෝ WhatsApp හරහා දැනුම්දීම්.')),
                  (('Reports', 'වාර්තා'), ('Daily and monthly reports you can share with managers, auditors or inspectors.', 'කළමනාකරුවන්, විගණකයන් හෝ පරීක්ෂකයන් සමඟ බෙදා ගත හැකි දෛනික සහ මාසික වාර්තා.')),
              ]))
        + TC_CTA())
    page('tech/solutions.html', 'tech', 'tc-solutions', ('Solutions | Citadel Triad Technologies', 'විසඳුම් | Citadel Triad Technologies'),
         'IoT solutions from Citadel Triad Technologies: cold chain, energy, equipment health and security monitoring for businesses in Sri Lanka.', main, ld=TECH_ORG)

    # ---------------- pilot program
    main = (hero('tc.pilot.hero', ('PILOT PROGRAM', 'පරීක්ෂණ වැඩසටහන'), ('Help shape our first products', 'අපගේ පළමු නිෂ්පාදන හැඩගැස්වීමට උදව් කරන්න'),
                 ('Pilot partners test our solutions in their own business, with our team, before general release.',
                  'පරීක්ෂණ හවුල්කරුවන් සාමාන්‍ය නිකුතුවට පෙර, අපගේ කණ්ඩායම සමඟ, තමන්ගේම ව්‍යාපාරය තුළ අපගේ විසඳුම් අත්හදා බලයි.'),
                 btn('contact.html?topic=pilot', 'tc.pilot.hero.cta1', 'Apply to be a pilot partner', 'පරීක්ෂණ හවුල්කරුවෙකු වීමට අයදුම් කරන්න'))
        + section(head_photo(head_block('tc.pilot.how', ('HOW IT WORKS', 'එය ක්‍රියා කරන ආකාරය'), ('Four steps', 'පියවර හතරක්'), None), 'iot/pilot-wide')
              + steps('tc.pilot.steps', [
                  (('Talk to us', 'අප සමඟ කතා කරන්න'), ('Tell us about your business and the problem you want to solve.', 'ඔබේ ව්‍යාපාරය සහ ඔබට විසඳීමට අවශ්‍ය ගැටලුව ගැන අපට කියන්න.')),
                  (('Agree the pilot', 'පරීක්ෂණය එකඟ වන්න'), ('We agree in writing what we will measure, where, and for how long.', 'අප මනින්නේ කුමක්ද, කොතැනද, කොපමණ කාලයක්ද යන්න අපි ලිඛිතව එකඟ වෙමු.')),
                  (('Install and measure', 'ස්ථාපනය කර මනින්න'), ('Our team installs the devices and checks that every reading arrives.', 'අපගේ කණ්ඩායම උපාංග ස්ථාපනය කර සෑම කියවීමක්ම ලැබෙන බව පරීක්ෂා කරයි.')),
                  (('Review together', 'එක්ව සමාලෝචනය කරන්න'), ('We share the results and decide with you what happens next.', 'අපි ප්‍රතිඵල බෙදා ගෙන ඊළඟට කුමක් කළ යුතුද යන්න ඔබ සමඟ තීරණය කරමු.')),
              ]))
        + section(head_block('tc.pilot.get', ('WHAT PARTNERS GET', 'හවුල්කරුවන්ට ලැබෙන දේ'), ('Why take part', 'සහභාගී විය යුත්තේ ඇයි'), None)
              + features('tc.pilot.gets', [
                  (('Early access', 'කලින් ප්‍රවේශය'), ('Use the solution in your business before it is generally available.', 'සාමාන්‍යයෙන් ලබා ගත හැකි වීමට පෙර ඔබේ ව්‍යාපාරයේ විසඳුම භාවිතා කරන්න.')),
                  (('A say in the product', 'නිෂ්පාදනයේ හඬක්'), ('Your feedback decides what we build next.', 'අප ඊළඟට ගොඩනගන්නේ කුමක්ද යන්න ඔබේ ප්‍රතිචාර තීරණය කරයි.')),
                  (('Clear terms on data', 'දත්ත පිළිබඳ පැහැදිලි කොන්දේසි'), ('We agree with you in writing how readings from your business are used.', 'ඔබේ ව්‍යාපාරයේ කියවීම් භාවිතා කරන ආකාරය අපි ඔබ සමඟ ලිඛිතව එකඟ වෙමු.')),
              ], fill='iot/pilot'))
        + TC_CTA())
    page('tech/pilot-program.html', 'tech', 'tc-pilot', ('Pilot Program | Citadel Triad Technologies', 'පරීක්ෂණ වැඩසටහන | Citadel Triad Technologies'),
         'Join the Citadel Triad Technologies pilot program and test IoT solutions in your own business in Sri Lanka.', main, ld=TECH_ORG)

    contact_page('tech/contact.html', 'tech', 'tc', [
        ('Pilot program', 'පරීක්ෂණ වැඩසටහන'), ('Cold chain monitoring', 'ශීත දාම නිරීක්ෂණය'), ('Energy monitoring', 'බලශක්ති නිරීක්ෂණය'),
        ('Equipment health', 'උපකරණ සෞඛ්‍යය'), ('Security and safety', 'ආරක්ෂාව සහ සුරක්ෂිතභාවය'), ('Partnerships', 'හවුල්කාරිත්ව'), ('Something else', 'වෙනත් දෙයක්')],
        ('Contact Citadel Triad Technologies', 'Citadel Triad Technologies අමතන්න'),
        ('Tell us about your business and the problem you want to solve.', 'ඔබේ ව්‍යාපාරය සහ ඔබට විසඳීමට අවශ්‍ය ගැටලුව ගැන අපට කියන්න.'),
        'Contact Citadel Triad Technologies in Colombo, Sri Lanka, by WhatsApp, phone or email.', TECH_ORG,
        pic=photo('iot/contact', '(max-width: 899px) 100vw, 520px', cls='contact-photo', tag='div'))
    page_404('tech/404.html', 'tech')


chrome_strings()
build_group()
build_it()
build_tech()

# ------------------------------------------------------------------ write translations
POS2_TR = json.load(open('scripts/pages/pos2-translations.json'))  # POS page copy (from the owner's original site)
p = 'js/translations.js'
src = open(p).read()
prefix = src[:src.index('=') + 1]
data = json.loads(src[src.index('=') + 1:].strip().rstrip(';'))
DROP = ['home', 'hero', 'metrics', 'tickerAndIntro', 'solutionsSection', 'industriesSection', 'methodologySection', 'aboutSection',
        'flexy', 'itSolutions', 'software', 'bpo', 'industriesPage', 'servicesPage', 'group', 'home2', 'g', 'it', 'tc', 'chrome', 'pos']
for lang in ('en', 'si'):
    for k in DROP: data[lang].pop(k, None)
    data[lang]['pageTitles'] = {}
    data[lang]['pos2'] = POS2_TR[lang]
    for k, v in TR[lang].items():
        if isinstance(v, dict) and isinstance(data[lang].get(k), dict) and k != 'pageTitles':
            data[lang][k].update(v)
        else:
            data[lang][k] = v
open(p, 'w').write(prefix + ' ' + json.dumps(data, indent=2, ensure_ascii=False) + ';\n')

# Sinhala copy, loaded on demand by js/app.js when the visitor picks Sinhala.
# It merges into the existing bank so per-page copy (js/pos-i18n.js) survives.
si_only = json.dumps(data['si'], indent=2, ensure_ascii=False)
open('js/translations-si.js', 'w', encoding='utf-8').write(
    '/* Generated by scripts/build-pages.py: Sinhala copy, loaded only when Sinhala is chosen. */\n'
    '(function () {\n'
    '  var root = window.EXACT_SITE_TRANSLATIONS = window.EXACT_SITE_TRANSLATIONS || { en: {}, si: {} };\n'
    '  var data = ' + si_only + ';\n'
    '  (function merge(target, source) {\n'
    '    for (var k in source) {\n'
    '      if (!Object.prototype.hasOwnProperty.call(source, k)) continue;\n'
    '      var v = source[k];\n'
    "      if (v && typeof v === 'object' && !Array.isArray(v) && target[k] && typeof target[k] === 'object' && !Array.isArray(target[k])) merge(target[k], v);\n"
    '      else target[k] = v;\n'
    '    }\n'
    '    return target;\n'
    '  })(root.si, data);\n'
    '})();\n')
write_sitemaps()
print('Pages and translations written.')
