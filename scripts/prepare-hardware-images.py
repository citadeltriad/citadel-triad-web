# Usage: python3 scripts/prepare-hardware-images.py <folder>
# Turns product photos named <product id>.jpg|png|webp (ids are in scripts/hardware.py) into
# assets/images/hardware/<id>.webp: trimmed, centred on a 600 x 600 white square.
# Use photos you took, or photos the supplier or brand lets you use, without another shop's logo on them.
import os, sys
from PIL import Image, ImageChops
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets', 'images', 'hardware')
os.makedirs(OUT, exist_ok=True)
for f in sorted(os.listdir(sys.argv[1])):
    name, ext = os.path.splitext(f)
    if ext.lower() not in ('.jpg', '.jpeg', '.png', '.webp'): continue
    im = Image.open(os.path.join(sys.argv[1], f)).convert('RGBA')
    flat = Image.new('RGBA', im.size, 'white'); flat.alpha_composite(im); im = flat.convert('RGB')
    diff = ImageChops.difference(im, Image.new('RGB', im.size, 'white')).convert('L').point(lambda v: 255 if v > 18 else 0)
    im = im.crop(diff.getbbox() or (0, 0, *im.size))
    im.thumbnail((560, 560), Image.LANCZOS)
    sq = Image.new('RGB', (600, 600), 'white'); sq.paste(im, ((600 - im.width) // 2, (600 - im.height) // 2))
    sq.save(os.path.join(OUT, name + '.webp'), quality=82, method=6)
    print(name, os.path.getsize(os.path.join(OUT, name + '.webp')) // 1024, 'KB')
