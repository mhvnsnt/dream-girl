#!/usr/bin/env python3
"""CUT 103 — detect the TRUE panel layout of each douga grid.
The crop assumed 1344x1792 = 3 cols x 4 rows (448px pitch). Own-eyes gate
found visible panel seams in f60 (a5 c01), f200 (b1 c10), f312 (b8 c12):
those grids are actually 4 cols x 3 rows in a portrait canvas (336px pitch).
This script finds the real panel borders (long dark lines) per grid and
reports cols, rows, and exact cell boxes. Run: python3 detect_grids.py
"""
import os
import numpy as np
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(BASE, "grids")
FILES = sorted(f for f in os.listdir(GRIDS) if f.endswith(".png"))


def find_lines(profile, length, min_frac=0.75, thresh=0.35):
    """profile: 1D array, fraction of dark pixels along each column/row.
    Returns list of (start, end) runs where profile > thresh, covering most of the axis."""
    dark = profile > thresh
    runs = []
    i = 0
    n = len(dark)
    while i < n:
        if dark[i]:
            j = i
            while j < n and dark[j]:
                j += 1
            runs.append((i, j - 1))
            i = j
        else:
            i += 1
    return runs


for fn in FILES:
    im = np.asarray(Image.open(os.path.join(GRIDS, fn)).convert("L"), dtype=np.float32) / 255.0
    h, w = im.shape
    dark = (im < 0.25).astype(np.float32)
    col_frac = dark.mean(axis=0)  # per column: fraction of dark pixels
    row_frac = dark.mean(axis=1)
    vlines = find_lines(col_frac, h)
    hlines = find_lines(row_frac, w)
    # filter: a real grid line spans most of the axis (already via thresh 0.75? use 0.5)
    vlines = [r for r in vlines if col_frac[r[0]:r[1] + 1].max() > 0.5]
    hlines = [r for r in hlines if row_frac[r[0]:r[1] + 1].max() > 0.5]
    print(f"{fn} {w}x{h}  v-lines:{[(a, b) for a, b in vlines]}  h-lines:{[(a, b) for a, b in hlines]}")
