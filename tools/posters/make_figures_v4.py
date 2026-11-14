#!/usr/bin/env python3
"""V4 FIGURE UPGRADE — Tammy's NEXT self-portrait style.
Owner order 2026-11-14 ~14:05 CT. Successor to the V3 figure lane.
The V3 mannequin is the base (make_figures_v3.py — ONE source of truth,
imported, never rewritten). V4 adds detail passes ON TOP of the finished
V3 figure, in order: stronger line of action, cel shading, rim light,
outline weight, face detail, hands with fingers, feet with shape,
hair detail, clothing folds. Still PIL/deterministic, no AI, no photos.
600x850 PNG. Usage: python3 make_figures_v4.py [outdir]

FRAMING (owner canon): Tammy is an artist in the show; these poster
figure styles are HER self-portraits. V1/V2 = stick figure. V3 = the
mannequin (funny Canadian/American cartoon — Foster's Home for
Imaginary Friends mixed with funny Canadian cartoons). V4 = her next
art style: same family, drawn with more care — one rung closer to the
real-art cutout, still a drawing, still hers.

CANON (binding): JANAE is her name ("Jae" is only a nickname — never
the primary name; V4 labels say JANAE). Quezada is LIGHT-SKINNED,
pale like his original art (paler tan fine, NEVER darker brown) —
V4 uses pale skin (208, 172, 140); the V3 figure's (132, 88, 60) was
too dark. Tammy/Janae thick, never slimmed, skin tone held. Valerie:
eyes covered by her hair, yaeba fangs where the mouth shows, thick,
never slimmed. Bleached dread tips canon.
WALL RULE (owner 2026-11-14 ~14:09 CT): real-art posters on Tammy's
wall are HERSELF ONLY; Python-script posters of anybody are wall-safe.
All V4 Python figure posters are WALL. (Real-art composites of the
other cast are EXAMPLE-ONLY, not wall posters.)
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_figures_v3 import (figure, front_hair_and_face, _sway_at, _shade,
    vgrad, hgrad, rgrad, rays, star, sparkle, heart, moon, halftone, noise,
    band2, border2, font, catmull, spline, spline_poly, spline_outline,
    soft_ellipse, ellipse_tile, tapered_limb, limb_poly)
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 600, 850
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures_v4")
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CJK = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

# ---------------- layer counter ----------------
# "Layers" = visual elements (shapes), not PIL draw calls: a variable-width
# outline counts as one element, a hand counts as palm + fingers + thumb.
# Base figure counts are the V3 lane's documented numbers (PACK-V3.md);
# V4 reports base + V4 additions, counted here.
LAYERS = [0]

def _n(k=1):
    LAYERS[0] += k

def _cel_shadow(col):
    """Cel shadow partner: same hue family, clearly darker, hue shifted
    toward purple/blue (never grey/black — grey shadows read dirty)."""
    return (max(0, int(col[0] * 0.60)), max(0, int(col[1] * 0.55)),
            max(0, min(255, int(col[2] * 0.85))))

def _cel_hi(col):
    """Cel highlight partner: clearly lighter, same family, lifted."""
    return tuple(min(255, int(c * 1.9) + 18) for c in col)

def _soft_poly(im, pts, col, alpha):
    """One semi-transparent polygon (lid shadow bands, soft contact
    shading) — drawn on a tile and pasted, the V3 soft_ellipse way."""
    tile = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(tile).polygon(pts, fill=col + (alpha,))
    im.paste(tile, (0, 0), tile)
    _n()

# ---------------- geometry mirrors (V3 formulas, recomputed so the
# overlay lands exactly on the V3 figure) ----------------
def _profile(spec):
    """Mirror of V3 figure()'s torso profile: (prof list, sh_hw, bust, waist, hip)."""
    face = spec["face"]
    thick = spec.get("thick", 0.0)
    sh_hw = 0.95 + 0.10 * thick + (0.12 if face == "quezada" else 0.0)
    bust_hw = {"tammy": 0.78, "valerie": 0.85, "janae": 0.95, "quezada": 0.80}[face]
    waist_hw = {"tammy": 0.55, "valerie": 0.50, "janae": 0.68, "quezada": 0.62}[face]
    hip_hw = {"tammy": 0.80, "valerie": 0.82, "janae": 0.98, "quezada": 0.72}[face]
    prof = [(1.02, 0.17), (1.32, sh_hw), (1.78, 0.74), (2.05, bust_hw),
            (2.90, waist_hw), (3.60, hip_hw), (4.05, 0.34)]
    return prof, sh_hw, bust_hw, waist_hw, hip_hw

def _px(spec, yh, hw, side):
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    return (cx + _sway_at(yh, spec.get("sway", 10)) + side * hw * hh, y0 + yh * hh)

def _arm_pts(spec, side, pose):
    """Mirror of V3 figure()'s nested arm_pts: shoulder -> elbow -> wrist."""
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    prof, sh_hw, bust_hw, waist_hw, hip_hw = _profile(spec)
    sh_y = 1.35
    sx = cx + _sway_at(sh_y, sway) + side * sh_hw * 0.92 * hh
    sy = y0 + sh_y * hh
    if pose == "hands_hips":
        return [(sx, sy), (sx + side * 0.55 * hh, y0 + 2.2 * hh),
                (cx + _sway_at(2.9, sway) + side * (waist_hw + 0.12) * hh, y0 + 2.95 * hh)]
    if pose == "arms_out":
        return [(sx, sy), (sx + side * 0.45 * hh, y0 + 2.1 * hh),
                (sx + side * 0.85 * hh, y0 + 2.7 * hh)]
    return [(sx, sy), (sx + side * 0.30 * hh, y0 + 2.3 * hh),
            (sx + side * 0.18 * hh, y0 + 3.3 * hh)]

def _head(spec):
    """Head centre (hx, eye_y, hh) — same math as V3 front_hair_and_face."""
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    hx = cx + _sway_at(0.5, spec.get("sway", 10))
    return hx, y0 + 0.58 * hh, hh

