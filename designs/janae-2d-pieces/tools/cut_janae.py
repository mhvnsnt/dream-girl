#!/usr/bin/env python3
"""JANAE 2D cutout cutter v1 — cuts Harmony puppet pieces from approved sheets.
Sources (all on main, verified on disk):
  FULL = designs/janae-basebody-full-sheet-v1.jpg (2048x1560, pink bg) — bare turnaround of record
  BZ   = designs/janae-sheet-blackzip-v1.jpg (2000x1450, cream bg) — everyday outfit of record
  V1   = designs/janae-basebody-sheet-v1.jpg (2048x1500, pink bg) — fallback sheet (star belt source)
Method: rectangular box cut + background-distance keyed BINARY alpha (0/255),
feature pieces keyed by distance from sampled skin tone (feature-only alpha),
hair pieces keyed by darkness (hair-only alpha). No generation, no rewording.
"""
import os, json, hashlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W = os.path.expanduser('~/workspace/_cast-basebodies-20261112/janae-2d')
DG = os.path.expanduser('~/workspace/dream-girl/designs')
OUT = os.path.join(W, 'pieces'); CL = os.path.join(W, 'clothing')
HAIR = os.path.join(OUT, 'hair'); PROP = os.path.join(W, 'props')
for d in (OUT, CL, HAIR, PROP):
    os.makedirs(d, exist_ok=True)

try:
    from scipy import ndimage as ndi
    HAVE_SCIPY = True
except ImportError:
    HAVE_SCIPY = False
print("scipy:", HAVE_SCIPY)

def load(p):
    return np.asarray(Image.open(p).convert('RGB')).astype(int)

def despeckle(mask, min_area=40):
    """Remove small isolated components; keep main masses."""
    if not HAVE_SCIPY:
        return mask
    lab, n = ndi.label(mask)
    if n == 0:
        return mask
    sizes = ndi.sum(mask, lab, range(1, n+1))
    keep = np.zeros_like(mask)
    for i, s in enumerate(sizes, start=1):
        if s >= min_area:
            keep |= (lab == i)
    return keep

def key_bg(arr, box, bg, thresh=45):
    x0,y0,x1,y1 = box
    crop = arr[y0:y1, x0:x1]
    d = np.abs(crop - np.array(bg)).sum(axis=2)
    m = despeckle(d > thresh)
    rgba = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    rgba[..., :3] = crop.astype(np.uint8)
    rgba[..., 3] = np.where(m, 255, 0).astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA'), m

def key_skin(arr, box, skin, thresh=38):
    """Feature-only alpha: opaque where pixel differs from skin tone."""
    x0,y0,x1,y1 = box
    crop = arr[y0:y1, x0:x1]
    d = np.abs(crop - np.array(skin)).sum(axis=2)
    m = despeckle(d > thresh, min_area=12)
    rgba = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    rgba[..., :3] = crop.astype(np.uint8)
    rgba[..., 3] = np.where(m, 255, 0).astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA'), m

def key_dark(arr, box, thresh_sum=210):
    """Hair-only alpha: opaque where pixel is dark (hair + outline)."""
    x0,y0,x1,y1 = box
    crop = arr[y0:y1, x0:x1]
    s = crop.sum(axis=2)
    m = despeckle(s < thresh_sum, min_area=25)
    rgba = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    rgba[..., :3] = crop.astype(np.uint8)
    rgba[..., 3] = np.where(m, 255, 0).astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA'), m

def save(img, path, mask):
    img.save(path)
    a = np.asarray(img)[..., 3]
    op = float((a > 0).mean())
    h = hashlib.sha256(open(path,'rb').read()).hexdigest()[:12]
    sz = os.path.getsize(path)
    print(f"  {os.path.basename(path)}: {img.size} opaque={op:.2%} {sz}B sha256:{h}")
    return {"file": path, "size": img.size, "bytes": sz, "sha256": h,
            "opaque_frac": round(op, 4)}

full = load(os.path.join(DG, 'janae-basebody-full-sheet-v1.jpg'))
bz = load(os.path.join(DG, 'janae-sheet-blackzip-v1.jpg'))
PINK = (240,199,203); CREAM = (246,240,232)

