# IT Infrastructure page photos: turns the source PNGs into sized WebPs.
# Sources are AI-generated scenes with no people (owner rule: no AI-generated
# people anywhere on the site). Sources are not committed.
# Usage: python3 scripts/prepare-infra-images.py <folder with the source PNGs>
import os
import sys
from PIL import Image

SRC = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.infra-src')
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = 'assets/images/infra'
os.makedirs(OUT, exist_ok=True)

# source file -> (output name, widths, quality)
JOBS = {
    'rack.png': ('infra-rack', (1184, 640), 66),
}

for src, (name, widths, quality) in JOBS.items():
    im = Image.open(os.path.join(SRC, src)).convert('RGB')
    for w in widths:
        h = round(im.height * w / im.width)
        out = f'{OUT}/{name}-{w}.webp'
        im.resize((w, h), Image.Resampling.LANCZOS).save(out, 'WEBP', quality=quality, method=6)
        print(out, (w, h), os.path.getsize(out), 'bytes')
