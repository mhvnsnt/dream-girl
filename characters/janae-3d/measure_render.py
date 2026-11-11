#!/usr/bin/env python3
"""Silhouette-ratio gate: measure a front render the SAME way her sheet of
record was measured (widest contiguous run per row band), and compare.

Usage: python3 measure_render.py renders/front.png
Sheet of record (janae-basebody-full-sheet-v1.jpg, front view):
  hips .314, waist .283, belly .288, bust span .302-.314, head ~.133,
  waist/hips .90 (all as a fraction of figure height).
"""
import sys

import numpy as np
from PIL import Image

SHEET = {"hips": 0.314, "waist": 0.283, "belly": 0.288, "head": 0.133}


def profile(path):
    im = np.asarray(Image.open(path).convert("RGB")).astype(int)
    lum = im.mean(axis=2)
    mask = lum < 205  # figure (skin/hair/lines) darker than the pink bg
    cols = np.where(mask.any(axis=0))[0]
    rows = np.where(mask.any(axis=1))[0]
    top, bot = rows.min(), rows.max()
    fh = bot - top
    cx0, cx1 = cols.min(), cols.max()

    def run(frac):
        y = int(top + frac * fh)
        idx = np.where(mask[y, cx0:cx1 + 1])[0]
        if len(idx) == 0:
            return 0.0
        br = np.split(idx, np.where(np.diff(idx) > 4)[0] + 1)
        return max(r.max() - r.min() for r in br) / fh

    out = {}
    # anatomical bands by fraction of figure height (sheet-measured layout)
    for label, f in [("head", 0.06), ("bust", 0.24), ("waist", 0.375),
                     ("belly", 0.415), ("hips", 0.475), ("thigh", 0.56)]:
        out[label] = round(float(run(f)), 3)
    out["waist_over_hips"] = round(out["waist"] / out["hips"], 3) if out["hips"] else None
    print(path)
    print("  render ratios:", out)
    print("  sheet  ratios:", {**SHEET, "waist_over_hips": 0.90})
    return out


if __name__ == "__main__":
    profile(sys.argv[1])

# --- anchored profile mode (added v0-r6) -------------------------------------
# Fixed height-fraction bands mis-fire when the belly mass sits inside the
# "waist" band. The anchored profile compares like-for-like anatomy:
# hips = widest run in the hip zone, waist = NARROWEST run in the mid-torso
# zone, belly = widest run between the waist row and the hip zone.
def anchored_profile(path, bg=None, lum_thresh=None):
    import numpy as _np
    from PIL import Image as _Im
    im = _np.asarray(_Im.open(path).convert('RGB')).astype(int)
    if lum_thresh is not None:
        lum = im @ _np.array([0.299, 0.587, 0.114])
        mask = lum < lum_thresh
    else:
        if bg is None:
            bg = tuple(im[5, 5])
        mask = (_np.abs(im - _np.array(bg)).sum(2) > 60)
    rows = _np.where(mask.any(1))[0]
    top, bot = rows.min(), rows.max()
    H = bot - top
    runs = []
    for y in range(top, bot + 1):
        xs = _np.where(mask[y])[0]
        if len(xs) == 0:
            runs.append(0); continue
        br = _np.split(xs, _np.where(_np.diff(xs) > 1)[0] + 1)
        runs.append(max(len(b) for b in br))
    runs = _np.array(runs) / H
    def band(a, b): return runs[int(a * H):int(b * H)]
    hips = band(0.40, 0.56).max()
    wseg = band(0.30, 0.44); waist = wseg.min()
    wrow = 0.30 + wseg.argmin() / H
    belly = runs[int(wrow * H):int(0.52 * H)].max()
    return {"head": round(float(band(0.0, 0.16).max()), 3),
            "bust": round(float(band(0.20, 0.32).max()), 3),
            "waist": round(float(waist), 3), "belly": round(float(belly), 3),
            "hips": round(float(hips), 3),
            "waist_over_hips": round(float(waist / hips), 3)}
