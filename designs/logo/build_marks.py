#!/usr/bin/env python3
"""Dream Girl logo marks — built from golden-ratio (Fibonacci) circle geometry.
Sizes used: diameters 13, 21, 34, 55 (Fibonacci / phi progression), per research:
Twitter bird = interlocking circle sets; Apple = 7 Fibonacci circles; Pepsi =
intersecting circles in golden proportion. Small-size rules (reduction research):
one silhouette, 3-5 curves, no trapped pockets, eye dots dropped at favicon size,
silhouette must survive alone."""
from PIL import Image, ImageDraw, ImageFont
import math

U = 10            # px per unit, marks drawn in a 120-unit box -> 1200px
BOX = 120 * U
SS = 1            # already supersampled via U

def heart_pts(cx, cy, w, rot_deg=0.0, n=60):
    """Parametric heart, width w units, centered cx,cy."""
    pts = []
    h = w * 1.05
    for i in range(n + 1):
        t = 2 * math.pi * i / n
        x = 16 * math.sin(t) ** 3
        y = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
        pts.append((x / 32.0 * w, -y / 34.0 * h))
    r = math.radians(rot_deg)
    out = []
    for x, y in pts:
        xr = x * math.cos(r) - y * math.sin(r)
        yr = x * math.sin(r) + y * math.cos(r)
        out.append(((cx + xr) * U, (cy + yr) * U))
    return out

