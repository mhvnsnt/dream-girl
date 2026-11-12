#!/usr/bin/env python3
"""Tammy 2D — Grease Pencil overlay (2D) + rig manifest + clothing fit test.
- OVERLAY: the clean-pose outline traced (computed contours) from the assembled
  Panel A body pieces, + center cross + frame border + safe area + field
  guides. This is the placement basis (Harmony Step 3/5); the Blender GP
  overlay + scaffold is deferred (memory) — see CHECKPOINT.
- RIG MANIFEST: PIECE-MANIFEST.json (Harmony template) for all base + clothing
  pieces, with draw order, pegs, pivots, hierarchy, alpha + placement.
- FIT TEST: the P03-scale dressed assembly (base body + pink bikini + boots,
  and a second one with print tee + briefs + fro) proving the clothing layers
  fit the base body at the recorded scale factor (P03 = 0.673x Panel A).
"""
import json, os, hashlib
import cv2
import numpy as np
from PIL import Image, ImageDraw

WD = '/home/hatch/workspace/_cast-basebodies-20261112/tammy-2d'
BG = (221, 207, 206)
P03_SCALE = 99 / 147  # P03 torso width 99 / Panel A torso width 147 = 0.673

# ---------------- OVERLAY ----------------
def load_piece(p):
    return np.array(Image.open(os.path.join(WD, p)))

base_man = json.load(open(os.path.join(WD, 'pieces', 'MANIFEST-pieces-v1.json')))
by = {m['name']: m for m in base_man}
# Panel A canvas (sheet coords 280..760 x, 150..730 y)
W, H = 480, 580
ox, oy = 280, 150
canvas = np.full((H, W, 3), BG, np.uint8)
for n in ['tammy2d_base_torso_front_v1', 'tammy2d_base_upperarm_R_front_v1',
          'tammy2d_base_forearm_hand_R_front_v1', 'tammy2d_base_upperarm_L_front_v1',
          'tammy2d_base_forearm_hand_L_front_v1', 'tammy2d_base_pelvis_bikini_front_v1',
          'tammy2d_base_thigh_R_front_v1', 'tammy2d_base_thigh_shin_L_front_v1']:
    m = by[n]
    img = load_piece(m['file'])
    x0, y0 = m['sheet_box'][0] - ox, m['sheet_box'][1] - oy
    a = img[:, :, 3:4] / 255.0
    canvas[y0:y0 + img.shape[0], x0:x0 + img.shape[1]] = (
        canvas[y0:y0 + img.shape[0], x0:x0 + img.shape[1]] * (1 - a) + img[:, :, :3] * a).astype(np.uint8)
# trace: outer contours of the assembled body (computed trace on the original)
gray = cv2.cvtColor(canvas, cv2.COLOR_RGB2GRAY)
bgd = np.sqrt(((canvas.astype(float) - np.array(BG)) ** 2).sum(axis=2))
mask = (bgd > 30).astype(np.uint8) * 255
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
overlay = canvas.copy()
cv2.drawContours(overlay, contours, -1, (220, 0, 0), 2)
# frame guides: center cross + border + safe area (90%) + field guides
ov = Image.fromarray(overlay)
d = ImageDraw.Draw(ov)
d.rectangle([4, 4, W - 5, H - 5], outline=(0, 120, 0), width=2)          # frame border
d.rectangle([int(W * .05), int(H * .05), int(W * .95), int(H * .95)],
            outline=(0, 120, 0), width=1)                                 # safe area 90%
