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
a2[:, :15] = 0
filled = ndimage.binary_fill_holes(a2 > 40)
lab, n = ndimage.label(filled)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
sil = (lab == int(np.argmax(sizes)))

hx0, hy0, hx1, hy1 = 265, 25, 455, 310
head_lum = lum[hy0:hy1, hx0:hx1]
head_pink = pink[hy0:hy1, hx0:hx1]
patched = False
for thr, cs in [(195, 9), (210, 11)]:
    walls = ((head_lum < thr) & (~head_pink))
    walls = ndimage.binary_closing(walls, structure=np.ones((cs, cs)))
    labh, _ = ndimage.label(~walls)
    region = labh == labh[150 - hy0, 350 - hx0]
    area = int(region.sum())
    print(f'thr {thr} closing {cs}: face region area {area}')
    if 5000 < area < 26000:
        sil[hy0:hy1, hx0:hx1] |= region
        patched = True
        break
if not patched:
    # measured ellipse patch, clipped to a slightly dilated silhouette
    yy, xx = np.mgrid[0:crop.height, 0:crop.width]
    ell = (((xx - 362) / 56.0) ** 2 + ((yy - 168) / 100.0) ** 2) <= 1.0
    dil = ndimage.binary_dilation(sil, iterations=4)
    sil |= (ell & dil)
    print('ellipse patch applied')

alpha = ndimage.gaussian_filter((sil * 255).astype(float), 0.7)
arr = np.array(crop.convert('RGBA')); arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
res = Image.fromarray(arr)
res = res.crop(res.getbbox())
res.save(f'{DG}/cutout-terico.png')
fa = np.array(res)[:, :, 3]
fh, fw = fa.shape
zone = fa[int(fh*0.03):int(fh*0.10), int(fw*0.35):int(fw*0.75)]
print('terico', res.size, 'face-zone opaque frac:', round(float((zone > 200).mean()), 3))
bg = Image.new('RGB', (res.width + 40, res.height + 40), (216, 84, 140))
bg.paste(res, (20, 20), res)
bg.save(f'{DG}/work/showcase-20261110/check-terico-dark.png')
