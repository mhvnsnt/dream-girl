from rembg import remove, new_session
from PIL import Image, ImageDraw
import numpy as np
from scipy import ndimage
DG = '/home/hatch/workspace/dream-girl/designs'
WK = f'{DG}/work/showcase-20261110/fills'
import os; os.makedirs(WK, exist_ok=True)
sess = new_session('u2net')

def rembg_crop(src, box, out, ink_lum=None):
    im = Image.open(src).convert('RGB').crop(box)
    rgb = np.array(im).astype(int)
    a = np.array(remove(im, session=sess))[:, :, 3].astype(int)
    if ink_lum:
        lum = 0.299*rgb[:,:,0] + 0.587*rgb[:,:,1] + 0.114*rgb[:,:,2]
        pink = (rgb[:,:,0] - rgb[:,:,2]) > 50
        a = np.where((lum < ink_lum) & (~pink), 255, a)
    sil = a > 40
    lab, n = ndimage.label(sil)
    sizes = np.bincount(lab.ravel()); sizes[0] = 0
    main = int(np.argmax(sizes))
    dil = ndimage.binary_dilation(lab == main, iterations=5)
    keep = [main] + [i for i in range(1, n+1) if i != main and sizes[i] > 200 and (lab[dil] == i).any()]
    a = np.where(np.isin(lab, keep), a, 0)
    filled = ndimage.binary_fill_holes(a > 40)
    holes = filled & (~(a > 40))
    hlab, hn = ndimage.label(holes)
    hs = np.bincount(hlab.ravel()); hs[0] = 0
    small = [i for i in range(1, hn+1) if 0 < hs[i] < 0.01 * a.size]
    a = np.where(np.isin(hlab, small), 255, a)
    ys, xs = np.where(a > 40)
    rgba = np.dstack([rgb, a]).astype(np.uint8)
    out_im = Image.fromarray(rgba[ys.min():ys.max()+1, xs.min():xs.max()+1], 'RGBA')
    out_im.save(f'{WK}/{out}')
    # green proof
    g = Image.new('RGB', out_im.size, (0, 176, 0))
    g.paste(out_im, (0, 0), out_im)
    g.save(f'{WK}/proof-{out}')
    print(out, out_im.size)

# 1. Quezada spirits from ghvY8 (784x1168): blue left, red right (Quezada figure center excluded)
rembg_crop(f'{DG}/generated-art/ghvY8.jpg', (55, 95, 268, 1030), 'spirit-blue.png')
rembg_crop(f'{DG}/generated-art/ghvY8.jpg', (512, 10, 765, 1035), 'spirit-red.png')
# 2. Buckle STAR charm only from bPaZ3 (1168x784) - face excluded by crop
rembg_crop(f'{DG}/generated-art/bPaZ3.jpg', (448, 468, 728, 724), 'buckle-star.png')
# 3. Terico vinyl record - clean vector (no photo texture on the poster)
def vinyl():
    S = 480; im = Image.new('RGBA', (S, S), (0,0,0,0)); d = ImageDraw.Draw(im)
    d.ellipse([8,8,S-8,S-8], fill=(24,22,28,255), outline=(52,48,60,255), width=5)
    for r in (196, 168, 140):
        d.ellipse([S//2-r, S//2-r, S//2+r, S//2+r], outline=(66,62,78,255), width=3)
    d.ellipse([S//2-62, S//2-62, S//2+62, S//2+62], fill=(236,72,153,255), outline=(255,255,255,255), width=4)
    d.ellipse([S//2-11, S//2-11, S//2+11, S//2+11], fill=(255,255,255,255))
    im.save(f'{WK}/vinyl.png')
    g = Image.new('RGB', (S,S), (0,176,0)); g.paste(im, (0,0), im); g.save(f'{WK}/proof-vinyl.png')
    print('vinyl.png', im.size)
vinyl()
