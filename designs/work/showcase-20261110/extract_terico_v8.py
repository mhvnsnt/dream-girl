from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
sheet = Image.open(f'{DG}/work/showcase-20261110/src/terico-v3.webp').convert('RGB')
W, H = sheet.size
crop = sheet.crop((int(W*0.295), int(H*0.210), int(W*0.630), int(H*0.912)))
rgb = np.array(crop).astype(int)
sess = new_session('u2net')
out = remove(crop, session=sess)
a = np.array(out)[:, :, 3].astype(int)
lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
ink = (lum < 170) & (~pink)
a = np.where(ink, 255, a)
sil = a > 40
lab, n = ndimage.label(sil)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
main = int(np.argmax(sizes))
dil = ndimage.binary_dilation(lab == main, iterations=8)
keep = [main] + [i for i in range(1, n + 1) if i != main and sizes[i] > 300 and (lab[dil] == i).any()]
a = np.where(np.isin(lab, keep), a, 0)
arr = np.array(crop.convert('RGBA')); arr[:, :, 3] = np.clip(a, 0, 255).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save(f'{DG}/cutout-terico.png')
green = Image.new('RGBA', res.size, (20, 90, 40, 255)); green.alpha_composite(res, (0, 0))
green.convert('RGB').save(f'{DG}/work/showcase-20261110/diag-terico-v8-green.png')
# side-by-side: sheet figure region vs cutout, matched height
fig = sheet.crop((int(W*0.295), int(H*0.210), int(W*0.630), int(H*0.912)))
fig_r = fig.resize((int(fig.width * 700 / fig.height), 700))
cut_r = green.convert('RGB').resize((int(res.width * 700 / res.height), 700))
combo = Image.new('RGB', (fig_r.width + cut_r.width + 12, 700), (255, 255, 255))
combo.paste(fig_r, (0, 0)); combo.paste(cut_r, (fig_r.width + 12, 0))
combo.save(f'{DG}/work/showcase-20261110/cmp-terico-v8.png')
print('terico v8:', res.size, '| kept components:', len(keep))
