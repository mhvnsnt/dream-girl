"""Fix the PHYSIQUE word in the header of the two Sheet 2 bare-body sheets.

Jay's order (2026-11-15 ~19:20 EST): the two files have their bodies swapped vs
their labels. Do NOT regenerate. Just white out the wrong word in the header and
type the correct word, so the label in the image matches the body in the image.

- slimmer-v1.jpg shows the THICKER body -> header word SLIMMER -> THICKER
- thicker-v1.jpg shows the SLIMMER body -> header word THICKER -> SLIMMER

Method: measure the word's actual glyph bbox from the dark pixels in the header
strip, fill that box (plus a small margin) with the sheet's own pink (sampled from
the header area, with a whisper of noise so the fill matches the JPEG grain),
then draw the replacement word with the SAME font the sheet was built with
(DejaVu Sans Bold 44), centered on the old word's box, same cap top.

Outputs go to *-fixed.jpg temp files; the parent swaps filenames after viewing.
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SIZE = 44

def fix_header(path, old_word, new_word, out_path):
    img = Image.open(path).convert("RGB")
    w, h = img.size
    arr = np.asarray(img).astype(int)
    # Header strip: the big header line is drawn at y=30, font 44 -> glyphs ~y 35-75.
    strip = arr[15:95, :, :]
    # Dark pixels = black text (all channels low).
    dark = (strip[:, :, 0] < 90) & (strip[:, :, 1] < 90) & (strip[:, :, 2] < 90)
    # Background pink = median of the NON-dark pixels in the strip.
    non_dark = ~dark
    pink = np.median(strip[non_dark], axis=0).astype(int)
    print(f"{path}: sampled header pink = {tuple(pink)}")
    # The word's x-range comes from the FONT METRICS (same font/size/string the
    # sheet was built with — exact). The old word-grouping split letters apart
    # because inter-letter gaps in this bold face exceed 8 px.
    font = ImageFont.truetype(FONT, SIZE)
    prefix = "AKAFUYU \u2014 PINK/RED HAIR \u2014 PHYSIQUE: "
    x0 = 60 + font.getlength(prefix)
    x1 = x0 + font.getlength(old_word)
    # Glyph y-range: dark pixels inside the word's x-range (pad 3 px).
    xi0, xi1 = max(0, int(x0) - 3), min(w, int(x1) + 3)
    sub = dark[:, xi0:xi1]
    rows = np.where(sub.any(axis=1))[0]
    wy0, wy1 = rows.min() + 15, rows.max() + 15  # back to full-image coords
    print(f"{path}: old word '{old_word}' x {x0:.1f}-{x1:.1f} y {wy0}-{wy1}")
    # White out: fill the box expanded by 4 px with the sampled pink + tiny noise.
    rng = np.random.default_rng(7)
    pad = 4
    box = (max(0, int(x0) - pad), max(0, wy0 - pad), min(w, int(x1) + pad), min(h, wy1 + pad))
    fill = np.zeros((box[3] - box[1], box[2] - box[0], 3), dtype=int)
    fill[:, :, :] = pink
    noise = rng.integers(-2, 3, size=fill.shape)
    fill = np.clip(fill + noise, 0, 255).astype(np.uint8)
    img.paste(Image.fromarray(fill), (box[0], box[1]))
    # Draw the new word, centered on the old word's x-range, same cap top.
    d = ImageDraw.Draw(img)
    nb = font.getbbox(new_word)  # (left, top, right, bottom) relative to anchor
    new_glyph_w = nb[2] - nb[0]
    old_cx = (x0 + x1) / 2
    ax = old_cx - new_glyph_w / 2 - nb[0]
    ay = wy0 - nb[1]
    d.text((ax, ay), new_word, fill=(0, 0, 0), font=font)
    img.save(out_path, quality=95)
    print(f"{path}: wrote {out_path} — '{old_word}' -> '{new_word}'")

if __name__ == "__main__":
    base = "/home/hatch/workspace/dream-girl-fresh/designs"
    fix_header(f"{base}/media-generation-akafuyu-barebody-sheet-pinkhair-slimmer-v1.jpg",
               "SLIMMER", "THICKER",
               f"{base}/media-generation-akafuyu-barebody-sheet-pinkhair-slimmer-v1-fixed.jpg")
    fix_header(f"{base}/media-generation-akafuyu-barebody-sheet-pinkhair-thicker-v1.jpg",
               "THICKER", "SLIMMER",
               f"{base}/media-generation-akafuyu-barebody-sheet-pinkhair-thicker-v1-fixed.jpg")
