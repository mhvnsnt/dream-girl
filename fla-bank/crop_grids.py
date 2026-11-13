#!/usr/bin/env python3
"""Crop FLA-bank grids (3 cols x 4 rows) into per-drawing cells.

Bordered grids (Quezada/Janae/Ozzie): cut lines = detected black frame lines.
Borderless grid (Tammy): cut lines = detected near-white gutters.
Falls back to even division if detection fails. Crop only, no re-generation.
Writes cells + a montage per grid for own-eyes verification.
"""
import sys
from PIL import Image, ImageDraw
import numpy as np
import os

GRID_DIR = "/home/hatch/workspace/_fla-cutout-bank-20261112/bank"
OUT = os.path.join(GRID_DIR, "characters")

# (grid file substring, character, [(pose_slug, angle), ...] row-major 12)
GRIDS = [
    ("tammy-turnaround", "tammy", [
        ("stand", "front"), ("walk", "three-quarter"), ("walk", "profile"),
        ("stand", "back"), ("glance-back", "three-quarter-back"), ("laugh", "ms"),
        ("hands-on-hips", "front"), ("wave", "front"), ("tablet-point", "three-quarter"),
        ("sit-crosslegged", "front"), ("jump", "front"), ("smile", "ecu"),
    ]),
    ("quezada-guardian", "quezada", [
        ("point", "front"), ("walk", "three-quarter"), ("walk", "profile"),
        ("stand", "back"), ("arms-crossed", "front"), ("summon-blue", "front"),
        ("summon-red", "front"), ("laugh", "ms"), ("crouch", "three-quarter"),
        ("wave", "front"), ("pockets", "front"), ("head", "ecu"),
    ]),
    ("janae-buckle", "janae", [
        ("hands-on-hips", "front"), ("walk", "three-quarter"), ("walk", "profile"),
        ("stand", "back"), ("laugh", "front"), ("buckle-point", "front"),
        ("wave", "front"), ("sit-crosslegged", "front"), ("dance", "front"),
        ("hair-flip", "three-quarter"), ("arms-crossed", "front"), ("smile", "ecu"),
    ]),
    ("ozzie-zombie", "ozzie", [
        ("snarl", "front"), ("shamble-lunge", "three-quarter"), ("walk", "profile"),
        ("stand", "back"), ("roar", "front"), ("crouch", "three-quarter"),
        ("point", "front"), ("roar-b", "front"), ("arms-crossed", "front"),
        ("jump-attack", "three-quarter"), ("shamble-reach", "three-quarter"), ("grin", "ecu"),
    ]),
]

# cells that failed the own-eyes gate (1-based index within grid)
UNUSED = {("janae", 3), ("janae", 5), ("janae", 6)}


def find_cuts(proj, length, n_cells, is_dark):
    """Find n_cells-1 cut positions from a 1-D projection.
    is_dark: cut at strong dark lines (frames). else: cut at whitest gutters."""
    if is_dark:
        score = proj  # high = dark line
    else:
        score = 1.0 - proj  # high = white gutter
    cuts = []
    # expected regions: split length into n_cells equal spans; search each boundary zone
    for k in range(1, n_cells):
        centre = length * k / n_cells
        lo = int(max(0, centre - length * 0.06))
        hi = int(min(length, centre + length * 0.06))
        seg = score[lo:hi]
        if len(seg) == 0:
            cuts.append(int(centre))
        else:
            cuts.append(lo + int(np.argmax(seg)))
    return cuts


def main():
    import glob
    for substr, char, cells in GRIDS:
        paths = glob.glob(os.path.join(GRID_DIR, "grids", f"*{substr}*.png"))
        assert len(paths) == 1, paths
        src = paths[0]
        im = Image.open(src).convert("RGB")
        W, H = im.size
        a = np.asarray(im).astype(np.float32)
        # ink = 1 where pixel is non-white (any channel < 235)
        ink = (a.min(axis=2) < 235).astype(np.float32)
        col_proj = ink.mean(axis=0)  # per column, fraction inked
        row_proj = ink.mean(axis=1)
        # bordered if strong full-length dark lines exist near expected boundaries
        dark_cols = (col_proj > 0.85).sum()
        dark_rows = (row_proj > 0.85).sum()
        bordered = dark_cols > 4 and dark_rows > 4
        x_cuts = find_cuts(col_proj, W, 3, bordered)
        y_cuts = find_cuts(row_proj, H, 4, bordered)
        print(f"{char}: {W}x{H} bordered={bordered} x_cuts={x_cuts} y_cuts={y_cuts}")
        xs = [0] + x_cuts + [W]
        ys = [0] + y_cuts + [H]
        thumbs = []
        for idx, (pose, angle) in enumerate(cells, start=1):
            r, c = divmod(idx - 1, 3)
            box = (xs[c], ys[r], xs[c + 1], ys[r + 1])
            cell = im.crop(box)
            # trim a 2px frame border if bordered (frame lines sit on the cut)
            if bordered:
                cell = cell.crop((2, 2, cell.width - 2, cell.height - 2))
            dest_dir = os.path.join(OUT, char, "unused" if (char, idx) in UNUSED
                                    else "poses", f"{pose}")
            if (char, idx) in UNUSED:
                dest_dir = os.path.join(OUT, char, "unused")
            os.makedirs(dest_dir, exist_ok=True)
            name = f"{char}_{pose}_{angle}_{idx:02d}.png"
            cell.save(os.path.join(dest_dir, name))
            print(f"  {idx:02d} {name} {cell.size} -> {dest_dir.split('characters/')[1]}")
            thumbs.append((idx, cell))
        # montage for own-eyes verification (3x4, each 224px)
        m = Image.new("RGB", (3 * 224, 4 * 224), "white")
        for idx, cell in thumbs:
            r, c = divmod(idx - 1, 3)
            t = cell.copy()
            t.thumbnail((224, 224))
            m.paste(t, (c * 224 + (224 - t.width) // 2, r * 224 + (224 - t.height) // 2))
        d = ImageDraw.Draw(m)
        for idx, _ in thumbs:
            r, c = divmod(idx - 1, 3)
            d.text((c * 224 + 4, r * 224 + 4), str(idx), fill="red")
        m.save(os.path.join(GRID_DIR, "grids", f"montage-{char}-cells.png"))
        print(f"  montage: grids/montage-{char}-cells.png")


if __name__ == "__main__":
    main()
