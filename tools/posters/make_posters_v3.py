#!/usr/bin/env python3
"""V3 PYTHON SCRIPT PACK — 30 posters, 600x850, PIL only, deterministic.
Phase 2 of the Poster Figure Upgrade lane (owner order 2026-11-14 ~13:45 CT).
Same shapes as V1/V2, used PROPERLY — the BO2/BO3 emblem-art techniques:
  * MANY LAYERS — 20-50 shapes per poster, not 5 (BO2 budget 32, BO3 64)
  * OUTLINE TOGGLE — every key shape drawn filled AND as a thin outline
    (the cel-shading trick that makes flat shapes read like anime/comic)
  * TRANSPARENCY FOR DEPTH — see-through layers for shading, glow, blush
  * OVER-SCALING — shapes run past the canvas edge and get cut by it
    (clean edges, cropped close-ups)
  * NEGATIVE SPACE — background-coloured shapes cut holes in the foreground
  * OUTSIDE-IN — big forms first, silhouette, focal feature last, shading last
Figure posters reuse the researched mannequin from make_figures_v3.py
(same directory — one source of truth for the figure builder).
No AI, no photos. Deterministic: fixed seeds, re-run is md5-identical.
Usage: python3 make_posters_v3.py [outdir]
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_figures_v3 import (figure, front_hair_and_face, _sway_at,
    vgrad, hgrad, rgrad, rays, star, sparkle, heart, moon, halftone, noise,
    band2, border2, font, catmull, spline, spline_poly, soft_ellipse,
    ellipse_tile, _shade)
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 600, 850
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "posters_v3")

# ---------------- emblem techniques, as code ----------------
def outlined(d, shape_fn, fill, line, w=3):
    """OUTLINE TOGGLE: draw a shape filled, then the same shape as an outline.
    The BO2 toggle-outline trick — flat shapes read as cel-shaded line art."""
    shape_fn(fill)
    shape_fn(None, line, w)

def neg_ellipse(d, cx, cy, rx, ry, bg):
    """NEGATIVE SPACE: a background-coloured shape that cuts a hole in the
    foreground — sharper angles than any foreground shape can draw alone."""
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=bg)

def disc(d, cx, cy, r, fill, line=None, w=3):
    """A disc with an optional outline pass (fill + outline = 2 layers)."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill)
    if line is not None:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=line, width=w)

def ring2(d, cx, cy, r, col, w=6):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)

# ---------------- figure specs (same canon as the demos) ----------------
TAMMY = dict(skin=(168, 112, 78), hair=((52, 96, 214), (28, 58, 150), (120, 165, 255)),
             thick=0.0, face="tammy", hair_style="tammy", outfit="tammy",
             torso=(24, 20, 30), sleeve=(24, 20, 30), legs=(168, 112, 78))
VALERIE = dict(skin=(112, 72, 50), hair=((28, 22, 30), (14, 11, 16), (115, 100, 120)),
               thick=0.0, face="valerie", hair_style="valerie", outfit="valerie",
               torso=(18, 14, 22), sleeve=(18, 14, 22), legs=(112, 72, 50))
JANAE = dict(skin=(178, 122, 84), hair=((22, 18, 24), (10, 8, 12), (125, 108, 118)),
             thick=0.55, face="janae", hair_style="janae", outfit="janae",
             torso=(28, 26, 32), sleeve=(28, 26, 32), legs=(32, 34, 48))
QUEZADA = dict(skin=(132, 88, 60), hair=((32, 26, 22), (16, 12, 10), (145, 115, 85)),
               thick=0.0, face="quezada", hair_style="dreads", outfit="quezada",
               torso=(30, 32, 44), sleeve=(30, 32, 44), legs=(34, 38, 56))

def _fig(im, spec, pose="relaxed", sway=10, cx=300, top=100, Hf=590):
    s = dict(spec)
    s.update(cx=cx, top=top, Hf=Hf, sway=sway, pose=pose)
    figure(im, s)
    front_hair_and_face(im, s)
    return s

def _base(top, bot):
    im = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(im)
    vgrad(d, top, bot)
    return im, d

def _finish(im, word, sub, frame_col):
    soft_ellipse(im, 300, 700, 120, 12, (0, 0, 0), 45)
    band2(ImageDraw.Draw(im), word, sub)
    border2(ImageDraw.Draw(im), frame_col)

# ---------------- FIGURE POSTERS (12) — the mannequin, 3 ways each ----------------
def p300_tammy_night():
    """TAMMY night diary — dark blue, moon, stars, tablet. Layers: bg 4 + moon 2 + stars 6 + figure 40 + band 3 + frame 2 = 57."""
    im, d = _base((22, 28, 64), (10, 12, 30))
    moon(d, 480, 100, 58, (245, 240, 220), (22, 28, 64))
    rnd = random.Random(300)
    halftone(d, (0, 60, W, 320), 30, (255, 255, 255, 70), rnd, 1.0, 3.0)
    for (x, y, s) in [(70, 130, 10), (120, 90, 7), (80, 300, 8), (520, 260, 9), (90, 460, 7)]:
        sparkle(d, x, y, s, (200, 210, 255))
    _fig(im, TAMMY, pose="relaxed", sway=12)
    _finish(im, "TAMMY", "night diary", (160, 180, 255))
    return im, 57

def p301_tammy_spotlight():
    """TAMMY spotlight — pink/purple stage rays, arms out. Over-scaled rays past the edge. Layers: bg 3 + rays 16 + figure 40 + band 3 + frame 2 = 64."""
    im, d = _base((64, 20, 70), (24, 10, 34))
    rays(d, 300, 120, 16, (255, 120, 190), (200, 60, 140))
    soft_ellipse(im, 300, 200, 200, 120, (255, 200, 230), 60)
    _fig(im, TAMMY, pose="arms_out", sway=10)
    _finish(im, "TAMMY", "spotlight", (255, 150, 200))
    return im, 64

