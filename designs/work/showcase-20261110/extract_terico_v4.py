from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
sheet = Image.open(f'{DG}/work/showcase-20261110/src/terico-v3.webp').convert('RGB')
W, H = sheet.size
X0, Y0, X1, Y1 = 0.15, 0.165, 0.605, 0.86
crop = sheet.crop((int(W*X0), int(H*Y0), int(W*X1), int(H*Y1)))
rgb = np.array(crop).astype(int)
out = remove(crop, session=new_session('u2net'))
a = np.array(out)[:, :, 3].astype(int)
lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
ink = (lum < 185) & (~pink)
a = np.where(ink, 255, a)
bx0 = int(crop.width * (0.338 - X0) / (X1 - X0)); bx1 = int(crop.width * (0.350 - X0) / (X1 - X0))
a[:, bx0:bx1] = 0
m = a > 100
m = ndimage.binary_closing(m, structure=np.ones((3, 3)))
m = ndimage.binary_fill_holes(m)
lab, n = ndimage.label(m)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
order = np.argsort(-sizes)
paperf = (lum > 198) & ((rgb.max(axis=2) - rgb.min(axis=2)) < 42)
sil = (lab == order[0])
for i in order[1:]:
    if sizes[i] < 4000: continue
    ys, xs = np.nonzero(lab == i)
    if xs.mean() <= bx1: continue
    if paperf[lab == i].mean() > 0.5: continue
    sil |= (lab == i)
    print('added comp', i, 'size', int(sizes[i]), 'centroid x', int(xs.mean()))
fx = int(crop.width * (0.430 - X0) / (X1 - X0)); fy = int(crop.height * (0.245 - Y0) / (Y1 - Y0))
yy, xx = np.mgrid[0:crop.height, 0:crop.width]
ell = (((xx - fx) / (crop.width * 0.105)) ** 2 + ((yy - fy) / (crop.height * 0.072)) ** 2) <= 1.0
free = (~sil) & ell
labf, _ = ndimage.label(free)
seed = labf[fy, fx]
if seed > 0:
    region = labf == seed
    print('face region px:', int(region.sum()))
    assert 300 < int(region.sum()) < 22000
    sil |= region
alpha = ndimage.gaussian_filter((sil * 255).astype(float), 0.6)
arr = np.array(crop.convert('RGBA')); arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
# exterior-paper flood shave on the trimmed result
r2 = np.array(res); a2 = r2[:, :, 3].astype(int); rgb2 = r2[:, :, :3].astype(float)
mx = rgb2.max(axis=2); mn = rgb2.min(axis=2)
paper = (rgb2.mean(axis=2) > 198) & ((mx - mn) < 42)
sil2 = a2 > 40
labp, _ = ndimage.label(paper)
border = set(np.unique(np.concatenate([labp[0, :], labp[-1, :], labp[:, 0], labp[:, -1]]))) - {0}
reached = np.isin(labp, list(border))
kill = reached & sil2
core = ndimage.binary_erosion(sil2, iterations=6)
kill &= (~core) | reached  # flood-reached paper goes even if deep, but never non-paper core
kill = reached & sil2 & paper
r2[:, :, 3] = np.where(kill, 0, a2).astype(np.uint8)
res = Image.fromarray(r2).crop(Image.fromarray(r2).getbbox())
res.save(f'{DG}/cutout-terico.png')
print('terico v4:', res.size, 'paper shaved:', int(kill.sum()))
for bg, nm in [((14, 52, 28), 'dark'), ((244, 194, 210), 'pink')]:
    d = Image.new('RGBA', res.size, bg + (255,)); d.alpha_composite(res, (0, 0))
    d.convert('RGB').save(f'{DG}/work/showcase-20261110/diag-terico-v4-{nm}.png')
