#!/usr/bin/env python3
"""Measure the 4 turnaround view boxes on the white-top v2 sheet (1920x1280).
Figure pixels = distance from sheet pink (255,214,232) > 45.
Regions: FRONT x0-480 full height; 3/4 x480-960 y150-730 (above HEAD AND FACE
panel); SIDE x960-1440 y150-730 (above PIECES panel); BACK x1440-1920 full height.
Prints the bbox per view + whether the view is cropped by a lower panel."""
import numpy as np
from PIL import Image

BASE = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-pinkhair-whitetop-v2.webp"
BG = (255, 214, 232)
img = Image.open(BASE).convert("RGB")
W, H = img.size
print("sheet size:", W, "x", H)
a = np.asarray(img).astype(int)
dist = (abs(a[:, :, 0] - BG[0]) + abs(a[:, :, 1] - BG[1]) + abs(a[:, :, 2] - BG[2]))
mask = dist > 45

regions = {
    "front": (0, 150, 480, 1200),
    "3-4": (480, 150, 960, 730),
    "side": (960, 150, 1440, 730),
    "back": (1440, 150, 1920, 1200),
}
for name, (x0, y0, x1, y1) in regions.items():
    sub = mask[y0:y1, x0:x1]
    ys, xs = sub.any(axis=1), sub.any(axis=0)
    if not ys.any():
        print(name, "NO FIGURE PIXELS in region")
        continue
    ry0, ry1 = ys.argmax(), len(ys) - ys[::-1].argmax()
    rx0, rx1 = xs.argmax(), len(xs) - xs[::-1].argmax()
    print("%s: box (%d,%d,%d,%d) w=%d h=%d aspect=%.3f" % (
        name, x0 + rx0, y0 + ry0, x0 + rx1, y0 + ry1,
        rx1 - rx0, ry1 - ry0, (rx1 - rx0) / max(1, ry1 - ry0)))

# Also: where does the 3/4 and SIDE figure end vertically (the crop line)?
# Scan the 3/4 region for the lowest figure row.
for name, (x0, y0, x1, y1) in [("3-4", regions["3-4"]), ("side", regions["side"])]:
    sub = mask[y0:y1, x0:x1]
    rows = np.where(sub.any(axis=1))[0]
    print("%s: lowest figure row in region = y%d (panel starts ~y730)" % (name, y0 + rows[-1]))
# And the FRONT/BACK lowest figure row (boots).
for name, (x0, y0, x1, y1) in [("front", regions["front"]), ("back", regions["back"])]:
    sub = mask[y0:y1, x0:x1]
    rows = np.where(sub.any(axis=1))[0]
    print("%s: lowest figure row = y%d, highest = y%d" % (name, y0 + rows[-1], y0 + rows[0]))
