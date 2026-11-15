#!/usr/bin/env python3
"""CUT 106 — contact sheets of the TRUE cells, per beat, for re-gating.
Check: (a) NO panel seam inside any cell, (b) caption legible in every
slotted A/B cell, (c) every slotted cell is one coherent panel,
(d) turn arc flows C1->C2->K3->C3->C4->C5->C6r2->C6.
Writes: gate/contact-beat-a.png, gate/contact-beat-b.png,
gate/contact-beat-c1.png, gate/contact-beat-c2.png
"""
import os
from PIL import Image, ImageDraw

BASE = os.path.dirname(os.path.abspath(__file__))
CELLS = os.path.join(BASE, "drawings", "douga", "cells")
OUT = os.path.join(BASE, "gate")
os.makedirs(OUT, exist_ok=True)

BEATS = {
    "beat-a": [("a1", 12), ("a2", 12), ("a3", 12), ("a4", 12), ("a5", 12), ("a6", 12)],
    "beat-b": [("b1", 12), ("b2", 12), ("b3", 12), ("b4", 12), ("b5", 12), ("b6", 12)],
    "beat-c1": [("c1", 12), ("c2", 12), ("c3", 12), ("c4", 12)],
    "beat-c2": [("c5", 12), ("c6", 12), ("c6r2", 12)],
}
THUMB_H = 280
LABEL_H = 22
COLS = 6


def sheet(beat, grids):
    items = []
    for g, n in grids:
        for i in range(1, n + 1):
            items.append((f"{g} c{i:02d}", os.path.join(CELLS, g, f"c{i:02d}.png")))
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
