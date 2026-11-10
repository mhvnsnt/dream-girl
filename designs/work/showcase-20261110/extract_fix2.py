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
        a = np.where(m, np.maximum(a, 210), a)
    lab, n = ndimage.label(m)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    keep = int(np.argmax(sizes))
    core = lab == keep
    ys, xs = np.where(core)
    y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    near = np.zeros_like(core)
    near[max(0, y0-30):y1+30, max(0, x0-30):x1+30] = True
    keep_mask = core | (m & near & (lab != 0))
    # drop any comp bigger than 3% of core that is not core (avoid grabbing neighbors)
    lab2, n2 = ndimage.label(keep_mask)
    sizes2 = np.bincount(lab2.ravel()); sizes2[0] = 0
    core_id = lab2[ys[0], xs[0]]
    final = np.zeros_like(core)
    for i in range(1, n2 + 1):
        if i == core_id or sizes2[i] < 0.03 * sizes2[core_id]:
            final |= lab2 == i
    alpha = np.where(final, np.maximum(a, 160), 0).astype(np.uint8)
    alpha = ndimage.gaussian_filter(alpha.astype(float), 0.8)
    arr = np.array(out); arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
    # RGB from source crop (not rembg's), alpha ours
    arr[:, :, :3] = np.array(crop)
    res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
    res.save(f'{DG}/cutout-{name}.png')
    print(name, 'cutout', res.size)

extract('terico', f'{SRC}/terico-v3.webp', (0.155, 0.18, 0.53, 0.85), fill=True)
extract('montray', f'{DG}/media-generation-montray-character-sheet-v1-0-acb4ad4a-def5-42f1-a274-50e18bca7791.webp', (0.035, 0.05, 0.505, 0.845))
extract('boochie', f'{DG}/media-generation-boochie-character-sheet-v1-0-64d2a305-9985-4727-8fea-4cccb074c89e.webp', (0.49, 0.06, 0.995, 0.92))

# janae: trim the attached text band off the bottom of the good cutout
j = Image.open(f'{DG}/cutout-janae.png')
j2 = j.crop((0, 0, j.width, int(j.height * 0.935)))
j2.save(f'{DG}/cutout-janae.png')
print('janae trimmed to', j2.size)
