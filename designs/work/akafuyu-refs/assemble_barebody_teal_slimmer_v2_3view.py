#!/usr/bin/env python3
"""Assemble the Akafuyu bare-body Sheet 3 (TEAL, SLIMMER) v1 — 3-VIEW sheet.

Jay picked "Ship it as a 3-view sheet" (2026-11-15 ~22:54 EST): the 3-4
failed both passes, so the sheet ships with FRONT / SIDE / BACK only.
Same v2 assembly rules as assemble_barebody_teal_slimmer_v2.py (no
trim-to-bbox, 40px pad, per-view heights, bottom-aligned, 2048x1100),
but 3 columns instead of 4. The 3-4 retry runs separately; if it ever
verifies, the 4-view assembly script is the one to re-run.
"""
import sys
sys.path.insert(0, "/home/hatch/workspace/dream-girl-fresh/tools/image-routes")
from barebody_sheet import SHEET_PINK
from PIL import Image, ImageDraw, ImageFont

D = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-teal"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-barebody-sheet-teal-slimmer-v1.jpg"

# Winners, eye-verified (Sheet-2 recolor, round 10, d0.30).
VIEWS = ["front", "side", "back"]
views = {
    "front": D + "/front-r10.png",  # SHA 15f6a984...
    "side": D + "/side-r10.png",    # SHA 6acfcb54...
    "back": D + "/back-r10.png",    # SHA 83a56552...
}

W, H = 2048, 1100
PAD = 40
ROW_Y = 150
ROW_BOTTOM = 1010
ROW_H = ROW_BOTTOM - ROW_Y
COL_W = W // 3

sheet = Image.new("RGB", (W, H), SHEET_PINK)
d = ImageDraw.Draw(sheet)
try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 32)
except Exception:
    font = ImageFont.load_default()
    small = font

d.text((60, 30), "AKAFUYU — TEAL / BLUE HAIR — PHYSIQUE: SLIMMER — BARE BASE BODY",
       fill=(0, 0, 0), font=font)
d.text((60, 90), "FRONT / SIDE / BACK — anatomically complete, no mannequin smoothing",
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
