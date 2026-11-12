from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
sheet = Image.open(f'{DG}/work/showcase-20261110/src/terico-v3.webp').convert('RGB')
W, H = sheet.size
crop = sheet.crop((int(W*0.15), int(H*0.175), int(W*0.535), int(H*0.85)))
rgb = np.array(crop).astype(int)
out = remove(crop, session=new_session('u2net'))
a = np.array(out)[:, :, 3].astype(int)
lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
ink = (lum < 160) & (~pink)
a2 = np.where(ink, 255, a)
for label, mask_src in [('rembg only', a > 40), ('rembg+ink', a2 > 40), ('rembg+ink filled', ndimage.binary_fill_holes(a2 > 40))]:
    lab, n = ndimage.label(mask_src)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    order = np.argsort(sizes)[::-1][:5]
    print(label, 'crop', crop.size)
    for i in order:
        ys, xs = np.where(lab == i)
        print(f'  comp {i}: {sizes[i]} px, bbox x {xs.min()}-{xs.max()}, y {ys.min()}-{ys.max()}')
# debug visual: raw rembg alpha as image
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(f'{DG}/work/showcase-20261110/terico_alpha_debug.png')
