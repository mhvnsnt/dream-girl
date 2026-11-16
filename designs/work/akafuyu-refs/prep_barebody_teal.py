#!/usr/bin/env python3
"""Prep the teal outfit sheet (Sheet 3 TEAL base) for the Horde bare-body run.

Base = designs/media-generation-akafuyu-outfit-teal-v1.webp (1920x1280).
Layout differs from the hallway sheet: HEAD & FACE panel top-LEFT, FRONT
figure bottom-left MID-THIGH CROPPED (no legs/boots), 3/4 / SIDE / BACK
full-body, PIECES bottom strip. The crop rule (2026-11-15) says a sheet
does NOT fail on turnaround crop alone — the FRONT's mid-thigh crop is
fine (the Sheet 2 slimmer v1's 3-4/SIDE were mid-thigh cropped too).

Hair is TEAL/blue-green — NOT black — so the black prepaint does NOT
erase the hair's main color (only its darkest shadows, which are <90 in
all channels, and those are few). NO hair mask is needed. The protection
concern is the black GLASSES (thick black frames on the face, inside the
bands' y-range in 3-4/SIDE) — a FACE exclusion box per view protects the
glasses + eyes + face in every step (prepaint, de-line, torso-clean).

Measured (measure_teal.py, 2026-11-15):
  Boxes (sheet coords): front (113,495,463,960); 3-4 (597,280,946,929);
    side (1070,280,1307,927); back (1463,235,1805,928).
  Garment bands (sheet y): FRONT black (630,905), grey (560,905);
    3-4 black (390,665), grey (390,665); SIDE black (415,645),
    grey (415,645); BACK black (415,625), grey (415,625).
  Face boxes (sheet coords, estimates — verify by viewing the preps):
    FRONT (190,495,390,630); 3-4 (680,280,860,405);
    SIDE (1130,280,1300,405); BACK none (no face).
  Boots (y823-924) and leg warmers (y~750-820) are BELOW the bands —
  never touched. 3-4/SIDE/BACK bottoms are boot sole + 5px.

BOX FIX (v1 preps viewed 2026-11-15 — the first measurement was wrong):
  FRONT: the figure's thighs end y927 and the "FRONT" label is y928-955
    (not "figure ends y955, label y966-969"), so the bottom is y928.
    A solid black bar (the HEAD & FACE panel's bottom edge) spans
    y490-516 across the front column, so the top is y518 (below the bar,
    above the hair top y528). New FRONT box (113,518,463,928).
  3-4 / SIDE: the subtitle's bottom line sits at y280-282, so the tops
    move y280 -> y285 (below the subtitle, hair top y285 kept).

Torso-clean (MAIN v4 lesson): paints the torso region solid skin,
removing the tee/skirt seam lines + the white-heart graphic outline,
while KEEPING the strong-black silhouette outline, the face box, and
the TEAL hair (teal pixels are excluded from the clean — the hair flows
down the back into the torso region in 3-4/SIDE/BACK).

Skin: (254,229,226), sampled from the hallway sheet (same palette).

Writes front/3-4/side/back-prep.png + prep-report.json into
barebody-teal/ (slimmer). The THICKER run copies these preps into
barebody-teal-thicker/ (same base, thicker prompt).
"""
import json, os
import numpy as np
from PIL import Image

SRC = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-teal-v1.webp"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-teal"
os.makedirs(OUT, exist_ok=True)
SKIN = (254, 229, 226)

BOXES = {
    "front": (113, 518, 463, 928),
    "3-4": (597, 285, 946, 929),
    "side": (1070, 285, 1307, 927),
    "back": (1463, 235, 1805, 928),
}
# Per-view garment bands (sheet y): (black_band, grey_band).
BANDS = {
    "front": ((630, 905), (560, 905)),
    "3-4": ((390, 665), (390, 665)),
    "side": ((415, 645), (415, 645)),
    "back": ((415, 625), (415, 625)),
}
# Face exclusion boxes (sheet coords) — never painted in any step.
FACE_BOXES = {
    "front": (190, 495, 390, 630),
    "3-4": (680, 280, 860, 405),
    "side": (1130, 280, 1300, 405),
    "back": None,
}
# Torso-clean rectangles (crop coords). Bottoms stop at the hips — the
# legs are bare skin with anatomy lines (knee creases) that stay.
TORSO_CLEAN = {
    "front": (0, 140, 350, 410),
    "3-4": (0, 130, 349, 450),
    "side": (0, 130, 237, 450),
    "back": (0, 180, 342, 450),
}


def _is_black_garment(px):
    r, g, b = px[:3]
    return r < 90 and g < 90 and b < 90


def _is_grey_chain(px):
    r, g, b = px[:3]
    mx = max(r, g, b); mn = min(r, g, b)
    lum = (r + g + b) / 3
    return (mx - mn) < 28 and 90 < lum < 210


def _is_red_graphic(px):
    r, g, b = px[:3]
    return r > 120 and g < 140 and b < 140 and (r - g) > 50


def _is_dark_outline(px):
    r, g, b = px[:3]
    mx = max(r, g, b); mn = min(r, g, b)
    lum = (r + g + b) / 3
    return (mx - mn) < 28 and 70 < lum < 210


