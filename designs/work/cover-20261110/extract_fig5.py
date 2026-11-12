from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
src = Image.open('/home/hatch/workspace/_dreamgirl-cover-20261110/tammy_fig_tight.png').convert('RGB')
out = remove(src, session=new_session('u2net'))
a = np.array(out)[:, :, 3]
lab, n = ndimage.label(a > 40)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
keep = int(np.argmax(sizes))
alpha = np.where(lab == keep, a, 0).astype(np.uint8)
arr = np.array(out); arr[:, :, 3] = alpha
full = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
fa = np.array(full)[:, :, 3]
h, w = fa.shape
widthfrac = (fa > 40).mean(axis=1)
# panel = sustained near-full-width alpha block in the lower third
cut = h
run = 0
for y in range(int(h * 0.5), h):
    if widthfrac[y] > 0.93:
        run += 1
        if run >= 8:
            cut = y - 7
            break
    else:
        run = 0
print('cutout', full.size, '-> panel cut at', cut)
res = full.crop((0, 0, w, cut))
res = res.crop(res.getbbox())
res.save('/home/hatch/workspace/dream-girl/designs/tammy-figure-cutout-v1.png')
bg = Image.new('RGB', res.size, (255, 180, 210)); bg.paste(res, (0, 0), res)
bg.save('/home/hatch/workspace/_dreamgirl-cover-20261110/cutout_check3.png')
print('final cutout:', res.size)
