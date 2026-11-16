#!/usr/bin/env python3
"""Prep the hallway sheet (Sheet 1 MAIN base) for the Horde bare-body run — v4, CAPPED-ANCHOR + TORSO-CLEAN.

Fixes the v2 prep's garment problem. Round 1 (from the v2 preps) FAILED
on all four views: the model KEPT the garments. The v2 hair mask (BFS on
connected dark pixels) filled not just the hair but also the black jacket
back and skirt (same color, touching the hair), so the prep still showed
large black garment regions — and the model kept them (FRONT invented a
sweater from the "I LOVE NY" text outline; 3-4/SIDE kept the black jacket
back + invented a dotted white garment; BACK kept the whole outfit:
jacket + black shorts). Lesson: the model removes a garment ONLY when the
prep shows skin there; a black garment region in the prep is kept.

v3 CAPPED-ANCHOR: protect ONLY the hair's TOP (the dark anchor the model
uses for hair color) and paint EVERYTHING else, garments included:
  FRONT: fringe only (140,300)-(280,400) — above the jacket, no garment
    there. The side locks are NOT protected (their shape survives as pale
    strands + blonde streaks; the prompt recolors them dark).
  3-4 / SIDE: upper hair only, bottom capped at y450 (above the jacket's
    main mass). The hair below y450 is painted pale; the dark top anchors
    the hair color.
  BACK: upper hair only, bottom capped at y600 (above the skirt top).
    The skirt (y600-780) is fully painted out; the hair's main mass
    (y280-600) stays dark.
The v1 prep (no mask at all) erased the hair entirely; v3 keeps the dark
hair anchor while removing every garment. The "I LOVE NY" text outline is
painted out by the prepaint + de-line (it was the sweater trigger in r1).

v4 adds TORSO-CLEAN (round-1 lesson). Round 1 (from the v3 preps) FAILED
on all four views: the model KEPT/INVENTED garments. The FRONT's "I LOVE NY"
text + heart outline SURVIVED the de-line and the model completed it as a
sweater (with a garbled "CUEIM" graphic); the 3-4/SIDE kept the black jacket
back and invented dotted/white garments; the BACK kept the whole outfit
(jacket + black shorts). The v3 preps' torso still carries the jacket's
grey SEAM lines + the text outline — internal lines that signal "garment"
to the model. TORSO-CLEAN paints the torso region solid skin, removing
every internal line (text, heart, seams) while KEEPING the strong-black
silhouette outline and the dark hair anchor. Mask: inside the per-view
torso rectangle, non-pink (inside the figure), NOT strong-black (R,G,B
all < 60 keeps the silhouette), NOT in the hair mask. The breasts and
anatomy are drawn by the model on the clean skin; the silhouette (the
jacket's loose outline) is reshaped by the model at denoise 0.50, as in
the Sheet 2 run.

HAIR-SAFE METHOD (measured, not guessed):
  The hair is a CONNECTED dark mass hanging from the head. The garments are
  separate dark masses. A flood fill (BFS, 8-connectivity) on dark pixels,
  seeded from the hair crown at the top of each crop and restricted to a
  per-view hair ROI (measured from the sheet's dark runs), traces exactly
  the hair — locks, fringe, and the long back hair — and nothing else.
  Every pixel in the hair mask is EXCLUDED from the black/grey prepaint
  AND from the de-line step. The garments outside the mask are painted
  with skin exactly as in v1, so the model still sees "garment gone".

  Hair ROIs (sheet coords, from the dark-run measurement):
    FRONT: fringe (140,300)-(280,400) + left lock (60,300)-(145,750)
           + right lock (275,300)-(370,750). The central torso
           (x145-275, y400-790) is OUTSIDE every ROI, so the jacket/tee
           still get painted. The sleeves inside the lock ROIs are only
           protected where they touch the lock (a few outline pixels).
    3-4:   (400,280)-(540,660) — hair flows down the left/back side.
           Torso front (x540-639) is outside.
    SIDE:  (690,280)-(820,660) — hair flows down the left/back side.
           Torso front (x820-925) is outside.
    BACK:  (1035,280)-(1220,730) — the long central hair mass. The
           sleeves (x969-1040, x1215-1279) and the skirt below y730 are
           outside, so they still get painted.

CROP FIXES (also v1 defects — the v1 boxes included the view labels):
  The subtitle text ends y285 in the 3-4/SIDE/BACK columns, so those tops
  move to y290 (FRONT keeps y270 — no subtitle in that column, hair top
  y306). Bottoms are per-view = boot sole + 5px, measured from the TAN
  boot pixels (the boots end y1096-1098 in every view — the v1/v2
  bottoms y1135-1201 were read off the LABEL runs, not the boots, so the
  "FRONT"/"BACK" labels and the outfit bar stayed in the crops):
  FRONT sole y1097 -> 1102, 3-4 sole y1098 -> 1103,
  SIDE sole y1097 -> 1102, BACK sole y1096 -> 1101.
  The view labels start y~1112, so they stay out of every crop.

Boxes (sheet coords):
  front (46,270,377,1102)  3-4 (400,290,639,1103)
  side  (676,290,925,1102) back (969,290,1279,1101)

Garment bands (unchanged from v1 — measured):
  BLACK_BAND (320,790) — black jacket/tee/skirt. GREY_BAND (560,790) —
  silver chain belt. DELINE_BAND (320,790) — garment outlines.
  The tan furry boots (y850+) are BELOW the bands — never touched.
Skin: (254,229,226), sampled from the hallway sheet.

Writes front/3-4/side/back-prep.png + prep-report.json into
barebody-main/ (overwriting the defective v1 preps — the v1 defect is
recorded in AKAFUYU-BAREBODY-V1-NOTES.md, not in the files).
"""
import json, os
from collections import deque
import numpy as np
from PIL import Image

