#!/usr/bin/env python3
"""Terico 2D lane — depaper + cut worn-shape clothing pieces from new sheets.

Depaper: sample pink bg from corners, flood-fill from the border through
near-bg pixels (dist < 55), alpha 0 there; 1px blur on alpha for a soft edge.
Cut: horizontal bands per garment (measured from the gated sheets), trim to
content bbox, save RGBA PNGs, print alpha stats. Pieces are WORN-SHAPE
overlays v1 (the garment as worn on the figure); rig-split into arm/leg
pieces is OWED with the bare base.
"""
import os
import numpy as np
from PIL import Image, ImageFilter
from collections import deque

WORK = "/home/hatch/workspace/_cast-basebodies-20261112/terico-2d"
SHEETS = os.path.join(WORK, "sheets")
OUT = os.path.join(WORK, "clothing")
os.makedirs(OUT, exist_ok=True)

RELAXED = "media-generation-terico-outfit-relaxed-home-v1-0-f1e0e26a-0966-4103-91fa-16040f1d7c91.webp"
SWIM = "media-generation-terico-outfit-swimwear-v1-0-5f1bea7d-d3ab-448c-a54b-71961a97828e.webp"


def depaper(path):
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(int)
    h, w, _ = a.shape
    # bg colour: median of the four 40x40 corners
    corners = np.concatenate([
        a[:40, :40].reshape(-1, 3), a[:40, -40:].reshape(-1, 3),
        a[-40:, :40].reshape(-1, 3), a[-40:, -40:].reshape(-1, 3)])
    bg = np.median(corners, axis=0)
    dist = np.sqrt(((a - bg) ** 2).sum(axis=2))
    near = dist < 55
    # flood fill from all border pixels through near-bg pixels
    seen = np.zeros((h, w), dtype=bool)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if near[y, x] and not seen[y, x]:
                seen[y, x] = True; q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if near[y, x] and not seen[y, x]:
                seen[y, x] = True; q.append((y, x))
    while q:
        y, x = q.popleft()
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            ny, nx = y + dy, x + dx
            if 0 <= ny < h and 0 <= nx < w and near[ny, nx] and not seen[ny, nx]:
                seen[ny, nx] = True; q.append((ny, nx))
    alpha = np.where(seen, 0, 255).astype(np.uint8)
    rgba = np.dstack([a.astype(np.uint8), alpha])
    out = Image.fromarray(rgba, "RGBA")
    al = out.getchannel("A").filter(ImageFilter.GaussianBlur(1))
    out.putalpha(al)
    return out


def cut_band(rgba, name, y0, y1, x0=0, x1=None):
    w, h = rgba.size
    x1 = x1 or w
    crop = rgba.crop((x0, y0, x1, y1))
    bbox = crop.getbbox()  # bbox of non-zero pixels (alpha>0 counts)
    if bbox is None:
        print(f"{name}: EMPTY band"); return None
    # getbbox on RGBA uses all channels; recompute on alpha instead
    alpha = np.asarray(crop.getchannel("A"))
    ys, xs = np.where(alpha > 10)
    x0c, y0c, x1c, y1c = xs.min(), ys.min(), xs.max() + 1, ys.max() + 1
    piece = crop.crop((x0c, y0c, x1c, y1c))
    fn = os.path.join(OUT, name + ".png")
    piece.save(fn)
    ah = np.asarray(piece.getchannel("A")).astype(float) / 255
    print(f"{fn} {piece.size[0]}x{piece.size[1]} {os.path.getsize(fn)}B "
          f"solid={(ah > 0.99).mean():.3f} partial={((ah > 0.01) & (ah < 0.99)).mean():.3f} "
          f"band_y=({y0},{y1}) trim=({x0c},{y0c},{x1c},{y1c})")
    return fn


print("== relaxed/home sheet ==")
rel = depaper(os.path.join(SHEETS, RELAXED))
print("figure bbox:", rel.getbbox())
cut_band(rel, "DG_TERICO_RELAXED_CAP", 30, 320)
cut_band(rel, "DG_TERICO_RELAXED_HOODIE", 300, 1350)
cut_band(rel, "DG_TERICO_RELAXED_SWEATPANTS", 1330, 2260)
cut_band(rel, "DG_TERICO_RELAXED_SLIDES_L", 2240, 2440, 0, 500)
cut_band(rel, "DG_TERICO_RELAXED_SLIDES_R", 2240, 2440, 490, 992)

print("== swimwear sheet ==")
swm = depaper(os.path.join(SHEETS, SWIM))
print("figure bbox:", swm.getbbox())
cut_band(swm, "DG_TERICO_SWIM_BEACH_SHIRT", 300, 1260)
cut_band(swm, "DG_TERICO_SWIM_TRUNKS", 1200, 1630)
print("DONE")
