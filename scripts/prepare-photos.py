# Crops the source photos and writes sized WebPs to assets/images/<folder>/<name>-<width>.webp.
# The list of photos is in scripts/site_photos.py. Sources are not committed; docs/photo-credits.md says
# where each came from. Photos whose source is not in the folder are left as they are.
# Usage: python3 scripts/prepare-photos.py <folder with the source photos> [name filter]
import glob
import os
import sys
from concurrent.futures import ProcessPoolExecutor
from PIL import Image

SRC = os.path.abspath(sys.argv[1])
ONLY = sys.argv[2] if len(sys.argv) > 2 else ''
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
exec(open('scripts/site_photos.py', encoding='utf-8').read())


def make(item):
    name, (source, w, h, small, fx, fy, zoom) = item
    found = glob.glob(os.path.join(SRC, glob.escape(source) + '.*'))
    if not found:
        return f'{name}: no source "{source}", skipped'
    im = Image.open(found[0]).convert('RGB')
    cw = min(im.width, im.height * w / h) / zoom
    ch = cw * h / w
    x = min(max(im.width * fx - cw / 2, 0), im.width - cw)
    y = min(max(im.height * fy - ch / 2, 0), im.height - ch)
    im = im.crop((round(x), round(y), round(x + cw), round(y + ch)))
    out = f'assets/images/{name}'
    os.makedirs(os.path.dirname(out), exist_ok=True)
    sizes = []
    for tw in (w, small):
        im.resize((tw, round(h * tw / w)), Image.Resampling.LANCZOS).save(f'{out}-{tw}.webp', 'WEBP', quality=70, method=6)
        sizes.append(f'{tw}px {os.path.getsize(f"{out}-{tw}.webp") // 1024} KB')
    return f'{name}: ' + ', '.join(sizes)


if __name__ == '__main__':
    with ProcessPoolExecutor() as pool:
        for line in pool.map(make, [i for i in PHOTOS.items() if ONLY in i[0]]):
            print(line)
