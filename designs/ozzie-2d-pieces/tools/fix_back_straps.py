#!/usr/bin/env python3
"""Back-torso strap removal (Ozzie): the back suspenders are grey-on-grey
(black leather + silver buckles over dark-shaded back skin), so the luminance
split leaves strap fragments in the bare piece. This pass tracks each strap
as a per-row band (largest dark run + enclosed light buckles, median-smoothed),
Telea-inpaints it on the bare side, and keeps the ORIGINAL strap pixels in
the vest piece. Also closes the bare mask 9x9 to fill small side bites where
dark back shading was cut as cloth.
usage: fix_back_straps.py  (paths hardcoded to this lane)
"""
import numpy as np, cv2
from PIL import Image
import hashlib, os

SRC = "/home/hatch/workspace/dream-girl/episodes/ep01/ozzie-puppet/pieces/DG_OZZIE_BK_TORSO.png"
W = "pieces/bare-body/DG_OZZIE_BARE_TORSO_BACK.png"
V = "pieces/clothing/DG_OZZIE_CLOTH_VEST_OPEN_BACK.png"
B = "pieces/clothing/DG_OZZIE_CLOTH_BELT_BACK.png"
WAIST = 910

a = np.array(Image.open(SRC))
rgb = a[:, :, :3].astype(np.float32)
lum = 0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2]
opaque = a[:, :, 3] > 10
H, Wd = opaque.shape

def strap_band(x0, x1, y0, y1):
    """Per-row strap band in zone x0..x1, y0..y1. Returns boolean mask."""
    left = np.full(H, -1, dtype=int)
    right = np.full(H, -1, dtype=int)
    for y in range(y0, y1):
        row_dark = (lum[y, x0:x1] < 100) & opaque[y, x0:x1]
        # runs of dark
        runs = []
        i = 0
        d = row_dark.astype(np.uint8)
        n, lab, st, _ = cv2.connectedComponentsWithStats(d.reshape(1, -1), 8)
        best = None
        for k in range(1, n):
            if best is None or st[k, cv2.CC_STAT_AREA] > st[best, cv2.CC_STAT_AREA]:
                best = k
        if best is not None and st[best, cv2.CC_STAT_AREA] >= 15:
            l = st[best, cv2.CC_STAT_LEFT] + x0
            r = l + st[best, cv2.CC_STAT_WIDTH] - 1
            # extend over enclosed buckles (light px within/near the band)
            lo = max(x0, l - 30); hi = min(x1 - 1, r + 30)
            light = (lum[y, lo:hi+1] > 180) & opaque[y, lo:hi+1]
            if light.any():
                idx = np.where(light)[0]
                l = min(l, lo + int(idx.min()))
                r = max(r, lo + int(idx.max()))
            left[y], right[y] = l, r
    # interpolate missing rows, median-smooth edges
    ys = np.where(left >= 0)[0]
    print(f"zone x{x0}-{x1}: detected rows {len(ys)} y {ys.min() if len(ys) else '-'}..{ys.max() if len(ys) else '-'}")
    if len(ys) < 10:
        return np.zeros((H, Wd), bool)
    left_i = np.interp(np.arange(H), ys, left[ys]).astype(int)
    right_i = np.interp(np.arange(H), ys, right[ys]).astype(int)
    k = 21
    from scipy.ndimage import median_filter
    left_s = median_filter(left_i.astype(float), size=k, mode="nearest").astype(int)
    right_s = median_filter(right_i.astype(float), size=k, mode="nearest").astype(int)
    mask = np.zeros((H, Wd), bool)
    for y in range(y0, y1):
        if left_s[y] >= 0 and right_s[y] > left_s[y]:
            mask[y, max(0, left_s[y]-2):min(Wd, right_s[y]+3)] = True
    return mask & opaque

strap = strap_band(200, 340, 430, WAIST) | strap_band(490, 630, 430, WAIST)
print("strap polygon px:", int(strap.sum()))
# inpaint the ORIGINAL rgb over the strap polygon
inpainted = cv2.inpaint(a[:, :, :3], strap.astype(np.uint8)*255, 10, cv2.INPAINT_TELEA)
# rebuild bare: current bare mask, closed 9x9, with inpainted rgb at strap zones
bare = np.array(Image.open(W))
bare_mask = bare[:, :, 3] > 10
bare_mask = cv2.morphologyEx(bare_mask.astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)).astype(bool)
out_b = np.zeros((H, Wd, 4), dtype=np.uint8)
base_rgb = bare[:, :, :3].copy()
base_rgb[strap] = inpainted[strap]
out_b[:, :, :3] = base_rgb
out_b[:, :, 3] = np.where(bare_mask, 255, 0).astype(np.uint8)
Image.fromarray(out_b, "RGBA").save(W)
# vest: current vest + original strap pixels
vest = np.array(Image.open(V))
vest_mask = (vest[:, :, 3] > 10) | strap
out_v = np.zeros((H, Wd, 4), dtype=np.uint8)
out_v[:, :, :3] = a[:, :, :3]
out_v[:, :, 3] = np.where(vest_mask, 255, 0).astype(np.uint8)
Image.fromarray(out_v, "RGBA").save(V)
# coverage: bare|vest|belt must cover all opaque
belt = np.array(Image.open(B))
union = bare_mask | vest_mask | (belt[:, :, 3] > 10)
print("uncovered opaque px:", int((opaque & ~union).sum()))
for path in (W, V):
    hh = hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16]
    print(f"{path}: {os.path.getsize(path)} B sha256:{hh}")
# previews
for name, path in [("DG_OZZIE_BARE_TORSO_BACK.png", W), ("DG_OZZIE_CLOTH_VEST_OPEN_BACK.png", V)]:
    im = Image.open(path).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    Image.alpha_composite(bg, im).convert("RGB").resize((277, 663)).save(f"assembly/preview-{name.replace('.png', '')}.png")
print("previews saved")