# ---------------- V4 PASS 1 — cel shading (light from the upper left) ----------------
def v4_cel_shade(im, spec):
    """Flat shadow shapes with hard edges, one partner tone per region,
    hue-shifted toward purple. Light from the upper left: shadows on the
    right side and under horizontal surfaces. Dark clothes get a highlight
    on the lit side instead of an invisible shadow."""
    d = ImageDraw.Draw(im, "RGBA")
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    skin, hair_b, hair_d, hair_l = spec["skin"], spec["hair"][0], spec["hair"][1], spec["hair"][2]
    face = spec["face"]
    hx, eye_y, _ = _head(spec)
    prof, sh_hw, bust_hw, waist_hw, hip_hw = _profile(spec)
    torso_col = spec["torso"]
    dark_torso = sum(torso_col) < 120

    # torso: shadow down the RIGHT side (away from the light) OR a
    # highlight down the LEFT side when the torso is too dark to shade.
    # Either way a STRIP along the edge, not a panel — a wide band reads
    # as a different garment, not as light.
    right = [_px(spec, yh, hw, 1) for yh, hw in prof[2:]]
    right_in = [_px(spec, yh, hw * 0.78, 1) for yh, hw in prof[2:]]
    left = [_px(spec, yh, hw, -1) for yh, hw in prof[2:]]
    left_in = [_px(spec, yh, hw * 0.78, -1) for yh, hw in prof[2:]]
    if dark_torso:
        d.polygon(left + list(reversed(left_in)), fill=_cel_hi(torso_col))
    else:
        d.polygon(right + list(reversed(right_in)), fill=_cel_shadow(torso_col))
    _n()
    # skirt / lower torso underside shadow
    d.polygon([_px(spec, 3.6, hip_hw, -1), _px(spec, 3.6, hip_hw, 1),
               _px(spec, 4.05, 0.34, 1), _px(spec, 4.05, 0.34, -1)],
              fill=_cel_shadow(torso_col) if not dark_torso else _cel_hi(torso_col))
    _n()
    # under the chin: shadow where the head meets the neck
    d.polygon([(hx - 0.16 * hh, y0 + 0.92 * hh), (hx + 0.16 * hh, y0 + 0.92 * hh),
               (hx + 0.18 * hh, y0 + 1.06 * hh), (hx - 0.18 * hh, y0 + 1.06 * hh)],
              fill=_cel_shadow(skin))
    _n()
    # beneath the fringe: shadow band across the forehead, under the hair
    _soft_poly(im, [(hx - 0.44 * hh, y0 + 0.36 * hh), (hx + 0.44 * hh, y0 + 0.36 * hh),
                    (hx + 0.44 * hh, y0 + 0.46 * hh), (hx - 0.44 * hh, y0 + 0.46 * hh)],
               (20, 14, 20), 110)
    # far leg (viewer's right): a shadow strip down its OUTER edge —
    # a strip, not the whole leg (a whole dark leg reads as a different
    # skin tone, not as shading).
    far_leg = [(cx + _sway_at(3.9, sway) + 0.30 * hh, y0 + 3.9 * hh),
               (cx + _sway_at(5.5, sway) + 0.26 * hh, y0 + 5.5 * hh),
               (cx + 0.15 * hh, y0 + 6.72 * hh)]
    strip = [(x + 0.10 * hh, y) for (x, y) in far_leg]
    d.polygon(limb_poly(strip, 0.14 * hh, 0.06 * hh), fill=_cel_shadow(spec["legs"]) if sum(spec["legs"]) >= 120 else _cel_hi(spec["legs"]))
    _n()
    # hair: shadow under the cap edge + under each side lock
    _soft_poly(im, [(hx - 0.46 * hh, y0 + 0.44 * hh), (hx + 0.46 * hh, y0 + 0.44 * hh),
                    (hx + 0.46 * hh, y0 + 0.56 * hh), (hx - 0.46 * hh, y0 + 0.56 * hh)],
               (10, 8, 14), 120)
    # contact shadows: collar meets neck, hair meets shoulder, sleeve meets wrist
    d.line([(hx - 0.17 * hh, y0 + 1.04 * hh), (hx + 0.17 * hh, y0 + 1.04 * hh)], fill=(12, 10, 14), width=4)
    _n()
    for side in (-1, 1):
        sx = hx + side * 0.95 * hh
        d.line([(sx - 0.12 * hh, y0 + 1.30 * hh), (sx + 0.12 * hh, y0 + 1.30 * hh)], fill=(12, 10, 14), width=3)
    _n()
    # highlights: hair top edge, left shoulder top, nose bridge
    spline(d, [(hx - 0.38 * hh, y0 + 0.14 * hh), (hx - 0.18 * hh, y0 - 0.02 * hh),
               (hx, y0 - 0.06 * hh), (hx + 0.18 * hh, y0 - 0.02 * hh),
               (hx + 0.38 * hh, y0 + 0.14 * hh)], hair_l, 5)
    _n()
    shx, shy = _px(spec, 1.32, sh_hw, -1)
    d.ellipse([shx - 0.22 * hh, shy - 0.06 * hh, shx + 0.22 * hh, shy + 0.06 * hh],
              fill=_cel_hi(torso_col))
    _n()
    d.line([(hx + 0.01 * hh, eye_y + 0.14 * hh), (hx + 0.03 * hh, eye_y + 0.22 * hh)],
           fill=(255, 240, 225), width=3)
    _n()

