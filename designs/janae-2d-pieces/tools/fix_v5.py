#!/usr/bin/env python3
"""Fix v5: (a) head bases — bigger hoop paint-out (5x11 was too small, hoops
survived) + trim top 4 rows (dashed guide fragment); (b) report content bboxes
of pants/boots for content-based placement."""
import os, json, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from janae_common import despeckle, save, W, DG, OUT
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
    # trim top 4 rows (dashed guide fragment at the box edge)
    m[:4, :] = False
    rgba = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    rgba[...,:3] = np.asarray(head)
    rgba[...,3] = np.where(m,255,0).astype(np.uint8)
    img = Image.fromarray(rgba,'RGBA')
    res[name] = save(img, os.path.join(OUT, name), m)

fill = face_skin(full, (235,220,350,330))
feathered_head(full, (190,205,385,345), PINK, [
    (60,45,22,4),(140,45,22,4),(60,65,20,6),(140,65,20,6),
    (100,78,8,12),(100,105,18,7),(25,90,7,13),(170,92,7,13),
], fill, 'janae-piece-head-base-front-v1.png')
fill2 = face_skin(bz, (200,180,330,290))
feathered_head(bz, (140,170,400,310), CREAM, [
    (95,40,22,4),(155,40,22,4),(95,55,20,6),(155,55,20,6),
    (125,72,8,12),(125,98,18,7),(60,85,7,13),(190,85,7,13),
], fill2, 'janae-piece-head-base-front-clothed-v1.png')

for n in ['clothing/janae-clothing-pants-front-v1.png','clothing/janae-clothing-boots-pair-v1.png','clothing/janae-clothing-ziptop-front-v1.png']:
    im = Image.open(os.path.join(W, n)).convert('RGBA')
    a = np.asarray(im)[...,3]
    ys,xs = np.where(a>0)
    print(n, im.size, 'content x', xs.min(), xs.max(), 'y', ys.min(), ys.max())
json.dump(res, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("total:", len(res))
