#!/usr/bin/env python3
"""Fix v4: feathered paint-out with forehead-tone fill (v3 ovals were dark flat
patches); features re-cut threshold 55 + tighter boxes (v3 carried skin rects);
clothing Panel-03 boxes tightened (label text crept in); clothed head aligned
by FACE CENTRE, not box corner."""
import os, json, sys, hashlib
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from janae_common import key_bg, key_skin, key_dark, despeckle, save, W, DG, OUT, CL, HAIR

full = np.asarray(Image.open(os.path.join(DG,'janae-basebody-full-sheet-v1.jpg')).convert('RGB')).astype(int)
bz = np.asarray(Image.open(os.path.join(DG,'janae-sheet-blackzip-v1.jpg')).convert('RGB')).astype(int)
PINK=(240,199,203); CREAM=(246,240,232)
res = json.load(open(os.path.join(W,'pieces','cut-report-v1.json')))

def feathered_head(arr, box, bg, ellipses, fill, name):
    x0,y0,x1,y1 = box
    head = Image.fromarray(arr[y0:y1, x0:x1].astype(np.uint8), 'RGB')
    mask = Image.new('L', (x1-x0, y1-y0), 0)
    dr = ImageDraw.Draw(mask)
    for (cx,cy,rx,ry) in ellipses:
        dr.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(2.5))
    skin_layer = Image.new('RGB', head.size, fill)
    head = Image.composite(skin_layer, head, mask)
    ha = np.asarray(head).astype(int)
    d = np.abs(ha - np.array(bg)).sum(axis=2)
    m = despeckle(d > 45)
    rgba = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    rgba[...,:3] = np.asarray(head)
    rgba[...,3] = np.where(m,255,0).astype(np.uint8)
    img = Image.fromarray(rgba,'RGBA')
    res[name] = save(img, os.path.join(OUT, name), m)
    return img

# forehead tone samples (bare figure): forehead above brows
pts = [(262,238),(282,233),(302,233),(318,238),(290,225)]
vals = [tuple(full[y,x]) for x,y in pts]
print("bare forehead samples:", vals)
fill = tuple(int(np.median([v[i] for v in vals])) for i in range(3))
print("bare head fill:", fill)
feathered_head(full, (190,205,385,345), PINK, [
    (60,45,22,4),(140,45,22,4),      # brows (thin)
    (60,65,20,6),(140,65,20,6),      # eyes (thin almond)
    (100,78,8,12),                   # nose
    (100,105,18,7),                  # mouth
    (25,90,5,11),(170,92,5,11),      # hoop rings (small)
], fill, 'janae-piece-head-base-front-v1.png')

pts2 = [(240,215),(265,210),(290,210),(310,215)]
vals2 = [tuple(bz[y,x]) for x,y in pts2]
print("bz forehead samples:", vals2)
fill2 = tuple(int(np.median([v[i] for v in vals2])) for i in range(3))
print("bz head fill:", fill2)
feathered_head(bz, (140,170,400,310), CREAM, [
    (95,40,22,4),(155,40,22,4),
    (95,55,20,6),(155,55,20,6),
    (125,72,8,12),
    (125,98,18,7),
    (60,85,5,11),(190,85,5,11),
], fill2, 'janae-piece-head-base-front-clothed-v1.png')

print("-- features, threshold 55, tight boxes --")
# key_skin with custom threshold: inline via janae_common key_skin default 38 -> use thresh param
def do_skin(arr, box, skin, thresh, name):
    x0,y0,x1,y1 = box
    crop = arr[y0:y1, x0:x1]
    d = np.abs(crop - np.array(skin)).sum(axis=2)
    m = despeckle(d > thresh, min_area=8)
    rgba = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    rgba[...,:3] = crop.astype(np.uint8)
    rgba[...,3] = np.where(m,255,0).astype(np.uint8)
    img = Image.fromarray(rgba,'RGBA')
    res[name] = save(img, os.path.join(OUT, name), m)
skin = (130,89,74)
do_skin(full, (88,1113,128,1133), skin, 55, 'janae-piece-eye-L-front-v1.png')
do_skin(full, (145,1113,190,1133), skin, 55, 'janae-piece-eye-R-front-v1.png')
do_skin(full, (88,1098,128,1111), skin, 55, 'janae-piece-brow-L-front-v1.png')
do_skin(full, (145,1098,188,1111), skin, 55, 'janae-piece-brow-R-front-v1.png')
do_skin(full, (128,1143,158,1168), skin, 55, 'janae-piece-nose-front-v1.png')
do_skin(full, (116,1170,170,1198), skin, 55, 'janae-piece-mouth-front-v1.png')

print("-- clothing Panel 03, text-free boxes --")
def do_bg(arr, box, bg, name, outdir):
    img, mm = key_bg(arr, box, bg)
    res[name] = save(img, os.path.join(outdir, name), mm)
do_bg(bz, (1370,955,1610,1105), CREAM, 'janae-clothing-ziptop-front-v1.png', CL)
do_bg(bz, (1395,1155,1575,1320), CREAM, 'janae-clothing-pants-front-v1.png', CL)
do_bg(bz, (1675,1155,1980,1320), CREAM, 'janae-clothing-boots-pair-v1.png', CL)
do_bg(bz, (1790,955,1880,1105), CREAM, 'janae-clothing-tattoo-sleeve-clothed-v1.png', CL)

json.dump(res, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("total:", len(res))
