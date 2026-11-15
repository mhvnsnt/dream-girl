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
LAYOUT = {
    "a1-walk-early": (3, 4),
    "a2-walk-mid": (3, 4),
    "a3-walk-midlate": (4, 3),
    "a4-walk-late": (2, 4),
    "a5-walk-mid2": (3, 4),
    "a6-walk-mid3": (4, 3),
    "a7-walk-late2": (3, 4),
    "a8-walk-end": (3, 3),
    "a9-walk-topup": (3, 4),
    "a10-walk-topup2": (3, 4),
    "b1-notice-early": (3, 4),
    "b2-notice-mid": (3, 4),
    "b3-notice-late": (3, 4),
    "b4-notice-end": (4, 3),
    "c1-doubletake-first": (3, 4),
    "c2-doubletake-second": (3, 4),
    "d1-grin-early": (3, 4),
    "d2-grin-mid": (3, 4),
    "d3-grin-hold": (4, 3),
    "d4-grin-dare": (4, 3),
    "d5-grin-settle": (4, 3),
    "d6-grin-late": (4, 3),
    "d7-grin-end": (3, 4),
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
