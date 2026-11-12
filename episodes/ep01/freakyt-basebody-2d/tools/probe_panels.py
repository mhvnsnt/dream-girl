#!/usr/bin/env python3
"""Probe freakyt sheet v1 panel geometry: find frame-border lines."""
from PIL import Image
import sys

p = sys.argv[1]
im = Image.open(p).convert("RGB")
W, H = im.size
print("size", W, H)

def is_border(px):
    r, g, b = px
    # dusty rose border: r high, g ~110-150, b ~130-165, r-g > 60
    return r > 180 and 100 < g < 160 and 120 < b < 175 and (r - g) > 60

# vertical borders: scan row y=H//2, count border runs
y = H // 2
runs = []
in_run = False
for x in range(W):
    b = is_border(im.getpixel((x, y)))
    if b and not in_run:
        start = x; in_run = True
    elif not b and in_run:
        runs.append((start, x - 1)); in_run = False
print("vertical border runs at y=%d:" % y, runs)

# horizontal borders: scan column x=W//2
x = W // 2
runs = []
in_run = False
for yy in range(H):
    b = is_border(im.getpixel((x, yy)))
    if b and not in_run:
        start = yy; in_run = True
    elif not b and in_run:
        runs.append((start, yy - 1)); in_run = False
print("horizontal border runs at x=%d:" % x, runs)

# sample bg color (corner of panel 1 interior)
print("bg sample (60,160):", im.getpixel((60, 160)))
print("bg sample (250,1100):", im.getpixel((250, 1100)))
print("hair sample front panel (240,250):", im.getpixel((240, 250)))
print("skin sample (240,330):", im.getpixel((240, 330)))
print("polo sample (240,560):", im.getpixel((240, 560)))
print("jeans sample (240,900):", im.getpixel((240, 900)))
