from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
sheet = Image.open('/home/hatch/workspace/dream-girl/designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp').convert('RGB')
W, H = sheet.size
sess = new_session('u2net')
# body pass (same crop as fig8)
bx0, by0, bx1, by1 = int(W*0.01), int(H*0.12), int(W*0.42), int(H*0.74)
body_crop = sheet.crop((bx0, by0, bx1, by1))
bout = remove(body_crop, session=sess)
ba = np.array(bout)[:, :, 3]
lab, n = ndimage.label(ba > 40)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
keep = int(np.argmax(sizes))
body_alpha = np.where(lab == keep, ba, 0).astype(np.uint8)
body = np.array(bout); body[:, :, 3] = body_alpha
body_img = Image.fromarray(body)
# tablet pass: its own tight crop so u2net treats it as THE subject
tx0, ty0, tx1, ty1 = int(W*0.265), int(H*0.345), int(W*0.415), int(H*0.545)
tab_crop = sheet.crop((tx0, ty0, tx1, ty1))
tout = remove(tab_crop, session=sess)
ta = np.array(tout)[:, :, 3]
lab2, n2 = ndimage.label(ta > 40)
sizes2 = np.bincount(lab2.ravel()); sizes2[0] = 0
keep2 = int(np.argmax(sizes2))
tab_alpha = np.where(lab2 == keep2, ta, 0).astype(np.uint8)
tab = np.array(tout); tab[:, :, 3] = tab_alpha
tab_img = Image.fromarray(tab)
# composite tablet OVER body in body-crop coordinates
canvas = body_img.copy()
canvas.alpha_composite(tab_img, (tx0 - bx0, ty0 - by0))
# clear the grey tape smear zone: far-left band, mid heights (verified empty of her there)
arr = np.array(canvas)
h, w = arr.shape[:2]
zone = arr[int(h*0.38):int(h*0.70), 0:int(w*0.085), 3]
zone[:] = 0
arr[int(h*0.38):int(h*0.70), 0:int(w*0.085), 3] = zone
canvas = Image.fromarray(arr)
res = canvas.crop(canvas.getbbox())
res.save('/home/hatch/workspace/dream-girl/designs/tammy-figure-cutout-v2-tablet.png')
bg = Image.new('RGB', res.size, (255, 180, 210)); bg.paste(res, (0, 0), res)
bg.save('/home/hatch/workspace/_dreamgirl-cover-20261110/cutout_check7.png')
print('tablet comp size:', sizes2[keep2], 'final cutout:', res.size)
