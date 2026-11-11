from PIL import Image
import numpy as np
DG = '/home/hatch/workspace/dream-girl/designs'
WK = f'{DG}/work/showcase-20261110'
W, H = 1240, 1754
canvas = Image.open(f'{DG}/layers-ep1-cover/00-background.png').convert('RGBA').resize((W, H))
canvas.alpha_composite(Image.open(f'{DG}/layers-ep1-cover/06-deco.png').convert('RGBA').resize((W, H)), (0, 0))

FACES = {
    'quezada': ((0.46, 0.10), (0.19, 0.085)), 'ozzie': ((0.50, 0.12), (0.20, 0.10)),
    'terico': ((0.485, 0.062), (0.115, 0.045)), 'montray': ((0.38, 0.29), (0.09, 0.08)),
    'boochie': ((0.335, 0.135), (0.13, 0.09)), 'janae': ((0.52, 0.15), (0.20, 0.12)),
    'tammy': ((0.47, 0.105), (0.16, 0.06)),
}
FILES = {'quezada': 'cutout-quezada.png', 'ozzie': 'cutout-ozzie.png', 'terico': 'cutout-terico.png',
         'montray': 'cutout-montray.png', 'boochie': 'cutout-boochie.png', 'janae': 'cutout-janae.png',
         'tammy': 'tammy-figure-fullbody-v1.png'}
placed = []  # (name, x, y, w, h, alpha)

def overlaps_face(x, y, a, skip=()):
    for (pn, px, py, pw, ph, pa) in placed:
        if pn in skip: continue
        (fx, fy), (hx, hy) = FACES[pn]
        fx0, fy0 = int(px + (fx - hx) * pw) - 6, int(py + (fy - hy) * ph) - 6
        fx1, fy1 = int(px + (fx + hx) * pw) + 6, int(py + (fy + hy) * ph) + 6
        ox0, oy0 = max(fx0, x), max(fy0, y)
        ox1, oy1 = min(fx1, x + a.shape[1]), min(fy1, y + a.shape[0])
        if ox1 > ox0 and oy1 > oy0:
            if (a[oy0 - y:oy1 - y, ox0 - x:ox1 - x] > 40).mean() > 0.02:
                return pn
    return None

def covers_feet(x, y, a):
    # returns name of an earlier FULL figure whose bottom-band pixels get covered >2%
    for (pn, px, py, pw, ph, pa) in placed:
        if pn in ('janae',):  # janae's sheet figure is 3/4; tammy now has boots (v6 completion)
            continue
        if py + ph < 1500:  # only ground-line (front row) figures' feet are protected; back-row feet sit behind the front row by design
            continue
            continue
        band = pa[int(ph * 0.87):, :]
        ys, xs = np.where(band > 40)
        if len(ys) == 0: continue
        gx, gy = xs + px, ys + py + int(ph * 0.87)
        inside = (gx >= x) & (gx < x + a.shape[1]) & (gy >= y) & (gy < y + a.shape[0])
        if inside.sum() == 0: continue
        cov = (a[gy[inside] - y, gx[inside] - x] > 40).sum() / max(len(gx), 1)
        if cov > 0.10:
            return pn
    return None


def covers_terico_arm(x, y, a):
    for (pn, px, py, pw, ph, pa) in placed:
        if pn != 'terico': continue
        for (zx0, zy0, zx1, zy1) in [(0.00, 0.24, 0.19, 0.52), (0.76, 0.22, 1.00, 0.50)]:
            gx0, gy0 = px + int(zx0 * pw), py + int(zy0 * ph)
            gx1, gy1 = px + int(zx1 * pw), py + int(zy1 * ph)
            zone = pa[gy0 - py:gy1 - py, gx0 - px:gx1 - px]
            ys, xs = np.where(zone > 40)
            if len(ys) == 0: continue
            gx, gy = xs + gx0, ys + gy0
            inside = (gx >= x) & (gx < x + a.shape[1]) & (gy >= y) & (gy < y + a.shape[0])
            if inside.sum() == 0: continue
            cov = (a[gy[inside] - y, gx[inside] - x] > 40).sum() / max(len(gx), 1)
            if cov > 0.10: return True
    return False

