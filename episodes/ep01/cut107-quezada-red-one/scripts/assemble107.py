#!/usr/bin/env python3
"""CUT 107 assembly — 528f / 22.0s / 24fps / 1920x1080.
Frame map is the single source of truth (see FRAME-MAP.md, same list).
Method: CUT 101 v4 / CUT 103 v4 / CUT 104 v1 / CUT 105 v1 / CUT 106 v1 — render each
UNIQUE drawing ONCE to a 1920x1080 still, then ffmpeg image2 at fixed
-framerate 24 from one frame file per output frame (no concat duration
rounding; CUT 103 v2 lesson). Stills are JPEG q95 (NOT PNG): the disk
quota wall blocks 1920x1080 PNG writes — JPEG q95 stills (~250KB each)
fit the flickering headroom. Cells (native aspect) scale to FIT within
1080x1080 preserving aspect, centered over a blurred copy of the same
cell. No squash, no square crop of a panel. Keys fit like cells (CUT 106
caption-clip fix: fit-within, never center-crop).
No interpolation, no zoompan, no re-generation — crop only.
No drift translation (flat cells have no BG/FG separation; a translation
would be a pan, not parallax).
Run: python3 assemble107.py
Then: ffmpeg -f image2 -framerate 24 -i frames/f%04d.jpg -pix_fmt yuv420p
       -c:v libx264 -crf 18 -frames:v 528 dreamgirl_ep01_cut107_v1.mp4
Then mux sfx/flare-swell.wav at -itsoffset 15.0 (f361-408) + sfx/shimmer.wav
at -itsoffset 17.0 (f409+), -t 22, NO -shortest.
"""
import os
from PIL import Image, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))  # workdir cut dir
KEYS = os.path.join(BASE, "keys")
CELLS = os.path.join(BASE, "drawings", "douga", "cells")
STILLS = os.path.join(BASE, "stills")
FRAMES = os.path.join(BASE, "frames")
os.makedirs(STILLS, exist_ok=True)
os.makedirs(FRAMES, exist_ok=True)


def K(n):
    return os.path.join(KEYS, n)

def C(grid, cell):
    return os.path.join(CELLS, grid, f"c{cell:02d}.jpg")


# (source, duration_frames) — tiles contiguously f001..f528.
MAP = []

def cells(grid, nums, dur=2):
    return [(C(grid, n), dur) for n in nums]

# --- BEAT A (f001-f120, point, twos) — 60 exposures, 60 unique ---
MAP.append((K("media-generation-k1-f001-point-start-0-fa52faac-35fe-4516-969a-1cedb600d699.jpg"), 0))  # placeholder, replaced below
MAP.pop()
for src, dur in (
    cells("a1", range(1, 9))                                  # f001-016 rise
    + [(K("media-generation-k1-f001-point-start-0-fa52faac-35fe-4516-969a-1cedb600d699.jpg"), 2)]  # f017-018 point reached
    + cells("a3", range(1, 13))                               # f019-042
    + cells("a4", [1, 2, 3, 4, 6, 7, 8, 9, 10, 11, 12])      # f043-064 (c05 smoke out)
    + cells("a5", range(1, 13))                               # f065-088
    + cells("a6", range(1, 13))                               # f089-112
    + cells("a7", [1, 2, 3, 4])                               # f113-120
):
    MAP.append((src, dur))

# --- BEAT B threes (f121-f240, coalesce, threes) — 120 exposures, 40 unique ---
for src, dur in (
    cells("b1", range(1, 13), dur=3)                          # f121-156
    + cells("b2", range(1, 9), dur=3)                         # f157-180
    + cells("b3", range(1, 13), dur=3)                        # f181-216
    + cells("b4", [1, 2, 3, 4, 9, 10, 11, 12], dur=3)        # f217-240
):
    MAP.append((src, dur))

# --- BEAT B twos (f241-f360, manifest, twos) — 120 exposures, 60 unique ---
for src, dur in (
    cells("b5", range(1, 13))                                 # f241-264
    + cells("b6", [1, 2])                                     # f265-268
    + cells("b6r2", range(1, 13))                             # f269-292
    + cells("b7r2", [1, 2, 3, 4, 5, 6, 7, 9, 10, 11])        # f293-312
    + cells("b8r2", [1, 5, 7, 9, 10])                         # f313-322
    + cells("b12", range(1, 13))                              # f323-346
    + [(K("media-generation-k2-f121-coalesce-start-0-27fecb61-34c2-43e5-8784-9b90dbb4aa1a.jpg"), 2)]  # f347-348
    + cells("b13r2", [2, 4, 5, 6, 7, 8])                      # f349-360 (c03 blue-doubled, out)
):
    MAP.append((src, dur))