# ---------------- V4 PASS 2 — rim light (far silhouette, one warm stroke) ----------------
def v4_rim_light(im, spec):
    """One thin warm stroke along the far (right) silhouette — light
    spilling around the form from behind. Sparingly, only where the
    light could reach."""
    d = ImageDraw.Draw(im, "RGBA")
    prof, sh_hw, bust_hw, waist_hw, hip_hw = _profile(spec)
    rim = (255, 226, 180)
    right = [_px(spec, yh, hw, 1) for yh, hw in prof]
    spline(d, right, rim, 4)
    _n()
    # hair right edge
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    hx, _, _ = _head(spec)
    if spec["hair_style"] != "dreads":
        hair_len = {"tammy": 2.9, "valerie": 3.4, "janae": 3.9}.get(spec["hair_style"], 3.0)
        spline(d, [(hx + 1.02 * hh, y0 + 0.35 * hh), (hx + 1.08 * hh, y0 + 1.3 * hh),
                   (hx + 0.98 * hh, y0 + hair_len * hh)], rim, 4)
        _n()
    # right leg outer edge
    sway = spec.get("sway", 10)
    d.line([(cx + _sway_at(5.5, sway) + 0.30 * hh, y0 + 5.5 * hh),
            (cx + 0.19 * hh, y0 + 6.70 * hh)], fill=rim, width=3)
    _n()

# ---------------- V4 PASS 3 — outline weight (varies along the line) ----------------
def v4_outline_weight(im, spec):
    """Re-trace the torso and hair silhouettes with weight that changes
    along the line — heavy underneath, light on top. The V3 figure has
    no outline at all; this is what makes it read as drawn, not filled."""
    d = ImageDraw.Draw(im, "RGBA")
    prof, sh_hw, bust_hw, waist_hw, hip_hw = _profile(spec)
    dark = (14, 11, 16)
    right = [_px(spec, yh, hw, 1) for yh, hw in prof]
    left = [_px(spec, yh, hw, -1) for yh, hw in reversed(prof)]
    dip = (spec["cx"] + _sway_at(3.9, spec.get("sway", 10)), spec["top"] + 3.82 * (spec["Hf"] / 7.0))
    _var_outline(d, right + [dip] + left, dark)
    # hair mass outline: the full loop only for LIGHT hair (blue Tammy —
    # the outline defines the hair against the background). For DARK hair
    # (Janae/Valerie black) the full loop reads as a shell around the
    # whole body, because hair and clothes are the same colour — so only
    # the top arc against the background gets an outline; the long sides
    # hang over the torso and need none.
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    hx, _, _ = _head(spec)
    if spec["hair_style"] != "dreads":
        hair_len = {"tammy": 2.9, "valerie": 3.4, "janae": 3.9}.get(spec["hair_style"], 3.0)
        if sum(spec["hair"][0]) >= 150:
            back = [(hx - 0.30 * hh, y0 - 0.12 * hh), (hx - 1.02 * hh, y0 + 0.35 * hh),
                    (hx - 1.08 * hh, y0 + 1.3 * hh), (hx - 0.98 * hh, y0 + hair_len * hh),
                    (hx, y0 + (hair_len + 0.32) * hh),
                    (hx + 0.98 * hh, y0 + hair_len * hh), (hx + 1.08 * hh, y0 + 1.3 * hh),
                    (hx + 1.02 * hh, y0 + 0.35 * hh), (hx + 0.30 * hh, y0 - 0.12 * hh)]
            _var_outline(d, back, dark, 3, 6)
        else:
            top_arc = [(hx - 1.02 * hh, y0 + 0.35 * hh), (hx - 0.30 * hh, y0 - 0.12 * hh),
                       (hx + 0.30 * hh, y0 - 0.12 * hh), (hx + 1.02 * hh, y0 + 0.35 * hh)]
            _var_outline(d, top_arc, dark, 3, 4, close=False)
    else:
        cap = [(hx - 0.46 * hh, y0 + 0.44 * hh), (hx - 0.44 * hh, y0 + 0.10 * hh),
               (hx - 0.28 * hh, y0 - 0.08 * hh), (hx, y0 - 0.14 * hh),
               (hx + 0.28 * hh, y0 - 0.08 * hh), (hx + 0.44 * hh, y0 + 0.10 * hh),
               (hx + 0.46 * hh, y0 + 0.44 * hh)]
        _var_outline(d, cap, dark, 3, 5, close=False)

def _var_outline(d, pts, col, w_lo=3, w_hi=7, close=True):
    """One silhouette outline whose width changes along its length:
    light on top, heavy at the bottom and where forms overlap."""
    P = catmull(pts)
    ys = [p[1] for p in P]
    y0, y1 = min(ys), max(ys)
    for i in range(len(P) - 1):
        k = (P[i][1] - y0) / max(1, y1 - y0)
        w = int(round(w_lo + (w_hi - w_lo) * k))
        d.line([P[i], P[i + 1]], fill=col, width=w, joint="curve")
    if close:
        d.line([P[-1], P[0]], fill=col, width=w_hi, joint="curve")
    _n()

