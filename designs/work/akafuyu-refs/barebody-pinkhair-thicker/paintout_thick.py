#!/usr/bin/env python3
"""Paint out small invented defects on the THICKER bare-body round outputs.

Method (from the slimmer run's paintout_r4.py): paint ONLY the defect
pixels (matched by colour) inside a tight measured box, with the
image's own skin colour, so the surrounding anatomy is untouched.
A box paint-out (painting the whole rectangle) makes a visible flat
rectangle — never do that.

Defects (measured, all in the round-output pixel coords):
  FRONT r2: a red V + vertical line on the sternum (chest, y308-356,
    centre x~180-200) and a small red mark on the belly (y390-394,
    x186-198). The vulva (y512-543) is CORRECT anatomy — NOT touched.
  BACK r1: pink/red speckles on the buttocks/thighs (y442-516).
    The hair (y8-323) is NOT touched.

Outputs: {view}-r{N}-clean.png next to the source. The cleaned
files are what the assembly uses.
"""
import numpy as np
from PIL import Image
import os

OUT = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-pinkhair-thicker"

def skin_of(a, y, x):
    """Sample the skin colour from a known-skin pixel (a torso pixel
    that is light warm skin, not a defect)."""
    return tuple(int(v) for v in a[y, x][:3])

def paint_red(path, boxes, skin_xy):
    a = np.asarray(Image.open(path).convert("RGB")).astype(int)
    skin = skin_of(a, *skin_xy)
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    red = (R > 150) & (G < 130) & (B < 130) & ((R - G) > 50)
    total = 0
    for (x0, y0, x1, y1) in boxes:
        sub = red[y0:y1 + 1, x0:x1 + 1]
        n = int(sub.sum())
        total += n
        a[y0:y1 + 1, x0:x1 + 1][sub] = skin
    out = path.replace(".png", "-clean.png")
    Image.fromarray(a.astype(np.uint8)).save(out)
    print("%s: painted %d red px with skin %s -> %s" % (
        os.path.basename(path), total, skin, os.path.basename(out)))
    return out

# FRONT r2 (384x960): chest V+line (tight box on the sternum centre),
# belly mark (tight box below the navel). Skin sampled from the left
# breast (a light warm skin pixel, y~330, x~120).
paint_red(os.path.join(OUT, "front-r2.png"),
          [(150, 300, 230, 360), (180, 385, 205, 400)],
          skin_xy=(330, 120))

# BACK r1 (320x896): speckles on the buttocks/thighs. Skin sampled
# from the left buttock (y~470, x~100).
paint_red(os.path.join(OUT, "back-r1.png"),
          [(20, 440, 300, 520)],
          skin_xy=(470, 100))
print("PAINTOUT DONE")
