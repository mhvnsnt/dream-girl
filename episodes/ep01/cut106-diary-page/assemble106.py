#!/usr/bin/env python3
"""CUT 106 assembly — 432f / 18.0s / 24fps / 1920x1080.
Frame map is the single source of truth (see FRAME-MAP.md, same list).
Method: CUT 101 v4 / CUT 103 v4 / CUT 104 v1 / CUT 105 v1 — render each
UNIQUE drawing ONCE to a 1920x1080 still, then ffmpeg image2 at fixed
-framerate 24 from one frame file per output frame (no concat duration
rounding; CUT 103 v2 lesson). Stills are JPEG q95 (NOT PNG): the disk
quota wall blocks 1920x1080 PNG writes — JPEG q95 stills (~250KB each)
fit the flickering headroom. Cells (native aspect) scale to FIT within
1080x1080 preserving aspect, centered over a blurred copy of the same
cell. No squash, no square crop of a panel. Keys (1920x1280, 3:2) are
CENTER-CROPPED to 1920x1080 (proportions preserved).
No interpolation, no zoompan, no re-generation — crop only.
No drift translation (flat cells have no BG/FG separation; a translation
would be a pan, not parallax).
Run: python3 assemble106.py
Then: ffmpeg -f image2 -framerate 24 -i frames/f%04d.jpg -pix_fmt yuv420p
       -c:v libx264 -crf 18 -frames:v 432 dreamgirl_ep01_cut106_v1.mp4
Then mux sfx/paper-bend.wav at -itsoffset 12.0 (f288-432), -t 18, NO -shortest.
"""
import os
from PIL import Image, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))  # worktree cut dir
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


# (source, duration_frames) — tiles contiguously f001..f432.
MAP = []


def cells(grid, nums, dur=2):
    return [(C(grid, f"c{n:02d}"), dur) for n in nums]


# --- BEAT A (f001-f144, settle, twos) — 72 exposures, 72 unique ---
MAP.append((K("K1-f001-settle-start.png"), 2))                    # f001-002
for src, dur in (
    cells("a1", [1, 2, 3, 4, 5])                                  # f003-012
    + cells("a1", [7, 8, 9, 10, 11, 12])                          # f013-024
    + cells("a2", range(1, 13))                                   # f025-048
    + cells("a3", range(1, 13))                                   # f049-072
    + cells("a4", range(1, 13))                                   # f073-096
    + cells("a5", range(1, 13))                                   # f097-120
    + cells("a6", range(1, 13))                                   # f121-144
):
    MAP.append((src, dur))

# --- BEAT B (f145-f288, quiet, twos) — 72 exposures, 72 unique ---
MAP.append((K("K2-f145-quiet-start.png"), 2))                     # f145-146
for src, dur in (
    cells("b1", range(1, 12))                                     # f147-168
    + cells("b2", range(1, 13))                                   # f169-192
    + cells("b3", range(1, 13))                                   # f193-216
    + cells("b4", range(1, 13))                                   # f217-240
    + cells("b5", range(1, 13))                                   # f241-264
    + cells("b6", range(1, 13))                                   # f265-288
):
    MAP.append((src, dur))

# --- BEAT C (f289-f432, turn, twos) — 72 exposures, 72 unique ---
for src, dur in (
    cells("c1", range(1, 13))                                     # f289-312
    + cells("c2", range(1, 13))                                   # f313-336
):
    MAP.append((src, dur))
MAP.append((K("K3-f361-turn-mid.png"), 2))                        # f337-338
for src, dur in (
    cells("c3", range(1, 13))                                     # f339-362
    + cells("c4", range(1, 8))                                    # f363-376
    + cells("c4", [9, 10, 11, 12])                                # f377-384
    + cells("c5", range(1, 13))                                   # f385-408
    + cells("c6r2", range(5, 13))                                 # f409-424
    + cells("c6", range(5, 9))                                    # f425-432
):
    MAP.append((src, dur))

