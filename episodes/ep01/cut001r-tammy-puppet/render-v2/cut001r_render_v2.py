#!/usr/bin/env python3
"""CUT 001R — render pipeline v2 (successor lane).
Builds the 4s / 24fps / 96-frame idle cut from the v2 pieces, WITHOUT Blender
(same reason as v1: Blender is unusable on this VM).

v2 vs v1 (owner rejection 2026-11-11 15:12 CT: off scale, anatomy messed up,
too amateur, not anime enough, too flat; worst = tablet arm small/misscaled;
added defect: skin-colored blob behind her head):
  - head = ONE regenerated coherent figure (Horde d45), crown-to-chin 360px
    (0.158, matches the owner-approved source figure — v1's 450px was ~27%
    too tall, the chibi read). Earrings erased, thin choker erased, neck
    join clean (no blob). Blink via head_half / head_blink variants.
  - tablet arm = v1 TABLET + v1 HAND_R at 1.25x (grip on the tablet's right
    edge at mid-height) + painted ribbed sleeve tube (cuff -> torso).
    The thin RARM_FRONT stub is dropped. The d52 hand extraction was
    abandoned (bezel/chibi entanglement).
  - choker = ONLY the dark spiked band + chain + bat pendant (the tan
    trapezoid that made the blob is dropped).
  - hairback = kit HAIRBACK at X0.80/Y1.0 (feathered edges); HAIRFRONT
    skipped (d45 carries its own bangs).
  - depth: drop shadow + contact shadow under the boots + AO at the
    chin/tablet-grip overlaps + a window-light gradient wash.
  - poster: apple poster replaces the plain pink pentagon (v1 defect).

Piece set (back->front): hairback_v2, sleeve_tube, LEG_L/R, BOOT_L/R(v4b),
RARM, TORSO, LARM, LARM_FRONT, choker_band, head_d45(/half/blink),
TABLET, tablet_hand_v2. v1 body pieces are loaded from the v1 workdir.
"""
import argparse
import math
import os
import subprocess
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 940, 2282
FPS = 24
NFRAMES = 96
NDRAW = 48  # on twos
WORK = os.path.dirname(os.path.abspath(__file__))
V1WORK = '/home/hatch/workspace/_deepwire-cut001r-20261111'
OUT = os.path.join(WORK, 'outputs-v2')
DRAW_DIR = os.path.join(OUT, 'drawings')
FRAME_DIR = os.path.join(OUT, 'frames')
PINK = (247, 183, 199, 255)

# ---------------------------------------------------------------- pieces
def pick(*paths):
    for p in paths:
        if os.path.exists(p):
            return Image.open(p).convert('RGBA')
    raise FileNotFoundError(paths[0])

def v2p(n):
    return Image.open(os.path.join(WORK, 'pieces-v2', n + '.png')).convert('RGBA')

def body(n):
    return pick(os.path.join(V1WORK, f'fixed/pieces/DG_TAMMY_FRONT_{n}.png'),
                os.path.join(V1WORK, f'src/pieces/DG_TAMMY_FRONT_{n}.png'))

def load_pieces():
    """name -> (image, bone, z) in back-to-front draw order (v2 set)."""
    return [
        ('hair_back',  v2p('hairback_v2'),   'hair_back', -0.030),
        ('sleeve_tube', v2p('sleeve_tube'),  'armR',       0.008),
        ('leg_L',      body('LEG_L'),        'legL',      -0.012),
        ('leg_R',      body('LEG_R'),        'legR',      -0.012),
        ('boot_L',     body('BOOT_L'),       'bootL',     -0.010),
        ('boot_R',     body('BOOT_R'),       'bootR',     -0.010),
        ('arm_R',      body('RARM'),         'armR',       0.010),
        ('torso',      body('TORSO'),        'spine',      0.000),
        ('arm_L',      body('LARM'),         'armL',       0.010),
        ('arm_L_fr',   body('LARM_FRONT'),   'armL_fore',  0.012),
        ('neckchoker', v2p('choker_band'),   'neck',       0.020),
        ('head',       v2p('head_d45'),      'head',       0.022),
        ('tablet',     body('TABLET'),       'handR',      0.018),
        ('hand_R',     v2p('tablet_hand_v2'), 'handR',     0.020),
    ]

# bone pivots, canvas px (live builder pivots + measured elbow/wrist)
PIVOTS = {
    'root': (410, 1240), 'spine': (410, 900), 'neck': (410, 470),
    'head': (410, 505), 'hair_back': (410, 300), 'hair_front': (410, 260),
    'armL': (215, 650), 'armL_fore': (185, 690),
    'armR': (615, 640), 'armR_fore': (715, 665), 'handR': (800, 560),
    'legL': (300, 1230), 'legR': (520, 1230),
    'bootL': (300, 1780), 'bootR': (520, 1780),
    'feet': (410, 2276),
}

