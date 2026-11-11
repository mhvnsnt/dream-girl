from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
sheet = Image.open(f'{DG}/work/showcase-20261110/src/terico-v3.webp').convert('RGB')
W, H = sheet.size
crop = sheet.crop((int(W*0.318), int(H*0.245), int(W*0.605), int(H*0.905)))
crop.save(f'{DG}/work/showcase-20261110/diag-terico-v6-crop.png')
rgb = np.array(crop).astype(int)
sess = new_session('u2net')
out = remove(crop, session=sess)
a = np.array(out)[:, :, 3].astype(int)
lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
ink = (lum < 170) & (~pink)
a = np.where(ink, 255, a)
# NO depaper, NO exterior flood: his flannel and sneakers are paper-coloured; those steps ate him before.
sil = a > 40
lab, n = ndimage.label(sil)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
main = int(np.argmax(sizes))
keep = [main]
for i in range(1, n + 1):
    if i != main and sizes[i] > 0.002 * sizes[main]:
        ys, xs = np.where(lab == i)
        # keep only components that touch the main body's bounding region (his own separated bits)
        if xs.min() > 10 and xs.max() < sil.shape[1] - 10:
            keep.append(i)
a = np.where(np.isin(lab, keep), a, 0)
arr = np.array(crop.convert('RGBA')); arr[:, :, 3] = np.clip(a, 0, 255).astype(np.uint8)
res = Image.fromarray(arr)
res = res.crop(res.getbbox())
res.save(f'{DG}/cutout-terico.png')
green = Image.new('RGBA', res.size, (20, 90, 40, 255)); green.alpha_composite(res, (0, 0))
green.convert('RGB').save(f'{DG}/work/showcase-20261110/diag-terico-v6-green.png')
print('new cutout-terico:', res.size)
