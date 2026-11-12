#!/usr/bin/env python3
"""Tammy 2D — cut base-body sheet v1 into Harmony puppet pieces.
Source: ~/workspace/dream-girl/designs/tammy-basebody-sheet-v1.jpg (2048x1143)
Method: bbox from connected-component analysis + visual grid reads (see CHECKPOINT).
Alpha: binary 0/255 (bg-distance mask + hole fill + 1px close).
Feature pieces: skin-difference mask inside feature boxes (Eye-Roll face).
Head base: Eye-Roll face with features inpainted with sampled skin (feathered).
No generation, no Blender — pure PIL/cv2 cutting of existing owner-provided art.
"""
import json, os, hashlib
import cv2
import numpy as np
from PIL import Image

SRC = '/home/hatch/workspace/dream-girl/designs/tammy-basebody-sheet-v1.jpg'
OUT = '/home/hatch/workspace/_cast-basebodies-20261112/tammy-2d/pieces'
os.makedirs(OUT, exist_ok=True)

im_bgr = cv2.imread(SRC)
im_rgb = cv2.cvtColor(im_bgr, cv2.COLOR_BGR2RGB)
H, W = im_rgb.shape[:2]
BG = np.array([221.0, 207.0, 206.0])  # sheet pale-pink background (RGB)
print(f"source {W}x{H}")

def bg_mask(thresh=30):
    diff = np.sqrt(((im_rgb.astype(np.float32) - BG) ** 2).sum(axis=2))
    return (diff > thresh).astype(np.uint8)

def fill_holes(mask):
    """Fill interior holes (flood fill from border on inverse)."""
    h, w = mask.shape
    ff = np.zeros((h + 2, w + 2), np.uint8)
    inv = (1 - mask) * 255
    inv2 = inv.astype(np.uint8)
    cv2.floodFill(inv2, ff, (0, 0), 128)
    holes = (inv2 == 255).astype(np.uint8)  # unreached bg = holes
    return np.clip(mask + holes, 0, 1).astype(np.uint8)

def clean(mask):
    k = np.ones((3, 3), np.uint8)
    m = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, k)
    return fill_holes(m)

def cut_component(name, box, thresh=30, note=""):
    """Cut one bbox region -> RGBA PNG with binary alpha. Returns manifest entry."""
    x0, y0, x1, y1 = box
    mask_full = clean(bg_mask(thresh))
    crop_mask = mask_full[y0:y1, x0:x1]
    # keep only the connected component(s) overlapping the box centre region:
    # use the mask as-is (bbox was measured from components), drop specks < 50px
    n, lab, stats, _ = cv2.connectedComponentsWithStats(crop_mask, 8)
    keep = np.zeros_like(crop_mask)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] >= 50:
            keep[lab == i] = 1
    ys, xs = np.where(keep > 0)
    if len(xs) == 0:
        raise RuntimeError(f"{name}: empty mask in {box}")
    tx0, ty0, tx1, ty1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    pad = 2
    cx0, cy0 = max(0, tx0 - pad), max(0, ty0 - pad)
    cx1, cy1 = min(x1 - x0, tx1 + pad), min(y1 - y0, ty1 + pad)
    rgba = np.zeros((cy1 - cy0, cx1 - cx0, 4), np.uint8)
    rgba[:, :, :3] = im_rgb[y0 + cy0:y0 + cy1, x0 + cx0:x0 + cx1]
    rgba[:, :, 3] = (keep[cy0:cy1, cx0:cx1] * 255).astype(np.uint8)
    fn = f"{name}.png"
    path = os.path.join(OUT, fn)
    Image.fromarray(rgba, 'RGBA').save(path)
    total = rgba.shape[0] * rgba.shape[1]
    transp = int((rgba[:, :, 3] == 0).sum())
    semi = int(((rgba[:, :, 3] > 0) & (rgba[:, :, 3] < 255)).sum())
    md5 = hashlib.md5(open(path, 'rb').read()).hexdigest()
    entry = {"name": name, "file": f"pieces/{fn}", "bytes": os.path.getsize(path),
             "md5": md5, "size_px": [int(rgba.shape[1]), int(rgba.shape[0])],
             "sheet_box": [int(x0 + cx0), int(y0 + cy0), int(x0 + cx1), int(y0 + cy1)],
             "source_box": [int(x) for x in box],
             "alpha_transparent_pct": round(100 * transp / total, 1),
             "alpha_semi_px": semi, "note": note}
    print(f"{name}: {rgba.shape[1]}x{rgba.shape[0]} transp={entry['alpha_transparent_pct']}% semi={semi} sheet_box={entry['sheet_box']}")
    return entry

