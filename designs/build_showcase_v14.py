from PIL import Image
import numpy as np
DG = '/home/hatch/workspace/dream-girl/designs'
WK = f'{DG}/work/showcase-20261110'
W, H = 1240, 1754
canvas = Image.open(f'{DG}/layers-ep1-cover/00-background.png').convert('RGBA').resize((W, H))
canvas.alpha_composite(Image.open(f'{DG}/layers-ep1-cover/06-deco.png').convert('RGBA').resize((W, H)), (0, 0))

# ================= v13 FILLS (owner placements 2026-11-10 23:12-23:13 CT; research: docs/research/COVER-DESIGN-NEGATIVE-SPACE-2026-11-10.md) =================
# Figures are NOT touched by the v13 blocks: fills go UNDER the figures (halftone / shadows / symbols / spirits)
# or into fig_alpha-verified empty space AFTER the figures (props block below). v12 placements stay byte-identical.
import random
from PIL import ImageDraw, ImageFilter
FL = f'{WK}/fills'
BOXES13 = {'terico': (918, 300, 325, 800), 'quezada': (63, 340, 324, 810), 'montray': (343, 570, 404, 460),
           'janae': (567, 515, 515, 545), 'ozzie': (54, 671, 371, 890), 'boochie': (323, 870, 464, 690),
           'tammy': (591, 770, 639, 1552)}
FACE_RECTS13 = []
for _n, (_x, _y, _w, _h) in BOXES13.items():
    (_fx, _fy), (_hx, _hy) = {'quezada': ((0.46, 0.10), (0.19, 0.085)), 'ozzie': ((0.50, 0.12), (0.20, 0.10)),
        'terico': ((0.485, 0.062), (0.115, 0.045)), 'montray': ((0.45, 0.30), (0.13, 0.11)),
        'boochie': ((0.335, 0.135), (0.13, 0.09)), 'janae': ((0.52, 0.15), (0.20, 0.12)),
        'tammy': ((0.47, 0.105), (0.16, 0.06))}[_n]
    FACE_RECTS13.append((int(_x + (_fx - _hx) * _w) - 14, int(_y + (_fy - _hy) * _h) - 14,
                         int(_x + (_fx + _hx) * _w) + 14, int(_y + (_fy + _hy) * _h) + 14))
_tl = Image.open(f'{WK}/text-left.png'); _tr = Image.open(f'{WK}/text-right.png')
TEXT_RECTS13 = [(6 - 10, 1122 - 10, 6 + _tl.width + 10, 1122 + _tl.height + 10),
                (492 - 10, 330 - 10, 492 + _tr.width + 10, 330 + _tr.height + 10)]
KEEP_OUT13 = FACE_RECTS13 + TEXT_RECTS13 + [(50, 1545, 260, 1754), (1065, 1575, 1240, 1754)]

def _in_rects(cx, cy, rects):
    return any(rx0 <= cx <= rx1 and ry0 <= cy <= ry1 for (rx0, ry0, rx1, ry1) in rects)

