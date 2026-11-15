#!/usr/bin/env python3
"""CUT 104 — crop douga grids with TRUE per-grid boundaries (border detection
+ viewed layouts). NEVER assume uniform pitch: D3 is a MIXED grid (rows 1-2
are 3-wide, row 3 is 4-wide = 10 panels, not 12); B6/B7/D4 interior borders
were below the 0.7 detection threshold and were fitted (0.3 scan + even
pitch + viewed layout) — verify on contact sheets before assembly.
Boundaries are border CENTERS (detector returns pairs for thick lines);
cells are cropped 6px inside each border. Source grids are webp; cells are
PNG (small, ~400x400). Keys are converted webp -> PNG separately.
Run: python3 crop104.py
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
    "grid-a1-lean-early": ("a1", [24, 489, 966, 1435, 1894], [21, 428, 844, 1260]),
    "grid-a2-lean-mid": ("a2", [45, 479, 893, 1312, 1743], [32, 450, 878, 1310]),
    "grid-a3-lean-late": ("a3", [40, 459, 899, 1330, 1750], [36, 443, 873, 1309]),
    "grid-a4-lean-settle": ("a4", [42, 465, 896, 1325, 1748], [36, 448, 875, 1313]),
    "grid-a5-lean-end": ("a5", [47, 469, 900, 1323, 1743], [41, 447, 873, 1301]),
    "grid-a6-lean-closure": ("a6", [29, 464, 911, 1328, 1760], [24, 448, 881, 1318]),
    "grid-b1-pitch-1": ("b1", [43, 466, 900, 1323, 1746], [37, 460, 883, 1305]),
    "grid-b2-pitch-2-r2": ("b2r2", [53, 502, 964, 1418, 1865], [37, 429, 828, 1241]),
    "grid-b3-pitch-3": ("b3", [38, 496, 966, 1422, 1879], [28, 448, 852, 1253]),
    "grid-b4-pitch-4": ("b4", [52, 489, 913, 1330, 1737], [43, 445, 875, 1298]),
    "grid-b5-pitch-5": ("b5", [47, 477, 903, 1322, 1742], [35, 461, 892, 1317]),
    # b6 MIXED: rows 1-2 are 3-wide, row 3 is 4-wide -> 10 panels (viewed + strict scan)
    "grid-b6-pitch-6": ("b6",
        {0: [51, 512, 1009, 1739], 1: [51, 490, 968, 1739], 2: [51, 485, 908, 1409, 1739]},
        [41, 446, 880, 1302]),
    # b7 MIXED: rows 1-2 are 3-wide, row 3 is 4-wide -> 10 panels (viewed + strict scan)
    "grid-b7-pitch-7": ("b7",
        {0: [48, 596, 1189, 1742], 1: [48, 596, 1189, 1742], 2: [48, 501, 903, 1327, 1742]},
        [30, 443, 889, 1312]),
    "grid-b8-pitch-8": ("b8", [39, 480, 915, 1333, 1751], [29, 432, 873, 1311]),
    "grid-b9-pitch-9": ("b9", [38, 475, 910, 1332, 1754], [36, 459, 891, 1311]),
    "grid-b10-pitch-10": ("b10", [32, 472, 912, 1332, 1758], [28, 462, 891, 1318]),
    "grid-b11-pitch-closure": ("b11", [44, 475, 901, 1331, 1746], [41, 446, 886, 1303]),
    "grid-b12-pitch-closure2": ("b12", [39, 466, 898, 1323, 1750], [36, 460, 895, 1311]),
    "grid-c1-finger-1": ("c1", [44, 465, 900, 1323, 1744], [36, 444, 875, 1309]),
    "grid-c3-finger-3": ("c3", [39, 497, 959, 1421, 1878], [27, 440, 845, 1253]),
    "grid-c4-finger-4": ("c4", [44, 465, 896, 1322, 1744], [36, 448, 878, 1308]),
    "grid-c5-finger-closure": ("c5", [47, 474, 911, 1330, 1742], [36, 456, 879, 1312]),
    "grid-d1-grin-build-cu": ("d1", [56, 475, 907, 1323, 1735], [47, 451, 874, 1289]),
    "grid-d2-brow-snap-cu": ("d2", [47, 475, 900, 1324, 1741], [38, 442, 873, 1302]),
    # d3 MIXED: rows 1-2 are 3-wide, row 3 is 4-wide -> 10 panels
    "grid-d3-laugh-flutter-cu": ("d3",
        {0: [46, 586, 1207, 1742], 1: [46, 586, 1207, 1742], 2: [46, 474, 900, 1330, 1742]},
        [37, 445, 879, 1305]),
    "grid-d4-laugh-settle-cu": ("d4", [53, 505, 962, 1406, 1863], [49, 453, 819, 1224]),  # hy fitted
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
