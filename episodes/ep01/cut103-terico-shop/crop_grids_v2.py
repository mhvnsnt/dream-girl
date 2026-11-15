#!/usr/bin/env python3
"""CUT 103 — re-crop douga grids with TRUE per-grid boundaries (v2).
v1's crop assumed every 1344x1792 grid is 3 cols x 4 rows (448px pitch).
TRUTH (border detection + viewed grids): A2 + A3 are 3 cols x 3 rows
(9 panels); ALL other portrait grids are 4 cols x 3 rows (12 panels,
~312x560px, B6's rows uneven); landscape grids are 4x3 (448x448 panels).
v1 cells showed panel seams (own-eyes gate f60/f200/f312) — this replaces
them. Cells are cropped to the TRUE panel box (6px trim inside each border)
and saved at native aspect (portrait ~300x550 or ~410x550; C3 square 436x436).
The assembly renders portrait cells full-panel at 1080h over a blurred
pillarbox — no squash, no square crop of the panel.
Boundaries: fitted by fit_layouts.py (err shown) or viewed/inferred where
detection was incomplete; every grid's layout was confirmed by detection
and/or viewing (A2, A3, A5, B3, B6 viewed).
Run: python3 crop_grids_v2.py  (deletes the wrong v1 cells first)
"""
import os
import shutil
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(BASE, "grids")
OUT = os.path.join(BASE, "drawings", "douga", "cells")

# grid file stem -> (short, vx boundaries incl. outer frame, hy boundaries)
TABLE = {
    "grid-a1-lift-early": ("a1",
        [40, 358, 677, 996, 1314], [1, 582, 1174, 1792]),      # 4x3, vx partly inferred (996 detected)
    "grid-a2-lift-mid": ("a2",
        [4, 452, 902, 1344], [3, 546, 1224, 1791]),             # 3x3 VIEWED; DETECTED hy (even 599/1195 was WRONG — v3 f60 showed row-2 strip)
    "grid-a3-lift-high": ("a3",
        [37, 456, 889, 1304], [46, 582, 1194, 1746]),           # 3x3 VIEWED + fitted
    "grid-a4-lift-early2": ("a4",
        [39, 354, 673, 986, 1302], [46, 592, 1168, 1738]),      # 4x3 fitted
    "grid-a5-lift-midlate": ("a5",
        [40, 351, 673, 985, 1300], [42, 596, 1174, 1747]),      # 4x3 fitted + VIEWED
    "grid-b1-talk-1": ("b1",
        [33, 343, 673, 1001, 1310], [40, 569, 1170, 1750]),     # 4x3, interior detected
    "grid-b2-talk-2": ("b2",
        [33, 343, 673, 1002, 1310], [1, 533, 1153, 1792]),      # 4x3, interior detected
    "grid-b3-talk-3": ("b3",
        [35, 340, 675, 1000, 1310], [2, 600, 1226, 1792]),      # 4x3 VIEWED; hy detected
    "grid-b4-talk-4": ("b4",
        [29, 350, 674, 996, 1311], [38, 598, 1194, 1754]),      # 4x3 fitted
    "grid-b5-talk-5": ("b5",
        [38, 350, 670, 984, 1303], [45, 591, 1167, 1751]),      # 4x3 fitted
    "grid-b6-talk-6": ("b6",
        [33, 353, 673, 995, 1307], [36, 545, 1285, 1752]),      # 4x3 fitted + VIEWED (uneven rows)
    "grid-b7-talk-7": ("b7",
        [43, 355, 675, 991, 1296], [46, 591, 1182, 1744]),      # 4x3 fitted (hy from border pairs)
    "grid-b8-talk-8": ("b8",
        [30, 339, 673, 1007, 1315], [1, 568, 1196, 1792]),      # 4x3, interior detected
    "grid-c1-laugh-build-r2": ("c1r2",
        [42, 359, 674, 987, 1299], [42, 595, 1173, 1748]),       # 4x3 fitted
    "grid-c2-laugh-full-r2": ("c2r2",
        [30, 334, 667, 1001, 1310], [2, 583, 1179, 1792]),       # 4x3, interior detected
    "grid-c3-laugh-peak": ("c3",
        [4, 453, 907, 1344, 1792], [3, 455, 906, 1344]),         # 4x3 LANDSCAPE, detected
    "grid-c4-laugh-sustain": ("c4",
        [32, 342, 677, 1005, 1312], [40, 582, 1195, 1750]),      # 4x3, interior detected
    "grid-c6-laugh-echo": ("c6",
        [30, 337, 670, 987, 1300], [40, 595, 1219, 1750]),       # 4x3, interior detected
    "grid-a6-lift-extra": ("a6",
        [20, 488, 960, 1428, 1895], [19, 427, 843, 1258]),       # 4x3 LANDSCAPE 1920x1280, detected
}
TRIM = 6

# wipe the wrong v1 cells
if os.path.exists(OUT):
    shutil.rmtree(OUT)

total = 0
for stem, (short, vx, hy) in TABLE.items():
    src = os.path.join(GRIDS, stem + ".png")
    im = Image.open(src)
    w, h = im.size
    assert vx[0] >= 0 and vx[-1] <= w and hy[0] >= 0 and hy[-1] <= h, (stem, w, h)
    cols, rows = len(vx) - 1, len(hy) - 1
    outdir = os.path.join(OUT, short)
    os.makedirs(outdir, exist_ok=True)
    n = 0
    for r in range(rows):
        for c in range(cols):
            n += 1
            x0, y0 = vx[c] + TRIM, hy[r] + TRIM
            x1, y1 = vx[c + 1] - TRIM, hy[r + 1] - TRIM
            cell = im.crop((x0, y0, x1, y1))
            cell.save(os.path.join(outdir, f"c{n:02d}.png"))
    total += n
    print(f"{stem}: {cols}x{rows} -> {short}/c01..c{n:02d}  cell ~{x1-x0}x{y1-y0}")
print(f"cells cropped (true boxes): {total}")