# v2: no pending fixes — every v2 piece has its fix baked in (earrings
# erased, choker band extracted, spike trimmed, boots v4b). The v1
# apply_pending_fixes (bib v2 + O1 HEADBASE v6) does not apply here.

# ---------------------------------------------------------------- animation
def smoothstep(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)

def ease_io(t):
    return smoothstep(t)

def pose(frame):
    """frame 0..95 -> dict bone -> (rot_deg, tx, ty, scale). Rotations about
    the bone pivot; tx/ty in canvas px; scale about the pivot (1.0 = none)."""
    t = frame / FPS
    ph = 2 * math.pi * t / 4.0            # one weight-shift cycle over 4s
    sway = math.sin(ph)                    # -1..1
    breath = (1 - math.cos(ph)) / 2        # 0..1..0, one breath over 4s
    # head turn toward camera: +3deg -> -1.5deg by t=2, ease back to +3deg
    # by t=4 (loop-closes: frame 96 == frame 0 pose)
    if t < 2:
        head_rot = 3.0 + (-1.5 - 3.0) * ease_io(t / 2)
        head_sc = 1.0 + 0.015 * ease_io(t / 2)
    else:
        head_rot = -1.5 + (3.0 + 1.5) * ease_io((t - 2) / 2)
        head_sc = 1.015 - 0.015 * ease_io((t - 2) / 2)
    p = {}
    # whole-figure sway about the feet (keeps boots planted)
    p['feet'] = (0.4 * sway, 0, 0, 1.0)
    # hips / upper body translate with the shift, plus breath lift
    p['root'] = (0.0, 6.0 * sway, -3.0 * breath, 1.0)
    p['spine'] = (-0.6 * sway, 0, -3.0 * breath, 1.0 + 0.012 * breath)
    p['neck'] = (-0.3 * sway, 0, -3.0 * breath, 1.0)
    p['head'] = (head_rot, 0, -3.0 * breath, head_sc)
    p['hair_back'] = (head_rot * 0.5 - 1.2 * math.sin(ph - 0.5), 0, -3.0 * breath, 1.0)
    p['armL'] = (1.5 * sway, 0, -3.0 * breath, 1.0)
    p['armL_fore'] = (2.0 * sway, 0, -3.0 * breath, 1.0)
    p['armR'] = (0.5 * sway, 0, -3.0 * breath, 1.0)
    p['handR'] = (0.5 * sway, 0, -3.0 * breath, 1.0)
    p['legL'] = (0.0, 0, 0, 1.0)
    p['legR'] = (0.0, 0, 0, 1.0)
    p['bootL'] = (0.0, 0, 0, 1.0)
    p['bootR'] = (0.0, 0, 0, 1.0)
    return p

def eye_state(frame):
    """Blink: drawings 30 HALF, 31 BLINK, 32 HALF (frames 60-65), else OPEN.
    In v2 the blink swaps the WHOLE head piece (d45 carries its own face)."""
    d = frame // 2
    if d == 30 or d == 32:
        return 'HEAD_HALF'
    if d == 31:
        return 'HEAD_BLINK'
    return 'HEAD_OPEN'

# ---------------------------------------------------------------- affine
def affine_params(rot_deg, tx, ty, scale, pivot):
    """Forward: rotate rot_deg about pivot, scale about pivot, then translate
    (tx,ty). Returns PIL AFFINE params (inverse map) (a,b,c,d,e,f)."""
    th = math.radians(rot_deg)
    c, s = math.cos(th) * scale, math.sin(th) * scale
    px, py = pivot
    # forward: p' = R*S*(p-pivot) + pivot + t
    # inverse: p = (R*S)^-1 * (p' - pivot - t) + pivot
    inv_det = 1.0 / (c * c + s * s)
    # (R*S)^-1 = [[c, s], [-s, c]] / (c^2+s^2)
    a, b = c * inv_det, s * inv_det
    d, e = -s * inv_det, c * inv_det
    # p = M^-1 (p' - pivot - t) + pivot
    cc = px - (a * (px + tx) + b * (py + ty))
    ff = py - (d * (px + tx) + e * (py + ty))
    return (a, b, cc, d, e, ff)

