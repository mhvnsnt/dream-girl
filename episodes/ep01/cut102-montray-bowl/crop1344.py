#!/usr/bin/env python3
"""Crop CUT102 grids at 1792x1344 (4 cols x 3 rows, pitch 448, gutters
rows 449-456/900-908, cols 446-454/894-902/1344-1351) into uniform 464x408
cells — G06 precedent: height center-crop to 408 + width resize to 464.
Run: python3 crop1344.py [G17 G18 ...]
"""
import os, sys
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(BASE, "grids")
CELLS = os.path.join(BASE, "grids", "cells")
XS = [0, 455, 903, 1352]
WS = [446, 448, 441, 440]
YS = [0, 457, 909]
HS = [449, 452, 435]
CW, CH = 464, 408

def crop_grid(name):
    src = os.path.join(GRIDS, f"{name}.png")
    if not os.path.exists(src):
        print(f"SKIP {name}: no {src}"); return 0
    im = Image.open(src).convert("RGB")
    assert im.size == (1792, 1344), f"{name} size {im.size}"
    outdir = os.path.join(CELLS, name.lower())
    os.makedirs(outdir, exist_ok=True)
    n = 0
    for r in range(3):
        for c in range(4):
            x0, y0 = XS[c], YS[r]
            cell = im.crop((x0, y0, x0 + WS[c], y0 + HS[r]))
            t = (cell.height - CH) // 2
            cell = cell.crop((0, t, cell.width, t + CH))
            cell = cell.resize((CW, CH), Image.LANCZOS)
            cell.save(os.path.join(outdir, f"c{n+1:02d}.png"))
            n += 1
    print(f"{name}: {n} cells -> {outdir}")
    return n

if __name__ == "__main__":
    names = sys.argv[1:]
    total = sum(crop_grid(n) for n in names)
    print(f"TOTAL cells: {total}")
