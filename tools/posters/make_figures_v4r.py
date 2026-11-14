#!/usr/bin/env python3
"""V4 REDO — CHARACTER FIGURES REBUILT FROM SHAPES.
Owner verdict 2026-11-14 ~14:31 CT: the V4 character posters are DENIED —
the "upgrade" put black lines over the same V3 mannequin, and the lines do
not look good. Not an upgrade, a downgrade. The 18 motif posters are
APPROVED and are NOT touched.

Owner's direction: there is only so far you can go with simple characters.
To make simplicity look good you have to go for DIFFERENT SHAPES — more
complex shapes, more complex lines. You cannot just add lines to a circle
and have it become better. You have to start ADDING shapes — ovals, heart
shapes, triangles — to give it more than just being a circle.

Owner's added direction ~14:32 CT: watch the official "How to make an
Anime girl" videos (Kumo Blender, YouTube Zypg4G1UKtQ; Kensyouen_Y) and
use them to shape the body and face better. THE HAIR IS THE BEST PART —
keep the hair approach. Everything else is bad: bad body, bad physique,
bad everything. The videos teach the CONSTRUCTION, our characters supply
the identity. Canon wins wherever it conflicts with a video (never slim
a character to match a video).

METHOD (SHAPE-LANGUAGE-V4-REDO.md, researched from the videos own-eyes):
Kumo builds the FACE from features first — one eye (a circle extruded
into a sphere), then the nose, then the mouth, then the jaw connects
everything; the eye is a HOLE and a stack of CONCENTRIC SHAPES (almond,
iris disc, rings, pupil, two hard highlights, thick upper lash band);
the head is a cranium + a jaw (anime atari: circle + jaw triangle);
the body is a real hourglass built base-first (shoulders -> narrow
waist -> wide hips, breasts as distinct rounded shapes); hair is
strands over a volume; clothes are shapes built from the body.
Kensyouen_Y / 2AM: nose is an oval/teardrop blockout (a shape), lips
are TWO separate shapes, the frontal face is almost flat, arms/legs
come LAST, A-pose beats T-pose.

So this builder REPLACES the V3 figure() + front_hair_and_face() with a
shape-language builder: EVERY region is MULTIPLE OVERLAPPING DISTINCT
SHAPES, each a different shape type, each visible in the silhouette.
If a region is still one filled spline, it fails. The 7-head proportions,
the line of action (sway), the poses, the backgrounds, the specs and the
canon all stay the same, so the 12 pack posters compare directly.

KEPT (verbatim or reused): V3 hair (all of it — owner: best part), V3
clothing overlays, V3 shoes, V3 face details (Tammy cross tattoo + nose
piercing, Quezada septum ring + neck tattoo, Janae hoops, chokers,
Valerie nose + fangs), V4 _lash, V4 hands (palm + fingers), V4 feet,
V4 hair detail, V4 folds, V4 rim light, V4 cel-shadow tone logic.
REPLACED: torso spline -> ribcage oval + waist trapezoid + hip heart +
bust ovals + shoulder ovals; face oval -> cranium oval + jaw triangle +
cheek ovals + chin; anime_eye -> concentric eye shapes; single tapered
limbs -> segmented capsules with elbow/knee circles; the heavy black
outline pass (v4_outline_weight is NOT reused — that was the denied
look) -> per-shape thin outlines in each shape's own dark tone.

CANON (binding): JANAE is her name ("Jae" is only a nickname — never
the primary name). Quezada is LIGHT-SKINNED, pale like his original art
(paler tan fine, NEVER darker brown) — pale skin (208, 172, 140).
Tammy/Janae thick, never slimmed, skin tone held. Valerie: eyes covered
by her hair, yaeba fangs where the mouth shows, thick, never slimmed.
Bleached dread tips canon.
WALL RULE (owner 2026-11-14 ~14:09 CT): real-art posters on Tammy's
wall are HERSELF ONLY; Python-script posters of anybody are wall-safe.
All V4 REDO Python figure posters are WALL.
PIL only, deterministic — re-run md5-identical. 600x850 PNG.
Usage: python3 make_figures_v4r.py [outdir]
"""
import math, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_figures_v3 import (vgrad, hgrad, rgrad, rays, star, sparkle, heart,
    moon, halftone, noise, band2, border2, font, catmull, spline, spline_poly,
    spline_outline, soft_ellipse, ellipse_tile, tapered_limb, limb_poly,
    _sway_at, _shade)
from make_figures_v4 import (TAMMY, VALERIE, JANAE, QUEZADA, _arm_pts, _head,
    _profile, _px, _cel_shadow, _cel_hi, _soft_poly, v4_hands,
    v4_feet, v4_hair_detail, v4_folds, _tablet)
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 600, 850
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures_v4r")
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# ---------------- shape counter ----------------
# "Shapes" = named construction shapes in the figure (cranium, jaw, each
# cheek, each bust oval, each limb segment, each joint circle...). The
# detail passes count separately (V4's LAYERS counter, reused here).
SHAPES = [0]
LAYERS = [0]

def _s(k=1):
    SHAPES[0] += k

def _n(k=1):
    LAYERS[0] += k

def _outline(col):
    """Per-shape outline tone: a darker partner of the shape's own fill
    for LIGHT fills; a LIGHTER edge for DARK fills (a dark edge on a dark
    fill is invisible — the shape never separates). This is what replaces
    the denied heavy black shell."""
    return _shade(col, 1.6) if sum(col) < 120 else _shade(col, 0.55)

# ---------------- hair, back mass (V3 verbatim — owner: hair is the best part) ----------------
def _back_hair(im, spec):
    d = ImageDraw.Draw(im, "RGBA")
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    hair_b, hair_d, hair_l = spec["hair"]
    hx = cx + _sway_at(0.5, sway)
    if spec["hair_style"] == "dreads":
        for i in range(7):
            a = -0.9 + i * 0.3
            bx = hx + math.sin(a) * 0.55 * hh
            pts = [(bx, y0 + 0.1 * hh), (hx + math.sin(a) * 0.95 * hh, y0 + 1.3 * hh),
                   (hx + math.sin(a) * 1.05 * hh, y0 + 2.3 * hh)]
            tapered_limb(d, pts, 0.16 * hh, 0.09 * hh, hair_d)
    else:
        hair_len = {"tammy": 2.9, "valerie": 3.4, "janae": 3.9}.get(spec["hair_style"], 3.0)
        hw_top = 1.02 if spec["hair_style"] == "valerie" else 0.92
        back = [(hx - 0.30 * hh, y0 - 0.12 * hh), (hx - hw_top * hh, y0 + 0.35 * hh),
                (hx - 1.08 * hh, y0 + 1.3 * hh), (hx - 0.98 * hh, y0 + hair_len * hh),
                (hx - 0.45 * hh, y0 + (hair_len + 0.10) * hh), (hx, y0 + (hair_len + 0.32) * hh),
                (hx + 0.45 * hh, y0 + (hair_len + 0.10) * hh),
                (hx + 0.98 * hh, y0 + hair_len * hh), (hx + 1.08 * hh, y0 + 1.3 * hh),
                (hx + hw_top * hh, y0 + 0.35 * hh), (hx + 0.30 * hh, y0 - 0.12 * hh)]
        spline_poly(d, back, hair_d)
        inner = [(hx - 0.25 * hh, y0 - 0.10 * hh), (hx - 0.88 * hh, y0 + 0.4 * hh),
                 (hx - 0.95 * hh, y0 + 1.3 * hh), (hx - 0.85 * hh, y0 + (hair_len - 0.1) * hh),
                 (hx + 0.85 * hh, y0 + (hair_len - 0.1) * hh), (hx + 0.95 * hh, y0 + 1.3 * hh),
                 (hx + 0.88 * hh, y0 + 0.4 * hh), (hx + 0.25 * hh, y0 - 0.10 * hh)]
        spline_poly(d, inner, hair_b)
        for fx in (-0.55, -0.2, 0.2, 0.55):
            spline(d, [(hx + fx * hh, y0 + 0.5 * hh), (hx + fx * 1.05 * hh, y0 + 1.6 * hh),
                       (hx + fx * 0.95 * hh, y0 + (hair_len - 0.2) * hh)], hair_l, 3)
        if spec["hair_style"] == "valerie":
            for i in range(7):
                bx = hx + (-0.85 + i * 0.28) * hh
                d.ellipse([bx - 0.14 * hh, y0 + (hair_len - 0.1) * hh, bx + 0.14 * hh, y0 + (hair_len + 0.18) * hh], fill=hair_b)
    _s(3)  # back mass + inner mass + strand set (hair is kept, not rebuilt)

