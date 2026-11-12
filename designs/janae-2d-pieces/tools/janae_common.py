"""Shared helpers for Janae cutters (import-safe: no top-level work)."""
import os, hashlib
import numpy as np
from PIL import Image

W = os.path.expanduser('~/workspace/_cast-basebodies-20261112/janae-2d')
DG = os.path.expanduser('~/workspace/dream-girl/designs')
OUT = os.path.join(W, 'pieces'); CL = os.path.join(W, 'clothing')
HAIR = os.path.join(OUT, 'hair'); PROP = os.path.join(W, 'props')

try:
    from scipy import ndimage as ndi
    HAVE_SCIPY = True
except ImportError:
    HAVE_SCIPY = False

def load(p):
    return np.asarray(Image.open(p).convert('RGB')).astype(int)

def despeckle(mask, min_area=40):
    """Remove small isolated components; keep main masses."""
    if not HAVE_SCIPY:
        return mask
    lab, n = ndi.label(mask)
    if n == 0:
        return mask
    sizes = ndi.sum(mask, lab, range(1, n+1))
    keep = np.zeros_like(mask)
    for i, s in enumerate(sizes, start=1):
        if s >= min_area:
            keep |= (lab == i)
    return keep

def key_bg(arr, box, bg, thresh=45):
    x0,y0,x1,y1 = box
    crop = arr[y0:y1, x0:x1]
    d = np.abs(crop - np.array(bg)).sum(axis=2)
    m = despeckle(d > thresh)
    rgba = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    rgba[..., :3] = crop.astype(np.uint8)
    rgba[..., 3] = np.where(m, 255, 0).astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA'), m

def key_skin(arr, box, skin, thresh=38):
    """Feature-only alpha: opaque where pixel differs from skin tone."""
    x0,y0,x1,y1 = box
    crop = arr[y0:y1, x0:x1]
    d = np.abs(crop - np.array(skin)).sum(axis=2)
    m = despeckle(d > thresh, min_area=12)
    rgba = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    rgba[..., :3] = crop.astype(np.uint8)
    rgba[..., 3] = np.where(m, 255, 0).astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA'), m

def key_dark(arr, box, thresh_sum=210):
    """Hair-only alpha: opaque where pixel is dark (hair + outline)."""
    x0,y0,x1,y1 = box
    crop = arr[y0:y1, x0:x1]
    s = crop.sum(axis=2)
    m = despeckle(s < thresh_sum, min_area=25)
    rgba = np.zeros((y1-y0, x1-x0, 4), dtype=np.uint8)
    rgba[..., :3] = crop.astype(np.uint8)
    rgba[..., 3] = np.where(m, 255, 0).astype(np.uint8)
    return Image.fromarray(rgba, 'RGBA'), m

def save(img, path, mask):
    img.save(path)
    a = np.asarray(img)[..., 3]
    op = float((a > 0).mean())
    h = hashlib.sha256(open(path,'rb').read()).hexdigest()[:12]
    sz = os.path.getsize(path)
    print(f"  {os.path.basename(path)}: {img.size} opaque={op:.2%} {sz}B sha256:{h}")
    return {"file": path, "size": img.size, "bytes": sz, "sha256": h,
            "opaque_frac": round(op, 4)}

