"""Rebuild Janae cutout v2 from the character sheet (rembg u2net).

Reproduces designs/cutout-janae-v2.png exactly (same crop, same model,
same hole-fix boxes). Run from the repo root with the rembg venv:
  ~/workspace/dream-girl-work-venv/bin/python designs/work/rembg-pilot/rebuild_janae_v2.py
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
    "media-generation-janae-character-sheet-v2-0-799c1a7a-4334-453e-8a7f-dd8369d6e771.webp",
)

im = Image.open(SRC).convert("RGBA")
panel = im.crop((70, 160, 630, 770))  # MAIN LOOK FULLBODY, measured from the sheet
panel.save(os.path.join(WORK, "janae-main-panel.png"))

out = remove(panel, session=new_session("u2net"))
a = out.getchannel("A")
box = a.getbbox()
trim = out.crop((0, box[1], out.size[0], box[3]))
padded = Image.new("RGBA", (trim.size[0] + 40, trim.size[1] + 40), (0, 0, 0, 0))
padded.paste(trim, (20, 20))

# Hole fix: u2net filled two enclosed arm/body gaps with opaque pink
# sheet pixels; clear them by color rule inside the two gap boxes.
arr = np.array(padded).astype(np.int16)
r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
for x0, y0, x1, y1 in [(15, 540, 80, 620), (550, 360, 585, 470)]:
    pink = (r[y0:y1, x0:x1] > 200) & (g[y0:y1, x0:x1] > 140) & (g[y0:y1, x0:x1] < 235) & (b[y0:y1, x0:x1] > 170)
    arr[y0:y1, x0:x1, 3] = np.where(pink, 0, arr[y0:y1, x0:x1, 3])

Image.fromarray(arr.astype("uint8")).save(os.path.join(ROOT, "designs", "cutout-janae-v2.png"))
print("saved designs/cutout-janae-v2.png", padded.size)
