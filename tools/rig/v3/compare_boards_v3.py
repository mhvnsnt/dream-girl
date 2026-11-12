#!/usr/bin/env python3
"""v3 comparison boards (PIL; renders come from tools/rig/v2/preview.py via tools/rig/v3/make_v3_compares.sh).
  compare_hair_v1_v3.jpg      : v1 hair (owner: "shaped better") vs v3 at the same 4 angles, rest pose
  compare_face_V4_v2_v3.jpg   : V4 sheet face | real-photo likeness ref | v2 face | v3 face front | v3 face 3/4
"""
import os
import sys

from PIL import Image, ImageDraw

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
R, OUT = sys.argv[1], sys.argv[2]


def lab(im, text):
    d = ImageDraw.Draw(im)
    d.rectangle([0, 0, im.width, 26], fill=(255, 255, 255))
    d.text((8, 7), text, fill=(30, 20, 30))
    return im


T = 360
views = [("h0", "front"), ("h35", "3/4"), ("h90", "side (her left)"), ("b180", "back")]
S = Image.new("RGB", (T * 4, T * 2), (255, 255, 255))
for r, ver in enumerate(("v1", "v3")):
    for c, (v, nm) in enumerate(views):
        im = Image.open(os.path.join(R, "%s_%s.png" % (ver, v))).convert("RGB").resize((T, T), Image.LANCZOS)
        S.paste(lab(im, "%s %s%s" % (ver.upper(), nm, "  (owner: shaped better)" if ver == "v1" and c == 0 else "")), (c * T, r * T))
S.save(os.path.join(OUT, "compare_hair_v1_v3.jpg"), quality=88)

v4 = Image.open(os.path.join(REPO, "designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp")).convert("RGB")
w, h = v4.size
x0, y0 = int(w * 0.08), int(h * 0.20)
v4c = v4.crop((x0 + 100, y0 + 40, x0 + 340, y0 + 330))
ph = Image.open(os.path.join(REPO, "cast-refs/tammy-fudo-black-closeup-2024.png")).convert("RGB")
pw, phh = ph.size
ph = ph.crop((0, int(phh * 0.30), pw, int(phh * 0.80))).rotate(-62, expand=True, fillcolor=(255, 255, 255))
cells = [(v4c, "V4 SHEET OF RECORD (face)"), (ph, "REAL LIKENESS REF (black-closeup-2024)"),
         (Image.open(os.path.join(R, "v2_f0.png")).convert("RGB"), "v2 face (owner: jagged)"),
         (Image.open(os.path.join(R, "v3_f0.png")).convert("RGB"), "v3 face front"),
         (Image.open(os.path.join(R, "v3_f35.png")).convert("RGB"), "v3 face 3/4")]
T2 = 380
B = Image.new("RGB", (T2 * len(cells), T2), (255, 255, 255))
for i, (im, t) in enumerate(cells):
    im = im.copy()
    im.thumbnail((T2, T2 - 26), Image.LANCZOS)
    c = Image.new("RGB", (T2, T2), (255, 255, 255))
    c.paste(im, ((T2 - im.width) // 2, 26 + (T2 - 26 - im.height) // 2))
    B.paste(lab(c, t), (i * T2, 0))
B.save(os.path.join(OUT, "compare_face_V4_v2_v3.jpg"), quality=90)
print("boards ->", OUT)
