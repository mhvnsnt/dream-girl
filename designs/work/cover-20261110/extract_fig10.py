from rembg import remove, new_session
from PIL import Image, ImageDraw
import numpy as np
from scipy import ndimage
sheet = Image.open('/home/hatch/workspace/dream-girl/designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp').convert('RGB')
W, H = sheet.size
sess = new_session('u2net')
bx0, by0, bx1, by1 = int(W*0.01), int(H*0.12), int(W*0.42), int(H*0.74)
body_crop = sheet.crop((bx0, by0, bx1, by1))
bout = remove(body_crop, session=sess)
ba = np.array(bout)[:, :, 3]
lab, n = ndimage.label(ba > 40)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
keep = int(np.argmax(sizes))
body_alpha = np.where(lab == keep, ba, 0).astype(np.uint8)
body = np.array(bout); body[:, :, 3] = body_alpha
canvas = Image.fromarray(body)
cw, ch = canvas.size
# tablet: hand-read quadrilateral in sheet fractions -> canvas coords
quad_frac = [(0.283, 0.362), (0.410, 0.385), (0.396, 0.522), (0.270, 0.497)]
quad = [(x * W - bx0, y * H - by0) for (x, y) in quad_frac]
mask = Image.new('L', (cw, ch), 0)
ImageDraw.Draw(mask).polygon(quad, fill=255)
src_crop = body_crop.convert('RGBA')
canvas.paste(src_crop, (0, 0), mask)
# smear cleanup: erosion-open on the union alpha to sever thin bridges
arr = np.array(canvas)
m = arr[:, :, 3] > 40
er = ndimage.binary_erosion(m, iterations=2)
lab2, n2 = ndimage.label(er)
sizes2 = np.bincount(lab2.ravel()); sizes2[0] = 0
keep2 = int(np.argmax(sizes2))
core = lab2 == keep2
dil = ndimage.binary_dilation(core, iterations=2)
final_mask = dil & m
arr[:, :, 3] = np.where(final_mask, arr[:, :, 3], 0).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save('/home/hatch/workspace/dream-girl/designs/tammy-figure-cutout-v2-tablet.png')
bg = Image.new('RGB', res.size, (255, 180, 210)); bg.paste(res, (0, 0), res)
bg.save('/home/hatch/workspace/_dreamgirl-cover-20261110/cutout_check8.png')
print('final cutout:', res.size)