def _face_mask(h, w, box, face_box):
    """Boolean (H,W) mask of the face exclusion box, in crop coords."""
    m = np.zeros((h, w), dtype=bool)
    if face_box is None:
        return m
    x0, y0, _, _ = box
    fx0, fy0, fx1, fy1 = face_box
    cx0, cy0 = max(0, fx0 - x0), max(0, fy0 - y0)
    cx1, cy1 = min(w, fx1 - x0), min(h, fy1 - y0)
    if cx1 > cx0 and cy1 > cy0:
        m[cy0:cy1, cx0:cx1] = True
    return m


def prepaint(crop, y0, black_band, grey_band, excl):
    img = crop.convert("RGB")
    w, h = img.size
    data = img.load()
    counts = {"black": 0, "grey": 0, "red": 0, "face_protected": int(excl.sum())}

    def band(sheet_y0, sheet_y1):
        lo = max(0, sheet_y0 - y0)
        hi = min(h, sheet_y1 - y0)
        return lo, hi

    y0b, y1b = band(*black_band)
    for y in range(y0b, y1b):
        for x in range(w):
            if excl[y, x]:
                continue
            if _is_black_garment(data[x, y]) or _is_red_graphic(data[x, y]):
                if _is_red_graphic(data[x, y]):
                    counts["red"] += 1
                else:
                    counts["black"] += 1
                data[x, y] = SKIN
    y0g, y1g = band(*grey_band)
    for y in range(y0g, y1g):
        for x in range(w):
            if excl[y, x]:
                continue
            if _is_grey_chain(data[x, y]):
                data[x, y] = SKIN
                counts["grey"] += 1
    return img, counts


def deline(img, y0, band_y, excl):
    """Erase garment OUTLINES in the band with skin, preserving the outer
    silhouette + a 2px margin, and NEVER touching the face box."""
    a = np.asarray(img.convert("RGB")).astype(int)
    h, w = a.shape[:2]
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    mx = np.maximum(np.maximum(R, G), B); mn = np.minimum(np.minimum(R, G), B)
    lum = (R + G + B) / 3
    line = ((mx - mn) < 28) & (lum > 70) & (lum < 210)
    PINK = np.array([255, 212, 231])
    dist = np.abs(a - PINK).sum(axis=2)
    fig = dist > 60
    core = fig.copy()
    for _ in range(2):
        pad = np.pad(core, 1, mode="constant")
        core = (pad[1:-1, 1:-1] & pad[:-2, 1:-1] & pad[2:, 1:-1] &
                pad[1:-1, :-2] & pad[1:-1, 2:])
    y0b = max(0, band_y[0] - y0); y1b = min(h, band_y[1] - y0)
    target = line & core & (~excl)
    target[:y0b, :] = False; target[y1b:, :] = False
    out = np.asarray(img.convert("RGB")).copy()
    out[target] = SKIN
    return Image.fromarray(out.astype("uint8")), int(target.sum())


def torso_clean(img, excl, rect):
    """Paint the torso region solid skin, removing seam lines + the
    white-heart graphic outline, while KEEPING the strong-black
    silhouette outline, the face box, and the TEAL hair (teal pixels
    are excluded — the hair flows down the back into the torso region)."""
    a = np.asarray(img.convert("RGB")).astype(int)
    h, w = a.shape[:2]
    PINK = np.array([255, 212, 231])
    dist = np.abs(a - PINK).sum(axis=2)
    fig = dist > 60
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    strong_black = (R < 60) & (G < 60) & (B < 60)
    # Teal hair: green and blue both well above red.
    teal = (G > 80) & (B > 80) & (R < 180) & ((G - R) > 30) & ((B - R) > 30)
    x0, y0, x1, y1 = rect
    x0 = max(0, x0); y0 = max(0, y0); x1 = min(w, x1); y1 = min(h, y1)
    target = np.zeros((h, w), dtype=bool)
    target[y0:y1, x0:x1] = (fig[y0:y1, x0:x1] &
                            (~strong_black[y0:y1, x0:x1]) &
                            (~teal[y0:y1, x0:x1]) &
                            (~excl[y0:y1, x0:x1]))
    out = np.asarray(img.convert("RGB")).copy()
    out[target] = SKIN
    return Image.fromarray(out.astype("uint8")), int(target.sum())


def main():
    base = Image.open(SRC).convert("RGB")
    report = {}
    for view, box in BOXES.items():
        x0, y0, x1, y1 = box
        crop = base.crop(box)
        arr = np.asarray(crop)
        h, w = arr.shape[:2]
        excl = _face_mask(h, w, box, FACE_BOXES[view])
        black_band, grey_band = BANDS[view]
        img, counts = prepaint(crop, y0, black_band, grey_band, excl)
        img, dcount = deline(img, y0, black_band, excl)
        img, tcount = torso_clean(img, excl, TORSO_CLEAN[view])
        img.save(os.path.join(OUT, "%s-prep.png" % view))
        report[view] = {"box": list(box), "size": list(img.size),
                        "prepaint": counts, "delined": dcount,
                        "torso_cleaned": tcount}
        print(view, "box", box, "face_protected_px", int(excl.sum()),
              "painted", counts, "delined", dcount,
              "torso_cleaned", tcount, flush=True)
    with open(os.path.join(OUT, "prep-report.json"), "w") as f:
        json.dump(report, f, indent=2)
    print("DONE — teal preps in", OUT)


if __name__ == "__main__":
    main()
