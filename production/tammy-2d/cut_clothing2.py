#!/usr/bin/env python3
"""Tammy 2D — cut EVERYDAY + RELAXED/HOME clothing + fro wig + blue-bang variants.
Sources (owner-provided sheets):
  wardrobe4: tammy-wardrobe4-blondefro-croptee-OWNER-20261111.jpg (2048x1143)
  sheet5:    tammy-sheet5-outfit2gothic-rigsheet-v1.jpg (2080x1136)
Methods:
  bg            — dist-to-sheet-bg > 30, fill holes, speck filter (dark pieces)
  skin_exclude  — NOT-bg AND NOT-skin (crop tees: the underboob skin under the
                  tee is excluded so the bare torso shows through; the flame
                  "BABY GIRL" print is kept — it is neither bg nor skin)
  hair_nofill   — colour key AND not-bg, NO hole-fill (curly fro: the curl gaps
                  are real transparency; filling them would blob the fro)
  hair          — colour key AND not-bg, with fill (blue bangs)
No generation, no Blender — pure PIL/cv2 cutting of existing owner-provided art.
"""
import json, os, hashlib
import cv2
import numpy as np
from PIL import Image

WD = '/home/hatch/workspace/_cast-basebodies-20261112/tammy-2d'
OUT = os.path.join(WD, 'clothing')
W4 = '/home/hatch/workspace/dream-girl/designs/tammy-wardrobe4-blondefro-croptee-OWNER-20261111.jpg'
S5 = '/home/hatch/workspace/dream-girl/designs/tammy-sheet5-outfit2gothic-rigsheet-v1.jpg'
BG = np.array([222.0, 206.0, 206.0])
SKIN = np.array([189.0, 122.0, 95.0])
BLONDE = (248, 234, 208)
FRO = (241, 217, 151)  # curly fro blonde (yellow-blonde; median of non-bg px in fro-back box). NOT platinum — dist to BLONDE is 58, which is why v1 fro cuts came out empty.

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

def speck(mask, min_area):
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mask, 8)
    keep = np.zeros_like(mask)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] >= min_area:
            keep[lab == i] = 1
    return keep

def clean(mask, min_area=50):
    k = np.ones((3, 3), np.uint8)
    m = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, k)
    m = fill_holes(m)
    return speck(m, min_area)

def subtract_face(img, m, box):
    """Subtract the convex hull of the skin component in the box (face hole)."""
    skin_m = ((dist(img, SKIN) < 35) | (dist(img, SKIN_SHADOW) < 25)).astype(np.uint8)
    x0, y0, x1, y1 = box
    crop = skin_m[y0:y1, x0:x1]
    n, lab, stats, _ = cv2.connectedComponentsWithStats(crop, 8)
    hull = np.zeros_like(crop)
    if n > 1:
        i = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
        ys, xs = np.where(lab == i)
        pts = np.column_stack([xs, ys]).astype(np.int32)
        cv2.fillPoly(hull, [cv2.convexHull(pts)], 1)
    hull = cv2.dilate(hull, np.ones((3, 3), np.uint8), iterations=2)
    m[y0:y1, x0:x1] = m[y0:y1, x0:x1] & (1 - hull)
    return m

def save_piece(img_rgb, mask, box, name, note, src_name, man):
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
    man.append(e)

def cut_bg(img, box, name, note, src_name, man, thresh=30, min_area=50):
    m = clean((dist(img, BG) > thresh).astype(np.uint8), min_area)
    save_piece(img, m, box, name, note, src_name, man)

SKIN_SHADOW = np.array([153.0, 95.0, 84.0])  # shadowed neck skin (fro front remnant)

def zero_below_navy(img, mask, box, navy=(40, 48, 75), thresh=70):
    """Zero mask pixels BELOW the lowest navy pixel per column (inside the box).

    The underboob skin / thigh tops hang below the garment's navy bottom edge;
    colour-threshold skin exclusion cannot catch the skin's full range
    (highlights/shadows run to dist 80+ from the face-skin ref, overlapping
    the flame-red print), so remove by geometry: the garment is navy, the
    skin below it is not. Navy key = blue-dominant (B - R > 8) AND close to
    navy: the underboob crease / thigh outline is dark BROWN (R > B), so it
    does NOT match the key — a plain distance key matched it and the skin
    below survived (v2 defect). Flame print and navy shading stay.
    """
    x0, y0, x1, y1 = box
    key = ((img[:, :, 2] - img[:, :, 0] > 8) & (dist(img, navy) < thresh))
    for x in range(x0, x1):
        col = np.where(key[y0:y1, x])[0]
        if len(col):
            ymax = y0 + int(col.max())
            mask[ymax + 1:y1, x] = 0
    return mask

