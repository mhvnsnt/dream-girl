"""Rebuild Quezada cutout v2 from the character sheet (rembg u2net + isnet hand).

Reproduces designs/cutout-quezada-v2.png exactly (same crop, same models,
same boxes). Run from the repo root with the rembg venv:
  ~/workspace/dream-girl-work-venv/bin/python designs/work/rembg-pilot/rebuild_quezada_v2.py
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
    "media-generation-quezada-character-sheet-v1-0-2cb9ada8-eafd-4ffe-928b-39df2d2a9249.webp",
)

im = Image.open(SRC).convert("RGBA")
panel = im.crop((440, 10, 970, 1270))  # center figure, hand included (x0=480 cut it)
panel.save(os.path.join(WORK, "quezada-main-panel.png"))

base = np.array(remove(panel, session=new_session("u2net"))).astype(np.float32)
hand = np.array(remove(panel, session=new_session("isnet-general-use"))).astype(np.float32)
out = base.copy()
# Raised hand: u2net drops it (mean alpha 42); isnet keeps it (mean alpha 130).
x0, x1, y0, y1 = 0, 130, 0, 320
take = (hand[y0:y1, x0:x1, 3] > 120) & (base[y0:y1, x0:x1, 3] < 80)
out[y0:y1, x0:x1][take] = hand[y0:y1, x0:x1][take]

# Spectral-guardian flame wisps at the edges, cleared by color rule only.
r, g, b = out[:, :, 0], out[:, :, 1], out[:, :, 2]
x0, y0, x1, y1 = 0, 400, 45, 1150
blue = (b[y0:y1, x0:x1].astype(int) - r[y0:y1, x0:x1].astype(int)) > 25
out[y0:y1, x0:x1, 3] = np.where(blue, 0, out[y0:y1, x0:x1, 3])
for y0, y1 in [(150, 600), (720, 1150)]:
    x0, x1 = 420, 530
    red = (r[y0:y1, x0:x1].astype(int) - b[y0:y1, x0:x1].astype(int)) > 30
    out[y0:y1, x0:x1, 3] = np.where(red, 0, out[y0:y1, x0:x1, 3])
out[10:90, 430:530, 3] = 0  # DREAM GIRL title fragment

img = Image.fromarray(out.astype("uint8"))
padded = Image.new("RGBA", (img.size[0] + 40, img.size[1] + 40), (0, 0, 0, 0))
padded.paste(img, (20, 20))
padded.save(os.path.join(ROOT, "designs", "cutout-quezada-v2.png"))
print("saved designs/cutout-quezada-v2.png", padded.size)
