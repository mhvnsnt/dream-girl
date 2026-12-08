#!/usr/bin/env python3
"""Assemble the Akafuyu bare-body Sheet 2 (PINK/RED, SLIMMER) EXTRA v1 — v2 assembly.

EXTRA set, ordered by Jay 2026-11-15 ~19:28 EST: fresh generations of
Sheet 2, labeled EXTRAS in filename + header, labeled by how they look.

PROMPT-REBUILD-V2.md governs the layout:
- NO trim-to-bbox. Each view keeps its FULL generated frame.
- 40 px pad: each view fits in a (col_w - 80) x row_h box, aspect
  preserved, centered in its column, bottom-aligned.
- PER-VIEW heights: each view is scaled independently to fit its box.
  A mid-thigh view stays SHORTER — it is NEVER scaled up to full-body
  height.
- 2048x1100, title + subtitle + view labels. Header carries "EXTRA".

Views are chosen AFTER eye-verification of the extra round (r7). Edit
the `views` dict to point at the winning file per view, then run.
"""
import sys
sys.path.insert(0, "/home/hatch/workspace/dream-girl-fresh/tools/image-routes")
from barebody_sheet import SHEET_PINK, VIEWS
from PIL import Image, ImageDraw, ImageFont

D = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-pinkhair-slimmer"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-barebody-sheet-pinkhair-slimmer-extra-v1.jpg"

# TODO: fill in the winning file per view after eye-verifying round 7.
views = {
    "front": D + "/front-r7.png",
    "3-4": D + "/3-4-r7.png",
    "side": D + "/side-r7.png",
    "back": D + "/back-r7.png",
}

W, H = 2048, 1100
PAD = 40
ROW_Y = 150
ROW_BOTTOM = 1010
ROW_H = ROW_BOTTOM - ROW_Y
COL_W = W // 4

sheet = Image.new("RGB", (W, H), SHEET_PINK)
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
except Exception:
    font = ImageFont.load_default()
    small = font

d.text((60, 30), "AKAFUYU — PINK/RED HAIR — PHYSIQUE: SLIMMER — EXTRA — BARE BASE BODY",
       fill=(0, 0, 0), font=font)
d.text((60, 90), "FRONT / 3-4 / SIDE / BACK — anatomically complete, no mannequin smoothing",
       fill=(0, 0, 0), font=small)

box_w = COL_W - 2 * PAD
for i, v in enumerate(VIEWS):
    im = Image.open(views[v]).convert("RGB")
    ow, oh = im.size
    scale = min(box_w / ow, ROW_H / oh)
    nw = max(1, int(ow * scale))
    nh = max(1, int(oh * scale))
    im = im.resize((nw, nh))
    x = i * COL_W + (COL_W - nw) // 2
    y = ROW_BOTTOM - nh  # bottom-align; a short view stays short
    sheet.paste(im, (x, y))
    d.text((i * COL_W + 20, ROW_BOTTOM + 10), v.upper(), fill=(0, 0, 0), font=small)
    print(v, "orig", (ow, oh), "->", (nw, nh), "at", (x, y), "scale", round(scale, 3))

sheet.save(OUT, quality=92)
print("ASSEMBLED:", OUT)
