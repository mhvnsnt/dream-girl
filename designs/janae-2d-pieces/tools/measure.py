import numpy as np
from PIL import Image
import sys

def measure(path, bg, thresh=40, bands=None):
    im = np.asarray(Image.open(path).convert('RGB')).astype(int)
    d = np.abs(im - np.array(bg)).sum(axis=2)
    mask = d > thresh
    H, W = mask.shape
    print(f"{path}: {W}x{H} bg={bg}")
    # column profile: fraction of non-bg pixels per column, turnaround row only
    for name,(y0,y1) in (bands or {}).items():
        sub = mask[y0:y1]
        col = sub.mean(axis=0)
        # find contiguous runs where col>0.02
        runs=[]; s=None
        for x,v in enumerate(col):
            if v>0.02 and s is None: s=x
            elif v<=0.02 and s is not None: runs.append((s,x-1)); s=None
        if s is not None: runs.append((s,W-1))
        runs=[r for r in runs if r[1]-r[0]>15]
        print(f"  {name} y{y0}-{y1} col-runs: {runs}")
        # row profile within each run
        for (x0,x1) in runs:
            rsub = mask[y0:y1, x0:x1+1]
            row = rsub.mean(axis=1)
            ys = np.where(row>0.02)[0]
            if len(ys): print(f"    x{x0}-{x1}: y {y0+ys[0]}-{y0+ys[-1]} (h {ys[-1]-ys[0]+1})")
    return mask

# full sheet pink bg sample: top-left corner area
im = Image.open('/home/hatch/workspace/dream-girl/designs/janae-basebody-full-sheet-v1.jpg').convert('RGB')
print("full-sheet corner px:", im.getpixel((10,10)), im.getpixel((1024,900)), im.getpixel((100,1500)))
measure('/home/hatch/workspace/dream-girl/designs/janae-basebody-full-sheet-v1.jpg', (243,201,205),
        bands={'turnaround':(100,920),'panels':(1000,1520)})
im2 = Image.open('/home/hatch/workspace/dream-girl/designs/janae-sheet-blackzip-v1.jpg').convert('RGB')
print("blackzip corner px:", im2.getpixel((10,10)), im2.getpixel((1000,850)))
measure('/home/hatch/workspace/dream-girl/designs/janae-sheet-blackzip-v1.jpg', (246,240,232),
        bands={'turnaround':(120,830),'panels':(880,1420)})
