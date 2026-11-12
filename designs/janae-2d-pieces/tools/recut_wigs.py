import os, json, sys
sys.path.insert(0, os.path.dirname(__file__))
import numpy as np
from PIL import Image
from janae_common import key_dark, save, W, DG, HAIR
full = np.asarray(Image.open(os.path.join(DG,'janae-basebody-full-sheet-v1.jpg')).convert('RGB')).astype(int)
bz = np.asarray(Image.open(os.path.join(DG,'janae-sheet-blackzip-v1.jpg')).convert('RGB')).astype(int)
res = json.load(open(os.path.join(W,'pieces','cut-report-v1.json')))
def do(arr, box, name):
    img, mm = key_dark(arr, box)
    res[name] = save(img, os.path.join(HAIR, name), mm)
do(full, (735,1085,847,1330), 'janae-wig-black-straight-front-v1.png')
do(full, (1118,1085,1228,1330), 'janae-wig-black-straight-back-v1.png')
do(full, (882,1085,971,1330), 'janae-wig-black-straight-tq-v1.png')
do(full, (1002,1085,1086,1330), 'janae-wig-black-straight-side-v1.png')
do(bz, (707,950,968,1330), 'janae-wig-black-wavy-front-v1.png')
do(bz, (1054,950,1243,1330), 'janae-wig-black-wavy-back-v1.png')
# re-add clothed head entry (file exists, correct skin)
import hashlib
p = os.path.join(W,'pieces','janae-piece-head-base-front-clothed-v1.png')
im = Image.open(p); a = np.asarray(im)[...,3]
res['janae-piece-head-base-front-clothed-v1.png'] = {"file":p,"size":list(im.size),"bytes":os.path.getsize(p),"sha256":hashlib.sha256(open(p,'rb').read()).hexdigest()[:12],"opaque_frac":round(float((a>0).mean()),4)}
json.dump(res, open(os.path.join(W,'pieces','cut-report-v1.json'),'w'), indent=1)
print("total:", len(res))