# --- BEAT C flare ones (f361-f408, manifestation, ONES) — 48 exposures, 48 unique ---
MAP.append((K("media-generation-k3-f361-flare-start-0-48919e19-18d4-4ad2-962b-2b034b2530aa.jpg"), 1))  # f361
for src, dur in (
    cells("c3", [1, 2, 3, 4, 5, 6, 8, 9, 10, 11], dur=1)      # f362-371 (c07/c12 flash at end)
    + cells("c5", range(1, 9), dur=1)                         # f372-379 (4x2 grid, 8 cells)
    + cells("c5r2", [1, 2, 3, 4], dur=1)                      # f380-383
    + cells("c4r2", range(1, 13), dur=1)                      # f384-395 peak
    + cells("c6", range(1, 12), dur=1)                        # f396-406 ease
    + cells("c3", [7], dur=1)                                 # f407 red-form flash
    + cells("c3", [12], dur=1)                                # f408 red-form flash
):
    MAP.append((src, dur))

# --- BEAT C twos (f409-f480, manifest settle, twos + 3 breath holds @4f) — 72 exposures, 33 unique ---
# holds: c7-c12 @4f, c7r2-c11 @4f, c9-c12 @4f (breath holds, disclosed)
MAP += [
    (C("c7", 4), 2), (C("c7", 6), 2), (C("c7", 10), 2), (C("c7", 11), 2), (C("c7", 12), 4),   # f409-420
    (C("c8", 1), 2), (C("c8", 2), 2), (C("c8", 3), 2), (C("c8", 4), 2),                        # f421-428
    (C("c9", 1), 2), (C("c9", 2), 2), (C("c9", 3), 2), (C("c9", 4), 2), (C("c9", 5), 2),
    (C("c9", 6), 2), (C("c9", 7), 2), (C("c9", 8), 2), (C("c9", 10), 2), (C("c9", 11), 2),
    (C("c9", 12), 4),                                                                          # f429-452
    (C("c7r2", 1), 2), (C("c7r2", 2), 2), (C("c7r2", 3), 2), (C("c7r2", 4), 2), (C("c7r2", 6), 2),
    (C("c7r2", 7), 2), (C("c7r2", 10), 2), (C("c7r2", 11), 4),                                  # f453-468
    (C("c6", 12), 2), (C("c4", 4), 2), (C("c4", 11), 2), (C("c7", 5), 2), (C("c7", 7), 2),     # f469-478
]
assert sum(d for _, d in MAP) == 480, f"MAP tiles to {sum(d for _, d in MAP)} at f480, not 480!"

# --- BEAT D hands CU (f481-f528, P-026, twos) — 48 exposures, 24 unique ---
MAP.append((K("media-generation-k4-f481-hands-start-0-07112b01-7896-46be-8518-f3d2e540fab2.jpg"), 2))  # f481-482
for src, dur in (
    cells("d1", range(2, 13))                                 # f483-504
    + cells("d1", [1])                                         # f505-506 red not yet in (breath)
    + cells("d1r2", [1, 3, 4, 5])                             # f507-514
    + cells("d2", [1, 9, 10])                                  # f515-520 blue-breath
    + cells("d1r2", [6, 7, 9, 12])                            # f521-528 ends on three hands
):
    MAP.append((src, dur))

total = sum(d for _, d in MAP)
print(f"map entries: {len(MAP)}  total frames: {total}")
assert total == 528, f"MAP tiles to {total}, not 528!"
unique = len(set(s for s, _ in MAP))
print(f"unique drawings used: {unique}  unique/sec: {unique/22.0:.2f}  exposures/sec: {len(MAP)/22.0:.2f}")
assert unique == 265, f"unique {unique}, not 265!"
holds = [s for s, d in MAP if d > 2]
print(f"holds (>2f): {len(holds)}")
ones = [s for s, d in MAP if d == 1]
print(f"ones (1f): {len(ones)}")

def render_still(src, out):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    bg = im.resize((1920, 1080), Image.LANCZOS).filter(ImageFilter.GaussianBlur(8))
    scale = min(1080 / w, 1080 / h)
    fw, fh = int(w * scale), int(h * scale)
    fg = im.resize((fw, fh), Image.LANCZOS)
    frame = bg.copy()
    frame.paste(fg, ((1920 - fw) // 2, (1080 - fh) // 2))
    frame.save(out, quality=85)  # q85: tmpfs cap while quota wall blocks workspace; stills are transient, mp4 is crf 18 either way

# one still per unique source, named by its index in first-use order
order, seen = [], set()
for src, _ in MAP:
    if src not in seen:
        seen.add(src)
        order.append(src)
for i, src in enumerate(order):
    out = os.path.join(STILLS, f"s{i:03d}.jpg")
    if not os.path.exists(out):
        render_still(src, out)
print(f"stills rendered: {len(order)}")

# one frame file per output frame
idx = {s: i for i, s in enumerate(order)}
f = 1
for src, dur in MAP:
    for _ in range(dur):
        dst = os.path.join(FRAMES, f"f{f:04d}.jpg")
        if not os.path.exists(dst):
            os.symlink(os.path.abspath(os.path.join(STILLS, f"s{idx[src]:03d}.jpg")), dst)
        f += 1
print(f"frames linked: {f-1}")
