# Usage: python3 scripts/build-pages.py   (then scripts/sync-shared.sh)
# Generates the Citadel Triad group site (repo root) and the Citadel IT Solutions site (it/).
# Every visible string is registered with T() in English and Sinhala and written to js/translations.js.
import json, os, re, html
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))

GROUP = 'https://citadeltriad.com'
IT = 'https://it.citadeltriad.com'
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

def head_block(key, kicker, title, lead, row_btn=None, hid=None):
    k = tx('span', key+'.kicker', *kicker, cls='grp-kicker font-sinhala-heading')
    h = tx('h2', key+'.title', *title, cls='grp-title font-sinhala-heading', extra=(f'id="{hid}" ' if hid else '') + 'data-split data-split-scroll')
    l = tx('p', key+'.lead', *lead, cls='grp-lead font-sinhala-body') if lead else ''
    if row_btn:
        return f'<div class="grp-head grp-head-row"><div>{k}{h}{l}</div>{row_btn}</div>'
    return f'<div class="grp-head">{k}{h}{l}</div>'

def features(key, items):
    out = []
    for i, (t, d) in enumerate(items):
        out.append(f'<article class="grp-feature"><span class="grp-feature-num">{i+1:02d}</span>'
                   + tx('h3', f'{key}.{i}.t', *t, cls='font-sinhala-heading')
                   + tx('p', f'{key}.{i}.d', *d, cls='font-sinhala-body') + '</article>')
    return '<div class="grp-features">' + ''.join(out) + '</div>'

def tags(key, items):
    return '<ul class="grp-tags">' + ''.join(tx('li', f'{key}.{i}', *t) for i, t in enumerate(items)) + '</ul>'

def card(key, href, icon, status, status_cls, name, desc, tag_items=None, link=None, featured=False, placeholder=False):
    cls = 'grp-card' + (' is-featured' if featured else '') + (' is-placeholder' if placeholder else '')
    tag = 'a' if href else 'div'
    h = f' href="{href}"' if href else ''
    inner = (f'<div class="grp-card-top"><span class="grp-card-mark">{ICONS[icon]}</span>'
             + tx('span', key+'.status', *status, cls=f'grp-status {status_cls} font-sinhala-heading') + '</div>'
             + tx('h3', key+'.name', *name, cls='grp-card-name font-sinhala-heading')
             + tx('p', key+'.desc', *desc, cls='grp-card-desc font-sinhala-body')
             + (tags(key+'.tags', tag_items) if tag_items else '')
             + (f'<span class="grp-card-link"><span {T(key+".link", *link)}>{e(link[0])}</span>{ARROW}</span>' if link else ''))
    return f'<{tag}{h} class="{cls}">{inner}</{tag}>'

def hero(key, kicker, title, lead, actions='', img='590915'):
    return (f'<section class="grp-hero" aria-labelledby="pageHeading"><div class="grp-hero-media" aria-hidden="true">'
            '<img class="grp-hero-img-light" src="assets/images/599396.webp" alt="" width="1920" height="1080" decoding="async" fetchpriority="high">'
            '<img class="grp-hero-img-dark" src="assets/images/590915.webp" alt="" width="1920" height="1080" loading="lazy" decoding="async"></div>'
            '<div class="grp-hero-inner">'
            + tx('span', key+'.kicker', *kicker, cls='grp-kicker font-sinhala-heading')
            + tx('h1', key+'.title', *title, cls='font-sinhala-heading', extra='id="pageHeading" data-split data-split-scroll')
            + tx('p', key+'.lead', *lead, cls='font-sinhala-body')
            + (f'<div class="grp-hero-actions">{actions}</div>' if actions else '') + '</div></section>')

def home_hero(key, kicker, title, lead, actions):
    return ('<section id="top" class="home-hero" aria-labelledby="homeHeading"><div class="home-hero-media" aria-hidden="true">'
            '<img class="home-hero-img home-hero-img-light" src="assets/images/599396.webp" alt="" width="1920" height="1080" fetchpriority="high" decoding="async">'
            '<img class="home-hero-img home-hero-img-dark" src="assets/images/590915.webp" alt="" width="1920" height="1080" loading="lazy" decoding="async"></div>'
            '<div class="home-hero-inner">'
            + tx('span', key+'.kicker', *kicker, cls='grp-kicker font-sinhala-heading')
            + tx('h1', key+'.title', *title, cls='font-sinhala-heading', extra='id="homeHeading" data-split data-split-scroll')
            + tx('p', key+'.lead', *lead, cls='font-sinhala-body')
            + f'<div class="grp-hero-actions">{actions}</div></div></section>')

def facts(key, items, cls='grp-facts'):
    return f'<dl class="{cls}">' + ''.join(
        f'<div class="grp-fact">' + tx('dt', f'{key}.{i}.l', *l) + tx('dd', f'{key}.{i}.v', *v) + '</div>' for i, (l, v) in enumerate(items)) + '</dl>'

def section(inner, cls='grp-section', reveal=True):
    r = ' data-reveal="up"' if reveal else ''
    return f'<section class="{cls}"{r}>{inner}</section>'

def cta(key, title, lead, href, button):
    return ('<section class="grp-cta" data-reveal="up"><div>' + tx('h2', key+'.title', *title, cls='font-sinhala-heading')
            + tx('p', key+'.lead', *lead, cls='font-sinhala-body') + '</div>' + btn(href, key+'.button', *button) + '</section>')

def steps(key, items, cls='how-steps'):
    return f'<ol class="{cls}">' + ''.join(
        f'<li class="how-step"><span class="how-num">{i+1:02d}</span>' + tx('h3', f'{key}.{i}.t', *t, cls='font-sinhala-heading')
        + tx('p', f'{key}.{i}.d', *d, cls='font-sinhala-body') + '</li>' for i, (t, d) in enumerate(items)) + '</ol>'

def split(key, kicker, title, lead, tag_items, actions, step_items):
    left = ('<div>' + tx('span', key+'.kicker', *kicker, cls='grp-kicker font-sinhala-heading')
            + tx('h2', key+'.title', *title, cls='grp-title font-sinhala-heading', extra='data-split data-split-scroll')
            + tx('p', key+'.lead', *lead, cls='grp-lead font-sinhala-body')
            + (tags(key+'.tags', tag_items) if tag_items else '')
            + (f'<div class="grp-hero-actions">{actions}</div>' if actions else '') + '</div>')
    right = '<ol class="grp-steps">' + ''.join(
        f'<li class="grp-step"><span class="grp-step-num">{i+1:02d}</span><div>' + tx('h3', f'{key}.s.{i}.t', *t, cls='font-sinhala-heading')
        + tx('p', f'{key}.s.{i}.d', *d, cls='font-sinhala-body') + '</div></li>' for i, (t, d) in enumerate(step_items)) + '</ol>'
    return f'<section class="grp-section" data-reveal="up"><div class="grp-split">{left}{right}</div></section>'

def note(key, title, lead, href, button):
    return ('<section class="grp-section" data-reveal="up"><div class="grp-note">'
            '<img src="assets/images/CTWH1.png" alt="" width="40" height="40" loading="lazy" decoding="async"><div>'
            + tx('h2', key+'.title', *title, cls='font-sinhala-heading') + tx('p', key+'.lead', *lead, cls='font-sinhala-body')
            + '</div>' + btn(href, key+'.button', *button, kind='outline') + '</div></section>')

# ------------------------------------------------------------------ page shell
BOOT = re.search(r'(  <script>\n    /\* -- Citadel Triad: Theme.*?</script>\n)', open('companies.html').read(), re.S).group(1)

