"""Stage 2: assemble extracted components into registered DG_TAMMY_FRONT_* pieces on the
canonical 940x2282 canvas. Registration = anatomical landmarks measured off the source figure."""
from PIL import Image, ImageDraw
import numpy as np
from scipy import ndimage
import os
CW, CH = 940, 2282
os.makedirs('pieces', exist_ok=True)
def comp(name): return Image.open(f'comps/{name}.png').convert('RGBA')
def canvas(): return Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
def place(base, img, scale=None, w=None, h=None, cx=None, cy=None, tx=None, ty=None, rot=0):
    im = img.copy()
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    if scale: nw, nh = int(im.width * scale), int(im.height * scale)
    elif w and h: nw, nh = w, h
    elif w: nw, nh = w, int(im.height * w / im.width)
    elif h: nw, nh = int(im.width * h / im.height), h
    else: nw, nh = im.size
    im = im.resize((nw, nh), Image.LANCZOS)
    x = int(cx - nw / 2) if cx is not None else int(tx)
    y = int(cy - nh / 2) if cy is not None else int(ty)
    base.alpha_composite(im, (x, y))
    return (x, y, x + nw, y + nh)
def save(name, img):
    img.save(f'pieces/{name}.png')
    print('saved', name, img.size)

# ---------- HEAD BASE: split face skin out of A_c00 by color (follows the drawn hairline) ----------
head = np.array(comp('A_c00'))
rgb = head[:, :, :3].astype(int)
alpha = head[:, :, 3] > 60
blue = (rgb[:, :, 2] > rgb[:, :, 0] + 25) & (rgb[:, :, 2] > 90) & (rgb[:, :, 0] < 150)
face_mask = alpha & ~blue
lab, n = ndimage.label(face_mask)
sizes = ndimage.sum(face_mask, lab, range(1, n + 1))
keep = np.zeros_like(face_mask)
for i, s in enumerate(sizes):
    if s > 150: keep |= lab == i + 1
face = np.zeros_like(head); face[keep] = head[keep]
face_img = Image.fromarray(face, 'RGBA')
ys, xs = np.where(keep)
fb = (xs.min(), ys.min(), xs.max(), ys.max())
print('sheet-A face skin bbox in comp:', fb)
# skin tone sample of the redrawn face
skinpx = rgb[keep & (rgb[:, :, 0] > 110) & (rgb[:, :, 0] > rgb[:, :, 2] + 25)]
print('redrawn face skin median:', np.median(skinpx, axis=0) if len(skinpx) else None, '(source: 168 129 120)')
hb = canvas()
# scale face so its skin bbox width = 302, skin bbox lands at (248, 92)
sc = 330 / 620  # face skin within comp spans ~620 of its 980 width (measured from the drawing)
face_scaled = face_img.resize((int(face_img.width * sc), int(face_img.height * sc)), Image.LANCZOS)
hb.alpha_composite(face_scaled, (int(233 - 175 * sc), int(86 - 150 * sc)))  # skin offset in comp ~(175,150)
# --- transplants from the SOURCE face: her real cross tattoo + nose shading (her own art) ---
src = Image.open('/home/hatch/workspace/dream-girl/designs/tammy-figure-fullbody-v1.png').convert('RGB')
sa = np.array(src)
cross = sa[252:292, 384:412].astype(int)
dark = cross.mean(axis=2) < 85
tp = np.zeros((40, 28, 4), np.uint8); tp[dark] = np.dstack([cross, np.full((40, 28), 255)])[dark]
tp_img = Image.fromarray(tp, 'RGBA').resize((24, 34), Image.LANCZOS)
hb.alpha_composite(tp_img, (397 - 12, 271 - 17))
nose = src.crop((446, 270, 486, 308)).convert('RGBA')
na = np.array(nose); m = np.zeros((38, 40), np.uint8); m[6:32, 6:34] = 120
na[:, :, 3] = np.minimum(na[:, :, 3], m)
hb.alpha_composite(Image.fromarray(na, 'RGBA'), (446, 270))
save('DG_TAMMY_FRONT_HEADBASE', hb)

