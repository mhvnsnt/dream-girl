#!/usr/bin/env python3
"""Phase 1 demos — REAL-ART COMPOSITES (Poster Figure Upgrade lane).
Studio Orange layering + the showcase builder's method:
background -> fills UNDER the figure -> contact shadow -> figure (real
approved art, read-only, never redrawn) -> text LAST.
Faces are protected: nothing is pasted over a face.
Same 600x850, PIL only, deterministic. No AI, no photos beyond the
approved art itself. Usage: python3 make_composites_v3.py [outdir]
"""
import math, os, random, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 600, 850
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "composites_v3")
DG = "/home/hatch/workspace/dream-girl/designs"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(sz):
    try:
        return ImageFont.truetype(SANS, sz)
    except Exception:
        return ImageFont.load_default()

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

def band2(d, word, sub="", bg=(32, 26, 54), fg=(255, 255, 255), sz=54, accent=(255, 236, 140)):
    d.rectangle([0, H * 0.84, W, H], fill=bg)
    d.line([(0, H * 0.84), (W, H * 0.84)], fill=accent, width=4)
    star(d, 56, H * 0.905, 13, accent)
    star(d, W - 56, H * 0.905, 13, accent)
    d.text((W / 2, H * 0.905), word, fill=fg, font=font(sz), anchor="mm")
    if sub:
        d.text((W / 2, H * 0.965), sub, fill=accent, font=font(26), anchor="mm")

def border2(d, col, w=6, inset=14):
    d.rectangle([3, 3, W - 4, H - 4], outline=col, width=w)
    d.rectangle([inset, inset, W - 1 - inset, H - 1 - inset], outline=col, width=2)

def contact_shadow(im, cx, cy, rx, alpha=70):
    """Soft blurred ellipse under the feet — the cover-research grounding device."""
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    sd = ImageDraw.Draw(sh)
    sd.ellipse([cx - rx, cy - 12, cx + rx, cy + 12], fill=(0, 0, 0, alpha))
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    im.paste(sh, (0, 0), sh)

def paste_art(im, path, box):
    """Paste an approved RGBA cutout into box (keeps aspect), return placed box."""
    art = Image.open(path).convert("RGBA")
    bw, bh = box[2] - box[0], box[3] - box[1]
    s = min(bw / art.width, bh / art.height)
    art = art.resize((int(art.width * s), int(art.height * s)), Image.LANCZOS)
    x = box[0] + (bw - art.width) // 2
    y = box[1] + (bh - art.height) // 2
    im.paste(art, (x, y), art)
    return (x, y, x + art.width, y + art.height)

# ---------------- the four composites ----------------
def c_tammy():
    im = Image.new("RGB", (W, H), (255, 214, 228))
    d = ImageDraw.Draw(im)
    vgrad(d, (255, 214, 228), (255, 150, 190))
    rays(d, 300, 300, 16, (255, 236, 242), (255, 190, 212))
    rnd = random.Random(301)
    halftone(d, (0, 560, W, 714), 26, (255, 255, 255, 90), rnd, 1.5, 4.5)
    # sparkles only in the empty side bands — NEVER over the face
    for (x, y, s) in [(60, 130, 11), (540, 110, 10), (70, 430, 9), (530, 470, 10), (60, 600, 8)]:
        sparkle(d, x, y, s, (255, 255, 255))
    contact_shadow(im, 300, 700, 130)
    paste_art(im, f"{DG}/tammy-figure-cutout-v2-tablet.png", (60, 95, 540, 705))
    band2(ImageDraw.Draw(im), "TAMMY", "real art · v4 cutout")
    border2(ImageDraw.Draw(im), (255, 255, 255))
    return im

def c_janae():
    im = Image.new("RGB", (W, H), (16, 90, 96))
    d = ImageDraw.Draw(im)
    hgrad(d, (16, 90, 96), (24, 120, 110), 0, W, 0, 560)
    rnd = random.Random(302)
    for (x, y, s) in [(70, 110, 11), (530, 100, 10), (70, 380, 9), (530, 420, 10), (480, 200, 8)]:
        star(d, x, y, s, (255, 214, 120))
    halftone(d, (0, 620, W, 714), 26, (255, 255, 255, 60), rnd, 1.5, 4.0)
    # 3/4 figure (head to hips) — placed large, no feet, so no contact shadow
    paste_art(im, f"{DG}/cutout-janae-v2.png", (40, 100, 560, 705))
    band2(ImageDraw.Draw(im), "JAE", "real art · approved cutout")
    border2(ImageDraw.Draw(im), (255, 214, 120))
    return im

def c_quezada():
    im = Image.new("RGB", (W, H), (18, 18, 34))
    d = ImageDraw.Draw(im)
    vgrad(d, (18, 18, 34), (8, 8, 16))
    rgrad(d, 130, 300, 260, (60, 90, 220), (18, 18, 34))   # blue nigi glow
    rgrad(d, 480, 340, 240, (200, 50, 60), (18, 18, 34))   # red ara glow
    rnd = random.Random(303)
    for (x, y, s) in [(80, 120, 9), (520, 110, 9), (80, 480, 8), (520, 520, 8)]:
        sparkle(d, x, y, s, (200, 210, 255))
    contact_shadow(im, 300, 700, 110)
    paste_art(im, f"{DG}/cutout-quezada.png", (140, 95, 460, 705))
    band2(ImageDraw.Draw(im), "QUEZADA", "real art · approved cutout")
    border2(ImageDraw.Draw(im), (160, 180, 255))
    return im

def c_valerie():
    im = Image.new("RGB", (W, H), (38, 22, 58))
    d = ImageDraw.Draw(im)
    vgrad(d, (38, 22, 58), (12, 8, 20))
    rgrad(d, 300, 380, 360, (96, 62, 138), (38, 22, 58))
    moon(d, 500, 100, 46, (245, 240, 220), (38, 22, 58))
    rnd = random.Random(304)
    halftone(d, (0, 60, W, 300), 30, (255, 255, 255, 70), rnd, 1.0, 3.0)
    for (x, y, s) in [(70, 140, 9), (70, 300, 8), (530, 300, 8)]:
        sparkle(d, x, y, s, (220, 200, 255))
    # framed portrait: the keeper portrait is a JPG (no alpha), so it hangs
    # as a framed picture — an honest poster device, not a fake cutout
    por = Image.open(f"{DG}/valerie-portraits/valerie-portrait-1-front.jpg").convert("RGB")
    por = por.resize((420, 571), Image.LANCZOS)
    im.paste(por, (90, 105))
    fd = ImageDraw.Draw(im)
    fd.rectangle([84, 99, 516, 682], outline=(255, 214, 120), width=6)
    fd.rectangle([96, 111, 504, 670], outline=(255, 214, 120), width=2)
    band2(ImageDraw.Draw(im), "VALERIE", "real art · framed portrait")
    border2(ImageDraw.Draw(im), (200, 170, 255))
    return im

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, fn in [("composite_v3_tammy", c_tammy), ("composite_v3_janae", c_janae),
                     ("composite_v3_quezada", c_quezada), ("composite_v3_valerie", c_valerie)]:
        im = fn()
        p = os.path.join(OUT, name + ".png")
        im.save(p)
        print(name, os.path.getsize(p), "bytes")
