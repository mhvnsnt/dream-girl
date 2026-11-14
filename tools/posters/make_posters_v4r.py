#!/usr/bin/env python3
"""V4 REDO PACK — 12 character posters, 600x850, PIL only, deterministic.
Successor to the V4 pack (owner verdict 2026-11-14 ~14:31 CT: the 12 V4
CHARACTER posters are DENIED — black lines over the same V3 mannequin;
the 18 MOTIF posters are APPROVED and are NOT rebuilt here — they stay
as they are in posters_v4/).
These 12 are the SAME 12 designs as the V4 pack (same backgrounds, same
seeds — the comparison is direct), but the figures are the V4 REDO
shape-language figures from make_figures_v4r.py: cranium + jaw triangle,
concentric eye shapes, ribcage oval + waist trapezoid + hip heart +
bust ovals, segmented limbs with visible joints, per-shape outlines
(never the heavy black shell). The hair is kept (owner: best part).
Deterministic: fixed seeds, re-run is md5-identical.
WALL RULE (owner 2026-11-14 ~14:09 CT): every poster in this pack is
a Python-script poster, so every poster is WALL.
Usage: python3 make_posters_v4r.py [outdir]
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_figures_v3 import (vgrad, hgrad, rgrad, rays, star, sparkle, heart,
    moon, halftone, noise, band2, border2, font, catmull, spline, spline_poly,
    soft_ellipse, ellipse_tile, _shade)
from make_figures_v4 import v4_point_hand
from make_figures_v4r import (TAMMY, VALERIE, JANAE, QUEZADA, _fig as _figr,
    figure_r, v4r_detail_pass)
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 600, 850
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "posters_v4r")

def _base(top, bot):
    im = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(im)
    vgrad(d, top, bot)
    return im, d

def _finish(im, word, sub, frame_col):
    soft_ellipse(im, 300, 700, 120, 12, (0, 0, 0), 45)
    band2(ImageDraw.Draw(im), word, sub)
    border2(ImageDraw.Draw(im), frame_col)

def _layers(v3_poster, ns, nd):
    """V3 poster total (background + V3 figure, per PACK-V3.md) + the
    redo figure's shape count + its detail-element count."""
    return v3_poster + ns + nd

# ---------------- FIGURE POSTERS (12) — same designs as V4, REDO figures ----------------
def p400_tammy_night():
    """TAMMY night diary — REDO figure on the V3 bg. WALL."""
    im, d = _base((22, 28, 64), (10, 12, 30))
    moon(d, 480, 100, 58, (245, 240, 220), (22, 28, 64))
    rnd = random.Random(300)
    halftone(d, (0, 60, W, 320), 30, (255, 255, 255, 70), rnd, 1.0, 3.0)
    for (x, y, s) in [(70, 130, 10), (120, 90, 7), (80, 300, 8), (520, 260, 9), (90, 460, 7)]:
        sparkle(d, x, y, s, (200, 210, 255))
    ns, nd = _figr(im, TAMMY, pose="relaxed", sway=16)
    _finish(im, "TAMMY", "night diary", (160, 180, 255))
    return im, _layers(57, ns, nd)

def p401_tammy_spotlight():
    """TAMMY spotlight — REDO figure, arms out. WALL."""
    im, d = _base((64, 20, 70), (24, 10, 34))
    rays(d, 300, 120, 16, (255, 120, 190), (200, 60, 140))
    soft_ellipse(im, 300, 200, 200, 120, (255, 200, 230), 60)
    ns, nd = _figr(im, TAMMY, pose="arms_out", sway=16)
    _finish(im, "TAMMY", "spotlight", (255, 150, 200))
    return im, _layers(64, ns, nd)

def p402_tammy_rain():
    """TAMMY rainy day — REDO figure. WALL."""
    im, d = _base((70, 90, 120), (30, 40, 60))
    rnd = random.Random(302)
    for _ in range(24):
        x, y = rnd.uniform(20, 580), rnd.uniform(40, 680)
        d.line([(x, y), (x - 8, y + 34)], fill=(200, 220, 255), width=2)
    soft_ellipse(im, 300, 695, 150, 14, (180, 200, 235), 70)
    ns, nd = _figr(im, TAMMY, pose="relaxed", sway=16)
    _finish(im, "TAMMY", "rainy day", (180, 200, 235))
    return im, _layers(74, ns, nd)