# --- skin tone sample: cheek of Panel 01 front head (x~140,y~1180) ---
cheek = full[1175:1185, 135:148].reshape(-1,3)
skin = tuple(int(np.median(cheek[:,i])) for i in range(3))
print("sampled cheek skin (Panel01 front):", skin)
# figure cheek sample for paint-out: front figure face cheek (x~225,y~280)
fcheek = full[275:288, 222:236].reshape(-1,3)
fskin = tuple(int(np.median(fcheek[:,i])) for i in range(3))
print("sampled cheek skin (front figure):", fskin)

results = {}
def cut(fn, box, bg, name, outdir):
    img, m = fn(box, bg) if fn in (key_bg,) else None, None
    return img

# generic dispatcher
def do(kind, arr, box, ref, name, outdir):
    if kind == 'bg':
        img, m = key_bg(arr, box, ref)
    elif kind == 'skin':
        img, m = key_skin(arr, box, ref)
    elif kind == 'dark':
        img, m = key_dark(arr, box)
    else:
        raise ValueError(kind)
    p = os.path.join(outdir, name)
    results[name] = save(img, p, m)
    return img

print("\n== BARE BODY — FRONT (from full sheet) ==")
# HEAD BASE with features painted out
hx0,hy0,hx1,hy1 = 168,205,322,340
head = Image.fromarray(full[hy0:hy1, hx0:hx1].astype(np.uint8), 'RGB')
dr = ImageDraw.Draw(head)
# paint-out ellipses (coords relative to head box): brows, eyes, nose, mouth, hoops
# face centre ~x77 (245-168); eyes y~50-65 (255-205), brows y~35-48, nose y~65-85, mouth y~90-105
for (cx,cy,rx,ry) in [(52,42,26,7),(102,42,26,7),   # brows
                      (52,58,24,10),(102,58,24,10), # eyes
                      (77,76,12,16),                # nose
                      (77,98,22,9),                 # mouth
                      (14,80,10,18),(140,80,10,18)]: # hoop zones at ears
    dr.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=fskin)
head = head.filter(ImageFilter.GaussianBlur(1.2))
# alpha-key the painted head against pink
ha = np.asarray(head).astype(int)
d = np.abs(ha - np.array(PINK)).sum(axis=2)
m = despeckle(d > 45)
rgba = np.zeros((hy1-hy0, hx1-hx0, 4), dtype=np.uint8)
rgba[...,:3] = np.asarray(head)
rgba[...,3] = np.where(m,255,0).astype(np.uint8)
hi = Image.fromarray(rgba,'RGBA')
results['janae-piece-head-base-front-v1.png'] = save(hi, os.path.join(OUT,'janae-piece-head-base-front-v1.png'), m)
# keep painted head RGB for assembly reference
head.save(os.path.join(OUT,'_debug-head-base-painted-front.png'))

print("-- features (Panel 01 front head, skin-keyed) --")
do('skin', full, (85,1110,130,1135), skin, 'janae-piece-eye-L-front-v1.png', OUT)
do('skin', full, (143,1110,192,1135), skin, 'janae-piece-eye-R-front-v1.png', OUT)
do('skin', full, (86,1096,130,1112), skin, 'janae-piece-brow-L-front-v1.png', OUT)
do('skin', full, (143,1096,190,1112), skin, 'janae-piece-brow-R-front-v1.png', OUT)
do('skin', full, (124,1140,160,1170), skin, 'janae-piece-nose-front-v1.png', OUT)
do('skin', full, (112,1168,172,1200), skin, 'janae-piece-mouth-front-v1.png', OUT)
do('bg', full, (70,1115,84,1160), (253,223,221), 'janae-piece-ear-L-front-v1.png', OUT)
do('bg', full, (198,1115,214,1160), (253,223,221), 'janae-piece-ear-R-front-v1.png', OUT)

