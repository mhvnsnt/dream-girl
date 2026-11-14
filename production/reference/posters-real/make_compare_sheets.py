#!/usr/bin/env python3
"""Comparison sheets: OUR V1 Pack One vs the REAL references, per show.

One sheet per show (17): top = the 4 real reference images (2x2), bottom =
3 V1 flat-procedural posters (rotating through Pack One). The point is the
side-by-side: what we made vs what really exists.
V2 AI pack sheets are NOT built here -- the V2 pack is still landing
(final own-eyes gate not done); they wait on the AI lane's gate.
"""
import glob, os
from PIL import Image, ImageDraw, ImageFont

WORK = os.path.expanduser("~/workspace/_poster-references-real-20261114")
V1DIR = os.path.expanduser("~/workspace/_room-detail-upgrade-20261114/work/posters")
SHOWS = [
    "dragon-ball-z", "naruto", "sailor-moon", "yu-yu-hakusho",
    "jojos-bizarre-adventure", "my-hero-academia", "junji-ito-uzumaki",
    "sanrio-hello-kitty", "tokyo-ghoul", "psycho-pass", "jujutsu-kaisen",
    "hunter-x-hunter", "fullmetal-alchemist", "black-clover", "bleach",
    "inuyasha", "attack-on-titan",
]

try:
    FONT_BIG = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 30)
    FONT_SM = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 20)
except Exception:
    FONT_BIG = ImageFont.load_default()
    FONT_SM = ImageFont.load_default()

def thumb(im, w):
    h = int(im.size[1] * w / im.size[0])
    return im.resize((w, h), Image.LANCZOS)

def banner(draw, y, text, w, color):
    draw.rectangle([0, y, w, y + 44], fill=color)
    draw.text((12, y + 8), text, fill="white", font=FONT_BIG)
    return y + 44

def build(show, idx):
    files = sorted(glob.glob(os.path.join(WORK, "references", show, "*")))
    assert len(files) == 4, (show, files)
    real = [thumb(Image.open(f).convert("RGB"), 480) for f in files]
    v1_names = [f"poster_u{(3*idx+i) % 36:02d}.png" for i in range(3)]
    ours = [thumb(Image.open(os.path.join(V1DIR, n)).convert("RGB"), 320) for n in v1_names]
    W = 960
    rh = max(real[0].size[1], real[1].size[1]) + max(real[2].size[1], real[3].size[1])
    oh = max(o.size[1] for o in ours)
    label_h = 26
    H = 44 + rh + 2 * label_h + 44 + oh + label_h + 20
    canvas = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(canvas)
    y = banner(d, 0, f"REAL — {show}  (published art)", W, (178, 34, 34))
    # real 2x2
    y0 = y
    for r in range(2):
        row = real[r*2:(r+1)*2]
        hh = max(t.size[1] for t in row)
        for c, t in enumerate(row):
            canvas.paste(t, (c * 480, y))
            d.text((c * 480 + 6, y + t.size[1] + 4),
                   os.path.basename(files[r*2+c]), fill="black", font=FONT_SM)
        y += hh + label_h
    y = banner(d, y, "OURS — V1 Pack One (flat procedural, PIL script)", W, (30, 90, 160))
    for c, t in enumerate(ours):
        canvas.paste(t, (c * 320, y))
        d.text((c * 320 + 6, y + t.size[1] + 4), v1_names[c], fill="black", font=FONT_SM)
    out = os.path.join(WORK, "sheets", f"compare-{show}.jpg")
    canvas.save(out, "JPEG", quality=88)
    print(out, canvas.size)
    return out

def main():
    os.makedirs(os.path.join(WORK, "sheets"), exist_ok=True)
    for i, s in enumerate(SHOWS):
        build(s, i)

if __name__ == "__main__":
    main()