total = sum(d for _, d in MAP)
print(f"map entries: {len(MAP)}  total frames: {total}")
assert total == 432, f"MAP tiles to {total}, not 432!"
unique = len(set(s for s, _ in MAP))
print(f"unique drawings used: {unique}  unique/sec: {unique/18.0:.2f}  exposures/sec: {len(MAP)/18.0:.2f}")
assert unique == 216, f"unique {unique}, not 216!"
holds = [s for s, d in MAP if d > 2]
print(f"holds (>2f): {len(holds)}")
ones = [s for s, d in MAP if d == 1]
print(f"ones (1f): {len(ones)}")


def render_still(src, out):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if False:  # (was: keys center-cropped - that clipped the caption at the bottom edge; keys now fit like cells)
        frame = im.crop((0, 100, 1920, 1180))
    else:  # douga cell AND keys: fit within 1080x1080 over blurred self (caption fully visible)
        bg = im.resize((1920, 1080), Image.LANCZOS).filter(ImageFilter.GaussianBlur(8))
        scale = min(1080 / w, 1080 / h)
        fw, fh = int(w * scale), int(h * scale)
        fg = im.resize((fw, fh), Image.LANCZOS)
        frame = bg.copy()
        frame.paste(fg, ((1920 - fw) // 2, (1080 - fh) // 2))
    frame.save(out, quality=95)


# one still per unique source, named by its index in first-use order
order, seen = [], set()
for src, _ in MAP:
    if src not in seen:
        seen.add(src)
        order.append(src)
for idx, src in enumerate(order):
    out = os.path.join(STILLS, f"s{idx:03d}.jpg")
    if not os.path.exists(out):
        render_still(src, out)
print(f"stills: {len(order)} in {STILLS}")

# Deterministic frame list: one still path per output frame (432 lines).
idx_of = {src: i for i, src in enumerate(order)}
with open(os.path.join(BASE, "frame_stills.txt"), "w") as f:
    for src, dur in MAP:
        for _ in range(dur):
            f.write(f"stills/s{idx_of[src]:03d}.jpg\n")
print("frame_stills.txt written (432 frames)")

# concat list (same order, durations) — kept for the CUT 103 ffmpeg shape.
with open(os.path.join(BASE, "concat.txt"), "w") as f:
    for src, dur in MAP:
        f.write(f"file 'stills/s{idx_of[src]:03d}.jpg'\n")
        f.write(f"duration {dur/24.0:.6f}\n")
    f.write(f"file 'stills/s{idx_of[MAP[-1][0]]:03d}.jpg'\n")
print("concat.txt written")


# Timesheet: one row per output frame (432 rows), CUT 104 format.
def label(src):
    base = os.path.basename(src)
    if src.startswith(KEYS):
        return base.replace(".png", "")
    parts = src.split(os.sep)
    return f"{parts[-2]} {base.replace('.png', '')}"  # e.g. "a4 c01"


def beat_of(fr):
    if fr <= 144:
        return "A-settle"
    if fr <= 288:
        return "B-quiet"
    return "C-turn"


with open(os.path.join(BASE, "timesheet.csv"), "w") as f:
    f.write("frame,drawing,beat,note\n")
    fr = 0
    prev_src = None
    for src, dur in MAP:
        for j in range(dur):
            fr += 1
            note = "HOLD" if (j >= 2 or src == prev_src) else ("" if dur == 2 else "ONE")
            f.write(f"{fr},{label(src)},{beat_of(fr)},{note}\n")
        prev_src = src
print("timesheet.csv written (432 rows)")

# Write the per-frame files for image2 encode (symlinks keep disk down).
import glob as _glob
for old in _glob.glob(os.path.join(FRAMES, "f*.jpg")):
    os.unlink(old)
fr = 0
for src, dur in MAP:
    for _ in range(dur):
        fr += 1
        link = os.path.join(FRAMES, f"f{fr:04d}.jpg")
        os.symlink(os.path.join("..", "stills", f"s{idx_of[src]:03d}.jpg"), link)
print(f"frames: {fr} symlinks in {FRAMES}")
