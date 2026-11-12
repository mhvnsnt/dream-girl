#!/usr/bin/env python3
"""Tammy 2D — cut CLOTHING + extra WIG pieces from wardrobe sheets 1-2.
Sources (owner-provided sheets, same family as basebody v1):
  wardrobe2: tammy-wardrobe2-platinum-pinkbikini-OWNER-20261111.jpg
  wardrobe1: tammy-wardrobe1-blackhair-horrorbikini-OWNER-20261111.jpg
Methods per piece:
  bg      — dist-to-sheet-bg > 30, fill holes, speck filter (dark/skin pieces)
  palette — garment colour key: mask = (dist to garment colour < 45) [+ bg term for solid pieces]
            + fill holes + speck filter; text components dropped via exclude rect
  hair    — colour key AND dist-to-bg > 15 (blonde is close to bg: 38 apart, so the
            bg gate is what keeps the background out); face-zone rect zeroed for w1
No generation, no Blender — pure PIL/cv2 cutting of existing owner-provided art.
"""
import json, os, hashlib
import cv2
import numpy as np
from PIL import Image

WD = '/home/hatch/workspace/_cast-basebodies-20261112/tammy-2d'
OUT = os.path.join(WD, 'clothing')
os.makedirs(OUT, exist_ok=True)
W2 = '/home/hatch/workspace/dream-girl/designs/tammy-wardrobe2-platinum-pinkbikini-OWNER-20261111.jpg'
W1 = '/home/hatch/workspace/dream-girl/designs/tammy-wardrobe1-blackhair-horrorbikini-OWNER-20261111.jpg'
BG = np.array([222.0, 206.0, 206.0])   # sheet bg (RGB)
SKIN = np.array([189.0, 122.0, 95.0])  # Tammy skin ref (from basebody cut)
WHITE = np.array([250.0, 250.0, 250.0])

def load(p):
    return cv2.cvtColor(cv2.imread(p), cv2.COLOR_BGR2RGB).astype(np.float32)

def dist(img, c):
    return np.sqrt(((img - np.array(c, dtype=np.float32)) ** 2).sum(axis=2))

def fill_holes(mask):
    h, w = mask.shape
    ff = np.zeros((h + 2, w + 2), np.uint8)
    inv = ((1 - mask) * 255).astype(np.uint8)
    cv2.floodFill(inv, ff, (0, 0), 128)
    holes = (inv == 255).astype(np.uint8)
    return np.clip(mask + holes, 0, 1).astype(np.uint8)

def clean(mask, min_area=50):
    k = np.ones((3, 3), np.uint8)
    m = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, k)
    m = fill_holes(m)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] >= min_area:
            keep[lab == i] = 1
    return keep

def drop_in_rect(mask, rect):
    """Drop connected components fully inside rect (sheet coords) — kills label text."""
    if rect is None:
        return mask
    rx0, ry0, rx1, ry1 = rect
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mask, 8)
    keep = mask.copy()
    for i in range(1, n):
        x, y, w, h, a = stats[i]
        if x >= rx0 and y >= ry0 and x + w <= rx1 and y + h <= ry1:
            keep[lab == i] = 0
    return keep

def zero_above_edge(img, mask, edge_zone, colour, thresh=40):
    """Zero mask pixels ABOVE the garment's top edge inside a text zone.

    The label text sits entirely above the garment; its anti-aliased halo
    survives ink-colour removal, so remove by geometry: for each x in the
    zone, find the garment's top edge and zero everything above it.
    EDGE = first y with a RUN of >=6 consecutive garment-key pixels scanning
    down (a single first-hit is fooled by isolated JPEG-ringing pixels around
    the black text — that was the v4 defect). The straps sit outside the
    zone's x-range, so they are untouched. Zero up to edge-1 so the garment's
    top outline pixel survives.
    """
    ex0, ex1, ey_top, ey_bot = edge_zone
    key = (dist(img, colour) < thresh) & (dist(img, BG) > 15)
    RUN = 6
    for x in range(ex0, ex1):
        col = key[ey_top:ey_bot, x].astype(np.uint8)
        if len(col) < RUN:
            continue
        run = np.convolve(col, np.ones(RUN, dtype=np.uint8), mode='valid')
        hits = np.where(run >= RUN)[0]
        edge = ey_top + int(hits[0]) if len(hits) else ey_bot
        mask[ey_top:max(ey_top, edge - 1), x] = 0
    return mask

