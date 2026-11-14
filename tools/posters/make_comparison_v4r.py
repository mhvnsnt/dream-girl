#!/usr/bin/env python3
"""Comparison sheet V4 REDO: the direction change in one picture.
V3 mannequin Tammy | DENIED V4 (lines on the mannequin) | NEW V4r shapes
| real-art Tammy. The owner re-verdicts the 12 portraits from this sheet.
Usage: python3 make_comparison_v4r.py [outdir]
WALL RULE (owner 2026-11-14 ~14:09 CT): the real-art Tammy cutout is WALL
(she can put her own real art up). All Python posters are WALL.
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
BASE = os.path.dirname(os.path.abspath(__file__))
V3 = os.path.join(BASE, "figures_v3/figure_v3_tammy.png")
V4 = os.path.join(BASE, "figures_v4/figure_v4_tammy.png")
V4R = os.path.join(BASE, "figures_v4r/figure_v4r_tammy.png")
REAL = os.path.join(BASE, "composites_v3/composite_v3_tammy.png")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

def font(sz):
    try:
        return ImageFont.truetype(SANS, sz)
    except Exception:
        return ImageFont.load_default()

labels = [("V3 — MANNEQUIN", "one spline per region"),
          ("V4 — DENIED", "lines on the same mannequin"),
          ("V4 REDO — SHAPES", "built from shapes, not lines"),
          ("REAL ART — CUTOUT", "approved v4 art — WALL")]
sheet = Image.new("RGB", (2400, 960), (24, 20, 34))
d = ImageDraw.Draw(sheet)
for i, (path, (t1, t2)) in enumerate(zip([V3, V4, V4R, REAL], labels)):
    im = Image.open(path).convert("RGB")
    sheet.paste(im, (i * 600, 110))
    d.rectangle([i * 600, 0, (i + 1) * 600, 110], fill=(24, 20, 34))
    d.text((i * 600 + 300, 38), t1, fill=(255, 255, 255), font=font(32), anchor="mm")
    d.text((i * 600 + 300, 82), t2, fill=(255, 214, 120), font=font(24), anchor="mm")
    if i:
        d.line([(i * 600, 110), (i * 600, 960)], fill=(255, 255, 255), width=4)
p = os.path.join(OUT, "comparison-sheet-v4r.jpg")
sheet.save(p, quality=90)
print("comparison-sheet-v4r", os.path.getsize(p), "bytes")