SRC = "/home/hatch/workspace/dream-girl-fresh/designs/media-generation-akafuyu-outfit-hallway-v1.webp"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-main"
os.makedirs(OUT, exist_ok=True)
SKIN = (254, 229, 226)

# (x0, y0, x1, y1) sheet coords — top excludes the subtitle, bottom is
# boot sole + 5px (labels out).
BOXES = {
    "front": (46, 270, 377, 1102),
    "3-4": (400, 290, 639, 1103),
    "side": (676, 290, 925, 1102),
    "back": (969, 290, 1279, 1101),
}
# Hair ROIs (sheet coords) — the BFS may only travel inside these.
# 3-4 / SIDE use TWO rectangles each (upper wide + lower narrow): the
# hair TAPERS as it flows down the back, and a single wide rectangle
# also covers the jacket back beside/below the hair (the v2 3-4 prep
# came out with the whole black jacket-back panel intact). The upper
# rectangle covers the hair's main mass; the lower narrow rectangle
# covers the tapering tips; the jacket back outside both gets painted.
HAIR_ROIS = {
    "front": [(140, 300, 280, 400)],
    "3-4": [(400, 280, 540, 450)],
    "side": [(690, 280, 820, 450)],
    "back": [(1035, 280, 1220, 600)],
}
# Torso-clean rectangles (crop coords): the torso region per view.
# Painted solid skin (masked: non-pink, not strong-black, not hair mask).
TORSO_CLEAN = {
    "front": (0, 140, 331, 560),
    "3-4": (0, 200, 239, 520),
    "side": (0, 200, 249, 520),
    "back": (0, 300, 310, 570),
}

