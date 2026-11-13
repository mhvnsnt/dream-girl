#!/usr/bin/env python3
"""PROOF CUT — Inkscape outline-cut workflow, headless, on a real sheet.
Target: QUEZADA head + raised arm + shoulders (top-left figure) from
  ~/workspace/dream-girl/designs/cast-showcase-v13.png (1240x1754 RGB).
  (First attempt: Quezada full figure — REJECTED as a proof target, recorded:
  his plaid shirt is drawn with a PINK wash, colour-identical to the sheet's
  pink background rays, so no colour-distance mask can separate shirt from
  background. Quezada's black tee/dreads + blue flame + tan skin are all
  far from pink, so his outline segments cleanly. The cutout lane will
  need hand-guided paths for pink-washed pieces like Quezada's shirt.)
Method (industry-standard outline cut):
  1. Crop the figure region.
  2. Silhouette mask by colour distance from the sheet background pink
     (median of the crop border), morphologically cleaned, largest
     connected component kept, holes filled.
  3. Trace the mask outline with potrace 1.16 — the exact engine behind
     Inkscape's Trace Bitmap dialog (Inkscape 1.2.2 has no CLI trace
     action; the GUI dialog runs this same potrace library).
  4. In Inkscape: the traced path becomes the clipPath; the cropped art
     is clipped to it; export SVG (vector outline + clipped art) and PNG
     (real RGBA alpha, transparent background) via the Inkscape CLI.
  5. Verify the export with PIL: mode RGBA, corners alpha=0, figure
     interior alpha=255, opaque bbox reported.
Outputs (tooling/proof/):
  quezada_head_crop.png, quezada_head_mask.png, quezada_head_outline.svg (potrace path),
  quezada_head_cut.svg (Inkscape piece: clipPath + clipped art),
  quezada_head_cut.png (Inkscape export, RGBA), quezada_head_proof.png (checkerboard).
"""
import os
import re
import subprocess
import numpy as np
from PIL import Image
import cv2

HERE = os.path.dirname(os.path.abspath(__file__))
SHEET = '/home/hatch/workspace/dream-girl/designs/cast-showcase-v13.png'
# Quezada head + raised arm + shoulders (measured from the sheet image).
CROP = (50, 240, 330, 500)  # left, upper, right, lower
THRESH = 42.0  # colour-distance from background pink

im = Image.open(SHEET).convert('RGB')
print('sheet:', im.size, im.mode)
crop = im.crop(CROP)
crop.save(os.path.join(HERE, 'quezada_head_crop.png'))
arr = np.asarray(crop).astype(np.float32)
h, w = arr.shape[:2]
print('crop:', (w, h))

# Background model: the sheet background is pink RAYS — one median colour
# cannot represent it (darker rays read as "figure"). Build a PALETTE from
# the crop border: border pixels whose hue is pink (OpenCV H 145-180 =
# 290-360 deg), subsampled. A pixel is background iff it is close to ANY
# palette colour (nearest-neighbour distance via cKDTree).
from scipy.spatial import cKDTree
bgr = cv2.cvtColor(np.asarray(crop), cv2.COLOR_RGB2BGR)
hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV)
border_hsv = np.concatenate([hsv[0, :, :], hsv[-1, :, :], hsv[:, 0, :], hsv[:, -1, :]])
border_rgb = np.concatenate([arr[0, :, :], arr[-1, :, :], arr[:, 0, :], arr[:, -1, :]])
pink = (border_hsv[:, 0] >= 145) & (border_hsv[:, 1] > 30) & (border_hsv[:, 2] > 150)
pal = border_rgb[pink]
print('pink border samples:', int(pink.sum()), 'of', len(border_rgb))
# Subsample palette to <= 200 colours (even stride).
step = max(1, len(pal) // 200)
pal = pal[::step]
print('palette size:', len(pal), 'sample colours:', pal[:5].astype(int).tolist())
tree = cKDTree(pal.astype(np.float32))
flat = arr.reshape(-1, 3).astype(np.float32)
mind, _ = tree.query(flat, k=1)
dist = mind.reshape(h, w)
mask = (dist > 30).astype(np.uint8) * 255
print('raw mask coverage: %.3f' % (mask.mean() / 255.0))

# Clean: close small gaps, keep the largest component, fill holes.
mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, np.ones((7, 7), np.uint8), iterations=2)
n, lab, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
big = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
mask = (lab == big).astype(np.uint8) * 255
# Fill holes: flood-fill the background from a KNOWN background seed — a
# border pixel whose mask value is 0 (if the mask touches every border
# pixel, fall back to the pixel farthest from any mask pixel).
seed = None
for (sy, sx) in [(0, 0), (0, w - 1), (h - 1, 0), (h - 1, w - 1)]:
    if mask[sy, sx] == 0:
        seed = (sx, sy)
        break
if seed is None:
    ys0, xs0 = np.where(mask == 0)
    seed = (int(xs0[0]), int(ys0[0]))
