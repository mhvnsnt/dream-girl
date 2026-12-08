#!/usr/bin/env python3
"""Paint the MAIN slimmer BACK r6's hair teal (for the TEAL slimmer BACK).

Same method as paint_teal_hair_front.py (proven): the r5 recolor test
proved the model will NOT recolor dark hair to teal on its own, so the
hair is prepainted teal HERE and the stage-2 keeps it. Dark pixels
(R,G,B all < 90) in the hair region (y<400 of the 832-tall image — the
long hair ends around mid-back) are painted teal (75,133,145 — the TEAL
sheet's hair, sampled from the TEAL front prep), preserving luminance
so the shading stays. No face to protect (back view). The blonde
streaks are light, not dark, so they are NOT painted (they stay blonde
— a minor defect vs a black head). Saves DIRECTLY to the target path
(the disk wall that blocked the front script has cleared).

Source: barebody-main/back-r6.png (320x832) — the ONLY clean MAIN
slimmer view (front-r4 pale wash, 3-4-r7 cropped+speckled, side-r5
garbled swirls; all carry slop, so they are NOT reused).
Output: barebody-teal/back-recolor-src.png
"""
import numpy as np
from PIL import Image

SRC = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-main/back-r6.png"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-teal/back-recolor-src.png"
TEAL = np.array([75.0, 133.0, 145.0])
TEAL_LUM = 0.299 * 75 + 0.587 * 133 + 0.114 * 145

im = Image.open(SRC).convert("RGB")
a = np.array(im).astype(float)
R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
dark = (R < 90) & (G < 90) & (B < 90)
region = np.zeros_like(dark)
region[:400, :] = True
mask = dark & region
print("hair px painted:", int(mask.sum()))
lum = 0.299 * R + 0.587 * G + 0.114 * B
# LIFT the dark end: pure luminance preservation leaves near-black hair
# near-black (scale 0.3 -> (22,40,44), reads as black — the first run
# proved it). The floor 0.55 + slope keeps shading variation while
# landing every hair pixel in visible teal.
scale = np.clip(0.55 + 0.75 * (lum / TEAL_LUM), 0.55, 1.6)
for c in range(3):
    a[:, :, c][mask] = np.clip(TEAL[c] * scale[mask], 0, 255)
Image.fromarray(a.astype(np.uint8)).save(OUT)
print("SAVED to", OUT)
