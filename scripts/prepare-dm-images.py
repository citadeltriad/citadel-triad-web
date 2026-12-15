# Digital Marketing page photos: turns the source PNGs into sized WebPs.
# The sources are AI-generated scenes with no people in them (owner rule:
# no AI-generated people anywhere on the site). Sources are not committed.
# Usage: python3 scripts/prepare-dm-images.py <folder with the source PNGs>
import os
import sys
from PIL import Image

SRC = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.dm-src')
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = 'assets/images/dm'
os.makedirs(OUT, exist_ok=True)

# source file -> (output name, widths, quality, crop ratio w/h or None)
JOBS = {
    'lighthouse.png': ('dm-lighthouse', (1184, 640), 70, None),
    'desk.png': ('dm-desk', (240,), 74, 4 / 5),
    # industries panel shows a 16:10 photo
    'retail.png': ('dm-ind-retail', (960, 560), 64, 16 / 10),
    'market.png': ('dm-ind-supermarket', (960, 560), 62, 16 / 10),
    'food.png': ('dm-ind-restaurant', (960, 560), 64, 16 / 10),
    'pharmacy.png': ('dm-ind-pharmacy', (960, 560), 64, 16 / 10),
}

for src, (name, widths, quality, ratio) in JOBS.items():
    im = Image.open(os.path.join(SRC, src)).convert('RGB')
    if ratio:
        if im.width / im.height > ratio:  # too wide: trim the sides
            w = round(im.height * ratio)
            x = (im.width - w) // 2
            im = im.crop((x, 0, x + w, im.height))
        else:  # too tall: trim top and bottom
            h = round(im.width / ratio)
            y = (im.height - h) // 2
            im = im.crop((0, y, im.width, y + h))
    for w in widths:
        h = round(im.height * w / im.width)
        out = f'{OUT}/{name}-{w}.webp'
        im.resize((w, h), Image.Resampling.LANCZOS).save(out, 'WEBP', quality=quality, method=6)
        print(out, (w, h), os.path.getsize(out), 'bytes')
