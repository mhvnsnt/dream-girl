#!/usr/bin/env python3
"""Prep for Akafuyu bare-body Sheet 2 (PINK/RED hair, SLIMMER) on AI Horde.

Base: white-top v2 sheet (APPROVED, the benchmark) — 1920x1280, pink/red hair,
white camisole + chain-belt mini skirt, 4 views. The tightest clothed
turnaround she has, so the prepaint is smallest and the silhouette is her
body, not the clothes (the Janae method's key point).

NOTE: this base is NOT grey undergarments (the Janae base was). The garments
here are a WHITE camisole + a BLACK skirt + a silver CHAIN BELT. The prepaint
targets those three colors, in the torso/pelvis bands only, so the hair,
face, leg warmers and boots are never touched.

View boxes are MEASURED from the sheet (not guessed):
  FRONT: (56,208,480,1200) full body, boots at y1199.
  BACK:  (1440,209,1864,1200) full body, boots at y1199.
  3/4 and SIDE: cropped at mid-thigh by the lower panels (the figure ends
  at y~730 where the HEAD AND FACE / PIECES panels start). Their boxes are
  found by column density inside the region (the region edges catch
  neighbouring figures' hair, so a plain bbox is contaminated).
  The 3/4 + SIDE views will be cropped at mid-thigh in the bare-body
  sheet — named as a defect in the notes, per the crop rule (a sheet does
  NOT fail on turnaround crop alone).

Outputs (into OUT dir): {view}-prep.png (the prepainted crop, the Horde
source), plus a prep report printed to stdout (skin RGB + painted counts).
The Horde submit step reads {view}-prep.png.
"""
import os, sys, json
import numpy as np
from PIL import Image

BASE = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-pinkhair-whitetop-v2.webp"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-pinkhair-slimmer"
BG = (255, 214, 232)  # show pink

# Measured boxes (FRONT/BACK clean; 3/4/SIDE found by column density below).
REGIONS = {
    "front": (0, 150, 500, 1200),
    "3-4": (480, 150, 960, 730),
    "side": (960, 150, 1440, 730),
    "back": (1420, 150, 1920, 1200),
}
VIEWS = ("front", "3-4", "side", "back")


def figure_mask(img):
    a = np.asarray(img.convert("RGB")).astype(int)
    dist = (abs(a[:, :, 0] - BG[0]) + abs(a[:, :, 1] - BG[1])
            + abs(a[:, :, 2] - BG[2]))
    return dist > 45


def _contiguous_run(counts, thresh, center):
    """Longest contiguous run of columns/rows with count > thresh that
    contains `center` (the figure's middle). Returns (start, end)."""
    above = counts > thresh
    # Walk left and right from the center while above threshold.
    lo = center
    while lo > 0 and above[lo - 1]:
        lo -= 1
    hi = center
    while hi < len(above) - 1 and above[hi + 1]:
        hi += 1
    return lo, hi + 1


def measure_box(mask, region):
    x0, y0, x1, y1 = region
    sub = mask[y0:y1, x0:x1]
    col_counts = sub.sum(axis=0)
    row_counts = sub.sum(axis=1)
    cx = len(col_counts) // 2
    cy = len(row_counts) // 2
    rx0, rx1 = _contiguous_run(col_counts, 5, cx)
    ry0, ry1 = _contiguous_run(row_counts, 5, cy)
    return (x0 + rx0, y0 + ry0, x0 + rx1, y0 + ry1)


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
    """White camisole: near-white, low saturation. Skin is NOT near-white
    (its R-B is ~50), so skin is never painted."""
    r, g, b = px[:3]
    return r > 210 and g > 200 and b > 190 and (max(r, g, b) - min(r, g, b)) < 25


def _is_black_garment(px):
    """Black skirt: near-black. Boots are also near-black but they sit
    below the pelvis band, so the band restriction protects them."""
    r, g, b = px[:3]
    return r < 90 and g < 90 and b < 90


