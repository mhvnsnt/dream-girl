#!/usr/bin/env python3
"""Measure the hallway sheet (Sheet 1 MAIN base) — figure boxes + garment bands.

Hallway sheet layout (1920x1280): four full-body figures on the left
(FRONT/3-4/SIDE/BACK), HEAD & FACE panel top-right, PIECES panel
middle-right, OUTFIT bar at the bottom. All four figures are
full-body with legs + tan furry boots. The outfit: black zip-up
jacket (open) + black "I LOVE NY" tee (red heart) + black buckled
strapped mini skirt + silver chain belt.

Prints: figure column runs, hair tops, boot bottoms, and the
garment-band row fractions (black jacket/tee/skirt, silver chain,
red heart) so the prep boxes + bands can be set from measurement,
not guessing.
"""
import numpy as np
from PIL import Image

SRC = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-hallway-v1.webp"
im = Image.open(SRC).convert("RGB")
a = np.asarray(im).astype(int)
H, W = a.shape[:2]
print("sheet", W, "x", H)
PINK = np.array([255, 212, 231])
dist = np.abs(a - PINK).sum(axis=2)
figure = dist > 60  # non-pink pixel

# Figure column runs in the figure row (y 300-1100, figures only x<1360)
row = figure[300:1100, :1360]
colcount = row.sum(axis=0)
runs = []
inrun = False
for x, c in enumerate(colcount):
    if c > 30 and not inrun:
        start = x; inrun = True
    elif c <= 30 and inrun:
        runs.append((start, x - 1, int(colcount[start:x].max())))
        inrun = False
if inrun:
    runs.append((start, 1359, int(colcount[start:].max())))
print("figure column runs (x0,x1,maxcount) y300-1100 x<1360:")
for r in runs:
    print("   ", r)

# Hair tops + boot bottoms per figure x-range (from the runs above).
# Use the four widest runs as the figure columns.
figs = sorted(runs, key=lambda r: r[1] - r[0], reverse=True)[:4]
figs = sorted(figs)
names = ["FRONT", "3-4", "SIDE", "BACK"]
for (x0, x1, _), name in zip(figs, names):
    sub = figure[200:1200, x0:x1 + 1]
    rows = np.where(sub.any(axis=1))[0]
    top = rows[0] + 200 if len(rows) else None
    bot = rows[-1] + 200 if len(rows) else None
    print("%s x%d-%d hair top y=%s figure bottom y=%s" % (name, x0, x1, top, bot))

# Garment bands: solid-color row fractions per figure x-range.
# Black = jacket/tee/skirt (R,G,B all < 90). Grey/silver = chain belt
# (max-min < 28, lum 90-210). Red = the tee's heart (R>120, G<140,
# B<140, R-G>50).
def bands(name, x0, x1):
    sub = a[300:1150, x0:x1 + 1]
    R, G, B = sub[:, :, 0], sub[:, :, 1], sub[:, :, 2]
    black = ((R < 90) & (G < 90) & (B < 90)).mean(axis=1)
    mx = np.maximum(np.maximum(R, G), B); mn = np.minimum(np.minimum(R, G), B)
    lum = (R.astype(int) + G + B) / 3
    grey = ((mx - mn < 28) & (lum > 90) & (lum < 210)).mean(axis=1)
    red = ((R > 120) & (G < 140) & (B < 140) & ((R - G) > 50)).mean(axis=1)
    def ranges(frac, thresh=0.12):
        out, on = [], False
        for i, v in enumerate(frac):
            if v > thresh and not on:
                s = i; on = True
            elif v <= thresh and on:
                out.append((s + 300, i - 1 + 300)); on = False
        if on:
            out.append((s + 300, len(frac) - 1 + 300))
        return out
    print("%s BLACK runs:" % name, ranges(black))
    print("%s GREY runs:" % name, ranges(grey))
    print("%s RED runs:" % name, ranges(red, 0.02))

for (x0, x1, _), name in zip(figs, names):
    bands(name, x0, x1)
print("DONE")
