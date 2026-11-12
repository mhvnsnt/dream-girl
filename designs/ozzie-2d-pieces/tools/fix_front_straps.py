#!/usr/bin/env python3
"""Front-torso strap-remnant removal (Ozzie).
The luminance cut removed only the straps' upper diagonal parts; the buckles
(light rectangles) and the lower strap segments (broken into <1000px pieces
by the panel edge) survived in the bare torso. This pass tracks each strap
as a per-row band in its diagonal zone (largest dark run + enclosed light
buckles, median-smoothed), Telea-inpaints it on the bare side, and adds the
ORIGINAL strap pixels to the vest piece (completing it).
usage: fix_front_straps.py
"""
import numpy as np, cv2
from PIL import Image
import hashlib, os

SRC = "/home/hatch/workspace/dream-girl/episodes/ep01/ozzie-puppet/pieces/DG_OZZIE_FRONT_TORSO.png"
B = "pieces/bare-body/DG_OZZIE_BARE_TORSO_FRONT.png"
V = "pieces/clothing/DG_OZZIE_CLOTH_VEST_OPEN_FRONT.png"
BELT = "pieces/clothing/DG_OZZIE_CLOTH_BELT_FRONT.png"
WAIST = 1015

a = np.array(Image.open(SRC))
rgb = a[:, :, :3].astype(np.float32)
lum = 0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2]
opaque = a[:, :, 3] > 10
H, Wd = opaque.shape
from scipy.ndimage import median_filter

def strap_band(x0, x1, y0, y1):
    left = np.full(H, -1, dtype=int)
    right = np.full(H, -1, dtype=int)
    for y in range(y0, y1):
        row_dark = (lum[y, x0:x1] < 100) & opaque[y, x0:x1]
        d = row_dark.astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(d.reshape(1, -1), 8)
        best = None
        for k in range(1, n):
            if best is None or st[k, cv2.CC_STAT_AREA] > st[best, cv2.CC_STAT_AREA]:
                best = k
        if best is not None and st[best, cv2.CC_STAT_AREA] >= 12:
            l = st[best, cv2.CC_STAT_LEFT] + x0
            r = l + st[best, cv2.CC_STAT_WIDTH] - 1
            lo = max(x0, l - 30); hi = min(x1 - 1, r + 30)
            light = (lum[y, lo:hi+1] > 180) & opaque[y, lo:hi+1]
            if light.any():
                idx = np.where(light)[0]
                l = min(l, lo + int(idx.min()))
                r = max(r, lo + int(idx.max()))
            left[y], right[y] = l, r
    ys = np.where(left >= 0)[0]
    print(f"zone x{x0}-{x1}: detected rows {len(ys)} y {ys.min() if len(ys) else '-'}..{ys.max() if len(ys) else '-'}")
    if len(ys) < 10:
        return np.zeros((H, Wd), bool)
    left_i = np.interp(np.arange(H), ys, left[ys]).astype(int)
    right_i = np.interp(np.arange(H), ys, right[ys]).astype(int)
    left_s = median_filter(left_i.astype(float), size=21, mode="nearest").astype(int)
    right_s = median_filter(right_i.astype(float), size=21, mode="nearest").astype(int)
    mask = np.zeros((H, Wd), bool)
    for y in range(y0, y1):
        if left_s[y] >= 0 and right_s[y] > left_s[y]:
            mask[y, max(0, left_s[y]-2):min(Wd, right_s[y]+3)] = True
    return mask & opaque

strap = strap_band(180, 350, 460, 780) | strap_band(480, 650, 460, 780)
print("strap polygon px:", int(strap.sum()))
# inpaint the ORIGINAL rgb over the strap polygon
inpainted = cv2.inpaint(a[:, :, :3], strap.astype(np.uint8)*255, 10, cv2.INPAINT_TELEA)
# bare: current bare rgb, but strap zones take the inpainted rgb
bare = np.array(Image.open(B))
bare[:, :, :3] = np.where(strap[:, :, None], inpainted, bare[:, :, :3]).astype(np.uint8)
Image.fromarray(bare, "RGBA").save(B)
# vest: current vest + original strap pixels
vest = np.array(Image.open(V))
vest_mask = (vest[:, :, 3] > 10) | strap
out_v = np.zeros((H, Wd, 4), dtype=np.uint8)
out_v[:, :, :3] = a[:, :, :3]
out_v[:, :, 3] = np.where(vest_mask, 255, 0).astype(np.uint8)
Image.fromarray(out_v, "RGBA").save(V)
# coverage: bare|vest|belt must cover all opaque
belt = np.array(Image.open(BELT))
union = (bare[:, :, 3] > 10) | vest_mask | (belt[:, :, 3] > 10)
print("uncovered opaque px:", int((opaque & ~union).sum()))
for path in (B, V):
    hh = hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16]
    print(f"{path}: {os.path.getsize(path)} B sha256:{hh}")
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    Image.alpha_composite(bg, im).convert("RGB").resize((277, 663)).save(
        f"assembly/preview-{os.path.basename(path).replace('.png', '')}.png")
print("previews saved")