def page(path, site, page_id, title, desc, main, main_cls='grp-page', extra_js='', ld=None, noindex=False, extra_css='', raw_body=False, pre_js=''):
    base = GROUP if site == 'group' else IT
    rel = path[3:] if path.startswith('it/') else path
    url = base + '/' + ('' if rel == 'index.html' else rel)
    site_name = 'Citadel Triad' if site == 'group' else 'Citadel IT Solutions'
    _set('en', f'pageTitles.{page_id}', title[0]); _set('si', f'pageTitles.{page_id}', title[1])
    seo = (f'  <meta name="description" content="{html.escape(desc)}" />\n'
           + ('  <meta name="robots" content="noindex" />\n' if noindex else f'  <link rel="canonical" href="{url}" />\n')
           + f'  <meta property="og:type" content="website" />\n  <meta property="og:site_name" content="{site_name}" />\n'
           f'  <meta property="og:title" content="{html.escape(title[0])}" />\n  <meta property="og:description" content="{html.escape(desc)}" />\n'
           f'  <meta property="og:url" content="{url}" />\n  <meta property="og:image" content="{base}/assets/images/599396.webp" />\n'
           '  <meta name="twitter:card" content="summary_large_image" />\n')
    if ld:
        seo += '  <script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>\n'
    doc = f'''<!DOCTYPE html>
<html lang="en" data-theme="light" data-lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="site" content="{site}" />
  <meta name="page-id" content="{page_id}" />
  <meta id="themeColorMeta" name="theme-color" content="#FFFFFF" />
  <title data-i18n="pageTitles.{page_id}">{e(title[0])}</title>

{seo}
  <link rel="icon" type="image/png" href="assets/images/CTFAVICON.png?v=2" />
  <link rel="apple-touch-icon" href="assets/images/CTFAVICON.png?v=2" />
  <link rel="preload" as="image" href="assets/images/599396.webp" type="image/webp" fetchpriority="high" />

{BOOT}
  <link rel="stylesheet" href="css/tailwind.css" />
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Inter+Tight:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="css/styles.css" />
  <link rel="stylesheet" href="css/components.css" />
  <link rel="stylesheet" href="css/group.css" />
  <link rel="stylesheet" href="css/site.css" />{extra_css}
</head>
<body>
  <div id="siteHeaderMount"></div>

  <div id="appFrame" class="site-frame">
    {main if raw_body else f'<main id="main" class="{main_cls}">{main}</main>'}
  </div>

  <div id="siteFooterMount"></div>

  <script src="assets/vendor/gsap.min.js" defer></script>
  <script src="assets/vendor/ScrollTrigger.min.js" defer></script>
  <script src="assets/vendor/lenis.min.js" defer></script>
  <script src="js/translations.js" defer></script>{pre_js}
  <script src="js/motion.js" defer></script>
  <script src="js/app.js" defer></script>{extra_js}
</body>
</html>
'''
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    open(path, 'w').write(doc)