# (a) halftone dot field in the empty bottom strip (research rank 1: sunburst dissolving to halftone at the bottom)
ht = Image.new('RGBA', (W, H), (0, 0, 0, 0))
hd = ImageDraw.Draw(ht)
for gy in range(1586, 1748, 44):
    for gx in range(26 + (22 if (gy // 44) % 2 else 0), 1230, 44):
        if _in_rects(gx, gy, KEEP_OUT13): continue
        hd.ellipse([gx - 4, gy - 4, gx + 4, gy + 4], fill=(255, 255, 255, 46))
canvas.alpha_composite(ht, (0, 0))

# (b) contact shadows under every figure (research rank 3: Spy x Family ground shadows)
sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(sh)
for (cx, cy, sw, shh) in [(225, 1152, 300, 32), (545, 1032, 340, 34), (715, 1062, 430, 38), (1080, 1102, 300, 32),
                          (240, 1562, 330, 38), (520, 1562, 390, 38), (850, 1740, 470, 42)]:
    sd.ellipse([cx - sw // 2, cy - shh // 2, cx + sw // 2, cy + shh // 2], fill=(186, 62, 108, 92))
sh = sh.filter(ImageFilter.GaussianBlur(9))
canvas.alpha_composite(sh, (0, 0))

# (c) diary symbol field (owner motif order 23:13 CT: bunnies / stars / hearts / notes / sparkles from Janae's art language), UNDER figures
sym = Image.new('RGBA', (W, H), (0, 0, 0, 0))
dd = ImageDraw.Draw(sym)
def sparkle(cx, cy, s, col):
    dd.polygon([(cx, cy - s), (cx + s * 0.22, cy - s * 0.22), (cx + s, cy), (cx + s * 0.22, cy + s * 0.22),
                (cx, cy + s), (cx - s * 0.22, cy + s * 0.22), (cx - s, cy), (cx - s * 0.22, cy - s * 0.22)], fill=col)
def star5(cx, cy, s, col):
    import math
    pts = []
    for i in range(10):
        r = s if i % 2 == 0 else s * 0.45
        a = -math.pi / 2 + i * math.pi / 5
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    dd.polygon(pts, fill=col)
def heart(cx, cy, s, col):
    dd.ellipse([cx - s, cy - s * 0.75, cx - s * 0.05, cy + s * 0.2], fill=col)
    dd.ellipse([cx + s * 0.05, cy - s * 0.75, cx + s, cy + s * 0.2], fill=col)
    dd.polygon([(cx - s * 0.92, cy - s * 0.05), (cx + s * 0.92, cy - s * 0.05), (cx, cy + s)], fill=col)
def note(cx, cy, s, col):
    dd.ellipse([cx - s * 0.55, cy + s * 0.25, cx + s * 0.15, cy + s * 0.8], fill=col)
    dd.line([cx + s * 0.12, cy + s * 0.5, cx + s * 0.12, cy - s * 0.75], fill=col, width=max(2, s // 6))
    dd.polygon([(cx + s * 0.12, cy - s * 0.75), (cx + s * 0.75, cy - s * 0.5), (cx + s * 0.12, cy - s * 0.3)], fill=col)
def bunny(cx, cy, s, col):
    dd.ellipse([cx - s * 0.34, cy - s * 1.05, cx - s * 0.06, cy - s * 0.25], fill=col)
    dd.ellipse([cx + s * 0.06, cy - s * 1.05, cx + s * 0.34, cy - s * 0.25], fill=col)
    dd.ellipse([cx - s * 0.62, cy - s * 0.45, cx + s * 0.62, cy + s * 0.7], fill=col)
def bubble(cx, cy, s, col):
    dd.ellipse([cx - s, cy - s, cx + s, cy + s], outline=col, width=2)
DRAWERS = [sparkle, star5, heart, note, bunny, bubble]
COLS = [(255, 255, 255, 175), (255, 255, 255, 205), (208, 74, 124, 155), (30, 30, 40, 115)]
rng = random.Random(1123)
# v14 (owner 2026-11-11): every symbol is OFFSET and TILTED at its own angle and scale — v13's were all
# upright at near-uniform size, which read stamped-on instead of scattered. Each symbol is drawn on a
# tile, rotated, then pasted; alphas above are boosted to compensate for paste blending.
def stamp(fn, cx, cy, s, col, ang):
    global dd
    T = int(s * 4) + 10
    tile = Image.new('RGBA', (T, T), (0, 0, 0, 0))
    keep = dd
    dd = ImageDraw.Draw(tile)
    fn(T // 2, T // 2, s, col)
    dd = keep
    tile = tile.rotate(ang, expand=True, resample=Image.BICUBIC)
    sym.paste(tile, (int(cx - tile.width / 2), int(cy - tile.height / 2)), tile)
def scatter(n, xr, yr, smin, smax, amax=35):
    got = 0; tries = 0
    while got < n and tries < n * 60:
        tries += 1
        cx = rng.randint(*xr); cy = rng.randint(*yr)
        if cy < 292 or _in_rects(cx, cy, KEEP_OUT13): continue
        stamp(rng.choice(DRAWERS), cx, cy, rng.randint(smin, smax), rng.choice(COLS), rng.uniform(-amax, amax))
        got += 1
scatter(52, (25, 1215), (300, 1735), 9, 24)         # general field
scatter(14, (520, 1120), (300, 1130), 10, 20)       # denser around Janae (owner: the motifs surround her)
scatter(9, (400, 830), (1240, 1545), 15, 30, 40)    # bottom cluster by Boochie's feet: scaled up, offset, tilted
scatter(9, (60, 430), (1565, 1735), 15, 30, 40)     # bottom strip by Ozzie's feet
# one sparkle diagonal: dense near Tammy, thinning toward the bottom-left (research rank 4), slight per-spark tilt
import math as _m
def sparkle_r(cx, cy, s, col, ang):
    pts = [(cx, cy - s), (cx + s * 0.22, cy - s * 0.22), (cx + s, cy), (cx + s * 0.22, cy + s * 0.22),
           (cx, cy + s), (cx - s * 0.22, cy + s * 0.22), (cx - s, cy), (cx - s * 0.22, cy - s * 0.22)]
    ca, sa = _m.cos(_m.radians(ang)), _m.sin(_m.radians(ang))
    dd.polygon([(cx + (x - cx) * ca - (y - cy) * sa, cy + (x - cx) * sa + (y - cy) * ca) for (x, y) in pts], fill=col)
for i in range(16):
    t = i / 15
    cx = int(880 - 700 * t + 40 * np.sin(t * 3.4)); cy = int(690 + 1010 * t)
    if _in_rects(cx, cy, KEEP_OUT13): continue
    sparkle_r(cx, cy, int(27 - 17 * t), (255, 255, 255, int(175 - 95 * t)), rng.uniform(-18, 18))
canvas.alpha_composite(sym, (0, 0))

# (d) Quezada's red + blue spirits BEHIND him (owner 23:12 CT) — soft-alpha generated extractions
# v14 (owner 2026-11-11): the two spirits are SEPARATE files — BLUE raised alone into the space under the masthead D;
# RED is byte-identical to v13, exactly where it was.
for fn, th, pos in [('spirit-blue2.png', 430, (28, 185)), ('spirit-red2.png', 430, (356, 296))]:
    sp = Image.open(f'{FL}/{fn}').convert('RGBA')
    sp = sp.resize((int(sp.width * th / sp.height), th), Image.LANCZOS)
    canvas.alpha_composite(sp, pos)
    print(f'v14 spirit {fn}: at {pos}, size {sp.width}x{sp.height} (behind figures)')
# ================= end v13 background fills =================

FACES = {
    'quezada': ((0.46, 0.10), (0.19, 0.085)), 'ozzie': ((0.50, 0.12), (0.20, 0.10)),
    'terico': ((0.485, 0.062), (0.115, 0.045)), 'montray': ((0.45, 0.30), (0.13, 0.11)),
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

# TERICO FIRST = furthest back layer (owner order). Same position/size as v10.
tim12 = Image.open(f'{DG}/cutout-terico.png').convert('RGBA')
sc12 = 800 / tim12.height
tim12 = tim12.resize((int(tim12.width * sc12), int(tim12.height * sc12)), Image.LANCZOS)
canvas.alpha_composite(tim12, (918, 300))
placed.append(('terico', 918, 300, tim12.width, tim12.height, np.array(tim12)[:, :, 3]))
print(f'terico: x 918-{918 + tim12.width} (edge), y 300-1100 BACK-LAYER FIRST')
try_place('quezada', 810, 225, 1150)
try_place('montray', 460, 545, 1030)
try_place('janae', 545, 715, 1060)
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

# ================= v13 PROPS (after figures; every prop checked against fig_alpha before it lands) =================
def prop(fn, w, pos, max_cov=0.02):
    p = Image.open(f'{FL}/{fn}').convert('RGBA')
    p = p.resize((w, int(p.height * w / p.width)), Image.LANCZOS)
    pa = np.array(p)[:, :, 3]
    x, y = pos
    reg = fig_alpha[y:y + p.height, x:x + p.width]
    cov = ((reg > 40) & (pa > 40)).sum() / max((pa > 40).sum(), 1)
    print(f'v13 prop {fn}: at {pos} size {p.width}x{p.height}, figure coverage {cov:.3f}')
    if cov <= max_cov:
        canvas.alpha_composite(p, pos)
    else:
        print(f'  SKIPPED {fn}: would cover figures')
# buckle star: v14 (owner 2026-11-11) — scaled UP to fill its negative space + rotated so the star's top
# point aims upper-left at 45 degrees. PIL rotate(positive) is counterclockwise: the top point swings upper-left.
def prop_rot(fn, w, center, ang, max_cov=0.02):
    p = Image.open(f'{FL}/{fn}').convert('RGBA')
    p = p.resize((w, int(p.height * w / p.width)), Image.LANCZOS)
    p = p.rotate(ang, expand=True, resample=Image.BICUBIC)
    pa = np.array(p)[:, :, 3]
    x, y = int(center[0] - p.width / 2), int(center[1] - p.height / 2)
    reg = fig_alpha[y:y + p.height, x:x + p.width]
    cov = ((reg > 40) & (pa > 40)).sum() / max((pa > 40).sum(), 1)
    print(f'v14 prop {fn}: w {w} rot {ang} center {center} -> ({x},{y}) size {p.width}x{p.height}, figure coverage {cov:.3f}')
    if cov <= max_cov:
        canvas.alpha_composite(p, (x, y)); return True
    print(f'  v14 prop {fn} w {w}: would cover figures, trying smaller')
    return False
for _w, _c in [(168, (852, 377)), (158, (846, 377)), (148, (840, 375))]:
    if prop_rot('buckle-star.png', _w, _c, 45):
        break
prop('vinyl.png', 88, (1150, 208))                    # Terico's vinyl, up-right of his head (owner 23:12 CT)
prop('sticker-hair-blue-crop.png', 150, (445, 1595))  # chibi Tammy sticker, left of Tammy (owner 23:12 CT)
prop('sticker-hair-pink-crop.png', 138, (1096, 1438)) # pink chibi sticker, right of Tammy over the logo (owner 23:12 CT)
# ================= end v13 props =================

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
canvas.convert('RGB').save(f'{DG}/cast-showcase-v14.png')
print('showcase v14 saved')

# --- v7 additions: terico arm protection is checked inside try_place via FACES only;
# tammy: manual placement at her ORIGINAL v5 scale (0.680) and position (top y=770),
# legs run off the bottom edge per owner instruction 2026-11-10 22:05 CT.
