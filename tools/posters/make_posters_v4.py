#!/usr/bin/env python3
"""PACK FOUR — 24 new wall posters, 600x850, PIL only, deterministic.

Owner order 2026-12-18: "those posters in the background, you know, there's too many
repeated ones ... Make more various posters so there's no repeat posters on the wall."

Same method as Pack Three (make_posters_v3.py): PIL shapes used the emblem way
(many layers, outline toggle, transparency for depth, over-scaling, negative space,
outside-in). No AI, no photos, no licensed characters: every design is original and
only evokes a genre (kaiju, mecha, idol, goth, shoujo, skate, sci-fi, horror manga).
What is new in Pack Four is VARIETY OF LAYOUT, so a wall of them doesn't read as one
template repeated: title at the top, title down the side, big type over full bleed,
split VS layout, card/ticket layouts, and the classic bottom band. Each poster also has
its own palette family, so neighbours on a wall never share a look.

Deterministic: fixed seeds, re-run is md5-identical.
Usage: python3 make_posters_v4.py [outdir]
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_figures_v3 import (vgrad, hgrad, rgrad, rays, star, sparkle, heart, halftone, noise,
                             band2, border2, font, spline, spline_poly, soft_ellipse, ellipse_tile)
from make_posters_v3 import otxt, disc, neg_ellipse, ring2, petal, star5
from PIL import Image, ImageDraw

W, H = 600, 850
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "posters_v4")


def base(top, bot):
    im = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(im)
    vgrad(d, top, bot)
    return im, d


# ---------------- layout finishes (the point of Pack Four: not one template) ----------------
def top_title(d, word, sub, bg, fg, accent):
    d.rectangle([0, 0, W, 118], fill=bg)
    d.line([(0, 118), (W, 118)], fill=accent, width=4)
    d.text((W / 2, 58), word, fill=fg, font=font(62), anchor="mm")
    if sub:
        d.text((W / 2, 102), sub, fill=accent, font=font(22), anchor="mm")


def side_title(im, word, col, stroke, left=True):
    """Title set vertically down one edge (rotated text layer)."""
    t = Image.new("RGBA", (H, 120), (0, 0, 0, 0))
    td = ImageDraw.Draw(t)
    td.text((H / 2, 60), word, fill=col, font=font(78), anchor="mm", stroke_width=4, stroke_fill=stroke)
    t = t.rotate(90 if left else -90, expand=True)
    im.paste(t, (8 if left else W - t.width - 8, 0), t)


def big_type(d, word, y, col, stroke, sz=120):
    otxt(d, W / 2, y, sz, word, col, stroke, 6)


def ticket(d, word, sub, col, ink):
    """Ticket stub along the bottom with a perforation line."""
    d.rectangle([30, 690, W - 30, 820], fill=col, outline=ink, width=4)
    for x in range(44, W - 40, 18):
        d.ellipse([x, 676, x + 8, 684], fill=ink)
    d.text((W / 2, 738), word, fill=ink, font=font(56), anchor="mm")
    if sub:
        d.text((W / 2, 792), sub, fill=ink, font=font(22), anchor="mm")


# ---------------- 24 designs ----------------
def p400_kaiju():
    """KAIJU — giant monster silhouette over a city, red sky, searchlights. Title down the side."""
    im, d = base((200, 40, 50), (40, 8, 20))
    rgrad(d, 380, 300, 260, (255, 150, 90), (200, 40, 50))
    for a in (-30, 20):
        cone = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(cone)
        cd.polygon([(300 + a * 4, 850), (120 + a * 9, 0), (260 + a * 9, 0)], fill=(255, 240, 200, 50))
        im.paste(cone, (0, 0), cone)
    d = ImageDraw.Draw(im)
    spline_poly(d, [(250, 760), (240, 520), (280, 380), (330, 300), (380, 260), (430, 290), (440, 330),
                    (410, 350), (420, 420), (470, 470), (440, 520), (460, 760)], (20, 8, 16))
    for i in range(6):  # dorsal plates (over-scaled spikes)
        x, y = 290 + i * 10, 520 - i * 45
        d.polygon([(x, y), (x - 34, y - 20), (x - 6, y - 30)], fill=(20, 8, 16))
    disc(d, 405, 300, 8, (255, 230, 80))
    rnd = random.Random(400)
    for x in range(0, W, 46):
        h = rnd.randint(80, 220)
        d.rectangle([x, 850 - h, x + 40, 850], fill=(12, 6, 14), outline=(90, 30, 40), width=2)
        for wy in range(850 - h + 14, 840, 24):
            if rnd.random() < 0.6:
                d.rectangle([x + 8, wy, x + 16, wy + 10], fill=(255, 200, 110))
    side_title(im, "KAIJU", (255, 236, 200), (120, 10, 20), left=True)
    border2(ImageDraw.Draw(im), (255, 200, 120))
    return im, 40


def p401_mecha():
    """MECHA — geometric robot head, blue/orange, hazard stripes, katakana. Top title."""
    im, d = base((20, 40, 90), (8, 14, 40))
    for i in range(0, W + 200, 40):
        d.polygon([(i, 790), (i + 20, 790), (i - 30, 850), (i - 50, 850)], fill=(255, 170, 30))
    d.rectangle([0, 780, W, 790], fill=(255, 170, 30))
    halftone(d, (0, 130, W, 760), 26, (60, 90, 160), random.Random(401), 1, 4)
    head = [(300, 220), (420, 280), (450, 480), (380, 620), (220, 620), (150, 480), (180, 280)]
    d.polygon(head, fill=(220, 228, 240), outline=(30, 40, 70))
    d.line(head + [head[0]], fill=(30, 40, 70), width=5)
    d.polygon([(300, 140), (320, 230), (280, 230)], fill=(255, 60, 60), outline=(30, 40, 70))   # antenna fin
    d.polygon([(190, 400), (290, 380), (290, 430), (200, 440)], fill=(40, 220, 255))           # visor eyes
    d.polygon([(410, 400), (310, 380), (310, 430), (400, 440)], fill=(40, 220, 255))
    soft_ellipse(im, 300, 410, 150, 40, (120, 240, 255), 70)
    d = ImageDraw.Draw(im)
    d.rectangle([250, 500, 350, 580], fill=(255, 170, 30), outline=(30, 40, 70), width=4)
    for y in range(512, 575, 14):
        d.line([(262, y), (338, y)], fill=(30, 40, 70), width=4)
    otxt(d, 520, 640, 40, "メカ", (255, 255, 255), (30, 40, 70), 3, cjk=True)
    top_title(d, "MECHA", "unit 07", (255, 170, 30), (20, 30, 60), (255, 255, 255))
    border2(d, (255, 170, 30))
    return im, 38


def p402_ramen():
    """RAMEN — bowl with steam splines, chopsticks, noodle swirls, JP title over full bleed."""
    im, d = base((255, 214, 120), (250, 150, 80))
    rays(d, 300, 520, 20, (255, 200, 110), (255, 226, 150))
    d.pieslice([90, 360, 510, 720], 0, 180, fill=(200, 30, 40), outline=(60, 20, 20), width=5)
    d.ellipse([90, 470, 510, 560], fill=(250, 220, 160), outline=(60, 20, 20), width=5)
    for k in range(7):
        spline(d, [(140 + k * 40, 520), (160 + k * 40, 500), (150 + k * 40, 530), (170 + k * 40, 512)], (255, 236, 170), 5)
    disc(d, 220, 505, 26, (255, 255, 255), (60, 20, 20), 3); disc(d, 220, 505, 12, (255, 190, 40))   # egg
    ellipse_tile(im, 360, 500, 40, 16, -10, (230, 120, 150))                                            # naruto-style fishcake
    d = ImageDraw.Draw(im)
    for c in range(3):
        spline(d, [(220 + c * 80, 440), (200 + c * 80, 380), (240 + c * 80, 320), (210 + c * 80, 260)], (255, 255, 255), 6)
    d.line([(380, 250), (560, 600)], fill=(120, 70, 40), width=12)
    d.line([(420, 240), (580, 580)], fill=(120, 70, 40), width=12)
    for i in range(0, W, 50):
        d.rectangle([i, 720, i + 25, 745], fill=(200, 30, 40))
    otxt(d, W / 2, 140, 96, "らーめん", (255, 255, 255), (200, 30, 40), 6, cjk=True)
    otxt(d, W / 2, 790, 54, "RAMEN", (200, 30, 40), (255, 255, 255), 4)
    border2(d, (200, 30, 40))
    return im, 46


def p403_ghosts():
    """GHOSTS — three cute ghosts, lilac haze, polka dots. Ticket layout."""
    im, d = base((90, 60, 140), (40, 20, 80))
    noise(d, (0, 0, W, 660), (150, 120, 210), random.Random(403), 90, 2, 5)
    for i, (x, y, s) in enumerate([(160, 360, 80), (320, 280, 100), (460, 400, 70)]):
        soft_ellipse(im, x, y + s, s * 1.2, s * 0.4, (200, 180, 255), 60)
        d = ImageDraw.Draw(im)
        d.ellipse([x - s, y - s, x + s, y + s], fill=(250, 248, 255))
        d.rectangle([x - s, y, x + s, y + s * 1.2], fill=(250, 248, 255))
        for j in range(4):
            cx = x - s + s / 4 + j * s / 2
            d.ellipse([cx - s / 4, y + s * 1.05, cx + s / 4, y + s * 1.45], fill=(250, 248, 255) if j % 2 else (40, 20, 80) if False else (250, 248, 255))
        disc(d, x - s * 0.35, y - s * 0.1, s * 0.12, (30, 20, 50)); disc(d, x + s * 0.35, y - s * 0.1, s * 0.12, (30, 20, 50))
        soft_ellipse(im, x - s * 0.55, y + s * 0.2, s * 0.16, s * 0.09, (255, 140, 190), 160)
        soft_ellipse(im, x + s * 0.55, y + s * 0.2, s * 0.16, s * 0.09, (255, 140, 190), 160)
        d = ImageDraw.Draw(im)
        d.arc([x - s * 0.15, y + s * 0.05, x + s * 0.15, y + s * 0.3], 0, 180, fill=(30, 20, 50), width=4)
    ticket(d, "BOO!", "admit three", (230, 220, 255), (60, 30, 110))
    border2(d, (230, 220, 255))
    return im, 44


def p404_neon_alley():
    """NEON ALLEY — stacked vertical shop signs with katakana, wet street reflections."""
    im, d = base((10, 10, 30), (30, 10, 50))
    cols = [(255, 60, 160), (60, 230, 255), (255, 220, 60), (140, 255, 120), (200, 120, 255)]
    words = ["カラオケ", "ゲーム", "ラーメン", "バー", "ホテル"]
    for i in range(5):
        x = 40 + i * 110; y0 = 60 + (i % 2) * 70; h = 420 - (i % 3) * 60
        glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(glow)
        gd.rectangle([x - 14, y0 - 14, x + 84, y0 + h + 14], fill=cols[i] + (55,))
        im.paste(glow, (0, 0), glow); d = ImageDraw.Draw(im)
        d.rectangle([x, y0, x + 70, y0 + h], fill=(16, 12, 30), outline=cols[i], width=5)
        for k, ch in enumerate(words[i]):
            d.text((x + 35, y0 + 40 + k * 66), ch, fill=cols[i], font=font(50, cjk=True), anchor="mm")
        refl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); rd = ImageDraw.Draw(refl)
        for yy in range(600, 840, 12):
            rd.line([(x + 10, yy), (x + 60, yy)], fill=cols[i] + (90 - (yy - 600) // 4,), width=4)
        im.paste(refl, (0, 0), refl); d = ImageDraw.Draw(im)
    d.line([(0, 590), (W, 590)], fill=(80, 80, 120), width=3)
    band2(d, "NEON", "after midnight", bg=(16, 12, 30), accent=(255, 60, 160))
    border2(d, (60, 230, 255))
    return im, 48


def p405_cat_eyes():
    """EYES IN THE DARK — two huge cat eyes, negative-space pupils, over-scaled. Big type."""
    im, d = base((8, 6, 14), (20, 10, 30))
    for cx in (170, 430):
        soft_ellipse(im, cx, 380, 170, 120, (200, 255, 80), 50)
        d = ImageDraw.Draw(im)
        d.ellipse([cx - 140, 280, cx + 140, 480], fill=(210, 250, 60), outline=(255, 255, 200), width=4)
        d.ellipse([cx - 20, 290, cx + 20, 470], fill=(8, 6, 14))
        disc(d, cx + 48, 330, 18, (255, 255, 255))
    for i in range(12):
        x = 40 + i * 48
        d.line([(x, 560), (x + 20, 620)], fill=(60, 50, 70), width=3)
    big_type(d, "WATCHING", 700, (210, 250, 60), (8, 6, 14), 84)
    border2(d, (210, 250, 60))
    return im, 30


def p406_versus():
    """VERSUS — fighting-game split screen, diagonal cut, two abstract fighters, VS burst."""
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    d.polygon([(0, 0), (W, 0), (W, 260), (0, 600)], fill=(40, 90, 255))
    d.polygon([(0, 600), (W, 260), (W, H), (0, H)], fill=(255, 50, 70))
    rays(d, 300, 430, 28, (255, 255, 255), (255, 240, 120), r=90)
    halftone(d, (0, 0, W, 420), 24, (90, 140, 255), random.Random(406), 1, 5)
    halftone(d, (0, 440, W, H), 24, (255, 110, 120), random.Random(4061), 5, 1)
    spline_poly(d, [(80, 380), (120, 160), (200, 120), (240, 200), (210, 380)], (15, 20, 60))      # fighter A
    disc(d, 175, 120, 40, (15, 20, 60))
    spline_poly(d, [(390, 780), (360, 560), (420, 480), (520, 520), (520, 780)], (60, 10, 20))     # fighter B
    disc(d, 470, 470, 44, (60, 10, 20))
    star5(d, 300, 430, 110, (255, 255, 255))
    otxt(d, 300, 430, 110, "VS", (255, 50, 70), (255, 255, 255), 6)
    otxt(d, 470, 70, 40, "ROUND 1", (255, 255, 255), (15, 20, 60), 4)
    otxt(d, 150, 800, 44, "FIGHT", (255, 255, 255), (60, 10, 20), 4)
    border2(d, (255, 255, 255))
    return im, 42


def p407_magic_wand():
    """MAGICAL — shoujo heart wand, ribbon, sparkle storm, pastel rays."""
    im, d = base((255, 220, 245), (220, 200, 255))
    rays(d, 300, 330, 24, (255, 236, 250), (240, 220, 255))
    rnd = random.Random(407)
    for _ in range(26):
        sparkle(d, rnd.uniform(30, 570), rnd.uniform(30, 680), rnd.uniform(6, 18), rnd.choice([(255, 255, 255), (255, 200, 90), (255, 140, 200)]))
    d.line([(300, 380), (300, 680)], fill=(255, 140, 200), width=16)
    d.line([(300, 380), (300, 680)], fill=(255, 255, 255), width=4)
    heart(d, 300, 300, 100, (255, 90, 160))
    heart(d, 300, 300, 64, (255, 200, 230))
    disc(d, 300, 300, 26, (255, 240, 120), (255, 255, 255), 3)
    for s in (-1, 1):
        spline(d, [(300, 420), (300 + s * 70, 440), (300 + s * 110, 500), (300 + s * 80, 560)], (160, 120, 255), 10)
    band2(d, "MAGICAL", "make a wish", bg=(255, 120, 190), accent=(255, 255, 255))
    border2(d, (160, 120, 255))
    return im, 40


def p408_black_rose():
    """BLACK ROSE — goth rose from layered petals, thorned stem, gothic red ground. Side title."""
    im, d = base((60, 0, 14), (14, 0, 6))
    halftone(d, (0, 0, W, H), 30, (90, 10, 30), random.Random(408), 1, 3)
    spline(d, [(300, 420), (290, 560), (320, 680), (300, 820)], (20, 30, 20), 12)
    for (x, y, a) in [(300, 520, 30), (310, 640, -30)]:
        ellipse_tile(im, x + (40 if a > 0 else -40), y, 50, 18, a, (30, 50, 30))
    d = ImageDraw.Draw(im)
    for y in (480, 600, 720):
        d.polygon([(300, y), (322, y - 10), (300, y - 4)], fill=(20, 30, 20))
    soft_ellipse(im, 300, 330, 190, 170, (255, 40, 80), 60)          # red halo behind the black bloom
    for r, col in [(150, (10, 6, 10)), (118, (70, 20, 40)), (86, (10, 6, 10)), (56, (90, 26, 50)), (28, (10, 6, 10))]:
        for k in range(6):
            a = k * 60 + r
            ellipse_tile(im, 300 + math.cos(math.radians(a)) * r * 0.3, 330 + math.sin(math.radians(a)) * r * 0.3,
                         r * 0.6, r * 0.4, a, col)
    d = ImageDraw.Draw(im)
    for k in range(5):   # petal-edge highlights (outline toggle)
        a = k * 72
        d.arc([300 - 130, 330 - 120, 300 + 130, 330 + 120], a, a + 40, fill=(220, 30, 60), width=4)
    side_title(im, "NOIR", (220, 30, 60), (14, 0, 6), left=False)
    border2(ImageDraw.Draw(im), (220, 30, 60))
    return im, 52


def p409_butterfly():
    """BUTTERFLY — symmetric wings, eye-spots, mirrored halftone, teal-to-violet."""
    im, d = base((40, 200, 190), (120, 60, 200))
    for s in (-1, 1):
        spline_poly(d, [(300, 330), (300 + s * 120, 160), (300 + s * 260, 180), (300 + s * 240, 360), (300 + s * 20, 400)], (255, 120, 60))
        spline_poly(d, [(300, 420), (300 + s * 220, 420), (300 + s * 200, 600), (300 + s * 60, 580)], (255, 180, 60))
        disc(d, 300 + s * 170, 260, 44, (20, 20, 40), (255, 255, 255), 4)
        disc(d, 300 + s * 170, 260, 18, (60, 220, 255))
        disc(d, 300 + s * 140, 500, 28, (20, 20, 40), (255, 255, 255), 3)
        spline(d, [(300 + s * 20, 400), (300 + s * 180, 300)], (20, 20, 40), 4)
    ellipse_tile(im, 300, 420, 14, 120, 0, (20, 20, 40))
    d = ImageDraw.Draw(im)
    for s in (-1, 1):
        spline(d, [(300, 310), (300 + s * 30, 250), (300 + s * 60, 220)], (20, 20, 40), 4)
    top_title(d, "FLUTTER", "metamorphosis", (20, 20, 40), (255, 255, 255), (255, 180, 60))
    border2(d, (255, 255, 255))
    return im, 36


def p410_lightstick():
    """ENCORE — idol concert lightstick, crowd of glow dots, stage beams."""
    im, d = base((14, 8, 40), (40, 10, 70))
    for a in (-1, 0, 1):
        beam = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(beam)
        bd.polygon([(300 + a * 140, 0), (300 + a * 140 - 60, 0), (300 + a * 300, 700), (300 + a * 300 + 120, 700)], fill=(180, 120, 255, 45))
        im.paste(beam, (0, 0), beam)
    d = ImageDraw.Draw(im)
    rnd = random.Random(410)
    for _ in range(220):
        x, y = rnd.uniform(0, W), rnd.uniform(560, 830)
        c = rnd.choice([(255, 120, 220), (120, 220, 255), (255, 240, 140)])
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=c)
    soft_ellipse(im, 300, 260, 150, 150, (255, 160, 240), 80)
    d = ImageDraw.Draw(im)
    d.rectangle([284, 360, 316, 560], fill=(240, 240, 250), outline=(80, 60, 120), width=3)
    disc(d, 300, 260, 100, (255, 190, 250), (255, 255, 255), 6)
    star5(d, 300, 260, 54, (255, 255, 255))
    otxt(d, 300, 120, 80, "ENCORE", (255, 255, 255), (200, 60, 180), 5)
    border2(d, (255, 190, 250))
    return im, 44


def p411_game_over():
    """GAME OVER — pixel-art heart and 8-bit type on a CRT grid. Ticket layout."""
    im, d = base((10, 10, 10), (20, 20, 30))
    for y in range(0, H, 6):
        d.line([(0, y), (W, y)], fill=(24, 24, 36))
    heart_px = ["0110110", "1111111", "1111111", "0111110", "0011100", "0001000"]
    px = 50
    for r, row in enumerate(heart_px):
        for c, v in enumerate(row):
            if v == "1":
                x, y = 125 + c * px, 140 + r * px
                d.rectangle([x, y, x + px - 4, y + px - 4], fill=(255, 40, 70))
                d.rectangle([x, y, x + 12, y + 12], fill=(255, 150, 160))
    for i, c in enumerate([(255, 40, 70), (255, 40, 70), (80, 80, 80)]):
        x = 210 + i * 70
        d.rectangle([x, 500, x + 50, 540], fill=c)
    otxt(d, 300, 610, 52, "CONTINUE?", (255, 255, 255), (10, 10, 10), 2)
    ticket(d, "GAME OVER", "insert coin", (255, 230, 60), (10, 10, 10))
    border2(d, (255, 230, 60))
    return im, 58


def p412_sk8_checker():
    """SK8 — checkerboard, flame deck, grinning wheels. Big type full bleed."""
    im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
    for y in range(0, H, 50):
        for x in range(0, W, 50):
            if (x // 50 + y // 50) % 2:
                d.rectangle([x, y, x + 50, y + 50], fill=(20, 20, 20))
    deck = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dd = ImageDraw.Draw(deck)
    dd.rounded_rectangle([200, 120, 400, 700], radius=100, fill=(255, 80, 40, 255), outline=(20, 20, 20, 255), width=6)
    for k in range(5):
        dd.polygon([(220 + k * 36, 700 - 160), (238 + k * 36, 380 + (k % 2) * 60), (256 + k * 36, 700 - 160)], fill=(255, 220, 40, 255))
    deck = deck.rotate(-18, center=(300, 410), resample=Image.BICUBIC)
    im.paste(deck, (0, 0), deck); d = ImageDraw.Draw(im)
    for (x, y) in [(160, 200), (330, 150), (270, 650), (450, 600)]:
        disc(d, x, y, 34, (255, 255, 255), (20, 20, 20), 5)
        d.arc([x - 16, y - 6, x + 16, y + 16], 10, 170, fill=(20, 20, 20), width=4)
    otxt(d, 300, 770, 120, "SK8", (255, 220, 40), (20, 20, 20), 8)
    border2(d, (255, 80, 40))
    return im, 40


def p413_orbit():
    """ORBIT — ringed planet, moons, starfield, retro sci-fi. Top title."""
    im, d = base((10, 16, 50), (60, 20, 90))
    noise(d, (0, 120, W, H), (255, 255, 255), random.Random(413), 140, 1, 2)
    d.ellipse([60, 400, 540, 540], outline=(255, 210, 140), width=10)        # back of ring
    rgrad(d, 300, 470, 150, (255, 170, 120), (190, 70, 140))
    neg_ellipse(d, 360, 420, 40, 40, (230, 120, 130))                        # crater shading
    d.arc([60, 400, 540, 540], 0, 180, fill=(255, 230, 170), width=12)       # front of ring over the planet
    disc(d, 470, 230, 30, (200, 220, 255), (255, 255, 255), 3)
    disc(d, 130, 680, 20, (160, 255, 220))
    d.line([(60, 760), (200, 620)], fill=(255, 255, 255), width=2)
    sparkle(d, 200, 620, 12, (255, 255, 255))
    top_title(d, "ORBIT", "sector 9", (255, 170, 120), (20, 16, 50), (255, 255, 255))
    border2(d, (255, 230, 170))
    return im, 30


def p414_tide():
    """TIDE — original stylised breaking wave with claw foam, sun disc, indigo/cream."""
    im, d = base((250, 238, 210), (240, 220, 190))
    disc(d, 440, 220, 80, (220, 70, 60))
    spline_poly(d, [(0, 850), (0, 520), (120, 420), (260, 360), (380, 380), (420, 450), (360, 470), (330, 430),
                    (280, 450), (300, 560), (420, 640), (600, 620), (600, 850)], (30, 50, 120))
    spline_poly(d, [(0, 850), (0, 620), (160, 560), (300, 640), (460, 700), (600, 690), (600, 850)], (60, 90, 170))
    for k in range(8):   # claw foam
        x = 250 + k * 22; y = 360 + (k % 3) * 8
        d.ellipse([x, y - 10, x + 26, y + 16], fill=(250, 245, 235), outline=(30, 50, 120), width=2)
    for k in range(10):
        spline(d, [(40 + k * 50, 760), (60 + k * 50, 730), (80 + k * 50, 760)], (250, 245, 235), 4)
    side_title(im, "TIDE", (30, 50, 120), (250, 238, 210), left=True)
    border2(ImageDraw.Draw(im), (30, 50, 120))
    return im, 34


def p415_cherry():
    """CHERRY — two glossy cherries, gingham ground, highlight toggles."""
    im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
    for x in range(0, W, 60):
        gd.rectangle([x, 0, x + 30, H], fill=(255, 90, 120, 70))
    for y in range(0, H, 60):
        gd.rectangle([0, y, W, y + 30], fill=(255, 90, 120, 70))
    im.paste(gl, (0, 0), gl); d = ImageDraw.Draw(im)
    spline(d, [(230, 480), (280, 300), (330, 200)], (60, 120, 40), 10)
    spline(d, [(400, 500), (360, 320), (330, 200)], (60, 120, 40), 10)
    ellipse_tile(im, 380, 210, 60, 24, -20, (90, 170, 60))
    d = ImageDraw.Draw(im)
    for (x, y) in [(220, 540), (410, 560)]:
        disc(d, x, y, 100, (210, 20, 50), (90, 0, 20), 5)
        soft_ellipse(im, x + 30, y + 40, 50, 40, (120, 0, 30), 90)
        d = ImageDraw.Draw(im)
        ellipse_tile(im, x - 40, y - 40, 24, 12, 40, (255, 200, 210))
        d = ImageDraw.Draw(im)
    band2(d, "CHERRY", "pop", bg=(210, 20, 50), accent=(255, 255, 255))
    border2(d, (210, 20, 50))
    return im, 32


def p416_dragon():
    """RYU — serpentine dragon coil from a spline, scales, pearl, gold on jade."""
    im, d = base((20, 90, 70), (8, 40, 30))
    halftone(d, (0, 0, W, 700), 34, (40, 120, 95), random.Random(416), 1, 4)
    path = [(80, 760), (160, 600), (420, 620), (480, 460), (220, 420), (140, 260), (360, 180), (470, 100)]
    spline(d, path, (180, 140, 30), 60)
    spline(d, path, (240, 200, 70), 44)
    spline(d, path, (255, 230, 120), 10)
    rnd = random.Random(4160)
    for i in range(len(path) - 1):
        for t in range(5):
            k = t / 5
            x = path[i][0] * (1 - k) + path[i + 1][0] * k; y = path[i][1] * (1 - k) + path[i + 1][1] * k
            d.arc([x - 14, y - 14, x + 14, y + 14], 200, 340, fill=(160, 110, 20), width=3)
    d.polygon([(470, 100), (560, 60), (530, 120), (580, 140), (500, 150)], fill=(240, 200, 70), outline=(120, 80, 10))
    disc(d, 520, 98, 7, (220, 30, 30))
    disc(d, 110, 160, 40, (240, 250, 255), (255, 255, 255), 4)
    soft_ellipse(im, 110, 160, 70, 70, (200, 255, 240), 70)
    d = ImageDraw.Draw(im)
    otxt(d, 500, 640, 110, "竜", (255, 230, 120), (8, 40, 30), 6, cjk=True)
    band2(d, "RYU", "the coil", bg=(8, 40, 30), accent=(240, 200, 70))
    border2(d, (240, 200, 70))
    return im, 60


def p417_blade():
    """BLADE — katana on a diagonal under a blood moon, cut paper strips."""
    im, d = base((240, 230, 215), (220, 205, 190))
    disc(d, 380, 300, 170, (190, 20, 30))
    for i in range(7):
        y = 120 + i * 90
        d.polygon([(0, y), (W, y - 60), (W, y - 52), (0, y + 8)], fill=(30, 20, 20) if i % 3 == 0 else (220, 205, 190))
    blade = Image.new("RGBA", (W, H), (0, 0, 0, 0)); bd = ImageDraw.Draw(blade)
    bd.polygon([(60, 760), (80, 740), (560, 120), (570, 100), (548, 130), (76, 772)], fill=(235, 240, 245, 255), outline=(30, 20, 20, 255))
    bd.line([(80, 750), (556, 118)], fill=(150, 160, 175, 255), width=3)
    bd.rectangle([40, 740, 120, 760], fill=(200, 160, 40, 255))
    im.paste(blade, (0, 0), blade); d = ImageDraw.Draw(im)
    d.line([(30, 800), (90, 740)], fill=(30, 20, 20), width=20)
    for k in range(4):
        d.line([(40 + k * 12, 800 - k * 12), (60 + k * 12, 806 - k * 12)], fill=(240, 230, 215), width=3)
    otxt(d, 140, 150, 96, "斬", (30, 20, 20), (240, 230, 215), 4, cjk=True)
    top_title(d, "BLADE", "one cut", (30, 20, 20), (240, 230, 215), (190, 20, 30))
    border2(d, (30, 20, 20))
    return im, 32


def p418_sugar():
    """SUGAR — wrapped candies, lollipop swirl, sprinkles, mint and pink."""
    im, d = base((190, 255, 230), (255, 200, 225))
    rnd = random.Random(418)
    for _ in range(80):
        x, y = rnd.uniform(0, W), rnd.uniform(0, 700); a = rnd.uniform(0, math.pi)
        d.line([(x, y), (x + 14 * math.cos(a), y + 14 * math.sin(a))], fill=rnd.choice([(255, 90, 150), (90, 180, 255), (255, 220, 60)]), width=5)
    disc(d, 300, 300, 140, (255, 255, 255), (255, 90, 150), 5)
    for k in range(4):
        d.arc([300 - 130 + k * 30, 300 - 130 + k * 30, 300 + 130 - k * 30, 300 + 130 - k * 30], k * 90, k * 90 + 270, fill=(255, 90, 150), width=14)
    d.rectangle([292, 440, 308, 700], fill=(255, 255, 255), outline=(200, 180, 190), width=2)
    for (x, y, c) in [(110, 560, (90, 180, 255)), (490, 520, (255, 220, 60))]:
        d.polygon([(x - 90, y - 30), (x - 50, y), (x - 90, y + 30)], fill=c)
        d.polygon([(x + 90, y - 30), (x + 50, y), (x + 90, y + 30)], fill=c)
        disc(d, x, y, 50, c, (255, 255, 255), 4)
    band2(d, "SUGAR", "rush", bg=(255, 90, 150), accent=(255, 255, 255))
    border2(d, (90, 180, 255))
    return im, 120


def p419_tarot():
    """THE STAR — tarot card layout: eye in a triangle, sun and moon, numeral."""
    im, d = base((30, 20, 60), (60, 30, 90))
    d.rectangle([40, 40, W - 40, H - 40], outline=(230, 190, 90), width=6)
    d.rectangle([60, 60, W - 60, H - 60], outline=(230, 190, 90), width=2)
    otxt(d, 300, 110, 50, "XVII", (230, 190, 90), (30, 20, 60), 2)
    rays(d, 300, 380, 32, (70, 40, 110), (50, 30, 90), r=230)
    d.polygon([(300, 220), (450, 500), (150, 500)], fill=(40, 25, 70), outline=(230, 190, 90))
    d.line([(300, 220), (450, 500), (150, 500), (300, 220)], fill=(230, 190, 90), width=5)
    d.ellipse([230, 370, 370, 430], fill=(240, 230, 210), outline=(230, 190, 90), width=4)
    disc(d, 300, 400, 22, (70, 160, 220)); disc(d, 300, 400, 9, (20, 10, 30))
    disc(d, 140, 640, 46, (230, 190, 90))
    for k in range(10):
        a = k * 36
        d.line([(140 + 56 * math.cos(math.radians(a)), 640 + 56 * math.sin(math.radians(a))),
                (140 + 74 * math.cos(math.radians(a)), 640 + 74 * math.sin(math.radians(a)))], fill=(230, 190, 90), width=4)
    disc(d, 460, 640, 46, (240, 230, 210)); neg_ellipse(d, 480, 625, 40, 40, (55, 28, 85))
    for (x, y) in [(300, 590), (240, 690), (360, 690)]:
        star5(d, x, y, 18, (230, 190, 90))
    otxt(d, 300, 770, 46, "THE STAR", (230, 190, 90), (30, 20, 60), 2)
    return im, 44


def p420_boba():
    """BOBA — bubble tea cup with pearls, straw, kawaii face, brown sugar stripes."""
    im, d = base((255, 236, 210), (255, 210, 170))
    for k in range(0, W, 70):
        d.polygon([(k, 0), (k + 35, 0), (k - 165, H), (k - 200, H)], fill=(255, 226, 190))
    d.polygon([(170, 260), (430, 260), (400, 700), (200, 700)], fill=(210, 160, 120), outline=(90, 50, 30))
    d.line([(170, 260), (430, 260), (400, 700), (200, 700), (170, 260)], fill=(90, 50, 30), width=6)
    for k in range(5):
        spline(d, [(190 + k * 6, 300 + k * 60), (300, 330 + k * 60), (410 - k * 6, 300 + k * 60)], (170, 110, 70), 8)
    rnd = random.Random(420)
    for _ in range(26):
        disc(d, rnd.uniform(220, 380), rnd.uniform(600, 685), 14, (50, 30, 20))
    d.ellipse([160, 230, 440, 290], fill=(255, 255, 255), outline=(90, 50, 30), width=5)
    d.polygon([(330, 60), (356, 60), (320, 262), (296, 262)], fill=(255, 120, 160), outline=(90, 50, 30))
    disc(d, 260, 470, 10, (50, 30, 20)); disc(d, 340, 470, 10, (50, 30, 20))
    d.arc([280, 470, 320, 500], 0, 180, fill=(50, 30, 20), width=4)
    soft_ellipse(im, 240, 495, 18, 10, (255, 130, 150), 160); soft_ellipse(im, 360, 495, 18, 10, (255, 130, 150), 160)
    band2(ImageDraw.Draw(im), "BOBA", "extra pearls", bg=(90, 50, 30), accent=(255, 200, 160))
    border2(ImageDraw.Draw(im), (90, 50, 30))
    return im, 54


def p421_rainy():
    """RAINY — kawaii raincloud with rainbow and drops, sky-blue. Ticket layout."""
    im, d = base((150, 210, 255), (210, 235, 255))
    for i, c in enumerate([(255, 90, 90), (255, 170, 60), (255, 230, 80), (100, 210, 120), (90, 150, 255), (170, 110, 230)]):
        d.arc([60 + i * 22, 260 + i * 22, 540 - i * 22, 740 - i * 22], 180, 360, fill=c, width=22)
    for (x, y, r) in [(200, 280, 70), (290, 240, 90), (390, 280, 70), (300, 310, 80)]:
        disc(d, x, y, r, (255, 255, 255))
    d.ellipse([130, 260, 470, 360], fill=(255, 255, 255))
    disc(d, 260, 290, 9, (40, 40, 70)); disc(d, 340, 290, 9, (40, 40, 70))
    d.arc([285, 295, 315, 320], 0, 180, fill=(40, 40, 70), width=4)
    for k in range(9):
        x = 170 + k * 32; y = 400 + (k % 3) * 40
        d.polygon([(x, y), (x - 8, y + 18), (x + 8, y + 18)], fill=(90, 150, 255))
        disc(d, x, y + 20, 8, (90, 150, 255))
    ticket(d, "RAINY DAY", "stay in", (255, 255, 255), (60, 110, 200))
    border2(d, (60, 110, 200))
    return im, 46


def p422_letter():
    """LOVE LETTER — envelope with wax heart seal, flying hearts, red/cream."""
    im, d = base((255, 120, 140), (230, 60, 90))
    rnd = random.Random(422)
    for _ in range(18):
        heart(d, rnd.uniform(40, 560), rnd.uniform(40, 300), rnd.uniform(10, 24), rnd.choice([(255, 220, 230), (255, 180, 200)]))
    d.rectangle([90, 340, 510, 640], fill=(255, 246, 230), outline=(120, 20, 40), width=5)
    d.polygon([(90, 640), (300, 490), (510, 640)], fill=(250, 232, 210), outline=(120, 20, 40))
    d.polygon([(90, 340), (300, 520), (510, 340)], fill=(255, 238, 220), outline=(120, 20, 40))
    d.line([(90, 340), (300, 520), (510, 340)], fill=(120, 20, 40), width=5)
    disc(d, 300, 520, 46, (180, 20, 40), (120, 10, 30), 4)
    heart(d, 300, 520, 22, (255, 140, 160))
    otxt(d, 300, 720, 62, "LOVE LETTER", (255, 246, 230), (120, 20, 40), 4)
    border2(d, (255, 246, 230))
    return im, 40


def p423_hellfire():
    """HELLFIRE — layered flames rising from the bottom, cracked type, ember sparks."""
    im, d = base((20, 4, 4), (80, 10, 6))
    rnd = random.Random(423)
    for layer, (col, hmax) in enumerate([((150, 20, 10), 640), ((230, 80, 20), 520), ((255, 170, 40), 400), ((255, 240, 150), 260)]):
        pts = [(0, 850)]
        for x in range(0, W + 1, 50):
            pts.append((x, 850 - rnd.uniform(hmax * 0.5, hmax)))
            pts.append((x + 25, 850 - rnd.uniform(hmax * 0.2, hmax * 0.45)))
        pts.append((W, 850))
        d.polygon(pts, fill=col)
    for _ in range(40):
        x, y = rnd.uniform(0, W), rnd.uniform(60, 400)
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(255, 200, 80))
    big_type(d, "HELLFIRE", 150, (255, 210, 80), (60, 0, 0), 96)
    for k in range(5):
        x = 90 + k * 100
        d.line([(x, 110), (x + 14, 150), (x - 6, 190)], fill=(60, 0, 0), width=3)
    border2(d, (255, 170, 40))
    return im, 52


POSTERS = [
    ("poster_v4_00", "KAIJU", 400, p400_kaiju, "side title"),
    ("poster_v4_01", "MECHA", 401, p401_mecha, "top title"),
    ("poster_v4_02", "RAMEN", 402, p402_ramen, "big type, full bleed"),
    ("poster_v4_03", "GHOSTS — BOO!", 403, p403_ghosts, "ticket"),
    ("poster_v4_04", "NEON ALLEY", 404, p404_neon_alley, "bottom band"),
    ("poster_v4_05", "EYES — WATCHING", 405, p405_cat_eyes, "big type"),
    ("poster_v4_06", "VERSUS", 406, p406_versus, "split screen"),
    ("poster_v4_07", "MAGICAL", 407, p407_magic_wand, "bottom band"),
    ("poster_v4_08", "BLACK ROSE — NOIR", 408, p408_black_rose, "side title"),
    ("poster_v4_09", "BUTTERFLY — FLUTTER", 409, p409_butterfly, "top title"),
    ("poster_v4_10", "ENCORE", 410, p410_lightstick, "big type, top"),
    ("poster_v4_11", "GAME OVER", 411, p411_game_over, "ticket"),
    ("poster_v4_12", "SK8", 412, p412_sk8_checker, "big type, full bleed"),
    ("poster_v4_13", "ORBIT", 413, p413_orbit, "top title"),
    ("poster_v4_14", "TIDE", 414, p414_tide, "side title"),
    ("poster_v4_15", "CHERRY", 415, p415_cherry, "bottom band"),
    ("poster_v4_16", "RYU", 416, p416_dragon, "bottom band + kanji"),
    ("poster_v4_17", "BLADE", 417, p417_blade, "top title + kanji"),
    ("poster_v4_18", "SUGAR", 418, p418_sugar, "bottom band"),
    ("poster_v4_19", "THE STAR", 419, p419_tarot, "tarot card"),
    ("poster_v4_20", "BOBA", 420, p420_boba, "bottom band"),
    ("poster_v4_21", "RAINY DAY", 421, p421_rainy, "ticket"),
    ("poster_v4_22", "LOVE LETTER", 422, p422_letter, "big type"),
    ("poster_v4_23", "HELLFIRE", 423, p423_hellfire, "big type, top"),
]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    total = 0
    for name, design, seed, fn, layout in POSTERS:
        im, layers = fn()
        p = os.path.join(OUT, name + ".png")
        im.save(p)
        total += layers
        print(f"{name} | {design} | layout={layout} | layers~{layers} | {os.path.getsize(p)} bytes")
    sheet = Image.new("RGB", (1440, 1360), (255, 255, 255))
    for i, (name, *_rest) in enumerate(POSTERS):
        im = Image.open(os.path.join(OUT, name + ".png"))
        im.thumbnail((230, 326))
        sheet.paste(im, ((i % 6) * 240 + 5, (i // 6) * 340 + 5))
    sheet.save(os.path.join(OUT, "contact-sheet-v4.jpg"), quality=88)
    print("contact-sheet-v4.jpg written")
