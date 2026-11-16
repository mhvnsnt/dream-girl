#!/usr/bin/env python3
"""Prep the hallway sheet (Sheet 1 MAIN base) for the Horde bare-body run.

Hallway sheet layout (1920x1280): four full-body figures on the left
(FRONT/3-4/SIDE/BACK), HEAD & FACE panel top-right, PIECES panel
middle-right, OUTFIT bar at the bottom. All four figures are
full-body with legs + tan furry boots. The outfit: black zip-up
jacket (open) + black "I LOVE NY" tee (red heart) + black buckled
strapped mini skirt + silver chain belt.

Measured boxes (measure_hallway.py, 2026-11-15):
  figure columns: FRONT x51-372, 3-4 x405-634, SIDE x681-920,
    BACK x974-1274. (x1343-1359 is the PIECES panel edge — ignored.)
  hair tops: FRONT y306 (clean — the front column does not overlap
    the title). The 3-4/SIDE/BACK "y209" readings are the TITLE TEXT
    (the title's x-range overlaps those columns), not the hair; the
    true hair starts ~y280. Crop top y270 excludes the title (ends
    ~y260) and includes all the hair.
  boot soles: FRONT y1153, 3-4 y1190, SIDE y1196, BACK y1194.
    Crop bottom y1200 includes the boots, excludes the view labels.
  garment bands (black jacket/tee/skirt, all contiguous):
    FRONT y321-776, 3-4 y322-786, SIDE y327-786, BACK y328-781
    -> BLACK_BAND (320, 790). Chain belt (silver/grey) y~570-780
    -> GREY_BAND (560, 790). Red heart on the FRONT tee y507-524
    (front only) -> red paint inside the black band.
  de-line band (320, 790): erases the jacket/tee/skirt outlines so
    the model has no garment edge to complete.
  The tan furry boots (y850-1150) are BELOW the bands — never
    touched (footwear is kept, like the warmers/boots on the
    white-top sheets).

Skin: sampled from the hallway sheet (light warm skin). The preps
are eye-checked before any Horde submission.
"""
import json, os
import numpy as np
from PIL import Image

SRC = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-hallway-v1.webp"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-main"
os.makedirs(OUT, exist_ok=True)
SKIN = (254, 229, 226)

# (x0, y0, x1, y1) — 5px pink margin on x, top y270 (title excluded),
# bottom y1200 (boots in, labels out).
BOXES = {
    "front": (46, 270, 377, 1200),
    "3-4": (400, 270, 639, 1200),
    "side": (676, 270, 925, 1200),
    "back": (969, 270, 1279, 1200),
}
BLACK_BAND = (320, 790)
GREY_BAND = (560, 790)
DELINE_BAND = (320, 790)


def _is_black_garment(px):
    r, g, b = px[:3]
    return r < 90 and g < 90 and b < 90


def _is_grey_chain(px):
    r, g, b = px[:3]
    mx = max(r, g, b); mn = min(r, g, b)
    lum = (r + g + b) / 3
    return (mx - mn) < 28 and 90 < lum < 210


def _is_red_graphic(px):
    """The red heart on the FRONT tee (a shirt graphic, not skin/hair).
    The hair is dark with blonde streaks (not red), so it is never
    mistaken for the heart."""
    r, g, b = px[:3]
    return r > 120 and g < 140 and b < 140 and (r - g) > 50


def _is_dark_outline(px):
    r, g, b = px[:3]
    mx = max(r, g, b); mn = min(r, g, b)
    lum = (r + g + b) / 3
    return (mx - mn) < 28 and 70 < lum < 210


def prepaint(crop, y0, black_band, grey_band):
    img = crop.convert("RGB")
    w, h = img.size
    data = img.load()
    counts = {"black": 0, "grey": 0, "red": 0}

    def band(sheet_y0, sheet_y1):
        lo = max(0, sheet_y0 - y0)
        hi = min(h, sheet_y1 - y0)
        return lo, hi

    y0b, y1b = band(*black_band)
    for y in range(y0b, y1b):
        for x in range(w):
            if _is_black_garment(data[x, y]) or _is_red_graphic(data[x, y]):
                if _is_red_graphic(data[x, y]):
                    counts["red"] += 1
                else:
                    counts["black"] += 1
                data[x, y] = SKIN
    y0g, y1g = band(*grey_band)
    for y in range(y0g, y1g):
        for x in range(w):
            if _is_grey_chain(data[x, y]):
                data[x, y] = SKIN
                counts["grey"] += 1
    return img, counts


def deline(img, y0, band_y):
    """Erase garment OUTLINES (near-black and grey/silver lines) in the
    torso/pelvis band with skin, preserving the outer silhouette + a
    2px margin so the figure's shape is not eaten."""
    a = np.asarray(img.convert("RGB")).astype(int)
    h, w = a.shape[:2]
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    mx = np.maximum(np.maximum(R, G), B); mn = np.minimum(np.minimum(R, G), B)
    lum = (R.astype(int) + G + B) / 3
    dark = ((mx - mn) < 28) & (lum > 70) & (lum < 210)
    y0b = max(0, band_y[0] - y0); y1b = min(h, band_y[1] - y0)
    # silhouette mask: any non-sheet-pink pixel
    pink = np.array([255, 212, 231])
    sil = np.abs(a - pink).sum(axis=2) > 60
    # erode the silhouette by 2px so the outer edge survives
    from numpy.lib.stride_tricks import sliding_window_view
    core = sil.copy()
    core[1:-1, 1:-1] &= sil[:-2, 1:-1] & sil[2:, 1:-1] & sil[1:-1, :-2] & sil[1:-1, 2:]
    core[1:-1, 1:-1] &= sil[:-2, :-2] & sil[:-2, 2:] & sil[2:, :-2] & sil[2:, 2:]
    target = dark.copy()
    target[:y0b, :] = False
    target[y1b:, :] = False
    target &= core
    a[target] = SKIN
    return Image.fromarray(a.astype(np.uint8)), int(target.sum())


def main():
    sheet = Image.open(SRC).convert("RGB")
    report = {}
    for view, (x0, y0, x1, y1) in BOXES.items():
        crop = sheet.crop((x0, y0, x1, y1))
        img, counts = prepaint(crop, y0, BLACK_BAND, GREY_BAND)
        img, dcount = deline(img, y0, DELINE_BAND)
        path = os.path.join(OUT, "%s-prep.png" % view)
        img.save(path)
        report[view] = {"box": [x0, y0, x1, y1], "size": list(img.size),
                        "prepaint": counts, "delined": dcount}
        print("%s: box %s w=%d h=%d aspect=%.3f" % (
            view, (x0, y0, x1, y1), img.size[0], img.size[1],
            img.size[0] / img.size[1]))
        print("  prepainted black=%d grey=%d red=%d, de-lined %d outline px -> %s"
              % (counts["black"], counts["grey"], counts["red"], dcount, path))
    json.dump(report, open(os.path.join(OUT, "prep-report.json"), "w"), indent=2)
    print("HALLWAY PREP DONE. Eye-check the *-prep.png files, then run the Horde submit.")


if __name__ == "__main__":
    main()
