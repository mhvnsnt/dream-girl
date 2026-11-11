from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
import os

DG = '/home/hatch/workspace/dream-girl/designs'
SRC = '/home/hatch/workspace/_dreamgirl-showcase-20261110/src'
JOBS = [
    ('quezada', f'{DG}/media-generation-quezada-character-sheet-v1-0-2cb9ada8-eafd-4ffe-928b-39df2d2a9249.webp', (0.03, 0.07, 0.60, 0.97)),
    ('boochie', f'{DG}/media-generation-boochie-character-sheet-v1-0-64d2a305-9985-4727-8fea-4cccb074c89e.webp', (0.04, 0.09, 0.56, 0.96)),
    ('janae',   f'{DG}/media-generation-janae-character-sheet-v2-0-799c1a7a-4334-453e-8a7f-dd8369d6e771.webp', (0.02, 0.07, 0.42, 0.97)),
    ('terico',  f'{SRC}/terico-v3.webp', (0.03, 0.07, 0.57, 0.97)),
    ('ozzie',   f'{SRC}/dion-body.webp', (0.01, 0.06, 0.18, 0.82)),
    ('montray', f'{SRC}/montray-body.webp', (0.01, 0.06, 0.27, 0.85)),
]
sess = new_session('u2net')
for name, path, (fx0, fy0, fx1, fy1) in JOBS:
    sheet = Image.open(path).convert('RGB')
    W, H = sheet.size
    crop = sheet.crop((int(W*fx0), int(H*fy0), int(W*fx1), int(H*fy1)))
    out = remove(crop, session=sess)
    a = np.array(out)[:, :, 3]
    lab, n = ndimage.label(a > 40)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    order = np.argsort(sizes)[::-1]
    keep_ids = [order[0]] + [i for i in order[1:] if sizes[i] > 0.015 * sizes[order[0]]]
    alpha = np.where(np.isin(lab, keep_ids), a, 0).astype(np.uint8)
    arr = np.array(out); arr[:, :, 3] = alpha
    res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
    res.save(f'{DG}/cutout-{name}.png')
    print(name, 'sheet', (W, H), 'comps', [(int(i), int(sizes[i])) for i in keep_ids], 'cutout', res.size)
