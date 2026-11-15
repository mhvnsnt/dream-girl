#!/usr/bin/env python3
"""Crop CUT 108 grids (1792x1344 webp, 4 cols x 3 rows) into uniform cells.
Per-grid gutter detection (never assume uniform pitch — CUT 102-107 lesson):
a column/row is a gutter band when >85% of its pixels are near-white.
Cell interiors get a 4px inner trim, then center-crop to uniform CW x CH.
Usage: python3 crop108.py [--probe]  (probe prints rects only)
Cells -> grids/cells/<grid>/cNN.png ; grid short names: g01-r2, g04, ...
"""
import os, re, sys
import numpy as np
from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
GRIDS = os.path.join(BASE, "grids")
CELLS = os.path.join(BASE, "grids", "cells")
# BEAT C NOTE (2026-11-15): Beat C grids came back at MIXED sizes
# (g33 1792x1344, g34 1536x1408, g35 1920x1280) with min cell interior 362px
# (g34 col width) — below the A+B 400px standard. Each grid is cropped to its
# OWN min-interior square (g33 381, g34 362, g35 396) — a uniform 360 crop
# was too tight for ECU cells and cut the hair top + necklace. The full-cut
# build script resizes every cell to 1080x1080 at composite, so on-screen size
# is identical to A+B cells.
CW = CH = None  # per-grid, computed in crop_grid
TRIM = 4

def gutter_bands(scores, thresh=0.60, min_w=3):
    bands, start = [], None
    for i, s in enumerate(scores):
        if s > thresh and start is None:
            start = i
        elif s <= thresh and start is not None:
            if i - start >= min_w:
                bands.append((start, i - 1))
            start = None
    if start is not None and len(scores) - start >= min_w:
        bands.append((start, len(scores) - 1))
    return bands

def _peak_band(frac, expected, win=48, thresh=0.50):
    """True gutter near the expected grid line: the brightest run within
    +/-win px of the expected pitch. Returns (start, end) of the bright run
    around the peak, or the expected position if nothing bright is there."""
    n = len(frac)
    a, b = max(0, expected - win), min(n, expected + win + 1)
    peak = a + int(np.argmax(frac[a:b]))
    if frac[peak] < thresh:
        return (expected, expected)
    s = peak
    while s > a and frac[s - 1] > thresh:
        s -= 1
    e = peak
    while e < b - 1 and frac[e + 1] > thresh:
        e += 1
    return (s, e)

