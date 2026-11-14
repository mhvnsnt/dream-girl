#!/usr/bin/env python3
"""Comparison sheet V4: the ladder in one picture.
V2 stick-figure Tammy | V3 mannequin Tammy | V4 detailed Tammy | real-art Tammy.
Usage: python3 make_comparison_v4.py [outdir]
WALL RULE (owner 2026-11-14 ~14:09 CT): the real-art Tammy cutout is WALL
(she can put her own real art up). Real-art composites of the other cast
are EXAMPLE-ONLY, not wall posters. All Python posters are WALL.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 600, 850
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BASE = os.path.dirname(os.path.abspath(__file__))
V2 = "/home/hatch/workspace/_poster-gen-upgrade-20261114/work/posters_v2/poster_v2_01.png"
V3 = os.path.join(BASE, "figures_v3/figure_v3_tammy.png")
V4 = os.path.join(BASE, "figures_v4/figure_v4_tammy.png")
REAL = os.path.join(BASE, "composites_v3/composite_v3_tammy.png")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

def font(sz):
    try:
        return ImageFont.truetype(SANS, sz)
    except Exception:
        return ImageFont.load_default()

labels = [("V2 — STICK FIGURE", "circle head, rectangle body"),
          ("V3 — MANNEQUIN", "7 heads, bean torso, real outline"),
          ("V4 — DETAILED SELF-PORTRAIT", "cel shade, line weight, fingers, folds"),
          ("REAL ART — CUTOUT", "approved v4 art, likeness held — WALL")]
sheet = Image.new("RGB", (2400, 960), (24, 20, 34))
d = ImageDraw.Draw(sheet)
for i, (path, (t1, t2)) in enumerate(zip([V2, V3, V4, REAL], labels)):
    im = Image.open(path).convert("RGB")
    sheet.paste(im, (i * 600, 110))
    d.rectangle([i * 600, 0, (i + 1) * 600, 110], fill=(24, 20, 34))
    d.text((i * 600 + 300, 38), t1, fill=(255, 255, 255), font=font(32), anchor="mm")
    d.text((i * 600 + 300, 82), t2, fill=(255, 214, 120), font=font(24), anchor="mm")
    if i:
        d.line([(i * 600, 110), (i * 600, 960)], fill=(255, 255, 255), width=4)
p = os.path.join(OUT, "comparison-sheet-v4.jpg")
sheet.save(p, quality=90)
print("comparison-sheet-v4", os.path.getsize(p), "bytes")