def p302_tammy_rain():
    """TAMMY rainy day — blue-grey, rain streaks, puddle. Transparency for the rain. Layers: bg 3 + rain 24 + puddle 2 + figure 40 + band 3 + frame 2 = 74."""
    im, d = _base((70, 90, 120), (30, 40, 60))
    rnd = random.Random(302)
    for _ in range(24):
        x, y = rnd.uniform(20, 580), rnd.uniform(40, 680)
        d.line([(x, y), (x - 8, y + 34)], fill=(200, 220, 255), width=2)
    soft_ellipse(im, 300, 695, 150, 14, (180, 200, 235), 70)
    _fig(im, TAMMY, pose="relaxed", sway=12)
    _finish(im, "TAMMY", "rainy day", (180, 200, 235))
    return im, 74

def p303_valerie_moonlight():
    """VALERIE moonlight — giant over-scaled moon, dark, arms out. Layers: bg 3 + moon 2 + glow 1 + stars 5 + figure 40 + band 3 + frame 2 = 56."""
    im, d = _base((30, 16, 52), (10, 6, 18))
    # over-scaled moon: bigger than the canvas, cut by the top edge (BO2 over-scaling)
    d.ellipse([300 - 200, -140, 300 + 200, 260], fill=(245, 240, 220))
    d.ellipse([300 - 200, -140, 300 + 200, 260], outline=(200, 180, 255), width=4)
    neg_ellipse(d, 370, 40, 165, 165, (30, 16, 52))
    rgrad(d, 300, 380, 360, (96, 62, 138), (30, 16, 52))
    rnd = random.Random(303)
    halftone(d, (0, 380, W, 560), 30, (255, 255, 255, 60), rnd, 1.0, 3.0)
    _fig(im, VALERIE, pose="arms_out", sway=10)
    _finish(im, "VALERIE", "moonlight", (200, 170, 255))
    return im, 56

def p304_valerie_stage():
    """VALERIE red stage — curtain stripes + spotlight cone. Layers: bg 8 + cone 2 + figure 40 + band 3 + frame 2 = 55."""
    im, d = _base((60, 10, 16), (24, 6, 10))
    for x in range(0, W, 60):
        d.rectangle([x, 0, x + 30, 714], fill=(88, 16, 24))
    # spotlight cone: see-through white, wide at the bottom (transparency for depth)
    cone = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    cd = ImageDraw.Draw(cone)
    cd.polygon([(300, 0), (120, 714), (480, 714)], fill=(255, 240, 220, 46))
    im.paste(cone, (0, 0), cone)
    _fig(im, VALERIE, pose="relaxed", sway=10)
    _finish(im, "VALERIE", "red stage", (255, 120, 130))
    return im, 55

def p305_valerie_mirror():
    """VALERIE mirror — radial glow, scalloped frame, guardian moon. Layers: bg 3 + glow 1 + moon 2 + scallops 12 + figure 40 + band 3 + frame 2 = 63."""
    im, d = _base((40, 24, 60), (12, 8, 20))
    rgrad(d, 300, 360, 340, (110, 80, 150), (40, 24, 60))
    moon(d, 450, 140, 44, (245, 240, 220), (40, 24, 60))
    # scalloped inner frame (mirror edge)
    for x in range(30, 570, 45):
        d.pieslice([x, 30, x + 45, 75], 0, 180, fill=(200, 170, 255))
        d.pieslice([x, 669, x + 45, 714], 180, 360, fill=(200, 170, 255))
    _fig(im, VALERIE, pose="arms_out", sway=10)
    _finish(im, "VALERIE", "mirror", (200, 170, 255))
    return im, 63

def p306_janae_gold():
    """JAE gold rush — gold bg, star field, hands on hips. Layers: bg 3 + stars 8 + halftone 1 + figure 40 + band 3 + frame 2 = 57."""
    im, d = _base((120, 84, 20), (60, 40, 10))
    hgrad(d, (120, 84, 20), (170, 120, 30), 0, W, 0, 560)
    for (x, y, s) in [(70, 110, 12), (530, 100, 11), (80, 300, 9), (520, 320, 10), (470, 180, 8), (120, 420, 9)]:
        star(d, x, y, s, (255, 226, 140))
    rnd = random.Random(306)
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 70), rnd, 1.5, 4.0)
    _fig(im, JANAE, pose="hands_hips", sway=12)
    _finish(im, "JAE", "gold rush", (255, 214, 120))
    return im, 57

def p307_janae_neon():
    """JAE neon night — dark teal, neon outline frame, glow. Outline-toggle frame. Layers: bg 3 + neon frame 4 + glow 1 + figure 40 + band 3 + frame 2 = 53."""
    im, d = _base((10, 50, 56), (6, 24, 30))
    d.rectangle([24, 24, W - 25, 690], outline=(80, 255, 220), width=4)
    d.rectangle([34, 34, W - 35, 680], outline=(80, 255, 220), width=2)
    soft_ellipse(im, 300, 380, 260, 200, (40, 140, 130), 50)
    rnd = random.Random(307)
    for (x, y, s) in [(80, 120, 9), (520, 110, 9), (80, 460, 8)]:
        sparkle(d, x, y, s, (140, 255, 230))
    _fig(im, JANAE, pose="hands_hips", sway=12)
    _finish(im, "JAE", "neon night", (80, 255, 220))
    return im, 53

def p308_janae_closeup():
    """JAE close-up — OVER-SCALED portrait crop: the figure blown up 1.6x so the
    head and shoulders fill the frame and the canvas edge cuts the rest.
    The BO2 over-scaling trick, used on a figure. Layers: bg 3 + figure 40 + band 3 + frame 2 = 48."""
    im, d = _base((16, 90, 96), (8, 44, 52))
    hgrad(d, (16, 90, 96), (24, 120, 110), 0, W, 0, 560)
    for (x, y, s) in [(60, 90, 10), (540, 100, 10), (60, 480, 9)]:
        star(d, x, y, s, (255, 214, 120))
    _fig(im, JANAE, pose="hands_hips", sway=14, cx=300, top=110, Hf=944)
    band2(ImageDraw.Draw(im), "JAE", "close-up")
    border2(ImageDraw.Draw(im), (255, 214, 120))
    return im, 48

