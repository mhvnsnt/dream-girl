#!/usr/bin/env python3
"""Paint the MAIN slimmer FRONT r4's hair teal (for the TEAL slimmer).

The r5 recolor test proved the model will NOT recolor dark hair to teal
at d0.50 (the hair stayed black) — so the hair is prepainted teal HERE,
and the stage-2 keeps it. Method: dark pixels (R,G,B all < 90) in the
top 40% (y<380) are painted teal (75,133,145 — the TEAL sheet's hair,
sampled from the TEAL front prep), preserving luminance so the shading
stays. The FACE box (x110-250, y50-190) is excluded so the eyes/brows/
nose/mouth are never touched. The blonde streaks are light, not dark,
so they are NOT painted (they stay blonde — the TEAL look's hair is
teal, but a blonde streak is a minor defect vs a black head).
"""
import numpy as np
from PIL import Image

SRC = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-main/front-r4.png"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-teal/front-r6.png"
TEAL = np.array([75.0, 133.0, 145.0])
TEAL_LUM = 0.299*75 + 0.587*133 + 0.114*145

im = Image.open(SRC).convert("RGB")
a = np.array(im).astype(float)
R, G, B = a[:,:,0], a[:,:,1], a[:,:,2]
dark = (R<90)&(G<90)&(B<90)
region = np.zeros_like(dark)
region[:380,:] = True
face = np.zeros_like(dark)
face[80:170, 130:220] = True
mask = dark & region & (~face)
print("hair px painted:", int(mask.sum()))
lum = 0.299*R + 0.587*G + 0.114*B
scale = np.clip(lum / TEAL_LUM, 0.3, 1.6)
for c in range(3):
    a[:,:,c][mask] = np.clip(TEAL[c] * scale[mask], 0, 255)
Image.fromarray(a.astype(np.uint8)).save("/tmp/front-r6-teal.png")
print("SAVED to /tmp/front-r6-teal.png")
