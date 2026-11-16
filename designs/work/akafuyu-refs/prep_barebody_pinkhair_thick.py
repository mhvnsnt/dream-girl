#!/usr/bin/env python3
"""Prep for Akafuyu bare-body Sheet 2 (PINK/RED hair, THICKER) on AI Horde.

Base: white-top THICK v1 sheet (APPROVED) — 1920x1280, pink/red hair,
white camisole + chain-belt mini skirt, 4 views, thicker body.

LAYOUT (measured — this sheet is NOT the v2 layout): all four figures
are FULL BODY on the left (x0-1300); the HEAD & FACE / PIECES panels
are on the right (x1360-1900). The v2 sheet's 3-4/SIDE were cropped at
mid-thigh by lower panels — that does NOT apply here. All four views
in this sheet have legs + warmers + boots, so the bare-body sheet
has no mid-thigh crop defect.

Boxes are HARDCODED from measurement (the v2 prep's measure_box
contiguous-run breaks on this sheet: the skin is close to the sheet
pink, so skin rows have <=5 figure pixels and the runs stop at skin
gaps — back y544-562, front boots y1114-1127 — and the figures touch
their neighbours at the region edges, so the runs merge).
  Column runs (figure px, y300-1200, x<1360): FRONT x57-374,
  3-4 x420-638, SIDE x709-931, BACK x995-1274. Hair tops (after the
  title/subtitle gaps): front y300, 3-4 y309, side y307, back y311.
  Boots end y1199; the view labels ("FRONT" etc.) start ~y1200.
  Boxes add a ~5px pink margin. Top y315 clears the "FOUR VIEWS" /
  title text (which runs to ~y310) at the cost of ~5-15px of hair
  wisps. Bottom y1120 sits in the pink gap between the boot soles
  (which end ~y1113 — the figure-row gaps at y1113-1128 in all four
  views) and the view labels ("FRONT" etc., which start ~y1128), so
  the labels stay out of the crops.
  FRONT: (52,324,379,1120). 3-4: (415,315,643,1120).
  SIDE: (704,315,936,1120). BACK: (990,315,1279,1120).

Garment bands (sheet y), measured by solid-color row fractions on the
CORRECT figure x-ranges:
  white camisole: front y515-616, 3-4 y523-616, side y525-615,
    back y564-601 -> white band 490-700 (covers the camisole in all
    views + the chain links' white/silver interiors draping down;
    leg warmers sit at y893+ and are never touched).
  black skirt: front y620-752, 3-4 y615-751, side y617-748,
    back y601-734 -> black band 590-770 (boots start y~970, safe).
  silver chain belt: at the waist just above each skirt top,
    grey runs y488-656 across views -> grey band 480-670.
  de-line band (torso/pelvis outlines): 480-770.

Same prepaint + de-line as the slimmer prep (prep_barebody_pinkhair.py):
paint the garments with skin, then erase the garment outlines so the
model has no garment edge to complete. Skin is sampled per crop.
"""
import os, sys, json
import numpy as np
from PIL import Image

BASE = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-pinkhair-whitetop-thick-v1.webp"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-pinkhair-thicker"
BG = (255, 214, 232)  # show pink

# Measured boxes (see docstring). Do NOT use measure_box on this sheet.
BOXES = {
    "front": (52, 324, 379, 1120),
    "3-4": (415, 315, 643, 1120),
    "side": (704, 315, 936, 1120),
    "back": (990, 315, 1279, 1120),
}
VIEWS = ("front", "3-4", "side", "back")
# Sheet-y garment bands (measured, see docstring).
WHITE_BAND = (490, 700)
BLACK_BAND = (590, 770)
GREY_BAND = (480, 670)
DELINE_BAND = (480, 770)


def _is_skin(px):
    r, g, b = px[:3]
    return r > 110 and r > g > b and (r - b) > 25 and (r - g) < 70


