#!/usr/bin/env python3
"""Montray 2D — cut bare-action pieces from approved shirtless art.

Source: ~/workspace/dream-girl/designs/cutout-montray.png (895x1017, B&W manga
shirtless skate action, pink background). Approved art — the ACTION outfit
(shirtless + black cargo pants) per sheet v1 notes.
Method: crop rects (measured from own-eyes view of the art) -> remove pink
background by color distance (binary alpha 0/255 per Harmony Step 4) -> save
RGBA PNGs + report bbox/alpha stats. Pieces are ACTION-POSE 3/4 view, NOT a
T-pose base — labeled as such in the manifest. No pixels are invented.
Pink bg ~ (254,172,186); figure is greyscale ink (R~G~B), so distance from
pink separates cleanly. Threshold: dist < 60 -> transparent, else opaque.
"""
import hashlib
import json
import os
from PIL import Image
import numpy as np

SRC = "/home/hatch/workspace/dream-girl/designs/cutout-montray.png"
OUT = "/home/hatch/workspace/_cast-basebodies-20261112/montray-2d/pieces"
os.makedirs(OUT, exist_ok=True)

# v2 bboxes — measured from v1 own-eyes gate (2026-11-12 ~22:05 CT).
# v1 defects: TORSO caught chin/face (y0 too high); ARM_U_L caught beard sliver;
# ARM_F pieces CONTAINED the hands (overlap with HAND pieces — split at wrist);
# HAND_R/L cut fingers off at bottom (y1 too high); SHOE_L cut shoe body off
# (shoe sits y~880-990, v1 stopped at 925); PANTS caught bowl ledge / shoe.
# Pink-alpha is CORRECT (sampled: pink px alpha=0); the pink seen in single-piece
# views is the viewer compositing, not the file. v1 files kept, marked SUPERSEDED.
CROPS = {
    "DG_MONTRAY_BARE_TORSO_ACTION": (280, 275, 585, 485),
    "DG_MONTRAY_BARE_ARM_U_R_ACTION": (150, 260, 330, 405),
    "DG_MONTRAY_BARE_ARM_F_R_ACTION": (15, 345, 230, 455),
    "DG_MONTRAY_BARE_HAND_R_ACTION": (55, 445, 165, 545),
    "DG_MONTRAY_BARE_ARM_U_L_ACTION": (560, 240, 730, 385),
    "DG_MONTRAY_BARE_ARM_F_L_ACTION": (690, 280, 895, 375),
    "DG_MONTRAY_BARE_HAND_L_ACTION": (740, 335, 895, 450),
    "DG_MONTRAY_PANTS_CARGO_ACTION_L": (215, 460, 455, 855),
    "DG_MONTRAY_PANTS_CARGO_ACTION_R": (445, 460, 705, 745),
    "DG_MONTRAY_SHOE_ACTION_L": (250, 845, 450, 1000),
    "DG_MONTRAY_SHOE_ACTION_R": (550, 700, 700, 825),
}

PINK = np.array([254.0, 172.0, 186.0])
THRESH = 60.0

im = Image.open(SRC).convert("RGB")
W, H = im.size
print(f"source {SRC} {W}x{H}")
arr = np.asarray(im).astype(np.float32)

report = {}
for name, (x0, y0, x1, y1) in CROPS.items():
    x0, y0 = max(0, x0), max(0, y0)
    x1, y1 = min(W, x1), min(H, y1)
    crop = arr[y0:y1, x0:x1]
    dist = np.sqrt(((crop - PINK) ** 2).sum(axis=2))
    alpha = np.where(dist < THRESH, 0, 255).astype(np.uint8)
    rgba = np.dstack([crop.astype(np.uint8), alpha])
    out = Image.fromarray(rgba, "RGBA")
    path = os.path.join(OUT, name + ".png")
    out.save(path)
    n_opaque = int((alpha == 255).sum())
    n_trans = int((alpha == 0).sum())
    sha = hashlib.sha256(open(path, "rb").read()).hexdigest()[:16]
    size = os.path.getsize(path)
    report[name] = {
        "file": path, "crop_px": [x0, y0, x1, y1],
        "size_px": [x1 - x0, y1 - y0], "bytes": size, "sha256_16": sha,
        "opaque_px": n_opaque, "transparent_px": n_trans,
        "opaque_frac": round(n_opaque / max(1, n_opaque + n_trans), 3),
        "source": "cutout-montray.png (approved shirtless action art)",
        "view": "ACTION-3/4", "state": "bare-action-derived, NOT T-pose",
    }
    print(f"{name}: {x1-x0}x{y1-y0} opaque={n_opaque} trans={n_trans} "
          f"frac={report[name]['opaque_frac']} sha={sha} bytes={size}")

with open(os.path.join(OUT, "CUT-REPORT-v2.json"), "w") as f:
    json.dump(report, f, indent=1)
print("wrote CUT-REPORT-v2.json")

# contact sheet for own-eyes gating (checkerboard bg so alpha reads)
tiles = []
for name in CROPS:
    p = Image.open(os.path.join(OUT, name + ".png"))
    p.thumbnail((220, 220))
    tile = Image.new("RGBA", (220, 220), (255, 255, 255, 255))
    # checker
    cb = Image.new("RGBA", (220, 220), (255, 255, 255, 255))
    px = cb.load()
    for yy in range(0, 220, 20):
        for xx in range(0, 220, 20):
            if (xx // 20 + yy // 20) % 2 == 0:
                for y2 in range(yy, min(yy + 20, 220)):
                    for x2 in range(xx, min(xx + 20, 220)):
                        px[x2, y2] = (200, 200, 200, 255)
    tile = Image.alpha_composite(cb, Image.new("RGBA", (220, 220), (0, 0, 0, 0)))
    tile.paste(p, ((220 - p.size[0]) // 2, (220 - p.size[1]) // 2), p)
    tiles.append((name, tile))
cols = 4
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new("RGBA", (cols * 220, rows * 240), (255, 255, 255, 255))
from PIL import ImageDraw
d = ImageDraw.Draw(sheet)
for i, (name, tile) in enumerate(tiles):
    cx, cy = (i % cols) * 220, (i // cols) * 240
    sheet.paste(tile, (cx, cy))
    d.text((cx + 4, cy + 222), name.replace("DG_MONTRAY_", ""), fill=(0, 0, 0))
sheet.convert("RGB").save("/home/hatch/workspace/_cast-basebodies-20261112/montray-2d/proof/bare-action-pieces-contact-v2.png")
print("wrote proof/bare-action-pieces-contact-v2.png")
