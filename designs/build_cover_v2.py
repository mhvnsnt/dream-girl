#!/usr/bin/env python3
"""Dream Girl COVER v2 — owner's corrected spec (2026-11-10 11:54-11:58 CT):
NO black strips top/bottom, NO barcode band (those are saved for a literal
manga cover ask only, layout v1). Masthead + Japanese subtitle KEPT.
EP.1 starburst badge KEPT. Side text in JAPANESE. Figure is a CLEAN
EXTRACTION (tammy-figure-cutout-v1.png) — never a rectangle crop of a sheet."""
from PIL import Image, ImageDraw, ImageFont
import math

FIG = "/home/hatch/workspace/dream-girl/designs/tammy-figure-cutout-v1.png"
MARK = "/home/hatch/workspace/dream-girl/designs/logo/mark-a-ring.png"
OUT = "/home/hatch/workspace/dream-girl/designs/cover-layout-v2.png"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
JP = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

W, H = 1240, 1754
img = Image.new("RGB", (W, H), (255, 214, 230))
# pink sunburst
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

# --- figure: clean cutout, big, right of center
fig = Image.open(FIG).convert("RGBA")
target_h = int(H * 0.80)
fig = fig.resize((int(fig.width * target_h / fig.height), target_h), Image.LANCZOS)
img.paste(fig, (W - fig.width - 40, H - target_h - 10), fig)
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

# --- masthead + subtitle (owner: keep)
tc(W // 2 + 70, 40, "DREAM GÏRL", F_MAST, (255, 255, 255), stroke=10, sf=(15, 15, 18))
tc(W // 2, 208, "ドリームガール", F_JPS, (230, 30, 90), stroke=3, sf=(255, 255, 255))
mark = Image.open(MARK).convert("RGBA").resize((168, 168), Image.LANCZOS)
img.paste(mark, (18, 30), mark)
d = ImageDraw.Draw(img)

# --- side text: JAPANESE (owner: side words in Japanese, not English)
INK = (15, 15, 18); PINK = (230, 30, 90); BLUE = (30, 90, 200)
left = [("タミー目撃?!", PINK), ("謎の少女が", INK), ("日記から", INK), ("飛び出した!!", PINK)]
y = 470
for s, c in left:
    tl(26, y, s, F_JP_L, c, stroke=2); y += 74
y += 30
for s, c in [("ディオン", INK), ("3つの姿", PINK), ("ヴァンパイア", INK)]:
    tl(26, y, s, F_JP_M, c, stroke=2); y += 56

right = [("ケザダの", INK), ("守護者", BLUE), ("覚醒!!", BLUE)]
y = 470
for s, c in right:
    tr(W - 26, y, s, F_JP_L, c, stroke=2); y += 74
y += 30
for s, c in [("モントレーの", INK), ("スケート教室", INK), ("破滅編", PINK)]:
    tr(W - 26, y, s, F_JP_M, c, stroke=2); y += 56

# --- starburst badge (owner: keep)
bcx, bcy, br = 180, 1330, 140
pts = []
for i in range(24):
    a = math.radians(i * 15)
    r = br if i % 2 == 0 else int(br * 0.78)
    pts.append((bcx + r * math.cos(a), bcy + r * math.sin(a)))
d.polygon(pts, fill=(255, 205, 0), outline=(15, 15, 18), width=5)
tc(bcx, bcy - 54, "EP. 1", ImageFont.truetype(BOLD, 52), (15, 15, 18))
tc(bcx, bcy + 6, "INSIDE!!", ImageFont.truetype(BOLD, 38), (200, 20, 60))

img.save(OUT)
print("cover v2 saved", OUT)
