"""Wardrobe sheets 1-4: extract the 03 SEPARATED RIG PIECES panel per sheet.
Panel region (same Gemini layout as W1, verified visually on W1): x 1225-2010, y 640-1130
of the 2048x1143 sheet. Background-distance keying (sheet bg = pale beige, sampled per sheet),
components kept, tight crops saved per wardrobe + inventory printed."""
from PIL import Image
import numpy as np, os
from scipy import ndimage
SHEETS = {
 'wardrobe1': 'tammy-wardrobe1-blackhair-horrorbikini-OWNER-20261111.jpg',
 'wardrobe2': 'tammy-wardrobe2-platinum-pinkbikini-OWNER-20261111.jpg',
 'wardrobe3': 'tammy-wardrobe3-pinkhair-bunnyhat-OWNER-20261111.jpg',
 'wardrobe4': 'tammy-wardrobe4-blondefro-croptee-OWNER-20261111.jpg',
}
X0, Y0, X1, Y1 = 1225, 640, 2010, 1130
for wname, fn in SHEETS.items():
    src = Image.open(f'/home/hatch/workspace/dream-girl/designs/{fn}').convert('RGB')
    a = np.array(src).astype(float)
    bg = np.median(a[20:60, 20:120].reshape(-1, 3), axis=0)
    crop = a[Y0:Y1, X0:X1]
    dist = np.abs(crop - bg).max(axis=2)
    alpha = np.clip((dist - 14) / 26.0, 0, 1) * 255
    out = np.dstack([crop, alpha]).astype(np.uint8)
    m = alpha > 110
    lab, n = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, n + 1)) if n else []
    os.makedirs(f'wardrobes/{wname}', exist_ok=True)
    kept = []
    for i, s in enumerate(sizes):
        if s < 700: continue
        mm = lab == i + 1
        ys, xs = np.where(mm)
        comp = np.zeros_like(out); comp[mm] = out[mm]
        comp = comp[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
        Image.fromarray(comp, 'RGBA').save(f'wardrobes/{wname}/piece_{i:02d}.png')
        kept.append((i, int(s), (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max()))))
    print(wname, 'bg', bg.round(0), 'pieces kept:', len(kept))
    for k in kept: print('   ', k)