# ---------------- V4 PASS 4 — face detail (the eye stack, brows, nose, mouth) ----------------
def _lash(d, ex, ey, w, h, side, dark):
    """Upper lash in three segments: heaviest at the outer corner,
    tapering toward the inner corner (the anime-eye rule)."""
    if side == 1:
        pts = [(ex - w * 0.58, ey - h * 0.10), (ex - w * 0.1, ey - h * 0.58),
               (ex + w * 0.5, ey - h * 0.42), (ex + w * 0.78, ey - h * 0.72)]
    else:
        pts = [(ex + w * 0.58, ey - h * 0.10), (ex + w * 0.1, ey - h * 0.58),
               (ex - w * 0.5, ey - h * 0.42), (ex - w * 0.78, ey - h * 0.72)]
    P = catmull(pts)
    n = len(P)
    for i, (a, b, wd) in enumerate([(0, n // 3, 3), (n // 3, 2 * n // 3, 5), (2 * n // 3, n - 1, 7)]):
        for j in range(a, min(b, n - 1)):
            d.line([P[j], P[j + 1]], fill=dark, width=wd, joint="curve")
    _n()

def v4_face_detail(im, spec):
    """The eye stack: lid shadow band, iris rim + pool, second highlight,
    tapering lash, lower lid. Plus shaped brows, nose bridge shading,
    expressive mouth, defined blush. Valerie keeps no eyes — her nose,
    mouth and fangs get the detail instead."""
    d = ImageDraw.Draw(im, "RGBA")
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    hx, eye_y, _ = _head(spec)
    face = spec["face"]
    dark = (16, 12, 14)
    if face != "valerie":
        ew, eh = 0.28 * hh, (0.085 * hh if face == "quezada" else 0.14 * hh)
        for side in (-1, 1):
            ex = hx + side * 0.21 * hh
            ix = ex + side * -0.16 * ew  # iris centre (toward the nose)
            iy = eye_y + eh * 0.30
            # shadow band under the upper lid — grounds the iris in the socket
            _soft_poly(im, [(ex - ew * 0.55, eye_y - eh * 0.45), (ex + ew * 0.55, eye_y - eh * 0.45),
                            (ex + ew * 0.50, eye_y - eh * 0.12), (ex - ew * 0.50, eye_y - eh * 0.12)],
                       (16, 12, 18), 130)
            # iris rim: dark arc across the top of the iris (the lash shadow)
            d.arc([ix - ew * 0.16, iy - eh * 0.34, ix + ew * 0.16, iy + eh * 0.34],
                  200, 340, fill=(10, 8, 10), width=4)
            _n()
            # iris pool: light at the bottom where light collects
            d.ellipse([ix - ew * 0.09, iy + eh * 0.10, ix + ew * 0.09, iy + eh * 0.28],
                      fill=(255, 255, 255))
            _n()
            # second highlight — small, lower right of the iris
            d.ellipse([ix + ew * 0.05, iy + eh * 0.05, ix + ew * 0.11, iy + eh * 0.15],
                      fill=(255, 255, 255))
            _n()
            _lash(d, ex, eye_y, ew, eh, side, dark)
            # lower lid: thinner, shorter than the upper
            spline(d, [(ex - ew * 0.45, eye_y + eh * 0.55), (ex, eye_y + eh * 0.70),
                       (ex + ew * 0.45, eye_y + eh * 0.55)], dark, 2)
            _n()
            # lash ticks at the outer corner
            ox = ex + side * ew * 0.62
            d.line([(ox, eye_y - eh * 0.30), (ox + side * ew * 0.10, eye_y - eh * 0.45)], fill=dark, width=2)
            d.line([(ox, eye_y - eh * 0.05), (ox + side * ew * 0.12, eye_y - eh * 0.12)], fill=dark, width=2)
            _n()
        # brows: thicker, shaped (arched for tammy/janae, straight for quezada)
        if face == "quezada":
            for side in (-1, 1):
                bx = hx + side * 0.22 * hh
                d.line([(bx - side * 0.16 * hh, eye_y - 0.30 * hh), (bx + side * 0.16 * hh, eye_y - 0.32 * hh)],
                       fill=(20, 16, 14), width=7)
            _n()
        else:
            for side in (-1, 1):
                pts = [(hx + side * 0.42 * hh, eye_y - 0.34 * hh),
                       (hx + side * 0.20 * hh, eye_y - 0.44 * hh),
                       (hx + side * 0.06 * hh, eye_y - 0.38 * hh)]
                spline(d, pts, (30, 20, 22), 6)
            _n()
        # nose: bridge shading on the shadow side + nostril dots
        d.line([(hx + 0.02 * hh, eye_y + 0.06 * hh), (hx + 0.05 * hh, eye_y + 0.22 * hh)],
               fill=_cel_shadow(spec["skin"]), width=2)
        _n()
        for side in (-1, 1):
            d.ellipse([hx + side * 0.03 * hh - 1.5, eye_y + 0.24 * hh - 1.5,
                       hx + side * 0.03 * hh + 1.5, eye_y + 0.24 * hh + 1.5], fill=(40, 28, 24))
        _n()
        # mouth: expression per character + second lip highlight
        my = y0 + 0.90 * hh
        if face == "tammy":
            # soft smile: corners tick up
            for side in (-1, 1):
                mx = hx + side * 0.14 * hh
                d.line([(mx, my - 0.02 * hh), (mx + side * 0.03 * hh, my - 0.07 * hh)], fill=(120, 50, 55), width=3)
            _n()
            d.ellipse([hx - 0.02 * hh, my + 0.03 * hh, hx + 0.03 * hh, my + 0.06 * hh], fill=(255, 255, 255))
            _n()
        elif face == "janae":
            # confident smirk: one corner raised
            d.line([(hx + 0.13 * hh, my - 0.02 * hh), (hx + 0.17 * hh, my - 0.07 * hh)], fill=(120, 50, 55), width=3)
            _n()
            d.ellipse([hx - 0.03 * hh, my + 0.02 * hh, hx + 0.02 * hh, my + 0.05 * hh], fill=(255, 255, 255))
            _n()
        else:  # quezada: slight smirk
            d.line([(hx + 0.10 * hh, my), (hx + 0.13 * hh, my - 0.04 * hh)], fill=(90, 55, 45), width=3)
            _n()
        # blush: hard-edged core + three dots per cheek (tammy/janae)
        if face in ("tammy", "janae"):
            for side in (-1, 1):
                bx = hx + side * 0.30 * hh
                d.ellipse([bx - 0.07 * hh, eye_y + 0.13 * hh, bx + 0.07 * hh, eye_y + 0.21 * hh],
                          fill=(255, 110, 145))
                for i, (dx, dy) in enumerate([(-0.04, 0.10), (0.0, 0.12), (0.04, 0.10)]):
                    d.ellipse([bx + dx * hh - 1.5, eye_y + dy * hh - 1.5,
                               bx + dx * hh + 1.5, eye_y + dy * hh + 1.5], fill=(255, 110, 145))
            _n()
    else:
        # VALERIE: no eyes ever. Nose bridge highlight + nostril shading,
        # bigger yaeba fangs, lip gloss, corner shading.
        d.line([(hx - 0.02 * hh, eye_y + 0.06 * hh), (hx - 0.01 * hh, eye_y + 0.20 * hh)],
               fill=(255, 240, 230), width=3)
        _n()
        my = eye_y + 0.40 * hh
        for side in (-1, 1):
            fx = hx + side * 0.05 * hh
            d.polygon([(fx - 0.032 * hh, my - 0.015 * hh), (fx + 0.032 * hh, my - 0.015 * hh),
                       (fx, my + 0.075 * hh)], fill=(255, 255, 255))
        _n()
        d.ellipse([hx - 0.05 * hh, my + 0.05 * hh, hx + 0.05 * hh, my + 0.07 * hh], fill=(255, 255, 255))
        _n()
        for side in (-1, 1):
            d.ellipse([hx + side * 0.11 * hh - 2, my - 2, hx + side * 0.11 * hh + 2, my + 2], fill=(60, 25, 30))
        _n()

# ---------------- V4 PASS 5 — hands with fingers (palm box first) ----------------
def _hand(im, spec, end, prev, scale=1.0):
    """A hanging hand: palm box, knuckle arc, four three-segment fingers
    with staggered curl (little finger most bent), thumb on the side."""
    d = ImageDraw.Draw(im, "RGBA")
    hh = spec["Hf"] / 7.0
    skin = spec["skin"]
    dx, dy = end[0] - prev[0], end[1] - prev[1]
    L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L          # along the arm, toward the hand
    px_, py_ = -uy, ux               # perpendicular
    # palm box
    cxp, cyp = end
    d.ellipse([cxp - 0.14 * hh * scale, cyp - 0.12 * hh * scale,
               cxp + 0.14 * hh * scale, cyp + 0.12 * hh * scale], fill=skin)
    _n()
    lens = [0.34, 0.38, 0.34, 0.28]
    for i in range(4):
        off = (i - 1.5) * 0.07 * hh * scale
        base = (cxp + px_ * off + ux * 0.09 * hh * scale, cyp + py_ * off + uy * 0.09 * hh * scale)
        ln = lens[i] * hh * scale
        fan = (i - 1.5) * 0.04 * hh * scale
        mid = (base[0] + ux * ln * 0.5 + px_ * fan * 0.5, base[1] + uy * ln * 0.5 + py_ * fan * 0.5)
        curl = 0.04 * hh * scale + (0.03 * hh * scale if i == 3 else 0.0)  # pinky curls most
        tip = (base[0] + ux * (ln - curl) + px_ * fan, base[1] + uy * (ln - curl) + py_ * fan)
        tapered_limb(d, [base, mid, tip], 0.055 * hh * scale, 0.032 * hh * scale, skin)
        _n()
        # knuckle dot at the finger base
        d.ellipse([base[0] - 1.5, base[1] - 1.5, base[0] + 1.5, base[1] + 1.5], fill=_cel_shadow(skin))
    _n()
    # thumb on the inner side
    tb = (cxp - px_ * 0.13 * hh * scale, cyp - py_ * 0.13 * hh * scale)
    tt = (tb[0] + ux * 0.15 * hh * scale - px_ * 0.10 * hh * scale,
          tb[1] + uy * 0.15 * hh * scale - py_ * 0.10 * hh * scale)
    tapered_limb(d, [tb, tt], 0.06 * hh * scale, 0.04 * hh * scale, skin)
    _n()

def v4_hands(im, spec, skip_near=False):
    """Near hand full detail; far hand smaller and simpler (darker).
    skip_near: leave the near hand off (the pack's pointing poster draws
    v4_point_hand there instead)."""
    pose = spec["pose"]
    if not skip_near:
        near = _arm_pts(spec, 1, pose)
        _hand(im, spec, near[-1], near[-2], 1.0)
    far = _arm_pts(spec, -1, pose)
    d = ImageDraw.Draw(im, "RGBA")
    hh = spec["Hf"] / 7.0
    skin = _shade(spec["skin"], 0.85)
    dx, dy = far[-1][0] - far[-2][0], far[-1][1] - far[-2][1]
    L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L
    fx, fy = far[-1]
    d.ellipse([fx - 0.11 * hh, fy - 0.09 * hh, fx + 0.11 * hh, fy + 0.09 * hh], fill=skin)
    _n()
    for i in range(3):
        off = (i - 1) * 0.06 * hh
        d.line([(fx - uy * off + ux * 0.06 * hh, fy + ux * off + uy * 0.06 * hh),
                (fx - uy * off + ux * 0.22 * hh, fy + ux * off + uy * 0.22 * hh)], fill=skin, width=4)
    _n()

def v4_point_hand(im, spec):
    """Quezada's signature point, foreshortened toward the viewer:
    the index finger is short and wide, fingertip first, the other
    fingers folded. (Used by the V4 pack's 'the point' poster, not the
    demo — the demo keeps V3's relaxed pose for a direct comparison.)"""
    d = ImageDraw.Draw(im, "RGBA")
    hh = spec["Hf"] / 7.0
    skin = spec["skin"]
    near = _arm_pts(spec, 1, "arms_out")
    end, prev = near[-1], near[-2]
    dx, dy = end[0] - prev[0], end[1] - prev[1]
    L = math.hypot(dx, dy) or 1.0
    ux, uy = dx / L, dy / L
    px_, py_ = -uy, ux
    d.ellipse([end[0] - 0.15 * hh, end[1] - 0.13 * hh, end[0] + 0.15 * hh, end[1] + 0.13 * hh], fill=skin)
    _n()
    # extended index: foreshortened — short, wide, fingertip first
    base = (end[0] + ux * 0.10 * hh, end[1] + uy * 0.10 * hh)
    tip = (end[0] + ux * 0.42 * hh + px_ * 0.06 * hh, end[1] + uy * 0.42 * hh + py_ * 0.06 * hh)
    tapered_limb(d, [base, tip], 0.10 * hh, 0.07 * hh, skin)
    _n()
    d.ellipse([tip[0] - 0.05 * hh, tip[1] - 0.05 * hh, tip[0] + 0.05 * hh, tip[1] + 0.05 * hh], fill=skin)
    _n()
    # folded fingers: three bumps along the palm's edge
    for i in range(3):
        off = (i - 1) * 0.09 * hh
        bx, by = end[0] + px_ * off + ux * 0.14 * hh, end[1] + py_ * off + uy * 0.14 * hh
        d.ellipse([bx - 0.045 * hh, by - 0.045 * hh, bx + 0.045 * hh, by + 0.045 * hh], fill=skin)
    _n()
    # thumb tucked across the palm
    d.ellipse([end[0] - px_ * 0.12 * hh - 0.04 * hh, end[1] - py_ * 0.12 * hh - 0.03 * hh,
               end[0] - px_ * 0.12 * hh + 0.04 * hh, end[1] - py_ * 0.12 * hh + 0.03 * hh], fill=skin)
    _n()

# ---------------- V4 PASS 6 — feet with shape ----------------
def v4_feet(im, spec):
    """Toe cap, sole highlight, laces/straps/buckle per character,
    ankle highlight. The V3 boot was a silhouette with one sole line."""
    d = ImageDraw.Draw(im, "RGBA")
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    face = spec["face"]
    for side in (-1, 1):
        ax = cx + side * 0.15 * hh
        ay = y0 + 6.72 * hh
        # toe cap arc across the front of the shoe
        d.arc([ax - 0.16 * hh, ay - 0.06 * hh, ax + 0.34 * hh, ay + 0.30 * hh],
              300, 60, fill=(255, 255, 255), width=3)
        _n()
        # sole highlight line
        d.line([(ax - 0.14 * hh, ay + 0.16 * hh), (ax + 0.30 * hh, ay + 0.16 * hh)],
               fill=(220, 220, 230), width=3)
        _n()
        # ankle highlight
        d.ellipse([ax - 0.04 * hh, ay - 0.32 * hh, ax + 0.08 * hh, ay - 0.24 * hh],
                  fill=(255, 255, 255))
        _n()
        if face == "tammy":
            for i in range(3):  # platform laces: three X crosses
                ly = ay - 0.52 * hh + i * 0.14 * hh
                d.line([(ax - 0.10 * hh, ly), (ax + 0.06 * hh, ly + 0.10 * hh)], fill=(255, 255, 255), width=3)
                d.line([(ax + 0.06 * hh, ly), (ax - 0.10 * hh, ly + 0.10 * hh)], fill=(255, 255, 255), width=3)
            _n()
        elif face == "valerie":
            d.rectangle([ax - 0.08 * hh, ay - 0.38 * hh, ax + 0.08 * hh, ay - 0.26 * hh],
                        outline=(255, 214, 120), width=3)
            _n()
        elif face == "janae":
            d.line([(ax - 0.12 * hh, ay - 0.30 * hh), (ax + 0.12 * hh, ay - 0.30 * hh)],
                   fill=(255, 214, 120), width=4)
            _n()
        else:  # quezada
            for i in range(2):
                ly = ay - 0.45 * hh + i * 0.14 * hh
                d.line([(ax - 0.08 * hh, ly), (ax + 0.06 * hh, ly + 0.09 * hh)], fill=(255, 255, 255), width=3)
                d.line([(ax + 0.06 * hh, ly), (ax - 0.08 * hh, ly + 0.09 * hh)], fill=(255, 255, 255), width=3)
            _n()

# ---------------- V4 PASS 7 — hair detail (strands, shine, tips) ----------------
def v4_hair_detail(im, spec):
    """Extra strands following the locks, shine streaks on the front
    locks, strand tips at the ends of the back mass."""
    d = ImageDraw.Draw(im, "RGBA")
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    hx, _, _ = _head(spec)
    hair_l, hair_d = spec["hair"][2], spec["hair"][1]
    hs = spec["hair_style"]
    if hs == "dreads":
        for side in (-1, 1):
            spline(d, [(hx + side * 0.34 * hh, y0 + 0.42 * hh), (hx + side * 0.62 * hh, y0 + 1.1 * hh),
                       (hx + side * 0.56 * hh, y0 + 1.85 * hh)], hair_l, 2)
            _n()
            spline(d, [(hx + side * 0.22 * hh, y0 + 0.46 * hh), (hx + side * 0.44 * hh, y0 + 1.2 * hh),
                       (hx + side * 0.40 * hh, y0 + 1.7 * hh)], hair_d, 2)
            _n()
    else:
        hair_len = {"tammy": 2.9, "valerie": 3.4, "janae": 3.9}.get(hs, 3.0)
        for side in (-1, 1):
            spline(d, [(hx + side * 0.44 * hh, y0 + 0.40 * hh), (hx + side * 0.70 * hh, y0 + 1.1 * hh),
                       (hx + side * 0.64 * hh, y0 + 1.9 * hh)], hair_l, 2)
            _n()
            spline(d, [(hx + side * 0.30 * hh, y0 + 0.44 * hh), (hx + side * 0.52 * hh, y0 + 1.2 * hh),
                       (hx + side * 0.48 * hh, y0 + 1.7 * hh)], hair_d, 2)
            _n()
            # shine streak down the front lock
            spline(d, [(hx + side * 0.58 * hh, y0 + 0.6 * hh), (hx + side * 0.66 * hh, y0 + 1.2 * hh),
                       (hx + side * 0.60 * hh, y0 + 1.8 * hh)], hair_l, 3)
            _n()
            # strand tip at the end of the back mass
            tx, ty = hx + side * 0.98 * hh, y0 + hair_len * hh
            d.polygon([(tx - 0.06 * hh, ty), (tx + 0.06 * hh, ty), (tx, ty + 0.14 * hh)], fill=hair_d)
            _n()

# ---------------- V4 PASS 8 — clothing folds and hems ----------------
def v4_folds(im, spec):
    """Fold lines, hem shading, seams and zippers — the clothes stop
    being flat shapes. Dark line on light cloth, light line on dark."""
    d = ImageDraw.Draw(im, "RGBA")
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    hx, _, _ = _head(spec)
    face = spec["face"]
    dark = (12, 10, 14)
    light = (255, 255, 255)
    if face == "tammy":
        for fx in (-0.30, 0.0, 0.30):
            spline(d, [(hx + fx * hh, y0 + 2.2 * hh), (hx + (fx + 0.08) * hh, y0 + 2.8 * hh),
                       (hx + fx * hh, y0 + 3.4 * hh)], (70, 60, 75), 2)
        _n()
        # hem shading band along the skirt hem
        d.line([(hx - 0.55 * hh, y0 + 3.82 * hh), (hx + 0.55 * hh, y0 + 3.82 * hh)], fill=dark, width=4)
        _n()
        # off-shoulder edge line
        prof, sh_hw, _, _, _ = _profile(spec)
        sx, sy = _px(spec, 1.32, sh_hw, -1)
        d.line([(sx, sy + 0.08 * hh), (hx + 0.30 * hh, sy + 0.14 * hh)], fill=light, width=2)
        _n()
    elif face == "valerie":
        for fx in (-0.20, 0.20):
            d.line([(hx + fx * hh, y0 + 1.5 * hh), (hx + fx * hh, y0 + 2.3 * hh)], fill=(120, 100, 140), width=2)
        _n()
        for fx in (-0.35, 0.0, 0.35):
            spline(d, [(hx + fx * hh, y0 + 2.5 * hh), (hx + (fx + 0.06) * hh, y0 + 3.1 * hh),
                       (hx + fx * hh, y0 + 3.7 * hh)], (120, 100, 140), 2)
        _n()
        d.line([(hx - 0.55 * hh, y0 + 3.82 * hh), (hx + 0.55 * hh, y0 + 3.82 * hh)], fill=dark, width=4)
        _n()
    elif face == "janae":
        # zipper teeth down the front
        for i in range(6):
            zy = y0 + (1.9 + i * 0.22) * hh
            d.line([(hx - 0.05 * hh, zy), (hx + 0.05 * hh, zy)], fill=(220, 220, 230), width=2)
        _n()
        for fx in (-0.35, 0.35):
            spline(d, [(hx + fx * hh, y0 + 2.2 * hh), (hx + (fx + 0.06) * hh, y0 + 2.9 * hh),
                       (hx + fx * hh, y0 + 3.5 * hh)], (80, 75, 85), 2)
        _n()
        d.line([(hx - 0.45 * hh, y0 + 2.4 * hh), (hx + 0.45 * hh, y0 + 2.4 * hh)], fill=(255, 214, 120), width=3)
        _n()
    else:  # quezada
        # jacket pocket + flap
        d.rectangle([hx + 0.28 * hh, y0 + 2.6 * hh, hx + 0.62 * hh, y0 + 2.95 * hh],
                    outline=(200, 200, 210), width=2)
        d.line([(hx + 0.28 * hh, y0 + 2.6 * hh), (hx + 0.62 * hh, y0 + 2.6 * hh)], fill=(200, 200, 210), width=3)
        _n()
        d.line([(hx - 0.30 * hh, y0 + 1.35 * hh), (hx - 0.10 * hh, y0 + 1.55 * hh)], fill=light, width=2)
        _n()
        for fx in (-0.35, 0.35):
            spline(d, [(hx + fx * hh, y0 + 2.0 * hh), (hx + (fx + 0.06) * hh, y0 + 2.7 * hh),
                       (hx + fx * hh, y0 + 3.3 * hh)], (90, 95, 110), 2)
        _n()

# ---------------- the V4 detail pass (all passes, in order) ----------------
def v4_detail_pass(im, spec, skip_near_hand=False):
    """Run every V4 pass on top of a finished V3 figure. Returns the
    number of detail elements added (the V4 layer count for this figure)."""
    LAYERS[0] = 0
    v4_cel_shade(im, spec)
    v4_rim_light(im, spec)
    v4_outline_weight(im, spec)
    v4_face_detail(im, spec)
    v4_hands(im, spec, skip_near=skip_near_hand)
    v4_feet(im, spec)
    v4_hair_detail(im, spec)
    v4_folds(im, spec)
    return LAYERS[0]

def v4_figure(im, spec, skip_near_hand=False):
    """One V4 figure: V3 mannequin + all V4 detail passes. Returns the
    V4 layer count for this figure."""
    figure(im, spec)
    front_hair_and_face(im, spec)
    return v4_detail_pass(im, spec, skip_near_hand=skip_near_hand)

# ---------------- V4 specs (V3 canon + the owner corrections) ----------------
# Quezada: PALE skin (208, 172, 140) — the V3 (132, 88, 60) was too dark.
# Sway 16 (was 10-12): stronger line of action.
TAMMY = dict(skin=(168, 112, 78), hair=((52, 96, 214), (28, 58, 150), (120, 165, 255)),
             thick=0.0, face="tammy", hair_style="tammy", outfit="tammy",
             torso=(24, 20, 30), sleeve=(24, 20, 30), legs=(168, 112, 78))
VALERIE = dict(skin=(112, 72, 50), hair=((28, 22, 30), (14, 11, 16), (115, 100, 120)),
               thick=0.0, face="valerie", hair_style="valerie", outfit="valerie",
               torso=(18, 14, 22), sleeve=(18, 14, 22), legs=(112, 72, 50))
JANAE = dict(skin=(178, 122, 84), hair=((22, 18, 24), (10, 8, 12), (125, 108, 118)),
             thick=0.55, face="janae", hair_style="janae", outfit="janae",
             torso=(28, 26, 32), sleeve=(28, 26, 32), legs=(32, 34, 48))
QUEZADA = dict(skin=(208, 172, 140), hair=((32, 26, 22), (16, 12, 10), (145, 115, 85)),
               thick=0.0, face="quezada", hair_style="dreads", outfit="quezada",
               torso=(30, 32, 44), sleeve=(30, 32, 44), legs=(34, 38, 56))

def _fig(im, spec, pose, sway=16, cx=300, top=100, Hf=590):
    s = dict(spec)
    s.update(cx=cx, top=top, Hf=Hf, sway=sway, pose=pose)
    return v4_figure(im, s)

def _base(top, bot):
    im = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(im)
    vgrad(d, top, bot)
    return im, d

def _tablet(im, spec):
    """Tammy's tablet, low at her side (canon: 001R). Same as V3."""
    d = ImageDraw.Draw(im, "RGBA")
    hh = 590 / 7.0
    hx = 300 + _sway_at(0.5, 16)
    tx, ty = hx - 0.62 * hh, 100 + 3.45 * hh
    tab = Image.new("RGBA", (120, 150), (0, 0, 0, 0))
    td = ImageDraw.Draw(tab)
    td.rounded_rectangle([4, 4, 116, 146], radius=12, fill=(20, 18, 30, 255), outline=(255, 120, 170, 255), width=4)
    td.rectangle([16, 16, 104, 122], fill=(40, 60, 110, 255))
    td.line([(30, 40), (90, 40)], fill=(255, 255, 255, 200), width=3)
    td.line([(30, 60), (75, 60)], fill=(255, 255, 255, 140), width=3)
    tab = tab.rotate(12, expand=True, resample=Image.BICUBIC)
    im.paste(tab, (int(tx - tab.width / 2), int(ty - tab.height / 2)), tab)

# ---------------- the four V4 demo posters (same backgrounds as V3) ----------------
def v4_tammy():
    """TAMMY — same pink rays + halftone + sparkles as the V3 demo; the
    figure is V4. WALL (Python poster of anyone is wall-safe)."""
    im, d = _base((255, 214, 228), (255, 150, 190))
    rays(d, 300, 300, 16, (255, 236, 242), (255, 190, 212))
    rnd = random.Random(201)
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 90), rnd, 1.5, 4.5)
    for (x, y, s) in [(70, 120, 12), (520, 90, 10), (90, 420, 9), (520, 480, 11), (470, 180, 8), (120, 240, 7)]:
        sparkle(d, x, y, s, (255, 255, 255))
    n = _fig(im, TAMMY, pose="relaxed")
    _tablet(im, TAMMY)
    soft_ellipse(im, 300, 700, 120, 12, (0, 0, 0), 45)
    band2(ImageDraw.Draw(im), "TAMMY", "dear diary")
    border2(ImageDraw.Draw(im), (255, 255, 255))
    return im, n

def v4_valerie():
    """VALERIE — same dark purple + glow + moon as the V3 demo; V4 figure. WALL."""
    im, d = _base((38, 22, 58), (12, 8, 20))
    rgrad(d, 300, 380, 360, (96, 62, 138), (38, 22, 58))
    moon(d, 470, 110, 62, (245, 240, 220), (38, 22, 58))
    rnd = random.Random(202)
    halftone(d, (0, 60, W, 300), 30, (255, 255, 255, 70), rnd, 1.0, 3.0)
    for (x, y, s) in [(80, 140, 9), (150, 90, 7), (90, 300, 8), (510, 260, 9), (430, 420, 7)]:
        sparkle(d, x, y, s, (220, 200, 255))
    n = _fig(im, VALERIE, pose="arms_out")
    band2(ImageDraw.Draw(im), "VALERIE", "the rival")
    border2(ImageDraw.Draw(im), (200, 170, 255))
    return im, n

def v4_janae():
    """JANAE — same teal + gold stars as the V3 demo; V4 figure. Label
    JANAE (not JAE — the name rule). WALL."""
    im, d = _base((16, 90, 96), (8, 44, 52))
    hgrad(d, (16, 90, 96), (24, 120, 110), 0, W, 0, 560)
    rnd = random.Random(203)
    for (x, y, s) in [(80, 110, 11), (520, 100, 10), (90, 380, 9), (515, 420, 10), (470, 200, 8)]:
        star(d, x, y, s, (255, 214, 120))
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 60), rnd, 1.5, 4.0)
    n = _fig(im, JANAE, pose="hands_hips")
    soft_ellipse(im, 300, 700, 135, 13, (0, 0, 0), 60)
    band2(ImageDraw.Draw(im), "JANAE", "buckle up")
    border2(ImageDraw.Draw(im), (255, 214, 120))
    return im, n

