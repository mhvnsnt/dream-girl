#!/usr/bin/env python3
"""Test figure/background separation for front + back, visualise the masks."""
import numpy as np
from PIL import Image, ImageFilter

def figmask_front(a):
    # bg = neutral medium grey ~198: all channels 185..212, low spread
    mx = a.max(axis=2); mn = a.min(axis=2)
    bg = (a[:,:,0] > 180) & (a[:,:,0] < 215) & (a[:,:,1] > 180) & (a[:,:,1] < 215) & (a[:,:,2] > 180) & (a[:,:,2] < 215) & ((mx - mn) < 14)
    return ~bg

def figmask_back(a):
    mx = a.max(axis=2); mn = a.min(axis=2)
    bg = (a[:,:,0] > 225) & (a[:,:,1] > 218) & (a[:,:,2] > 212) & ((a[:,:,0]-a[:,:,2]) < 22)
    return ~bg

for name, path, fn in [("front", "r2/valerie-base-front.png", figmask_front),
                       ("back", "r2/valerie-base-back.png", figmask_back)]:
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(int)
    m = fn(a)
    print(name, "figure frac:", round(m.mean(), 3))
    # clean: close small holes via MaxFilter then MinFilter on the mask
    mi = Image.fromarray((m * 255).astype(np.uint8))
    mi = mi.filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.MinFilter(5))
    m2 = np.asarray(mi) > 127
    print("  after close: figure frac:", round(m2.mean(), 3))
    # visualise: figure in colour on white, background white; save
    vis = np.ones((a.shape[0], a.shape[1], 3), dtype=np.uint8) * 255
    vis[m2] = a[m2]
    Image.fromarray(vis).save(f"r2/test-mask-{name}.png")
    print("  saved r2/test-mask-" + name + ".png")
