#!/usr/bin/env python3
"""Assemble the Akafuyu bare-body Sheet 2 (PINK/RED, SLIMMER) v1 — v2 layout.

Fixes the v1 assembly's layout problem: the shared assemble_sheet scales
every view to the SAME height, so the mid-thigh-cropped 3-4/SIDE views (short
in the source) blew up much larger than the full-body FRONT/BACK, and the
sheet was half empty pink at the bottom (no face plates/pieces in v1).
This version scales ALL views by ONE common factor (so every figure is the
same scale, heads the same size) and bottom-aligns them, and makes the sheet
just tall enough for the row + labels (2048x1100).

Best views (eye-verified, 2026-11-15):
  FRONT = front-r6.png, 3-4 = 3-4-r6.png, SIDE = side-r6.png,
  BACK = back-r2-clean.png.
"""
import sys
sys.path.insert(0, "/home/hatch/workspace/dream-girl-fresh/tools/image-routes")
from barebody_sheet import _trim_to_figure, SHEET_PINK, VIEWS
from PIL import Image, ImageDraw, ImageFont

D = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-pinkhair-slimmer"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-barebody-sheet-pinkhair-slimmer-v1.jpg"

views = {
    "front": D + "/front-r6.png",
    "3-4": D + "/3-4-r6.png",
    "side": D + "/side-r6.png",
    "back": D + "/back-r2-clean.png",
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

d.text((60, 30), "AKAFUYU — PINK/RED HAIR — PHYSIQUE: SLIMMER — BARE BASE BODY",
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
