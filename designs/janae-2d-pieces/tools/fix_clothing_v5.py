#!/usr/bin/env python3
"""Fix v5: Panel-03 clothing re-cut with measured boxes (label rows were inside
the old boxes); plus sleeved upper arms + tattooed forearm cut from the
blackzip FRONT figure (clothed arms were bare in v3)."""
import os, json, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image
from janae_common import key_bg, save, W, DG, CL, OUT
bz = np.asarray(Image.open(os.path.join(DG,'janae-sheet-blackzip-v1.jpg')).convert('RGB')).astype(int)
CREAM=(246,240,232)
res = json.load(open(os.path.join(W,'pieces','cut-report-v1.json')))
def do(arr, box, bg, name, outdir):
    img, mm = key_bg(arr, box, bg)
    res[name] = save(img, os.path.join(outdir, name), mm)
# measured Panel 03 boxes: top images y957-1145, bottom y1176-1364; labels 1154-1167 / 1373-1386
do(bz, (1373,957,1622,1145), CREAM, 'janae-clothing-ziptop-front-v1.png', CL)
do(bz, (1768,957,1846,1145), CREAM, 'janae-clothing-tattoo-sleeve-clothed-v1.png', CL)
do(bz, (1386,1176,1610,1364), CREAM, 'janae-clothing-pants-front-v1.png', CL)
do(bz, (1709,1176,1906,1364), CREAM, 'janae-clothing-boots-pair-v1.png', CL)
# sleeved upper arms + tattooed forearm from bz FRONT figure (x101-428, y126-829)
do(bz, (110,270,175,430), CREAM, 'janae-clothing-sleeve-upper-arm-L-front-v1.png', CL)
do(bz, (350,270,415,430), CREAM, 'janae-clothing-sleeve-upper-arm-R-front-v1.png', CL)
do(bz, (350,415,410,515), CREAM, 'janae-clothing-tattoo-forearm-R-front-v1.png', CL)
json.dump(res, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("total:", len(res))