# ---------------------------------------------------------------- BG + FX
def make_bg_far():
    """Her room, far layer: diary-pink wall, window with sky, poster, shelf.
    Static art (parallax-shifted per frame)."""
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # wall: soft diary pink, slightly deeper at the top
    for y in range(0, 2100, 4):
        t = y / 2100
        r = int(250 - 6 * t); g = int(214 - 10 * t); b = int(224 - 8 * t)
        d.line([(0, y), (W, y)], fill=(r, g, b, 255), width=4)
    # faint diary-paper vertical stripes
    for x in range(0, W, 118):
        d.rectangle([x, 0, x + 2, 2100], fill=(255, 255, 255, 26))
    # window (left): rounded frame, sky, sun, two clouds
    d.rounded_rectangle([70, 180, 330, 620], radius=18, fill=(255, 255, 255, 255),
                        outline=(190, 150, 160, 255), width=6)
    d.rounded_rectangle([82, 192, 318, 608], radius=12, fill=(168, 214, 240, 255))
    d.ellipse([250, 230, 300, 280], fill=(255, 236, 160, 255))
    d.ellipse([110, 300, 190, 330], fill=(255, 255, 255, 220))
    d.ellipse([150, 320, 230, 348], fill=(255, 255, 255, 220))
    d.ellipse([210, 420, 280, 448], fill=(255, 255, 255, 200))
    d.line([200, 192, 200, 608], fill=(255, 255, 255, 255), width=6)
    d.line([82, 400, 318, 400], fill=(255, 255, 255, 255), width=6)
    # poster (right): apple poster — red apple doodle on cream (v1's plain
    # pink pentagon was a disclosed defect)
    d.rounded_rectangle([640, 220, 860, 520], radius=10, fill=(255, 250, 240, 255),
                        outline=(150, 110, 120, 255), width=5)
    # apple: red body, brown stem, green leaf, white shine, two small stars
    d.ellipse([695, 300, 805, 410], fill=(225, 60, 70, 255))
    d.ellipse([715, 290, 785, 330], fill=(225, 60, 70, 255))
    d.line([(750, 295), (750, 265)], fill=(120, 80, 50, 255), width=7)
    d.ellipse([755, 270, 800, 300], fill=(90, 170, 90, 255))
    d.ellipse([710, 315, 740, 345], fill=(255, 255, 255, 170))
    d.regular_polygon((700, 450, 16), 4, fill=(255, 210, 90, 255))
    d.regular_polygon((805, 450, 16), 4, fill=(150, 200, 255, 255))
    # shelf with books (right, below poster)
    d.rectangle([620, 640, 880, 656], fill=(150, 105, 85, 255))
    for i, (bw, bc) in enumerate([(34, (220, 90, 110)), (28, (90, 140, 200)),
                                  (30, (250, 200, 80)), (26, (120, 180, 130)),
                                  (32, (180, 120, 220))]):
        x0 = 640 + sum(b for b, _ in [(34, 0), (28, 0), (30, 0), (26, 0), (32, 0)][:i]) + i * 4
        d.rectangle([x0, 600 - (i % 2) * 6, x0 + bw, 640], fill=bc + (255,))
    # string lights across the top
    for i, x in enumerate(range(40, W - 40, 90)):
        y = 120 + int(26 * math.sin(i * 0.9))
        d.line([(x - 45, 120 + int(26 * math.sin((i - 1) * 0.9))), (x, y)],
               fill=(190, 150, 140, 255), width=2)
        d.ellipse([x - 7, y, x + 7, y + 14], fill=(255, 220, 130, 255))
    return img

def make_bg_near():
    """Her room, near layer: floor + rug + foreground plant + desk corner.
    Static art (parallax-shifted more than the far layer)."""
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    # floor: warm wood-pink gradient, bottom ~200px (soles at y2276)
    for y in range(2080, H, 4):
        t = (y - 2080) / (H - 2080)
        r = int(226 - 30 * t); g = int(178 - 28 * t); b = int(168 - 22 * t)
        d.line([(0, y), (W, y)], fill=(r, g, b, 255), width=4)
    d.line([(0, 2080), (W, 2080)], fill=(200, 150, 145, 255), width=3)
    # floor boards
    for x in range(0, W, 160):
        d.line([(x, 2080), (x - 30, H)], fill=(200, 150, 145, 90), width=2)
    # rug under her feet
    d.ellipse([180, 2160, 760, 2300], fill=(255, 190, 210, 255))
    d.ellipse([210, 2178, 730, 2282], fill=(255, 220, 232, 255), outline=(240, 170, 195, 255), width=3)
    # potted plant, bottom-left foreground
    d.polygon([(60, 2282), (180, 2282), (165, 2140), (75, 2140)], fill=(200, 110, 110, 255))
    d.ellipse([40, 2020, 120, 2160], fill=(90, 160, 100, 255))
    d.ellipse([120, 2000, 200, 2150], fill=(110, 180, 115, 255))
    d.ellipse([80, 1980, 160, 2100], fill=(80, 145, 90, 255))
    # desk corner + open diary, bottom-right foreground
    d.polygon([(700, 2282), (940, 2282), (940, 2180), (720, 2200)], fill=(170, 125, 100, 255))
    d.polygon([(730, 2190), (830, 2178), (850, 2220), (745, 2232)], fill=(255, 252, 245, 255))
    d.polygon([(850, 2178), (920, 2186), (930, 2226), (855, 2220)], fill=(250, 240, 235, 255))
    d.line([(740, 2196), (820, 2186)], fill=(200, 170, 180, 255), width=2)
    d.line([(740, 2206), (820, 2196)], fill=(200, 170, 180, 255), width=2)
    d.line([(865, 2188), (910, 2194)], fill=(200, 170, 180, 255), width=2)
    # pen on the diary
    d.line([(790, 2200), (840, 2218)], fill=(60, 60, 90, 255), width=5)
    return img

