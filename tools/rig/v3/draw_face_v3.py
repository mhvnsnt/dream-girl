#!/usr/bin/env python3
"""Tammy v3 FACE ART: clean, resolution-independent anime line work for the 3D rig's 2D face.

Why: v2 printed the owner's 250x370 kit crops upscaled 3.2x - blocky, jagged liner and a smeared
nose. v3 re-draws every face feature as VECTOR shapes (cubic Beziers -> variable-width tapered
strokes, filled shapes), rendered 3x supersampled and Lanczos-downsampled at 8 texels per kit px
(2.5x v2's density), so lines stay smooth in a 1080p close-up.

Design source (hand-measured, nothing generated): the V4 sheet of record face
(designs/media-generation-tammy-character-sheet-v4-0-...webp) - very large round glossy grey eyes,
heavy black upper liner with an outer wing and lash tufts, lower lash line, crease, straight thick
dark brows, small nose with a rounded highlighted tip + septum ring (CAST nose ruling), cheek blush
hatching, cross tattoo + face gems on her RIGHT (screen-left). Mouths stay the OWNER's kit drawings
(rig/tammy-3d/textures/mouths.png), copied unchanged — except the CLOSED cell, vector-redrawn
from the V4 lips by K05 (Kumo 15-vertex mouth: the kit's CLOSED art filled only ~48% of its
cell, so it rendered as a thin flat line; V4's lips are full and plump).
Layout = the v2 atlas convention (kit-head px; screen-left eye drawn, the other mirrored by the shader).

Run: python3 tools/rig/v3/draw_face_v3.py   -> rig/tammy-3d/textures-v3/*.png + face_atlas.json
"""
import json
import math
import os
import shutil

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
SRC = os.path.join(REPO, "rig/tammy-3d/textures")
OUT = os.path.join(REPO, "rig/tammy-3d/textures-v3")
os.makedirs(OUT, exist_ok=True)
TX = 8.0          # texels per kit px (final)
SS = 3            # supersampling
A = json.load(open(os.path.join(SRC, "face_atlas.json")))
INK = (22, 14, 16, 255)          # liner / lash black (warm)
BROWN = (92, 52, 40, 255)        # crease / lower-lid line
BROW = (34, 20, 16, 255)


def bez(p0, p1, p2, p3, n=64):
    t = np.linspace(0, 1, n)[:, None]
    p0, p1, p2, p3 = (np.array(p, float) for p in (p0, p1, p2, p3))
    return (1 - t) ** 3 * p0 + 3 * (1 - t) ** 2 * t * p1 + 3 * (1 - t) * t * t * p2 + t ** 3 * p3


def stroke(pts, w_fn):
    """variable-width tapered stroke polygon around a centre line (kit px). w_fn(s in 0..1) -> width"""
    pts = np.asarray(pts, float)
    n = len(pts)
    T = np.gradient(pts, axis=0)
    T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9
    N = np.stack([-T[:, 1], T[:, 0]], 1)
    s = np.linspace(0, 1, n)
    w = np.array([w_fn(x) for x in s])[:, None] / 2
    return np.concatenate([pts + N * w, (pts - N * w)[::-1]])


