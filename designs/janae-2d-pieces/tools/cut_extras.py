#!/usr/bin/env python3
"""Extras: star belt (v1 fallback sheet), buckle props, extra wigs
(ginger/gir/puffcon/blue/profile sheets, same Panel-02 layout as blackzip)."""
import os, json, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image
from janae_common import key_bg, key_dark, save, W, DG, CL, HAIR, PROP
res = json.load(open(os.path.join(W,'pieces','cut-report-v1.json')))

# --- star belt: measure the v1 sheet front-figure waist band ---
v1 = np.asarray(Image.open(os.path.join(DG,'janae-basebody-sheet-v1.jpg')).convert('RGB')).astype(int)
print("v1 sheet:", v1.shape)
d = np.abs(v1 - np.array([240,199,203])).sum(axis=2)
mask = d > 45
# figure col runs in turnaround row
sub = mask[150:900, :]
col = sub.mean(axis=0)
runs=[]; s=None
for x,v in enumerate(col):
    if v>0.02 and s is None: s=x
    elif v<=0.02 and s is not None: runs.append((s,x-1)); s=None
print("v1 turnaround col runs:", [r for r in runs if r[1]-r[0]>15])
# waist band: dark rows in front figure x-range
fx0, fx1 = runs[0] if runs else (150,480)
dark = (v1.sum(axis=2) < 300)  # dark = clothing/hair
for y0 in range(380, 560, 10):
    frac = dark[y0:y0+10, fx0:fx1].mean()
    print(f"  waist scan y{y0}: dark frac {frac:.2f}")

# --- buckle props: sizes/modes/alpha ---
import glob
for p in sorted(glob.glob(os.path.join(DG,'../dream-girl/cast-refs/janae-buckle-*'))):
    im = Image.open(p)
    print("buckle:", os.path.basename(p), im.size, im.mode)
    # centre square crop as prop card
    w,h = im.size
    s = min(w,h)
    card = im.convert('RGB').crop(((w-s)//2,(h-s)//2,(w+s)//2,(h+s)//2))
    card = card.resize((512,512), Image.LANCZOS)
    name = 'janae-prop-buckle-' + os.path.basename(p).rsplit('.',1)[0].replace('janae-buckle-','') + '-v1.jpg'
    out = os.path.join(PROP, name)
    card.save(out, quality=90)
    import hashlib
    res[name] = {"file": out, "size": [512,512], "bytes": os.path.getsize(out),
                 "sha256": hashlib.sha256(open(out,'rb').read()).hexdigest()[:12],
                 "opaque_frac": 1.0, "note": "photo-ref prop card (opaque); NOT a cutout piece — photo background retained"}
    print("  ->", name, os.path.getsize(out), "B")

# --- extra wigs from outfit sheets (same 2000x1450 template) ---
for sheet, tag in [('janae-sheet-ginger-v1.jpg','ginger'),
                   ('janae-sheet-gir-v1.jpg','gir'),
                   ('janae-sheet-puffcon-v1.jpg','puffcon'),
                   ('janae-sheet-blue-v1.jpg','blue'),
                   ('janae-sheet-profile-v1.jpg','profile')]:
    arr = np.asarray(Image.open(os.path.join(DG, sheet)).convert('RGB')).astype(int)
    for (box, nm) in [((707,950,968,1330), f'janae-wig-{tag}-front-v1.png'),
                      ((1054,950,1243,1330), f'janae-wig-{tag}-back-v1.png')]:
        img, mm = key_dark(arr, box)
        res[nm] = save(img, os.path.join(HAIR, nm), mm)
json.dump(res, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("total:", len(res))
