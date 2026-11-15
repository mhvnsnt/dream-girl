#!/usr/bin/env python3
"""CUT 110 — crop grid cells on TRUE detected borders (never assumed pitch).
Border lines from detect_borders.py (2026-11-15, output in detect_borders_out.txt).
Adjacent detections <30px apart are one border (pair_lines merge, CUT 109 method);
a cell is the interval between consecutive border lines, inset 2px.
Manual lines: b2 (NO detectable borders — even 4x3 division, verify by overlay),
b4 (outer top/left borders undetectable — vinyl touches the edge; edges estimated
from sibling grids), b5 (right outer edge undetectable; image edge used).
Run: python3 crop110.py
Outputs: drawings/douga/cells/<grid>/cNN.png + overlays/<grid>-overlay.png
  + contact/<grid>-contact.jpg (own-eyes check of cropped cells)
"""
import os
import numpy as np
from PIL import Image, ImageDraw

BASE = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(BASE, "grids")
CELLS = os.path.join(BASE, "drawings", "douga", "cells")
OVER = os.path.join(BASE, "overlays")
CONTACT = os.path.join(BASE, "contact")
for d in (CELLS, OVER, CONTACT):
    os.makedirs(d, exist_ok=True)

# (v-borders, h-borders) — raw run centers from detect_borders.py, except MANUAL.
BORDERS = {
    "a1": ([45, 465, 483, 901, 919, 1323, 1341, 1747], [33, 447, 466, 869, 889, 1309]),
    "a1-v1": ([69, 465, 473, 493, 501, 893, 912, 1298, 1306, 1326, 1334, 1715, 1723], [38, 432, 440, 461, 857, 864, 886, 1295, 1303]),
    "a2": ([56, 468, 484, 897, 914, 1319, 1335, 1737], [41, 444, 461, 870, 889, 1301]),
    "a3": ([15, 442, 459, 886, 904, 1330, 1347, 1772], [16, 436, 453, 869, 887, 1326]),
    "a4": ([37, 454, 472, 889, 908, 1322, 1341, 1752], [37, 444, 463, 873, 891, 1308]),
    "a5": ([51, 59, 457, 466, 482, 490, 887, 895, 911, 920, 1309, 1318, 1334, 1342, 1730, 1739], [33, 44, 431, 440, 458, 862, 871, 889, 1302, 1311]),
    "a6": ([48, 56, 481, 489, 515, 522, 940, 947, 974, 981, 1400, 1407, 1434, 1442, 1859, 1866], [31, 39, 408, 421, 429, 823, 837, 846, 1238, 1245]),
    "a7": ([42, 454, 476, 888, 909, 1317, 1339, 1746], [29, 437, 457, 869, 890, 1316]),
    "a8": ([41, 457, 475, 890, 907, 1317, 1334, 1747], [35, 442, 459, 869, 887, 1312]),
    "a9": ([27, 447, 470, 886, 907, 1324, 1347, 1760], [22, 435, 456, 873, 895, 1322]),
    "a10": ([50, 59, 456, 484, 493, 889, 918, 927, 1342, 1351, 1732, 1739], [30, 428, 437, 458, 856, 865, 885, 1302, 1310]),
    "a10-r2": ([33, 462, 483, 905, 927, 1347, 1368, 1791], [23, 442, 464, 885, 906, 1349]),  # ROUND 1 alternate — NOT cropped (unused; right edge manual, unverified)
    "a10-r3": ([34, 483, 509, 954, 978, 1420, 1444, 1884], [20, 414, 434, 834, 854, 1258]),  # ROUND 1 — A10 re-gen, warm skin (detect_borders 2026-11-15)
    "b7": ([0, 448, 896, 1344, 1792], [0, 448, 896, 1344]),  # ROUND 1 MANUAL even division (no detectable borders, b2 precedent)
    "b7-r2": ([0, 448, 896, 1344, 1792], [0, 448, 896, 1344]),  # ROUND 1 alternate — MANUAL even division (label too large for full-bleed crop; unused)
    "b7-r3": ([25, 443, 466, 884, 909, 1326, 1352, 1765], [25, 439, 463, 880, 904, 1318]),  # ROUND 1 — label-turn completion (detect_borders 2026-11-15)
    "b1": ([26, 442, 467, 882, 908, 1324, 1349, 1762], [27, 441, 465, 905, 1319]),
    "b2": ([0, 448, 896, 1344, 1792], [0, 448, 896, 1344]),  # MANUAL even division
    "b3": ([24, 436, 467, 879, 910, 1321, 1352, 1765], [29, 432, 461, 876, 906, 1315]),
    "b4": ([24, 448, 911, 1354, 1767], [24, 451, 896, 1322]),  # MANUAL outer edges
    "b5": ([37, 455, 894, 1334, 1792], [42, 452, 892, 1304]),  # MANUAL right edge
    "b6": ([21, 437, 460, 883, 905, 1328, 1350, 1766], [24, 440, 465, 881, 904, 1320]),
    "c1": ([55, 464, 480, 887, 904, 1314, 1330, 1734], [42, 438, 455, 858, 876, 1299]),
    "c2": ([56, 489, 498, 517, 526, 944, 952, 971, 980, 1399, 1407, 1426, 1435, 1853, 1861], [27, 408, 417, 435, 444, 818, 827, 845, 1242, 1251]),
    "c3": ([45, 455, 477, 887, 910, 1314, 1336, 1745], [34, 436, 459, 865, 888, 1309]),
    "c4": ([48, 450, 459, 481, 491, 876, 885, 908, 1303, 1312, 1334, 1344, 1741], [37, 435, 445, 462, 857, 867, 886, 1295, 1305]),
    "c5": ([53, 462, 480, 887, 905, 1313, 1332, 1736], [38, 444, 464, 869, 889, 1309]),
    "c6": ([34, 450, 471, 886, 908, 1321, 1342, 1755], [26, 439, 458, 869, 887, 1316]),
}
MANUAL = {"b2", "b4", "b5", "b7", "b7-r2"}


