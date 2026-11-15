"""Rebuild Montray cutout v2 from the character sheet (rembg isnet).

Reproduces designs/cutout-montray-v2.png exactly (same crop, same model,
same cleanup boxes). Run from the repo root with the rembg venv:
  ~/workspace/dream-girl-work-venv/bin/python designs/work/rembg-pilot/rebuild_montray_v2.py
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
    "media-generation-montray-character-sheet-v1-0-acb4ad4a-def5-42f1-a274-50e18bca7791.webp",
)

im = Image.open(SRC).convert("RGBA")
# TEACHER LOOK (standing, arms out) — not the skate action pose.
panel = im.crop((940, 20, 1860, 890))
panel.save(os.path.join(WORK, "montray-main-panel.png"))

# isnet wins for Montray: white jumpsuit stays solid (u2net gave 20% opaque).
out = np.array(remove(panel, session=new_session("isnet-general-use"))).astype(np.int16)
r, g, b, a = out[:, :, 0], out[:, :, 1], out[:, :, 2], out[:, :, 3]


def zero(x0, y0, x1, y1, keep_white=False):
    if keep_white:
        white = (r[y0:y1, x0:x1] > 195) & (g[y0:y1, x0:x1] > 195) & (b[y0:y1, x0:x1] > 195)
        a[y0:y1, x0:x1] = np.where(white, a[y0:y1, x0:x1], 0)
    else:
        a[y0:y1, x0:x1] = 0


# Head-study portrait overlaps the crop: clear it, keep the near-white
# jumpsuit leg sliver at x 590-620. Then the label, title ghost, bowl edge.
zero(590, 330, 920, 870, keep_white=True)
zero(770, 290, 920, 370)
zero(0, 0, 220, 120)
zero(0, 450, 30, 600)
zero(0, 700, 150, 870)
out[:, :, 3] = a
clean = Image.fromarray(out.astype("uint8"))

# Final pass on the padded file: the TEACHER LOOK label starts at x 760,
# not 770, and the bowl sliver starts above y 450 — widen those boxes.
padded = Image.new("RGBA", (clean.size[0] + 40, clean.size[1] + 40), (0, 0, 0, 0))
padded.paste(clean, (20, 20))
arr = np.array(padded).astype(np.int16)
r, g, b, a = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2], arr[:, :, 3]
for x0, y0, x1, y1 in [(750, 300, 860, 410), (0, 440, 45, 620), (700, 600, 900, 800)]:
    white = (r[y0:y1, x0:x1] > 195) & (g[y0:y1, x0:x1] > 195) & (b[y0:y1, x0:x1] > 195)
    a[y0:y1, x0:x1] = np.where(white, a[y0:y1, x0:x1], 0)
arr[:, :, 3] = a
Image.fromarray(arr.astype("uint8")).save(os.path.join(ROOT, "designs", "cutout-montray-v2.png"))
print("saved designs/cutout-montray-v2.png", padded.size)
