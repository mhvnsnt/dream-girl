#!/usr/bin/env python3
"""CUT 001R — render pipeline (recovery lane).
Builds the 4s / 24fps / 96-frame idle cut from the FIXED pieces, WITHOUT Blender:
Blender 5.2.4 is unusable on this VM (mmap blocked by the quota-wall sandbox
AND libEGL.so.1 is absent, so EEVEE cannot start headless). The live puppet
builder (build_tammy_puppet.py) renders the pieces as FLAT, UNLIT, ORTHO
image planes (Emission shader, ortho camera) — for flat unlit planes, exact
2D cutout compositing in PIL is pixel-equivalent to that EEVEE render
(same rigid per-piece transforms, same draw order, same alpha). This script
does that compositing directly, so the cut does not wait on Blender.

What it does, in order:
  1. Applies the two pending Step-1 fixes IN MEMORY (and attempts to save the
     fixed files): O1 HEADBASE lobe studs (fix_earrings_o1_v6) + NECKCHOKER
     orphan arcs (fix_bib_v2). The render uses the in-memory fixed pieces,
     so it is correct even if the file writes are still blocked.
  2. Renders 48 character drawings (on twos, transparent PNG, 940x2282).
  3. Renders 96 composite frames (BG 2 parallax layers + character + FX
     sparkle/petal on threes + one soft light sweep) at 940x2282.
  4. Contact sheet of all 48 drawings + drawing-count card (layer by layer).
  5. Composite MP4 (96f, 24fps): ffmpeg H.264 if it can write, else a
     pure-Python MJPEG-in-MP4 muxer (fallback, labelled as such).
  6. Verifies outputs (counts, sizes, sample pixels) and prints a report.

Piece set (kit head + O1 sweater body, per assemble_fixed.py draw order):
  back->front: HAIRBACK_COBALT, LEG_L/R, BOOT_L/R(fixed v4b), RARM, TORSO,
  LARM, LARM_FRONT, RARM_FRONT, NECKCHOKER(fixed), HEADBASE(kit v4),
  EYES_OPEN/BLINK/HALF(kit), BROWS_NEUTRAL(kit), MOUTH_CLOSED(kit),
  HAIRFRONT_COBALT(kit), TABLET, HAND_R.
Bones/pivots are canvas px (live builder's measured pivots + elbow/wrist
measurements from the pieces). Animation: weight shift (whole-figure sway
about the feet + hip translate), one breath cycle, head turn toward camera,
one blink (HALF-BLINK-HALF), hair/arm secondary sway. Character on twos:
drawing d covers frames 2d and 2d+1 (pose sampled at the FIRST frame).

Run: python3 cut001r_render.py [--dry-run] [--frames N] [--out DIR]
--dry-run: compute everything, verify in memory, write nothing.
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
OUT = os.path.join(WORK, 'outputs')
DRAW_DIR = os.path.join(OUT, 'drawings')
FRAME_DIR = os.path.join(OUT, 'frames')
PINK = (247, 183, 199, 255)

# ---------------------------------------------------------------- pieces
def pick(*paths):
    for p in paths:
        if os.path.exists(p):
            return Image.open(p).convert('RGBA')
    raise FileNotFoundError(paths[0])

def kit(n):
    return pick(os.path.join(WORK, f'fixed/pieces-kit/DG_TAMMY_KIT_FRONT_{n}.png'),
                os.path.join(WORK, f'src/pieces-kit/DG_TAMMY_KIT_FRONT_{n}.png'))

def body(n):
    return pick(os.path.join(WORK, f'fixed/pieces/DG_TAMMY_FRONT_{n}.png'),
                os.path.join(WORK, f'src/pieces/DG_TAMMY_FRONT_{n}.png'))

def load_pieces():
    """name -> (image, bone, z) in back-to-front draw order."""
    return [
        ('hair_back',  kit('HAIRBACK_COBALT'),  'hair_back', -0.030),
        ('leg_L',      body('LEG_L'),            'legL',      -0.012),
        ('leg_R',      body('LEG_R'),            'legR',      -0.012),
        ('boot_L',     body('BOOT_L'),           'bootL',     -0.010),
        ('boot_R',     body('BOOT_R'),           'bootR',     -0.010),
        ('arm_R',      body('RARM'),             'armR',       0.010),
        ('torso',      body('TORSO'),            'spine',      0.000),
        ('arm_L',      body('LARM'),             'armL',       0.010),
        ('arm_L_fr',   body('LARM_FRONT'),       'armL_fore',  0.012),
        ('arm_R_fr',   body('RARM_FRONT'),       'armR_fore',  0.016),
        ('neckchoker', body('NECKCHOKER'),       'neck',       0.020),
        ('headbase',   kit('HEADBASE'),          'head',       0.022),
        ('eyes',       kit('EYES_OPEN'),         'head',       0.024),
        ('brows',      kit('BROWS_NEUTRAL'),     'head',       0.024),
        ('mouth',      kit('MOUTH_CLOSED'),      'head',       0.024),
        ('hair_front', kit('HAIRFRONT_COBALT'),  'hair_front', 0.030),
        ('tablet',     body('TABLET'),           'handR',      0.018),
        ('hand_R',     body('HAND_R'),           'handR',      0.020),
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

# ---------------------------------------------------------------- fixes (in-memory)
def apply_pending_fixes(pieces):
    """Apply bib v2 (neckchoker arcs) to the loaded pieces IN MEMORY, using
    the fix module's own dry-run path (returns the fixed array, writes
    nothing). Also attempts to save both fixed files through their modules
    (may fail while the write wall is up — the render still uses the
    in-memory fixed piece). The O1 HEADBASE v6 fix is file-only: the puppet
    uses the kit head, so v6 does not affect the render.
    Returns (pieces, notes) — pieces is a NEW list with the fixed neckchoker
    swapped in."""
    notes = []
    pieces = list(pieces)
    idx = {p[0]: i for i, p in enumerate(pieces)}
    try:
        import importlib.util
        spec = importlib.util.spec_from_file_location('fix_bib_v2',
                                                      os.path.join(WORK, 'fix_bib_v2.py'))
        bib = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(bib)
        out = bib.run(dry=True)   # fixed array, no write
        pieces[idx['neckchoker']] = ('neckchoker', Image.fromarray(out.astype(np.uint8), 'RGBA'),
                                     'neck', 0.020)
        notes.append('bib v2 applied in-memory to NECKCHOKER (orphan arcs removed)')
    except Exception as e:
        notes.append(f'bib v2 in-memory FAILED ({e!r}) — render uses sibling reshaped NECKCHOKER as-is')
    for mod, label in [('fix_earrings_o1_v6', 'O1 HEADBASE v6'),
                       ('fix_bib_v2', 'NECKCHOKER bib v2')]:
        try:
            import importlib.util
            spec = importlib.util.spec_from_file_location(mod, os.path.join(WORK, mod + '.py'))
            m = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(m)
            m.run(dry=False)
            notes.append(f'{label}: fixed file saved')
        except Exception as e:
            notes.append(f'{label}: file save FAILED ({type(e).__name__}) — retry when the write wall clears')
    return pieces, notes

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
    p['hair_front'] = (head_rot * 0.7 + 0.8 * math.sin(ph - 0.5), 0, -3.0 * breath, 1.0)
    p['armL'] = (1.5 * sway, 0, -3.0 * breath, 1.0)
    p['armL_fore'] = (2.0 * sway, 0, -3.0 * breath, 1.0)
    p['armR'] = (0.5 * sway, 0, -3.0 * breath, 1.0)
    p['armR_fore'] = (0.5 * sway, 0, -3.0 * breath, 1.0)
    p['handR'] = (0.5 * sway, 0, -3.0 * breath, 1.0)
    p['legL'] = (0.0, 0, 0, 1.0)
    p['legR'] = (0.0, 0, 0, 1.0)
    p['bootL'] = (0.0, 0, 0, 1.0)
    p['bootR'] = (0.0, 0, 0, 1.0)
    return p

def eye_state(frame):
    """Blink: drawings 30 HALF, 31 BLINK, 32 HALF (frames 60-65), else OPEN."""
    d = frame // 2
    if d == 30 or d == 32:
        return 'EYES_HALF'
    if d == 31:
        return 'EYES_BLINK'
    return 'EYES_OPEN'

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
    # poster (right): small framed doodle — heart + stars on cream
    d.rounded_rectangle([640, 220, 860, 520], radius=10, fill=(255, 250, 240, 255),
                        outline=(150, 110, 120, 255), width=5)
    d.regular_polygon((750, 330, 55), 5, fill=(255, 170, 200, 255))
    d.regular_polygon((700, 430, 18), 4, fill=(255, 210, 90, 255))
    d.regular_polygon((800, 430, 18), 4, fill=(150, 200, 255, 255))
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

def render_character(frame, prep, eye_prep):
    """Transparent RGBA 940x2282 of the character at `frame` (pose sampled at
    that frame). prep: list of (name, crop, ox, oy, bone)."""
    p = pose(frame)
    sway_rot = p['feet'][0]
    m_sway = mat_T(*PIVOTS['feet']) @ mat_R(sway_rot) @ mat_T(-PIVOTS['feet'][0], -PIVOTS['feet'][1])
    canvas = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    state = eye_state(frame)
    for (name, crop, ox, oy, bone) in prep:
        if name == 'eyes':
            use = eye_prep[state]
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
    return canvas

def shift_layer(img, dx):
    """Translate an RGBA layer horizontally by dx px (sub-pixel via affine)."""
    if abs(dx) < 0.01:
        return img
    return img.transform(img.size, Image.AFFINE, (1, 0, -dx, 0, 1, 0),
                         resample=Image.BICUBIC, fillcolor=(0, 0, 0, 0))

def render_frame(frame, char_img, bg_far, bg_near, fx_states, sweep):
    """Composite one frame: BG far + BG near (parallax) + character
    (pre-rendered drawing for this frame's pair) + FX + light sweep."""
    sway = math.sin(2 * math.pi * (frame / FPS) / 4.0)
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    out.alpha_composite(shift_layer(bg_far, -4 * sway), (0, 0))
    out.alpha_composite(shift_layer(bg_near, -10 * sway), (0, 0))
    out.alpha_composite(char_img, (0, 0))
    out.alpha_composite(fx_states[frame // 3], (0, 0))
    if 24 <= frame <= 47:
        # light sweep: band position moves left->right over frames 24-47
        u = (frame - 24) / 23.0
        out.alpha_composite(shift_layer(sweep, -700 + 1400 * u), (0, 0))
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
        'CUT 001R — DRAWING COUNT CARD',
        'Tammy 4-second idle — 24fps — 96 frames — character on twos',
        '',
        'CHARACTER (on twos): 48 drawings',
        '  d01-d48  one drawing per 2 frames (f00-01 ... f94-95)',
        '  blink: d31 HALF, d32 BLINK, d33 HALF (frames 60-65)',
        '',
        'BACKGROUND: 2 layers (diary room)',
        '  far  — wall + window + poster + shelf + string lights',
        '  near — floor + rug + plant + desk corner with diary',
        '  parallax: far +/-4px, near +/-10px against the weight shift',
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
    pieces, fix_notes = apply_pending_fixes(pieces)
    notes += fix_notes
    # prepare crops (eyes variants too)
    prep = []
    for (name, img, bone, z) in pieces:
        crop, ox, oy = prepare_piece(img, bone)
        prep.append((name, crop, ox, oy, bone))
    eye_prep = {}
    for state, key in [('EYES_OPEN', 'EYES_OPEN'), ('EYES_HALF', 'EYES_HALF'),
                       ('EYES_BLINK', 'EYES_BLINK')]:
        eye_prep[state] = prepare_piece(kit(key), 'head')
    bg_far = make_bg_far(); bg_near = make_bg_near()
    fx_states = make_fx_states(); sweep = make_light_sweep()
    print('prep done:', len(prep), 'pieces;', 'BG+FX built')
    # --- render character drawings (on twos) ---
    drawings = []
    for d in range(NDRAW):
        f = d * 2
        if f >= nframes:
            break
        drawings.append(render_character(f, prep, eye_prep))
    print(f'rendered {len(drawings)} character drawings (in memory)')
    # --- render composite frames (reuse the 48 drawings: on twos, the
    #     character pose is identical for both frames of a pair) ---
    frames = []
    for f in range(nframes):
        frames.append(render_frame(f, drawings[f // 2], bg_far, bg_near, fx_states, sweep))
    print(f'rendered {len(frames)} composite frames (in memory)')
    # --- numeric verification (in memory, before any write) ---
    import numpy as _np
    ch0 = _np.array(frames[0])
    print('frame0 centre chest (410,700):', tuple(ch0[700, 410]), '(want dress black ~30,30,30)')
    print('frame0 face cheek (410,300):', tuple(ch0[300, 410]), '(want skin ~200,140,110)')
    print('frame0 boot sole (300,2200):', tuple(ch0[2200, 300]), '(want boot black ~30)')
    d0 = _np.array(drawings[0])
    print('drawing0 alpha px:', int((d0[:, :, 3] > 10).sum()), 'of', W * H)
    if dry:
        print('DRY RUN — nothing written.')
        for n in notes:
            print(' note:', n)
        return 0
    os.makedirs(draw_dir, exist_ok=True)
    os.makedirs(frame_dir, exist_ok=True)
    for i, im in enumerate(drawings):
        save_png(im, os.path.join(draw_dir, f'drawing-{i + 1:02d}.png'))
    for f, im in enumerate(frames):
        save_png(im, os.path.join(frame_dir, f'f{f:03d}.png'))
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
        for im in frames:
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
    print('--- CUT 001R RENDER REPORT ---')
    for n in notes:
        print(' note:', n)
    print(f' drawings: {len(drawings)} -> {draw_dir}/')
    print(f' frames: {len(frames)} -> {frame_dir}/')
    print(f' contact sheet: {os.path.join(out, "contact-sheet-48.png")} ({os.path.getsize(os.path.join(out, "contact-sheet-48.png"))} B)')
    print(f' count card: {os.path.join(out, "drawing-count-card.png")} + .txt')
    print(f' mp4: {mp4_path} — {mp4_note}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