def save_piece(img_rgb, mask, box, name, note, src_name):
    x0, y0, x1, y1 = box
    sub = mask[y0:y1, x0:x1]
    ys, xs = np.where(sub > 0)
    if len(xs) == 0:
        raise RuntimeError(f"{name}: empty mask")
    tx0, ty0, tx1, ty1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    pad = 2
    cx0, cy0 = max(0, tx0 - pad), max(0, ty0 - pad)
    cx1, cy1 = min(x1 - x0, tx1 + pad), min(y1 - y0, ty1 + pad)
    rgba = np.zeros((cy1 - cy0, cx1 - cx0, 4), np.uint8)
    rgba[:, :, :3] = img_rgb[y0 + cy0:y0 + cy1, x0 + cx0:x0 + cx1].astype(np.uint8)
    rgba[:, :, 3] = (sub[cy0:cy1, cx0:cx1] * 255).astype(np.uint8)
    fn = f"{name}.png"
    path = os.path.join(OUT, fn)
    Image.fromarray(rgba, 'RGBA').save(path)
    total = rgba.shape[0] * rgba.shape[1]
    transp = int((rgba[:, :, 3] == 0).sum())
    semi = int(((rgba[:, :, 3] > 0) & (rgba[:, :, 3] < 255)).sum())
    md5 = hashlib.md5(open(path, 'rb').read()).hexdigest()
    e = {"name": name, "file": f"clothing/{fn}", "bytes": os.path.getsize(path),
         "md5": md5, "size_px": [int(rgba.shape[1]), int(rgba.shape[0])],
         "sheet_box": [int(x0 + cx0), int(y0 + cy0), int(x0 + cx1), int(y0 + cy1)],
         "source": src_name, "source_box": [int(v) for v in box],
         "alpha_transparent_pct": round(100 * transp / total, 1),
         "alpha_semi_px": semi, "note": note}
    print(f"{name}: {rgba.shape[1]}x{rgba.shape[0]} transp={e['alpha_transparent_pct']}% semi={semi} sheet_box={e['sheet_box']}")
    return e

def cut_bg(img, box, name, note, src_name, thresh=30, min_area=50, exclude_rect=None):
    m = (dist(img, BG) > thresh).astype(np.uint8)
    m = clean(m, min_area)
    if exclude_rect:
        # exclude rect is in sheet coords; convert to mask coords (mask is full-sheet)
        m = drop_in_rect(m, exclude_rect)
    return save_piece(img, m, box, name, note, src_name)

def cut_palette(img, box, name, note, src_name, colour, use_bg_term=True,
                thresh=45, min_area=50, exclude_rect=None, zero_rect=None,
                ink_zone=None, edge_zone=None):
    # NOTE: the colour key MUST be gated by dist-to-bg > 15 — pale pink sits only
    # ~34 from the sheet bg, so an ungated key selects the whole background.
    m = ((dist(img, colour) < thresh) & (dist(img, BG) > 15)).astype(np.uint8)
    if use_bg_term:
        m = np.clip(m + (dist(img, BG) > 40).astype(np.uint8), 0, 1).astype(np.uint8)
    if edge_zone:
        # Geometry text removal (v3): the label sits entirely above the
        # garment's top edge; zero everything above that edge inside the zone.
        # Replaces ink-colour removal (v2 left the anti-aliased halo as hollow
        # letter outlines) and component-drop (v1: text merged with garment).
        m = zero_above_edge(img, m, edge_zone, colour)
    m = clean(m, min_area)
    # Drop floating fragments entirely within the top 3 rows of the piece box
    # (e.g. the lowest 2px of a label letter that survived below the edge
    # scan). Garment parts always extend below row 3 (straps, waistband,
    # cups), so only disconnected specks are dropped.
    bx0, by0, bx1, by1 = box
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m, 8)
    for i in range(1, n):
        x, y, w, h, a = stats[i]
        if y >= by0 and y + h <= by0 + 3 and a < 100:
            m[lab == i] = 0
    if exclude_rect:
        m = drop_in_rect(m, exclude_rect)
    if zero_rect:
        zx0, zy0, zx1, zy1 = zero_rect
        m[zy0:zy1, zx0:zx1] = 0
    return save_piece(img, m, box, name, note, src_name)