def star_points(cx, cy, r_out, r_in, n=4):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / n - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def make_fx_states(seed=11):
    """32 FX states (one per 3 frames): sparkles + drifting petals.
    Petals fall slowly across the whole cut; sparkles twinkle per state."""
    rng = np.random.default_rng(seed)
    states = []
    # fixed sparkle anchor points (they twinkle: size/alpha vary per state)
    anchors = [(rng.uniform(60, 880), rng.uniform(120, 2000)) for _ in range(14)]
    # petals: each has x0, fall speed, sway phase, size
    petals = [(rng.uniform(60, 880), rng.uniform(0.35, 0.8), rng.uniform(0, 6.28),
               rng.uniform(9, 16)) for _ in range(6)]
    for s in range(32):
        img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(img)
        # sparkles: 6-8 of the 14 anchors lit per state
        lit = rng.choice(len(anchors), size=7, replace=False)
        for k in lit:
            ax, ay = anchors[k]
            r = float(rng.uniform(7, 15))
            al = int(rng.uniform(150, 235))
            d.polygon(star_points(ax, ay, r, r * 0.32), fill=(255, 250, 210, al))
            d.ellipse([ax - 2, ay - 2, ax + 2, ay + 2], fill=(255, 255, 255, al))
        # petals drift down with the frame (state s covers frames 3s..3s+2)
        t = (s * 3) / FPS
        for (x0, speed, ph, sz) in petals:
            y = (120 + 260 * speed * t) % 2100 + 60
            x = x0 + 26 * math.sin(ph + t * 0.9)
            d.ellipse([x - sz, y - sz * 0.55, x + sz, y + sz * 0.55],
                      fill=(255, 170, 200, 200))
            d.ellipse([x - sz * 0.5, y - sz * 0.55, x + sz * 0.5, y + sz * 0.55],
                      fill=(255, 205, 225, 200))
        states.append(img)
    return states

def make_light_sweep():
    """One soft diagonal light band crossing left->right over frames 24-47.
    Returns a function frame->RGBA overlay (None outside the sweep)."""
    base = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(base)
    # diagonal band, soft edges via blur after drawing
    d.polygon([(0, 0), (260, 0), (700, H), (440, H)], fill=(255, 255, 255, 46))
    d.polygon([(260, 0), (330, 0), (770, H), (700, H)], fill=(255, 255, 255, 26))
    base = base.filter(ImageFilter.GaussianBlur(28))
    return base

# ---------------------------------------------------------------- render engine
def mat_T(tx, ty):
    return np.array([[1, 0, tx], [0, 1, ty], [0, 0, 1]], float)

def mat_R(deg):
    th = math.radians(deg)
    c, s = math.cos(th), math.sin(th)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], float)

def mat_S(sc):
    return np.array([[sc, 0, 0], [0, sc, 0], [0, 0, 1]], float)

PAD = 80

def prepare_piece(img, bone):
    """Crop to bbox + PAD; returns (crop_img, ox, oy)."""
    a = np.array(img)
    m = a[:, :, 3] > 10
    ys, xs = np.where(m)
    if not len(xs):
        return img, 0, 0
    x0 = max(0, int(xs.min()) - PAD); x1 = min(W, int(xs.max()) + PAD + 1)
    y0 = max(0, int(ys.min()) - PAD); y1 = min(H, int(ys.max()) + PAD + 1)
    return img.crop((x0, y0, x1, y1)), x0, y0

def piece_matrix(pose_entry, pivot):
    rot, tx, ty, sc = pose_entry
    px, py = pivot
    return mat_T(px + tx, py + ty) @ mat_R(rot) @ mat_S(sc) @ mat_T(-px, -py)

def render_character(frame, prep, head_prep):
    """Transparent RGBA 940x2282 of the character at `frame` (pose sampled at
    that frame). prep: list of (name, crop, ox, oy, bone). head_prep: the
    three head variants (OPEN/HALF/BLINK) — the blink swaps the whole head."""
    p = pose(frame)
    sway_rot = p['feet'][0]
    m_sway = mat_T(*PIVOTS['feet']) @ mat_R(sway_rot) @ mat_T(-PIVOTS['feet'][0], -PIVOTS['feet'][1])
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    state = eye_state(frame)
    for (name, crop, ox, oy, bone) in prep:
        if name == 'head':
            use = head_prep[state]
            crop_u, ox_u, oy_u = use
        else:
            crop_u, ox_u, oy_u = crop, ox, oy
        m_piece = piece_matrix(p[bone], PIVOTS[bone])
        m_total = m_sway @ m_piece
        m_local = mat_T(-ox_u, -oy_u) @ m_total @ mat_T(ox_u, oy_u)
        inv = np.linalg.inv(m_local)
        params = (inv[0, 0], inv[0, 1], inv[0, 2], inv[1, 0], inv[1, 1], inv[1, 2])
        warped = crop_u.transform(crop_u.size, Image.AFFINE, params,
                                  resample=Image.BICUBIC, fillcolor=(0, 0, 0, 0))
        canvas.alpha_composite(warped, (ox_u, oy_u))
    # AO at the overlaps (soft, in character space so it rides the pose):
    # under-chin shadow on the neck + grip shadow where the hand meets the tablet
    ao = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    da = ImageDraw.Draw(ao)
    da.ellipse([350, 425, 470, 465], fill=(0, 0, 0, 42))
    da.ellipse([830, 570, 930, 640], fill=(0, 0, 0, 36))
    ao = ao.filter(ImageFilter.GaussianBlur(8))
    canvas.alpha_composite(ao, (0, 0))
    return canvas