class Canvas:
    def __init__(self, w_px, h_px):
        self.k = TX * SS
        self.im = Image.new("RGBA", (int(round(w_px * self.k)), int(round(h_px * self.k))), (0, 0, 0, 0))
        self.d = ImageDraw.Draw(self.im)
        self.o = (0.0, 0.0)

    def at(self, ox, oy):
        self.o = (ox, oy)

    def P(self, pts):
        return [((x + self.o[0]) * self.k, (y + self.o[1]) * self.k) for x, y in np.asarray(pts, float)]

    def poly(self, pts, fill):
        self.d.polygon(self.P(pts), fill=fill)

    def line(self, pts, w_fn, fill):
        self.poly(stroke(pts, w_fn), fill)

    def ellipse(self, cx, cy, rx, ry, fill=None, outline=None, width=0.0):
        a = self.P([(cx - rx, cy - ry), (cx + rx, cy + ry)])
        self.d.ellipse([*a[0], *a[1]], fill=fill, outline=outline, width=int(round(width * self.k)) if width else 0)

    def layer(self):
        """a blank same-size layer (for blur / masks)"""
        c = Canvas.__new__(Canvas)
        c.k, c.o = self.k, self.o
        c.im = Image.new("RGBA", self.im.size, (0, 0, 0, 0))
        c.d = ImageDraw.Draw(c.im)
        return c

    def flat(self, rgb):
        a = np.array(self.im)
        a[..., :3] = rgb
        self.im = Image.fromarray(a, "RGBA")
        return self

    def save(self, name):
        w, h = self.im.size
        out = self.im.resize((w // SS, h // SS), Image.LANCZOS)
        out.save(os.path.join(OUT, name), optimize=True)
        return out.size


# ===================================================================== EYES
EY = A["eyes"]
CW, CH = EY["cell_px"]                         # 83.75 x 60 kit px per cell
STATES = EY["states"]                          # OPEN HALF CLOSED HAPPY SURPRISED WINK
# lids (screen-left eye: outer corner at -x; y down; cell centre = eye centre)
LIDS = {
    "OPEN":      (((-27, -3), (-20, -21), (10, -24), (24, -4)), ((-24, 3), (-14, 16), (10, 15), (23, 5))),
    "HALF":      (((-27, 0), (-19, -8), (9, -11), (24, -1)), ((-24, 3), (-14, 16), (10, 15), (23, 5))),
    "SURPRISED": (((-28, -4), (-20, -24), (11, -28), (25, -5)), ((-25, 4), (-15, 19), (11, 18), (24, 6))),
}
CLOSED_CURVE = ((-28, 2), (-16, 10), (10, 10), (24, 3))
HAPPY_CURVE = ((-27, 6), (-16, -9), (10, -9), (23, 5))
IRIS_C = (-0.5, -2.0)                          # iris centre offset from the eye centre (kit px)
IRIS_R = 15.5


def eye_cell(white, line, state, ox, oy):
    white.at(ox, oy)
    line.at(ox, oy)
    if state in LIDS:
        up, lo = LIDS[state]
        U = bez(*up)
        Lo = bez(*lo)
        # sclera aperture: closed shape upper lid -> inner corner -> lower lid (reversed)
        white.poly(np.concatenate([U, Lo[::-1]]), (255, 255, 255, 255))
        # upper-lid shadow on the white + iris (anime standard: the lid casts a soft band)
        sh = line.layer()
        sh.poly(np.concatenate([U, (U + np.array([0, 5.5]))[::-1]]), (60, 40, 70, 120))
        sh.im = sh.im.filter(ImageFilter.GaussianBlur(1.6 * line.k))
        sh.flat((60, 40, 70))
        m = white.layer()
        m.poly(np.concatenate([U, Lo[::-1]]), (255, 255, 255, 255))
        a = np.array(sh.im)
        a[..., 3] = (a[..., 3].astype(np.float32) * (np.array(m.im)[..., 3] / 255.0)).astype(np.uint8)
        line.im.alpha_composite(Image.fromarray(a))
        # heavy upper liner: thick at the outer half, thin at the inner corner, outer wing
        line.line(U, lambda s: 1.0 + 5.4 * (1 - s) ** 0.8 * math.sin(math.pi * min(1, s * 0.9 + 0.12)) ** 0.5, INK)
        o = np.array(up[0], float)
        wing = bez(o + (2, 0.5), o + (-3, -1.5), o + (-6, -4.5), o + (-9.5, -8.5), 24)
        line.line(wing, lambda s: 3.6 * (1 - s) ** 1.1 + 0.2, INK)
        # lash tufts along the outer upper lid
        for s0, ln, ang in ((0.03, 8.0, 196), (0.10, 9.5, 208), (0.18, 9.0, 220), (0.27, 7.5, 234), (0.37, 5.5, 248), (0.50, 3.5, 262)):
            p = U[int(s0 * (len(U) - 1))]
            a_ = math.radians(ang)
            d = np.array([math.cos(a_), math.sin(a_)])
            tuft = bez(p, p + d * ln * 0.35, p + d * ln * 0.7 + (0, -0.6), p + d * ln, 16)
            line.line(tuft, lambda s: 2.8 * (1 - s) ** 1.2 + 0.1, INK)
        # lid crease (thin brown, follows the lid)
        if state != "HALF":
            cr = bez(np.array(up[0]) + (6, -4), np.array(up[1]) + (1, -5), np.array(up[2]) + (0, -4.5), np.array(up[3]) + (-5, -5), 40)
            line.line(cr, lambda s: 0.9 * math.sin(math.pi * s) ** 0.6 + 0.05, BROWN)
        # lower lash line: outer 3/4, thin, + 3 tiny lower lashes
        LL = Lo[: int(len(Lo) * 0.78)]
        line.line(LL, lambda s: 0.25 + 1.3 * math.sin(math.pi * (0.15 + 0.85 * s)) ** 0.8 * (1 - 0.5 * s), (60, 34, 32, 255))
        for s0 in (0.12, 0.22, 0.32):
            p = Lo[int(s0 * (len(Lo) - 1))]
            tick = bez(p, p + (-0.8, 1.2), p + (-1.6, 2.4), p + (-2.6, 3.4), 10)
            line.line(tick, lambda s: 1.0 * (1 - s) + 0.05, (60, 34, 32, 255))
        # inner-corner tear duct accent
        ic = np.array(up[3], float)
        line.ellipse(ic[0] - 0.8, ic[1] + 1.6, 1.0, 0.8, fill=(200, 120, 120, 200))
    else:
        C = bez(*(CLOSED_CURVE if state in ("CLOSED", "WINK") else HAPPY_CURVE))
        line.line(C, lambda s: 0.6 + 3.8 * (1 - s) ** 0.8 * math.sin(math.pi * min(1, s * 0.9 + 0.12)) ** 0.5, INK)
        o = C[0]
        if state in ("CLOSED", "WINK"):
            for s0, ln, ang in ((0.06, 6.5, 150), (0.16, 6.0, 135), (0.27, 4.5, 120)):
                p = C[int(s0 * (len(C) - 1))]
                a_ = math.radians(ang)
                d = np.array([math.cos(a_), math.sin(a_)])
                line.line(bez(p, p + d * ln * 0.35, p + d * ln * 0.7, p + d * ln, 12), lambda s: 1.8 * (1 - s) + 0.1, INK)
            wing = bez(o + (2, 0), o + (-3, -0.5), o + (-6, -2), o + (-9, -4.5), 16)
        else:
            wing = bez(o + (2, -1), o + (-2, 0.5), o + (-4.5, 2.0), o + (-7.5, 3.5), 16)
        line.line(wing, lambda s: 3.0 * (1 - s) + 0.2, INK)


white = Canvas(CW * 3, CH * 2)
line = Canvas(CW * 3, CH * 2)
for i, st in enumerate(STATES):
    eye_cell(white, line, st, (i % 3) * CW + CW / 2, (i // 3) * CH + CH / 2)
white.save("eye_white.png")
line.save("eye_line.png")

# ---- iris (V4: large, glossy grey, dark limbal ring, pupil, two sparkle highlights)
IC = IRIS_R * 2.3
ir = Canvas(IC, IC)
ir.at(IC / 2, IC / 2)
k = ir.k
n = ir.im.size[0]
yy, xx = np.mgrid[0:n, 0:n].astype(np.float32)
cx = cy = n / 2
rx, ry = IRIS_R * k, IRIS_R * 1.08 * k
r = np.sqrt(((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2)
v = np.clip((yy - (cy - ry)) / (2 * ry), 0, 1)                 # 0 top .. 1 bottom
top, bot = np.array([46, 44, 52.0]), np.array([168, 170, 180.0])
col = top[None, None, :] * (1 - v[..., None] ** 1.3) + bot[None, None, :] * v[..., None] ** 1.3
ang = np.arctan2(yy - cy, xx - cx)
col *= (0.94 + 0.06 * np.sin(ang * 23.0))[..., None] * np.clip(0.85 + 0.25 * r, 0, 1.1)[..., None]   # radial fibres
ring = np.clip((r - 0.82) / 0.12, 0, 1)
col = col * (1 - ring[..., None]) + np.array([24, 22, 28.0]) * ring[..., None]
glow = np.exp(-(((xx - cx) / rx) ** 2 + ((yy - (cy + 0.45 * ry)) / (0.35 * ry)) ** 2) * 2.0)
col = col + (np.array([196, 200, 214.0]) - col) * (0.30 * glow)[..., None]
alpha = np.clip((1.0 - r) * rx / 1.2, 0, 1)
img = np.dstack([np.clip(col, 0, 255), alpha * 255]).astype(np.uint8)
ir.im = Image.fromarray(img, "RGBA")
ir.d = ImageDraw.Draw(ir.im)
ir.ellipse(0, -0.8, 5.2, 5.8, fill=(14, 12, 16, 255))                       # pupil
ir.ellipse(-4.6, -5.8, 3.9, 3.2, fill=(255, 255, 255, 255))                 # main sparkle
ir.ellipse(4.6, 4.2, 1.7, 1.5, fill=(255, 255, 255, 240))                   # small sparkle
ir.ellipse(-1.0, 6.6, 0.9, 0.9, fill=(255, 255, 255, 200))
ir.save("iris.png")

# ===================================================================== BROWS (V4: straight, thick, dark; tapered tail)
BR = A["brows"]
BW, BH = BR["cell_px"]
BROWS = {"NEUTRAL": ((20, 3.0), (8, -1.5), (-12, -2.5), (-26, 1.5)),
         "CONFIDENT": ((20, 6.0), (8, -0.5), (-12, -4.5), (-26, 0.0)),
         "RAISED": ((20, -1.0), (8, -7.5), (-12, -8.0), (-26, -2.0))}
bc = Canvas(BW * 3, BH)
for i, st in enumerate(BR["states"]):
    bc.at(i * BW + BW / 2, BH / 2)
    Cb = bez(*BROWS[st])
    bc.line(Cb, lambda s: 5.4 * (1 - s) ** 0.5 + 0.6 if s < 0.97 else 0.6, BROW)
    # squared inner end (V4)
    p0 = np.array(BROWS[st][0], float)
    bc.ellipse(p0[0] - 0.6, p0[1], 1.4, 2.95, fill=BROW)
bc.save("brows.png")

# ===================================================================== NOSE (V4 + CAST nose ruling: small, rounded tip, septum ring)
NB = A["nose"]["box_px"]
NWd, NHt = NB[2] - NB[0], NB[3] - NB[1]
nc = Canvas(NWd, NHt)
nc.at(NWd / 2, NHt / 2 - 2)
sh = nc.layer()
sh.poly(stroke(bez((-2.5, -15), (-4.5, -8), (-6.0, -1), (-6.5, 4), 30), lambda s: 0.3 + 1.6 * math.sin(math.pi * s)), (120, 70, 55, 80))
sh.im = sh.im.filter(ImageFilter.GaussianBlur(1.3 * nc.k))
sh.flat((120, 70, 55))
nc.im.alpha_composite(sh.im)
NOSTRIL = (88, 46, 38, 255)
nc.line(bez((-8.5, 5.5), (-7.5, 8.5), (-5.0, 9.0), (-2.5, 8.2), 24), lambda s: 0.3 + 1.3 * math.sin(math.pi * s), NOSTRIL)
nc.line(bez((8.5, 5.5), (7.5, 8.5), (5.0, 9.0), (2.5, 8.2), 24), lambda s: 0.3 + 1.3 * math.sin(math.pi * s), NOSTRIL)
nc.line(bez((-3.0, 8.6), (-1.0, 9.6), (1.0, 9.6), (3.0, 8.6), 16), lambda s: 0.2 + 0.7 * math.sin(math.pi * s), (120, 64, 52, 200))
nc.ellipse(0.8, 2.6, 1.5, 1.1, fill=(255, 246, 236, 235))                  # tip highlight
SILV, SILD = (226, 230, 238, 255), (90, 94, 106, 255)
ring = bez((-3.6, 9.2), (-3.9, 14.8), (3.9, 14.8), (3.6, 9.2), 40)          # septum hoop (lower half shows)
nc.line(ring, lambda s: 1.45, SILD)
nc.line(ring, lambda s: 0.8, SILV)
nc.ellipse(0, 13.4, 1.0, 1.0, fill=SILV, outline=SILD, width=0.3)
nc.ellipse(7.6, 4.0, 1.2, 1.2, fill=SILV, outline=SILD, width=0.35)        # nostril stud (kit)
nc.save("nose.png")

# ===================================================================== MARKS (blush hatching, cross tattoo, face gems)
mk = Canvas(250, 370)
bl = mk.layer()
pink = (222, 104, 116)
for cxx in (76, 174):
    bl.ellipse(cxx, 182, 25, 11, fill=pink + (130,))
bl.ellipse(125, 178, 15, 6, fill=pink + (70,))                               # igari across the nose bridge
bl.im = bl.im.filter(ImageFilter.GaussianBlur(6 * mk.k))
bl.flat(pink)
hl = bl.layer()
# K14: the v3 hatch was 5 perfectly parallel lines (even 5.5 px spacing, identical lean) — it
# read as printed rules, not V4's hand-drawn hatching. Jitter each line's spacing, lean and
# length (deterministic table, same ink) so the blush reads hand-hatched.
for cxx in (76, 174):
    for j, (_dx, _lean, _len) in enumerate(((-0.7, 1.1, 0.0), (0.9, 2.0, -1.5), (-0.4, 1.5, 0.5), (0.7, 1.2, -1.0), (-0.9, 1.8, 0.0))):
        x0 = cxx - 12 + j * 5.5 + _dx
        hl.line(bez((x0, 189), (x0 + _lean * 0.5, 185), (x0 + _lean, 181), (x0 + _lean * 1.5, 177 + _len), 12), lambda s: 0.25 + 0.85 * math.sin(math.pi * s), (196, 74, 92, 170))
bl.im.alpha_composite(hl.im)
mk.im.alpha_composite(bl.im)
mk.at(0, 0)
cx_, cy_ = 70, 183                       # cross tattoo under her RIGHT eye (screen-left), V4
mk.line(bez((cx_, cy_ - 9), (cx_, cy_ - 3), (cx_, cy_ + 4), (cx_, cy_ + 11), 20), lambda s: 1.7 - 0.5 * s, INK)
mk.line(bez((cx_ - 5.2, cy_ - 3), (cx_ - 2, cy_ - 3.1), (cx_ + 2, cy_ - 3.1), (cx_ + 5.2, cy_ - 3), 20), lambda s: 1.5, INK)
for gx, gy, gr in ((45, 164, 2.5), (49, 174, 2.1), (62, 106, 2.3), (70, 100, 1.9)):
    mk.ellipse(gx, gy, gr, gr, fill=(232, 236, 246, 255), outline=(64, 66, 82, 255), width=0.55)
    mk.ellipse(gx - gr * 0.25, gy - gr * 0.3, gr * 0.38, gr * 0.3, fill=(255, 255, 255, 255))
mk.save("marks.png")

# ===================================================================== mouths: OWNER kit drawings, unchanged — except the
# CLOSED cell (K05, Kumo 15-vertex mouth): vector-redrawn from the V4 lips. The kit's CLOSED art filled
# only ~48% of its cell height, so it rendered as a thin flat orange line; V4's lips are full, plump
# and warm. The other six states stay the OWNER's kit drawings, untouched.
shutil.copy(os.path.join(SRC, "mouths.png"), os.path.join(OUT, "mouths.png"))
_m = Image.open(os.path.join(OUT, "mouths.png")).convert("RGBA")
_SS = 3
_CW, _CH = 224, 128  # one atlas cell, texels
_cell = Image.new("RGBA", (_CW * _SS, _CH * _SS), (0, 0, 0, 0))
_cd = ImageDraw.Draw(_cell)
_INK = (80, 30, 18, 255)        # lip outline (sampled from the kit mouths)
_UP = (168, 105, 76, 255)       # upper lip, warm brown
_LO = (184, 124, 90, 255)       # lower lip, lighter + warmer
_SEAM = (66, 24, 14, 255)       # closed lip line
_GLOSS = (216, 193, 187, 170)   # lower-lip gloss
_seam = bez((28, 61), (70, 66), (154, 66), (196, 61), 48)                       # closed seam
_up = np.concatenate([bez((28, 61), (55, 38), (88, 38), (112, 47), 32),         # cupid's bow, left
                      bez((112, 47), (136, 38), (169, 38), (196, 61), 32)])     # cupid's bow, right
_lo = np.concatenate([bez((28, 61), (55, 86), (85, 97), (112, 98), 32),         # lower lip, left
                      bez((112, 98), (139, 97), (169, 86), (196, 61), 32)])     # lower lip, right
_sil = np.concatenate([_up, _lo[::-1]])                                          # full lip silhouette
_cd.polygon([(float(x * _SS), float(y * _SS)) for (x, y) in _sil], fill=_LO)
_cd.polygon([(float(x * _SS), float(y * _SS)) for (x, y) in
             np.concatenate([_up, _seam[::-1]])], fill=_UP)
_cd.line([(float(x * _SS), float(y * _SS)) for (x, y) in _sil], fill=_INK, width=7, joint="curve")
_cd.line([(float(x * _SS), float(y * _SS)) for (x, y) in _seam], fill=_SEAM, width=5, joint="curve")
_gl = Image.new("RGBA", (_CW * _SS, _CH * _SS), (0, 0, 0, 0))
_gd = ImageDraw.Draw(_gl)
_gd.ellipse([86 * _SS, 76 * _SS, 138 * _SS, 90 * _SS], fill=_GLOSS)               # lower-lip gloss
_gd.ellipse([92 * _SS, 44 * _SS, 108 * _SS, 50 * _SS], fill=(226, 205, 198, 110))  # upper-lip sheen
_cell.alpha_composite(_gl.filter(ImageFilter.GaussianBlur(2 * _SS)))
_cell = _cell.resize((_CW, _CH), Image.LANCZOS)
_m.paste((0, 0, 0, 0), (0, 0, _CW, _CH))
_m.alpha_composite(_cell, (0, 0))
_m.save(os.path.join(OUT, "mouths.png"), optimize=True)

A2 = json.loads(json.dumps(A))
A2["texels_per_px"] = TX
A2["source"] = ("v3 vector face art (tools/rig/v3/draw_face_v3.py), measured from the V4 sheet of record; "
                "mouths = owner kit (designs/tammy-rigkit-baseheads-hair-OWNER-20261111.jpg), except CLOSED "
                "redrawn from the V4 lips by K05")
A2["eyes"]["iris"] = {"radius_px": IRIS_R, "centre_offset_px": list(IRIS_C), "colour_srgb": [0.42, 0.42, 0.46],
                      "derived": "vector iris: V4 glossy grey, limbal ring, pupil, two sparkles"}
A2["eyes"]["iris_cell_px"] = IC
A2["eyes"]["derived"] = []
A2["eyes"]["note"] = "all six eye states drawn as vector line work (v3); WINK = CLOSED on the screen-right eye"
json.dump(A2, open(os.path.join(OUT, "face_atlas.json"), "w"), indent=2)
print("v3 face art ->", OUT)
