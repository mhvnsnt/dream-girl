#!/usr/bin/env python3
"""Fix v6 (final polish): hoop zones painted with HAIR tone (v5 used skin tone
on black hair = brown dots); pants/boots mapping widened (bare shins/feet
poked out past the figure-cut pieces)."""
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

def feathered_head(arr, box, bg, skin_ellipses, hair_ellipses, fill, hairtone, name):
    x0,y0,x1,y1 = box
    head = Image.fromarray(arr[y0:y1, x0:x1].astype(np.uint8), 'RGB')
    m_skin = Image.new('L', (x1-x0, y1-y0), 0)
    dr = ImageDraw.Draw(m_skin)
    for (cx,cy,rx,ry) in skin_ellipses:
        dr.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=255)
    m_skin = m_skin.filter(ImageFilter.GaussianBlur(2.5))
    head = Image.composite(Image.new('RGB', head.size, fill), head, m_skin)
    m_hair = Image.new('L', (x1-x0, y1-y0), 0)
    dr2 = ImageDraw.Draw(m_hair)
    for (cx,cy,rx,ry) in hair_ellipses:
        dr2.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=255)
    m_hair = m_hair.filter(ImageFilter.GaussianBlur(2.0))
    head = Image.composite(Image.new('RGB', head.size, hairtone), head, m_hair)
    ha = np.asarray(head).astype(int)
    d = np.abs(ha - np.array(bg)).sum(axis=2)
    m = despeckle(d > 45)
    m[:4, :] = False
    rgba = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    rgba[...,:3] = np.asarray(head)
    rgba[...,3] = np.where(m,255,0).astype(np.uint8)
    img = Image.fromarray(rgba,'RGBA')
    res[name] = save(img, os.path.join(OUT, name), m)

SKIN_E = [(60,45,22,4),(140,45,22,4),(60,65,20,6),(140,65,20,6),(100,78,8,12),(100,105,18,7)]
HAIR_E = [(25,90,7,13),(170,92,7,13)]
SKIN_E_BZ = [(95,40,22,4),(155,40,22,4),(95,55,20,6),(155,55,20,6),(125,72,8,12),(125,98,18,7)]
HAIR_E_BZ = [(60,85,7,13),(190,85,7,13)]
feathered_head(full, (190,205,385,345), PINK, SKIN_E, HAIR_E,
               face_skin(full, (235,220,350,330)), (16,12,12),
               'janae-piece-head-base-front-v1.png')
feathered_head(bz, (140,170,400,310), CREAM, SKIN_E_BZ, HAIR_E_BZ,
               face_skin(bz, (200,180,330,290)), (16,12,12),
               'janae-piece-head-base-front-clothed-v1.png')
json.dump(res, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("total:", len(res))
