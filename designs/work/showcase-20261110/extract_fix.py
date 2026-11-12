from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage

DG = '/home/hatch/workspace/dream-girl/designs'
SRC = '/home/hatch/workspace/_dreamgirl-showcase-20261110/src'
JOBS = [
    # name, path, crop fractions, mode
    ('janae',   f'{DG}/media-generation-janae-character-sheet-v2-0-799c1a7a-4334-453e-8a7f-dd8369d6e771.webp', (0.02, 0.07, 0.42, 0.97), 'largest'),
    ('boochie', f'{DG}/media-generation-boochie-character-sheet-v1-0-64d2a305-9985-4727-8fea-4cccb074c89e.webp', (0.465, 0.06, 0.995, 0.92), 'largest'),
    ('montray', f'{DG}/media-generation-montray-character-sheet-v1-0-acb4ad4a-def5-42f1-a274-50e18bca7791.webp', (0.035, 0.05, 0.505, 0.84), 'multi'),
    ('terico',  f'{SRC}/terico-v3.webp', (0.155, 0.18, 0.53, 0.85), 'soft'),
]
sess = new_session('u2net')
for name, path, (fx0, fy0, fx1, fy1), mode in JOBS:
    sheet = Image.open(path).convert('RGB')
    W, H = sheet.size
    crop = sheet.crop((int(W*fx0), int(H*fy0), int(W*fx1), int(H*fy1)))
    out = remove(crop, session=sess)
    a = np.array(out)[:, :, 3]
    thr = 10 if mode == 'soft' else 40
    lab, n = ndimage.label(a > thr)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    order = np.argsort(sizes)[::-1]
    if mode == 'largest':
        keep_ids = [order[0]]
    else:
        keep_ids = [order[0]] + [i for i in order[1:] if sizes[i] > 0.015 * sizes[order[0]]]
    alpha = np.where(np.isin(lab, keep_ids), a, 0).astype(np.uint8)
    arr = np.array(out); arr[:, :, 3] = alpha
    res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
    res.save(f'{DG}/cutout-{name}.png')
    print(name, 'mode', mode, 'comps', [(int(i), int(sizes[i])) for i in keep_ids], 'cutout', res.size)
