#!/usr/bin/env python3
"""CUT 107 — crop douga grids with FITTED boundaries.
Layouts VERIFIED per grid (detect_borders107.py + own-eyes views):
- Most grids: uniform 4x3, clean border pairs; EVEN PITCH + 8px trim is the fit
  (CUT 106 method, verified on contact sheets).
- A1: 4x2 (8 panels; h-borders y=[4,682] only).
- A7: 4x3 but UNEVEN rows — use DETECTED bounds (cols [0,447,900,1342,1792],
  rows [0,437,875,1344]); even pitch would clip 8px of row 3 into row-2 cells.
- B8-r2: 4x3, detected row centers [0,453,901,1344]; even pitch would leave a
  2px border sliver atop row-2 cells.
- B8 v1: NO vertical borders detected (light-grey dividers below threshold) —
  B8 is 0/12 slotted; not cropped (spares stay as full-grid evidence).
Sizes: 1792x1344 grids -> 448x448 cells (4x3) / 448x672 (A1 4x2);
1920x1280 grids -> 480x427 cells.
Keys (1920x1280 / 2048x1152) converted webp -> PNG separately.
Run: python3 crop107.py   (reads grids/ + keys/ next to this script)
"""
import os
import shutil
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(BASE, "grids")
OUT = os.path.join(BASE, "drawings", "douga", "cells")
TRIM = 8

# stem -> (filename, cols, rows, col_bounds|None, row_bounds|None)
# bounds are border CENTER lines; cells are cut TRIM px inside them.
GRIDSPEC = {
    # stem -> (filename, cols, rows, col_bounds|None, row_bounds|None)
    # bounds are border CENTER lines; cells cut TRIM px inside them.
    # EVEN PITCH is used only where detection showed borders within ~5px of pitch.
    "a1": ("media-generation-grid-a1-point-rise-0-e4a80c3d-076d-4d74-9f27-09a71863b707.webp", 4, 2, None, None),
    "a3": ("media-generation-grid-a3-point-pushin-0-62f932f1-b545-4eb2-a5bf-74c1d5d445a1.webp", 4, 3, None, None),
    "a4": ("media-generation-grid-a4-point-hold2-0-37a79396-8756-4408-8925-06c1355a807f.webp", 4, 3, None, None),
    "a5": ("media-generation-grid-a5-point-hold3-0-5c2578e0-d548-44dc-b3ed-0fc82dde36a6.webp", 4, 3, None, None),
    "a6": ("media-generation-grid-a6-red-pooling-0-f4345901-ccf4-47b0-8327-1817008c1159.webp", 4, 3, None, None),
    "a7": ("media-generation-grid-a7-red-emerging-0-1eea9a97-2eab-4cf9-897a-20f0411576de.webp", 4, 3,
           [0, 447, 900, 1342, 1792], [0, 437, 875, 1344]),
    "b1": ("media-generation-grid-b1-coalesce-early-0-72f44c87-a6f7-4c98-bdf2-45d6df633616.webp", 4, 3, None, None),
    "b2": ("media-generation-grid-b2-coalesce-mid-0-385b68b6-bb3d-4e35-9cc4-c13a14dc7a44.webp", 4, 3, None, None),
    "b3": ("media-generation-grid-b3-coalesce-late-0-402c73c1-304b-4301-bf82-f9ef5822f082.webp", 4, 3, None, None),
    "b4": ("media-generation-grid-b4-coalesce-solid-0-d8e6160c-afc5-4879-8cd9-185274f3db52.webp", 4, 3, None, None),
    "b5": ("media-generation-grid-b5-manifest-breathe-0-748a00be-a0f0-4bcc-8f15-6f6a44d831b3.webp", 4, 3, None, None),
    "b6": ("media-generation-grid-b6-manifest-pushin-0-5d3582fa-8782-4ec9-a958-650871ccf137.webp", 4, 3, None, None),
    "b6r2": ("media-generation-grid-b6r2-manifest-pushin-0-303bd725-6bfa-4c23-b3f4-e706d144700f.webp", 4, 3, None, None),
    "b7": ("media-generation-grid-b7-manifest-glow-0-0fbd2be5-4c23-4dbc-a052-21da8404c09b.webp", 4, 3, None, None),
    "b7r2": ("media-generation-grid-b7r2-manifest-glow-0-18dcef81-2583-4bd5-b19a-1849e2e2851e.webp", 4, 3, None, None),
    "b8": ("media-generation-grid-b8-manifest-settle-0-19323370-ebd8-4142-a521-47425c771b5a.webp", 4, 3, None, None),
    "b8r2": ("media-generation-grid-b8r2-manifest-settle-0-c1bae37f-751e-483d-98a2-45f4736a8ba8.webp", 4, 3,
             None, [0, 453, 901, 1344]),
    "b9": ("media-generation-grid-b9-manifest-close-0-ca52f366-ca5c-44cb-b7cb-6ea12973174f.webp", 4, 3, None, None),
    "b12": ("media-generation-grid-b12-manifest-steady-0-664fb8f2-2da1-494b-b5a1-10d3b7e99994.webp", 4, 3,
            [0, 446, 894, 1342, 1792], [0, 435, 882, 1344]),
    "b13r2": ("media-generation-grid-b13r2-manifest-final-0-73f7d572-92bd-43c9-9ee7-6993346ab227.webp", 4, 3,
              [0, 456, 893, 1343, 1792], [0, 446, 895, 1344]),
    "c3": ("media-generation-grid-c3-flare-rise-0-aa377962-8b66-4619-ad6c-786a985c86be.webp", 4, 3,
           [0, 439, 894, 1344, 1792], [0, 432, 862, 1344]),
    "c4": ("media-generation-grid-c4-flare-peak-0-169644af-2a5e-49f8-9aa2-1f144c42247b.webp", 4, 3,
           [0, 479, 964, 1446, 1920], [0, 428, 860, 1280]),
    "c4r2": ("media-generation-grid-c4r2-flare-peak-0-ec200fce-2e3e-4a1d-809e-3489325a28c2.webp", 4, 3,
             [0, 445, 890, 1345, 1792], [0, 440, 898, 1344]),
    "c5": ("media-generation-grid-c5-flare-hold-0-b087eb31-a082-451d-bf61-66513a94b6f0.webp", 4, 2,
           [0, 479, 967, 1454, 1920], [0, 660, 1280]),
    "c5r2": ("media-generation-grid-c5r2-flare-hold-0-c1bd52c5-bf26-4c53-8229-f02592e54cf0.webp", 4, 3,
             [0, 476, 957, 1440, 1920], [0, 424, 850, 1280]),
    "c6": ("media-generation-grid-c6-flare-close-0-403d9cf8-3d66-4611-89e4-66f2aea20893.webp", 4, 3,
           [0, 447, 897, 1349, 1792], [0, 446, 883, 1344]),
    "c7": ("media-generation-grid-c7-manifest-settle-0-9ffc6132-a528-425d-843b-6231fba17989.webp", 4, 3,
           [0, 452, 894, 1349, 1792], [0, 451, 899, 1344]),
    "c7r2": ("media-generation-grid-c7r2-manifest-settle-0-4fbc3509-5112-45d9-9351-693c45e74001.webp", 4, 3,
             [0, 447, 894, 1341, 1792], [0, 449, 899, 1344]),
    "c8": ("media-generation-grid-c8-manifest-breathe-0-bc3a3b27-c5f2-4a0c-b4dc-8df4ebe321f0.webp", 4, 3,
           [0, 445, 894, 1343, 1792], [0, 441, 884, 1344]),
    "c9": ("media-generation-grid-c9-manifest-quiet-0-5d057b2d-5abf-442d-b86e-5738660acd3f.webp", 4, 3,
           [0, 447, 891, 1353, 1792], [0, 435, 876, 1344]),
    "d1": ("media-generation-grid-d1-hands-cu-0-36076a86-bc13-41d3-ac65-77336519626f.webp", 4, 3,
           [0, 447, 896, 1342, 1792], [0, 451, 906, 1344]),
    "d1r2": ("media-generation-grid-d1r2-hands-cu-0-5685b98e-2423-4fe5-a303-d4a43ee3bdf5.webp", 4, 3,
             [0, 448, 894, 1341, 1792], [0, 447, 899, 1344]),
    "d2": ("media-generation-grid-d2-hands-cu2-0-747c843c-5fed-447f-a0fb-48c3c99590b0.webp", 4, 3,
           [0, 445, 894, 1344, 1792], [0, 450, 905, 1344]),
    # NOT cropped (no slotted cells; spares stay as full-grid evidence):
    # b10/b11/c1/c2 never landed; b13 v1 (4 fallback cells), b7 v1, c7 spares etc.
}

