from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage

DG = '/home/hatch/workspace/dream-girl/designs'
SRC = '/home/hatch/workspace/_dreamgirl-showcase-20261110/src'
sess = new_session('u2net')

def extract(name, path, box, fill=False):
    sheet = Image.open(path).convert('RGB')
    W, H = sheet.size
    crop = sheet.crop((int(W*box[0]), int(H*box[1]), int(W*box[2]), int(H*box[3])))
    rgb = np.array(crop).astype(int)
    out = remove(crop, session=sess)
    a = np.array(out)[:, :, 3].astype(int)
    lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
    pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
    ink = (lum < 160) & (~pink)
    a = np.where(ink, 255, a)
    m = a > 40
    if fill:
        m = ndimage.binary_fill_holes(m)
    lab, n = ndimage.label(m)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    keep = int(np.argmax(sizes))
    final = lab == keep
    if fill:
        a = np.where(final, np.maximum(a, 210), a)
    alpha = np.where(final, np.maximum(a, 160), 0).astype(np.uint8)
    alpha = ndimage.gaussian_filter(alpha.astype(float), 0.8)
    arr = np.array(crop.convert('RGBA'))
    arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
    res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
    res.save(f'{DG}/cutout-{name}.png')
    print(name, 'cutout', res.size)

extract('terico', f'{SRC}/terico-v3.webp', (0.17, 0.185, 0.51, 0.845), fill=True)
extract('montray', f'{DG}/media-generation-montray-character-sheet-v1-0-acb4ad4a-def5-42f1-a274-50e18bca7791.webp', (0.035, 0.05, 0.505, 0.845))
extract('boochie', f'{DG}/media-generation-boochie-character-sheet-v1-0-64d2a305-9985-4727-8fea-4cccb074c89e.webp', (0.49, 0.06, 0.995, 0.92))

# janae: trim at the lowest row that is substantially opaque
j = Image.open(f'{DG}/cutout-janae.png').convert('RGBA')
ja = np.array(j)[:, :, 3]
rowmean = ja.mean(axis=1)
solid_rows = np.where(rowmean > 60)[0]
cut = int(solid_rows.max()) + 3
j.crop((0, 0, j.width, cut)).save(f'{DG}/cutout-janae.png')
print('janae trimmed at row', cut, 'of', j.height)
