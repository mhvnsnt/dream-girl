from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
sheet = Image.open(f'{DG}/work/showcase-20261110/src/terico-v3.webp').convert('RGB')
W, H = sheet.size
crop = sheet.crop((int(W*0.145), int(H*0.17), int(W*0.555), int(H*0.855)))
rgb = np.array(crop).astype(int)
out = remove(crop, session=new_session('u2net'))
a = np.array(out)[:, :, 3].astype(int)
lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
ink = (lum < 185) & (~pink)
a = np.where(ink, 255, a)
a[:, :int(crop.width * 0.044)] = 0   # cut the profile panel at its border
m = a > 40
m = ndimage.binary_closing(m, structure=np.ones((5, 5)))
m = ndimage.binary_fill_holes(m)
lab, n = ndimage.label(m)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
sil = (lab == int(np.argmax(sizes)))
# face flood patch (measured: face center crop (346,144))
yy, xx = np.mgrid[0:crop.height, 0:crop.width]
ell = (((xx - 346) / 62.0) ** 2 + ((yy - 144) / 105.0) ** 2) <= 1.0
free = (~sil) & ell
labf, _ = ndimage.label(free)
if labf[144, 346] > 0:
    region = labf == labf[144, 346]
    print('face region px:', int(region.sum()))
    sil |= region
alpha = ndimage.gaussian_filter((sil * 255).astype(float), 0.6)
arr = np.array(crop.convert('RGBA')); arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save(f'{DG}/cutout-terico.png')
print('terico final:', res.size)
# proof: terico + montray + boochie + janae on the sunburst, big
bg = Image.open(f'{DG}/layers-ep1-cover/00-background.png').convert('RGBA').resize((1240, 1754))
strip = bg.crop((0, 300, 1240, 1500)).copy()
x = 15
for name in ['terico', 'montray', 'boochie', 'janae']:
    im = Image.open(f'{DG}/cutout-{name}.png').convert('RGBA')
    sc = 1150 / im.height
    im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    if x + im.width > 1235: break
    strip.alpha_composite(im, (x, 25))
    x += im.width + 10
strip.convert('RGB').save(f'{DG}/work/showcase-20261110/proof2-on-sunburst.png')
print('proof2 saved')
