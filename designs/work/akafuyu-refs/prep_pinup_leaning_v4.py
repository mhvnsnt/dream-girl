#!/usr/bin/env python3
"""Prep v4 for the Akafuyu NAKED leaning pin-up on AI Horde.

Fixes v3's one remaining defect (eye-checked + measured):
  A leopard-print CUFF survives at the hip (x650-899, y964-1119).
  Two causes, both fixed here:
  (a) The band ended at y1070 but the cuff runs to y1119 — band
      extended to y1125.
  (b) The light-tan fur matched the v3 _is_skin rule (B>110) and was
      protected as skin. Measured: fur B median 86, max 147; thigh
      skin B 5th percentile 179, min 134. v4 requires B>150 for skin,
      so the fur (B<=147) is painted and the skin (B~180) is kept.
      A few shaded skin pixels (B 134-150) lose protection and get
      painted with the flat skin tone — a negligible lighten.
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
BAND = (350, 1140)
BUTTERFLY_BOX = (590, 590, 750, 760)
FACE_BOX = (520, 140, 820, 490)


def _is_pink(px):
    r, g, b = px[:3]
    return r > 160 and g < 150 and b <= 185 and (r - g) > 55 and r > b


def _is_skin(px):
    r, g, b = px[:3]
    return r > 200 and 150 < g < 225 and 150 < b < 210 and r > g and g >= b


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

    bx0, by0, bx1, by1 = BUTTERFLY_BOX
    for y in range(by0, by1):
        for x in range(bx0, bx1):
            if _is_pink(data[x, y]):
                data[x, y] = SKIN
                counts["butterfly"] += 1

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
    print("gorillaz-v1 v4: box %s aspect=%.3f" % (BOX, (BOX[2] - BOX[0]) / (BOX[3] - BOX[1])))
    print("  butterfly=%d aggressive=%d -> %s" % (counts["butterfly"], counts["aggressive"], path))
    json.dump({"box": list(BOX), "band": list(BAND), "butterfly_box": list(BUTTERFLY_BOX),
               "face_box": list(FACE_BOX), "skin": list(SKIN),
               "prepaint": counts, "path": path},
              open(os.path.join(OUT, "leaning-prep-report.json"), "w"), indent=2)
    print("LEANING PREP v4 DONE. Eye-check leaning-prep.png, then run the Horde submit.")


if __name__ == "__main__":
    main()
