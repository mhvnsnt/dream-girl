#!/usr/bin/env python3
"""Fix v6: pants + boots cut from the BLACKZIP FRONT FIGURE (Panel-03 pants are
drawn narrower than the bare figure's thick thighs — fit gap). Mapped onto the
bare figure: bare_x = 291 + (bz_x-265)*1.12, bare_y = 205 + (bz_y-126)."""
import os, json, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image
from janae_common import key_bg, save, W, DG, CL
bz = np.asarray(Image.open(os.path.join(DG,'janae-sheet-blackzip-v1.jpg')).convert('RGB')).astype(int)
CREAM=(246,240,232)
res = json.load(open(os.path.join(W,'pieces','cut-report-v1.json')))
def do(arr, box, bg, name, outdir):
    img, mm = key_bg(arr, box, bg)
    res[name] = save(img, os.path.join(outdir, name), mm)
do(bz, (125,445,405,760), CREAM, 'janae-clothing-pants-figure-front-v1.png', CL)
do(bz, (195,740,385,829), CREAM, 'janae-clothing-boots-figure-front-v1.png', CL)
json.dump(res, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("total:", len(res))