# ---------------- arms + legs, SEGMENTED (2AM: arms/legs last, joints visible) ----------------
def _arm_segments(d, spec, side, pose, sleeve_col, shade_f=1.0):
    """Upper-arm capsule + elbow CIRCLE + forearm capsule. The joint is a
    visible shape, not a bend in one tube."""
    pts = _arm_pts(spec, side, pose)
    col = _shade(sleeve_col, shade_f)
    hh = spec["Hf"] / 7.0
    face = spec["face"]
    if face == "valerie":
        # bell sleeves: narrow at the shoulder, WIDE at the wrist
        tapered_limb(d, pts[:2], 0.26 * hh, 0.30 * hh, col)
        _s()
        d.ellipse([pts[1][0] - 0.13 * hh, pts[1][1] - 0.13 * hh,
                   pts[1][0] + 0.13 * hh, pts[1][1] + 0.13 * hh], fill=col)
        _s()
        tapered_limb(d, pts[1:], 0.30 * hh, 0.55 * hh, col)
        _s()
    else:
        tapered_limb(d, pts[:2], 0.30 * hh, 0.20 * hh, col)
        _s()
        d.ellipse([pts[1][0] - 0.10 * hh, pts[1][1] - 0.10 * hh,
                   pts[1][0] + 0.10 * hh, pts[1][1] + 0.10 * hh], fill=col)
        _s()
        tapered_limb(d, pts[1:], 0.20 * hh, 0.14 * hh, col)
        _s()
    return pts

def _leg_segments(d, spec, side):
    """Thigh capsule + knee CIRCLE + calf capsule. The knee is a shape."""
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    thick = spec.get("thick", 0.0)
    leg_col = spec["legs"]
    thigh_w = (0.48 + 0.08 * thick) * hh
    hipx = cx + _sway_at(3.9, sway) + side * 0.30 * hh
    kx = cx + _sway_at(5.5, sway) + side * 0.26 * hh
    ax = cx + side * 0.15 * hh
    tapered_limb(d, [(hipx, y0 + 3.9 * hh), (kx, y0 + 5.5 * hh)], thigh_w, 0.28 * hh, leg_col)
    _s()
    d.ellipse([kx - 0.10 * hh, y0 + 5.40 * hh, kx + 0.10 * hh, y0 + 5.60 * hh], fill=leg_col)
    _s()
    tapered_limb(d, [(kx, y0 + 5.5 * hh), (ax, y0 + 6.72 * hh)], 0.28 * hh, 0.18 * hh, leg_col)
    _s()

# ---------------- torso: THREE shapes + bust ovals + shoulder ovals ----------------
def _torso_shapes(d, spec):
    """The bean, SPLIT: ribcage oval + waist trapezoid + hip heart.
    Each shape has its own tone step (dark outfits separate by tone,
    not by a dark edge — a dark edge on dark cloth is invisible).
    The BUST ovals live in _garment_shapes (after the outfit overlays)
    because the garment covers them — the bust shows THROUGH the top.
    The hip heart shows below the garment where there is no skirt
    (Janae) and at the edges elsewhere."""
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    face = spec["face"]
    torso_col = spec["torso"]
    prof, sh_hw, bust_hw, waist_hw, hip_hw = _profile(spec)

    # 1. HIPS — a wide HEART / rounded triangle, point at the hem.
    #    Drawn first (back-most torso shape); the waist overlaps its top.
    #    TONE STEP: slightly lighter than the waist, so the hip shape
    #    separates from it on dark outfits (a dark edge on dark cloth
    #    is invisible — the separation has to come from tone).
    hip_col = _shade(torso_col, 1.12)
    hip_pts = [_px(spec, 3.3, hip_hw, -1),
               (cx + _sway_at(3.05, sway), y0 + 3.05 * hh),
               _px(spec, 3.3, hip_hw, 1),
               _px(spec, 4.0, 0.40, 1),
               (cx + _sway_at(4.05, sway), y0 + 4.12 * hh),
               _px(spec, 4.0, 0.40, -1)]
    spline_poly(d, hip_pts, hip_col)
    spline_outline(d, hip_pts, _outline(hip_col), 2)
    _s()
    # 2. WAIST — a narrower TRAPEZOID (pinched), the DARKEST torso
    #    shape, so the pinch reads as its own shape, not as a dent in
    #    one tube.
    waist_col = torso_col
    waist_pts = [_px(spec, 2.2, waist_hw, -1), _px(spec, 2.2, waist_hw, 1),
                 _px(spec, 3.1, waist_hw + 0.08, 1), _px(spec, 3.1, waist_hw + 0.08, -1)]
    d.polygon(waist_pts, fill=waist_col, outline=_outline(waist_col))
    _s()
    # 3. RIBCAGE — a wide OVAL/egg, shoulders to under-bust. Lighter
    #    than the waist (it catches the light from above).
    rib_col = _shade(torso_col, 1.30)
    rcx, rcy = cx + _sway_at(1.85, sway), y0 + 1.85 * hh
    rrx, rry = sh_hw * 0.92 * hh, 0.62 * hh
    d.ellipse([rcx - rrx, rcy - rry, rcx + rrx, rcy + rry], fill=rib_col, outline=_outline(rib_col), width=2)
    _s()
    # 4. BUST — drawn in _garment_shapes, after the outfit overlays
    #    (the garment covers this layer; the bust shows through the top).
    # 5. SHOULDERS — Tammy only, and NOT as isolated ovals (a round skin
    #    oval on a black torso reads as a floating dot). A bare shoulder
    #    is a short CAPSULE from the neck to the arm — skin, connecting.
    #    The other three wear their garments over the shoulders, so no
    #    separate shoulder shape is drawn for them at all.
    if face == "tammy":
        hx = cx + _sway_at(0.5, sway)
        for side in (-1, 1):
            sx, sy = _px(spec, 1.35, sh_hw * 0.92, side)
            tapered_limb(d, [(hx + side * 0.12 * hh, y0 + 1.12 * hh), (sx, sy)],
                         0.22 * hh, 0.16 * hh, spec["skin"])
            _s()
    # 6. COLLARBONES — two thin TRIANGLE wedges below the neck (Tammy
    #    only: her shoulders are bare, so the collarbones show).
    if face == "tammy":
        hx = cx + _sway_at(0.5, sway)
        for side in (-1, 1):
            d.polygon([(hx + side * 0.05 * hh, y0 + 1.32 * hh),
                       (hx + side * 0.24 * hh, y0 + 1.34 * hh),
                       (hx + side * 0.22 * hh, y0 + 1.42 * hh)], fill=_shade(spec["skin"], 0.82))
            _s()

