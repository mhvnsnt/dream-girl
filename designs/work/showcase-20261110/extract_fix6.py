from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
sheet = Image.open(f'{DG}/work/showcase-20261110/src/terico-v3.webp').convert('RGB')
W, H = sheet.size
# wider crop: his body touches NO edge now
crop = sheet.crop((int(W*0.145), int(H*0.17), int(W*0.555), int(H*0.855)))
rgb = np.array(crop).astype(int)
out = remove(crop, session=new_session('u2net'))
a = np.array(out)[:, :, 3].astype(int)
lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
ink = (lum < 160) & (~pink)
a = np.where(ink, 255, a)
a[:, :int(crop.width * 0.055)] = 0  # profile panel zone
filled = ndimage.binary_fill_holes(a > 40)
lab, n = ndimage.label(filled)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
main = int(np.argmax(sizes))
sil = lab == main
alpha = (sil * 255).astype(np.uint8)
alpha = ndimage.gaussian_filter(alpha.astype(float), 0.7)
arr = np.array(crop.convert('RGBA')); arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save(f'{DG}/cutout-terico.png')
print('terico silhouette', res.size)
bg = Image.new('RGB', (res.width + 40, res.height + 40), (216, 84, 140))
bg.paste(res, (20, 20), res)
bg.save(f'{DG}/work/showcase-20261110/check-terico-dark.png')

# BOOCHIE: kill the paper pocket (bottom-left) + the text fragment
b = Image.open(f'{DG}/cutout-boochie.png').convert('RGBA')
ba = np.array(b)
h, w = ba.shape[:2]
ba[int(h*0.60):, 0:int(w*0.165), 3] = 0                    # paper pocket block
ba[int(h*0.555):int(h*0.615), 0:int(w*0.105), 3] = 0       # text fragment
outb = Image.fromarray(ba).crop(Image.fromarray(ba).getbbox())
outb.save(f'{DG}/cutout-boochie.png')
print('boochie pocket-cleaned', outb.size)
bg = Image.new('RGB', (outb.width + 40, outb.height + 40), (216, 84, 140))
bg.paste(outb, (20, 20), outb)
bg.save(f'{DG}/work/showcase-20261110/check-boochie-dark.png')
