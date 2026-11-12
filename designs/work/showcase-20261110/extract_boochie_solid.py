from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
sheet = Image.open(f'{DG}/media-generation-boochie-character-sheet-v1-0-64d2a305-9985-4727-8fea-4cccb074c89e.webp').convert('RGB')
W, H = sheet.size
crop = sheet.crop((int(W*0.50), int(H*0.02), W, int(H*0.93)))
rgb = np.array(crop).astype(int)
out = remove(crop, session=new_session('u2net'))
a = np.array(out)[:, :, 3].astype(int)
lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
ink = (lum < 185) & (~pink)
a = np.where(ink, 255, a)
m = a > 40
m = ndimage.binary_closing(m, structure=np.ones((5, 5)))
m = ndimage.binary_fill_holes(m)
lab, n = ndimage.label(m)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
sil = (lab == int(np.argmax(sizes)))
alpha = ndimage.gaussian_filter((sil * 255).astype(float), 0.6)
arr = np.array(crop.convert('RGBA')); arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save(f'{DG}/cutout-boochie.png')
print('boochie solid extract:', res.size)
dark = Image.new('RGBA', res.size, (14, 52, 28, 255)); dark.alpha_composite(res, (0, 0))
dark.convert('RGB').save(f'{DG}/work/showcase-20261110/diag-boochie-solid-dark.png')
