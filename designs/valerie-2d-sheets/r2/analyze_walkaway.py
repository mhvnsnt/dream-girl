#!/usr/bin/env python3
"""Analyze walkaway f001: can hair be separated from the black top by brightness/texture?"""
import numpy as np
from PIL import Image

f = Image.open("/tmp/walkaway-frames/f001.png").convert("RGB")
a = np.asarray(f).astype(int)
print("f001 size:", f.size)
lum = a.mean(axis=2)
# sample regions: hair-only (top centre, above shoulders), hair-over-top (centre y300), black top (centre y350), background (corner)
regions = {
  "hair top y80 x550-750": (80, 550, 750),
  "hair mid y200 x500-800": (200, 500, 800),
  "hair-over-top y320 x550-750": (320, 550, 750),
  "black top y380 x600-700": (380, 600, 700),
  "skirt y550 x600-700": (550, 600, 700),
  "bg hallway y100 x100-200": (100, 100, 200),
  "bg hallway y600 x100-200": (600, 100, 200),
}
for name, (y, x0, x1) in regions.items():
    patch = lum[y-10:y+10, x0:x1]
    print(f"  {name}: lum mean {patch.mean():.0f} min {patch.min():.0f} max {patch.max():.0f} std {patch.std():.0f}")
# where is the figure? find dark-mass bounding box in top half
dark = lum < 90
ys, xs = np.where(dark[:700, :])
print("dark-mass top-half bbox: x", xs.min(), "-", xs.max(), " y", ys.min(), "-", ys.max())
# hair silhouette: for each row y in 0..500, leftmost/rightmost dark pixel
print("dark span per row (top region):")
for y in [40, 80, 120, 160, 200, 250, 300, 350, 400, 450, 500]:
    row = dark[y, :]
    xs = np.where(row)[0]
    if len(xs):
        print(f"  y{y}: x {xs.min()}-{xs.max()} (w {xs.max()-xs.min()+1})")
