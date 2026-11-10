from rembg import remove, new_session
from PIL import Image, ImageDraw
import numpy as np
from scipy import ndimage
sheet = Image.open('/home/hatch/workspace/dream-girl/designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp').convert('RGB')
W, H = sheet.size
bx0, by0 = int(W*0.01), int(H*0.12)
crop = sheet.crop((bx0, by0, int(W*0.53), int(H*0.76)))
out = remove(crop, session=new_session('u2net'))
a = np.array(out)[:, :, 3]
lab, n = ndimage.label(a > 40)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
order = np.argsort(sizes)[::-1]
keep_ids = [order[0]] + [i for i in order[1:] if sizes[i] > 0.015 * sizes[order[0]]]
alpha = np.where(np.isin(lab, keep_ids), a, 0).astype(np.uint8)
arr = np.array(out); arr[:, :, 3] = alpha
canvas = Image.fromarray(arr)
cw, ch = canvas.size
poly_frac = [(0.374, 0.396), (0.518, 0.428), (0.518, 0.585), (0.479, 0.567),
             (0.414, 0.582), (0.360, 0.578), (0.330, 0.540)]
poly = [(x * W - bx0, y * H - by0) for (x, y) in poly_frac]
mask = Image.new('L', (cw, ch), 0)
ImageDraw.Draw(mask).polygon(poly, fill=255)
canvas.paste(crop.convert('RGBA'), (0, 0), mask)
res = canvas.crop(canvas.getbbox())
res.save('/home/hatch/workspace/dream-girl/designs/tammy-figure-cutout-v2-tablet.png')
bg = Image.new('RGB', res.size, (255, 180, 210)); bg.paste(res, (0, 0), res)
bg.save('/home/hatch/workspace/_dreamgirl-cover-20261110/cutout_check11.png')
print('kept comps:', [(int(i), int(sizes[i])) for i in keep_ids], 'final cutout:', res.size)
