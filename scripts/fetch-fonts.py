# Downloads the Latin woff2 files for the two families the site uses and writes
# assets/fonts/fonts.css. Re-run only when the font weights change.
# Usage: py -3 scripts/fetch-fonts.py
import os, re, urllib.request

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
css = open('.poster-tmp/fonts.css', encoding='utf-8').read()
blocks = re.findall(r'/\* (\w[\w-]*) \*/\s*@font-face \{(.*?)\}', css, re.S)
out = []
seen = set()
for subset, body in blocks:
    if subset != 'latin':
        continue
    family = re.search(r"font-family: '([^']+)'", body).group(1)
    weight = re.search(r'font-weight: (\d+)', body).group(1)
    url = re.search(r'url\((https://[^)]+)\)', body).group(1)
    name = f"{family.lower().replace(' ', '-')}-{weight}.woff2"
    path = f'assets/fonts/{name}'
    if name not in seen:
        urllib.request.urlretrieve(url, path)
        seen.add(name)
        print(path, os.path.getsize(path), 'bytes')
    out.append(
        "@font-face {\n"
        f"  font-family: '{family}';\n  font-style: normal;\n  font-weight: {weight};\n"
        f"  font-display: swap;\n  src: url('../{path}') format('woff2');\n"
        "  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA, U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193, U+2212, U+2215, U+FEFF, U+FFFD;\n"
        "}"
    )
open('assets/fonts/fonts.css', 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('wrote assets/fonts/fonts.css', len(out), 'faces')
