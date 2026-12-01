#!/usr/bin/env python3
"""Add ?v=<content hash> to local css/ and js/ links in every built page, so browsers load new files after each deploy.
Also writes the SHA-256 of each site's inline theme script into its _headers, so the CSP hash never goes stale."""
import base64, hashlib, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
pat = re.compile(r'((?:href|src)=")((?:css|js)/[\w.-]+\.(?:css|js))(?:\?v=[0-9a-f]+)?(")')
boot = re.compile(r'<script>\n(.*?)</script>', re.S)
csp_hash = re.compile(r"sha256-(?:BOOT_HASH|[A-Za-z0-9+/]{20,}={0,2})")

for site in (root, root / 'it', root / 'tech'):
    for page in site.glob('*.html'):
        html = page.read_text(encoding='utf-8')

        def sub(m):
            f = site / m.group(2)
            if not f.exists():
                return m.group(0)
            h = hashlib.md5(f.read_bytes()).hexdigest()[:8]
            return f'{m.group(1)}{m.group(2)}?v={h}{m.group(3)}'

        new = pat.sub(sub, html)
        if new != html:
            page.write_text(new, encoding='utf-8')

    index = site / 'index.html'
    headers = site / '_headers'
    if not (index.exists() and headers.exists()):
        continue
    found = boot.search(index.read_text(encoding='utf-8'))
    if not found:
        continue
    digest = base64.b64encode(hashlib.sha256(found.group(1).encode('utf-8')).digest()).decode()
    raw = headers.read_bytes().decode('utf-8')
    updated = csp_hash.sub('sha256-' + digest, raw)
    if updated != raw:
        headers.write_bytes(updated.encode('utf-8'))
