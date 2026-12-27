#!/usr/bin/env python3
"""Add ?v=<content hash> to local CSS, JS, vendor scripts and images in every built page,
so browsers can cache them for a year (see _headers) and still get new files after each deploy.
Also writes the SHA-256 of each site's inline theme script into its _headers, so the CSP hash never goes stale."""
import base64, hashlib, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
LOCAL = r'(?:\.\./)?(?:css|js|assets/(?:vendor|images|fonts))/[\w./-]+\.(?:css|js|webp|png)'
pat = re.compile(r'((?:href|src|data-src|data-dark)=")(' + LOCAL + r')(?:\?v=[0-9a-f]+)?(")')
# The hero preload in <head> reads data-hero-*; its URLs must match the <img> exactly or the photo downloads twice.
# Fonts carry no ?v= for the same reason: css/styles.css asks for them without one.
srcset_pat = re.compile(r'((?:srcset|imagesrcset|data-hero-light|data-hero-dark|data-dark-srcset)=")([^"]+)(")')
inline_script = re.compile(r'<script(?: type="speculationrules")?>(.*?)</script>', re.S)
csp_script = re.compile(r"script-src 'self'[^;]*;")


def digest(path):
    return hashlib.md5(path.read_bytes()).hexdigest()[:8]


def versioned(base, url):
    if url.startswith(('http:', 'https:', 'data:', '#')) or '?v=' in url:
        return url
    f = base / url.lstrip('/')
    if not f.exists():
        return url
    return f'{url}?v={digest(f)}'


for site in (root, root / 'it', root / 'tech'):
    # it/si/ holds the Sinhala copies; their asset paths start with ../, so resolve from each page's folder.
    for page in list(site.glob('*.html')) + list((site / 'si').glob('*.html')):
        html = page.read_text(encoding='utf-8')
        base = page.parent

        def sub(m):
            return f'{m.group(1)}{versioned(base, m.group(2))}{m.group(3)}'

        new = pat.sub(sub, html)

        def sub_srcset(m):
            parts = []
            for candidate in m.group(2).split(','):
                bits = candidate.strip().split()
                if not bits:
                    continue
                bits[0] = versioned(base, bits[0])
                parts.append(' '.join(bits))
            return f'{m.group(1)}{", ".join(parts)}{m.group(3)}'

        new = srcset_pat.sub(sub_srcset, new)
        if new != html:
            page.write_text(new, encoding='utf-8')

    # The policy must list every inline script that runs: the theme boot, the prefetch rules, the POS hero.
    headers = site / '_headers'
    if not headers.exists():
        continue
    found = set()
    for page in list(site.glob('*.html')) + list((site / 'si').glob('*.html')):
        found.update(inline_script.findall(page.read_text(encoding='utf-8')))
    hashes = sorted("'sha256-" + base64.b64encode(hashlib.sha256(x.encode('utf-8')).digest()).decode() + "'" for x in found)
    raw = headers.read_text(encoding='utf-8')
    updated = csp_script.sub("script-src 'self' " + ' '.join(hashes) + ';', raw)
    if updated != raw:
        headers.write_bytes(updated.encode('utf-8'))
