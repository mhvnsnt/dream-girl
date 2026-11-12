#!/usr/bin/env python3
"""Crop the CUT 001R v3 full-canvas piece images to their content bboxes (+4px pad).
This is asset prep (crop only, no painting/grafting). The previous lane's
build_v3.py mapped the FULL 940x2282 canvas onto small planes, squashing every
piece — that is why frame 0 rendered as disconnected fragments. Cropped pieces
map 1:1 onto their planes, so content lands at its true canvas position.
"""
import os
from PIL import Image

WORK = '/home/hatch/workspace/_cut001r-v3-20261111'
V2P = WORK + '/v2-support/pieces-v2'
SRC = '/home/hatch/workspace/_deepwire-cut001r-20261111/src/pieces'
FIX = '/home/hatch/workspace/_deepwire-cut001r-20261111/fixed/pieces'
OUT = WORK + '/pieces_crop'
os.makedirs(OUT, exist_ok=True)

# (name, source path) — content bbox is computed from the alpha channel.
PIECES = {
    'hairback':  V2P + '/hairback_v2.png',
    'head_d45':  V2P + '/head_d45.png',
    'head_half': V2P + '/head_half.png',
    'head_blink': V2P + '/head_blink.png',
    'choker':    V2P + '/choker_band.png',
    'torso':     SRC + '/DG_TAMMY_FRONT_TORSO.png',
    'leg_L':     FIX + '/DG_TAMMY_FRONT_LEG_L.png',
    'leg_R':     FIX + '/DG_TAMMY_FRONT_LEG_R.png',
    'boot_L':    FIX + '/DG_TAMMY_FRONT_BOOT_L.png',
    'boot_R':    FIX + '/DG_TAMMY_FRONT_BOOT_R.png',
    'tablet':    SRC + '/DG_TAMMY_FRONT_TABLET.png',
    'hand_R':    V2P + '/tablet_hand_v2.png',
    'sleeve_R':  V2P + '/sleeve_tube.png',
    'arm_L':     SRC + '/DG_TAMMY_FRONT_LARM.png',
    'arm_L_fr':  SRC + '/DG_TAMMY_FRONT_LARM_FRONT.png',
    'arm_R':     SRC + '/DG_TAMMY_FRONT_RARM.png',
}

PAD = 4
manifest = []
for name, path in PIECES.items():
    im = Image.open(path).convert('RGBA')
    bbox = im.getbbox()  # (x0, y0, x1, y1) of non-transparent content
    x0, y0, x1, y1 = bbox
    x0 = max(0, x0 - PAD); y0 = max(0, y0 - PAD)
    x1 = min(im.width, x1 + PAD); y1 = min(im.height, y1 + PAD)
    crop = im.crop((x0, y0, x1, y1))
    out = os.path.join(OUT, name + '.png')
    crop.save(out)
    cx, cy = (x0 + x1) / 2.0, (y0 + y1) / 2.0
    manifest.append((name, x0, y0, x1, y1, crop.width, crop.height, cx, cy))
    print('%-10s crop=(%d,%d,%d,%d) size=%dx%d center=(%.1f,%.1f)' % (
        name, x0, y0, x1, y1, crop.width, crop.height, cx, cy))

with open(os.path.join(OUT, 'MANIFEST.txt'), 'w') as f:
    f.write('# name, x0, y0, x1, y1, w, h, cx, cy  (canvas px, y=0 top)\n')
    for m in manifest:
        f.write('%s, %d, %d, %d, %d, %d, %d, %.1f, %.1f\n' % m)
print('wrote', len(manifest), 'crops to', OUT)
