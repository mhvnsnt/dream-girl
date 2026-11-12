#!/usr/bin/env python3
"""v3 wrist repair (successor lane, 2026-11-12 ~22:50 CT).
v2's Telea fill of the 90px wrist band went BLACK at the centre: Telea
propagated the black silhouette outlines + chain darks from the mask edge
inward (v2 mean lum y960/980 ~57 vs v1 ~123).
v3: per-column linear gradient between clean skin donors above the band
(forearm rows 895-925) and below it (matching HAND piece rows 1030-1060),
applied to interior pixels + anomalously-dark edge pixels (chain blobs:
lum<75 where the same column at y925 is skin). The true 1-2px silhouette
outline (dark at y925 too) is preserved. Feather top edge over y927-943.
usage: fix_wrist_v3.py
"""
import hashlib, os
from PIL import Image
import numpy as np

BB = "pieces/bare-body"

def med_donor(arr, y0, y1):
    """Per-column median RGB over rows y0..y1 where alpha>10; NaN where none."""
    sub = arr[y0:y1 + 1]
    op = sub[:, :, 3] > 10
    rgb = sub[:, :, :3].astype(np.float32)
    out = np.full((arr.shape[1], 3), np.nan, np.float32)
    for x in range(arr.shape[1]):
        col = op[:, x]
        if col.sum() >= 3:
            out[x] = np.median(rgb[col, x], axis=0)
    return out

def fill_nan_nearest(v):
    """Nearest-neighbour fill along x for NaN rows of a (W,3) array."""
    good = ~np.isnan(v[:, 0])
    idx = np.arange(len(v))
    v[~good] = v[np.clip(np.interp(idx[~good], idx[good], idx[good]).astype(int), 0, len(v) - 1)] if good.any() else 120.0
    return v

for view in ("FRONT", "BACK"):
    for side in ("L", "R"):
        fp = f"{BB}/DG_OZZIE_BARE_FOREARM_{side}_{view}.png"
        hp = f"{BB}/DG_OZZIE_BARE_HAND_{side}_{view}.png"
        a = np.array(Image.open(fp).convert("RGBA"))
        h = np.array(Image.open(hp).convert("RGBA"))
        lum = (0.299*a[:, :, 0] + 0.587*a[:, :, 1] + 0.114*a[:, :, 2]).astype(np.float32)
        op = a[:, :, 3] > 10
        top = fill_nan_nearest(med_donor(a, 895, 925))
        bot = fill_nan_nearest(med_donor(h, 1030, 1060))
        # edge-outline reference: dark at y925 => real outline, preserve
        ref_dark = lum[925] < 75
        out = a[:, :, :3].astype(np.float32)
        for y in range(935, 1018):
            t = (y - 935) / (1017 - 935)
            grad = (1 - t) * top + t * bot
            row = op[y]
            xs = np.where(row)[0]
            if len(xs) == 0:
                continue
            xmin, xmax = xs.min(), xs.max()
            interior = np.zeros(a.shape[1], bool)
            interior[xmin + 2:xmax - 1] = True
            blob = (lum[y] < 75) & (~ref_dark) & row
            m = (interior | blob) & row
            out[y, m] = grad[m]
        # feather top edge y927-943 toward the gradient
        for y in range(927, 944):
            t = (y - 927) / 16.0
            grad = (1 - (y - 935) / 82.0) * top + ((y - 935) / 82.0) * bot
            m = op[y]
            out[y, m] = (1 - t) * grad[m] + t * out[y, m]
        a[:, :, :3] = np.clip(out, 0, 255).astype(np.uint8)
        Image.fromarray(a, "RGBA").save(fp)
        hh = hashlib.sha256(open(fp, 'rb').read()).hexdigest()[:16]
        print(f"{fp}: {os.path.getsize(fp)} B sha256:{hh}")
print("done")
