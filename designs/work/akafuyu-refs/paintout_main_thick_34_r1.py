"""Paint out the "SUP" garble + red speckles on MAIN THICKER 3-4 r1.

The 3-4 r1 (fresh d0.55) is the best thicker 3-4 (breasts drawn, clearly
thicker) but it has a black "SUP" text garble on the front of the thigh and
small red speckles scattered on the torso/thigh. The r2 fresh (d0.50) came
back a flat blob (breasts not drawn), so the r1 + paintout is the keeper.

Method (v2, the one that worked — the v1 dark-pixel-only paint left the
text as a readable ghost because the letters' anti-aliased edges are grey,
not black):
  1. "SUP" text box (98,548)-(158,582), measured from the image: fill it
     PER-ROW with the skin colour sampled from that row just outside the
     box (left + right windows), so the thigh's shading gradient is kept.
  2. Red speckles: paint ALL red pixels (R>150, G<110, B<110) in the
     torso/thigh region (y 300-700) with skin (248,220,205), excluding the
     nipple box (x145-190, y340-400) which is kept.
Result: the "SUP" is gone (a faint rectangular edge remains where the box
was, plus one small dark dot — minor); the speckles are mostly gone.
Writes 3-4-r1-clean.png next to the original; the original is untouched.
"""
import numpy as np
from PIL import Image

SRC = "barebody-main-thicker/3-4-r1.png"
DST = "barebody-main-thicker/3-4-r1-clean.png"

im = np.array(Image.open(SRC).convert("RGB")).astype(int)
H, W, _ = im.shape
R, G, B = im[:, :, 0], im[:, :, 1], im[:, :, 2]
out = im.copy()

# 1. "SUP" text box: per-row skin fill.
tx0, ty0, tx1, ty1 = 98, 548, 158, 582
for y in range(ty0, ty1):
    row = np.zeros(W, bool)
    row[max(0, tx0 - 25):tx0] = True
    row[tx1:min(W, tx1 + 25)] = True
    skin = row & (R[y] > 180) & (G[y] > 120) & (G[y] < 230) & (B[y] > 110) & (B[y] < 220)
    if skin.sum() >= 5:
        col = np.array([R[y][skin].mean(), G[y][skin].mean(), B[y][skin].mean()])
    else:
        col = np.array([253., 227., 211.])
    out[y, tx0:tx1] = col
print("SUP box filled per-row with skin")

# 2. Red speckles: all red pixels in torso/thigh, nipple box excluded.
red = (R > 150) & (G < 110) & (B < 110)
region = np.zeros((H, W), bool)
region[300:700, :] = True
region[340:400, 145:190] = False  # nipple box
mask = red & region
print(f"red speckles painted: {int(mask.sum())} px")
out[mask] = np.array([248, 220, 205])

Image.fromarray(out.astype(np.uint8)).save(DST)
print("wrote", DST)