# ---- Component pieces (bboxes measured by connected components + grid reads) ----
# Character L/R: front view, viewer-left = character's RIGHT.
COMPONENTS = [
    ("tammy2d_base_torso_front_v1", (456, 182, 603, 371), "TORSO front — bare chest/belly, neck stump at top. REAL bare piece."),
    ("tammy2d_base_upperarm_R_front_v1", (371, 199, 438, 309), "UPPER ARM, character R (viewer L). REAL bare piece."),
    ("tammy2d_base_forearm_hand_R_front_v1", (314, 300, 400, 469), "FOREARM+HAND, character R (viewer L). Carries a small ring on one finger from source art — flagged, not removed."),
    ("tammy2d_base_upperarm_L_front_v1", (622, 199, 691, 309), "UPPER ARM, character L (viewer R). REAL bare piece."),
    ("tammy2d_base_forearm_hand_L_front_v1", (661, 300, 728, 462), "FOREARM+HAND, character L (viewer R). REAL bare piece."),
    ("tammy2d_base_pelvis_bikini_front_v1", (445, 354, 614, 450), "GAP — PELVIS still wears the PINK BIKINI BOTTOM from wardrobe2 Panel 03. NOT a bare piece. True bare pelvis owed (blocked generation route)."),
    ("tammy2d_base_thigh_R_front_v1", (407, 408, 518, 604), "THIGH, character R (viewer L). Ends at rounded knee — NO shin/foot R in source (GAP)."),
    ("tammy2d_base_thigh_shin_L_front_v1", (540, 408, 652, 716), "THIGH+SHIN, character L (viewer R), one connected piece. TRUNCATED at sheet panel edge (y=716) — no foot L in source (GAP)."),
    ("tammy2d_head_faceplate_eyeroll_front_v1", (267, 804, 481, 1099), "FACE PLATE, Eye-Roll front — full features baked in (plate, NOT a base). Best likeness plate; bare ears, brow dots, under-eye mark, winged liner."),
    ("tammy2d_head_base_front_bald_v1", (504, 798, 624, 961), "HEAD BASE, front bald (small) — small features baked in (M1 deviation, flagged). Rigging reference plate."),
    ("tammy2d_head_base_side_bald_v1", (658, 798, 781, 956), "HEAD BASE, side bald — small features baked in (M1 deviation, flagged)."),
    ("tammy2d_head_profile_bald_v1", (586, 953, 709, 1114), "HEAD PROFILE, bald side view — plate."),
    ("tammy2d_hair_blue_bangs_front_v1", (1300, 845, 1393, 950), "HAIR wig layer, cobalt blue — FRONT/BANGS (front, 3/4). Modular, never baked on head."),
    ("tammy2d_hair_blue_bangs_side_v1", (1301, 993, 1392, 1095), "HAIR wig layer, cobalt blue — SIDE BANGS."),
    ("tammy2d_hair_blue_drape_front_v1", (1442, 846, 1554, 1094), "HAIR wig layer, cobalt blue — BACK DRAPE front view."),
    ("tammy2d_hair_blue_drape_tq_v1", (1564, 845, 1656, 1093), "HAIR wig layer, cobalt blue — BACK DRAPE 3/4 view."),
    ("tammy2d_hair_blue_drape_side_v1", (1666, 846, 1776, 1095), "HAIR wig layer, cobalt blue — BACK DRAPE side view."),
]

manifest = []
for name, box, note in COMPONENTS:
    manifest.append(cut_component(name, box, note=note))

