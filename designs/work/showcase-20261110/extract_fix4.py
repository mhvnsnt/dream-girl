from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage

DG = '/home/hatch/workspace/dream-girl/designs'
sess = new_session('u2net')

# --- TERICO: wide-enough crop, kill the panel-border strip first, fill, largest
sheet = Image.open(f'{DG}/work/showcase-20261110/src/terico-v3.webp').convert('RGB')
W, H = sheet.size
crop = sheet.crop((int(W*0.15), int(H*0.175), int(W*0.535), int(H*0.85)))
rgb = np.array(crop).astype(int)
out = remove(crop, session=sess)
a = np.array(out)[:, :, 3].astype(int)
lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
ink = (lum < 160) & (~pink)
a = np.where(ink, 255, a)
a[:, :int(crop.width * 0.03)] = 0  # profile-panel border strip
m = ndimage.binary_fill_holes(a > 40)
lab, n = ndimage.label(m)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
keep = int(np.argmax(sizes))
final = lab == keep
alpha = np.where(final, np.maximum(a, 210), 0).astype(np.uint8)
alpha = ndimage.gaussian_filter(alpha.astype(float), 0.8)
arr = np.array(crop.convert('RGBA')); arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save(f'{DG}/cutout-terico.png')
print('terico', res.size)

# --- BOOCHIE: rerun fix3 recipe + exclusion zone (motif box / role text)
sheet = Image.open(f'{DG}/media-generation-boochie-character-sheet-v1-0-64d2a305-9985-4727-8fea-4cccb074c89e.webp').convert('RGB')
W, H = sheet.size
crop = sheet.crop((int(W*0.49), int(H*0.06), int(W*0.995), int(H*0.92)))
rgb = np.array(crop).astype(int)
out = remove(crop, session=sess)
a = np.array(out)[:, :, 3].astype(int)
lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
ink = (lum < 160) & (~pink)
a = np.where(ink, 255, a)
m = a > 40
lab, n = ndimage.label(m)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
keep = int(np.argmax(sizes))
final = lab == keep
alpha = np.where(final, np.maximum(a, 160), 0).astype(np.uint8)
zx, zy = int(crop.width * 0.115), int(crop.height * 0.599)
alpha[zy:, :zx] = 0  # motif-study box + role text zone (his body never reaches it)
alpha = ndimage.gaussian_filter(alpha.astype(float), 0.8)
arr = np.array(crop.convert('RGBA')); arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save(f'{DG}/cutout-boochie.png')
print('boochie', res.size)

# --- JANAE: coverage-based bottom trim
j = Image.open(f'{DG}/cutout-janae.png').convert('RGBA')
ja = np.array(j)[:, :, 3]
frac = (ja > 200).mean(axis=1)
heavy = np.where(frac > 0.45)[0]
cut = int(heavy.max()) + 3
j.crop((0, 0, j.width, cut)).save(f'{DG}/cutout-janae.png')
print('janae trimmed at', cut, 'of', j.height)
