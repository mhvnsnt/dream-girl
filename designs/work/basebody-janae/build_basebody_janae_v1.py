#!/usr/bin/env python3
"""Assemble Janae base-body sheet v1 from LOCKED production panels (no new generation).
Route 1 generation was REFUSED (integrity_check_failed) and the runtime bar forbids
routing around it this run — same precedent as the Tammy base-body lane.
Sources (all already in the repo):
- locked body + outfit sheet (owner lock 2026-11-10): front/side full figures +
  back figure (drawn head-to-hips on the sheet itself) = proportions of record
- generated-art/janae-aw0qP-v6-softjaw.webp: APPROVED face of record
- work/janae-face-ref.webp: locked face close-up sheet (front/3/4/side studies)
The bare turnaround slot is labeled PENDING on the sheet itself. Gaps are written,
never hidden.
"""
from PIL import Image, ImageDraw, ImageFont
import os

ROOT = os.path.expanduser('~/workspace/dream-girl/designs')
WK = f'{ROOT}/work/basebody-janae'
SHEET = Image.open(f'{ROOT}/media-generation-janae-body-outfit-sheet-v1-0-200082e7-6068-4da9-9e42-1f848b1ede73.webp').convert('RGB')
FACE6 = Image.open(f'{ROOT}/generated-art/janae-aw0qP-v6-softjaw.webp').convert('RGB')
FACEREF = Image.open(f'{ROOT}/work/janae-face-ref.webp').convert('RGB')

BG = (253, 204, 207)
INK = (30, 25, 28)
W, H = 2048, 1500
canvas = Image.new('RGB', (W, H), BG)
d = ImageDraw.Draw(canvas)

FB = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FR = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
f_title = ImageFont.truetype(FB, 38)
f_sub = ImageFont.truetype(FR, 22)
f_lab = ImageFont.truetype(FB, 26)
f_cap = ImageFont.truetype(FR, 20)
f_txt = ImageFont.truetype(FR, 22)

def panel(box, label):
    x0, y0, x1, y1 = box
    dash, gap = 14, 9
    for x in range(x0, x1, dash + gap):
        d.line([(x, y0), (min(x + dash, x1), y0)], fill=INK, width=2)
        d.line([(x, y1), (min(x + dash, x1), y1)], fill=INK, width=2)
    for y in range(y0, y1, dash + gap):
        d.line([(x0, y), (x0, min(y + dash, y1))], fill=INK, width=2)
        d.line([(x1, y), (x1, min(y + dash, y1))], fill=INK, width=2)
    d.text((x0 + 14, y0 + 10), label, font=f_lab, fill=INK)
    return (x0 + 10, y0 + 52, x1 - 10, y1 - 10)

