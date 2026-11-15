#!/usr/bin/env python3
"""Re-crop G-EF-r2 with MEASURED gutters (this grid has a storyboard title
header, so crop.py's G01-measured cuts are wrong for it: row 1 caught the
header margin as a white band and clipped panel bottoms).
Measured from dark border lines (grids/G-EF-r2.png 1920x1280):
  horizontal borders y=69,453,858,876,1254
  vertical borders   x=44,491,509,973,1415,1875
Panel interiors: XS=[45,510,974,1416] WS=[446,463,441,459]
                 YS=[70,454,877]    HS=[383,404,377]
Uniform cell 464x408: resize to height 408 (aspect kept) + center-crop width.
Run: python3 crop_ef.py
"""
import os
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(BASE, "grids")
CELLS = os.path.join(BASE, "grids", "cells")
XS = [45, 510, 974, 1416]
WS = [446, 463, 441, 459]
YS = [70, 454, 877]
HS = [383, 404, 377]
CW, CH = 464, 408

src = os.path.join(GRIDS, "G-EF-r2.png")
im = Image.open(src).convert("RGB")
assert im.size == (1920, 1280), im.size
outdir = os.path.join(CELLS, "g-ef-r2")
os.makedirs(outdir, exist_ok=True)
n = 0
for r in range(3):
    for c in range(4):
        cell = im.crop((XS[c], YS[r], XS[c] + WS[c], YS[r] + HS[r]))
        # scale to height 408, keep aspect, center-crop width to 464
        w = round(cell.width * CH / cell.height)
        cell = cell.resize((w, CH), Image.LANCZOS)
        l = (cell.width - CW) // 2
        cell = cell.crop((l, 0, l + CW, CH))
        cell.save(os.path.join(outdir, f"c{n+1:02d}.png"))
        n += 1
print(f"G-EF-r2: {n} cells re-cropped -> {outdir}")