def try_place_diag(name, target_h, cx, bottom):
    im = Image.open(f'{DG}/{FILES[name]}').convert('RGBA')
    sc = target_h / im.height
    im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    a = np.array(im)[:, :, 3]
    for dx, dy in [(0, 0), (0, -30), (-35, 0), (35, 0), (0, -60), (-70, 0), (70, 0), (0, 30), (-35, -45), (35, -45), (0, -90), (-110, 0), (110, 0)]:
        x = int(cx + dx - im.width / 2); y = int(bottom + dy - im.height)
        if x < 24 or y < 315 or x + im.width > W - 24 or bottom + dy > 1565:
            print(f'  ({dx},{dy}): out of bounds'); continue
        r = []
        if overlaps_face(x, y, a): r.append('face:' + overlaps_face(x, y, a))
        if covers_feet(x, y, a): r.append('feet:' + covers_feet(x, y, a))
        if covers_terico_arm(x, y, a): r.append('terico-arm')
        print(f'  ({dx},{dy}):', r if r else 'CLEAR')

def try_place(name, target_h, cx, bottom, edge_ok=False):
    im = Image.open(f'{DG}/{FILES[name]}').convert('RGBA')
    sc = target_h / im.height
    im = im.resize((int(im.width * sc), int(im.height * sc)), Image.LANCZOS)
    a = np.array(im)[:, :, 3]
    for dx, dy in [(0, 0), (0, -30), (-35, 0), (35, 0), (0, -60), (-70, 0), (70, 0), (0, 30), (-35, -45), (35, -45), (0, -90), (-110, 0), (110, 0)]:
        x = int(cx + dx - im.width / 2); y = int(bottom + dy - im.height)
        if y < 315 or bottom + dy > 1565:
            continue
        if not edge_ok and (x < 24 or x + im.width > W - 24):
            continue
        skip = ('terico',) if name == 'janae' else ()
        if overlaps_face(x, y, a, skip) or covers_feet(x, y, a) or (covers_terico_arm(x, y, a) and name != 'janae'):
            continue
        canvas.alpha_composite(im, (x, y))
        placed.append((name, x, y, im.width, im.height, a))
        print(f'{name}: x {x}-{x + im.width}, y {y}-{bottom + dy} CLEAR')
        return True
    print(f'{name}: NO CLEAR SPOT')
    return False

# TERICO FIRST in draw order = FURTHEST BACK layer (owner order 2026-11-10 22:45 CT):
# full size, right side fills the edge; everyone else draws OVER him, so he covers nobody.
tim10 = Image.open(f'{DG}/cutout-terico.png').convert('RGBA')
sc10 = 800 / tim10.height
tim10 = tim10.resize((int(tim10.width * sc10), int(tim10.height * sc10)), Image.LANCZOS)
canvas.alpha_composite(tim10, (918, 300))
placed.append(('terico', 918, 300, tim10.width, tim10.height, np.array(tim10)[:, :, 3]))
print(f'terico: x 918-{918 + tim10.width} (edge), y 300-1100 BACK-LAYER FIRST')
try_place('quezada', 810, 225, 1150)
try_place('montray', 460, 545, 1030)
try_place('janae', 545, 760, 1060)
try_place('ozzie', 890, 240, 1560)
try_place('boochie', 690, 520, 1560)
pass  # tammy placed manually below at her v5 scale/placement

# janae thigh-cut coverage by later figures (should be mostly hidden)
for (pn, px, py, pw, ph, pa) in placed:
    if pn == 'janae':
        band = pa[int(ph * 0.88):, :]
        ys, xs = np.where(band > 40)
        gx, gy = xs + px, ys + py + int(ph * 0.88)
        covered = 0
        for (qn, qx, qy, qw, qh, qa) in placed:
            if qn in ('janae', 'quezada', 'montray', 'terico'): continue
            inside = (gx >= qx) & (gx < qx + qw) & (gy >= qy) & (gy < qy + qh)
            covered += int(((qa[gy[inside] - qy, gx[inside] - qx] > 40)).sum()) if inside.sum() else 0
        print(f'janae bottom band: {covered}/{len(gx)} px covered by front row')


# TAMMY manual placement: v5 scale (0.680) and head-top (y=770); legs run off the bottom (owner order)
tim = Image.open(f'{DG}/tammy-figure-fullbody-v1.png').convert('RGBA')
tim = tim.resize((int(tim.width * 0.680), int(tim.height * 0.680)), Image.LANCZOS)
ta = np.array(tim)[:, :, 3]
tx, ty = 591, 770
for (pn, px, py, pw, ph, pa) in placed:
    (fx, fy), (hx, hy) = FACES[pn]
    fx0, fy0 = int(px + (fx - hx) * pw) - 6, int(py + (fy - hy) * ph) - 6
    fx1, fy1 = int(px + (fx + hx) * pw) + 6, int(py + (fy + hy) * ph) + 6
    ox0, oy0 = max(fx0, tx), max(fy0, ty); ox1, oy1 = min(fx1, tx + ta.shape[1]), min(fy1, ty + ta.shape[0])
    if ox1 > ox0 and oy1 > oy0:
        frac = (ta[oy0 - ty:oy1 - ty, ox0 - tx:ox1 - tx] > 40).mean()
        print(f'tammy vs {pn} face overlap fraction: {frac:.3f}')
