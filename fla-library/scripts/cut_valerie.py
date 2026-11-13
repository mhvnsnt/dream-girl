#!/usr/bin/env python3
"""FLA CUTOUT lane — fresh outline cuts: Valerie 3 approved portraits.

Interim method (Inkscape not yet verified on this VM — tooling lane owns it):
  1. Estimate background colour from the 4 corner patches (median).
  2. Background mask = pixels within `tol` (RGB Euclidean) of bg colour.
  3. Flood-fill the background mask from the image border -> only
     border-connected background is removed (interior light spots such as
     teeth, white ruffle, corset lacing stay opaque).
  4. Morphological close (3x3, 2 iters) to reconnect hair flyaways, then keep
     the largest connected component + any component > 0.3% of figure area.
  5. Crop to bbox + 8px pad, save RGBA PNG with BINARY alpha (255/0).
  6. Verify: PIL mode == RGBA, alpha histogram binary, opaque fraction.
Cut along the outline = the alpha edge follows the figure outline (flood-fill
boundary), not a bounding-box crop. Re-cut with Inkscape vector trace is OWED
once the tooling lane verifies it (recorded in MANIFEST cut_method).
"""
import os
import sys

import cv2
import numpy as np
from PIL import Image

SRC = {
    "valerie-front": ("/home/hatch/workspace/dream-girl/designs/valerie-portraits/"
                      "valerie-portrait-1-front.jpg", 30),
    "valerie-closeup": ("/home/hatch/workspace/dream-girl/designs/valerie-portraits/"
                        "valerie-portrait-2-closeup.jpg", 30),
    "valerie-catpaws": ("/home/hatch/workspace/dream-girl/designs/valerie-portraits/"
                        "valerie-portrait-3-catpaws.jpg", 30),
}
OUTDIR = "/home/hatch/workspace/_fla-cutout-bank-20261112/cutout/pieces"


def bg_color(rgb):
    h, w, _ = rgb.shape
    p = 20
    corners = np.concatenate([
        rgb[:p, :p].reshape(-1, 3), rgb[:p, -p:].reshape(-1, 3),
        rgb[-p:, :p].reshape(-1, 3), rgb[-p:, -p:].reshape(-1, 3)])
    return np.median(corners, axis=0)


def cut(name, src, tol):
    rgb = np.array(Image.open(src).convert("RGB"))
    bg = bg_color(rgb)
    dist = np.sqrt(((rgb.astype(np.float32) - bg) ** 2).sum(axis=2))
    bg_mask = (dist < tol).astype(np.uint8)  # 1 = background-coloured
    # flood fill background from the border (4-connected, on bg_mask==1)
    h, w = bg_mask.shape
    ffmask = np.zeros((h + 2, w + 2), np.uint8)
    flood = bg_mask.copy()
    # cv2.floodFill needs a 0/255 image; seed every border pixel that is bg
    ff = (bg_mask * 255).astype(np.uint8)
    for (x, y) in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        if ff[y, x] == 255:
            cv2.floodFill(ff, ffmask, (x, y), 128)
    # also seed border runs (top/bottom rows, left/right cols) so detached
    # bg pockets touching any border get filled
    for x in range(0, w, 7):
        for y in (0, h - 1):
            if ff[y, x] == 255:
                cv2.floodFill(ff, ffmask, (x, y), 128)
    for y in range(0, h, 7):
        for x in (0, w - 1):
            if ff[y, x] == 255:
                cv2.floodFill(ff, ffmask, (x, y), 128)
    border_bg = (ff == 128)
    fig = (~border_bg).astype(np.uint8)  # 1 = figure
    # close small gaps (hair flyaways) then keep big components only
    closed = cv2.morphologyEx(fig, cv2.MORPH_CLOSE,
                              np.ones((3, 3), np.uint8), iterations=2)
    n, labels, stats, _ = cv2.connectedComponentsWithStats(closed, 8)
    if n <= 1:
        raise RuntimeError(name + ": no figure component found")
    areas = stats[1:, cv2.CC_STAT_AREA]
    keep = np.zeros_like(fig)
    biggest = areas.max()
    for i, a in enumerate(areas, start=1):
        if a >= max(200, 0.003 * biggest):
            keep[labels == i] = 1
    # fill fully-enclosed holes inside the figure (teeth/lacing stay, but a
    # bg-coloured hole entirely inside the silhouette is a keying artifact)
    holes_filled = keep.copy()
    inv = (1 - keep).astype(np.uint8)
    n2, lab2, st2, _ = cv2.connectedComponentsWithStats(inv, 8)
    for i in range(1, n2):
        # a hole component touches no border -> fill it
        ys, xs = np.where(lab2 == i)
        if ys.min() > 0 and ys.max() < h - 1 and xs.min() > 0 and xs.max() < w - 1:
            holes_filled[lab2 == i] = 1
    mask = (holes_filled * 255).astype(np.uint8)
    ys, xs = np.where(mask > 0)
    pad = 8
    y0, y1 = max(0, ys.min() - pad), min(h, ys.max() + pad + 1)
    x0, x1 = max(0, xs.min() - pad), min(w, xs.max() + pad + 1)
    rgba = np.dstack([rgb, mask]).astype(np.uint8)
    crop = rgba[y0:y1, x0:x1]
    out = os.path.join(OUTDIR, "DG_VALERIE_%s.png" % name.upper().replace("-", "_"))
    Image.fromarray(crop, "RGBA").save(out)
    # verify
    im = Image.open(out)
    a = np.array(im.split()[3])
    mid = int(((a > 0) & (a < 255)).sum())
    print("%s: src %s bg=%s tol=%d -> %s %s mode=%s binary=%s opaque_frac=%.3f"
          % (name, src.split("/")[-1], np.round(bg, 1).tolist(), tol, out,
             im.size, im.mode, (mid == 0), float((a == 255).mean())))
    return out


def main():
    os.makedirs(OUTDIR, exist_ok=True)
    for name, (src, tol) in SRC.items():
        cut(name, src, tol)


if __name__ == "__main__":
    main()
