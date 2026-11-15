#!/usr/bin/env python3
"""CUT 103 — crop douga grids to cells (v4 method: 448px cells, 8px gutter trim -> 432x432).
Portrait grids (1344x1792): 3 cols x 4 rows. Landscape grids (1792x1344): 4 cols x 3 rows.
Cells are row-major c01..c12 in both orientations. Only usable (gated) grids are cropped;
FAILED grids (c1 v1, c2 v1) are skipped — kept on file, never in the cut.
Run: python3 crop_grids.py  (idempotent; skips existing cells)
"""
import os
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))  # workdir _cut103-fill-20261114/
GRIDS = os.path.join(BASE, "grids")
OUT = os.path.join(BASE, "drawings", "douga", "cells")

GRIDS_TO_CROP = [
    "grid-a1-lift-early", "grid-a2-lift-mid", "grid-a3-lift-high",
    "grid-a4-lift-early2", "grid-a5-lift-midlate",
    "grid-b1-talk-1", "grid-b2-talk-2", "grid-b3-talk-3", "grid-b4-talk-4",
    "grid-b5-talk-5", "grid-b6-talk-6", "grid-b7-talk-7", "grid-b8-talk-8",
    "grid-c1-laugh-build-r2", "grid-c2-laugh-full-r2", "grid-c3-laugh-peak",
    "grid-c4-laugh-sustain", "grid-c6-laugh-echo",
]
# short names for the frame map
SHORT = {
    "grid-a1-lift-early": "a1", "grid-a2-lift-mid": "a2", "grid-a3-lift-high": "a3",
    "grid-a4-lift-early2": "a4", "grid-a5-lift-midlate": "a5",
    "grid-b1-talk-1": "b1", "grid-b2-talk-2": "b2", "grid-b3-talk-3": "b3",
    "grid-b4-talk-4": "b4", "grid-b5-talk-5": "b5", "grid-b6-talk-6": "b6",
    "grid-b7-talk-7": "b7", "grid-b8-talk-8": "b8",
    "grid-c1-laugh-build-r2": "c1r2", "grid-c2-laugh-full-r2": "c2r2",
    "grid-c3-laugh-peak": "c3", "grid-c4-laugh-sustain": "c4",
    "grid-c6-laugh-echo": "c6",
}

TRIM = 8
CELL = 448

total = 0
for g in GRIDS_TO_CROP:
    src = os.path.join(GRIDS, g + ".png")
    im = Image.open(src)
    w, h = im.size
    if w == 1344 and h == 1792:
        cols, rows = 3, 4
    elif w == 1792 and h == 1344:
        cols, rows = 4, 3
    else:
        raise SystemExit(f"{g}: unexpected size {w}x{h}")
    outdir = os.path.join(OUT, SHORT[g])
    os.makedirs(outdir, exist_ok=True)
    for n in range(12):
        out_path = os.path.join(outdir, f"c{n+1:02d}.png")
        if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
            total += 1
            continue
        r, c = divmod(n, cols)
        x0, y0 = c * CELL + TRIM, r * CELL + TRIM
        cell = im.crop((x0, y0, x0 + CELL - 2 * TRIM, y0 + CELL - 2 * TRIM))
        assert cell.size == (432, 432), (g, n, cell.size)
        cell.save(out_path)
        total += 1
    print(f"{g}: {w}x{h} {cols}x{rows} -> {SHORT[g]}/c01..c12")
print(f"cells cropped: {total}")