def p309_quezada_nigi():
    """QUEZADA nigi blue — blue-dominant, spirit glow. Layers: bg 3 + glows 2 + stars 4 + figure 40 + band 3 + frame 2 = 54."""
    im, d = _base((16, 26, 70), (8, 10, 26))
    rgrad(d, 150, 300, 280, (70, 110, 230), (16, 26, 70))
    rgrad(d, 470, 340, 200, (60, 80, 180), (16, 26, 70))
    for (x, y, s) in [(90, 120, 9), (510, 110, 9), (80, 480, 8)]:
        sparkle(d, x, y, s, (200, 210, 255))
    _fig(im, QUEZADA, pose="relaxed", sway=10)
    _finish(im, "QUEZADA", "nigi blue", (160, 180, 255))
    return im, 54

def p310_quezada_ara():
    """QUEZADA ara red — red-dominant, spirit glow. Layers: bg 3 + glows 2 + stars 4 + figure 40 + band 3 + frame 2 = 54."""
    im, d = _base((70, 16, 24), (26, 8, 12))
    rgrad(d, 450, 300, 280, (220, 60, 60), (70, 16, 24))
    rgrad(d, 130, 340, 200, (180, 50, 50), (70, 16, 24))
    for (x, y, s) in [(90, 120, 9), (510, 110, 9), (80, 480, 8)]:
        sparkle(d, x, y, s, (255, 200, 200))
    _fig(im, QUEZADA, pose="relaxed", sway=10)
    _finish(im, "QUEZADA", "ara red", (255, 150, 150))
    return im, 54

def p311_quezada_guardian():
    """QUEZADA guardian — dark + moon + stars, arms out. Layers: bg 3 + moon 2 + stars 5 + figure 40 + band 3 + frame 2 = 55."""
    im, d = _base((20, 20, 40), (8, 8, 16))
    moon(d, 480, 100, 56, (245, 240, 220), (20, 20, 40))
    rnd = random.Random(311)
    halftone(d, (0, 60, W, 320), 30, (255, 255, 255, 70), rnd, 1.0, 3.0)
    for (x, y, s) in [(70, 140, 9), (120, 90, 7), (80, 320, 8), (520, 280, 9)]:
        sparkle(d, x, y, s, (200, 210, 255))
    _fig(im, QUEZADA, pose="arms_out", sway=10)
    _finish(im, "QUEZADA", "guardian", (160, 180, 255))
    return im, 55

# ---------------- local helpers for the motif posters ----------------
def otxt(d, x, y, s, t, col, stroke, sw=3, anchor="mm", cjk=False):
    """Outline text — the BO2 outline-toggle idea applied to type."""
    d.text((x, y), t, fill=col, font=font(s, cjk), anchor=anchor, stroke_width=sw, stroke_fill=stroke)

def petal(im, x, y, s, col, ang):
    """One sakura petal: ellipse on a tile, rotated, pasted."""
    s = int(round(s))
    p = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0))
    pd = ImageDraw.Draw(p)
    pd.ellipse([s * 0.2, 0, s * 1.8, s * 2], fill=col + (255,))
    p = p.rotate(ang, expand=True, resample=Image.BICUBIC)
    im.paste(p, (int(x - p.width / 2), int(y - p.height / 2)), p)

def star5(d, x, y, r, col, rot=-90):
    """Five-point star polygon (not the 4-point sparkle)."""
    pts = []
    for i in range(10):
        rr = r if i % 2 == 0 else r * 0.45
        a = math.radians(rot) + i * math.pi / 5
        pts.append((x + rr * math.cos(a), y + rr * math.sin(a)))
    d.polygon(pts, fill=col)

# ---------------- MOTIF POSTERS (18) — emblem-style, 14-24 layers each ----------------
def p312_bunny_mark():
    """BUNNY MARK — the logo mark as a poster: ring + bunny + heart cheek.
    Outline-toggle on every shape. Layers: bg 3 + ring 2 + ears 4 + face 2 + eyes 6 + heart 1 + nose 1 + whiskers 4 = 23."""
    im, d = _base((255, 214, 228), (255, 150, 190))
    rays(d, 300, 340, 16, (255, 236, 242), (255, 190, 212))
    # ring: fill + outline pass (outline toggle)
    disc(d, 300, 340, 210, (255, 255, 255), (208, 74, 124), 8)
    disc(d, 300, 340, 180, (255, 236, 242))
    # ears: outer + inner pink, each with an outline pass
    for sx in (-1, 1):
        ex = 300 + sx * 62
        d.ellipse([ex - 34, 150, ex + 34, 300], fill=(255, 255, 255), outline=(208, 74, 124), width=4)
        d.ellipse([ex - 16, 180, ex + 16, 290], fill=(255, 170, 200))
    # face
    d.ellipse([210, 260, 390, 440], fill=(255, 255, 255), outline=(208, 74, 124), width=4)
    # glossy eyes: white + pupil + highlight (the BO2 eye recipe)
    for sx in (-1, 1):
        ex = 300 + sx * 42
        d.ellipse([ex - 14, 320, ex + 14, 352], fill=(40, 30, 40))
        d.ellipse([ex - 5, 326, ex + 5, 336], fill=(255, 255, 255))
    # heart on the cheek (the mark) + nose + whiskers
    heart(d, 352, 392, 16, (208, 74, 124))
    d.polygon([(292, 372), (308, 372), (300, 382)], fill=(208, 74, 124))
    for sx in (-1, 1):
        for dy in (-6, 4):
            d.line([(300 + sx * 78, 380 + dy), (300 + sx * 118, 376 + dy)], fill=(208, 74, 124), width=3)
    band2(d, "DREAM GIRL", "the mark")
    border2(d, (208, 74, 124))
    return im, 23

