#!/usr/bin/env python3
"""Fix v3: (1) re-cut Panel 02 wigs with text-free boxes; (2) cut clothed head_base
from blackzip front figure; (3) rebuild assemblies without the curtain wig / ears."""
import os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import sys
sys.path.insert(0, os.path.dirname(__file__))
from cut_janae import key_bg, key_skin, key_dark, despeckle, save, W, DG, OUT, CL, HAIR

full = np.asarray(Image.open(os.path.join(DG,'janae-basebody-full-sheet-v1.jpg')).convert('RGB')).astype(int)
bz = np.asarray(Image.open(os.path.join(DG,'janae-sheet-blackzip-v1.jpg')).convert('RGB')).astype(int)
PINK=(240,199,203); CREAM=(246,240,232)
results = json.load(open(os.path.join(W,'pieces','cut-report-v1.json')))

def do(kind, arr, box, ref, name, outdir):
    if kind=='bg': img, mm = key_bg(arr, box, ref)
    elif kind=='dark': img, mm = key_dark(arr, box)
    results[name] = save(img, os.path.join(outdir, name), mm)

# --- measure blackzip Panel 02 hair image y-bands: dark-pixel rows in x707-968 and x1054-1243 ---
for (x0,x1,label) in [(707,968,'bz hair front'),(1054,1243,'bz hair back')]:
    sub = bz[880:1420, x0:x1]
    dark = sub.sum(axis=2) < 210
    rows = np.where(dark.mean(axis=1) > 0.05)[0]
    print(label, "dark rows y:", 880+rows[0], 880+rows[-1])
# --- measure full-sheet Panel 02 y-bands ---
for (x0,x1,label) in [(735,847,'full hair front'),(1118,1228,'full hair back')]:
    sub = full[1040:1360, x0:x1]
    dark = sub.sum(axis=2) < 210
    rows = np.where(dark.mean(axis=1) > 0.05)[0]
    print(label, "dark rows y:", 1040+rows[0], 1040+rows[-1])

print("-- re-cut straight wigs, text-free boxes (y1085-1330) --")
do('dark', full, (735,1085,847,1330), None, 'janae-wig-black-straight-front-v1.png', HAIR)
do('dark', full, (1118,1085,1228,1330), None, 'janae-wig-black-straight-back-v1.png', HAIR)
do('dark', full, (882,1085,971,1330), None, 'janae-wig-black-straight-tq-v1.png', HAIR)
do('dark', full, (1002,1085,1086,1330), None, 'janae-wig-black-straight-side-v1.png', HAIR)

print("-- re-cut wavy wigs, text-free boxes --")
do('dark', bz, (707,950,968,1330), None, 'janae-wig-black-wavy-front-v1.png', HAIR)
do('dark', bz, (1054,950,1243,1330), None, 'janae-wig-black-wavy-back-v1.png', HAIR)

print("-- clothed head_base from blackzip front figure --")
cheek = bz[230:242, 240:252].reshape(-1,3)
bskin = tuple(int(np.median(cheek[:,i])) for i in range(3))
print("blackzip cheek skin:", bskin)
hx0,hy0,hx1,hy1 = 140,170,400,310
head = Image.fromarray(bz[hy0:hy1, hx0:hx1].astype(np.uint8), 'RGB')
dr = ImageDraw.Draw(head)
# face centre rel x~125 (265-140); eyes y~55 (225-170), brows y~40, nose y~70, mouth y~95
for (cx,cy,rx,ry) in [(95,40,28,7),(155,40,28,7),
                      (95,55,26,10),(155,55,26,10),
                      (125,72,12,16),
                      (125,98,22,9),
                      (60,85,10,18),(190,85,10,18)]:
    dr.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=bskin)
head = head.filter(ImageFilter.GaussianBlur(1.2))
ha = np.asarray(head).astype(int)
d = np.abs(ha - np.array(CREAM)).sum(axis=2)
m = despeckle(d > 45)
rgba = np.zeros((hy1-hy0, hx1-hx0, 4), dtype=np.uint8)
rgba[...,:3] = np.asarray(head)
rgba[...,3] = np.where(m,255,0).astype(np.uint8)
hi = Image.fromarray(rgba,'RGBA')
results['janae-piece-head-base-front-clothed-v1.png'] = save(hi, os.path.join(OUT,'janae-piece-head-base-front-clothed-v1.png'), m)

json.dump(results, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("total:", len(results))
