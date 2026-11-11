from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
src = Image.open(f'{DG}/work/showcase-20261110/media-generation-terico-expansion-0-29c28b7b-5750-4f57-a958-6f342d147c06.webp').convert('RGB')
rgb = np.array(src).astype(int)
sess = new_session('u2net')
out = remove(src, session=sess)
a = np.array(out)[:, :, 3].astype(int)
lum = (0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2])
pink = (rgb[:, :, 0] - rgb[:, :, 2]) > 50
ink = (lum < 185) & (~pink)
a = np.where(ink, 255, a)
sil = a > 40
lab, n = ndimage.label(sil)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
main = int(np.argmax(sizes))
dil = ndimage.binary_dilation(lab == main, iterations=6)
keep = [main] + [i for i in range(1, n + 1) if i != main and sizes[i] > 250 and (lab[dil] == i).any()]
a = np.where(np.isin(lab, keep), a, 0)
# fill ONLY fully-enclosed holes, and only small ones (the light-jeans patch
# inside his thigh). The big pink gaps beside his legs are background, not holes.
sil2 = a > 40
filled = ndimage.binary_fill_holes(sil2)
holes = filled & (~sil2)
hlab, hn = ndimage.label(holes)
hsizes = np.bincount(hlab.ravel()); hsizes[0] = 0
small = [i for i in range(1, hn + 1) if 0 < hsizes[i] < 0.01 * a.size]
a = np.where(np.isin(hlab, small), 255, a)
print('holes filled:', [(i, int(hsizes[i])) for i in small], '| holes skipped:', hn - len(small))
# The editor's stray corner glyph is CONNECTED to the figure by the rembg halo
# (row scans: at y=0.99H the mask runs x 0-0.12W = pure glyph stroke, figure
# starts at 0.56W). It lives left of x=0.15W and below y=0.955H; the shoe's toe
# stays right of 0.20W that deep. Erase that corner rectangle outright.
Hg, Wg = a.shape
a[int(Hg*0.955):, :int(Wg*0.15)] = 0
print('corner rectangle erased')
arr = np.array(src.convert('RGBA')); arr[:, :, 3] = np.clip(a, 0, 255).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save(f'{DG}/cutout-terico.png')
green = Image.new('RGBA', res.size, (20, 90, 40, 255)); green.alpha_composite(res, (0, 0))
green.convert('RGB').save(f'{DG}/work/showcase-20261110/diag-terico-expanded-green.png')
print('terico expanded cutout:', res.size)
