#!/usr/bin/env python3
"""V4 PYTHON SCRIPT PACK — 30 posters, 600x850, PIL only, deterministic.
Phase 2 of the Poster Figure Upgrade lane (owner order 2026-11-14 ~14:05 CT).
The 12 figure posters are the V3 pack's 12 designs with V4 figures
(same backgrounds, same seeds — the comparison is direct). The 18 motif
posters are the V3 motifs with V4 detail added (cel shading + rim light
+ outline weight on the main shape). Quezada's guardian poster carries
his signature point, foreshortened toward the viewer.
V4 figures come from make_figures_v4.py (which imports the V3 mannequin
as its base — one source of truth). V3 motif bodies come from
make_posters_v3.py (imported, never copied). No AI, no photos.
Deterministic: fixed seeds, re-run is md5-identical.
WALL RULE (owner 2026-11-14 ~14:09 CT): every poster in this pack is
a Python-script poster, so every poster is WALL (Python posters of
anybody are fine on Tammy's wall; real-art posters are herself only).
Usage: python3 make_posters_v4.py [outdir]
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_figures_v3 import (figure, front_hair_and_face, _sway_at,
    vgrad, hgrad, rgrad, rays, star, sparkle, heart, moon, halftone, noise,
    band2, border2, font, catmull, spline, spline_poly, soft_ellipse,
    ellipse_tile, _shade)
from make_figures_v4 import (TAMMY, VALERIE, JANAE, QUEZADA, _fig,
    v4_detail_pass, v4_point_hand, LAYERS)
from make_posters_v3 import (p312_bunny_mark, p313_star_buddy,
    p314_buckle_face, p315_boombox, p316_cassette, p317_headphones,
    p318_vinyl, p319_sakura, p320_moon, p321_dusk, p322_sunrise,
    p323_diary, p324_choker, p325_platforms, p326_mirror,
    p327_title_card, p328_logo_lockup, p329_quickie)
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 600, 850
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "posters_v4")
# V3 documented base counts (PACK-V3.md) — V4 reports base + V4 additions.
V3_FIGURE = 40

def _base(top, bot):
    im = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(im)
    vgrad(d, top, bot)
    return im, d

def _finish(im, word, sub, frame_col):
    soft_ellipse(im, 300, 700, 120, 12, (0, 0, 0), 45)
    band2(ImageDraw.Draw(im), word, sub)
    border2(ImageDraw.Draw(im), frame_col)

def _fig4(im, spec, pose="relaxed", sway=16, cx=300, top=100, Hf=590):
    s = dict(spec)
    s.update(cx=cx, top=top, Hf=Hf, sway=sway, pose=pose)
    figure(im, s)
    front_hair_and_face(im, s)
    return v4_detail_pass(im, s)

# ---------------- FIGURE POSTERS (12) — V3 designs, V4 figures ----------------
def p400_tammy_night():
    """TAMMY night diary — V4 figure (64 detail elements) on the V3 bg.
    Layers: V3 57 + V4 64 = 121. WALL."""
    im, d = _base((22, 28, 64), (10, 12, 30))
    moon(d, 480, 100, 58, (245, 240, 220), (22, 28, 64))
    rnd = random.Random(300)
    halftone(d, (0, 60, W, 320), 30, (255, 255, 255, 70), rnd, 1.0, 3.0)
    for (x, y, s) in [(70, 130, 10), (120, 90, 7), (80, 300, 8), (520, 260, 9), (90, 460, 7)]:
        sparkle(d, x, y, s, (200, 210, 255))
    n = _fig(im, TAMMY, pose="relaxed", sway=16)
    _finish(im, "TAMMY", "night diary", (160, 180, 255))
    return im, 57 + n

def p401_tammy_spotlight():
    """TAMMY spotlight — V4 figure, arms out. Layers: V3 64 + V4 64 = 128. WALL."""
    im, d = _base((64, 20, 70), (24, 10, 34))
    rays(d, 300, 120, 16, (255, 120, 190), (200, 60, 140))
    soft_ellipse(im, 300, 200, 200, 120, (255, 200, 230), 60)
    n = _fig(im, TAMMY, pose="arms_out", sway=16)
    _finish(im, "TAMMY", "spotlight", (255, 150, 200))
    return im, 64 + n

def p402_tammy_rain():
    """TAMMY rainy day — V4 figure. Layers: V3 74 + V4 64 = 138. WALL."""
    im, d = _base((70, 90, 120), (30, 40, 60))
    rnd = random.Random(302)
    for _ in range(24):
        x, y = rnd.uniform(20, 580), rnd.uniform(40, 680)
        d.line([(x, y), (x - 8, y + 34)], fill=(200, 220, 255), width=2)
    soft_ellipse(im, 300, 695, 150, 14, (180, 200, 235), 70)
    n = _fig(im, TAMMY, pose="relaxed", sway=16)
    _finish(im, "TAMMY", "rainy day", (180, 200, 235))
    return im, 74 + n

def p403_valerie_moonlight():
    """VALERIE moonlight — V4 figure (48 detail elements). Layers: V3 56 + V4 48 = 104. WALL."""
    im, d = _base((30, 16, 52), (10, 6, 18))
    d.ellipse([300 - 200, -140, 300 + 200, 260], fill=(245, 240, 220))
    d.ellipse([300 - 200, -140, 300 + 200, 260], outline=(200, 180, 255), width=4)
    d.ellipse([370 - 165, 40 - 165, 370 + 165, 40 + 165], fill=(30, 16, 52))
    rgrad(d, 300, 380, 360, (96, 62, 138), (30, 16, 52))
    rnd = random.Random(303)
    halftone(d, (0, 380, W, 560), 30, (255, 255, 255, 60), rnd, 1.0, 3.0)
    n = _fig(im, VALERIE, pose="arms_out", sway=16)
    _finish(im, "VALERIE", "moonlight", (200, 170, 255))
    return im, 56 + n

def p404_valerie_stage():
    """VALERIE red stage — V4 figure. Layers: V3 55 + V4 48 = 103. WALL."""
    im, d = _base((60, 10, 16), (24, 6, 10))
    for x in range(0, W, 60):
        d.rectangle([x, 0, x + 30, 714], fill=(88, 16, 24))
    cone = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cone)
    cd.polygon([(300, 0), (120, 714), (480, 714)], fill=(255, 240, 220, 46))
    im.paste(cone, (0, 0), cone)
    n = _fig(im, VALERIE, pose="relaxed", sway=16)
    _finish(im, "VALERIE", "red stage", (255, 120, 130))
    return im, 55 + n

def p405_valerie_mirror():
    """VALERIE mirror — V4 figure. Layers: V3 63 + V4 48 = 111. WALL."""
    im, d = _base((40, 24, 60), (12, 8, 20))
    rgrad(d, 300, 360, 340, (110, 80, 150), (40, 24, 60))
    moon(d, 450, 140, 44, (245, 240, 220), (40, 24, 60))
    for x in range(30, 570, 45):
        d.pieslice([x, 30, x + 45, 75], 0, 180, fill=(200, 170, 255))
        d.pieslice([x, 669, x + 45, 714], 180, 360, fill=(200, 170, 255))
    n = _fig(im, VALERIE, pose="arms_out", sway=16)
    _finish(im, "VALERIE", "mirror", (200, 170, 255))
    return im, 63 + n

def p406_janae_gold():
    """JANAE gold rush — V4 figure (64 detail elements), label JANAE.
    Layers: V3 57 + V4 64 = 121. WALL."""
    im, d = _base((120, 84, 20), (60, 40, 10))
    hgrad(d, (120, 84, 20), (170, 120, 30), 0, W, 0, 560)
    for (x, y, s) in [(70, 110, 12), (530, 100, 11), (80, 300, 9), (520, 320, 10), (470, 180, 8), (120, 420, 9)]:
        star(d, x, y, s, (255, 226, 140))
    rnd = random.Random(306)
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 70), rnd, 1.5, 4.0)
    n = _fig(im, JANAE, pose="hands_hips", sway=16)
    _finish(im, "JANAE", "gold rush", (255, 214, 120))
    return im, 57 + n

def p407_janae_neon():
    """JANAE neon night — V4 figure, label JANAE. Layers: V3 53 + V4 64 = 117. WALL."""
    im, d = _base((10, 50, 56), (6, 24, 30))
    d.rectangle([24, 24, W - 25, 690], outline=(80, 255, 220), width=4)
    d.rectangle([34, 34, W - 35, 680], outline=(80, 255, 220), width=2)
    soft_ellipse(im, 300, 380, 260, 200, (40, 140, 130), 50)
    rnd = random.Random(307)
    for (x, y, s) in [(80, 120, 9), (520, 110, 9), (80, 460, 8)]:
        sparkle(d, x, y, s, (140, 255, 230))
    n = _fig(im, JANAE, pose="hands_hips", sway=16)
    _finish(im, "JANAE", "neon night", (80, 255, 220))
    return im, 53 + n

def p408_janae_closeup():
    """JANAE close-up — over-scaled V4 figure, label JANAE.
    Layers: V3 48 + V4 64 = 112. WALL."""
    im, d = _base((16, 90, 96), (8, 44, 52))
    hgrad(d, (16, 90, 96), (24, 120, 110), 0, W, 0, 560)
    for (x, y, s) in [(60, 90, 10), (540, 100, 10), (60, 480, 9)]:
        star(d, x, y, s, (255, 214, 120))
    n = _fig(im, JANAE, pose="hands_hips", sway=16, cx=300, top=110, Hf=944)
    band2(ImageDraw.Draw(im), "JANAE", "close-up")
    border2(ImageDraw.Draw(im), (255, 214, 120))
    return im, 48 + n

def p409_quezada_nigi():
    """QUEZADA nigi blue — V4 figure, PALE skin. Layers: V3 54 + V4 57 = 111. WALL."""
    im, d = _base((16, 26, 70), (8, 10, 26))
    rgrad(d, 150, 300, 280, (70, 110, 230), (16, 26, 70))
    rgrad(d, 470, 340, 200, (60, 80, 180), (16, 26, 70))
    for (x, y, s) in [(90, 120, 9), (510, 110, 9), (80, 480, 8)]:
        sparkle(d, x, y, s, (200, 210, 255))
    n = _fig(im, QUEZADA, pose="relaxed", sway=16)
    _finish(im, "QUEZADA", "nigi blue", (160, 180, 255))
    return im, 54 + n

def p410_quezada_ara():
    """QUEZADA ara red — V4 figure, PALE skin. Layers: V3 54 + V4 57 = 111. WALL."""
    im, d = _base((70, 16, 24), (26, 8, 12))
    rgrad(d, 450, 300, 280, (220, 60, 60), (70, 16, 24))
    rgrad(d, 130, 340, 200, (180, 50, 50), (70, 16, 24))
    for (x, y, s) in [(90, 120, 9), (510, 110, 9), (80, 480, 8)]:
        sparkle(d, x, y, s, (255, 200, 200))
    n = _fig(im, QUEZADA, pose="relaxed", sway=16)
    _finish(im, "QUEZADA", "ara red", (255, 150, 150))
    return im, 54 + n

def p411_quezada_guardian():
    """QUEZADA guardian — V4 figure, arms out, with his signature POINT:
    the near hand is foreshortened toward the viewer (short, wide,
    fingertip first) instead of the normal hanging hand. PALE skin.
    Layers: V3 55 + V4 55 (50 detail + 5 point hand) = 110. WALL."""
    im, d = _base((20, 20, 40), (8, 8, 16))
    moon(d, 480, 100, 56, (245, 240, 220), (20, 20, 40))
    rnd = random.Random(311)
    halftone(d, (0, 60, W, 320), 30, (255, 255, 255, 70), rnd, 1.0, 3.0)
    for (x, y, s) in [(70, 140, 9), (120, 90, 7), (80, 320, 8), (520, 280, 9)]:
        sparkle(d, x, y, s, (200, 210, 255))
    s = dict(QUEZADA)
    s.update(cx=300, top=100, Hf=590, sway=16, pose="arms_out")
    figure(im, s)
    front_hair_and_face(im, s)
    n = v4_detail_pass(im, s, skip_near_hand=True)
    v4_point_hand(im, s)
    n = LAYERS[0]  # detail pass count + the 5 point-hand elements
    _finish(im, "QUEZADA", "guardian", (160, 180, 255))
    return im, 55 + n

# ---------------- MOTIF POSTERS (18) — V3 motifs + V4 detail ----------------
# Each wrapper calls the V3 motif body (imported, never copied), then adds
# V4 detail on the main shape: a cel-shadow shape, a highlight shape,
# and a rim-light stroke. Each _ov function returns its shape count;
# the V3 layer count is the documented PACK-V3.md number; V4 reports
# base + additions.
def _v4_motif(fn, ov):
    im, layers = fn()
    d = ImageDraw.Draw(im, "RGBA")
    n = ov(d, im)
    return im, layers + n

def _arc(d, box, a0, a1, col, w):
    d.arc(box, a0, a1, fill=col, width=w)

def _ov312(d, im):
    _arc(d, [90, 130, 510, 550], -50, 50, (208, 74, 124), 10)      # shadow on the ring's right
    _arc(d, [90, 130, 510, 550], 180, 260, (255, 255, 255), 8)      # highlight, top-left
    _arc(d, [82, 122, 518, 558], -40, 40, (255, 226, 180), 4)       # rim on the ring's edge
    return 3

def _ov313(d, im):
    d.polygon([(300, 360), (420, 530), (390, 410)], fill=(200, 140, 40))   # shadow, lower-right spike
    d.polygon([(300, 360), (243, 305), (300, 170)], fill=(255, 236, 180))  # highlight, top-left spike
    d.line([(488, 320), (420, 530)], fill=(255, 226, 180), width=4)       # rim, right edge
    return 3

def _ov314(d, im):
    d.polygon([(300, 365), (388, 495), (362, 405)], fill=(160, 160, 175))  # shadow, lower-right
    d.polygon([(300, 365), (262, 335), (300, 235)], fill=(255, 255, 255))  # highlight, top-left
    d.line([(430, 345), (388, 495)], fill=(255, 226, 180), width=3)       # rim
    return 3

def _ov315(d, im):
    d.rectangle([420, 320, 490, 520], fill=(24, 20, 32))            # shadow, right side of the box
    d.rectangle([110, 320, 180, 360], fill=(90, 80, 110))           # highlight, top-left
    d.line([(510, 300), (510, 540)], fill=(255, 255, 255), width=3) # rim, right edge
    return 3

def _ov316(d, im):
    d.rounded_rectangle([400, 420, 500, 500], radius=10, fill=(16, 14, 24))  # shadow, bottom-right
    d.rounded_rectangle([100, 300, 180, 340], radius=8, fill=(70, 64, 90))   # highlight, top-left
    d.line([(520, 280), (520, 520)], fill=(255, 255, 255), width=3)         # rim, right edge
    return 3

def _ov317(d, im):
    d.arc([383, 330, 487, 470], -60, 60, fill=(16, 14, 22), width=8)  # shadow, right cup
    d.arc([150, 120, 450, 420], 200, 250, fill=(255, 255, 255), width=6)  # highlight, band top-left
    d.line([(487, 330), (487, 470)], fill=(255, 226, 180), width=3)  # rim, right cup edge
    return 3

def _ov318(d, im):
    d.arc([90, 190, 510, 610], 0, 90, fill=(70, 66, 80), width=10)    # shadow, lower-right
    d.arc([90, 190, 510, 610], 150, 200, fill=(255, 255, 255), width=6)  # highlight, upper-left
    d.arc([96, 196, 504, 604], -30, 30, fill=(255, 226, 180), width=3)   # rim, right edge
    return 3

def _ov319(d, im):
    # shadow under the branch (same spline, shifted down, darker brown)
    spline(d, [(40, 708), (180, 568), (330, 628), (480, 488), (580, 548)], (60, 40, 34), 4)
    for (x, y) in [(120, 200), (460, 300), (300, 150)]:  # highlight petals
        d.ellipse([x - 8, y - 12, x + 8, y + 12], fill=(255, 220, 235))
    # highlight along the top edge of the branch (the old rim arc floated
    # in the sky with nothing to rim — removed, branch highlight instead)
    spline(d, [(40, 694), (180, 554), (330, 614), (480, 474), (580, 534)], (255, 220, 235), 2)
    return 5

def _ov320(d, im):
    d.ellipse([200, 320, 400, 360], fill=(10, 12, 28))          # shadow band under the moon
    d.arc([170, 90, 430, 350], 150, 210, fill=(255, 255, 255), width=5)  # highlight, moon's left
    d.arc([170, 90, 430, 350], -30, 30, fill=(255, 226, 180), width=3)   # rim, moon's right
    return 3

def _ov321(d, im):
    d.rectangle([350, 454, 450, 714], fill=(30, 22, 44))         # shadow, tallest building's right
    d.arc([236, 416, 364, 544], 150, 210, fill=(255, 255, 255), width=5)  # highlight, sun's left
    d.arc([236, 416, 364, 544], -30, 30, fill=(255, 226, 180), width=3)   # rim, sun's right
    return 3

def _ov322(d, im):
    d.ellipse([230, 540, 370, 570], fill=(200, 120, 100))        # shadow under the sun
    d.arc([230, 410, 370, 550], 150, 210, fill=(255, 255, 255), width=5)  # highlight, sun's left
    d.arc([230, 410, 370, 550], -30, 30, fill=(255, 226, 180), width=3)   # rim, sun's right
    return 3

def _ov323(d, im):
    d.polygon([(300, 560), (530, 590), (530, 600), (300, 570)], fill=(200, 180, 190))  # shadow, right page
    d.line([(70, 200), (300, 170)], fill=(255, 255, 255), width=4)      # highlight, left page top
    d.line([(530, 200), (530, 590)], fill=(255, 226, 180), width=3)     # rim, right page edge
    return 3

def _ov324(d, im):
    for y in (250, 330, 410):  # shadow under each band
        d.line([(80, y + 44), (520, y + 44)], fill=(8, 6, 10), width=3)
    d.line([(80, 250), (520, 250)], fill=(255, 255, 255), width=3)      # highlight, top band
    d.line([(520, 250), (520, 454)], fill=(255, 226, 180), width=3)     # rim, right ends
    return 5

def _ov325(d, im):
    for bx in (190, 410):  # shadow under each boot sole
        d.polygon([(bx - 70, 592), (bx + 95, 592), (bx + 95, 600), (bx - 70, 600)], fill=(10, 8, 12))
    for bx in (190, 410):  # highlight along each boot top
        d.line([(bx - 55, 240), (bx + 55, 240)], fill=(255, 255, 255), width=3)
    d.line([(505, 240), (505, 592)], fill=(255, 226, 180), width=3)     # rim, right boot edge
    return 5

def _ov326(d, im):
    d.arc([90, 110, 510, 640], 0, 90, fill=(30, 24, 44), width=8)        # shadow, frame lower-right
    d.arc([90, 110, 510, 640], 180, 250, fill=(255, 255, 255), width=6)  # highlight, upper-left
    d.arc([90, 110, 510, 640], -30, 30, fill=(255, 226, 180), width=3)   # rim, right edge
    return 3

def _ov327(d, im):
    d.rectangle([150, 340, 450, 360], fill=(208, 74, 124))       # shadow bar under the EN title
    d.rectangle([150, 380, 450, 395], fill=(255, 255, 255))      # highlight bar above the JP
    d.line([(150, 460), (450, 460)], fill=(255, 214, 120), width=3)  # rim, under the JP
    return 3

def _ov328(d, im):
    d.arc([190, 140, 410, 360], -50, 50, fill=(208, 74, 124), width=8)   # shadow, ring's right
    d.arc([190, 140, 410, 360], 180, 250, fill=(255, 255, 255), width=6) # highlight, top-left
    d.arc([186, 136, 414, 364], -40, 40, fill=(255, 226, 180), width=3)  # rim, ring's edge
    return 3

def _ov329(d, im):
    d.rectangle([70, 460, 530, 475], fill=(8, 6, 12))            # shadow under the sign
    d.line([(70, 260), (530, 260)], fill=(255, 255, 255), width=3)  # highlight, sign's top edge
    d.line([(530, 260), (530, 460)], fill=(255, 226, 180), width=3) # rim, right edge
    return 3

# ---------------- registry + main ----------------
POSTERS = [
    ("poster_v4_00", "TAMMY — night diary", 400, p400_tammy_night, "V4 figure (cel shade + rim + line weight + fingers)"),
    ("poster_v4_01", "TAMMY — spotlight", 401, p401_tammy_spotlight, "V4 figure, arms out"),
    ("poster_v4_02", "TAMMY — rainy day", 402, p402_tammy_rain, "V4 figure"),
    ("poster_v4_03", "VALERIE — moonlight", 403, p403_valerie_moonlight, "V4 figure"),
    ("poster_v4_04", "VALERIE — red stage", 404, p404_valerie_stage, "V4 figure"),
    ("poster_v4_05", "VALERIE — mirror", 405, p405_valerie_mirror, "V4 figure"),
    ("poster_v4_06", "JANAE — gold rush", 406, p406_janae_gold, "V4 figure, label JANAE"),
    ("poster_v4_07", "JANAE — neon night", 407, p407_janae_neon, "V4 figure, label JANAE"),
    ("poster_v4_08", "JANAE — close-up", 408, p408_janae_closeup, "V4 figure, over-scaled, label JANAE"),
    ("poster_v4_09", "QUEZADA — nigi blue", 409, p409_quezada_nigi, "V4 figure, PALE skin"),
    ("poster_v4_10", "QUEZADA — ara red", 410, p410_quezada_ara, "V4 figure, PALE skin"),
    ("poster_v4_11", "QUEZADA — guardian", 411, p411_quezada_guardian, "V4 figure + foreshortened point, PALE skin"),
    ("poster_v4_12", "BUNNY MARK", 412, lambda: _v4_motif(p312_bunny_mark, _ov312), "V4 motif: cel shade + highlight + rim on the ring"),
    ("poster_v4_13", "STAR BUDDY", 413, lambda: _v4_motif(p313_star_buddy, _ov313), "V4 motif: cel shade + highlight + rim on the star"),
    ("poster_v4_14", "BUCKLE FACE", 414, lambda: _v4_motif(p314_buckle_face, _ov314), "V4 motif: cel shade + highlight + rim on the star"),
    ("poster_v4_15", "BOOMBOX II", 415, lambda: _v4_motif(p315_boombox, _ov315), "V4 motif: cel shade + highlight + rim on the box"),
    ("poster_v4_16", "CASSETTE II", 416, lambda: _v4_motif(p316_cassette, _ov316), "V4 motif: cel shade + highlight + rim on the body"),
    ("poster_v4_17", "HEADPHONES II", 417, lambda: _v4_motif(p317_headphones, _ov317), "V4 motif: cel shade + highlight + rim on the cups"),
    ("poster_v4_18", "VINYL II", 418, lambda: _v4_motif(p318_vinyl, _ov318), "V4 motif: cel shade + highlight + rim on the record"),
    ("poster_v4_19", "SAKURA II", 419, lambda: _v4_motif(p319_sakura, _ov319), "V4 motif: branch shadow + highlight petals + branch highlight"),
    ("poster_v4_20", "MOON II", 420, lambda: _v4_motif(p320_moon, _ov320), "V4 motif: shadow band + highlight + rim on the moon"),
    ("poster_v4_21", "DUSK II", 421, lambda: _v4_motif(p321_dusk, _ov321), "V4 motif: building shadow + highlight + rim on the sun"),
    ("poster_v4_22", "SUNRISE II", 422, lambda: _v4_motif(p322_sunrise, _ov322), "V4 motif: shadow under sun + highlight + rim"),
    ("poster_v4_23", "DIARY II", 423, lambda: _v4_motif(p323_diary, _ov323), "V4 motif: page shadow + highlight + rim"),
    ("poster_v4_24", "CHOKER II", 424, lambda: _v4_motif(p324_choker, _ov324), "V4 motif: band shadows + highlight + rim"),
    ("poster_v4_25", "PLATFORMS II", 425, lambda: _v4_motif(p325_platforms, _ov325), "V4 motif: sole shadows + boot highlight + rim"),
    ("poster_v4_26", "MIRROR II", 426, lambda: _v4_motif(p326_mirror, _ov326), "V4 motif: frame shadow + highlight + rim"),
    ("poster_v4_27", "TITLE CARD II", 427, lambda: _v4_motif(p327_title_card, _ov327), "V4 motif: shadow bar + highlight bar + rim"),
    ("poster_v4_28", "LOGO LOCKUP II", 428, lambda: _v4_motif(p328_logo_lockup, _ov328), "V4 motif: cel shade + highlight + rim on the mark"),
    ("poster_v4_29", "QUICKIE II", 429, lambda: _v4_motif(p329_quickie, _ov329), "V4 motif: sign shadow + highlight + rim"),
]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    total = 0
    for name, design, seed, fn, tech in POSTERS:
        im, layers = fn()
        p = os.path.join(OUT, name + ".png")
        im.save(p)
        total += layers
        print(f"{name} | {design} | layers={layers} | {tech} | {os.path.getsize(p)} bytes")
    print(f"TOTAL layers across the 30-poster pack: {total} (avg {total // len(POSTERS)} per poster)")
    # contact sheet: 5 cols x 6 rows
    sheet = Image.new("RGB", (1200, 2040), (255, 255, 255))
    for i, (name, design, seed, fn, tech) in enumerate(POSTERS):
        im = Image.open(os.path.join(OUT, name + ".png"))
        im.thumbnail((230, 326))
        sheet.paste(im, ((i % 5) * 240 + 5, (i // 5) * 340 + 5))
    sheet.save(os.path.join(OUT, "contact-sheet-v4.jpg"), quality=88)
    print("contact-sheet-v4.jpg", os.path.getsize(os.path.join(OUT, "contact-sheet-v4.jpg")), "bytes")
