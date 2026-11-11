from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
src = Image.open('/home/hatch/workspace/_dreamgirl-cover-20261110/tammy_fig_tight.png').convert('RGB')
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
print('components:', n, 'cutout:', res.size)