def p403_valerie_moonlight():
    """VALERIE moonlight — REDO figure. WALL."""
    im, d = _base((30, 16, 52), (10, 6, 18))
    d.ellipse([300 - 200, -140, 300 + 200, 260], fill=(245, 240, 220))
    d.ellipse([300 - 200, -140, 300 + 200, 260], outline=(200, 180, 255), width=4)
    d.ellipse([370 - 165, 40 - 165, 370 + 165, 40 + 165], fill=(30, 16, 52))
    rgrad(d, 300, 380, 360, (96, 62, 138), (30, 16, 52))
    rnd = random.Random(303)
    halftone(d, (0, 380, W, 560), 30, (255, 255, 255, 60), rnd, 1.0, 3.0)
    ns, nd = _figr(im, VALERIE, pose="arms_out", sway=16)
    _finish(im, "VALERIE", "moonlight", (200, 170, 255))
    return im, _layers(56, ns, nd)

def p404_valerie_stage():
    """VALERIE red stage — REDO figure. WALL."""
    im, d = _base((60, 10, 16), (24, 6, 10))
    for x in range(0, W, 60):
        d.rectangle([x, 0, x + 30, 714], fill=(88, 16, 24))
    cone = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cone)
    cd.polygon([(300, 0), (120, 714), (480, 714)], fill=(255, 240, 220, 46))
    im.paste(cone, (0, 0), cone)
    ns, nd = _figr(im, VALERIE, pose="relaxed", sway=16)
    _finish(im, "VALERIE", "red stage", (255, 120, 130))
    return im, _layers(55, ns, nd)

def p405_valerie_mirror():
    """VALERIE mirror — REDO figure. WALL."""
    im, d = _base((40, 24, 60), (12, 8, 20))
    rgrad(d, 300, 360, 340, (110, 80, 150), (40, 24, 60))
    moon(d, 450, 140, 44, (245, 240, 220), (40, 24, 60))
    for x in range(30, 570, 45):
        d.pieslice([x, 30, x + 45, 75], 0, 180, fill=(200, 170, 255))
        d.pieslice([x, 669, x + 45, 714], 180, 360, fill=(200, 170, 255))
    ns, nd = _figr(im, VALERIE, pose="arms_out", sway=16)
    _finish(im, "VALERIE", "mirror", (200, 170, 255))
    return im, _layers(63, ns, nd)

def p406_janae_gold():
    """JANAE gold rush — REDO figure, label JANAE. WALL."""
    im, d = _base((120, 84, 20), (60, 40, 10))
    hgrad(d, (120, 84, 20), (170, 120, 30), 0, W, 0, 560)
    for (x, y, s) in [(70, 110, 12), (530, 100, 11), (80, 300, 9), (520, 320, 10), (470, 180, 8), (120, 420, 9)]:
        star(d, x, y, s, (255, 226, 140))
    rnd = random.Random(306)
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 70), rnd, 1.5, 4.0)
    ns, nd = _figr(im, JANAE, pose="hands_hips", sway=16)
    _finish(im, "JANAE", "gold rush", (255, 214, 120))
    return im, _layers(57, ns, nd)

def p407_janae_neon():
    """JANAE neon night — REDO figure, label JANAE. WALL."""
    im, d = _base((10, 50, 56), (6, 24, 30))
    d.rectangle([24, 24, W - 25, 690], outline=(80, 255, 220), width=4)
    d.rectangle([34, 34, W - 35, 680], outline=(80, 255, 220), width=2)
    soft_ellipse(im, 300, 380, 260, 200, (40, 140, 130), 50)
    rnd = random.Random(307)
    for (x, y, s) in [(80, 120, 9), (520, 110, 9), (80, 460, 8)]:
        sparkle(d, x, y, s, (140, 255, 230))
    ns, nd = _figr(im, JANAE, pose="hands_hips", sway=16)
    _finish(im, "JANAE", "neon night", (80, 255, 220))
    return im, _layers(53, ns, nd)

def p408_janae_closeup():
    """JANAE close-up — over-scaled REDO figure, label JANAE. WALL."""
    im, d = _base((16, 90, 96), (8, 44, 52))
    hgrad(d, (16, 90, 96), (24, 120, 110), 0, W, 0, 560)
    for (x, y, s) in [(60, 90, 10), (540, 100, 10), (60, 480, 9)]:
        star(d, x, y, s, (255, 214, 120))
    ns, nd = _figr(im, JANAE, pose="hands_hips", sway=16, cx=300, top=110, Hf=944)
    band2(ImageDraw.Draw(im), "JANAE", "close-up")
    border2(ImageDraw.Draw(im), (255, 214, 120))
    return im, _layers(48, ns, nd)