print("-- body (front figure) --")
do('bg', full, (150,320,335,565), PINK, 'janae-piece-torso-front-v1.png', OUT)
do('bg', full, (155,545,335,655), PINK, 'janae-piece-pelvis-front-v1.png', OUT)
do('bg', full, (108,330,172,530), PINK, 'janae-piece-upper-arm-L-front-v1.png', OUT)
do('bg', full, (108,520,172,665), PINK, 'janae-piece-forearm-L-front-v1.png', OUT)
do('bg', full, (105,645,175,735), PINK, 'janae-piece-hand-L-front-v1.png', OUT)
do('bg', full, (398,330,474,530), PINK, 'janae-piece-upper-arm-R-front-v1.png', OUT)
do('bg', full, (398,520,474,665), PINK, 'janae-piece-forearm-R-front-v1.png', OUT)
do('bg', full, (392,645,474,735), PINK, 'janae-piece-hand-R-front-v1.png', OUT)
do('bg', full, (150,630,290,795), PINK, 'janae-piece-thigh-L-front-v1.png', OUT)
do('bg', full, (290,630,435,795), PINK, 'janae-piece-thigh-R-front-v1.png', OUT)
do('bg', full, (160,775,285,875), PINK, 'janae-piece-shin-L-front-v1.png', OUT)
do('bg', full, (300,775,425,875), PINK, 'janae-piece-shin-R-front-v1.png', OUT)
do('bg', full, (180,855,282,906), PINK, 'janae-piece-foot-L-front-v1.png', OUT)
do('bg', full, (318,855,418,906), PINK, 'janae-piece-foot-R-front-v1.png', OUT)

print("-- Panel 03 separated bare pieces --")
do('bg', full, (1395,1070,1616,1270), PINK, 'janae-piece-torso-front-panel03-v1.png', OUT)
do('bg', full, (1625,1070,1805,1200), PINK, 'janae-piece-pelvis-butt-back-v1.png', OUT)
do('bg', full, (1934,1070,1996,1200), PINK, 'janae-piece-hoop-earring-v1.png', OUT)
do('bg', full, (1410,1310,1452,1485), PINK, 'janae-piece-tattoo-sleeve-arm-v1.png', OUT)
do('bg', full, (1507,1310,1640,1495), PINK, 'janae-piece-thighs-shins-pair-v1.png', OUT)
do('bg', full, (1693,1310,1850,1485), PINK, 'janae-piece-hands-stiletto-pair-v1.png', OUT)

print("-- hair wigs (Panel 02, dark-key) --")
do('dark', full, (735,1071,847,1337), None, 'janae-wig-black-straight-front-v1.png', HAIR)
do('dark', full, (1118,1071,1228,1337), None, 'janae-wig-black-straight-back-v1.png', HAIR)
do('dark', full, (882,1071,971,1337), None, 'janae-wig-black-straight-tq-v1.png', HAIR)
do('dark', full, (1002,1071,1086,1337), None, 'janae-wig-black-straight-side-v1.png', HAIR)

print("\n== CLOTHING — BLACKZIP EVERYDAY (from blackzip sheet) ==")
do('bg', bz, (1370,955,1610,1115), CREAM, 'janae-clothing-ziptop-front-v1.png', CL)
do('bg', bz, (1395,1155,1575,1335), CREAM, 'janae-clothing-pants-front-v1.png', CL)
do('bg', bz, (1675,1155,1980,1335), CREAM, 'janae-clothing-boots-pair-v1.png', CL)
do('bg', bz, (1790,955,1880,1115), CREAM, 'janae-clothing-tattoo-sleeve-clothed-v1.png', CL)
# zip top back + pants back from BACK figure (hair overlaps top edge — noted)
do('bg', bz, (1620,300,1860,480), CREAM, 'janae-clothing-ziptop-back-v1.png', CL)
do('bg', bz, (1620,470,1860,755), CREAM, 'janae-clothing-pants-back-v1.png', CL)
print("-- wavy black wig (blackzip Panel 02, dark-key) --")
do('dark', bz, (707,905,968,1340), None, 'janae-wig-black-wavy-front-v1.png', HAIR)
do('dark', bz, (1054,905,1243,1340), None, 'janae-wig-black-wavy-back-v1.png', HAIR)

json.dump(results, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("\npieces:", len(results))
