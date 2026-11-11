#!/usr/bin/env python3
"""Assemble Tammy base-body sheet v1 from owner-provided panels (no new generation).
Sources (all owner-provided, already on dream-girl main):
- wardrobe2: Panel 03 deconstructed body + Panel 01 bare-ear heads
- rig kit: cobalt blue hair layers
- outfit2 settei: turnaround = proportions of record (clothed reference)
"""
from PIL import Image, ImageDraw, ImageFont
import os

ROOT = os.path.expanduser('~/workspace/dream-girl/designs')
W2 = Image.open(f'{ROOT}/tammy-wardrobe2-platinum-pinkbikini-OWNER-20261111.jpg').convert('RGB')
KIT = Image.open(f'{ROOT}/tammy-rigkit-baseheads-hair-OWNER-20261111.jpg').convert('RGB')
SETTEI = Image.open(f'{ROOT}/tammy-outfit2-turnaround-settei-OWNER-20261111.jpg').convert('RGB')

W, H = 2048, 1143
bg = W2.getpixel((10, 10))
canvas = Image.new('RGB', (W, H), bg)
d = ImageDraw.Draw(canvas)

FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
f_title = ImageFont.truetype(FB, 40)
f_sub = ImageFont.truetype(FR, 22)
f_lab = ImageFont.truetype(FB, 26)

INK = (30, 25, 28)

def paste_fit(img, box):
    x0, y0, x1, y1 = box
    bw, bh = x1 - x0, y1 - y0
    s = min(bw / img.width, bh / img.height)
    nw, nh = int(img.width * s), int(img.height * s)
    r = img.resize((nw, nh), Image.LANCZOS)
    canvas.paste(r, (x0 + (bw - nw) // 2, y0 + (bh - nh) // 2))

def panel(box, label):
    x0, y0, x1, y1 = box
    # dashed border
    dash, gap = 14, 9
    for x in range(x0, x1, dash + gap):
        d.line([(x, y0), (min(x + dash, x1), y0)], fill=INK, width=2)
        d.line([(x, y1), (min(x + dash, x1), y1)], fill=INK, width=2)
    for y in range(y0, y1, dash + gap):
        d.line([(x0, y), (x0, min(y + dash, y1))], fill=INK, width=2)
        d.line([(x1, y), (x1, min(y + dash, y1))], fill=INK, width=2)
    d.text((x0 + 14, y0 + 10), label, font=f_lab, fill=INK)
    return (x0 + 10, y0 + 52, x1 - 10, y1 - 10)

# Title
d.text((28, 16), 'CHARACTER DESIGN SHEET - BASE BODY / Unclothed Construction Base', font=f_title, fill=INK)
d.line([(28, 74), (W - 28, 74)], fill=INK, width=3)
d.text((28, 82), 'v1 assembled from owner-provided production panels - full bare turnaround pending a working generation route (see BASEBODY-CHECKPOINT.md)', font=f_sub, fill=INK)

# Panel A: deconstructed body (wardrobe2 panel 03, body region only)
body = W2.crop((1330, 750, 1610, 1112))
inner = panel((28, 128, 1014, 726), 'BASE BODY - DECONSTRUCTED RIG PIECES')
paste_fit(body, inner)

# Panel B: settei turnaround (proportions of record)
turn = SETTEI.crop((80, 95, 2010, 730))
inner = panel((1034, 128, 2020, 726), 'TURNAROUND - PROPORTIONS OF RECORD (Outfit 2 settei)')
paste_fit(turn, inner)

# Panel C: bare-ear heads (wardrobe2 panel 01)
heads = W2.crop((25, 765, 655, 1115))
inner = panel((28, 746, 1014, 1128), '01 HEAD, FACE & BARE EARS')
paste_fit(heads, inner)

# Panel D: cobalt hair layers (rig kit, below its header/tag line)
hair = KIT.crop((45, 664, 740, 1100))
inner = panel((1034, 746, 2020, 1128), '02 MODULAR COBALT BLUE HAIR LAYERS')
paste_fit(hair, inner)

out = f'{ROOT}/tammy-basebody-sheet-v1.jpg'
canvas.save(out, quality=92)
print(out, os.path.getsize(out))