def shift_layer(img, dx):
    """Translate an RGBA layer horizontally by dx px (sub-pixel via affine)."""
    if abs(dx) < 0.01:
        return img
    return img.transform(img.size, Image.AFFINE, (1, 0, -dx, 0, 1, 0),
                         resample=Image.BICUBIC, fillcolor=(0, 0, 0, 0))

def make_light_gradient():
    """Window-light wash: soft white, strongest at the top-left (the window),
    fading to nothing at the bottom-right. Composited over the frame."""
    g = Image.new('L', (W, H), 0)
    d = ImageDraw.Draw(g)
    for i in range(40):
        t = i / 39.0
        # diagonal bands from the top-left corner
        d.line([(0, int(t * H * 1.6)), (int(t * W * 1.6), 0)], fill=int(22 * (1 - t)), width=90)
    g = g.filter(ImageFilter.GaussianBlur(60))
    wash = Image.new('RGBA', (W, H), (255, 255, 255, 255))
    wash.putalpha(g)
    return wash


def make_contact_shadow():
    """Soft dark ellipse under the boots (on the floor)."""
    s = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    d.ellipse([150, 2235, 670, 2290], fill=(0, 0, 0, 110))
    return s.filter(ImageFilter.GaussianBlur(10))


def drop_shadow(char_img):
    """The character's silhouette, darkened + blurred + offset down-right
    (depth against the wall)."""
    a = np.array(char_img)
    sil = np.zeros_like(a)
    sil[:, :, 3] = (a[:, :, 3] * 0.35).astype(np.uint8)
    img = Image.fromarray(sil, 'RGBA')
    img = img.filter(ImageFilter.GaussianBlur(10))
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    canvas.alpha_composite(img, (12, 16))
    return canvas


def render_frame(frame, char_img, bg_far, bg_near, fx_states, sweep, light_wash, contact,
                 drop=None):
    """Composite one frame: BG far + BG near (parallax) + drop shadow +
    contact shadow + character (pre-rendered drawing for this frame's pair)
    + FX + light sweep + window-light wash. `drop` is the precomputed drop
    shadow for this drawing (computed once per drawing, reused for both
    frames of the pair)."""
    sway = math.sin(2 * math.pi * (frame / FPS) / 4.0)
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    out.alpha_composite(shift_layer(bg_far, -4 * sway), (0, 0))
    out.alpha_composite(shift_layer(bg_near, -10 * sway), (0, 0))
    out.alpha_composite(drop if drop is not None else drop_shadow(char_img), (0, 0))
    out.alpha_composite(contact, (0, 0))
    out.alpha_composite(char_img, (0, 0))
    out.alpha_composite(fx_states[frame // 3], (0, 0))
    if 24 <= frame <= 47:
        # light sweep: band position moves left->right over frames 24-47
        u = (frame - 24) / 23.0
        out.alpha_composite(shift_layer(sweep, -700 + 1400 * u), (0, 0))
    out.alpha_composite(light_wash, (0, 0))
    return out.convert('RGB')

# ---------------------------------------------------------------- outputs
def save_png(img, path):
    img.save(path, 'PNG')

def contact_sheet(drawings):
    """drawings: list of 48 RGBA images. 8 cols x 6 rows, quarter-scale thumbs."""
    from PIL import ImageFont
    tw, th = 235, 571
    cols, rows = 8, 6
    label_h = 22
    header_h = 46
    sheet = Image.new('RGB', (cols * tw, header_h + rows * (th + label_h)), (255, 255, 255))
    d = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 16)
        font_s = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 13)
    except Exception:
        font = ImageFont.load_default(); font_s = font
    d.text((12, 12), 'CUT 001R — Tammy idle — 48 character drawings (on twos, 24fps)',
           fill=(30, 30, 30), font=font)
    for i, im in enumerate(drawings):
        r, c = divmod(i, cols)
        x, y = c * tw, header_h + r * (th + label_h)
        thumb = im.resize((tw, th), Image.LANCZOS)
        bg = Image.new('RGBA', (tw, th), (247, 183, 199, 255))
        bg.alpha_composite(thumb, (0, 0))
        sheet.paste(bg.convert('RGB'), (x, y))
        d.text((x + 6, y + th + 4), f'd{i + 1:02d}  f{i * 2:02d}-{i * 2 + 1:02d}',
               fill=(60, 60, 60), font=font_s)
    return sheet

