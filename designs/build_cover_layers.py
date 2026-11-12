#!/usr/bin/env python3
"""Dream Girl EP.1 cover — LAYERED build (owner order 2026-11-10 16:43 CT).
Same art as cover-layout-v3.png, but every element renders to its own
full-canvas layer so the project can be reopened and changed layer by
layer. Outputs:
  designs/cover-ep1-default.png   (flat composite = the EP.1 cover)
  designs/cover-ep1-default.ora   (OpenRaster layered project)
  designs/layers-ep1-cover/*.png  (the individual layers)"""
from PIL import Image, ImageDraw, ImageFont
import math, zipfile, os

D = "/home/hatch/workspace/dream-girl/designs"
FIG = f"{D}/tammy-figure-cutout-v2-tablet.png"
MARK = f"{D}/logo/mark-a-ring.png"
LAYERS_DIR = f"{D}/layers-ep1-cover"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
JP = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
W, H = 1240, 1754
os.makedirs(LAYERS_DIR, exist_ok=True)

def blank():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))

layers = []  # (name, image), bottom -> top

# 00 background: pink + sunburst
bg = Image.new("RGBA", (W, H), (255, 214, 230, 255))
bd = ImageDraw.Draw(bg)
cx, cy = W // 2, 820
for i in range(36):
    if i % 2 == 0:
        a0, a1 = math.radians(i * 10), math.radians(i * 10 + 5)
        bd.polygon([(cx, cy), (cx + 1500 * math.cos(a0), cy + 1500 * math.sin(a0)),
                    (cx + 1500 * math.cos(a1), cy + 1500 * math.sin(a1))], fill=(255, 226, 240, 255))
layers.append(("00-background", bg))

# 01 figure
lay = blank()
fig = Image.open(FIG).convert("RGBA")
target_h = int(H * 0.845)
fig = fig.resize((int(fig.width * target_h / fig.height), target_h), Image.LANCZOS)
lay.paste(fig, (W - fig.width - 6, H - target_h), fig)
layers.append(("01-figure-tammy", lay))

# 02-05 stickers + phone
def sticker_layer(name, fname, x, y, size, tilt):
    lay = blank()
    st = Image.open(f"{D}/{fname}").convert("RGBA").resize((size, size), Image.LANCZOS)
    if tilt:
        st = st.rotate(tilt, resample=Image.BICUBIC, expand=True)
    lay.paste(st, (x, y), st)
    layers.append((name, lay))

sticker_layer("02-sticker-hair-blue", "sticker-hair-blue.png", 44, 1052, 178, -6)
sticker_layer("03-sticker-hair-pink", "sticker-hair-pink.png", 196, 1130, 152, 5)
sticker_layer("04-sticker-hair-red", "sticker-hair-red.png", 62, 1236, 138, 3)
lay = blank()
ph = Image.open(f"{D}/sticker-flipphone.png").convert("RGBA")
ph = ph.resize((152, int(ph.height * 152 / ph.width)), Image.LANCZOS).rotate(-6, resample=Image.BICUBIC, expand=True)
lay.paste(ph, (1034, 244), ph)
layers.append(("05-sticker-flipphone", lay))

# 06 deco
lay = blank()
d = ImageDraw.Draw(lay)
def spark(x, y, r, fill):
    d.polygon([(x, y - r), (x + r * 0.22, y - r * 0.22), (x + r, y), (x + r * 0.22, y + r * 0.22),
               (x, y + r), (x - r * 0.22, y + r * 0.22), (x - r, y), (x - r * 0.22, y - r * 0.22)], fill=fill)
def heart(x, y, s, fill):
    d.ellipse([x, y, x + s * 0.52, y + s * 0.52], fill=fill)
    d.ellipse([x + s * 0.48, y, x + s, y + s * 0.52], fill=fill)
    d.polygon([(x + s * 0.04, y + s * 0.38), (x + s * 0.96, y + s * 0.38), (x + s * 0.5, y + s)], fill=fill)
spark(430, 420, 26, (255, 255, 255, 255)); spark(392, 470, 15, (230, 30, 90, 255))
heart(452, 1052, 44, (230, 30, 90, 255)); heart(415, 1115, 26, (255, 255, 255, 255))
spark(352, 1330, 20, (255, 205, 0, 255))
layers.append(("06-deco", lay))

INK = (15, 15, 18, 255); PINK = (230, 30, 90, 255); BLUE = (30, 90, 200, 255)
F_JP_L = ImageFont.truetype(JP, 56)
F_JP_M = ImageFont.truetype(JP, 42)

