#!/usr/bin/env python3
"""CUT 103 — detect true panel borders per grid via long straight edges.
Panel borders are ~2-4px black lines spanning the FULL height/width of the
grid; content edges are scattered. Score each column by the fraction of rows
with a strong vertical edge; a border column scores near 1.0. Same for rows.
Reports the border x/y positions per grid -> cols, rows, cell boxes.
Run: python3 detect_borders.py
"""
import os
import numpy as np
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(BASE, "grids")
FILES = sorted(f for f in os.listdir(GRIDS) if f.endswith(".webp"))


def peaks(score, thresh=0.7):
    """Indices where score > thresh, clustered into runs; return run centers."""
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


for fn in FILES:
    im = np.asarray(Image.open(os.path.join(GRIDS, fn)).convert("L"), dtype=np.float32) / 255.0
    h, w = im.shape
    # strong vertical edges: |I(x+1) - I(x-1)| > 0.35
    gx = np.abs(im[:, 2:] - im[:, :-2]) > 0.35
    col_score = gx.mean(axis=0)
    gy = np.abs(im[2:, :] - im[:-2, :]) > 0.35
    row_score = gy.mean(axis=1)
    vx = peaks(col_score, 0.7)
    hy = peaks(row_score, 0.7)
    print(f"{fn} {w}x{h}")
    print(f"  v-borders x={vx} (n={len(vx)})")
    print(f"  h-borders y={hy} (n={len(hy)})")
