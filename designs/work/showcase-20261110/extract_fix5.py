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
a = np.where(ink, 255, a)
a[:, :15] = 0
m = ndimage.binary_fill_holes(a > 40)
lab, n = ndimage.label(m)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
main = int(np.argmax(sizes))
ys, xs = np.where(lab == main)
mx0, mx1, my0, my1 = xs.min(), xs.max(), ys.min(), ys.max()
keep = [main]
for i in range(1, n + 1):
    if i == main or sizes[i] < 15000:
        continue
    ys, xs = np.where(lab == i)
    xov = max(0, min(xs.max(), mx1) - max(xs.min(), mx0))
    yov = max(0, min(ys.max(), my1) - max(ys.min(), my0))
    if xov > 0.25 * (xs.max() - xs.min()) and yov > 0.4 * (ys.max() - ys.min()):
        keep.append(i)
        print('union comp', i, sizes[i])
final = np.isin(lab, keep)
alpha = np.where(final, np.maximum(a, 210), 0).astype(np.uint8)
alpha = ndimage.gaussian_filter(alpha.astype(float), 0.8)
arr = np.array(crop.convert('RGBA')); arr[:, :, 3] = np.clip(alpha, 0, 255).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save(f'{DG}/cutout-terico.png')
print('terico final', res.size)

# BOOCHIE: surgical junk rects on the existing cutout
b = Image.open(f'{DG}/cutout-boochie.png').convert('RGBA')
ba = np.array(b)
h, w = ba.shape[:2]
ba[int(h*0.44):int(h*0.56), 0:int(w*0.078), 3] = 0        # role-text fragment, mid-left
ba[int(h*0.66):, int(w*0.072):int(w*0.108), 3] = 0         # motif-box border sliver, bottom-left
outb = Image.fromarray(ba).crop(Image.fromarray(ba).getbbox())
outb.save(f'{DG}/cutout-boochie.png')
print('boochie cleaned', outb.size)