def pair_lines(dets, gap=35):
    lines = []
    i = 0
    while i < len(dets):
        j = i
        while j + 1 < len(dets) and dets[j + 1] - dets[j] <= gap:
            j += 1
        lines.append(sum(dets[i:j + 1]) // (j - i + 1))
        i = j + 1
    return lines


def crop_grid(name):
    src = os.path.join(GRIDS, f"{name}.png")
    im = Image.open(src).convert("RGB")
    w, h = im.size
    outdir_pre = os.path.join(CELLS, name)
    if os.path.isdir(outdir_pre) and len([f for f in os.listdir(outdir_pre) if f.startswith("c") and f.endswith(".png")]) == 12:
        print(f"{name}: 12 cells already cropped, skipping")
        return 12
    vx, hy = BORDERS[name]
    xs, ys = pair_lines(vx), pair_lines(hy)
    ncols, nrows = len(xs) - 1, len(ys) - 1
    assert ncols == 4 and nrows == 3, f"{name}: got {ncols}x{nrows}, expected 4x3 (xs={xs} ys={ys})"
    print(f"{name} {w}x{h} cols={ncols} rows={nrows} xs={xs} ys={ys}{' MANUAL' if name in MANUAL else ''}")
    outdir = os.path.join(CELLS, name)
    os.makedirs(outdir, exist_ok=True)
    cells = []
    n = 0
    for r in range(nrows):
        for c in range(ncols):
            n += 1
            x0, x1 = xs[c] + 2, xs[c + 1] - 2
            y0, y1 = ys[r] + 2, ys[r + 1] - 2
            cell = im.crop((x0, y0, x1, y1))
            cell.save(os.path.join(outdir, f"c{n:02d}.png"))
            cells.append((x0, y0, x1, y1))
    ov = im.copy()
    dr = ImageDraw.Draw(ov)
    for x in xs:
        dr.line([(x, 0), (x, h)], fill=(255, 0, 0), width=3)
    for y in ys:
        dr.line([(0, y), (w, y)], fill=(255, 0, 0), width=3)
    ov.save(os.path.join(OVER, f"{name}-overlay.png"))
    cw, chh = cells[0][2] - cells[0][0], cells[0][3] - cells[0][1]
    tw, th = 320, int(320 * chh / cw)
    sheet = Image.new("RGB", (ncols * tw, nrows * th), (255, 255, 255))
    for i, (x0, y0, x1, y1) in enumerate(cells):
        cell = im.crop((x0, y0, x1, y1)).resize((tw, th), Image.LANCZOS)
        sheet.paste(cell, ((i % ncols) * tw, (i // ncols) * th))
    sheet.save(os.path.join(CONTACT, f"{name}-contact.jpg"), quality=88)
    print(f"  -> {n} cells {cw}x{chh} in {outdir}")
    return n


total = 0
for g in sorted(BORDERS.keys()):
    total += crop_grid(g)
print(f"TOTAL cells cropped: {total}")
