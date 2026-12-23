"""post.py - film look for a raw render: bloom, vignette, grain, letterbox, lower third.
    python post.py raw.png final.png
"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
W, H = im.size
a = np.asarray(im).astype(np.float64) / 255.0
# bloom
bright = np.clip(a - 0.72, 0, 1)
bl = np.asarray(Image.fromarray((bright * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(W / 60))).astype(float) / 255
bl2 = np.asarray(Image.fromarray((bright * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(W / 18))).astype(float) / 255
a = a + bl * 0.9 + bl2 * 1.2
# teal-orange grade: cool shadows, warm highlights
lum = a.mean(axis=2, keepdims=True)
a = a * (1 + 0.0) + (np.array([0.00, 0.02, 0.05]) * (1 - lum)) + np.array([0.05, 0.02, -0.02]) * lum * 0.5
a = np.clip(a, 0, 1) ** 1.08
# contrast
a = np.clip((a - 0.5) * 1.12 + 0.48, 0, 1)
# vignette + grain
yy, xx = np.mgrid[0:H, 0:W]
r = np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2)
a *= (1 - 0.45 * np.clip(r - 0.4, 0, 1) ** 1.5)[..., None]
a += np.random.RandomState(2).normal(0, 0.014, (H, W, 1))
img = Image.fromarray((np.clip(a, 0, 1) * 255).astype("uint8"))
d = ImageDraw.Draw(img)
bar = int(H * 0.095)
d.rectangle([0, 0, W, bar], fill=(0, 0, 0))
d.rectangle([0, H - bar, W, H], fill=(0, 0, 0))


def font(sz, bold=True):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        try:
            return ImageFont.truetype(p, sz)
        except OSError:
            pass
    return ImageFont.load_default()


x0 = int(W * 0.06)
d.text((x0, H - bar - int(H * 0.15)), "DECEMBER 2020", font=font(int(H * 0.032)), fill=(255, 199, 107))
d.text((x0, H - bar - int(H * 0.105)), "Eleven researchers walk out", font=font(int(H * 0.058)), fill=(244, 239, 230))
d.text((int(W * 0.94) - int(W * 0.19), bar + int(H * 0.03)), "A  M I N D S C O P E  S T O R Y", font=font(int(H * 0.022), False), fill=(150, 140, 125))
img.save(dst)
print("wrote", dst)