def cut_skin_exclude(img, box, name, note, src_name, man, skin_thresh=55):
    # skin_thresh 55: underboob skin runs 12-45 from the face-skin ref
    # (face tone differs from torso tone); navy/flame stay far away (>80).
    m = ((dist(img, BG) > 25) & (dist(img, SKIN) > skin_thresh)).astype(np.uint8)
    m = zero_below_navy(img, m, box)
    m = clean(m, 50)
    save_piece(img, m, box, name, note, src_name, man)

def cut_hair(img, box, name, note, src_name, man, colour, nofill=False,
             face=False, min_area=50, notbg=False):
    # notbg: the fro is light + shadow + dark-crease curls (241,217,151) /
    # (206,165,111) / (76,63,55) — a single colour key catches only the light
    # curls and the pieces trim short. Key = NOT-background instead.
    if notbg:
        m = (dist(img, BG) > 25).astype(np.uint8)
    else:
        m = ((dist(img, colour) < 45) & (dist(img, BG) > 15)).astype(np.uint8)
    if nofill:
        m = speck(m, 20)
    else:
        m = clean(m, min_area)
    if face:
        m = subtract_face(img, m, box)
        m = speck(m, 20) if nofill else clean(m, min_area)
    save_piece(img, m, box, name, note, src_name, man)

man = []
w4 = load(W4); s5 = load(S5)

# ---- RELAXED / HOME: navy "BABY GIRL" underboob crop tees (wardrobe4 P03) ----
for box, nm, note in [
    ((1369, 789, 1524, 880), "croptee_navy_front",
     "RELAXED/HOME — navy 'BABY GIRL' flame underboob crop tee, FRONT. Underboob skin excluded (bare torso shows through); flame print kept."),
    ((1547, 788, 1635, 878), "croptee_navy_side",
     "RELAXED/HOME — navy crop tee, SIDE view. Underboob skin excluded."),
    ((1657, 789, 1771, 866), "croptee_navy_front_alt",
     "RELAXED/HOME — navy crop tee, FRONT alt view. Underboob skin excluded."),
    ((1789, 789, 1862, 866), "croptee_navy_side_alt",
     "RELAXED/HOME — navy crop tee, SIDE alt view."),
    ((1873, 789, 2002, 865), "croptee_navy_back",
     "RELAXED/HOME — navy crop tee, BACK view."),
]:
    cut_skin_exclude(w4, box, f"tammy2d_cloth_{nm}_v1", note, "wardrobe4", man)

# ---- RELAXED / HOME: navy briefs (wardrobe4 P03) ----
for box, nm, note in [
    ((1389, 907, 1504, 982), "briefs_navy_front",
     "RELAXED/HOME — navy briefs, FRONT (matching set with crop tee). Thigh tops excluded (skin-exclude)."),
    ((1682, 876, 1765, 919), "briefs_navy_mid",
     "RELAXED/HOME — navy briefs, alt view."),
    ((1895, 879, 1979, 919), "briefs_navy_right",
     "RELAXED/HOME — navy briefs, alt view 2."),
]:
    cut_skin_exclude(w4, box, f"tammy2d_cloth_{nm}_v1", note, "wardrobe4", man)

# ---- PROP: GameCube controller (wardrobe4 P03) ----
cut_bg(w4, (1638, 971, 1778, 1074), "tammy2d_cloth_prop_gamecube_v1",
       "PROP — GameCube controller (relaxed/home).", "wardrobe4", man)

# ---- WIG: blonde curly fro (wardrobe4 P02) — NO hole-fill (curl gaps are real) ----
cut_hair(w4, (693, 822, 880, 1008), "tammy2d_hair_fro_blonde_front_v1",
         "WIG — blonde curly FRO, front crown layer. Face removed by skin-hull subtraction; curl gaps kept (no hole-fill).",
         "wardrobe4", man, FRO, nofill=True, face=True, notbg=True)
cut_hair(w4, (894, 823, 1075, 1000), "tammy2d_hair_fro_blonde_side_v1",
         "WIG — blonde curly FRO, side crown layer. Face removed by skin-hull subtraction; curl gaps kept.",
         "wardrobe4", man, FRO, nofill=True, face=True, notbg=True)
cut_hair(w4, (1089, 846, 1278, 1036), "tammy2d_hair_fro_blonde_back_v1",
         "WIG — blonde curly FRO, back volume layer (solid). Curl gaps kept (no hole-fill).",
         "wardrobe4", man, FRO, nofill=True, notbg=True)

# ---- EVERYDAY: gothic filigree dress + skirt (sheet5 P03) ----
cut_bg(s5, (1365, 749, 1565, 901), "tammy2d_cloth_dress_gothic_front_v1",
       "EVERYDAY — black gothic filigree long-sleeve dress (bodice + skirt, one piece). White filigree kept via bg-term.",
       "sheet5", man)
cut_bg(s5, (1633, 765, 1783, 887), "tammy2d_cloth_skirt_gothic_v1",
       "EVERYDAY — black gothic filigree pelvis skirt (separate skirt piece).",
       "sheet5", man)

