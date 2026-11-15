#!/usr/bin/env python3
"""CUT 105 — crop douga grids with TRUE per-grid boundaries (border detection
+ viewed layouts). NEVER assume uniform pitch: D3 is a MIXED grid (rows 1-2
are 3-wide, row 3 is 4-wide = 10 panels, not 12); B6/B7/D4 interior borders
were below the 0.7 detection threshold and were fitted (0.3 scan + even
pitch + viewed layout) — verify on contact sheets before assembly.
Boundaries are border CENTERS (detector returns pairs for thick lines);
cells are cropped 6px inside each border. Source grids are webp; cells are
PNG (small, ~400x400). Keys are converted webp -> PNG separately.
Run: python3 crop105.py
"""
import os
import shutil
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(BASE, "grids")
OUT = os.path.join(BASE, "drawings", "douga", "cells")
TRIM = 6

# stem -> (short, vx, hy)  OR  (short, {row_index: vx}, hy) for mixed rows (d3)
TABLE = {
    # Beat A — scroll (all 4 cols x 3 rows = 12, fitted from detect_borders105.py + viewed)
    "grid-a1-scroll-early": ("a1", [21, 453, 896, 1339, 1766], [25, 451, 892, 1318]),
    "grid-a2-scroll-mid": ("a2", [8, 479, 958, 1437, 1909], [6, 427, 852, 1280]),
    "grid-a3-scroll-midlate": ("a3", [8, 445, 894, 1339, 1784], [8, 449, 904, 1336]),
    "grid-a4-scroll-late": ("a4", [9, 447, 899, 1341, 1777], [9, 444, 890, 1333]),
    "grid-a5-scroll-settle": ("a5", [19, 451, 895, 1334, 1767], [22, 459, 893, 1324]),
    "grid-a5-scroll-settle-r2": ("a5r2", [6, 457, 899, 1360, 1783], [5, 442, 899, 1336]),
    "grid-a6-scroll-early2": ("a6", [18, 484, 958, 1431, 1905], [20, 433, 855, 1262]),
    "grid-a7-scroll-mid2": ("a7", [18, 453, 894, 1334, 1767], [22, 446, 887, 1322]),
    "grid-a8-scroll-end": ("a8", [11, 448, 895, 1341, 1776], [11, 448, 893, 1332]),
    "grid-a9-scroll-closure": ("a9", [13, 453, 897, 1340, 1774], [12, 446, 895, 1328]),
    "grid-a10-scroll-close": ("a10", [12, 448, 894, 1342, 1776], [11, 445, 892, 1331]),
    # Beat B — look up (b3 is 4x2 = 8 panels)
    "grid-b1-lookup-1": ("b1", [6, 443, 894, 1347, 1786], [6, 445, 880, 1338]),
    "grid-b2-lookup-2": ("b2", [9, 446, 895, 1341, 1778], [10, 444, 894, 1333]),
    "grid-b3-lookup-3": ("b3", [13, 448, 894, 1340, 1775], [11, 696, 1332]),
    "grid-b4-lookup-4": ("b4", [5, 448, 898, 1340, 1784], [3, 450, 900, 1336]),
    "grid-b5-lookup-closure": ("b5", [6, 444, 895, 1345, 1786], [6, 443, 894, 1338]),
    "grid-b6-lookup-closure2": ("b6", [31, 462, 895, 1328, 1758], [29, 449, 884, 1312]),
    # Beat C — grin/laugh (c4 + c9 are 4x2 = 8 panels)
    "grid-c1-grin-build": ("c1", [25, 456, 898, 1331, 1762], [25, 450, 903, 1318]),
    "grid-c2-grin-wide": ("c2", [38, 495, 958, 1422, 1879], [36, 429, 830, 1241]),
    "grid-c3-grin-laugh": ("c3", [22, 453, 899, 1338, 1767], [21, 461, 877, 1320]),
    "grid-c4-grin-peak": ("c4", [4, 445, 894, 1336, 1775], [4, 685, 1340]),
    "grid-c5-laugh-settle": ("c5", [41, 462, 894, 1326, 1744], [38, 460, 880, 1304]),
    "grid-c6-grin-hold": ("c6", [17, 451, 894, 1336, 1771], [21, 452, 892, 1327]),
    "grid-c7-grin-talk": ("c7", [26, 453, 894, 1337, 1764], [29, 451, 891, 1314]),
    "grid-c8-laugh-end": ("c8", [44, 466, 893, 1321, 1743], [37, 462, 893, 1306]),
    "grid-c9-laugh-closure": ("c9", [38, 497, 961, 1424, 1878], [37, 642, 1241]),
}

# grids NOT cropped (0 usable cells; source webp retained in grids/ for record):
#   grid-b2-pitch-2 (v1, double bubbles), grid-c2-finger-2 (v1 + r2, double bubbles)

if os.path.exists(OUT):
    shutil.rmtree(OUT)

total = 0
for stem, entry in TABLE.items():
    short = entry[0]
    hy = entry[-1]
    src = None
    for f in os.listdir(GRIDS):
        if f.startswith("media-generation-" + stem + "-0-") and f.endswith(".webp"):
            src = os.path.join(GRIDS, f)
            break
    assert src, f"grid not found: {stem}"
    im = Image.open(src)
    w, h = im.size
    outdir = os.path.join(OUT, short)
    os.makedirs(outdir, exist_ok=True)
    n = 0
    if isinstance(entry[1], dict):
        # mixed rows: entry[1] maps row index -> vx
        for r in range(len(hy) - 1):
            vx = entry[1][r]
            for c in range(len(vx) - 1):
                n += 1
                box = (vx[c] + TRIM, hy[r] + TRIM, vx[c + 1] - TRIM, hy[r + 1] - TRIM)
                im.crop(box).save(os.path.join(outdir, f"c{n:02d}.png"))
    else:
        vx = entry[1]
        for r in range(len(hy) - 1):
            for c in range(len(vx) - 1):
                n += 1
                box = (vx[c] + TRIM, hy[r] + TRIM, vx[c + 1] - TRIM, hy[r + 1] - TRIM)
                im.crop(box).save(os.path.join(outdir, f"c{n:02d}.png"))
    print(f"{short}: {n} cells from {os.path.basename(src)[:50]} {w}x{h}")
    total += n
print(f"TOTAL cells: {total}")
