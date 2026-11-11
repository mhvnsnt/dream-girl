from rembg import remove, new_session
from PIL import Image
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
WK = f'{DG}/work/showcase-20261110/fills'
sess = new_session('u2net')
src = Image.open(f'{WK}/media-generation-spirits-gen-0-3c8c7b1d-b6de-4081-ae6c-33f763680631.webp').convert('RGB')
W, H = src.size
halves = {'spirit-blue2': (0, 0, W // 2, H), 'spirit-red2': (W // 2, 0, W, H)}
for name, box in halves.items():
    im = src.crop(box)
    rgb = np.array(im).astype(int)
    a = np.array(remove(im, session=sess))[:, :, 3].astype(int)
    lum = 0.299*rgb[:,:,0] + 0.587*rgb[:,:,1] + 0.114*rgb[:,:,2]
    # ink-force: saturated blue or red linework is figure, not pink paper
    blue_ink = (rgb[:,:,2] - rgb[:,:,0] > 25) & (lum < 225)
    red_ink = (rgb[:,:,0] - rgb[:,:,2] > 45) & (lum < 215)
    a = np.where(blue_ink | red_ink, np.maximum(a, 235), a)
    # alpha ramp: wispy tendrils stay translucent like spectral flame
    af = a.astype(float)
    soft = np.where(af > 40, 90 + 165 * np.clip((af - 40) / 215.0, 0, 1), 0)
    sil = soft > 40
    lab, n = ndimage.label(sil)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    main = int(np.argmax(sizes))
    dil = ndimage.binary_dilation(lab == main, iterations=6)
    keep = [main] + [i for i in range(1, n+1) if i != main and sizes[i] > 120 and (lab[dil] == i).any()]
    soft = np.where(np.isin(lab, keep), soft, 0)
    ys, xs = np.where(soft > 40)
    rgba = np.dstack([rgb, soft]).astype(np.uint8)
    out = Image.fromarray(rgba[ys.min():ys.max()+1, xs.min():xs.max()+1], 'RGBA')
    out.save(f'{WK}/{name}.png')
    for bgc, tag in [((0,176,0), 'green'), ((252,205,226), 'pink')]:
        g = Image.new('RGB', out.size, bgc); g.paste(out, (0,0), out); g.save(f'{WK}/proof-{name}-{tag}.png')
    print(name, out.size)
