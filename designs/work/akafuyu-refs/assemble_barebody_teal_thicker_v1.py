#!/usr/bin/env python3
"""Assemble the Akafuyu bare-body Sheet 3 (TEAL, THICKER) v1 — v2 layout.

One common scale factor (tallest -> 780px), bottom-aligned, 2048x1100,
title + subtitle + view labels. Mirrors
assemble_barebody_main_slimmer_v1.py.

Best views (eye-verified, 2026-11-16):
  FRONT = front-r2.png (PARTIAL — breasts + vulva drawn, face visible
    (the r1 striped face-cover is gone), hair teal, glasses good, clearly
    thicker; defects: blue/teal pendant on the belly, a white drippy
    shape on the torso, garbled background at the bottom corners, body
    very heavy).
  3-4 = 3-4-r1.png (PARTIAL — breasts + vulva drawn, hair/glasses/boots
    good, clearly thicker; defects: it is a FRONT view, not a 3-4 — the
    model rotates the TEAL 3-4 to front in both r1 and r2; the r2 has an
    open mouth, so the r1 (closed mouth) is the keeper).
  SIDE = side-r1.png (PARTIAL — angle right, breast + butt drawn,
    hair/glasses/boots good, clearly thicker; defects: body very heavy,
    hand slightly garbled, a dark red background shape).
  BACK = back-r1-clean.png (PARTIAL — angle right, butt drawn, hair/legs/
    boots good, clearly thicker; the two white butt spots were painted
    out; defects: minor speckles remain, body very heavy).
Body note: all four views read clearly thicker than the TEAL slimmer —
the TEAL's heavy bias works for the thicker. The 3-4 angle is the one
persistent defect (both rounds came back front-facing).
"""
import sys
sys.path.insert(0, "/home/hatch/workspace/dream-girl-fresh/tools/image-routes")
from barebody_sheet import _trim_to_figure, SHEET_PINK, VIEWS
from PIL import Image, ImageDraw, ImageFont

D = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-teal-thicker"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-barebody-sheet-teal-thicker-v1.jpg"

views = {
    "front": D + "/front-r2.png",
    "3-4": D + "/3-4-r1.png",
    "side": D + "/side-r1.png",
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

d.text((60, 30), "AKAFUYU — TEAL / BLUE HAIR — PHYSIQUE: THICKER — BARE BASE BODY",
       fill=(0, 0, 0), font=font)
d.text((60, 90), "FRONT / 3-4 / SIDE / BACK — anatomically complete, no mannequin smoothing",
       fill=(0, 0, 0), font=small)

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