# ---------------- clothing overlays (V3 verbatim — garment shapes) ----------------
def _outfit(d, spec):
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    prof, sh_hw, bust_hw, waist_hw, hip_hw = _profile(spec)

    def px(yh, hw, side):
        return (cx + _sway_at(yh, sway) + side * hw * hh, y0 + yh * hh)

    o = spec["outfit"]
    if o == "tammy":
        sw = [(px(1.55, 0.72, -1)), (px(1.5, 0.80, 1)), (px(2.0, bust_hw + 0.04, 1)),
              (px(2.9, waist_hw + 0.06, 1)), (px(3.15, waist_hw + 0.10, 1)),
              (px(3.15, waist_hw + 0.10, -1)), (px(2.9, waist_hw + 0.06, -1)),
              (px(2.0, bust_hw + 0.04, -1))]
        spline_poly(d, sw, (24, 20, 30))
        sk = [(px(3.1, waist_hw + 0.08, -1)), (px(3.1, waist_hw + 0.08, 1)),
              (px(4.15, hip_hw + 0.10, 1)), (px(4.15, hip_hw + 0.10, -1))]
        spline_poly(d, sk, (36, 30, 44))
        d.line([(px(4.15, hip_hw + 0.10, -1)[0], y0 + 4.15 * hh), (px(4.15, hip_hw + 0.10, 1)[0], y0 + 4.15 * hh)], fill=(96, 86, 108), width=3)
    elif o == "valerie":
        co = [(px(1.5, 0.78, -1)), (px(1.5, 0.78, 1)), (px(2.05, bust_hw + 0.03, 1)),
              (px(2.9, waist_hw + 0.02, 1)), (px(3.3, waist_hw + 0.08, 1)),
              (px(3.3, waist_hw + 0.08, -1)), (px(2.9, waist_hw + 0.02, -1)),
              (px(2.05, bust_hw + 0.03, -1))]
        spline_poly(d, co, (18, 14, 22))
        lx = cx + _sway_at(2.4, sway)
        d.line([(lx, y0 + 1.7 * hh), (lx, y0 + 3.2 * hh)], fill=(200, 200, 210), width=3)
        for yy in (1.9, 2.2, 2.5, 2.8, 3.1):
            xx = cx + _sway_at(yy, sway)
            d.line([(xx - 0.09 * hh, y0 + yy * hh), (xx + 0.09 * hh, y0 + (yy + 0.12) * hh)], fill=(200, 200, 210), width=2)
            d.line([(xx + 0.09 * hh, y0 + yy * hh), (xx - 0.09 * hh, y0 + (yy + 0.12) * hh)], fill=(200, 200, 210), width=2)
        sk = [(px(3.3, waist_hw + 0.06, -1)), (px(3.3, waist_hw + 0.06, 1)),
              (px(4.1, hip_hw + 0.14, 1)), (px(4.1, hip_hw + 0.14, -1))]
        spline_poly(d, sk, (18, 14, 22))
        for i in range(5):
            fx = -0.5 + i * 0.25
            x0 = cx + _sway_at(3.7, sway) + fx * hip_hw * hh
            d.line([(cx + _sway_at(3.3, sway) + fx * 0.6 * hh, y0 + 3.3 * hh), (x0, y0 + 4.1 * hh)], fill=(60, 50, 70), width=2)
    elif o == "janae":
        tp = [(px(1.5, 0.80, -1)), (px(1.5, 0.80, 1)), (px(2.05, bust_hw + 0.03, 1)),
              (px(2.9, waist_hw + 0.05, 1)), (px(3.15, waist_hw + 0.08, 1)),
              (px(3.15, waist_hw + 0.08, -1)), (px(2.9, waist_hw + 0.05, -1)),
              (px(2.05, bust_hw + 0.03, -1))]
        spline_poly(d, tp, (28, 26, 32))
        zx = cx + _sway_at(2.4, sway)
        d.line([(zx, y0 + 1.55 * hh), (zx, y0 + 3.1 * hh)], fill=(210, 210, 220), width=3)
        d.rectangle([zx - 0.06 * hh, y0 + 2.35 * hh, zx + 0.06 * hh, y0 + 2.5 * hh], fill=(230, 230, 235))
        bx0, bx1 = px(2.98, waist_hw + 0.10, -1), px(2.98, waist_hw + 0.10, 1)
        d.polygon([(bx0[0], y0 + 2.82 * hh), (bx1[0], y0 + 2.82 * hh),
                   (bx1[0], y0 + 3.14 * hh), (bx0[0], y0 + 3.14 * hh)], fill=(20, 18, 26))
        bcx, bcy = cx + _sway_at(2.98, sway), y0 + 2.98 * hh
        star(d, bcx, bcy, 0.22 * hh, (235, 235, 240))
        star(d, bcx, bcy, 0.13 * hh, (20, 18, 26))
    else:  # quezada — dark jacket, zipper, pocket
        jk = [(px(1.5, 0.82, -1)), (px(1.5, 0.82, 1)), (px(2.05, bust_hw + 0.03, 1)),
              (px(2.9, waist_hw + 0.06, 1)), (px(3.4, waist_hw + 0.10, 1)),
              (px(3.4, waist_hw + 0.10, -1)), (px(2.9, waist_hw + 0.06, -1)),
              (px(2.05, bust_hw + 0.03, -1))]
        spline_poly(d, jk, (30, 32, 44))
        zx = cx + _sway_at(2.4, sway)
        d.line([(zx, y0 + 1.55 * hh), (zx, y0 + 3.35 * hh)], fill=(200, 200, 210), width=3)
    _s(2)  # garment top + skirt/jacket shapes

# ---------------- garment shapes: bust + waist + ribcage light, ON the garment ----------------
def _garment_shapes(d, im, spec):
    """The torso's shapes, as they show THROUGH the garment (the outfit
    overlays cover the under-torso layer, so the shapes have to live
    here, on top of the cloth). Without these the torso is one black
    column — the denied V3 look. Three shapes:
    - BUST: two separate ovals, clearly lighter (they catch the light).
    - WAIST: a darker trapezoid patch over the waist — the pinch.
    - RIBCAGE LIGHT: a soft lighter patch on the upper-left chest.
    All in the garment's own tone family, so they read as the body
    under the cloth, not as separate clothes."""
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    face = spec["face"]
    torso_col = spec["torso"]
    prof, sh_hw, bust_hw, waist_hw, hip_hw = _profile(spec)
    # bust ovals (2AM's radial breast flow) — full Tammy/Janae, flatter Valerie/Quezada.
    # SUBTLE tone step (round 2 used _cel_hi and the ovals read as two
    # grey balls on the chest). No outline — the tone difference IS the
    # separation. Slightly smaller and lower than round 2.
    bust_col = _shade(torso_col, 1.5)
    brx, bry = (0.30 * hh, 0.20 * hh) if face in ("tammy", "janae") else (0.22 * hh, 0.15 * hh)
    for side in (-1, 1):
        bx = cx + _sway_at(2.15, sway) + side * 0.30 * hh
        by = y0 + 2.15 * hh
        d.ellipse([bx - brx, by - bry, bx + brx, by + bry], fill=bust_col)
        _s()
    # waist pinch: a darker trapezoid over the waist region
    waist_col = _shade(torso_col, 0.70)
    d.polygon([_px(spec, 2.45, waist_hw + 0.04, -1), _px(spec, 2.45, waist_hw + 0.04, 1),
               _px(spec, 3.10, waist_hw + 0.08, 1), _px(spec, 3.10, waist_hw + 0.08, -1)],
              fill=waist_col)
    _s()
    # ribcage light: soft lighter patch on the upper-left chest
    soft_ellipse(im, cx + _sway_at(1.75, sway) - 0.30 * hh, y0 + 1.75 * hh,
                 0.34 * hh, 0.30 * hh, tuple(min(255, int(c * 1.6) + 20) for c in torso_col), 70)
    _s()

# ---------------- shoes (V3 verbatim — the shoe is already a wedge shape) ----------------
def _shoes(d, spec):
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    o = spec["outfit"]
    for side in (-1, 1):
        ax = cx + side * 0.15 * hh
        ay = y0 + 6.72 * hh
        if o == "tammy":
            d.polygon([(ax - 0.13 * hh, ay - 0.25 * hh), (ax + 0.13 * hh, ay - 0.25 * hh),
                       (ax + 0.16 * hh, ay + 0.10 * hh), (ax + 0.34 * hh, ay + 0.10 * hh),
                       (ax + 0.34 * hh, ay + 0.28 * hh), (ax - 0.16 * hh, ay + 0.28 * hh)], fill=(16, 14, 20))
        elif o == "valerie":
            kx = cx + _sway_at(5.5, sway) + side * 0.26 * hh
            d.polygon([(kx - 0.20 * hh, y0 + 5.0 * hh), (kx + 0.20 * hh, y0 + 5.0 * hh),
                       (ax + 0.15 * hh, ay + 0.10 * hh), (ax + 0.34 * hh, ay + 0.10 * hh),
                       (ax + 0.34 * hh, ay + 0.28 * hh), (ax - 0.16 * hh, ay + 0.28 * hh)], fill=(14, 12, 18))
        elif o == "janae":
            d.polygon([(ax - 0.13 * hh, ay - 0.12 * hh), (ax + 0.13 * hh, ay - 0.12 * hh),
                       (ax + 0.30 * hh, ay + 0.14 * hh), (ax - 0.15 * hh, ay + 0.14 * hh)], fill=(30, 26, 34))
        else:
            d.polygon([(ax - 0.14 * hh, ay - 0.15 * hh), (ax + 0.14 * hh, ay - 0.15 * hh),
                       (ax + 0.32 * hh, ay + 0.16 * hh), (ax - 0.16 * hh, ay + 0.16 * hh)], fill=(22, 20, 28))
        sole_y = ay + (0.28 if o in ("tammy", "valerie") else 0.16 if o == "quezada" else 0.14) * hh
        d.line([(ax - 0.16 * hh, sole_y), (ax + 0.34 * hh, sole_y)], fill=(120, 115, 125), width=3)
    _s(2)

