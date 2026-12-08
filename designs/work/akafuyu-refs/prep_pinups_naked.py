#!/usr/bin/env python3
"""Prep for Akafuyu NAKED pin-up posters on AI Horde.

Bases: the show posters v2 (I LOVE HIM, front hands-on-hips) and v3
(cow-print dress, 3/4 skirt-lift). The pin-ups are naked, sexy hentai
style, in our art style + her likeness, NO teeth (teeth are DROPPED).
Pose/composition reference is the Gorillaz v1 poster (leaning pin-up,
big happy smile, full-body portrait) — the v1 itself is REJECTED and
is NEVER used as a source, only looked at for the pose.

Method (same as the bare-body preps): prepaint the garments with the
poster's skin tone (WHITE — the show posters are B&W manga ink +
screentone, so their skin is white, not the warm skin of the
turnaround sheets), then de-line the garment outlines so the model
has no garment edge to complete. The Horde prompt carries "light
warm skin", so the output skin reads warm (hentai style) even though
the source skin is white manga skin.

Posters are 1120x2240. The whole poster is the source (no crop) so
the poster composition (title, decorations) survives; only the
footer is excluded by the crop bottom (v2's footer "1995" is a
defect and must not be reproduced).

Garment bands (poster y), measured by solid-color row fractions:
  v2: black tee y533-884, black skirt y978-1222, black boots
    y1821-2188 (KEEP — below the black band). Chain belt (grey)
    at the waist y~950-1000. Belly skin y874-989, legs y1205-1828.
    BLACK_BAND = (520, 1240). GREY_BAND = (900, 1060).
    Crop: (80, 20, 1040, 2195) — keeps the "AKAFUYU" title,
    excludes the footer.
  v3: white cow-print dress with black spots y344-1300 (black spots
    throughout y344-1088), black boots y1772-2199 (KEEP). The dress
    fabric is already white (= skin), so the prepaint only removes
    the black spots/bows/outlines. BLACK_BAND = (330, 1350).
    No grey band (no chain). Crop: full poster (0, 0, 1120, 2240)
    — the figure touches the edges and there is no title/footer.
  De-line band: v2 (520, 1240), v3 (330, 1350) — the torso/pelvis
  garment-outline band, same as the black band.

Skin for prepaint: WHITE (255,255,255), the posters' skin tone.
The de-line preserves the outer silhouette per row (+2px margin),
same as the bare-body preps.
"""
import os, json
import numpy as np
from PIL import Image

REFS = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs"
OUT = os.path.join(REFS, "pinups-naked")
BG = (255, 214, 232)  # show pink
SKIN = (255, 255, 255)  # the show posters' skin (B&W manga white)

POSTERS = {
    # name: (base path, crop box, black band, grey band or None, deline band)
    "v2": ("/home/hatch/workspace/dream-girl-fresh/designs/posters/akafuyu-pinup-show-v2.webp",
           (80, 20, 1040, 2195), (520, 1240), (900, 1060), (520, 1240)),
    "v3": ("/home/hatch/workspace/dream-girl-fresh/designs/posters/akafuyu-pinup-show-v3.webp",
           (0, 0, 1120, 2240), (330, 1350), None, (330, 1350)),
}


def _is_red_graphic(px):
    """The red heart on the v2 tee (a shirt graphic, not skin/hair).
    Red/pink-red: R clearly above G and B. The solid fill is bright
    red; the heart's OUTLINE is a darker red that the first threshold
    missed. The hair is pink/red but it sits OUTSIDE the garment
    bands, so it is never touched."""
    r, g, b = px[:3]
    return r > 120 and g < 140 and b < 140 and (r - g) > 50


def _is_black_garment(px):
    r, g, b = px[:3]
    return r < 90 and g < 90 and b < 90


def _is_grey_garment(px):
    r, g, b = px[:3]
    mx, mn = max(r, g, b), min(r, g, b)
    lum = (r + g + b) // 3
    return (mx - mn) < 28 and 90 < lum < 210


def deline(crop, y0, band):
    """Erase garment OUTLINES in the band (poster y). Same as the
    bare-body preps: paint dark/grey pixels with skin, EXCEPT the
    outer silhouette per row (+2px margin)."""
    img = crop.convert("RGB")
    w, h = img.size
    data = img.load()
    a = np.asarray(img).astype(int)
    dist = (abs(a[:, :, 0] - BG[0]) + abs(a[:, :, 1] - BG[1])
            + abs(a[:, :, 2] - BG[2]))
    fig = dist > 45
    lo = max(0, band[0] - y0)
    hi = min(h, band[1] - y0)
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
    if grey_band:
        y0b, y1b = band(*grey_band)
        for y in range(y0b, y1b):
            for x in range(w):
                if _is_grey_garment(data[x, y]):
                    data[x, y] = SKIN
                    counts["grey"] += 1
    return img, counts


def main():
    os.makedirs(OUT, exist_ok=True)
    report = {}
    for name, (base_path, box, black_band, grey_band, deline_band) in POSTERS.items():
        base = Image.open(base_path).convert("RGB")
        crop = base.crop(box)
        prep, counts = prepaint(crop, box[1], black_band, grey_band)
        prep, dcount = deline(prep, box[1], deline_band)
        path = os.path.join(OUT, "%s-prep.png" % name)
        prep.save(path)
        print("%s: box %s w=%d h=%d aspect=%.3f" % (
            name, box, box[2] - box[0], box[3] - box[1],
            (box[2] - box[0]) / max(1, box[3] - box[1])))
        print("  prepainted black=%d grey=%d red=%d, de-lined %d outline px -> %s"
              % (counts["black"], counts["grey"], counts["red"], dcount, path))
        report[name] = {"box": list(box), "black_band": list(black_band),
                        "grey_band": list(grey_band) if grey_band else None,
                        "prepaint": counts, "path": path}
    json.dump(report, open(os.path.join(OUT, "prep-report.json"), "w"), indent=2)
    print("PINUP PREP DONE. Eye-check the *-prep.png files, then run the Horde submit.")


if __name__ == "__main__":
    main()
