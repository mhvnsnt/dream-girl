#!/usr/bin/env python3
"""CUT 103 — fit each grid's TRUE layout (cols x rows + border positions).
Uses long-straight-edge detection (detect_borders.py logic) at two thresholds,
merges nearby lines into boundaries, and fits (cols, rows) in {(3,3),(3,4),
(4,3),(4,4)} by checking boundary count and even spacing. Prints the fit per
grid; flags grids that fit nothing (need a visual check).
Run: python3 fit_layouts.py
"""
import os
import numpy as np
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(BASE, "grids")
FILES = sorted(f for f in os.listdir(GRIDS) if f.endswith(".png"))


def peaks(score, thresh):
    idx = np.where(score > thresh)[0]
    if len(idx) == 0:
        return []
    runs = []
    start = idx[0]
    prev = idx[0]
    for i in idx[1:]:
        if i - prev > 3:
            runs.append((start, prev))
            start = i
        prev = i
    runs.append((start, prev))
    return [(a + b) // 2 for a, b in runs]


def merge_close(pos, gap=25):
    """Merge boundary positions within `gap` px into their mean."""
    if not pos:
        return []
    pos = sorted(pos)
    out = [pos[0]]
    for p in pos[1:]:
        if p - out[-1] <= gap:
            out[-1] = (out[-1] + p) // 2
        else:
            out.append(p)
    return out


def fit_boundaries(b, total, options):
    """b: merged boundary positions (should be n+1 incl. outer frame).
    total: canvas size. options: list of n (cols or rows) to try.
    Returns (n, boundaries, err) for the best fit, or None."""
    best = None
    for n in options:
        if len(b) != n + 1:
            continue
        span = b[-1] - b[0]
        pitch = span / n
        err = max(abs((b[k] - b[0]) - k * pitch) for k in range(n + 1))
        if best is None or err < best[2]:
            best = (n, b, err)
    return best


for fn in FILES:
    im = np.asarray(Image.open(os.path.join(GRIDS, fn)).convert("L"), dtype=np.float32) / 255.0
    h, w = im.shape
    gx = np.abs(im[:, 2:] - im[:, :-2]) > 0.35
    col = gx.mean(axis=0)
    gy = np.abs(im[2:, :] - im[:-2, :]) > 0.35
    row = gy.mean(axis=1)
    # union of peaks at 0.7 and 0.5 thresholds (0.5 catches faint borders)
    vx = merge_close(peaks(col, 0.7) + peaks(col, 0.5))
    hy = merge_close(peaks(row, 0.7) + peaks(row, 0.5))
    cfit = fit_boundaries(vx, w, [3, 4])
    rfit = fit_boundaries(hy, h, [3, 4])
    # also try fitting with the outer frame assumed at 0/total when missing
    print(f"{fn} {w}x{h}")
    print(f"  v-bounds={vx} -> cols fit: {cfit}")
    print(f"  h-bounds={hy} -> rows fit: {rfit}")