# ---------------- head: cranium + jaw + cheeks + chin (anime atari) ----------------
def _head_shapes(d, im, spec):
    """The head is an ASSEMBLY, not one oval: cranium oval + jaw triangle
    + cheek ovals + chin. The seam between cranium and jaw is the
    cheekbone line — visible, because the shapes meet, not merge."""
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    skin = spec["skin"]
    face = spec["face"]
    hx = cx + _sway_at(0.5, sway)
    # 1. CRANIUM — a wide OVAL (wider than tall), the top of the head.
    d.ellipse([hx - 0.50 * hh, y0 - 0.04 * hh, hx + 0.50 * hh, y0 + 0.88 * hh],
              fill=skin, outline=_outline(skin), width=2)
    _s()
    # 2. JAW — a TRIANGLE/HEART below the cranium, angling in to a chin
    #    point. Its top edge hides inside the cranium; its lower curve
    #    gets its own thin outline (the jaw line).
    jaw_pts = [(hx - 0.42 * hh, y0 + 0.55 * hh), (hx - 0.36 * hh, y0 + 0.78 * hh),
               (hx - 0.17 * hh, y0 + 0.95 * hh), (hx, y0 + 1.02 * hh),
               (hx + 0.17 * hh, y0 + 0.95 * hh), (hx + 0.36 * hh, y0 + 0.78 * hh),
               (hx + 0.42 * hh, y0 + 0.55 * hh)]
    spline_poly(d, jaw_pts, skin)
    _s()
    spline(d, jaw_pts[1:6], _outline(skin), 2)  # jaw line, lower curve only
    _s()
    # 3. CHEEKS — two small OVALS on the jaw sides (cheek fullness).
    #    Tammy/Janae full (never a sharp V); Quezada subtler.
    crx = 0.15 * hh if face in ("tammy", "janae") else 0.11 * hh
    cheek_col = _shade(skin, 1.04)
    for side in (-1, 1):
        cxp = hx + side * 0.30 * hh
        cyp = y0 + 0.74 * hh
        d.ellipse([cxp - crx, cyp - 0.09 * hh, cxp + crx, cyp + 0.09 * hh], fill=cheek_col)
        _s()
    # 4. CHIN — a small rounded triangle/heart at the bottom point.
    d.ellipse([hx - 0.09 * hh, y0 + 0.94 * hh, hx + 0.09 * hh, y0 + 1.04 * hh], fill=skin)
    _s()
    # 5. EARS — small ovals on the sides.
    for side in (-1, 1):
        d.ellipse([hx + side * 0.44 * hh - 0.06 * hh, y0 + 0.48 * hh,
                   hx + side * 0.44 * hh + 0.06 * hh, y0 + 0.66 * hh], fill=skin)
        _s()
    return hx

# ---------------- front hair (V3 verbatim — owner: hair is the best part) ----------------
def _front_hair(d, spec, hx):
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    hair_b, hair_d, hair_l = spec["hair"]
    face = spec["face"]
    cap = [(hx - 0.46 * hh, y0 + 0.44 * hh), (hx - 0.44 * hh, y0 + 0.10 * hh),
           (hx - 0.28 * hh, y0 - 0.08 * hh), (hx, y0 - 0.14 * hh),
           (hx + 0.28 * hh, y0 - 0.08 * hh), (hx + 0.44 * hh, y0 + 0.10 * hh),
           (hx + 0.46 * hh, y0 + 0.44 * hh), (hx + 0.30 * hh, y0 + 0.28 * hh),
           (hx, y0 + 0.22 * hh), (hx - 0.30 * hh, y0 + 0.28 * hh)]
    spline_poly(d, cap, hair_b)
    if face == "valerie":
        bangs = [(hx - 0.45 * hh, y0 + 0.12 * hh), (hx + 0.45 * hh, y0 + 0.12 * hh),
                 (hx + 0.45 * hh, y0 + 0.66 * hh), (hx + 0.22 * hh, y0 + 0.60 * hh),
                 (hx, y0 + 0.70 * hh), (hx - 0.22 * hh, y0 + 0.60 * hh),
                 (hx - 0.45 * hh, y0 + 0.66 * hh)]
        spline_poly(d, bangs, hair_b)
        for fx in (-0.3, -0.1, 0.1, 0.3):
            spline(d, [(hx + fx * hh, y0 + 0.2 * hh), (hx + fx * 1.05 * hh, y0 + 0.45 * hh),
                       (hx + fx * 0.95 * hh, y0 + 0.68 * hh)], hair_l, 2)
    elif face == "tammy":
        fr = [(hx - 0.44 * hh, y0 + 0.30 * hh), (hx - 0.30 * hh, y0 + 0.08 * hh),
              (hx, y0 + 0.02 * hh), (hx + 0.30 * hh, y0 + 0.08 * hh),
              (hx + 0.44 * hh, y0 + 0.30 * hh), (hx + 0.26 * hh, y0 + 0.42 * hh),
              (hx + 0.06 * hh, y0 + 0.33 * hh), (hx - 0.14 * hh, y0 + 0.44 * hh),
              (hx - 0.32 * hh, y0 + 0.35 * hh)]
        spline_poly(d, fr, hair_b)
    elif face == "janae":
        for side in (-1, 1):
            fr = [(hx, y0 + 0.04 * hh), (hx + side * 0.42 * hh, y0 + 0.12 * hh),
                  (hx + side * 0.44 * hh, y0 + 0.40 * hh), (hx + side * 0.20 * hh, y0 + 0.44 * hh),
                  (hx + side * 0.06 * hh, y0 + 0.30 * hh)]
            spline_poly(d, fr, hair_b)
    else:  # quezada — short fringe + dread locks hanging in front of the face
        fr = [(hx - 0.42 * hh, y0 + 0.32 * hh), (hx - 0.25 * hh, y0 + 0.10 * hh),
              (hx, y0 + 0.06 * hh), (hx + 0.25 * hh, y0 + 0.10 * hh),
              (hx + 0.42 * hh, y0 + 0.32 * hh), (hx + 0.2 * hh, y0 + 0.40 * hh),
              (hx, y0 + 0.34 * hh), (hx - 0.2 * hh, y0 + 0.40 * hh)]
        spline_poly(d, fr, hair_b)
    if spec["hair_style"] == "dreads":
        tips = [(235, 235, 230), (230, 200, 130), (255, 150, 180), (120, 170, 255)]
        for side in (-1, 1):
            for i, off in enumerate((0.30, 0.48)):
                bx = hx + side * off * hh
                pts = [(bx, y0 + 0.15 * hh), (hx + side * (off + 0.12) * hh, y0 + 1.1 * hh),
                       (hx + side * (off + 0.05) * hh, y0 + 1.9 * hh)]
                tapered_limb(d, pts, 0.13 * hh, 0.07 * hh, hair_d)
                (ax_, ay_), (bx_, by_) = pts[-2], pts[-1]
                dx_, dy_ = bx_ - ax_, by_ - ay_
                ln_ = math.hypot(dx_, dy_) or 1.0
                ex_, ey_ = bx_ + dx_ / ln_ * 0.22 * hh, by_ + dy_ / ln_ * 0.22 * hh
                tapered_limb(d, [(bx_, by_), (ex_, ey_)], 0.075 * hh, 0.05 * hh, tips[(i + (0 if side < 0 else 2)) % 4])
    else:
        lock_len = {"tammy": 2.5, "valerie": 2.7, "janae": 3.3}.get(spec["hair_style"], 2.5)
        for side in (-1, 1):
            for j, off in enumerate((0.38, 0.52)):
                bx = hx + side * off * hh
                pts = [(bx, y0 + 0.25 * hh), (hx + side * (off + 0.14) * hh, y0 + 1.3 * hh),
                       (hx + side * (off + 0.02) * hh, y0 + lock_len * hh)]
                tapered_limb(d, pts, 0.15 * hh, 0.08 * hh, hair_b if j == 0 else hair_d)
                spline(d, pts, hair_l, 2)
    _s(4)  # cap + fringe + side locks (hair is kept, not rebuilt)

