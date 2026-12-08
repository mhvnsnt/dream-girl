#!/usr/bin/env python3
"""Prep v2 for the Akafuyu NAKED leaning pin-up on AI Horde.

Fixes v1's two defects (eye-checked):
  1. The PINK BUTTERFLY on the chest SURVIVED v1 — the neighbourhood
     rule only caught its edges (its interior has pink neighbours, not
     black). v2 paints ALL pink pixels inside the TIGHT butterfly box
     (measured from a 2x chest crop: x 590-750, y 590-760) with skin.
     No hair lives in that box (side hair masses are outside it).
  2. The leopard coat left a SPECKLED texture (dark-brown spot outlines
     fell between the black and tan thresholds). v2 uses an AGGRESSIVE
     clean in the garment band: paint with skin any pixel that is not
     hair, not skin, not show-pink background — outside the face box
     (the face stays as-is for likeness; the model redraws the mouth
     closed per prompt). Hair outlines in the band go too (acceptable
     — the model redraws hair per prompt at d0.50).

Base: the Gorillaz v1 poster (1120x2240). Skin = poster's warm skin
(245, 205, 180). Garment band y 350-1070. KEEP: hair, face, leg
warmers, black platform boots (below the band).
"""
import os, json
import numpy as np
from PIL import Image

REFS = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs"
OUT = os.path.join(REFS, "pinups-naked")
BASE_PATH = "/home/hatch/workspace/dream-girl-fresh/designs/posters/akafuyu-pinup-gorillaz-v1.webp"
BG = (255, 214, 232)  # show pink
SKIN = (245, 205, 180)
BOX = (0, 0, 1120, 2240)
BAND = (350, 1070)
BUTTERFLY_BOX = (590, 590, 750, 760)  # tight, measured from the 2x chest crop
FACE_BOX = (520, 140, 820, 520)  # face stays as-is


def _is_pink(px):
    r, g, b = px[:3]
    return r > 170 and g < 140 and 60 < b < 180 and (r - g) > 70


def _is_skin(px):
    r, g, b = px[:3]
    return r > 200 and 150 < g < 225 and 110 < b < 205 and r > g and g >= b


def _is_bg(px):
    r, g, b = px[:3]
    return abs(r - BG[0]) + abs(g - BG[1]) + abs(b - BG[2]) < 45


def main():
    os.makedirs(OUT, exist_ok=True)
    base = Image.open(BASE_PATH).convert("RGB")
    img = base.crop(BOX).convert("RGB")
    w, h = img.size
    data = img.load()
    counts = {"butterfly": 0, "aggressive": 0}

    # 1. Butterfly: all pink inside the tight box -> skin.
    bx0, by0, bx1, by1 = BUTTERFLY_BOX
    for y in range(by0, by1):
        for x in range(bx0, bx1):
            if _is_pink(data[x, y]):
                data[x, y] = SKIN
                counts["butterfly"] += 1

    # 2. Aggressive clean in the band, outside the face box.
    fx0, fy0, fx1, fy1 = FACE_BOX
    lo, hi = BAND
    for y in range(lo, hi):
        for x in range(w):
            if fx0 <= x < fx1 and fy0 <= y < fy1:
                continue  # face stays
            px = data[x, y]
            if _is_pink(px) or _is_skin(px) or _is_bg(px):
                continue
            data[x, y] = SKIN
            counts["aggressive"] += 1

    path = os.path.join(OUT, "leaning-prep.png")
    img.save(path)
    print("gorillaz-v1 v2: box %s aspect=%.3f" % (BOX, (BOX[2] - BOX[0]) / (BOX[3] - BOX[1])))
    print("  butterfly=%d aggressive=%d -> %s" % (counts["butterfly"], counts["aggressive"], path))
    json.dump({"box": list(BOX), "band": list(BAND), "butterfly_box": list(BUTTERFLY_BOX),
               "face_box": list(FACE_BOX), "skin": list(SKIN),
               "prepaint": counts, "path": path},
              open(os.path.join(OUT, "leaning-prep-report.json"), "w"), indent=2)
    print("LEANING PREP v2 DONE. Eye-check leaning-prep.png, then run the Horde submit.")


if __name__ == "__main__":
    main()
