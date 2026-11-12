#!/usr/bin/env python3
"""Remove the draped chain end from the BK bare forearms (corrected).
The band region (y945-1015) stays as filled skin in the bare piece; only
chain pixels OUTSIDE the wrist core are drape: below the band, or beyond
the wrist core x-range measured from clean rows above the band (y900-940).
The core range is measured per side, not hardcoded.
usage: fix_bracelet_drape2.py <orig.png> <bare.png> <bracelet.png>
"""
import sys
from PIL import Image
import numpy as np, cv2, hashlib, os

orig_p, bare_p, br_p = sys.argv[1], sys.argv[2], sys.argv[3]
a = np.array(Image.open(orig_p))
rgb = a[:, :, :3].astype(np.float32)
lum = 0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2]
opaque = a[:, :, 3] > 10
H, W = opaque.shape
ys, xs = np.arange(H)[:, None], np.arange(W)[None, :]
# wrist core x-range from clean rows above the band
core_rows = opaque[900:941]
core_xs = np.where(core_rows.any(axis=0))[0]
core_lo, core_hi = int(core_xs.min()), int(core_xs.max())
print(f"wrist core x range: {core_lo}-{core_hi}")
zone = (ys >= 940) & (ys <= 1060) & opaque
cand = zone & ((lum > 160) | (lum < 70))
band_chain = (ys >= 945) & (ys <= 1015) & opaque & ((lum > 165) | (lum < 75))
n, lab, stats, _ = cv2.connectedComponentsWithStats(cand.astype(np.uint8), 8)
keep = np.zeros((H, W), bool)
for i in range(1, n):
    comp = (lab == i)
    if (comp & band_chain).any():
        keep |= comp
drape = keep & ((ys > 1015) | (xs < core_lo) | (xs > core_hi))
print("chain px:", int(keep.sum()), "drape px:", int(drape.sum()))
bare = np.array(Image.open(bare_p))
before = int((bare[:, :, 3] > 10).sum())
bare[:, :, 3] = np.where(drape, 0, bare[:, :, 3]).astype(np.uint8)
after = int((bare[:, :, 3] > 10).sum())
print(f"bare opaque px: {before} -> {after} (removed {before-after})")
Image.fromarray(bare, "RGBA").save(bare_p)
br = np.array(Image.open(br_p))
br_mask = (br[:, :, 3] > 10) | drape
out = np.zeros((H, W, 4), dtype=np.uint8)
out[:, :, :3] = a[:, :, :3]
out[:, :, 3] = np.where(br_mask, 255, 0).astype(np.uint8)
Image.fromarray(out, "RGBA").save(br_p)
for p in (bare_p, br_p):
    hh = hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
    print(f"{p}: {os.path.getsize(p)} B sha256:{hh}")
    im = Image.open(p).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    Image.alpha_composite(bg, im).convert("RGB").resize((277, 663)).save(
        f"assembly/preview-{os.path.basename(p).replace('.png', '')}.png")
print("previews saved")
