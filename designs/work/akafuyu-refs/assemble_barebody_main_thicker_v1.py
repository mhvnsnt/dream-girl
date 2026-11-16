#!/usr/bin/env python3
"""Assemble the Akafuyu bare-body Sheet 1 (MAIN, THICKER) v1 — v2 layout.

One common scale factor (tallest -> 780px), bottom-aligned, 2048x1100,
title + subtitle + view labels. Mirrors
assemble_barebody_main_slimmer_v1.py.

Best views (eye-verified, 2026-11-16):
  FRONT = front-r2.png (PARTIAL — breasts + vulva drawn, clearly thicker
    than the slimmer, hair dark with blonde, boots tan; defects: body
    VERY heavy (belly enormous), face hidden behind the breasts, vulva
    only a small mark).
  3-4 = 3-4-r1-clean.png (PARTIAL — breasts drawn, clearly thicker,
    face/hair/boots good; the "SUP" garble + red speckles were painted
    out by paintout_main_thick_34_r1.py; defects: a faint rectangle edge
    where the text box was + one small dark dot, body very heavy).
  SIDE = side-r6.png (PARTIAL — the thicken-the-slimmer stage-2: the
    MAIN slimmer's SIDE r5 copied in and stage-2'd with the THICKER SPEC
    at d0.50, new seed after the first r6 was CENSORED. Breasts + butt
    drawn, angle right, clearly thicker than the slimmer; defects: body
    very heavy, colorful garbles around the figure, a "?" mark at the
    top-right, arms merged).
  BACK = back-r2.png (PARTIAL — butt drawn (large cheeks + gluteal fold),
    hair/legs/boots good, clearly thicker; defects: torso flat, two white
    spots on the butt, speckles on thighs, body very heavy).
Body note: all four views read clearly thicker than the MAIN slimmer —
the thicker frame is consistent. The SIDE took 6 rounds (r1 censored,
r2/r3/r4 flat blobs, r5 garbled back view, r6 censored then re-run) —
the thicken-the-slimmer stage-2 is the method that worked for the SIDE.
"""
import sys
sys.path.insert(0, "/home/hatch/workspace/dream-girl-fresh/tools/image-routes")
from barebody_sheet import _trim_to_figure, SHEET_PINK, VIEWS
from PIL import Image, ImageDraw, ImageFont

D = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-main-thicker"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-barebody-sheet-main-thicker-v1.jpg"

views = {
    "front": D + "/front-r2.png",
    "3-4": D + "/3-4-r1-clean.png",
    "side": D + "/side-r6.png",
    "back": D + "/back-r2.png",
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

d.text((60, 30), "AKAFUYU — MAIN / DARK HAIR — PHYSIQUE: THICKER — BARE BASE BODY",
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
