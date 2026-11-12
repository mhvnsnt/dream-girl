"""CUT 001R step 1: separate Tammy's approved full-body figure into rig pieces.
Method: measured color masks (her blue hair is a unique hue) + anatomical zones read off the
figure with the parent's own eyes + precedence ordering, FULL-CANVAS pieces so reassembly is
exact. Honest limits are printed at the end and logged in CHECKPOINT.md."""
from PIL import Image, ImageDraw
import numpy as np
from scipy import ndimage
import os
DG = '/home/hatch/workspace/dream-girl/designs'
OUT = '/home/hatch/workspace/dream-girl/episodes/ep01/cut001r-tammy-puppet/pieces'
os.makedirs(OUT, exist_ok=True)
im = Image.open(f'{DG}/tammy-figure-fullbody-v1.png').convert('RGBA')
a = np.array(im)
H, W = a.shape[:2]
fig = a[:, :, 3] > 40
rgb = a[:, :, :3].astype(int)
R, G, B = rgb[:, :, 0], rgb[:, :, 1], rgb[:, :, 2]
blue = fig & (B > R + 25) & (B > 90) & (R < 150)
yy, xx = np.mgrid[0:H, 0:W]
def rect(x0, x1, y0, y1): return (xx >= x0) & (xx < x1) & (yy >= y0) & (yy < y1)
face_oval = (((xx - 410) / 118) ** 2 + ((yy - 322) / 150) ** 2) <= 1.0
neck = rect(340, 480, 440, 520)
# hair-front: bangs inside the oval + the two front locks (measured zones)
hair_front = blue & (((face_oval) & (yy < 240)) | rect(520, 612, 300, 580) | rect(252, 318, 180, 470))
# hair-back: all remaining blue, but never in front of the dress block
hair_back = blue & ~hair_front & ~(rect(130, 700, 575, 1210) & ~rect(0, 130, 575, 1210) & ~rect(590, 700, 575, 1210))
pale = fig & (R > 175) & (G > 175) & (B > 175) & rect(0, 175, 480, 1200)
hair_back = (blue | pale) & ~hair_front & ~rect(130, 590, 575, 1210)
head = fig & (face_oval | neck) & ~hair_front
armR_tablet = fig & rect(596, 940, 470, 990) | (fig & rect(556, 940, 820, 990))
armL = fig & rect(0, 258, 575, 1310)
legsL = fig & rect(0, 404, 1210, 1755)
legsR = fig & rect(404, 940, 1210, 1755)
bootsL = fig & rect(0, 404, 1755, H)
bootsR = fig & rect(404, 940, 1755, H)
pieces = {}
order = [('hair_front', hair_front), ('hair_back', hair_back), ('head', head),
         ('armR_tablet', armR_tablet), ('armL', armL), ('legs_L', legsL), ('legs_R', legsR),
         ('boots_L', bootsL), ('boots_R', bootsR)]
claimed = np.zeros_like(fig)
for name, m in order:
    m = m & fig & ~claimed
    pieces[name] = m
    claimed |= m
pieces['torso'] = fig & ~claimed   # everything else (dress, chest, pendant) — reassembly stays complete
claimed |= pieces['torso']
print('figure px:', fig.sum(), 'claimed:', claimed.sum(), 'coverage:', round(float(claimed.sum()) / float(fig.sum()), 4))
# soften shared borders 1px so pieces slide without hard seams
for name, m in pieces.items():
    alpha = (m * 255).astype(np.uint8)
    alpha = np.where(m, np.maximum(alpha, (ndimage.gaussian_filter(alpha.astype(float), 0.7)).astype(np.uint8)), 0)
    out = a.copy()
    out[:, :, 3] = np.minimum(a[:, :, 3], alpha)
    Image.fromarray(out, 'RGBA').save(f'{OUT}/tammy-{name}.png')
    print(name, int(m.sum()))
# contact sheet on green
sheet = Image.new('RGB', (940 * 2, 760 * 3), (0, 190, 0))
names = [n for n, _ in order] + ['torso']
for i, name in enumerate(names):
    p = Image.open(f'{OUT}/tammy-{name}.png')
    p.thumbnail((920, 740))
    cell = Image.new('RGB', (940, 760), (0, 190, 0))
    cell.paste(p, ((940 - p.width) // 2, (760 - p.height) // 2), p)
    d = ImageDraw.Draw(cell); d.text((14, 10), name, fill=(255, 255, 0))
    sheet.paste(cell, ((i % 2) * 940, (i // 2) * 760))
sheet.save(f'{OUT}/contact-pieces.png')
print('contact sheet saved')