# 07 side text left
lay = blank(); d = ImageDraw.Draw(lay)
y = 470
for s, c in [("タミー目撃?!", PINK), ("謎の少女が", INK), ("日記から", INK), ("飛び出した!!", PINK)]:
    d.text((26, y), s, font=F_JP_L, fill=c, stroke_width=2, stroke_fill=(255, 255, 255, 255)); y += 74
y += 30
for s, c in [("オジー", INK), ("3つの姿", PINK), ("ヴァンパイア", INK)]:
    d.text((26, y), s, font=F_JP_M, fill=c, stroke_width=2, stroke_fill=(255, 255, 255, 255)); y += 56
layers.append(("07-side-text-left", lay))

# 08 side text right
lay = blank(); d = ImageDraw.Draw(lay)
y = 470
for s, c in [("ケザダの", INK), ("守護者", BLUE), ("覚醒!!", BLUE)]:
    bb = d.textbbox((0, 0), s, font=F_JP_L, stroke_width=2)
    d.text((W - 26 - (bb[2] - bb[0]), y), s, font=F_JP_L, fill=c, stroke_width=2, stroke_fill=(255, 255, 255, 255)); y += 74
layers.append(("08-side-text-right", lay))

# 09 masthead
lay = blank(); d = ImageDraw.Draw(lay)
F_MAST = ImageFont.truetype(BOLD, 138)
F_JPS = ImageFont.truetype(JP, 74)
def tc(dd, cx_, y, s, font, fill, stroke=0, sf=(0, 0, 0, 255)):
    bb = dd.textbbox((0, 0), s, font=font, stroke_width=stroke)
    dd.text((cx_ - (bb[2] - bb[0]) / 2, y), s, font=font, fill=fill, stroke_width=stroke, stroke_fill=sf)
tc(d, W // 2 + 70, 40, "DREAM GÏRL", F_MAST, (255, 255, 255, 255), stroke=10, sf=(15, 15, 18, 255))
tc(d, W // 2, 208, "ドリームガール", F_JPS, (230, 30, 90, 255), stroke=3, sf=(255, 255, 255, 255))
mark = Image.open(MARK).convert("RGBA").resize((168, 168), Image.LANCZOS)
lay.paste(mark, (18, 30), mark)
layers.append(("09-masthead", lay))

# 10 badge
lay = blank(); d = ImageDraw.Draw(lay)
bcx, bcy, br = 185, 1520, 132
pts = []
for i in range(24):
    a = math.radians(i * 15)
    r = br if i % 2 == 0 else int(br * 0.78)
    pts.append((bcx + r * math.cos(a), bcy + r * math.sin(a)))
d.polygon(pts, fill=(255, 205, 0, 255), outline=(15, 15, 18, 255), width=5)
tc(d, bcx, bcy - 52, "EP. 1", ImageFont.truetype(BOLD, 50), (15, 15, 18, 255))
tc(d, bcx, bcy + 4, "INSIDE!!", ImageFont.truetype(BOLD, 36), (200, 20, 60, 255))
layers.append(("10-badge-ep1", lay))

# save layers + composite
comp = Image.new("RGBA", (W, H), (0, 0, 0, 255))
for name, lay in layers:
    lay.save(f"{LAYERS_DIR}/{name}.png")
    comp.alpha_composite(lay)
comp.convert("RGB").save(f"{D}/cover-ep1-default.png")

# ORA project (layers top-first in stack.xml)
stack = ['<?xml version="1.0" encoding="UTF-8"?>', f'<image version="0.0.3" w="{W}" h="{H}">', ' <stack>']
for i, (name, _) in enumerate(reversed(layers)):
    stack.append(f'  <layer name="{name}" src="data/layer{i:02d}.png" x="0" y="0" opacity="1.0"/>')
stack += [' </stack>', '</image>']
thumb = comp.copy(); thumb.thumbnail((256, 256))
with zipfile.ZipFile(f"{D}/cover-ep1-default.ora", "w") as z:
    z.writestr(zipfile.ZipInfo("mimetype"), "image/openraster", compress_type=zipfile.ZIP_STORED)
    for i, (_, lay) in enumerate(reversed(layers)):
        import io
        buf = io.BytesIO(); lay.save(buf, "PNG")
        z.writestr(f"data/layer{i:02d}.png", buf.getvalue(), compress_type=zipfile.ZIP_DEFLATED)
    z.writestr("stack.xml", "\n".join(stack))
    buf = io.BytesIO(); thumb.save(buf, "PNG")
    z.writestr("Thumbnails/thumbnail.png", buf.getvalue())
print("layered EP.1 cover saved:", len(layers), "layers")