def detect(im):
    a = np.asarray(im.convert("L"), dtype=np.uint8)
    col = (a > 235).mean(axis=0)
    row = (a > 235).mean(axis=1)
    w, h = im.size
    cb = [_peak_band(col, w // 4), _peak_band(col, w // 2),
          _peak_band(col, 3 * w // 4)]
    rb = [_peak_band(row, h // 3), _peak_band(row, 2 * h // 3)]
    # outer borders: bright run at the very edge, else none
    def edge(frac):
        if frac[:12].max() > 0.60:
            e = 0
            while e + 1 < len(frac) and frac[e + 1] > 0.50:
                e += 1
            return (0, e)
        return None
    lb, rb2 = edge(col), edge(col[::-1])
    tb, bb = edge(row), edge(row[::-1])
    xs, prev = [], 0
    bands_x = sorted([b for b in cb if b[0] != b[1]] +
                     ([lb] if lb else []) +
                     ([(w - 1 - rb2[1], w - 1 - rb2[0])] if rb2 else []))
    for (s, e) in bands_x:
        if s > prev:
            xs.append((prev, s - 1))
        prev = max(prev, e + 1)
    if prev < w:
        xs.append((prev, w - 1))
    ys, prev = [], 0
    bands_y = sorted([b for b in rb if b[0] != b[1]] +
                     ([tb] if tb else []) +
                     ([(h - 1 - bb[1], h - 1 - bb[0])] if bb else []))
    for (s, e) in bands_y:
        if s > prev:
            ys.append((prev, s - 1))
        prev = max(prev, e + 1)
    if prev < h:
        ys.append((prev, h - 1))
    return xs, ys, cb, rb

def short_name(path):
    m = re.search(r"media-generation-grid-(.+?)-0-[0-9a-f-]+\.webp$", path)
    return m.group(1) if m else None

# Uniform-pitch overrides: grids where gutter detection bloats (white paper
# between the drawing and the true gutter reads as one bright run — G37's
# rowbands came back 77px/94px wide, eating the necklaces). For these grids
# the panels are visibly evenly pitched; use exact pitch with a 4px trim.
# Format: name -> (width, height, cols, rows)
UNIFORM_PITCH = {"g37": (1920, 1280, 4, 3), "g38": (1920, 1280, 4, 3)}

def uniform_rects(w, h, cols, rows, trim=4):
    xs = [(c * w // cols + trim, (c + 1) * w // cols - trim)
          for c in range(cols)]
    ys = [(r * h // rows + trim, (r + 1) * h // rows - trim)
          for r in range(rows)]
    return xs, ys

def crop_grid(path, probe=False):
    name = short_name(path)
    im = Image.open(path).convert("RGB")
    if name in UNIFORM_PITCH:
        w, h, cols, rows = UNIFORM_PITCH[name]
        assert im.size == (w, h), f"{name}: size {im.size} != override {(w, h)}"
        xs, ys = uniform_rects(w, h, cols, rows)
        cb = rb = [("uniform", "override")]
    else:
        xs, ys, cb, rb = detect(im)
    assert len(xs) == 4, f"{name}: {len(xs)} col cells {xs} bands {cb}"
    assert len(ys) == 3, f"{name}: {len(ys)} row cells {ys} bands {rb}"
    rects = []
    for r in range(3):
        for c in range(4):
            x0, x1 = xs[c]; y0, y1 = ys[r]
            rects.append((x0 + TRIM, y0 + TRIM, x1 - TRIM, y1 - TRIM))
    ws = [x1 - x0 for x0, _, x1, _ in rects]
    hs = [y1 - y0 for _, y0, _, y1 in rects]
    sq = min(min(ws), min(hs))  # per-grid uniform square (Beat C mixed sizes)
    print(f"{name}: {im.size} colbands={cb} rowbands={rb} "
          f"cellw {min(ws)}-{max(ws)} cellh {min(hs)}-{max(hs)} square={sq}")
    if probe:
        return 0
    outdir = os.path.join(CELLS, name)
    os.makedirs(outdir, exist_ok=True)
    n = 0
    for i, (x0, y0, x1, y1) in enumerate(rects):
        cell = im.crop((x0, y0, x1, y1))
        l = (cell.width - sq) // 2; t = (cell.height - sq) // 2
        cell = cell.crop((l, t, l + sq, t + sq))
        cell.save(os.path.join(outdir, f"c{i+1:02d}.png"))
        n += 1
    return n

if __name__ == "__main__":
    probe = "--probe" in sys.argv
    files = sorted(f for f in os.listdir(GRIDS)
                   if f.startswith("media-generation-grid-") and f.endswith(".webp"))
    total = 0
    for f in files:
        # Resume-safe: skip grids whose 12 cells already exist (quota wall
        # flicker killed a mid-run rewrite on 2026-11-15; re-cropping is
        # deterministic, so existing cells are identical).
        name = short_name(os.path.join(GRIDS, f))
        celldir = os.path.join(CELLS, name) if name else None
        if (not probe and celldir and os.path.isdir(celldir)
                and len([x for x in os.listdir(celldir)
                         if x.endswith(".png")]) == 12):
            print(f"{name}: cells exist, skipped")
            total += 12
            continue
        total += crop_grid(os.path.join(GRIDS, f), probe=probe)
    print(f"TOTAL cells: {total}" + (" (probe)" if probe else ""))
