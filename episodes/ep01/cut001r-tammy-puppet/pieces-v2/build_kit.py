"""Production build from the OWNER RIG KIT (extraction only, no generation).
Kit head defines registration: crop coords -> canvas, s=1.85, paste (185,-30).
Measured on the kit head: eyes (75.5,150.5)/(176,149.5), brows y~120-142, in the 250x370 crop."""
from PIL import Image
import numpy as np, os
CW, CH = 940, 2282
os.makedirs('pieces-kit', exist_ok=True)
S = 1.85; OX, OY = 185, -30
def K(n): return Image.open(f'kit/{n}.png').convert('RGBA')
def canvas(): return Image.new('RGBA', (CW, CH), (0, 0, 0, 0))
def tight(img):
    bb = img.getbbox()
    return img.crop(bb) if bb else img
def save(name, img):
    img.save(f'pieces-kit/{name}.png'); print('saved', name)
def kit_place(out, img, cx_crop, cy_crop, tcx, tcy, scale_mult=1.0):
    s = S * scale_mult
    im = img.resize((int(img.width * s), int(img.height * s)), Image.LANCZOS)
    out.alpha_composite(im, (int(tcx - cx_crop * s), int(tcy - cy_crop * s)))
# HEAD BASE (bare ears — EARRING LAW applied at extraction)
out = canvas()
head = K('head_front_bare')
im = head.resize((int(head.width * S), int(head.height * S)), Image.LANCZOS)
out.alpha_composite(im, (OX, OY))
save('DG_TAMMY_KIT_FRONT_HEADBASE', out)
EYE_T = [(324, 249), (510, 247)]  # canvas targets from measured crop eye centers
def eye_from_single(name, comp_file, mirror_both=True):
    out = canvas()
    im = tight(K(comp_file))
    # eye center within its tight crop ~= crop center
    for tt, flip in [(EYE_T[0], False), (EYE_T[1], True)]:
        e = im.transpose(Image.FLIP_LEFT_RIGHT) if flip else im
        w = 118; h = int(e.height * w / e.width)
        e2 = e.resize((w, h), Image.LANCZOS)
        out.alpha_composite(e2, (int(tt[0] - w / 2), int(tt[1] - h / 2)))
    save(name, out)
eye_from_single('DG_TAMMY_KIT_FRONT_EYES_OPEN', 'eyes_open')
eye_from_single('DG_TAMMY_KIT_FRONT_EYES_BLINK', 'eyes_blink')
eye_from_single('DG_TAMMY_KIT_FRONT_EYES_WINK', 'eyes_wink')  # wink state = both-side symbol set; single-eye anim in rig
# HALF pair: split the two comps of eyes_half region
half = K('eyes_half')
a = np.array(half)
from scipy import ndimage
lab, n = ndimage.label(a[:, :, 3] > 60)
sizes = ndimage.sum(a[:, :, 3] > 60, lab, range(1, n + 1))
comps = []
for i, s in enumerate(sizes):
    if s < 800: continue
    m = lab == i + 1
    ys, xs = np.where(m)
    comp = np.zeros_like(a); comp[m] = a[m]
    comps.append((xs.min(), Image.fromarray(comp[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 'RGBA')))
comps.sort(key=lambda t: t[0])
out = canvas()
for comp, tt in zip([c[1] for c in comps[:2]], EYE_T):
    w = 118; h = int(comp.height * w / comp.width)
    e2 = comp.resize((w, h), Image.LANCZOS)
    out.alpha_composite(e2, (int(tt[0] - w / 2), int(tt[1] - h / 2)))
save('DG_TAMMY_KIT_FRONT_EYES_HALF', out)
# BROWS: 3 singles in the brows region, sorted by x: Neutral, Confident, Raised
br = K('brows')
a = np.array(br)
lab, n = ndimage.label(a[:, :, 3] > 60)
sizes = ndimage.sum(a[:, :, 3] > 60, lab, range(1, n + 1))
bcomps = []
for i, s in enumerate(sizes):
    if s < 500: continue
    m = lab == i + 1
    ys, xs = np.where(m)
    comp = np.zeros_like(a); comp[m] = a[m]
    bcomps.append((xs.min(), Image.fromarray(comp[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 'RGBA')))
bcomps.sort(key=lambda t: t[0])
BROW_T = [(324, 192), (510, 190)]
for (x0, comp), label in zip(bcomps, ['NEUTRAL', 'CONFIDENT', 'RAISED']):
    out = canvas()
    for tt, flip in [(BROW_T[0], False), (BROW_T[1], True)]:
        b = comp.transpose(Image.FLIP_LEFT_RIGHT) if flip else comp
        w = 108; h = int(b.height * w / b.width)
        b2 = b.resize((w, h), Image.LANCZOS)
        out.alpha_composite(b2, (int(tt[0] - w / 2), int(tt[1] - h / 2)))
    save(f'DG_TAMMY_KIT_FRONT_BROWS_{label}', out)
# MOUTHS at canvas (417, 434) — crop mouth center ~(126, 243) mapped
for label in ['A', 'E', 'I', 'O', 'U', 'Smirk', 'Closed']:
    out = canvas()
    im = tight(K(f'mouth_{label}'))
    w = 64; h = int(im.height * w / im.width)
    im2 = im.resize((w, h), Image.LANCZOS)
    out.alpha_composite(im2, (417 - w // 2, 434 - h // 2))
    save(f'DG_TAMMY_KIT_FRONT_MOUTH_{label.upper()}', out)
def hard_alpha(img):
    a = np.array(img)
    al = a[:, :, 3]
    a[:, :, 3] = np.where(al > 200, 255, 0)
    return Image.fromarray(a, 'RGBA')
# HAIR systems (3 colors): back drape + front bangs, registered to the kit head
for color, hf, hb in [('COBALT', 'hair_front_cobalt', 'hair_back_cobalt'),
                      ('CRIMSON', 'hair_front_crimson', 'hair_back_crimson'),
                      ('JET', 'hair_front_jet', 'hair_back_jet')]:
    out = canvas()
    im = hard_alpha(tight(K(hb)))
    w = 430; h = int(im.height * w / im.width)
    im2 = im.resize((w, h), Image.LANCZOS)
    out.alpha_composite(im2, (417 - w // 2, 0))
    save(f'DG_TAMMY_KIT_FRONT_HAIRBACK_{color}', out)
    out = canvas()
    im = hard_alpha(tight(K(hf)))
    w = 330; h = int(im.height * w / im.width)
    im2 = im.resize((w, h), Image.LANCZOS)
    out.alpha_composite(im2, (417 - w // 2, 4))
    save(f'DG_TAMMY_KIT_FRONT_HAIRFRONT_{color}', out)
print('KIT BUILD DONE')