def v4_quezada():
    """QUEZADA — same dark + nigi/ara glows as the V3 demo; V4 figure
    with PALE skin (owner correction). Same relaxed pose as V3 so the
    comparison is direct — the foreshortened point lands in the pack.
    WALL."""
    im, d = _base((18, 18, 34), (8, 8, 16))
    rgrad(d, 130, 300, 260, (60, 90, 220), (18, 18, 34))
    rgrad(d, 480, 340, 240, (200, 50, 60), (18, 18, 34))
    rnd = random.Random(204)
    noise(d, (0, 0, W, 714), (255, 255, 255, 60), rnd, 220)
    for (x, y, s) in [(90, 120, 9), (510, 110, 9), (80, 480, 8)]:
        sparkle(d, x, y, s, (200, 210, 255))
    n = _fig(im, QUEZADA, pose="relaxed")
    soft_ellipse(im, 300, 700, 135, 13, (0, 0, 0), 60)
    band2(ImageDraw.Draw(im), "QUEZADA", "nigi · ara")
    border2(ImageDraw.Draw(im), (160, 180, 255))
    return im, n

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("figure_v4_tammy", v4_tammy), ("figure_v4_valerie", v4_valerie),
                     ("figure_v4_janae", v4_janae), ("figure_v4_quezada", v4_quezada)]:
        im, n = fn()
        p = os.path.join(OUT, name + ".png")
        im.save(p)
        print(f"{name} | V4 detail elements added: {n} | {os.path.getsize(p)} bytes")
    # contact sheet: 4 demos in a row
    sheet = Image.new("RGB", (1200, 430), (255, 255, 255))
    for i, name in enumerate(["figure_v4_tammy", "figure_v4_valerie", "figure_v4_janae", "figure_v4_quezada"]):
        im = Image.open(os.path.join(OUT, name + ".png"))
        im.thumbnail((290, 411))
        sheet.paste(im, (i * 300 + 5, 5))
    sheet.save(os.path.join(OUT, "contact-sheet-v4-demos.jpg"), quality=88)
    print("contact-sheet-v4-demos.jpg", os.path.getsize(os.path.join(OUT, "contact-sheet-v4-demos.jpg")), "bytes")

