#!/usr/bin/env python3
"""Crop CUT102 grids (1920x1280, 3 cols x 4 rows) into uniform cells.
Gutter bands measured from G01 (white rows/cols): x cuts [7,484,964,1444],
widths [469,472,472,469]; y cuts [6,431,851], heights [415,411,422].
Uniform cell: center-crop each to 464x408, save PNG to cells/<GRID>/cNN.png.
Run: python3 crop.py [G01 G02 ...] (default: all grids/*.png present)
"""
import os, sys
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(BASE, "grids")
CELLS = os.path.join(BASE, "grids", "cells")
XS = [7, 484, 964, 1444]
WS = [469, 472, 472, 469]
YS = [6, 431, 851]
HS = [415, 411, 422]
CW, CH = 464, 408

def crop_grid(name):
    src = os.path.join(GRIDS, f"{name}.png")
    if not os.path.exists(src):
        print(f"SKIP {name}: no {src}"); return 0
    im = Image.open(src).convert("RGB")
    outdir = os.path.join(CELLS, name.lower())
    os.makedirs(outdir, exist_ok=True)
    n = 0
    for r in range(3):
        for c in range(4):
            x0, y0 = XS[c], YS[r]
            cell = im.crop((x0, y0, x0 + WS[c], y0 + HS[r]))
            # center-crop to uniform 464x408
            l = (cell.width - CW) // 2; t = (cell.height - CH) // 2
            cell = cell.crop((l, t, l + CW, t + CH))
            cell.save(os.path.join(outdir, f"c{n+1:02d}.png"))
            n += 1
    print(f"{name}: {n} cells -> {outdir}")
    return n

if __name__ == "__main__":
    names = sys.argv[1:] or sorted(
        f[:-4] for f in os.listdir(GRIDS)
        if f.startswith("G") and f.endswith(".png"))
    total = sum(crop_grid(n) for n in names)
    print(f"TOTAL cells: {total}")