# ------------------------------------------------------------------ shared: contact page
def contact_page(path, site, ns, topics, intro_title, intro_lead, desc, ld):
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
            <label class="contact-field"><span {T('chrome.contact.name', 'Your name', 'ඔබගේ නම')}>Your name</span><input id="enqName" name="name" type="text" autocomplete="name" required></label>
            <label class="contact-field"><span {T('chrome.contact.company', 'Business name (optional)', 'ව්‍යාපාරයේ නම (අත්‍යවශ්‍ය නොවේ)')}>Business name (optional)</span><input id="enqCompany" name="company" type="text" autocomplete="organization"></label>
          </div>
          <label class="contact-field"><span {T('chrome.contact.topic', 'What is it about?', 'මෙය කුමක් ගැනද?')}>What is it about?</span><select id="enqTopic" name="topic">{opts}</select></label>
          <label class="contact-field"><span {T('chrome.contact.message', 'Message', 'පණිවිඩය')}>Message</span><textarea id="enqMessage" name="message" rows="5" required></textarea></label>
          <p id="enqError" class="contact-error" hidden {T('chrome.contact.error', 'Please add your name and a short message.', 'කරුණාකර ඔබගේ නම සහ කෙටි පණිවිඩයක් ඇතුළත් කරන්න.')}>Please add your name and a short message.</p>
          <div class="contact-actions">
            <button type="submit" class="grp-btn grp-btn-primary" data-send="whatsapp"><span {T('chrome.contact.sendWhatsapp', 'Send on WhatsApp', 'WhatsApp හරහා යවන්න')}>Send on WhatsApp</span>{ARROW}</button>
            <button type="button" class="grp-btn grp-btn-outline" data-send="email"><span {T('chrome.contact.sendEmail', 'Send by email', 'ඊමේල් මගින් යවන්න')}>Send by email</span>{ARROW}</button>
          </div>
          <p class="contact-hint" {T('chrome.contact.hint', 'Your message opens in WhatsApp or your email app, ready to send. Nothing is stored on this website.', 'ඔබගේ පණිවිඩය යැවීමට සූදානම්ව WhatsApp හෝ ඔබගේ ඊමේල් යෙදුම තුළ විවෘත වේ. මෙම වෙබ් අඩවියේ කිසිවක් ගබඩා නොකෙරේ.')}>Your message opens in WhatsApp or your email app, ready to send. Nothing is stored on this website.</p>
        </form>'''
    main = (f'<section class="grp-section contact-intro">' + tx('span', f'{ns}.contact.kicker', 'CONTACT', 'සම්බන්ධ වන්න', cls='grp-kicker font-sinhala-heading')
            + tx('h1', f'{ns}.contact.title', *intro_title, cls='grp-title font-sinhala-heading')
            + tx('p', f'{ns}.contact.lead', *intro_lead, cls='grp-lead font-sinhala-body') + '</section>'
            + f'<section class="grp-section"><div class="contact-layout"><div class="contact-form-wrap">{form}</div><div class="contact-cards">{cards}</div></div></section>')
    page_id = 'contact' if site == 'group' else 'it-contact'
    title = ('Contact Citadel Triad', 'Citadel Triad අමතන්න') if site == 'group' else ('Contact Citadel IT Solutions', 'Citadel IT Solutions අමතන්න')
    page(path, site, page_id, title, desc, main, extra_js='\n  <script src="js/contact.js" defer></script>', ld=ld)

def page_404(path, site):
    pid = '404' if site == 'group' else 'it-404'
    main = ('<section class="grp-404">' + '<span class="grp-404-code">404</span>'
            + tx('h1', 'chrome.notFound.title', 'This page could not be found', 'මෙම පිටුව සොයාගත නොහැක', cls='grp-title font-sinhala-heading')
            + tx('p', 'chrome.notFound.lead', 'The page may have moved. Use the links below to find your way.', 'පිටුව වෙනත් තැනකට ගෙන ගොස් ඇති විය හැක. පහත සබැඳි භාවිතා කරන්න.', cls='grp-lead font-sinhala-body')
            + '<div class="grp-hero-actions">' + btn('/', 'chrome.notFound.home', 'Go to the home page', 'මුල් පිටුවට යන්න')
            + btn('/contact.html', 'chrome.notFound.contact', 'Contact us', 'අප අමතන්න', kind='outline') + '</div></section>')
    page(path, site, pid, ('Page not found', 'පිටුව හමු නොවීය'), 'The page you were looking for could not be found.', main, noindex=True)

# ================================================================== GROUP SITE
ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Citadel Triad", "url": GROUP + "/",
       "logo": GROUP + "/assets/images/CTBL1.png", "email": "hello@citadeltriad.com", "telephone": "+94762441238",
       "address": {"@type": "PostalAddress", "addressLocality": "Colombo", "addressCountry": "LK"},
       "subOrganization": [{"@type": "Organization", "name": "Citadel IT Solutions", "url": IT + "/"}]}
IT_ORG = {"@context": "https://schema.org", "@type": "Organization", "name": "Citadel IT Solutions", "url": IT + "/",
          "logo": IT + "/assets/images/CTBL1.png", "email": "hello@citadeltriad.com", "telephone": "+94762441238",
          "parentOrganization": {"@type": "Organization", "name": "Citadel Triad", "url": GROUP + "/"},
          "address": {"@type": "PostalAddress", "addressLocality": "Colombo", "addressCountry": "LK"}}

def company_cards():
    return '<div class="grp-companies grp-companies-4">' + card('g.co.it', IT + '/', 'it', ('Operating', 'ක්‍රියාත්මකයි'), 'is-live',
        ('Citadel IT Solutions', 'Citadel IT Solutions'),
        ('The group\'s IT company for businesses. Its first product is Citadel POS, followed by digital marketing, business automation and IT infrastructure management.',
         'ව්‍යාපාර සඳහා සමූහයේ IT සමාගම. එහි පළමු නිෂ්පාදනය Citadel POS වන අතර, ඩිජිටල් අලෙවිකරණය, ව්‍යාපාර ස්වයංක්‍රීයකරණය සහ IT යටිතල පහසුකම් කළමනාකරණය ද සපයයි.'),
        [('Citadel POS', 'Citadel POS'), ('Digital marketing', 'ඩිජිටල් අලෙවිකරණය'), ('Business automation', 'ව්‍යාපාර ස්වයංක්‍රීයකරණය'), ('IT infrastructure', 'IT යටිතල පහසුකම්')],
        ('Visit the company website', 'සමාගමේ වෙබ් අඩවියට පිවිසෙන්න'), featured=True) \
      + card('g.co.tech', 'technologies.html', 'tech', ('Next company', 'ඊළඟ සමාගම'), 'is-group', ('Citadel Triad Technologies', 'Citadel Triad Technologies'),
        ('The group\'s next company, building its own products in IoT and innovation.',
         'IoT සහ නවෝත්පාදන ක්ෂේත්‍රයේ තමන්ගේම නිෂ්පාදන ගොඩනගන සමූහයේ ඊළඟ සමාගම.'),
        [('IoT', 'IoT'), ('Innovation', 'නවෝත්පාදන'), ('Own products', 'තමන්ගේම නිෂ්පාදන')],
        ('See the landing page', 'පිවිසුම් පිටුව බලන්න')) \
      + card('g.co.re', None, 'estate', ('Planned', 'සැලසුම් කර ඇත'), '', ('Citadel Real Estate', 'Citadel Real Estate'),
        ('A planned company focused on real estate. It will have its own website when it launches.',
         'නිශ්චල දේපළ කෙරෙහි අවධානය යොමු කරන සැලසුම් කළ සමාගමකි. එය දියත් කළ විට එයටම වෙනම වෙබ් අඩවියක් ලැබේ.')) \
      + card('g.co.next', None, 'plus', ('Planned', 'සැලසුම් කර ඇත'), '', ('Further companies', 'තවත් සමාගම්'),
        ('More Citadel companies are planned, each with its own focus, team and website.',
         'තවත් Citadel සමාගම් සැලසුම් කර ඇත. සෑම එකකටම තමන්ගේම අවධානය, කණ්ඩායම සහ වෙබ් අඩවිය ඇත.'), placeholder=True) + '</div>'

SHARED_FEATURES = [
  (('Each company stands on its own', 'සෑම සමාගමක්ම ස්වාධීනයි'), ('Every Citadel company has its own focus, its own team and its own website, so clients deal with specialists.', 'සෑම Citadel සමාගමකටම තමන්ගේම අවධානය, කණ්ඩායම සහ වෙබ් අඩවිය ඇති නිසා ගනුදෙනුකරුවන් කටයුතු කරන්නේ විශේෂඥයන් සමඟයි.')),
  (('One standard across the group', 'සමූහය පුරා එක ප්‍රමිතියක්'), ('The group sets how its companies treat clients, handle information and deliver their work.', 'සමූහයේ සමාගම් ගනුදෙනුකරුවන් සමඟ කටයුතු කරන ආකාරය, තොරතුරු හසුරුවන ආකාරය සහ වැඩ ලබා දෙන ආකාරය සමූහය විසින් තීරණය කරයි.')),
  (('Built in Sri Lanka, built to grow', 'ශ්‍රී ලංකාවේ ගොඩනැගූ, වර්ධනය වීමට ගොඩනැගූ'), ('Citadel Triad is headquartered in Colombo and adds new companies step by step, one field at a time.', 'Citadel Triad හි මූලස්ථානය කොළඹ වන අතර, එක් ක්ෂේත්‍රයක් බැගින් පියවරෙන් පියවර නව සමාගම් එක් කරයි.')),
]

GROUP_FACTS = [
  (('Headquarters', 'මූලස්ථානය'), ('Colombo, Sri Lanka', 'කොළඹ, ශ්‍රී ලංකාව')),
  (('Operating company', 'ක්‍රියාත්මක සමාගම'), ('Citadel IT Solutions', 'Citadel IT Solutions')),
  (('Next company', 'ඊළඟ සමාගම'), ('Citadel Triad Technologies', 'Citadel Triad Technologies')),
  (('Every company has', 'සෑම සමාගමකටම ඇත'), ('Its own team and website', 'තමන්ගේම කණ්ඩායමක් සහ වෙබ් අඩවියක්')),
]

ROADMAP = [
  (('Citadel IT Solutions: operating', 'Citadel IT Solutions: ක්‍රියාත්මකයි'), ('Technology for businesses, starting with Citadel POS.', 'Citadel POS වලින් ආරම්භ වන, ව්‍යාපාර සඳහා තාක්ෂණය.')),
  (('Citadel Triad Technologies: next', 'Citadel Triad Technologies: ඊළඟට'), ('The group\'s own products in IoT and innovation.', 'IoT සහ නවෝත්පාදන ක්ෂේත්‍රයේ සමූහයේම නිෂ්පාදන.')),
  (('Citadel Real Estate: planned', 'Citadel Real Estate: සැලසුම් කර ඇත'), ('Real estate. Details will be published when it launches.', 'නිශ්චල දේපළ. දියත් කළ විට විස්තර ප්‍රකාශයට පත් කෙරේ.')),
  (('Further companies: planned', 'තවත් සමාගම්: සැලසුම් කර ඇත'), ('New companies will be announced as they are ready.', 'නව සමාගම් සූදානම් වූ විට නිවේදනය කෙරේ.')),
]

def build_group():
    main = (home_hero('g.home.hero', ('CITADEL TRIAD GROUP · COLOMBO, SRI LANKA', 'CITADEL TRIAD සමූහය · කොළඹ, ශ්‍රී ලංකාව'),
              ('Specialist companies. One trusted group.', 'විශේෂඥ සමාගම්. විශ්වාසනීය එක් සමූහයක්.'),
              ('Citadel Triad is a Sri Lankan group of companies. Each company focuses on one field and runs its own business and website, backed by the group.',
               'Citadel Triad යනු ශ්‍රී ලාංකේය සමාගම් සමූහයකි. සෑම සමාගමක්ම එක් ක්ෂේත්‍රයක් කෙරෙහි අවධානය යොමු කරමින්, සමූහයේ සහාය ඇතිව තමන්ගේම ව්‍යාපාරය සහ වෙබ් අඩවිය පවත්වාගෙන යයි.'),
              btn('companies.html', 'g.home.hero.cta1', 'Our companies', 'අපගේ සමාගම්') + btn('contact.html', 'g.home.hero.cta2', 'Contact the group', 'සමූහය අමතන්න', kind='ghost'))
        + f'<section class="grp-section grp-facts-band" aria-label="Citadel Triad at a glance">{facts("g.facts", GROUP_FACTS)}</section>'
        + section(head_block('g.home.cos', ('OUR COMPANIES', 'අපගේ සමාගම්'), ('The companies of Citadel Triad', 'Citadel Triad හි සමාගම්'),
              ('Each company has its own website. Citadel IT Solutions is operating now, Citadel Triad Technologies is next, and Citadel Real Estate is planned.',
               'සෑම සමාගමකටම තමන්ගේම වෙබ් අඩවියක් ඇත. Citadel IT Solutions දැනට ක්‍රියාත්මකයි, ඊළඟට Citadel Triad Technologies පැමිණෙන අතර, Citadel Real Estate සැලසුම් කර ඇත.'),
              row_btn=btn('companies.html', 'g.home.cos.all', 'Group structure', 'සමූහ ව්‍යුහය', kind='outline')) + company_cards(), cls='home-section')
        + split('g.home.dir', ('OUR DIRECTION', 'අපගේ දිශාව'), ('Growing one company at a time', 'වරකට එක් සමාගමක් බැගින් වර්ධනය වීම'),
              ('Citadel Triad enters one field at a time. Each new company is set up with its own team and website, and joins the group only when it is ready to serve clients well.',
               'Citadel Triad වරකට එක් ක්ෂේත්‍රයකට පිවිසෙයි. සෑම නව සමාගමක්ම තමන්ගේම කණ්ඩායමක් සහ වෙබ් අඩවියක් සමඟ පිහිටුවනු ලබන අතර, ගනුදෙනුකරුවන්ට හොඳින් සේවය කිරීමට සූදානම් වූ විට පමණක් සමූහයට එක් වේ.'),
              None, btn('about.html', 'g.home.dir.cta', 'About the group', 'සමූහය ගැන'), ROADMAP)
        + section(head_block('g.home.how', ('HOW THE GROUP WORKS', 'සමූහය ක්‍රියා කරන ආකාරය'), ('What every Citadel company shares', 'සෑම Citadel සමාගමක්ම බෙදාගන්නා දේ'), None)
              + features('g.shared', SHARED_FEATURES), cls='home-section')
        + cta('g.cta', ('Talk to Citadel Triad', 'Citadel Triad සමඟ කතා කරන්න'),
              ('Tell us what you need and we will connect you with the right Citadel company.', 'ඔබට අවශ්‍ය දේ අපට කියන්න. අපි ඔබව නිවැරදි Citadel සමාගම සමඟ සම්බන්ධ කරන්නෙමු.'),
              'contact.html', ('Contact us', 'අප අමතන්න')))
    page('index.html', 'group', 'home', ('Citadel Triad | Group of Companies, Sri Lanka', 'Citadel Triad | සමාගම් සමූහය, ශ්‍රී ලංකාව'),
         'Citadel Triad is a Sri Lankan group of companies headquartered in Colombo. Its first company, Citadel IT Solutions, provides Citadel POS and business technology services.',
         main, main_cls='home-page', ld=ORG)

    roadmap = steps('g.cos.road', ROADMAP)
    main = (hero('g.cos.hero', ('OUR COMPANIES', 'අපගේ සමාගම්'), ('The Citadel Triad Group', 'Citadel Triad සමූහය'),
                 ('Citadel Triad is the parent company. Each business it starts is a separate company with its own focus, team and website.',
                  'Citadel Triad යනු මව් සමාගමයි. එය ආරම්භ කරන සෑම ව්‍යාපාරයක්ම තමන්ගේම අවධානය, කණ්ඩායම සහ වෙබ් අඩවිය සහිත වෙනම සමාගමකි.'),
                 btn(IT + '/', 'g.cos.hero.cta1', 'Citadel IT Solutions', 'Citadel IT Solutions') + btn('contact.html', 'g.cos.hero.cta2', 'Contact us', 'අප අමතන්න', kind='ghost'))
        + section(head_block('g.cos.struct', ('GROUP STRUCTURE', 'සමූහ ව්‍යුහය'), ('How the group is organised', 'සමූහය සංවිධානය වී ඇති ආකාරය'), None)
              + '<div class="grp-org"><div class="grp-parent"><div class="grp-parent-logo"><img src="assets/images/CTWH1.png" alt="" width="40" height="40" loading="lazy" decoding="async"></div><div>'
              + tx('div', 'g.cos.parent.label', 'Parent company', 'මව් සමාගම', cls='grp-parent-label font-sinhala-heading')
              + tx('div', 'g.cos.parent.name', 'Citadel Triad', 'Citadel Triad', cls='grp-parent-name')
              + tx('p', 'g.cos.parent.desc', 'Owns the group\'s companies, sets group strategy and standards, and supports each company as it grows.', 'සමූහයේ සමාගම්වල හිමිකරු වන අතර, සමූහ උපාය මාර්ග සහ ප්‍රමිතීන් තීරණය කර, සෑම සමාගමකටම වර්ධනය වීමට සහාය දෙයි.', cls='grp-parent-desc font-sinhala-body')
              + '</div></div><div class="grp-connector" aria-hidden="true"></div>' + company_cards() + '</div>')
        + section(head_block('g.cos.road', ('ROADMAP', 'ඉදිරි සැලැස්ම'), ('How the group is growing', 'සමූහය වර්ධනය වන ආකාරය'), None) + roadmap)
        + cta('g.cta', ('Talk to Citadel Triad', 'Citadel Triad සමඟ කතා කරන්න'),
              ('Tell us what you need and we will connect you with the right Citadel company.', 'ඔබට අවශ්‍ය දේ අපට කියන්න. අපි ඔබව නිවැරදි Citadel සමාගම සමඟ සම්බන්ධ කරන්නෙමු.'),
              'contact.html', ('Contact us', 'අප අමතන්න')))
    page('companies.html', 'group', 'companies', ('Our Companies | Citadel Triad', 'අපගේ සමාගම් | Citadel Triad'),
         'The companies of the Citadel Triad Group: Citadel IT Solutions, operating now; Citadel Triad Technologies, the next company, for IoT and innovation; and Citadel Real Estate, planned.', main, ld=ORG)

    main = (hero('g.about.hero', ('ABOUT THE GROUP', 'සමූහය ගැන'), ('About Citadel Triad', 'Citadel Triad ගැන'),
                 ('A group of companies headquartered in Colombo, Sri Lanka, building specialist businesses one field at a time.',
                  'එක් ක්ෂේත්‍රයක් බැගින් විශේෂඥ ව්‍යාපාර ගොඩනගන, කොළඹ, ශ්‍රී ලංකාවේ මූලස්ථානය පිහිටි සමාගම් සමූහයකි.'))
        + section('<div class="grp-intro">' + head_block('g.about.who', ('WHO WE ARE', 'අපි කවුද'), ('A parent company for specialist businesses', 'විශේෂඥ ව්‍යාපාර සඳහා මව් සමාගමක්'),
              ('Citadel Triad does not sell services under its own name. It builds and owns separate companies, each run by people who know that field, and gives them the backing of a group.',
               'Citadel Triad තමන්ගේම නමින් සේවා අලෙවි නොකරයි. එය එම ක්ෂේත්‍රය හොඳින් දන්නා අය විසින් පවත්වාගෙන යන වෙනම සමාගම් ගොඩනගා, ඒවාට සමූහයක සහාය ලබා දෙයි.'))
              + facts('g.facts', GROUP_FACTS, cls='grp-facts grp-facts-panel') + '</div>')
        + section(head_block('g.about.role', ('WHAT THE GROUP DOES', 'සමූහය කරන දේ'), ('The role of Citadel Triad', 'Citadel Triad හි කාර්යභාරය'), None)
              + features('g.about.roles', [
                  (('Starts new companies', 'නව සමාගම් ආරම්භ කරයි'), ('Chooses the fields the group enters and sets up a company for each one.', 'සමූහය ඇතුළු වන ක්ෂේත්‍ර තෝරා, එක් එක් ක්ෂේත්‍රය සඳහා සමාගමක් පිහිටුවයි.')),
                  (('Sets standards', 'ප්‍රමිතීන් තීරණය කරයි'), ('Defines how every company works with clients, protects information and delivers.', 'සෑම සමාගමක්ම ගනුදෙනුකරුවන් සමඟ කටයුතු කරන, තොරතුරු ආරක්ෂා කරන සහ සේවා සපයන ආකාරය නිර්වචනය කරයි.')),
                  (('Supports each company', 'සෑම සමාගමකටම සහාය දෙයි'), ('Shares brand, leadership and resources so each company can focus on its clients.', 'සෑම සමාගමකටම තම ගනුදෙනුකරුවන් කෙරෙහි අවධානය යොමු කිරීමට හැකි වන සේ සන්නාමය, නායකත්වය සහ සම්පත් බෙදා ගනී.')),
              ]))
        + section(head_block('g.about.shared', ('OUR PRINCIPLES', 'අපගේ මූලධර්ම'), ('What every Citadel company shares', 'සෑම Citadel සමාගමක්ම බෙදාගන්නා දේ'), None) + features('g.shared', SHARED_FEATURES))
        + cta('g.cta', ('Talk to Citadel Triad', 'Citadel Triad සමඟ කතා කරන්න'),
              ('Tell us what you need and we will connect you with the right Citadel company.', 'ඔබට අවශ්‍ය දේ අපට කියන්න. අපි ඔබව නිවැරදි Citadel සමාගම සමඟ සම්බන්ධ කරන්නෙමු.'),
              'contact.html', ('Contact us', 'අප අමතන්න')))
    page('about.html', 'group', 'about', ('About | Citadel Triad', 'අප ගැන | Citadel Triad'),
         'About Citadel Triad, a Sri Lankan group of companies headquartered in Colombo, and the principles every Citadel company shares.', main, ld=ORG)

    contact_page('contact.html', 'group', 'g', [
        ('Citadel IT Solutions', 'Citadel IT Solutions'), ('Citadel Triad Technologies', 'Citadel Triad Technologies'), ('Citadel Real Estate', 'Citadel Real Estate'),
        ('Partnerships and investment', 'හවුල්කාරිත්ව සහ ආයෝජන'), ('Careers', 'රැකියා'), ('Something else', 'වෙනත් දෙයක්')],
        ('Contact Citadel Triad', 'Citadel Triad අමතන්න'),
        ('Send us a message and we will pass it to the right Citadel company.', 'අපට පණිවිඩයක් එවන්න. අපි එය නිවැරදි Citadel සමාගම වෙත යොමු කරන්නෙමු.'),
        'Contact the Citadel Triad Group in Colombo, Sri Lanka, by WhatsApp, phone or email.', ORG)
    # ---- Citadel Triad Technologies: landing page until the company has its own website.
    main = (hero('g.tech.hero', ('CITADEL TRIAD TECHNOLOGIES · NEXT COMPANY', 'CITADEL TRIAD TECHNOLOGIES · ඊළඟ සමාගම'),
                 ('IoT and innovation, built as our own products.', 'IoT සහ නවෝත්පාදන, අපේම නිෂ්පාදන ලෙස ගොඩනගා.'),
                 ('Citadel Triad Technologies is the next company of the Citadel Triad Group. It will design and build its own products in IoT and innovation. This page will grow as the first products are ready.',
                  'Citadel Triad Technologies යනු Citadel Triad සමූහයේ ඊළඟ සමාගමයි. එය IoT සහ නවෝත්පාදන ක්ෂේත්‍රයේ තමන්ගේම නිෂ්පාදන නිර්මාණය කර ගොඩනගනු ඇත. පළමු නිෂ්පාදන සූදානම් වන විට මෙම පිටුව වර්ධනය වේ.'),
                 btn('contact.html', 'g.tech.hero.cta1', 'Talk to us', 'අප අමතන්න') + btn('companies.html', 'g.tech.hero.cta2', 'Our companies', 'අපගේ සමාගම්', kind='ghost'))
        + f'<section class="grp-section grp-facts-band" aria-label="Citadel Triad Technologies at a glance">' + facts('g.tech.facts', [
              (('Status', 'තත්ත්වය'), ('Next company, in preparation', 'ඊළඟ සමාගම, සූදානම් වෙමින්')),
              (('Focus', 'අවධානය'), ('IoT and innovation', 'IoT සහ නවෝත්පාදන')),
              (('Part of', 'අයත් වන්නේ'), ('Citadel Triad Group', 'Citadel Triad සමූහය')),
              (('Based in', 'පිහිටීම'), ('Colombo, Sri Lanka', 'කොළඹ, ශ්‍රී ලංකාව'))]) + '</section>'
        + section(head_block('g.tech.what', ('WHAT WE WILL WORK ON', 'අප කටයුතු කරන්නේ'), ('Our own products, from idea to device', 'අදහසේ සිට උපාංගය දක්වා, අපේම නිෂ්පාදන'),
              ('Citadel IT Solutions serves businesses with IT services. Citadel Triad Technologies is different: it builds products that Citadel owns.',
               'Citadel IT Solutions ව්‍යාපාරවලට IT සේවා සපයයි. Citadel Triad Technologies වෙනස් ය: එය Citadel සතු නිෂ්පාදන ගොඩනගයි.'))
              + features('g.tech.areas', [
                  (('IoT products', 'IoT නිෂ්පාදන'), ('Connected devices and sensors that measure, monitor and report, with the software and apps to run them.', 'මැනීම, නිරීක්ෂණය සහ වාර්තා කිරීම සිදු කරන සම්බන්ධිත උපාංග සහ සංවේදක, ඒවා ක්‍රියාත්මක කිරීමට මෘදුකාංග සහ යෙදුම් සමඟ.')),
                  (('Innovation', 'නවෝත්පාදන'), ('New ideas tested as small pilots with real users before they become products.', 'නිෂ්පාදන බවට පත් වීමට පෙර සැබෑ පරිශීලකයන් සමඟ කුඩා පරීක්ෂණ ලෙස අත්හදා බලන නව අදහස්.')),
                  (('Built in Sri Lanka', 'ශ්‍රී ලංකාවේ ගොඩනගා'), ('Designed and built by the group in Colombo, for local needs first.', 'පළමුව දේශීය අවශ්‍යතා සඳහා, කොළඹ සමූහය විසින් නිර්මාණය කර ගොඩනගා.')),
              ]), cls='home-section')
        + section(head_block('g.tech.group', ('IN THE GROUP', 'සමූහය තුළ'), ('Where Citadel Triad Technologies fits', 'Citadel Triad Technologies ගැළපෙන තැන'), None) + steps('g.cos.road', ROADMAP))
        + cta('g.tech.cta', ('Interested in what we are building?', 'අප ගොඩනගන දේ ගැන උනන්දුද?'),
              ('Partners, pilot customers and people who want to join the team can reach us now.', 'හවුල්කරුවන්, පරීක්ෂණ ගනුදෙනුකරුවන් සහ කණ්ඩායමට එක්වීමට කැමති අයට දැන් අප හා සම්බන්ධ විය හැක.'),
              'contact.html', ('Contact us', 'අප අමතන්න')))
    page('technologies.html', 'group', 'technologies', ('Citadel Triad Technologies | IoT and Innovation', 'Citadel Triad Technologies | IoT සහ නවෝත්පාදන'),
         'Citadel Triad Technologies is the next company of the Citadel Triad Group in Colombo, Sri Lanka, building its own products in IoT and innovation.', main, ld=ORG)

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
                     'contact.html', ('Contact us', 'අප අමතන්න'))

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

def service_page(path, pid, key, title, desc_meta, kicker, h1, lead, what_title, items, approach_title, approach, extra=''):
    main = (hero(f'it.{key}.hero', kicker, h1, lead, btn('contact.html', f'it.{key}.hero.cta', 'Talk to us', 'අප සමඟ කතා කරන්න'))
            + section(head_block(f'it.{key}.what', ('WHAT WE DO', 'අප කරන දේ'), what_title, None) + features(f'it.{key}.items', items))
            + extra
            + section(head_block(f'it.{key}.how', ('HOW IT WORKS', 'එය ක්‍රියා කරන ආකාරය'), approach_title, None) + steps(f'it.{key}.steps', approach))
            + IT_CTA())
    page(path, 'it', pid, title, desc_meta, main, ld=IT_ORG)

def build_it():
    cap = '<div class="cap-grid">' + ''.join(
        f'<a href="{href}" class="cap-card{" is-lead" if k == "pos" else ""}">' + tx('span', f'it.svc.{k}.by', *by, cls='cap-by')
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
        + section(head_block('it.home.how', ('HOW WE WORK', 'අප වැඩ කරන ආකාරය'), ('A clear process from first call to long-term support', 'පළමු ඇමතුමේ සිට දිගුකාලීන සහාය දක්වා පැහැදිලි ක්‍රියාවලියක්'), None,
              row_btn=btn('how-we-work.html', 'it.home.how.more', 'How we work', 'අප වැඩ කරන ආකාරය', kind='outline')) + steps('it.how', HOW), cls='home-section')
        + GROUP_NOTE() + IT_CTA())
    page('it/index.html', 'it', 'it-home', ('Citadel IT Solutions | Citadel POS and Business Technology, Sri Lanka', 'Citadel IT Solutions | Citadel POS සහ ව්‍යාපාර තාක්ෂණය, ශ්‍රී ලංකාව'),
         'Citadel IT Solutions, a Citadel Triad company in Colombo: Citadel POS, digital marketing, business automation and IT infrastructure management.',
         main, main_cls='home-page', ld=IT_ORG)

    # ---- POS: the owner's interactive page (3D POS scene, product mock-up, plans), ported from Citadel-Triad-Org/citadel-triad-web.
    # Body lives in scripts/pages/it-pos.body.html; its text lives under "posx" in js/pos-i18n.js.
    page('it/pos.html', 'it', 'pos', ('Citadel POS | Point of Sale by Citadel IT Solutions', 'Citadel POS | Citadel IT Solutions විසින් විකුණුම් පද්ධතිය'),
         'Citadel POS is a point-of-sale system for retail shops, supermarkets, restaurants and pharmacies in Sri Lanka, set up, installed and supported by Citadel IT Solutions.',
         open('scripts/pages/it-pos.body.html').read(), ld=IT_ORG, raw_body=True,
         extra_css='\n  <link rel="stylesheet" href="css/pos.css" />', extra_js='\n  <script src="js/pos.js" defer></script>',
         pre_js='\n  <script src="js/pos-i18n.js" defer></script>')

    service_page('it/digital-marketing.html', 'digital-marketing', 'dm', ('Digital Marketing | Citadel IT Solutions', 'ඩිජිටල් අලෙවිකරණය | Citadel IT Solutions'),
        'Digital marketing from Citadel IT Solutions: websites, social media, search, online advertising and content for businesses in Sri Lanka.',
        ('DIGITAL MARKETING', 'ඩිජිටල් අලෙවිකරණය'), ('A strong digital presence for your business.', 'ඔබේ ව්‍යාපාරයට ශක්තිමත් ඩිජිටල් පැවැත්මක්.'),
        ('We help companies get found online, look professional and reach the right customers.', 'සමාගම්වලට මාර්ගගතව සොයාගැනීමට, වෘත්තීය පෙනුමක් ලබා ගැනීමට සහ නිවැරදි ගනුදෙනුකරුවන් වෙත ළඟා වීමට අපි උදව් කරමු.'),
        ('Everything your business needs online', 'ඔබේ ව්‍යාපාරයට මාර්ගගතව අවශ්‍ය සියල්ල'),
        [(('Websites', 'වෙබ් අඩවි'), ('Fast, mobile-friendly company websites in English and Sinhala.', 'ඉංග්‍රීසි සහ සිංහල භාෂාවෙන් වේගවත්, ජංගම දුරකථනයට ගැළපෙන සමාගම් වෙබ් අඩවි.')),
         (('Social media', 'සමාජ මාධ්‍ය'), ('Planning, posting and managing your Facebook, Instagram, TikTok and LinkedIn pages.', 'ඔබේ Facebook, Instagram, TikTok සහ LinkedIn පිටු සැලසුම් කිරීම, පළ කිරීම සහ කළමනාකරණය.')),
         (('Search and maps', 'සෙවුම් සහ සිතියම්'), ('Search engine optimisation and a complete Google Business Profile so customers find you.', 'ගනුදෙනුකරුවන්ට ඔබව සොයාගත හැකි වන සේ සෙවුම් යන්ත්‍ර ප්‍රශස්තකරණය සහ සම්පූර්ණ Google Business Profile.')),
         (('Online advertising', 'මාර්ගගත දැන්වීම්'), ('Google and Meta ad campaigns with clear budgets and results.', 'පැහැදිලි අයවැය සහ ප්‍රතිඵල සහිත Google සහ Meta දැන්වීම් ව්‍යාපාර.')),
         (('Content and design', 'අන්තර්ගතය සහ නිර්මාණය'), ('Photos, graphics, short videos and copy that match your brand.', 'ඔබේ සන්නාමයට ගැළපෙන ඡායාරූප, ග්‍රැෆික්, කෙටි වීඩියෝ සහ පිටපත්.')),
         (('Monthly reporting', 'මාසික වාර්තා'), ('A simple monthly report on what was done and what it achieved.', 'කළ දේ සහ එයින් ලැබූ ප්‍රතිඵල පිළිබඳ සරල මාසික වාර්තාවක්.'))],
        ('From first meeting to monthly results', 'පළමු හමුවේ සිට මාසික ප්‍රතිඵල දක්වා'),
        [(('Review', 'සමාලෝචනය'), ('We look at your current website, pages and competitors.', 'ඔබේ වත්මන් වෙබ් අඩවිය, පිටු සහ තරඟකරුවන් අපි පරීක්ෂා කරමු.')),
         (('Plan', 'සැලසුම'), ('We agree goals, channels and a monthly budget with you.', 'ඉලක්ක, නාලිකා සහ මාසික අයවැයක් අපි ඔබ සමඟ එකඟ වෙමු.')),
         (('Build and run', 'ගොඩනැගීම සහ ක්‍රියාත්මක කිරීම'), ('We build what is needed and run your channels every week.', 'අවශ්‍ය දේ ගොඩනගා සෑම සතියකම ඔබේ නාලිකා ක්‍රියාත්මක කරමු.')),
         (('Report and improve', 'වාර්තා කිරීම සහ වැඩිදියුණු කිරීම'), ('Each month we report results and adjust the plan.', 'සෑම මසකම ප්‍රතිඵල වාර්තා කර සැලැස්ම සකස් කරමු.'))])

    service_page('it/automation.html', 'automation', 'auto', ('Business Automation | Citadel IT Solutions', 'ව්‍යාපාර ස්වයංක්‍රීයකරණය | Citadel IT Solutions'),
        'Business automation from Citadel IT Solutions: automating workflows, approvals, data entry, reports and notifications for companies in Sri Lanka.',
        ('BUSINESS AUTOMATION', 'ව්‍යාපාර ස්වයංක්‍රීයකරණය'), ('Less manual work. Fewer mistakes.', 'අඩු අතින් කරන වැඩ. අඩු වැරදි.'),
        ('We find the repeated tasks in your company and automate them, so your team can focus on customers.', 'ඔබේ සමාගමේ නැවත නැවත කරන කාර්යයන් සොයාගෙන ඒවා ස්වයංක්‍රීය කරන නිසා ඔබේ කණ්ඩායමට ගනුදෙනුකරුවන් කෙරෙහි අවධානය යොමු කළ හැක.'),
        ('What we automate', 'අප ස්වයංක්‍රීය කරන දේ'),
        [(('Workflows and approvals', 'කාර්ය ප්‍රවාහ සහ අනුමැතීන්'), ('Requests, approvals and hand-offs that move on their own, with a record of every step.', 'සෑම පියවරකම වාර්තාවක් සමඟ, තනිවම ඉදිරියට යන ඉල්ලීම්, අනුමැතීන් සහ භාරදීම්.')),
         (('Data entry', 'දත්ත ඇතුළත් කිරීම'), ('Moving information between forms, spreadsheets and systems without retyping it.', 'නැවත ටයිප් නොකර ආකෘති, පැතුරුම්පත් සහ පද්ධති අතර තොරතුරු ගෙන යාම.')),
         (('Reports and dashboards', 'වාර්තා සහ උපකරණ පුවරු'), ('Reports that build themselves and arrive on time.', 'තනිවම සැකසී නියමිත වේලාවට ලැබෙන වාර්තා.')),
         (('Notifications', 'දැනුම්දීම්'), ('Automatic email, SMS or WhatsApp messages to staff and customers.', 'කාර්ය මණ්ඩලයට සහ ගනුදෙනුකරුවන්ට ස්වයංක්‍රීය ඊමේල්, SMS හෝ WhatsApp පණිවිඩ.')),
         (('Connecting your systems', 'ඔබේ පද්ධති සම්බන්ධ කිරීම'), ('Linking your POS, accounts, website and other tools so they share data.', 'දත්ත බෙදා ගැනීමට ඔබේ POS, ගිණුම්, වෙබ් අඩවිය සහ වෙනත් මෙවලම් සම්බන්ධ කිරීම.')),
         (('Internal tools', 'අභ්‍යන්තර මෙවලම්'), ('Simple custom tools for jobs that off-the-shelf software does not cover.', 'සාමාන්‍ය මෘදුකාංගවලින් ආවරණය නොවන කාර්යයන් සඳහා සරල විශේෂිත මෙවලම්.'))],
        ('How an automation project runs', 'ස්වයංක්‍රීයකරණ ව්‍යාපෘතියක් ක්‍රියාත්මක වන ආකාරය'),
        [(('Map', 'සිතියම්ගත කිරීම'), ('We sit with your team and map how the work is done today.', 'අද වැඩ කරන ආකාරය සිතියම්ගත කිරීමට අපි ඔබේ කණ්ඩායම සමඟ වාඩි වෙමු.')),
         (('Choose', 'තෝරා ගැනීම'), ('We pick the tasks where automation saves the most time.', 'ස්වයංක්‍රීයකරණයෙන් වැඩිම කාලයක් ඉතිරි වන කාර්යයන් අපි තෝරා ගනිමු.')),
         (('Build and test', 'ගොඩනැගීම සහ පරීක්ෂාව'), ('We build the automation and test it with real examples before switching it on.', 'ස්වයංක්‍රීයකරණය ගොඩනගා, ක්‍රියාත්මක කිරීමට පෙර සැබෑ උදාහරණ සමඟ පරීක්ෂා කරමු.')),
         (('Hand over and support', 'භාරදීම සහ සහාය'), ('We train your team and keep it running as your business changes.', 'ඔබේ කණ්ඩායම පුහුණු කර, ඔබේ ව්‍යාපාරය වෙනස් වන විට එය ක්‍රියාත්මකව තබා ගනිමු.'))])

    service_page('it/it-infrastructure.html', 'it-infrastructure', 'infra', ('IT Infrastructure Management | Citadel IT Solutions', 'IT යටිතල පහසුකම් කළමනාකරණය | Citadel IT Solutions'),
        'IT infrastructure management from Citadel IT Solutions: support, networks, cloud and email, backups, security and devices for companies in Sri Lanka.',
        ('IT INFRASTRUCTURE MANAGEMENT', 'IT යටිතල පහසුකම් කළමනාකරණය'), ('Your company\'s IT, looked after.', 'ඔබේ සමාගමේ IT, රැකබලා ගනු ලැබේ.'),
        ('We manage the computers, networks, cloud accounts and security your business runs on, so problems are fixed and prevented.', 'ඔබේ ව්‍යාපාරය රඳා පවතින පරිගණක, ජාල, වලාකුළු ගිණුම් සහ ආරක්ෂාව අපි කළමනාකරණය කරන නිසා ගැටලු විසඳී, වළක්වනු ලැබේ.'),
        ('What we manage', 'අප කළමනාකරණය කරන දේ'),
        [(('IT support', 'IT සහාය'), ('One number to call when something stops working, with remote and on-site help.', 'යමක් ක්‍රියා නොකරන විට ඇමතීමට එක් අංකයක්, දුරස්ථ සහ ස්ථානීය සහාය සමඟ.')),
         (('Networks and Wi-Fi', 'ජාල සහ Wi-Fi'), ('Office networks, Wi-Fi, firewalls and internet connections.', 'කාර්යාල ජාල, Wi-Fi, ෆයර්වෝල් සහ අන්තර්ජාල සම්බන්ධතා.')),
         (('Cloud and email', 'වලාකුළ සහ ඊමේල්'), ('Microsoft 365, Google Workspace, company email and file sharing.', 'Microsoft 365, Google Workspace, සමාගම් ඊමේල් සහ ගොනු බෙදාගැනීම.')),
         (('Backups', 'උපස්ථ'), ('Regular backups of important data, checked so they can be restored.', 'වැදගත් දත්තවල නිතිපතා උපස්ථ, නැවත ලබා ගත හැකි දැයි පරීක්ෂා කර.')),
         (('Security', 'ආරක්ෂාව'), ('Antivirus, updates, user accounts and access, so your data stays protected.', 'ඔබේ දත්ත ආරක්ෂිතව පවතින සේ ප්‍රතිවයිරස, යාවත්කාලීන, පරිශීලක ගිණුම් සහ ප්‍රවේශය.')),
         (('Devices', 'උපාංග'), ('Buying advice, setup and care for computers, printers and other equipment.', 'පරිගණක, මුද්‍රණ යන්ත්‍ර සහ වෙනත් උපකරණ සඳහා මිලදී ගැනීමේ උපදෙස්, සැකසීම සහ නඩත්තුව.'))],
        ('How we take over your IT', 'අප ඔබේ IT භාර ගන්නා ආකාරය'),
        [(('Check', 'පරීක්ෂාව'), ('We list your devices, accounts and network and find the risks.', 'ඔබේ උපාංග, ගිණුම් සහ ජාලය ලැයිස්තුගත කර අවදානම් සොයා ගනිමු.')),
         (('Fix', 'නිවැරදි කිරීම'), ('We fix urgent problems first, then tidy up the rest.', 'හදිසි ගැටලු මුලින්ම විසඳා, ඉතිරිය පිළිවෙළට සකසමු.')),
         (('Manage', 'කළමනාකරණය'), ('We look after updates, backups and support every month.', 'සෑම මසකම යාවත්කාලීන, උපස්ථ සහ සහාය අපි බලාගනිමු.')),
         (('Plan ahead', 'ඉදිරි සැලසුම'), ('We advise you on what to upgrade and when, before it fails.', 'අසාර්ථක වීමට පෙර කුමක් සහ කවදා යාවත්කාලීන කළ යුතුද යන්න අපි උපදෙස් දෙමු.'))])

    # ---- Industries
    main = (hero('it.indp.hero', ('INDUSTRIES', 'කර්මාන්ත'), ('Built for the businesses we serve.', 'අප සේවය කරන ව්‍යාපාර සඳහා ගොඩනගා ඇත.'),
                 ('Citadel POS is set up for four industries today. Our marketing, automation and IT services work for companies of any kind.',
                  'Citadel POS අද කර්මාන්ත හතරක් සඳහා සකසා ඇත. අපගේ අලෙවිකරණ, ස්වයංක්‍රීයකරණ සහ IT සේවා ඕනෑම වර්ගයක සමාගම් සඳහා ක්‍රියා කරයි.'))
        + section(head_block('it.indp.pos', ('CITADEL POS', 'CITADEL POS'), ('Industries Citadel POS is set up for', 'Citadel POS සකසා ඇති කර්මාන්ත'),
              ('Each industry gets the core system plus the modules it needs.', 'සෑම කර්මාන්තයකටම මූලික පද්ධතිය සහ එයට අවශ්‍ය මොඩියුල ලැබේ.')) + industry_cards('it.ind'))
        + section(head_block('it.indp.other', ('OTHER SERVICES', 'වෙනත් සේවා'), ('For every kind of company', 'සෑම වර්ගයකම සමාගම් සඳහා'),
              ('Digital marketing, business automation and IT infrastructure management are not tied to one industry. Tell us about your business and we will tell you how we can help.',
               'ඩිජිටල් අලෙවිකරණය, ව්‍යාපාර ස්වයංක්‍රීයකරණය සහ IT යටිතල පහසුකම් කළමනාකරණය එක් කර්මාන්තයකට සීමා නොවේ. ඔබේ ව්‍යාපාරය ගැන අපට කියන්න. අපට උදව් කළ හැකි ආකාරය අපි කියන්නෙමු.')))
        + IT_CTA())
    page('it/industries.html', 'it', 'industries', ('Industries | Citadel IT Solutions', 'කර්මාන්ත | Citadel IT Solutions'),
         'Industries served by Citadel IT Solutions. Citadel POS is set up for retail shops, supermarkets, restaurants and pharmacies.', main, ld=IT_ORG)

    # ---- How we work
    main = (hero('it.howp.hero', ('HOW WE WORK', 'අප වැඩ කරන ආකාරය'), ('Clear steps, no surprises.', 'පැහැදිලි පියවර, අනපේක්ෂිත දේ නැත.'),
                 ('Every project at Citadel IT Solutions follows the same four steps, whether it is a POS install, a website or an IT takeover.',
                  'POS ස්ථාපනයක්, වෙබ් අඩවියක් හෝ IT භාරගැනීමක් වුවද, Citadel IT Solutions හි සෑම ව්‍යාපෘතියක්ම එකම පියවර හතර අනුගමනය කරයි.'))
        + section(head_block('it.howp.steps', ('OUR PROCESS', 'අපගේ ක්‍රියාවලිය'), ('From first call to long-term support', 'පළමු ඇමතුමේ සිට දිගුකාලීන සහාය දක්වා'), None) + steps('it.how', HOW))
        + section(head_block('it.howp.prin', ('OUR PRINCIPLES', 'අපගේ මූලධර්ම'), ('What you can expect from us', 'ඔබට අපෙන් අපේක්ෂා කළ හැකි දේ'), None)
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
        'Contact Citadel IT Solutions in Colombo, Sri Lanka, by WhatsApp, phone or email for Citadel POS, digital marketing, automation and IT infrastructure.', IT_ORG)
    page_404('it/404.html', 'it')

# ------------------------------------------------------------------ chrome strings (used by js/app.js)
def chrome_strings():
    C = [
     ('chrome.group.nav.companies', 'Our Companies', 'අපගේ සමාගම්'), ('chrome.group.nav.it', 'Citadel IT Solutions', 'Citadel IT Solutions'),
     ('chrome.group.nav.about', 'About', 'අප ගැන'), ('chrome.group.summary', 'Citadel Triad is a Sri Lankan group of companies, headquartered in Colombo.', 'Citadel Triad යනු කොළඹ මූලස්ථානය පිහිටි ශ්‍රී ලාංකේය සමාගම් සමූහයකි.'),
     ('chrome.group.tagline', 'Specialist companies. One trusted group.', 'විශේෂඥ සමාගම්. විශ්වාසනීය එක් සමූහයක්.'),
     ('chrome.group.copyright', '© 2026 Citadel Triad. All rights reserved. Colombo, Sri Lanka.', '© 2026 Citadel Triad. සියලු හිමිකම් ඇවිරිණි. කොළඹ, ශ්‍රී ලංකාව.'),
     ('chrome.group.footer.companiesTitle', 'Our companies', 'අපගේ සමාගම්'), ('chrome.group.footer.groupTitle', 'The group', 'සමූහය'),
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
     ('chrome.it.footer.groupHome', 'Group home', 'සමූහයේ මුල් පිටුව'), ('chrome.it.footer.groupCompanies', 'Our companies', 'අපගේ සමාගම්'),
     ('chrome.it.footer.groupAbout', 'About the group', 'සමූහය ගැන'),
     ('chrome.contact.waGreeting', 'Hello Citadel, I am contacting you from your website.', 'ආයුබෝවන් Citadel, මම ඔබේ වෙබ් අඩවියෙන් සම්බන්ධ වෙමි.'),
     ('chrome.contact.waName', 'Name', 'නම'), ('chrome.contact.waCompany', 'Business', 'ව්‍යාපාරය'), ('chrome.contact.waTopic', 'Topic', 'මාතෘකාව'),
     ('chrome.contact.emailSubject', 'Website enquiry', 'වෙබ් අඩවි විමසීම'),
    ]
    for k, en, si in C: T(k, en, si)

SITEMAP = []

def write_sitemaps():
    def sm(base, pages):
        urls = ''.join(f'  <url><loc>{base}/{p}</loc></url>\n' for p in pages)
        return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n'
    open('sitemap.xml', 'w').write(sm(GROUP, ['', 'companies.html', 'technologies.html', 'about.html', 'contact.html']))
    open('it/sitemap.xml', 'w').write(sm(IT, ['', 'pos.html', 'digital-marketing.html', 'automation.html', 'it-infrastructure.html', 'industries.html', 'how-we-work.html', 'contact.html']))
    open('it/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {IT}/sitemap.xml\n')

chrome_strings()
build_group()
build_it()

# ------------------------------------------------------------------ write translations
POS2_TR = json.load(open('scripts/pages/pos2-translations.json'))  # POS page copy (from the owner's original site)
p = 'js/translations.js'
src = open(p).read()
prefix = src[:src.index('=') + 1]
data = json.loads(src[src.index('=') + 1:].strip().rstrip(';'))
DROP = ['home', 'hero', 'metrics', 'tickerAndIntro', 'solutionsSection', 'industriesSection', 'methodologySection', 'aboutSection',
        'flexy', 'itSolutions', 'software', 'bpo', 'industriesPage', 'servicesPage', 'group', 'home2', 'g', 'it', 'chrome', 'pos']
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
write_sitemaps()
print('Pages and translations written.')
