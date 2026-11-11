from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
W = f'{DG}/work/showcase-20261110'
jobs = [
    (f'{W}/media-generation-tammy-legs-extension-0-a6575fb4-c1b2-415b-b8be-c1642aa21ec6.webp', f'{DG}/tammy-figure-fullbody-v1.png'),
    (f'{W}/media-generation-boochie-shoes-extension-0-431f42f9-7ec4-4b34-a4d9-86a83f2a0572.webp', f'{DG}/cutout-boochie.png'),
]
sess = new_session('u2net')
for src, dst in jobs:
    im = Image.open(src).convert('RGB')
    rgb = np.array(im).astype(int)
    out = remove(im, session=sess)
    a = np.array(out)[:, :, 3].astype(int)
    lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
    pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
    ink = (lum < 185) & (~pink)
    a = np.where(ink, 255, a)
    sil = a > 40
    lab, n = ndimage.label(sil)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    order = np.argsort(-sizes)
    keep = [order[0]] + [i for i in order[1:] if sizes[i] > 0.01 * sizes[order[0]]]
    a = np.where(np.isin(lab, keep), a, 0)
    arr = np.array(im.convert('RGBA')); arr[:, :, 3] = np.clip(a, 0, 255).astype(np.uint8)
    res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
    res.save(dst)
    print(dst.split('/')[-1], res.size)
