#!/usr/bin/env python3
"""Dream Girl COVER v3 — owner direction (2026-11-10 16:11-16:12 CT):
figure = FULL extraction holding her drawing tablet (cutout v2),
fitted to the edges around the wider pose; COLLAGE decoration from
cleanly cut pieces of her own sheet (hair-study stickers). Layout
otherwise = v2 spec: no strips, masthead + JP subtitle, EP.1 badge,
side text Japanese."""
from PIL import Image, ImageDraw, ImageFont
import math

FIG = "/home/hatch/workspace/dream-girl/designs/tammy-figure-cutout-v2-tablet.png"
MARK = "/home/hatch/workspace/dream-girl/designs/logo/mark-a-ring.png"
OUT = "/home/hatch/workspace/dream-girl/designs/cover-layout-v3.png"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
JP = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
W, H = 1240, 1754

img = Image.new("RGB", (W, H), (255, 214, 230))
burst = Image.new("RGB", (W, H), (255, 205, 226))
bd = ImageDraw.Draw(burst)
cx, cy = W // 2, 820
for i in range(36):
    if i % 2 == 0:
        a0, a1 = math.radians(i * 10), math.radians(i * 10 + 5)
        bd.polygon([(cx, cy), (cx + 1500 * math.cos(a0), cy + 1500 * math.sin(a0)),
                    (cx + 1500 * math.cos(a1), cy + 1500 * math.sin(a1))], fill=(255, 226, 240))
img.paste(burst, (0, 0))
d = ImageDraw.Draw(img)

# --- figure with tablet: bottom-flush, tablet kept just inside right edge
fig = Image.open(FIG).convert("RGBA")
target_h = int(H * 0.845)
fig = fig.resize((int(fig.width * target_h / fig.height), target_h), Image.LANCZOS)
img.paste(fig, (W - fig.width - 6, H - target_h), fig)
d = ImageDraw.Draw(img)

F_MAST = ImageFont.truetype(BOLD, 138)
F_JPS = ImageFont.truetype(JP, 74)
F_JP_L = ImageFont.truetype(JP, 56)
F_JP_M = ImageFont.truetype(JP, 42)

def tc(cx_, y, s, font, fill, stroke=0, sf=(0, 0, 0)):
    bb = d.textbbox((0, 0), s, font=font, stroke_width=stroke)
    d.text((cx_ - (bb[2] - bb[0]) / 2, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=sf)

def tl(x, y, s, font, fill, stroke=0, sf=(255, 255, 255)):
    d.text((x, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=sf)

def tr(x_right, y, s, font, fill, stroke=0, sf=(255, 255, 255)):
    bb = d.textbbox((0, 0), s, font=font, stroke_width=stroke)
    d.text((x_right - (bb[2] - bb[0]), y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=sf)

tc(W // 2 + 70, 40, "DREAM GÏRL", F_MAST, (255, 255, 255), stroke=10, sf=(15, 15, 18))
tc(W // 2, 208, "ドリームガール", F_JPS, (230, 30, 90), stroke=3, sf=(255, 255, 255))
mark = Image.open(MARK).convert("RGBA").resize((168, 168), Image.LANCZOS)
img.paste(mark, (18, 30), mark)
d = ImageDraw.Draw(img)

INK = (15, 15, 18); PINK = (230, 30, 90); BLUE = (30, 90, 200)
left = [("タミー目撃?!", PINK), ("謎の少女が", INK), ("日記から", INK), ("飛び出した!!", PINK)]
y = 470
for s, c in left:
    tl(26, y, s, F_JP_L, c, stroke=2); y += 74
y += 30
for s, c in [("オジー", INK), ("3つの姿", PINK), ("ヴァンパイア", INK)]:
    tl(26, y, s, F_JP_M, c, stroke=2); y += 56
right = [("ケザダの", INK), ("守護者", BLUE), ("覚醒!!", BLUE)]
y = 470
for s, c in right:
    tr(W - 26, y, s, F_JP_L, c, stroke=2); y += 74

# --- collage stickers: her hair studies, cut clean from her sheet
def sticker(name, x, y, size, tilt):
    st = Image.open(f"/home/hatch/workspace/dream-girl/designs/sticker-hair-{name}.png").convert("RGBA")
    st = st.resize((size, size), Image.LANCZOS)
    if tilt:
        st = st.rotate(tilt, resample=Image.BICUBIC, expand=True)
    img.paste(st, (x, y), st)

sticker("blue", 44, 1052, 178, -6)
sticker("pink", 196, 1130, 152, 5)
sticker("red", 62, 1236, 138, 3)

# flip-phone sticker from her sheet, top-right over the burst
ph = Image.open("/home/hatch/workspace/dream-girl/designs/sticker-flipphone.png").convert("RGBA")
ph = ph.resize((152, int(ph.height * 152 / ph.width)), Image.LANCZOS).rotate(-6, resample=Image.BICUBIC, expand=True)
img.paste(ph, (1034, 244), ph)
d = ImageDraw.Draw(img)

# --- small diary deco: sparkles + hearts in the gaps
def spark(x, y, r, fill):
    d.polygon([(x, y - r), (x + r * 0.22, y - r * 0.22), (x + r, y), (x + r * 0.22, y + r * 0.22),
               (x, y + r), (x - r * 0.22, y + r * 0.22), (x - r, y), (x - r * 0.22, y - r * 0.22)], fill=fill)

def heart(x, y, s, fill):
    d.ellipse([x, y, x + s * 0.52, y + s * 0.52], fill=fill)
    d.ellipse([x + s * 0.48, y, x + s, y + s * 0.52], fill=fill)
    d.polygon([(x + s * 0.04, y + s * 0.38), (x + s * 0.96, y + s * 0.38), (x + s * 0.5, y + s)], fill=fill)

spark(430, 420, 26, (255, 255, 255)); spark(392, 470, 15, (230, 30, 90))
heart(452, 1052, 44, (230, 30, 90)); heart(415, 1115, 26, (255, 255, 255))
spark(352, 1330, 20, (255, 205, 0))

# --- starburst badge (owner: keep)
bcx, bcy, br = 185, 1520, 132
pts = []
for i in range(24):
    a = math.radians(i * 15)
    r = br if i % 2 == 0 else int(br * 0.78)
    pts.append((bcx + r * math.cos(a), bcy + r * math.sin(a)))
d.polygon(pts, fill=(255, 205, 0), outline=(15, 15, 18), width=5)
tc(bcx, bcy - 52, "EP. 1", ImageFont.truetype(BOLD, 50), (15, 15, 18))
tc(bcx, bcy + 4, "INSIDE!!", ImageFont.truetype(BOLD, 36), (200, 20, 60))

img.save(OUT)
print("cover v3 saved", OUT)
