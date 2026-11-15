#!/usr/bin/env python3
"""Rebuild cutout-tammy-v1.png (Tammy version 2 — Jay's pick, 2026-11-15).

Source: the ORIGINAL v1 sheet (designs/media-generation-tammy-character-sheet-v1-0-9796d5fe-fd63-475a-a883-edbd7f648793.webp,
1344x1792). v1 = black dress with the ornate WHITE FILIGREE pattern (Outfit A) — the
"top first one with the white design on the front" Jay named as version 2.

Method (proven rembg method):
  1. Panel-crop MAIN FULL BODY: (30,250,760,1400) -> 730x1150.
     - The tablet + her hand + stylus fit inside x=760 (tablet right edge ~x=680 panel).
     - Tall to y=1400: her right hand's fingertips end ~y=1400, just above the
       HAIR COLOR STUDIES header (~y=1405).
  2. rembg isnet-general-use, OMP_NUM_THREADS=1 (venv python).
     Measured on this panel: isnet opaque 47.9% / semi 3.7%; u2net 43.6% / 6.9% — isnet wins.
     isnet ALONE keeps the tablet whole (top edge, chibi, heart button, hand + stylus);
     no composite needed. u2net's bbox ends at x=696 (drops the tablet's right side).
  3. Ghost cleanups (measured from the actual sheet, dark-source rule — zero alpha where
     the SOURCE pixel is dark, R,G,B all < 120, so skin/dress figure pixels are untouched):
     a. Bottom band, panel rows 1125-1150: the "HAIR COLOR STUDIES" header text leaks
        into the alpha as a ghost (1,421 dark-source px with alpha>10). Zeroed.
     b. Left edge, panel x 0-8, y 600-1150: the sheet's panel border line (55 px).
  4. Trim to alpha bbox (alpha > 10): x 0-710, y 126-1150. Pad 20px top and right only;
     the figure touches the panel's left edge (hair) and bottom edge (thighs, mid-thigh
     cut by the sheet's own design — same as v4b/v6), so no pad there.
     Crop: (0,106,730,1150) -> 730x1044.
  5. Left-line cleanup on the FINAL file: the panel border line survives as a faint
     semi-transparent ghost at final x 0-8, y 494-1044. Zero alpha < 150 there only —
     opaque hair/hand pixels stay.
  6. Save as designs/cutout-tammy-v1.png (730x1044, opaque 52.7%, semi 3.9%).

Run with the mocap venv python from the designs/ dir:
  OMP_NUM_THREADS=1 ~/workspace/dream-girl-work-venv/bin/python designs/work/tammy-sheet-pick/rebuild_tammy_v1.py
Output must be byte-identical (SHA-256 22023726bbab2b769a463427555687b3cab99bc645f8fb37a15e8a98728b7402).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
from rembg import remove, new_session
from PIL import Image
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DESIGNS = os.path.dirname(os.path.dirname(HERE))

def main():
    sheet = Image.open(os.path.join(DESIGNS, "media-generation-tammy-character-sheet-v1-0-9796d5fe-fd63-475a-a883-edbd7f648793.webp"))
    panel = sheet.crop((30, 250, 760, 1400))
    out = remove(panel, session=new_session("isnet-general-use")).convert("RGBA")
    src = np.array(panel.convert("RGB")).astype(int)
    a = np.array(out)
    alpha = a[:, :, 3]
    dark = (src[:, :, 0] < 120) & (src[:, :, 1] < 120) & (src[:, :, 2] < 120)
    # 3a. bottom band header-text ghost
    band = np.zeros_like(alpha, dtype=bool)
    band[1125:1150, :] = dark[1125:1150, :]
    alpha[band] = 0
    # 3b. left edge panel-border line
    edge = np.zeros_like(alpha, dtype=bool)
    edge[600:1150, 0:8] = dark[600:1150, 0:8]
    alpha[edge] = 0
    a[:, :, 3] = alpha
    out = Image.fromarray(a)
    # 4. trim + pad
    ys, xs = np.where(alpha > 10)
    x0, x1, y0, y1 = int(xs.min()), int(xs.max()) + 1, int(ys.min()), int(ys.max()) + 1
    px0 = x0
    py0 = max(0, y0 - 20)
    px1 = min(out.width, x1 + 20)
    py1 = y1
    final = out.crop((px0, py0, px1, py1)).convert("RGBA")
    # 5. left-line cleanup on the final file (semi-transparent only)
    fa = np.array(final)
    falpha = fa[:, :, 3]
    region = np.zeros_like(falpha, dtype=bool)
    region[494:1044, 0:9] = True
    falpha[region & (falpha > 0) & (falpha < 150)] = 0
    fa[:, :, 3] = falpha
    Image.fromarray(fa).save(os.path.join(DESIGNS, "cutout-tammy-v1.png"))
    print("wrote designs/cutout-tammy-v1.png")

if __name__ == "__main__":
    main()
