#!/usr/bin/env python3
"""Remove the draped chain end from the BK bare forearms.
The back-view bracelet has a loose chain end draping past the wrist
silhouette (below the fill band). Chain-coloured pixels (bright links /
dark outlines) in y940-1060 that are 8-connected to the bracelet band are
bracelet, not hand: alpha=0 in the bare piece, original pixels added to the
bracelet piece. Knuckle highlights are separate components and untouched.
usage: fix_bracelet_drape.py <orig.png> <bare.png> <bracelet.png>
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
ys = np.arange(H)[:, None]
zone = (ys >= 940) & (ys <= 1060) & opaque
cand = zone & ((lum > 160) | (lum < 70))
band_chain = (ys >= 945) & (ys <= 1015) & opaque & ((lum > 165) | (lum < 75))
n, lab, stats, _ = cv2.connectedComponentsWithStats(cand.astype(np.uint8), 8)
keep = np.zeros((H, W), bool)
for i in range(1, n):
    comp = (lab == i)
    if (comp & band_chain).any():
        keep |= comp
        print(f"drape comp {i}: area={int(comp.sum())} bbox={stats[i,:4].tolist()}")
print("drape px:", int(keep.sum()))
bare = np.array(Image.open(bare_p))
bare[:, :, 3] = np.where(keep, 0, bare[:, :, 3]).astype(np.uint8)
Image.fromarray(bare, "RGBA").save(bare_p)
br = np.array(Image.open(br_p))
br_mask = (br[:, :, 3] > 10) | keep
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