def paste_h(img, cx, y, h):
    s = h / img.height
    r = img.resize((int(img.width * s), h), Image.LANCZOS)
    canvas.paste(r, (cx - r.width // 2, y))
    return r.width

# ---- source crops (measured + eye-checked) ----
front = SHEET.crop((134, 160, 566, 928)).copy()
df = ImageDraw.Draw(front)
df.rectangle([0, 0, 125, 112], fill=BG)     # 'FRONT VIEW' label corner
df.rectangle([352, 0, 432, 22], fill=BG)    # banner sliver
df.rectangle([285, 0, 370, 16], fill=BG)    # banner tip
back = SHEET.crop((720, 186, 1258, 830)).copy()    # head-to-hips, exactly as drawn
db = ImageDraw.Draw(back)
db.rectangle([345, 2, 538, 106], fill=BG)   # the sheet's own BACK VIEW label box
side = SHEET.crop((1402, 173, 1661, 928))
hair = SHEET.crop((874, 192, 1104, 700)).copy()
dh = ImageDraw.Draw(hair)
dh.rectangle([198, 0, 230, 105], fill=BG)   # label corner + its bottom edge
face6 = FACE6.crop((179, 192, 1126, 1267))
band = FACEREF.crop((60, 195, 1860, 815))

# ---- title ----
title = 'CHARACTER DESIGN SHEET - BASE BODY / Unclothed Construction Base - JANAE'
d.text((28, 16), title, font=f_title, fill=INK)
d.line([(28, 74), (W - 28, 74)], fill=INK, width=3)
d.text((28, 82), 'v1 assembled from locked production panels - full bare turnaround pending a working generation route (see BASEBODY-JANAE-CHECKPOINT.md)', font=f_sub, fill=INK)

# ---- Panel A: turnaround ----
inner = panel((28, 128, 1330, 872), 'TURNAROUND - PROPORTIONS OF RECORD (locked body + outfit sheet)')
ix0, iy0, ix1, iy1 = inner
fig_h = 600
total_w = int(432 * fig_h / 768) + int(538 * fig_h / 644) + int(259 * fig_h / 755)
startx = ix0 + (ix1 - ix0 - total_w) // 2 - 30
cx = startx + int(432 * fig_h / 768) // 2
paste_h(front, cx, iy0, fig_h); d.text((cx - 30, iy0 + fig_h + 8), 'FRONT', font=f_cap, fill=INK)
cx += int(432 * fig_h / 768) // 2 + 40 + int(538 * fig_h / 644) // 2
paste_h(back, cx, iy0, fig_h); d.text((cx - 26, iy0 + fig_h + 8), 'BACK*', font=f_cap, fill=INK)
cx += int(538 * fig_h / 644) // 2 + 40 + int(259 * fig_h / 755) // 2
paste_h(side, cx, iy0, fig_h); d.text((cx - 24, iy0 + fig_h + 8), 'SIDE', font=f_cap, fill=INK)
d.text((ix0 + 6, iy1 - 26), '* the locked sheet draws her back view head-to-hips only - that is all that exists of it.', font=f_cap, fill=INK)

# ---- Panel B: face plates ----
inner = panel((1350, 128, 2020, 872), 'FACE PLATES - APPROVED FACE OF RECORD')
ix0, iy0, ix1, iy1 = inner
cx = (ix0 + ix1) // 2
def centered(text, y, font=f_cap):
    tw = d.textlength(text, font=font)
    d.text((cx - tw / 2, y), text, font=font, fill=INK)
w6 = paste_h(face6, cx, iy0, 415)
centered('APPROVED FACE OF RECORD - aw0qP v6', iy0 + 421)
band_r = band.resize((600, int(620 * 600 / 1800)), Image.LANCZOS)
canvas.paste(band_r, (cx - 300, iy0 + 452))
centered('LOCKED FACE CLOSE-UP SHEET STUDIES', iy0 + 452 + band_r.height + 5)

# ---- Panel C: hair ----
inner = panel((28, 892, 760, 1472), 'HAIR OF RECORD - LONG STRAIGHT BLACK')
ix0, iy0, ix1, iy1 = inner
paste_h(hair, (ix0 + ix1) // 2, iy0, 440)
f_cap2 = ImageFont.truetype(FR, 18)
d.text((ix0 + 26, iy0 + 452), 'Back drape from the locked sheet; past the chest, her default.', font=f_cap2, fill=INK)
d.text((ix0 + 26, iy0 + 478), 'Separated layers pending the bare-turnaround generation.', font=f_cap2, fill=INK)

# ---- Panel D: spec + status ----
inner = panel((780, 892, 2020, 1472), 'BASE-BODY SPEC - FROM HER REAL PHOTOS (owner study)')
ix0, iy0, ix1, iy1 = inner
lines = [
    ('BODY - never drift:', True),
    (' - very large bust', False),
    (' - FULL SOFT midsection - thick waist, NEVER cinched', False),
    (' - very wide hips, very thick soft thighs', False),
    (' - FULL thick upper arms', False),
    (' - tattoo sleeve on ONE arm - include it, it is hers', False),
    (' - VERY long stiletto nails (Big Fat Nailz) - her signature', False),
    (' - deep warm brown skin - NEVER lightened', False),
    (' - hoop earrings + nose piercings are hers - they stay', False),
    (' - hair: long straight black, past chest (default)', False),
    ('', False),
    ('STATUS:', True),
    (' - BARE TURNAROUND: PENDING - generation refused this run;', False),
    ('   the anatomically complete base (Anatomy Standard,', False),
    ('   owner 2026-11-11) remains owed. See checkpoint file.', False),
]
y = iy0 + 4
for text, bold in lines:
    d.text((ix0 + 8, y), text, font=f_lab if bold else f_txt, fill=INK)
    y += 33 if bold else 31

out = f'{ROOT}/janae-basebody-sheet-v1.jpg'
canvas.save(out, quality=92)
print(out, os.path.getsize(out))
