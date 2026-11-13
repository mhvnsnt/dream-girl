#!/usr/bin/env python3
"""Check alignment: does the r2 back body align with walkaway c3-f48's figure?"""
import numpy as np
from PIL import Image

def skin_mask(im):
    a = np.asarray(im.convert("RGB")).astype(int)
    return (a[:,:,0] > 110) & (a[:,:,0] < 235) & (a[:,:,0] - a[:,:,2] > 40) & (a[:,:,1] > 60)

back = Image.open("r2/valerie-base-back.png")
c3 = Image.open("sources/r2-c3-f48.png")
for name, im in [("r2-back", back), ("c3-f48", c3)]:
    s = skin_mask(im)
    ys, xs = np.where(s)
    print(f"{name}: skin px {s.sum()}, bbox x {xs.min()}-{xs.max()} y {ys.min()}-{ys.max()}")
    # skin centroid per row band
    for y0, y1, lab in [(200,400,"upper"), (400,650,"butt"), (650,900,"thighs"), (900,1150,"shins")]:
        band = s[y0:y1, :]
        ys2, xs2 = np.where(band)
        if len(xs2):
            print(f"   {lab} y{y0}-{y1}: skin x {xs2.min()}-{xs2.max()} centre {xs2.mean():.0f}")
# hair top extent in c3-f48: dark mass above y250
a = np.asarray(c3.convert("RGB")).astype(int)
lum = a.mean(axis=2)
dark = lum < 90
for y in [40, 80, 120, 160, 200, 240, 280, 320, 360]:
    row = dark[y, :]
    xs = np.where(row)[0]
    # largest contiguous dark run (the hair mass, not hallway lines)
    if len(xs):
        # find runs
        runs = []
        start = xs[0]; prev = xs[0]
        for x in xs[1:]:
            if x - prev > 8:
                runs.append((start, prev))
                start = x
            prev = x
        runs.append((start, prev))
        runs.sort(key=lambda r: r[1]-r[0], reverse=True)
        print(f"c3-f48 y{y}: longest dark run {runs[0]} (w {runs[0][1]-runs[0][0]+1}), all runs {len(runs)}")