def cut_hair(img, box, name, note, src_name, colour, zero_rect=None,
             subtract_face=False):
    # colour key AND not-background (blonde sits only ~38 from bg)
    m = ((dist(img, colour) < 45) & (dist(img, BG) > 15)).astype(np.uint8)
    m = clean(m, 50)
    if zero_rect:
        zx0, zy0, zx1, zy1 = zero_rect
        m[zy0:zy1, zx0:zx1] = 0
        m = clean(m, 50)
    if subtract_face:
        # Face-shaped hole, not a rectangle: the CONVEX HULL of the skin
        # component in the box, dilated 2px, is subtracted from the hair mask.
        # (v2 used dilate+fill_holes: the winged liner touches the hairline, so
        # the eyes were NOT enclosed holes and survived as dark marks in the
        # hole. The hull covers eyes/liner/brows/lips regardless of enclosure.)
        # Bangs above the hairline survive (outside the hull).
        skin_m = (dist(img, SKIN) < 35).astype(np.uint8)
        x0, y0, x1, y1 = box
        crop = skin_m[y0:y1, x0:x1]
        n, lab, stats, _ = cv2.connectedComponentsWithStats(crop, 8)
        hull = np.zeros_like(crop)
        if n > 1:
            i = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
            ys, xs = np.where(lab == i)
            pts = np.column_stack([xs, ys]).astype(np.int32)
            h = cv2.convexHull(pts)
            cv2.fillPoly(hull, [h], 1)
        hull = cv2.dilate(hull, np.ones((3, 3), np.uint8), iterations=2)
        m[y0:y1, x0:x1] = m[y0:y1, x0:x1] & (1 - hull)
        m = clean(m, 50)
    return save_piece(img, m, box, name, note, src_name)

PINK = (251, 194, 218)
BLONDE = (248, 234, 208)
BLACKH = (37, 36, 40)
EDGE_TOP = (1702, 1769, 750, 835)  # (x0, x1, y_top, y_bot) — "Bikini Top" label; straps outside x-range; scan finds cup top edge
EDGE_MID = (1688, 1788, 855, 878)  # (x0, x1, y_top, y_bot) — "(Front/Back)" / "Bikini Bottom" label; scan starts BELOW the top garment band (y~850)

man = []
w2 = load(W2); w1 = load(W1)

# ---- SWIMWEAR: pink halter bikini (wardrobe2 Panel 03) ----
man.append(cut_palette(w2, (1670, 750, 1795, 850), "tammy2d_cloth_bikini_pink_top_front_v1",
    "SWIMWEAR — pink halter bikini TOP (front/back standalone piece, Panel 03). Light-pink palette key; label text removed by edge-zone geometry (v3).", "wardrobe2", PINK, edge_zone=EDGE_TOP))
man.append(cut_palette(w2, (1670, 865, 1795, 940), "tammy2d_cloth_bikini_pink_bottom_front_v1",
    "SWIMWEAR — pink bikini BOTTOM, front view (standalone piece, Panel 03). Label text removed by edge-zone geometry (v3).", "wardrobe2", PINK, edge_zone=EDGE_MID))
man.append(cut_palette(w2, (1795, 740, 1935, 850), "tammy2d_cloth_bikini_pink_bottom_back_v1",
    "SWIMWEAR — pink bikini BOTTOM, back view with tie bow (standalone piece, Panel 03 top-right). FAITHFUL outline-only piece: the dome interior IS sheet-bg colour in the source (sampled 221,207,206 at 6 points) — no fill was invented. Outline + bow + waistband define the shape over skin.", "wardrobe2", PINK))

# ---- SWIMWEAR: horror-print bikini (wardrobe1 Panel 03) ----
man.append(cut_palette(w1, (1670, 750, 1795, 850), "tammy2d_cloth_bikini_horror_top_front_v1",
    "SWIMWEAR — horror-print (skulls) bikini TOP (standalone piece, Panel 03). Label text removed by edge-zone geometry (v3).", "wardrobe1", (63, 43, 54), edge_zone=EDGE_TOP))