# ---------- EYES ----------
EYE_T = [(372, 228), (502, 232)]  # target eye centers R,L (canvas)
def eye_pair(comps, brows=()):
    imgs = [comp(c) for c in comps]
    centers = [(im.width / 2, im.height / 2) for im in imgs]
    d = abs(centers[1][0] - centers[0][0]) if False else None
    # sheet-space centers: use comp bbox centers from stage-1 coords — recompute via dict below
    return imgs
SHEETC = {  # comp -> (cx, cy) center in its sheet, from stage-1 bboxes
 'A_c03': (1241, 213), 'A_c04': (1670, 213), 'A_c01': (1277, 81), 'A_c02': (1634, 81),
 'A_c06': (1246, 448), 'A_c05': (1663, 447), 'A_c10': (1254, 682), 'A_c11': (1658, 681),
 'A_c12': (1252, 906), 'A_c13': (1659, 907)}
def build_eyes(name, left_comp, right_comp, brow_comps=()):
    li, ri = comp(left_comp), comp(right_comp)
    lc, rc = SHEETC[left_comp], SHEETC[right_comp]
    dist = rc[0] - lc[0]
    s = (EYE_T[1][0] - EYE_T[0][0]) / dist
    out = canvas()
    for im, cc, tt in [(li, lc, EYE_T[0]), (ri, rc, EYE_T[1])]:
        nim = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        out.alpha_composite(nim, (int(tt[0] - im.width * s / 2), int(tt[1] - im.height * s / 2)))
    for bc, ec, tt in brow_comps:
        bim = comp(bc); bcc = SHEETC[bc]; ecc = SHEETC[ec]
        nim = bim.resize((int(bim.width * s), int(bim.height * s)), Image.LANCZOS)
        bx = tt[0] + (bcc[0] - ecc[0]) * s; by = tt[1] + (bcc[1] - ecc[1]) * s
        out.alpha_composite(nim, (int(bx - bim.width * s / 2), int(by - bim.height * s / 2)))
    save(name, out)
    return out
build_eyes('DG_TAMMY_FRONT_EYES_OPEN', 'A_c03', 'A_c04', [('A_c01', 'A_c03', EYE_T[0]), ('A_c02', 'A_c04', EYE_T[1])])
build_eyes('DG_TAMMY_FRONT_EYES_HALF', 'A_c06', 'A_c05')
build_eyes('DG_TAMMY_FRONT_EYES_BLINK_02', 'A_c10', 'A_c11')
build_eyes('DG_TAMMY_FRONT_EYES_CLOSED_HAPPY', 'A_c12', 'A_c13')
# BLINK_01: G_c01 is one patch holding both eyes; eye centers at rel (0.215,0.50)/(0.78,0.50) of bbox (70,316)-(1108,906)
g = comp('G_c01')
rel = [(0.215, 0.50), (0.78, 0.50)]
gc = [(70 + rel[0][0] * 1038, 316 + rel[0][1] * 590), (70 + rel[1][0] * 1038, 316 + rel[1][1] * 590)]
s = (EYE_T[1][0] - EYE_T[0][0]) / (gc[1][0] - gc[0][0])
out = canvas()
nim = g.resize((int(g.width * s), int(g.height * s)), Image.LANCZOS)
ox = EYE_T[0][0] - gc[0][0] * s; oy = (EYE_T[0][1] + EYE_T[1][1]) / 2 - gc[0][1] * s
out.alpha_composite(nim, (int(ox), int(oy)))
save('DG_TAMMY_FRONT_EYES_BLINK_01', out)
# blink cycle strip: OPEN -> HALF -> BLINK_02 -> HALF tight crops side by side
panels = []
for nm in ['DG_TAMMY_FRONT_EYES_OPEN', 'DG_TAMMY_FRONT_EYES_HALF', 'DG_TAMMY_FRONT_EYES_BLINK_02', 'DG_TAMMY_FRONT_EYES_HALF']:
    p = Image.open(f'pieces/{nm}.png').crop((280, 120, 600, 330))
    panels.append(p)
