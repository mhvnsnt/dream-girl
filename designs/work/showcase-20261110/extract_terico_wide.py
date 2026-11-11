from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
sheet = Image.open(f'{DG}/work/showcase-20261110/src/terico-v3.webp').convert('RGB')
W, H = sheet.size
crop = sheet.crop((int(W*0.14), int(H*0.165), int(W*0.60), int(H*0.86)))
rgb = np.array(crop).astype(int)
out = remove(crop, session=new_session('u2net'))
a = np.array(out)[:, :, 3].astype(int)
lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
ink = (lum < 185) & (~pink)
a = np.where(ink, 255, a)
# cut the left panels off at their border: sheet x in [0.150, 0.168] -> crop x fraction
bx0 = int(crop.width * (0.150 - 0.14) / 0.46); bx1 = int(crop.width * (0.168 - 0.14) / 0.46)
a[:, bx0:bx1] = 0
m = a > 40
m = ndimage.binary_closing(m, structure=np.ones((5, 5)))
m = ndimage.binary_fill_holes(m)
lab, n = ndimage.label(m)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
sil = (lab == int(np.argmax(sizes)))
# face flood: face center sheet (0.415, 0.245) -> crop coords
fx = int(crop.width * (0.415 - 0.14) / 0.46); fy = int(crop.height * (0.245 - 0.165) / 0.695)
yy, xx = np.mgrid[0:crop.height, 0:crop.width]
ell = (((xx - fx) / (crop.width * 0.115)) ** 2 + ((yy - fy) / (crop.height * 0.078)) ** 2) <= 1.0
free = (~sil) & ell
labf, _ = ndimage.label(free)
seed = labf[fy, fx]
if seed > 0:
    region = labf == seed
    print('face region px:', int(region.sum()))
    assert 300 < int(region.sum()) < 25000
    sil |= region
alpha = ndimage.gaussian_filter((sil * 255).astype(float), 0.6)
arr = np.array(crop.convert('RGBA')); arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save(f'{DG}/cutout-terico.png')
print('terico wide extract:', res.size)
dark = Image.new('RGBA', res.size, (14, 52, 28, 255)); dark.alpha_composite(res, (0, 0))
dark.convert('RGB').save(f'{DG}/work/showcase-20261110/diag-terico-wide-dark.png')
