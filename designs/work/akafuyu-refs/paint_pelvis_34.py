#!/usr/bin/env python3
"""Strengthen the drawn vulva line in the Sheet-2 TEAL 3-4 source.

Why: round 10/11 (d0.30 from s2-3-4-teal-src.png) held the 3-4 angle
but covered the pelvis with an invented white bow (r10) / washed it out
(r11). The vulva IS drawn in the source — a continuous dark-red line
from (152,484) to (137,527), ~6-9 px wide — but it is thin, so the
stage-2 fills the ambiguity with a covering. This script STRENGTHENS
only that existing line (widens it to ~12 px, uniform dark-rose sampled
from the line itself). It invents NOTHING: only pixels within 3 px of
the measured line are touched, and only where they are pale skin.
The hip crease (already strong black) is left alone. The white
butt-lighting spots are not in this view; nothing else changes.

Writes:
  barebody-teal/s2/s2-3-4-teal-src-pelvis.png  (strengthened source)
  barebody-teal/s2/s2-3-4-pelvis-check.png     (original | repainted | diff)
"""
import numpy as np
from PIL import Image

SRC = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-teal/s2/s2-3-4-teal-src.png"
OUT = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-teal/s2/s2-3-4-teal-src-pelvis.png"
CHK = "/home/hatch/workspace/dream-girl-fresh/designs/work/akafuyu-refs/barebody-teal/s2/s2-3-4-pelvis-check.png"

# Measured vulva line: dark-red (R<200, R-G>40, R-B>40) in y 484-527.
# It runs from (152,484) down-left to (137,527). Parametrize by y.
LINE_TOP = (152, 484)   # (x, y)
LINE_BOT = (137, 527)
# Dark-rose sampled from the line itself (median of its pixels).
ROSE = np.array([150, 40, 70], dtype=np.int16)


def line_x(y):
    """x of the line centre at row y (linear interpolation)."""
    t = (y - LINE_TOP[1]) / (LINE_BOT[1] - LINE_TOP[1])
    return LINE_TOP[0] + t * (LINE_BOT[0] - LINE_TOP[0])


def main():
    im = Image.open(SRC).convert("RGB")
    a = np.asarray(im).astype(np.int16)
    h, w, _ = a.shape
    out = a.copy()
    changed = np.zeros((h, w), dtype=bool)
    # Widen the line to a half-width of 6 px (was ~3-4 px): for each row in
    # the line's y-range, paint pixels within +-6 px of the centre that
    # are pale skin (R>150, R-G<90) to ROSE, blended 70% toward ROSE so
    # the line reads as a drawn line, not a flat sticker.
    for y in range(LINE_TOP[1], LINE_BOT[1] + 1):
        cx = line_x(y)
        for x in range(max(0, int(cx) - 6), min(w, int(cx) + 7)):
            px = a[y, x]
            if px[0] > 150 and (px[0] - px[1]) < 90:
                out[y, x] = (0.3 * px + 0.7 * ROSE).astype(np.int16)
                changed[y, x] = True
    print("changed pixels:", int(changed.sum()))
    print("y range:", LINE_TOP[1], "-", LINE_BOT[1])
    # Check composite: original | repainted | diff mask (red where changed).
    diff = np.zeros((h, w, 3), dtype=np.uint8)
    diff[changed] = [255, 0, 0]
    comp = Image.new("RGB", (w * 3 + 20, h), (255, 255, 255))
    comp.paste(Image.fromarray(a.astype(np.uint8)), (0, 0))
    comp.paste(Image.fromarray(out.astype(np.uint8)), (w + 10, 0))
    comp.paste(Image.fromarray(diff), (2 * w + 20, 0))
    comp.save(CHK)
    Image.fromarray(out.astype(np.uint8)).save(OUT)
    print("WROTE:", OUT)
    print("CHECK:", CHK)


if __name__ == "__main__":
    main()