strip = Image.new('RGBA', (320 * 4, 210), (247, 183, 199, 255))
for i, p in enumerate(panels): strip.alpha_composite(p, (i * 320, 0))
strip.convert('RGB').save('pieces/DG_TAMMY_FRONT_EYES_BLINK_CYCLE.png')
print('saved blink cycle strip')

# ---------- MOUTHS (sheet F: rows sorted by x) ----------
NEUTRAL = ['F_c05', 'F_c00', 'F_c07', 'F_c02', 'F_c04', 'F_c03', 'F_c06', 'F_c01']
HAPPY = ['F_c14', 'F_c08', 'F_c12', 'F_c11', 'F_c10', None, None, 'F_c09']  # F/MBP from merged F_c13, split below
SHAPES = ['REST', 'A', 'I', 'O', 'U', 'F', 'MBP', 'L']
# split merged F_c13 at its narrowest alpha column in the middle third
fc = np.array(comp('F_c13'))
colsum = (fc[:, :, 3] > 60).sum(axis=0)
mid = colsum[len(colsum) // 3: 2 * len(colsum) // 3]
cut = len(colsum) // 3 + int(np.argmin(mid))
left = fc.copy(); left[:, cut:] = 0
right = fc.copy(); right[:, :cut] = 0
def tight(rgba):
    ys, xs = np.where(rgba[:, :, 3] > 20)
    return Image.fromarray(rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 'RGBA')
HAPPY[5] = ('img', tight(left)); HAPPY[6] = ('img', tight(right))
MOUTH_T = (462, 327)
for fam, lst in [('NEUTRAL', NEUTRAL), ('HAPPY', HAPPY)]:
    for cname, shape in zip(lst, SHAPES):
        im = cname[1] if isinstance(cname, tuple) else comp(cname)
        out = canvas()
        place(out, im, w=72, cx=MOUTH_T[0], cy=MOUTH_T[1])
        save(f'DG_TAMMY_FRONT_MOUTH_{fam}_{shape}', out)

# ---------- BODY + REST ----------
def simple(name, cname, **kw):
    out = canvas(); place(out, comp(cname), **kw); save(name, out); return out
simple('DG_TAMMY_FRONT_HAIRBACK', 'B_c00', w=700, cx=352, ty=6)
simple('DG_TAMMY_FRONT_HAIRFRONT', 'B_c01', w=370, cx=425, ty=16)
simple('DG_TAMMY_FRONT_NECKCHOKER', 'C_c00', w=265, cx=425, ty=362)
simple('DG_TAMMY_FRONT_TORSO', 'C_c01', w=650, h=950, cx=398, ty=255)
simple('DG_TAMMY_FRONT_LARM', 'D_c00', h=470, tx=105, ty=465, rot=-3)
simple('DG_TAMMY_FRONT_LARM_FRONT', 'D_c02', h=470, tx=8, ty=800)
simple('DG_TAMMY_FRONT_RARM', 'G_c00', h=330, cx=640, cy=590, rot=10)
simple('DG_TAMMY_FRONT_RARM_FRONT', 'D_c04', w=260, cx=640, cy=790, rot=-15)
simple('DG_TAMMY_FRONT_TABLET', 'D_c03', w=375, cx=755, cy=578)
simple('DG_TAMMY_FRONT_HAND_R', 'D_c05', w=175, cx=862, cy=565)
simple('DG_TAMMY_FRONT_THIGH_L', 'E_c00', h=520, cx=262, cy=1290)
simple('DG_TAMMY_FRONT_THIGH_R', 'E_c01', h=520, cx=560, cy=1290)
simple('DG_TAMMY_FRONT_SHIN_L', 'E_c05', h=470, cx=295, cy=1700)
simple('DG_TAMMY_FRONT_SHIN_R', 'E_c04', h=470, cx=550, cy=1700)
simple('DG_TAMMY_FRONT_BOOT_L', 'E_c06', h=520, cx=325, ty=2278 - 520)
simple('DG_TAMMY_FRONT_BOOT_R', 'E_c07', h=520, cx=532, ty=2278 - 520)
print('ALL PIECES BUILT')
