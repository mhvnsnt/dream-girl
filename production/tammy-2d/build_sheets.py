#!/usr/bin/env python3
"""Tammy 2D — fit test 3 (gothic dress) + the three outfit sheets.
Sheets (2048x1143, wardrobe-sheet format): beach (pink bikini + blonde),
home (print tee + briefs + fro), everyday (gothic dress + blue bangs).
The sheet figures are the P03-scale fit composites scaled 2x; the separated
pieces are shown at native size with labels. No new generation.
"""
import json, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

WD = '/home/hatch/workspace/_cast-basebodies-20261112/tammy-2d'
BG = (221, 207, 206)
P03_SCALE = 99 / 147

def font(sz, bold=True):
    for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if bold else
              '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf']:
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            pass
    return ImageFont.load_default()

def load_piece(p):
    return np.array(Image.open(os.path.join(WD, p)))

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

base_man = json.load(open(os.path.join(WD, 'pieces', 'MANIFEST-pieces-v1.json')))
cloth1 = json.load(open(os.path.join(WD, 'clothing', 'MANIFEST-clothing-v1.json')))
cloth2 = json.load(open(os.path.join(WD, 'clothing', 'MANIFEST-clothing-v2.json')))
by = {m['name']: m for m in base_man}
cloth_by = {m['name']: m for m in cloth1 + cloth2}
CW, CH = 748, 593
OX, OY = 1300, 550

def base_body(canvas):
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

# --- fit 3: gothic dress + blue bangs + boots ---
fit3 = np.full((CH, CW, 3), BG, np.uint8)
base_body(fit3)
head_and_wig(fit3, 'tammy2d_hair_blue_bangs_front_v1', hole_frac=0.70,
            drape_name='tammy2d_hair_blue_drape_front_v1')
