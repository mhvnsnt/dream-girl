from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
sheet = Image.open(f'{DG}/media-generation-boochie-character-sheet-v1-0-64d2a305-9985-4727-8fea-4cccb074c89e.webp').convert('RGB')
W, H = sheet.size
crop = sheet.crop((int(W*0.52), int(H*0.03), int(W*0.995), int(H*0.92)))
rgb = np.array(crop).astype(int)
out = remove(crop, session=new_session('u2net'))
a = np.array(out)[:, :, 3].astype(int)
lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
ink = (lum < 185) & (~pink)
a = np.where(ink, 255, a)
sil = a > 40
lab, n = ndimage.label(sil)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
order = np.argsort(-sizes)
keep = [order[0]] + [i for i in order[1:] if sizes[i] > 0.015 * sizes[order[0]]]
a = np.where(np.isin(lab, keep), a, 0)
arr = np.array(crop.convert('RGBA')); arr[:, :, 3] = np.clip(a, 0, 255).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save(f'{DG}/cutout-boochie.png')
print('boochie union extract:', res.size)
dark = Image.new('RGBA', res.size, (14, 52, 28, 255)); dark.alpha_composite(res, (0, 0))
dark.convert('RGB').save(f'{DG}/work/showcase-20261110/diag-boochie-union-dark.png')