def ellipse_layer(w_units, h_units):
    lay = Image.new("RGBA", (int(w_units * U) + 4, int(h_units * U) + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse([2, 2, lay.width - 3, lay.height - 3], fill=(0, 0, 0, 255))
    return lay

def paste_rot(base, layer, cx, cy, angle):
    rot = layer.rotate(angle, expand=True, resample=Image.BICUBIC)
    base.alpha_composite(rot, (int(cx * U - rot.width / 2), int(cy * U - rot.height / 2)))

BLACK = (10, 10, 12, 255)
WHITE = (255, 255, 255, 255)

def mark_a():
    """BUNNY FRONT — head d34, ears length 55 width 13, heart cheek cut."""
    img = Image.new("RGBA", (BOX, BOX), (0, 0, 0, 0))
    ear = ellipse_layer(13, 55)
    paste_rot(img, ear, 49.5, 56.5, 8)    # left ear tilts out
    paste_rot(img, ear, 70.5, 56.5, -8)
    d = ImageDraw.Draw(img)
    d.ellipse([(60 - 17) * U, (84 - 17) * U, (60 + 17) * U, (84 + 17) * U], fill=BLACK)
    for ex in (54, 66):  # eyes
        d.ellipse([(ex - 2) * U, (82 - 2) * U, (ex + 2) * U, (82 + 2) * U], fill=WHITE)
    d.polygon(heart_pts(68, 93, 9, -12), fill=WHITE)  # signature heart cut
    return img

def mark_b():
    """@ BUNNY — ring 34 outer / 24 inner, ONE bunny silhouette inside, @ tail hook."""
    img = Image.new("RGBA", (BOX, BOX), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([(60 - 34) * U, (62 - 34) * U, (60 + 34) * U, (62 + 34) * U], fill=BLACK)
    # punch the counter with a true alpha erase
    punch = Image.new("RGBA", (BOX, BOX), (0, 0, 0, 0))
    pd = ImageDraw.Draw(punch)
    pd.ellipse([(60 - 24) * U, (62 - 24) * U, (60 + 24) * U, (62 + 24) * U], fill=(0, 0, 0, 255))
    img = Image.fromarray((np.asarray(img).astype(int) - np.asarray(punch).astype(int)).clip(0, 255).astype("uint8")) if False else img
    # simpler: rebuild ring as thick arc outline
    img = Image.new("RGBA", (BOX, BOX), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([(60 - 34) * U, (62 - 34) * U, (60 + 34) * U, (62 + 34) * U], outline=BLACK, width=int(10 * U))
    # @ tail: short thick stem descending on the right, classic @ right stroke
    d.line([(86 * U, 52 * U), (84 * U, 84 * U)], fill=BLACK, width=int(10 * U))
    d.ellipse([(86 - 5) * U, (52 - 5) * U, (86 + 5) * U, (52 + 5) * U], fill=BLACK)
    d.ellipse([(84 - 5) * U, (84 - 5) * U, (84 + 5) * U, (84 + 5) * U], fill=BLACK)
    # bunny silhouette: ears first, head overlapping their bases = one blob
    ear = ellipse_layer(8, 17)
    paste_rot(img, ear, 55, 47, 10)
    paste_rot(img, ear, 65, 47, -10)
    d = ImageDraw.Draw(img)
    d.ellipse([(60 - 11) * U, (69 - 11) * U, (60 + 11) * U, (69 + 11) * U], fill=BLACK)
    return img

def mark_c():
    """CAT — head d34, triangle ears from the 21-circle, heart nose cut."""
    img = Image.new("RGBA", (BOX, BOX), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.polygon([(45 * U, 64 * U), (42 * U, 34 * U), (59 * U, 50 * U)], fill=BLACK)
    d.polygon([(75 * U, 64 * U), (78 * U, 34 * U), (61 * U, 50 * U)], fill=BLACK)
    d.ellipse([(60 - 17) * U, (72 - 17) * U, (60 + 17) * U, (72 + 17) * U], fill=BLACK)
    for ex in (53, 67):
        d.ellipse([(ex - 1.8) * U, (70 - 1.8) * U, (ex + 1.8) * U, (70 + 1.8) * U], fill=WHITE)
    d.polygon(heart_pts(60, 80, 7.5, 0), fill=WHITE)
    return img

def construction_a():
    """Mark A over its golden-ratio circle grid (diameters 13/21/34/55)."""
    img = Image.new("RGBA", (BOX, BOX), (255, 255, 255, 255))
    d = ImageDraw.Draw(img)
    pink = (240, 120, 170, 255)
    for (cx, cy, r) in [(60, 84, 17), (49.5, 56.5, 27.5), (70.5, 56.5, 27.5),
                        (60, 84, 10.5), (60, 56.5, 6.5), (60, 84, 27.5)]:
        d.ellipse([(cx - r) * U, (cy - r) * U, (cx + r) * U, (cy + r) * U], outline=pink, width=max(2, U // 3))
    m = mark_a()
    img.alpha_composite(m)
    return img

def white_ver(mark):
    """White-on-transparent version for dark chips."""
    px = mark.load()
    out = Image.new("RGBA", mark.size, (0, 0, 0, 0))
    po = out.load()
    for y in range(mark.height):
        for x in range(mark.width):
            r, g, b, a = px[x, y]
            if a > 10:
                # black parts -> white; white cuts stay transparent
                lum = (int(r) + int(g) + int(b)) / 3
                if lum < 128:
                    po[x, y] = (255, 255, 255, a)
    return out

# ---------- sheet ----------
try:
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44)
    Fs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 34)
    Ft = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 58)
except Exception:
    F = Fs = Ft = ImageFont.load_default()

W, H = 1900, 1560
sheet = Image.new("RGB", (W, H), (255, 240, 246))
sd = ImageDraw.Draw(sheet)
sd.text((60, 36), "DREAM GIRL — LOGO MARK CONCEPTS", font=Ft, fill=(20, 20, 25))
sd.text((60, 108), "Built on golden-ratio circles (Fibonacci 13 / 21 / 34 / 55) — black, one silhouette each", font=Fs, fill=(90, 60, 80))

marks = [("A — BUNNY + HEART", mark_a()), ("B — @ BUNNY", mark_b()), ("C — CAT + HEART", mark_c())]
cell = 560
for i, (name, m) in enumerate(marks):
    x = 60 + i * (cell + 40)
    thumb = m.resize((cell, cell), Image.LANCZOS)
    sheet.paste(thumb, (x, 180), thumb)
    sd.text((x + 8, 180 + cell + 14), name, font=F, fill=(20, 20, 25))

# size tests
sd.text((60, 880), "SIZE TESTS — 64 / 32 / 16 px (the favicon test: silhouette must survive)", font=F, fill=(20, 20, 25))
for i, (name, m) in enumerate(marks):
    x = 60 + i * (cell + 40)
    for j, s in enumerate((64, 32, 16)):
        t = m.resize((s, s), Image.LANCZOS)
        big = t.resize((128, 128), Image.NEAREST)  # show pixels honestly
        sheet.paste(big, (x + j * 150, 950), big)
        sd.text((x + j * 150 + 8, 1086), f"{s}px", font=Fs, fill=(90, 60, 80))

# construction + reversed
sd.text((60, 1160), "PHI GRID", font=Fs, fill=(20, 20, 25))
cons = construction_a().resize((340, 340), Image.LANCZOS)
sheet.paste(cons, (60, 1220), cons)
sd.text((480, 1160), "REVERSED — WHITE ON BLACK", font=Fs, fill=(20, 20, 25))
for i, (name, m) in enumerate(marks):
    x = 480 + i * 190
    chip = Image.new("RGB", (170, 170), (12, 12, 14))
    wv = white_ver(m).resize((150, 150), Image.LANCZOS)
    chip.paste(wv, (10, 10), wv)
    sheet.paste(chip, (x, 1220))

sheet.save("/home/hatch/workspace/dream-girl/designs/logo/mark-concepts-v3.png")
for name, m in marks:
    m.save(f"/home/hatch/workspace/dream-girl/designs/logo/mark-{name[0].lower()}.png")
construction_a().save("/home/hatch/workspace/dream-girl/designs/logo/mark-a-construction.png")
print("sheet + marks saved")

def mark_a_ring():
    """OWNER'S PICK (2026-11-10 11:42 CT): Mark A inside a CLEAN thick ring.
    Ring: outer d=110 (r55, Fibonacci), stroke 13 (Fibonacci) -> inner r42.
    No @ tail, no side stem — plain circle. Bunny shifted up 5 units to
    center inside the ring."""
    img = Image.new("RGBA", (BOX, BOX), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.ellipse([(60 - 55) * U, (60 - 55) * U, (60 + 55) * U, (60 + 55) * U], outline=BLACK, width=int(13 * U))
    bunny = mark_a()
    img.alpha_composite(bunny, (0, int(-8 * U)))
    return img

def sheet_v4():
    ring = mark_a_ring()
    plain = mark_a()
    W2, H2 = 1500, 1180
    s2 = Image.new("RGB", (W2, H2), (255, 240, 246))
    d2 = ImageDraw.Draw(s2)
    d2.text((60, 36), "DREAM GIRL — THE MARK: A IN THE RING", font=Ft, fill=(20, 20, 25))
    d2.text((60, 108), "Owner's pick: bunny + heart, clean thick circle (ring 55 / stroke 13), no tail", font=Fs, fill=(90, 60, 80))
    big = ring.resize((620, 620), Image.LANCZOS)
    s2.paste(big, (60, 180), big)
    d2.text((60, 816), "THE MARK — circled A", font=F, fill=(20, 20, 25))
    small = plain.resize((300, 300), Image.LANCZOS)
    s2.paste(small, (820, 180), small)
    d2.text((820, 496), "A without ring (saved)", font=Fs, fill=(90, 60, 80))
    wv = white_ver(ring).resize((240, 240), Image.LANCZOS)
    chip = Image.new("RGB", (260, 260), (12, 12, 14))
    chip.paste(wv, (10, 10), wv)
    s2.paste(chip, (820, 560))
    d2.text((820, 836), "reversed", font=Fs, fill=(90, 60, 80))
    d2.text((60, 900), "SIZE TESTS", font=F, fill=(20, 20, 25))
    for j, s in enumerate((64, 32, 16)):
        t = ring.resize((s, s), Image.LANCZOS).resize((128, 128), Image.NEAREST)
        s2.paste(t, (60 + j * 170, 960), t)
        d2.text((68 + j * 170, 1096), f"{s}px", font=Fs, fill=(90, 60, 80))
    s2.save("/home/hatch/workspace/dream-girl/designs/logo/mark-a-ring-sheet.png")
    ring.save("/home/hatch/workspace/dream-girl/designs/logo/mark-a-ring.png")
    print("v4 sheet saved")

sheet_v4()