canvas.alpha_composite(tim, (tx, ty))
placed.append(('tammy', tx, ty, tim.width, tim.height, ta))
print(f'tammy: x {tx}-{tx + tim.width}, y {ty}-{ty + tim.height} (canvas crops at 1754) MANUAL')

mark = Image.open(f'{DG}/logo/mark-a-ring.png').convert('RGBA').resize((130, 130), Image.LANCZOS)
canvas.alpha_composite(mark, (1085, 1595))
canvas.alpha_composite(Image.open(f'{DG}/layers-ep1-cover/09-masthead.png').convert('RGBA').resize((W, H)), (0, 0))
# EP.1 badge sticker (poster decoration)
badge = Image.open(f'{WK}/badge-ep1.png').convert('RGBA').resize((168, 168), Image.LANCZOS)
canvas.alpha_composite(badge, (70, 1565))
# (mark is composited earlier in v7 - see below)

# figure alpha map for text placement
fig_alpha = np.zeros((H, W), dtype=np.uint8)
for (pn, px, py, pw, ph, pa) in placed:
    cy0, cy1 = max(py, 0), min(py + ph, H)
    cx0, cx1 = max(px, 0), min(px + pw, W)
    sub = pa[cy0 - py:cy1 - py, cx0 - px:cx1 - px]
    fig_alpha[cy0:cy1, cx0:cx1] = np.maximum(fig_alpha[cy0:cy1, cx0:cx1], sub)
face_rects = []
for (pn, px, py, pw, ph, pa) in placed:
    (fx, fy), (hx, hy) = FACES[pn]
    face_rects.append((int(px + (fx - hx) * pw) - 8, int(py + (fy - hy) * ph) - 8,
                       int(px + (fx + hx) * pw) + 8, int(py + (fy + hy) * ph) + 8))

def place_text(blockfile, prefer_left):
    block = Image.open(blockfile).convert('RGBA')
    for scale in [1.0, 0.85, 0.72]:
        b = block.resize((int(block.width * scale), int(block.height * scale)), Image.LANCZOS)
        ba = np.array(b)[:, :, 3]
        glyph = ba > 40
        best = None
        xs = range(6, W - b.width - 6, 18)
        for x in xs:
            if prefer_left and x > W // 2 - 60: continue
            if not prefer_left and x < W // 2 - 140: continue
            for y in range(330, H - b.height - 150, 18):
                # hard: no glyph pixel inside any face rect
                ok = True
                for (fx0, fy0, fx1, fy1) in face_rects:
                    ox0, oy0 = max(fx0, x), max(fy0, y)
                    ox1, oy1 = min(fx1, x + b.width), min(fy1, y + b.height)
                    if ox1 > ox0 and oy1 > oy0 and glyph[oy0 - y:oy1 - y, ox0 - x:ox1 - x].any():
                        ok = False; break
                if not ok: continue
                region = fig_alpha[y:y + b.height, x:x + b.width]
                score = ((region > 40) & glyph).sum() / max(glyph.sum(), 1)
                if best is None or score < best[0]:
                    best = (score, x, y)
                    if score < 0.01: break
            if best and best[0] < 0.01: break
        if best:
            score, x, y = best
            canvas.alpha_composite(b, (x, y))
            print(f'{blockfile.split("/")[-1]}: placed at ({x},{y}) scale {scale}, figure overlap {score:.3f}')
            return True
    print(f'{blockfile.split("/")[-1]}: NO SPOT')
    return False

place_text(f'{WK}/text-left.png', True)
place_text(f'{WK}/text-right.png', False)
canvas.convert('RGB').save(f'{DG}/cast-showcase-v11.png')
print('showcase v11 saved')

# --- v7 additions: terico arm protection is checked inside try_place via FACES only;
# tammy: manual placement at her ORIGINAL v5 scale (0.680) and position (top y=770),
# legs run off the bottom edge per owner instruction 2026-11-10 22:05 CT.
