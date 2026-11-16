#!/usr/bin/env python3
"""Measure the teal sheet (Sheet 3 TEAL base) — figure boxes + garment bands + face boxes.

Teal sheet layout (1920x1280): HEAD & FACE top-left; FRONT bottom-left
(mid-thigh crop — no legs/boots); 3/4 center, SIDE center-right, BACK
right (all full-body, legs + warmers + boots); PIECES bottom strip.
Outfit: black cropped tee (white heart) + chain-belt skirt (black mini +
silver chains) + leg warmers + platform boots + black glasses + layered
silver chain necklaces. Hair is TEAL (blue-green) — NOT black, so the
black prepaint will not erase the hair's main color (only its darkest
shadows). The black GLASSES are the protection concern (thick black
frames on the face, inside the band's y-range) — measure face boxes.
"""
import numpy as np
from PIL import Image

SRC = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-teal-v1.webp"
im = Image.open(SRC).convert("RGB")
a = np.asarray(im).astype(int)
H, W = a.shape[:2]
print("sheet", W, "x", H)
PINK = np.array([255, 212, 231])
dist = np.abs(a - PINK).sum(axis=2)
figure = dist > 60

# Figure column runs in the turnaround row (y 250-950, x<1900).
row = figure[250:950, :1900]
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
    runs.append((start, 1899, int(colcount[start:].max())))
print("figure column runs (x0,x1,maxcount) y250-950:")
for r in runs:
    print("   ", r)

# Hair tops + figure bottoms per figure (use the four widest runs).
figs = sorted(runs, key=lambda r: r[1] - r[0], reverse=True)[:4]
figs = sorted(figs)
names = ["FRONT", "3-4", "SIDE", "BACK"]
for (x0, x1, _), name in zip(figs, names):
    sub = figure[200:1000, x0:x1 + 1]
    rows = np.where(sub.any(axis=1))[0]
    top = rows[0] + 200 if len(rows) else None
    bot = rows[-1] + 200 if len(rows) else None
    print("%s x%d-%d top y=%s bottom y=%s" % (name, x0, x1, top, bot))

# Boot soles: tan/black boot pixels. Boots are black platform boots with
# white leg warmers above. Find the black boot mass bottom per view.
R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
black = (R < 90) & (G < 90) & (B < 90)
for (x0, x1, _), name in zip(figs, names):
    # black pixels in the lower figure (y700-1000) — the boots
    sub = black[700:1000, x0:x1 + 1]
    rows = np.where(sub.any(axis=1))[0]
    print("%s black-boot rows y700-1000: %s-%s" % (name, rows[0] + 700 if len(rows) else None, rows[-1] + 700 if len(rows) else None))

# Garment bands per figure: black (tee/skirt), grey (chains), white (warmers).
def bands(name, x0, x1):
    sub = a[250:1000, x0:x1 + 1]
    R, G, B = sub[:, :, 0], sub[:, :, 1], sub[:, :, 2]
    blk = ((R < 90) & (G < 90) & (B < 90)).mean(axis=1)
    mx = np.maximum(np.maximum(R, G), B); mn = np.minimum(np.minimum(R, G), B)
    lum = (R.astype(int) + G + B) / 3
    grey = ((mx - mn < 28) & (lum > 90) & (lum < 210)).mean(axis=1)
    def ranges(frac, thresh=0.12):
        out, on = [], False
        for i, v in enumerate(frac):
            if v > thresh and not on:
                s = i; on = True
            elif v <= thresh and on:
                out.append((s + 250, i - 1 + 250)); on = False
        if on:
            out.append((s + 250, len(frac) - 1 + 250))
        return out
    print("%s BLACK runs:" % name, ranges(blk))
    print("%s GREY runs:" % name, ranges(grey))
for (x0, x1, _), name in zip(figs, names):
    bands(name, x0, x1)

# Teal hair darkness: how much of the hair is <90 (would be painted)?
# Sample the BACK hair (biggest teal mass) and the FRONT hair.
teal = (B > 90) & (G > 80) & (B > R + 20)  # teal/blue-green pixels
print("teal px total:", int(teal.sum()))
for (x0, x1, _), name in zip(figs, names):
    sub_t = teal[250:1000, x0:x1 + 1]
    sub_b = black[250:1000, x0:x1 + 1]
    print("%s teal px %d, black px %d (y250-1000)" % (name, int(sub_t.sum()), int(sub_b.sum())))

# FRONT bottom: the figure is cut at mid-thigh. Find the FRONT figure's
# bottom edge and the FRONT label top (non-pink rows y850-1000 in FRONT col).
fx0, fx1 = figs[0][0], figs[0][1]
col = figure[850:1000, fx0:fx1 + 1]
rows = np.where(col.any(axis=1))[0]
print("FRONT nonpink rows y850-1000: first", rows[0] + 850 if len(rows) else None,
      "last", rows[-1] + 850 if len(rows) else None)
# runs in that range
runs2 = []; on = False
for i, v in enumerate(col.any(axis=1)):
    if v and not on: s = i; on = True
    elif not v and on: runs2.append((s + 850, i - 1 + 850)); on = False
if on: runs2.append((s + 850, 999))
print("FRONT nonpink runs y850-1000:", runs2)
print("DONE")