# ---- EVERYDAY: legs + boots = shin + boot pieces (sheet5 P03) ----
# These plug the base body's missing SHIN/FOOT at P03 scale (skin shin + boot,
# one connected shape each). Scale factor to basebody Panel A recorded in manifest.
cut_bg(s5, (1373, 949, 1452, 1088), "tammy2d_cloth_shin_boot_L_v1",
       "EVERYDAY — shin + combat boot, character L (viewer R). Skin shin + boot, one piece; plugs the base-body SHIN_L/FOOT_L gap at P03 scale.",
       "sheet5", man)
cut_bg(s5, (1466, 949, 1542, 1087), "tammy2d_cloth_shin_boot_R_v1",
       "EVERYDAY — shin + combat boot, character R (viewer L). Skin shin + boot, one piece; plugs the base-body SHIN_R/FOOT_R gap at P03 scale.",
       "sheet5", man)

# ---- EVERYDAY: accessories + props (sheet5 P03) ----
cut_bg(s5, (1876, 751, 1988, 794), "tammy2d_cloth_choker_spiked_s5_v1",
       "ACCESSORY — spiked choker necklace (sheet5 variant; w1 has another). Speck 300 keeps the sparkle out.",
       "sheet5", man, min_area=300)
cut_bg(s5, (1889, 803, 1968, 899), "tammy2d_cloth_bag_bear_ninja_v1",
       "PROP — plush bear ninja crossbody bag.", "sheet5", man)
cut_bg(s5, (1605, 970, 1694, 1085), "tammy2d_cloth_hand_peace_L_v1",
       "HANDS — peace-sign hand, character L (viewer R). Rings + long nails.",
       "sheet5", man)
cut_bg(s5, (1703, 971, 1792, 1085), "tammy2d_cloth_hand_peace_R_v1",
       "HANDS — peace-sign hand, character R (viewer L). Rings + long nails.",
       "sheet5", man)
cut_bg(s5, (1843, 964, 2019, 1085), "tammy2d_cloth_prop_tablet_v1",
       "PROP — drawing tablet + stylus.", "sheet5", man)

# ---- WIG: cobalt blue straight-across bangs (sheet5 P02 — different style from v1 side-swept) ----
# Sample the cobalt blue from the front bangs box (blue-dominant pixels).
fb = s5[809:939, 729:864]
blue_mask = (fb[:, :, 2] > fb[:, :, 0] + 50) & (dist(s5, BG)[809:939, 729:864] > 40)
BLUE = tuple(map(int, np.median(fb[blue_mask], axis=0))) if blue_mask.sum() > 100 else (40, 80, 190)
print("sampled cobalt blue RGB:", BLUE)
for box, nm, note in [
    ((729, 809, 864, 939), "blue_bangs_front",
     "WIG — cobalt blue straight-across bangs, FRONT (different style from v1 side-swept bangs). Face shape is near-white, stays transparent."),
    ((936, 807, 1042, 934), "blue_bangs_tq",
     "WIG — cobalt blue straight-across bangs, 3/4 view."),
    ((937, 971, 1036, 1084), "blue_bangs_side",
     "WIG — cobalt blue side-sweep bangs, SIDE view."),
]:
    cut_hair(s5, box, f"tammy2d_hair_{nm}_v1", note, "sheet5", man, BLUE)

# ---- WORN-FIGURE VARIANT: "BABY GIRL" flame print tee (wardrobe4 front view) ----
# The P03 standalone tees are PLAIN navy (no print in the source). The print
# lives only on the worn front figure. Cut it with the same skin-exclusion +
# navy-bottom geometry, PLUS a fro exclusion (blonde curls rest on the
# shoulders and would otherwise ride along). Scale ~0.94x vs the P03 tees.
def cut_worn_tee(img, box, name, note, src_name, man):
    fro_c = np.array([241.0, 217.0, 151.0])
    m = ((dist(img, BG) > 25) & (dist(img, SKIN) > 55) & (dist(img, fro_c) > 45)).astype(np.uint8)
    m = zero_below_navy(img, m, box)
    m = clean(m, 50)
    save_piece(img, m, box, name, note, src_name, man)

cut_worn_tee(w4, (195, 232, 360, 318), "tammy2d_cloth_croptee_navy_print_front_v1",
             "RELAXED/HOME — navy 'BABY GIRL' flame-print crop tee, FRONT (worn-figure cut; the P03 standalone tees are plain navy). Print kept; fro curls on the shoulders excluded; underboob skin excluded. Scale ~0.94x vs P03 tees.",
             "wardrobe4", man)

json.dump(man, open(os.path.join(WD, 'clothing', 'MANIFEST-clothing-v2.json'), 'w'), indent=2)
print(f"\nTOTAL clothing v2 pieces: {len(man)}")