# ---- Feature pieces from the Eye-Roll face (skin-difference masks) ----
# Skin reference: median of cheek/forehead skin samples.
skin_samples = []
for (sx0, sy0, sx1, sy1) in [(300, 860, 340, 880), (310, 965, 350, 995), (430, 965, 460, 990)]:
    skin_samples.append(im_rgb[sy0:sy1, sx0:sx1].reshape(-1, 3))
skin_ref = np.median(np.concatenate(skin_samples), axis=0)
print("skin_ref RGB:", skin_ref)
dist_skin = np.sqrt(((im_rgb.astype(np.float32) - skin_ref) ** 2).sum(axis=2))

def cut_feature(name, box, thresh, note):
    x0, y0, x1, y1 = box
    m = (dist_skin[y0:y1, x0:x1] > thresh).astype(np.uint8)
    # drop specks < 30px, keep the rest (features are multi-part: liner + eye etc.)
    n, lab, stats, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for i in range(1, n):
        if stats[i, cv2.CC_STAT_AREA] >= 30:
            keep[lab == i] = 1
    ys, xs = np.where(keep > 0)
    if len(xs) == 0:
        raise RuntimeError(f"{name}: empty feature mask")
    tx0, ty0, tx1, ty1 = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    pad = 2
    cx0, cy0 = max(0, tx0 - pad), max(0, ty0 - pad)
    cx1, cy1 = min(x1 - x0, tx1 + pad), min(y1 - y0, ty1 + pad)
    rgba = np.zeros((cy1 - cy0, cx1 - cx0, 4), np.uint8)
    rgba[:, :, :3] = im_rgb[y0 + cy0:y0 + cy1, x0 + cx0:x0 + cx1]
    rgba[:, :, 3] = (keep[cy0:cy1, cx0:cx1] * 255).astype(np.uint8)
    fn = f"{name}.png"
    path = os.path.join(OUT, fn)
    Image.fromarray(rgba, 'RGBA').save(path)
    total = rgba.shape[0] * rgba.shape[1]
    transp = int((rgba[:, :, 3] == 0).sum())
    semi = int(((rgba[:, :, 3] > 0) & (rgba[:, :, 3] < 255)).sum())
    md5 = hashlib.md5(open(path, 'rb').read()).hexdigest()
    entry = {"name": name, "file": f"pieces/{fn}", "bytes": os.path.getsize(path),
             "md5": md5, "size_px": [int(rgba.shape[1]), int(rgba.shape[0])],
             "sheet_box": [int(x0 + cx0), int(y0 + cy0), int(x0 + cx1), int(y0 + cy1)],
             "source_box": [int(x) for x in box], "skin_thresh": thresh,
             "alpha_transparent_pct": round(100 * transp / total, 1),
             "alpha_semi_px": semi, "note": note}
    print(f"{name}: {rgba.shape[1]}x{rgba.shape[0]} transp={entry['alpha_transparent_pct']}% semi={semi} thresh={thresh} sheet_box={entry['sheet_box']}")
    return entry

FEATURES = [
    ("tammy2d_feat_eye_R_front_v1", (288, 910, 378, 958), 30, "EYE, character R (viewer L) — winged liner + eye, skin-difference mask from Eye-Roll face."),
    ("tammy2d_feat_brow_R_front_v1", (293, 882, 375, 910), 30, "BROW, character R (viewer L)."),
    ("tammy2d_feat_eye_L_front_v1", (393, 910, 483, 958), 30, "EYE, character L (viewer R) — winged liner + eye."),
    ("tammy2d_feat_brow_L_front_v1", (397, 882, 473, 910), 30, "BROW, character L (viewer R)."),
    ("tammy2d_feat_nose_front_v1", (352, 958, 418, 1002), 18, "NOSE — shadow/outline mask (subtle; threshold 18)."),
    ("tammy2d_feat_mouth_front_v1", (338, 994, 432, 1032), 25, "MOUTH — full glossy lips, skin-difference mask."),
]
for name, box, th, note in FEATURES:
    manifest.append(cut_feature(name, box, th, note))