def sample_skin(img):
    small = img.convert("RGB").resize((120, 120))
    px = [p for p in small.getdata() if _is_skin(p)]
    if len(px) < 50:
        raise ValueError("could not sample skin: fewer than 50 skin-like pixels")
    px.sort()
    return px[len(px) // 2]


def _is_white_garment(px):
    r, g, b = px[:3]
    return r > 210 and g > 200 and b > 190 and (max(r, g, b) - min(r, g, b)) < 25


def _is_black_garment(px):
    r, g, b = px[:3]
    return r < 90 and g < 90 and b < 90


def _is_grey_garment(px):
    r, g, b = px[:3]
    mx, mn = max(r, g, b), min(r, g, b)
    lum = (r + g + b) // 3
    return (mx - mn) < 28 and 90 < lum < 210


def deline(crop, skin_rgb, y0):
    """Erase garment OUTLINES in the torso/pelvis band (sheet y480-770).
    Same as the slimmer prep: paint every dark/grey pixel inside the
    band with skin, EXCEPT the outer silhouette (leftmost/rightmost
    figure pixel per row + 2px margin)."""
    img = crop.convert("RGB")
    w, h = img.size
    data = img.load()
    a = np.asarray(img).astype(int)
    dist = (abs(a[:, :, 0] - BG[0]) + abs(a[:, :, 1] - BG[1])
            + abs(a[:, :, 2] - BG[2]))
    fig = dist > 45
    lo = max(0, DELINE_BAND[0] - y0)
    hi = min(h, DELINE_BAND[1] - y0)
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
                data[x, y] = skin_rgb
                count += 1
    return img, count


def prepaint(crop, skin_rgb, y0):
    img = crop.convert("RGB")
    w, h = img.size
    data = img.load()
    counts = {"white": 0, "black": 0, "grey": 0}

    def band(sheet_y0, sheet_y1):
        lo = max(0, sheet_y0 - y0)
        hi = min(h, sheet_y1 - y0)
        return lo, hi

    y0b, y1b = band(*WHITE_BAND)
    for y in range(y0b, y1b):
        for x in range(w):
            if _is_white_garment(data[x, y]):
                data[x, y] = skin_rgb
                counts["white"] += 1
    y0b, y1b = band(*BLACK_BAND)
    for y in range(y0b, y1b):
        for x in range(w):
            if _is_black_garment(data[x, y]):
                data[x, y] = skin_rgb
                counts["black"] += 1
    y0b, y1b = band(*GREY_BAND)
    for y in range(y0b, y1b):
        for x in range(w):
            if _is_grey_garment(data[x, y]):
                data[x, y] = skin_rgb
                counts["grey"] += 1
    return img, counts


def main():
    os.makedirs(OUT, exist_ok=True)
    base = Image.open(BASE).convert("RGB")
    report = {}
    for view in VIEWS:
        box = BOXES[view]
        crop = base.crop(box)
        skin = sample_skin(crop)
        prep, counts = prepaint(crop, skin, box[1])
        prep, dcount = deline(prep, skin, box[1])
        path = os.path.join(OUT, "%s-prep.png" % view)
        prep.save(path)
        total = sum(counts.values())
        print("%s: box %s w=%d h=%d aspect=%.3f" % (
            view, box, box[2] - box[0], box[3] - box[1],
            (box[2] - box[0]) / max(1, box[3] - box[1])))
        print("  skin RGB %s, prepainted white=%d black=%d grey=%d total=%d, de-lined %d outline px -> %s"
              % (skin, counts["white"], counts["black"], counts["grey"], total, dcount, path))
        report[view] = {"box": list(box), "skin": list(skin),
                        "prepaint": counts, "path": path}
    json.dump(report, open(os.path.join(OUT, "prep-report.json"), "w"), indent=2)
    print("PREP DONE. Eye-check the *-prep.png files, then run the Horde submit.")


if __name__ == "__main__":
    main()
