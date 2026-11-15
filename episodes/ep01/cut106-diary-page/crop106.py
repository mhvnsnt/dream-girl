#!/usr/bin/env python3
"""CUT 106 — crop douga grids with FITTED boundaries.
All 19 grids viewed-or-verified as uniform 4x3 (A1-A4, C1-C6, C6r2 viewed
directly; A5/A6/B1-B6 verified on the cell contact sheets below — any seam
or mixed layout there forces a re-fit of that grid, per CUT 105's lesson).
Detection (detect_borders106.py): clean pairs on a1/b4/c1/c2/c4/c5/c6/c3/b2/b5;
weak on a2/a3/a4/a5/a6/b1/b3/b6 (thin borders below the 0.7 threshold) — but
the viewed grids are uniform, so EVEN PITCH + 8px trim is the fit, verified
on contact sheets. Borders are border CENTERS in the detector; cells are
cropped 8px inside each pitch line.
Sizes: 1792x1344 grids -> 448x448 cells; 1920x1280 grids -> 480x427 cells.
Keys (1920x1280) converted webp -> PNG separately (assembly center-crops).
Run: python3 crop106.py
"""
import os
import shutil
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(BASE, "grids")
OUT = os.path.join(BASE, "drawings", "douga", "cells")
TRIM = 8

STEMS = ["a1", "a2", "a3", "a4", "a5", "a6",
         "b1", "b2", "b3", "b4", "b5", "b6",
         "c1", "c2", "c3", "c4", "c5", "c6", "c6r2"]

if os.path.exists(OUT):
    shutil.rmtree(OUT)

total = 0
for stem in STEMS:
    fn = f"grid-{stem}.webp"
    p = os.path.join(GRIDS, fn)
    im = Image.open(p).convert("RGB")
    w, h = im.size
    cols = [round(w * i / 4) for i in range(5)]
    rows = [round(h * i / 3) for i in range(4)]
    d = os.path.join(OUT, stem)
    os.makedirs(d, exist_ok=True)
    n = 0
    for r in range(3):
        for c in range(4):
            n += 1
            x0, x1 = cols[c] + TRIM, cols[c + 1] - TRIM
            y0, y1 = rows[r] + TRIM, rows[r + 1] - TRIM
            cell = im.crop((x0, y0, x1, y1))
            cell.save(os.path.join(d, f"c{n:02d}.png"))
    print(f"{stem}: {w}x{h} cols={cols} rows={rows} -> {n} cells")
    total += n
print(f"TOTAL cells: {total}")

# keys webp -> png
KEYS = os.path.join(BASE, "keys")
for src, dst in [("K1-f001-settle-start.webp", "K1-f001-settle-start.png"),
                 ("K2-f145-quiet-start.webp", "K2-f145-quiet-start.png"),
                 ("K3-f361-turn-mid.webp", "K3-f361-turn-mid.png")]:
    p = os.path.join(KEYS, src)
    if os.path.exists(p):
        Image.open(p).convert("RGB").save(os.path.join(KEYS, dst))
        print(f"key converted: {dst}")
