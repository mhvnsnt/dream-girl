#!/usr/bin/env python3
"""Attempt H: walkaway c3-f48 curly hair transplant onto the r2 back bare body.
Hair = largest dark mass in c3-f48 top region (longest dark run per row, y0-360).
Shifted left to centre on the r2 back body (centre x~637).
Straight-hair strands outside the body column painted with the back's own bg grey.
"""
import numpy as np
from PIL import Image

BG = (242, 237, 234)  # back image's own background, sampled from corners

c3 = Image.open("sources/r2-c3-f48.png").convert("RGB")
back = Image.open("r2/valerie-base-back.png").convert("RGB")
ca = np.asarray(c3).astype(int)
ba = np.asarray(back).astype(int)
lum = ca.mean(axis=2)
dark = lum < 90

H, W = 1280, 1280
# --- extract hair: longest dark run per row, y 20..360 ---
hair = np.zeros((H, W), dtype=bool)
for y in range(20, 361):
    row = dark[y, :]
    xs = np.where(row)[0]
    if len(xs) == 0:
        continue
    runs = []
    start = xs[0]; prev = xs[0]
    for x in xs[1:]:
        if x - prev > 8:
            runs.append((start, prev)); start = x
        prev = x
    runs.append((start, prev))
    runs.sort(key=lambda r: r[1]-r[0], reverse=True)
    x0, x1 = runs[0]
    if x1 - x0 >= 60:  # a real mass, not a stray line
        hair[y, x0:x1+1] = True
print("hair px:", hair.sum())
# fill small vertical gaps in the hair mask (rows where no run found)
for y in range(21, 360):
    if not hair[y].any() and hair[y-1].any() and hair[y+1].any():
        hair[y] = hair[y-1] | hair[y+1]
# shift hair left 80px to centre on back body (centre ~637 vs hair centre ~720)
shift = -80
hair_shifted = np.zeros_like(hair)
if shift < 0:
    hair_shifted[:, :shift] = hair[:, -shift:]
else:
    hair_shifted[:, shift:] = hair[:, :-shift]
hair = hair_shifted
ys, xs = np.where(hair)
print("hair bbox after shift: x", xs.min(), "-", xs.max(), " y", ys.min(), "-", ys.max())

# --- build the new back ---
out = ba.copy()
# 1) paste c3-f48 hair pixels where mask is set (same coords, shifted)
out[hair] = ca[hair]
# 2) remove r2 straight-hair strands OUTSIDE the body column (x<450 or x>830), y 360..900:
#    paint with the back's own background grey. Only where the pixel is dark hair.
bdark = (ba[:,:,0] < 110) & (ba[:,:,1] < 110) & (ba[:,:,2] < 110)
clean = np.zeros((H, W), dtype=bool)
clean[360:900, :450] = bdark[360:900, :450]
clean[360:900, 831:] = bdark[360:900, 831:]
# but do not erase where the new curly hair sits
clean = clean & (~hair)
print("strands painted bg:", clean.sum())
out[clean] = BG
# 3) also remove straight-hair strands INSIDE body column above y360 that are NOT covered
#    by curly hair and NOT skin: the straight hair parts over the upper back centre.
#    Those are dark pixels in x450-830, y200-360, not covered by hair mask.
inner = np.zeros((H, W), dtype=bool)
inner[200:361, 450:831] = bdark[200:361, 450:831]
inner = inner & (~hair)
print("inner straight strands (left, will show as dark over upper back):", inner.sum())
# NOTE: inner strands are left alone for now — they sit where curly hair should cover;
# if the gate shows them peeking out, they get skin-painted in the next pass.

Image.fromarray(out.astype(np.uint8)).save("r2/back-v3-attemptH.png")
print("saved r2/back-v3-attemptH.png")
