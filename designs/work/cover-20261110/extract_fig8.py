from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
sheet = Image.open('/home/hatch/workspace/dream-girl/designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp').convert('RGB')
W, H = sheet.size
# FULL main figure incl. tablet: x 1%->42%, y 12%->74% (stops above hair-studies panel)
crop = sheet.crop((int(W*0.01), int(H*0.12), int(W*0.42), int(H*0.74)))
crop.save('/home/hatch/workspace/_dreamgirl-cover-20261110/tammy_fig_tablet_crop.png')
out = remove(crop, session=new_session('u2net'))
a = np.array(out)[:, :, 3]
lab, n = ndimage.label(a > 40)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
order = np.argsort(sizes)[::-1]
keep_ids = [order[0]] + [i for i in order[1:] if sizes[i] > 0.02 * sizes[order[0]]]
alpha = np.where(np.isin(lab, keep_ids), a, 0).astype(np.uint8)
arr = np.array(out); arr[:, :, 3] = alpha
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save('/home/hatch/workspace/dream-girl/designs/tammy-figure-cutout-v2-tablet.png')
bg = Image.new('RGB', res.size, (255, 180, 210)); bg.paste(res, (0, 0), res)
bg.save('/home/hatch/workspace/_dreamgirl-cover-20261110/cutout_check6.png')
print('components kept:', keep_ids, 'sizes:', [int(sizes[i]) for i in keep_ids], 'cutout:', res.size)
