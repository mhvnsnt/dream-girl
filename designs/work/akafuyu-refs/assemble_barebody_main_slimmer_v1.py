#!/usr/bin/env python3
"""Assemble the Akafuyu bare-body Sheet 1 (MAIN, SLIMMER) v1 — v2 layout.

One common scale factor (tallest -> 780px), bottom-aligned, 2048x1100,
title + subtitle + view labels. Mirrors
assemble_barebody_pinkhair_slimmer_v2.py.

Best views (eye-verified, 2026-11-16):
  FRONT = front-r4.png (PASS tentative — breasts + vulva drawn, defined
    waist; defects: angry/squinting face, arms merged, breasts large).
  3-4 = 3-4-r7.png (PARTIAL — breasts + butt drawn, the first 3-4 with
    breasts; defects: body heavy, speckles on torso/thigh, white vertical
    line at the left edge (background — the assembly's trim removes it).
  SIDE = side-r5.png (PARTIAL — breast + butt drawn, angle right; defects:
    body heavy, belly prominent, waist not well defined).
  BACK = back-r6.png (PARTIAL — butt + gluteal fold drawn, hair good;
    defects: body heavy, speckles + two white spots on the butt).
Body-weight note: the FRONT (r4, hourglass SPEC) reads slimmer than the
3-4/SIDE/BACK (fresh/stage-2 at d0.50-0.55) — the four views are not
perfectly consistent in weight. Named plainly; a v2 could re-run the
heavier views with the hourglass SPEC at a lower denoise.
"""
import sys
sys.path.insert(0, "/home/hatch/workspace/dream-girl-fresh/tools/image-routes")
from barebody_sheet import _trim_to_figure, SHEET_PINK, VIEWS
from PIL import Image, ImageDraw, ImageFont

D = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-main"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-barebody-sheet-main-v1.jpg"

views = {
    "front": D + "/front-r4.png",
    "3-4": D + "/3-4-r7.png",
    "side": D + "/side-r5.png",
    "back": D + "/back-r6.png",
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

d.text((60, 30), "AKAFUYU — MAIN / DARK HAIR — PHYSIQUE: SLIMMER — BARE BASE BODY",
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
