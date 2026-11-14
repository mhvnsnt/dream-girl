#!/usr/bin/env python3
"""Upgraded procedural posters for Tammy's room (Dream Girl) — Pack Two, Python path.
Same method as make_posters.py v1 (PIL only, deterministic fixed seeds,
600x850 PNG, no AI, no photos) with MORE DETAIL:
new primitives — smooth spline curves, arcs, halftone dots, layered
gradients (vertical + horizontal + radial), texture/noise, hatch, checker,
double borders, scallops, outline text, and the title band treated as
design (rule line + sub-word + stars) instead of just a label.
Original art only -- evokes inspirations, never copies/traces copyrighted art.
28 new designs (v2_00..v2_27): 24 new motifs + 4 remasters of Pack One
designs rebuilt with v2 detail (manga grid, logo lockup, dusk, title card).
The 36 Pack One designs stay reproducible via make_posters.py — this script
ADDS detail, it does not replace the originals.
Usage: python3 make_posters_v2.py [outdir]
"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 600, 850
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CJK = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"

def font(sz, cjk=False):
    try:
        return ImageFont.truetype(CJK if cjk else SANS, sz, index=0) if cjk else ImageFont.truetype(SANS, sz)
    except Exception:
        return ImageFont.load_default()

# ---------------- v1 helpers, carried over unchanged ----------------
def vgrad(d, top, bot, y0=0, y1=H):
    for y in range(y0, y1):
        k = (y - y0) / max(1, y1 - y0)
        d.line([(0, y), (W, y)], fill=tuple(int(top[i] * (1 - k) + bot[i] * k) for i in range(3)))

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

def band(d, word, bg=(32, 26, 54), fg=(255, 255, 255), sz=56):
    d.rectangle([0, H * 0.84, W, H], fill=bg)
    d.text((W / 2, H * 0.92), word, fill=fg, font=font(sz), anchor="mm")

def frame(d, col=(255, 255, 255), w=6):
    d.rectangle([3, 3, W - 4, H - 4], outline=col, width=w)

def txt(d, x, y, s, t, col, anchor="mm", cjk=False):
    d.text((x, y), t, fill=col, font=font(s, cjk), anchor=anchor)

def new(bg):
    im = Image.new("RGB", (W, H), bg)
    return im, ImageDraw.Draw(im)

# ---------------- v2 primitives: more detail, same method ----------------
def hgrad(d, left, right, x0=0, x1=W, y0=0, y1=H):
    """Horizontal gradient (v1 only had vertical)."""
    for x in range(x0, x1):
        k = (x - x0) / max(1, x1 - x0)
        d.line([(x, y0), (x, y1)], fill=tuple(int(left[i] * (1 - k) + right[i] * k) for i in range(3)))

def rgrad(d, cx, cy, rmax, inner, outer, step=6):
    """Radial gradient: inner colour at the centre fading to outer at the edge."""
    for r in range(rmax, 0, -step):
        k = r / rmax
        col = tuple(int(inner[i] * (1 - k) + outer[i] * k) for i in range(3))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)

def halftone(d, box, spacing, col, rnd, rmin=1.0, rmax=5.0, axis="y"):
    """Manga screentone dots: dot radius grows along one axis."""
    x0, y0, x1, y1 = box
    for yy in range(y0, y1, spacing):
        for xx in range(x0 + (spacing // 2 if (yy // spacing) % 2 else 0), x1, spacing):
            k = ((yy - y0) / max(1, y1 - y0)) if axis == "y" else ((xx - x0) / max(1, x1 - x0))
            r = rmin + (rmax - rmin) * k
            d.ellipse([xx - r, yy - r, xx + r, yy + r], fill=col)

def noise(d, box, col, rnd, n, smin=1, smax=3):
    """Speckle texture: n tiny dots scattered in the box (deterministic seed)."""
    x0, y0, x1, y1 = box
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        s = rnd.uniform(smin, smax)
        d.ellipse([x - s, y - s, x + s, y + s], fill=col)

def hatch(im, box, gap, col, w=2):
    """Diagonal hatch lines, clipped to the box (drawn on a layer, pasted)."""
    x0, y0, x1, y1 = box
    lay = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    for x in range(-(y1 - y0), x1 - x0 + gap, gap):
        ld.line([(x, 0), (x + (y1 - y0), y1 - y0)], fill=col + (255,), width=w)
    im.paste(lay, (x0, y0), lay)

def checker(d, box, s, c1, c2):
    """Checkerboard pattern fill."""
    x0, y0, x1, y1 = box
    for yy in range(y0, y1, s):
        for xx in range(x0, x1, s):
            d.rectangle([xx, yy, xx + s, yy + s], fill=c1 if ((xx - x0) // s + (yy - y0) // s) % 2 == 0 else c2)

def ring(d, cx, cy, r, col, w=6):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=col, width=w)

def arc_seg(d, cx, cy, r, a0, a1, col, w=8):
    d.arc([cx - r, cy - r, cx + r, cy + r], a0, a1, fill=col, width=w)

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

def border2(d, col, w=6, inset=14):
    """Double border: outer frame + inner hairline."""
    frame(d, col, w)
    d.rectangle([inset, inset, W - 1 - inset, H - 1 - inset], outline=col, width=2)

def scallop(d, x0, y, x1, r, col):
    """Row of semicircles hanging from a horizontal edge."""
    x = x0
    while x + 2 * r <= x1:
        d.pieslice([x, y - r, x + 2 * r, y + r], 0, 180, fill=col)
        x += 2 * r

def band2(d, word, sub="", bg=(32, 26, 54), fg=(255, 255, 255), sz=54, accent=(255, 236, 140)):
    """Title band as design: rule line on top, stars flanking the word, sub-word below."""
    d.rectangle([0, H * 0.84, W, H], fill=bg)
    d.line([(0, H * 0.84), (W, H * 0.84)], fill=accent, width=4)
    star(d, 56, H * 0.905, 13, accent)
    star(d, W - 56, H * 0.905, 13, accent)
    d.text((W / 2, H * 0.905), word, fill=fg, font=font(sz), anchor="mm")
    if sub:
        d.text((W / 2, H * 0.965), sub, fill=accent, font=font(26), anchor="mm")

def otxt(d, x, y, s, t, col, stroke, sw=3, anchor="mm", cjk=False):
    """Text with an outline (stroke) so it pops off busy backgrounds."""
    d.text((x, y), t, fill=col, font=font(s, cjk), anchor=anchor, stroke_width=sw, stroke_fill=stroke)

def petal(im, x, y, s, col, ang):
    """One sakura petal: ellipse drawn on a tile, rotated, pasted."""
    s = int(round(s))
    p = Image.new("RGBA", (s * 2, s * 2), (0, 0, 0, 0))
    pd = ImageDraw.Draw(p)
    pd.ellipse([s * 0.2, 0, s * 1.8, s * 2], fill=col + (255,))
    p = p.rotate(ang, expand=True, resample=Image.BICUBIC)
    im.paste(p, (int(x - p.width / 2), int(y - p.height / 2)), p)

def zigzag(d, x, y0, y1, amp, col, w=12):
    """Vertical lightning bolt: thick zigzag with a white core."""
    pts = []
    n = 7
    for i in range(n + 1):
        yy = y0 + (y1 - y0) * i / n
        xx = x + (amp if i % 2 == 0 else -amp) * (1 - i / n * 0.5)
        pts.append((xx, yy))
    d.line(pts, fill=col, width=w, joint="curve")
    d.line(pts, fill=(255, 255, 255), width=max(2, w // 3), joint="curve")

def groove(d, cx, cy, r, col, w=2):
    ring(d, cx, cy, r, col, w)

def paste_clip(im, layer, box):
    """Paste an RGBA layer onto im, clipped to the box (keeps art inside a panel)."""
    mask = Image.new("L", im.size, 0)
    md = ImageDraw.Draw(mask)
    md.rectangle(box, fill=255)
    im.paste(layer, (0, 0), mask)

# ---------------- DESIGNS v2_00..v2_13 ----------------
def v2_sakura():  # layered gradients + radial glow + spline branch + falling petals
    im, d = new((255, 214, 228)); vgrad(d, (255, 190, 215), (255, 245, 250))
    rgrad(d, 300, 330, 260, (255, 255, 255), (255, 190, 215), step=8)
    # branch across the top, smooth spline with blossoms
    spline(d, [(20, 90), (160, 140), (300, 100), (450, 150), (590, 95)], (120, 70, 60), 10)
    rnd = random.Random(100)
    for bx, by in [(90, 120), (210, 128), (330, 105), (470, 140), (540, 105)]:
        for k in range(5):
            petal(im, bx + rnd.uniform(-30, 30), by + rnd.uniform(-14, 14), 12, (255, 255, 255), rnd.uniform(0, 360))
    for _ in range(22):  # falling petals
        petal(im, rnd.uniform(20, 580), rnd.uniform(180, 690), rnd.uniform(10, 18),
              rnd.choice([(255, 150, 190), (255, 200, 220), (255, 255, 255)]), rnd.uniform(0, 360))
    otxt(d, 300, 420, 72, "sakura", (255, 60, 120), (255, 255, 255), 4)
    txt(d, 300, 500, 40, "はなびら", (120, 60, 90), cjk=True)
    band2(d, "SAKURA", "falling petals", (120, 40, 80), (255, 255, 255)); border2(d, (255, 255, 255)); return im

def v2_tammy():  # silhouette + halftone bg + hair as cap + locks (face stays open, not a hood)
    im, d = new((255, 150, 190)); rnd = random.Random(101)
    halftone(d, (0, 0, W, 700), 26, (255, 255, 255), rnd, 1, 4)
    # hair: cap over the top + two locks falling to the shoulders
    d.ellipse([150, 90, 450, 340], fill=(70, 150, 255))
    spline(d, [(205, 210), (185, 340), (205, 480)], (70, 150, 255), 52)
    spline(d, [(395, 210), (415, 340), (395, 480)], (70, 150, 255), 52)
    # neck + shoulders
    d.rectangle([280, 350, 320, 480], fill=(255, 220, 200))
    d.rounded_rectangle([170, 470, 430, 700], radius=40, fill=(30, 30, 50))
    # face, open between the locks
    d.ellipse([215, 185, 385, 365], fill=(255, 220, 200))
    d.ellipse([215, 185, 385, 365], outline=(70, 150, 255), width=6)
    d.ellipse([250, 258, 282, 280], fill=(40, 30, 60)); d.ellipse([318, 258, 350, 280], fill=(40, 30, 60))
    d.polygon([(296, 295), (310, 295), (303, 309)], fill=(255, 120, 170))  # nose hint
    d.arc([268, 311, 332, 347], 0, 180, fill=(40, 30, 60), width=5)  # smile
    d.polygon([(256, 293), (264, 277), (272, 293)], fill=(40, 30, 60))  # mark under the eye
    d.polygon([(256, 293), (264, 309), (272, 293)], fill=(40, 30, 60))
    band2(d, "TAMMY", "diary girl", (30, 30, 50), (255, 150, 190)); border2(d, (255, 255, 255)); return im

def v2_janae():  # silhouette + checker border + buckle belt, face fully visible
    im, d = new((90, 40, 120)); rnd = random.Random(102)
    checker(d, (0, 0, W, 60), 30, (255, 220, 90), (90, 40, 120))
    checker(d, (0, 654, W, 714), 30, (255, 220, 90), (90, 40, 120))
    noise(d, (0, 60, W, 654), (255, 220, 90), rnd, 120)
    # hair: cap over the top + two locks falling to the shoulders
    d.ellipse([150, 90, 450, 340], fill=(30, 30, 40))
    spline(d, [(205, 210), (185, 340), (205, 420)], (30, 30, 40), 46)
    spline(d, [(395, 210), (415, 340), (395, 420)], (30, 30, 40), 46)
    # neck + body below the chin
    d.rectangle([280, 330, 320, 370], fill=(200, 150, 120))
    d.polygon([(200, 360), (400, 360), (430, 470), (170, 470)], fill=(30, 30, 40))
    # face, open between the locks
    d.ellipse([215, 170, 385, 340], fill=(200, 150, 120))
    d.ellipse([215, 170, 385, 340], outline=(30, 30, 40), width=6)
    d.ellipse([255, 245, 285, 267], fill=(30, 30, 30)); d.ellipse([315, 245, 345, 267], fill=(30, 30, 30))
    d.arc([270, 285, 330, 320], 0, 180, fill=(30, 30, 30), width=5)
    # belt with the buckle
    d.rectangle([0, 470, W, 540], fill=(60, 40, 90))
    d.rounded_rectangle([180, 420, 420, 600], radius=40, fill=(255, 255, 255), outline=(255, 220, 90), width=10)
    d.ellipse([240, 460, 360, 560], fill=(255, 214, 228), outline=(60, 40, 90), width=5)
    d.ellipse([270, 490, 295, 515], fill=(30, 30, 30)); d.ellipse([305, 490, 330, 515], fill=(30, 30, 30))
    d.arc([275, 520, 325, 555], 0, 180, fill=(30, 30, 30), width=6)
    heart(d, 300, 650, 26, (255, 60, 120))
    band2(d, "JANAE", "jae", (60, 40, 90), (255, 220, 90)); border2(d, (255, 220, 90)); return im

def v2_valerie():  # dark + moon + finer hair strands, NO eyes drawn (canon)
    im, d = new((16, 10, 32)); rnd = random.Random(103)
    moon(d, 300, 200, 110, (230, 220, 245), (16, 10, 32))
    halftone(d, (0, 0, W, 700), 30, (255, 120, 180), rnd, 1, 3)
    d.polygon([(190, 260), (230, 90), (300, 220)], fill=(40, 30, 60))  # cat ears
    d.polygon([(410, 260), (370, 90), (300, 220)], fill=(40, 30, 60))
    d.ellipse([150, 200, 450, 620], fill=(230, 220, 245))  # hair mass
    for i, x in enumerate(range(165, 450, 48)):  # fine pointed strands covering the eyes
        d.polygon([(x, 330), (x + 36, 330), (x + 30, 520), (x + 18, 548), (x + 6, 520)], fill=(40, 30, 60))
        d.line([(x + 18, 340), (x + 18, 520)], fill=(90, 70, 120), width=2)
    d.ellipse([255, 545, 345, 585], fill=(120, 40, 60))  # mouth + fangs hint only
    d.polygon([(275, 550), (290, 550), (282, 572)], fill=(255, 255, 255))
    d.polygon([(310, 550), (325, 550), (318, 572)], fill=(255, 255, 255))
    heart(d, 300, 660, 20, (255, 60, 120))
    band2(d, "VALERIE", "goth catgirl", (16, 10, 32), (255, 120, 180)); border2(d, (255, 120, 180)); return im

def v2_manga():  # REMASTER of u02: 6 panels, real halftone, double borders, burst clipped to its panel
    im, d = new((250, 250, 250)); rnd = random.Random(104)
    panels = [(20, 20, 290, 300), (310, 20, 580, 300), (20, 320, 190, 700), (210, 320, 390, 500),
              (410, 320, 580, 500), (210, 520, 580, 700)]
    for (x0, y0, x1, y1) in panels:
        d.rectangle([x0, y0, x1, y1], fill=(255, 255, 255), outline=(20, 20, 20), width=6)
    halftone(d, (28, 28, 282, 292), 12, (60, 60, 60), rnd, 1, 4)
    d.ellipse([120, 90, 220, 230], fill=(20, 20, 20))  # black oval panel 1
    halftone(d, (318, 28, 572, 292), 12, (255, 120, 170), rnd, 1, 4, axis="x")
    star(d, 445, 160, 70, (255, 220, 90)); star(d, 445, 160, 34, (255, 60, 120))
    moon(d, 105, 510, 55, (255, 200, 220), (255, 255, 255))  # pink moon so it reads on white
    d.ellipse([250, 360, 350, 460], fill=(255, 120, 170))  # circle panel 4
    heart(d, 300, 410, 34, (255, 255, 255))
    # burst panel 5: rays drawn on a layer, clipped to the panel so they cannot spill over
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    rays(ld, 495, 410, 10, (255, 255, 255), (255, 220, 90), r=140)
    paste_clip(im, lay, (410, 320, 580, 500))
    for x, y in [(280, 580), (360, 660), (480, 600)]:
        heart(d, x, y, 22, (255, 60, 120))  # hearts panel 6
    for (x0, y0, x1, y1) in panels:  # inner hairlines last, on top of the art
        d.rectangle([x0 + 8, y0 + 8, x1 - 8, y1 - 8], outline=(20, 20, 20), width=2)
    band2(d, "MANGA", "six panels", (20, 20, 20), (255, 255, 255)); border2(d, (20, 20, 20)); return im

def v2_plush():  # plush shelf: FIVE different toys (plush rule: varied, not the same toy)
    im, d = new((255, 226, 236)); rnd = random.Random(105)
    halftone(d, (0, 0, W, 300), 24, (255, 150, 190), rnd, 1, 3)
    d.rectangle([0, 560, W, 620], fill=(180, 120, 80))  # shelf
    d.rectangle([0, 560, W, 572], fill=(255, 255, 255))
    # bunny plush
    d.ellipse([60, 340, 110, 450], fill=(255, 255, 255), outline=(255, 120, 170), width=5)
    d.ellipse([120, 340, 170, 450], fill=(255, 255, 255), outline=(255, 120, 170), width=5)
    d.ellipse([70, 440, 160, 560], fill=(255, 255, 255), outline=(255, 120, 170), width=5)
    d.ellipse([95, 490, 112, 507], fill=(30, 30, 30)); d.ellipse([118, 490, 135, 507], fill=(30, 30, 30))
    heart(d, 115, 530, 12, (255, 60, 120))
    # cat plush
    d.polygon([(210, 460), (230, 390), (265, 450)], fill=(60, 40, 90))
    d.polygon([(320, 460), (300, 390), (265, 450)], fill=(60, 40, 90))
    d.ellipse([205, 440, 325, 560], fill=(200, 160, 255), outline=(60, 40, 90), width=5)
    d.ellipse([240, 490, 258, 508], fill=(30, 30, 30)); d.ellipse([272, 490, 290, 508], fill=(30, 30, 30))
    # star plush
    star(d, 420, 500, 75, (255, 220, 90)); star(d, 420, 500, 40, (255, 150, 60))
    d.ellipse([400, 480, 416, 496], fill=(30, 30, 30)); d.ellipse([424, 480, 440, 496], fill=(30, 30, 30))
    # heart plush
    heart(d, 520, 500, 55, (255, 60, 120)); heart(d, 520, 500, 28, (255, 255, 255))
    band2(d, "PLUSH", "shelf friends", (180, 40, 100), (255, 255, 255)); border2(d, (255, 255, 255)); return im

def v2_boombox():  # boombox + sound arcs + antenna spline
    im, d = new((40, 40, 70)); rnd = random.Random(106)
    noise(d, (0, 0, W, 700), (255, 255, 255), rnd, 90)
    spline(d, [(420, 120), (480, 220), (460, 300)], (200, 200, 220), 6)  # antenna
    d.ellipse([470, 100, 490, 120], fill=(255, 220, 90))
    d.rounded_rectangle([80, 300, 520, 560], radius=30, fill=(30, 30, 45), outline=(255, 255, 255), width=8)
    ring(d, 200, 430, 85, (255, 255, 255), 8); ring(d, 200, 430, 55, (255, 120, 180), 6)
    ring(d, 400, 430, 85, (255, 255, 255), 8); ring(d, 400, 430, 55, (120, 200, 255), 6)
    d.ellipse([180, 410, 220, 450], fill=(255, 255, 255)); d.ellipse([380, 410, 420, 450], fill=(255, 255, 255))
    for r in (150, 190, 230):  # sound arcs
        arc_seg(d, 300, 430, r, 300, 60, (255, 220, 90), 6)
    d.rectangle([240, 330, 360, 360], fill=(255, 220, 90))  # tuner strip
    for x in range(250, 360, 22):
        d.line([(x, 334), (x, 356)], fill=(30, 30, 45), width=3)
    band2(d, "BOOMBOX", "loud", (40, 40, 70), (255, 220, 90)); border2(d, (255, 255, 255)); return im

def v2_cassette():  # cassette tape + reels + label lines
    im, d = new((255, 240, 220)); rnd = random.Random(107)
    checker(d, (0, 0, W, 90), 30, (255, 150, 190), (255, 240, 220))
    d.rounded_rectangle([70, 180, 530, 560], radius=36, fill=(255, 255, 255), outline=(60, 40, 90), width=8)
    d.rounded_rectangle([110, 220, 490, 400], radius=20, fill=(255, 150, 190))
    ring(d, 200, 310, 55, (60, 40, 90), 6); ring(d, 400, 310, 55, (60, 40, 90), 6)
    d.ellipse([185, 295, 215, 325], fill=(60, 40, 90)); d.ellipse([385, 295, 415, 325], fill=(60, 40, 90))
    for x in (200, 400):
        for a in range(0, 360, 60):
            d.line([(x, 310), (x + 40 * math.cos(math.radians(a)), 310 + 40 * math.sin(math.radians(a)))], fill=(60, 40, 90), width=3)
    for i, y in enumerate(range(440, 540, 26)):
        d.line([(110, y), (490 - i * 40, y)], fill=(236, 150, 186), width=3)  # label lines
    d.polygon([(110, 440), (200, 440), (200, 470), (110, 470)], fill=(255, 220, 90))
    band2(d, "SIDE B", "mixtape", (60, 40, 90), (255, 255, 255)); border2(d, (60, 40, 90)); return im

def v2_headphones():  # big headphones + music notes
    im, d = new((120, 200, 250)); vgrad(d, (120, 200, 250), (255, 120, 160))
    rnd = random.Random(108)
    halftone(d, (0, 0, W, 300), 26, (255, 255, 255), rnd, 1, 3)
    arc_seg(d, 300, 420, 190, 180, 360, (30, 30, 50), 26)  # headband
    d.rounded_rectangle([90, 380, 190, 560], radius=30, fill=(30, 30, 50), outline=(255, 255, 255), width=8)
    d.rounded_rectangle([410, 380, 510, 560], radius=30, fill=(30, 30, 50), outline=(255, 255, 255), width=8)
    d.ellipse([110, 420, 170, 520], fill=(255, 120, 180)); d.ellipse([430, 420, 490, 520], fill=(255, 120, 180))
    # music notes: ellipse head + stem + flag
    for (nx, ny, s) in [(150, 220, 22), (440, 180, 26), (300, 140, 18)]:
        d.ellipse([nx - s, ny - s * 0.7, nx + s, ny + s * 0.7], fill=(255, 255, 255))
        d.line([(nx + s, ny), (nx + s, ny - s * 3)], fill=(255, 255, 255), width=6)
        d.polygon([(nx + s, ny - s * 3), (nx + s + 26, ny - s * 2.2), (nx + s, ny - s * 1.6)], fill=(255, 255, 255))
    band2(d, "TUNES", "on repeat", (30, 30, 50), (255, 255, 255)); border2(d, (255, 255, 255)); return im

def v2_night():  # deep night + halftone stars + spline clouds + skyline
    im, d = new((12, 10, 40)); rnd = random.Random(109)
    halftone(d, (0, 0, W, 480), 34, (255, 255, 255), rnd, 1, 4)
    moon(d, 430, 150, 80, (255, 240, 220), (12, 10, 40))
    for cy in (220, 300):
        spline(d, [(40, cy), (180, cy - 30), (340, cy + 10), (520, cy - 20)], (120, 140, 200), 22)
    for x, wdt, hgt in [(30, 90, 200), (140, 70, 260), (230, 110, 170), (360, 80, 230), (460, 100, 190)]:
        d.rectangle([x, 620 - hgt, x + wdt, 620], fill=(30, 20, 60))
        for wy in range(620 - hgt + 26, 600, 40):
            for wx in range(x + 12, x + wdt - 10, 26):
                d.rectangle([wx, wy, wx + 10, wy + 14], fill=(255, 220, 90))
    d.rectangle([0, 620, W, 700], fill=(20, 16, 40))
    star(d, 150, 120, 26, (255, 236, 140)); star(d, 90, 380, 18, (255, 255, 255))
    band2(d, "NIGHT", "3 a.m.", (12, 10, 40), (200, 160, 255)); border2(d, (255, 255, 255)); return im

def v2_sunrise():  # layered gradients + sun glow + rays + birds
    im, d = new((255, 170, 120)); vgrad(d, (255, 200, 120), (255, 120, 160), 0, 560)
    hgrad(d, (255, 220, 140), (255, 140, 180), 0, W, 0, 560)
    rgrad(d, 300, 420, 200, (255, 255, 220), (255, 170, 120), step=8)
    rays(d, 300, 420, 16, (255, 220, 140), (255, 255, 220), r=420)
    d.ellipse([220, 340, 380, 500], fill=(255, 200, 60), outline=(255, 255, 255), width=6)
    for x, wdt, hgt in [(30, 90, 160), (140, 70, 210), (230, 110, 140), (360, 80, 190), (460, 100, 150)]:
        d.rectangle([x, 560 - hgt, x + wdt, 560], fill=(60, 30, 80))
    d.rectangle([0, 560, W, 700], fill=(50, 30, 70))
    for bx, by in [(140, 180), (220, 140), (430, 160)]:  # birds: two-arc gulls
        d.arc([bx - 22, by - 12, bx, by + 12], 300, 60, fill=(40, 30, 60), width=5)
        d.arc([bx, by - 12, bx + 22, by + 12], 120, 240, fill=(40, 30, 60), width=5)
    band2(d, "SUNRISE", "morning", (60, 30, 80), (255, 240, 180)); border2(d, (255, 255, 255)); return im

def v2_checker():  # checkerboard bg + big outlined heart
    im, d = new((255, 255, 255))
    checker(d, (0, 0, W, 714), 60, (255, 150, 190), (255, 255, 255))
    heart(d, 300, 360, 170, (255, 60, 120))
    heart(d, 300, 360, 170, (255, 60, 120))  # redraw to thicken
    d.ellipse([130, 190, 470, 530], outline=(255, 255, 255), width=8)
    heart(d, 300, 360, 100, (255, 255, 255))
    heart(d, 300, 360, 60, (255, 60, 120))
    for x, y in [(110, 130), (490, 140), (100, 600), (500, 590)]:
        star(d, x, y, 22, (255, 220, 90))
    band2(d, "CHECKER", "pink / white", (255, 60, 120), (255, 255, 255)); border2(d, (255, 255, 255)); return im

def v2_ribbons():  # true spline ribbons + big bow
    im, d = new((255, 240, 250)); rnd = random.Random(112)
    halftone(d, (0, 0, W, 200), 24, (255, 150, 190), rnd, 1, 3)
    for k, c in enumerate([(255, 120, 180), (120, 200, 255), (255, 220, 90)]):
        y0 = 280 + k * 110
        spline(d, [(30, y0), (180, y0 - 60), (330, y0 + 50), (480, y0 - 40), (580, y0 + 20)], c, 26)
    # big bow in the middle
    d.polygon([(300, 420), (180, 340), (180, 500)], fill=(255, 60, 120))
    d.polygon([(300, 420), (420, 340), (420, 500)], fill=(255, 60, 120))
    d.ellipse([270, 390, 330, 450], fill=(200, 40, 90))
    d.polygon([(285, 450), (315, 450), (300, 560)], fill=(255, 60, 120))  # tails
    d.polygon([(285, 450), (255, 560), (285, 560)], fill=(255, 60, 120))
    band2(d, "RIBBON", "tied up", (255, 60, 120), (255, 255, 255)); border2(d, (255, 255, 255)); return im

def v2_logo2():  # REMASTER of u14: double ring + halftone + outline EN+JP
    im, d = new((255, 245, 250)); rnd = random.Random(113)
    halftone(d, (0, 0, W, 700), 28, (255, 150, 190), rnd, 1, 3)
    ring(d, 300, 310, 225, (255, 120, 180), 22)
    ring(d, 300, 310, 195, (255, 120, 180), 4)
    d.ellipse([230, 180, 290, 320], fill=(255, 255, 255), outline=(40, 30, 60), width=6)
    d.ellipse([310, 180, 370, 320], fill=(255, 255, 255), outline=(40, 30, 60), width=6)
    d.ellipse([190, 300, 410, 540], fill=(255, 255, 255), outline=(40, 30, 60), width=6)
    d.ellipse([250, 400, 280, 425], fill=(40, 30, 60)); d.ellipse([320, 400, 350, 425], fill=(40, 30, 60))
    heart(d, 375, 470, 26, (255, 60, 120))  # heart on cheek
    d.polygon([(292, 455), (308, 455), (300, 470)], fill=(255, 60, 120))
    otxt(d, 300, 620, 56, "dream girl", (40, 30, 60), (255, 255, 255), 4)
    txt(d, 300, 680, 36, "ドリームガール", (255, 60, 120), cjk=True)
    band2(d, "DREAM GIRL", "the mark", (40, 30, 60), (255, 150, 190)); border2(d, (255, 120, 180)); return im

# ---------------- DESIGNS v2_14..v2_27 ----------------
def v2_buckle2():  # buckle with a star face + studs + finer lines
    im, d = new((255, 150, 200)); rnd = random.Random(114)
    halftone(d, (0, 0, W, 250), 24, (255, 255, 255), rnd, 1, 3)
    d.rectangle([0, 330, W, 520], fill=(60, 40, 90))  # belt
    hatch(im, (0, 330, W, 520), 40, (90, 60, 130), 2)
    for x in range(0, W, 60):
        d.ellipse([x + 20, 400, x + 40, 420], fill=(255, 220, 90))
    d.rounded_rectangle([110, 180, 490, 620], radius=60, fill=(255, 255, 255), outline=(255, 220, 90), width=14)
    d.rounded_rectangle([130, 200, 470, 600], radius=48, outline=(255, 150, 200), width=4)
    d.ellipse([200, 240, 400, 440], fill=(255, 214, 228), outline=(60, 40, 90), width=6)
    star(d, 265, 320, 22, (30, 30, 30)); star(d, 335, 320, 22, (30, 30, 30))  # star eyes
    d.arc([250, 350, 350, 420], 0, 180, fill=(30, 30, 30), width=8)  # smile
    for x, y in [(170, 480), (430, 480), (300, 540)]:
        heart(d, x, y, 18, (255, 60, 120))
    sparkle(d, 150, 240, 24, (255, 220, 90)); sparkle(d, 450, 240, 24, (255, 220, 90))
    band2(d, "BUCKLE", "star face", (60, 40, 90), (255, 220, 90)); border2(d, (255, 220, 90)); return im

def v2_choker2():  # stacked choker bands + spikes + heart pendant + chains
    im, d = new((30, 20, 40)); rnd = random.Random(115)
    noise(d, (0, 0, W, 700), (255, 120, 180), rnd, 100)
    # three stacked bands
    for k, (y0, c) in enumerate([(220, (20, 20, 20)), (300, (255, 60, 120)), (380, (90, 40, 140))]):
        d.rectangle([60, y0, 540, y0 + 56], fill=c, outline=(255, 120, 180), width=4)
        for x in range(100, 540, 55):
            d.polygon([(x, y0), (x + 14, y0 - 32), (x + 28, y0)], fill=(200, 200, 220))
    # chains + heart pendant hanging from the lowest band
    for x in range(120, 540, 42):
        d.ellipse([x, 436, x + 14, 450], outline=(255, 220, 90), width=3)
    d.line([(300, 450), (300, 520)], fill=(255, 220, 90), width=4)
    heart(d, 300, 580, 70, (255, 60, 120))
    heart(d, 300, 580, 34, (255, 255, 255))
    d.polygon([(120, 300), (220, 180), (300, 300)], fill=(60, 30, 80))  # bat wings
    d.polygon([(480, 300), (380, 180), (300, 300)], fill=(60, 30, 80))
    d.polygon([(120, 300), (220, 180), (300, 300)], outline=(255, 120, 180), width=4)
    d.polygon([(480, 300), (380, 180), (300, 300)], outline=(255, 120, 180), width=4)
    band2(d, "CHOKER", "stacked", (30, 20, 40), (255, 120, 180)); border2(d, (255, 120, 180)); return im

def v2_wig2():  # long flowing wig: overlapping curtain of strands behind the head
    im, d = new((255, 240, 250)); rnd = random.Random(116)
    rgrad(d, 300, 300, 300, (255, 255, 255), (255, 220, 240), step=10)
    cols = [(70, 150, 255), (255, 120, 200), (30, 30, 40), (255, 60, 60), (255, 220, 90)]
    for i, c in enumerate(cols):  # wide overlapping strands = one curtain of hair
        x = 130 + i * 85
        spline(d, [(x, 150), (x + rnd.uniform(-70, 70), 380), (x + rnd.uniform(-90, 90), 620)], c, 70)
    # head form on a stand — blank, no face, so the hair is the hero
    d.ellipse([190, 130, 410, 350], fill=(255, 255, 255), outline=(255, 120, 180), width=8)
    d.rectangle([285, 350, 315, 560], fill=(120, 90, 60))  # stand pole
    d.ellipse([220, 550, 380, 600], fill=(120, 90, 60))  # stand base
    spline(d, [(210, 170), (300, 140), (390, 170)], (255, 120, 180), 6)  # hair part
    for x, y in [(90, 150), (510, 140), (300, 90)]:
        sparkle(d, x, y, 20, (255, 200, 40))
    band2(d, "WIGS", "long flow", (60, 40, 90), (255, 150, 200)); border2(d, (255, 150, 200)); return im

def v2_ollie():  # skateboard mid-air + motion arcs, skater bigger and clearer
    im, d = new((120, 200, 250)); rnd = random.Random(117)
    halftone(d, (0, 0, W, 300), 28, (255, 255, 255), rnd, 1, 3)
    d.rectangle([0, 600, W, 714], fill=(90, 90, 110))  # ground runs to the band
    d.line([(0, 600), (W, 600)], fill=(255, 255, 255), width=6)
    for r in (120, 160, 200):  # motion arcs under the board
        arc_seg(d, 300, 380, r, 20, 160, (255, 255, 255), 5)
    # board, tilted in the air
    d.polygon([(120, 430), (480, 340), (490, 380), (130, 470)], fill=(255, 120, 60), outline=(30, 30, 30))
    for x, y in [(200, 435), (400, 390)]:
        d.ellipse([x - 24, y - 8, x + 24, y + 30], fill=(30, 30, 30))
    # skater: head, leaning torso, front leg reaching to the board, back leg bent, arm out
    d.ellipse([250, 140, 340, 230], fill=(30, 30, 40))
    d.polygon([(272, 225), (322, 225), (352, 330), (298, 340)], fill=(30, 30, 40))
    d.polygon([(310, 330), (360, 300), (390, 340), (336, 368)], fill=(30, 30, 40))
    d.polygon([(292, 335), (330, 360), (306, 400), (274, 378)], fill=(30, 30, 40))
    d.polygon([(296, 245), (362, 212), (374, 238), (312, 272)], fill=(30, 30, 40))
    star(d, 295, 100, 34, (255, 236, 140))
    for x, y in [(90, 200), (510, 210)]:
        sparkle(d, x, y, 20, (255, 255, 255))
    band2(d, "OLLIE", "air time", (30, 30, 60), (255, 236, 140)); border2(d, (255, 255, 255)); return im

def v2_vinyl2():  # record + halftone label + grooves + tonearm
    im, d = new((20, 20, 30)); rnd = random.Random(118)
    noise(d, (0, 0, W, 700), (255, 255, 255), rnd, 80)
    d.ellipse([80, 110, 520, 550], fill=(10, 10, 10))
    for r in (205, 185, 165, 145, 125, 105):  # grooves
        groove(d, 300, 330, r, (70, 70, 70), 2)
    halftone(d, (240, 270, 360, 390), 10, (255, 255, 255), rnd, 1, 3)
    d.ellipse([240, 270, 360, 390], outline=(255, 60, 120), width=6)
    d.ellipse([290, 320, 310, 340], fill=(255, 255, 255))
    # tonearm from the top right
    d.line([(500, 130), (380, 300)], fill=(200, 200, 220), width=10)
    d.ellipse([365, 285, 395, 315], fill=(255, 220, 90))
    sparkle(d, 130, 170, 22, (255, 255, 255)); sparkle(d, 470, 500, 22, (255, 255, 255))
    txt(d, 300, 620, 40, "33 RPM", (255, 255, 255))
    band2(d, "33 RPM", "side a", (20, 20, 30), (255, 200, 90)); border2(d, (255, 255, 255)); return im

def v2_quickie2():  # neon sign: glow rings + outline text + double border
    im, d = new((40, 10, 60)); rnd = random.Random(119)
    noise(d, (0, 0, W, 700), (255, 120, 180), rnd, 90)
    ring(d, 300, 340, 250, (255, 60, 120), 6)
    ring(d, 300, 340, 230, (255, 60, 120), 3)
    d.rectangle([40, 200, 560, 480], fill=(20, 10, 30), outline=(255, 60, 120), width=10)
    d.rectangle([56, 216, 544, 464], outline=(255, 220, 90), width=3)
    otxt(d, 300, 300, 66, "QUICKIE", (255, 255, 255), (255, 60, 120), 4)
    otxt(d, 300, 390, 66, "MART", (255, 220, 90), (255, 60, 120), 4)
    for x in (110, 490):
        star(d, x, 340, 34, (255, 200, 40))
    txt(d, 300, 560, 36, "OPEN 24 HRS", (255, 255, 255))
    d.rectangle([60, 620, 540, 650], fill=(255, 60, 120))
    band2(d, "QUICKIE", "open 24 hrs", (200, 40, 70), (255, 255, 255)); border2(d, (255, 60, 120)); return im

def v2_dusk2():  # REMASTER of u34: layered gradients + halftone sky + more windows
    im, d = new((255, 170, 120)); vgrad(d, (90, 60, 140), (255, 170, 120), 0, 560)
    hgrad(d, (140, 60, 160), (255, 150, 110), 0, W, 0, 560)
    rnd = random.Random(120)
    halftone(d, (0, 0, W, 200), 26, (255, 255, 255), rnd, 1, 3)
    rgrad(d, 470, 140, 110, (255, 240, 180), (255, 170, 120), step=6)
    d.ellipse([420, 90, 520, 190], fill=(255, 230, 150), outline=(255, 255, 255), width=4)
    for x, wdt, hgt in [(30, 90, 260), (140, 70, 330), (230, 110, 220), (360, 80, 300), (460, 100, 240)]:
        d.rectangle([x, 560 - hgt, x + wdt, 560], fill=(50, 30, 80))
        d.rectangle([x, 560 - hgt, x + wdt, 560], outline=(255, 120, 170), width=3)
        for wy in range(560 - hgt + 30, 540, 44):
            for wx in range(x + 14, x + wdt - 10, 28):
                d.rectangle([wx, wy, wx + 12, wy + 16], fill=(255, 220, 90))
    d.rectangle([0, 560, W, 700], fill=(40, 30, 60))
    d.line([(300, 560), (300, 700)], fill=(255, 220, 90), width=8)
    for x in range(60, 580, 110):
        d.line([(x, 630), (x + 40, 630)], fill=(255, 255, 255), width=6)
    band2(d, "DUSK", "town lights", (50, 30, 80), (255, 220, 140)); border2(d, (255, 255, 255)); return im

def v2_diary2():  # open diary spread + washi tape + finer lines
    im, d = new((255, 226, 236)); rnd = random.Random(121)
    halftone(d, (0, 0, W, 120), 24, (255, 150, 190), rnd, 1, 3)
    d.rectangle([50, 90, 550, 690], fill=(255, 255, 255), outline=(255, 120, 180), width=6)
    d.rectangle([58, 98, 542, 682], outline=(255, 120, 180), width=2)
    d.line([(300, 90), (300, 690)], fill=(255, 120, 180), width=4)  # spine
    for y in range(150, 660, 48):
        d.line([(80, y), (280, y)], fill=(236, 150, 186), width=2)
        d.line([(320, y), (520, y)], fill=(236, 150, 186), width=2)
    # washi tape strips (striped rects)
    for (tx, ty, c) in [(90, 110, (255, 220, 90)), (420, 110, (120, 200, 255)), (250, 600, (255, 150, 190))]:
        d.rectangle([tx, ty, tx + 110, ty + 28], fill=c, outline=(255, 255, 255), width=2)
        for x in range(tx + 8, tx + 110, 16):
            d.line([(x, ty), (x, ty + 28)], fill=(255, 255, 255), width=2)
    txt(d, 180, 180, 30, "day one:", (90, 40, 90), anchor="la")
    txt(d, 180, 228, 30, "pink sky", (90, 40, 90), anchor="la")
    txt(d, 410, 180, 30, "day two:", (90, 40, 90), anchor="la")
    txt(d, 410, 228, 30, "new wig", (90, 40, 90), anchor="la")
    heart(d, 180, 420, 44, (255, 60, 120)); heart(d, 420, 420, 44, (255, 60, 120))
    sparkle(d, 500, 600, 20, (255, 200, 40))
    band2(d, "DEAR DIARY", "page two", (180, 40, 100), (255, 255, 255)); border2(d, (255, 120, 180)); return im

def v2_boots2():  # platform boots + laces + stars + chunkier soles
    im, d = new((255, 220, 240)); rnd = random.Random(122)
    halftone(d, (0, 0, W, 160), 26, (255, 120, 180), rnd, 1, 3)
    for bx in (130, 330):
        d.ellipse([bx + 15, 220, bx + 125, 290], fill=(140, 80, 190))  # rounded shaft top
        d.polygon([(bx + 15, 560), (bx + 125, 560), (bx + 125, 240), (bx + 15, 240)], fill=(140, 80, 190))
        # toe: long foot jutting right, so the boot reads as a boot, not a pillar
        d.polygon([(bx + 15, 560), (bx + 125, 560), (bx + 185, 630), (bx + 150, 655), (bx + 15, 655)], fill=(140, 80, 190))
        for y in range(280, 540, 52):  # laces: criss-cross
            d.line([(bx + 20, y), (bx + 120, y + 40)], fill=(255, 220, 90), width=6)
            d.line([(bx + 120, y), (bx + 20, y + 40)], fill=(255, 220, 90), width=6)
        d.ellipse([bx + 55, 300, bx + 85, 330], fill=(255, 220, 90))
        d.rectangle([bx, 600, bx + 190, 645], fill=(255, 255, 255), outline=(30, 30, 40), width=5)
        d.rectangle([bx, 600, bx + 190, 618], fill=(255, 120, 180))
        d.rectangle([bx, 618, bx + 190, 626], fill=(255, 220, 90))
    star(d, 300, 140, 40, (255, 200, 40)); star(d, 90, 620, 24, (255, 120, 180)); star(d, 552, 620, 24, (255, 120, 180))
    band2(d, "PLATFORMS", "tall", (60, 40, 90), (255, 220, 240)); border2(d, (255, 120, 180)); return im

def v2_mirror():  # guardian mirror: ornate frame + scallops + reflection
    im, d = new((40, 30, 70)); rnd = random.Random(123)
    noise(d, (0, 0, W, 700), (255, 220, 90), rnd, 90)
    # mirror glass: radial gradient (concentric ellipses stay inside the oval —
    # the v1 vgrad spans the full width and would paint over the frame)
    rgrad(d, 300, 360, 185, (140, 200, 255), (60, 90, 160), step=6)
    d.ellipse([230, 260, 370, 400], fill=(255, 240, 220), outline=(255, 255, 255), width=4)  # full moon
    sparkle(d, 400, 450, 22, (255, 255, 255))  # reflection: moon + stars, no face
    ring(d, 300, 360, 210, (255, 220, 90), 14)  # frame, drawn after the glass
    ring(d, 300, 360, 185, (255, 220, 90), 4)
    scallop(d, 90, 150, 510, 26, (255, 220, 90))
    for x, y in [(120, 140), (480, 140), (300, 80)]:
        star(d, x, y, 22, (255, 220, 90))
    band2(d, "MIRROR", "guardian", (40, 30, 70), (255, 220, 90)); border2(d, (255, 220, 90)); return im

def v2_spiral2():  # double spiral (two arms) + halftone
    im, d = new((245, 245, 240)); rnd = random.Random(124)
    for phase in (0, math.pi):
        for i in range(200):
            t = i / 200 * 8 * math.pi + phase
            r = 8 + i * 1.5
            x, y = 300 + r * math.cos(t), 360 + r * math.sin(t)
            d.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(15, 15, 15))
    d.ellipse([270, 330, 330, 390], fill=(245, 245, 240))
    d.ellipse([285, 345, 315, 375], fill=(15, 15, 15))
    halftone(d, (0, 0, W, 120), 20, (200, 40, 60), rnd, 1, 3)
    for _ in range(12):
        sparkle(d, rnd.uniform(40, 560), rnd.uniform(40, 680), rnd.uniform(8, 18), (200, 40, 60))
    band2(d, "SPIRAL", "two arms", (15, 15, 15), (245, 245, 240)); border2(d, (15, 15, 15)); return im

def v2_shock():  # lightning bolts + burst
    im, d = new((16, 16, 48)); rnd = random.Random(125)
    rays(d, 300, 380, 20, (16, 16, 48), (60, 60, 160), r=500)
    for x, amp in [(180, 55), (300, 70), (420, 55)]:
        zigzag(d, x, 120, 560, amp, (255, 220, 90), 14)
    star(d, 300, 380, 60, (255, 255, 255))
    for x, y in [(110, 150), (490, 170), (90, 560), (510, 580)]:
        sparkle(d, x, y, 26, (255, 255, 255))
    band2(d, "SHOCK", "zap", (16, 16, 48), (255, 220, 90)); border2(d, (255, 220, 90)); return im

def v2_sweet():  # candy stripes + cherries + hearts
    im, d = new((255, 240, 245))
    for i in range(-4, 12):  # diagonal candy stripes
        d.polygon([(i * 110, 714), (i * 110 + 55, 714), (i * 110 + 455, 0), (i * 110 + 400, 0)], fill=(255, 150, 190))
    # (no glow circle behind the cherries — it read as a face: two red eyes + heart mouth)
    # two cherries at DIFFERENT heights, stems curving apart — not a face
    spline(d, [(180, 360), (160, 300), (150, 240)], (60, 120, 60), 8)
    spline(d, [(420, 480), (440, 400), (450, 320)], (60, 120, 60), 8)
    d.ellipse([120, 320, 240, 440], fill=(255, 40, 80), outline=(255, 255, 255), width=6)
    d.ellipse([360, 440, 480, 560], fill=(255, 40, 80), outline=(255, 255, 255), width=6)
    d.ellipse([145, 340, 175, 370], fill=(255, 255, 255)); d.ellipse([385, 460, 415, 490], fill=(255, 255, 255))
    heart(d, 170, 600, 36, (255, 60, 120))
    for x, y in [(110, 150), (490, 140), (500, 620)]:
        star(d, x, y, 22, (255, 220, 90))
    band2(d, "SWEET", "cherry", (200, 40, 80), (255, 255, 255)); border2(d, (255, 255, 255)); return im

def v2_title2():  # REMASTER of u35: rays + halftone + outline EN+JP + double frame
    im, d = new((255, 214, 228)); rnd = random.Random(126)
    rays(d, 300, 380, 16, (255, 214, 228), (255, 255, 255))
    halftone(d, (0, 0, W, 160), 24, (255, 120, 180), rnd, 1, 3)
    d.ellipse([110, 170, 490, 550], fill=(255, 255, 255), outline=(255, 120, 180), width=10)
    d.ellipse([130, 190, 470, 530], outline=(255, 120, 180), width=3)
    otxt(d, 300, 300, 84, "dream", (40, 30, 60), (255, 120, 180), 3)
    otxt(d, 300, 400, 84, "girl", (255, 60, 120), (255, 255, 255), 4)
    txt(d, 300, 500, 44, "ドリームガール", (40, 30, 60), cjk=True)
    heart(d, 300, 620, 26, (255, 60, 120))
    band2(d, "DREAM GIRL", "title card", (40, 30, 60), (255, 150, 190)); border2(d, (255, 120, 180)); return im

DESIGNS = [v2_sakura, v2_tammy, v2_janae, v2_valerie, v2_manga, v2_plush,
           v2_boombox, v2_cassette, v2_headphones, v2_night, v2_sunrise,
           v2_checker, v2_ribbons, v2_logo2, v2_buckle2, v2_choker2,
           v2_wig2, v2_ollie, v2_vinyl2, v2_quickie2, v2_dusk2, v2_diary2,
           v2_boots2, v2_mirror, v2_spiral2, v2_shock, v2_sweet, v2_title2]
assert len(DESIGNS) == 28, len(DESIGNS)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for i, fn in enumerate(DESIGNS):
        fn().save(os.path.join(OUT, f"poster_v2_{i:02d}.png"))
        print(f"poster_v2_{i:02d}.png", fn.__name__)
    print("28 posters ->", OUT)
