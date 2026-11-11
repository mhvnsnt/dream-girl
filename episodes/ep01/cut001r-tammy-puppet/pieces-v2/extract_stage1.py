"""Stage 1: chroma-key the green sheets, split into connected components, inventory them.
Keying follows the DRAWN outlines (color segmentation) — no geometric masks anywhere."""
from PIL import Image
import numpy as np
from scipy import ndimage
import os, glob
GEN = 'gen'
OUT = 'comps'
os.makedirs(OUT, exist_ok=True)
sheets = {
    'A': 'media-generation-sheeta-headkit-0-e5ce3893-381d-4416-8052-68f4ce0bdfa8.webp',
    'B': 'media-generation-sheetb-hair-0-c1ca44a1-f918-40eb-a56e-a25543c1f419.webp',
    'C': 'media-generation-sheetc-torso-0-ad7c2672-1570-4a4b-b4b0-feb5cb5412bf.webp',
    'D': 'media-generation-sheetd-arms-0-2fa7cbd3-6d38-49eb-9340-712872dbe1a9.webp',
    'E': 'media-generation-sheete-legs-0-3c2d00fe-332e-4963-8156-9746cadcaf9b.webp',
    'F': 'media-generation-sheetf-mouths-0-0f523ff6-e2e1-42f9-b317-6746f8b27198.webp',
    'G': 'media-generation-sheetg-blink-rarm-0-4192db7e-d20a-48a2-96cc-0409d5beb189.webp',
}
def key_alpha(rgb):
    a = rgb.astype(float)
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    gs = G - (R + B) / 2.0
    alpha = np.clip((60 - gs) / 50.0, 0, 1) * 255
    # despill: clamp green to the max of R,B where any transparency or high green
    spill = (G > np.maximum(R, B)) & (gs > -20)
    G2 = np.where(spill, np.maximum(R, B), G)
    out = np.dstack([R, G2, B, alpha]).astype(np.uint8)
    return out
for tag, fn in sheets.items():
    im = Image.open(f'{GEN}/{fn}').convert('RGB')
    rgba = key_alpha(np.array(im))
    mask = rgba[:, :, 3] > 128
    lab, n = ndimage.label(mask)
    objs = ndimage.find_objects(lab)
    print(f'--- sheet {tag} size {im.size} components {n}')
    for i, sl in enumerate(objs):
        h = sl[0].stop - sl[0].start; w = sl[1].stop - sl[1].start
        area = int((lab[sl] == i + 1).sum())
        if area < 600: continue
        comp = np.zeros((h, w, 4), np.uint8)
        region = rgba[sl]
        m = lab[sl] == i + 1
        comp[m] = region[m]
        name = f'{tag}_c{i:02d}'
        Image.fromarray(comp, 'RGBA').save(f'{OUT}/{name}.png')
        print(f'{name}: bbox x{sl[1].start}-{sl[1].stop} y{sl[0].start}-{sl[0].stop} ({w}x{h}) area {area}')
print('done')
