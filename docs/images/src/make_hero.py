#!/usr/bin/env python3
"""Hero image: the real H96 Max M9 in front of a TV showing a real 4K screenshot from the box.
Usage: make_hero.py readme|poster <out>   (readme = 2000x900 with feature chips, poster = 1920x1080)
Inputs next to this script: welcome-4k.png (screen grab), h96-max-m9-photo.jpg (product photo)."""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from scipy import ndimage

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = HERE + '/fonts/'                 # Barlow Condensed (OFL)
kind, out = sys.argv[1], sys.argv[2]
ACC = (233, 84, 32)                      # Ubuntu orange
acc = np.array(ACC, np.float32)
if kind == 'readme':
    W, H = 2000, 900
    tvx, tvy, tvw = 1450, 380, 960       # TV centre and width
    boxw, boxdx, boxdy = 400, 150, 150   # box width; its centre x from the TV's left edge, bottom y below the TV
    x, y0, s = 90, 150, 1.0              # text origin, text scale
else:
    W, H = 1920, 1080
    tvx, tvy, tvw = 1430, 440, 880
    boxw, boxdx, boxdy = 400, 150, 165
    x, y0, s = 120, 290, 1.0

# background: near-black, warm glow behind the TV, a faint table line under the box
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
bg = np.zeros((H, W, 3), np.float32) + np.array([12, 10, 14], np.float32)
r = np.sqrt(((xx - tvx) / (W * 0.5)) ** 2 + ((yy - tvy) / (H * 0.78)) ** 2)
g = np.clip(1 - r, 0, 1)[..., None] ** 1.7 * 0.42
bg = bg * (1 - g) + acc * g
img = Image.fromarray(bg.astype(np.uint8)).convert('RGBA')

# TV: thin bezel around the real screenshot, on a small stand
scr = Image.open(HERE + '/welcome-4k.png').convert('RGB')
sw = tvw - 24
sh = round(sw * scr.height / scr.width)
scr = scr.resize((sw, sh), Image.LANCZOS)
bx0, by0 = tvx - tvw // 2, tvy - (sh + 24) // 2
bx1, by1 = bx0 + tvw, by0 + sh + 24
shadow = Image.new('RGBA', img.size, (0, 0, 0, 0))
ImageDraw.Draw(shadow).rounded_rectangle((bx0 + 20, by0 + 34, bx1 + 20, by1 + 34), 18, fill=(0, 0, 0, 170))
img.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(28)))
d = ImageDraw.Draw(img)
d.polygon([(tvx - 150, by1 + 62), (tvx + 150, by1 + 62), (tvx + 70, by1), (tvx - 70, by1)], fill=(24, 24, 28))
d.rounded_rectangle((tvx - 210, by1 + 58, tvx + 210, by1 + 70), 6, fill=(30, 30, 34))
d.rounded_rectangle((bx0, by0, bx1, by1), 16, fill=(18, 18, 21), outline=(52, 52, 58), width=2)
img.paste(scr, (bx0 + 12, by0 + 12))
gl = Image.new('RGBA', img.size, (0, 0, 0, 0))    # faint glass reflection
ImageDraw.Draw(gl).polygon([(bx0 + 12, by0 + 12), (bx0 + 12 + sw * 0.42, by0 + 12), (bx0 + 12 + sw * 0.18, by0 + 12 + sh), (bx0 + 12, by0 + 12 + sh)], fill=(255, 255, 255, 10))
img.alpha_composite(gl)

# the box: real product photo, cut from its white background (no retouching), in front of the TV
ph = Image.open(HERE + '/h96-max-m9-photo.jpg').convert('RGB').crop((30, 330, 830, 840))
a = np.asarray(ph).astype(np.int16)
white = (a.min(2) > 232) & ((a.max(2) - a.min(2)) < 18)
lab, _ = ndimage.label(white)
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
fg = ndimage.binary_fill_holes(~np.isin(lab, list(edge)))
fg = ndimage.binary_erosion(ndimage.binary_opening(fg, iterations=2), iterations=2)
lab2, n2 = ndimage.label(fg)
fg = lab2 == (np.argmax(ndimage.sum(fg, lab2, range(1, n2 + 1))) + 1)
box = ph.convert('RGBA'); box.putalpha(Image.fromarray((fg * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1)))
box = box.crop(box.getbbox())
box = box.resize((boxw, round(boxw * box.height / box.width)), Image.LANCZOS)
boxc, boxb = bx0 + boxdx, by1 + boxdy
px, py = boxc - boxw // 2, boxb - box.height
sh2 = Image.new('RGBA', img.size, (0, 0, 0, 0))
ImageDraw.Draw(sh2).ellipse((px - 30, boxb - 40, px + boxw + 30, boxb + 26), fill=(0, 0, 0, 200))
img.alpha_composite(sh2.filter(ImageFilter.GaussianBlur(22)))
img.alpha_composite(box, (px, py))

# text
d = ImageDraw.Draw(img)
f = lambda n, sz: ImageFont.truetype(FONTS + n, round(sz * s))
pill = 'H96 MAX M9 / M9S  ·  RK3576'; pf = f('BarlowCondensed-SemiBold.ttf', 40)
tw = d.textlength(pill, font=pf)
d.rounded_rectangle((x, y0, x + tw + 56 * s, y0 + 64 * s), radius=32 * s, outline=ACC + (255,), width=3)
d.text((x + 28 * s, y0 + 32 * s), pill, font=pf, fill=ACC, anchor='lm')
line2 = 'READY TO FLASH' if kind == 'readme' else 'ON A TV BOX'
d.text((x - 4, y0 + 96 * s), 'UBUNTU 24.04', font=f('BarlowCondensed-Black.ttf', 138), fill=(246, 244, 242))
d.text((x - 2, y0 + 238 * s), line2, font=f('BarlowCondensed-Black.ttf', 100), fill=ACC)
d.rectangle((x, y0 + 386 * s, x + 110 * s, y0 + 394 * s), fill=ACC)
if kind == 'readme':
    cf = f('BarlowCondensed-SemiBold.ttf', 32); cx, cy = x, y0 + 432
    for chip in ['GNOME · WAYLAND', 'KERNEL 6.12', 'VULKAN 1.3', '4K AV1 · HEVC · VP9', 'CHROMIUM HW VIDEO',
                 'KODI 4K60', '6 TOPS NPU', 'WI-FI 6']:
        w = d.textlength(chip, font=cf) + 36
        if cx + w > x + 700: cx, cy = x, cy + 60
        ov = Image.new('RGBA', img.size, (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.rounded_rectangle((cx, cy, cx + w, cy + 46), radius=10, fill=(255, 255, 255, 24), outline=(255, 255, 255, 66), width=2)
        img.alpha_composite(ov); d = ImageDraw.Draw(img)
        d.text((cx + 18, cy + 24), chip, font=cf, fill=(232, 230, 228), anchor='lm')
        cx += w + 12
img = img.convert('RGB')
img.save(out, quality=90) if out.endswith('.jpg') else img.save(out)
