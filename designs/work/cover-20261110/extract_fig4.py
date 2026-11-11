from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
src = Image.open('/home/hatch/workspace/_dreamgirl-cover-20261110/tammy_fig_tight.png').convert('RGB')
g = np.array(src.convert('L'))
h, w = g.shape
# find the sheet's horizontal panel border in the lower half: rows mostly dark
darkrow = (g < 90).mean(axis=1)
cands = [y for y in range(int(h*0.55), int(h*0.85)) if darkrow[y] > 0.55]
cut = cands[0] - 4 if cands else int(h*0.72)
print('panel border at', cands[0] if cands else None, '-> crop height', cut)
src = src.crop((0, 0, w, cut))
session = new_session('u2net')
out = remove(src, session=session)
a = np.array(out)[:, :, 3]
lab, n = ndimage.label(a > 40)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
keep = int(np.argmax(sizes))
alpha = np.where(lab == keep, a, 0).astype(np.uint8)
arr = np.array(out); arr[:, :, 3] = alpha
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save('/home/hatch/workspace/dream-girl/designs/tammy-figure-cutout-v1.png')
bg = Image.new('RGB', res.size, (255, 180, 210)); bg.paste(res, (0, 0), res)
bg.save('/home/hatch/workspace/_dreamgirl-cover-20261110/cutout_check2.png')
print('components:', n, 'cutout:', res.size)
