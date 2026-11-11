"""Rebuild Terico cutout v2 from the character sheet (rembg, measured).

Reproduces designs/cutout-terico-v2.png exactly (same crop, same models,
same thresholds). Run from the repo root with the rembg venv:
  ~/workspace/dream-girl-work-venv/bin/python designs/work/rembg-pilot/rebuild_terico_v2.py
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
    "media-generation-terico-character-sheet-v2-0-c41a2df5-c6fe-4025-ba37-751292cf2976.webp",
)

im = Image.open(SRC).convert("RGBA")
panel = im.crop((10, 590, 520, 1845))  # MAIN panel only, measured from the sheet
panel.save(os.path.join(WORK, "terico-main-panel-v2.png"))

base = remove(panel, session=new_session("u2net"))
shoe = remove(panel, session=new_session("isnet-general-use"))

b = np.array(base).astype(np.float32)
s = np.array(shoe).astype(np.float32)
out = b.copy()
# Left shoe: u2net drops it (mean alpha 1.0); isnet keeps it.
x0, x1, y0, y1 = 110, 250, 880, 1100
take = (s[y0:y1, x0:x1, 3] > 120) & (b[y0:y1, x0:x1, 3] < 80)
out[y0:y1, x0:x1][take] = s[y0:y1, x0:x1][take]

alpha = out[:, :, 3]
ys, xs = np.where(alpha > 10)
box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
img = Image.fromarray(out.astype("uint8")).crop(box)
padded = Image.new("RGBA", (img.size[0] + 24, img.size[1] + 32), (0, 0, 0, 0))
padded.paste(img, (12, 20))
padded.save(os.path.join(ROOT, "designs", "cutout-terico-v2.png"))
print("saved designs/cutout-terico-v2.png", padded.size)
