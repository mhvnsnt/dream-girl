"""Rebuild Boochie cutout v2 from the character sheet (rembg isnet).

Reproduces designs/cutout-boochie-v2.png exactly (same crop, same model).
Run from the repo root with the rembg venv:
  ~/workspace/dream-girl-work-venv/bin/python designs/work/rembg-pilot/rebuild_boochie_v2.py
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
    "media-generation-boochie-character-sheet-v1-0-64d2a305-9985-4727-8fea-4cccb074c89e.webp",
)

im = Image.open(SRC).convert("RGBA")
panel = im.crop((30, 10, 680, 710))  # MAIN panel only, measured from the sheet
panel.save(os.path.join(WORK, "boochie-main-panel.png"))

# isnet wins for Boochie: jacket 99% opaque (u2net gave 28% — ghosty).
out = remove(panel, session=new_session("isnet-general-use"))
padded = Image.new("RGBA", (out.size[0] + 40, out.size[1] + 40), (0, 0, 0, 0))
padded.paste(out, (20, 20))
padded.save(os.path.join(ROOT, "designs", "cutout-boochie-v2.png"))
print("saved designs/cutout-boochie-v2.png", padded.size)
