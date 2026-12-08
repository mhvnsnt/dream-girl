#!/usr/bin/env python3
"""Prep for the Akafuyu NAKED leaning pin-up on AI Horde.

Base: the Gorillaz v1 poster (designs/posters/akafuyu-pinup-gorillaz-v1.webp)
— leaning pin-up pose, big happy smile, full-body portrait, front view.
The v1 is the POSE/composition reference only; the style is OUR show
style (sexy hentai anime, B&W manga ink + screentone on show pink, like
the 3 naked pin-ups). NO teeth (teeth are DROPPED — the v1 has a big
toothy grin, so the prompt + negative must close the mouth).

Method (same as the bare-body / naked-pin-up preps): prepaint the
garments with the poster's skin tone, then de-line the garment outlines
so the model has no garment edge to complete.

The v1 is a COLOR poster (unlike the B&W show posters), so:
  skin = the poster's own warm skin, measured (245, 205, 180)
  coat = leopard tan (median 179,136,84) with black spots
  dress = black zip dress with a silver zipper + a PINK BUTTERFLY
    graphic on the chest (must go — the "butterfly" lesson: the word
    makes the model invent butterflies on the body, and a butterfly
    graphic in the source is worse)
  hair = pink/red, falls over the chest too — the butterfly rule only
    fires inside the central dress box where the local neighbourhood
    is mostly black dress, so the side hair masses are untouched;
    a few chest strands may go, the model redraws hair per prompt.
  KEEP: hair, leg warmers, black platform boots (all BELOW the band).

Garment band (poster y), measured: black+tan heavy y400-1000, skin
dominates y1100-1500 (bare thighs). BAND = (350, 1070).
Full poster is the source (0, 0, 1120, 2240), aspect 0.500.
"""
import os, json
import numpy as np
from PIL import Image

REFS = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs"
OUT = os.path.join(REFS, "pinups-naked")
BASE_PATH = "/home/hatch/workspace/dream-girl-fresh/designs/posters/akafuyu-pinup-gorillaz-v1.webp"
BG = (255, 214, 232)  # show pink
SKIN = (245, 205, 180)  # the v1 poster's warm skin (thigh median 254,210,182; mean 237,197,179)
BOX = (0, 0, 1120, 2240)
BAND = (350, 1070)  # coat + dress (garment band)
BUTTERFLY_BOX = (480, 650, 780, 900)  # central dress box (butterfly sits on the black dress)


def _is_black(px):
    r, g, b = px[:3]
    return r < 90 and g < 90 and b < 90


def _is_tan(px):
    r, g, b = px[:3]
    return 130 < r < 235 and 95 < g < 185 and 60 < b < 150 and r > g > b


def _is_grey(px):
    r, g, b = px[:3]
    mx, mn = max(r, g, b), min(r, g, b)
    lum = (r + g + b) // 3
    return (mx - mn) < 28 and 90 < lum < 210


def _is_pink_graphic(px):
    r, g, b = px[:3]
    return r > 170 and g < 140 and 60 < b < 180 and (r - g) > 70


def prepaint(crop, y0):
    img = crop.convert("RGB")
    w, h = img.size
    data = img.load()
    a = np.asarray(img).astype(int)
    counts = {"black": 0, "tan": 0, "grey": 0, "butterfly": 0}
    lo = max(0, BAND[0] - y0)
    hi = min(h, BAND[1] - y0)
    # black mask for the butterfly neighbourhood rule
    black = (a[:, :, 0] < 90) & (a[:, :, 1] < 90) & (a[:, :, 2] < 90)
    for y in range(lo, hi):
        for x in range(w):
            px = data[x, y]
            if _is_black(px):
                data[x, y] = SKIN
                counts["black"] += 1
            elif _is_tan(px):
                data[x, y] = SKIN
                counts["tan"] += 1
            elif _is_grey(px):
                data[x, y] = SKIN
                counts["grey"] += 1
    # butterfly: pink pixels inside the central dress box whose 25x25
    # neighbourhood is mostly black dress -> the solid graphic, not hair
    bx0, by0, bx1, by1 = BUTTERFLY_BOX
    for y in range(max(lo, by0 - y0), min(hi, by1 - y0)):
        for x in range(bx0, bx1):
            if not _is_pink_graphic(data[x, y]):
                continue
            wy0, wy1 = max(0, y - 12), min(h, y + 13)
            wx0, wx1 = max(0, x - 12), min(w, x + 13)
            if black[wy0:wy1, wx0:wx1].mean() > 0.50:
                data[x, y] = SKIN
                counts["butterfly"] += 1
    return img, counts


def deline(crop, y0):
    """Erase garment OUTLINES in the band. Same as the bare-body preps:
    paint dark/grey pixels with skin, EXCEPT the outer silhouette per
    row (+2px margin)."""
    img = crop.convert("RGB")
    w, h = img.size
    data = img.load()
    a = np.asarray(img).astype(int)
    dist = (abs(a[:, :, 0] - BG[0]) + abs(a[:, :, 1] - BG[1])
            + abs(a[:, :, 2] - BG[2]))
    fig = dist > 45
    lo = max(0, BAND[0] - y0)
    hi = min(h, BAND[1] - y0)
    count = 0
    for y in range(lo, hi):
        row = fig[y]
        xs = np.where(row)[0]
        if len(xs) == 0:
            continue
        left, right = xs[0], xs[-1]
        for x in range(left + 2, right - 1):
            r, g, b = data[x, y][:3]
            mx, mn = max(r, g, b), min(r, g, b)
            lum = (r + g + b) // 3
            if (r < 90 and g < 90 and b < 90) or ((mx - mn) < 28 and 70 < lum < 210):
                data[x, y] = SKIN
                count += 1
    return img, count


def main():
    os.makedirs(OUT, exist_ok=True)
    base = Image.open(BASE_PATH).convert("RGB")
    crop = base.crop(BOX)
    prep, counts = prepaint(crop, BOX[1])
    prep, dcount = deline(prep, BOX[1])
    path = os.path.join(OUT, "leaning-prep.png")
    prep.save(path)
    print("gorillaz-v1: box %s w=%d h=%d aspect=%.3f" % (
        BOX, BOX[2] - BOX[0], BOX[3] - BOX[1],
        (BOX[2] - BOX[0]) / max(1, BOX[3] - BOX[1])))
    print("  prepainted black=%d tan=%d grey=%d butterfly=%d, de-lined %d outline px -> %s"
          % (counts["black"], counts["tan"], counts["grey"], counts["butterfly"], dcount, path))
    json.dump({"box": list(BOX), "band": list(BAND), "butterfly_box": list(BUTTERFLY_BOX),
               "skin": list(SKIN), "prepaint": counts, "deline": dcount, "path": path},
              open(os.path.join(OUT, "leaning-prep-report.json"), "w"), indent=2)
    print("LEANING PREP DONE. Eye-check leaning-prep.png, then run the Horde submit.")


if __name__ == "__main__":
    main()
