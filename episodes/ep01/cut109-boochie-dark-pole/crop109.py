#!/usr/bin/env python3
"""CUT 109 — crop grid cells on TRUE detected borders (never assumed pitch).
Border lines come from detect_borders.py output (edge-score peaks, run centers).
Adjacent detections <30px apart are one border (the border's two edges);
a cell is the interval between consecutive border lines, inset 2px so no
border sliver ships. a8 has no black borders (pink gutters) — it gets a
pink-gutter scan instead, verified by red-line overlay + own-eyes contact
sheet. Mixed layouts: a5/a7/a11 = 4x3, a10/b2 = 4x4, c1 = 3x3, rest 3x4.
Run: python3 crop109.py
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

# (v-borders, h-borders) — run centers from detect_borders.py, 2026-11-15.
BORDERS = {
    "a1": ([22, 441, 459, 881, 899, 1318], [20, 450, 467, 883, 901, 1326, 1344, 1771]),
    "a2": ([36, 448, 462, 878, 892, 1305], [33, 454, 468, 882, 896, 1316, 1330, 1759]),
    "a3": ([33, 448, 463, 878, 893, 1308], [33, 459, 475, 887, 903, 1320, 1336, 1760]),
    "a4": ([40, 448, 464, 875, 891, 1300], [36, 466, 482, 891, 907, 1317, 1333, 1753]),
    "a5": ([40, 346, 362, 663, 679, 980, 996, 1302], [42, 628, 645, 1192, 1209, 1747]),
    "a6": ([22, 447, 459, 882, 894, 1317], [17, 453, 466, 886, 898, 1323, 1335, 1771]),
    "a7": ([22, 481, 499, 954, 971, 1423, 1441, 1895], [21, 420, 438, 827, 844, 1259]),
    # a8: no black borders (soft pink gutters) — lines measured from a8's own
    # pixels with a lowered edge threshold (0.25): col peaks 444 (0.33),
    # 879/880 (0.31), 1317 (0.35); row peaks 454 (0.37), 886/904 (0.40),
    # 1323/1341 (0.40) vs ~0.20 background. Verified by overlay + contact.
    "a8": ([25, 444, 880, 1317], [23, 454, 472, 886, 904, 1323, 1341, 1767]),
    "a9": ([42, 447, 466, 873, 893, 1299], [37, 453, 473, 885, 904, 1318, 1337, 1753]),
    "a10": ([35, 488, 507, 950, 968, 1412, 1429, 1880], [24, 322, 339, 603, 621, 911, 930, 1254]),
    "a11": ([35, 344, 360, 663, 679, 981, 997, 1306], [37, 581, 600, 1158, 1177, 1753]),
    "a12": ([46, 446, 465, 872, 890, 1296], [43, 468, 485, 897, 914, 1331, 1348, 1747]),
    "a13": ([33, 450, 464, 876, 891, 1307], [28, 451, 466, 886, 901, 1321, 1336, 1762]),
    "b1": ([36, 436, 452, 873, 890, 1305], [33, 452, 467, 888, 904, 1319, 1334, 1761]),
    "b2": ([34, 487, 506, 950, 968, 1413, 1432, 1882], [28, 329, 346, 623, 641, 918, 936, 1253]),
    "b3": ([36, 444, 461, 872, 889, 1304], [34, 453, 469, 889, 906, 1330, 1346, 1756]),
    "b4": ([36, 448, 466, 874, 893, 1304], [34, 453, 471, 885, 904, 1318, 1336, 1756]),
    "b5": ([39, 438, 457, 880, 899, 1302], [34, 445, 461, 868, 884, 1308, 1325, 1756]),
    "c1": ([54, 633, 1265, 1860], [35, 429, 834, 1246]),  # 3x3; vertical gutters ~35px wide — pre-merged centers (pair gap 30 missed them: 616/651, 1248/1282)
    "c2": ([13, 441, 456, 886, 900, 1327], [14, 445, 459, 884, 899, 1331, 1346, 1779]),
    "c3": ([40, 447, 467, 874, 894, 1301], [38, 453, 469, 871, 887, 1303, 1319, 1755]),
}


def pair_lines(dets, gap=30):
    """Merge detections <gap apart into one line (their center); singles stay."""
    lines = []
    i = 0
    while i < len(dets):
        j = i
        while j + 1 < len(dets) and dets[j + 1] - dets[j] <= gap:
            j += 1
        lines.append(sum(dets[i:j + 1]) // (j - i + 1))
        i = j + 1
    return lines


def pink_gutter_lines(im):
    """a8 fallback: gutters are light pink; score cols/rows by pinkness."""
    a = np.asarray(im.convert("RGB"), dtype=np.float32)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    pink = (r > 150) & (r - b > 25) & (r - g > 10)
    col = pink.mean(axis=0)
    row = pink.mean(axis=1)
    def peaks(score, thresh=0.55):
        idx = np.where(score > thresh)[0]
        runs = []
        if len(idx) == 0:
            return []
        s, p = idx[0], idx[0]
        for v in idx[1:]:
            if v - p > 3:
                runs.append((s, p))
                s = v
            p = v
        runs.append((s, p))
        return [(x + y) // 2 for x, y in runs]
    return peaks(col), peaks(row)


def crop_grid(name):
    src = os.path.join(GRIDS, f"{name}.png")
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if name in BORDERS:
        vx, hy = BORDERS[name]
        xs, ys = pair_lines(vx), pair_lines(hy)
    else:  # a8: pink-gutter scan
        xs, ys = pink_gutter_lines(im)
        print(f"{name}: pink-gutter lines x={xs} y={ys}")
        assert len(xs) == 4 and len(ys) == 5, f"a8 gutters unresolved: {xs} {ys}"
    ncols, nrows = len(xs) - 1, len(ys) - 1
    print(f"{name} {w}x{h} cols={ncols} rows={nrows} xs={xs} ys={ys}")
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
    # red-line overlay proof
    ov = im.copy()
    dr = ImageDraw.Draw(ov)
    for x in xs:
        dr.line([(x, 0), (x, h)], fill=(255, 0, 0), width=3)
    for y in ys:
        dr.line([(0, y), (w, y)], fill=(255, 0, 0), width=3)
    ov.save(os.path.join(OVER, f"{name}-overlay.png"))
    # contact sheet of cropped cells (own-eyes check)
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
for g in sorted(list(BORDERS.keys()) + ["a8"]):
    total += crop_grid(g)
print(f"TOTAL cells cropped: {total}")
