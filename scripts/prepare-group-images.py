# Group site photos: crops the source photos and writes sized WebPs to assets/images/group/.
# Sources are free photos (CC0, no credit needed); docs/photo-credits.md lists where each came from.
# Sources are not committed. Name them as in JOBS (any image extension).
# Usage: python3 scripts/prepare-group-images.py <folder with the source photos>
import glob
import os
import sys
from PIL import Image

SRC = os.path.abspath(sys.argv[1])
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
OUT = 'assets/images/group'
os.makedirs(OUT, exist_ok=True)

# name -> (source, width, height, smaller width, focus x, focus y, zoom)
# focus is the point of the source the crop is centred on (0 to 1); zoom above 1 crops tighter.
JOBS = {
    'colombo-dusk': ('colombo-dusk', 1360, 432, 680, 0.5, 0.6, 1),
    'colombo-night': ('colombo-night', 1360, 432, 680, 0.5, 0.27, 1),
    'sigiriya': ('sigiriya', 1360, 432, 680, 0.47, 0.5, 1.25),
    'colombo-day': ('colombo-day', 1100, 660, 560, 0.42, 0.5, 1),
    'colombo-cta': ('colombo-day', 1360, 440, 680, 0.5, 0.42, 1),
    'homes': ('apartments', 720, 400, 400, 0.6, 0.5, 1.15),
    'horizon': ('mist', 720, 400, 400, 1, 0.75, 2.1),
    'desk': ('desk-calculator', 720, 600, 400, 0.5, 0.62, 1.1),
    'post-pos': ('shop', 960, 480, 560, 0.5, 0.75, 1),
    'post-iot': ('supermarket', 960, 480, 560, 0.5, 0.55, 1),
    'post-it': ('desk-laptop', 960, 480, 560, 0.5, 0.5, 1),
    'post-tech': ('circuit', 960, 480, 560, 0.36, 0.5, 2),
    'post-website': ('code', 960, 480, 560, 0.5, 0.4, 1),
    'post-itsite': ('rack', 960, 480, 560, 0.5, 0.5, 1),
}

for name, (source, w, h, small, fx, fy, zoom) in JOBS.items():
    path = glob.glob(os.path.join(SRC, glob.escape(source) + '.*'))[0]
    im = Image.open(path).convert('RGB')
    cw = min(im.width, im.height * w / h) / zoom
    ch = cw * h / w
    x = min(max(im.width * fx - cw / 2, 0), im.width - cw)
    y = min(max(im.height * fy - ch / 2, 0), im.height - ch)
    im = im.crop((round(x), round(y), round(x + cw), round(y + ch)))
    for tw in (w, small):
        out = f'{OUT}/{name}-{tw}.webp'
        im.resize((tw, round(h * tw / w)), Image.Resampling.LANCZOS).save(out, 'WEBP', quality=70, method=6)
        print(out, os.path.getsize(out) // 1024, 'KB')
