#!/usr/bin/env python3
"""Extras 2: buckles (fixed path), star belt, light-hair wigs (two-condition
key: far from cream bg AND far from skin — dark-key drops light hair),
TQ head base + features from Panel 01 3/4 head."""
import os, json, sys, glob, hashlib
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from janae_common import key_bg, key_dark, despeckle, save, W, DG, CL, HAIR, PROP, OUT
res = json.load(open(os.path.join(W,'pieces','cut-report-v1.json')))

# --- buckles (correct path) ---
for p in sorted(glob.glob(os.path.expanduser('~/workspace/dream-girl/cast-refs/janae-buckle-*'))):
    im = Image.open(p)
    print("buckle:", os.path.basename(p), im.size, im.mode)
    w,h = im.size
    s = min(w,h)
    card = im.convert('RGB').crop(((w-s)//2,(h-s)//2,(w+s)//2,(h+s)//2)).resize((512,512), Image.LANCZOS)
    name = 'janae-prop-buckle-' + os.path.basename(p).rsplit('.',1)[0].replace('janae-buckle-','') + '-v1.jpg'
    out = os.path.join(PROP, name)
    card.save(out, quality=90)
    res[name] = {"file": out, "size": [512,512], "bytes": os.path.getsize(out),
                 "sha256": hashlib.sha256(open(out,'rb').read()).hexdigest()[:12],
                 "opaque_frac": 1.0, "note": "photo-ref prop card (opaque); NOT a cutout piece — photo background retained"}
    print("  ->", name, os.path.getsize(out), "B")

# --- star belt from v1 fallback sheet front figure waist ---
v1 = np.asarray(Image.open(os.path.join(DG,'janae-basebody-sheet-v1.jpg')).convert('RGB')).astype(int)
img, mm = key_bg(v1, (190,430,430,490), (240,199,203))
res['janae-clothing-star-belt-front-v1.png'] = save(img, os.path.join(CL,'janae-clothing-star-belt-front-v1.png'), mm)

# --- light-hair wigs: two-condition key (far from cream AND far from skin) ---
def key_hair(arr, box, bg=(246,240,232), skin=(150,105,85), thresh=45):
    x0,y0,x1,y1 = box
    crop = arr[y0:y1, x0:x1]
    d_bg = np.abs(crop - np.array(bg)).sum(axis=2)
    d_sk = np.abs(crop - np.array(skin)).sum(axis=2)
    m = despeckle((d_bg > thresh) & (d_sk > thresh), min_area=25)
    rgba = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    rgba[...,:3] = crop.astype(np.uint8)
    rgba[...,3] = np.where(m,255,0).astype(np.uint8)
    return Image.fromarray(rgba,'RGBA'), m

for sheet, tag in [('janae-sheet-ginger-v1.jpg','ginger'),
                   ('janae-sheet-gir-v1.jpg','gir'),
                   ('janae-sheet-puffcon-v1.jpg','puffcon')]:
    arr = np.asarray(Image.open(os.path.join(DG, sheet)).convert('RGB')).astype(int)
    for (box, nm) in [((707,950,968,1330), f'janae-wig-{tag}-front-v1.png'),
                      ((1054,950,1243,1330), f'janae-wig-{tag}-back-v1.png')]:
        img, mm = key_hair(arr, box)
        res[nm] = save(img, os.path.join(HAIR, nm), mm)

# --- TQ head base + features (Panel 01 3/4 head x279-407, y1070-1352) ---
full = np.asarray(Image.open(os.path.join(DG,'janae-basebody-full-sheet-v1.jpg')).convert('RGB')).astype(int)
PINK=(240,199,203)
# TQ figure head box (690,205,850,340); face centre ~ (770,270). Paint-out via face-skin median.
def face_skin(arr, face_box, ref=(150,105,85), tol=70):
    x0,y0,x1,y1 = face_box
    region = arr[y0:y1, x0:x1]
    d = np.abs(region - np.array(ref)).sum(axis=2)
    sel = region[d < tol]
    return tuple(int(np.median(sel[:,i])) for i in range(3))
fill = face_skin(full, (700,220,840,330))
print("TQ face skin:", fill)
hx0,hy0,hx1,hy1 = 690,205,850,340
head = Image.fromarray(full[hy0:hy1, hx0:hx1].astype(np.uint8), 'RGB')
mask = Image.new('L', (hx1-hx0, hy1-hy0), 0)
dr = ImageDraw.Draw(mask)
# 3/4 face: eyes y~255-275 (rel 50-70), brows y~240 (rel 35), nose rel (80,70), mouth rel (80,100); face centre rel x~80
for (cx,cy,rx,ry) in [(55,35,22,4),(105,35,22,4),
                      (55,60,20,6),(105,60,20,6),
                      (80,72,8,12),(80,100,18,7)]:
    dr.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(2.5))
head = Image.composite(Image.new('RGB', head.size, fill), head, mask)
ha = np.asarray(head).astype(int)
d = np.abs(ha - np.array(PINK)).sum(axis=2)
m = despeckle(d > 45)
m[:4, :] = False
rgba = np.zeros((hy1-hy0, hx1-hx0, 4), dtype=np.uint8)
rgba[...,:3] = np.asarray(head)
rgba[...,3] = np.where(m,255,0).astype(np.uint8)
img = Image.fromarray(rgba,'RGBA')
res['janae-piece-head-base-tq-v1.png'] = save(img, os.path.join(OUT,'janae-piece-head-base-tq-v1.png'), m)

skin = (130,89,74)
def do_skin(arr, box, thresh, name):
    x0,y0,x1,y1 = box
    crop = arr[y0:y1, x0:x1]
    dd = np.abs(crop - np.array(skin)).sum(axis=2)
    mm = despeckle(dd > thresh, min_area=8)
    r = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    r[...,:3] = crop.astype(np.uint8)
    r[...,3] = np.where(mm,255,0).astype(np.uint8)
    res[name] = save(Image.fromarray(r,'RGBA'), os.path.join(OUT, name), mm)
# 3/4 head feature boxes (sheet coords, from the viewed crop)
do_skin(full, (280,1112,322,1130), 55, 'janae-piece-eye-L-tq-v1.png')
do_skin(full, (330,1112,385,1130), 55, 'janae-piece-eye-R-tq-v1.png')
do_skin(full, (285,1098,320,1111), 55, 'janae-piece-brow-L-tq-v1.png')
do_skin(full, (332,1098,382,1111), 55, 'janae-piece-brow-R-tq-v1.png')
do_skin(full, (328,1142,352,1168), 55, 'janae-piece-nose-tq-v1.png')
do_skin(full, (316,1170,368,1198), 55, 'janae-piece-mouth-tq-v1.png')
do_skin(full, (388,1118,402,1158), 55, 'janae-piece-ear-R-tq-v1.png')

json.dump(res, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("total:", len(res))
