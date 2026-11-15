"""Rebuild Tammy cutout v2 from the v6 character sheet (rembg u2net + pink-rule tablet).

Both models drop the tablet's white screen, so the tablet is recovered
from source pixels by the pink-sheet color rule (Janae precedent) inside
the tablet's own measured box — the caption starts below it and is never
touched.

Reproduces designs/cutout-tammy-v2.png exactly. Run from the repo root
with the rembg venv:
  ~/workspace/dream-girl-work-venv/bin/python designs/work/rembg-pilot/rebuild_tammy_v2.py
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
from rembg import remove, new_session  # noqa: E402
from PIL import Image  # noqa: E402
import numpy as np  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "designs", "work", "rembg-pilot")
SRC = os.path.join(
    ROOT,
    "designs",
    "media-generation-tammy-character-sheet-v6-0-413c35d0-f724-48cf-837e-47cffd0f111e.webp",
)

im = Image.open(SRC).convert("RGBA")
panel = im.crop((40, 280, 700, 1330))  # panel 1 MAIN FULL BODY, v6 sheet
panel.save(os.path.join(WORK, "tammy-main-panel.png"))

base = np.array(remove(panel, session=new_session("u2net"))).astype(np.int16)
src = np.array(panel).astype(np.int16)
out = base.copy()

# Tablet box (430,560,660,745): bottom edge maxes y~740, caption starts y~785.
x0, x1, y0, y1 = 430, 660, 560, 745
r, g, b = src[y0:y1, x0:x1, 0], src[y0:y1, x0:x1, 1], src[y0:y1, x0:x1, 2]
pink = (r > 200) & (g > 140) & (g < 235) & (b > 170)
pink[685 - y0:705 - y0, 520 - x0:545 - x0] = False  # heart button is pink, keep it
region = out[y0:y1, x0:x1]
region[:, :, 0:3] = src[y0:y1, x0:x1, 0:3]
region[:, :, 3] = np.where(pink, 0, 255)
out[y0:y1, x0:x1] = region
out[780:1050, 500:660, 3] = 0  # caption ghost zone below the tablet

img = Image.fromarray(out.astype("uint8"))
padded = Image.new("RGBA", (img.size[0] + 40, img.size[1] + 40), (0, 0, 0, 0))
padded.paste(img, (20, 20))
padded.save(os.path.join(ROOT, "designs", "cutout-tammy-v2.png"))
print("saved designs/cutout-tammy-v2.png", padded.size)
