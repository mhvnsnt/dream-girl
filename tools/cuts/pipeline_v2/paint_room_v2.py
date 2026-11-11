"""CUT 101 v2 — anime-standard morning BG for Quezada's room.

Painted in-repo (PIL/numpy), NOT AI_PLATE. Deposited next to the v1 plates
in production/backgrounds/ep01/quezada-room-morning/ as *-v2.png so the
backgrounds workstream can adopt them without clobbering v1.

Goal vs v1 (which read as flat poster-boxes on a gray wall): real
perspective, morning window light, painted detail, multiplane layers.
"""
from __future__ import annotations

import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

W, H = 2560, 1440


def _lerp(a, b, t):
    return a + (b - a) * t


def _mix(c1, c2, t):
    return tuple(int(_lerp(a, b, t)) for a, b in zip(c1, c2))


def _grad(w, h, c0, c1, axis=1):
    arr = np.zeros((h, w, 3), dtype=np.float32)
    if axis == 1:  # vertical
        t = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    else:
        t = np.linspace(0, 1, w, dtype=np.float32)[None, :]
    for i in range(3):
        arr[:, :, i] = c0[i] + (c1[i] - c0[i]) * t
    return arr


def _vignette(arr, strength=0.35, power=2.2):
    h, w = arr.shape[:2]
    ys = np.linspace(-1, 1, h)[:, None]
    xs = np.linspace(-1, 1, w)[None, :]
    r = np.sqrt(xs * xs * 0.85 + ys * ys * 1.05)
    v = np.clip(1.0 - strength * np.clip(r, 0, 1) ** power, 0.4, 1.0)
    return arr * v[:, :, None]


def _noise(h, w, seed, amp=6, blur=0):
    rng = np.random.default_rng(seed)
    n = rng.normal(0, 1, (h, w)).astype(np.float32) * amp
    if blur:
        im = Image.fromarray((n + 128).clip(0, 255).astype(np.uint8))
        im = im.filter(ImageFilter.GaussianBlur(blur))
        n = np.array(im).astype(np.float32) - 128
    return n


def _line(draw, a, b, fill, width=1):
    draw.line([a, b], fill=fill, width=width)


