#!/usr/bin/env python3
"""Dream Girl COVER LAYOUT SYSTEM v1 — old-school manga magazine anatomy
(Weekly Jump / Comic BomBom school): full-bleed art, masthead overlapping
the art, dense cover lines down both sides, starburst badge, volume/date/
price block, barcode box. ART IS A SLOT: swap ART_PATH when the real
conversions land and the whole cover re-renders around them."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import random

ART_PATH = "/home/hatch/workspace/dream-girl/designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp"
MARK_PATH = "/home/hatch/workspace/dream-girl/designs/logo/mark-a-ring.png"
OUT = "/home/hatch/workspace/dream-girl/designs/cover-layout-v1.png"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
JP = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"

W, H = 1240, 1754  # A-ratio manga cover
img = Image.new("RGB", (W, H), (255, 214, 230))
d = ImageDraw.Draw(img)

# --- background: pink sunburst (diary pink, manga energy)
cx, cy = W // 2, 760
burst = Image.new("RGB", (W, H), (255, 205, 226))
bd = ImageDraw.Draw(burst)
import math
for i in range(36):
    a0 = math.radians(i * 10)
    a1 = math.radians(i * 10 + 5)
    if i % 2 == 0:
        bd.polygon([(cx, cy), (cx + 1400 * math.cos(a0), cy + 1400 * math.sin(a0)),
                    (cx + 1400 * math.cos(a1), cy + 1400 * math.sin(a1))], fill=(255, 226, 240))
img = Image.alpha_composite(img.convert("RGBA"), burst.convert("RGBA")).convert("RGB")
d = ImageDraw.Draw(img)

# --- art slot: main figure crop from the sheet of record (STAND-IN)
art = Image.open(ART_PATH).convert("RGB")
aw, ah = art.size
crop = art.crop((0, 0, int(aw * 0.34), ah))          # main figure zone
crop = crop.resize((int(W * 0.62), int(H * 0.78)), Image.LANCZOS)
img.paste(crop, ((W - crop.width) // 2, 348))
d = ImageDraw.Draw(img)

def text_c(cx, y, s, font, fill, stroke=0, stroke_fill=(0, 0, 0)):
    bb = d.textbbox((0, 0), s, font=font, stroke_width=stroke)
    d.text((cx - (bb[2] - bb[0]) / 2, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)

def text_l(x, y, s, font, fill, stroke=0, stroke_fill=(0, 0, 0)):
    d.text((x, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)

F_TAG = ImageFont.truetype(BOLD, 33)
F_MAST = ImageFont.truetype(BOLD, 138)
F_JP = ImageFont.truetype(JP, 74)
F_CL = ImageFont.truetype(BOLD, 44)
F_CLS = ImageFont.truetype(BOLD, 34)
F_BOT = ImageFont.truetype(BOLD, 36)

# --- top tag strip
d.rectangle([0, 0, W, 64], fill=(15, 15, 18))
text_c(W // 2, 10, "WEEKLY DIARY COMIC • THE DIARY YOU WATCH • No.1", F_TAG, (255, 255, 255))

# --- masthead: THE LOGO over the art
text_c(W // 2 + 70, 92, "DREAM GÏRL", F_MAST, (255, 255, 255), stroke=10, stroke_fill=(15, 15, 18))
text_c(W // 2, 262, "ドリームガール", F_JP, (230, 30, 90), stroke=3, stroke_fill=(255, 255, 255))
mark = Image.open(MARK_PATH).convert("RGBA").resize((168, 168), Image.LANCZOS)
img.paste(mark, (18, 78), mark)
d = ImageDraw.Draw(img)

# --- cover lines, left stack
left = [("TAMMY", (230, 30, 90)), ("SIGHTING?!", (15, 15, 18)),
        ("THE MYSTERY GIRL", (15, 15, 18)), ("STEPS OUT OF", (15, 15, 18)), ("THE DIARY!!", (230, 30, 90))]
y = 560
for s, c in left:
    text_l(28, y, s, F_CL, c, stroke=2, stroke_fill=(255, 255, 255)); y += 52
y += 26
for s, c in [("DION:", (15, 15, 18)), ("3 FORMS", (230, 30, 90)), ("1 VAMPIRE", (15, 15, 18))]:
    text_l(28, y, s, F_CLS, c, stroke=2, stroke_fill=(255, 255, 255)); y += 44

# --- cover lines, right stack
right = [("QUEZADA'S", (15, 15, 18)), ("GUARDIANS", (30, 90, 200)), ("AWAKEN!!", (30, 90, 200))]
y = 560
for s, c in right:
    bb = d.textbbox((0, 0), s, font=F_CL, stroke_width=2)
    text_l(W - 28 - (bb[2] - bb[0]), y, s, F_CL, c, stroke=2, stroke_fill=(255, 255, 255)); y += 52
y += 26
for s, c in [("MONTRAY'S", (15, 15, 18)), ("SKATE LESSONS", (15, 15, 18)), ("OF DOOM", (230, 30, 90))]:
    bb = d.textbbox((0, 0), s, font=F_CLS, stroke_width=2)
    text_l(W - 28 - (bb[2] - bb[0]), y, s, F_CLS, c, stroke=2, stroke_fill=(255, 255, 255)); y += 44

# --- starburst badge
bcx, bcy, br = 1028, 1180, 142
pts = []
for i in range(24):
    a = math.radians(i * 15)
    r = br if i % 2 == 0 else int(br * 0.78)
    pts.append((bcx + r * math.cos(a), bcy + r * math.sin(a)))
d.polygon(pts, fill=(255, 205, 0), outline=(15, 15, 18), width=5)
text_c(bcx, bcy - 52, "EP. 1", ImageFont.truetype(BOLD, 52), (15, 15, 18))
text_c(bcx, bcy + 8, "INSIDE!!", ImageFont.truetype(BOLD, 38), (200, 20, 60))

# --- bottom band
d.rectangle([0, H - 170, W, H], fill=(15, 15, 18))
text_l(28, H - 148, "VOL. 1 — THE DIARY OPENS", F_BOT, (255, 255, 255))
text_l(28, H - 96, "BOOCHIE'S BIG SCHEME • JANAE ARRIVES EP. 5", F_CLS, (255, 180, 210))
# barcode box
bx, by, bw, bh = W - 240, H - 148, 210, 126
d.rectangle([bx, by, bx + bw, by + bh], fill=(255, 255, 255))
random.seed(11)
x = bx + 12
while x < bx + bw - 14:
    wbar = random.choice([2, 3, 5, 8])
    d.rectangle([x, by + 12, x + wbar, by + bh - 30], fill=(10, 10, 10))
    x += wbar + random.choice([2, 4, 6])
text_c(bx + bw // 2, by + bh - 26, "DG VOL.1", ImageFont.truetype(BOLD, 20), (10, 10, 10))

img.save(OUT)
print("cover saved", OUT)
