#!/usr/bin/env python3
"""CUT 109 assembly — 432f / 18.0s / 24fps / 1920x1080.
Frame map is the single source of truth (see FRAME-MAP.md, same list).
Method: CUT 101 v4 / CUT 104 v1 — render each UNIQUE drawing ONCE to a
1920x1080 still, then ffmpeg image2 at fixed -framerate 24 from one frame
file per output frame (no concat duration rounding; CUT 103 v2 lesson).
Stills are JPEG q95: the workdir moved to the workspace after /tmp tmpfs
(512M) filled at still 206/216 — with 28G free on the workspace volume
there is no tmpfs constraint. (CUT 107's q85-under-/tmp deviation does not
apply here.) The mp4 is crf 18 either way.
Cells (native aspect) scale to FIT within 1080x1080 preserving aspect,
centered over a blurred copy of the same cell. No squash, no square crop
of a panel. Keys (2048x1152, 16:9) resize to 1920x1080.
GRADE (konte: BG darkens 10% across the cut, a grade move, not a lighting
change on the character): per drawing, progress = first-use frame / 432.
- Cells: the blurred-surround (background) layer is darkened by
  (1 - 0.10*progress); the cell itself is untouched.
- Keys (full-bleed): an edge-weighted vignette mask darkens the frame edges
  by up to 0.10*progress at the corners, 0 in the central character zone.
  The character is never re-lit. Disclosed approximation of the grade.
No interpolation, no zoompan, no re-generation — crop only.
No drift translation (flat cells have no BG/FG separation; a translation
would be a pan, not parallax).
Run: python3 assemble109.py
Then: ffmpeg -f image2 -framerate 24 -i frames/f%04d.jpg -pix_fmt yuv420p
       -c:v libx264 -crf 18 -frames:v 432 dreamgirl_ep01_cut109_v1.mp4
"""
import os
import numpy as np
from PIL import Image, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))
KEYS = os.path.join(BASE, "keys")
CELLS = os.path.join(BASE, "drawings", "douga", "cells")
STILLS = os.path.join(BASE, "stills")
FRAMES = os.path.join(BASE, "frames")
os.makedirs(STILLS, exist_ok=True)
os.makedirs(FRAMES, exist_ok=True)


def K(n):
    return os.path.join(KEYS, n)


def C(grid, cell):
    return os.path.join(CELLS, grid, f"{cell}.png")


# (source, duration_frames) — tiles contiguously f001..f432, all twos.
MAP = []


def add(src, dur=2):
    MAP.append((src, dur))


def cells(grid, nums, dur=2):
    return [(C(grid, f"c{n:02d}"), dur) for n in nums]


# --- BEAT A (f001-f288, pitch, twos) — 144 exposures ---
add(K("K1-f001-pitch-start.png"))
for src, dur in (
    cells("a1", [2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])
    + cells("a2", range(1, 13))
    + cells("a3", [1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 12])
    + cells("a4", range(1, 13)) + cells("a5", range(1, 13))
    + cells("a6", range(1, 13)) + cells("a7", range(1, 13))
    + cells("a8", range(1, 13))
    + cells("a9", [1, 3, 5, 7, 9, 11, 12])
    + cells("a10", [1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13])
    + cells("a11", range(1, 13)) + cells("a12", range(1, 13))
    + cells("a13", [1, 2, 3, 4, 5, 6])
):
    MAP.append((src, dur))

# --- BEAT B (f289-f384, shadow stretch, twos) — 48 exposures ---
add(K("K2-f289-shadow-start.png"))
for src, dur in (
    cells("b1", range(1, 13))
    + cells("b2", [1, 2, 3, 4, 5, 16])
    + cells("b3", range(1, 13))
    + cells("b4", [1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 12])
    + cells("b5", [7, 8, 9, 10, 11, 12])
):
    MAP.append((src, dur))

# --- BEAT C (f385-f432, grin in the dark, twos) — 24 exposures ---
add(K("K3-f385-grin-start.png"))
for src, dur in cells("c1", range(1, 10)) + cells("c2", range(1, 12)) + cells("c3", [1, 2]):
    MAP.append((src, dur))
add(K("K4-f431-grin-peak.png"))

total = sum(d for _, d in MAP)
print(f"map entries: {len(MAP)}  total frames: {total}")
assert total == 432, f"MAP tiles to {total}, not 432!"
unique = len(set(s for s, _ in MAP))
print(f"unique drawings used: {unique}  unique/sec: {unique/18.0:.2f}  exposures/sec: {len(MAP)/18.0:.2f}")
holds = [s for s, d in MAP if d == 4]
print(f"holds (4f): {len(holds)}")
ones = [s for s, d in MAP if d == 1]
print(f"ones (1f): {len(ones)}")