# FRONT lock ROIs (sheet coords) — largest dark component in each is the
# side lock (measured 14,036px left / 15,883px right; next <130px).
LOCK_ROIS = {
    "front": [(60, 300, 145, 750), (275, 300, 370, 750)],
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
    r, g, b = px[:3]
    return r > 120 and g < 140 and b < 140 and (r - g) > 50


def _is_dark_outline(px):
    r, g, b = px[:3]
    mx = max(r, g, b); mn = min(r, g, b)
    lum = (r + g + b) / 3
    return (mx - mn) < 28 and 70 < lum < 210


def hair_mask(crop_rgb, box, rois):
    """BFS-connected dark mask of the hair, restricted to the ROIs.

    crop_rgb: the view crop as an RGB numpy array (H,W,3).
    box: the crop's (x0,y0,x1,y1) in sheet coords.
    rois: list of (x0,y0,x1,y1) in sheet coords.
    Returns a boolean (H,W) mask, dilated by 2px so the hair's
    anti-aliased edge is protected too.
    """
    x0, y0, _, _ = box
    h, w = crop_rgb.shape[:2]
    R, G, B = crop_rgb[:, :, 0], crop_rgb[:, :, 1], crop_rgb[:, :, 2]
    dark = (R < 90) & (G < 90) & (B < 90)
    # ROI mask in crop coords.
    roi = np.zeros((h, w), dtype=bool)
    for (rx0, ry0, rx1, ry1) in rois:
        cx0, cy0 = max(0, rx0 - x0), max(0, ry0 - y0)
        cx1, cy1 = min(w, rx1 - x0), min(h, ry1 - y0)
        if cx1 > cx0 and cy1 > cy0:
            roi[cy0:cy1, cx0:cx1] = True
    allowed = dark & roi
    # Dilate the dark mask 3px BEFORE the flood fill: the hair is threaded
    # with thin blonde streaks / grey highlights (1-5px light gaps) that
    # break the dark mass into separate components. Dilation bridges those
    # gaps so the fill follows the whole lock. The lock-to-sleeve gap is
    # ~12px, so a 3px dilation cannot bridge it (no leak into garments).
    dil3 = allowed.copy()
    for _ in range(3):
        pad = np.pad(dil3, 1, mode="constant")
        dil3 = (pad[1:-1, 1:-1] | pad[:-2, 1:-1] | pad[2:, 1:-1] |
                pad[1:-1, :-2] | pad[1:-1, 2:] | pad[:-2, :-2] |
                pad[:-2, 2:] | pad[2:, :-2] | pad[2:, 2:])
    # Seed: dark pixels in the ROI's top 60 rows (the hair crown — the
    # hair top is y280-310, so 60 rows catches the crown even where the
    # fringe tips are sparse) PLUS, for EACH ROI, the dark pixels in that
    # ROI's own top 30 rows. The per-ROI seed matters for the FRONT locks:
    # the side locks are NOT connected to the fringe (the ear/temple skin
    # breaks the dark mass), so a crown-only seed never reaches them —
    # the v2 front mask stopped at sheet y420 and the locks came out
    # pale/blonde. Seeding each lock ROI's top (y300-330, at the side of
    # the head, above the jacket) fills the whole lock.
    seed_list = [np.argwhere(dil3[:60, :])]
    # Per-ROI seeding is ONLY for ROIs whose top sits within the crop's
    # first 60 rows (the hair crown / the FRONT lock tops). The FRONT side
    # locks are disconnected from the fringe (ear/temple skin breaks the
    # dark mass), so they need their own seed at the lock tops (crop row
    # ~30). The 3-4/SIDE lower rectangles start at crop row ~210 — seeding
    # there would seed the jacket back, not hair — so they are excluded;
    # the hair there is filled by BFS flow from the crown (one connected
    # mass).
    seed_list = [np.argwhere(dil3[:60, :])]
    for (rx0, ry0, rx1, ry1) in rois:
        cx0, cy0 = max(0, rx0 - x0), max(0, ry0 - y0)
        cx1, cy1 = min(w, rx1 - x0), min(h, ry1 - y0)
        if cy0 >= 60:
            continue
        if cx1 > cx0 and cy1 > cy0:
            roi_seeds = np.argwhere(dil3[cy0:cy0 + 30, cx0:cx1])
            if len(roi_seeds):
                seed_list.append(roi_seeds + np.array([cy0, cx0]))
    seeds = np.vstack([s for s in seed_list if len(s)]) if any(len(s) for s in seed_list) else np.zeros((0, 2), dtype=int)
    mask = np.zeros((h, w), dtype=bool)
    dq = deque()
    for (sy, sx) in seeds:
        if not mask[sy, sx]:
            mask[sy, sx] = True
            dq.append((sy, sx))
    while dq:
        y, x = dq.popleft()
        for dy in (-1, 0, 1):
            for dx in (-1, 0, 1):
                ny, nx = y + dy, x + dx
                if 0 <= ny < h and 0 <= nx < w and dil3[ny, nx] and not mask[ny, nx]:
                    mask[ny, nx] = True
                    dq.append((ny, nx))
    # The mask is the TRAVELLED region intersected with the ORIGINAL dark
    # pixels (so only truly dark hair pixels are protected — the dilated
    # bridge pixels are not hair), then dilated 2px for the edge.
    mask = mask & dark
    # Dilate 2px (protect the anti-aliased hair edge from de-line).
    dil = mask.copy()
    for _ in range(2):
        pad = np.pad(dil, 1, mode="constant")
        dil = (pad[1:-1, 1:-1] | pad[:-2, 1:-1] | pad[2:, 1:-1] |
               pad[1:-1, :-2] | pad[1:-1, 2:] | pad[:-2, :-2] |
               pad[:-2, 2:] | pad[2:, :-2] | pad[2:, 2:])
    return dil


def lock_components(crop_rgb, box, lock_rois, min_px=2000):
    """Largest dark component inside each lock ROI (FRONT view only).

    The FRONT side locks are NOT connected to the fringe (the ear/temple
    skin breaks the dark mass), so the crown-seeded BFS never reaches
    them. But each lock IS one big connected dark component inside its
    ROI (left 14,036px, right 15,883px — measured; the next components
    are <130px). The sleeve's shading is GREY, not dark, so it is not
    in the dark mask — protecting the lock component does NOT protect
    the sleeve's grey shading (de-line still erases it). Only a few
    sleeve outline pixels that touch the lock come along, which is minor.
    Returns a boolean (H,W) mask of the largest component per ROI.
    """
    x0, y0, _, _ = box
    h, w = crop_rgb.shape[:2]
    R, G, B = crop_rgb[:, :, 0], crop_rgb[:, :, 1], crop_rgb[:, :, 2]
    dark = (R < 90) & (G < 90) & (B < 90)
    out = np.zeros((h, w), dtype=bool)
    for (rx0, ry0, rx1, ry1) in lock_rois:
        cx0, cy0 = max(0, rx0 - x0), max(0, ry0 - y0)
        cx1, cy1 = min(w, rx1 - x0), min(h, ry1 - y0)
        if cx1 <= cx0 or cy1 <= cy0:
            continue
        sub = dark[cy0:cy1, cx0:cx1]
        seen = np.zeros_like(sub)
        best = None
        sh, sw = sub.shape
        for sy in range(sh):
            for sx in range(sw):
                if sub[sy, sx] and not seen[sy, sx]:
                    dq = deque([(sy, sx)]); seen[sy, sx] = True; px = [(sy, sx)]
                    while dq:
                        cy2, cx2 = dq.popleft()
                        for dy in (-1, 0, 1):
                            for dx in (-1, 0, 1):
                                ny, nx = cy2 + dy, cx2 + dx
                                if 0 <= ny < sh and 0 <= nx < sw and sub[ny, nx] and not seen[ny, nx]:
                                    seen[ny, nx] = True; dq.append((ny, nx)); px.append((ny, nx))
                    if best is None or len(px) > len(best):
                        best = px
        if best and len(best) >= min_px:
            for (py, px) in best:
                out[cy0 + py, cx0 + px] = True
    # Dilate 2px (same edge protection as the crown mask).
    dil = out.copy()
    for _ in range(2):
        pad = np.pad(dil, 1, mode="constant")
        dil = (pad[1:-1, 1:-1] | pad[:-2, 1:-1] | pad[2:, 1:-1] |
               pad[1:-1, :-2] | pad[1:-1, 2:] | pad[:-2, :-2] |
               pad[:-2, 2:] | pad[2:, :-2] | pad[2:, 2:])
    return dil


def prepaint(crop, y0, black_band, grey_band, hmask):
    img = crop.convert("RGB")
    w, h = img.size
    data = img.load()
    counts = {"black": 0, "grey": 0, "red": 0, "hair_protected": int(hmask.sum())}

    def band(sheet_y0, sheet_y1):
        lo = max(0, sheet_y0 - y0)
        hi = min(h, sheet_y1 - y0)
        return lo, hi

    y0b, y1b = band(*black_band)
    for y in range(y0b, y1b):
        for x in range(w):
            if hmask[y, x]:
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
            if hmask[y, x]:
                continue
            if _is_grey_chain(data[x, y]):
                data[x, y] = SKIN
                counts["grey"] += 1
    return img, counts


def deline(img, y0, band_y, hmask):
    """Erase garment OUTLINES in the torso/pelvis band with skin,
    preserving the outer silhouette + a 2px margin, and NEVER touching
    the hair mask."""
    a = np.asarray(img.convert("RGB")).astype(int)
    h, w = a.shape[:2]
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    mx = np.maximum(np.maximum(R, G), B); mn = np.minimum(np.minimum(R, G), B)
    lum = (R + G + B) / 3
    line = ((mx - mn) < 28) & (lum > 70) & (lum < 210)
    # silhouette: any non-pink pixel (figure vs sheet pink)
    PINK = np.array([255, 212, 231])
    dist = np.abs(a - PINK).sum(axis=2)
    fig = dist > 60
    # erode the silhouette by 2px to keep a margin at the figure edge
    core = fig.copy()
    for _ in range(2):
        pad = np.pad(core, 1, mode="constant")
        core = (pad[1:-1, 1:-1] & pad[:-2, 1:-1] & pad[2:, 1:-1] &
                pad[1:-1, :-2] & pad[1:-1, 2:])
    y0b = max(0, band_y[0] - y0); y1b = min(h, band_y[1] - y0)
    target = line & core & (~hmask)
    target[:y0b, :] = False; target[y1b:, :] = False
    # only inside the figure's x-extent per row is handled by core
    out = np.asarray(img.convert("RGB")).copy()
    out[target] = SKIN
    return Image.fromarray(out.astype("uint8")), int(target.sum())


def torso_clean(img, hmask, rect):
    """Paint the torso region solid skin, removing every internal line
    (text, heart, garment seams) while keeping the strong-black
    silhouette outline and the dark hair anchor."""
    a = np.asarray(img.convert("RGB")).astype(int)
    h, w = a.shape[:2]
    PINK = np.array([255, 212, 231])
    dist = np.abs(a - PINK).sum(axis=2)
    fig = dist > 60
    R, G, B = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    strong_black = (R < 60) & (G < 60) & (B < 60)
    x0, y0, x1, y1 = rect
    x0 = max(0, x0); y0 = max(0, y0); x1 = min(w, x1); y1 = min(h, y1)
    target = np.zeros((h, w), dtype=bool)
    target[y0:y1, x0:x1] = (fig[y0:y1, x0:x1] &
                            (~strong_black[y0:y1, x0:x1]) &
                            (~hmask[y0:y1, x0:x1]))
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
        hm = hair_mask(arr, box, HAIR_ROIS[view])
        # NOTE: lock_components() is NOT applied for the FRONT view, even
        # though the side locks are separate dark components. Measured
        # (2026-11-15): the lock and the black jacket panel/sleeve are ONE
        # connected dark mass (both black, touching — the lock lies on the
        # jacket), so protecting the lock component also protects the whole
        # jacket panel, and the FRONT prep came out with the jacket still
        # on. The locks' SHAPE is preserved as pale strands + blonde
        # streaks in the prep (the jacket is fully painted out), and the
        # Horde prompt ("long dark hair with blonde streaks") recolors
        # them dark — the round-1 eye-check verifies the hair came out
        # dark. If it comes back pale/blonde, that is a stage-2 fix
        # (hair-emphasis re-run), not a prep change.
        img, counts = prepaint(crop, y0, BLACK_BAND, GREY_BAND, hm)
        img, dcount = deline(img, y0, DELINE_BAND, hm)
        img, tcount = torso_clean(img, hm, TORSO_CLEAN[view])
        img.save(os.path.join(OUT, "%s-prep.png" % view))
        report[view] = {"box": list(box), "size": list(img.size),
                        "prepaint": counts, "delined": dcount,
                        "torso_cleaned": tcount}
        print(view, "box", box, "hair_mask_px", int(hm.sum()),
              "painted", counts, "delined", dcount,
              "torso_cleaned", tcount, flush=True)
    with open(os.path.join(OUT, "prep-report.json"), "w") as f:
        json.dump(report, f, indent=2)
    print("DONE — v4 preps in", OUT)


if __name__ == "__main__":
    main()
