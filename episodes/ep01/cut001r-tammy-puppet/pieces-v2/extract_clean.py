from PIL import Image
import numpy as np
from scipy import ndimage
import os
os.makedirs('comps-clean', exist_ok=True)
sheets = {
 'H': 'media-generation-sheeth-headkit-clean-0-73f23aa2-70a7-4ed9-a8d9-d8d51f7e32cb.webp',
 'I': 'media-generation-sheeti-body-clean-0-ed27c9d8-3e92-415e-a6ee-03e37fdd7dea.webp',
 'J': 'media-generation-sheetj-acc-clean-0-2f060bfb-68bd-410a-a50e-62921354477a.webp',
}
def key_alpha(rgb):
    a = rgb.astype(float)
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    gs = G - (R + B) / 2.0
    alpha = np.clip((60 - gs) / 50.0, 0, 1) * 255
    spill = (G > np.maximum(R, B)) & (gs > -20)
    G2 = np.where(spill, np.maximum(R, B), G)
    return np.dstack([R, G2, B, alpha]).astype(np.uint8)
for tag, fn in sheets.items():
    im = Image.open(f'gen/{fn}').convert('RGB')
    rgba = key_alpha(np.array(im))
    mask = rgba[:, :, 3] > 128
    lab, n = ndimage.label(mask)
    objs = ndimage.find_objects(lab)
    print(f'--- sheet {tag} {im.size} comps {n}')
    for i, sl in enumerate(objs):
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        area = int((lab[sl] == i + 1).sum())
        if area < 500: continue
        comp = np.zeros((h, w, 4), np.uint8)
        reg = rgba[sl]; m = lab[sl] == i + 1
        comp[m] = reg[m]
        Image.fromarray(comp, 'RGBA').save(f'comps-clean/{tag}_c{i:02d}.png')
        print(f'{tag}_c{i:02d}: x{sl[1].start}-{sl[1].stop} y{sl[0].start}-{sl[0].stop} ({w}x{h}) area {area}')