def p313_star_buddy():
    """STAR BUDDY — friendly star mascot, after the BO2 guide (15 layers):
    glossy eyes, rosy cheeks, tiny warm smile. Layers: bg 3 + star 2 + eyes 8 + cheeks 2 + smile 1 + band 3 + frame 2 = 21."""
    im, d = _base((30, 60, 120), (12, 24, 54))
    rnd = random.Random(313)
    halftone(d, (0, 60, W, 320), 30, (255, 255, 255, 60), rnd, 1.0, 3.0)
    for (x, y, s) in [(80, 120, 9), (520, 110, 9), (80, 420, 8), (520, 430, 8)]:
        sparkle(d, x, y, s, (255, 226, 140))
    # big star body: fill + outline pass
    star5(d, 300, 360, 190, (255, 214, 120))
    d.line([(300, 170), (357, 305), (488, 320), (390, 410), (420, 530), (300, 460), (180, 530), (210, 410), (112, 320), (243, 305), (300, 170)], fill=(200, 140, 40), width=5, joint="curve")
    # glossy eyes (white + iris + pupil + highlight, each eye)
    for sx in (-1, 1):
        ex = 300 + sx * 58
        d.ellipse([ex - 26, 320, ex + 26, 372], fill=(255, 255, 255))
        d.ellipse([ex - 15, 330, ex + 15, 362], fill=(60, 40, 90))
        d.ellipse([ex - 8, 337, ex + 8, 355], fill=(10, 8, 12))
        d.ellipse([ex - 9, 330, ex + 1, 340], fill=(255, 255, 255))
    # rosy cheeks (transparency for depth) + tiny warm smile
    soft_ellipse(im, 300 - 88, 400, 22, 13, (255, 110, 145), 110)
    soft_ellipse(im, 300 + 88, 400, 22, 13, (255, 110, 145), 110)
    d = ImageDraw.Draw(im)
    d.arc([270, 380, 330, 430], 20, 160, fill=(120, 70, 40), width=5)
    band2(d, "STAR BUDDY", "say hi")
    border2(d, (255, 214, 120))
    return im, 21

def p314_buckle_face():
    """BUCKLE FACE — Janae's star buckle as a poster: belt + star face + studs.
    Layers: bg 3 + belt 2 + star 2 + eyes 4 + smile 1 + studs 12 + band 3 + frame 2 = 29."""
    im, d = _base((24, 24, 36), (10, 10, 18))
    hgrad(d, (24, 24, 36), (50, 40, 70), 0, W, 0, 560)
    # glow behind the star so the black field is not empty
    rgrad(d, 300, 365, 260, (90, 80, 120), (24, 24, 36))
    for (x, y, s) in [(80, 120, 9), (520, 120, 9), (80, 600, 8), (520, 600, 8)]:
        sparkle(d, x, y, s, (255, 255, 255))
    # belt band across the middle
    d.rectangle([0, 300, W, 430], fill=(16, 14, 22))
    d.rectangle([0, 300, W, 430], outline=(120, 110, 140), width=3)
    # studs along the belt
    for x in range(30, 580, 46):
        disc(d, x, 316, 7, (220, 220, 230))
        disc(d, x, 414, 7, (220, 220, 230))
    # big star face: fill + outline pass
    star5(d, 300, 365, 130, (235, 235, 240))
    d.line([(300, 235), (338, 335), (430, 345), (362, 405), (388, 495), (300, 445), (212, 495), (238, 405), (170, 345), (262, 335), (300, 235)], fill=(160, 160, 175), width=4, joint="curve")
    # star eyes + smile
    star5(d, 300 - 42, 350, 20, (30, 26, 36))
    star5(d, 300 + 42, 350, 20, (30, 26, 36))
    d.arc([275, 380, 325, 425], 20, 160, fill=(30, 26, 36), width=5)
    band2(d, "BUCKLE", "star face")
    border2(d, (220, 220, 230))
    return im, 29

def p315_boombox():
    """BOOMBOX II — layered speakers, arcs, antenna. Layers: bg 3 + box 2 + speakers 8 + buttons 6 + antenna 2 + arcs 3 + band 3 + frame 2 = 29."""
    im, d = _base((90, 30, 110), (30, 10, 44))
    rnd = random.Random(315)
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 60), rnd, 1.5, 4.0)
    # antenna: spline + tip (over-scaled past the top edge)
    spline(d, [(430, 240), (470, 140), (500, 30)], (220, 220, 230), 5)
    disc(d, 500, 28, 10, (255, 80, 90))
    # box: fill + outline pass
    d.rectangle([90, 300, 510, 540], fill=(40, 34, 52), outline=(255, 255, 255), width=5)
    d.rectangle([110, 320, 490, 520], outline=(140, 130, 160), width=2)
    # two speakers: ring + cone + centre, each
    for cx in (210, 390):
        disc(d, cx, 430, 72, (24, 20, 32), (255, 255, 255), 4)
        disc(d, cx, 430, 48, (70, 60, 90))
        disc(d, cx, 430, 18, (255, 80, 90))
    # tuner strip + buttons
    d.rectangle([130, 330, 470, 360], fill=(20, 18, 28))
    d.line([(150, 345), (450, 345)], fill=(80, 255, 220), width=4)
    for i in range(6):
        disc(d, 160 + i * 56, 500, 12, (255, 214, 120) if i % 2 == 0 else (255, 255, 255))
    # sound arcs hugging the top of the box (white only — no rainbow read)
    for r in (90, 120):
        d.arc([300 - r, 380 - r, 300 + r, 380 + r], 200, 340, fill=(255, 255, 255), width=5)
    band2(d, "BOOMBOX", "loud")
    border2(d, (255, 255, 255))
    return im, 29

def p316_cassette():
    """CASSETTE II — after the BO2 Retro Cassette guide (11 layers), taken further:
    striped label, two reels, tape window, screws. Layers: bg 3 + body 2 + label 3 + reels 8 + window 2 + screws 4 + band 3 + frame 2 = 27."""
    im, d = _base((255, 226, 140), (230, 160, 60))
    rnd = random.Random(316)
    noise(d, (0, 0, W, 714), (255, 255, 255, 70), rnd, 260)
    # body: fill + outline pass
    d.rounded_rectangle([80, 280, 520, 520], radius=18, fill=(32, 28, 44), outline=(255, 255, 255), width=5)
    # striped label
    d.rectangle([110, 310, 490, 380], fill=(255, 255, 255))
    for x in range(110, 490, 24):
        d.rectangle([x, 310, x + 12, 380], fill=(255, 120, 160))
    d.text((300, 345), "SIDE A", fill=(32, 28, 44), font=font(34), anchor="mm")
    # tape window + two reels with spokes
    d.rounded_rectangle([150, 400, 450, 490], radius=10, fill=(16, 14, 24), outline=(200, 200, 210), width=3)
    for cx in (230, 370):
        disc(d, cx, 445, 30, (240, 240, 245), (32, 28, 44), 3)
        for a in (0, 60, 120):
            x2 = cx + 22 * math.cos(math.radians(a))
            y2 = 445 + 22 * math.sin(math.radians(a))
            d.line([(cx, 445), (x2, y2)], fill=(32, 28, 44), width=4)
        disc(d, cx, 445, 8, (32, 28, 44))
    # screws in the corners
    for (x, y) in [(100, 300), (500, 300), (100, 500), (500, 500)]:
        disc(d, x, y, 8, (200, 200, 210))
    band2(d, "SIDE A", "mixtape")
    border2(d, (32, 28, 44))
    return im, 27

