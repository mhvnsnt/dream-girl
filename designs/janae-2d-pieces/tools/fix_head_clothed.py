import os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy import ndimage as ndi
W = os.path.expanduser('~/workspace/_cast-basebodies-20261112/janae-2d')
DG = os.path.expanduser('~/workspace/dream-girl/designs')
OUT = os.path.join(W,'pieces')
bz = np.asarray(Image.open(os.path.join(DG,'janae-sheet-blackzip-v1.jpg')).convert('RGB')).astype(int)
CREAM=(246,240,232)
def despeckle(mask, min_area=40):
    lab, n = ndi.label(mask)
    if n == 0: return mask
    sizes = ndi.sum(mask, lab, range(1, n+1))
    keep = np.zeros_like(mask)
    for i, s in enumerate(sizes, start=1):
        if s >= min_area: keep |= (lab == i)
    return keep
cheek = bz[255:268, 235:248].reshape(-1,3)
bskin = tuple(int(np.median(cheek[:,i])) for i in range(3))
print("blackzip cheek skin (corrected):", bskin)
hx0,hy0,hx1,hy1 = 140,170,400,310
head = Image.fromarray(bz[hy0:hy1, hx0:hx1].astype(np.uint8), 'RGB')
dr = ImageDraw.Draw(head)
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
p = os.path.join(OUT,'janae-piece-head-base-front-clothed-v1.png')
hi.save(p)
import hashlib
a = np.asarray(hi)[...,3]
print(p, hi.size, f"opaque={(a>0).mean():.2%}", os.path.getsize(p), "sha256:"+hashlib.sha256(open(p,'rb').read()).hexdigest()[:12])
res = json.load(open(os.path.join(W,'pieces','cut-report-v1.json')))
res['janae-piece-head-base-front-clothed-v1.png'] = {"file":p,"size":list(hi.size),"bytes":os.path.getsize(p),"sha256":hashlib.sha256(open(p,'rb').read()).hexdigest()[:12],"opaque_frac":round(float((a>0).mean()),4)}
json.dump(res, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