# ---------------- the face: CONCENTRIC eye shapes + shape nose + two lip shapes ----------------
def _lash_r(d, ex, ey, w, h, side, dark):
    """Upper lash, LIGHTER than V4's: three segments, widths 2/3/4, so it
    reads as a lash line, not a black bar across the top of the eye.
    Heaviest at the outer corner, tapering toward the inner corner."""
    if side == 1:
        pts = [(ex - w * 0.58, ey - h * 0.10), (ex - w * 0.1, ey - h * 0.58),
               (ex + w * 0.5, ey - h * 0.42), (ex + w * 0.78, ey - h * 0.72)]
    else:
        pts = [(ex + w * 0.58, ey - h * 0.10), (ex + w * 0.1, ey - h * 0.58),
               (ex - w * 0.5, ey - h * 0.42), (ex - w * 0.78, ey - h * 0.72)]
    P = catmull(pts)
    n = len(P)
    for i, (a, b, wd) in enumerate([(0, n // 3, 2), (n // 3, 2 * n // 3, 3), (2 * n // 3, n - 1, 4)]):
        for j in range(a, min(b, n - 1)):
            d.line([P[j], P[j + 1]], fill=dark, width=wd, joint="curve")
    _s()

def _face(d, im, spec, hx):
    """The focal feature, LAST. Kumo's eye (f_091): concentric shapes —
    almond -> iris disc -> rings -> pupil -> two hard highlights — plus
    the thick upper-lash band that crops the iris top. Brows are tapered
    WEDGES, the nose is a TRIANGLE, the lips are TWO shapes."""
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    skin, skin_d = spec["skin"], _shade(spec["skin"], 0.78)
    face = spec["face"]
    hx_, eye_y, _ = _head(spec)
    dark = (12, 10, 12)
    if face != "valerie":
        ew, eh = 0.34 * hh, (0.12 * hh if face == "quezada" else 0.18 * hh)
        # iris: a MID-TONE base with a clearly LIGHTER middle ring and a
        # dark rim + dark pupil (Kumo's eye: dark ring, light middle,
        # dark pupil). The V4r round-1 iris was one dark disc — it read
        # as a black blob and the eye white never showed.
        iris_base = {"tammy": (112, 62, 42), "janae": (96, 52, 36), "quezada": (82, 56, 46)}[face]
        iris_hi = {"tammy": (172, 112, 82), "janae": (152, 96, 72), "quezada": (132, 96, 76)}[face]
        for side in (-1, 1):
            ex = hx + side * 0.21 * hh
            ix = ex - side * 0.03 * hh   # iris centre, toward the nose
            iy = eye_y + 0.01 * hh
            # 1. eye-white ALMOND — a wide oval, pointed at the corners
            almond = [(ex - 0.17 * hh, eye_y), (ex - 0.06 * hh, eye_y - eh * 0.5),
                      (ex + 0.10 * hh, eye_y - eh * 0.5), (ex + 0.17 * hh, eye_y),
                      (ex + 0.06 * hh, eye_y + eh * 0.45), (ex - 0.06 * hh, eye_y + eh * 0.45)]
            spline_poly(d, almond, (255, 255, 255))
            _s()
            # 2. iris DISC — SMALLER than round 1 (it nearly filled the
            #    almond and left no white showing). Big circle, dark rim.
            ir = 0.068 * hh
            d.ellipse([ix - ir, iy - ir, ix + ir, iy + ir], fill=iris_base, outline=(10, 8, 10), width=2)
            _s()
            # 3. inner RING — lighter disc inside the iris (the light middle)
            d.ellipse([ix - ir * 0.62, iy - ir * 0.62, ix + ir * 0.62, iy + ir * 0.62], fill=iris_hi)
            _s()
            # 4. PUPIL — dark circle
            d.ellipse([ix - ir * 0.48, iy - ir * 0.48, ix + ir * 0.48, iy + ir * 0.48], fill=(10, 8, 10))
            _s()
            # 5. HIGHLIGHTS — one big hard white circle (top), one small (bottom)
            d.ellipse([ix - 0.02 * hh - ir * 0.36, iy - 0.04 * hh - ir * 0.36,
                       ix - 0.02 * hh + ir * 0.36, iy - 0.04 * hh + ir * 0.36], fill=(255, 255, 255))
            _s()
            d.ellipse([ix + 0.04 * hh - ir * 0.17, iy + 0.04 * hh - ir * 0.17,
                       ix + 0.04 * hh + ir * 0.17, iy + 0.04 * hh + ir * 0.17], fill=(255, 255, 255))
            _s()
            # 6. upper LASH — lighter than V4's (widths 2/3/4, not 3/5/7);
            #    it overlaps the iris top and crops it (Kumo).
            _lash_r(d, ex, eye_y, 0.32 * hh, 0.12 * hh, side, dark)
            # lower lid + outer-corner ticks
            spline(d, [(ex - 0.14 * hh, eye_y + eh * 0.55), (ex, eye_y + eh * 0.72),
                       (ex + 0.14 * hh, eye_y + eh * 0.55)], dark, 2)
            _s()
            ox = ex + side * 0.20 * hh
            d.line([(ox, eye_y - 0.05 * hh), (ox + side * 0.03 * hh, eye_y - 0.08 * hh)], fill=dark, width=2)
            _s()
            # 7. BROW — a tapered WEDGE, HIGHER and THINNER than round 1
            #    (round 1's thick brow sat on the lash and merged into
            #    one black band across the top of each eye).
            by = eye_y - 0.23 * hh
            brow_col = (30, 20, 22) if face != "quezada" else (20, 16, 14)
            if face == "quezada":
                tapered_limb(d, [(ex - 0.16 * hh, by), (ex + 0.16 * hh, by - 0.02 * hh)], 0.035 * hh, 0.015 * hh, brow_col)
            else:
                tapered_limb(d, [(ex - 0.16 * hh, by + 0.02 * hh), (ex, by - 0.04 * hh), (ex + 0.16 * hh, by)], 0.035 * hh, 0.015 * hh, brow_col)
            _s()
        # blush across cheeks AND nose bridge (tammy canon) — SOFTER than
        # round 1 (the hard core + dots made big pink blobs).
        if face in ("tammy", "janae"):
            for side in (-1, 1):
                soft_ellipse(im, hx + side * 0.30 * hh, eye_y + 0.17 * hh, 0.12 * hh, 0.07 * hh, (255, 110, 145), 60)
            soft_ellipse(im, hx, eye_y + 0.16 * hh, 0.09 * hh, 0.05 * hh, (255, 110, 145), 50)
            d = ImageDraw.Draw(im, "RGBA")
        # NOSE — a small TRIANGLE (2AM's teardrop blockout), not a line
        d.polygon([(hx - 0.035 * hh, eye_y + 0.10 * hh), (hx + 0.035 * hh, eye_y + 0.10 * hh),
                   (hx + 0.01 * hh, eye_y + 0.22 * hh)], fill=skin_d)
        _s()
        for side in (-1, 1):
            d.ellipse([hx + side * 0.03 * hh - 1.5, eye_y + 0.24 * hh - 1.5,
                       hx + side * 0.03 * hh + 1.5, eye_y + 0.24 * hh + 1.5], fill=(40, 28, 24))
        _s()
        if face == "tammy":
            tx, ty = hx + 0.21 * hh, eye_y + 0.18 * hh
            d.line([(tx - 0.035 * hh, ty - 0.035 * hh), (tx + 0.035 * hh, ty + 0.035 * hh)], fill=(35, 25, 30), width=2)
            d.line([(tx - 0.035 * hh, ty + 0.035 * hh), (tx + 0.035 * hh, ty - 0.035 * hh)], fill=(35, 25, 30), width=2)
            d.ellipse([hx + 0.045 * hh - 3, eye_y + 0.21 * hh - 3, hx + 0.045 * hh + 3, eye_y + 0.21 * hh + 3], fill=(225, 225, 230))
        if face == "quezada":
            d.ellipse([hx - 0.035 * hh, eye_y + 0.24 * hh, hx + 0.035 * hh, eye_y + 0.32 * hh], outline=(220, 220, 225), width=2)
            d.polygon([(hx - 0.17 * hh, y0 + 1.02 * hh), (hx + 0.17 * hh, y0 + 1.02 * hh),
                       (hx + 0.18 * hh, y0 + 1.14 * hh), (hx - 0.18 * hh, y0 + 1.14 * hh)], fill=(25, 20, 26))
            d.ellipse([hx - 0.045 * hh, y0 + 1.03 * hh, hx + 0.045 * hh, y0 + 1.13 * hh], outline=(235, 235, 240), width=2)
            d.ellipse([hx - 0.012 * hh, y0 + 1.06 * hh, hx + 0.012 * hh, y0 + 1.10 * hh], fill=(235, 235, 240))
        # LIPS — TWO shapes (2AM): shallow wide upper lens + fuller lower oval.
        # Bigger and lighter than round 1 (the lips read as a small dark
        # mark before; canon says full and glossy).
        my = eye_y + 0.38 * hh
        lip = {"tammy": (190, 120, 100), "janae": (175, 100, 85), "quezada": (140, 90, 70)}[face]
        upper = [(hx - 0.13 * hh, my), (hx - 0.06 * hh, my - 0.035 * hh), (hx, my - 0.04 * hh),
                 (hx + 0.06 * hh, my - 0.035 * hh), (hx + 0.13 * hh, my), (hx, my + 0.01 * hh)]
        spline_poly(d, upper, lip)
        _s()
        d.ellipse([hx - 0.12 * hh, my + 0.005 * hh, hx + 0.12 * hh, my + 0.07 * hh], fill=_shade(lip, 0.85))
        _s()
        d.line([(hx - 0.09 * hh, my), (hx + 0.09 * hh, my)], fill=_shade(lip, 0.6), width=2)
        soft_ellipse(im, hx - 0.03 * hh, my + 0.035 * hh, 0.04 * hh, 0.015 * hh, (255, 255, 255), 110)
        d = ImageDraw.Draw(im, "RGBA")
        if face == "janae":
            for side in (-1, 1):
                ex = hx + side * 0.46 * hh
                d.ellipse([ex - 0.05 * hh, y0 + 0.58 * hh, ex + 0.05 * hh, y0 + 0.68 * hh], outline=(225, 225, 230), width=3)
    else:
        # VALERIE: no eyes ever. Broad prominent nose + mouth with yaeba fangs.
        d.polygon([(hx - 0.07 * hh, eye_y + 0.10 * hh), (hx + 0.07 * hh, eye_y + 0.10 * hh),
                   (hx + 0.03 * hh, eye_y + 0.24 * hh), (hx - 0.03 * hh, eye_y + 0.24 * hh)], fill=skin_d)
        _s()
        d.ellipse([hx - 0.045 * hh, eye_y + 0.20 * hh, hx - 0.015 * hh, eye_y + 0.24 * hh], fill=(40, 28, 24))
        d.ellipse([hx + 0.015 * hh, eye_y + 0.20 * hh, hx + 0.045 * hh, eye_y + 0.24 * hh], fill=(40, 28, 24))
        _s()
        my = eye_y + 0.40 * hh
        d.ellipse([hx - 0.12 * hh, my - 0.03 * hh, hx + 0.12 * hh, my + 0.07 * hh], fill=(150, 60, 65))
        _s()
        d.ellipse([hx - 0.10 * hh, my - 0.015 * hh, hx + 0.10 * hh, my + 0.03 * hh], fill=(255, 255, 255))
        _s()
        for side in (-1, 1):
            fx = hx + side * 0.055 * hh
            d.polygon([(fx - 0.04 * hh, my - 0.015 * hh), (fx + 0.04 * hh, my - 0.015 * hh),
                       (fx, my + 0.09 * hh)], fill=(255, 255, 255))
        _s()
        soft_ellipse(im, hx - 0.03 * hh, my + 0.05 * hh, 0.04 * hh, 0.015 * hh, (255, 255, 255), 90)
        d = ImageDraw.Draw(im, "RGBA")
    # chokers (tammy: stacked + heart; valerie: spiked; janae: chain)
    if face == "tammy":
        for yy, wcol in ((1.06, (20, 18, 26)), (1.16, (30, 24, 34))):
            d.polygon([(hx - 0.17 * hh, y0 + yy * hh), (hx + 0.17 * hh, y0 + yy * hh),
                       (hx + 0.18 * hh, y0 + (yy + 0.05) * hh), (hx - 0.18 * hh, y0 + (yy + 0.05) * hh)], fill=wcol)
        heart(d, hx, y0 + 1.26 * hh, 0.07 * hh, (255, 90, 130))
    elif face == "valerie":
        d.polygon([(hx - 0.17 * hh, y0 + 1.06 * hh), (hx + 0.17 * hh, y0 + 1.06 * hh),
                   (hx + 0.18 * hh, y0 + 1.13 * hh), (hx - 0.18 * hh, y0 + 1.13 * hh)], fill=(16, 14, 20))
        for i in range(5):
            sx = hx + (-0.12 + i * 0.06) * hh
            d.polygon([(sx - 0.02 * hh, y0 + 1.06 * hh), (sx + 0.02 * hh, y0 + 1.06 * hh),
                       (sx, y0 + 0.98 * hh)], fill=(225, 225, 230))
    elif face == "janae":
        # chain, LOWER and THINNER than round 1 (round 1's sat right under
        # the chin and read as a white mouth bar).
        d.line([(hx - 0.16 * hh, y0 + 1.18 * hh), (hx + 0.16 * hh, y0 + 1.18 * hh)], fill=(200, 200, 210), width=2)
        d.polygon([(hx - 0.03 * hh, y0 + 1.18 * hh), (hx + 0.03 * hh, y0 + 1.18 * hh),
                   (hx, y0 + 1.26 * hh)], fill=(200, 200, 210))

# ---------------- the shape-language figure ----------------
def figure_r(im, spec):
    """One V4-REDO figure: built from named shapes, back to front.
    Same spec interface, same 7-head proportions, same poses as V3/V4
    so the pack posters compare directly. Returns the shape count."""
    SHAPES[0] = 0
    d = ImageDraw.Draw(im, "RGBA")
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    skin = spec["skin"]
    face = spec["face"]
    hx = cx + _sway_at(0.5, sway)

    # 1. back hair mass (behind everything) — kept
    _back_hair(im, spec)
    # 2. far arm segments (darker — behind the body)
    _arm_segments(d, spec, -1, spec["pose"], spec["sleeve"], shade_f=0.85)
    # 3. legs, segmented (thigh + knee circle + calf)
    for side in (-1, 1):
        _leg_segments(d, spec, side)
    # 4. torso: ribcage oval + waist trapezoid + hip heart + bust + shoulders
    _torso_shapes(d, spec)
    # 5. clothing overlays — kept (garment shapes)
    _outfit(d, spec)
    # 5b. garment shapes: bust + waist pinch + ribcage light, ON the cloth
    _garment_shapes(d, im, spec)
    # 6. near arm segments + wrist skin + bracelet
    near = _arm_segments(d, spec, 1, spec["pose"], spec["sleeve"])
    wx, wy = near[-1]
    if spec["outfit"] == "valerie":
        d.ellipse([wx - 0.22 * hh, wy - 0.07 * hh, wx + 0.22 * hh, wy + 0.07 * hh], fill=(18, 14, 22), outline=(230, 225, 235), width=2)
    else:
        d.ellipse([wx - 0.13 * hh, wy - 0.13 * hh, wx + 0.13 * hh, wy + 0.13 * hh], fill=skin)
    _s()
    if face == "quezada":
        for i, bc in enumerate([(240, 240, 235), (90, 140, 255), (255, 150, 180), (240, 240, 235)]):
            d.ellipse([wx - 0.13 * hh + i * 0.07 * hh, wy - 0.05 * hh, wx - 0.07 * hh + i * 0.07 * hh, wy + 0.05 * hh], fill=bc)
    # 7. shoes — kept (wedge shapes)
    _shoes(d, spec)
    # 8. neck trapezoid + neck shadow
    d.polygon([(hx - 0.16 * hh, y0 + 0.85 * hh), (hx + 0.16 * hh, y0 + 0.85 * hh),
               (hx + 0.19 * hh, y0 + 1.30 * hh), (hx - 0.19 * hh, y0 + 1.30 * hh)], fill=skin)
    _s()
    soft_ellipse(im, hx, y0 + 0.95 * hh, 0.17 * hh, 0.08 * hh, (0, 0, 0), 40)
    d = ImageDraw.Draw(im, "RGBA")
    # 9. head shapes: cranium + jaw + cheeks + chin + ears
    hx = _head_shapes(d, im, spec)
    # 10. front hair (cap + fringe + side locks) — kept
    _front_hair(d, spec, hx)
    # 11. face shapes, focal feature LAST
    _face(d, im, spec, hx)
    return SHAPES[0]

# ---------------- V4R PASS 1 — cel shading AS SHAPES ----------------
def v4r_cel_shade(im, spec):
    """Flat shadow SHAPES with hard edges, one partner tone per region.
    Light from the upper left: shadows on the right side and under
    horizontal surfaces. A shadow is a patch (wedge/ellipse/strip) on
    the far side of a shape — never a line, never the whole region."""
    d = ImageDraw.Draw(im, "RGBA")
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    skin = spec["skin"]
    face = spec["face"]
    hx, eye_y, _ = _head(spec)
    prof, sh_hw, bust_hw, waist_hw, hip_hw = _profile(spec)
    torso_col = spec["torso"]
    dark_torso = sum(torso_col) < 120
    sh_col = _cel_shadow(torso_col) if not dark_torso else _cel_hi(torso_col)

    # waist: shadow WEDGE down its right edge
    d.polygon([_px(spec, 2.2, waist_hw * 0.82, 1), _px(spec, 2.2, waist_hw, 1),
               _px(spec, 3.1, waist_hw + 0.08, 1), _px(spec, 3.1, (waist_hw + 0.08) * 0.82, 1)],
              fill=sh_col)
    _n()
    # under each bust oval: a shadow PATCH (small dark ellipse)
    for side in (-1, 1):
        bx = cx + _sway_at(2.05, sway) + side * 0.30 * hh
        d.ellipse([bx - 0.20 * hh, y0 + 2.24 * hh, bx + 0.20 * hh, y0 + 2.32 * hh], fill=sh_col)
    _n()
    # hip heart: shadow WEDGE down its right edge
    d.polygon([_px(spec, 3.3, hip_hw * 0.85, 1), _px(spec, 3.3, hip_hw, 1),
               _px(spec, 4.0, 0.40, 1), _px(spec, 4.0, 0.34, 1)], fill=sh_col)
    _n()
    # skirt / lower torso underside shadow
    d.polygon([_px(spec, 3.6, hip_hw, -1), _px(spec, 3.6, hip_hw, 1),
               _px(spec, 4.05, 0.34, 1), _px(spec, 4.05, 0.34, -1)], fill=sh_col)
    _n()
    # under the chin: shadow where the head meets the neck (NARROWER than
    # round 1 — the wide band read as a stripe across the neck).
    d.polygon([(hx - 0.16 * hh, y0 + 0.94 * hh), (hx + 0.16 * hh, y0 + 0.94 * hh),
               (hx + 0.18 * hh, y0 + 1.02 * hh), (hx - 0.18 * hh, y0 + 1.02 * hh)],
              fill=_cel_shadow(skin))
    _n()
    # beneath the fringe: shadow band across the forehead, under the hair
    _soft_poly(im, [(hx - 0.44 * hh, y0 + 0.36 * hh), (hx + 0.44 * hh, y0 + 0.36 * hh),
                    (hx + 0.44 * hh, y0 + 0.46 * hh), (hx - 0.44 * hh, y0 + 0.46 * hh)],
               (20, 14, 20), 110)
    # far leg (viewer's right): a shadow strip down its OUTER edge
    far_leg = [(cx + _sway_at(3.9, sway) + 0.30 * hh, y0 + 3.9 * hh),
               (cx + _sway_at(5.5, sway) + 0.26 * hh, y0 + 5.5 * hh),
               (cx + 0.15 * hh, y0 + 6.72 * hh)]
    strip = [(x + 0.10 * hh, y) for (x, y) in far_leg]
    d.polygon(limb_poly(strip, 0.14 * hh, 0.06 * hh), fill=_cel_shadow(spec["legs"]) if sum(spec["legs"]) >= 120 else _cel_hi(spec["legs"]))
    _n()
    # hair: shadow under the cap edge
    _soft_poly(im, [(hx - 0.46 * hh, y0 + 0.44 * hh), (hx + 0.46 * hh, y0 + 0.44 * hh),
                    (hx + 0.46 * hh, y0 + 0.56 * hh), (hx - 0.46 * hh, y0 + 0.56 * hh)],
               (10, 8, 14), 120)
    # contact shadows: collar meets neck, hair meets shoulder
    d.line([(hx - 0.17 * hh, y0 + 1.04 * hh), (hx + 0.17 * hh, y0 + 1.04 * hh)], fill=(12, 10, 14), width=4)
    _n()
    for side in (-1, 1):
        sx = hx + side * 0.95 * hh
        d.line([(sx - 0.12 * hh, y0 + 1.30 * hh), (sx + 0.12 * hh, y0 + 1.30 * hh)], fill=(12, 10, 14), width=3)
    _n()
    # highlights: hair top edge, left shoulder oval top, nose bridge
    spline(d, [(hx - 0.38 * hh, y0 + 0.14 * hh), (hx - 0.18 * hh, y0 - 0.02 * hh),
               (hx, y0 - 0.06 * hh), (hx + 0.18 * hh, y0 - 0.02 * hh),
               (hx + 0.38 * hh, y0 + 0.14 * hh)], spec["hair"][2], 5)
    _n()
    shx, shy = _px(spec, 1.35, sh_hw * 0.92, -1)
    d.ellipse([shx - 0.18 * hh, shy - 0.05 * hh, shx + 0.18 * hh, shy + 0.05 * hh],
              fill=_cel_hi(torso_col if face != "tammy" else skin))
    _n()
    d.line([(hx + 0.01 * hh, eye_y + 0.14 * hh), (hx + 0.03 * hh, eye_y + 0.22 * hh)],
           fill=(255, 240, 225), width=3)
    _n()

# ---------------- V4R PASS 2 — face detail extras (on top of the shape face) ----------------
def v4r_face_detail(im, spec):
    """The V4 face extras that still apply on a shape-built face:
    expressive mouth corners, defined blush core + dots, nose bridge
    shading. Valerie gets bigger yaeba fangs + lip gloss instead."""
    d = ImageDraw.Draw(im, "RGBA")
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    hx, eye_y, _ = _head(spec)
    face = spec["face"]
    if face != "valerie":
        my = eye_y + 0.38 * hh
        if face == "tammy":
            for side in (-1, 1):
                mx = hx + side * 0.14 * hh
                d.line([(mx, my - 0.02 * hh), (mx + side * 0.03 * hh, my - 0.07 * hh)], fill=(120, 50, 55), width=3)
            _n()
            d.ellipse([hx - 0.02 * hh, my + 0.03 * hh, hx + 0.03 * hh, my + 0.06 * hh], fill=(255, 255, 255))
            _n()
        elif face == "janae":
            d.line([(hx + 0.13 * hh, my - 0.02 * hh), (hx + 0.17 * hh, my - 0.07 * hh)], fill=(120, 50, 55), width=3)
            _n()
            d.ellipse([hx - 0.03 * hh, my + 0.02 * hh, hx + 0.02 * hh, my + 0.05 * hh], fill=(255, 255, 255))
            _n()
        else:  # quezada: slight smirk
            d.line([(hx + 0.10 * hh, my), (hx + 0.13 * hh, my - 0.04 * hh)], fill=(90, 55, 45), width=3)
            _n()
        # blush: hard-edged core, SMALLER than round 1 (the round-1 core
        # + dots made big pink blobs on the cheeks). No dots.
        if face in ("tammy", "janae"):
            for side in (-1, 1):
                bx = hx + side * 0.30 * hh
                d.ellipse([bx - 0.05 * hh, eye_y + 0.14 * hh, bx + 0.05 * hh, eye_y + 0.20 * hh],
                          fill=(255, 110, 145))
            _n()
        # nose: bridge shading on the shadow side
        d.line([(hx + 0.02 * hh, eye_y + 0.06 * hh), (hx + 0.05 * hh, eye_y + 0.22 * hh)],
               fill=_cel_shadow(spec["skin"]), width=2)
        _n()
    else:
        # VALERIE: bigger yaeba fangs, lip gloss, corner shading.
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

# ---------------- V4R PASS 1b — rim light that follows MY shapes ----------------
def v4r_rim_light(im, spec):
    """One thin warm stroke on the far (right) side — light spilling
    around the form from behind. Round 1 reused V4's rim pass, which
    traces the V3 torso-profile spline: a Catmull-Rom curve that bulges
    OUTSIDE my straight-edged shapes and floats in the background like
    a stray wire. Round 2 added a ribcage arc + hip spline, but they sit
    at different x from the hair and leg strokes, so the rim read as a
    broken zigzag across the chest and hip. Round 3 keeps only the two
    strokes that follow a real edge: the hair (a spline, like the hair
    mass) and the leg (a straight line along the calf's outer edge).
    The torso's right edge is not the silhouette anyway — the ARM is."""
    d = ImageDraw.Draw(im, "RGBA")
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    hx, _, _ = _head(spec)
    rim = (255, 226, 180)
    # hair right edge (the hair mass IS a spline, so a spline hugs it)
    if spec["hair_style"] != "dreads":
        hair_len = {"tammy": 2.9, "valerie": 3.4, "janae": 3.9}.get(spec["hair_style"], 3.0)
        spline(d, [(hx + 1.02 * hh, y0 + 0.35 * hh), (hx + 1.08 * hh, y0 + 1.3 * hh),
                   (hx + 0.98 * hh, y0 + hair_len * hh)], rim, 4)
        _n()
    # NO ribcage arc and NO hip spline (round 2): they sit at different x
    # from the hair and leg strokes, so the rim reads as a broken zigzag
    # squiggle across the chest and hip instead of one silhouette edge.
    # The torso's right edge is not the silhouette anyway — the ARM is.
    # Right leg: a straight line along the calf's outer edge.
    d.line([(cx + _sway_at(5.5, sway) + 0.28 * hh, y0 + 5.5 * hh),
            (cx + 0.18 * hh, y0 + 6.70 * hh)], fill=rim, width=3)
    _n()

# ---------------- V4R PASS 2b — hands ON hips (Janae's pose) ----------------
def _hip_hand(im, spec, end, side):
    """A hand resting ON the hip: palm oval + four SHORT fingers fanning
    down-inward toward the hip + thumb. V4's _hand hangs the fingers
    along the arm — on a hip that reads as claws."""
    d = ImageDraw.Draw(im, "RGBA")
    hh = spec["Hf"] / 7.0
    skin = spec["skin"]
    cxp, cyp = end
    d.ellipse([cxp - 0.13 * hh, cyp - 0.11 * hh, cxp + 0.13 * hh, cyp + 0.11 * hh], fill=skin)
    _n()
    for i in range(4):
        off = (i - 1.5) * 0.06 * hh
        base = (cxp + off, cyp + 0.08 * hh)
        tip = (cxp + off * 0.6 - side * 0.03 * hh, cyp + 0.26 * hh)  # inward, toward the hip
        tapered_limb(d, [base, tip], 0.05 * hh, 0.03 * hh, skin)
        _n()
    # thumb across the palm top, on the inner side
    tx = cxp - side * 0.09 * hh
    d.ellipse([tx - 0.04 * hh, cyp - 0.05 * hh, tx + 0.04 * hh, cyp + 0.03 * hh], fill=skin)
    _n()

def v4r_hands(im, spec):
    """Near hand full detail; far hand smaller and simpler. For the
    hands_hips pose, both hands rest ON the hips (hip-hands)."""
    if spec["pose"] == "hands_hips":
        for side in (-1, 1):
            _hip_hand(im, spec, _arm_pts(spec, side, "hands_hips")[-1], side)
        return
    v4_hands(im, spec)

# ---------------- the V4R detail pass (NO heavy outline — that was the denied look) ----------------
def v4r_detail_pass(im, spec, skip_near_hand=False):
    """Cel shade (as shapes) + rim light + face extras + hands + feet +
    hair detail + folds. The v4_outline_weight pass is DELIBERATELY
    absent: the heavy black shell is what the owner denied."""
    LAYERS[0] = 0
    v4r_cel_shade(im, spec)
    v4r_rim_light(im, spec)
    v4r_face_detail(im, spec)
    if skip_near_hand:
        v4_hands(im, spec, skip_near=True)
    else:
        v4r_hands(im, spec)
    v4_feet(im, spec)
    v4_hair_detail(im, spec)
    v4_folds(im, spec)
    return LAYERS[0]

def v4r_figure(im, spec, skip_near_hand=False):
    """One V4R figure: shape-language build + detail passes.
    Returns (shape count, detail element count)."""
    n_shapes = figure_r(im, spec)
    n_detail = v4r_detail_pass(im, spec, skip_near_hand=skip_near_hand)
    return n_shapes, n_detail

# ---------------- specs: V4 canon (unchanged) ----------------
def _fig(im, spec, pose, sway=16, cx=300, top=100, Hf=590):
    s = dict(spec)
    s.update(cx=cx, top=top, Hf=Hf, sway=sway, pose=pose)
    return v4r_figure(im, s)

def _base(top, bot):
    im = Image.new("RGB", (W, H), top)
    d = ImageDraw.Draw(im)
    vgrad(d, top, bot)
    return im, d

# ---------------- the four V4R demo posters (same backgrounds as V3/V4) ----------------
def v4r_tammy():
    im, d = _base((255, 214, 228), (255, 150, 190))
    rays(d, 300, 300, 16, (255, 236, 242), (255, 190, 212))
    rnd = random.Random(201)
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 90), rnd, 1.5, 4.5)
    for (x, y, s) in [(70, 120, 12), (520, 90, 10), (90, 420, 9), (520, 480, 11), (470, 180, 8), (120, 240, 7)]:
        sparkle(d, x, y, s, (255, 255, 255))
    ns, nd = _fig(im, TAMMY, pose="relaxed")
    _tablet(im, TAMMY)
    soft_ellipse(im, 300, 700, 120, 12, (0, 0, 0), 45)
    band2(ImageDraw.Draw(im), "TAMMY", "dear diary")
    border2(ImageDraw.Draw(im), (255, 255, 255))
    return im, ns, nd

def v4r_valerie():
    im, d = _base((38, 22, 58), (12, 8, 20))
    rgrad(d, 300, 380, 360, (96, 62, 138), (38, 22, 58))
    moon(d, 470, 110, 62, (245, 240, 220), (38, 22, 58))
    rnd = random.Random(202)
    halftone(d, (0, 60, W, 300), 30, (255, 255, 255, 70), rnd, 1.0, 3.0)
    for (x, y, s) in [(80, 140, 9), (150, 90, 7), (90, 300, 8), (510, 260, 9), (430, 420, 7)]:
        sparkle(d, x, y, s, (220, 200, 255))
    ns, nd = _fig(im, VALERIE, pose="arms_out")
    band2(ImageDraw.Draw(im), "VALERIE", "the rival")
    border2(ImageDraw.Draw(im), (200, 170, 255))
    return im, ns, nd

def v4r_janae():
    im, d = _base((16, 90, 96), (8, 44, 52))
    hgrad(d, (16, 90, 96), (24, 120, 110), 0, W, 0, 560)
    rnd = random.Random(203)
    for (x, y, s) in [(80, 110, 11), (520, 100, 10), (90, 380, 9), (515, 420, 10), (470, 200, 8)]:
        star(d, x, y, s, (255, 214, 120))
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 60), rnd, 1.5, 4.0)
    ns, nd = _fig(im, JANAE, pose="hands_hips")
    soft_ellipse(im, 300, 700, 135, 13, (0, 0, 0), 60)
    band2(ImageDraw.Draw(im), "JANAE", "buckle up")
    border2(ImageDraw.Draw(im), (255, 214, 120))
    return im, ns, nd