def p409_quezada_nigi():
    """QUEZADA nigi blue — REDO figure, PALE skin. WALL."""
    im, d = _base((16, 26, 70), (8, 10, 26))
    rgrad(d, 150, 300, 280, (70, 110, 230), (16, 26, 70))
    rgrad(d, 470, 340, 200, (60, 80, 180), (16, 26, 70))
    for (x, y, s) in [(90, 120, 9), (510, 110, 9), (80, 480, 8)]:
        sparkle(d, x, y, s, (200, 210, 255))
    ns, nd = _figr(im, QUEZADA, pose="relaxed", sway=16)
    _finish(im, "QUEZADA", "nigi blue", (160, 180, 255))
    return im, _layers(54, ns, nd)

def p410_quezada_ara():
    """QUEZADA ara red — REDO figure, PALE skin. WALL."""
    im, d = _base((70, 16, 24), (26, 8, 12))
    rgrad(d, 450, 300, 280, (220, 60, 60), (70, 16, 24))
    rgrad(d, 130, 340, 200, (180, 50, 50), (70, 16, 24))
    for (x, y, s) in [(90, 120, 9), (510, 110, 9), (80, 480, 8)]:
        sparkle(d, x, y, s, (255, 200, 200))
    ns, nd = _figr(im, QUEZADA, pose="relaxed", sway=16)
    _finish(im, "QUEZADA", "ara red", (255, 150, 150))
    return im, _layers(54, ns, nd)

def p411_quezada_guardian():
    """QUEZADA guardian — REDO figure, arms out, with his signature POINT:
    the near hand is foreshortened toward the viewer (short, wide,
    fingertip first) instead of the normal hanging hand. PALE skin. WALL."""
    im, d = _base((20, 20, 40), (8, 8, 16))
    moon(d, 480, 100, 56, (245, 240, 220), (20, 20, 40))
    rnd = random.Random(311)
    halftone(d, (0, 60, W, 320), 30, (255, 255, 255, 70), rnd, 1.0, 3.0)
    for (x, y, s) in [(70, 140, 9), (120, 90, 7), (80, 320, 8), (520, 280, 9)]:
        sparkle(d, x, y, s, (200, 210, 255))
    s = dict(QUEZADA)
    s.update(cx=300, top=100, Hf=590, sway=16, pose="arms_out")
    ns = figure_r(im, s)
    nd = v4r_detail_pass(im, s, skip_near_hand=True)
    v4_point_hand(im, s)
    _finish(im, "QUEZADA", "guardian", (160, 180, 255))
    return im, 55 + ns + nd + 5  # V3 poster + redo shapes + redo detail + 5 point-hand elements

# ---------------- registry + main ----------------
POSTERS = [
    ("poster_v4r_00", "TAMMY — night diary", 400, p400_tammy_night, "REDO figure (shape language)"),
    ("poster_v4r_01", "TAMMY — spotlight", 401, p401_tammy_spotlight, "REDO figure, arms out"),
    ("poster_v4r_02", "TAMMY — rainy day", 402, p402_tammy_rain, "REDO figure"),
    ("poster_v4r_03", "VALERIE — moonlight", 403, p403_valerie_moonlight, "REDO figure"),
    ("poster_v4r_04", "VALERIE — red stage", 404, p404_valerie_stage, "REDO figure"),
    ("poster_v4r_05", "VALERIE — mirror", 405, p405_valerie_mirror, "REDO figure"),
    ("poster_v4r_06", "JANAE — gold rush", 406, p406_janae_gold, "REDO figure, label JANAE"),
    ("poster_v4r_07", "JANAE — neon night", 407, p407_janae_neon, "REDO figure, label JANAE"),
    ("poster_v4r_08", "JANAE — close-up", 408, p408_janae_closeup, "REDO figure, over-scaled, label JANAE"),
    ("poster_v4r_09", "QUEZADA — nigi blue", 409, p409_quezada_nigi, "REDO figure, PALE skin"),
    ("poster_v4r_10", "QUEZADA — ara red", 410, p410_quezada_ara, "REDO figure, PALE skin"),
    ("poster_v4r_11", "QUEZADA — guardian", 411, p411_quezada_guardian, "REDO figure + foreshortened point, PALE skin"),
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
    print(f"TOTAL layers across the 12-poster redo pack: {total} (avg {total // len(POSTERS)} per poster)")
    # contact sheet: 4 cols x 3 rows
    sheet = Image.new("RGB", (960, 1020), (255, 255, 255))
    for i, (name, design, seed, fn, tech) in enumerate(POSTERS):
        im = Image.open(os.path.join(OUT, name + ".png"))
        im.thumbnail((230, 326))
        sheet.paste(im, ((i % 4) * 240 + 5, (i // 4) * 340 + 5))
    sheet.save(os.path.join(OUT, "contact-sheet-v4r.jpg"), quality=88)
    print("contact-sheet-v4r.jpg", os.path.getsize(os.path.join(OUT, "contact-sheet-v4r.jpg")), "bytes")