dr = cloth_by['tammy2d_cloth_dress_gothic_front_v1']
img = load_piece(dr['file'])
paste(fit3, img, int(1475 - OX - img.shape[1] // 2), int(752 - OY))
# gothic skirt over the pelvis: the dress hem ends at the hip, so the skirt
# (separate piece) covers the bikini-bottom pelvis and runs to mid-thigh
sk = cloth_by['tammy2d_cloth_skirt_gothic_v1']
img = load_piece(sk['file'])
paste(fit3, img, int(1475 - OX - img.shape[1] // 2), int(868 - OY))
bl = cloth_by['tammy2d_cloth_boots_black_L_v1']
img = load_piece(bl['file'])
paste(fit3, img, int(1484 - OX + 75 // 2 - img.shape[1] // 2), int(1096 - OY))
Image.fromarray(fit3).save(os.path.join(WD, 'overlay', 'tammy2d_fit_dress_v1.png'))
print("fit test 3 (gothic dress + blue bangs) saved")

# ---------------- OUTFIT SHEETS ----------------
def checker(w, h):
    a = np.zeros((h, w, 3), np.uint8)
    s = 16
    for y in range(0, h, s):
        for x in range(0, w, s):
            a[y:y + s, x:x + s] = 200 if (x // s + y // s) % 2 else 240
    return Image.fromarray(a)

def sheet(title, subtitle, fit_png, piece_names, out_name):
    S = Image.new('RGB', (2048, 1143), BG)
    d = ImageDraw.Draw(S)
    d.text((40, 28), title, fill=(20, 20, 20), font=font(46))
    d.line([40, 100, 2008, 100], fill=(20, 20, 20), width=3)
    d.text((40, 112), subtitle, fill=(60, 60, 60), font=font(26, bold=False))
    # figure (fit composite, 1.5x) on the left
    fig = Image.open(os.path.join(WD, 'overlay', fit_png))
    fig2 = fig.resize((int(fig.width * 1.5), int(fig.height * 1.5)), Image.LANCZOS)
    S.paste(fig2, (60, 170))
    d.text((60, 170 + fig2.height + 12), "ASSEMBLED PUPPET — FRONT VIEW (P03 scale, 1.5x)",
           fill=(60, 60, 60), font=font(22, bold=False))
    # pieces grid on the right (native size, up to 3 cols)
    x0, y0 = 1230, 170
    cell_w, cell_h = 260, 250
    for i, name in enumerate(piece_names):
        m = cloth_by.get(name) or by.get(name)
        if m is None:
            print("  MISSING piece for sheet:", name)
            continue
        im = Image.open(os.path.join(WD, m['file']))
        bg = checker(cell_w - 8, cell_h - 40)
        sc = min((cell_w - 24) / im.width, (cell_h - 56) / im.height, 2.0)
        im2 = im.resize((max(1, int(im.width * sc)), max(1, int(im.height * sc))), Image.LANCZOS)
        bg.paste(im2, ((cell_w - 8 - im2.width) // 2, (cell_h - 40 - im2.height) // 2), im2)
        cx = x0 + (i % 3) * cell_w
        cy = y0 + (i // 3) * cell_h
        if cy + cell_h > 1120:
            break
        S.paste(bg, (cx, cy))
        label = name.replace('tammy2d_', '').replace('cloth_', '').replace('_v1', '').replace('_', ' ')
        d.text((cx + 4, cy + cell_h - 34), label[:24], fill=(20, 20, 20), font=font(17, bold=False))
    d.text((40, 1108), "Tammy 2D base-body + clothing pieces  •  branch basebody/tammy-2d (staged, owner judges)  •  P03 pieces at 0.673x Panel A — scale x1.4857 to layer on the Panel A body",
           fill=(90, 90, 90), font=font(20, bold=False))
    S.save(os.path.join(WD, 'sheets', out_name), quality=92)
    print("sheet saved:", out_name)

os.makedirs(os.path.join(WD, 'sheets'), exist_ok=True)
sheet("Tammy — BEACH: Pink Bikini + Platinum Blonde",
      "Swimwear at the beach — bare-body base + separate bikini pieces + modular blonde wig. One thing per piece, nothing baked in.",
      'tammy2d_fit_bikini_v1.png',
      ['tammy2d_cloth_bikini_pink_top_front_v1', 'tammy2d_cloth_bikini_pink_bottom_front_v1',
       'tammy2d_cloth_bikini_pink_bottom_back_v1', 'tammy2d_hair_blonde_frame_front_v1',
       'tammy2d_hair_blonde_back_v1', 'tammy2d_cloth_boots_black_L_v1'],
      'tammy2d_outfit_beach_pinkbikini_v1.jpg')
sheet("Tammy — HOME: BABY GIRL Crop Tee + Curly Fro",
      "Relaxed wear at home — bare-body base + separate crop tee + briefs + modular curly fro wig.",
      'tammy2d_fit_hometee_v1.png',
      ['tammy2d_cloth_croptee_navy_print_front_v1', 'tammy2d_cloth_croptee_navy_front_v1',
       'tammy2d_cloth_briefs_navy_front_v1', 'tammy2d_hair_fro_blonde_front_v1',
       'tammy2d_hair_fro_blonde_back_v1', 'tammy2d_cloth_prop_gamecube_v1'],
      'tammy2d_outfit_home_croptee_v1.jpg')
sheet("Tammy — EVERYDAY: Gothic Dress + Cobalt Blue",
      "Everyday outfit — bare-body base + separate gothic dress + skirt + modular cobalt blue bangs.",
      'tammy2d_fit_dress_v1.png',
      ['tammy2d_cloth_dress_gothic_front_v1', 'tammy2d_cloth_skirt_gothic_v1',
       'tammy2d_hair_blue_bangs_front_v1', 'tammy2d_hair_blue_bangs_tq_v1',
       'tammy2d_cloth_choker_spiked_s5_v1', 'tammy2d_cloth_bag_bear_ninja_v1'],
      'tammy2d_outfit_everyday_gothicdress_v1.jpg')
