#!/usr/bin/env python3
"""Phase 1 demos — upgraded PROCEDURAL figures (Poster Figure Upgrade lane).
Research-built mannequin: 7-head proportions (Loomis head-unit system),
one line of action (Proko gesture), bean torso (ribcage + pelvis),
tapered limbs, one flowing bezier silhouette (Catmull-Rom), layered hair,
face built LAST, piece by piece (BO2 emblem-editor rule: focal feature last).
Same PIL/deterministic method as Pack One/Two. No AI, no photos.
600x850 PNG. Usage: python3 make_figures_v3.py [outdir]
"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 600, 850
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures_v3")
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CJK = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

def font(sz, cjk=False):
    try:
        return ImageFont.truetype(CJK if cjk else SANS, sz, index=0) if cjk else ImageFont.truetype(SANS, sz)
    except Exception:
        return ImageFont.load_default()

# ---------------- carried-over helpers (v2) ----------------
def vgrad(d, top, bot, y0=0, y1=H):
    for y in range(y0, y1):
        k = (y - y0) / max(1, y1 - y0)
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] * (1 - k) + bot[i] * k) for i in range(3)))

def hgrad(d, left, right, x0=0, x1=W, y0=0, y1=H):
    for x in range(x0, x1):
        k = (x - x0) / max(1, x1 - x0)
        d.line([(x, y0), (x, y1)], fill=tuple(int(left[i] * (1 - k) + right[i] * k) for i in range(3)))

def rgrad(d, cx, cy, rmax, inner, outer, step=6):
    for r in range(rmax, 0, -step):
        k = r / rmax
        col = tuple(int(inner[i] * (1 - k) + outer[i] * k) for i in range(3))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)

def rays(d, cx, cy, n, c1, c2, r=1100):
    for i in range(n):
        a0 = i / n * 2 * math.pi
        a1 = a0 + math.pi / n
        d.polygon([(cx, cy), (cx + math.cos(a0) * r, cy + math.sin(a0) * r),
                   (cx + math.cos(a1) * r, cy + math.sin(a1) * r)], fill=c1 if i % 2 == 0 else c2)

def star(d, x, y, r, col):
    d.polygon([(x, y - r), (x + r * 0.28, y - r * 0.28), (x + r, y), (x + r * 0.28, y + r * 0.28),
               (x, y + r), (x - r * 0.28, y + r * 0.28), (x - r, y), (x - r * 0.28, y - r * 0.28)], fill=col)

def sparkle(d, x, y, s, col):
    d.polygon([(x, y - s), (x + s * 0.25, y - s * 0.25), (x + s, y), (x + s * 0.25, y + s * 0.25),
               (x, y + s), (x - s * 0.25, y + s * 0.25), (x - s, y), (x - s * 0.25, y - s * 0.25)], fill=col)

def heart(d, x, y, s, col):
    d.ellipse([x - s, y - s * 0.7, x, y + s * 0.3], fill=col)
    d.ellipse([x, y - s * 0.7, x + s, y + s * 0.3], fill=col)
    d.polygon([(x - s, y), (x + s, y), (x, y + s * 1.1)], fill=col)

def moon(d, cx, cy, r, col, bg):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    d.ellipse([cx - r * 0.55, cy - r * 1.15, cx + r * 1.05, cy + r * 0.85], fill=bg)

def halftone(d, box, spacing, col, rnd, rmin=1.0, rmax=5.0, axis="y"):
    x0, y0, x1, y1 = box
    for yy in range(y0, y1, spacing):
        for xx in range(x0 + (spacing // 2 if (yy // spacing) % 2 else 0), x1, spacing):
            k = ((yy - y0) / max(1, y1 - y0)) if axis == "y" else ((xx - x0) / max(1, x1 - x0))
            r = rmin + (rmax - rmin) * k
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=col)

def noise(d, box, col, rnd, n, smin=1, smax=3):
    x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        s = rnd.uniform(smin, smax)
        d.ellipse([x - s, y - s, x + s, y + s], fill=col)

def frame(d, col=(255, 255, 255), w=6):
    d.rectangle([3, 3, W - 4, H - 4], outline=col, width=w)

def border2(d, col, w=6, inset=14):
    frame(d, col, w)
    d.rectangle([inset, inset, W - 1 - inset, H - 1 - inset], outline=col, width=2)

def band2(d, word, sub="", bg=(32, 26, 54), fg=(255, 255, 255), sz=54, accent=(255, 236, 140)):
    d.rectangle([0, H * 0.84, W, H], fill=bg)
    d.line([(0, H * 0.84), (W, H * 0.84)], fill=accent, width=4)
    star(d, 56, H * 0.905, 13, accent)
    star(d, W - 56, H * 0.905, 13, accent)
    d.text((W / 2, H * 0.905), word, fill=fg, font=font(sz), anchor="mm")
    if sub:
        d.text((W / 2, H * 0.965), sub, fill=accent, font=font(26), anchor="mm")

def otxt(d, x, y, s, t, col, stroke, sw=3, anchor="mm", cjk=False):
    d.text((x, y), t, fill=col, font=font(s, cjk), anchor=anchor, stroke_width=sw, stroke_fill=stroke)

def catmull(pts, samples=16):
    """Catmull-Rom spline through the points -> dense polyline."""
    pts = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(len(pts) - 3):
        p0, p1, p2, p3 = pts[i], pts[i + 1], pts[i + 2], pts[i + 3]
        for j in range(samples):
            t = j / samples
            t2, t3 = t * t, t * t * t
            x = 0.5 * ((2 * p1[0]) + (-p0[0] + p2[0]) * t + (2 * p0[0] - 5 * p1[0] + 4 * p2[0] - p3[0]) * t2 + (-p0[0] + 3 * p1[0] - 3 * p2[0] + p3[0]) * t3)
            y = 0.5 * ((2 * p1[1]) + (-p0[1] + p2[1]) * t + (2 * p0[1] - 5 * p1[1] + 4 * p2[1] - p3[1]) * t2 + (-p0[1] + 3 * p1[1] - 3 * p2[1] + p3[1]) * t3)
            out.append((x, y))
    out.append(pts[-2])
    return out

def spline(d, pts, col, w=6):
    d.line(catmull(pts), fill=col, width=w, joint="curve")

def spline_poly(d, pts, col):
    """Closed filled spline (a bezier silhouette)."""
    d.polygon(catmull(pts), fill=col)

def spline_outline(d, pts, col, w=3):
    """Thin dark outline following the same spline as a filled shape."""
    p = catmull(pts)
    d.line(p + [p[0]], fill=col, width=w, joint="curve")

# ---------------- NEW v3 primitives: the mannequin ----------------
def limb_poly(pts, w0, w1):
    """Tapered limb: a filled polygon along a Catmull-Rom path, width w0 -> w1.
    A limb has VOLUME — it gets thinner from shoulder to wrist, thigh to ankle.
    A stick figure draws a line; a mannequin draws a tapered shape."""
    path = catmull(pts, samples=12)
    left, right = [], []
    n = len(path)
    for i, (x, y) in enumerate(path):
        k = i / max(1, n - 1)
        w = (w0 * (1 - k) + w1 * k) / 2.0
        x0, y0 = path[max(0, i - 1)]
        x1, y1 = path[min(n - 1, i + 1)]
        dx, dy = x1 - x0, y1 - y0
        ln = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / ln, dx / ln
        left.append((x + nx * w, y + ny * w))
        right.append((x - nx * w, y - ny * w))
    return left + list(reversed(right))

def tapered_limb(d, pts, w0, w1, col):
    d.polygon(limb_poly(pts, w0, w1), fill=col)

def ellipse_tile(im, cx, cy, rx, ry, ang, col):
    """A rotated ellipse pasted onto im (PIL cannot rotate an ellipse in place)."""
    rx, ry = int(round(rx)), int(round(ry))
    tile = Image.new("RGBA", (rx * 4, ry * 4), (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.ellipse([rx, ry, rx * 3, ry * 3], fill=col + (255,))
    tile = tile.rotate(ang, expand=True, resample=Image.BICUBIC)
    im.paste(tile, (int(cx - tile.width / 2), int(cy - tile.height / 2)), tile)

def soft_ellipse(im, cx, cy, rx, ry, col, alpha):
    """Semi-transparent ellipse (blush, glow, shading) — BO2 transparency-for-depth."""
    tile = Image.new("RGBA", im.size, (0, 0, 0, 0))
    td = ImageDraw.Draw(tile)
    td.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col + (alpha,))
    im.paste(tile, (0, 0), tile)

# ---------------- the mannequin ----------------
# Loomis: the head is the ruler. 7-head figure (anime adult).
# Proko: ONE line of action first (the C-curve sway), then the bean
# (ribcage + pelvis), then masses, then flesh, then clothes, then hair.
# BO2: big forms first, focal feature (the face) LAST.

def _sway_at(y_heads, sway):
    """C-curve: hips tip one way, shoulders the other. Returns x offset."""
    ctrl = [(0.5, -0.35), (1.3, -0.6), (2.05, -0.1), (2.9, 0.5), (3.6, 1.0), (5.5, 0.35), (6.75, 0.0)]
    if y_heads <= ctrl[0][0]:
        return sway * ctrl[0][1]
    for i in range(len(ctrl) - 1):
        y0, s0 = ctrl[i]
        y1, s1 = ctrl[i + 1]
        if y0 <= y_heads <= y1:
            k = (y_heads - y0) / (y1 - y0)
            return sway * (s0 * (1 - k) + s1 * k)
    return sway * ctrl[-1][1]

def _shade(col, f):
    return tuple(max(0, min(255, int(c * f))) for c in col)

def figure(im, spec):
    """Draw one jointed proportion mannequin onto im. spec keys:
    cx, top, Hf (figure height), sway, skin, hair (base, dark, light),
    thick (0..1 extra width), face ('tammy'|'valerie'|'janae'|'quezada'),
    hair_style, pose ('relaxed'|'hands_hips'|'arms_out'|'tablet'),
    outfit ('tammy'|'valerie'|'janae'|'quezada')."""
    d = ImageDraw.Draw(im, "RGBA")
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    skin, skin_d = spec["skin"], _shade(spec["skin"], 0.78)
    hair_b, hair_d, hair_l = spec["hair"]
    thick = spec.get("thick", 0.0)
    face = spec["face"]
    hx = cx + _sway_at(0.5, sway)  # head centre x (follows the curve)
    hy = y0 + 0.52 * hh            # head centre y

    # ---- profile table: (y in heads, half-width in heads) for the torso ----
    sh_hw = 0.95 + 0.10 * thick + (0.12 if face == "quezada" else 0.0)
    bust_hw = {"tammy": 0.78, "valerie": 0.85, "janae": 0.95, "quezada": 0.80}[face]
    waist_hw = {"tammy": 0.55, "valerie": 0.50, "janae": 0.68, "quezada": 0.62}[face]
    hip_hw = {"tammy": 0.80, "valerie": 0.82, "janae": 0.98, "quezada": 0.72}[face]
    prof = [(1.02, 0.17), (1.32, sh_hw), (1.78, 0.74), (2.05, bust_hw),
            (2.90, waist_hw), (3.60, hip_hw), (4.05, 0.34)]

    def px(yh, hw, side):
        return (cx + _sway_at(yh, sway) + side * hw * hh, y0 + yh * hh)

    # ---- 1. BACK HAIR MASS (behind everything) ----
    if spec["hair_style"] == "dreads":
        # dread back layer: locks fanning behind the head and shoulders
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
        # strand lines down the back mass
        for fx in (-0.55, -0.2, 0.2, 0.55):
            spline(d, [(hx + fx * hh, y0 + 0.5 * hh), (hx + fx * 1.05 * hh, y0 + 1.6 * hh),
                       (hx + fx * 0.95 * hh, y0 + (hair_len - 0.2) * hh)], hair_l, 3)
        if spec["hair_style"] == "valerie":
            # curl bumps along the bottom edge
            for i in range(7):
                bx = hx + (-0.85 + i * 0.28) * hh
                d.ellipse([bx - 0.14 * hh, y0 + (hair_len - 0.1) * hh, bx + 0.14 * hh, y0 + (hair_len + 0.18) * hh], fill=hair_b)

    # ---- 2. FAR ARM (darker — it sits behind the body) ----
    sh_y = 1.35
    def arm_pts(side, pose):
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
    far = arm_pts(-1, spec["pose"])
    sleeve_col = spec["sleeve"]
    tapered_limb(d, far, 0.30 * hh, 0.14 * hh, _shade(sleeve_col, 0.85))

    # ---- 3. LEGS (tapered, thigh -> ankle) ----
    leg_col = spec["legs"]
    thigh_w = (0.42 + 0.08 * thick) * hh
    for side in (-1, 1):
        hipx = cx + _sway_at(3.9, sway) + side * 0.30 * hh
        kno = 0.35 if side == 1 else -0.15  # one knee slightly bent (weight shift)
        pts = [(hipx, y0 + 3.9 * hh), (cx + _sway_at(5.5, sway) + side * 0.26 * hh, y0 + 5.5 * hh),
               (cx + side * 0.15 * hh, y0 + 6.72 * hh)]
        tapered_limb(d, pts, thigh_w, 0.15 * hh, leg_col)

    # ---- 4. TORSO SILHOUETTE — one flowing outline, not stacked boxes ----
    right = [px(yh, hw, 1) for yh, hw in prof]
    left = [px(yh, hw, -1) for yh, hw in reversed(prof)]
    dip = (cx + _sway_at(3.9, sway), y0 + 3.82 * hh)
    torso_pts = right + [dip] + left
    spline_poly(d, torso_pts, spec["torso"])
    # bean shading: ribcage mass lighter, waist pinch shadow (soft, see-through)
    soft_ellipse(im, cx + _sway_at(2.0, sway), y0 + 2.0 * hh, 0.55 * hh, 0.55 * hh, (255, 255, 255), 22)
    soft_ellipse(im, cx + _sway_at(2.9, sway), y0 + 2.9 * hh, 0.5 * hh, 0.3 * hh, (0, 0, 0), 26)
    d = ImageDraw.Draw(im, "RGBA")

    # ---- 5. CLOTHING OVERLAYS ----
    o = spec["outfit"]
    if o == "tammy":
        # off-shoulder sweater: covers torso, shoulders left bare (skin shows at top)
        sw = [(px(1.55, 0.72, -1)), (px(1.5, 0.80, 1)), (px(2.0, bust_hw + 0.04, 1)),
              (px(2.9, waist_hw + 0.06, 1)), (px(3.15, waist_hw + 0.10, 1)),
              (px(3.15, waist_hw + 0.10, -1)), (px(2.9, waist_hw + 0.06, -1)),
              (px(2.0, bust_hw + 0.04, -1))]
        spline_poly(d, sw, (24, 20, 30))
        # short skirt, slight flare — a shade lighter than the sweater so it reads
        sk = [(px(3.1, waist_hw + 0.08, -1)), (px(3.1, waist_hw + 0.08, 1)),
              (px(4.15, hip_hw + 0.10, 1)), (px(4.15, hip_hw + 0.10, -1))]
        spline_poly(d, sk, (36, 30, 44))
        d.line([(px(4.15, hip_hw + 0.10, -1)[0], y0 + 4.15 * hh), (px(4.15, hip_hw + 0.10, 1)[0], y0 + 4.15 * hh)], fill=(96, 86, 108), width=3)
    elif o == "valerie":
        # black satin corset, waist pinched
        co = [(px(1.5, 0.78, -1)), (px(1.5, 0.78, 1)), (px(2.05, bust_hw + 0.03, 1)),
              (px(2.9, waist_hw + 0.02, 1)), (px(3.3, waist_hw + 0.08, 1)),
              (px(3.3, waist_hw + 0.08, -1)), (px(2.9, waist_hw + 0.02, -1)),
              (px(2.05, bust_hw + 0.03, -1))]
        spline_poly(d, co, (18, 14, 22))
        # lace-up front
        lx = cx + _sway_at(2.4, sway)
        d.line([(lx, y0 + 1.7 * hh), (lx, y0 + 3.2 * hh)], fill=(200, 200, 210), width=3)
        for yy in (1.9, 2.2, 2.5, 2.8, 3.1):
            xx = cx + _sway_at(yy, sway)
            d.line([(xx - 0.09 * hh, y0 + yy * hh), (xx + 0.09 * hh, y0 + (yy + 0.12) * hh)], fill=(200, 200, 210), width=2)
            d.line([(xx + 0.09 * hh, y0 + yy * hh), (xx - 0.09 * hh, y0 + (yy + 0.12) * hh)], fill=(200, 200, 210), width=2)
        # pleated mini skirt
        sk = [(px(3.3, waist_hw + 0.06, -1)), (px(3.3, waist_hw + 0.06, 1)),
              (px(4.1, hip_hw + 0.14, 1)), (px(4.1, hip_hw + 0.14, -1))]
        spline_poly(d, sk, (18, 14, 22))
        for i in range(5):
            fx = -0.5 + i * 0.25
            x0 = cx + _sway_at(3.7, sway) + fx * hip_hw * hh
            d.line([(cx + _sway_at(3.3, sway) + fx * 0.6 * hh, y0 + 3.3 * hh), (x0, y0 + 4.1 * hh)], fill=(60, 50, 70), width=2)
    elif o == "janae":
        # black zip-up top + star-buckle belt
        tp = [(px(1.5, 0.80, -1)), (px(1.5, 0.80, 1)), (px(2.05, bust_hw + 0.03, 1)),
              (px(2.9, waist_hw + 0.05, 1)), (px(3.15, waist_hw + 0.08, 1)),
              (px(3.15, waist_hw + 0.08, -1)), (px(2.9, waist_hw + 0.05, -1)),
              (px(2.05, bust_hw + 0.03, -1))]
        spline_poly(d, tp, (28, 26, 32))
        zx = cx + _sway_at(2.4, sway)
        d.line([(zx, y0 + 1.55 * hh), (zx, y0 + 3.1 * hh)], fill=(210, 210, 220), width=3)
        d.rectangle([zx - 0.06 * hh, y0 + 2.35 * hh, zx + 0.06 * hh, y0 + 2.5 * hh], fill=(230, 230, 235))
        # belt + star buckle at the waist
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

    # ---- 6. NEAR ARM (+ sleeves / bell sleeves) ----
    near = arm_pts(1, spec["pose"])
    if o == "valerie":
        # bell sleeves: narrow at the shoulder, WIDE at the wrist
        tapered_limb(d, near, 0.26 * hh, 0.55 * hh, (18, 14, 22))
        # lace cuff at the wrist
        wx, wy = near[-1]
        d.ellipse([wx - 0.22 * hh, wy - 0.07 * hh, wx + 0.22 * hh, wy + 0.07 * hh], fill=(18, 14, 22), outline=(230, 225, 235), width=2)
    elif o == "tammy":
        tapered_limb(d, near, 0.30 * hh, 0.20 * hh, (24, 20, 30))
        wx, wy = near[-1]
        d.ellipse([wx - 0.11 * hh, wy - 0.11 * hh, wx + 0.11 * hh, wy + 0.11 * hh], fill=skin)
    else:
        tapered_limb(d, near, 0.30 * hh, 0.15 * hh, sleeve_col)
        wx, wy = near[-1]
        d.ellipse([wx - 0.13 * hh, wy - 0.13 * hh, wx + 0.13 * hh, wy + 0.13 * hh], fill=skin)
    # far hand
    fx_, fy_ = far[-1]
    d.ellipse([fx_ - 0.12 * hh, fy_ - 0.12 * hh, fx_ + 0.12 * hh, fy_ + 0.12 * hh], fill=_shade(skin, 0.8))
    # beaded bracelet (quezada) on the near wrist
    if face == "quezada":
        for i, bc in enumerate([(240, 240, 235), (90, 140, 255), (255, 150, 180), (240, 240, 235)]):
            d.ellipse([wx - 0.13 * hh + i * 0.07 * hh, wy - 0.05 * hh, wx - 0.07 * hh + i * 0.07 * hh, wy + 0.05 * hh], fill=bc)

    # ---- 7. SHOES / BOOTS ----
    for side in (-1, 1):
        ax = cx + side * 0.15 * hh
        ay = y0 + 6.72 * hh
        if o == "tammy":
            # black platform boots, chunky sole, long toe
            d.polygon([(ax - 0.13 * hh, ay - 0.25 * hh), (ax + 0.13 * hh, ay - 0.25 * hh),
                       (ax + 0.16 * hh, ay + 0.10 * hh), (ax + 0.34 * hh, ay + 0.10 * hh),
                       (ax + 0.34 * hh, ay + 0.28 * hh), (ax - 0.16 * hh, ay + 0.28 * hh)], fill=(16, 14, 20))
        elif o == "valerie":
            # platform knee-high boots: tall shaft up the calf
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
        # light sole edge so dark boots read on dark grounds
        sole_y = ay + (0.28 if o in ("tammy", "valerie") else 0.16 if o == "quezada" else 0.14) * hh
        d.line([(ax - 0.16 * hh, sole_y), (ax + 0.34 * hh, sole_y)], fill=(120, 115, 125), width=3)

    # ---- 8. NECK + HEAD BASE ----
    d.polygon([(hx - 0.16 * hh, y0 + 0.85 * hh), (hx + 0.16 * hh, y0 + 0.85 * hh),
               (hx + 0.19 * hh, y0 + 1.30 * hh), (hx - 0.19 * hh, y0 + 1.30 * hh)], fill=skin)
    soft_ellipse(im, hx, y0 + 0.95 * hh, 0.17 * hh, 0.08 * hh, (0, 0, 0), 40)
    d = ImageDraw.Draw(im, "RGBA")
    # ears
    for side in (-1, 1):
        d.ellipse([hx + side * 0.44 * hh - 0.06 * hh, y0 + 0.48 * hh, hx + side * 0.44 * hh + 0.06 * hh, y0 + 0.66 * hh], fill=skin)
    # face oval — soft, full cheeks, NOT a sharp V (canon)
    face_pts = [(hx, y0 + 0.02 * hh), (hx + 0.34 * hh, y0 + 0.12 * hh), (hx + 0.44 * hh, y0 + 0.38 * hh),
                (hx + 0.44 * hh, y0 + 0.62 * hh), (hx + 0.30 * hh, y0 + 0.88 * hh),
                (hx, y0 + 1.00 * hh), (hx - 0.30 * hh, y0 + 0.88 * hh),
                (hx - 0.44 * hh, y0 + 0.62 * hh), (hx - 0.44 * hh, y0 + 0.38 * hh),
                (hx - 0.34 * hh, y0 + 0.12 * hh)]
    spline_poly(d, face_pts, skin)
    spline_outline(d, face_pts, _shade(skin, 0.7), 2)

# ---------------- hair front + face (the focal feature, LAST) ----------------
def anime_eye(d, im, ex, ey, w, h, iris_col, wing=True):
    """One anime eye, built piece by piece (BO2 eye: curves + circle + depth).
    White almond -> iris -> pupil -> highlight -> lash line + wing -> lower ticks."""
    ellipse_tile(im, ex, ey, w / 2, h / 2, -8, (255, 255, 255))
    d.ellipse([ex - w * 0.16, ey - h * 0.30, ex + w * 0.16, ey + h * 0.30], fill=iris_col)
    d.ellipse([ex - w * 0.09, ey - h * 0.17, ex + w * 0.09, ey + h * 0.17], fill=(10, 8, 10))
    d.ellipse([ex - w * 0.11, ey - h * 0.32, ex + w * 0.01, ey - h * 0.12], fill=(255, 255, 255))
    if wing:
        spline(d, [(ex - w * 0.58, ey - h * 0.10), (ex - w * 0.1, ey - h * 0.58),
                   (ex + w * 0.5, ey - h * 0.42), (ex + w * 0.78, ey - h * 0.72)], (12, 10, 12), 5)
    else:
        spline(d, [(ex - w * 0.55, ey - h * 0.15), (ex, ey - h * 0.55), (ex + w * 0.55, ey - h * 0.30)], (12, 10, 12), 4)
    for fx in (-0.3, 0.0, 0.3):
        d.line([(ex + fx * w, ey + h * 0.45), (ex + fx * w, ey + h * 0.78)], fill=(12, 10, 12), width=3)

def front_hair_and_face(im, spec):
    """Front hair (cap, fringe, side locks) then the face, piece by piece.
    The face is the focal feature — it goes on LAST (BO2 outside-in rule)."""
    d = ImageDraw.Draw(im, "RGBA")
    cx, y0, Hf = spec["cx"], spec["top"], spec["Hf"]
    hh = Hf / 7.0
    sway = spec.get("sway", 10)
    skin, skin_d = spec["skin"], _shade(spec["skin"], 0.78)
    hair_b, hair_d, hair_l = spec["hair"]
    face = spec["face"]
    hx = cx + _sway_at(0.5, sway)
    eye_y = y0 + 0.58 * hh

    # ---- hair cap over the top of the head ----
    cap = [(hx - 0.46 * hh, y0 + 0.44 * hh), (hx - 0.44 * hh, y0 + 0.10 * hh),
           (hx - 0.28 * hh, y0 - 0.08 * hh), (hx, y0 - 0.14 * hh),
           (hx + 0.28 * hh, y0 - 0.08 * hh), (hx + 0.44 * hh, y0 + 0.10 * hh),
           (hx + 0.46 * hh, y0 + 0.44 * hh), (hx + 0.30 * hh, y0 + 0.28 * hh),
           (hx, y0 + 0.22 * hh), (hx - 0.30 * hh, y0 + 0.28 * hh)]
    spline_poly(d, cap, hair_b)

    # ---- fringe / bangs ----
    if face == "valerie":
        # straight bangs COVER the eyes completely (canon: eyes NEVER drawn)
        bangs = [(hx - 0.45 * hh, y0 + 0.12 * hh), (hx + 0.45 * hh, y0 + 0.12 * hh),
                 (hx + 0.45 * hh, y0 + 0.66 * hh), (hx + 0.22 * hh, y0 + 0.60 * hh),
                 (hx, y0 + 0.70 * hh), (hx - 0.22 * hh, y0 + 0.60 * hh),
                 (hx - 0.45 * hh, y0 + 0.66 * hh)]
        spline_poly(d, bangs, hair_b)
        for fx in (-0.3, -0.1, 0.1, 0.3):
            spline(d, [(hx + fx * hh, y0 + 0.2 * hh), (hx + fx * 1.05 * hh, y0 + 0.45 * hh),
                       (hx + fx * 0.95 * hh, y0 + 0.68 * hh)], hair_l, 2)
    elif face == "tammy":
        # side-swept fringe, points across the forehead, eye band stays clear
        fr = [(hx - 0.44 * hh, y0 + 0.30 * hh), (hx - 0.30 * hh, y0 + 0.08 * hh),
              (hx, y0 + 0.02 * hh), (hx + 0.30 * hh, y0 + 0.08 * hh),
              (hx + 0.44 * hh, y0 + 0.30 * hh), (hx + 0.26 * hh, y0 + 0.42 * hh),
              (hx + 0.06 * hh, y0 + 0.33 * hh), (hx - 0.14 * hh, y0 + 0.44 * hh),
              (hx - 0.32 * hh, y0 + 0.35 * hh)]
        spline_poly(d, fr, hair_b)
    elif face == "janae":
        # centre part, two panels down to the brows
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

    # ---- side locks (front layer, framing the face, never covering it) ----
    if spec["hair_style"] == "dreads":
        tips = [(235, 235, 230), (230, 200, 130), (255, 150, 180), (120, 170, 255)]
        for side in (-1, 1):
            for i, off in enumerate((0.30, 0.48)):
                bx = hx + side * off * hh
                pts = [(bx, y0 + 0.15 * hh), (hx + side * (off + 0.12) * hh, y0 + 1.1 * hh),
                       (hx + side * (off + 0.05) * hh, y0 + 1.9 * hh)]
                tapered_limb(d, pts, 0.13 * hh, 0.07 * hh, hair_d)
                # bleached tip: a short coloured SEGMENT continuing the lock, not a dot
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

    # ---- THE FACE — focal feature, last ----
    if face != "valerie":
        ew, eh = 0.28 * hh, 0.14 * hh
        if face == "quezada":
            eh = 0.085 * hh
        iris = {"tammy": (58, 32, 22), "janae": (40, 24, 18), "quezada": (30, 22, 18)}[face]
        for side in (-1, 1):
            ex = hx + side * 0.21 * hh
            anime_eye(d, im, ex, eye_y, ew, eh, iris, wing=(face != "quezada"))
            # brow: thin, high, arched (tammy/janae) — straighter for quezada
            by = eye_y - 0.17 * hh
            if face == "quezada":
                d.line([(ex - ew * 0.55, by), (ex + ew * 0.55, by - 0.02 * hh)], fill=(20, 16, 14), width=5)
            else:
                spline(d, [(ex - ew * 0.6, by + 0.02 * hh), (ex, by - 0.04 * hh), (ex + ew * 0.6, by)], (30, 20, 22), 4)
        # blush across cheeks AND nose bridge (tammy canon)
        if face in ("tammy", "janae"):
            for side in (-1, 1):
                soft_ellipse(im, hx + side * 0.30 * hh, eye_y + 0.17 * hh, 0.12 * hh, 0.07 * hh, (255, 110, 145), 80)
            soft_ellipse(im, hx, eye_y + 0.16 * hh, 0.09 * hh, 0.05 * hh, (255, 110, 145), 70)
            d = ImageDraw.Draw(im, "RGBA")
        # nose: tiny mark (tammy/janae) — quezada septum ring below
        d.line([(hx, eye_y + 0.15 * hh), (hx + 0.02 * hh, eye_y + 0.22 * hh)], fill=skin_d, width=3)
        if face == "tammy":
            # cross tattoo under her left eye (viewer's right) + nose piercing
            tx, ty = hx + 0.21 * hh, eye_y + 0.18 * hh
            d.line([(tx - 0.035 * hh, ty - 0.035 * hh), (tx + 0.035 * hh, ty + 0.035 * hh)], fill=(35, 25, 30), width=2)
            d.line([(tx - 0.035 * hh, ty + 0.035 * hh), (tx + 0.035 * hh, ty - 0.035 * hh)], fill=(35, 25, 30), width=2)
            d.ellipse([hx + 0.045 * hh - 3, eye_y + 0.21 * hh - 3, hx + 0.045 * hh + 3, eye_y + 0.21 * hh + 3], fill=(225, 225, 230))
        if face == "quezada":
            # septum ring, always (canon)
            d.ellipse([hx - 0.035 * hh, eye_y + 0.24 * hh, hx + 0.035 * hh, eye_y + 0.32 * hh], outline=(220, 220, 225), width=2)
            # neck tattoo: dark band + eye symbol at the throat
            d.polygon([(hx - 0.17 * hh, y0 + 1.02 * hh), (hx + 0.17 * hh, y0 + 1.02 * hh),
                       (hx + 0.18 * hh, y0 + 1.14 * hh), (hx - 0.18 * hh, y0 + 1.14 * hh)], fill=(25, 20, 26))
            d.ellipse([hx - 0.045 * hh, y0 + 1.03 * hh, hx + 0.045 * hh, y0 + 1.13 * hh], outline=(235, 235, 240), width=2)
            d.ellipse([hx - 0.012 * hh, y0 + 1.06 * hh, hx + 0.012 * hh, y0 + 1.10 * hh], fill=(235, 235, 240))
        # lips: full, glossy (canon — lips ~50% fatter, never thin)
        my = eye_y + 0.38 * hh
        lip = {"tammy": (168, 105, 88), "janae": (150, 82, 72), "quezada": (120, 78, 62)}[face]
        d.ellipse([hx - 0.11 * hh, my - 0.045 * hh, hx + 0.11 * hh, my + 0.01 * hh], fill=lip)
        d.ellipse([hx - 0.10 * hh, my + 0.005 * hh, hx + 0.10 * hh, my + 0.065 * hh], fill=_shade(lip, 0.85))
        d.line([(hx - 0.09 * hh, my), (hx + 0.09 * hh, my)], fill=_shade(lip, 0.6), width=2)
        soft_ellipse(im, hx - 0.03 * hh, my + 0.035 * hh, 0.04 * hh, 0.015 * hh, (255, 255, 255), 110)
        d = ImageDraw.Draw(im, "RGBA")
        if face == "janae":
            # hoop earrings
            for side in (-1, 1):
                ex = hx + side * 0.46 * hh
                d.ellipse([ex - 0.05 * hh, y0 + 0.58 * hh, ex + 0.05 * hh, y0 + 0.68 * hh], outline=(225, 225, 230), width=3)
    else:
        # VALERIE: no eyes ever. Broad prominent nose + mouth with yaeba fangs.
        d.polygon([(hx - 0.07 * hh, eye_y + 0.10 * hh), (hx + 0.07 * hh, eye_y + 0.10 * hh),
                   (hx + 0.03 * hh, eye_y + 0.24 * hh), (hx - 0.03 * hh, eye_y + 0.24 * hh)], fill=skin_d)
        d.ellipse([hx - 0.045 * hh, eye_y + 0.20 * hh, hx - 0.015 * hh, eye_y + 0.24 * hh], fill=(40, 28, 24))
        d.ellipse([hx + 0.015 * hh, eye_y + 0.20 * hh, hx + 0.045 * hh, eye_y + 0.24 * hh], fill=(40, 28, 24))
        my = eye_y + 0.40 * hh
        d.ellipse([hx - 0.11 * hh, my - 0.03 * hh, hx + 0.11 * hh, my + 0.07 * hh], fill=(120, 50, 55))
        d.ellipse([hx - 0.09 * hh, my - 0.015 * hh, hx + 0.09 * hh, my + 0.03 * hh], fill=(255, 255, 255))
        # yaeba fangs: two white triangles pointing down from the upper lip
        for side in (-1, 1):
            fx = hx + side * 0.05 * hh
            d.polygon([(fx - 0.025 * hh, my - 0.015 * hh), (fx + 0.025 * hh, my - 0.015 * hh),
                       (fx, my + 0.055 * hh)], fill=(255, 255, 255))
        soft_ellipse(im, hx - 0.03 * hh, my + 0.05 * hh, 0.04 * hh, 0.015 * hh, (255, 255, 255), 90)
        d = ImageDraw.Draw(im, "RGBA")

    # ---- chokers (tammy: stacked + heart; valerie: spiked; janae: chain) ----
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
        d.line([(hx - 0.16 * hh, y0 + 1.12 * hh), (hx + 0.16 * hh, y0 + 1.12 * hh)], fill=(225, 225, 230), width=3)
        d.polygon([(hx - 0.03 * hh, y0 + 1.12 * hh), (hx + 0.03 * hh, y0 + 1.12 * hh),
                   (hx, y0 + 1.20 * hh)], fill=(225, 225, 230))

# ---------------- the four posters ----------------
def _base(bg_top, bg_bot):
    im = Image.new("RGB", (W, H), bg_top)
    d = ImageDraw.Draw(im)
    vgrad(d, bg_top, bg_bot)
    return im, d

def v3_tammy():
    im, d = _base((255, 214, 228), (255, 150, 190))
    rays(d, 300, 300, 16, (255, 236, 242), (255, 190, 212))
    rnd = random.Random(201)
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 90), rnd, 1.5, 4.5)
    for (x, y, s) in [(70, 120, 12), (520, 90, 10), (90, 420, 9), (520, 480, 11), (470, 180, 8), (120, 240, 7)]:
        sparkle(d, x, y, s, (255, 255, 255))
    spec = dict(cx=300, top=100, Hf=590, sway=12, skin=(168, 112, 78),
                hair=((52, 96, 214), (28, 58, 150), (120, 165, 255)),
                thick=0.0, face="tammy", hair_style="tammy", pose="relaxed",
                outfit="tammy", torso=(24, 20, 30), sleeve=(24, 20, 30), legs=(168, 112, 78))
    figure(im, spec)
    front_hair_and_face(im, spec)
    d = ImageDraw.Draw(im, "RGBA")
    # tablet low at her side (canon: 001R — tablet in left hand, low at her side)
    hh = 590 / 7.0
    hx = 300 + _sway_at(0.5, 12)
    tx, ty = hx - 0.62 * hh, 100 + 3.45 * hh
    tab = Image.new("RGBA", (120, 150), (0, 0, 0, 0))
    td = ImageDraw.Draw(tab)
    td.rounded_rectangle([4, 4, 116, 146], radius=12, fill=(20, 18, 30, 255), outline=(255, 120, 170, 255), width=4)
    td.rectangle([16, 16, 104, 122], fill=(40, 60, 110, 255))
    td.line([(30, 40), (90, 40)], fill=(255, 255, 255, 200), width=3)
    td.line([(30, 60), (75, 60)], fill=(255, 255, 255, 140), width=3)
    tab = tab.rotate(12, expand=True, resample=Image.BICUBIC)
    im.paste(tab, (int(tx - tab.width / 2), int(ty - tab.height / 2)), tab)
    soft_ellipse(im, 300, 700, 120, 12, (0, 0, 0), 45)  # contact shadow grounds the feet
    band2(ImageDraw.Draw(im), "TAMMY", "dear diary")
    border2(ImageDraw.Draw(im), (255, 255, 255))
    return im

def v3_valerie():
    im, d = _base((38, 22, 58), (12, 8, 20))
    # glow behind the figure so the black silhouette separates from the dark bg
    rgrad(d, 300, 380, 360, (96, 62, 138), (38, 22, 58))
    moon(d, 470, 110, 62, (245, 240, 220), (38, 22, 58))
    rnd = random.Random(202)
    halftone(d, (0, 60, W, 300), 30, (255, 255, 255, 70), rnd, 1.0, 3.0)
    for (x, y, s) in [(80, 140, 9), (150, 90, 7), (90, 300, 8), (510, 260, 9), (430, 420, 7)]:
        sparkle(d, x, y, s, (220, 200, 255))
    spec = dict(cx=300, top=100, Hf=590, sway=10, skin=(112, 72, 50),
                hair=((28, 22, 30), (14, 11, 16), (115, 100, 120)),
                thick=0.0, face="valerie", hair_style="valerie", pose="arms_out",
                outfit="valerie", torso=(18, 14, 22), sleeve=(18, 14, 22), legs=(112, 72, 50))
    figure(im, spec)
    front_hair_and_face(im, spec)
    band2(ImageDraw.Draw(im), "VALERIE", "the rival")
    border2(ImageDraw.Draw(im), (200, 170, 255))
    return im

def v3_janae():
    im, d = _base((16, 90, 96), (8, 44, 52))
    hgrad(d, (16, 90, 96), (24, 120, 110), 0, W, 0, 560)
    rnd = random.Random(203)
    for (x, y, s) in [(80, 110, 11), (520, 100, 10), (90, 380, 9), (515, 420, 10), (470, 200, 8)]:
        star(d, x, y, s, (255, 214, 120))
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 60), rnd, 1.5, 4.0)
    spec = dict(cx=300, top=100, Hf=590, sway=12, skin=(178, 122, 84),
                hair=((22, 18, 24), (10, 8, 12), (125, 108, 118)),
                thick=0.55, face="janae", hair_style="janae", pose="hands_hips",
                outfit="janae", torso=(28, 26, 32), sleeve=(28, 26, 32), legs=(32, 34, 48))
    figure(im, spec)
    front_hair_and_face(im, spec)
    soft_ellipse(im, 300, 700, 135, 13, (0, 0, 0), 60)  # contact shadow grounds the feet
    band2(ImageDraw.Draw(im), "JAE", "buckle up")
    border2(ImageDraw.Draw(im), (255, 214, 120))
    return im

def v3_quezada():
    im, d = _base((18, 18, 34), (8, 8, 16))
    rgrad(d, 130, 300, 260, (60, 90, 220), (18, 18, 34))
    rgrad(d, 480, 340, 240, (200, 50, 60), (18, 18, 34))
    rnd = random.Random(204)
    noise(d, (0, 0, W, 714), (255, 255, 255, 60), rnd, 220)
    for (x, y, s) in [(90, 120, 9), (510, 110, 9), (80, 480, 8)]:
        sparkle(d, x, y, s, (200, 210, 255))
    spec = dict(cx=300, top=100, Hf=590, sway=10, skin=(132, 88, 60),
                hair=((32, 26, 22), (16, 12, 10), (145, 115, 85)),
                thick=0.0, face="quezada", hair_style="dreads", pose="relaxed",
                outfit="quezada", torso=(30, 32, 44), sleeve=(30, 32, 44), legs=(34, 38, 56))
    figure(im, spec)
    front_hair_and_face(im, spec)
    soft_ellipse(im, 300, 700, 135, 13, (0, 0, 0), 60)  # contact shadow grounds the feet
    band2(ImageDraw.Draw(im), "QUEZADA", "nigi · ara")
    border2(ImageDraw.Draw(im), (160, 180, 255))
    return im

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("figure_v3_tammy", v3_tammy), ("figure_v3_valerie", v3_valerie),
                     ("figure_v3_janae", v3_janae), ("figure_v3_quezada", v3_quezada)]:
        im = fn()
        p = os.path.join(OUT, name + ".png")
        im.save(p)
        print(name, os.path.getsize(p), "bytes")
