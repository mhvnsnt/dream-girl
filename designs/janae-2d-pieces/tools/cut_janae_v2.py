#!/usr/bin/env python3
"""JANAE cutter v2 — re-cuts FRONT body pieces with grid-measured boxes.
Fixes v1 errors: (1) cheek skin sample landed on pink bg -> paint-out was pink;
(2) hand/forearm/thigh/shin boxes ~100px too low (hands opaque 1%)."""
import os, json, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from cut_janae import key_bg, key_skin, key_dark, despeckle, save, W, DG, OUT

full = np.asarray(Image.open(os.path.join(DG,'janae-basebody-full-sheet-v1.jpg')).convert('RGB')).astype(int)
PINK = (240,199,203)
# cheek sample: left cheek of front figure (x250-262, y278-290), verified on grid
cheek = full[278:290, 250:262].reshape(-1,3)
fskin = tuple(int(np.median(cheek[:,i])) for i in range(3))
print("figure cheek skin (corrected):", fskin)
rcheek = full[278:290, 318:330].reshape(-1,3)
print("right cheek:", tuple(int(np.median(rcheek[:,i])) for i in range(3)))

results = json.load(open(os.path.join(W,'pieces','cut-report-v1.json')))

# HEAD BASE, corrected box (190,205,385,345); face centre rel x~100, eyes y~65
hx0,hy0,hx1,hy1 = 190,205,385,345
head = Image.fromarray(full[hy0:hy1, hx0:hx1].astype(np.uint8), 'RGB')
dr = ImageDraw.Draw(head)
for (cx,cy,rx,ry) in [(60,45,28,7),(140,45,28,7),
                      (60,65,26,10),(140,65,26,10),
                      (100,78,12,16),
                      (100,105,22,9),
                      (25,90,10,18),(165,92,10,18)]:
    dr.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=fskin)
head = head.filter(ImageFilter.GaussianBlur(1.2))
ha = np.asarray(head).astype(int)
d = np.abs(ha - np.array(PINK)).sum(axis=2)
m = despeckle(d > 45)
rgba = np.zeros((hy1-hy0, hx1-hx0, 4), dtype=np.uint8)
rgba[...,:3] = np.asarray(head)
rgba[...,3] = np.where(m,255,0).astype(np.uint8)
hi = Image.fromarray(rgba,'RGBA')
results['janae-piece-head-base-front-v1.png'] = save(hi, os.path.join(OUT,'janae-piece-head-base-front-v1.png'), m)
head.save(os.path.join(OUT,'_debug-head-base-painted-front.png'))

def do(kind, arr, box, ref, name):
    if kind=='bg': img, mm = key_bg(arr, box, ref)
    elif kind=='skin': img, mm = key_skin(arr, box, ref)
    elif kind=='dark': img, mm = key_dark(arr, box)
    results[name] = save(img, os.path.join(OUT, name), mm)

print("-- body (grid-measured boxes) --")
do('bg', full, (160,335,425,525), PINK, 'janae-piece-torso-front-v1.png')
do('bg', full, (165,505,420,610), PINK, 'janae-piece-pelvis-front-v1.png')
do('bg', full, (108,345,178,480), PINK, 'janae-piece-upper-arm-L-front-v1.png')
do('bg', full, (108,470,178,560), PINK, 'janae-piece-forearm-L-front-v1.png')
do('bg', full, (105,540,178,605), PINK, 'janae-piece-hand-L-front-v1.png')
do('bg', full, (395,345,472,480), PINK, 'janae-piece-upper-arm-R-front-v1.png')
do('bg', full, (395,470,472,560), PINK, 'janae-piece-forearm-R-front-v1.png')
do('bg', full, (392,540,474,605), PINK, 'janae-piece-hand-R-front-v1.png')
do('bg', full, (160,590,292,720), PINK, 'janae-piece-thigh-L-front-v1.png')
do('bg', full, (292,590,425,720), PINK, 'janae-piece-thigh-R-front-v1.png')
do('bg', full, (175,700,285,860), PINK, 'janae-piece-shin-L-front-v1.png')
do('bg', full, (300,700,410,860), PINK, 'janae-piece-shin-R-front-v1.png')
do('bg', full, (185,845,280,905), PINK, 'janae-piece-foot-L-front-v1.png')
do('bg', full, (310,845,405,905), PINK, 'janae-piece-foot-R-front-v1.png')

json.dump(results, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("total pieces in report:", len(results))
