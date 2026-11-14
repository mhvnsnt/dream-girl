"""Clean settei-style build (owner verdict 2026-11-11 08:59 CT): Outfit 1 production set in the
settei's clean style on the canonical canvas + Outfit 2 variant extracted from the owner's settei."""
from PIL import Image
import numpy as np, os
CW, CH = 940, 2282
os.makedirs('pieces', exist_ok=True); os.makedirs('pieces-o2', exist_ok=True)
def C(n): return Image.open(f'comps-clean/{n}.png').convert('RGBA')
def S(n): return Image.open(f'settei/{n}.png').convert('RGBA')
def canvas(): return Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
def place(base, img, w=None, h=None, cx=None, cy=None, tx=None, ty=None, rot=0):
    im = img.copy()
    if rot: im = im.rotate(rot, expand=True, resample=Image.BICUBIC)
    if w and h: nw, nh = w, h
    elif w: nw, nh = w, int(im.height * w / im.width)
    elif h: nw, nh = int(im.width * h / im.height), h
    else: nw, nh = im.size
    im = im.resize((nw, nh), Image.LANCZOS)
    x = int(cx - nw / 2) if cx is not None else int(tx)
    y = int(cy - nh / 2) if cy is not None else int(ty)
    base.alpha_composite(im, (x, y))
    return (x, y, x + nw, y + nh)
from PIL import ImageFilter
def feather(img, r=3):
    a = img.split()[3].filter(ImageFilter.GaussianBlur(r))
    img.putalpha(a)
    return img
def save(folder, name, img):
    img.save(f'{folder}/{name}.png'); print('saved', folder, name)

# ================= OUTFIT 1 — CLEAN =================
# HEADBASE from H_c00: face center in comp ~(326,400) -> canvas (415,240), scale 0.625
hb = canvas()
im = C('H_c00').resize((int(652 * 0.625), int(887 * 0.625)), Image.LANCZOS)
hb.alpha_composite(im, (int(415 - 326 * 0.625), int(240 - 400 * 0.625)))
save('pieces', 'DG_TAMMY_FRONT_HEADBASE', hb)
EYE_T = [(348, 246), (488, 246)]  # measured: base lash line y=244, chin y=430
def eye_pair(name, lc, rc):
    out = canvas()
    for comp_name, tt in [(lc, EYE_T[0]), (rc, EYE_T[1])]:
        im = C(comp_name)
        bb = im.getbbox(); im = im.crop(bb)
        nw = 165; nh = int(im.height * nw / im.width)
        im = feather(im.resize((nw, nh), Image.LANCZOS))
        out.alpha_composite(im, (int(tt[0] - nw / 2), int(tt[1] - nh / 2)))
    save('pieces', name, out)
eye_pair('DG_TAMMY_FRONT_EYES_OPEN', 'H_c01', 'H_c02')
eye_pair('DG_TAMMY_FRONT_EYES_HALF', 'H_c03', 'H_c04')
eye_pair('DG_TAMMY_FRONT_EYES_BLINK_02', 'H_c05', 'H_c06')
eye_pair('DG_TAMMY_FRONT_EYES_CLOSED_HAPPY', 'H_c07', 'H_c08')
panels = []
for nm in ['DG_TAMMY_FRONT_EYES_OPEN', 'DG_TAMMY_FRONT_EYES_HALF', 'DG_TAMMY_FRONT_EYES_BLINK_02', 'DG_TAMMY_FRONT_EYES_HALF']:
    panels.append(Image.open(f'pieces/{nm}.png').crop((240, 110, 600, 300)))
strip = Image.new('RGBA', (360 * 4, 190), (247, 183, 199, 255))
for i, p in enumerate(panels): strip.alpha_composite(p, (i * 360, 0))
strip.convert('RGB').save('pieces/DG_TAMMY_FRONT_EYES_BLINK_CYCLE.png'); print('saved blink cycle (clean)')
MOUTHS = [('H_c10', 'NEUTRAL_REST'), ('H_c11', 'NEUTRAL_A'), ('H_c12', 'NEUTRAL_O'),
          ('H_c13', 'NEUTRAL_I'), ('H_c14', 'NEUTRAL_U'), ('H_c15', 'HAPPY_SMIRK')]
