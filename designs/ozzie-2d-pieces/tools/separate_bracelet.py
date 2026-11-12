#!/usr/bin/env python3
"""Separate the wrist chain bracelet baked into Ozzie's forearm pieces.
The chain is bright silver links (lum>165) + dark outlines (lum<75) in the
wrist band; skin between links is mid-grey. Bare forearm = Telea-inpaint the
whole band from surrounding approved skin; bracelet piece = chain pixels only.
usage: separate_bracelet.py <src.png> <y0> <y1> <bare_out> <bracelet_out>
"""
import sys
from PIL import Image
import numpy as np, cv2, hashlib, os

src, y0, y1, bare_out, br_out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]
a = np.array(Image.open(src))
rgb = a[:, :, :3].astype(np.float32)
lum = 0.299*rgb[:, :, 0] + 0.587*rgb[:, :, 1] + 0.114*rgb[:, :, 2]
opaque = a[:, :, 3] > 10
H, W = opaque.shape
ys = np.arange(H)[:, None]
band = (ys >= y0) & (ys <= y1) & opaque
chain = band & ((lum > 165) | (lum < 75))
print(f"band px={int(band.sum())} chain px={int(chain.sum())}")
# Fill the band by vertical gradient between CLEAN skin profiles taken 10px
# clear of the band (median of 10 rows each side, per column). Donor rows
# adjacent to the band are contaminated by the chain's own outlines/links
# (Telea filled dark; adjacent-row gradient striped) — distance is the fix.
filled = a[:, :, :3].copy().astype(np.float32)
top = np.median(a[y0-20:y0-10, :, :3].astype(np.float32), axis=0)
bot = np.median(a[y1+11:y1+21, :, :3].astype(np.float32), axis=0)
for y in range(y0, y1+1):
    t = (y - y0) / max(1, (y1 - y0))
    filled[y] = (1 - t) * top + t * bot
inpainted = filled.astype(np.uint8)
# bare keeps original alpha everywhere; rgb inpainted in band
out_b = a.copy()
out_b[:, :, :3] = inpainted
assert (out_b[:, :, 3] == a[:, :, 3]).all(), "bare alpha changed!"
os.makedirs(os.path.dirname(bare_out), exist_ok=True)
Image.fromarray(out_b, "RGBA").save(bare_out)
# bracelet: original pixels where chain, binary alpha
out_c = np.zeros((H, W, 4), dtype=np.uint8)
out_c[:, :, :3] = a[:, :, :3]
out_c[:, :, 3] = np.where(chain, 255, 0).astype(np.uint8)
os.makedirs(os.path.dirname(br_out), exist_ok=True)
Image.fromarray(out_c, "RGBA").save(br_out)
for p in (bare_out, br_out):
    hh = hashlib.sha256(open(p, 'rb').read()).hexdigest()[:16]
    print(f"{p}: {os.path.getsize(p)} B sha256:{hh}")
    im = Image.open(p).convert("RGBA")
    bg = Image.new("RGBA", im.size, (255, 255, 255, 255))
    Image.alpha_composite(bg, im).convert("RGB").resize((277, 663)).save(
        f"assembly/preview-{os.path.basename(p).replace('.png', '')}.png")
print("previews saved")