def paint_bg_room() -> Image.Image:
    """Back wall, window, floor, ceiling, posters, mirror frame, hooks."""
    # palette — morning, cool room, warm key from the left window
    wall_cool = (58, 62, 74)
    wall_warm = (92, 78, 68)
    wall_shadow = (38, 40, 50)
    floor_dark = (46, 36, 30)
    floor_lit = (118, 88, 62)
    ceil = (44, 46, 56)
    window_out = (255, 196, 120)
    window_out2 = (255, 230, 190)

    arr = _grad(W, H, (52, 54, 66), (48, 44, 50), axis=1)
    # warm the left third (window wall)
    xs = np.linspace(0, 1, W)[None, :].astype(np.float32)
    warm = np.clip(1.0 - xs * 2.2, 0, 1) * 0.55
    arr[:, :, 0] = np.clip(arr[:, :, 0] + warm * 36, 0, 255)
    arr[:, :, 1] = np.clip(arr[:, :, 1] + warm * 18, 0, 255)
    arr[:, :, 2] = np.clip(arr[:, :, 2] - warm * 8, 0, 255)

    im = Image.fromarray(arr.astype(np.uint8), "RGB")
    d = ImageDraw.Draw(im, "RGBA")

    # --- perspective helpers ---
    # vanishing point slightly behind the mirror, a bit above mid
    VP = (1980, 620)
    # floor horizon / wall junction
    floor_y_left = 980
    floor_y_right = 1040
    # back wall rectangle in perspective: left edge of back wall, right edge, top, bottom
    # Left wall occupies x=0..520, receding toward VP
    left_wall_front = 0
    left_wall_back = 520  # corner where left wall meets back wall

    # CEILING
    d.polygon(
        [(0, 0), (W, 0), (W, 210), (left_wall_back, 250), (0, 420)],
        fill=(42, 44, 54),
    )
    # ceiling beams receding
    for i, t in enumerate(np.linspace(0.05, 0.9, 6)):
        x = int(_lerp(80, VP[0], t))
        y1 = int(_lerp(0, 200, t * 0.4))
        col = (36, 37, 46, 180)
        d.line([(x, 0), (int(_lerp(x, VP[0], 0.3)), int(_lerp(0, VP[1], 0.12)))], fill=col, width=6 - i // 2)

    # LEFT WALL
    d.polygon(
        [(0, 0), (left_wall_back, 250), (left_wall_back, floor_y_left), (0, H)],
        fill=(70, 64, 62),
    )
    # left wall gradient: brighter near window
    left = np.array(im)
    # we'll paint window on top

    # BACK WALL
    d.polygon(
        [(left_wall_back, 250), (W, 180), (W, floor_y_right), (left_wall_back, floor_y_left)],
        fill=(62, 64, 76),
    )

    # FLOOR — perspective planks toward VP
    d.polygon(
        [(0, H), (0, int(H * 0.92)), (left_wall_back, floor_y_left), (W, floor_y_right), (W, H)],
        fill=(58, 44, 36),
    )
    # planks
    floor_poly_ys = (floor_y_left, floor_y_right)
    rng = np.random.default_rng(7)
    # receding longitudinal lines
    for i, t in enumerate(np.linspace(-0.6, 1.4, 28)):
        x0 = int(_lerp(-400, W + 400, (t + 0.6) / 2.0))
        # line from bottom to VP, clipped to floor
        # parametric
        pts = []
        for u in np.linspace(0, 1, 12):
            x = int(_lerp(x0, VP[0], u))
            y = int(_lerp(H + 40, VP[1], u))
            if y >= min(floor_y_left, floor_y_right) - 10:
                pts.append((x, y))
        if len(pts) >= 2:
            col = (40 + int(rng.integers(-6, 7)), 30 + int(rng.integers(-4, 5)), 24, 200)
            d.line(pts, fill=col, width=2)
    # horizontal floor boards (perspective spacing)
    for j, u in enumerate(np.linspace(0.02, 0.55, 14)):
        y_l = int(_lerp(H, floor_y_left, 1 - u))
        y_r = int(_lerp(H, floor_y_right, 1 - u))
        # left start at left wall or 0
        x_l = 0 if y_l > floor_y_left else left_wall_back
        shade = 20 + j * 3
        d.line([(0, y_l), (W, y_r)], fill=(50 + shade // 4, 36, 28, 160), width=2)

    # light pool on the floor from the window
    pool = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    pd = ImageDraw.Draw(pool)
    pd.polygon(
        [(40, 1100), (520, 1000), (1100, 1180), (200, H), (0, H)],
        fill=(255, 186, 110, 55),
    )
    pool = pool.filter(ImageFilter.GaussianBlur(28))
    im = Image.alpha_composite(im.convert("RGBA"), pool).convert("RGB")
    d = ImageDraw.Draw(im, "RGBA")

    # --- WINDOW (left wall) ---
    # window in perspective on the left wall
    # four corners of the frame
    wl = [
        (70, 260),
        (430, 310),
        (430, 900),
        (50, 980),
    ]
    # outer wall recess
    d.polygon(wl, fill=(40, 32, 28))
    # frame
    inset = 22
    def inset_quad(q, px):
        cx = sum(p[0] for p in q) / 4
        cy = sum(p[1] for p in q) / 4
        return [(int(p[0] + (cx - p[0]) * px / 200), int(p[1] + (cy - p[1]) * px / 200)) for p in q]
    inner = inset_quad(wl, 18)
    # glowing exterior
    d.polygon(inner, fill=(255, 210, 140))
    # exterior suggestion: soft building silhouette + sky
    # paint into a mask
    win = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    wd = ImageDraw.Draw(win)
    wd.polygon(inner, fill=(255, 214, 150, 255))
    # sky gradient inside
    box = (
        min(p[0] for p in inner),
        min(p[1] for p in inner),
        max(p[0] for p in inner),
        max(p[1] for p in inner),
    )
    sky = Image.new("RGB", (box[2] - box[0], box[3] - box[1]), (255, 200, 130))
    sa = np.array(sky).astype(np.float32)
    tt = np.linspace(0, 1, sa.shape[0])[:, None]
    sa[:, :, 0] = 255 - tt * 10
    sa[:, :, 1] = 200 + tt * 20
    sa[:, :, 2] = 130 + tt * 50
    # faint opposite-building
    sdraw = ImageDraw.Draw(Image.fromarray(sa.astype(np.uint8)))
    # do it on array
    sky_im = Image.fromarray(sa.astype(np.uint8))
    sd = ImageDraw.Draw(sky_im, "RGBA")
    sw, sh = sky_im.size
    sd.polygon([(int(sw*0.15), sh), (int(sw*0.15), int(sh*0.55)), (int(sw*0.55), int(sh*0.48)), (int(sw*0.55), sh)], fill=(180, 110, 80, 90))
    # sun bloom
    bloom = Image.new("RGBA", sky_im.size, (0, 0, 0, 0))
    bd = ImageDraw.Draw(bloom)
    bd.ellipse([int(sw*0.45), int(sh*0.08), int(sw*0.95), int(sh*0.55)], fill=(255, 250, 230, 160))
    bloom = bloom.filter(ImageFilter.GaussianBlur(18))
    sky_im = Image.alpha_composite(sky_im.convert("RGBA"), bloom)
    # paste into win with the polygon as mask
    mask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(mask).polygon(inner, fill=255)
    im.paste(sky_im, box, mask.crop(box))
    d = ImageDraw.Draw(im, "RGBA")
    # muntins (cross bars)
    mid_x = (inner[0][0] + inner[1][0]) // 2
    # vertical bar in perspective
    top_mid = ((inner[0][0] + inner[1][0]) // 2, (inner[0][1] + inner[1][1]) // 2)
    bot_mid = ((inner[3][0] + inner[2][0]) // 2, (inner[3][1] + inner[2][1]) // 2)
    left_mid = ((inner[0][0] + inner[3][0]) // 2, (inner[0][1] + inner[3][1]) // 2)
    right_mid = ((inner[1][0] + inner[2][0]) // 2, (inner[1][1] + inner[2][1]) // 2)
    d.line([top_mid, bot_mid], fill=(62, 48, 40, 230), width=8)
    d.line([left_mid, right_mid], fill=(62, 48, 40, 230), width=8)
    # wooden frame
    d.line(wl + [wl[0]], fill=(78, 56, 42, 255), width=10)
    d.line(inner + [inner[0]], fill=(110, 82, 58, 255), width=6)
    # sill
    sill = [(40, 960), (450, 890), (470, 930), (30, 1010)]
    d.polygon(sill, fill=(96, 72, 52))
    d.line([sill[0], sill[1]], fill=(220, 180, 130, 120), width=3)
    # a couple of small objects on the sill (bottle, chain pile)
    d.rectangle([120, 930, 148, 980], fill=(40, 70, 64))
    d.ellipse([200, 955, 260, 990], fill=(36, 32, 38))
    d.arc([200, 940, 250, 980], 200, 20, fill=(160, 160, 170, 200), width=2)

    # --- MIRROR (back wall, right) ---
    # tall frame, slight perspective (top narrower to the right)
    mf = [
        (1520, 220),
        (2420, 200),
        (2440, 1120),
        (1500, 1080),
    ]
    # dark frame
    d.polygon(mf, fill=(22, 20, 24))
    inner_m = inset_quad(mf, 16)
    # glass — dark cool, not a flat navy box: vertical gradient + faint room hint
    # (reflection itself is a cel in the cut, so glass stays slightly empty/dark)
    glass = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glass)
    gd.polygon(inner_m, fill=(18, 22, 36, 255))
    # vertical value wash + a pale left-edge of window bounce
    gbox = (
        min(p[0] for p in inner_m),
        min(p[1] for p in inner_m),
        max(p[0] for p in inner_m),
        max(p[1] for p in inner_m),
    )
    gw, gh = gbox[2] - gbox[0], gbox[3] - gbox[1]
    garr = np.zeros((gh, gw, 4), dtype=np.float32)
    ty = np.linspace(0, 1, gh)[:, None]
    tx = np.linspace(0, 1, gw)[None, :]
    garr[:, :, 0] = 16 + 10 * (1 - ty) + 18 * np.clip(1 - tx * 3, 0, 1)
    garr[:, :, 1] = 20 + 12 * (1 - ty) + 14 * np.clip(1 - tx * 3, 0, 1)
    garr[:, :, 2] = 32 + 16 * (1 - ty) + 8 * np.clip(1 - tx * 3, 0, 1)
    garr[:, :, 3] = 255
    gim = Image.fromarray(garr.astype(np.uint8), "RGBA")
    gmask = Image.new("L", (W, H), 0)
    ImageDraw.Draw(gmask).polygon(inner_m, fill=255)
    im.paste(gim, gbox, gmask.crop(gbox))
    d = ImageDraw.Draw(im, "RGBA")
    # inner bevel highlight (left and top of frame)
    d.line([inner_m[0], inner_m[1]], fill=(200, 196, 190, 90), width=3)
    d.line([inner_m[0], inner_m[3]], fill=(180, 170, 150, 70), width=3)
    # outer gold-ish pin stripe
    d.line(mf + [mf[0]], fill=(90, 78, 60, 180), width=4)

    # --- POSTERS on the back wall (between window corner and mirror) ---
    def poster(xy, size, bg, accent, kind, rot=0, tape=True):
        pw, ph = size
        p = Image.new("RGBA", (pw + 16, ph + 16), (0, 0, 0, 0))
        pd = ImageDraw.Draw(p, "RGBA")
        # paper
        pd.rectangle([8, 8, 8 + pw, 8 + ph], fill=bg + (255,))
        # slight paper grain
        if kind == "eye":
            # occult eye poster — typographic, no real faces
            pd.rectangle([8, 8, 8 + pw, 8 + int(ph * 0.18)], fill=(12, 10, 12, 255))
            cx, cy = 8 + pw // 2, 8 + int(ph * 0.48)
            pd.ellipse([cx - 48, cy - 28, cx + 48, cy + 28], outline=accent + (255,), width=3)
            pd.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=accent + (255,))
            pd.polygon([(cx - 70, cy), (cx, cy - 36), (cx + 70, cy), (cx, cy + 36)], outline=accent + (220,), width=2)
            for i in range(8):
                ang = i / 8 * math.pi
                pd.line([(cx, cy), (cx + int(80 * math.cos(ang)), cy + int(40 * math.sin(ang)))], fill=accent + (100,), width=1)
            # fake type bars
            for yi, ww in ((int(ph * 0.78), 0.7), (int(ph * 0.84), 0.5), (int(ph * 0.90), 0.6)):
                pd.rectangle([8 + 16, 8 + yi, 8 + int(pw * ww), 8 + yi + 7], fill=(20, 18, 22, 230))
        elif kind == "type":
            pd.rectangle([8, 8, 8 + pw, 8 + ph], fill=bg + (255,))
            y = 24
            rngp = np.random.default_rng(abs(hash(kind + str(xy))) % 10000)
            for _ in range(11):
                ww = int(pw * rngp.uniform(0.3, 0.85))
                hh = int(rngp.integers(6, 16))
                pd.rectangle([20, y, 20 + ww, y + hh], fill=accent + (230,))
                y += hh + int(rngp.integers(8, 16))
        elif kind == "stripe":
            pd.rectangle([8, 8, 8 + pw, 8 + ph], fill=bg + (255,))
            for i in range(0, ph, 14):
                pd.rectangle([8, 8 + i, 8 + pw, 8 + i + 7], fill=accent + (200,))
            pd.rectangle([8, 8, 8 + pw, 8 + 22], fill=(16, 14, 18, 255))
        elif kind == "band":
            pd.rectangle([8, 8, 8 + pw, 8 + ph], fill=bg + (255,))
            pd.polygon([(8, 8 + ph // 2), (8 + pw // 2, 8), (8 + pw, 8 + ph // 2), (8 + pw // 2, 8 + ph)], outline=accent + (255,), width=3)
            pd.ellipse([8 + pw // 2 - 20, 8 + ph // 2 - 20, 8 + pw // 2 + 20, 8 + ph // 2 + 20], fill=accent + (255,))
            for yi in (int(ph * 0.16), int(ph * 0.22)):
                pd.rectangle([8 + 20, 8 + yi, 8 + pw - 20, 8 + yi + 8], fill=(240, 236, 230, 230))
        # worn edge
        if tape:
            for tx in (10, pw - 18):
                pd.rectangle([tx, 4, tx + 22, 18], fill=(230, 210, 160, 200))
        if rot:
            p = p.rotate(rot, resample=Image.Resampling.BICUBIC, expand=True)
        im.paste(p, xy, p)

    poster((560, 300), (230, 300), (18, 16, 20), (210, 60, 70), "eye", rot=-2)
    poster((820, 280), (200, 280), (28, 26, 36), (230, 210, 150), "stripe", rot=1.5)
    poster((620, 640), (260, 200), (40, 22, 24), (240, 220, 210), "type", rot=0.8)
    poster((920, 620), (240, 220), (16, 16, 20), (200, 40, 70), "band", rot=-1.2)
    poster((1060, 300), (180, 240), (32, 24, 22), (180, 160, 140), "type", rot=2)

    # hook + chains between posters and mirror
    hx, hy = 1360, 310
    d.ellipse([hx - 8, hy - 8, hx + 8, hy + 8], outline=(80, 78, 74, 255), width=3)
    d.arc([hx - 12, hy - 4, hx + 4, hy + 16], 0, 180, fill=(90, 88, 84, 255), width=3)
    # hanging chain of rings
    y = hy + 16
    for i in range(9):
        d.ellipse([hx - 7 + (i % 2) * 2, y, hx + 7 + (i % 2) * 2, y + 16], outline=(130, 128, 122, 230), width=2)
        y += 14
    # a longer chain hanging slightly left
    y = hy + 20
    for i in range(14):
        d.ellipse([hx - 36 - (i % 2) * 3, y, hx - 22 - (i % 2) * 3, y + 15], outline=(110, 108, 104, 200), width=2)
        y += 12

    # shelf with candles / small clutter under the posters
    d.rectangle([560, 880, 1180, 896], fill=(40, 32, 28))
    d.line([(560, 880), (1180, 880)], fill=(160, 140, 110, 80), width=2)
    # candles
    for cx, col in ((620, (40, 38, 44)), (680, (50, 40, 36)), (900, (36, 34, 40))):
        d.rectangle([cx, 840, cx + 18, 880], fill=col)
        d.ellipse([cx, 834, cx + 18, 848], fill=col)
        d.line([(cx + 9, 824), (cx + 9, 838)], fill=(220, 200, 140, 200), width=2)
        d.ellipse([cx + 4, 816, cx + 14, 828], fill=(255, 180, 80, 140))
    # small pouch / box
    d.rounded_rectangle([1020, 850, 1120, 880], radius=4, fill=(24, 22, 26))

    # wall scuffs / wear near the corner and baseboard
    for x0, y0, x1, y1 in ((530, 400, 545, 700), (530, 900, 700, 920), (1400, 1000, 1600, 1030)):
        d.rectangle([x0, y0, x1, y1], fill=(30, 30, 36, 40))
    # baseboard
    d.line([(left_wall_back, floor_y_left), (W, floor_y_right)], fill=(28, 26, 30, 220), width=8)
    d.line([(0, int(H * 0.93)), (left_wall_back, floor_y_left)], fill=(28, 26, 30, 200), width=6)

    # wall paper texture / grain
    arr = np.array(im).astype(np.float32)
    n = _noise(H, W, seed=11, amp=4.5, blur=0)
    arr += n[:, :, None]
    arr = _vignette(arr, strength=0.28, power=2.4)
    # warm bloom near window
    ys = np.linspace(0, 1, H)[:, None]
    xs = np.linspace(0, 1, W)[None, :]
    bloom = np.exp(-((xs - 0.12) ** 2) / 0.04 - ((ys - 0.45) ** 2) / 0.12) * 28
    arr[:, :, 0] = np.clip(arr[:, :, 0] + bloom * 1.2, 0, 255)
    arr[:, :, 1] = np.clip(arr[:, :, 1] + bloom * 0.7, 0, 255)
    arr[:, :, 2] = np.clip(arr[:, :, 2] + bloom * 0.2, 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGB")


def paint_mid_shaft() -> Image.Image:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    # two soft volumetric rays from the window into the room
    d.polygon([(120, 300), (430, 340), (1400, 1100), (200, 1200)], fill=(255, 210, 140, 28))
    d.polygon([(200, 360), (400, 400), (1100, 980), (400, 1080)], fill=(255, 230, 180, 22))
    im = im.filter(ImageFilter.GaussianBlur(22))
    # dust motes
    rng = np.random.default_rng(21)
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(80):
        x = int(rng.integers(150, 1400))
        y = int(rng.integers(280, 1200))
        r = int(rng.integers(1, 3))
        a = int(rng.integers(30, 90))
        d.ellipse([x, y, x + r, y + r], fill=(255, 236, 200, a))
    return im


def paint_mid_shadow() -> Image.Image:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    # contact shadow under Quezada (mid-left of frame, where he stands)
    d.ellipse([620, 1040, 1180, 1180], fill=(10, 8, 14, 90))
    im = im.filter(ImageFilter.GaussianBlur(16))
    return im


def paint_fg_bed() -> Image.Image:
    """Foreground bed + rumpled bedding + crossbody pouch, for multiplane."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im, "RGBA")
    # bed occupies the bottom-left / bottom, coming toward camera
    # mattress block
    bed = [(0, 1080), (980, 1120), (1100, H), (0, H)]
    d.polygon(bed, fill=(28, 24, 30, 255))
    # rumpled duvet — several overlapping folds
    d.polygon([(0, 1140), (400, 1120), (700, 1180), (900, 1260), (800, H), (0, H)], fill=(22, 20, 28, 255))
    d.polygon([(200, 1200), (520, 1160), (760, 1280), (500, H), (180, H)], fill=(36, 32, 42, 255))
    d.polygon([(0, 1280), (300, 1260), (420, H), (0, H)], fill=(18, 16, 22, 255))
    # fold highlights
    d.line([(80, 1180), (360, 1160), (620, 1220)], fill=(80, 70, 78, 90), width=4)
    d.line([(240, 1240), (500, 1200), (700, 1300)], fill=(90, 82, 88, 70), width=3)
    # pillow
    d.ellipse([20, 1100, 280, 1200], fill=(40, 36, 46, 255))
    d.arc([40, 1110, 240, 1180], 200, 20, fill=(90, 84, 96, 80), width=3)
    # sheet edge
    d.polygon([(700, 1180), (980, 1140), (1080, 1280), (860, 1320)], fill=(48, 40, 44, 230))
    # crossbody pouch on the bed (boarded)
    d.rounded_rectangle([620, 1240, 860, 1360], radius=10, fill=(24, 22, 26, 255))
    d.rounded_rectangle([640, 1260, 840, 1348], radius=6, fill=(18, 16, 20, 255))
    # strap
    d.polygon([(640, 1268), (560, 1180), (580, 1170), (670, 1272)], fill=(28, 26, 30, 255))
    d.polygon([(840, 1270), (900, 1220), (916, 1230), (848, 1282)], fill=(28, 26, 30, 255))
    # buckle
    d.rectangle([700, 1290, 780, 1310], outline=(150, 148, 140, 220), width=2)
    # zipper line
    d.line([(650, 1300), (830, 1300)], fill=(120, 118, 112, 180), width=2)
    # a discarded chain / socks near the foot
    y = 1380
    for i in range(5):
        d.ellipse([980 + i * 10, 1320 + i * 4, 1000 + i * 10, 1340 + i * 4], outline=(140, 138, 132, 180), width=2)
    d.polygon([(200, 1380), (280, 1360), (300, 1400), (210, 1410)], fill=(16, 16, 20, 230))
    # soft top highlight on duvet from the window
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    gd.polygon([(0, 1140), (400, 1120), (600, 1200), (200, 1260)], fill=(255, 190, 130, 28))
    glow = glow.filter(ImageFilter.GaussianBlur(14))
    im = Image.alpha_composite(im, glow)
    return im


def write_plates(dest: Path) -> dict[str, Path]:
    dest = Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    paths = {}
    for name, fn in (
        ("bg-room-v2.png", paint_bg_room),
        ("mid-shaft-v2.png", paint_mid_shaft),
        ("mid-shadow-v2.png", paint_mid_shadow),
        ("fg-bed-v2.png", paint_fg_bed),
    ):
        im = fn()
        p = dest / name
        im.save(p, "PNG")
        paths[name] = p
        print("wrote", p, im.size, im.mode)
    return paths


if __name__ == "__main__":
    import sys
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/tmp/cut101-v2-bg")
    write_plates(dest)