def p317_headphones():
    """HEADPHONES II — band, cups, notes. Layers: bg 3 + band 2 + cups 6 + notes 6 + band 3 + frame 2 = 22."""
    im, d = _base((40, 30, 90), (16, 12, 36))
    rnd = random.Random(317)
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 60), rnd, 1.5, 4.0)
    # band: thick arc, fill + outline pass
    d.arc([150, 120, 450, 420], 180, 360, fill=(255, 255, 255), width=26)
    d.arc([150, 120, 450, 420], 180, 360, fill=(255, 120, 160), width=14)
    # connectors from the band ends down to the cups (no floating cups)
    d.line([(165, 265), (165, 335)], fill=(255, 255, 255), width=20)
    d.line([(435, 265), (435, 335)], fill=(255, 255, 255), width=20)
    # cups: outer + inner + centre, each
    for cx in (165, 435):
        d.ellipse([cx - 52, 330, cx + 52, 470], fill=(32, 28, 44), outline=(255, 255, 255), width=5)
        d.ellipse([cx - 32, 360, cx + 32, 440], fill=(255, 120, 160))
        disc(d, cx, 400, 12, (255, 255, 255))
    # music notes with flags
    for (x, y, s) in [(300, 250, 26), (240, 180, 20), (370, 200, 22)]:
        d.ellipse([x - s * 0.5, y + s * 0.3, x + s * 0.2, y + s * 0.8], fill=(255, 214, 120))
        d.line([(x + s * 0.15, y + s * 0.5), (x + s * 0.15, y - s * 0.7)], fill=(255, 214, 120), width=4)
        d.polygon([(x + s * 0.15, y - s * 0.7), (x + s * 0.7, y - s * 0.45), (x + s * 0.15, y - s * 0.25)], fill=(255, 214, 120))
    band2(d, "TUNES", "on repeat")
    border2(d, (255, 255, 255))
    return im, 22

def p318_vinyl():
    """VINYL II — record, grooves, tonearm, label. Layers: bg 3 + record 2 + grooves 5 + label 2 + hole 1 + tonearm 2 + band 3 + frame 2 = 20."""
    im, d = _base((20, 20, 30), (8, 8, 14))
    rgrad(d, 300, 400, 320, (60, 50, 80), (20, 20, 30))
    # record: fill + outline pass
    disc(d, 300, 400, 210, (14, 12, 18), (200, 200, 210), 4)
    for r in (190, 165, 140, 115, 90):
        ring2(d, 300, 400, r, (70, 66, 80), 2)
    # label + centre hole
    disc(d, 300, 400, 70, (208, 74, 124))
    disc(d, 300, 400, 12, (255, 255, 255))
    # highlight arc (transparency for depth)
    d.arc([110, 210, 490, 590], 200, 300, fill=(255, 255, 255), width=8)
    # tonearm
    d.line([(520, 180), (360, 330)], fill=(220, 220, 230), width=8)
    disc(d, 520, 180, 16, (220, 220, 230))
    disc(d, 360, 330, 10, (255, 214, 120))
    band2(d, "33 RPM", "side a")
    border2(d, (200, 200, 210))
    return im, 20

def p319_sakura():
    """SAKURA II — spline branch, falling petals, JP text. Layers: bg 3 + branch 3 + petals 12 + JP 1 + band 3 + frame 2 = 24."""
    im, d = _base((255, 236, 242), (255, 190, 212))
    hgrad(d, (255, 236, 242), (255, 210, 226), 0, W, 0, 560)
    # branch: thick spline + thin spline + outline
    spline(d, [(40, 700), (180, 560), (330, 620), (480, 480), (580, 540)], (90, 60, 50), 12)
    spline(d, [(180, 560), (260, 470), (330, 500)], (90, 60, 50), 7)
    spline(d, [(330, 620), (400, 540), (470, 570)], (90, 60, 50), 7)
    # blossoms on the branch + falling petals
    rnd = random.Random(319)
    for (x, y) in [(180, 560), (260, 470), (330, 500), (400, 540), (480, 480), (330, 620)]:
        for a in range(5):
            ang = a * 72
            px = x + 16 * math.cos(math.radians(ang))
            py = y + 16 * math.sin(math.radians(ang))
            disc(d, int(px), int(py), 9, (255, 170, 200))
        disc(d, x, y, 7, (255, 220, 90))
    for _ in range(12):
        petal(im, rnd.uniform(40, 560), rnd.uniform(80, 640), rnd.uniform(14, 22), (255, 170, 200), rnd.uniform(0, 360))
    otxt(d, 300, 120, 44, "はなびら", (255, 255, 255), (208, 74, 124), 3, cjk=True)
    band2(d, "SAKURA", "falling petals")
    border2(d, (208, 74, 124))
    return im, 24