def count_card():
    """Layer-by-layer drawing-count card (PNG + text). Returns (png, text)."""
    from PIL import ImageFont
    lines = [
        'CUT 001R v2 — DRAWING COUNT CARD',
        'Tammy 4-second idle — 24fps — 96 frames — character on twos',
        '',
        'CHARACTER (on twos): 48 drawings',
        '  d01-d48  one drawing per 2 frames (f00-01 ... f94-95)',
        '  blink: d31 HALF, d32 BLINK, d33 HALF (frames 60-65, whole-head variants)',
        '  head: d45 regenerated figure, crown-to-chin 360px (0.158)',
        '  tablet arm: TABLET + HAND_R 1.25x + ribbed sleeve tube',
        '',
        'BACKGROUND: 2 layers (diary room)',
        '  far  — wall + window + apple poster + shelf + string lights',
        '  near — floor + rug + plant + desk corner with diary',
        '  parallax: far +/-4px, near +/-10px against the weight shift',
        '  depth: drop shadow + boot contact shadow + AO + window-light wash',
        '',
        'FX: sparkle / petal layer on threes: 32 drawings',
        '  one FX state per 3 frames (f00-02 ... f93-95)',
        '',
        'LIGHT SWEEP: 1 effect, frames 24-47 (soft diagonal band, L->R)',
        '',
        'TOTALS: 48 character + 2 BG + 32 FX + 1 sweep = 83 drawings',
        'COMPOSITE: 96 frames @ 24fps = 4.00 s',
    ]
    text = '\n'.join(lines) + '\n'
    try:
        font = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', 20)
        font_h = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 24)
    except Exception:
        font = ImageFont.load_default(); font_h = font
    card = Image.new('RGB', (940, 640), (255, 255, 255))
    d = ImageDraw.Draw(card)
    y = 24
    for i, ln in enumerate(lines):
        d.text((28, y), ln, fill=(25, 25, 25), font=font_h if i == 0 else font)
        y += 30 if i == 0 else 28
    d.rectangle([0, 0, 939, 639], outline=(120, 120, 120), width=3)
    return card, text

# ---------------------------------------------------------------- MP4
def try_ffmpeg_mp4(frame_dir, out_path, fps=24):
    """ffmpeg H.264 from the composite PNG frames. Returns True on success."""
    cmd = ['ffmpeg', '-y', '-v', 'error', '-framerate', str(fps),
           '-i', os.path.join(frame_dir, 'f%03d.png'),
           '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-movflags', '+faststart',
           out_path]
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=600)
    if r.returncode == 0 and os.path.exists(out_path) and os.path.getsize(out_path) > 1000:
        return True
    print('ffmpeg failed:', (r.stderr or '').strip()[:300])
    return False

def _box(typ, payload):
    import struct
    return struct.pack('>I', 8 + len(payload)) + typ + payload

def _fullbox(typ, version_flags, payload):
    import struct
    return _box(typ, version_flags + payload)