man.append(cut_palette(w1, (1670, 870, 1795, 940), "tammy2d_cloth_bikini_horror_bottom_front_v1",
    "SWIMWEAR — horror-print bikini BOTTOM, front view (standalone piece, Panel 03). Label text removed by edge-zone geometry (v3).", "wardrobe1", (63, 43, 54), edge_zone=EDGE_MID))

# ---- FOOTWEAR: black socks + boots (both sheets, same design) ----
man.append(cut_bg(w2, (1605, 945, 1700, 1085), "tammy2d_cloth_boots_black_L_v1",
    "FOOTWEAR — black sock + combat boot, character L (viewer R). Panel 03 standalone.", "wardrobe2"))
man.append(cut_bg(w2, (1705, 945, 1795, 1085), "tammy2d_cloth_boots_black_R_v1",
    "FOOTWEAR — black sock + combat boot, character R (viewer L). Panel 03 standalone.", "wardrobe2"))

# ---- HANDS: separated hands with rings + long nails (wardrobe2 Panel 03) ----
man.append(cut_bg(w2, (1795, 955, 1905, 1085), "tammy2d_cloth_hand_sep_L_v1",
    "HANDS — separated hand, palm view, rings + long nails, character L (viewer R). Panel 03 standalone.", "wardrobe2"))
man.append(cut_bg(w2, (1900, 955, 2010, 1085), "tammy2d_cloth_hand_sep_R_v1",
    "HANDS — separated hand, palm view, rings + long nails, character R (viewer L). Panel 03 standalone.", "wardrobe2"))

# ---- ACCESSORIES (wardrobe1 Panel 03) ----
man.append(cut_bg(w1, (1855, 752, 1975, 810), "tammy2d_cloth_choker_spiked_v1",
    "ACCESSORY — spiked choker with red heart (standalone piece, Panel 03). Speck filter 300 keeps the sparkle out.", "wardrobe1", min_area=300))
man.append(cut_bg(w1, (1870, 805, 1960, 925), "tammy2d_cloth_phonecase_clown_v1",
    "ACCESSORY — clown phone case (standalone piece, Panel 03).", "wardrobe1"))

# ---- WIGS: platinum blonde (wardrobe2 Panel 02) ----
man.append(cut_hair(w2, (710, 815, 859, 1048), "tammy2d_hair_blonde_frame_front_v1",
    "WIG — platinum blonde FRONT framing layer. Face/neck stay transparent (skin far from blonde); no white top in source (bg behind chest).", "wardrobe2", BLONDE))
man.append(cut_hair(w2, (891, 813, 1051, 1048), "tammy2d_hair_blonde_frame_tq_v1",
    "WIG — platinum blonde 3/4 framing layer.", "wardrobe2", BLONDE))
man.append(cut_hair(w2, (1104, 814, 1248, 1051), "tammy2d_hair_blonde_back_v1",
    "WIG — platinum blonde BACK hair layer (solid drape).", "wardrobe2", BLONDE))

# ---- WIGS: jet-black (wardrobe1 Panel 02) — face-zone rects zero the drawn face ----
man.append(cut_hair(w1, (710, 815, 859, 1048), "tammy2d_hair_black_frame_front_v1",
    "WIG — jet-black FRONT middle-part strands. Face removed by skin-silhouette subtraction (face-shaped hole; drawn eyes/lips/brows are inside the silhouette).", "wardrobe1", BLACKH, subtract_face=True))
man.append(cut_hair(w1, (887, 814, 1045, 1048), "tammy2d_hair_black_frame_tq_v1",
    "WIG — jet-black 3/4 framing layer. Face removed by skin-silhouette subtraction.", "wardrobe1", BLACKH, subtract_face=True))
man.append(cut_hair(w1, (1104, 815, 1247, 1051), "tammy2d_hair_black_back_v1",
    "WIG — jet-black BACK hair layer (solid drape).", "wardrobe1", BLACKH))

json.dump(man, open(os.path.join(WD, 'clothing', 'MANIFEST-clothing-v1.json'), 'w'), indent=2)
print(f"\nTOTAL clothing pieces: {len(man)}")
