# One-off asset preparation for the speed plan (safe to re-run):
#   - 960-wide WebP heroes for phones
#   - 400x75 WebP logos (PNG kept as fallback)
#   - POS hero poster WebPs from the renders in .poster-tmp/
# Usage: py -3 scripts/prepare-assets.py
import os
from PIL import Image

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
IMG = 'assets/images'


def webp(src, dst, width, quality=82, alpha_quality=None):
    im = Image.open(src).convert('RGBA' if src.endswith('.png') else 'RGB')
    h = round(im.height * width / im.width)
    im = im.resize((width, h), Image.Resampling.LANCZOS)
    extra = {'alpha_quality': alpha_quality} if alpha_quality is not None else {}
    im.save(dst, 'WEBP', quality=quality, method=6, **extra)
    print(dst, im.size, os.path.getsize(dst), 'bytes')


# Hero photos: 960-wide versions for phones (same crop as the 1920 original).
for name in ('599396', '590915'):
    webp(f'{IMG}/{name}.webp', f'{IMG}/{name}-960.webp', 960, 80)

# Header/footer logos: 2x the ~200px display width, transparent WebP.
for name in ('logo-citadel-blue', 'logo-citadel-white'):
    webp(f'{IMG}/{name}.png', f'{IMG}/{name}-400.webp', 400, 90)

# POS hero posters, rendered by scripts/make-pos-poster.mjs.
tmp = '.poster-tmp'
for theme in ('light', 'dark'):
    src = f'{tmp}/pos-hero-{theme}-desktop.png'
    if os.path.exists(src):
        webp(src, f'{IMG}/pos-hero-{theme}.webp', 1100, 72, alpha_quality=30)
    small = f'{tmp}/pos-hero-{theme}-phone.png'
    if os.path.exists(small):
        webp(small, f'{IMG}/pos-hero-{theme}-600.webp', 600, 72, alpha_quality=30)
