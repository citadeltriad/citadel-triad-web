#!/usr/bin/env python3
"""Add ?v=<content hash> to local css/ and js/ links in every built page, so browsers load new files after each deploy."""
import hashlib, pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
pat = re.compile(r'((?:href|src)=")((?:css|js)/[\w.-]+\.(?:css|js))(?:\?v=[0-9a-f]+)?(")')
for site in (root, root / 'it', root / 'tech'):
    for page in site.glob('*.html'):
        html = page.read_text()
        def sub(m):
            f = site / m.group(2)
            if not f.exists():
                return m.group(0)
            h = hashlib.md5(f.read_bytes()).hexdigest()[:8]
            return f'{m.group(1)}{m.group(2)}?v={h}{m.group(3)}'
        new = pat.sub(sub, html)
        if new != html:
            page.write_text(new)
