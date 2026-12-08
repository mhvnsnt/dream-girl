#!/usr/bin/env python3
"""Prep v3 for the Akafuyu NAKED leaning pin-up on AI Horde.

Fixes v2's two defects (eye-checked):
  1. BLACK RECTANGLE under the chin — the v2 face box (y to 520) ran
     into the dress under the chin, leaving an un-painted black band.
     v3 ends the face exclusion at y490 (just below the chin), so the
     dress under the chin gets painted and no rectangle remains.
  2. HAIR WASHED OUT on the right side — the v2 pink rule missed the
     hair's DEEP RED strands (B<=60), so they were painted skin. v3
     broadens the hair rule to cover deep red too (R>160, G<150,
     B<=185, R-G>55, R>B). The butterfly is painted first, so the
     broader hair rule cannot resurrect it.

Butterfly box (590,590,750,760) and band (350,1070) unchanged from v2.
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
BUTTERFLY_BOX = (590, 590, 750, 760)
FACE_BOX = (520, 140, 820, 490)  # ends just below the chin


def _is_pink(px):
    r, g, b = px[:3]
    return r > 160 and g < 150 and b <= 185 and (r - g) > 55 and r > b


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
    print("gorillaz-v1 v3: box %s aspect=%.3f" % (BOX, (BOX[2] - BOX[0]) / (BOX[3] - BOX[1])))
    print("  butterfly=%d aggressive=%d -> %s" % (counts["butterfly"], counts["aggressive"], path))
    json.dump({"box": list(BOX), "band": list(BAND), "butterfly_box": list(BUTTERFLY_BOX),
               "face_box": list(FACE_BOX), "skin": list(SKIN),
               "prepaint": counts, "path": path},
              open(os.path.join(OUT, "leaning-prep-report.json"), "w"), indent=2)
    print("LEANING PREP v3 DONE. Eye-check leaning-prep.png, then run the Horde submit.")


if __name__ == "__main__":
    main()