for comp_name, label in MOUTHS:
    out = canvas()
    mim = C(comp_name); bb = mim.getbbox(); mim = mim.crop(bb)
    nw = 62; nh = int(mim.height * nw / mim.width)
    mim = feather(mim.resize((nw, nh), Image.LANCZOS))
    out.alpha_composite(mim, (416 - nw // 2, 352 - nh // 2))
    save('pieces', f'DG_TAMMY_FRONT_MOUTH_{label}', out)
def simple(name, img, **kw):
    out = canvas(); place(out, img, **kw); save('pieces', name, out)
simple('DG_TAMMY_FRONT_HAIRBACK', S('S_c521'), w=560, cx=385, ty=2)
simple('DG_TAMMY_FRONT_HAIRFRONT', S('S_c527'), w=385, cx=401, ty=28)
simple('DG_TAMMY_FRONT_NECKCHOKER', C('J_c00'), w=410, cx=418, ty=321)
simple('DG_TAMMY_FRONT_TORSO', C('I_c00'), w=600, h=760, cx=405, ty=430)
simple('DG_TAMMY_FRONT_LARM', C('J_c01'), h=165, tx=128, ty=520, rot=-8)
simple('DG_TAMMY_FRONT_LARM_FRONT', C('I_c07'), w=250, cx=160, cy=800, rot=-5)
simple('DG_TAMMY_FRONT_RARM', C('J_c02'), h=165, tx=625, ty=520, rot=8)
simple('DG_TAMMY_FRONT_RARM_FRONT', C('I_c02'), h=240, cx=745, cy=640, rot=-38)
simple('DG_TAMMY_FRONT_TABLET', C('I_c01'), w=375, cx=755, cy=578, rot=-4)
simple('DG_TAMMY_FRONT_HAND_R', C('I_c04'), w=165, cx=855, cy=560)
simple('DG_TAMMY_FRONT_LEG_L', C('I_c05'), w=210, h=1030, cx=290, ty=1020)
simple('DG_TAMMY_FRONT_LEG_R', C('I_c06'), w=210, h=1030, cx=540, ty=1020)
simple('DG_TAMMY_FRONT_BOOT_L', C('J_c04'), w=235, cx=300, ty=int(2278 - 235 * 426 / 432))
simple('DG_TAMMY_FRONT_BOOT_R', C('J_c03'), w=235, cx=540, ty=int(2278 - 235 * 426 / 432))

# ================= OUTFIT 2 — from the owner's settei =================
def o2(name, img, **kw):
    out = canvas(); place(out, img, **kw); save('pieces-o2', name, out)
o2('DG_TAMMY_O2_FRONT_HAIRBACK', S('S_c521'), w=560, cx=385, ty=2)
o2('DG_TAMMY_O2_FRONT_HEAD', S('S_c246'), w=380, cx=414, ty=20)
o2('DG_TAMMY_O2_FRONT_HAIRFRONT', S('S_c527'), w=385, cx=401, ty=28)
o2('DG_TAMMY_O2_FRONT_TORSO', S('S_c253'), w=560, h=473, cx=410, ty=470)
o2('DG_TAMMY_O2_FRONT_PELVIS', S('S_c624'), w=400, cx=410, ty=900)
o2('DG_TAMMY_O2_FRONT_UARM_L', S('S_c255'), h=240, tx=150, ty=500, rot=-10)
o2('DG_TAMMY_O2_FRONT_UARM_R', S('S_c256'), h=240, tx=620, ty=500, rot=10)
o2('DG_TAMMY_O2_FRONT_FARM_L', S('S_c523'), w=220, cx=225, cy=860)
o2('DG_TAMMY_O2_FRONT_FARM_R', S('S_c522'), w=220, cx=595, cy=860)
o2('DG_TAMMY_O2_FRONT_HAND_PEACE', S('S_c717'), w=90, cx=150, cy=960)
o2('DG_TAMMY_O2_FRONT_HAND_PHONE', S('S_c764'), w=100, cx=640, cy=950)
o2('DG_TAMMY_O2_FRONT_LEGS', S('S_c1361'), h=1000, cx=410, ty=1230)
o2('DG_TAMMY_O2_FRONT_CHOKER', S('S_c1478'), w=210, cx=414, ty=400)
o2('DG_TAMMY_O2_FRONT_BAG', S('S_c1367'), w=280, cx=690, cy=1420, rot=-8)
print('BUILDS DONE')
