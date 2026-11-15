#!/usr/bin/env python3
"""Rebuild cutout-tammy-v4b.png (Tammy version 1 — Jay's pick, 2026-11-15).

Source: the ORIGINAL v4b sheet (designs/media-generation-tammy-character-sheet-v4b-v2no-0-3c224361-48e0-4987-8d77-e84f66ea5a2d.webp,
1376x1824). v4b = v2 nose + v3 lips (BIBLE component lock). The tablet is cut from the
ORIGINAL sheet with its FULL top intact — the v6 cutout's clipped tablet top is the defect
this build fixes.

Method (proven rembg method):
  1. Panel-crop MAIN FULL BODY, WIDE + TALL: (40,280,820,1400) -> 780x1120.
     - Wide to x=820 because the tablet + her hand + stylus extend past the old
       v6 panel's right edge (x=700). The old narrow panel cut the tablet's right side off.
     - Tall to y=1400 because her right hand extends below the old panel bottom (y=1330);
       her fingertips end ~y=1400, just above the HAIR COLOR STUDIES header (~y=1405).
  2. rembg isnet-general-use, OMP_NUM_THREADS=1 (venv python).
     Measured on this panel: isnet opaque 46.3% / semi 4.5%; u2net 44.5% / 15.9% — isnet wins.
     isnet alone keeps the tablet whole (top edge, chibi, heart button, hand + stylus);
     no composite needed. The RARE GLIMPSE desk scene at the panel's top-right is dropped
     entirely by isnet — no ghost cleanup boxes needed.
  3. Trim to alpha bbox (alpha > 10): x 0-722, y 67-1120. Pad 20px on top and right only;
     the figure touches the panel's left edge (hair) and bottom edge (thighs, mid-thigh
     cut by the sheet's own design — same as the v6 cutout), so no pad there.
  4. Save as designs/cutout-tammy-v4b.png (742x1073, opaque 50.8%, semi 4.9%).

Run with the mocap venv python from the designs/ dir:
  OMP_NUM_THREADS=1 ~/workspace/dream-girl-work-venv/bin/python designs/work/tammy-sheet-pick/rebuild_tammy_v4b.py
Output must be byte-identical (SHA-256 25af9c8ef2074f7c... — full hash in TAMMY-V4B-NOTES.md).
"""
import os, sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
from rembg import remove, new_session
from PIL import Image
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DESIGNS = os.path.dirname(os.path.dirname(HERE))

def main():
    sheet = Image.open(os.path.join(DESIGNS, "media-generation-tammy-character-sheet-v4b-v2no-0-3c224361-48e0-4987-8d77-e84f66ea5a2d.webp"))
    panel = sheet.crop((40, 280, 820, 1400))
    out = remove(panel, session=new_session("isnet-general-use")).convert("RGBA")
    a = np.array(out)[:, :, 3]
    ys, xs = np.where(a > 10)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()) + 1, int(ys.min()), int(ys.max()) + 1
    px0 = x0  # touches left edge (hair) — no pad
    py0 = max(0, y0 - 20)
    px1 = min(out.width, x1 + 20)
    py1 = y1  # touches bottom edge (thighs) — no pad
    out.crop((px0, py0, px1, py1)).save(os.path.join(DESIGNS, "cutout-tammy-v4b.png"))
    print("wrote designs/cutout-tammy-v4b.png")

if __name__ == "__main__":
    main()
