#!/usr/bin/env python3
"""CUT 103 — contact sheets of the TRUE (v2) cells, per beat, for re-gating.
Each cell shown at readable size with its id label. Check: (a) NO panel seam
inside any cell, (b) the old verdicts still hold (B4 angry cells, B6 startled
cells, A vinyl heights), (c) every cell is one coherent panel.
Run: python3 make_contact_sheets.py
Writes: gate/contact-beat-a.png, gate/contact-beat-b.png, gate/contact-beat-c.png
"""
import os
from PIL import Image, ImageDraw

BASE = os.path.dirname(os.path.abspath(__file__))
CELLS = os.path.join(BASE, "drawings", "douga", "cells")
OUT = os.path.join(BASE, "gate")
os.makedirs(OUT, exist_ok=True)

BEATS = {
    "beat-a": [("a1", 12), ("a2", 12), ("a3", 12), ("a4", 12), ("a5", 12), ("a6", 12)],
    "beat-b": [("b1", 12), ("b2r2", 12), ("b3", 12), ("b4", 12), ("b5", 12), ("b6", 12),
               ("b7", 12), ("b8", 12), ("b9", 12), ("b10", 12), ("b11", 12), ("b12", 12)],
    "beat-c": [("c1", 12), ("c3", 12), ("c4", 12), ("c5", 12)],
    "beat-d": [("d1", 12), ("d2", 12), ("d3", 10), ("d4", 12)],
}
THUMB_H = 280
LABEL_H = 22
COLS = 6


def sheet(beat, grids):
    items = []
    for g, n in grids:
        for i in range(1, n + 1):
            items.append((f"{g} c{i:02d}", os.path.join(CELLS, g, f"c{i:02d}.png")))
    # thumb width from aspect: scale to THUMB_H, cap width 320
    thumbs = []
    for label, path in items:
        im = Image.open(path).convert("RGB")
        w, h = im.size
        tw = min(320, int(w * THUMB_H / h))
        thumbs.append((label, im.resize((tw, THUMB_H), Image.LANCZOS)))
    col_w = 320
    rows = (len(thumbs) + COLS - 1) // COLS
    W = COLS * col_w
    H = rows * (THUMB_H + LABEL_H)
    canvas = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(canvas)
    for idx, (label, th) in enumerate(thumbs):
        r, c = divmod(idx, COLS)
        x, y = c * col_w + (col_w - th.width) // 2, r * (THUMB_H + LABEL_H)
        canvas.paste(th, (x, y))
        d.text((c * col_w + 6, y + THUMB_H + 4), label, fill="black")
    out = os.path.join(OUT, f"contact-{beat}.png")
    canvas.save(out)
    print(f"{out}  {W}x{H}  {len(thumbs)} cells")


for beat, grids in BEATS.items():
    sheet(beat, grids)
