#!/usr/bin/env python3
"""Fix v8: boots-figure box was misaligned (195-385 caught left boot partial +
empty space; right boot cut). Correct box from the zoom: boots bz x185-345,
y745-829. Split at piece x82; each boot resized to 110 wide."""
import os, json, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image
from janae_common import key_bg, save, W, DG, CL
bz = np.asarray(Image.open(os.path.join(DG,'janae-sheet-blackzip-v1.jpg')).convert('RGB')).astype(int)
CREAM=(246,240,232)
res = json.load(open(os.path.join(W,'pieces','cut-report-v1.json')))
img, mm = key_bg(bz, (185,745,350,829), CREAM)
res['janae-clothing-boots-figure-front-v1.png'] = save(img, os.path.join(CL,'janae-clothing-boots-figure-front-v1.png'), mm)
a = np.asarray(img)[...,3]
ys,xs = np.where(a>0)
print("boots figure content x", xs.min(), xs.max(), "y", ys.min(), ys.max())
lb = img.crop((0,0,82,84)).resize((110,89), Image.LANCZOS)
rb = img.crop((82,0,165,84)).resize((110,89), Image.LANCZOS)
res['janae-clothing-boot-L-front-v1.png'] = save(lb, os.path.join(CL,'janae-clothing-boot-L-front-v1.png'), None)
res['janae-clothing-boot-R-front-v1.png'] = save(rb, os.path.join(CL,'janae-clothing-boot-R-front-v1.png'), None)
for n in ['janae-clothing-boot-L-front-v1.png','janae-clothing-boot-R-front-v1.png']:
    im = Image.open(os.path.join(CL,n)).convert('RGBA')
    aa = np.asarray(im)[...,3]
    yy,xx = np.where(aa>0)
    print(n, im.size, 'content x', xx.min(), xx.max(), 'y', yy.min(), yy.max())
json.dump(res, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("total:", len(res))