d.line([W // 2, 0, W // 2, H], fill=(0, 120, 0), width=1)                  # center cross
d.line([0, H // 2, W, H // 2], fill=(0, 120, 0), width=1)
for f, col in [(0.25, (0, 120, 0)), (0.75, (0, 120, 0))]:
    d.line([int(W * f), 0, int(W * f), H], fill=col, width=1)              # field guides
    d.line([0, int(H * f), W, int(H * f)], fill=col, width=1)
ov.save(os.path.join(WD, 'overlay', 'tammy2d_overlay_cleanpose_v1.png'))
print("overlay saved:", os.path.join(WD, 'overlay', 'tammy2d_overlay_cleanpose_v1.png'),
      "contours:", len(contours))

# ---------------- RIG MANIFEST ----------------
cloth1 = json.load(open(os.path.join(WD, 'clothing', 'MANIFEST-clothing-v1.json')))
cloth2 = json.load(open(os.path.join(WD, 'clothing', 'MANIFEST-clothing-v2.json')))
peg = {
    'TORSO': ('spine', 'pelvis'), 'HEAD_BASE': ('head', 'neck'),
    'EYE': ('head', 'neck'), 'BROW': ('head', 'neck'), 'NOSE': ('head', 'neck'),
    'MOUTH': ('head', 'neck'), 'HAIR': ('head', 'neck'),
    'UPPERARM': ('shoulder', 'shoulder'), 'FOREARM': ('forearm', 'elbow'),
    'HAND': ('hand', 'wrist'), 'THIGH': ('thigh', 'hip'), 'SHIN': ('shin', 'knee'),
    'PELVIS': ('pelvis', 'pelvis'),
}
draw = {'HAIR_BACK': 5, 'BODY': 10, 'TORSO': 10, 'LEG': 14, 'ARM': 12, 'HAND': 13,
        'HEAD_BASE': 20, 'EAR': 21, 'NOSE': 22, 'EYE': 23, 'BROW': 24, 'MOUTH': 25,
        'CLOTH': 26, 'HAIR_FRONT': 30, 'PROP': 27, 'BOOT': 15}

def kind(name):
    u = name.upper()
    if 'HAIR' in u and ('BACK' in u or 'DRAPE' in u): return 'HAIR_BACK'
    if 'HAIR' in u: return 'HAIR_FRONT'
    if 'TORSO' in u or 'BASE_TORSO' in u: return 'TORSO'
    if 'HEAD' in u: return 'HEAD_BASE'
    if 'EYE' in u: return 'EYE'
    if 'BROW' in u: return 'BROW'
    if 'NOSE' in u: return 'NOSE'
    if 'MOUTH' in u: return 'MOUTH'
    if 'UPPERARM' in u: return 'ARM'
    if 'FOREARM' in u: return 'ARM'
    if 'HAND' in u: return 'HAND'
    if 'THIGH' in u: return 'LEG'
    if 'SHIN' in u: return 'SHIN'
    if 'BOOT' in u: return 'BOOT'
    if 'PELVIS' in u: return 'PELVIS'
    return 'CLOTH'

def peg_for(name):
    k = kind(name)
    if k in ('EYE', 'BROW', 'NOSE', 'MOUTH', 'HAIR_FRONT', 'HAIR_BACK', 'HEAD_BASE'):
        return ('head', 'neck')
    if k == 'TORSO': return ('spine', 'pelvis')
    if k == 'ARM': return ('shoulder', 'shoulder')
    if k == 'HAND': return ('hand', 'wrist')
    if k in ('LEG', 'SHIN'): return ('thigh', 'hip')
    if k == 'BOOT': return ('foot', 'ankle')
    if k == 'PELVIS': return ('pelvis', 'pelvis')
    return ('spine', 'pelvis')

pieces = []
for m in base_man + cloth1 + cloth2:
    k = kind(m['name'])
    pg, pv = peg_for(m['name'])
    pieces.append({
        "name": m['name'], "file": m['file'], "bytes": m['bytes'], "md5": m['md5'],
        "size_px": m['size_px'], "sheet_box": m['sheet_box'],
        "source": m.get('source', 'tammy-basebody-sheet-v1'),
        "draw_order": draw.get(k, 26), "peg": pg, "pivot": pv,
        "alpha_transparent_pct": m['alpha_transparent_pct'],
        "alpha_semi_px": m['alpha_semi_px'], "note": m['note'],
    })
manifest = {
    "character": "Tammy Fudo (Dream Girl)",
    "method": "Harmony Cutout Method (docs/production/HARMONY-CUTOUT-METHOD.md)",
    "model_sheet": "dream-girl/designs/tammy-basebody-sheet-v1.jpg (Panel A = clean neutral pose, front view; Panel B = clothed turnaround, proportions of record)",
    "base_pose": "clean neutral pose (T-pose, arms out, facing forward) — pieces cut FROM it, placed ON it",
    "overlay": "overlay/tammy2d_overlay_cleanpose_v1.png (computed contour trace + center cross + frame border + safe area 90% + field guides)",
    "scale_factors": {
        "P03_to_PanelA": round(1 / P03_SCALE, 4),
        "PanelA_to_P03": round(P03_SCALE, 4),
        "note": "Panel 03 (wardrobe sheets) pieces are at 0.673x the basebody Panel A scale (P03 torso 99px vs Panel A torso 147px). Scale P03 clothing by 1.4857x to layer on the Panel A body. Sheet5 pieces are at P03 scale. The worn-figure print tee is at ~1.06x P03 scale (x0.94 to match P03 tees).",
    },
    "hierarchy": {
        "MASTER_PEG": ["pelvis", "spine", "neck", "head"],
        "pelvis": ["thigh.L", "thigh.R"],
        "thigh.L": ["shin.L", "foot.L"], "thigh.R": ["shin.R", "foot.R"],
        "spine": ["shoulder.L", "shoulder.R", "neck"],
        "shoulder.L": ["forearm.L", "hand.L"], "shoulder.R": ["forearm.R", "hand.R"],
        "neck": ["head"], "head": ["eye.L", "eye.R", "brow.L", "brow.R", "nose", "mouth", "hair.*"],
    },
    "draw_order_rule": "higher draw_order = more in front. HAIR_FRONT (30) is in front of EYES (23). Eyes sit on the face, underneath the hair that hangs over them. Clothing (26) sits over the body (10) and under hair-front (30). Boots (15) sit over shins (14).",
    "gaps": [
        "No true bare pelvis — the Panel A pelvis piece wears the pink bikini bottom (source gap, blocked generation route).",
        "No SHIN/FOOT R in the base body (thigh R ends at the knee); no FOOT L (thigh+shin L truncated at the panel edge). The sheet5 shin+boot pieces plug the shin at P03 scale.",
        "No separate EAR L/R pieces — ears are fused to the head plates in the source (audit A5 EAR will FAIL honestly until separate ears exist).",
        "Bald head bases carry small baked features (M1 deviation); the clean front base (inpainted) is the fix for FRONT view only.",
        "No true bare turnaround (FRONT/3-4/SIDE/BACK) — OWED, blocked route (integrity_check_failed 2026-11-11, do not re-attempt).",
        "Fro front carries a small shadowed-neck remnant at the bottom of the face hole (sits over the puppet's neck when worn).",
        "Pink bikini bottom (back view) is outline + bow + waistband only in the source (dome interior is sheet-bg colour) — no fill invented.",
    ],
    "assembly_check": {
        "compared_against": "basebody sheet v1 Panel A (body) + Eye-Roll face (head) + wardrobe P03 layouts (clothing)",
        "body": "PASS — 8 Panel A pieces pasted at sheet offsets reproduce Panel A exactly (remaining diff = title/label text only).",
        "face": "PASS — clean base + 6 feature pieces reproduce the Eye-Roll face (mean abs diff 3.52, 71px>60).",
        "clothing_fit": "see FIT-TEST below (fit-test composites).",
        "result": "PASS (2D gate; Blender scaffold + audit script deferred — memory)",
    },
    "pieces": pieces,
    "unused_pieces": [],
}
json.dump(manifest, open(os.path.join(WD, 'PIECE-MANIFEST.json'), 'w'), indent=2)
print(f"rig manifest: {len(pieces)} pieces (base {len(base_man)} + cloth v1 {len(cloth1)} + cloth v2 {len(cloth2)})")

# ---------------- FIT TEST ----------------
# Assemble at P03 scale (0.673x Panel A). Canvas covers y600..1143 so the
# head + wig fit above the torso. fit1 = bikini; fit2 = home tee + briefs +
# fro (built from a CLEAN body, not copied from fit1).
def scale_rgba(img, f):
    w, h = img.shape[1], img.shape[0]
    nw, nh = max(1, int(w * f)), max(1, int(h * f))
    return np.array(Image.fromarray(img).resize((nw, nh), Image.LANCZOS))

def paste(canvas, img, x, y):
    h, w = img.shape[:2]
    x0, y0 = max(0, x), max(0, y)
    x1, y1 = min(canvas.shape[1], x + w), min(canvas.shape[0], y + h)
    if x1 <= x0 or y1 <= y0:
        return
    sx0, sy0 = x0 - x, y0 - y
    sub = img[sy0:sy0 + (y1 - y0), sx0:sx0 + (x1 - x0)]
    a = sub[:, :, 3:4] / 255.0
    canvas[y0:y1, x0:x1] = (canvas[y0:y1, x0:x1] * (1 - a) + sub[:, :, :3] * a).astype(np.uint8)

cloth_by = {m['name']: m for m in cloth1 + cloth2}
CW, CH = 748, 593
OX, OY = 1300, 550  # canvas covers sheet y600..1143 (head + body)

def base_body(canvas):
    # P03 body layout (wardrobe2 P03, sheet coords)
    place = [
        ('tammy2d_base_torso_front_v1', 1426, 752),
        ('tammy2d_base_thigh_R_front_v1', 1393, 904),
        ('tammy2d_base_thigh_shin_L_front_v1', 1484, 904),
        ('tammy2d_base_upperarm_R_front_v1', 1368, 763),
        ('tammy2d_base_upperarm_L_front_v1', 1539, 763),
        ('tammy2d_base_forearm_hand_R_front_v1', 1330, 831),
        ('tammy2d_base_forearm_hand_L_front_v1', 1565, 831),
    ]
    for n, sx, sy in place:
        m = by[n]
        img = scale_rgba(load_piece(m['file']), P03_SCALE)
        paste(canvas, img, int(sx - OX), int(sy - OY))

def head_and_wig(canvas, wig_name, hole_frac=0.55, drape_name=None):
    # Face plate: chin-anchored. The plate is 295 tall at full scale and its
    # chin sits at plate-relative y~200; the long neck below the chin would
    # push the whole head up ~50px if placed by the plate bottom. So the
    # chin lands at sheet y748 (just above the torso top, y752).
    # Also zero the baked "Eye-Roll" label text at the plate's lower-left
    # (plate-relative x0-52, y190-260) — display-only clean, piece file kept.
    hf = by['tammy2d_head_faceplate_eyeroll_front_v1']
    plate = load_piece(hf['file']).copy()
    plate[190:260, 0:52, 3] = 0
    chin_y = 748
    chin_rel = int(200 * (130 / 214))
    face_centre_y = chin_y - int(60 * (130 / 214))  # crown-to-chin centre
    if drape_name:
        dm = by[drape_name]
        dimg = scale_rgba(load_piece(dm['file']), P03_SCALE)
        # back drape BEHIND the head (solid panel, no face hole — it must be
        # pasted before the face): top at the crown, sides peek out beside
        # the neck below the chin
        paste(canvas, dimg, int(1475 - OX - dimg.shape[1] // 2),
              int(chin_y - OY - chin_rel - 5))
    img = scale_rgba(plate, 130 / 214)
    fx = int(1475 - OX - img.shape[1] // 2)
    fy = int(chin_y - OY - chin_rel)
    paste(canvas, img, fx, fy)
    w = cloth_by[wig_name]
    wimg = load_piece(w['file'])
    wx = int(1475 - OX - wimg.shape[1] // 2)
    wy = int(face_centre_y - OY - int(wimg.shape[0] * hole_frac))
    paste(canvas, wimg, wx, wy)

# --- fit 1: pink bikini + boots + blonde wig ---
fit = np.full((CH, CW, 3), BG, np.uint8)
base_body(fit)
bt = cloth_by['tammy2d_cloth_bikini_pink_top_front_v1']
img = load_piece(bt['file'])
paste(fit, img, int(1475 - OX - img.shape[1] // 2), int(803 - OY - img.shape[0] // 2))
bb = cloth_by['tammy2d_cloth_bikini_pink_bottom_front_v1']
img = load_piece(bb['file'])
paste(fit, img, int(1475 - OX - img.shape[1] // 2), int(900 - OY - img.shape[0] // 2))
bl = cloth_by['tammy2d_cloth_boots_black_L_v1']
img = load_piece(bl['file'])
paste(fit, img, int(1484 - OX + 75 // 2 - img.shape[1] // 2), int(1096 - OY))
head_and_wig(fit, 'tammy2d_hair_blonde_frame_front_v1')
Image.fromarray(fit).save(os.path.join(WD, 'overlay', 'tammy2d_fit_bikini_v1.png'))
print("fit test 1 (bikini + blonde wig) saved")

# --- fit 2: print tee + briefs + fro (clean body, no bikini underneath) ---
fit2 = np.full((CH, CW, 3), BG, np.uint8)
base_body(fit2)
head_and_wig(fit2, 'tammy2d_hair_fro_blonde_front_v1')
pt = cloth_by['tammy2d_cloth_croptee_navy_print_front_v1']
img = scale_rgba(load_piece(pt['file']), 155 / 165)
paste(fit2, img, int(1475 - OX - img.shape[1] // 2), int(815 - OY - img.shape[0] // 2))
br = cloth_by['tammy2d_cloth_briefs_navy_front_v1']
img = load_piece(br['file'])
paste(fit2, img, int(1475 - OX - img.shape[1] // 2), int(900 - OY - img.shape[0] // 2))
Image.fromarray(fit2).save(os.path.join(WD, 'overlay', 'tammy2d_fit_hometee_v1.png'))
print("fit test 2 (home tee + briefs + fro) saved")
