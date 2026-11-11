from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
src = Image.open('/home/hatch/workspace/_dreamgirl-cover-20261110/tammy_fig_tight.png').convert('RGB')
g = np.array(src.convert('L'))
h, w = g.shape
dark = g < 90
outer = np.concatenate([dark[:, :int(w*0.08)], dark[:, int(w*0.92):]], axis=1)
outerfrac = outer.mean(axis=1)
cands = [y for y in range(int(h*0.5), int(h*0.9)) if outerfrac[y] > 0.45]
print('outer-band dark rows (frame candidates):', cands[:20], '... total', len(cands))
cut = (cands[0] - 4) if cands else int(h * 0.72)
print('crop height:', cut)
src2 = src.crop((0, 0, w, cut))
out = remove(src2, session=new_session('u2net'))
a = np.array(out)[:, :, 3]
lab, n = ndimage.label(a > 40)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
keep = int(np.argmax(sizes))
alpha = np.where(lab == keep, a, 0).astype(np.uint8)
arr = np.array(out); arr[:, :, 3] = alpha
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save('/home/hatch/workspace/dream-girl/designs/tammy-figure-cutout-v1.png')
bg = Image.new('RGB', res.size, (255, 180, 210)); bg.paste(res, (0, 0), res)
bg.save('/home/hatch/workspace/_dreamgirl-cover-20261110/cutout_check4.png')
print('components:', n, 'final cutout:', res.size)
