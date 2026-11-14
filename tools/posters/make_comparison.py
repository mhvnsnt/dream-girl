#!/usr/bin/env python3
"""Comparison sheet: the ladder in one picture.
V2 stick-figure Tammy | V3 upgraded procedural Tammy | real-art Tammy.
Usage: python3 make_comparison.py [outdir]
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 600, 850
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
V2 = "/home/hatch/workspace/_poster-gen-upgrade-20261114/work/posters_v2/poster_v2_01.png"
V3 = "/home/hatch/workspace/_poster-figure-upgrade-20261114/work/figures_v3/figure_v3_tammy.png"
REAL = "/home/hatch/workspace/_poster-figure-upgrade-20261114/work/composites_v3/composite_v3_tammy.png"
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

def font(sz):
    try:
        return ImageFont.truetype(SANS, sz)
    except Exception:
        return ImageFont.load_default()

labels = [("V2 — STICK FIGURE", "circle head, rectangle body"),
          ("V3 — MANNEQUIN", "7 heads, bean torso, real outline"),
          ("REAL ART — CUTOUT", "approved v4 art, likeness held")]
sheet = Image.new("RGB", (1800, 960), (24, 20, 34))
d = ImageDraw.Draw(sheet)
for i, (path, (t1, t2)) in enumerate(zip([V2, V3, REAL], labels)):
    im = Image.open(path).convert("RGB")
    sheet.paste(im, (i * 600, 110))
    d.rectangle([i * 600, 0, (i + 1) * 600, 110], fill=(24, 20, 34))
    d.text((i * 600 + 300, 38), t1, fill=(255, 255, 255), font=font(40), anchor="mm")
    d.text((i * 600 + 300, 82), t2, fill=(255, 214, 120), font=font(26), anchor="mm")
    if i:
        d.line([(i * 600, 110), (i * 600, 960)], fill=(255, 255, 255), width=4)
p = os.path.join(OUT, "comparison-sheet.jpg")
sheet.save(p, quality=90)
print("comparison-sheet", os.path.getsize(p), "bytes")

# Phase 1 contact sheet: all 8 demos, 2 rows x 4
import glob
fs = ["figures_v3/figure_v3_tammy.png", "figures_v3/figure_v3_valerie.png",
      "figures_v3/figure_v3_janae.png", "figures_v3/figure_v3_quezada.png",
      "composites_v3/composite_v3_tammy.png", "composites_v3/composite_v3_janae.png",
      "composites_v3/composite_v3_quezada.png", "composites_v3/composite_v3_valerie.png"]
base = os.path.dirname(os.path.abspath(__file__))
cs = Image.new("RGB", (2400, 1700), (255, 255, 255))
for i, f in enumerate(fs):
    im = Image.open(os.path.join(base, f))
    im.thumbnail((590, 840))
    cs.paste(im, ((i % 4) * 600, (i // 4) * 850))
p2 = os.path.join(OUT, "contact-sheet-phase1.jpg")
cs.save(p2, quality=88)
print("contact-sheet-phase1", os.path.getsize(p2), "bytes")