def p320_moon():
    """MOON II — big moon, negative-space crescent, clouds, skyline.
    Layers: bg 3 + moon 3 (disc + outline + bg-colour cut) + clouds 4 + skyline 6 + windows 8 + band 3 + frame 2 = 29."""
    im, d = _base((16, 20, 52), (6, 8, 22))
    rnd = random.Random(320)
    halftone(d, (0, 60, W, 300), 30, (255, 255, 255, 70), rnd, 1.0, 3.0)
    # moon: filled disc + outline, then a bg-coloured disc cuts the crescent (negative space)
    disc(d, 300, 220, 130, (245, 240, 220), (255, 255, 255), 4)
    neg_ellipse(d, 350, 180, 110, 110, (16, 20, 52))
    # spline clouds
    for (x, y, s) in [(120, 420, 60), (480, 460, 70), (300, 520, 55)]:
        spline_poly(d, [(x - s, y), (x - s * 0.5, y - s * 0.5), (x + s * 0.4, y - s * 0.55),
                        (x + s, y), (x + s * 0.6, y + s * 0.4), (x - s * 0.6, y + s * 0.4)], (40, 48, 90))
    # skyline: buildings with lit windows
    for (x, w, h) in [(40, 90, 180), (150, 70, 240), (240, 100, 150), (360, 80, 220), (460, 90, 170)]:
        d.rectangle([x, 714 - h, x + w, 714], fill=(10, 12, 28), outline=(90, 100, 140), width=2)
        for wy in range(714 - h + 20, 700, 36):
            for wx in range(x + 14, x + w - 14, 26):
                if rnd.random() < 0.5:
                    d.rectangle([wx, wy, wx + 12, wy + 16], fill=(255, 214, 120))
    band2(d, "NIGHT", "3 a.m.")
    border2(d, (255, 255, 255))
    return im, 29

def p321_dusk():
    """DUSK II — layered gradients, sun, town lights. Layers: bg 5 + sun 3 + buildings 8 + windows 10 + band 3 + frame 2 = 31."""
    im, d = _base((255, 170, 110), (90, 60, 120))
    hgrad(d, (255, 170, 110), (255, 120, 140), 0, W, 0, 400)
    rgrad(d, 300, 480, 200, (255, 220, 140), (255, 170, 110))
    disc(d, 300, 480, 64, (255, 236, 180), (255, 255, 255), 3)
    # buildings, near to far: darker in front (transparency for depth)
    for (x, w, h, col) in [(0, 110, 200, (70, 50, 90)), (120, 90, 280, (50, 36, 70)),
                           (220, 120, 180, (70, 50, 90)), (350, 100, 260, (50, 36, 70)), (460, 140, 210, (70, 50, 90))]:
        d.rectangle([x, 714 - h, x + w, 714], fill=col)
    rnd = random.Random(321)
    for _ in range(10):
        x, y = rnd.uniform(30, 560), rnd.uniform(460, 680)
        d.rectangle([x, y, x + 12, y + 16], fill=(255, 214, 120))
    soft_ellipse(im, 300, 714, 300, 30, (255, 150, 100), 60)
    band2(ImageDraw.Draw(im), "DUSK", "town lights")
    border2(ImageDraw.Draw(im), (255, 255, 255))
    return im, 31

def p322_sunrise():
    """SUNRISE II — layered gradients, sun, rays, birds. Layers: bg 5 + sun 3 + rays 12 + birds 3 + band 3 + frame 2 = 28."""
    im, d = _base((255, 220, 150), (255, 140, 120))
    vgrad(d, (255, 200, 130), (255, 150, 130), 0, 500)
    hgrad(d, (255, 210, 140), (255, 170, 130), 0, W, 0, 500)
    rays(d, 300, 480, 12, (255, 236, 180), (255, 200, 140))
    rgrad(d, 300, 480, 150, (255, 244, 200), (255, 200, 140))
    disc(d, 300, 480, 70, (255, 244, 200), (255, 255, 255), 3)
    for (x, y, s) in [(150, 180, 16), (240, 140, 13), (420, 170, 15)]:
        d.arc([x - s, y - s, x + s, y + s], 200, 340, fill=(90, 60, 60), width=4)
    band2(d, "SUNRISE", "morning")
    border2(d, (255, 255, 255))
    return im, 28

def p323_diary():
    """DIARY II — open spread, washi tape, writing lines, heart.
    Layers: bg 3 + spread 3 + lines 8 + tape 3 + heart 1 + pen 2 + band 3 + frame 2 = 25."""
    im, d = _base((255, 236, 242), (255, 200, 220))
    rnd = random.Random(323)
    halftone(d, (0, 560, W, 714), 26, (208, 74, 124, 70), rnd, 1.5, 4.0)
    # open spread: two pages + centre fold + outline pass
    d.polygon([(70, 200), (300, 170), (300, 560), (70, 590)], fill=(255, 255, 255), outline=(180, 140, 150), width=3)
    d.polygon([(530, 200), (300, 170), (300, 560), (530, 590)], fill=(250, 244, 248), outline=(180, 140, 150), width=3)
    d.line([(300, 170), (300, 560)], fill=(180, 140, 150), width=3)
    # writing lines on both pages
    for y in range(240, 540, 42):
        d.line([(100, y), (280, y - 8)], fill=(150, 130, 150), width=2)
        d.line([(320, y - 8), (500, y)], fill=(150, 130, 150), width=2)
    # washi tape strips (striped, over-scaled past the page edge)
    for (x, y, ang) in [(90, 190, -8), (480, 580, 10)]:
        tape = Image.new("RGBA", (150, 34), (0, 0, 0, 0))
        td = ImageDraw.Draw(tape)
        td.rectangle([0, 0, 150, 34], fill=(255, 170, 200, 220))
        for tx in range(0, 150, 16):
            td.rectangle([tx, 0, tx + 8, 34], fill=(255, 255, 255, 220))
        tape = tape.rotate(ang, expand=True, resample=Image.BICUBIC)
        im.paste(tape, (x, y), tape)
    heart(d, 300, 620, 18, (208, 74, 124))
    band2(d, "DEAR DIARY", "page two")
    border2(d, (208, 74, 124))
    return im, 25

def p324_choker():
    """CHOKER II — stacked bands, bat wings, chain, heart pendant.
    Layers: bg 3 + bands 6 + wings 4 + chain 4 + heart 1 + studs 6 + band 3 + frame 2 = 29."""
    im, d = _base((24, 18, 34), (10, 8, 16))
    rnd = random.Random(324)
    halftone(d, (0, 60, W, 300), 30, (255, 255, 255, 60), rnd, 1.0, 3.0)
    # three stacked bands, each fill + outline pass
    for i, y in enumerate((250, 330, 410)):
        col = (20, 18, 26) if i % 2 == 0 else (40, 32, 48)
        d.rectangle([80, y, 520, y + 44], fill=col, outline=(255, 120, 170), width=3)
        for x in range(110, 510, 40):
            disc(d, x, y + 22, 5, (220, 220, 230))
    # bat wings: spline polys + pink outline pass
    for sx in (-1, 1):
        wx = 300 + sx * 150
        wing = [(wx, 300), (wx + sx * 90, 250), (wx + sx * 70, 300), (wx + sx * 110, 310),
                (wx + sx * 60, 340), (wx + sx * 80, 360), (wx, 340)]
        spline_poly(d, wing, (64, 52, 84))
        spline_outline_pts = wing
        d.line(catmull(wing) + [catmull(wing)[0]], fill=(255, 120, 170), width=4, joint="curve")
    # chain + heart pendant
    d.line([(300, 454), (300, 540)], fill=(220, 220, 230), width=4)
    for y in range(460, 540, 16):
        ring2(d, 300, y, 7, (220, 220, 230), 2)
    heart(d, 300, 580, 26, (255, 90, 130))
    band2(d, "CHOKER", "stacked")
    border2(d, (255, 120, 170))
    return im, 29