def v4r_quezada():
    im, d = _base((18, 18, 34), (8, 8, 16))
    rgrad(d, 130, 300, 260, (60, 90, 220), (18, 18, 34))
    rgrad(d, 480, 340, 240, (200, 50, 60), (18, 18, 34))
    rnd = random.Random(204)
    noise(d, (0, 0, W, 714), (255, 255, 255, 60), rnd, 220)
    for (x, y, s) in [(90, 120, 9), (510, 110, 9), (80, 480, 8)]:
        sparkle(d, x, y, s, (200, 210, 255))
    ns, nd = _fig(im, QUEZADA, pose="relaxed")
    soft_ellipse(im, 300, 700, 135, 13, (0, 0, 0), 60)
    band2(ImageDraw.Draw(im), "QUEZADA", "nigi · ara")
    border2(ImageDraw.Draw(im), (160, 180, 255))
    return im, ns, nd

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("figure_v4r_tammy", v4r_tammy), ("figure_v4r_valerie", v4r_valerie),
                     ("figure_v4r_janae", v4r_janae), ("figure_v4r_quezada", v4r_quezada)]:
        im, ns, nd = fn()
        p = os.path.join(OUT, name + ".png")
        im.save(p)
        print(f"{name} | shapes: {ns} | detail elements: {nd} | {os.path.getsize(p)} bytes")
    sheet = Image.new("RGB", (1200, 430), (255, 255, 255))
    for i, name in enumerate(["figure_v4r_tammy", "figure_v4r_valerie", "figure_v4r_janae", "figure_v4r_quezada"]):
        im = Image.open(os.path.join(OUT, name + ".png"))
        im.thumbnail((290, 411))
        sheet.paste(im, (i * 300 + 5, 5))
    sheet.save(os.path.join(OUT, "contact-sheet-v4r-demos.jpg"), quality=88)
    print("contact-sheet-v4r-demos.jpg", os.path.getsize(os.path.join(OUT, "contact-sheet-v4r-demos.jpg")), "bytes")