def _is_grey_garment(px):
    """Silver chain belt: low saturation, mid luminance. Skin is NOT grey
    (its R-B is ~50)."""
    r, g, b = px[:3]
    mx, mn = max(r, g, b), min(r, g, b)
    lum = (r + g + b) // 3
    return (mx - mn) < 28 and 90 < lum < 210


def deline(crop, skin_rgb, y0):
    """Erase the garment OUTLINES in the torso/pelvis bands (sheet y370-735)
    so the model has no garment edge to complete as a top/skirt.
    The failure mode (rounds 1-3): the camisole's lace trim, straps,
    neckline and hem survive the color prepaint as dark lines, and the
    model completes them as a sheer lace top / tutu / polka-dot brief.
    This paints every dark pixel inside the torso/pelvis bands with skin,
    EXCEPT the outer silhouette (the leftmost/rightmost figure pixel in
    each row, plus a 2px margin) — the body's outer shape is preserved,
    the arms keep their outer edge, but all interior garment lines go.
    The belly button and any interior shading go with them; the model
    redraws the anatomy per the prompt. Returns (img, painted_count)."""
    img = crop.convert("RGB")
    w, h = img.size
    data = img.load()
    # Figure mask: anything far from the sheet pink.
    import numpy as np
    a = np.asarray(img).astype(int)
    dist = (abs(a[:, :, 0] - BG[0]) + abs(a[:, :, 1] - BG[1])
            + abs(a[:, :, 2] - BG[2]))
    fig = dist > 45
    lo = max(0, 370 - y0)
    hi = min(h, 735 - y0)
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
            # Near-black outline, OR a grey/silver line (low saturation,
            # mid luminance). The lace trim and the chain links are grey,
            # not black — the near-black test alone misses them. Skin is
            # warm (R-B ~50), hair is pink/red, so neither is grey.
            if (r < 90 and g < 90 and b < 90) or ((mx - mn) < 28 and 70 < lum < 210):
                data[x, y] = skin_rgb
                count += 1
    return img, count


def prepaint(crop, skin_rgb, y0):
    """Paint the garments with skin, using SHEET-y bands (the crops have
    different heights — full-body FRONT/BACK ~966px, cropped 3/4/SIDE
    ~517px — so crop-fraction bands miss the garments on the short
    crops). Sheet y: white camisole 370-570, black skirt 550-735, silver
    chain belt (grey) 540-610. Hair (pink/red), face (skin), thighs,
    leg warmers and boots sit outside these bands and are never touched.
    Returns (img, counts)."""
    img = crop.convert("RGB")
    w, h = img.size
    data = img.load()
    counts = {"white": 0, "black": 0, "grey": 0}

    def band(sheet_y0, sheet_y1):
        lo = max(0, sheet_y0 - y0)
        hi = min(h, sheet_y1 - y0)
        return lo, hi

    # White camisole band (sheet y 370-720): the camisole (370-570) AND the
    # chain links' white/silver interiors, which drape down to y~700. The
    # leg warmers (white, y~950+) sit below this band and are never touched.
    y0b, y1b = band(370, 720)
    for y in range(y0b, y1b):
        for x in range(w):
            if _is_white_garment(data[x, y]):
                data[x, y] = skin_rgb
                counts["white"] += 1
    # Black skirt band (sheet y 540-735): the skirt, plus the chain belt's
    # black outlines at the waist (y540-550, just above the skirt top).
    y0b, y1b = band(540, 735)
    for y in range(y0b, y1b):
        for x in range(w):
            if _is_black_garment(data[x, y]):
                data[x, y] = skin_rgb
                counts["black"] += 1
    # Chain belt band (grey, sheet y 540-610).
    y0b, y1b = band(540, 610)
    for y in range(y0b, y1b):
        for x in range(w):
            if _is_grey_garment(data[x, y]):
                data[x, y] = skin_rgb
                counts["grey"] += 1
    return img, counts


def main():
    os.makedirs(OUT, exist_ok=True)
    base = Image.open(BASE).convert("RGB")
    mask = figure_mask(base)
    report = {}
    for view in VIEWS:
        box = measure_box(mask, REGIONS[view])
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