def p325_platforms():
    """PLATFORMS II — two boots, criss-cross laces, stars. Layers: bg 3 + boots 6 + soles 2 + laces 8 + stars 3 + band 3 + frame 2 = 27."""
    im, d = _base((90, 60, 130), (40, 26, 60))
    rnd = random.Random(325)
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 60), rnd, 1.5, 4.0)
    for sx in (-1, 1):
        bx = 300 + sx * 110
        # boot: shaft + foot + chunky sole, fill + outline pass
        boot = [(bx - 55, 240), (bx + 55, 240), (bx + 58, 480), (bx + 95, 520),
                (bx + 95, 580), (bx - 70, 580), (bx - 58, 480)]
        spline_poly(d, boot, (18, 14, 22))
        d.line(catmull(boot) + [catmull(boot)[0]], fill=(255, 255, 255), width=3, joint="curve")
        d.rectangle([bx - 70, 560, bx + 95, 592], fill=(40, 34, 52))
        # criss-cross laces
        for i in range(5):
            y = 280 + i * 40
            d.line([(bx - 34, y), (bx + 34, y + 28)], fill=(255, 255, 255), width=4)
            d.line([(bx + 34, y), (bx - 34, y + 28)], fill=(255, 255, 255), width=4)
    for (x, y, s) in [(90, 150, 11), (510, 140, 11), (300, 110, 9)]:
        star(d, x, y, s, (255, 214, 120))
    band2(d, "PLATFORMS", "tall")
    border2(d, (255, 255, 255))
    return im, 27

def p326_mirror():
    """MIRROR II — ornate frame, scallops, radial glass, moon reflection.
    Layers: bg 3 + frame 3 + scallops 10 + glass 1 + moon 2 + stars 4 + band 3 + frame 2 = 28."""
    im, d = _base((30, 24, 54), (12, 10, 22))
    # frame: outer ellipse + ring + inner hairline
    d.ellipse([90, 110, 510, 640], fill=(60, 48, 80), outline=(255, 214, 120), width=6)
    d.ellipse([110, 130, 490, 620], outline=(255, 214, 120), width=2)
    # scallops around the frame
    for a in range(0, 360, 24):
        ax = 300 + 210 * math.cos(math.radians(a))
        ay = 375 + 265 * math.sin(math.radians(a))
        disc(d, int(ax), int(ay), 12, (255, 214, 120))
    # glass: radial gradient clipped to the oval (drawn on a layer, masked)
    glass = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glass)
    for r in range(260, 0, -6):
        k = r / 260
        col = tuple(int(a * (1 - k) + b * k) for a, b in zip((150, 120, 190), (60, 48, 90)))
        gd.ellipse([300 - r, 375 - int(r * 1.26), 300 + r, 375 + int(r * 1.26)], fill=col + (255,))
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse([110, 130, 490, 620], fill=255)
    im.paste(glass, (0, 0), mask)
    moon(ImageDraw.Draw(im), 370, 300, 68, (245, 240, 220), (150, 120, 190))
    for (x, y, s) in [(220, 300, 8), (260, 420, 7), (400, 420, 8)]:
        sparkle(ImageDraw.Draw(im), x, y, s, (255, 255, 255))
    band2(ImageDraw.Draw(im), "MIRROR", "guardian")
    border2(ImageDraw.Draw(im), (255, 214, 120))
    return im, 28

def p327_title_card():
    """TITLE CARD II — rays, halftone, outline EN + JP, double frame.
    Layers: bg 3 + rays 12 + halftone 1 + EN 2 + JP 2 + band 0 (title IS the poster) + frame 2 = 22."""
    im, d = _base((255, 214, 228), (255, 150, 190))
    rays(d, 300, 380, 16, (255, 236, 242), (255, 190, 212))
    rnd = random.Random(327)
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 80), rnd, 1.5, 4.5)
    otxt(d, 300, 300, 84, "DREAM GIRL", (255, 255, 255), (208, 74, 124), 5)
    otxt(d, 300, 420, 64, "ドリームガール", (208, 74, 124), (255, 255, 255), 4, cjk=True)
    star(d, 90, 300, 16, (255, 214, 120))
    star(d, 510, 300, 16, (255, 214, 120))
    star(d, 90, 420, 12, (255, 255, 255))
    star(d, 510, 420, 12, (255, 255, 255))
    border2(d, (208, 74, 124))
    return im, 22

def p328_logo_lockup():
    """LOGO LOCKUP II — bunny mark + DREAM GIRL + JP. Layers: bg 3 + mark 10 + EN 2 + JP 2 + stars 4 + band 3 + frame 2 = 26."""
    im, d = _base((255, 236, 242), (255, 190, 212))
    # small bunny mark: ring + ears + face + heart
    disc(d, 300, 250, 110, (255, 255, 255), (208, 74, 124), 6)
    for sx in (-1, 1):
        ex = 300 + sx * 34
        d.ellipse([ex - 18, 160, ex + 18, 240], fill=(255, 255, 255), outline=(208, 74, 124), width=3)
        d.ellipse([ex - 8, 180, ex + 8, 235], fill=(255, 170, 200))
    d.ellipse([255, 210, 345, 300], fill=(255, 255, 255), outline=(208, 74, 124), width=3)
    for sx in (-1, 1):
        d.ellipse([300 + sx * 22 - 7, 240, 300 + sx * 22 + 7, 256], fill=(40, 30, 40))
    heart(d, 332, 272, 9, (208, 74, 124))
    otxt(d, 300, 430, 62, "DREAM GIRL", (255, 255, 255), (208, 74, 124), 4)
    otxt(d, 300, 510, 48, "ドリームガール", (208, 74, 124), (255, 255, 255), 3, cjk=True)
    for (x, y, s) in [(90, 430, 12), (510, 430, 12), (90, 510, 10), (510, 510, 10)]:
        star(d, x, y, s, (255, 214, 120))
    band2(d, "DREAM GIRL", "the lockup")
    border2(d, (208, 74, 124))
    return im, 26

