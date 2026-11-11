from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
sheet = Image.open(f'{DG}/media-generation-quezada-character-sheet-v1-0-2cb9ada8-eafd-4ffe-928b-39df2d2a9249.webp').convert('RGB')
W, H = sheet.size
crop = sheet.crop((0, int(H*0.05), int(W*0.60), int(H*0.97)))  # window now starts at sheet x=0: his full arm
out = remove(crop, session=new_session('u2net'))
arr = np.array(out)
a = arr[:, :, 3].astype(int)
sil = a > 40
lab, n = ndimage.label(sil)
sizes = np.bincount(lab.ravel()); sizes[0] = 0
order = np.argsort(-sizes)
keep = [order[0]] + [i for i in order[1:] if sizes[i] > 0.015 * sizes[order[0]]]
arr[:, :, 3] = np.where(np.isin(lab, keep), a, 0).astype(np.uint8)
res = Image.fromarray(arr).crop(Image.fromarray(arr).getbbox())
res.save(f'{DG}/cutout-quezada.png')
print('quezada full-arm extract:', res.size)
dark = Image.new('RGBA', res.size, (14, 52, 28, 255)); dark.alpha_composite(res, (0, 0))
dark.convert('RGB').save(f'{DG}/work/showcase-20261110/diag-quezada-full-dark.png')
