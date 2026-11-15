"""Rebuild Ozzie cutout v2 from the Dion character sheet (rembg u2net).

Ozzie = Dion Blackhart, Form 1 BASE bust. The old full-body cutout's
source (dion-body.webp) no longer exists, so v2 is the BASE bust from
the locked sheet — waist-up, same look, no legs to recover.

Reproduces designs/cutout-ozzie-v2.png exactly. Run from the repo root
with the rembg venv:
  ~/workspace/dream-girl-work-venv/bin/python designs/work/rembg-pilot/rebuild_ozzie_v2.py
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
from rembg import remove, new_session  # noqa: E402
from PIL import Image  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
WORK = os.path.join(ROOT, "designs", "work", "rembg-pilot")
SRC = os.path.join(
    ROOT,
    "designs",
    "media-generation-dion-character-sheet-v1-0-17e65836-d4e4-4041-ba7e-057d708143c1.webp",
)

im = Image.open(SRC).convert("RGBA")
panel = im.crop((50, 220, 710, 790))  # Form 1 BASE bust
panel.save(os.path.join(WORK, "ozzie-main-panel.png"))

out = remove(panel, session=new_session("u2net"))  # u2net wins: 49.0% opaque, 2.75% semi
padded = Image.new("RGBA", (out.size[0] + 40, out.size[1] + 40), (0, 0, 0, 0))
padded.paste(out, (20, 20))
padded.save(os.path.join(ROOT, "designs", "cutout-ozzie-v2.png"))
print("saved designs/cutout-ozzie-v2.png", padded.size)
