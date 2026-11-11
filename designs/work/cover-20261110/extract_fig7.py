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
print('full cutout:', full.size)
cut = int(full.height * 0.695)   # parent eye-read of check1: sheet band starts ~70.6%
res = full.crop((0, 0, full.width, cut)).crop(full.crop((0, 0, full.width, cut)).getbbox())
res.save('/home/hatch/workspace/dream-girl/designs/tammy-figure-cutout-v1.png')
bg = Image.new('RGB', res.size, (255, 180, 210)); bg.paste(res, (0, 0), res)
bg.save('/home/hatch/workspace/_dreamgirl-cover-20261110/cutout_check5.png')
print('final cutout:', res.size)
