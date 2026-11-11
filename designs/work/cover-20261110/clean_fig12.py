from PIL import Image
import numpy as np
p = '/home/hatch/workspace/dream-girl/designs/tammy-figure-cutout-v2-tablet.png'
img = Image.open(p).convert('RGBA')
arr = np.array(img)
h, w = arr.shape[:2]
R, G, B, A = arr[:, :, 0].astype(int), arr[:, :, 1].astype(int), arr[:, :, 2].astype(int), arr[:, :, 3]
paper = (R > 200) & (G > 170) & ((R - B) > 25) & (A > 40)
# tablet edges in cutout fractions (eye-measured from check11)
TL = (0.79 * w, 0.345 * h); TR = (0.995 * w, 0.375 * h)
BL = (0.645 * w, 0.605 * h); BR = (0.885 * w, 0.635 * h)
ys, xs = np.mgrid[0:h, 0:w]
def line_y(p0, p1, x):
    return p0[1] + (p1[1] - p0[1]) * (x - p0[0]) / max(1, (p1[0] - p0[0]))
top_y = line_y(TL, TR, xs)
bot_y = line_y(BL, BR, xs)
zone = (xs > 0.60 * w) & ((ys < top_y - 4) | (ys > bot_y + 4))
kill = paper & zone
arr[:, :, 3] = np.where(kill, 0, arr[:, :, 3]).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save(p)
bg = Image.new('RGB', res.size, (255, 180, 210)); bg.paste(res, (0, 0), res)
bg.save('/home/hatch/workspace/_dreamgirl-cover-20261110/cutout_check12.png')
print('killed px:', int(kill.sum()), 'final:', res.size)
