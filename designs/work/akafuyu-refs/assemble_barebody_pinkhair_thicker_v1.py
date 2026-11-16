#!/usr/bin/env python3
"""Assemble the Akafuyu bare-body Sheet 2 (PINK/RED, THICKER) v1 — v2 layout.

Same v2 layout as the slimmer sheet (one common scale factor, so every
figure is the same scale and heads the same size; bottom-aligned; sheet
just tall enough for the row + labels, 2048x1100). The thicker sheet's
views are ALL full-body (the thick base has legs + warmers + boots in
every view), so there is no mid-thigh-crop defect on this sheet.

Best views (eye-verified, 2026-11-15):
  FRONT = front-r2-clean.png (r2 stage-2 d0.48, vulva drawn; red chest
    V + belly mark painted out, 229 px),
  3-4 = 3-4-r4.png (round 4, stage-2 d0.35 on the r3; the r5 stage-2
    d0.45 was WORSE — more drift, white/ghostly torso, yellow blob
    artifacts — so the r4 stands as the best 3-4 after 5 rounds),
  SIDE = side-r2.png (r2 stage-2 d0.38, thicker frame, breast +
    buttock drawn),
  BACK = back-r1-clean.png (r1, butt anatomy + gluteal fold; red
    speckles painted out, 388 px).
"""
import sys
sys.path.insert(0, "/home/hatch/workspace/dream-girl-fresh/tools/image-routes")
from barebody_sheet import _trim_to_figure, SHEET_PINK, VIEWS
from PIL import Image, ImageDraw, ImageFont

D = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-pinkhair-thicker"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-barebody-sheet-pinkhair-thicker-v1.jpg"

views = {
    "front": D + "/front-r2-clean.png",
    "3-4": D + "/3-4-r4.png",
    "side": D + "/side-r2.png",
    "back": D + "/back-r1-clean.png",
}

W, H = 2048, 1100
sheet = Image.new("RGB", (W, H), SHEET_PINK)
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
except Exception:
    font = ImageFont.load_default()
    small = font

d.text((60, 30), "AKAFUYU — PINK/RED HAIR — PHYSIQUE: THICKER — BARE BASE BODY",
       fill=(0, 0, 0), font=font)
d.text((60, 90), "FRONT / 3-4 / SIDE / BACK — anatomically complete, no mannequin smoothing",
       fill=(0, 0, 0), font=small)

# Trim every view, then scale ALL by ONE factor (tallest -> 780px).
trimmed = {}
for v in VIEWS:
    trimmed[v] = _trim_to_figure(Image.open(views[v]).convert("RGB"))
max_h = max(im.size[1] for im in trimmed.values())
factor = 780 / max_h
print("max trimmed height:", max_h, "factor:", round(factor, 3))
row_y = 150
row_bottom = row_y + 780
col_w = W // 4
for i, v in enumerate(VIEWS):
    im = trimmed[v]
    nw = max(1, int(im.size[0] * factor))
    nh = max(1, int(im.size[1] * factor))
    im = im.resize((nw, nh))
    x = i * col_w + (col_w - nw) // 2
    y = row_bottom - nh  # bottom-align
    sheet.paste(im, (x, y))
    d.text((i * col_w + 20, row_bottom + 10), v.upper(), fill=(0, 0, 0), font=small)
    print(v, "trimmed", trimmed[v].size, "->", (nw, nh), "at", (x, y))

sheet.save(OUT, quality=92)
print("ASSEMBLED:", OUT)
