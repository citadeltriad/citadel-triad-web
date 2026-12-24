# Usage: python3 scripts/build-si.py   (run by scripts/build.sh after build-pages.py)
# Writes a static Sinhala copy of every IT site page to it/si/, so search engines can index the
# Sinhala text (until now Sinhala was only swapped in by JavaScript on the English URL).
# The text comes from the same translation bank js/app.js uses (js/translations.js,
# js/translations-si.js and js/pos-i18n.js), applied with the same rules as translateDocumentText():
# an element with data-i18n and no child elements gets the whole text; one with child elements gets
# its first non-blank text node replaced. aria-label, placeholder and title use data-i18n-* keys.
import glob, html, json, os, re, subprocess
from html.parser import HTMLParser

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
IT = 'https://it.citadeltriad.com'
VOID = {'area', 'base', 'br', 'col', 'embed', 'hr', 'img', 'input', 'link', 'meta', 'source', 'track', 'wbr'}
ASSET_ATTRS = {'href', 'src', 'srcset', 'data-src', 'data-hero-light', 'data-hero-dark', 'data-dark', 'data-dark-srcset', 'imagesrcset'}
ASSET_RE = re.compile(r'(^|,\s*)(css/|js/|assets/)')

def load_bank():
    js = r"""
const vm = require('vm'), fs = require('fs');
const ctx = { window: {}, console }; ctx.window.window = ctx.window; vm.createContext(ctx);
for (const f of ['js/translations.js', 'js/translations-si.js', 'js/pos-i18n.js']) vm.runInContext(fs.readFileSync(f, 'utf8'), ctx);
process.stdout.write(JSON.stringify(ctx.window.EXACT_SITE_TRANSLATIONS.si));
"""
    return json.loads(subprocess.run(['node', '-e', js], capture_output=True, text=True, check=True).stdout)

BANK = load_bank()

def si(key):
    v = BANK
    for part in key.split('.'):
        v = v.get(part) if isinstance(v, dict) else None
    return v if isinstance(v, str) else None

class El:
    def __init__(self, tag, attrs, raw):
        self.tag, self.attrs, self.raw, self.children, self.end, self.dirty = tag, attrs, raw, [], '', False

class Tree(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.root = El('#root', [], ''); self.stack = [self.root]
    def _add(self, node): self.stack[-1].children.append(node)
    def handle_starttag(self, tag, attrs):
        el = El(tag, attrs, self.get_starttag_text()); self._add(el)
        if tag not in VOID: self.stack.append(el)
    def handle_startendtag(self, tag, attrs):
        self._add(El(tag, attrs, self.get_starttag_text()))
    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                self.stack[i].end = f'</{tag}>'
                del self.stack[i:]
                return
        self._add(f'</{tag}>')  # stray end tag: keep as written
    def handle_data(self, d): self._add(d)
    def handle_entityref(self, n): self._add(f'&{n};')
    def handle_charref(self, n): self._add(f'&#{n};')
    def handle_comment(self, d): self._add(('raw', f'<!--{d}-->'))
    def handle_decl(self, d): self._add(('raw', f'<!{d}>'))
    def handle_pi(self, d): self._add(('raw', f'<?{d}>'))
    def unknown_decl(self, d): self._add(('raw', f'<![{d}]>'))

def attr(el, name):
    return next((v for k, v in el.attrs if k == name), None)

def set_attr(el, name, value):
    el.attrs = [(k, value if k == name else v) for k, v in el.attrs]
    if not any(k == name for k, _ in el.attrs): el.attrs.append((name, value))
    el.dirty = True

def translate(el, in_counter=False):
    in_counter = in_counter or attr(el, 'data-count-value') is not None
    key = attr(el, 'data-i18n')
    if key and not in_counter and si(key) is not None:
        text = html.escape(si(key), quote=False)
        if not any(isinstance(c, El) for c in el.children):
            el.children = [text]
        else:
            for i, c in enumerate(el.children):
                if isinstance(c, str) and html.unescape(c).strip():
                    el.children[i] = text
                    break
    for a, dkey in (('aria-label', 'data-i18n-aria-label'), ('placeholder', 'data-i18n-placeholder'), ('title', 'data-i18n-title')):
        k = attr(el, dkey)
        if k and attr(el, a) is not None and si(k) is not None:
            set_attr(el, a, si(k))
    for name in ASSET_ATTRS:
        v = attr(el, name)
        if v and ASSET_RE.search(v):
            set_attr(el, name, ASSET_RE.sub(lambda m: m.group(1) + '../' + m.group(2), v))
    for c in el.children:
        if isinstance(c, El): translate(c, in_counter)

def serialize(node):
    if isinstance(node, str): return node
    if isinstance(node, tuple): return node[1]
    out = ''
    if node.tag != '#root':
        if node.dirty:
            a = ''.join(f' {k}' if v is None else f' {k}="{html.escape(v, quote=True)}"' for k, v in node.attrs)
            out = f'<{node.tag}{a}' + (' />' if node.raw.rstrip().endswith('/>') else '>')
        else:
            out = node.raw
    return out + ''.join(serialize(c) for c in node.children) + node.end

def find(el, pred):
    if isinstance(el, El):
        if pred(el): return el
        for c in el.children:
            r = find(c, pred)
            if r: return r
    return None

def clean_path(rel):
    rel = rel[:-5] if rel.endswith('.html') else rel
    return '' if rel == 'index' else rel

def build_page(path):
    rel = os.path.basename(path)
    t = Tree(); t.feed(open(path, encoding='utf-8').read()); t.close()
    root = t.root
    translate(root)
    page_html = find(root, lambda e: e.tag == 'html')
    for k, v in (('lang', 'si'), ('data-lang', 'si'), ('data-page-lang', 'si')):
        set_attr(page_html, k, v)
    url = IT + '/si/' + clean_path(rel)
    title_el = find(root, lambda e: e.tag == 'title')
    title = html.unescape(''.join(c for c in title_el.children if isinstance(c, str)))
    lead = find(root, lambda e: (attr(e, 'data-i18n') or '').endswith('.lead') and e.tag == 'p')
    lead_si = si(attr(lead, 'data-i18n')) if lead else None
    for m in [e for e in iter_all(root) if e.tag in ('meta', 'link')]:
        if attr(m, 'rel') == 'canonical': set_attr(m, 'href', url)
        elif attr(m, 'property') == 'og:url': set_attr(m, 'content', url)
        elif attr(m, 'property') == 'og:title': set_attr(m, 'content', title)
        elif attr(m, 'name') == 'description' and lead_si: set_attr(m, 'content', lead_si)
        elif attr(m, 'property') == 'og:description' and lead_si: set_attr(m, 'content', lead_si)
    os.makedirs('it/si', exist_ok=True)
    open('it/si/' + rel, 'w', encoding='utf-8').write(serialize(root))

def iter_all(el):
    if isinstance(el, El):
        yield el
        for c in el.children: yield from iter_all(c)

PAGES = sorted(os.path.basename(p) for p in glob.glob('it/*.html') if not p.endswith('/404.html'))

if __name__ == '__main__':
    for p in PAGES:
        build_page('it/' + p)
    print(f'Sinhala pages written: {len(PAGES)} in it/si/')
