#!/usr/bin/env python3
"""CUT 111 — crop each grid into cells by EVEN DIVISION using the known layout.

Why even division, not gutter detection: the gutters are dark grey (not pure
black) and Ozzie's black clothing creates false gutter bands, so blackness
thresholding gives 63-cell false splits on 9 grids (A2 A6 C1 C2 D1 D4 D5 D6)
and misses a gutter on A8. The grids are regular — cells are uniform — so
even division by the known (rows, cols) with a 12px inset clears the gutters.

Layouts verified by own-eyes viewing + the clean detections (14 grids):
  rows x cols per grid. A8 is 3x3 = 9 cells (not 12 — corrected).
  A4 is 2x4 = 8 cells.
Cells are named <grid>-r<R>c<C>.png in reading order.
"""
import os, glob
from PIL import Image

WORK = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(WORK, "grids")
CELLS = os.path.join(WORK, "cells")
INSET = 12  # px per side — clears the ~6-12px gutters + outer border

# grid stem prefix -> (rows, cols). Keyed by the short name after 'grid-'.
# Layouts verified by own-eyes viewing of every grid (2026-11-15 ~06:25-07:05 CT).
# WARNING: the (3,4)-for-all default was WRONG — 4x2 grids (a2-v1, a3, a4, a7,
# a8, a11, a12, a15), the 4x4 grids (b2, b5) and the 3x3 grid (b3) must use
# their own layouts or the crop splits cells. a9 is (3,4) = 12 cells (12 tops
# read off it); its sheet is 1120x2240, not 1344x1792 as the first log said.
LAYOUT = {
    "a1-phone-1000": (3, 4),
    "a2-phone-1012": (2, 4),        # v1, SPARE (superseded by r2)
    "a2-phone-1012-r2": (3, 4),     # r2, PRIMARY
    "a3-phone-1024": (2, 4),
    "a4-phone-1036": (2, 4),        # SPARE (superseded by a13 top-up)
    "a5-phone-1048": (3, 4),
    "a6-phone-1060": (3, 4),        # v1, PRIMARY
    "a6-phone-1060-r2": (3, 4),     # r2, SPARE
    "a7-phone-1072": (2, 4),
    "a8-phone-1084": (2, 4),
    "a9-phone-1096": (3, 4),
    "a10-phone-1108": (3, 4),
    "a11-phone-1120": (2, 4),
    "a12-phone-1132": (2, 4),
    "a13-topup-1030": (3, 4),
    "a14-topup-1076": (3, 4),
    "a15-topup-1144": (2, 4),
    "b1-tilt-start": (3, 4),
    "b2-tilt-mid": (4, 4),          # 16 cells: rows 1-2 phone+chin, rows 3-4 face-down
    "b3-tilt-mid2": (3, 3),         # 9 cells; r2c2 is a tablet-zoom outlier — EXCLUDE
    "b4-tilt-late": (3, 4),
    "b5-tilt-end": (4, 4),          # 16 cells, face FORWARD — reassigned to Beat C (spare)
    "b6-tilt-face": (3, 4),
    "b7-tilt-face2": (3, 4),
    "c1-face-grin": (3, 4),
    "c2-face-hold": (3, 4),
}

def short_name(path):
    base = os.path.basename(path)
    # media-generation-grid-a1-walk-early-0-<hash>.webp -> a1-walk-early
    s = base.replace("media-generation-grid-", "").replace(".webp", "")
    # strip the trailing -0-<hash>
    parts = s.split("-0-")
    return parts[0]

def main():
    files = sorted(glob.glob(os.path.join(GRIDS, "media-generation-grid-*.webp")))
    total = 0
    for f in files:
        name = short_name(f)
        if name not in LAYOUT:
            print(f"SKIP {name}: no layout entry")
            continue
        rows, cols = LAYOUT[name]
        im = Image.open(f).convert("RGB")
        W, H = im.size
        cw, ch = W / cols, H / rows
        outdir = os.path.join(CELLS, name)
        os.makedirs(outdir, exist_ok=True)
        n = 0
        for r in range(rows):
            for c in range(cols):
                x0 = int(round(c * cw)) + INSET
                y0 = int(round(r * ch)) + INSET
                x1 = int(round((c + 1) * cw)) - INSET
                y1 = int(round((r + 1) * ch)) - INSET
                im.crop((x0, y0, x1, y1)).save(
                    os.path.join(outdir, f"{name}-r{r+1}c{c+1}.png"))
                n += 1
        print(f"{name}: {W}x{H} {rows}x{cols} = {n} cells ({int(cw)-2*INSET}x{int(ch)-2*INSET} each)")
        total += n
    print(f"TOTAL cells: {total}")

if __name__ == "__main__":
    main()