# first-use frame per source, for the grade progress
first_use = {}
fr = 0
for src, dur in MAP:
    if src not in first_use:
        first_use[src] = fr + 1
    fr += dur


def vignette_mask(w=1920, h=1080):
    """0 in the central character zone, 1 at the corners (smooth)."""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx / w - 0.5) * 2.0
    ny = (yy / h - 0.5) * 2.0
    r = np.sqrt(nx ** 2 + (ny * 1.35) ** 2)  # ellipse, wider than tall
    m = np.clip((r - 0.55) / 0.75, 0.0, 1.0)
    return (m * m * (3 - 2 * m)).astype(np.float32)  # smoothstep


VMASK = vignette_mask()


def render_still(src, out, progress):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if w == 2048 and h == 1152:  # K key, 16:9 -> resize, vignette grade
        frame = im.resize((1920, 1080), Image.LANCZOS)
        arr = np.asarray(frame, dtype=np.float32)
        arr *= (1.0 - 0.10 * progress * VMASK[:, :, None])
        frame = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    else:  # douga cell: fit within 1080x1080 over blurred self (BG darkened)
        bg = im.resize((1920, 1080), Image.LANCZOS).filter(ImageFilter.GaussianBlur(8))
        bgarr = np.asarray(bg, dtype=np.float32) * (1.0 - 0.10 * progress)
        bg = Image.fromarray(np.clip(bgarr, 0, 255).astype(np.uint8))
        scale = min(1080 / w, 1080 / h)
        fw, fh = int(w * scale), int(h * scale)
        fg = im.resize((fw, fh), Image.LANCZOS)
        frame = bg.copy()
        frame.paste(fg, ((1920 - fw) // 2, (1080 - fh) // 2))
    frame.save(out, quality=95)


order, seen = [], set()
for src, _ in MAP:
    if src not in seen:
        seen.add(src)
        order.append(src)
for idx, src in enumerate(order):
    out = os.path.join(STILLS, f"s{idx:03d}.jpg")
    if not os.path.exists(out):
        render_still(src, out, first_use[src] / 432.0)
print(f"stills: {len(order)} in {STILLS}")

idx_of = {src: i for i, src in enumerate(order)}
with open(os.path.join(BASE, "frame_stills.txt"), "w") as f:
    for src, dur in MAP:
        for _ in range(dur):
            f.write(f"stills/s{idx_of[src]:03d}.jpg\n")
print("frame_stills.txt written (432 frames)")

with open(os.path.join(BASE, "concat.txt"), "w") as f:
    for src, dur in MAP:
        f.write(f"file 'stills/s{idx_of[src]:03d}.jpg'\n")
        f.write(f"duration {dur/24.0:.6f}\n")
    f.write(f"file 'stills/s{idx_of[MAP[-1][0]]:03d}.jpg'\n")
print("concat.txt written")


def label(src):
    base = os.path.basename(src)
    if src.startswith(KEYS):
        return base.replace(".png", "")
    parts = src.split(os.sep)
    return f"{parts[-2]} {base.replace('.png', '')}"


def beat_of(fr):
    if fr <= 288:
        return "A-pitch"
    if fr <= 384:
        return "B-shadow"
    return "C-grin-dark"


with open(os.path.join(BASE, "timesheet.csv"), "w") as f:
    f.write("frame,drawing,beat,note\n")
    fr = 0
    prev_src = None
    for src, dur in MAP:
        for j in range(dur):
            fr += 1
            note = "HOLD" if (j >= 2 or src == prev_src) else ("ONE" if dur == 1 else "")
            f.write(f"{fr},{label(src)},{beat_of(fr)},{note}\n")
        prev_src = src
print("timesheet.csv written (432 rows)")

import glob as _glob
for old in _glob.glob(os.path.join(FRAMES, "f*.jpg")):
    os.unlink(old)
fr = 0
for src, dur in MAP:
    still = os.path.join(STILLS, f"s{idx_of[src]:03d}.jpg")
    for _ in range(dur):
        fr += 1
        link = os.path.join(FRAMES, f"f{fr:04d}.jpg")
        if not os.path.exists(link):
            os.symlink(os.path.abspath(still), link)
print(f"frames/: {fr} frame links written")