def p329_quickie():
    """QUICKIE II — neon sign: glow rings + outline text + double border.
    Layers: bg 3 + glow 2 + sign 2 + text 2 + stars 3 + band 3 + frame 2 = 17."""
    im, d = _base((16, 20, 40), (8, 8, 18))
    rnd = random.Random(329)
    halftone(d, (0, 60, W, 300), 30, (255, 255, 255, 60), rnd, 1.0, 3.0)
    # glow behind the sign (transparency for depth)
    soft_ellipse(im, 300, 360, 260, 150, (255, 80, 120), 70)
    d = ImageDraw.Draw(im)
    # sign: rounded rect fill + glow outline pass
    d.rounded_rectangle([70, 260, 530, 460], radius=24, fill=(24, 18, 34), outline=(255, 80, 120), width=6)
    d.rounded_rectangle([86, 276, 514, 444], radius=18, outline=(255, 180, 200), width=2)
    otxt(d, 300, 330, 58, "QUICKIE", (255, 255, 255), (255, 80, 120), 4)
    otxt(d, 300, 410, 34, "OPEN 24 HRS", (255, 214, 120), (255, 80, 120), 3)
    for (x, y, s) in [(100, 200, 10), (500, 200, 10), (300, 540, 9)]:
        sparkle(d, x, y, s, (255, 214, 120))
    band2(d, "QUICKIE", "open 24 hrs")
    border2(d, (255, 80, 120))
    return im, 17

# ---------------- registry + main ----------------
POSTERS = [
    ("poster_v3_00", "TAMMY — night diary", 300, p300_tammy_night, "many-layers + outside-in"),
    ("poster_v3_01", "TAMMY — spotlight", 301, p301_tammy_spotlight, "over-scaling (rays past the edge)"),
    ("poster_v3_02", "TAMMY — rainy day", 302, p302_tammy_rain, "transparency for depth (rain, puddle)"),
    ("poster_v3_03", "VALERIE — moonlight", 303, p303_valerie_moonlight, "over-scaling (giant moon, cut by edge) + negative space (crescent)"),
    ("poster_v3_04", "VALERIE — red stage", 304, p304_valerie_stage, "transparency for depth (spotlight cone)"),
    ("poster_v3_05", "VALERIE — mirror", 305, p305_valerie_mirror, "many-layers (scalloped frame)"),
    ("poster_v3_06", "JAE — gold rush", 306, p306_janae_gold, "many-layers + outside-in"),
    ("poster_v3_07", "JAE — neon night", 307, p307_janae_neon, "outline-toggle (neon frame)"),
    ("poster_v3_08", "JAE — close-up", 308, p308_janae_closeup, "over-scaling (figure cropped past the edge)"),
    ("poster_v3_09", "QUEZADA — nigi blue", 309, p309_quezada_nigi, "transparency for depth (spirit glows)"),
    ("poster_v3_10", "QUEZADA — ara red", 310, p310_quezada_ara, "transparency for depth (spirit glows)"),
    ("poster_v3_11", "QUEZADA — guardian", 311, p311_quezada_guardian, "many-layers + outside-in"),
    ("poster_v3_12", "BUNNY MARK", 312, p312_bunny_mark, "outline-toggle (every shape filled + outlined)"),
    ("poster_v3_13", "STAR BUDDY", 313, p313_star_buddy, "BO2 guide method (glossy eyes, rosy cheeks)"),
    ("poster_v3_14", "BUCKLE FACE", 314, p314_buckle_face, "outline-toggle + many-layers (studs)"),
    ("poster_v3_15", "BOOMBOX II", 315, p315_boombox, "many-layers (speakers, buttons, arcs)"),
    ("poster_v3_16", "CASSETTE II", 316, p316_cassette, "BO2 Retro Cassette method, taken further"),
    ("poster_v3_17", "HEADPHONES II", 317, p317_headphones, "outline-toggle (band + cups)"),
    ("poster_v3_18", "VINYL II", 318, p318_vinyl, "many-layers (grooves, tonearm)"),
    ("poster_v3_19", "SAKURA II", 319, p319_sakura, "many-layers (branch + 12 petals)"),
    ("poster_v3_20", "MOON II", 320, p320_moon, "negative space (crescent cut) + many-layers"),
    ("poster_v3_21", "DUSK II", 321, p321_dusk, "transparency for depth (layered dusk)"),
    ("poster_v3_22", "SUNRISE II", 322, p322_sunrise, "over-scaling (rays past the edge)"),
    ("poster_v3_23", "DIARY II", 323, p323_diary, "over-scaling (washi tape past the page)"),
    ("poster_v3_24", "CHOKER II", 324, p324_choker, "outline-toggle (bands + wings)"),
    ("poster_v3_25", "PLATFORMS II", 325, p325_platforms, "outline-toggle (boot silhouettes)"),
    ("poster_v3_26", "MIRROR II", 326, p326_mirror, "many-layers (scallops, clipped glass)"),
    ("poster_v3_27", "TITLE CARD II", 327, p327_title_card, "outline-toggle (type) + over-scaling (rays)"),
    ("poster_v3_28", "LOGO LOCKUP II", 328, p328_logo_lockup, "outline-toggle (mark + type)"),
    ("poster_v3_29", "QUICKIE II", 329, p329_quickie, "transparency for depth (neon glow) + outline-toggle"),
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
    sheet.save(os.path.join(OUT, "contact-sheet-v3.jpg"), quality=88)
    print("contact-sheet-v3.jpg", os.path.getsize(os.path.join(OUT, "contact-sheet-v3.jpg")), "bytes")