# ---- Clean head base: Eye-Roll face with features flat-filled with LOCAL skin ----
# Each paint box is filled with the median skin sampled from a 6px ring just
# outside that box (forehead skin for brows, cheek skin for eyes, etc.),
# feathered 4px at the edges. Telea inpainting was tried and REJECTED:
# it smeared liner/lip colour into the skin (face assembly mean diff 3.93 -> 7.98,
# dark smudge on the cheek). Flat local fill: assembly mean diff 3.93.
face = im_rgb[804:1099, 267:481].copy().astype(np.float32)
paint_boxes = [(293, 882, 473, 910), (288, 910, 483, 958), (352, 958, 418, 1002), (338, 994, 432, 1032)]
for (bx0, by0, bx1, by1) in paint_boxes:
    lx0, ly0, lx1, ly1 = bx0 - 267, by0 - 804, bx1 - 267, by1 - 804
    # ring sample: 6px border around the box, inside the face crop
    ring = []
    rx0, ry0 = max(0, lx0 - 6), max(0, ly0 - 6)
    rx1, ry1 = min(214, lx1 + 6), min(295, ly1 + 6)
    patch = face[ry0:ry1, rx0:rx1]
    m = np.zeros(patch.shape[:2], bool)
    m[:ly0 - ry0 + 6, :] = True; m[ly1 - ry0 - 6:, :] = True
    m[:, :lx0 - rx0 + 6] = True; m[:, lx1 - rx0 - 6:] = True
    ring = patch[m]
    fill = np.median(ring, axis=0) if len(ring) else skin_ref
    region = face[ly0:ly1, lx0:lx1]
    h, w = region.shape[:2]
    alpha = np.ones((h, w), np.float32)
    f = 4
    for i in range(f):
        a = (i + 1) / (f + 1)
        alpha[i, :] *= a; alpha[-1 - i, :] *= a
        alpha[:, i] *= a; alpha[:, -1 - i] *= a
    face[ly0:ly1, lx0:lx1] = region * (1 - alpha[..., None]) + fill * alpha[..., None]
# mask: face silhouette (bg-distance) so the base is a clean skin shape
base_mask = clean(bg_mask(30))[804:1099, 267:481]
rgba = np.zeros((295, 214, 4), np.uint8)
rgba[:, :, :3] = face.astype(np.uint8)
rgba[:, :, 3] = (base_mask * 255).astype(np.uint8)
fn = "tammy2d_head_base_front_clean_v1.png"
path = os.path.join(OUT, fn)
Image.fromarray(rgba, 'RGBA').save(path)
total = 295 * 214
transp = int((rgba[:, :, 3] == 0).sum())
semi = int(((rgba[:, :, 3] > 0) & (rgba[:, :, 3] < 255)).sum())
md5 = hashlib.md5(open(path, 'rb').read()).hexdigest()
entry = {"name": "tammy2d_head_base_front_clean_v1", "file": f"pieces/{fn}",
         "bytes": os.path.getsize(path), "md5": md5, "size_px": [214, 295],
         "sheet_box": [267, 804, 481, 1099], "source_box": [267, 804, 481, 1099],
         "alpha_transparent_pct": round(100 * transp / total, 1), "alpha_semi_px": semi,
         "note": "CLEAN HEAD BASE (front) — Eye-Roll face silhouette with eyes/brows/nose/mouth flat-filled with LOCAL sampled skin (median of a 6px ring around each feature zone, feathered 4px). Features mount on this base; the filled zones sit UNDER the mounted feature pieces. Telea inpainting tried and rejected (smeared liner/lip colour, cheek smudge). Ears fused (as in source). No generation — built from existing art."}
print(f"head_base_clean: transp={entry['alpha_transparent_pct']}% semi={semi}")
manifest.append(entry)

json.dump(manifest, open('/home/hatch/workspace/_cast-basebodies-20261112/tammy-2d/pieces/MANIFEST-pieces-v1.json', 'w'), indent=2)
print(f"\nTOTAL pieces: {len(manifest)}")
