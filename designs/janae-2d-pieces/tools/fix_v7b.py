#!/usr/bin/env python3
"""Fix v7b: restore v5 heads (skin-tone hoop paint-out — least visible);
tapered pants + split boots (fix_v7 died on hair sampling before writing)."""
import os, json, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from janae_common import despeckle, save, W, DG, OUT, CL
full = np.asarray(Image.open(os.path.join(DG,'janae-basebody-full-sheet-v1.jpg')).convert('RGB')).astype(int)
bz = np.asarray(Image.open(os.path.join(DG,'janae-sheet-blackzip-v1.jpg')).convert('RGB')).astype(int)
PINK=(240,199,203); CREAM=(246,240,232)
res = json.load(open(os.path.join(W,'pieces','cut-report-v1.json')))

def face_skin(arr, face_box, ref=(150,105,85), tol=70):
    x0,y0,x1,y1 = face_box
    region = arr[y0:y1, x0:x1]
    d = np.abs(region - np.array(ref)).sum(axis=2)
    sel = region[d < tol]
    return tuple(int(np.median(sel[:,i])) for i in range(3))

def feathered_head(arr, box, bg, ellipses, fill, name):
    x0,y0,x1,y1 = box
    head = Image.fromarray(arr[y0:y1, x0:x1].astype(np.uint8), 'RGB')
    mask = Image.new('L', (x1-x0, y1-y0), 0)
    dr = ImageDraw.Draw(mask)
    for (cx,cy,rx,ry) in ellipses:
        dr.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(2.5))
    head = Image.composite(Image.new('RGB', head.size, fill), head, mask)
    ha = np.asarray(head).astype(int)
    d = np.abs(ha - np.array(bg)).sum(axis=2)
    m = despeckle(d > 45)
    m[:4, :] = False
    rgba = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    rgba[...,:3] = np.asarray(head)
    rgba[...,3] = np.where(m,255,0).astype(np.uint8)
    img = Image.fromarray(rgba,'RGBA')
    res[name] = save(img, os.path.join(OUT, name), m)

feathered_head(full, (190,205,385,345), PINK, [
    (60,45,22,4),(140,45,22,4),(60,65,20,6),(140,65,20,6),
    (100,78,8,12),(100,105,18,7),(25,90,7,13),(170,92,7,13),
], face_skin(full, (235,220,350,330)), 'janae-piece-head-base-front-v1.png')
feathered_head(bz, (140,170,400,310), CREAM, [
    (95,40,22,4),(155,40,22,4),(95,55,20,6),(155,55,20,6),
    (125,72,8,12),(125,98,18,7),(60,85,7,13),(190,85,7,13),
], face_skin(bz, (200,180,330,290)), 'janae-piece-head-base-front-clothed-v1.png')

# tapered pants: base 314x315, per-row x-scale 1.00 -> 1.25 centred on 350 canvas
src = Image.open(os.path.join(W,'clothing/janae-clothing-pants-figure-front-v1.png')).convert('RGBA')
base = np.asarray(src.resize((314,315), Image.LANCZOS))
out = np.zeros((315, 350, 4), dtype=np.uint8)
for y in range(315):
    s = 1.0 + 0.25*(y/314)
    w = round(314*s)
    row = np.asarray(Image.fromarray(base[y][None, :, :]).resize((w,1), Image.LANCZOS))[0]
    x0 = 175 - w//2
    lo, hi = max(0,x0), min(350, x0+w)
    out[y, lo:hi] = row[lo-x0:hi-x0]
tapered = Image.fromarray(out, 'RGBA')
res['janae-clothing-pants-figure-tapered-v1.png'] = save(tapered, os.path.join(CL,'janae-clothing-pants-figure-tapered-v1.png'), None)

boots = Image.open(os.path.join(W,'clothing/janae-clothing-boots-figure-front-v1.png')).convert('RGBA')
lb = boots.crop((0,0,95,89)).resize((110,89), Image.LANCZOS)
rb = boots.crop((95,0,190,89)).resize((110,89), Image.LANCZOS)
res['janae-clothing-boot-L-front-v1.png'] = save(lb, os.path.join(CL,'janae-clothing-boot-L-front-v1.png'), None)
res['janae-clothing-boot-R-front-v1.png'] = save(rb, os.path.join(CL,'janae-clothing-boot-R-front-v1.png'), None)
json.dump(res, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("total:", len(res))