ff = mask.copy()
ffmask = np.zeros((h + 2, w + 2), np.uint8)
cv2.floodFill(ff, ffmask, seed, 128)
mask[ff == 0] = 255
print('flood-fill seed:', seed)
print('clean mask coverage: %.3f' % (mask.mean() / 255.0))
ys, xs = np.where(mask > 0)
print('mask bbox x %d-%d y %d-%d (crop-local)' % (xs.min(), xs.max(), ys.min(), ys.max()))
Image.fromarray(mask).save(os.path.join(HERE, 'quezada_head_mask.png'))

# Potrace the mask -> SVG path (Inkscape's Trace Bitmap engine).
# Potrace traces BLACK (ink) pixels of the PBM as foreground. PIL '1' mode
# maps 255->white/paper and 0->black/ink, so saving the mask directly
# would trace the BACKGROUND. Invert: figure becomes black ink.
pbm = os.path.join(HERE, 'quezada_head_mask.pbm')
Image.fromarray(255 - mask).convert('1').save(pbm)
svg_path = os.path.join(HERE, 'quezada_head_outline.svg')
subprocess.run(['potrace', '-s', '--turdsize', '12', '-o', svg_path, pbm], check=True)
potrace_svg = open(svg_path).read()
# potrace wraps the path in <g transform="translate(0,H) scale(1,-1)">
# (y-flip). Keep the WHOLE group so the outline lands on the art.
gm = re.search(r'(<g transform="[^"]*"[^>]*>.*?</g>)', potrace_svg, re.S)
print('potrace group found:', bool(gm), '| group head:', (gm.group(1)[:80] if gm else 'NONE'))
m = re.search(r'd="([^"]+)"', potrace_svg)
d = m.group(1) if m else ''
print('potrace path data chars:', len(d))
print('potrace path commands: M=%d m=%d L=%d l=%d C=%d c=%d z=%d' % (
    d.count('M'), d.count('m'), d.count('L'), d.count('l'),
    d.count('C'), d.count('c'), d.count('z')))

# Build the Inkscape piece SVG: cropped art clipped by the traced outline.
# Absolute image path (no relative-href surprises); the traced group goes
# inside the clipPath so the y-flip is honoured.
crop_abs = os.path.join(HERE, 'quezada_head_crop.png')
svg = '''<svg xmlns="http://www.w3.org/2000/svg"
  xmlns:xlink="http://www.w3.org/1999/xlink"
  width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs><clipPath id="quezada-head-outline">{group}</clipPath></defs>
  <image x="0" y="0" width="{w}" height="{h}"
    xlink:href="{crop}" clip-path="url(#quezada-head-outline)"/>
</svg>'''.format(w=w, h=h, group=gm.group(1), crop=crop_abs)
cut_svg = os.path.join(HERE, 'quezada_head_cut.svg')
open(cut_svg, 'w').write(svg)
print('wrote', cut_svg, os.path.getsize(cut_svg), 'bytes')

# Export PNG through Inkscape (transparent background = real RGBA alpha).
cut_png = os.path.join(HERE, 'quezada_head_cut.png')
for area in ('--export-area-drawing', '--export-area-page'):
    r = subprocess.run(['inkscape', cut_svg,
                        '--export-filename=' + cut_png, area],
                       capture_output=True, text=True)
    print('inkscape', area, 'exit:', r.returncode,
          '| stderr:', r.stderr.strip()[:200])
    if os.path.exists(cut_png) and os.path.getsize(cut_png) > 0:
        break
assert os.path.exists(cut_png), 'inkscape produced no PNG'

# Verify the export.
out = Image.open(cut_png)
print('export:', out.size, out.mode)
a = np.asarray(out)
assert a.shape[2] == 4, 'export is not RGBA!'
alpha = a[:, :, 3]
print('alpha: min %d max %d mean %.1f' % (alpha.min(), alpha.max(), alpha.mean()))
print('corners alpha (TL TR BL BR):', alpha[0, 0], alpha[0, -1], alpha[-1, 0], alpha[-1, -1])
print('fully transparent px: %d (%.1f%%), fully opaque px: %d (%.1f%%)' % (
    (alpha == 0).sum(), 100 * (alpha == 0).mean(),
    (alpha == 255).sum(), 100 * (alpha == 255).mean()))
ys, xs = np.where(alpha > 0)
print('opaque bbox x %d-%d y %d-%d' % (xs.min(), xs.max(), ys.min(), ys.max()))

# Own-eyes proof: composite the cut onto a checkerboard.
chk = np.zeros((a.shape[0], a.shape[1], 3), np.uint8)
s = 16
for yy in range(0, a.shape[0], s):
    for xx in range(0, a.shape[1], s):
        if ((xx // s) + (yy // s)) % 2 == 0:
            chk[yy:yy + s, xx:xx + s] = 255
        else:
            chk[yy:yy + s, xx:xx + s] = 200
af = (alpha / 255.0)[..., None]
comp = (a[:, :, :3] * af + chk * (1 - af)).astype(np.uint8)
proof = Image.new('RGB', (w * 2 + 20, h), (255, 255, 255))
proof.paste(Image.fromarray(a[:, :, :3]), (0, 0))
proof.paste(Image.fromarray(comp), (w + 20, 0))
proof.save(os.path.join(HERE, 'quezada_head_proof.png'))
print('wrote quezada_head_proof.png (left: cut on white, right: cut on checkerboard)')
print('PROOF CUT DONE')
