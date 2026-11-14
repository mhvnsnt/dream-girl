#!/usr/bin/env python3
"""Measure hair masses in the three proven views, to plan the back-v2 build."""
import numpy as np
from PIL import Image

def hair_mask(im):
    """Hair = dark pixels (all channels < 110). Returns bool array."""
    a = np.asarray(im.convert("RGB")).astype(int)
    return (a[:,:,0] < 110) & (a[:,:,1] < 110) & (a[:,:,2] < 110)

def skin_mask(im):
    """Skin = warm brown: R clearly > B, R in 110..230."""
    a = np.asarray(im.convert("RGB")).astype(int)
    return (a[:,:,0] > 110) & (a[:,:,0] < 235) & (a[:,:,0] - a[:,:,2] > 40) & (a[:,:,1] > 60)

def report(name, path):
    im = Image.open(path)
    print(f"== {name}: {im.size} mode={im.mode}")
    h = hair_mask(im)
    s = skin_mask(im)
    print(f"   hair px: {h.sum()}  skin px: {s.sum()}")
    ys, xs = np.where(h)
    if len(xs):
        print(f"   hair bbox: x {xs.min()}-{xs.max()} (w {xs.max()-xs.min()+1})  y {ys.min()}-{ys.max()} (h {ys.max()-ys.min()+1})")
        # hair width per row band (top third / middle / bottom)
        H = im.height
        for lo, hi, lab in [(0, H//3, "top3rd"), (H//3, 2*H//3, "mid3rd"), (2*H//3, H, "bot3rd")]:
            band = h[lo:hi, :]
            cols = np.where(band.any(axis=0))[0]
            rows = np.where(band.any(axis=1))[0]
            if len(cols):
                print(f"     {lab}: x {cols.min()}-{cols.max()} (w {cols.max()-cols.min()+1}), y {lo+rows.min()}-{lo+rows.max()}")
    ys, xs = np.where(s)
    if len(xs):
        print(f"   skin bbox: x {xs.min()}-{xs.max()}  y {ys.min()}-{ys.max()}")
    # column profile of hair at key rows: how wide is hair at y=100,200,300,400,600,800?
    print("   hair width at rows:", end=" ")
    for y in [60, 120, 200, 300, 400, 500, 600, 800, 1000]:
        if y < im.height:
            row = h[y, :]
            xs = np.where(row)[0]
            w = (xs.max()-xs.min()+1) if len(xs) else 0
            print(f"y{y}:{w}", end=" ")
    print()

report("FRONT", "r2/valerie-base-front.png")
report("3/4", "r2/valerie-base-threequarter.png")
report("BACK", "r2/valerie-base-back.png")