def mux_mjpeg_mp4(jpegs, out_path, fps=24):
    """Minimal MJPEG-in-MP4 muxer (pure Python fallback if ffmpeg cannot write).
    jpegs: list of JPEG byte strings, one per frame. Returns (ok, note)."""
    import struct
    try:
        with open(out_path, 'wb') as f:
            f.write(_box(b'ftyp', b'isom' + struct.pack('>I', 0) + b'isomiso2mp41'))
            # mdat (placeholder: we know the JPEG sizes up front)
            mdat_payload = b''.join(jpegs)
            f.write(_box(b'mdat', mdat_payload))
            # offsets: ftyp 24 bytes, mdat header 8 bytes
            chunk_offset = 24 + 8
            offs, sizes = [], []
            pos = chunk_offset
            for j in jpegs:
                offs.append(pos); sizes.append(len(j)); pos += len(j)
            n = len(jpegs)
            w, h = 940, 2282
            # sample description: VisualSampleEntry 'jpeg'
            jpeg_entry = (b'\x00' * 6 + struct.pack('>H', 1) + b'\x00' * 16 +
                          struct.pack('>HH', w, h) + struct.pack('>II', 0x00480000, 0x00480000) +
                          struct.pack('>I', 0) + struct.pack('>H', 1) + b'\x00' * 32 +
                          struct.pack('>H', 0x0018) + struct.pack('>h', -1))
            stsd = _fullbox(b'stsd', b'\x00\x00\x00\x00',
                            struct.pack('>I', 1) + _box(b'jpeg', jpeg_entry))
            stts = _fullbox(b'stts', b'\x00\x00\x00\x00',
                            struct.pack('>I', 1) + struct.pack('>II', n, 1))
            # All frames live in ONE chunk (the mdat payload), so stsc says
            # n samples per chunk and stco has ONE entry (the chunk offset).
            stsc = _fullbox(b'stsc', b'\x00\x00\x00\x00',
                            struct.pack('>I', 1) + struct.pack('>III', 1, n, 1))
            stsz = _fullbox(b'stsz', b'\x00\x00\x00\x00',
                            struct.pack('>II', 0, n) + b''.join(struct.pack('>I', s) for s in sizes))
            stco = _fullbox(b'stco', b'\x00\x00\x00\x00',
                            struct.pack('>I', 1) + struct.pack('>I', chunk_offset))
            stbl = _box(b'stbl', stsd + stts + stsc + stsz + stco)
            minf = _box(b'minf', _fullbox(b'vmhd', b'\x00\x00\x00\x01',
                                          struct.pack('>HHHH', 0, 0, 0, 0)) +
                   _box(b'dinf', _fullbox(b'dref', b'\x00\x00\x00\x00',
                                          struct.pack('>I', 1) + _box(b'url ', b'\x00\x00\x00\x01'))) + stbl)
            mdhd = _fullbox(b'mdhd', b'\x00\x00\x00\x00',
                            struct.pack('>IIII', 0, 0, fps, n) + struct.pack('>H', 0x55c4) + struct.pack('>H', 0))
            hdlr = _fullbox(b'hdlr', b'\x00\x00\x00\x00',
                            b'\x00\x00\x00\x00vide\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00VideoHandler\x00')
            mdia = _box(b'mdia', mdhd + hdlr + minf)
            tkhd = _fullbox(b'tkhd', b'\x00\x00\x00\x07',
                            struct.pack('>II', 0, 0) + struct.pack('>I', 1) + struct.pack('>I', 0) +
                            struct.pack('>I', n) + struct.pack('>II', 0, 0) +
                            struct.pack('>hhhh', 0, 0, 0, 0) +
                            struct.pack('>9I', 0x10000, 0, 0, 0, 0x10000, 0, 0, 0, 0x40000000) +
                            struct.pack('>II', w << 16, h << 16))
            trak = _box(b'trak', tkhd + mdia)
            mvhd = _fullbox(b'mvhd', b'\x00\x00\x00\x00',
                            struct.pack('>IIII', 0, 0, fps, n) + struct.pack('>I', 0x10000) +
                            struct.pack('>H', 0x0100) + struct.pack('>HH', 0, 0) +
                            struct.pack('>9I', 0x10000, 0, 0, 0, 0x10000, 0, 0, 0, 0x40000000) +
                            struct.pack('>6I', 0, 0, 0, 0, 0, 0) + struct.pack('>I', 2))
            moov = _box(b'moov', mvhd + trak)
            f.write(moov)
        return True, f'MJPEG-MP4 fallback muxer ({n} frames, {os.path.getsize(out_path)} B)'
    except Exception as e:
        return False, f'MJPEG muxer failed: {e!r}'

def validate_mp4(path):
    """Parse top-level boxes; return (ok, note)."""
    try:
        with open(path, 'rb') as f:
            data = f.read()
        import struct
        pos, boxes = 0, []
        while pos + 8 <= len(data):
            size, typ = struct.unpack('>I4s', data[pos:pos + 8])
            if size < 8:
                break
            boxes.append((typ.decode('latin1'), size))
            pos += size
        names = [b[0] for b in boxes]
        ok = 'ftyp' in names and 'moov' in names and 'mdat' in names
        return ok, f"boxes={names} size={len(data)}"
    except Exception as e:
        return False, f'validate failed: {e!r}'

# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--frames', type=int, default=NFRAMES)
    ap.add_argument('--out', default=OUT)
    args = ap.parse_args()
    dry = args.dry_run
    nframes = args.frames
    out = args.out
    draw_dir = os.path.join(out, 'drawings')
    frame_dir = os.path.join(out, 'frames')
    notes = []
    pieces = load_pieces()
    notes.append('v2 piece set: d45 head (360px), choker band, hairback 0.80x, '
                 'tablet hand 1.25x + sleeve tube; RARM_FRONT stub dropped')
    # prepare crops (head variants too)
    prep = []
    for (name, img, bone, z) in pieces:
        crop, ox, oy = prepare_piece(img, bone)
        prep.append((name, crop, ox, oy, bone))
    head_prep = {}
    for state, key in [('HEAD_OPEN', 'head_d45'), ('HEAD_HALF', 'head_half'),
                       ('HEAD_BLINK', 'head_blink')]:
        head_prep[state] = prepare_piece(v2p(key), 'head')
    bg_far = make_bg_far(); bg_near = make_bg_near()
    fx_states = make_fx_states(); sweep = make_light_sweep()
    light_wash = make_light_gradient(); contact = make_contact_shadow()
    print('prep done:', len(prep), 'pieces;', 'BG+FX built')
    # --- render character drawings (on twos) ---
    # STREAM to disk (memory is tight: 48 RGBA drawings + 96 RGB frames
    # in memory is ~1GB and the VM aborts the full run). Drawings are
    # re-read from disk for the contact sheet; frames are read for the MP4.
    os.makedirs(draw_dir, exist_ok=True)
    os.makedirs(frame_dir, exist_ok=True)
    nd = 0
    for d in range(NDRAW):
        f = d * 2
        if f >= nframes:
            break
        im = render_character(f, prep, head_prep)
        if not dry:
            save_png(im, os.path.join(draw_dir, f'drawing-{d + 1:02d}.png'))
        nd += 1
    print(f'rendered {nd} character drawings')
    # --- render composite frames (reuse the 48 drawings: on twos, the
    #     character pose is identical for both frames of a pair) ---
    nf = 0
    for f in range(nframes):
        if dry:
            # dry-run: render a few frames in memory for verification only
            if f >= 4:
                break
            dimg = render_character((f // 2) * 2, prep, head_prep)
            fr = render_frame(f, dimg, bg_far, bg_near, fx_states, sweep,
                              light_wash, contact)
            if f == 0:
                import numpy as _np
                ch0 = _np.array(fr)
                print('frame0 centre chest (410,700):', tuple(ch0[700, 410]), '(want dress black ~30,30,30)')
                print('frame0 face cheek (440,300):', tuple(ch0[300, 440]), '(want skin ~200,140,110)')
                print('frame0 boot sole (300,2200):', tuple(ch0[2200, 300]), '(want boot black ~30)')
                print('drawing0 alpha px:', int((_np.array(dimg)[:, :, 3] > 10).sum()), 'of', W * H)
            nf += 1
        else:
            dimg = Image.open(os.path.join(draw_dir, f'drawing-{f // 2 + 1:02d}.png')).convert('RGBA')
            if f % 2 == 0:
                cur_drop = drop_shadow(dimg)
            fr = render_frame(f, dimg, bg_far, bg_near, fx_states, sweep,
                              light_wash, contact, drop=cur_drop)
            save_png(fr, os.path.join(frame_dir, f'f{f:03d}.png'))
            nf += 1
    print(f'rendered {nf} composite frames')
    if dry:
        print('DRY RUN — nothing written.')
        for n in notes:
            print(' note:', n)
        return 0
    # --- contact sheet (re-read drawings from disk) ---
    drawings = [Image.open(os.path.join(draw_dir, f'drawing-{i + 1:02d}.png')).convert('RGBA')
                for i in range(nd)]
    sheet = contact_sheet(drawings)
    save_png(sheet, os.path.join(out, 'contact-sheet-48.png'))
    card, card_text = count_card()
    save_png(card, os.path.join(out, 'drawing-count-card.png'))
    with open(os.path.join(out, 'drawing-count-card.txt'), 'w') as fh:
        fh.write(card_text)
    # --- MP4 ---
    mp4_path = os.path.join(out, 'cut001r-tammy-idle-96f.mp4')
    mp4_note = ''
    if try_ffmpeg_mp4(frame_dir, mp4_path):
        ok, vnote = validate_mp4(mp4_path)
        mp4_note = f'ffmpeg H.264 ({os.path.getsize(mp4_path)} B); validate: {vnote}'
    else:
        import io
        jpegs = []
        for f in range(nf):
            im = Image.open(os.path.join(frame_dir, f'f{f:03d}.png')).convert('RGB')
            buf = io.BytesIO()
            im.save(buf, 'JPEG', quality=92)
            jpegs.append(buf.getvalue())
        ok, mnote = mux_mjpeg_mp4(jpegs, mp4_path)
        if ok:
            ok2, vnote = validate_mp4(mp4_path)
            mp4_note = f'{mnote}; validate: {vnote}'
        else:
            mp4_note = f'MP4 FAILED ({mnote}); frames are in {frame_dir}/ — encode with: ' \
                       f'ffmpeg -framerate 24 -i {frame_dir}/f%03d.png -c:v libx264 -pix_fmt yuv420p {mp4_path}'
    # --- report ---
    print('--- CUT 001R RENDER v2 REPORT ---')
    for n in notes:
        print(' note:', n)
    print(f' drawings: {nd} -> {draw_dir}/')
    print(f' frames: {nf} -> {frame_dir}/')
    print(f' contact sheet: {os.path.join(out, "contact-sheet-48.png")} ({os.path.getsize(os.path.join(out, "contact-sheet-48.png"))} B)')
    print(f' count card: {os.path.join(out, "drawing-count-card.png")} + .txt')
    print(f' mp4: {mp4_path} — {mp4_note}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