if os.path.exists(OUT):
    shutil.rmtree(OUT)

total = 0
for stem, (fn, ncols, nrows, cb, rb) in GRIDSPEC.items():
    p = os.path.join(GRIDS, fn)
    if not os.path.exists(p):
        print(f"{stem}: MISSING {fn} — skipped")
        continue
    im = Image.open(p).convert("RGB")
    w, h = im.size
    cols = cb if cb else [round(w * i / ncols) for i in range(ncols + 1)]
    rows = rb if rb else [round(h * i / nrows) for i in range(nrows + 1)]
    d = os.path.join(OUT, stem)
    os.makedirs(d, exist_ok=True)
    n = 0
    for r in range(nrows):
        for c in range(ncols):
            n += 1
            x0, x1 = cols[c] + TRIM, cols[c + 1] - TRIM
            y0, y1 = rows[r] + TRIM, rows[r + 1] - TRIM
            cell = im.crop((x0, y0, x1, y1))
            cell.save(os.path.join(d, f"c{n:02d}.jpg"), quality=92)
    print(f"{stem}: {w}x{h} {ncols}x{nrows} cols={cols} rows={rows} -> {n} cells")
    total += n
print(f"TOTAL cells: {total}")

# keys webp -> png
KEYS = os.path.join(BASE, "keys")
import glob
for src in sorted(glob.glob(os.path.join(KEYS, "*.webp"))):
    dst = os.path.splitext(src)[0] + ".jpg"
    Image.open(src).convert("RGB").save(dst.replace(".png", ".jpg"), quality=95)
    print(f"key converted: {os.path.basename(dst)}")
