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
a = np.where(ink, 255, a)
a[:, :15] = 0
m = ndimage.binary_fill_holes(a > 40)
lab, n = ndimage.label(m)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
colors = [(255,60,60),(60,255,60),(60,60,255),(255,255,0),(255,0,255),(0,255,255),(255,140,0),(150,0,255)]
dbg = np.array(crop).copy()
order = np.argsort(sizes)[::-1]
for k, i in enumerate(order[:8]):
    if sizes[i] < 500: break
    ys, xs = np.where(lab == i)
    print(f'comp {i}: {sizes[i]} px, bbox x {xs.min()}-{xs.max()}, y {ys.min()}-{ys.max()}, color {colors[k]}')
    dbg[lab == i] = colors[k]
Image.fromarray(dbg).save(f'{DG}/work/showcase-20261110/terico_comps_debug.png')
print('debug saved')
