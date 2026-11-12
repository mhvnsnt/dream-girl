#!/usr/bin/env python3
"""Cut a clothed torso piece into BARE torso + VEST + BELT (Harmony breakdown).
Method: luminance split (skin >= 85, cloth < 85) + morphology; strap bands
(area > 1000 hole components) are Telea-inpainted on the bare side from
surrounding approved skin, while their ORIGINAL pixels stay in the vest piece.
Reassembly check: bare|vest|belt == original opaque (vest overlaps bare at straps).
usage: cut_torso.py <src.png> <waist_y> <prefix>  (writes pieces + previews)
"""
import sys
from PIL import Image
import numpy as np, cv2, hashlib, os

src, waist_y, prefix = sys.argv[1], int(sys.argv[2]), sys.argv[3]
a = np.array(Image.open(src))
rgb = a[:, :, :3].astype(np.float32)
lum = 0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2]
opaque = a[:, :, 3] > 10
skin = ((lum >= 85) & (lum <= 180) & opaque).astype(np.uint8)
skin = cv2.morphologyEx(skin, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))
n, labels, stats, _ = cv2.connectedComponentsWithStats(skin, 8)
big = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
skin = (labels == big).astype(np.uint8)
h, w = skin.shape
inv = (1 - skin).astype(np.uint8)
ff = np.zeros((h+2, w+2), np.uint8)
cv2.floodFill(inv, ff, (0, 0), 2)
holes = (inv == 1)
n2, l2, s2, _ = cv2.connectedComponentsWithStats(holes.astype(np.uint8), 8)
strap = np.zeros_like(holes)
for i in range(1, n2):
    if s2[i, cv2.CC_STAT_AREA] > 1000:
        strap |= (l2 == i)
        print("strap comp", i, "area", int(s2[i, cv2.CC_STAT_AREA]))
inpainted = cv2.inpaint(a[:, :, :3], strap.astype(np.uint8)*255, 8, cv2.INPAINT_TELEA)
ys = np.arange(h)[:, None]
core_skin = (skin.astype(bool) | (holes & ~strap))          # skin incl. shading holes, excl. straps
bare_mask = (skin.astype(bool) | holes) & (ys <= waist_y)    # incl. inpainted strap zones
vest_mask = opaque & ~core_skin & (ys < waist_y)             # panels + ORIGINAL strap pixels
belt_mask = opaque & (ys >= waist_y)                          # below the waist: everything is belt
                                                              # (the skin dip below the straight waist
                                                              #  cut belongs to the waistband top edge)
union = bare_mask | vest_mask | belt_mask
print("uncovered opaque px:", int((opaque & ~union).sum()),
      "| bare", int(bare_mask.sum()), "vest", int(vest_mask.sum()), "belt", int(belt_mask.sum()))
def save(mask, rgb_img, path):
    out = np.zeros((h, w, 4), dtype=np.uint8)
    out[:, :, :3] = rgb_img
    out[:, :, 3] = np.where(mask, 255, 0).astype(np.uint8)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    Image.fromarray(out, "RGBA").save(path)
    hh = hashlib.sha256(open(path, 'rb').read()).hexdigest()[:16]
    print(f"{path}: {os.path.getsize(path)} B sha256:{hh} opaque_frac={mask.mean():.4f}")
    assert set(np.unique(out[:, :, 3]).tolist()) <= {0, 255}
    return path
save(bare_mask, inpainted, f"pieces/bare-body/DG_OZZIE_BARE_TORSO_{prefix}.png")
save(vest_mask, a[:, :, :3], f"pieces/clothing/DG_OZZIE_CLOTH_VEST_OPEN_{prefix}.png")
save(belt_mask, a[:, :, :3], f"pieces/clothing/DG_OZZIE_CLOTH_BELT_{prefix}.png")
for name, d in [(f"DG_OZZIE_BARE_TORSO_{prefix}.png", "pieces/bare-body"),
                (f"DG_OZZIE_CLOTH_VEST_OPEN_{prefix}.png", "pieces/clothing"),
                (f"DG_OZZIE_CLOTH_BELT_{prefix}.png", "pieces/clothing")]:
    im = Image.open(f"{d}/{name}").convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    Image.alpha_composite(bg, im).convert("RGB").resize((277, 663)).save(f"assembly/preview-{name.replace('.png', '')}.png")
print("previews saved")
